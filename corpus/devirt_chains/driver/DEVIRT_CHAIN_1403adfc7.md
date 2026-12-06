# Devirtualized pseudocode — chain driver_1403adfc7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403adfc7` |
| seed | `0x69d6150723b91cbf` |
| insns_emulated | `4000` |
| expected_insns | `1197` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25574` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1833 |
| raw mem_writes | 5733 |
| stmts after lifting | 3708 |
| constant-only writes before fold | 1726 |
| constant-only writes after fold  | 1726 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1119 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25576
```

## CSE common sub-expressions

```
    t1 = (v2840 - v2825)
    t2 = (v2844 - v2831)
    t3 = (v2871 + v2863)
    t4 = (v2831 + v2825)
    t5 = (v2911 + v2999)
    t6 = (v3003 >> 0x25)
    t7 = (v3001 & v3012)
    t8 = zext<?>(v3029)
    t9 = (v3030 << 0x25)
   t10 = (v3038 | v3014)
   t11 = (v3162 - v3045)
   t12 = (v3617 - v3045)
   t13 = (v3613 + v3045)
   t14 = (v3619 - v3613)
   t15 = (v3648 - v2842)
   t16 = (v3650 + v3639)
   t17 = (v3666 + v3658)
   t18 = zext<?>(v3686)
   t19 = zext<?>(v3691)
   t20 = (v3699 >> 0x1a)
   t21 = concat(0x0, ((v3728 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3736)
   t23 = (v3745 << 0x1a)
   t24 = (v3692 | v3747)
   t25 = (v3761 >> 0x34)
   t26 = concat(0x0, ((v3782 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3786)
   t28 = zext<?>(v3794)
   t29 = (v3795 << 0x34)
   t30 = (v3754 & v3810)
   t31 = (v3812 | v3803)
   t32 = (v3894 - v3646)
   t33 = (v3904 - v3887)
   t34 = (v3914 + v3906)
   t35 = (v3926 - v3819)
   t36 = (v3940 - v3819)
   t37 = (v3887 + v3942)
   t38 = (v3950 - v3936)
   t39 = (v3966 + v3958)
   t40 = (v3968 + v3976)
   t41 = (v3896 - v3992)
   t42 = (v4060 + v4001)
   t43 = (v3936 + v3819)
   t44 = (v4239 + v4241)
   t45 = (v3992 + v3942)
   t46 = (v4368 - v3936)
   t47 = (v4376 - v4241)
   t48 = (v4392 + v4384)
   t49 = (v4394 + v4402)
   t50 = (v4757 - v4423)
   t51 = (v4759 + v4769)
   t52 = (v4784 + v4776)
   t53 = (v4825 ^ v4821)
   t54 = (v4827 * v4821)
   t55 = (v4838 >> 0x3c)
   t56 = (v4847 >> 0x20)
   t57 = (v4849 >> (zext<64>(extract<7:0>(v4840)) & 0x3f))
   t58 = (v4863 - v4798)
   t59 = (v4856 ^ v4834)
   t60 = (v4888 * v4821)
   t61 = (v4903 ^ v4901)
   t62 = (v4907 * v4901)
   t63 = (v4918 >> 0x3c)
   t64 = (v4927 >> 0x20)
   t65 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t66 = (v4945 ^ v4943)
   t67 = (v4947 * v4943)
   t68 = (v4958 >> 0x3c)
   t69 = (v4967 >> 0x20)
   t70 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t71 = (v4936 ^ v4914)
   t72 = (v4983 * v4901)
   t73 = (v4976 ^ v4954)
   t74 = (v4994 * v4943)
   t75 = (v5001 ^ v4990)
   t76 = (v5012 ^ v5005)
   t77 = (v5023 ^ v5021)
   t78 = (v5025 * v5021)
   t79 = (v5036 >> 0x3c)
   t80 = (v5045 >> 0x20)
   t81 = (v5047 >> (zext<64>(extract<7:0>(v5038)) & 0x3f))
   t82 = (v5054 ^ v5032)
   t83 = (v5061 * v5021)
   t84 = (v5068 ^ v4990)
   t85 = (v5079 ^ v5072)
   t86 = (v4899 ^ v4990)
   t87 = (v5129 + v5111)
   t88 = (v5081 | v5014)
   t89 = concat(0x0, ((v5151 == 1) ? 0x1 : 0x0))
   t90 = (v5172 ^ v5170)
   t91 = (v5174 * v5170)
   t92 = (v5185 >> 0x3c)
   t93 = (v5194 >> 0x20)
   t94 = (v5196 >> (zext<64>(extract<7:0>(v5187)) & 0x3f))
   t95 = (v5203 ^ v5181)
   t96 = (v5225 * v5170)
   t97 = (v5232 ^ v4990)
   t98 = concat(0x0, ((v5258 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5306)
  t100 = (v5131 * v5307)
  t101 = (v5411 - v5387)
  t102 = (v5531 + v5529)
  t103 = (v5629 ^ v5625)
  t104 = (v5631 * v5625)
  t105 = (v5642 >> 0x3c)
  t106 = (v5651 >> 0x20)
  t107 = (v5653 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
  t108 = (v5669 ^ v5667)
  t109 = (v5671 * v5667)
  t110 = (v5682 >> 0x3c)
  t111 = (v5691 >> 0x20)
  t112 = (v5693 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
  t113 = (v5660 ^ v5638)
  t114 = (v5707 * v5625)
  t115 = (v5700 ^ v5678)
  t116 = (v5718 * v5667)
  t117 = (v5714 ^ v5725)
  t118 = (v5736 ^ v5729)
  t119 = (v5747 ^ v5745)
  t120 = (v5749 * v5745)
  t121 = (v5760 >> 0x3c)
  t122 = (v5769 >> 0x20)
  t123 = (v5771 >> (zext<64>(extract<7:0>(v5762)) & 0x3f))
  t124 = (v5778 ^ v5756)
  t125 = (v5785 * v5745)
  t126 = (v5792 ^ v5725)
  t127 = (v5803 ^ v5796)
  t128 = (v5805 | v5738)
  t129 = (v5627 ^ v5819)
  t130 = (v5821 * v5819)
  t131 = (v5832 >> 0x3c)
  t132 = (v5841 >> 0x20)
  t133 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
  t134 = (v5850 ^ v5828)
  t135 = (v5857 * v5819)
  t136 = (v5864 ^ v5725)
  t137 = (v5875 ^ v5868)
  t138 = (v5877 | v5812)
  t139 = concat(extract<63:8>(v5884), ((v5889 == 0) ? 0x1 : 0x0))
  t140 = (v5421 + v5387)
  t141 = (v6000 - v5992)
  t142 = (v6010 + v6002)
  t143 = (v6338 - v6066)
  t144 = (v6475 - v6066)
  t145 = (v6477 - v6350)
  t146 = (v6493 + v6485)
  t147 = (v6350 + v6572)
  t148 = (v6576 + v6066)
  t149 = (v6586 - v6066)
  t150 = (v6588 - v6350)
  t151 = (v6596 - v6572)
  t152 = (v6632 - v6578)
  t153 = (v6658 + v6650)
  t154 = (v6578 + v3250)
  t155 = (v6684 + v6676)
  t156 = (v6730 & v6738)
  t157 = (v6747 - v6740)
  t158 = (v6757 | v5307)
  t159 = (v6784 * v6749)
  t160 = -(v6740)
  t161 = (v6786 + v6740)
  t162 = (v6792 - v6786)
  t163 = (v6810 - v6786)
  t164 = (v6800 + v6820)
  t165 = (v6812 - v6820)
  t166 = (v6925 >> 0x2d)
  t167 = (v6906 + v6824)
  t168 = (v6953 - v6927)
  t169 = (v6963 * v6955)
  t170 = (v6971 - v6927)
  t171 = (v6927 + v6965)
  t172 = (v6973 - v6965)
  t173 = (v6955 - v6965)
  t174 = (v6981 + v7016)
  t175 = (v6997 - v7016)
  t176 = (v7036 + v7020)
  t177 = concat(extract<63:8>(v7016), 0x0)
  t178 = concat(extract<63:8>(v7016), 0x8e)
  t179 = (v7092 - v7090)
  t180 = (v7090 + v7125)
  t181 = (v7131 - v7125)
  t182 = (v7094 - v7125)
  t183 = zext<?>(v7241)
  t184 = zext<?>(v7244)
  t185 = zext<?>(v7252)
  t186 = zext<?>(v7263)
  t187 = zext<?>(v7268)
  t188 = zext<?>(v7276)
  t189 = zext<?>(v7285)
  t190 = zext<?>(v7288)
  t191 = zext<?>(v7297)
  t192 = (v7307 >> 0x1a)
  t193 = (v7316 >> 0x19)
  t194 = zext<?>(v7325)
  t195 = concat(0x0, ((v7342 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v7359) & ~(v7363)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7367)
  t198 = zext<?>(v7378)
  t199 = zext<?>(v7383)
  t200 = zext<?>(v7391)
  t201 = zext<?>(v7400)
  t202 = zext<?>(v7409)
  t203 = (v7401 << 0x1a)
  t204 = (v7298 | v7417)
  t205 = (v7431 >> 0x34)
  t206 = (v7440 >> 0x33)
  t207 = zext<?>(v7449)
  t208 = concat(0x0, ((v7466 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, ((v7486 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7490)
  t211 = zext<?>(v7498)
  t212 = concat(0x0, (((~(v7515) & ~(v7519)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v7530)
  t214 = concat(0x0, ((v7537 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v7541)
  t216 = zext<?>(v7549)
  t217 = zext<?>(v7557)
  t218 = zext<?>(v7565)
  t219 = zext<?>(v7574)
  t220 = (v7424 & v7583)
  t221 = zext<?>(v7592)
  t222 = (v7593 << 0x34)
  t223 = (v7585 | v7601)
  t224 = (v7615 - v7608)
  t225 = (v7625 * v7617)
  t226 = -(v7608)
  t227 = (v7627 + v7608)
  t228 = (v7633 - v7627)
  t229 = (v7617 - v7627)
  t230 = (v7641 + v7661)
  t231 = (v7651 - v7661)
  t232 = (v7681 + v7665)
  t233 = concat(extract<63:8>(v7665), 0x0)
  t234 = concat(extract<63:8>(v7608), 0x8e)
  t235 = (v7912 & v7239)
  t236 = (v7914 + v7914)
  t237 = (v7239 + v7929)
  t238 = (v7931 - v7921)
  t239 = (v7943 * v7945)
  t240 = (v6777 * v7969)
  t241 = (v7933 & v7981)
  t242 = (v7990 >> 0x25)
  t243 = (v7239 >> 0x24)
  t244 = zext<?>(v8006)
  t245 = zext<?>(v8022)
  t246 = (v7935 & v7981)
  t247 = zext<?>(v8046)
  t248 = zext<?>(v8066)
  t249 = (v8067 << 0x25)
  t250 = (v8075 | v8031)
  t251 = (v8089 - v7977)
  t252 = (v8107 - v7977)
  t253 = (v8097 + v8117)
  t254 = (v8109 - v8117)
  t255 = (v8137 + v8121)
  t256 = (v8169 + v7945)
  t257 = (v8171 + v8162)
  t258 = (v8193 - v8189)
  t259 = (v8217 - v8209)
  t260 = (v8229 + v8209)
  t261 = (v8243 - v8233)
  t262 = (v8253 + v8245)
  t263 = -(v8267)
  t264 = (v8285 + v8277)
  t265 = (v8303 + v8295)
  t266 = (v8338 + v8241)
  t267 = (v8489 - v8340)
  t268 = (v8511 - v8503)
  t269 = (v8521 + v8503)
  t270 = (v8533 - v8525)
  t271 = (v8543 + v8525)
  t272 = (v8651 * v8653)
  t273 = (v8659 * v8653)
  t274 = (v8665 + v8661)
  t275 = (v8661 - v8675)
  t276 = (v8687 + v8679)
  t277 = (v8709 + v8701)
  t278 = (v8701 - v8719)
  t279 = (v8731 + v8723)
  t280 = (v8723 - v8741)
  t281 = (v8753 + v8745)
  t282 = (v8775 + v8767)
  t283 = (v8655 + v8378)
  t284 = (v8789 + v8675)
  t285 = (v8805 + v8719)
  t286 = (v8813 + v8741)
  t287 = (v8845 + v8837)
  t288 = (v8847 + v6698)
  t289 = (v9164 ^ v9162)
  t290 = (v9166 * v9162)
  t291 = (v9177 >> 0x3c)
  t292 = (v9186 >> 0x20)
  t293 = (v9188 >> (zext<64>(extract<7:0>(v9179)) & 0x3f))
  t294 = (v9195 ^ v9173)
  t295 = (v9211 ^ v9209)
  t296 = (v9213 * v9209)
  t297 = (v9224 >> 0x3c)
  t298 = (v9233 >> 0x20)
  t299 = (v9235 >> (zext<64>(extract<7:0>(v9226)) & 0x3f))
  t300 = (v9202 * v9162)
  t301 = (v9242 ^ v9220)
  t302 = (v9253 * v9209)
  t303 = (v9260 ^ v9249)
  t304 = (v9273 ^ v9271)
  t305 = (v9277 * v9271)
  t306 = (v9288 >> 0x3c)
  t307 = (v9297 >> 0x20)
  t308 = (v9299 >> (zext<64>(extract<7:0>(v9290)) & 0x3f))
  t309 = (v9313 + v9264)
  t310 = (v9306 ^ v9284)
  t311 = (v9323 * v9271)
  t312 = (v9330 ^ v9249)
  t313 = (v9341 ^ v9334)
  t314 = (v9352 ^ v9350)
  t315 = (v9354 * v9350)
  t316 = (v9365 >> 0x3c)
  t317 = (v9374 >> 0x20)
  t318 = (v9376 >> (zext<64>(extract<7:0>(v9367)) & 0x3f))
  t319 = (v9383 ^ v9361)
  t320 = (v9390 * v9350)
  t321 = (v9397 ^ v9249)
  t322 = (v9408 ^ v9401)
  t323 = (v9410 | v9343)
  t324 = concat(0x0, ((v9429 == 1) ? 0x1 : 0x0))
  t325 = (v9435 ^ v9433)
  t326 = (v9439 * v9433)
  t327 = (v9450 >> 0x3c)
  t328 = (v9459 >> 0x20)
  t329 = (v9461 >> (zext<64>(extract<7:0>(v9452)) & 0x3f))
  t330 = (v9468 ^ v9446)
  t331 = (v9475 * v9433)
  t332 = (v9482 ^ v9249)
  t333 = concat(0x0, ((v9501 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v9507)
  t335 = (v9530 ^ v9528)
  t336 = (v9532 * v9528)
  t337 = (v9543 >> 0x3c)
  t338 = (v9552 >> 0x20)
  t339 = (v9554 >> (zext<64>(extract<7:0>(v9545)) & 0x3f))
  t340 = (v9561 ^ v9539)
  t341 = (v9577 ^ v9575)
  t342 = (v9579 * v9575)
  t343 = (v9590 >> 0x3c)
  t344 = (v9599 >> 0x20)
  t345 = (v9601 >> (zext<64>(extract<7:0>(v9592)) & 0x3f))
  t346 = (v9568 * v9528)
  t347 = (v9608 ^ v9586)
  t348 = (v9619 * v9575)
  t349 = (v9615 ^ v9626)
  t350 = (v9639 ^ v9637)
  t351 = (v9643 * v9637)
  t352 = (v9654 >> 0x3c)
  t353 = (v9663 >> 0x20)
  t354 = (v9665 >> (zext<64>(extract<7:0>(v9656)) & 0x3f))
  t355 = (v9679 ^ v9630)
  t356 = (v9672 ^ v9650)
  t357 = (v9688 * v9637)
  t358 = (v9695 ^ v9626)
  t359 = (v9706 ^ v9699)
  t360 = (v9315 * v9515)
  t361 = (v9728 - v9715)
  t362 = (v9708 | v9681)
  t363 = concat(0x0, ((v9760 == 1) ? 0x1 : 0x0))
  t364 = (v9766 ^ v9764)
  t365 = (v9779 * v9764)
  t366 = (v9790 >> 0x3c)
  t367 = (v9799 >> 0x20)
  t368 = (v9801 >> (zext<64>(extract<7:0>(v9792)) & 0x3f))
  t369 = (v9808 ^ v9786)
  t370 = (v9815 * v9764)
  t371 = (v9822 ^ v9626)
  t372 = concat(0x0, ((v9848 == 1) ? 0x1 : 0x0))
  t373 = (v9878 ^ v9876)
  t374 = (v9880 * v9876)
  t375 = (v9891 >> 0x3c)
  t376 = (v9900 >> 0x20)
  t377 = (v9902 >> (zext<64>(extract<7:0>(v9893)) & 0x3f))
  t378 = (v9909 ^ v9887)
  t379 = (v9916 * v9876)
  t380 = (v9923 ^ v9626)
  t381 = (v9953 - v9945)
  t382 = (v9967 ^ v9965)
  t383 = (v9971 * v9965)
  t384 = (v9982 >> 0x3c)
  t385 = (v9991 >> 0x20)
  t386 = (v9993 >> (zext<64>(extract<7:0>(v9984)) & 0x3f))
  t387 = (v10007 + v9955)
  t388 = (v10000 ^ v9978)
  t389 = (v10017 * v9965)
  t390 = (v10030 ^ v10028)
  t391 = (v10032 * v10028)
  t392 = (v10043 >> 0x3c)
  t393 = (v10052 >> 0x20)
  t394 = (v10054 >> (zext<64>(extract<7:0>(v10045)) & 0x3f))
  t395 = (v10061 ^ v10039)
  t396 = (v10068 * v10028)
  t397 = (v10075 ^ v10024)
  t398 = (v10086 ^ v10079)
  t399 = (v10097 ^ v10095)
  t400 = (v10099 * v10095)
  t401 = (v10110 >> 0x3c)
  t402 = (v10119 >> 0x20)
  t403 = (v10121 >> (zext<64>(extract<7:0>(v10112)) & 0x3f))
  t404 = (v10128 ^ v10106)
  t405 = (v10135 * v10095)
  t406 = (v10142 ^ v10024)
  t407 = (v10153 ^ v10146)
  t408 = (v10155 | v10088)
  t409 = concat(0x0, ((v10171 == 1) ? 0x1 : 0x0))
  t410 = (v10177 ^ v10175)
  t411 = (v10179 * v10175)
  t412 = (v10190 >> 0x3c)
  t413 = (v10199 >> 0x20)
  t414 = (v10201 >> (zext<64>(extract<7:0>(v10192)) & 0x3f))
  t415 = (v10208 ^ v10186)
  t416 = (v10222 * v10175)
  t417 = (v10229 ^ v10024)
  t418 = concat(0x0, ((v10248 == 1) ? 0x1 : 0x0))
  t419 = (v10278 ^ v10276)
  t420 = (v10280 * v10276)
  t421 = (v10291 >> 0x3c)
  t422 = (v10300 >> 0x20)
  t423 = (v10302 >> (zext<64>(extract<7:0>(v10293)) & 0x3f))
  t424 = (v10309 ^ v10287)
  t425 = (v10316 * v10276)
  t426 = (v10323 ^ v10024)
  t427 = (v10353 - v10345)
  t428 = (v10363 + v10355)
  t429 = concat(extract<63:8>(v10024), 0x0)
  t430 = (v10418 ^ v10416)
  t431 = (v10420 * v10416)
  t432 = (v10431 >> 0x3c)
  t433 = (v10440 >> 0x20)
  t434 = (v10442 >> (zext<64>(extract<7:0>(v10433)) & 0x3f))
  t435 = (v10449 ^ v10427)
  t436 = (v10465 ^ v10463)
  t437 = (v10467 * v10463)
  t438 = (v10478 >> 0x3c)
  t439 = (v10487 >> 0x20)
  t440 = (v10489 >> (zext<64>(extract<7:0>(v10480)) & 0x3f))
  t441 = (v10456 * v10416)
  t442 = (v10496 ^ v10474)
  t443 = (v10507 * v10463)
  t444 = (v10503 ^ v10514)
  t445 = (v10527 ^ v10525)
  t446 = (v10529 * v10525)
  t447 = (v10540 >> 0x3c)
  t448 = (v10549 >> 0x20)
  t449 = (v10551 >> (zext<64>(extract<7:0>(v10542)) & 0x3f))
  t450 = (v10565 ^ v10518)
  t451 = (v10558 ^ v10536)
  t452 = (v10574 * v10525)
  t453 = (v10581 ^ v10514)
  t454 = (v10592 ^ v10585)
  t455 = (v10645 - v10632)
  t456 = (v10594 | v10567)
  t457 = concat(0xfb1d08, ((v10690 == 1) ? 0x1 : 0x0))
  t458 = (v10707 ^ v10705)
  t459 = (v10709 * v10705)
  t460 = (v10720 >> 0x3c)
  t461 = (v10729 >> 0x20)
  t462 = (v10731 >> (zext<64>(extract<7:0>(v10722)) & 0x3f))
  t463 = (v10738 ^ v10716)
  t464 = (v10745 * v10705)
  t465 = (v10752 ^ v10514)
  t466 = (v10770 ^ v10763)
  t467 = concat(0x0, ((v10777 == 1) ? 0x1 : 0x0))
  t468 = (v10818 ^ v10816)
  t469 = (v10820 * v10816)
  t470 = (v10831 >> 0x3c)
  t471 = (v10840 >> 0x20)
  t472 = (v10842 >> (zext<64>(extract<7:0>(v10833)) & 0x3f))
  t473 = (v10849 ^ v10827)
  t474 = (v10856 * v10816)
  t475 = (v10863 ^ v10514)
  t476 = (v10867 - v10345)
  t477 = (v10898 + v10890)
  t478 = (v10910 ^ v10908)
  t479 = (v10912 * v10908)
  t480 = (v10923 >> 0x3c)
  t481 = (v10932 >> 0x20)
  t482 = (v10934 >> (zext<64>(extract<7:0>(v10925)) & 0x3f))
  t483 = (v10950 ^ v10948)
  t484 = (v10952 * v10948)
  t485 = (v10963 >> 0x3c)
  t486 = (v10972 >> 0x20)
  t487 = (v10974 >> (zext<64>(extract<7:0>(v10965)) & 0x3f))
  t488 = (v10941 ^ v10919)
  t489 = (v10988 * v10908)
  t490 = (v10981 ^ v10959)
  t491 = (v10999 * v10948)
  t492 = (v10995 ^ v11006)
  t493 = (v11017 ^ v11010)
  t494 = (v11028 ^ v11026)
  t495 = (v11030 * v11026)
  t496 = (v11041 >> 0x3c)
  t497 = (v11050 >> 0x20)
  t498 = (v11052 >> (zext<64>(extract<7:0>(v11043)) & 0x3f))
  t499 = (v11059 ^ v11037)
  t500 = (v11066 * v11026)
  t501 = (v11073 ^ v11006)
  t502 = (v11084 ^ v11077)
  t503 = (v11086 | v11019)
  t504 = concat(extract<63:8>(v11037), ((v11102 == 1) ? 0x1 : 0x0))
  t505 = (v11108 ^ v11106)
  t506 = (v11123 * v11106)
  t507 = (v11134 >> 0x3c)
  t508 = (v11143 >> 0x20)
  t509 = (v11145 >> (zext<64>(extract<7:0>(v11136)) & 0x3f))
  t510 = (v11152 ^ v11130)
  t511 = (v11159 * v11106)
  t512 = concat(extract<63:8>(v11037), 0x0)
  t513 = (v11166 ^ v11006)
  t514 = concat(0x0, ((v11192 == 1) ? 0x1 : 0x0))
  t515 = (v11320 ^ v11318)
  t516 = (v11322 * v11318)
  t517 = (v11333 >> 0x3c)
  t518 = (v11342 >> 0x20)
  t519 = (v11344 >> (zext<64>(extract<7:0>(v11335)) & 0x3f))
  t520 = (v11351 ^ v11329)
  t521 = (v11358 * v11318)
  t522 = (v11365 ^ v11006)
  t523 = (v11376 - v10345)
  t524 = (v11412 + v11404)
  t525 = (v11422 + v11194)
  t526 = (v11450 + v11448)
  t527 = (v11607 - v11605)
  t528 = (v11631 & v11629)
  t529 = (0x10 + v11222)
  t530 = (v11640 & v11629)
  t531 = (v11649 >> 0x28)
  t532 = zext<?>(v11666)
  t533 = (v11667 << 0x28)
  t534 = (v11692 | v11642)
  t535 = (v11222 - v11699)
  t536 = (v11737 & v11629)
  t537 = (v11763 >> 0x28)
  t538 = zext<?>(v11781)
  t539 = zext<?>(v11797)
  t540 = zext<?>(v11821)
  t541 = (v11822 << 0x28)
  t542 = concat(extract<63:8>(v11756), 0xe1)
  t543 = concat(extract<63:8>(v11756), 0x1e)
  t544 = (v11848 - v11837)
  t545 = -(v11267)
  t546 = concat(extract<63:8>(v11756), 0x1f)
  t547 = (v11891 | v10685)
  t548 = concat(0x0, ((v11898 == 0) ? 0x1 : 0x0))
  t549 = concat(0x0, (((v11898 == 0) ? 0x1 : 0x0) | 0x1))
  t550 = concat(0x0, ((((v11898 == 0) ? 0x1 : 0x0) | 0x1) & 0x1f))
  t551 = zext<?>(v11976)
  t552 = (v11981 * v11874)
  t553 = (v11988 + v11267)
  t554 = (v11252 - v11837)
  t555 = (v11267 + v12068)
  t556 = (v12072 & v12070)
  t557 = (v12081 >> 0x27)
  t558 = zext<?>(v12098)
  t559 = (v12099 << 0x27)
  t560 = (v12118 | v12074)
  t561 = (v11267 - v12125)
  t562 = (v12154 + v12156)
  t563 = (v12160 - v12158)
  t564 = (v12170 + v12162)
  t565 = (v12180 - v12146)
  t566 = (v12158 - v12146)
  t567 = (v12226 + v12242)
  t568 = (v12244 + 0x2bc89)
  t569 = (v12307 - v12202)
  t570 = (v12202 + v12242)
  t571 = (v12350 - v12352)
  t572 = (v12387 - v12385)
  t573 = (v12397 + v12389)
  t574 = (v11369 - v12385)
  t575 = (v12427 + v12419)
  t576 = (v12385 + v12156)
  t577 = (v12457 + v12449)
  t578 = (v12486 * v12488)
  t579 = (v12494 * v12488)
  t580 = (v12500 + v12496)
  t581 = (v12522 + v12514)
  t582 = (v12536 + v12544)
  t583 = (v12560 + v12552)
  t584 = (v12582 + v12574)
  t585 = (v12596 + v12544)
  t586 = (v12490 + v12154)
  t587 = (v12672 + v12664)
  t588 = (v12674 + v11475)
  t589 = (v12858 * v12856)
  t590 = (v12864 >> 0x20)
  t591 = (v12873 >> 0x3c)
  t592 = (v12866 >> (zext<64>(extract<7:0>(v12875)) & 0x3f))
  t593 = (v12882 ^ v12860)
  t594 = (v12891 * v12856)
  t595 = (v12898 ^ v12852)
  t596 = (v12923 * v12902)
  t597 = -(v12925)
  t598 = (v12941 * v12902)
  t599 = (v12947 ^ v12852)
  t600 = (v12949 ^ v12943)
  t601 = (v12963 * v12902)
  t602 = (v12969 - v12965)
  t603 = extract<63:56>(v2048)
  t604 = extract<55:48>(v2048)
  t605 = extract<47:40>(v2048)
  t606 = extract<39:32>(v2048)
  t607 = extract<31:24>(v2048)
  t608 = extract<23:16>(v2048)
  t609 = extract<15:8>(v2048)
  t610 = extract<63:56>(v2050)
  t611 = extract<55:48>(v2050)
  t612 = extract<47:40>(v2050)
  t613 = extract<39:32>(v2050)
  t614 = extract<31:24>(v2050)
  t615 = extract<23:16>(v2050)
  t616 = extract<15:8>(v2050)
  t617 = extract<63:56>(v2054)
  t618 = extract<55:48>(v2054)
  t619 = extract<47:40>(v2054)
  t620 = extract<39:32>(v2054)
  t621 = extract<31:24>(v2054)
  t622 = extract<23:16>(v2054)
  t623 = extract<15:8>(v2054)
  t624 = extract<63:56>(v2058)
  t625 = extract<55:48>(v2058)
  t626 = extract<47:40>(v2058)
  t627 = extract<39:32>(v2058)
  t628 = extract<31:24>(v2058)
  t629 = extract<23:16>(v2058)
  t630 = extract<15:8>(v2058)
  t631 = extract<63:56>(v2056)
  t632 = extract<55:48>(v2056)
  t633 = extract<47:40>(v2056)
  t634 = extract<39:32>(v2056)
  t635 = extract<31:24>(v2056)
  t636 = extract<23:16>(v2056)
  t637 = extract<15:8>(v2056)
  t638 = extract<63:56>(v2051)
  t639 = extract<55:48>(v2051)
  t640 = extract<47:40>(v2051)
  t641 = extract<39:32>(v2051)
  t642 = extract<31:24>(v2051)
  t643 = extract<23:16>(v2051)
  t644 = extract<15:8>(v2051)
  t645 = extract<63:56>(v2053)
  t646 = extract<55:48>(v2053)
  t647 = extract<47:40>(v2053)
  t648 = extract<39:32>(v2053)
  t649 = extract<31:24>(v2053)
  t650 = extract<23:16>(v2053)
  t651 = extract<15:8>(v2053)
  t652 = extract<63:56>(v2055)
  t653 = extract<55:48>(v2055)
  t654 = extract<47:40>(v2055)
  t655 = extract<39:32>(v2055)
  t656 = extract<31:24>(v2055)
  t657 = extract<23:16>(v2055)
  t658 = extract<15:8>(v2055)
  t659 = extract<63:56>(v2057)
  t660 = extract<55:48>(v2057)
  t661 = extract<47:40>(v2057)
  t662 = extract<39:32>(v2057)
  t663 = extract<31:24>(v2057)
  t664 = extract<23:16>(v2057)
  t665 = extract<15:8>(v2057)
  t666 = extract<63:56>(v2403)
  t667 = extract<55:48>(v2403)
  t668 = extract<47:40>(v2403)
  t669 = extract<39:32>(v2403)
  t670 = extract<31:24>(v2403)
  t671 = extract<23:16>(v2403)
  t672 = extract<15:8>(v2403)
  t673 = extract<63:56>(v2059)
  t674 = extract<55:48>(v2059)
  t675 = extract<47:40>(v2059)
  t676 = extract<39:32>(v2059)
  t677 = extract<31:24>(v2059)
  t678 = extract<23:16>(v2059)
  t679 = extract<15:8>(v2059)
  t680 = extract<63:56>(v2049)
  t681 = extract<55:48>(v2049)
  t682 = extract<47:40>(v2049)
  t683 = extract<39:32>(v2049)
  t684 = extract<31:24>(v2049)
  t685 = extract<23:16>(v2049)
  t686 = extract<15:8>(v2049)
  t687 = extract<63:56>(v2825)
  t688 = extract<55:48>(v2825)
  t689 = extract<47:40>(v2825)
  t690 = extract<39:32>(v2825)
  t691 = extract<31:24>(v2825)
  t692 = extract<23:16>(v2825)
  t693 = extract<15:8>(v2825)
  t694 = (v3014 - v2999)
  t695 = (extract<31:0>(v3005) + zext<?>(v3023))
  t696 = extract<63:56>(v3263)
  t697 = extract<55:48>(v3263)
  t698 = extract<47:40>(v3263)
  t699 = extract<39:32>(v3263)
  t700 = extract<31:24>(v3263)
  t701 = extract<23:16>(v3263)
  t702 = extract<15:8>(v3263)
  t703 = extract<63:56>(v3276)
  t704 = extract<55:48>(v3276)
  t705 = extract<47:40>(v3276)
  t706 = extract<39:32>(v3276)
  t707 = extract<31:24>(v3276)
  t708 = extract<23:16>(v3276)
  t709 = extract<15:8>(v3276)
  t710 = extract<63:56>(v3289)
  t711 = extract<55:48>(v3289)
  t712 = extract<47:40>(v3289)
  t713 = extract<39:32>(v3289)
  t714 = extract<31:24>(v3289)
  t715 = extract<23:16>(v3289)
  t716 = extract<15:8>(v3289)
  t717 = extract<63:56>(v3328)
  t718 = extract<55:48>(v3328)
  t719 = extract<47:40>(v3328)
  t720 = extract<39:32>(v3328)
  t721 = extract<31:24>(v3328)
  t722 = extract<23:16>(v3328)
  t723 = extract<15:8>(v3328)
  t724 = extract<63:56>(v3341)
  t725 = extract<55:48>(v3341)
  t726 = extract<47:40>(v3341)
  t727 = extract<39:32>(v3341)
  t728 = extract<31:24>(v3341)
  t729 = extract<23:16>(v3341)
  t730 = extract<15:8>(v3341)
  t731 = extract<63:56>(v3354)
  t732 = extract<55:48>(v3354)
  t733 = extract<47:40>(v3354)
  t734 = extract<39:32>(v3354)
  t735 = extract<31:24>(v3354)
  t736 = extract<23:16>(v3354)
  t737 = extract<15:8>(v3354)
  t738 = extract<63:56>(v3367)
  t739 = extract<55:48>(v3367)
  t740 = extract<47:40>(v3367)
  t741 = extract<39:32>(v3367)
  t742 = extract<31:24>(v3367)
  t743 = extract<23:16>(v3367)
  t744 = extract<15:8>(v3367)
  t745 = extract<31:0>((v2911 + v3684))
  t746 = (v3686 & 0x3ffffff)
  t747 = extract<63:56>(v2911)
  t748 = extract<55:48>(v2911)
  t749 = extract<47:40>(v2911)
  t750 = extract<39:32>(v2911)
  t751 = extract<31:24>(v2911)
  t752 = extract<23:16>(v2911)
  t753 = extract<15:8>(v2911)
  t754 = (v3691 - 0x598)
  t755 = (extract<31:0>(v3712) + extract<31:0>(v3734))
  t756 = (v3736 & 0x3ffffff)
  t757 = (extract<31:0>(v3784) & extract<31:0>(v3734))
  t758 = (v3786 + extract<31:0>(v3763))
  t759 = extract<63:56>(v4245)
  t760 = extract<55:48>(v4245)
  t761 = extract<47:40>(v4245)
  t762 = extract<39:32>(v4245)
  t763 = extract<31:24>(v4245)
  t764 = extract<23:16>(v4245)
  t765 = extract<15:8>(v4245)
  t766 = extract<63:56>(v4794)
  t767 = extract<55:48>(v4794)
  t768 = extract<47:40>(v4794)
  t769 = extract<39:32>(v4794)
  t770 = extract<31:24>(v4794)
  t771 = extract<23:16>(v4794)
  t772 = extract<15:8>(v4794)
  t773 = extract<63:56>(v5111)
  t774 = extract<55:48>(v5111)
  t775 = extract<47:40>(v5111)
  t776 = extract<39:32>(v5111)
  t777 = extract<31:24>(v5111)
  t778 = extract<23:16>(v5111)
  t779 = extract<15:8>(v5111)
  t780 = (v5236 - v5243)
  t781 = (extract<31:0>(v5262) & extract<31:0>(v5168))
  t782 = extract<63:56>(v5307)
  t783 = extract<55:48>(v5307)
  t784 = extract<47:40>(v5307)
  t785 = extract<39:32>(v5307)
  t786 = extract<31:24>(v5306)
  t787 = extract<23:16>(v5306)
  t788 = extract<15:8>(v5306)
  t789 = extract<63:56>(v6698)
  t790 = extract<55:48>(v6698)
  t791 = extract<47:40>(v6698)
  t792 = extract<39:32>(v6698)
  t793 = extract<31:24>(v6698)
  t794 = extract<23:16>(v6698)
  t795 = extract<15:8>(v6698)
  t796 = extract<63:56>(v6934)
  t797 = extract<55:48>(v6934)
  t798 = extract<47:40>(v6934)
  t799 = extract<39:32>(v6934)
  t800 = extract<31:24>(v6934)
  t801 = extract<23:16>(v6934)
  t802 = extract<15:8>(v6934)
  t803 = extract<63:56>(v7040)
  t804 = extract<55:48>(v7040)
  t805 = extract<47:40>(v7040)
  t806 = extract<39:32>(v7040)
  t807 = extract<31:24>(v7040)
  t808 = extract<23:16>(v7040)
  t809 = extract<15:8>(v7040)
  t810 = extract<63:56>(v7200)
  t811 = extract<55:48>(v7200)
  t812 = extract<47:40>(v7200)
  t813 = extract<39:32>(v7200)
  t814 = extract<31:24>(v7200)
  t815 = extract<23:16>(v7200)
  t816 = extract<15:8>(v7200)
  t817 = extract<31:0>(v7239)
  t818 = (v7241 & 0xa8fa23)
  t819 = (v7244 + v7244)
  t820 = extract<31:0>((v7239 + v7261))
  t821 = (v7263 & 0x3ffffff)
  t822 = -(v7252)
  t823 = extract<31:0>((v7239 + v7277))
  t824 = (v7285 + 0x2a8fa23)
  t825 = (v7288 & 0x3ffffff)
  t826 = (extract<31:0>(v7318) & 0x4955c7)
  t827 = (v7268 - 0x2a8fa23)
  t828 = (v7297 - v7268)
  t829 = (extract<31:0>(v7309) + extract<31:0>(v7348))
  t830 = extract<31:0>((v7368 + v7376))
  t831 = (v7378 & 0x3ffffff)
  t832 = (v7378 - v7325)
  t833 = (v7391 - extract<31:0>(v7365))
  t834 = (0x3ffffff & v7400)
  t835 = (extract<31:0>(v7442) & 0xc74)
  t836 = (v7383 - 0x24aae3)
  t837 = (v7367 & 0x3ffffff)
  t838 = (extract<31:0>(v7488) & extract<31:0>(v7348))
  t839 = (v7490 | extract<31:0>(v7472))
  t840 = (v7409 - v7383)
  t841 = (v7325 + extract<31:0>(v7365))
  t842 = (extract<31:0>(v7539) & extract<31:0>(v7365))
  t843 = (v7541 | extract<31:0>(v7521))
  t844 = (v7549 | v7449)
  t845 = (v7498 + extract<31:0>(v7433))
  t846 = (v7565 - v7557)
  t847 = (v7574 + 0xe3a)
  t848 = extract<63:56>(v7779)
  t849 = extract<55:48>(v7779)
  t850 = extract<47:40>(v7779)
  t851 = extract<39:32>(v7779)
  t852 = extract<31:24>(v7779)
  t853 = extract<23:16>(v7779)
  t854 = extract<15:8>(v7779)
  t855 = extract<63:56>(v7792)
  t856 = extract<55:48>(v7792)
  t857 = extract<47:40>(v7792)
  t858 = extract<39:32>(v7792)
  t859 = extract<31:24>(v7792)
  t860 = extract<23:16>(v7792)
  t861 = extract<15:8>(v7792)
  t862 = extract<63:56>(v7805)
  t863 = extract<55:48>(v7805)
  t864 = extract<47:40>(v7805)
  t865 = extract<39:32>(v7805)
  t866 = extract<31:24>(v7805)
  t867 = extract<23:16>(v7805)
  t868 = extract<15:8>(v7805)
  t869 = extract<63:56>(v7818)
  t870 = extract<55:48>(v7818)
  t871 = extract<47:40>(v7818)
  t872 = extract<39:32>(v7818)
  t873 = extract<31:24>(v7818)
  t874 = extract<23:16>(v7818)
  t875 = extract<15:8>(v7818)
  t876 = extract<63:56>(v7685)
  t877 = extract<55:48>(v7685)
  t878 = extract<47:40>(v7685)
  t879 = extract<39:32>(v7685)
  t880 = extract<31:24>(v7685)
  t881 = extract<23:16>(v7685)
  t882 = extract<15:8>(v7685)
  t883 = (extract<31:0>(v7999) & 0x68a5d85)
  t884 = (v7983 - v7929)
  t885 = (extract<31:0>(v7992) + zext<?>(v8016))
  t886 = (v7983 - v8031)
  t887 = (v8022 - (v8006 + zext<?>(v8040)))
  t888 = extract<63:56>(v7957)
  t889 = extract<55:48>(v7957)
  t890 = extract<47:40>(v7957)
  t891 = extract<39:32>(v7957)
  t892 = extract<31:24>(v7957)
  t893 = extract<23:16>(v7957)
  t894 = extract<15:8>(v7957)
  t895 = (v8046 + 0x7452ec2)
  t896 = extract<63:56>(v8141)
  t897 = extract<55:48>(v8141)
  t898 = extract<47:40>(v8141)
  t899 = extract<39:32>(v8141)
  t900 = extract<31:24>(v8141)
  t901 = extract<23:16>(v8141)
  t902 = extract<15:8>(v8141)
  t903 = extract<63:56>(v8319)
  t904 = extract<55:48>(v8319)
  t905 = extract<47:40>(v8319)
  t906 = extract<31:24>(v8319)
  t907 = extract<23:16>(v8319)
  t908 = extract<15:8>(v8319)
  t909 = extract<63:56>(v8557)
  t910 = extract<55:48>(v8557)
  t911 = extract<47:40>(v8557)
  t912 = extract<31:24>(v8557)
  t913 = extract<23:16>(v8557)
  t914 = extract<15:8>(v8557)
  t915 = extract<63:56>(v8873)
  t916 = extract<55:48>(v8873)
  t917 = extract<47:40>(v8873)
  t918 = extract<39:32>(v8873)
  t919 = extract<31:24>(v8873)
  t920 = extract<23:16>(v8873)
  t921 = extract<15:8>(v8873)
  t922 = (v9486 - v9493)
  t923 = (extract<31:0>(v9505) & extract<31:0>(v9431))
  t924 = extract<63:56>(v9508)
  t925 = extract<55:48>(v9508)
  t926 = extract<47:40>(v9508)
  t927 = extract<39:32>(v9508)
  t928 = extract<31:24>(v9507)
  t929 = extract<23:16>(v9507)
  t930 = extract<15:8>(v9507)
  t931 = extract<63:56>(v9641)
  t932 = extract<55:48>(v9641)
  t933 = extract<47:40>(v9641)
  t934 = extract<39:32>(v9641)
  t935 = extract<31:24>(v9641)
  t936 = extract<23:16>(v9641)
  t937 = extract<15:8>(v9641)
  t938 = (v9833 - v9840)
  t939 = extract<63:56>(v9927)
  t940 = extract<55:48>(v9927)
  t941 = extract<47:40>(v9927)
  t942 = extract<39:32>(v9927)
  t943 = extract<31:24>(v9927)
  t944 = extract<23:16>(v9927)
  t945 = extract<15:8>(v9927)
  t946 = (v10233 - v10240)
  t947 = extract<63:56>(v10327)
  t948 = extract<55:48>(v10327)
  t949 = extract<47:40>(v10327)
  t950 = extract<39:32>(v10327)
  t951 = extract<31:24>(v10327)
  t952 = extract<23:16>(v10327)
  t953 = extract<15:8>(v10327)
  t954 = extract<63:56>(v10345)
  t955 = extract<55:48>(v10345)
  t956 = extract<47:40>(v10345)
  t957 = extract<39:32>(v10345)
  t958 = extract<31:24>(v10345)
  t959 = extract<23:16>(v10345)
  t960 = extract<15:8>(v10345)
  t961 = extract<63:56>(v10632)
  t962 = extract<55:48>(v10632)
  t963 = extract<47:40>(v10632)
  t964 = extract<39:32>(v10632)
  t965 = extract<31:24>(v10632)
  t966 = extract<23:16>(v10632)
  t967 = extract<15:8>(v10632)
  t968 = extract<63:56>(v10685)
  t969 = extract<55:48>(v10685)
  t970 = extract<47:40>(v10685)
  t971 = extract<39:32>(v10685)
  t972 = extract<31:24>(v10685)
  t973 = extract<23:16>(v10685)
  t974 = extract<15:8>(v10685)
  t975 = extract<63:56>(v10772)
  t976 = extract<55:48>(v10772)
  t977 = extract<47:40>(v10772)
  t978 = extract<39:32>(v10772)
  t979 = extract<31:24>(v10772)
  t980 = extract<23:16>(v10772)
  t981 = extract<15:8>(v10772)
  t982 = extract<63:56>(v9969)
  t983 = extract<55:48>(v9969)
  t984 = extract<47:40>(v9969)
  t985 = extract<39:32>(v9969)
  t986 = extract<31:24>(v9969)
  t987 = extract<23:16>(v9969)
  t988 = extract<15:8>(v9969)
  t989 = (v11177 - v11184)
  t990 = extract<63:56>(v11194)
  t991 = extract<55:48>(v11194)
  t992 = extract<47:40>(v11194)
  t993 = extract<39:32>(v11194)
  t994 = extract<31:24>(v11194)
  t995 = extract<23:16>(v11194)
  t996 = extract<15:8>(v11194)
  t997 = extract<63:56>(v11209)
  t998 = extract<55:48>(v11209)
  t999 = extract<47:40>(v11209)
  t1000 = extract<39:32>(v11209)
  t1001 = extract<31:24>(v11209)
  t1002 = extract<23:16>(v11209)
  t1003 = extract<15:8>(v11209)
  t1004 = extract<63:56>(v11224)
  t1005 = extract<55:48>(v11224)
  t1006 = extract<47:40>(v11224)
  t1007 = extract<39:32>(v11224)
  t1008 = extract<31:24>(v11224)
  t1009 = extract<23:16>(v11224)
  t1010 = extract<15:8>(v11224)
  t1011 = extract<63:56>(v11254)
  t1012 = extract<55:48>(v11254)
  t1013 = extract<47:40>(v11254)
  t1014 = extract<39:32>(v11254)
  t1015 = extract<31:24>(v11254)
  t1016 = extract<23:16>(v11254)
  t1017 = extract<15:8>(v11254)
  t1018 = extract<63:56>(v11475)
  t1019 = extract<55:48>(v11475)
  t1020 = extract<47:40>(v11475)
  t1021 = extract<39:32>(v11475)
  t1022 = extract<31:24>(v11475)
  t1023 = extract<23:16>(v11475)
  t1024 = extract<15:8>(v11475)
  t1025 = (v11642 - v11633)
  t1026 = (extract<31:0>(v11651) + zext<?>(v11660))
  t1027 = extract<31:0>(v11765)
  t1028 = (extract<31:0>(v11765) + zext<?>(v11791))
  t1029 = (v11797 - (v11781 + zext<?>(v11815)))
  t1030 = extract<63:56>(v11900)
  t1031 = extract<55:48>(v11900)
  t1032 = extract<47:40>(v11900)
  t1033 = extract<39:32>(v11900)
  t1034 = extract<31:24>(v11900)
  t1035 = extract<23:16>(v11900)
  t1036 = extract<15:8>(v11900)
  t1037 = extract<63:56>(v11621)
  t1038 = extract<55:48>(v11621)
  t1039 = extract<47:40>(v11621)
  t1040 = extract<39:32>(v11621)
  t1041 = extract<31:24>(v11621)
  t1042 = extract<23:16>(v11621)
  t1043 = extract<15:8>(v11621)
  t1044 = extract<63:56>(v11718)
  t1045 = extract<55:48>(v11718)
  t1046 = extract<47:40>(v11718)
  t1047 = extract<39:32>(v11718)
  t1048 = extract<31:24>(v11718)
  t1049 = extract<23:16>(v11718)
  t1050 = extract<15:8>(v11718)
  t1051 = extract<63:56>(v11870)
  t1052 = extract<55:48>(v11870)
  t1053 = extract<47:40>(v11870)
  t1054 = extract<39:32>(v11870)
  t1055 = extract<31:24>(v11870)
  t1056 = extract<23:16>(v11870)
  t1057 = extract<15:8>(v11870)
  t1058 = ((((v11898 == 0) ? 0x1 : 0x0) | 0x1) & 0x1f)
  t1059 = zext<?>(v11975)
  t1060 = extract<63:56>(v11992)
  t1061 = extract<55:48>(v11992)
  t1062 = extract<47:40>(v11992)
  t1063 = extract<39:32>(v11992)
  t1064 = extract<31:24>(v11992)
  t1065 = extract<23:16>(v11992)
  t1066 = extract<15:8>(v11992)
  t1067 = extract<63:56>(v12023)
  t1068 = extract<55:48>(v12023)
  t1069 = extract<47:40>(v12023)
  t1070 = extract<39:32>(v12023)
  t1071 = extract<31:24>(v12023)
  t1072 = extract<23:16>(v12023)
  t1073 = extract<15:8>(v12023)
  t1074 = (v12074 - v12068)
  t1075 = (extract<31:0>(v12083) + zext<?>(v12092))
  t1076 = extract<63:56>(v12288)
  t1077 = extract<55:48>(v12288)
  t1078 = extract<47:40>(v12288)
  t1079 = extract<31:24>(v12288)
  t1080 = extract<23:16>(v12288)
  t1081 = extract<15:8>(v12288)
  t1082 = extract<63:56>(v12331)
  t1083 = extract<55:48>(v12331)
  t1084 = extract<47:40>(v12331)
  t1085 = extract<31:24>(v12331)
  t1086 = extract<23:16>(v12331)
  t1087 = extract<15:8>(v12331)
  t1088 = extract<63:56>(v12366)
  t1089 = extract<55:48>(v12366)
  t1090 = extract<47:40>(v12366)
  t1091 = extract<31:24>(v12366)
  t1092 = extract<23:16>(v12366)
  t1093 = extract<15:8>(v12366)
  t1094 = extract<63:56>(v12467)
  t1095 = extract<55:48>(v12467)
  t1096 = extract<47:40>(v12467)
  t1097 = extract<39:32>(v12467)
  t1098 = extract<31:24>(v12467)
  t1099 = extract<23:16>(v12467)
  t1100 = extract<15:8>(v12467)
  t1101 = extract<63:56>(v12730)
  t1102 = extract<55:48>(v12730)
  t1103 = extract<47:40>(v12730)
  t1104 = extract<39:32>(v12730)
  t1105 = extract<31:24>(v12730)
  t1106 = extract<23:16>(v12730)
  t1107 = extract<15:8>(v12730)
  t1108 = extract<63:56>(v12738)
  t1109 = extract<55:48>(v12738)
  t1110 = extract<47:40>(v12738)
  t1111 = extract<31:24>(v12738)
  t1112 = extract<23:16>(v12738)
  t1113 = extract<15:8>(v12738)
  t1114 = extract<63:56>(v12770)
  t1115 = extract<55:48>(v12770)
  t1116 = extract<47:40>(v12770)
  t1117 = extract<31:24>(v12770)
  t1118 = extract<23:16>(v12770)
  t1119 = extract<15:8>(v12770)
  t1120 = extract<63:56>(v12768)
  t1121 = extract<55:48>(v12768)
  t1122 = extract<47:40>(v12768)
  t1123 = extract<31:24>(v12768)
  t1124 = extract<23:16>(v12768)
  t1125 = extract<15:8>(v12768)
  t1126 = extract<7:0>(v12916)
  t1127 = (0x2 * extract<7:0>(v12916))
  t1128 = (0x3 * extract<7:0>(v12916))
  t1129 = (0x4 * extract<7:0>(v12916))
  t1130 = (0x5 * extract<7:0>(v12916))
  t1131 = (0x6 * extract<7:0>(v12916))
  t1132 = (0x7 * extract<7:0>(v12916))
  t1133 = (0x8 * extract<7:0>(v12916))
  t1134 = (0x9 * extract<7:0>(v12916))
  t1135 = (0xa * extract<7:0>(v12916))
  t1136 = (0xb * extract<7:0>(v12916))
  t1137 = (0xc * extract<7:0>(v12916))
  t1138 = (0xd * extract<7:0>(v12916))
  t1139 = (0xe * extract<7:0>(v12916))
  t1140 = (0xf * extract<7:0>(v12916))
  t1141 = (0x10 * extract<7:0>(v12916))
  t1142 = (0x11 * extract<7:0>(v12916))
  t1143 = (0x12 * extract<7:0>(v12916))
  t1144 = (0x13 * extract<7:0>(v12916))
  t1145 = (0x14 * extract<7:0>(v12916))
  t1146 = (0x15 * extract<7:0>(v12916))
  t1147 = (0x16 * extract<7:0>(v12916))
  t1148 = (0x17 * extract<7:0>(v12916))
  t1149 = (0x18 * extract<7:0>(v12916))
  t1150 = (0x19 * extract<7:0>(v12916))
  t1151 = (0x1a * extract<7:0>(v12916))
  t1152 = (0x1b * extract<7:0>(v12916))
  t1153 = (0x1c * extract<7:0>(v12916))
  t1154 = (0x1d * extract<7:0>(v12916))
  t1155 = (0x1e * extract<7:0>(v12916))
  t1156 = (0x1f * extract<7:0>(v12916))
  t1157 = (0x20 * extract<7:0>(v12916))
  t1158 = (0x21 * extract<7:0>(v12916))
  t1159 = (0x22 * extract<7:0>(v12916))
  t1160 = (0x23 * extract<7:0>(v12916))
  t1161 = (0x24 * extract<7:0>(v12916))
  t1162 = (0x25 * extract<7:0>(v12916))
  t1163 = (0x26 * extract<7:0>(v12916))
  t1164 = (0x27 * extract<7:0>(v12916))
  t1165 = (0x28 * extract<7:0>(v12916))
  t1166 = (0x29 * extract<7:0>(v12916))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142626e98: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d6c95a: mov rbp, rsp
    rbp = v2803;

    // 0x140d6c964: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140d6c96c: mov r11, qword ptr [r12 + 0x1ac]
    r11 = v2764;

    // 0x140d6c988: mov rax, rcx
    rax = v2838;

    // 0x140d6c98b: mov r15, rcx
    r15 = v2838;

    // 0x140d6c98e: sub rax, r8
    rax = t1;

    // 0x140d6c995: sub rax, rdx
    rax = t2;

    // 0x140d6c9a2: add rcx, rax
    rcx = t3;

    // 0x140d6c9bc: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x140d6c9f9: add rdx, r8
    rdx = t4;

    // 0x140d6c9fc: add rdx, rcx
    rdx = v2983;

    // 0x140d6ca04: lea rsi, [r14 + rcx]
    rsi = t5;

    // 0x140d6ca08: mov rax, r14
    rax = v2911;

    // 0x140d6ca0b: shr rax, 0x25
    rax = t6;

    // 0x140d6ca19: and rsi, rdi
    rsi = t7;

    // 0x140d6ca1f: adc eax, 0
    rax = t8;

    // 0x140d6ca22: shl rax, 0x25
    rax = t9;

    // 0x140d6ca26: or rax, rsi
    rax = t10;

    // 0x140d6ca29: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140d6ca3b: mov rdi, rcx
    rdi = v3052;

    // 0x140d6ca3e: mov r9, rcx
    r9 = v3052;

    // 0x140d6ca41: xor rdi, rsi
    rdi = v3054;

    // 0x140d6ca48: mov rcx, rdi
    rcx = v3067;

    // 0x140d6ca4f: mov r8, rdi
    r8 = v3067;

    // 0x140d6ca5c: mov r10, r8
    r10 = v3096;

    // 0x140d6ca69: mov r8, r9
    r8 = v3058;

    // 0x140d6ca6c: mov rbx, r9
    rbx = v3058;

    // 0x140d6ca6f: xor r8, rdi
    r8 = v3105;

    // 0x140d6ca76: mov rcx, r8
    rcx = v3118;

    // 0x140d6ca7d: mov r9, r8
    r9 = v3118;

    // 0x140d6ca99: sub rsi, rax
    rsi = t11;

    // 0x140d6ca9f: mov r13, r10
    r13 = v3147;

    // 0x140d6cac6: mov r10, rbx
    r10 = v3109;

    // 0x140d6cac9: xor r10, r8
    r10 = v3210;

    // 0x140d6cad0: mov rcx, r10
    rcx = v3221;

    // 0x140d6cad7: mov r9, r10
    r9 = v3221;

    // 0x140d6cade: shr r9, cl
    r9 = v3236;

    // 0x140d6cae1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140d6caec: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140d6caf8: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140d6cb04: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140d6cb13: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140d6cb22: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140d6cb31: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140d6cb40: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140d6cb4f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d6cb5b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d6cb79: mov rcx, qword ptr [r12 + 0x1a4]
    rcx = v2749;

    // 0x140d6cbd1: mov r8, rbx
    r8 = v3109;

    // 0x140d6cbd4: xor r8, rdx
    r8 = v3490;

    // 0x140d6cbdb: mov rcx, r8
    rcx = v3501;

    // 0x140d6cbe2: mov r9, r8
    r9 = v3501;

    // 0x140d6cc2b: imul rsi, rdx
    rsi = v3164;

    // 0x140d6cc2f: mov rdx, r15
    rdx = v2842;

    // 0x140d6cc32: sub rdx, rax
    rdx = t12;

    // 0x140d6cc35: lea r10, [rsi + rax]
    r10 = t13;

    // 0x140d6cc39: sub rdx, rsi
    rdx = t14;

    // 0x140d6cc49: mov r13, qword ptr [rbp - 0x48]
    r13 = v2825;

    // 0x140d6cc4d: mov rsi, r13
    rsi = v3646;

    // 0x140d6cc50: sub rsi, r15
    rsi = t15;

    // 0x140d6cc53: add rsi, rax
    rsi = t16;

    // 0x140d6cc60: add rcx, rsi
    rcx = t17;

    // 0x140d6cc72: lea edi, [r14 + rsi]
    rdi = t18;

    // 0x140d6cc7b: and edi, eax
    rdi = t19;

    // 0x140d6cc7d: mov r8, r14
    r8 = v2911;

    // 0x140d6cc87: shr r8, 0x1a
    r8 = t20;

    // 0x140d6cc8f: setb bl
    rbx = t21;

    // 0x140d6cc92: add r8d, ebx
    r8 = t22;

    // 0x140d6cc95: mov rsi, r8
    rsi = v3737;

    // 0x140d6cc98: shl rsi, 0x1a
    rsi = t23;

    // 0x140d6cc9c: or rdi, rsi
    rdi = t24;

    // 0x140d6cc9f: mov rsi, r14
    rsi = v2911;

    // 0x140d6cca2: shr rsi, 0x34
    rsi = t25;

    // 0x140d6ccb0: sete r9b
    r9 = t26;

    // 0x140d6ccb4: and r9d, ebx
    r9 = t27;

    // 0x140d6ccb7: add r9d, esi
    r9 = t28;

    // 0x140d6ccba: shl r9, 0x34
    r9 = t29;

    // 0x140d6ccc8: and rdi, rax
    rdi = t30;

    // 0x140d6cccb: or rdi, r9
    rdi = t31;

    // 0x140d6ccf1: mov rbx, rax
    rbx = v3857;

    // 0x140d6cd17: sub r10, r13
    r10 = t32;

    // 0x140d6cd1a: mov rdx, r10
    rdx = v3896;

    // 0x140d6cd1d: sub rdx, r8
    rdx = t33;

    // 0x140d6cd2a: add r9, rdx
    r9 = t34;

    // 0x140d6cd2d: mov rax, r15
    rax = v2842;

    // 0x140d6cd30: mov r14, r15
    r14 = v2842;

    // 0x140d6cd33: sub r14, rdi
    r14 = t35;

    // 0x140d6cd36: imul r14, rbx
    r14 = v3928;

    // 0x140d6cd3a: mov r15, r13
    r15 = v3646;

    // 0x140d6cd3d: sub r15, rdi
    r15 = t36;

    // 0x140d6cd40: add r8, r15
    r8 = t37;

    // 0x140d6cd43: sub r8, r14
    r8 = t38;

    // 0x140d6cd50: add rsi, r8
    rsi = t39;

    // 0x140d6cd53: imul r9, qword ptr [rbp - 0x30]
    r9 = v3916;

    // 0x140d6cd58: add rsi, r9
    rsi = t40;

    // 0x140d6cd6b: mov r13, r11
    r13 = v2827;

    // 0x140d6cd6e: sub r10, r8
    r10 = t41;

    // 0x140d6cd82: mov r12, rdx
    r12 = v3988;

    // 0x140d6cd85: xor r12, r11
    r12 = v4009;

    // 0x140d6cd8c: mov rcx, r12
    rcx = v4031;

    // 0x140d6cd93: mov rax, r12
    rax = v4031;

    // 0x140d6cda7: add r9, r10
    r9 = t42;

    // 0x140d6cdbb: mov r12, rdx
    r12 = v3988;

    // 0x140d6cdbe: xor r12, r11
    r12 = v4081;

    // 0x140d6cdc5: mov rcx, r12
    rcx = v4092;

    // 0x140d6cdcc: mov r10, r12
    r10 = v4092;

    // 0x140d6cddd: mov rbx, rax
    rbx = v4077;

    // 0x140d6cded: mov rax, rdx
    rax = v3988;

    // 0x140d6cdf4: xor rax, r11
    rax = v4141;

    // 0x140d6cdfb: mov rcx, rax
    rcx = v4163;

    // 0x140d6ce02: mov r12, rax
    r12 = v4163;

    // 0x140d6ce34: lea rax, [r14 + rdi]
    rax = t43;

    // 0x140d6ce38: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3980;

    // 0x140d6ce3d: add rax, rsi
    rax = t44;

    // 0x140d6ce46: or r10, rcx
    r10 = v4194;

    // 0x140d6ce56: xor rdx, rdi
    rdx = v4280;

    // 0x140d6ce5d: mov rcx, rdx
    rcx = v4289;

    // 0x140d6ce64: mov r11, rdx
    r11 = v4289;

    // 0x140d6ce96: add r8, r15
    r8 = t45;

    // 0x140d6ce99: sub r8, r14
    r8 = t46;

    // 0x140d6ce9c: sub r8, rsi
    r8 = t47;

    // 0x140d6cea9: add r10, r8
    r10 = t48;

    // 0x140d6ceac: imul r9, rcx
    r9 = v4062;

    // 0x140d6ceb0: add r10, r9
    r10 = t49;

    // 0x140d6cec7: mov rcx, r14
    rcx = v4423;

    // 0x140d6ceca: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3302;

    // 0x140d6cee5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3595;

    // 0x140d6cee9: imul rdx, rbx
    rdx = v4447;

    // 0x140d6cf03: mov r12, qword ptr [rbp - 0x28]
    r12 = v2966;

    // 0x140d6cf0b: add rsi, rax
    rsi = v4489;

    // 0x140d6cf48: imul rdi, rbx
    rdi = v4557;

    // 0x140d6cf52: mov rcx, rax
    rcx = v4530;

    // 0x140d6cf55: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4585;

    // 0x140d6cf73: mov r8, qword ptr [rbp - 0x18]
    r8 = v2930;

    // 0x140d6cf77: imul rdi, r8
    rdi = v4601;

    // 0x140d6cf81: mov r11, qword ptr [rbp - 0x10]
    r11 = v2898;

    // 0x140d6cf89: add r9, rax
    r9 = v4647;

    // 0x140d6cfd1: imul rdx, r8
    rdx = v4708;

    // 0x140d6cfdc: mov rax, qword ptr [rbp - 0x48]
    rax = v2825;

    // 0x140d6cfe0: sub rax, r14
    rax = t50;

    // 0x140d6cff0: add rax, rcx
    rax = t51;

    // 0x140d6cffd: add rcx, rax
    rcx = t52;

    // 0x140d6d000: imul rcx, rbx
    rcx = v4786;

    // 0x140d6d004: mov rbx, rcx
    rbx = v4794;

    // 0x140d6d01f: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3289;

    // 0x140d6d026: mov rdx, r14
    rdx = v4823;

    // 0x140d6d029: xor rdx, rax
    rdx = t53;

    // 0x140d6d02c: imul rdx, rax
    rdx = t54;

    // 0x140d6d030: mov rcx, rdx
    rcx = v4834;

    // 0x140d6d033: shr rcx, 0x3c
    rcx = t55;

    // 0x140d6d037: mov rdi, rdx
    rdi = v4834;

    // 0x140d6d03a: shr rdi, 0x20
    rdi = t56;

    // 0x140d6d03e: shr rdi, cl
    rdi = t57;

    // 0x140d6d041: mov rcx, r8
    rcx = v4813;

    // 0x140d6d044: sub rcx, rbx
    rcx = t58;

    // 0x140d6d04f: xor rdi, rdx
    rdi = t59;

    // 0x140d6d052: imul rdi, rax
    rdi = t60;

    // 0x140d6d056: mov r15, rdi
    r15 = v4895;

    // 0x140d6d063: mov rdi, r14
    rdi = v4823;

    // 0x140d6d066: mov rdx, r14
    rdx = v4823;

    // 0x140d6d069: xor rdi, rbx
    rdi = t61;

    // 0x140d6d06c: imul rdi, rbx
    rdi = t62;

    // 0x140d6d070: mov rcx, rdi
    rcx = v4914;

    // 0x140d6d073: shr rcx, 0x3c
    rcx = t63;

    // 0x140d6d077: mov rax, rdi
    rax = v4914;

    // 0x140d6d07a: shr rax, 0x20
    rax = t64;

    // 0x140d6d07e: shr rax, cl
    rax = t65;

    // 0x140d6d08b: mov r12, rdx
    r12 = v4905;

    // 0x140d6d08e: xor r12, r14
    r12 = t66;

    // 0x140d6d091: imul r12, r14
    r12 = t67;

    // 0x140d6d095: mov rcx, r12
    rcx = v4954;

    // 0x140d6d098: shr rcx, 0x3c
    rcx = t68;

    // 0x140d6d09c: mov r13, r12
    r13 = v4954;

    // 0x140d6d09f: shr r13, 0x20
    r13 = t69;

    // 0x140d6d0a3: shr r13, cl
    r13 = t70;

    // 0x140d6d0a6: xor rax, rdi
    rax = t71;

    // 0x140d6d0a9: imul rax, rbx
    rax = t72;

    // 0x140d6d0ad: xor r13, r12
    r13 = t73;

    // 0x140d6d0b0: imul r13, r14
    r13 = t74;

    // 0x140d6d0b4: xor r13, rax
    r13 = t75;

    // 0x140d6d0c1: xor r12, r13
    r12 = t76;

    // 0x140d6d0ce: mov rdi, rdx
    rdi = v4905;

    // 0x140d6d0d1: xor rdi, rbx
    rdi = t77;

    // 0x140d6d0d4: imul rdi, rbx
    rdi = t78;

    // 0x140d6d0d8: mov rcx, rdi
    rcx = v5032;

    // 0x140d6d0db: shr rcx, 0x3c
    rcx = t79;

    // 0x140d6d0df: mov r14, rdi
    r14 = v5032;

    // 0x140d6d0e2: shr r14, 0x20
    r14 = t80;

    // 0x140d6d0e6: shr r14, cl
    r14 = t81;

    // 0x140d6d0e9: xor r14, rdi
    r14 = t82;

    // 0x140d6d0ec: imul r14, rbx
    r14 = t83;

    // 0x140d6d0f0: xor r14, rax
    r14 = t84;

    // 0x140d6d0fd: xor rcx, r14
    rcx = t85;

    // 0x140d6d104: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3999;

    // 0x140d6d11a: xor r15, rax
    r15 = t86;

    // 0x140d6d12e: add r13, r15
    r13 = t87;

    // 0x140d6d133: or rcx, r12
    rcx = t88;

    // 0x140d6d136: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4245;

    // 0x140d6d142: sete dil
    rdi = t89;

    // 0x140d6d150: mov r14, rdx
    r14 = v4905;

    // 0x140d6d153: xor r14, r10
    r14 = t90;

    // 0x140d6d156: imul r14, r10
    r14 = t91;

    // 0x140d6d15a: mov rcx, r14
    rcx = v5181;

    // 0x140d6d15d: shr rcx, 0x3c
    rcx = t92;

    // 0x140d6d161: mov r12, r14
    r12 = v5181;

    // 0x140d6d164: shr r12, 0x20
    r12 = t93;

    // 0x140d6d168: shr r12, cl
    r12 = t94;

    // 0x140d6d175: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3109;

    // 0x140d6d180: xor r12, r14
    r12 = t95;

    // 0x140d6d183: imul r12, r10
    r12 = t96;

    // 0x140d6d187: xor r12, rax
    r12 = t97;

    // 0x140d6d199: sete cl
    rcx = t98;

    // 0x140d6d19c: mov r11, rcx
    r11 = v5260;

    // 0x140d6d1a9: mov r12, qword ptr [rbp - 0x80]
    r12 = v3393;

    // 0x140d6d1ad: mov r10, r12
    r10 = v5266;

    // 0x140d6d1b7: mov rcx, r10
    rcx = v5277;

    // 0x140d6d1be: mov rsi, r10
    rsi = v5277;

    // 0x140d6d1c5: shr rsi, cl
    rsi = v5292;

    // 0x140d6d1c8: and r11d, edi
    r11 = t99;

    // 0x140d6d1e0: mov r10, r12
    r10 = v5266;

    // 0x140d6d1ea: mov rcx, r10
    rcx = v5347;

    // 0x140d6d1f1: mov rax, r10
    rax = v5347;

    // 0x140d6d202: imul r13, r11
    r13 = t100;

    // 0x140d6d21a: sub r15, r13
    r15 = t101;

    // 0x140d6d21d: imul r15, rcx
    r15 = v5413;

    // 0x140d6d23f: mov r10, r12
    r10 = v5266;

    // 0x140d6d249: mov rcx, r10
    rcx = v5457;

    // 0x140d6d250: mov r14, r10
    r14 = v5457;

    // 0x140d6d264: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4738;

    // 0x140d6d28a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4794;

    // 0x140d6d28e: lea r8, [rdx + rcx]
    r8 = t102;

    // 0x140d6d2a0: mov r10, r12
    r10 = v5266;

    // 0x140d6d2aa: mov rcx, r10
    rcx = v5548;

    // 0x140d6d2b1: mov r11, r10
    r11 = v5548;

    // 0x140d6d2bb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4873;

    // 0x140d6d2e0: mov rbx, rdi
    rbx = v5621;

    // 0x140d6d2ed: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3354;

    // 0x140d6d2f1: mov r10, rdx
    r10 = v5627;

    // 0x140d6d2f4: xor r10, r9
    r10 = t103;

    // 0x140d6d2f7: imul r10, r9
    r10 = t104;

    // 0x140d6d2fb: mov rcx, r10
    rcx = v5638;

    // 0x140d6d2fe: shr rcx, 0x3c
    rcx = t105;

    // 0x140d6d302: mov r8, r10
    r8 = v5638;

    // 0x140d6d305: shr r8, 0x20
    r8 = t106;

    // 0x140d6d309: shr r8, cl
    r8 = t107;

    // 0x140d6d316: mov r14, rdx
    r14 = v5627;

    // 0x140d6d319: xor r14, r11
    r14 = t108;

    // 0x140d6d31c: imul r14, r11
    r14 = t109;

    // 0x140d6d320: mov rcx, r14
    rcx = v5678;

    // 0x140d6d323: shr rcx, 0x3c
    rcx = t110;

    // 0x140d6d327: mov rdi, r14
    rdi = v5678;

    // 0x140d6d32a: shr rdi, 0x20
    rdi = t111;

    // 0x140d6d32e: shr rdi, cl
    rdi = t112;

    // 0x140d6d331: xor r8, r10
    r8 = t113;

    // 0x140d6d334: imul r8, r9
    r8 = t114;

    // 0x140d6d338: xor rdi, r14
    rdi = t115;

    // 0x140d6d33b: imul rdi, r11
    rdi = t116;

    // 0x140d6d33f: xor r8, rdi
    r8 = t117;

    // 0x140d6d34c: xor r9, r8
    r9 = t118;

    // 0x140d6d359: mov r10, rdx
    r10 = v5627;

    // 0x140d6d35c: xor r10, r8
    r10 = t119;

    // 0x140d6d35f: imul r10, r8
    r10 = t120;

    // 0x140d6d363: mov rcx, r10
    rcx = v5756;

    // 0x140d6d366: shr rcx, 0x3c
    rcx = t121;

    // 0x140d6d36a: mov r11, r10
    r11 = v5756;

    // 0x140d6d36d: shr r11, 0x20
    r11 = t122;

    // 0x140d6d371: shr r11, cl
    r11 = t123;

    // 0x140d6d374: xor r11, r10
    r11 = t124;

    // 0x140d6d377: imul r11, r8
    r11 = t125;

    // 0x140d6d37b: xor r11, rdi
    r11 = t126;

    // 0x140d6d388: xor r8, r11
    r8 = t127;

    // 0x140d6d38b: or r8, r9
    r8 = t128;

    // 0x140d6d398: xor rdx, r9
    rdx = t129;

    // 0x140d6d39b: imul rdx, r9
    rdx = t130;

    // 0x140d6d39f: mov rcx, rdx
    rcx = v5828;

    // 0x140d6d3a2: shr rcx, 0x3c
    rcx = t131;

    // 0x140d6d3a6: mov r10, rdx
    r10 = v5828;

    // 0x140d6d3a9: shr r10, 0x20
    r10 = t132;

    // 0x140d6d3ad: shr r10, cl
    r10 = t133;

    // 0x140d6d3b0: xor r10, rdx
    r10 = t134;

    // 0x140d6d3b3: imul r10, r9
    r10 = t135;

    // 0x140d6d3b7: xor r10, rdi
    r10 = t136;

    // 0x140d6d3c4: xor rcx, r10
    rcx = t137;

    // 0x140d6d3c7: or rcx, r8
    rcx = t138;

    // 0x140d6d3ca: setne cl
    rcx = t139;

    // 0x140d6d3cd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3857;

    // 0x140d6d3ef: mov rcx, r12
    rcx = v5934;

    // 0x140d6d3f6: mov rdx, r12
    rdx = v5934;

    // 0x140d6d40e: add r15, r13
    r15 = t140;

    // 0x140d6d411: mov rax, rdx
    rax = v5974;

    // 0x140d6d414: sub rax, r15
    rax = t141;

    // 0x140d6d421: add rdi, rax
    rdi = t142;

    // 0x140d6d432: mov r10, qword ptr [rbp - 0x100]
    r10 = v3872;

    // 0x140d6d439: mov r8, r10
    r8 = v6026;

    // 0x140d6d43c: xor r8, rax
    r8 = v6024;

    // 0x140d6d443: mov rcx, r8
    rcx = v6037;

    // 0x140d6d44a: mov rsi, r8
    rsi = v6037;

    // 0x140d6d454: add rdi, r15
    rdi = v5992;

    // 0x140d6d468: mov r8, r10
    r8 = v6026;

    // 0x140d6d46b: xor r8, rdx
    r8 = v6085;

    // 0x140d6d472: mov rcx, r8
    rcx = v6096;

    // 0x140d6d479: mov rax, r8
    rax = v6096;

    // 0x140d6d49a: mov r14, rcx
    r14 = v6145;

    // 0x140d6d4ab: mov r8, r10
    r8 = v6026;

    // 0x140d6d4ae: xor r8, rsi
    r8 = v6165;

    // 0x140d6d4b5: mov rcx, r8
    rcx = v6176;

    // 0x140d6d4bc: mov rdx, r8
    rdx = v6176;

    // 0x140d6d4da: mov r8, r10
    r8 = v6026;

    // 0x140d6d4dd: xor r8, rsi
    r8 = v6223;

    // 0x140d6d4e4: mov rcx, r8
    rcx = v6234;

    // 0x140d6d4eb: mov r9, r8
    r9 = v6234;

    // 0x140d6d502: mov r12, rcx
    r12 = v6265;

    // 0x140d6d520: mov r8, rax
    r8 = v6305;

    // 0x140d6d527: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2930;

    // 0x140d6d52d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3999;

    // 0x140d6d541: sub rax, rdi
    rax = t143;

    // 0x140d6d547: imul rax, rcx
    rax = v6340;

    // 0x140d6d54b: mov r11, rcx
    r11 = v6348;

    // 0x140d6d54e: mov rcx, r12
    rcx = v6272;

    // 0x140d6d55d: mov rcx, rdx
    rcx = v6325;

    // 0x140d6d56e: mov r14, rsi
    r14 = v6397;

    // 0x140d6d57b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3109;

    // 0x140d6d582: xor rsi, rdx
    rsi = v6406;

    // 0x140d6d589: mov rcx, rsi
    rcx = v6417;

    // 0x140d6d590: mov r8, rsi
    r8 = v6417;

    // 0x140d6d5af: mov rcx, r8
    rcx = v6457;

    // 0x140d6d5b2: sub rcx, rdi
    rcx = t144;

    // 0x140d6d5b5: sub rcx, rax
    rcx = t145;

    // 0x140d6d5c2: add rdx, rcx
    rdx = t146;

    // 0x140d6d5cf: mov r8, qword ptr [rbp - 0x78]
    r8 = v3988;

    // 0x140d6d5d3: xor r8, rsi
    r8 = v6503;

    // 0x140d6d5da: mov rcx, r8
    rcx = v6514;

    // 0x140d6d5e1: mov r9, r8
    r9 = v6514;

    // 0x140d6d5fd: imul rdx, r14
    rdx = v6495;

    // 0x140d6d601: lea rcx, [rax + rdx]
    rcx = t147;

    // 0x140d6d605: add rcx, rdi
    rcx = t148;

    // 0x140d6d608: mov rsi, r9
    rsi = v6554;

    // 0x140d6d60b: sub rsi, rdi
    rsi = t149;

    // 0x140d6d60e: sub rsi, rax
    rsi = t150;

    // 0x140d6d611: sub rsi, rdx
    rsi = t151;

    // 0x140d6d614: mov rax, qword ptr [rbp - 0x10]
    rax = v2898;

    // 0x140d6d618: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4350;

    // 0x140d6d622: mov rdi, r15
    rdi = v6329;

    // 0x140d6d632: sub rdx, rcx
    rdx = t152;

    // 0x140d6d63c: mov r15, rax
    r15 = v6642;

    // 0x140d6d63f: sub rsi, rdx
    rsi = v6604;

    // 0x140d6d64c: add rax, rsi
    rax = t153;

    // 0x140d6d64f: add rcx, qword ptr [rbp - 0xe8]
    rcx = t154;

    // 0x140d6d656: add rcx, rdx
    rcx = v6668;

    // 0x140d6d663: add rdx, rcx
    rdx = t155;

    // 0x140d6d66a: add rdx, rax
    rdx = v6686;

    // 0x140d6d67e: mov r12, rdi
    r12 = v6623;

    // 0x140d6d68e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2825;

    // 0x140d6d692: and rcx, rsi
    rcx = t156;

    // 0x140d6d695: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3263;

    // 0x140d6d69c: sub rdi, rcx
    rdi = t157;

    // 0x140d6d69f: mov r13, qword ptr [rbp - 0x30]
    r13 = v5393;

    // 0x140d6d6a3: or r13, qword ptr [rbp - 0x40]
    r13 = t158;

    // 0x140d6d6ab: or r13, rbx
    r13 = v6759;

    // 0x140d6d6ae: mov rdx, r13
    rdx = v6777;

    // 0x140d6d6b1: imul rdx, rdi
    rdx = t159;

    // 0x140d6d6b5: mov r8, r10
    r8 = v6026;

    // 0x140d6d6b8: sub r8, rcx
    r8 = t160;

    // 0x140d6d6bb: lea rax, [rdx + rcx]
    rax = t161;

    // 0x140d6d6bf: sub r8, rdx
    r8 = t162;

    // 0x140d6d6c2: mov rcx, rdi
    rcx = v6749;

    // 0x140d6d6c5: sub rcx, rdx
    rcx = t163;

    // 0x140d6d6c8: imul r8, r11
    r8 = v6802;

    // 0x140d6d6cc: add rax, r8
    rax = t164;

    // 0x140d6d6cf: sub rcx, r8
    rcx = t165;

    // 0x140d6d6d2: mov rdx, r9
    rdx = v6616;

    // 0x140d6d6d9: or rdx, r15
    rdx = v6648;

    // 0x140d6d6e7: or rdx, r14
    rdx = v6404;

    // 0x140d6d6ea: imul rcx, rdx
    rcx = v6832;

    // 0x140d6d6ee: mov r8, rdx
    r8 = v6882;

    // 0x140d6d6f5: mov rdi, rcx
    rdi = v6889;

    // 0x140d6d701: mov rdx, rsi
    rdx = v6738;

    // 0x140d6d704: shr rdx, cl
    rdx = t166;

    // 0x140d6d707: add rdi, rax
    rdi = t167;

    // 0x140d6d711: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3276;

    // 0x140d6d718: sub rsi, rdx
    rsi = t168;

    // 0x140d6d71b: mov rax, r13
    rax = v6777;

    // 0x140d6d71e: imul rax, rsi
    rax = t169;

    // 0x140d6d722: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2911;

    // 0x140d6d729: mov rcx, rdi
    rcx = v6969;

    // 0x140d6d72c: sub rcx, rdx
    rcx = t170;

    // 0x140d6d72f: add rdx, rax
    rdx = t171;

    // 0x140d6d732: sub rcx, rax
    rcx = t172;

    // 0x140d6d735: sub rsi, rax
    rsi = t173;

    // 0x140d6d73c: imul rcx, r11
    rcx = v6989;

    // 0x140d6d740: add rdx, rcx
    rdx = t174;

    // 0x140d6d743: sub rsi, rcx
    rsi = t175;

    // 0x140d6d746: imul rsi, r8
    rsi = v7028;

    // 0x140d6d74a: add rsi, rdx
    rsi = t176;

    // 0x140d6d75c: mov cl, byte ptr [rbp - 1]
    rcx = t177;

    // 0x140d6d75f: or cl, al
    rcx = t178;

    // 0x140d6d766: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3380;

    // 0x140d6d76d: mov rsi, rdi
    rsi = v6969;

    // 0x140d6d770: sub rsi, rdx
    rsi = t179;

    // 0x140d6d779: or rax, rbx
    rax = v7104;

    // 0x140d6d77c: or rax, r14
    rax = v7111;

    // 0x140d6d77f: imul rax, rsi
    rax = v7094;

    // 0x140d6d783: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5155;

    // 0x140d6d78a: add rdx, rax
    rdx = t180;

    // 0x140d6d78d: sub rcx, rax
    rcx = t181;

    // 0x140d6d790: sub rsi, rax
    rsi = t182;

    // 0x140d6d797: add rdx, rcx
    rdx = v7139;

    // 0x140d6d79a: mov rax, rsi
    rax = v7155;

    // 0x140d6d79d: sub rax, rcx
    rax = v7175;

    // 0x140d6d7ab: add rax, rdx
    rax = v7167;

    // 0x140d6d7bf: mov rax, qword ptr [rbp - 0xe0]
    rax = v3302;

    // 0x140d6d7ce: add r12, rax
    r12 = v7221;

    // 0x140d6d7d1: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3289;

    // 0x140d6d7d8: mov eax, r11d
    rax = t183;

    // 0x140d6d7db: and eax, 0xa8fa23
    rax = t184;

    // 0x140d6d7e0: add eax, eax
    rax = t185;

    // 0x140d6d7e7: lea edi, [r11 + rdx]
    rdi = t186;

    // 0x140d6d7f0: and edi, ecx
    rdi = t187;

    // 0x140d6d7f2: neg eax
    rax = t188;

    // 0x140d6d7f4: lea esi, [r11 + rax]
    rsi = t189;

    // 0x140d6d7f8: add esi, 0x2a8fa23
    rsi = t190;

    // 0x140d6d7fe: and esi, ecx
    rsi = t191;

    // 0x140d6d806: mov r8, r11
    r8 = v7239;

    // 0x140d6d809: shr r8, 0x1a
    r8 = t192;

    // 0x140d6d80d: mov r14, r11
    r14 = v7239;

    // 0x140d6d810: shr r14, 0x19
    r14 = t193;

    // 0x140d6d814: and r14d, 0x4955c7
    r14 = t194;

    // 0x140d6d81f: setb bl
    rbx = t195;

    // 0x140d6d827: seta r15b
    r15 = t196;

    // 0x140d6d82b: add r8d, ebx
    r8 = t197;

    // 0x140d6d833: lea edx, [r8 + rax]
    rdx = t198;

    // 0x140d6d837: mov edi, edx
    rdi = t198;

    // 0x140d6d839: and edi, r10d
    rdi = t199;

    // 0x140d6d83c: sub edx, r14d
    rdx = t200;

    // 0x140d6d83f: sub edx, r15d
    rdx = t201;

    // 0x140d6d842: and r10d, edx
    r10 = t202;

    // 0x140d6d845: shl rdx, 0x1a
    rdx = t203;

    // 0x140d6d849: or rsi, rdx
    rsi = t204;

    // 0x140d6d84c: mov r9, r11
    r9 = v7239;

    // 0x140d6d84f: shr r9, 0x34
    r9 = t205;

    // 0x140d6d853: mov rdx, r11
    rdx = v7239;

    // 0x140d6d856: shr rdx, 0x33
    rdx = t206;

    // 0x140d6d85a: and edx, 0xc74
    rdx = t207;

    // 0x140d6d864: setb cl
    rcx = t208;

    // 0x140d6d870: sete al
    rax = t209;

    // 0x140d6d873: and eax, ebx
    rax = t210;

    // 0x140d6d875: or eax, ecx
    rax = t211;

    // 0x140d6d87c: seta cl
    rcx = t212;

    // 0x140d6d881: add r14d, r15d
    r14 = t213;

    // 0x140d6d884: sete dil
    rdi = t214;

    // 0x140d6d888: and edi, r15d
    rdi = t215;

    // 0x140d6d88b: or edi, ecx
    rdi = t216;

    // 0x140d6d88d: or edi, edx
    rdi = t217;

    // 0x140d6d88f: add eax, r9d
    rax = t218;

    // 0x140d6d892: sub eax, edi
    rax = t219;

    // 0x140d6d89e: and rsi, rcx
    rsi = t220;

    // 0x140d6d8a1: add eax, 0xe3a
    rax = t221;

    // 0x140d6d8a6: shl rax, 0x34
    rax = t222;

    // 0x140d6d8aa: or rsi, rax
    rsi = t223;

    // 0x140d6d8ad: mov r14, qword ptr [rbp - 0x128]
    r14 = v3328;

    // 0x140d6d8b4: sub r14, rsi
    r14 = t224;

    // 0x140d6d8b7: mov rax, r13
    rax = v6777;

    // 0x140d6d8ba: imul rax, r14
    rax = t225;

    // 0x140d6d8be: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5155;

    // 0x140d6d8c2: sub rcx, rsi
    rcx = t226;

    // 0x140d6d8c5: lea rdx, [rax + rsi]
    rdx = t227;

    // 0x140d6d8c9: sub rcx, rax
    rcx = t228;

    // 0x140d6d8cc: sub r14, rax
    r14 = t229;

    // 0x140d6d8cf: mov r15, qword ptr [rbp - 0x38]
    r15 = v6354;

    // 0x140d6d8d3: imul rcx, r15
    rcx = v7643;

    // 0x140d6d8d7: add rdx, rcx
    rdx = t230;

    // 0x140d6d8da: sub r14, rcx
    r14 = t231;

    // 0x140d6d8dd: imul r14, qword ptr [rbp - 0x18]
    r14 = v7673;

    // 0x140d6d8e2: add r14, rdx
    r14 = t232;

    // 0x140d6d8e5: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3468;

    // 0x140d6d8ec: or rcx, qword ptr [rbp - 0x140]
    rcx = v3190;

    // 0x140d6d8fd: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3109;

    // 0x140d6d908: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6616;

    // 0x140d6d913: add rax, r8
    rax = v7704;

    // 0x140d6d916: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3341;

    // 0x140d6d91d: sub rdi, r8
    rdi = v7724;

    // 0x140d6d920: mov dl, byte ptr [rbp - 2]
    rdx = t233;

    // 0x140d6d923: mov sil, byte ptr [rbp - 0x70]
    rsi = t234;

    // 0x140d6d927: or sil, dl
    rsi = t234;

    // 0x140d6d92a: or rcx, qword ptr [rbp - 0x120]
    rcx = v3564;

    // 0x140d6d934: mov r10, qword ptr [rbp - 0x58]
    r10 = v6305;

    // 0x140d6d942: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2673;

    // 0x140d6d949: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6698;

    // 0x140d6d950: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6934;

    // 0x140d6d95b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7040;

    // 0x140d6d966: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7200;

    // 0x140d6d991: or rax, qword ptr [rbp - 0x78]
    rax = v6853;

    // 0x140d6d999: add rax, r8
    rax = v7704;

    // 0x140d6d9ad: and rax, r11
    rax = t235;

    // 0x140d6d9b0: add rax, rax
    rax = t236;

    // 0x140d6d9bd: lea rcx, [r11 + rdx]
    rcx = t237;

    // 0x140d6d9c1: mov rsi, rcx
    rsi = v7931;

    // 0x140d6d9c4: sub rcx, rax
    rcx = t238;

    // 0x140d6d9d1: mov r8, qword ptr [rbp - 0x48]
    r8 = v2825;

    // 0x140d6d9d5: imul rdi, r8
    rdi = t239;

    // 0x140d6d9dd: mov r12, r9
    r12 = v7710;

    // 0x140d6d9e0: add rdi, r8
    rdi = v7945;

    // 0x140d6d9e3: mov r10, qword ptr [rbp - 0x148]
    r10 = v3367;

    // 0x140d6d9ea: mov r14, qword ptr [rbp - 0x28]
    r14 = v5155;

    // 0x140d6d9ee: sub r10, r14
    r10 = v7965;

    // 0x140d6d9f1: imul r13, r10
    r13 = t240;

    // 0x140d6d9ff: and rsi, r9
    rsi = t241;

    // 0x140d6da02: mov rax, r11
    rax = v7239;

    // 0x140d6da05: shr rax, 0x25
    rax = t242;

    // 0x140d6da09: shr r11, 0x24
    r11 = t243;

    // 0x140d6da0d: and r11d, 0x68a5d85
    r11 = t244;

    // 0x140d6da17: adc eax, 0
    rax = t245;

    // 0x140d6da1a: and rcx, r9
    rcx = t246;

    // 0x140d6da20: sbb eax, r11d
    rax = t247;

    // 0x140d6da2a: add eax, 0x7452ec2
    rax = t248;

    // 0x140d6da2f: shl rax, 0x25
    rax = t249;

    // 0x140d6da33: or rax, rcx
    rax = t250;

    // 0x140d6da36: sub rax, r14
    rax = v8082;

    // 0x140d6da39: lea rcx, [r14 + r13]
    rcx = v7977;

    // 0x140d6da3d: sub rax, r13
    rax = t251;

    // 0x140d6da40: mov rdx, r10
    rdx = v7969;

    // 0x140d6da43: sub rdx, r13
    rdx = t252;

    // 0x140d6da46: imul rax, r15
    rax = v8099;

    // 0x140d6da4a: add rcx, rax
    rcx = t253;

    // 0x140d6da4d: sub rdx, rax
    rdx = t254;

    // 0x140d6da50: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8129;

    // 0x140d6da55: add rdx, rcx
    rdx = t255;

    // 0x140d6da7a: add rcx, r8
    rcx = t256;

    // 0x140d6da7d: add rcx, rax
    rcx = t257;

    // 0x140d6da80: mov r15, qword ptr [rbp - 0x30]
    r15 = v5393;

    // 0x140d6da84: imul rcx, r15
    rcx = v8179;

    // 0x140d6da92: sub rax, rcx
    rax = t258;

    // 0x140d6da95: mov r8, qword ptr [rbp - 0x50]
    r8 = v5918;

    // 0x140d6da9d: add rax, rcx
    rax = v8189;

    // 0x140d6daaa: sub rcx, rax
    rcx = t259;

    // 0x140d6daad: mov r10, qword ptr [rbp - 0x88]
    r10 = v6404;

    // 0x140d6dab4: imul rcx, r10
    rcx = v8219;

    // 0x140d6dab8: add rcx, rax
    rcx = t260;

    // 0x140d6dabb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3250;

    // 0x140d6dac2: mov rax, rdi
    rax = v8241;

    // 0x140d6dac5: sub rax, rcx
    rax = t261;

    // 0x140d6dad2: add rdx, rax
    rdx = t262;

    // 0x140d6dada: mov rax, rcx
    rax = v8233;

    // 0x140d6dadd: neg rax
    rax = t263;

    // 0x140d6dae0: sub rax, rdx
    rax = v8269;

    // 0x140d6daed: add rsi, rax
    rsi = t264;

    // 0x140d6daf0: add rdx, rcx
    rdx = v8233;

    // 0x140d6dafd: add rax, rdx
    rax = t265;

    // 0x140d6db04: mov r13, r12
    r13 = v7955;

    // 0x140d6db07: add rax, rsi
    rax = v8305;

    // 0x140d6db11: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5111;

    // 0x140d6db18: add rsi, rdi
    rsi = t266;

    // 0x140d6db1b: mov r9, qword ptr [rbp - 0x80]
    r9 = v5974;

    // 0x140d6db1f: mov r14, qword ptr [rbp - 0x98]
    r14 = v6457;

    // 0x140d6db29: mov r12, qword ptr [rbp - 0x90]
    r12 = v6554;

    // 0x140d6db36: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3315;

    // 0x140d6db4d: imul rcx, r15
    rcx = v8390;

    // 0x140d6db62: add rax, rcx
    rax = v8398;

    // 0x140d6db72: imul rcx, r10
    rcx = v8426;

    // 0x140d6db97: add rdx, rax
    rdx = v8458;

    // 0x140d6dbab: sub rax, rsi
    rax = t267;

    // 0x140d6dbb2: add rax, rsi
    rax = v8340;

    // 0x140d6dbbf: sub rcx, rax
    rcx = t268;

    // 0x140d6dbc2: imul rcx, r10
    rcx = v8513;

    // 0x140d6dbc6: add rcx, rax
    rcx = t269;

    // 0x140d6dbd3: sub rax, rcx
    rax = t270;

    // 0x140d6dbe0: add rdx, rcx
    rdx = t271;

    // 0x140d6dbe7: add rdx, rax
    rdx = v8545;

    // 0x140d6dbfe: imul rax, r10
    rax = v8578;

    // 0x140d6dc02: mov rdx, r12
    rdx = v8362;

    // 0x140d6dc29: add rax, rcx
    rax = v8620;

    // 0x140d6dc3d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5307;

    // 0x140d6dc41: imul rax, rcx
    rax = t272;

    // 0x140d6dc4f: imul rdx, rcx
    rdx = t273;

    // 0x140d6dc5d: add rcx, rdx
    rcx = t274;

    // 0x140d6dc60: imul rcx, r15
    rcx = v8667;

    // 0x140d6dc64: sub rdx, rcx
    rdx = t275;

    // 0x140d6dc71: add rsi, rdx
    rsi = t276;

    // 0x140d6dc78: sub rdx, rsi
    rdx = v8679;

    // 0x140d6dc85: add rdi, rdx
    rdi = t277;

    // 0x140d6dc88: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8711;

    // 0x140d6dc8d: sub rdx, rdi
    rdx = t278;

    // 0x140d6dc9a: add r8, rdx
    r8 = t279;

    // 0x140d6dc9d: imul r8, r10
    r8 = v8733;

    // 0x140d6dca1: sub rdx, r8
    rdx = t280;

    // 0x140d6dcae: add r9, rdx
    r9 = t281;

    // 0x140d6dcb6: sub rdx, r9
    rdx = v8745;

    // 0x140d6dcc3: add r10, rdx
    r10 = t282;

    // 0x140d6dcca: add rax, r11
    rax = t283;

    // 0x140d6dccd: add rax, rcx
    rax = t284;

    // 0x140d6dcd0: add rax, rsi
    rax = v8797;

    // 0x140d6dcd3: add rax, rdi
    rax = t285;

    // 0x140d6dcd6: add rax, r8
    rax = t286;

    // 0x140d6dcd9: add rax, r9
    rax = v8821;

    // 0x140d6dcdc: add rax, r10
    rax = v8829;

    // 0x140d6dce9: add rcx, rax
    rcx = t287;

    // 0x140d6dcec: add rcx, qword ptr [rbp - 0x20]
    rcx = t288;

    // 0x140d6dcf0: mov r12, rbx
    r12 = v7777;

    // 0x140d6dcfa: pop rbp
    rbp = v2057;

    // 0x141086787: mov rbp, rsp
    rbp = v8878;

    // 0x141086791: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141086799: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1410867a1: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v8632;

    // 0x1410867cf: mov rsi, rcx
    rsi = v8934;

    // 0x1410867d5: mov rdx, rsi
    rdx = v8938;

    // 0x141086804: add r9, rdi
    r9 = v8970;

    // 0x141086836: add r9, rdi
    r9 = v9056;

    // 0x141086851: add rsi, rdx
    rsi = v8987;

    // 0x141086889: mov rdi, r10
    rdi = v8902;

    // 0x14108688c: xor rdi, rdx
    rdi = t289;

    // 0x14108688f: imul rdi, rdx
    rdi = t290;

    // 0x141086893: mov rcx, rdi
    rcx = v9173;

    // 0x141086896: shr rcx, 0x3c
    rcx = t291;

    // 0x14108689a: mov rsi, rdi
    rsi = v9173;

    // 0x14108689d: shr rsi, 0x20
    rsi = t292;

    // 0x1410868a1: shr rsi, cl
    rsi = t293;

    // 0x1410868a4: xor rsi, rdi
    rsi = t294;

    // 0x1410868b1: mov r9, r10
    r9 = v8902;

    // 0x1410868b4: xor r9, r8
    r9 = t295;

    // 0x1410868b7: imul r9, r8
    r9 = t296;

    // 0x1410868bb: mov rcx, r9
    rcx = v9220;

    // 0x1410868be: shr rcx, 0x3c
    rcx = t297;

    // 0x1410868c2: mov rdi, r9
    rdi = v9220;

    // 0x1410868c5: shr rdi, 0x20
    rdi = t298;

    // 0x1410868c9: shr rdi, cl
    rdi = t299;

    // 0x1410868cc: imul rsi, rdx
    rsi = t300;

    // 0x1410868d0: xor rdi, r9
    rdi = t301;

    // 0x1410868d3: imul rdi, r8
    rdi = t302;

    // 0x1410868d7: xor rdi, rsi
    rdi = t303;

    // 0x1410868e4: mov r9, r10
    r9 = v8902;

    // 0x1410868e7: mov r11, r10
    r11 = v8902;

    // 0x1410868ea: xor r9, r8
    r9 = t304;

    // 0x1410868ed: imul r9, r8
    r9 = t305;

    // 0x1410868f1: mov rcx, r9
    rcx = v9284;

    // 0x1410868f4: shr rcx, 0x3c
    rcx = t306;

    // 0x1410868f8: mov r10, r9
    r10 = v9284;

    // 0x1410868fb: shr r10, 0x20
    r10 = t307;

    // 0x1410868ff: shr r10, cl
    r10 = t308;

    // 0x14108690c: add rdx, rdi
    rdx = t309;

    // 0x14108690f: xor r10, r9
    r10 = t310;

    // 0x141086912: imul r10, r8
    r10 = t311;

    // 0x141086916: xor r10, rsi
    r10 = t312;

    // 0x141086923: xor r8, r10
    r8 = t313;

    // 0x141086930: mov r9, r11
    r9 = v9275;

    // 0x141086933: xor r9, rdi
    r9 = t314;

    // 0x141086936: imul r9, rdi
    r9 = t315;

    // 0x14108693a: mov rcx, r9
    rcx = v9361;

    // 0x14108693d: shr rcx, 0x3c
    rcx = t316;

    // 0x141086941: mov r10, r9
    r10 = v9361;

    // 0x141086944: shr r10, 0x20
    r10 = t317;

    // 0x141086948: shr r10, cl
    r10 = t318;

    // 0x14108694b: xor r10, r9
    r10 = t319;

    // 0x14108694e: imul r10, rdi
    r10 = t320;

    // 0x141086952: xor r10, rsi
    r10 = t321;

    // 0x14108695f: xor rcx, r10
    rcx = t322;

    // 0x141086964: or rcx, r8
    rcx = t323;

    // 0x141086967: sete dil
    rdi = t324;

    // 0x141086975: mov r9, r11
    r9 = v9275;

    // 0x141086978: mov rbx, r11
    rbx = v9275;

    // 0x14108697b: xor r9, r8
    r9 = t325;

    // 0x14108697e: imul r9, r8
    r9 = t326;

    // 0x141086982: mov rcx, r9
    rcx = v9446;

    // 0x141086985: shr rcx, 0x3c
    rcx = t327;

    // 0x141086989: mov r10, r9
    r10 = v9446;

    // 0x14108698c: shr r10, 0x20
    r10 = t328;

    // 0x141086990: shr r10, cl
    r10 = t329;

    // 0x141086993: xor r10, r9
    r10 = t330;

    // 0x141086996: imul r10, r8
    r10 = t331;

    // 0x14108699a: xor r10, rsi
    r10 = t332;

    // 0x1410869af: sete cl
    rcx = t333;

    // 0x1410869b2: and ecx, edi
    rcx = t334;

    // 0x1410869b4: mov r11, rcx
    r11 = v9508;

    // 0x1410869c8: mov rdi, rbx
    rdi = v9437;

    // 0x1410869cb: xor rdi, r8
    rdi = t335;

    // 0x1410869ce: imul rdi, r8
    rdi = t336;

    // 0x1410869d2: mov rcx, rdi
    rcx = v9539;

    // 0x1410869d5: shr rcx, 0x3c
    rcx = t337;

    // 0x1410869d9: mov rsi, rdi
    rsi = v9539;

    // 0x1410869dc: shr rsi, 0x20
    rsi = t338;

    // 0x1410869e0: shr rsi, cl
    rsi = t339;

    // 0x1410869e3: xor rsi, rdi
    rsi = t340;

    // 0x1410869f0: mov r10, rbx
    r10 = v9437;

    // 0x1410869f3: xor r10, r9
    r10 = t341;

    // 0x1410869f6: imul r10, r9
    r10 = t342;

    // 0x1410869fa: mov rcx, r10
    rcx = v9586;

    // 0x1410869fd: shr rcx, 0x3c
    rcx = t343;

    // 0x141086a01: mov rdi, r10
    rdi = v9586;

    // 0x141086a04: shr rdi, 0x20
    rdi = t344;

    // 0x141086a08: shr rdi, cl
    rdi = t345;

    // 0x141086a0b: imul rsi, r8
    rsi = t346;

    // 0x141086a0f: xor rdi, r10
    rdi = t347;

    // 0x141086a12: imul rdi, r9
    rdi = t348;

    // 0x141086a16: xor rsi, rdi
    rsi = t349;

    // 0x141086a23: mov r9, rbx
    r9 = v9437;

    // 0x141086a26: mov r14, rbx
    r14 = v9437;

    // 0x141086a29: xor r9, r8
    r9 = t350;

    // 0x141086a2c: imul r9, r8
    r9 = t351;

    // 0x141086a30: mov rcx, r9
    rcx = v9650;

    // 0x141086a33: shr rcx, 0x3c
    rcx = t352;

    // 0x141086a37: mov r10, r9
    r10 = v9650;

    // 0x141086a3a: shr r10, 0x20
    r10 = t353;

    // 0x141086a3e: shr r10, cl
    r10 = t354;

    // 0x141086a4b: xor rcx, rsi
    rcx = t355;

    // 0x141086a4e: xor r10, r9
    r10 = t356;

    // 0x141086a51: imul r10, r8
    r10 = t357;

    // 0x141086a55: xor r10, rdi
    r10 = t358;

    // 0x141086a62: xor r8, r10
    r8 = t359;

    // 0x141086a65: imul rdx, r11
    rdx = t360;

    // 0x141086a78: sub rsi, rdx
    rsi = t361;

    // 0x141086a87: or r8, rcx
    r8 = t362;

    // 0x141086a8a: sete bl
    rbx = t363;

    // 0x141086a97: mov r9, r14
    r9 = v9641;

    // 0x141086aa1: xor r9, r8
    r9 = t364;

    // 0x141086aa4: imul r9, r8
    r9 = t365;

    // 0x141086aa8: mov rcx, r9
    rcx = v9786;

    // 0x141086aab: shr rcx, 0x3c
    rcx = t366;

    // 0x141086aaf: mov r10, r9
    r10 = v9786;

    // 0x141086ab2: shr r10, 0x20
    r10 = t367;

    // 0x141086ab6: shr r10, cl
    r10 = t368;

    // 0x141086ab9: xor r10, r9
    r10 = t369;

    // 0x141086abc: imul r10, r8
    r10 = t370;

    // 0x141086ac2: xor r10, rdi
    r10 = t371;

    // 0x141086ad8: sete r8b
    r8 = t372;

    // 0x141086ae2: mov rbx, r8
    rbx = v9856;

    // 0x141086af3: mov r9, r14
    r9 = v9641;

    // 0x141086af6: xor r9, r8
    r9 = t373;

    // 0x141086af9: imul r9, r8
    r9 = t374;

    // 0x141086afd: mov rcx, r9
    rcx = v9887;

    // 0x141086b00: shr rcx, 0x3c
    rcx = t375;

    // 0x141086b04: mov r10, r9
    r10 = v9887;

    // 0x141086b07: shr r10, 0x20
    r10 = t376;

    // 0x141086b0b: shr r10, cl
    r10 = t377;

    // 0x141086b0e: xor r10, r9
    r10 = t378;

    // 0x141086b11: imul r10, r8
    r10 = t379;

    // 0x141086b15: xor r10, rdi
    r10 = t380;

    // 0x141086b1f: add rsi, rdx
    rsi = v9715;

    // 0x141086b22: mov rdi, r10
    rdi = v9927;

    // 0x141086b25: sub rdi, rsi
    rdi = t381;

    // 0x141086b28: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v8557;

    // 0x141086b3a: mov r9, rcx
    r9 = v9963;

    // 0x141086b3d: mov r11, rcx
    r11 = v9963;

    // 0x141086b40: xor r9, r8
    r9 = t382;

    // 0x141086b43: imul r9, r8
    r9 = t383;

    // 0x141086b47: mov rcx, r9
    rcx = v9978;

    // 0x141086b4a: shr rcx, 0x3c
    rcx = t384;

    // 0x141086b4e: mov rdx, r9
    rdx = v9978;

    // 0x141086b51: shr rdx, 0x20
    rdx = t385;

    // 0x141086b55: shr rdx, cl
    rdx = t386;

    // 0x141086b62: add r13, rdi
    r13 = t387;

    // 0x141086b65: xor rdx, r9
    rdx = t388;

    // 0x141086b68: imul rdx, r8
    rdx = t389;

    // 0x141086b76: mov r8, r11
    r8 = v9969;

    // 0x141086b79: xor r8, rdi
    r8 = t390;

    // 0x141086b7c: imul r8, rdi
    r8 = t391;

    // 0x141086b80: mov rcx, r8
    rcx = v10039;

    // 0x141086b83: shr rcx, 0x3c
    rcx = t392;

    // 0x141086b87: mov r9, r8
    r9 = v10039;

    // 0x141086b8a: shr r9, 0x20
    r9 = t393;

    // 0x141086b8e: shr r9, cl
    r9 = t394;

    // 0x141086b91: xor r9, r8
    r9 = t395;

    // 0x141086b94: imul r9, rdi
    r9 = t396;

    // 0x141086b98: xor r9, rdx
    r9 = t397;

    // 0x141086ba5: xor rdi, r9
    rdi = t398;

    // 0x141086bb2: mov r9, r11
    r9 = v9969;

    // 0x141086bb5: xor r9, r8
    r9 = t399;

    // 0x141086bb8: imul r9, r8
    r9 = t400;

    // 0x141086bbc: mov rcx, r9
    rcx = v10106;

    // 0x141086bbf: shr rcx, 0x3c
    rcx = t401;

    // 0x141086bc3: mov r10, r9
    r10 = v10106;

    // 0x141086bc6: shr r10, 0x20
    r10 = t402;

    // 0x141086bca: shr r10, cl
    r10 = t403;

    // 0x141086bcd: xor r10, r9
    r10 = t404;

    // 0x141086bd0: imul r10, r8
    r10 = t405;

    // 0x141086bd4: xor r10, rdx
    r10 = t406;

    // 0x141086be1: xor rcx, r10
    rcx = t407;

    // 0x141086be8: or rcx, rdi
    rcx = t408;

    // 0x141086beb: sete bl
    rbx = t409;

    // 0x141086bf8: mov r8, r11
    r8 = v9969;

    // 0x141086bfb: xor r8, rdi
    r8 = t410;

    // 0x141086bfe: imul r8, rdi
    r8 = t411;

    // 0x141086c02: mov rcx, r8
    rcx = v10186;

    // 0x141086c05: shr rcx, 0x3c
    rcx = t412;

    // 0x141086c09: mov r9, r8
    r9 = v10186;

    // 0x141086c0c: shr r9, 0x20
    r9 = t413;

    // 0x141086c10: shr r9, cl
    r9 = t414;

    // 0x141086c15: xor r9, r8
    r9 = t415;

    // 0x141086c18: imul r9, rdi
    r9 = t416;

    // 0x141086c1c: xor r9, rdx
    r9 = t417;

    // 0x141086c31: sete cl
    rcx = t418;

    // 0x141086c39: mov r9, rcx
    r9 = v10256;

    // 0x141086c4a: mov rdi, r11
    rdi = v9969;

    // 0x141086c4d: xor rdi, rax
    rdi = t419;

    // 0x141086c50: imul rdi, rax
    rdi = t420;

    // 0x141086c54: mov rcx, rdi
    rcx = v10287;

    // 0x141086c57: shr rcx, 0x3c
    rcx = t421;

    // 0x141086c5b: mov r8, rdi
    r8 = v10287;

    // 0x141086c5e: shr r8, 0x20
    r8 = t422;

    // 0x141086c62: shr r8, cl
    r8 = t423;

    // 0x141086c65: xor r8, rdi
    r8 = t424;

    // 0x141086c68: imul r8, rax
    r8 = t425;

    // 0x141086c6c: xor r8, rdx
    r8 = t426;

    // 0x141086c76: add r13, rsi
    r13 = v9945;

    // 0x141086c79: mov rax, r8
    rax = v10327;

    // 0x141086c7c: sub rax, r13
    rax = t427;

    // 0x141086c89: add rcx, rax
    rcx = t428;

    // 0x141086c90: mov r10, rcx
    r10 = v10373;

    // 0x141086cb5: seta dl
    rdx = t429;

    // 0x141086cc2: mov rax, r11
    rax = v9969;

    // 0x141086cc5: xor rax, rdi
    rax = t430;

    // 0x141086cc8: imul rax, rdi
    rax = t431;

    // 0x141086ccc: mov rcx, rax
    rcx = v10427;

    // 0x141086ccf: shr rcx, 0x3c
    rcx = t432;

    // 0x141086cd3: mov rsi, rax
    rsi = v10427;

    // 0x141086cd6: shr rsi, 0x20
    rsi = t433;

    // 0x141086cda: shr rsi, cl
    rsi = t434;

    // 0x141086cdd: xor rsi, rax
    rsi = t435;

    // 0x141086cea: mov r9, r11
    r9 = v9969;

    // 0x141086ced: xor r9, r8
    r9 = t436;

    // 0x141086cf0: imul r9, r8
    r9 = t437;

    // 0x141086cf4: mov rcx, r9
    rcx = v10474;

    // 0x141086cf7: shr rcx, 0x3c
    rcx = t438;

    // 0x141086cfb: mov rax, r9
    rax = v10474;

    // 0x141086cfe: shr rax, 0x20
    rax = t439;

    // 0x141086d02: shr rax, cl
    rax = t440;

    // 0x141086d05: imul rsi, rdi
    rsi = t441;

    // 0x141086d09: xor rax, r9
    rax = t442;

    // 0x141086d0c: imul rax, r8
    rax = t443;

    // 0x141086d10: xor rsi, rax
    rsi = t444;

    // 0x141086d1d: mov r8, r11
    r8 = v9969;

    // 0x141086d20: xor r8, rdi
    r8 = t445;

    // 0x141086d23: imul r8, rdi
    r8 = t446;

    // 0x141086d27: mov rcx, r8
    rcx = v10536;

    // 0x141086d2a: shr rcx, 0x3c
    rcx = t447;

    // 0x141086d2e: mov r9, r8
    r9 = v10536;

    // 0x141086d31: shr r9, 0x20
    r9 = t448;

    // 0x141086d35: shr r9, cl
    r9 = t449;

    // 0x141086d42: xor rcx, rsi
    rcx = t450;

    // 0x141086d45: xor r9, r8
    r9 = t451;

    // 0x141086d48: imul r9, rdi
    r9 = t452;

    // 0x141086d4c: xor r9, rax
    r9 = t453;

    // 0x141086d59: xor rdi, r9
    rdi = t454;

    // 0x141086d69: lea rsi, [r10 + r13]
    rsi = v10345;

    // 0x141086d7b: sub r8, rsi
    r8 = t455;

    // 0x141086d89: mov r9, r8
    r9 = v10668;

    // 0x141086d90: or rdi, rcx
    rdi = t456;

    // 0x141086d9a: sete bl
    rbx = t457;

    // 0x141086da7: mov rdi, r11
    rdi = v9969;

    // 0x141086daa: xor rdi, rsi
    rdi = t458;

    // 0x141086dad: imul rdi, rsi
    rdi = t459;

    // 0x141086db1: mov rcx, rdi
    rcx = v10716;

    // 0x141086db4: shr rcx, 0x3c
    rcx = t460;

    // 0x141086db8: mov r8, rdi
    r8 = v10716;

    // 0x141086dbb: shr r8, 0x20
    r8 = t461;

    // 0x141086dbf: shr r8, cl
    r8 = t462;

    // 0x141086dc2: xor r8, rdi
    r8 = t463;

    // 0x141086dc5: imul r8, rsi
    r8 = t464;

    // 0x141086dcb: xor r8, rax
    r8 = t465;

    // 0x141086dd8: xor rcx, r8
    rcx = t466;

    // 0x141086de7: sete sil
    rsi = t467;

    // 0x141086df0: mov r14, rsi
    r14 = v10796;

    // 0x141086e01: mov rdi, r11
    rdi = v9969;

    // 0x141086e04: xor rdi, rsi
    rdi = t468;

    // 0x141086e07: imul rdi, rsi
    rdi = t469;

    // 0x141086e0b: mov rcx, rdi
    rcx = v10827;

    // 0x141086e0e: shr rcx, 0x3c
    rcx = t470;

    // 0x141086e12: mov r8, rdi
    r8 = v10827;

    // 0x141086e15: shr r8, 0x20
    r8 = t471;

    // 0x141086e19: shr r8, cl
    r8 = t472;

    // 0x141086e1c: xor r8, rdi
    r8 = t473;

    // 0x141086e1f: imul r8, rsi
    r8 = t474;

    // 0x141086e23: xor r8, rax
    r8 = t475;

    // 0x141086e26: sub r8, r13
    r8 = t476;

    // 0x141086e29: sub r8, r10
    r8 = v10874;

    // 0x141086e2c: sub r8, r9
    r8 = v10882;

    // 0x141086e39: add rbx, r8
    rbx = t477;

    // 0x141086e46: mov r8, r11
    r8 = v9969;

    // 0x141086e49: xor r8, rdi
    r8 = t478;

    // 0x141086e4c: imul r8, rdi
    r8 = t479;

    // 0x141086e50: mov rcx, r8
    rcx = v10919;

    // 0x141086e53: shr rcx, 0x3c
    rcx = t480;

    // 0x141086e57: mov rsi, r8
    rsi = v10919;

    // 0x141086e5a: shr rsi, 0x20
    rsi = t481;

    // 0x141086e5e: shr rsi, cl
    rsi = t482;

    // 0x141086e6b: mov r10, r11
    r10 = v9969;

    // 0x141086e6e: xor r10, r9
    r10 = t483;

    // 0x141086e71: imul r10, r9
    r10 = t484;

    // 0x141086e75: mov rcx, r10
    rcx = v10959;

    // 0x141086e78: shr rcx, 0x3c
    rcx = t485;

    // 0x141086e7c: mov rax, r10
    rax = v10959;

    // 0x141086e7f: shr rax, 0x20
    rax = t486;

    // 0x141086e83: shr rax, cl
    rax = t487;

    // 0x141086e86: xor rsi, r8
    rsi = t488;

    // 0x141086e89: imul rsi, rdi
    rsi = t489;

    // 0x141086e8d: xor rax, r10
    rax = t490;

    // 0x141086e90: imul rax, r9
    rax = t491;

    // 0x141086e94: xor rsi, rax
    rsi = t492;

    // 0x141086ea1: xor rdi, rsi
    rdi = t493;

    // 0x141086eae: mov r8, r11
    r8 = v9969;

    // 0x141086eb1: xor r8, rsi
    r8 = t494;

    // 0x141086eb4: imul r8, rsi
    r8 = t495;

    // 0x141086eb8: mov rcx, r8
    rcx = v11037;

    // 0x141086ebb: shr rcx, 0x3c
    rcx = t496;

    // 0x141086ebf: mov r9, r8
    r9 = v11037;

    // 0x141086ec2: shr r9, 0x20
    r9 = t497;

    // 0x141086ec6: shr r9, cl
    r9 = t498;

    // 0x141086ec9: xor r9, r8
    r9 = t499;

    // 0x141086ecc: imul r9, rsi
    r9 = t500;

    // 0x141086ed0: xor r9, rax
    r9 = t501;

    // 0x141086edd: xor rcx, r9
    rcx = t502;

    // 0x141086ee4: or rcx, rdi
    rcx = t503;

    // 0x141086ee7: sete r8b
    r8 = t504;

    // 0x141086ef5: mov rdi, r11
    rdi = v9969;

    // 0x141086ef8: mov r15, r11
    r15 = v9969;

    // 0x141086f02: xor rdi, rsi
    rdi = t505;

    // 0x141086f05: imul rdi, rsi
    rdi = t506;

    // 0x141086f09: mov rcx, rdi
    rcx = v11130;

    // 0x141086f0c: shr rcx, 0x3c
    rcx = t507;

    // 0x141086f10: mov r9, rdi
    r9 = v11130;

    // 0x141086f13: shr r9, 0x20
    r9 = t508;

    // 0x141086f17: shr r9, cl
    r9 = t509;

    // 0x141086f1a: xor r9, rdi
    r9 = t510;

    // 0x141086f1d: imul r9, rsi
    r9 = t511;

    // 0x141086f21: and r8b, dl
    r8 = t512;

    // 0x141086f24: xor r9, rax
    r9 = t513;

    // 0x141086f34: mov rdi, qword ptr [r12]
    rdi = v7779;

    // 0x141086f3f: mov r14, qword ptr [r12 + 8]
    r14 = v7792;

    // 0x141086f44: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7805;

    // 0x141086f4d: mov r10, qword ptr [r12 + 0x50]
    r10 = v7818;

    // 0x141086f52: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7685;

    // 0x141086f5e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7716;

    // 0x141086f6d: mov r13, r12
    r13 = v8863;

    // 0x141086f70: mov r12, qword ptr [r12 + 0x150]
    r12 = v2403;

    // 0x141086f78: mov rcx, qword ptr [r13 + 0x170]
    rcx = v8141;

    // 0x141086f86: mov r9, qword ptr [r13 + 0x198]
    r9 = v8319;

    // 0x141086f8d: mov rcx, qword ptr [r13 + 0x1a0]
    rcx = v8470;

    // 0x141086fa5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8995;

    // 0x141086fb7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9064;

    // 0x141086fcb: sete dl
    rdx = t514;

    // 0x141086fde: mov r8, r15
    r8 = v11110;

    // 0x141086fe1: xor r8, r11
    r8 = t515;

    // 0x141086fe4: imul r8, r11
    r8 = t516;

    // 0x141086fe8: mov rcx, r8
    rcx = v11329;

    // 0x141086feb: shr rcx, 0x3c
    rcx = t517;

    // 0x141086fef: mov r15, r8
    r15 = v11329;

    // 0x141086ff2: shr r15, 0x20
    r15 = t518;

    // 0x141086ff6: shr r15, cl
    r15 = t519;

    // 0x141086ff9: xor r15, r8
    r15 = t520;

    // 0x141086ffc: imul r15, r11
    r15 = t521;

    // 0x141087000: xor r15, rax
    r15 = t522;

    // 0x141087003: mov rax, r15
    rax = v11369;

    // 0x141087006: sub rax, qword ptr [rbp - 0x78]
    rax = t523;

    // 0x14108700a: sub rax, qword ptr [rbp - 0x70]
    rax = v11378;

    // 0x14108700e: mov r8, qword ptr [rbp - 0x68]
    r8 = v10668;

    // 0x141087012: sub rax, r8
    rax = v11386;

    // 0x141087015: sub rax, rbx
    rax = v11396;

    // 0x141087022: add rcx, rax
    rcx = t524;

    // 0x141087025: mov rax, qword ptr [rbp - 0x18]
    rax = v10632;

    // 0x141087029: add rax, rdi
    rax = t525;

    // 0x14108702c: add rax, r8
    rax = v11424;

    // 0x14108702f: add rax, rbx
    rax = v11432;

    // 0x141087032: mov rdi, rax
    rdi = v11440;

    // 0x14108703f: add rax, rdi
    rax = t526;

    // 0x14108704a: add rax, rcx
    rax = v11452;

    // 0x141087051: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8904;

    // 0x14108705e: mov r8, rsi
    r8 = v11286;

    // 0x141087064: sub r14, r8
    r14 = v11207;

    // 0x141087067: mov rax, qword ptr [rbp - 0x40]
    rax = v10256;

    // 0x14108706b: or rax, rdx
    rax = v11311;

    // 0x141087072: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9738;

    // 0x141087076: or rbx, qword ptr [rbp - 0x38]
    rbx = v10655;

    // 0x14108707a: or rbx, qword ptr [rbp - 0x48]
    rbx = v9856;

    // 0x14108707e: or rbx, rax
    rbx = v11534;

    // 0x141087081: or rbx, qword ptr [rbp - 0x30]
    rbx = v10796;

    // 0x141087089: add r14, r8
    r14 = v11517;

    // 0x141087090: mov rax, qword ptr [rbp - 0xc8]
    rax = v9641;

    // 0x141087097: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11209;

    // 0x14108709b: sub rcx, rax
    rcx = t527;

    // 0x1410870a2: add rcx, rax
    rcx = v11605;

    // 0x1410870af: mov r11, r10
    r11 = v11222;

    // 0x1410870b2: and r11, r8
    r11 = t528;

    // 0x1410870b5: lea rax, [r10 + 0x10]
    rax = t529;

    // 0x1410870b9: and rax, r8
    rax = t530;

    // 0x1410870bc: mov rdi, r10
    rdi = v11222;

    // 0x1410870bf: shr rdi, 0x28
    rdi = t531;

    // 0x1410870c6: adc edi, 0
    rdi = t532;

    // 0x1410870d3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9105;

    // 0x1410870da: mov r14, qword ptr [rbp - 0xe0]
    r14 = v9143;

    // 0x1410870e5: shl rdi, 0x28
    rdi = t533;

    // 0x1410870e9: or rdi, rax
    rdi = t534;

    // 0x1410870ec: sub r10, rdi
    r10 = t535;

    // 0x1410870f3: add r10, rdi
    r10 = v11699;

    // 0x1410870f6: mov rax, rsi
    rax = v11286;

    // 0x1410870f9: or rax, r12
    rax = v11252;

    // 0x1410870fc: lea rdi, [rsi + r12]
    rdi = v11252;

    // 0x141087100: mov r11, rdi
    r11 = v11735;

    // 0x141087106: mov rdx, rsi
    rdx = v11286;

    // 0x14108710c: and r11, r8
    r11 = t536;

    // 0x14108710f: mov r14, r12
    r14 = v11252;

    // 0x141087112: shr r14, 0x28
    r14 = t537;

    // 0x14108711c: or eax, r14d
    rax = t538;

    // 0x141087122: adc esi, r14d
    rsi = t539;

    // 0x14108712b: sbb esi, eax
    rsi = t540;

    // 0x14108712d: shl rsi, 0x28
    rsi = t541;

    // 0x141087131: or rsi, rdi
    rsi = v11830;

    // 0x141087134: mov r11b, byte ptr [rbp - 0x18]
    r11 = t542;

    // 0x141087138: not r11b
    r11 = t543;

    // 0x14108713b: mov rax, qword ptr [rbp - 0x80]
    rax = v11224;

    // 0x14108713f: sub rax, rsi
    rax = t544;

    // 0x141087146: add rax, rsi
    rax = v11837;

    // 0x141087149: mov r8, rax
    r8 = v11862;

    // 0x14108714c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11237;

    // 0x141087153: sub rdi, r9
    rdi = t545;

    // 0x141087159: or r11b, dl
    r11 = t546;

    // 0x14108715c: mov rax, qword ptr [rbp - 0xb8]
    rax = v10772;

    // 0x141087163: or rax, qword ptr [rbp - 0xc0]
    rax = t547;

    // 0x14108716a: mov rax, qword ptr [rbp - 0x10]
    rax = v11475;

    // 0x141087172: mov rax, qword ptr [rbp - 0x20]
    rax = v11586;

    // 0x141087189: setne al
    rax = t548;

    // 0x14108718c: or al, dl
    rax = t549;

    // 0x14108718e: and al, r11b
    rax = t550;

    // 0x141087191: movzx eax, al
    rax = t551;

    // 0x141087194: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11311;

    // 0x141087198: or eax, ecx
    rax = t551;

    // 0x14108719a: imul rax, rdi
    rax = t552;

    // 0x14108719e: add rax, r9
    rax = t553;

    // 0x1410871a8: sub r12, rsi
    r12 = t554;

    // 0x1410871af: add r12, rsi
    r12 = v11837;

    // 0x1410871b9: mov rax, qword ptr [rbp - 0xa0]
    rax = v11254;

    // 0x1410871c0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11292;

    // 0x1410871c7: sub rax, rdx
    rax = v12042;

    // 0x1410871ce: add rax, rdx
    rax = v12044;

    // 0x1410871d1: mov rdi, rax
    rdi = v12058;

    // 0x1410871d9: lea rdx, [r9 + rax]
    rdx = t555;

    // 0x1410871e7: and rsi, rdx
    rsi = t556;

    // 0x1410871ea: mov rdx, r9
    rdx = v11267;

    // 0x1410871ed: shr rdx, 0x27
    rdx = t557;

    // 0x1410871f4: adc edx, 0
    rdx = t558;

    // 0x1410871fe: shl rdx, 0x27
    rdx = t559;

    // 0x141087202: or rdx, rsi
    rdx = t560;

    // 0x141087205: sub r9, rdx
    r9 = t561;

    // 0x141087208: mov r8, qword ptr [rbp - 0x48]
    r8 = v9856;

    // 0x141087210: add r9, rdx
    r9 = v12125;

    // 0x141087213: mov r14, qword ptr [rbp - 0xf8]
    r14 = v8900;

    // 0x14108721a: mov r11, qword ptr [rbp - 0x90]
    r11 = v11194;

    // 0x141087221: lea rdx, [r14 + r11]
    rdx = t562;

    // 0x141087225: mov rax, qword ptr [rbp - 0xa8]
    rax = v11269;

    // 0x14108722c: sub rax, rdx
    rax = t563;

    // 0x141087239: add rdi, rax
    rdi = t564;

    // 0x141087246: sub rax, r9
    rax = t565;

    // 0x141087249: mov rsi, rax
    rsi = v12182;

    // 0x14108724c: mov r10, qword ptr [rbp - 0x40]
    r10 = v10256;

    // 0x141087258: add rdi, rdx
    rdi = v12158;

    // 0x14108725b: sub rdx, r9
    rdx = t566;

    // 0x14108725e: add r9, rsi
    r9 = v12146;

    // 0x141087261: sub rdx, rsi
    rdx = v12210;

    // 0x141087264: sub rax, rsi
    rax = v12182;

    // 0x141087271: add rdx, rsi
    rdx = t567;

    // 0x141087274: add rdx, 0x2bc89
    rdx = t568;

    // 0x14108727b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10655;

    // 0x141087283: add r9, rdx
    r9 = v12218;

    // 0x141087286: sub rax, rdx
    rax = v12234;

    // 0x141087289: mov r12, rcx
    r12 = v11979;

    // 0x141087290: add rax, r9
    rax = v12266;

    // 0x1410872a4: sub rax, rdi
    rax = t569;

    // 0x1410872a7: add rdi, rsi
    rdi = t570;

    // 0x1410872aa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11534;

    // 0x1410872b2: add rdi, rax
    rdi = v12317;

    // 0x1410872c6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9969;

    // 0x1410872cd: sub rax, rdx
    rax = t571;

    // 0x1410872d4: add rax, rdx
    rax = v12352;

    // 0x1410872de: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9927;

    // 0x1410872e5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10327;

    // 0x1410872ec: sub rcx, rdx
    rcx = t572;

    // 0x1410872f9: add rax, rcx
    rax = t573;

    // 0x141087300: sub r15, rdx
    r15 = t574;

    // 0x141087303: sub r15, rax
    r15 = v12411;

    // 0x141087310: add rcx, r15
    rcx = t575;

    // 0x141087313: add rdx, r11
    rdx = t576;

    // 0x14108731a: add rdx, rax
    rdx = v12437;

    // 0x141087327: add rax, rdx
    rax = t577;

    // 0x14108732a: add rax, rcx
    rax = v12459;

    // 0x14108733e: mov rax, qword ptr [rbp - 0xf0]
    rax = v9508;

    // 0x141087345: imul rcx, rax
    rcx = t578;

    // 0x141087353: imul rdx, rax
    rdx = t579;

    // 0x141087361: add rsi, rdx
    rsi = t580;

    // 0x141087369: sub rdx, rsi
    rdx = v12496;

    // 0x141087376: add rdi, rdx
    rdi = t581;

    // 0x14108737d: sub rdx, rdi
    rdx = v12514;

    // 0x14108738a: lea r8, [rdx + rax]
    r8 = t582;

    // 0x141087392: sub rdx, r8
    rdx = v12536;

    // 0x14108739f: add r9, rdx
    r9 = t583;

    // 0x1410873a6: sub rdx, r9
    rdx = v12552;

    // 0x1410873b3: add r10, rdx
    r10 = t584;

    // 0x1410873bb: sub rdx, r10
    rdx = v12574;

    // 0x1410873be: add rdx, rax
    rdx = t585;

    // 0x1410873c5: add rcx, r14
    rcx = t586;

    // 0x1410873c8: add rcx, rsi
    rcx = v12616;

    // 0x1410873cb: add rcx, rdi
    rcx = v12624;

    // 0x1410873ce: add rcx, r8
    rcx = v12632;

    // 0x1410873d1: add rcx, r9
    rcx = v12640;

    // 0x1410873d4: add rcx, r10
    rcx = v12648;

    // 0x1410873d7: add rcx, rdx
    rcx = v12656;

    // 0x1410873e4: add rax, rcx
    rax = t587;

    // 0x1410873e7: add rax, qword ptr [rbp - 0x10]
    rax = t588;

    // 0x1410873eb: mov r12, r13
    r12 = v11250;

    // 0x1410873f5: pop rbp
    rbp = v8873;

    // 0x1403bb92d: mov rsp, r12
    rsp = v12690;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11913;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11621;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11718;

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
    r9 = v11870;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11992;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7893;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7957;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12023;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12066;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12724;

    // 0x14014ff7b: mov rax, rcx
    rax = v12718;

    // 0x14014ff88: mov r10, rsi
    r10 = v12852;

    // 0x14014ff8b: imul r10, r8
    r10 = t589;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12860;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t590;

    // 0x14014ff96: mov rcx, r10
    rcx = v12860;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t591;

    // 0x14014ff9d: shr rbx, cl
    rbx = t592;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12774;

    // 0x14014ffa3: xor rbx, r10
    rbx = t593;

    // 0x14014ffa6: imul rbx, r8
    rbx = t594;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t595;

    // 0x14014ffb1: or rax, r9
    rax = v12748;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t596;

    // 0x14014ffc9: neg rcx
    rcx = t597;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t598;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t599;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t600;

    // 0x14014fff8: imul rdx, rbx
    rdx = t601;

    // 0x140150003: sub r9, rdx
    r9 = t602;

    // 0x140150006: mov rdx, rax
    rdx = v12916;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t603;
    *(uint8_t*)0x7fff001fee4e = t604;
    *(uint8_t*)0x7fff001fee4d = t605;
    *(uint8_t*)0x7fff001fee4c = t606;
    *(uint8_t*)0x7fff001fee4b = t607;
    *(uint8_t*)0x7fff001fee4a = t608;
    *(uint8_t*)0x7fff001fee49 = t609;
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
    *(uint8_t*)0x7fff001fee77 = t610;
    *(uint8_t*)0x7fff001fee76 = t611;
    *(uint8_t*)0x7fff001fee75 = t612;
    *(uint8_t*)0x7fff001fee74 = t613;
    *(uint8_t*)0x7fff001fee73 = t614;
    *(uint8_t*)0x7fff001fee72 = t615;
    *(uint8_t*)0x7fff001fee71 = t616;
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
    *(uint8_t*)0x7fff001fee97 = t617;
    *(uint8_t*)0x7fff001fee96 = t618;
    *(uint8_t*)0x7fff001fee95 = t619;
    *(uint8_t*)0x7fff001fee94 = t620;
    *(uint8_t*)0x7fff001fee93 = t621;
    *(uint8_t*)0x7fff001fee92 = t622;
    *(uint8_t*)0x7fff001fee91 = t623;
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
    *(uint8_t*)0x7fff001feecf = t624;
    *(uint8_t*)0x7fff001feece = t625;
    *(uint8_t*)0x7fff001feecd = t626;
    *(uint8_t*)0x7fff001feecc = t627;
    *(uint8_t*)0x7fff001feecb = t628;
    *(uint8_t*)0x7fff001feeca = t629;
    *(uint8_t*)0x7fff001feec9 = t630;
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
    *(uint8_t*)0x7fff001fee27 = t631;
    *(uint8_t*)0x7fff001fee26 = t632;
    *(uint8_t*)0x7fff001fee25 = t633;
    *(uint8_t*)0x7fff001fee24 = t634;
    *(uint8_t*)0x7fff001fee23 = t635;
    *(uint8_t*)0x7fff001fee22 = t636;
    *(uint8_t*)0x7fff001fee21 = t637;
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
    *(uint8_t*)0x7fff001fef2f = t638;
    *(uint8_t*)0x7fff001fef2e = t639;
    *(uint8_t*)0x7fff001fef2d = t640;
    *(uint8_t*)0x7fff001fef2c = t641;
    *(uint8_t*)0x7fff001fef2b = t642;
    *(uint8_t*)0x7fff001fef2a = t643;
    *(uint8_t*)0x7fff001fef29 = t644;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t645;
    *(uint8_t*)0x7fff001fef3e = t646;
    *(uint8_t*)0x7fff001fef3d = t647;
    *(uint8_t*)0x7fff001fef3c = t648;
    *(uint8_t*)0x7fff001fef3b = t649;
    *(uint8_t*)0x7fff001fef3a = t650;
    *(uint8_t*)0x7fff001fef39 = t651;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t652;
    *(uint8_t*)0x7fff001fef46 = t653;
    *(uint8_t*)0x7fff001fef45 = t654;
    *(uint8_t*)0x7fff001fef44 = t655;
    *(uint8_t*)0x7fff001fef43 = t656;
    *(uint8_t*)0x7fff001fef42 = t657;
    *(uint8_t*)0x7fff001fef41 = t658;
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
    *(uint8_t*)0x7fff001fef67 = t659;
    *(uint8_t*)0x7fff001fef66 = t660;
    *(uint8_t*)0x7fff001fef65 = t661;
    *(uint8_t*)0x7fff001fef64 = t662;
    *(uint8_t*)0x7fff001fef63 = t663;
    *(uint8_t*)0x7fff001fef62 = t664;
    *(uint8_t*)0x7fff001fef61 = t665;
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
    *(uint8_t*)0x7fff001fef97 = t666;
    *(uint8_t*)0x7fff001fef96 = t667;
    *(uint8_t*)0x7fff001fef95 = t668;
    *(uint8_t*)0x7fff001fef94 = t669;
    *(uint8_t*)0x7fff001fef93 = t670;
    *(uint8_t*)0x7fff001fef92 = t671;
    *(uint8_t*)0x7fff001fef91 = t672;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t673;
    *(uint8_t*)0x7fff001fef9e = t674;
    *(uint8_t*)0x7fff001fef9d = t675;
    *(uint8_t*)0x7fff001fef9c = t676;
    *(uint8_t*)0x7fff001fef9b = t677;
    *(uint8_t*)0x7fff001fef9a = t678;
    *(uint8_t*)0x7fff001fef99 = t679;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t680;
    *(uint8_t*)0x7fff001fefb6 = t681;
    *(uint8_t*)0x7fff001fefb5 = t682;
    *(uint8_t*)0x7fff001fefb4 = t683;
    *(uint8_t*)0x7fff001fefb3 = t684;
    *(uint8_t*)0x7fff001fefb2 = t685;
    *(uint8_t*)0x7fff001fefb1 = t686;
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

    // 0x1403adfde: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142626ea9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142626ead: mov dword ptr [r12 + 0x198], 0x5e290b6f
    *(uint32_t*)0x7fff001fefd8 = 0x5e290b6f;

    // 0x142626ec3: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x142626ed5: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x142626eea: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x140d6c959: push rbp
    *(uint8_t*)0x7fff001fee37 = t659;
    *(uint8_t*)0x7fff001fee36 = t660;
    *(uint8_t*)0x7fff001fee35 = t661;
    *(uint8_t*)0x7fff001fee34 = t662;
    *(uint8_t*)0x7fff001fee33 = t663;
    *(uint8_t*)0x7fff001fee32 = t664;
    *(uint8_t*)0x7fff001fee31 = t665;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d6c991: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t687;
    *(uint8_t*)0x7fff001fedee = t688;
    *(uint8_t*)0x7fff001feded = t689;
    *(uint8_t*)0x7fff001fedec = t690;
    *(uint8_t*)0x7fff001fedeb = t691;
    *(uint8_t*)0x7fff001fedea = t692;
    *(uint8_t*)0x7fff001fede9 = t693;
    *(uint64_t*)0x7fff001fede8 = v2825;

    // 0x140d6c9b1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf8f6589497204952;

    // 0x140d6c9b8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2898;

    // 0x140d6c9cd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2a99fd2769d8f492;

    // 0x140d6c9d4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2930;

    // 0x140d6c9e2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2a99fd2769d8f491;

    // 0x140d6c9e8: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140d6c9f1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2966;

    // 0x140d6ca1c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x140d6ca1f: adc eax, 0
    *(bytes<0>*)<sym> = t695;

    // 0x140d6cab1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3190;

    // 0x140d6cae5: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3250;

    // 0x140d6caf1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t696;
    *(uint8_t*)0x7fff001fed76 = t697;
    *(uint8_t*)0x7fff001fed75 = t698;
    *(uint8_t*)0x7fff001fed74 = t699;
    *(uint8_t*)0x7fff001fed73 = t700;
    *(uint8_t*)0x7fff001fed72 = t701;
    *(uint8_t*)0x7fff001fed71 = t702;
    *(uint64_t*)0x7fff001fed70 = v3263;

    // 0x140d6cafd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t703;
    *(uint8_t*)0x7fff001fed6e = t704;
    *(uint8_t*)0x7fff001fed6d = t705;
    *(uint8_t*)0x7fff001fed6c = t706;
    *(uint8_t*)0x7fff001fed6b = t707;
    *(uint8_t*)0x7fff001fed6a = t708;
    *(uint8_t*)0x7fff001fed69 = t709;
    *(uint64_t*)0x7fff001fed68 = v3276;

    // 0x140d6cb0c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t710;
    *(uint8_t*)0x7fff001fed5e = t711;
    *(uint8_t*)0x7fff001fed5d = t712;
    *(uint8_t*)0x7fff001fed5c = t713;
    *(uint8_t*)0x7fff001fed5b = t714;
    *(uint8_t*)0x7fff001fed5a = t715;
    *(uint8_t*)0x7fff001fed59 = t716;
    *(uint64_t*)0x7fff001fed58 = v3289;

    // 0x140d6cb1b: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3302;

    // 0x140d6cb2a: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3315;

    // 0x140d6cb39: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t717;
    *(uint8_t*)0x7fff001fed0e = t718;
    *(uint8_t*)0x7fff001fed0d = t719;
    *(uint8_t*)0x7fff001fed0c = t720;
    *(uint8_t*)0x7fff001fed0b = t721;
    *(uint8_t*)0x7fff001fed0a = t722;
    *(uint8_t*)0x7fff001fed09 = t723;
    *(uint64_t*)0x7fff001fed08 = v3328;

    // 0x140d6cb48: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t724;
    *(uint8_t*)0x7fff001fecfe = t725;
    *(uint8_t*)0x7fff001fecfd = t726;
    *(uint8_t*)0x7fff001fecfc = t727;
    *(uint8_t*)0x7fff001fecfb = t728;
    *(uint8_t*)0x7fff001fecfa = t729;
    *(uint8_t*)0x7fff001fecf9 = t730;
    *(uint64_t*)0x7fff001fecf8 = v3341;

    // 0x140d6cb57: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t731;
    *(uint8_t*)0x7fff001fedfe = t732;
    *(uint8_t*)0x7fff001fedfd = t733;
    *(uint8_t*)0x7fff001fedfc = t734;
    *(uint8_t*)0x7fff001fedfb = t735;
    *(uint8_t*)0x7fff001fedfa = t736;
    *(uint8_t*)0x7fff001fedf9 = t737;
    *(uint64_t*)0x7fff001fedf8 = v3354;

    // 0x140d6cb63: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t738;
    *(uint8_t*)0x7fff001fecee = t739;
    *(uint8_t*)0x7fff001feced = t740;
    *(uint8_t*)0x7fff001fecec = t741;
    *(uint8_t*)0x7fff001feceb = t742;
    *(uint8_t*)0x7fff001fecea = t743;
    *(uint8_t*)0x7fff001fece9 = t744;
    *(uint64_t*)0x7fff001fece8 = v3367;

    // 0x140d6cb72: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x5e;
    *(uint8_t*)0x7fff001fed22 = 0x29;
    *(uint8_t*)0x7fff001fed21 = 0xb;
    *(uint64_t*)0x7fff001fed20 = v3380;

    // 0x140d6cb81: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3393;

    // 0x140d6cb8f: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint64_t*)0x60 = v3109;

    // 0x140d6cb93: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3109;

    // 0x140d6cba1: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3179;

    // 0x140d6cbba: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3468;

    // 0x140d6cbef: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140d6cc0d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3564;

    // 0x140d6cc1c: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x140d6cc27: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3595;

    // 0x140d6cc72: lea edi, [r14 + rsi]
    *(bytes<0>*)<sym> = t745;

    // 0x140d6cc7b: and edi, eax
    *(bytes<0>*)<sym> = t746;

    // 0x140d6cc80: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t747;
    *(uint8_t*)0x7fff001fed7e = t748;
    *(uint8_t*)0x7fff001fed7d = t749;
    *(uint8_t*)0x7fff001fed7c = t750;
    *(uint8_t*)0x7fff001fed7b = t751;
    *(uint8_t*)0x7fff001fed7a = t752;
    *(uint8_t*)0x7fff001fed79 = t753;
    *(uint64_t*)0x7fff001fed78 = v2911;

    // 0x140d6cc8d: cmp edi, esi
    *(bytes<0>*)<sym> = t754;

    // 0x140d6cc92: add r8d, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x140d6cca9: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t756;

    // 0x140d6ccb4: and r9d, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x140d6ccb7: add r9d, esi
    *(bytes<0>*)<sym> = t758;

    // 0x140d6ccd8: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x68035dd14faf7347;

    // 0x140d6cceb: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x68035dd14faf7348;

    // 0x140d6ccf4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3857;

    // 0x140d6ccfc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3872;

    // 0x140d6cd7b: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x140d6cdf0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3988;

    // 0x140d6ce23: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4132;

    // 0x140d6ce40: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t759;
    *(uint8_t*)0x7fff001fedf6 = t760;
    *(uint8_t*)0x7fff001fedf5 = t761;
    *(uint8_t*)0x7fff001fedf4 = t762;
    *(uint8_t*)0x7fff001fedf3 = t763;
    *(uint8_t*)0x7fff001fedf2 = t764;
    *(uint8_t*)0x7fff001fedf1 = t765;
    *(uint64_t*)0x7fff001fedf0 = v4245;

    // 0x140d6ce82: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d6ce8f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4350;

    // 0x140d6cfa6: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v3999;

    // 0x140d6cfd8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4738;

    // 0x140d6d007: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t766;
    *(uint8_t*)0x7fff001fedde = t767;
    *(uint8_t*)0x7fff001feddd = t768;
    *(uint8_t*)0x7fff001feddc = t769;
    *(uint8_t*)0x7fff001feddb = t770;
    *(uint8_t*)0x7fff001fedda = t771;
    *(uint8_t*)0x7fff001fedd9 = t772;
    *(uint64_t*)0x7fff001fedd8 = v4794;

    // 0x140d6d04b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4873;

    // 0x140d6d11d: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t773;
    *(uint8_t*)0x7fff001fed2e = t774;
    *(uint8_t*)0x7fff001fed2d = t775;
    *(uint8_t*)0x7fff001fed2c = t776;
    *(uint8_t*)0x7fff001fed2b = t777;
    *(uint8_t*)0x7fff001fed2a = t778;
    *(uint8_t*)0x7fff001fed29 = t779;
    *(uint64_t*)0x7fff001fed28 = v5111;

    // 0x140d6d13e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5155;

    // 0x140d6d17c: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001fed60 = v5212;

    // 0x140d6d196: cmp r12, rax
    *(bytes<0>*)<sym> = t780;

    // 0x140d6d1c8: and r11d, edi
    *(bytes<0>*)<sym> = t781;

    // 0x140d6d1cb: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t782;
    *(uint8_t*)0x7fff001fedf6 = t783;
    *(uint8_t*)0x7fff001fedf5 = t784;
    *(uint8_t*)0x7fff001fedf4 = t785;
    *(uint8_t*)0x7fff001fedf3 = t786;
    *(uint8_t*)0x7fff001fedf2 = t787;
    *(uint8_t*)0x7fff001fedf1 = t788;
    *(uint64_t*)0x7fff001fedf0 = v5307;

    // 0x140d6d20c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5393;

    // 0x140d6d22e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1bf2be9cc837a3f2;

    // 0x140d6d268: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed60 = v5488;

    // 0x140d6d280: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfe0bfe3ed9c59561;

    // 0x140d6d2bf: mov dword ptr [rcx + r8], ebx
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x20;
    *(uint8_t*)0x74 = 0x2;
    *(uint32_t*)0x74 = 0x2002;

    // 0x140d6d2d9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x84219f8e6b10a3a1;

    // 0x140d6d40a: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5974;

    // 0x140d6d49d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6145;

    // 0x140d6d505: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6265;

    // 0x140d6d523: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6305;

    // 0x140d6d5a8: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v6457;

    // 0x140d6d5f6: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v6554;

    // 0x140d6d66d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t789;
    *(uint8_t*)0x7fff001fee16 = t790;
    *(uint8_t*)0x7fff001fee15 = t791;
    *(uint8_t*)0x7fff001fee14 = t792;
    *(uint8_t*)0x7fff001fee13 = t793;
    *(uint8_t*)0x7fff001fee12 = t794;
    *(uint8_t*)0x7fff001fee11 = t795;
    *(uint64_t*)0x7fff001fee10 = v6698;

    // 0x140d6d6a7: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5918;

    // 0x140d6d6d5: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6648;

    // 0x140d6d6dc: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6853;

    // 0x140d6d6e0: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v6404;

    // 0x140d6d6f1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6882;

    // 0x140d6d70a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t796;
    *(uint8_t*)0x7fff001fed76 = t797;
    *(uint8_t*)0x7fff001fed75 = t798;
    *(uint8_t*)0x7fff001fed74 = t799;
    *(uint8_t*)0x7fff001fed73 = t800;
    *(uint8_t*)0x7fff001fed72 = t801;
    *(uint8_t*)0x7fff001fed71 = t802;
    *(uint64_t*)0x7fff001fed70 = v6934;

    // 0x140d6d738: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6354;

    // 0x140d6d74d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t803;
    *(uint8_t*)0x7fff001fed6e = t804;
    *(uint8_t*)0x7fff001fed6d = t805;
    *(uint8_t*)0x7fff001fed6c = t806;
    *(uint8_t*)0x7fff001fed6b = t807;
    *(uint8_t*)0x7fff001fed6a = t808;
    *(uint8_t*)0x7fff001fed69 = t809;
    *(uint64_t*)0x7fff001fed68 = v7040;

    // 0x140d6d7a0: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v6616;

    // 0x140d6d7ae: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t810;
    *(uint8_t*)0x7fff001fed7e = t811;
    *(uint8_t*)0x7fff001fed7d = t812;
    *(uint8_t*)0x7fff001fed7c = t813;
    *(uint8_t*)0x7fff001fed7b = t814;
    *(uint8_t*)0x7fff001fed7a = t815;
    *(uint8_t*)0x7fff001fed79 = t816;
    *(uint64_t*)0x7fff001fed78 = v7200;

    // 0x140d6d7d8: mov eax, r11d
    *(bytes<0>*)<sym> = t817;

    // 0x140d6d7db: and eax, 0xa8fa23
    *(bytes<0>*)<sym> = t818;

    // 0x140d6d7e0: add eax, eax
    *(bytes<0>*)<sym> = t819;

    // 0x140d6d7e7: lea edi, [r11 + rdx]
    *(bytes<0>*)<sym> = t820;

    // 0x140d6d7f0: and edi, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x140d6d7f2: neg eax
    *(bytes<0>*)<sym> = t822;

    // 0x140d6d7f4: lea esi, [r11 + rax]
    *(bytes<0>*)<sym> = t823;

    // 0x140d6d7f8: add esi, 0x2a8fa23
    *(bytes<0>*)<sym> = t824;

    // 0x140d6d7fe: and esi, ecx
    *(bytes<0>*)<sym> = t825;

    // 0x140d6d814: and r14d, 0x4955c7
    *(bytes<0>*)<sym> = t826;

    // 0x140d6d81d: cmp edi, edx
    *(bytes<0>*)<sym> = t827;

    // 0x140d6d825: cmp esi, edi
    *(bytes<0>*)<sym> = t828;

    // 0x140d6d82b: add r8d, ebx
    *(bytes<0>*)<sym> = t829;

    // 0x140d6d833: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t830;

    // 0x140d6d839: and edi, r10d
    *(bytes<0>*)<sym> = t831;

    // 0x140d6d83c: sub edx, r14d
    *(bytes<0>*)<sym> = t832;

    // 0x140d6d83f: sub edx, r15d
    *(bytes<0>*)<sym> = t833;

    // 0x140d6d842: and r10d, edx
    *(bytes<0>*)<sym> = t834;

    // 0x140d6d85a: and edx, 0xc74
    *(bytes<0>*)<sym> = t835;

    // 0x140d6d862: cmp edi, eax
    *(bytes<0>*)<sym> = t836;

    // 0x140d6d869: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t837;

    // 0x140d6d873: and eax, ebx
    *(bytes<0>*)<sym> = t838;

    // 0x140d6d875: or eax, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x140d6d879: cmp r10d, edi
    *(bytes<0>*)<sym> = t840;

    // 0x140d6d881: add r14d, r15d
    *(bytes<0>*)<sym> = t841;

    // 0x140d6d888: and edi, r15d
    *(bytes<0>*)<sym> = t842;

    // 0x140d6d88b: or edi, ecx
    *(bytes<0>*)<sym> = t843;

    // 0x140d6d88d: or edi, edx
    *(bytes<0>*)<sym> = t844;

    // 0x140d6d88f: add eax, r9d
    *(bytes<0>*)<sym> = t845;

    // 0x140d6d892: sub eax, edi
    *(bytes<0>*)<sym> = t846;

    // 0x140d6d8a1: add eax, 0xe3a
    *(bytes<0>*)<sym> = t847;

    // 0x140d6d94d: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t848;
    *(uint8_t*)0x7fff001fee46 = t849;
    *(uint8_t*)0x7fff001fee45 = t850;
    *(uint8_t*)0x7fff001fee44 = t851;
    *(uint8_t*)0x7fff001fee43 = t852;
    *(uint8_t*)0x7fff001fee42 = t853;
    *(uint8_t*)0x7fff001fee41 = t854;
    *(uint64_t*)0x7fff001fee40 = v7779;

    // 0x140d6d957: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t855;
    *(uint8_t*)0x7fff001fee4e = t856;
    *(uint8_t*)0x7fff001fee4d = t857;
    *(uint8_t*)0x7fff001fee4c = t858;
    *(uint8_t*)0x7fff001fee4b = t859;
    *(uint8_t*)0x7fff001fee4a = t860;
    *(uint8_t*)0x7fff001fee49 = t861;
    *(uint64_t*)0x7fff001fee48 = v7792;

    // 0x140d6d962: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t862;
    *(uint8_t*)0x7fff001fee76 = t863;
    *(uint8_t*)0x7fff001fee75 = t864;
    *(uint8_t*)0x7fff001fee74 = t865;
    *(uint8_t*)0x7fff001fee73 = t866;
    *(uint8_t*)0x7fff001fee72 = t867;
    *(uint8_t*)0x7fff001fee71 = t868;
    *(uint64_t*)0x7fff001fee70 = v7805;

    // 0x140d6d96d: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t869;
    *(uint8_t*)0x7fff001fee96 = t870;
    *(uint8_t*)0x7fff001fee95 = t871;
    *(uint8_t*)0x7fff001fee94 = t872;
    *(uint8_t*)0x7fff001fee93 = t873;
    *(uint8_t*)0x7fff001fee92 = t874;
    *(uint8_t*)0x7fff001fee91 = t875;
    *(uint64_t*)0x7fff001fee90 = v7818;

    // 0x140d6d971: mov qword ptr [rbx + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7231;

    // 0x140d6d978: mov qword ptr [rbx + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t876;
    *(uint8_t*)0x7fff001fef2e = t877;
    *(uint8_t*)0x7fff001fef2d = t878;
    *(uint8_t*)0x7fff001fef2c = t879;
    *(uint8_t*)0x7fff001fef2b = t880;
    *(uint8_t*)0x7fff001fef2a = t881;
    *(uint8_t*)0x7fff001fef29 = t882;
    *(uint64_t*)0x7fff001fef28 = v7685;

    // 0x140d6d97f: mov qword ptr [rbx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7716;

    // 0x140d6d99c: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7893;

    // 0x140d6da0d: and r11d, 0x68a5d85
    *(bytes<0>*)<sym> = t883;

    // 0x140d6da14: cmp rsi, rdx
    *(bytes<0>*)<sym> = t884;

    // 0x140d6da17: adc eax, 0
    *(bytes<0>*)<sym> = t885;

    // 0x140d6da1d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t886;

    // 0x140d6da20: sbb eax, r11d
    *(bytes<0>*)<sym> = t887;

    // 0x140d6da23: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t888;
    *(uint8_t*)0x7fff001fef66 = t889;
    *(uint8_t*)0x7fff001fef65 = t890;
    *(uint8_t*)0x7fff001fef64 = t891;
    *(uint8_t*)0x7fff001fef63 = t892;
    *(uint8_t*)0x7fff001fef62 = t893;
    *(uint8_t*)0x7fff001fef61 = t894;
    *(uint64_t*)0x7fff001fef60 = v7957;

    // 0x140d6da2a: add eax, 0x7452ec2
    *(bytes<0>*)<sym> = t895;

    // 0x140d6da58: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t896;
    *(uint8_t*)0x7fff001fefb6 = t897;
    *(uint8_t*)0x7fff001fefb5 = t898;
    *(uint8_t*)0x7fff001fefb4 = t899;
    *(uint8_t*)0x7fff001fefb3 = t900;
    *(uint8_t*)0x7fff001fefb2 = t901;
    *(uint8_t*)0x7fff001fefb1 = t902;
    *(uint64_t*)0x7fff001fefb0 = v8141;

    // 0x140d6db0a: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t903;
    *(uint8_t*)0x7fff001fefde = t904;
    *(uint8_t*)0x7fff001fefdd = t905;
    *(uint8_t*)0x7fff001fefdb = t906;
    *(uint8_t*)0x7fff001fefda = t907;
    *(uint8_t*)0x7fff001fefd9 = t908;
    *(uint64_t*)0x7fff001fefd8 = v8319;

    // 0x140d6db9a: mov qword ptr [rbx + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8470;

    // 0x140d6dbea: mov qword ptr [rbx + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t909;
    *(uint8_t*)0x7fff001fefee = t910;
    *(uint8_t*)0x7fff001fefed = t911;
    *(uint8_t*)0x7fff001fefeb = t912;
    *(uint8_t*)0x7fff001fefea = t913;
    *(uint8_t*)0x7fff001fefe9 = t914;
    *(uint64_t*)0x7fff001fefe8 = v8557;

    // 0x140d6dc2c: mov qword ptr [rbx + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8632;

    // 0x141086786: push rbp
    *(uint8_t*)0x7fff001fee37 = t915;
    *(uint8_t*)0x7fff001fee36 = t916;
    *(uint8_t*)0x7fff001fee35 = t917;
    *(uint8_t*)0x7fff001fee34 = t918;
    *(uint8_t*)0x7fff001fee33 = t919;
    *(uint8_t*)0x7fff001fee32 = t920;
    *(uint8_t*)0x7fff001fee31 = t921;
    *(uint64_t*)0x7fff001fee30 = v8873;

    // 0x1410867c2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xda380ec42da1b2a4;

    // 0x141086807: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8995;

    // 0x14108682c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v8900;

    // 0x141086839: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9064;

    // 0x141086854: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xcc;
    *(uint8_t*)0x7fff001fed4e = 0xb7;
    *(uint8_t*)0x7fff001fed4d = 0xf3;
    *(uint8_t*)0x7fff001fed4c = 0x42;
    *(uint8_t*)0x7fff001fed4b = 0xaa;
    *(uint8_t*)0x7fff001fed4a = 0xcf;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v9105;

    // 0x141086878: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v9143;

    // 0x1410869a7: cmp r10, rcx
    *(bytes<0>*)<sym> = t922;

    // 0x1410869b2: and ecx, edi
    *(bytes<0>*)<sym> = t923;

    // 0x1410869b7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t924;
    *(uint8_t*)0x7fff001fed46 = t925;
    *(uint8_t*)0x7fff001fed45 = t926;
    *(uint8_t*)0x7fff001fed44 = t927;
    *(uint8_t*)0x7fff001fed43 = t928;
    *(uint8_t*)0x7fff001fed42 = t929;
    *(uint8_t*)0x7fff001fed41 = t930;
    *(uint64_t*)0x7fff001fed40 = v9508;

    // 0x141086a7f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9738;

    // 0x141086a9a: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t931;
    *(uint8_t*)0x7fff001fed6e = t932;
    *(uint8_t*)0x7fff001fed6d = t933;
    *(uint8_t*)0x7fff001fed6c = t934;
    *(uint8_t*)0x7fff001fed6b = t935;
    *(uint8_t*)0x7fff001fed6a = t936;
    *(uint8_t*)0x7fff001fed69 = t937;
    *(uint64_t*)0x7fff001fed68 = v9641;

    // 0x141086acf: cmp r10, rcx
    *(bytes<0>*)<sym> = t938;

    // 0x141086ae5: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9856;

    // 0x141086b18: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t939;
    *(uint8_t*)0x7fff001fed5e = t940;
    *(uint8_t*)0x7fff001fed5d = t941;
    *(uint8_t*)0x7fff001fed5c = t942;
    *(uint8_t*)0x7fff001fed5b = t943;
    *(uint8_t*)0x7fff001fed5a = t944;
    *(uint8_t*)0x7fff001fed59 = t945;
    *(uint64_t*)0x7fff001fed58 = v9927;

    // 0x141086c29: cmp r9, rax
    *(bytes<0>*)<sym> = t946;

    // 0x141086c3c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10256;

    // 0x141086c6f: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t947;
    *(uint8_t*)0x7fff001fed66 = t948;
    *(uint8_t*)0x7fff001fed65 = t949;
    *(uint8_t*)0x7fff001fed64 = t950;
    *(uint8_t*)0x7fff001fed63 = t951;
    *(uint8_t*)0x7fff001fed62 = t952;
    *(uint8_t*)0x7fff001fed61 = t953;
    *(uint64_t*)0x7fff001fed60 = v10327;

    // 0x141086c9d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa678ecbb4fc4d9cd;

    // 0x141086ca0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141086cae: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa678ecbb4fc4d9ce;

    // 0x141086cb1: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v8904;

    // 0x141086d61: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t954;
    *(uint8_t*)0x7fff001fedbe = t955;
    *(uint8_t*)0x7fff001fedbd = t956;
    *(uint8_t*)0x7fff001fedbc = t957;
    *(uint8_t*)0x7fff001fedbb = t958;
    *(uint8_t*)0x7fff001fedba = t959;
    *(uint8_t*)0x7fff001fedb9 = t960;
    *(uint64_t*)0x7fff001fedb8 = v10345;

    // 0x141086d65: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10377;

    // 0x141086d6d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t961;
    *(uint8_t*)0x7fff001fee1e = t962;
    *(uint8_t*)0x7fff001fee1d = t963;
    *(uint8_t*)0x7fff001fee1c = t964;
    *(uint8_t*)0x7fff001fee1b = t965;
    *(uint8_t*)0x7fff001fee1a = t966;
    *(uint8_t*)0x7fff001fee19 = t967;
    *(uint64_t*)0x7fff001fee18 = v10632;

    // 0x141086d81: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10655;

    // 0x141086d8c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10668;

    // 0x141086d93: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t968;
    *(uint8_t*)0x7fff001fed76 = t969;
    *(uint8_t*)0x7fff001fed75 = t970;
    *(uint8_t*)0x7fff001fed74 = t971;
    *(uint8_t*)0x7fff001fed73 = t972;
    *(uint8_t*)0x7fff001fed72 = t973;
    *(uint8_t*)0x7fff001fed71 = t974;
    *(uint64_t*)0x7fff001fed70 = v10685;

    // 0x141086ddb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t975;
    *(uint8_t*)0x7fff001fed7e = t976;
    *(uint8_t*)0x7fff001fed7d = t977;
    *(uint8_t*)0x7fff001fed7c = t978;
    *(uint8_t*)0x7fff001fed7b = t979;
    *(uint8_t*)0x7fff001fed7a = t980;
    *(uint8_t*)0x7fff001fed79 = t981;
    *(uint64_t*)0x7fff001fed78 = v10772;

    // 0x141086df3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10796;

    // 0x141086efb: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t982;
    *(uint8_t*)0x7fff001fed86 = t983;
    *(uint8_t*)0x7fff001fed85 = t984;
    *(uint8_t*)0x7fff001fed84 = t985;
    *(uint8_t*)0x7fff001fed83 = t986;
    *(uint8_t*)0x7fff001fed82 = t987;
    *(uint8_t*)0x7fff001fed81 = t988;
    *(uint64_t*)0x7fff001fed80 = v9969;

    // 0x141086f31: cmp r9, rcx
    *(bytes<0>*)<sym> = t989;

    // 0x141086f38: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t990;
    *(uint8_t*)0x7fff001feda6 = t991;
    *(uint8_t*)0x7fff001feda5 = t992;
    *(uint8_t*)0x7fff001feda4 = t993;
    *(uint8_t*)0x7fff001feda3 = t994;
    *(uint8_t*)0x7fff001feda2 = t995;
    *(uint8_t*)0x7fff001feda1 = t996;
    *(uint64_t*)0x7fff001feda0 = v11194;

    // 0x141086f49: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t997;
    *(uint8_t*)0x7fff001fedde = t998;
    *(uint8_t*)0x7fff001feddd = t999;
    *(uint8_t*)0x7fff001feddc = t1000;
    *(uint8_t*)0x7fff001feddb = t1001;
    *(uint8_t*)0x7fff001fedda = t1002;
    *(uint8_t*)0x7fff001fedd9 = t1003;
    *(uint64_t*)0x7fff001fedd8 = v11209;

    // 0x141086f5a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1004;
    *(uint8_t*)0x7fff001fedb6 = t1005;
    *(uint8_t*)0x7fff001fedb5 = t1006;
    *(uint8_t*)0x7fff001fedb4 = t1007;
    *(uint8_t*)0x7fff001fedb3 = t1008;
    *(uint8_t*)0x7fff001fedb2 = t1009;
    *(uint8_t*)0x7fff001fedb1 = t1010;
    *(uint64_t*)0x7fff001fedb0 = v11224;

    // 0x141086f66: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11237;

    // 0x141086f7f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t1011;
    *(uint8_t*)0x7fff001fed96 = t1012;
    *(uint8_t*)0x7fff001fed95 = t1013;
    *(uint8_t*)0x7fff001fed94 = t1014;
    *(uint8_t*)0x7fff001fed93 = t1015;
    *(uint8_t*)0x7fff001fed92 = t1016;
    *(uint8_t*)0x7fff001fed91 = t1017;
    *(uint64_t*)0x7fff001fed90 = v11254;

    // 0x141086f94: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6b;
    *(uint8_t*)0x7fff001fed8e = 0xfc;
    *(uint8_t*)0x7fff001fed8d = 0x4c;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0x92;
    *(uint8_t*)0x7fff001fed8a = 0x18;
    *(uint8_t*)0x7fff001fed89 = 0xc5;
    *(uint64_t*)0x7fff001fed88 = v11269;

    // 0x141086fbf: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11292;

    // 0x141087042: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11311;

    // 0x14108704d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1018;
    *(uint8_t*)0x7fff001fee26 = t1019;
    *(uint8_t*)0x7fff001fee25 = t1020;
    *(uint8_t*)0x7fff001fee24 = t1021;
    *(uint8_t*)0x7fff001fee23 = t1022;
    *(uint8_t*)0x7fff001fee22 = t1023;
    *(uint8_t*)0x7fff001fee21 = t1024;
    *(uint64_t*)0x7fff001fee20 = v11475;

    // 0x14108706e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11534;

    // 0x14108708c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11586;

    // 0x1410870c3: cmp rax, r11
    *(bytes<0>*)<sym> = t1025;

    // 0x1410870c6: adc edi, 0
    *(bytes<0>*)<sym> = t1026;

    // 0x1410870e1: mov qword ptr [r11 + rdx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11679;

    // 0x14108711c: or eax, r14d
    *(bytes<0>*)<sym> = t1027;

    // 0x14108711f: cmp r11, rdx
    *(bytes<0>*)<sym> = v11756;

    // 0x141087122: adc esi, r14d
    *(bytes<0>*)<sym> = t1028;

    // 0x141087128: cmp r11, rdi
    *(bytes<0>*)<sym> = v11756;

    // 0x14108712b: sbb esi, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x14108716e: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t1030;
    *(uint8_t*)0x7fff001fee46 = t1031;
    *(uint8_t*)0x7fff001fee45 = t1032;
    *(uint8_t*)0x7fff001fee44 = t1033;
    *(uint8_t*)0x7fff001fee43 = t1034;
    *(uint8_t*)0x7fff001fee42 = t1035;
    *(uint8_t*)0x7fff001fee41 = t1036;
    *(uint64_t*)0x7fff001fee40 = v11900;

    // 0x141087176: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11913;

    // 0x14108717a: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1037;
    *(uint8_t*)0x7fff001fee76 = t1038;
    *(uint8_t*)0x7fff001fee75 = t1039;
    *(uint8_t*)0x7fff001fee74 = t1040;
    *(uint8_t*)0x7fff001fee73 = t1041;
    *(uint8_t*)0x7fff001fee72 = t1042;
    *(uint8_t*)0x7fff001fee71 = t1043;
    *(uint64_t*)0x7fff001fee70 = v11621;

    // 0x14108717e: mov qword ptr [r13 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t1044;
    *(uint8_t*)0x7fff001fee96 = t1045;
    *(uint8_t*)0x7fff001fee95 = t1046;
    *(uint8_t*)0x7fff001fee94 = t1047;
    *(uint8_t*)0x7fff001fee93 = t1048;
    *(uint8_t*)0x7fff001fee92 = t1049;
    *(uint8_t*)0x7fff001fee91 = t1050;
    *(uint64_t*)0x7fff001fee90 = v11718;

    // 0x141087182: mov qword ptr [r13 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t1051;
    *(uint8_t*)0x7fff001fef2e = t1052;
    *(uint8_t*)0x7fff001fef2d = t1053;
    *(uint8_t*)0x7fff001fef2c = t1054;
    *(uint8_t*)0x7fff001fef2b = t1055;
    *(uint8_t*)0x7fff001fef2a = t1056;
    *(uint8_t*)0x7fff001fef29 = t1057;
    *(uint64_t*)0x7fff001fef28 = v11870;

    // 0x141087191: movzx eax, al
    *(bytes<0>*)<sym> = t1058;
    *(bytes<0>*)<sym> = t1059;

    // 0x1410871a1: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1060;
    *(uint8_t*)0x7fff001fef36 = t1061;
    *(uint8_t*)0x7fff001fef35 = t1062;
    *(uint8_t*)0x7fff001fef34 = t1063;
    *(uint8_t*)0x7fff001fef33 = t1064;
    *(uint8_t*)0x7fff001fef32 = t1065;
    *(uint8_t*)0x7fff001fef31 = t1066;
    *(uint64_t*)0x7fff001fef30 = v11992;

    // 0x1410871b2: mov qword ptr [r13 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t1067;
    *(uint8_t*)0x7fff001fef96 = t1068;
    *(uint8_t*)0x7fff001fef95 = t1069;
    *(uint8_t*)0x7fff001fef94 = t1070;
    *(uint8_t*)0x7fff001fef93 = t1071;
    *(uint8_t*)0x7fff001fef92 = t1072;
    *(uint8_t*)0x7fff001fef91 = t1073;
    *(uint64_t*)0x7fff001fef90 = v12023;

    // 0x1410871f1: cmp rsi, rax
    *(bytes<0>*)<sym> = t1074;

    // 0x1410871f4: adc edx, 0
    *(bytes<0>*)<sym> = t1075;

    // 0x1410871f7: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12066;

    // 0x141087293: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1076;
    *(uint8_t*)0x7fff001fefde = t1077;
    *(uint8_t*)0x7fff001fefdd = t1078;
    *(uint8_t*)0x7fff001fefdb = t1079;
    *(uint8_t*)0x7fff001fefda = t1080;
    *(uint8_t*)0x7fff001fefd9 = t1081;
    *(uint64_t*)0x7fff001fefd8 = v12288;

    // 0x1410872b5: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t1082;
    *(uint8_t*)0x7fff001fefe6 = t1083;
    *(uint8_t*)0x7fff001fefe5 = t1084;
    *(uint8_t*)0x7fff001fefe3 = t1085;
    *(uint8_t*)0x7fff001fefe2 = t1086;
    *(uint8_t*)0x7fff001fefe1 = t1087;
    *(uint64_t*)0x7fff001fefe0 = v12331;

    // 0x1410872d7: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t1088;
    *(uint8_t*)0x7fff001fefee = t1089;
    *(uint8_t*)0x7fff001fefed = t1090;
    *(uint8_t*)0x7fff001fefeb = t1091;
    *(uint8_t*)0x7fff001fefea = t1092;
    *(uint8_t*)0x7fff001fefe9 = t1093;
    *(uint64_t*)0x7fff001fefe8 = v12366;

    // 0x14108732d: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1094;
    *(uint8_t*)0x7fff001feff6 = t1095;
    *(uint8_t*)0x7fff001feff5 = t1096;
    *(uint8_t*)0x7fff001feff4 = t1097;
    *(uint8_t*)0x7fff001feff3 = t1098;
    *(uint8_t*)0x7fff001feff2 = t1099;
    *(uint8_t*)0x7fff001feff1 = t1100;
    *(uint64_t*)0x7fff001feff0 = v12467;

    // 0x1403bb930: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb935;

    // 0x1403bb93d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb941;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1101;
    *(uint8_t*)0x7fff001feff6 = t1102;
    *(uint8_t*)0x7fff001feff5 = t1103;
    *(uint8_t*)0x7fff001feff4 = t1104;
    *(uint8_t*)0x7fff001feff3 = t1105;
    *(uint8_t*)0x7fff001feff2 = t1106;
    *(uint8_t*)0x7fff001feff1 = t1107;
    *(uint64_t*)0x7fff001feff0 = v12730;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1108;
    *(uint8_t*)0x7fff001fefee = t1109;
    *(uint8_t*)0x7fff001fefed = t1110;
    *(uint8_t*)0x7fff001fefeb = t1111;
    *(uint8_t*)0x7fff001fefea = t1112;
    *(uint8_t*)0x7fff001fefe9 = t1113;
    *(uint64_t*)0x7fff001fefe8 = v12738;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1114;
    *(uint8_t*)0x7fff001fefe6 = t1115;
    *(uint8_t*)0x7fff001fefe5 = t1116;
    *(uint8_t*)0x7fff001fefe3 = t1117;
    *(uint8_t*)0x7fff001fefe2 = t1118;
    *(uint8_t*)0x7fff001fefe1 = t1119;
    *(uint64_t*)0x7fff001fefe0 = v12770;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1120;
    *(uint8_t*)0x7fff001fefde = t1121;
    *(uint8_t*)0x7fff001fefdd = t1122;
    *(uint8_t*)0x7fff001fefdb = t1123;
    *(uint8_t*)0x7fff001fefda = t1124;
    *(uint8_t*)0x7fff001fefd9 = t1125;
    *(uint64_t*)0x7fff001fefd8 = v12768;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;
```
