# Devirtualized pseudocode — chain driver_140471413

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140471413` |
| seed | `0x6707a7158e0f444f` |
| insns_emulated | `4000` |
| expected_insns | `2010` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1429e264d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3505 |
| raw mem_writes | 4002 |
| stmts after lifting | 7507 |
| constant-only writes before fold | 5127 |
| constant-only writes after fold  | 5127 |
| byte-stores coalesced | 439 |
| stmts killed by DCE | 3945 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x1c
   rcx = 0x1a0
   rdx = 0x0
   r12 = 0x1
   r13 = 0x7fff001feb10
   rsp = 0x7fff001feab0
   rip = 0x1429e2650
```

## CSE common sub-expressions

```
    t1 = (v2838 + v2792)
    t2 = (v2840 + v2831)
    t3 = (v2848 >> 0x3f)
    t4 = (v2863 >> 0x3f)
    t5 = zext<?>(v2872)
    t6 = concat(extract<63:8>(v2873), (extract<7:0>(v2865) ^ 0x4f))
    t7 = zext<?>(v2882)
    t8 = concat(extract<63:8>(v2883), (extract<7:0>(v2865) ^ extract<7:0>(v2856)))
    t9 = concat(extract<63:8>(v2883), ((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)))
   t10 = concat(extract<63:8>(v2883), (((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856)))
   t11 = (v2908 ^ v2906)
   t12 = (v2910 * v2906)
   t13 = (v2921 >> 0x3c)
   t14 = (v2947 >> 0x1a)
   t15 = zext<?>(v2958)
   t16 = (v2951 >> (zext<64>(extract<7:0>(v2923)) & 0x3f))
   t17 = (v2961 ^ v2917)
   t18 = (v2968 * v2906)
   t19 = (v2981 ^ v2979)
   t20 = (v2983 * v2979)
   t21 = (v2994 >> 0x3c)
   t22 = (v3003 >> 0x1a)
   t23 = zext<?>(v3014)
   t24 = (v3007 >> (zext<64>(extract<7:0>(v2996)) & 0x3f))
   t25 = (v3017 ^ v2990)
   t26 = (v3024 * v2979)
   t27 = (v3031 ^ v2975)
   t28 = (v3042 ^ v3035)
   t29 = (v3053 ^ v3051)
   t30 = (v3055 * v3051)
   t31 = (v3066 >> 0x3c)
   t32 = (v3075 >> 0x1a)
   t33 = zext<?>(v3090)
   t34 = (v3083 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t35 = (v3093 ^ v3062)
   t36 = (v3100 * v3051)
   t37 = (v3107 ^ v2975)
   t38 = (v3118 ^ v3111)
   t39 = (v2792 ^ v3127)
   t40 = (v3129 * v3127)
   t41 = (v3140 >> 0x3c)
   t42 = (v3149 >> 0x1a)
   t43 = zext<?>(v3162)
   t44 = (v3153 >> (zext<64>(extract<7:0>(v3142)) & 0x3f))
   t45 = (v3120 | v3044)
   t46 = (v3165 ^ v3136)
   t47 = (v3181 * v3127)
   t48 = (v3198 ^ v2975)
   t49 = (v3221 ^ v3214)
   t50 = concat(extract<63:8>(v2883), ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856))))
   t51 = (v3223 | v3172)
   t52 = concat(extract<63:8>(v3234), ((v3239 == 0) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v3234), (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856)))))
   t54 = concat(extract<63:8>(v2865), (extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856))))))
   t55 = concat(extract<63:8>(v2865), ((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0x4f)))
   t56 = concat(extract<63:8>(v2865), (((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0x4f)) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856))))))
   t57 = zext<?>(v3272)
   t58 = (v3230 * v3273)
   t59 = (v3374 - v3275)
   t60 = (v3390 + v3275)
   t61 = (v3398 + v3424)
   t62 = (v3466 * v3279)
   t63 = (v3474 - v3495)
   t64 = (v3511 + v3495)
   t65 = (v3530 + v3507)
   t66 = (v3671 * v3482)
   t67 = (v3701 + v3709)
   t68 = (v4506 ^ v4502)
   t69 = (v4508 * v4502)
   t70 = (v4519 >> 0x3c)
   t71 = (v4547 >> 0x3a)
   t72 = zext<?>(v4558)
   t73 = (v4551 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t74 = (v4561 ^ v4515)
   t75 = (v4568 * v4502)
   t76 = (v4581 ^ v4579)
   t77 = (v4585 * v4579)
   t78 = (v4596 >> 0x3c)
   t79 = (v4605 >> 0x3a)
   t80 = zext<?>(v4616)
   t81 = (v4609 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t82 = (v4619 ^ v4592)
   t83 = (v4626 * v4579)
   t84 = (v4633 ^ v4575)
   t85 = (v4644 ^ v4637)
   t86 = (v4655 ^ v4653)
   t87 = (v4659 * v4653)
   t88 = (v4670 >> 0x3c)
   t89 = (v4679 >> 0x3a)
   t90 = zext<?>(v4690)
   t91 = (v4683 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t92 = (v4693 ^ v4666)
   t93 = (v4700 * v4653)
   t94 = (v4707 ^ v4575)
   t95 = (v4718 ^ v4711)
   t96 = (v4720 | v4646)
   t97 = concat(extract<63:8>(v4646), ((v4772 == 1) ? 0x1 : 0x0))
   t98 = (v4789 ^ v4787)
   t99 = (v4791 * v4787)
  t100 = (v4802 >> 0x3c)
  t101 = (v4811 >> 0x3a)
  t102 = zext<?>(v4822)
  t103 = (v4815 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
  t104 = (v4825 ^ v4798)
  t105 = (v4832 * v4787)
  t106 = (v4839 ^ v4575)
  t107 = (v4859 ^ v4852)
  t108 = concat(0x0, ((v4873 == 1) ? 0x1 : 0x0))
  t109 = (v4894 ^ v4892)
  t110 = (v4896 * v4892)
  t111 = (v4907 >> 0x3c)
  t112 = (v4916 >> 0x3a)
  t113 = zext<?>(v4927)
  t114 = (v4920 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
  t115 = (v4930 ^ v4903)
  t116 = (v4957 * v4892)
  t117 = (v4964 ^ v4575)
  t118 = (v4991 + v4983)
  t119 = concat(extract<63:8>(v4903), 0x1a)
  t120 = zext<?>(v5029)
  t121 = zext<?>(v5085)
  t122 = zext<?>(v5181)
  t123 = zext<?>(v5277)
  t124 = (v5452 ^ v5448)
  t125 = (v5454 * v5448)
  t126 = (v5465 >> 0x3c)
  t127 = (v5493 >> 0x6)
  t128 = zext<?>(v5504)
  t129 = (v5497 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
  t130 = (v5507 ^ v5461)
  t131 = (v5523 ^ v5521)
  t132 = (v5527 * v5521)
  t133 = (v5538 >> 0x3c)
  t134 = (v5547 >> 0x6)
  t135 = zext<?>(v5558)
  t136 = (v5551 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
  t137 = (v5514 * v5448)
  t138 = (v5561 ^ v5534)
  t139 = (v5572 * v5521)
  t140 = (v5579 ^ v5568)
  t141 = (v5592 ^ v5590)
  t142 = (v5594 * v5590)
  t143 = (v5605 >> 0x3c)
  t144 = (v5614 >> 0x6)
  t145 = zext<?>(v5625)
  t146 = (v5618 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
  t147 = (v5635 ^ v5583)
  t148 = (v5628 ^ v5601)
  t149 = (v5644 * v5590)
  t150 = (v5651 ^ v5568)
  t151 = (v5662 ^ v5655)
  t152 = (v5664 | v5637)
  t153 = concat(0x0, ((v5704 == 1) ? 0x1 : 0x0))
  t154 = (v5717 ^ v5715)
  t155 = (v5719 * v5715)
  t156 = (v5730 >> 0x3c)
  t157 = (v5739 >> 0x6)
  t158 = zext<?>(v5750)
  t159 = (v5743 >> (zext<64>(extract<7:0>(v5732)) & 0x3f))
  t160 = (v5753 ^ v5726)
  t161 = (v5760 * v5715)
  t162 = (v5767 ^ v5568)
  t163 = concat(0x0, ((v5786 == 1) ? 0x1 : 0x0))
  t164 = (v5805 ^ v5803)
  t165 = (v5807 * v5803)
  t166 = (v5818 >> 0x3c)
  t167 = (v5827 >> 0x6)
  t168 = zext<?>(v5838)
  t169 = (v5831 >> (zext<64>(extract<7:0>(v5820)) & 0x3f))
  t170 = (v5841 ^ v5814)
  t171 = (v5848 * v5803)
  t172 = (v5855 ^ v5568)
  t173 = (v5911 + v5903)
  t174 = (v6028 - v6030)
  t175 = -(v6096)
  t176 = (v6146 - v6112)
  t177 = (v6177 + v6169)
  t178 = (v6239 - v6246)
  t179 = (v6256 + v6248)
  t180 = (v6272 - v6246)
  t181 = (v6295 + v6287)
  t182 = (v6378 & v6388)
  t183 = (v6406 >> 0x23)
  t184 = zext<?>(v6424)
  t185 = zext<?>(v6440)
  t186 = zext<?>(v6464)
  t187 = (v6465 << 0x23)
  t188 = (v6367 - v6480)
  t189 = (v6524 - v3592)
  t190 = (v6526 - v6003)
  t191 = (v6542 + v6534)
  t192 = (v6576 + v6495)
  t193 = (v6608 | v4767)
  t194 = concat(extract<63:8>(v6425), ((v6615 == 0) ? 0x1 : 0x0))
  t195 = concat(extract<63:8>(v6425), (((v6615 == 0) ? 0x1 : 0x0) | 0x1))
  t196 = concat(extract<63:8>(v6425), ((((v6615 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1))
  t197 = zext<?>(v6634)
  t198 = (v6646 * v6544)
  t199 = (v6653 + v6020)
  t200 = (v6676 - v6495)
  t201 = (v6686 + v6495)
  t202 = (v6751 - v6744)
  t203 = (v6761 + v6753)
  t204 = concat(extract<63:8>(v6771), ~(v3271))
  t205 = concat(0x0, (0x1 | ~(v3271)))
  t206 = zext<?>(v6785)
  t207 = zext<?>(v6788)
  t208 = zext<?>(v6798)
  t209 = (v6806 * v6763)
  t210 = (v6819 + v6813)
  t211 = (v6915 * v4348)
  t212 = (v7608 - v7639)
  t213 = (v7641 + v7632)
  t214 = -(v7661)
  t215 = (v7695 - v7679)
  t216 = (v7808 + v5859)
  t217 = (v9613 ^ v9609)
  t218 = (v9615 * v9609)
  t219 = (v9626 >> 0x3c)
  t220 = (v9654 >> 0x16)
  t221 = zext<?>(v9665)
  t222 = (v9658 >> (zext<64>(extract<7:0>(v9628)) & 0x3f))
  t223 = (v9668 ^ v9622)
  t224 = (v9689 * v9609)
  t225 = (v9702 ^ v9700)
  t226 = (v9704 * v9700)
  t227 = (v9715 >> 0x3c)
  t228 = (v9724 >> 0x16)
  t229 = zext<?>(v9735)
  t230 = (v9728 >> (zext<64>(extract<7:0>(v9717)) & 0x3f))
  t231 = (v9738 ^ v9711)
  t232 = (v9745 * v9700)
  t233 = (v9752 ^ v9696)
  t234 = (v9763 + v9756)
  t235 = (v9775 ^ v9773)
  t236 = (v9777 * v9773)
  t237 = (v9788 >> 0x3c)
  t238 = (v9797 >> 0x16)
  t239 = zext<?>(v9808)
  t240 = (v9801 >> (zext<64>(extract<7:0>(v9790)) & 0x3f))
  t241 = (v9811 ^ v9784)
  t242 = (v9818 * v9773)
  t243 = (v9825 ^ v9696)
  t244 = (v9836 ^ v9829)
  t245 = (v9847 ^ v9845)
  t246 = (v9849 * v9845)
  t247 = (v9860 >> 0x3c)
  t248 = (v9869 >> 0x16)
  t249 = zext<?>(v9880)
  t250 = (v9873 >> (zext<64>(extract<7:0>(v9862)) & 0x3f))
  t251 = (v9883 ^ v9856)
  t252 = (v9890 * v9845)
  t253 = (v9897 ^ v9696)
  t254 = (v9908 ^ v9901)
  t255 = (v9910 | v9838)
  t256 = concat(0x0, ((v9961 == 1) ? 0x1 : 0x0))
  t257 = (v9967 ^ v9965)
  t258 = (v9969 * v9965)
  t259 = (v9980 >> 0x3c)
  t260 = (v9989 >> 0x16)
  t261 = zext<?>(v10000)
  t262 = (v9993 >> (zext<64>(extract<7:0>(v9982)) & 0x3f))
  t263 = (v10003 ^ v9976)
  t264 = (v10010 * v9965)
  t265 = (v10017 ^ v9696)
  t266 = concat(0x0, ((v10043 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v10047)
  t268 = (v10048 * v9765)
  t269 = (v10318 - v10055)
  t270 = (v10320 + 0x5c21)
  t271 = (v10542 + v10055)
  t272 = (v10055 + v10336)
  t273 = (v10535 - v10563)
  t274 = (v10579 + v10571)
  t275 = (v10591 * v8505)
  t276 = (v10599 ^ v10597)
  t277 = (v10601 * v10597)
  t278 = (v10612 >> 0x3c)
  t279 = (v10649 >> 0x14)
  t280 = zext<?>(v10660)
  t281 = (v10653 >> (zext<64>(extract<7:0>(v10614)) & 0x3f))
  t282 = (v10663 ^ v10608)
  t283 = (v10670 * v10597)
  t284 = (v10683 ^ v10681)
  t285 = (v10685 * v10681)
  t286 = (v10696 >> 0x3c)
  t287 = (v10705 >> 0x14)
  t288 = zext<?>(v10716)
  t289 = (v10709 >> (zext<64>(extract<7:0>(v10698)) & 0x3f))
  t290 = (v10719 ^ v10692)
  t291 = (v10726 * v10681)
  t292 = (v10677 ^ v10733)
  t293 = (v10744 ^ v10737)
  t294 = (v10755 ^ v10753)
  t295 = (v10757 * v10753)
  t296 = (v10768 >> 0x3c)
  t297 = (v10777 >> 0x14)
  t298 = zext<?>(v10788)
  t299 = (v10781 >> (zext<64>(extract<7:0>(v10770)) & 0x3f))
  t300 = (v10791 ^ v10764)
  t301 = (v10798 * v10753)
  t302 = (v10805 ^ v10733)
  t303 = (v10816 ^ v10809)
  t304 = (v10859 - v10851)
  t305 = (v10818 | v10746)
  t306 = concat(extract<63:8>(v10764), ((v10902 == 1) ? 0x1 : 0x0))
  t307 = concat(extract<63:8>(v10764), 0x0)
  t308 = (v10915 ^ v10913)
  t309 = (v10917 * v10913)
  t310 = (v10928 >> 0x3c)
  t311 = (v10937 >> 0x14)
  t312 = zext<?>(v10948)
  t313 = (v10941 >> (zext<64>(extract<7:0>(v10930)) & 0x3f))
  t314 = (v10951 ^ v10924)
  t315 = (v10958 * v10913)
  t316 = (v10965 ^ v10733)
  t317 = concat(0x0, ((v10991 == 1) ? 0x1 : 0x0))
  t318 = (v10593 ^ v10995)
  t319 = (v10997 * v10995)
  t320 = (v11008 >> 0x3c)
  t321 = (v11017 >> 0x14)
  t322 = zext<?>(v11028)
  t323 = (v11021 >> (zext<64>(extract<7:0>(v11010)) & 0x3f))
  t324 = (v11031 ^ v11004)
  t325 = (v11058 * v10995)
  t326 = (v11065 ^ v10733)
  t327 = (v11076 - v10851)
  t328 = (v11098 ^ v11094)
  t329 = (v11100 * v11094)
  t330 = (v11111 >> 0x3c)
  t331 = (v11120 >> 0x6)
  t332 = zext<?>(v11133)
  t333 = (v11126 >> (zext<64>(extract<7:0>(v11113)) & 0x3f))
  t334 = (v11143 + v11086)
  t335 = (v11155 ^ v11153)
  t336 = (v11157 * v11153)
  t337 = (v11168 >> 0x3c)
  t338 = (v11177 >> 0x6)
  t339 = zext<?>(v11188)
  t340 = (v11181 >> (zext<64>(extract<7:0>(v11170)) & 0x3f))
  t341 = (v11136 ^ v11107)
  t342 = (v11198 * v11094)
  t343 = (v11191 ^ v11164)
  t344 = (v11209 * v11153)
  t345 = (v11205 ^ v11216)
  t346 = (v11229 ^ v11227)
  t347 = (v11231 * v11227)
  t348 = (v11242 >> 0x3c)
  t349 = (v11251 >> 0x6)
  t350 = zext<?>(v11262)
  t351 = (v11255 >> (zext<64>(extract<7:0>(v11244)) & 0x3f))
  t352 = (v11272 ^ v11220)
  t353 = (v11265 ^ v11238)
  t354 = (v11281 * v11227)
  t355 = (v11288 ^ v11216)
  t356 = (v11299 ^ v11292)
  t357 = (v11301 | v11274)
  t358 = (v11096 ^ v11315)
  t359 = (v11317 * v11315)
  t360 = (v11328 >> 0x3c)
  t361 = (v11337 >> 0x6)
  t362 = zext<?>(v11348)
  t363 = (v11341 >> (zext<64>(extract<7:0>(v11330)) & 0x3f))
  t364 = (v11351 ^ v11324)
  t365 = (v11358 * v11315)
  t366 = (v11365 ^ v11216)
  t367 = (v11376 ^ v11369)
  t368 = (v11422 - v11414)
  t369 = (v11378 | v11308)
  t370 = concat(extract<63:8>(v11449), ((v11454 == 0) ? 0x1 : 0x0))
  t371 = concat(extract<63:8>(v11449), 0x0)
  t372 = (v11493 - v11485)
  t373 = (v10336 + v10544)
  t374 = (v11535 + v11547)
  t375 = (v11587 - v11585)
  t376 = (v11589 - v11578)
  t377 = (v11605 + v11597)
  t378 = concat(extract<63:8>(v11308), 0x8)
  t379 = (v11723 + v11069)
  t380 = (v12048 - v12041)
  t381 = (v12146 - v8080)
  t382 = (v12148 - v12001)
  t383 = (v12166 + v12164)
  t384 = (v12234 - v12227)
  t385 = (v12451 * v12447)
  t386 = (v12453 + v12443)
  t387 = (v12443 * v12467)
  t388 = (v12473 * v12457)
  t389 = (v12469 + v12475)
  t390 = (v12507 - v12203)
  t391 = (v12509 + v12517)
  t392 = (v12801 + v10544)
  t393 = (v12868 + v11557)
  t394 = (v12884 + v12876)
  t395 = (v18325 - v18323)
  t396 = zext<?>(v19070)
  t397 = zext<?>(v19451)
  t398 = zext<?>(v19490)
  t399 = zext<?>(v19567)
  t400 = zext<?>(v19682)
  t401 = extract<63:56>(v2048)
  t402 = extract<55:48>(v2048)
  t403 = extract<47:40>(v2048)
  t404 = extract<39:32>(v2048)
  t405 = extract<31:24>(v2048)
  t406 = extract<23:16>(v2048)
  t407 = extract<15:8>(v2048)
  t408 = extract<63:56>(v2050)
  t409 = extract<55:48>(v2050)
  t410 = extract<47:40>(v2050)
  t411 = extract<39:32>(v2050)
  t412 = extract<31:24>(v2050)
  t413 = extract<23:16>(v2050)
  t414 = extract<15:8>(v2050)
  t415 = extract<63:56>(v2054)
  t416 = extract<55:48>(v2054)
  t417 = extract<47:40>(v2054)
  t418 = extract<39:32>(v2054)
  t419 = extract<31:24>(v2054)
  t420 = extract<23:16>(v2054)
  t421 = extract<15:8>(v2054)
  t422 = extract<63:56>(v2058)
  t423 = extract<55:48>(v2058)
  t424 = extract<47:40>(v2058)
  t425 = extract<39:32>(v2058)
  t426 = extract<31:24>(v2058)
  t427 = extract<23:16>(v2058)
  t428 = extract<15:8>(v2058)
  t429 = extract<63:56>(v2056)
  t430 = extract<55:48>(v2056)
  t431 = extract<47:40>(v2056)
  t432 = extract<39:32>(v2056)
  t433 = extract<31:24>(v2056)
  t434 = extract<23:16>(v2056)
  t435 = extract<15:8>(v2056)
  t436 = extract<63:56>(v2051)
  t437 = extract<55:48>(v2051)
  t438 = extract<47:40>(v2051)
  t439 = extract<39:32>(v2051)
  t440 = extract<31:24>(v2051)
  t441 = extract<23:16>(v2051)
  t442 = extract<15:8>(v2051)
  t443 = extract<63:56>(v2053)
  t444 = extract<55:48>(v2053)
  t445 = extract<47:40>(v2053)
  t446 = extract<39:32>(v2053)
  t447 = extract<31:24>(v2053)
  t448 = extract<23:16>(v2053)
  t449 = extract<15:8>(v2053)
  t450 = extract<63:56>(v2055)
  t451 = extract<55:48>(v2055)
  t452 = extract<47:40>(v2055)
  t453 = extract<39:32>(v2055)
  t454 = extract<31:24>(v2055)
  t455 = extract<23:16>(v2055)
  t456 = extract<15:8>(v2055)
  t457 = extract<63:56>(v2057)
  t458 = extract<55:48>(v2057)
  t459 = extract<47:40>(v2057)
  t460 = extract<39:32>(v2057)
  t461 = extract<31:24>(v2057)
  t462 = extract<23:16>(v2057)
  t463 = extract<15:8>(v2057)
  t464 = extract<63:56>(v2403)
  t465 = extract<55:48>(v2403)
  t466 = extract<47:40>(v2403)
  t467 = extract<39:32>(v2403)
  t468 = extract<31:24>(v2403)
  t469 = extract<23:16>(v2403)
  t470 = extract<15:8>(v2403)
  t471 = extract<63:56>(v2059)
  t472 = extract<55:48>(v2059)
  t473 = extract<47:40>(v2059)
  t474 = extract<39:32>(v2059)
  t475 = extract<31:24>(v2059)
  t476 = extract<23:16>(v2059)
  t477 = extract<15:8>(v2059)
  t478 = extract<63:56>(v2049)
  t479 = extract<55:48>(v2049)
  t480 = extract<47:40>(v2049)
  t481 = extract<39:32>(v2049)
  t482 = extract<31:24>(v2049)
  t483 = extract<23:16>(v2049)
  t484 = extract<15:8>(v2049)
  t485 = extract<31:0>(v2865)
  t486 = extract<31:0>(v2923)
  t487 = extract<31:0>(v2996)
  t488 = extract<31:0>(v3068)
  t489 = extract<31:0>(v3142)
  t490 = (((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0x4f)) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x4f)) ^ extract<7:0>(v2856)))))
  t491 = zext<?>(v3271)
  t492 = extract<63:56>(v3428)
  t493 = extract<55:48>(v3428)
  t494 = extract<47:40>(v3428)
  t495 = extract<39:32>(v3428)
  t496 = extract<31:24>(v3428)
  t497 = extract<23:16>(v3428)
  t498 = extract<15:8>(v3428)
  t499 = extract<63:56>(v3279)
  t500 = extract<55:48>(v3279)
  t501 = extract<47:40>(v3279)
  t502 = extract<39:32>(v3279)
  t503 = extract<31:24>(v3272)
  t504 = extract<23:16>(v3272)
  t505 = extract<15:8>(v3272)
  t506 = extract<63:56>(v4244)
  t507 = extract<55:48>(v4244)
  t508 = extract<47:40>(v4244)
  t509 = extract<39:32>(v4244)
  t510 = extract<31:24>(v4244)
  t511 = extract<23:16>(v4244)
  t512 = extract<15:8>(v4244)
  t513 = extract<63:56>(v4257)
  t514 = extract<55:48>(v4257)
  t515 = extract<47:40>(v4257)
  t516 = extract<39:32>(v4257)
  t517 = extract<31:24>(v4257)
  t518 = extract<23:16>(v4257)
  t519 = extract<15:8>(v4257)
  t520 = extract<63:56>(v4270)
  t521 = extract<55:48>(v4270)
  t522 = extract<47:40>(v4270)
  t523 = extract<39:32>(v4270)
  t524 = extract<31:24>(v4270)
  t525 = extract<23:16>(v4270)
  t526 = extract<15:8>(v4270)
  t527 = extract<63:56>(v4283)
  t528 = extract<55:48>(v4283)
  t529 = extract<47:40>(v4283)
  t530 = extract<39:32>(v4283)
  t531 = extract<31:24>(v4283)
  t532 = extract<23:16>(v4283)
  t533 = extract<15:8>(v4283)
  t534 = extract<63:56>(v4296)
  t535 = extract<55:48>(v4296)
  t536 = extract<47:40>(v4296)
  t537 = extract<39:32>(v4296)
  t538 = extract<31:24>(v4296)
  t539 = extract<23:16>(v4296)
  t540 = extract<15:8>(v4296)
  t541 = extract<63:56>(v4322)
  t542 = extract<55:48>(v4322)
  t543 = extract<47:40>(v4322)
  t544 = extract<39:32>(v4322)
  t545 = extract<31:24>(v4322)
  t546 = extract<23:16>(v4322)
  t547 = extract<15:8>(v4322)
  t548 = extract<63:56>(v4348)
  t549 = extract<55:48>(v4348)
  t550 = extract<47:40>(v4348)
  t551 = extract<39:32>(v4348)
  t552 = extract<31:24>(v4348)
  t553 = extract<23:16>(v4348)
  t554 = extract<15:8>(v4348)
  t555 = extract<63:56>(v4361)
  t556 = extract<55:48>(v4361)
  t557 = extract<47:40>(v4361)
  t558 = extract<39:32>(v4361)
  t559 = extract<31:24>(v4361)
  t560 = extract<23:16>(v4361)
  t561 = extract<15:8>(v4361)
  t562 = extract<31:0>(v4521)
  t563 = extract<31:0>(v4598)
  t564 = extract<31:0>(v4672)
  t565 = extract<63:56>(v4767)
  t566 = extract<55:48>(v4767)
  t567 = extract<47:40>(v4767)
  t568 = extract<39:32>(v4767)
  t569 = extract<31:24>(v4767)
  t570 = extract<23:16>(v4767)
  t571 = extract<15:8>(v4767)
  t572 = extract<31:0>(v4804)
  t573 = extract<63:56>(v4868)
  t574 = extract<55:48>(v4868)
  t575 = extract<47:40>(v4868)
  t576 = extract<39:32>(v4868)
  t577 = extract<31:24>(v4868)
  t578 = extract<23:16>(v4868)
  t579 = extract<15:8>(v4868)
  t580 = extract<31:0>(v4909)
  t581 = extract<31:0>(v5027)
  t582 = extract<31:0>(v5467)
  t583 = extract<31:0>(v5540)
  t584 = extract<31:0>(v5607)
  t585 = extract<31:0>(v5732)
  t586 = (v5771 - v5778)
  t587 = extract<31:0>(v5820)
  t588 = extract<63:56>(v5859)
  t589 = extract<55:48>(v5859)
  t590 = extract<47:40>(v5859)
  t591 = extract<39:32>(v5859)
  t592 = extract<31:24>(v5859)
  t593 = extract<23:16>(v5859)
  t594 = extract<15:8>(v5859)
  t595 = extract<63:56>(v6218)
  t596 = extract<55:48>(v6218)
  t597 = extract<47:40>(v6218)
  t598 = extract<39:32>(v6218)
  t599 = extract<31:24>(v6218)
  t600 = extract<23:16>(v6218)
  t601 = extract<15:8>(v6218)
  t602 = extract<63:56>(v6346)
  t603 = extract<55:48>(v6346)
  t604 = extract<47:40>(v6346)
  t605 = extract<39:32>(v6346)
  t606 = extract<31:24>(v6346)
  t607 = extract<23:16>(v6346)
  t608 = extract<15:8>(v6346)
  t609 = extract<31:0>(v6408)
  t610 = (extract<31:0>(v6408) + zext<?>(v6434))
  t611 = (v6440 - (v6424 + zext<?>(v6458)))
  t612 = extract<63:56>(v6580)
  t613 = extract<55:48>(v6580)
  t614 = extract<47:40>(v6580)
  t615 = extract<39:32>(v6580)
  t616 = extract<31:24>(v6580)
  t617 = extract<23:16>(v6580)
  t618 = extract<15:8>(v6580)
  t619 = ((((v6615 == 0) ? 0x1 : 0x0) | 0x1) & 0xb1)
  t620 = zext<?>(v6633)
  t621 = extract<63:56>(v6657)
  t622 = extract<55:48>(v6657)
  t623 = extract<47:40>(v6657)
  t624 = extract<39:32>(v6657)
  t625 = extract<31:24>(v6657)
  t626 = extract<23:16>(v6657)
  t627 = extract<15:8>(v6657)
  t628 = extract<63:56>(v6690)
  t629 = extract<55:48>(v6690)
  t630 = extract<47:40>(v6690)
  t631 = extract<39:32>(v6690)
  t632 = extract<31:24>(v6690)
  t633 = extract<23:16>(v6690)
  t634 = extract<15:8>(v6690)
  t635 = (0x1 | ~(v3271))
  t636 = zext<?>(v6784)
  t637 = (v6785 & 0x1)
  t638 = (0x1 & v6788)
  t639 = extract<63:56>(v6827)
  t640 = extract<55:48>(v6827)
  t641 = extract<47:40>(v6827)
  t642 = extract<39:32>(v6827)
  t643 = extract<31:24>(v6827)
  t644 = extract<23:16>(v6827)
  t645 = extract<15:8>(v6827)
  t646 = extract<63:56>(v6923)
  t647 = extract<55:48>(v6923)
  t648 = extract<47:40>(v6923)
  t649 = extract<39:32>(v6923)
  t650 = extract<31:24>(v6923)
  t651 = extract<23:16>(v6923)
  t652 = extract<15:8>(v6923)
  t653 = extract<63:56>(v7481)
  t654 = extract<55:48>(v7481)
  t655 = extract<47:40>(v7481)
  t656 = extract<39:32>(v7481)
  t657 = extract<31:24>(v7481)
  t658 = extract<23:16>(v7481)
  t659 = extract<15:8>(v7481)
  t660 = extract<63:56>(v7494)
  t661 = extract<55:48>(v7494)
  t662 = extract<47:40>(v7494)
  t663 = extract<39:32>(v7494)
  t664 = extract<31:24>(v7494)
  t665 = extract<23:16>(v7494)
  t666 = extract<15:8>(v7494)
  t667 = extract<63:56>(v7507)
  t668 = extract<55:48>(v7507)
  t669 = extract<47:40>(v7507)
  t670 = extract<39:32>(v7507)
  t671 = extract<31:24>(v7507)
  t672 = extract<23:16>(v7507)
  t673 = extract<15:8>(v7507)
  t674 = extract<63:56>(v7520)
  t675 = extract<55:48>(v7520)
  t676 = extract<47:40>(v7520)
  t677 = extract<39:32>(v7520)
  t678 = extract<31:24>(v7520)
  t679 = extract<23:16>(v7520)
  t680 = extract<15:8>(v7520)
  t681 = extract<63:56>(v7533)
  t682 = extract<55:48>(v7533)
  t683 = extract<47:40>(v7533)
  t684 = extract<39:32>(v7533)
  t685 = extract<31:24>(v7533)
  t686 = extract<23:16>(v7533)
  t687 = extract<15:8>(v7533)
  t688 = extract<63:56>(v7559)
  t689 = extract<55:48>(v7559)
  t690 = extract<47:40>(v7559)
  t691 = extract<39:32>(v7559)
  t692 = extract<31:24>(v7559)
  t693 = extract<23:16>(v7559)
  t694 = extract<15:8>(v7559)
  t695 = extract<63:56>(v7585)
  t696 = extract<55:48>(v7585)
  t697 = extract<47:40>(v7585)
  t698 = extract<39:32>(v7585)
  t699 = extract<31:24>(v7585)
  t700 = extract<23:16>(v7585)
  t701 = extract<15:8>(v7585)
  t702 = extract<63:56>(v7789)
  t703 = extract<55:48>(v7789)
  t704 = extract<47:40>(v7789)
  t705 = extract<39:32>(v7789)
  t706 = extract<31:24>(v7789)
  t707 = extract<23:16>(v7789)
  t708 = extract<15:8>(v7789)
  t709 = extract<63:56>(v8053)
  t710 = extract<55:48>(v8053)
  t711 = extract<47:40>(v8053)
  t712 = extract<39:32>(v8053)
  t713 = extract<31:24>(v8053)
  t714 = extract<23:16>(v8053)
  t715 = extract<15:8>(v8053)
  t716 = extract<63:56>(v8414)
  t717 = extract<55:48>(v8414)
  t718 = extract<47:40>(v8414)
  t719 = extract<39:32>(v8414)
  t720 = extract<31:24>(v8414)
  t721 = extract<23:16>(v8414)
  t722 = extract<15:8>(v8414)
  t723 = extract<63:56>(v8427)
  t724 = extract<55:48>(v8427)
  t725 = extract<47:40>(v8427)
  t726 = extract<39:32>(v8427)
  t727 = extract<31:24>(v8427)
  t728 = extract<23:16>(v8427)
  t729 = extract<15:8>(v8427)
  t730 = extract<63:56>(v8440)
  t731 = extract<55:48>(v8440)
  t732 = extract<47:40>(v8440)
  t733 = extract<39:32>(v8440)
  t734 = extract<31:24>(v8440)
  t735 = extract<23:16>(v8440)
  t736 = extract<15:8>(v8440)
  t737 = extract<63:56>(v8453)
  t738 = extract<55:48>(v8453)
  t739 = extract<47:40>(v8453)
  t740 = extract<39:32>(v8453)
  t741 = extract<31:24>(v8453)
  t742 = extract<23:16>(v8453)
  t743 = extract<15:8>(v8453)
  t744 = extract<63:56>(v8505)
  t745 = extract<55:48>(v8505)
  t746 = extract<47:40>(v8505)
  t747 = extract<39:32>(v8505)
  t748 = extract<31:24>(v8505)
  t749 = extract<23:16>(v8505)
  t750 = extract<15:8>(v8505)
  t751 = extract<63:56>(v8518)
  t752 = extract<55:48>(v8518)
  t753 = extract<47:40>(v8518)
  t754 = extract<39:32>(v8518)
  t755 = extract<31:24>(v8518)
  t756 = extract<23:16>(v8518)
  t757 = extract<15:8>(v8518)
  t758 = extract<31:0>(v9628)
  t759 = extract<31:0>(v9717)
  t760 = extract<31:0>(v9790)
  t761 = extract<31:0>(v9862)
  t762 = extract<31:0>(v9982)
  t763 = (v10021 - v10028)
  t764 = (extract<31:0>(v10045) & extract<31:0>(v9963))
  t765 = extract<63:56>(v10544)
  t766 = extract<55:48>(v10544)
  t767 = extract<47:40>(v10544)
  t768 = extract<39:32>(v10544)
  t769 = extract<31:24>(v10544)
  t770 = extract<23:16>(v10544)
  t771 = extract<15:8>(v10544)
  t772 = extract<31:0>(v10614)
  t773 = extract<31:0>(v10698)
  t774 = extract<31:0>(v10770)
  t775 = extract<31:0>(v10930)
  t776 = (v10969 - v10976)
  t777 = extract<31:0>(v11010)
  t778 = extract<31:0>(v11113)
  t779 = extract<31:0>(v11170)
  t780 = extract<31:0>(v11244)
  t781 = extract<31:0>(v11330)
  t782 = extract<63:56>(v11557)
  t783 = extract<55:48>(v11557)
  t784 = extract<47:40>(v11557)
  t785 = extract<39:32>(v11557)
  t786 = extract<31:24>(v11557)
  t787 = extract<23:16>(v11557)
  t788 = extract<15:8>(v11557)
  t789 = extract<63:56>(v11967)
  t790 = extract<55:48>(v11967)
  t791 = extract<47:40>(v11967)
  t792 = extract<39:32>(v11967)
  t793 = extract<31:24>(v11967)
  t794 = extract<23:16>(v11967)
  t795 = extract<15:8>(v11967)
  t796 = extract<63:56>(v12696)
  t797 = extract<55:48>(v12696)
  t798 = extract<47:40>(v12696)
  t799 = extract<39:32>(v12696)
  t800 = extract<31:24>(v12696)
  t801 = extract<23:16>(v12696)
  t802 = extract<15:8>(v12696)
  t803 = extract<63:56>(v12809)
  t804 = extract<55:48>(v12809)
  t805 = extract<47:40>(v12809)
  t806 = extract<39:32>(v12809)
  t807 = extract<31:24>(v12809)
  t808 = extract<23:16>(v12809)
  t809 = extract<15:8>(v12809)
  t810 = extract<63:56>(v12932)
  t811 = extract<55:48>(v12932)
  t812 = extract<47:40>(v12932)
  t813 = extract<39:32>(v12932)
  t814 = extract<31:24>(v12932)
  t815 = extract<23:16>(v12932)
  t816 = extract<15:8>(v12932)
  t817 = extract<63:56>(v12970)
  t818 = extract<55:48>(v12970)
  t819 = extract<47:40>(v12970)
  t820 = extract<39:32>(v12970)
  t821 = extract<31:24>(v12970)
  t822 = extract<23:16>(v12970)
  t823 = extract<15:8>(v12970)
  t824 = extract<63:56>(v12954)
  t825 = extract<55:48>(v12954)
  t826 = extract<47:40>(v12954)
  t827 = extract<39:32>(v12954)
  t828 = extract<31:24>(v12954)
  t829 = extract<23:16>(v12954)
  t830 = extract<15:8>(v12954)
  t831 = extract<63:56>(v12956)
  t832 = extract<55:48>(v12956)
  t833 = extract<47:40>(v12956)
  t834 = extract<39:32>(v12956)
  t835 = extract<31:24>(v12956)
  t836 = extract<23:16>(v12956)
  t837 = extract<15:8>(v12956)
  t838 = extract<63:56>(v12962)
  t839 = extract<55:48>(v12962)
  t840 = extract<47:40>(v12962)
  t841 = extract<39:32>(v12962)
  t842 = extract<31:24>(v12962)
  t843 = extract<23:16>(v12962)
  t844 = extract<15:8>(v12962)
  t845 = extract<63:56>(v13342)
  t846 = extract<55:48>(v13342)
  t847 = extract<47:40>(v13342)
  t848 = extract<39:32>(v13342)
  t849 = extract<31:24>(v13342)
  t850 = extract<23:16>(v13342)
  t851 = extract<15:8>(v13342)
  t852 = extract<63:56>(v12972)
  t853 = extract<55:48>(v12972)
  t854 = extract<47:40>(v12972)
  t855 = extract<39:32>(v12972)
  t856 = extract<31:24>(v12972)
  t857 = extract<23:16>(v12972)
  t858 = extract<15:8>(v12972)
  t859 = extract<63:56>(v14324)
  t860 = extract<55:48>(v14324)
  t861 = extract<47:40>(v14324)
  t862 = extract<39:32>(v14324)
  t863 = extract<31:24>(v14324)
  t864 = extract<23:16>(v14324)
  t865 = extract<15:8>(v14324)
  t866 = concat(v13123, v13124, v13125, v13126, v13127, v13128, v13129, v13130, v13104, v13105, v13106, v13107, v13108, v13109, v13110, v13111)
  t867 = concat(v13411, v13412, v13413, v13414, v13415, v13416, v13417, v13418, v18284, v18285, v18286, v18287, v18288, v18289, v18290, v18291)
  t868 = concat(v13433, v13434, v13435, v13436, v13437, v13438, v13439, v13440, v13422, v13423, v13424, v13425, v13426, v13427, v13428, v13429)
  t869 = concat(v18313, v18314, v18315, v18316, v18317, v18318, v18319, v18320, v13463, v13464, v13465, v13466, v13467, v13468, v13469, v13470)
  t870 = concat(v13534, v13535, v13536, v13537, v13538, v13539, v13540, v13541, v13523, v13524, v13525, v13526, v13527, v13528, v13529, v13530)
  t871 = extract<63:56>(v18843)
  t872 = extract<55:48>(v18843)
  t873 = extract<47:40>(v18843)
  t874 = extract<39:32>(v18843)
  t875 = extract<31:24>(v18843)
  t876 = extract<23:16>(v18843)
  t877 = extract<15:8>(v18843)
  t878 = extract<63:56>(v21473)
  t879 = extract<55:48>(v21473)
  t880 = extract<47:40>(v21473)
  t881 = extract<39:32>(v21473)
  t882 = extract<31:24>(v21473)
  t883 = extract<23:16>(v21473)
  t884 = extract<15:8>(v21473)
  t885 = extract<63:56>(v21499)
  t886 = extract<55:48>(v21499)
  t887 = extract<47:40>(v21499)
  t888 = extract<39:32>(v21499)
  t889 = extract<31:24>(v21499)
  t890 = extract<23:16>(v21499)
  t891 = extract<15:8>(v21499)
  t892 = extract<63:56>(v21512)
  t893 = extract<55:48>(v21512)
  t894 = extract<47:40>(v21512)
  t895 = extract<39:32>(v21512)
  t896 = extract<31:24>(v21512)
  t897 = extract<23:16>(v21512)
  t898 = extract<15:8>(v21512)
  t899 = extract<63:56>(v21525)
  t900 = extract<55:48>(v21525)
  t901 = extract<47:40>(v21525)
  t902 = extract<39:32>(v21525)
  t903 = extract<31:24>(v21525)
  t904 = extract<23:16>(v21525)
  t905 = extract<15:8>(v21525)
  t906 = extract<63:56>(v21538)
  t907 = extract<55:48>(v21538)
  t908 = extract<47:40>(v21538)
  t909 = extract<39:32>(v21538)
  t910 = extract<31:24>(v21538)
  t911 = extract<23:16>(v21538)
  t912 = extract<15:8>(v21538)
  t913 = extract<63:56>(v21551)
  t914 = extract<55:48>(v21551)
  t915 = extract<47:40>(v21551)
  t916 = extract<39:32>(v21551)
  t917 = extract<31:24>(v21551)
  t918 = extract<23:16>(v21551)
  t919 = extract<15:8>(v21551)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400834d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142c0457e: mov rbp, rsp
    rbp = v2770;

    // 0x142c04588: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142c04590: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142c04598: mov rbx, r12
    rbx = v2673;

    // 0x142c045c7: add rcx, rsi
    rcx = t1;

    // 0x142c045ca: add rcx, rax
    rcx = t2;

    // 0x142c045cd: shr rcx, 0x3f
    rcx = t3;

    // 0x142c045d1: mov r8, rsi
    r8 = v2792;

    // 0x142c045d4: shr r8, 0x3f
    r8 = t4;

    // 0x142c045d8: mov r12d, r8d
    r12 = t5;

    // 0x142c045db: xor r12b, r13b
    r12 = t6;

    // 0x142c045de: mov r9d, r8d
    r9 = t7;

    // 0x142c045e1: xor r9b, cl
    r9 = t8;

    // 0x142c045e4: and r9b, r12b
    r9 = t9;

    // 0x142c045e7: xor r9b, cl
    r9 = t10;

    // 0x142c045f4: mov r11, rsi
    r11 = v2792;

    // 0x142c045f7: xor r11, rax
    r11 = t11;

    // 0x142c045fa: imul r11, rax
    r11 = t12;

    // 0x142c045fe: mov rdx, r11
    rdx = v2917;

    // 0x142c04601: shr rdx, 0x3c
    rdx = t13;

    // 0x142c04610: mov r10, r11
    r10 = v2917;

    // 0x142c04615: shr r10, cl
    r10 = t14;

    // 0x142c04618: mov ecx, edx
    rcx = t15;

    // 0x142c0461a: shr r10, cl
    r10 = t16;

    // 0x142c0461d: xor r10, r11
    r10 = t17;

    // 0x142c04620: imul r10, rax
    r10 = t18;

    // 0x142c0462e: mov r11, rsi
    r11 = v2792;

    // 0x142c04631: xor r11, rax
    r11 = t19;

    // 0x142c04634: imul r11, rax
    r11 = t20;

    // 0x142c04638: mov rdx, r11
    rdx = v2990;

    // 0x142c0463b: shr rdx, 0x3c
    rdx = t21;

    // 0x142c0463f: mov r14, r11
    r14 = v2990;

    // 0x142c04644: shr r14, cl
    r14 = t22;

    // 0x142c04647: mov ecx, edx
    rcx = t23;

    // 0x142c04649: shr r14, cl
    r14 = t24;

    // 0x142c0464c: xor r14, r11
    r14 = t25;

    // 0x142c0464f: imul r14, rax
    r14 = t26;

    // 0x142c04653: xor r14, r10
    r14 = t27;

    // 0x142c04660: xor r11, r14
    r11 = t28;

    // 0x142c0466d: mov r14, rsi
    r14 = v2792;

    // 0x142c04670: xor r14, rax
    r14 = t29;

    // 0x142c04673: imul r14, rax
    r14 = t30;

    // 0x142c04677: mov rdx, r14
    rdx = v3062;

    // 0x142c0467a: shr rdx, 0x3c
    rdx = t31;

    // 0x142c0467e: mov r15, r14
    r15 = v3062;

    // 0x142c04687: shr r15, cl
    r15 = t32;

    // 0x142c0468a: mov ecx, edx
    rcx = t33;

    // 0x142c0468c: shr r15, cl
    r15 = t34;

    // 0x142c0468f: xor r15, r14
    r15 = t35;

    // 0x142c04692: imul r15, rax
    r15 = t36;

    // 0x142c04696: xor r15, r10
    r15 = t37;

    // 0x142c046a3: xor r14, r15
    r14 = t38;

    // 0x142c046b0: xor rsi, rax
    rsi = t39;

    // 0x142c046b3: imul rsi, rax
    rsi = t40;

    // 0x142c046b7: mov rdx, rsi
    rdx = v3136;

    // 0x142c046ba: shr rdx, 0x3c
    rdx = t41;

    // 0x142c046be: mov r15, rsi
    r15 = v3136;

    // 0x142c046c3: shr r15, cl
    r15 = t42;

    // 0x142c046c6: mov rdi, qword ptr [rbx + 0xc0]
    rdi = v2390;

    // 0x142c046cd: mov ecx, edx
    rcx = t43;

    // 0x142c046cf: shr r15, cl
    r15 = t44;

    // 0x142c046d2: or r14, r11
    r14 = t45;

    // 0x142c046dc: xor r15, rsi
    r15 = t46;

    // 0x142c046df: mov rdx, rbx
    rdx = v3179;

    // 0x142c046e5: imul r15, rax
    r15 = t47;

    // 0x142c046f3: mov rcx, qword ptr [rbp - 8]
    rcx = v2811;

    // 0x142c046fa: xor r15, r10
    r15 = t48;

    // 0x142c04707: xor rax, r15
    rax = t49;

    // 0x142c0470e: not r9b
    r9 = t50;

    // 0x142c04711: or rax, r14
    rax = t51;

    // 0x142c04714: setne al
    rax = t52;

    // 0x142c04717: and al, r9b
    rax = t53;

    // 0x142c0471a: xor r8b, al
    r8 = t54;

    // 0x142c0471d: and r8b, r12b
    r8 = t55;

    // 0x142c04720: xor r8b, al
    r8 = t56;

    // 0x142c04723: movzx eax, r8b
    rax = t57;

    // 0x142c04727: imul r10, rax
    r10 = t58;

    // 0x142c0472b: mov r9, rax
    r9 = v3273;

    // 0x142c04742: mov r11, r8
    r11 = v3298;

    // 0x142c0477c: mov rax, r15
    rax = v3362;

    // 0x142c04785: sub rsi, r10
    rsi = t59;

    // 0x142c0478b: add rcx, r10
    rcx = t60;

    // 0x142c0478e: or r8, r11
    r8 = v3349;

    // 0x142c04795: imul rsi, r8
    rsi = v3382;

    // 0x142c04799: add rcx, rsi
    rcx = t61;

    // 0x142c047c0: mov r10, r9
    r10 = v3279;

    // 0x142c047c7: imul rdx, r9
    rdx = t62;

    // 0x142c047cb: sub rsi, rdx
    rsi = t63;

    // 0x142c047ce: imul rsi, r8
    rsi = v3499;

    // 0x142c047dc: add r14, rdx
    r14 = t64;

    // 0x142c047df: add r14, rsi
    r14 = t65;

    // 0x142c04809: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142c0480d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142c04815: mov rdx, rax
    rdx = v3592;

    // 0x142c04818: mov r8, rax
    r8 = v3592;

    // 0x142c04866: sub rax, rsi
    rax = v3683;

    // 0x142c04876: imul r9, r10
    r9 = t66;

    // 0x142c0487a: add rcx, r9
    rcx = t67;

    // 0x142c0488d: mov rbx, r15
    rbx = v3362;

    // 0x142c04890: add rbx, rsi
    rbx = v3738;

    // 0x142c04893: sub rax, rsi
    rax = v3730;

    // 0x142c04896: mov r15, qword ptr [rbp - 0x18]
    r15 = v3319;

    // 0x142c0489e: add rbx, rcx
    rbx = v3740;

    // 0x142c048a1: sub rax, rcx
    rax = v3748;

    // 0x142c048f3: sub rcx, rdx
    rcx = v3848;

    // 0x142c04906: add rax, rdx
    rax = v3874;

    // 0x142c0491a: add r9, rsi
    r9 = v3892;

    // 0x142c0491d: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x142c0492f: mov rax, r12
    rax = v3912;

    // 0x142c04932: xor rax, rdi
    rax = v3914;

    // 0x142c04939: mov rsi, rax
    rsi = v3925;

    // 0x142c04949: mov r13, rax
    r13 = v3925;

    // 0x142c04963: mov rsi, r12
    rsi = v3912;

    // 0x142c04966: xor rsi, rax
    rsi = v3982;

    // 0x142c0496d: mov r15, rsi
    r15 = v3993;

    // 0x142c04974: mov r11, rsi
    r11 = v3993;

    // 0x142c0499a: mov rsi, r12
    rsi = v3912;

    // 0x142c0499d: xor rsi, rdi
    rsi = v4048;

    // 0x142c049a4: mov r15, rsi
    r15 = v4059;

    // 0x142c049ab: mov rax, rsi
    rax = v4059;

    // 0x142c049da: mov rsi, r12
    rsi = v3912;

    // 0x142c049e4: xor rsi, rdi
    rsi = v4120;

    // 0x142c049eb: mov r15, rsi
    r15 = v4142;

    // 0x142c049f2: mov r13, rsi
    r13 = v4142;

    // 0x142c04a2f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x142c04a33: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x142c04a3d: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x142c04a45: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x142c04a4d: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x142c04a55: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x142c04a63: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x142c04a7c: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x142c04a98: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x142c04aa3: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x142c04abb: mov rcx, qword ptr [rbp - 8]
    rcx = v3428;

    // 0x142c04ae6: xor r12, rax
    r12 = v4397;

    // 0x142c04aed: mov rsi, r12
    rsi = v4406;

    // 0x142c04af4: mov r15, r12
    r15 = v4406;

    // 0x142c04b27: mov r14, rax
    r14 = v4482;

    // 0x142c04b3b: mov r11, qword ptr [rbp - 0x88]
    r11 = v4283;

    // 0x142c04b42: mov r10, r11
    r10 = v4504;

    // 0x142c04b45: xor r10, rax
    r10 = t68;

    // 0x142c04b48: imul r10, rax
    r10 = t69;

    // 0x142c04b4c: mov rsi, r10
    rsi = v4515;

    // 0x142c04b4f: shr rsi, 0x3c
    rsi = t70;

    // 0x142c04b53: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x142c04b60: mov r9, r10
    r9 = v4515;

    // 0x142c04b65: shr r9, cl
    r9 = t71;

    // 0x142c04b68: mov ecx, esi
    rcx = t72;

    // 0x142c04b6a: shr r9, cl
    r9 = t73;

    // 0x142c04b6d: xor r9, r10
    r9 = t74;

    // 0x142c04b70: imul r9, rax
    r9 = t75;

    // 0x142c04b7e: mov r10, r11
    r10 = v4504;

    // 0x142c04b81: mov rbx, r11
    rbx = v4504;

    // 0x142c04b84: xor r10, rax
    r10 = t76;

    // 0x142c04b87: imul r10, rax
    r10 = t77;

    // 0x142c04b8b: mov rsi, r10
    rsi = v4592;

    // 0x142c04b8e: shr rsi, 0x3c
    rsi = t78;

    // 0x142c04b92: mov r11, r10
    r11 = v4592;

    // 0x142c04b97: shr r11, cl
    r11 = t79;

    // 0x142c04b9a: mov ecx, esi
    rcx = t80;

    // 0x142c04b9c: shr r11, cl
    r11 = t81;

    // 0x142c04b9f: xor r11, r10
    r11 = t82;

    // 0x142c04ba2: imul r11, rax
    r11 = t83;

    // 0x142c04ba6: xor r11, r9
    r11 = t84;

    // 0x142c04bb3: xor rax, r11
    rax = t85;

    // 0x142c04bc0: mov r11, rbx
    r11 = v4583;

    // 0x142c04bc3: mov r15, rbx
    r15 = v4583;

    // 0x142c04bc6: xor r11, r10
    r11 = t86;

    // 0x142c04bc9: imul r11, r10
    r11 = t87;

    // 0x142c04bcd: mov rsi, r11
    rsi = v4666;

    // 0x142c04bd0: shr rsi, 0x3c
    rsi = t88;

    // 0x142c04bd4: mov rbx, r11
    rbx = v4666;

    // 0x142c04bd9: shr rbx, cl
    rbx = t89;

    // 0x142c04bdc: mov ecx, esi
    rcx = t90;

    // 0x142c04bde: shr rbx, cl
    rbx = t91;

    // 0x142c04be1: xor rbx, r11
    rbx = t92;

    // 0x142c04be4: imul rbx, r10
    rbx = t93;

    // 0x142c04be8: xor rbx, r9
    rbx = t94;

    // 0x142c04bf5: xor rsi, rbx
    rsi = t95;

    // 0x142c04bff: mov r12, qword ptr [rbp - 0x38]
    r12 = v3577;

    // 0x142c04c17: sub r10, r8
    r10 = v4753;

    // 0x142c04c1e: or rsi, rax
    rsi = t96;

    // 0x142c04c28: sete al
    rax = t97;

    // 0x142c04c35: mov rbx, r15
    rbx = v4657;

    // 0x142c04c38: xor rbx, r11
    rbx = t98;

    // 0x142c04c3b: imul rbx, r11
    rbx = t99;

    // 0x142c04c3f: mov rsi, rbx
    rsi = v4798;

    // 0x142c04c42: shr rsi, 0x3c
    rsi = t100;

    // 0x142c04c46: mov r14, rbx
    r14 = v4798;

    // 0x142c04c4b: shr r14, cl
    r14 = t101;

    // 0x142c04c4e: mov ecx, esi
    rcx = t102;

    // 0x142c04c50: shr r14, cl
    r14 = t103;

    // 0x142c04c53: xor r14, rbx
    r14 = t104;

    // 0x142c04c56: imul r14, r11
    r14 = t105;

    // 0x142c04c5a: mov rsi, r12
    rsi = v4733;

    // 0x142c04c60: xor r14, r9
    r14 = t106;

    // 0x142c04c6f: xor rcx, r14
    rcx = t107;

    // 0x142c04c79: sete al
    rax = t108;

    // 0x142c04c7c: mov r14, rax
    r14 = v4886;

    // 0x142c04c8d: mov rbx, r15
    rbx = v4657;

    // 0x142c04c90: xor rbx, r11
    rbx = t109;

    // 0x142c04c93: imul rbx, r11
    rbx = t110;

    // 0x142c04c97: mov rsi, rbx
    rsi = v4903;

    // 0x142c04c9a: shr rsi, 0x3c
    rsi = t111;

    // 0x142c04c9e: mov r15, rbx
    r15 = v4903;

    // 0x142c04ca3: shr r15, cl
    r15 = t112;

    // 0x142c04ca6: mov ecx, esi
    rcx = t113;

    // 0x142c04ca8: shr r15, cl
    r15 = t114;

    // 0x142c04cae: mov r12, r14
    r12 = v4937;

    // 0x142c04cb5: xor r15, rbx
    r15 = t115;

    // 0x142c04cb8: imul r15, r11
    r15 = t116;

    // 0x142c04cbc: xor r15, r9
    r15 = t117;

    // 0x142c04cbf: add r10, r8
    r10 = v4727;

    // 0x142c04cc2: sub r15, r10
    r15 = v4968;

    // 0x142c04ccf: add r14, r15
    r14 = t118;

    // 0x142c04cdc: mov r8, rdi
    r8 = v4378;

    // 0x142c04cdf: xor r8, rax
    r8 = v5001;

    // 0x142c04ce6: mov rdx, r8
    rdx = v5012;

    // 0x142c04ced: mov rsi, r8
    rsi = v5012;

    // 0x142c04cf0: mov bl, byte ptr [rbp - 0x28]
    rbx = t119;

    // 0x142c04cf3: mov ecx, ebx
    rcx = t120;

    // 0x142c04d0e: mov r8, rdi
    r8 = v4378;

    // 0x142c04d11: xor r8, rax
    r8 = v5059;

    // 0x142c04d18: mov rdx, r8
    rdx = v5070;

    // 0x142c04d1f: mov r9, r8
    r9 = v5070;

    // 0x142c04d22: mov ecx, ebx
    rcx = t121;

    // 0x142c04d43: mov r11, rax
    r11 = v5124;

    // 0x142c04d57: mov r8, rdi
    r8 = v4378;

    // 0x142c04d61: xor r8, rax
    r8 = v5144;

    // 0x142c04d68: mov rdx, r8
    rdx = v5166;

    // 0x142c04d6f: mov r9, r8
    r9 = v5166;

    // 0x142c04d72: mov ecx, ebx
    rcx = t122;

    // 0x142c04dad: mov r9, rdi
    r9 = v4378;

    // 0x142c04db0: xor r9, rax
    r9 = v5251;

    // 0x142c04db7: mov rdx, r9
    rdx = v5262;

    // 0x142c04dbe: mov r15, r9
    r15 = v5262;

    // 0x142c04dc1: mov ecx, ebx
    rcx = t123;

    // 0x142c04df7: add r14, r10
    r14 = v4975;

    // 0x142c04dfa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3319;

    // 0x142c04e0e: sub r15, r14
    r15 = v5380;

    // 0x142c04e26: mov rbx, rax
    rbx = v5416;

    // 0x142c04e2d: sub rax, rbx
    rax = v5416;

    // 0x142c04e3a: add rdi, rax
    rdi = v5438;

    // 0x142c04e47: mov r11, qword ptr [rbp - 0x48]
    r11 = v4270;

    // 0x142c04e4b: mov r13, r11
    r13 = v5450;

    // 0x142c04e4e: xor r13, r10
    r13 = t124;

    // 0x142c04e51: imul r13, r10
    r13 = t125;

    // 0x142c04e55: mov rdx, r13
    rdx = v5461;

    // 0x142c04e58: shr rdx, 0x3c
    rdx = t126;

    // 0x142c04e5c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x142c04e66: mov r8, r13
    r8 = v5461;

    // 0x142c04e6b: shr r8, cl
    r8 = t127;

    // 0x142c04e6e: mov ecx, edx
    rcx = t128;

    // 0x142c04e70: shr r8, cl
    r8 = t129;

    // 0x142c04e73: xor r8, r13
    r8 = t130;

    // 0x142c04e80: mov rdx, r11
    rdx = v5450;

    // 0x142c04e83: mov r12, r11
    r12 = v5450;

    // 0x142c04e86: xor rdx, r9
    rdx = t131;

    // 0x142c04e89: imul rdx, r9
    rdx = t132;

    // 0x142c04e8d: mov r11, rdx
    r11 = v5534;

    // 0x142c04e90: shr r11, 0x3c
    r11 = t133;

    // 0x142c04e94: mov r13, rdx
    r13 = v5534;

    // 0x142c04e99: shr r13, cl
    r13 = t134;

    // 0x142c04e9c: mov ecx, r11d
    rcx = t135;

    // 0x142c04e9f: shr r13, cl
    r13 = t136;

    // 0x142c04ea2: imul r8, r10
    r8 = t137;

    // 0x142c04ea6: xor r13, rdx
    r13 = t138;

    // 0x142c04ea9: imul r13, r9
    r13 = t139;

    // 0x142c04ead: xor r13, r8
    r13 = t140;

    // 0x142c04eba: mov r10, r12
    r10 = v5525;

    // 0x142c04ebd: xor r10, r9
    r10 = t141;

    // 0x142c04ec0: imul r10, r9
    r10 = t142;

    // 0x142c04ec4: mov rdx, r10
    rdx = v5601;

    // 0x142c04ec7: shr rdx, 0x3c
    rdx = t143;

    // 0x142c04ecb: mov r11, r10
    r11 = v5601;

    // 0x142c04ed0: shr r11, cl
    r11 = t144;

    // 0x142c04ed3: mov ecx, edx
    rcx = t145;

    // 0x142c04ed5: shr r11, cl
    r11 = t146;

    // 0x142c04ee2: xor rcx, r13
    rcx = t147;

    // 0x142c04ee5: xor r11, r10
    r11 = t148;

    // 0x142c04ee8: imul r11, r9
    r11 = t149;

    // 0x142c04eec: xor r11, r8
    r11 = t150;

    // 0x142c04ef9: xor rdx, r11
    rdx = t151;

    // 0x142c04eff: mov r10, qword ptr [rbp - 0x10]
    r10 = v3300;

    // 0x142c04f12: or rdx, rcx
    rdx = t152;

    // 0x142c04f15: sete r9b
    r9 = t153;

    // 0x142c04f26: mov r11, r12
    r11 = v5525;

    // 0x142c04f29: xor r11, r10
    r11 = t154;

    // 0x142c04f2c: imul r11, r10
    r11 = t155;

    // 0x142c04f30: mov rdx, r11
    rdx = v5726;

    // 0x142c04f33: shr rdx, 0x3c
    rdx = t156;

    // 0x142c04f37: mov r13, r11
    r13 = v5726;

    // 0x142c04f3c: shr r13, cl
    r13 = t157;

    // 0x142c04f3f: mov ecx, edx
    rcx = t158;

    // 0x142c04f41: shr r13, cl
    r13 = t159;

    // 0x142c04f44: xor r13, r11
    r13 = t160;

    // 0x142c04f47: imul r13, r10
    r13 = t161;

    // 0x142c04f4b: xor r13, r8
    r13 = t162;

    // 0x142c04f60: sete dl
    rdx = t163;

    // 0x142c04f69: mov rsi, rdx
    rsi = v5794;

    // 0x142c04f76: mov r10, r12
    r10 = v5525;

    // 0x142c04f79: xor r10, r9
    r10 = t164;

    // 0x142c04f7c: imul r10, r9
    r10 = t165;

    // 0x142c04f80: mov rdx, r10
    rdx = v5814;

    // 0x142c04f83: shr rdx, 0x3c
    rdx = t166;

    // 0x142c04f87: mov r11, r10
    r11 = v5814;

    // 0x142c04f8c: shr r11, cl
    r11 = t167;

    // 0x142c04f8f: mov ecx, edx
    rcx = t168;

    // 0x142c04f91: shr r11, cl
    r11 = t169;

    // 0x142c04f94: xor r11, r10
    r11 = t170;

    // 0x142c04f97: imul r11, r9
    r11 = t171;

    // 0x142c04f9b: xor r11, r8
    r11 = t172;

    // 0x142c04fa5: mov rax, r11
    rax = v5859;

    // 0x142c04fa8: sub rax, r14
    rax = v5877;

    // 0x142c04fab: sub rax, r15
    rax = v5879;

    // 0x142c04fae: sub rax, rbx
    rax = v5887;

    // 0x142c04fb1: sub rax, rdi
    rax = v5895;

    // 0x142c04fbe: add rcx, rax
    rcx = t173;

    // 0x142c04fc1: add r14, qword ptr [rbp - 0xa8]
    r14 = v4231;

    // 0x142c04fc8: add r14, r15
    r14 = v5921;

    // 0x142c04fcb: add r14, rbx
    r14 = v5929;

    // 0x142c04fce: add r14, rdi
    r14 = v5937;

    // 0x142c04fde: mov rdi, rsi
    rdi = v5801;

    // 0x142c04fec: add rax, rcx
    rax = v5955;

    // 0x142c05000: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x142c05018: mov rsi, r12
    rsi = v6020;

    // 0x142c0501b: mov r8, qword ptr [rbp - 0x50]
    r8 = v4244;

    // 0x142c0501f: sub rsi, r8
    rsi = t174;

    // 0x142c05022: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4937;

    // 0x142c05026: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4735;

    // 0x142c05031: mov rbx, rcx
    rbx = v6042;

    // 0x142c05041: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4378;

    // 0x142c05048: mov r10, rdx
    r10 = v6083;

    // 0x142c0504e: mov rcx, r8
    rcx = v6030;

    // 0x142c05051: add rcx, rsi
    rcx = v6094;

    // 0x142c05054: sub r10, rcx
    r10 = t175;

    // 0x142c05057: mov r11, rcx
    r11 = v6096;

    // 0x142c0505a: mov rax, qword ptr [rbp - 8]
    rax = v5362;

    // 0x142c05062: add rsi, r10
    rsi = v6116;

    // 0x142c05065: mov r15, r10
    r15 = v6116;

    // 0x142c0506b: mov r10, qword ptr [rbp - 0x28]
    r10 = v5401;

    // 0x142c05080: sub rcx, r11
    rcx = t176;

    // 0x142c05083: sub rcx, r15
    rcx = v6153;

    // 0x142c05086: sub rcx, rsi
    rcx = v6161;

    // 0x142c05093: add r8, rcx
    r8 = t177;

    // 0x142c05096: mov rcx, r15
    rcx = v6128;

    // 0x142c05099: add rcx, r11
    rcx = v6112;

    // 0x142c0509c: add rcx, rsi
    rcx = v6189;

    // 0x142c0509f: mov r15, rdi
    r15 = v5963;

    // 0x142c050a2: or r15, qword ptr [rbp - 0x18]
    r15 = v5682;

    // 0x142c050aa: add rcx, r8
    rcx = v6197;

    // 0x142c050be: mov r11, qword ptr [rbp - 0x58]
    r11 = v4257;

    // 0x142c050c2: sub rcx, r11
    rcx = t178;

    // 0x142c050cf: add rsi, rcx
    rsi = t179;

    // 0x142c050e3: sub rcx, r11
    rcx = t180;

    // 0x142c050e6: sub rcx, rsi
    rcx = v6279;

    // 0x142c050f3: add rdi, rcx
    rdi = t181;

    // 0x142c050fa: add rdi, rsi
    rdi = v6266;

    // 0x142c050fd: add r11, rdi
    r11 = v6246;

    // 0x142c05100: mov r8, r10
    r8 = v6138;

    // 0x142c05103: or r8, r15
    r8 = v6207;

    // 0x142c0510d: add rdi, r11
    rdi = v6317;

    // 0x142c05114: mov rcx, rdx
    rcx = v6083;

    // 0x142c05117: mov rax, qword ptr [rbp - 0x48]
    rax = v4270;

    // 0x142c0511b: or rcx, rax
    rcx = v6367;

    // 0x142c0511e: lea rsi, [rdx + rax]
    rsi = v6367;

    // 0x142c05122: mov r9, rsi
    r9 = v6376;

    // 0x142c05132: mov r10, rdx
    r10 = v6083;

    // 0x142c05138: and r9, rcx
    r9 = t182;

    // 0x142c0513b: mov r11, rax
    r11 = v6367;

    // 0x142c0513e: shr r11, 0x23
    r11 = t183;

    // 0x142c05148: or ebx, r11d
    rbx = t184;

    // 0x142c0514e: adc edx, r11d
    rdx = t185;

    // 0x142c05157: sbb edx, ebx
    rdx = t186;

    // 0x142c05159: shl rdx, 0x23
    rdx = t187;

    // 0x142c0515d: or rdx, rsi
    rdx = v6473;

    // 0x142c05160: sub rax, rdx
    rax = t188;

    // 0x142c05163: mov rdi, rdx
    rdi = v6480;

    // 0x142c05168: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5316;

    // 0x142c05179: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5238;

    // 0x142c05183: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4283;

    // 0x142c0518a: sub rcx, qword ptr [rbp - 0x30]
    rcx = t189;

    // 0x142c0518e: sub rcx, r13
    rcx = t190;

    // 0x142c0519b: add rdx, rcx
    rdx = t191;

    // 0x142c051a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v3349;

    // 0x142c051a7: or r10, r9
    r10 = v6556;

    // 0x142c051aa: mov rsi, r10
    rsi = v6558;

    // 0x142c051ad: mov r13, r10
    r13 = v6558;

    // 0x142c051b0: or rsi, r8
    rsi = v6565;

    // 0x142c051b3: imul rax, rsi
    rax = v6487;

    // 0x142c051b7: add rax, rdi
    rax = t192;

    // 0x142c051c5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4868;

    // 0x142c051cc: or r11, qword ptr [rbp - 0xe8]
    r11 = t193;

    // 0x142c051d3: setne bl
    rbx = t194;

    // 0x142c051d6: or bl, r10b
    rbx = t195;

    // 0x142c051d9: and bl, cl
    rbx = t196;

    // 0x142c051db: movzx eax, bl
    rax = t197;

    // 0x142c051de: or rax, r8
    rax = v6635;

    // 0x142c051e1: mov r8, qword ptr [rbp - 8]
    r8 = v5362;

    // 0x142c051e5: or rax, r8
    rax = v6637;

    // 0x142c051e8: imul rax, rdx
    rax = t198;

    // 0x142c051ec: add rax, r12
    rax = t199;

    // 0x142c051f3: mov rax, qword ptr [rbp - 0x80]
    rax = v4296;

    // 0x142c051f7: sub rax, rdi
    rax = t200;

    // 0x142c051fa: imul rax, rsi
    rax = v6678;

    // 0x142c051fe: add rax, rdi
    rax = t201;

    // 0x142c0520f: mov rax, qword ptr [rbp - 0xf0]
    rax = v4309;

    // 0x142c0521a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5801;

    // 0x142c05225: add rcx, rax
    rcx = v6711;

    // 0x142c05239: mov rax, qword ptr [rbp - 0xf8]
    rax = v4322;

    // 0x142c05240: sub rax, rcx
    rax = t202;

    // 0x142c0524d: add rdx, rax
    rdx = t203;

    // 0x142c05250: mov rax, qword ptr [rbp - 0x40]
    rax = v3279;

    // 0x142c05254: not al
    rax = t204;

    // 0x142c05256: mov rsi, r9
    rsi = v6556;

    // 0x142c05259: or sil, al
    rsi = t205;

    // 0x142c0525c: movzx eax, sil
    rax = t206;

    // 0x142c05260: and eax, 1
    rax = t207;

    // 0x142c05263: mov rsi, r13
    rsi = v6567;

    // 0x142c05266: and esi, eax
    rsi = t208;

    // 0x142c05268: or rsi, r15
    rsi = v6799;

    // 0x142c0526b: imul rsi, rdx
    rsi = t209;

    // 0x142c0527c: add rdx, rsi
    rdx = t210;

    // 0x142c0528d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4335;

    // 0x142c0529c: add rdx, rcx
    rdx = v6848;

    // 0x142c052a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4482;

    // 0x142c052b2: or rcx, r15
    rcx = v6207;

    // 0x142c052cd: add rcx, rax
    rcx = v6913;

    // 0x142c052d0: imul rcx, qword ptr [rbp - 0x60]
    rcx = t211;

    // 0x142c052de: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3912;

    // 0x142c052e5: mov r10, rdx
    r10 = v6940;

    // 0x142c052eb: mov rsi, rdx
    rsi = v6940;

    // 0x142c052fc: mov r8, rdi
    r8 = v6967;

    // 0x142c0530e: add r8, rax
    r8 = v6980;

    // 0x142c05318: mov rax, rcx
    rax = v7003;

    // 0x142c0531f: add rax, r8
    rax = v6995;

    // 0x142c0536d: mov r15, r11
    r15 = v7033;

    // 0x142c0537c: mov rax, rdx
    rax = v6940;

    // 0x142c05438: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142c0543c: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5980;

    // 0x142c05447: mov rax, qword ptr [rbp - 0x50]
    rax = v6218;

    // 0x142c05450: mov rax, qword ptr [rbp - 0x58]
    rax = v6346;

    // 0x142c05459: mov rax, qword ptr [rbp - 0x48]
    rax = v6580;

    // 0x142c05462: mov rax, qword ptr [rbp - 0x30]
    rax = v6657;

    // 0x142c0546e: mov rax, qword ptr [rbp - 0x80]
    rax = v6690;

    // 0x142c0547a: mov rax, qword ptr [rbp - 0x68]
    rax = v6723;

    // 0x142c05486: mov rax, qword ptr [rbp - 0x20]
    rax = v6827;

    // 0x142c05492: mov rax, qword ptr [rbp - 0x40]
    rax = v6858;

    // 0x142c0549e: mov rax, qword ptr [rbp - 0x70]
    rax = v6923;

    // 0x142c054c5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4361;

    // 0x142c054cc: sub rax, rdx
    rax = t212;

    // 0x142c054cf: add rax, rcx
    rax = t213;

    // 0x142c054d7: add rdx, rax
    rdx = v7639;

    // 0x142c054da: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4382;

    // 0x142c054e1: sub rsi, rdx
    rsi = t214;

    // 0x142c054e4: mov rcx, rdx
    rcx = v7661;

    // 0x142c054e7: mov r9, qword ptr [rbp - 8]
    r9 = v5362;

    // 0x142c054ef: add rax, rsi
    rax = v7683;

    // 0x142c054f2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4283;

    // 0x142c054f9: sub rdx, rcx
    rdx = t215;

    // 0x142c054fc: sub rdx, rsi
    rdx = v7697;

    // 0x142c054ff: add rsi, rcx
    rsi = v7679;

    // 0x142c05505: mov rcx, rax
    rcx = v7721;

    // 0x142c05508: mov r8, qword ptr [rbp - 0x28]
    r8 = v5401;

    // 0x142c05510: sub rdx, rcx
    rdx = v7705;

    // 0x142c05513: sub rax, rcx
    rax = v7721;

    // 0x142c05516: add rsi, rcx
    rsi = v7713;

    // 0x142c05519: mov r10, qword ptr [rbp - 0x18]
    r10 = v5682;

    // 0x142c05521: sub rax, rdx
    rax = v7745;

    // 0x142c05524: add rsi, rdx
    rsi = v7753;

    // 0x142c05527: mov r11, qword ptr [rbp - 0x90]
    r11 = v5801;

    // 0x142c05532: add rsi, rax
    rsi = v7775;

    // 0x142c05547: add rax, qword ptr [rbp - 0xe0]
    rax = t216;

    // 0x142c05563: add rcx, rax
    rcx = v7820;

    // 0x142c05578: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4482;

    // 0x142c0559b: add rdx, rcx
    rdx = v7865;

    // 0x142c055a6: sub rcx, rdx
    rcx = v7861;

    // 0x142c055b3: add rsi, rcx
    rsi = v7887;

    // 0x142c055bb: sub rcx, rsi
    rcx = v7879;

    // 0x142c055c8: add rdi, rcx
    rdi = v7909;

    // 0x142c055cf: sub rcx, rdi
    rcx = v7901;

    // 0x142c055d6: sub rcx, r8
    rcx = v7923;

    // 0x142c055d9: mov r9, r8
    r9 = v7931;

    // 0x142c055e6: add r8, rcx
    r8 = v7945;

    // 0x142c055ed: sub rcx, r8
    rcx = v7935;

    // 0x142c055f4: add rax, qword ptr [rbp - 0x120]
    rax = v3160;

    // 0x142c055fb: add rax, rdx
    rax = v7971;

    // 0x142c055fe: add rax, rsi
    rax = v7979;

    // 0x142c05601: add rax, rdi
    rax = v7987;

    // 0x142c05604: add rax, r9
    rax = v7995;

    // 0x142c05607: add rax, r8
    rax = v8003;

    // 0x142c0560a: add rax, rcx
    rax = v8011;

    // 0x142c05624: pop rbp
    rbp = v2057;

    // 0x14261bafe: mov rbp, rsp
    rbp = v8058;

    // 0x14261bb08: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14261bb17: mov r9, qword ptr [r12 + 0x198]
    r9 = v7832;

    // 0x14261bb42: mov rsi, rdx
    rsi = v8126;

    // 0x14261bb50: mov rdx, rcx
    rdx = v8080;

    // 0x14261bb73: imul rcx, rsi
    rcx = v8172;

    // 0x14261bb8a: mov rdi, rsi
    rdi = v8201;

    // 0x14261bbb1: mov r8, rdi
    r8 = v8203;

    // 0x14261bbb8: add rax, rcx
    rax = v8180;

    // 0x14261bbdf: mov r14, rsi
    r14 = v8296;

    // 0x14261bc0c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14261bc2f: add rsi, rdi
    rsi = v8359;

    // 0x14261bc44: mov rdi, qword ptr [r12]
    rdi = v7468;

    // 0x14261bc4c: mov rdi, qword ptr [r12 + 8]
    rdi = v7481;

    // 0x14261bc55: mov rdi, qword ptr [r12 + 0x30]
    rdi = v7494;

    // 0x14261bc61: mov rdi, qword ptr [r12 + 0x88]
    rdi = v7520;

    // 0x14261bc70: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7533;

    // 0x14261bc7f: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14261bc8e: mov r13, qword ptr [r12 + 0x108]
    r13 = v7546;

    // 0x14261bc9d: mov r11, qword ptr [r12 + 0x128]
    r11 = v7572;

    // 0x14261bcac: mov rdi, qword ptr [r12 + 0x150]
    rdi = v7585;

    // 0x14261bcbb: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7789;

    // 0x14261bcdb: mov rsi, r9
    rsi = v8093;

    // 0x14261bcf2: mov rax, rcx
    rax = v8563;

    // 0x14261bd1f: add r9, r10
    r9 = v8601;

    // 0x14261bd57: mov r8, r15
    r8 = v8141;

    // 0x14261bd8a: mov r10, rax
    r10 = v8724;

    // 0x14261bd8d: mov rax, r14
    rax = v8298;

    // 0x14261bdb7: mov r12, r15
    r12 = v8762;

    // 0x14261bdbd: lea r10, [r14 + r15]
    r10 = v8758;

    // 0x14261bdd9: add r10, r15
    r10 = v8834;

    // 0x14261bde0: mov r12, rax
    r12 = v8752;

    // 0x14261be53: mov rbx, rax
    rbx = v9040;

    // 0x14261be6b: mov rcx, r10
    rcx = v9062;

    // 0x14261be8c: mov rdx, rax
    rdx = v9092;

    // 0x14261be92: mov rcx, rax
    rcx = v9092;

    // 0x14261be9b: mov r9, rax
    r9 = v9092;

    // 0x14261bed5: mov r13, r9
    r13 = v9172;

    // 0x14261bedf: mov rdx, r13
    rdx = v9220;

    // 0x14261bee9: mov r8, rsi
    r8 = v8551;

    // 0x14261bef4: mov r15, r13
    r15 = v9220;

    // 0x14261bf1b: mov r13, r9
    r13 = v9172;

    // 0x14261bf25: mov rdx, r13
    rdx = v9310;

    // 0x14261bf2c: mov r14, r13
    r14 = v9310;

    // 0x14261bf5b: mov r11, r9
    r11 = v9172;

    // 0x14261bf65: mov rdx, r11
    rdx = v9381;

    // 0x14261bf6c: mov r13, r11
    r13 = v9381;

    // 0x14261bfa8: mov rdx, r9
    rdx = v9461;

    // 0x14261bfaf: mov r12, r9
    r12 = v9461;

    // 0x14261bfec: mov rbx, rax
    rbx = v9562;

    // 0x14261bff3: add rdi, qword ptr [rbp - 0x20]
    rdi = v8563;

    // 0x14261bff7: mov r14, rdi
    r14 = v9581;

    // 0x14261c015: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8427;

    // 0x14261c01c: mov r10, rdi
    r10 = v9611;

    // 0x14261c01f: xor r10, r9
    r10 = t217;

    // 0x14261c022: imul r10, r9
    r10 = t218;

    // 0x14261c026: mov rsi, r10
    rsi = v9622;

    // 0x14261c029: shr rsi, 0x3c
    rsi = t219;

    // 0x14261c02d: mov r12, r8
    r12 = v9235;

    // 0x14261c039: mov rax, r10
    rax = v9622;

    // 0x14261c03e: shr rax, cl
    rax = t220;

    // 0x14261c041: mov ecx, esi
    rcx = t221;

    // 0x14261c043: shr rax, cl
    rax = t222;

    // 0x14261c04a: add r11, qword ptr [rbp - 0x38]
    r11 = v8724;

    // 0x14261c04e: mov r15, r11
    r15 = v9679;

    // 0x14261c051: xor rax, r10
    rax = t223;

    // 0x14261c054: imul rax, r9
    rax = t224;

    // 0x14261c062: mov r9, rdi
    r9 = v9611;

    // 0x14261c065: xor r9, r8
    r9 = t225;

    // 0x14261c068: imul r9, r8
    r9 = t226;

    // 0x14261c06c: mov rsi, r9
    rsi = v9711;

    // 0x14261c06f: shr rsi, 0x3c
    rsi = t227;

    // 0x14261c073: mov r10, r9
    r10 = v9711;

    // 0x14261c078: shr r10, cl
    r10 = t228;

    // 0x14261c07b: mov ecx, esi
    rcx = t229;

    // 0x14261c07d: shr r10, cl
    r10 = t230;

    // 0x14261c080: xor r10, r9
    r10 = t231;

    // 0x14261c083: imul r10, r8
    r10 = t232;

    // 0x14261c087: xor r10, rax
    r10 = t233;

    // 0x14261c094: add r8, r10
    r8 = t234;

    // 0x14261c0a1: mov r10, rdi
    r10 = v9611;

    // 0x14261c0a4: xor r10, r9
    r10 = t235;

    // 0x14261c0a7: imul r10, r9
    r10 = t236;

    // 0x14261c0ab: mov rsi, r10
    rsi = v9784;

    // 0x14261c0ae: shr rsi, 0x3c
    rsi = t237;

    // 0x14261c0b2: mov r11, r10
    r11 = v9784;

    // 0x14261c0b7: shr r11, cl
    r11 = t238;

    // 0x14261c0ba: mov ecx, esi
    rcx = t239;

    // 0x14261c0bc: shr r11, cl
    r11 = t240;

    // 0x14261c0bf: xor r11, r10
    r11 = t241;

    // 0x14261c0c2: imul r11, r9
    r11 = t242;

    // 0x14261c0c6: xor r11, rax
    r11 = t243;

    // 0x14261c0d3: xor r10, r11
    r10 = t244;

    // 0x14261c0e0: mov r11, rdi
    r11 = v9611;

    // 0x14261c0e3: xor r11, r9
    r11 = t245;

    // 0x14261c0e6: imul r11, r9
    r11 = t246;

    // 0x14261c0ea: mov rsi, r11
    rsi = v9856;

    // 0x14261c0ed: shr rsi, 0x3c
    rsi = t247;

    // 0x14261c0f1: mov rbx, r11
    rbx = v9856;

    // 0x14261c0f6: shr rbx, cl
    rbx = t248;

    // 0x14261c0f9: mov ecx, esi
    rcx = t249;

    // 0x14261c0fb: shr rbx, cl
    rbx = t250;

    // 0x14261c0fe: xor rbx, r11
    rbx = t251;

    // 0x14261c101: imul rbx, r9
    rbx = t252;

    // 0x14261c105: xor rbx, rax
    rbx = t253;

    // 0x14261c112: xor rcx, rbx
    rcx = t254;

    // 0x14261c115: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8752;

    // 0x14261c12c: or rcx, r10
    rcx = t255;

    // 0x14261c12f: sete r9b
    r9 = t256;

    // 0x14261c13d: mov r11, rdi
    r11 = v9611;

    // 0x14261c140: xor r11, r10
    r11 = t257;

    // 0x14261c143: imul r11, r10
    r11 = t258;

    // 0x14261c147: mov rsi, r11
    rsi = v9976;

    // 0x14261c14a: shr rsi, 0x3c
    rsi = t259;

    // 0x14261c14e: mov r14, r11
    r14 = v9976;

    // 0x14261c153: shr r14, cl
    r14 = t260;

    // 0x14261c156: mov ecx, esi
    rcx = t261;

    // 0x14261c158: shr r14, cl
    r14 = t262;

    // 0x14261c15b: xor r14, r11
    r14 = t263;

    // 0x14261c15e: imul r14, r10
    r14 = t264;

    // 0x14261c162: xor r14, rax
    r14 = t265;

    // 0x14261c174: sete bl
    rbx = t266;

    // 0x14261c177: and ebx, r9d
    rbx = t267;

    // 0x14261c17a: imul rbx, r8
    rbx = t268;

    // 0x14261c188: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8466;

    // 0x14261c18f: mov rax, rdi
    rax = v10061;

    // 0x14261c192: xor rax, r9
    rax = v10059;

    // 0x14261c199: mov rsi, rax
    rsi = v10072;

    // 0x14261c1a0: mov r15, r12
    r15 = v9635;

    // 0x14261c1ac: mov r8, rax
    r8 = v10072;

    // 0x14261c1c6: mov r11, rdi
    r11 = v10061;

    // 0x14261c1c9: mov r14, rdi
    r14 = v10061;

    // 0x14261c1cc: xor r11, r10
    r11 = v10131;

    // 0x14261c1d3: mov rsi, r11
    rsi = v10144;

    // 0x14261c1da: mov rax, r11
    rax = v10144;

    // 0x14261c1ff: mov r10, rdi
    r10 = v10061;

    // 0x14261c202: xor r10, r9
    r10 = v10199;

    // 0x14261c209: mov rsi, r10
    rsi = v10210;

    // 0x14261c210: mov r11, r10
    r11 = v10210;

    // 0x14261c241: mov r8, rsi
    r8 = v10272;

    // 0x14261c244: mov rsi, r12
    rsi = v9635;

    // 0x14261c253: mov r15, qword ptr [rbp - 0x40]
    r15 = v8126;

    // 0x14261c268: sub r13, rbx
    r13 = t269;

    // 0x14261c26b: add r13, 0x5c21
    r13 = t270;

    // 0x14261c272: imul r13, rdi
    r13 = v10328;

    // 0x14261c28b: mov r10, r14
    r10 = v10135;

    // 0x14261c28e: xor r10, r9
    r10 = v10360;

    // 0x14261c295: mov rsi, r10
    rsi = v10371;

    // 0x14261c29c: mov r11, r10
    r11 = v10371;

    // 0x14261c2cf: mov rdi, rcx
    rdi = v10456;

    // 0x14261c2dc: mov r9, r14
    r9 = v10135;

    // 0x14261c2df: xor r9, r8
    r9 = v10460;

    // 0x14261c2e6: mov rsi, r9
    rsi = v10471;

    // 0x14261c2ed: mov r11, r9
    r11 = v10471;

    // 0x14261c30e: mov rax, qword ptr [rbp - 0x48]
    rax = v8401;

    // 0x14261c312: add rax, rbx
    rax = t271;

    // 0x14261c319: add rbx, r13
    rbx = t272;

    // 0x14261c31c: sub r11, rbx
    r11 = t273;

    // 0x14261c329: add r10, r11
    r10 = t274;

    // 0x14261c33a: imul r8, qword ptr [rbp - 0xb0]
    r8 = t275;

    // 0x14261c34c: mov r11, r8
    r11 = v10593;

    // 0x14261c34f: xor r11, r9
    r11 = t276;

    // 0x14261c352: imul r11, r9
    r11 = t277;

    // 0x14261c356: mov rsi, r11
    rsi = v10608;

    // 0x14261c359: shr rsi, 0x3c
    rsi = t278;

    // 0x14261c36a: mov rax, r11
    rax = v10608;

    // 0x14261c36f: shr rax, cl
    rax = t279;

    // 0x14261c372: mov ecx, esi
    rcx = t280;

    // 0x14261c374: shr rax, cl
    rax = t281;

    // 0x14261c377: xor rax, r11
    rax = t282;

    // 0x14261c37a: imul rax, r9
    rax = t283;

    // 0x14261c388: mov r14, r8
    r14 = v10593;

    // 0x14261c38b: xor r14, r11
    r14 = t284;

    // 0x14261c38e: imul r14, r11
    r14 = t285;

    // 0x14261c392: mov rsi, r14
    rsi = v10692;

    // 0x14261c395: shr rsi, 0x3c
    rsi = t286;

    // 0x14261c399: mov r9, r14
    r9 = v10692;

    // 0x14261c39e: shr r9, cl
    r9 = t287;

    // 0x14261c3a1: mov ecx, esi
    rcx = t288;

    // 0x14261c3a3: shr r9, cl
    r9 = t289;

    // 0x14261c3a6: xor r9, r14
    r9 = t290;

    // 0x14261c3a9: imul r9, r11
    r9 = t291;

    // 0x14261c3ad: xor rax, r9
    rax = t292;

    // 0x14261c3ba: xor r11, rax
    r11 = t293;

    // 0x14261c3c7: mov r14, r8
    r14 = v10593;

    // 0x14261c3ca: xor r14, rax
    r14 = t294;

    // 0x14261c3cd: imul r14, rax
    r14 = t295;

    // 0x14261c3d1: mov rsi, r14
    rsi = v10764;

    // 0x14261c3d4: shr rsi, 0x3c
    rsi = t296;

    // 0x14261c3d8: mov r15, r14
    r15 = v10764;

    // 0x14261c3dd: shr r15, cl
    r15 = t297;

    // 0x14261c3e0: mov ecx, esi
    rcx = t298;

    // 0x14261c3e2: shr r15, cl
    r15 = t299;

    // 0x14261c3e5: xor r15, r14
    r15 = t300;

    // 0x14261c3e8: imul r15, rax
    r15 = t301;

    // 0x14261c3ec: xor r15, r9
    r15 = t302;

    // 0x14261c3f9: xor rcx, r15
    rcx = t303;

    // 0x14261c40a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8203;

    // 0x14261c411: add rbx, r10
    rbx = v10563;

    // 0x14261c41e: sub r10, rbx
    r10 = t304;

    // 0x14261c437: or rcx, r11
    rcx = t305;

    // 0x14261c43a: sete r14b
    r14 = t306;

    // 0x14261c43e: and r14b, dil
    r14 = t307;

    // 0x14261c44b: mov r15, r8
    r15 = v10593;

    // 0x14261c44e: xor r15, r11
    r15 = t308;

    // 0x14261c451: imul r15, r11
    r15 = t309;

    // 0x14261c455: mov rsi, r15
    rsi = v10924;

    // 0x14261c458: shr rsi, 0x3c
    rsi = t310;

    // 0x14261c45c: mov r12, r15
    r12 = v10924;

    // 0x14261c461: shr r12, cl
    r12 = t311;

    // 0x14261c464: mov ecx, esi
    rcx = t312;

    // 0x14261c466: shr r12, cl
    r12 = t313;

    // 0x14261c469: xor r12, r15
    r12 = t314;

    // 0x14261c46c: imul r12, r11
    r12 = t315;

    // 0x14261c470: xor r12, r9
    r12 = t316;

    // 0x14261c482: sete al
    rax = t317;

    // 0x14261c48f: xor r8, r15
    r8 = t318;

    // 0x14261c492: imul r8, r15
    r8 = t319;

    // 0x14261c496: mov rsi, r8
    rsi = v11004;

    // 0x14261c499: shr rsi, 0x3c
    rsi = t320;

    // 0x14261c49d: mov r11, r8
    r11 = v11004;

    // 0x14261c4a2: shr r11, cl
    r11 = t321;

    // 0x14261c4a5: mov ecx, esi
    rcx = t322;

    // 0x14261c4a7: shr r11, cl
    r11 = t323;

    // 0x14261c4b7: xor r11, r8
    r11 = t324;

    // 0x14261c4ba: imul r11, r15
    r11 = t325;

    // 0x14261c4be: xor r11, r9
    r11 = t326;

    // 0x14261c4c1: mov r8, r11
    r8 = v11069;

    // 0x14261c4c4: sub r8, rbx
    r8 = t327;

    // 0x14261c4c7: sub r8, r10
    r8 = v11078;

    // 0x14261c4d4: mov r10, qword ptr [rbp - 0x98]
    r10 = v8453;

    // 0x14261c4db: mov r12, r10
    r12 = v11096;

    // 0x14261c4de: xor r12, rdi
    r12 = t328;

    // 0x14261c4e1: imul r12, rdi
    r12 = t329;

    // 0x14261c4e5: mov rdx, r12
    rdx = v11107;

    // 0x14261c4e8: shr rdx, 0x3c
    rdx = t330;

    // 0x14261c4ec: mov r9, r12
    r9 = v11107;

    // 0x14261c4f4: shr r9, cl
    r9 = t331;

    // 0x14261c4f7: mov ecx, edx
    rcx = t332;

    // 0x14261c4f9: shr r9, cl
    r9 = t333;

    // 0x14261c506: add rsi, r8
    rsi = t334;

    // 0x14261c513: mov rdx, r10
    rdx = v11096;

    // 0x14261c516: xor rdx, r15
    rdx = t335;

    // 0x14261c519: imul rdx, r15
    rdx = t336;

    // 0x14261c51d: mov r14, rdx
    r14 = v11164;

    // 0x14261c520: shr r14, 0x3c
    r14 = t337;

    // 0x14261c524: mov r8, rdx
    r8 = v11164;

    // 0x14261c529: shr r8, cl
    r8 = t338;

    // 0x14261c52c: mov ecx, r14d
    rcx = t339;

    // 0x14261c52f: shr r8, cl
    r8 = t340;

    // 0x14261c532: xor r9, r12
    r9 = t341;

    // 0x14261c535: imul r9, rdi
    r9 = t342;

    // 0x14261c539: xor r8, rdx
    r8 = t343;

    // 0x14261c53c: imul r8, r15
    r8 = t344;

    // 0x14261c540: xor r9, r8
    r9 = t345;

    // 0x14261c54d: mov r14, r10
    r14 = v11096;

    // 0x14261c550: xor r14, rdi
    r14 = t346;

    // 0x14261c553: imul r14, rdi
    r14 = t347;

    // 0x14261c557: mov rdx, r14
    rdx = v11238;

    // 0x14261c55a: shr rdx, 0x3c
    rdx = t348;

    // 0x14261c55e: mov r15, r14
    r15 = v11238;

    // 0x14261c563: shr r15, cl
    r15 = t349;

    // 0x14261c566: mov ecx, edx
    rcx = t350;

    // 0x14261c568: shr r15, cl
    r15 = t351;

    // 0x14261c575: xor rcx, r9
    rcx = t352;

    // 0x14261c578: xor r15, r14
    r15 = t353;

    // 0x14261c57b: imul r15, rdi
    r15 = t354;

    // 0x14261c57f: xor r15, r8
    r15 = t355;

    // 0x14261c58c: xor r9, r15
    r9 = t356;

    // 0x14261c58f: or r9, rcx
    r9 = t357;

    // 0x14261c59c: xor r10, rdi
    r10 = t358;

    // 0x14261c59f: imul r10, rdi
    r10 = t359;

    // 0x14261c5a3: mov rdx, r10
    rdx = v11324;

    // 0x14261c5a6: shr rdx, 0x3c
    rdx = t360;

    // 0x14261c5aa: mov r15, r10
    r15 = v11324;

    // 0x14261c5af: shr r15, cl
    r15 = t361;

    // 0x14261c5b2: mov ecx, edx
    rcx = t362;

    // 0x14261c5b4: shr r15, cl
    r15 = t363;

    // 0x14261c5b7: xor r15, r10
    r15 = t364;

    // 0x14261c5ba: imul r15, rdi
    r15 = t365;

    // 0x14261c5be: xor r15, r8
    r15 = t366;

    // 0x14261c5cb: xor rdx, r15
    rdx = t367;

    // 0x14261c5ce: mov r10, qword ptr [rbp - 0xc8]
    r10 = v11040;

    // 0x14261c5d9: mov r14, qword ptr [rbp - 0x80]
    r14 = v9635;

    // 0x14261c5e0: mov rax, qword ptr [rbp - 0x18]
    rax = v8752;

    // 0x14261c5e7: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10882;

    // 0x14261c5ee: add rbx, r8
    rbx = v10851;

    // 0x14261c5f1: add rbx, rsi
    rbx = v11406;

    // 0x14261c5fe: sub rcx, rbx
    rcx = t368;

    // 0x14261c60d: or rdx, r9
    rdx = t369;

    // 0x14261c610: setne dl
    rdx = t370;

    // 0x14261c613: and dl, al
    rdx = t371;

    // 0x14261c61f: add rbx, rcx
    rbx = v11414;

    // 0x14261c62c: sub rdx, rbx
    rdx = t372;

    // 0x14261c62f: add r13, qword ptr [rbp - 0x40]
    r13 = t373;

    // 0x14261c633: add r13, qword ptr [rbp - 0xd0]
    r13 = v11503;

    // 0x14261c63a: add r13, r8
    r13 = v11511;

    // 0x14261c63d: add r13, rsi
    r13 = v11519;

    // 0x14261c640: add r13, rcx
    r13 = v11527;

    // 0x14261c651: add r13, rax
    r13 = t374;

    // 0x14261c654: add r13, rdx
    r13 = v11549;

    // 0x14261c668: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8080;

    // 0x14261c66f: mov rax, qword ptr [rbp - 0x28]
    rax = v8414;

    // 0x14261c673: sub rax, rbx
    rax = t375;

    // 0x14261c676: sub rax, rdx
    rax = t376;

    // 0x14261c683: add r12, rax
    r12 = t377;

    // 0x14261c686: mov r9b, byte ptr [rbp - 0x38]
    r9 = t378;

    // 0x14261c68e: or r9b, sil
    r9 = t378;

    // 0x14261c691: mov rax, qword ptr [rbp - 0xd8]
    rax = v10438;

    // 0x14261c69c: mov rax, qword ptr [rbp - 0xa8]
    rax = v9040;

    // 0x14261c6aa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8975;

    // 0x14261c6b1: mov rax, qword ptr [rbp - 0x10]
    rax = v9919;

    // 0x14261c6bc: mov rax, qword ptr [rbp - 0x68]
    rax = v9934;

    // 0x14261c6dc: mov rax, qword ptr [rbp - 0x48]
    rax = v8401;

    // 0x14261c6f4: add r15, r11
    r15 = t379;

    // 0x14261c6f7: mov r8, qword ptr [rbp - 0x58]
    r8 = v10506;

    // 0x14261c6fb: mov rdi, r8
    rdi = v11739;

    // 0x14261c6fe: mov rax, qword ptr [rbp - 0x20]
    rax = v10300;

    // 0x14261c702: or rdi, rax
    rdi = v11743;

    // 0x14261c713: imul r11, rax
    r11 = v11763;

    // 0x14261c721: imul rax, rdi
    rax = v11769;

    // 0x14261c73a: mov r13, r10
    r13 = v11385;

    // 0x14261c741: sub rax, rdi
    rax = v11771;

    // 0x14261c751: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10869;

    // 0x14261c760: sub rax, r8
    rax = v11806;

    // 0x14261c77c: or r13, rdi
    r13 = v11824;

    // 0x14261c799: mov r14, qword ptr [rbp - 0x60]
    r14 = v11432;

    // 0x14261c79d: mov rsi, r14
    rsi = v11926;

    // 0x14261c7a0: or rsi, r10
    rsi = v11924;

    // 0x14261c7a3: or rsi, r13
    rsi = v11885;

    // 0x14261c7a6: mov r9, qword ptr [rbp - 0x30]
    r9 = v11467;

    // 0x14261c7aa: or rsi, r9
    rsi = v11944;

    // 0x14261c7b1: add rax, r12
    rax = v11902;

    // 0x14261c7b4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v7466;

    // 0x14261c7bb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11557;

    // 0x14261c7e1: mov rax, qword ptr [rbp - 0x80]
    rax = v9635;

    // 0x14261c804: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v8427;

    // 0x14261c80b: sub rbx, rax
    rbx = t380;

    // 0x14261c80e: or r10, r13
    r10 = v11885;

    // 0x14261c811: mov rdi, r10
    rdi = v12058;

    // 0x14261c81b: add rax, rdi
    rax = v12041;

    // 0x14261c81e: sub rcx, rdi
    rcx = v12071;

    // 0x14261c821: sub rbx, rdi
    rbx = v12050;

    // 0x14261c828: add rax, rcx
    rax = v12079;

    // 0x14261c82b: sub rbx, rcx
    rbx = v12095;

    // 0x14261c832: add rbx, rax
    rbx = v12107;

    // 0x14261c83a: mov rax, qword ptr [rbp - 0x100]
    rax = v8440;

    // 0x14261c841: sub rax, qword ptr [rbp - 0x88]
    rax = t381;

    // 0x14261c848: sub rax, r8
    rax = t382;

    // 0x14261c84b: mov rcx, rax
    rcx = v12156;

    // 0x14261c858: add rax, rcx
    rax = t383;

    // 0x14261c85f: add rax, rdx
    rax = v12033;

    // 0x14261c874: mov rax, qword ptr [rbp - 0x80]
    rax = v9635;

    // 0x14261c886: mov rax, qword ptr [rbp - 0x98]
    rax = v8453;

    // 0x14261c88d: sub rax, rdx
    rax = t384;

    // 0x14261c894: add rax, rdx
    rax = v12227;

    // 0x14261c8a9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9040;

    // 0x14261c8b4: add rax, qword ptr [rbp - 0x90]
    rax = v12271;

    // 0x14261c8d5: or rdx, r9
    rdx = v12300;

    // 0x14261c8d8: imul rax, rdx
    rax = v12275;

    // 0x14261c8f1: imul rax, rdx
    rax = v12337;

    // 0x14261c92e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8492;

    // 0x14261c935: sub rax, rdx
    rax = v12370;

    // 0x14261c938: mov rdi, r14
    rdi = v11926;

    // 0x14261c93f: sub rcx, rdx
    rcx = v12376;

    // 0x14261c942: add rdx, rax
    rdx = v12392;

    // 0x14261c945: sub rcx, rax
    rcx = v12396;

    // 0x14261c94c: add rcx, rdx
    rcx = v12404;

    // 0x14261c957: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8505;

    // 0x14261c95e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11745;

    // 0x14261c962: imul rcx, rdx
    rcx = v12443;

    // 0x14261c970: imul rax, rcx
    rax = t385;

    // 0x14261c974: mov rsi, rcx
    rsi = v12447;

    // 0x14261c977: add rax, rdx
    rax = t386;

    // 0x14261c984: imul rdx, rcx
    rdx = t387;

    // 0x14261c992: imul rcx, rsi
    rcx = t388;

    // 0x14261c996: add rdx, rcx
    rdx = t389;

    // 0x14261c99d: add rax, rdx
    rax = v12459;

    // 0x14261c9a0: sub rcx, rdx
    rcx = v12475;

    // 0x14261c9a3: mov r14, qword ptr [rbp - 0x108]
    r14 = v8518;

    // 0x14261c9aa: sub r14, r8
    r14 = t390;

    // 0x14261c9b7: add r14, rdx
    r14 = t391;

    // 0x14261c9be: add r8, r10
    r8 = v12203;

    // 0x14261c9c1: mov r13, qword ptr [rbp - 0x78]
    r13 = v11665;

    // 0x14261c9cf: sub r14, r13
    r14 = v12519;

    // 0x14261c9d2: sub r14, r10
    r14 = v12561;

    // 0x14261c9d5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11702;

    // 0x14261c9d9: sub rsi, r15
    rsi = v12577;

    // 0x14261c9ed: mov r9, rdi
    r9 = v12390;

    // 0x14261c9f0: sub rsi, rdx
    rsi = v12579;

    // 0x14261ca00: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11841;

    // 0x14261ca04: sub rsi, qword ptr [rbp - 0x28]
    rsi = v12621;

    // 0x14261ca19: sub rsi, rdi
    rsi = v12623;

    // 0x14261ca30: mov r10, qword ptr [rbp - 0x30]
    r10 = v11467;

    // 0x14261ca40: or r10, r9
    r10 = v12601;

    // 0x14261ca47: add r10, rax
    r10 = v12491;

    // 0x14261ca52: add r13, r8
    r13 = v12531;

    // 0x14261ca62: add rax, r14
    rax = v12725;

    // 0x14261ca6d: add r15, qword ptr [rbp - 0x10]
    r15 = v11682;

    // 0x14261ca71: add r15, rdx
    r15 = v12752;

    // 0x14261ca81: add rax, rbx
    rax = v12770;

    // 0x14261ca96: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8336;

    // 0x14261caa0: add rax, qword ptr [rbp - 0x40]
    rax = t392;

    // 0x14261caaf: add r11, qword ptr [rbp - 0x68]
    r11 = v12828;

    // 0x14261cab3: add r11, qword ptr [rbp - 0x58]
    r11 = v12836;

    // 0x14261cab7: add r11, qword ptr [rbp - 0x28]
    r11 = v12844;

    // 0x14261cabb: add r11, rdi
    r11 = v12852;

    // 0x14261cabe: add r11, rsi
    r11 = v12860;

    // 0x14261cac1: add r11, qword ptr [rbp - 0x18]
    r11 = t393;

    // 0x14261cacf: add rax, r11
    rax = t394;

    // 0x14261cad9: pop rbp
    rbp = v8053;

    // 0x14039313e: mov rsp, r12
    rsp = v11965;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11957;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12127;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7507;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12180;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12248;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12318;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12353;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7559;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12424;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12696;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12733;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v12952;

    // 0x14038d0c9: pop rax
    rax = v13220;

    // 0x14038d18b: pop rbx
    rbx = v12970;

    // 0x14038d18c: pop rax
    rax = v13267;

    // 0x142537a08: mov rax, qword ptr [r12]
    rax = v13616;

    // 0x141395736: mov rbp, rsp
    rbp = v13709;

    // 0x141395740: mov r8, qword ptr [r12 + 0xa8]
    r8 = v13254;

    // 0x141395748: mov rdx, qword ptr [r12 + 0x170]
    rdx = v12976;

    // 0x141395757: mov r14, qword ptr [r12 + 0x198]
    r14 = v13670;

    // 0x1413957ad: mov r15, rsi
    r15 = v13834;

    // 0x1413957be: mov rsi, r8
    rsi = v13731;

    // 0x1413957c1: mov rax, rdi
    rax = v13851;

    // 0x141395800: mov rbx, rax
    rbx = v13890;

    // 0x14139580e: mov rdx, rax
    rdx = v13933;

    // 0x141395815: mov r11, rax
    r11 = v13933;

    // 0x141395834: mov r11, rbx
    r11 = v13913;

    // 0x14139583e: mov rdx, r11
    rdx = v13988;

    // 0x141395845: mov rbx, r11
    rbx = v13988;

    // 0x141395854: shr rbx, cl
    rbx = v14012;

    // 0x141395875: mov r8, qword ptr [r12 + 0x30]
    r8 = v12926;

    // 0x1413958c3: mov r13, r15
    r13 = v13836;

    // 0x1413958c6: or r13, qword ptr [rbp - 0x20]
    r13 = v14190;

    // 0x1413958ca: imul r10, r13
    r10 = v13873;

    // 0x1413958ce: mov r11, rsi
    r11 = v13859;

    // 0x1413958e2: add rcx, qword ptr [r12 + 0x128]
    rcx = v14215;

    // 0x1413958f4: mov rax, qword ptr [r12]
    rax = v13649;

    // 0x1413958ff: mov rax, qword ptr [r12 + 8]
    rax = v12920;

    // 0x14139590b: mov rax, qword ptr [r12 + 0x88]
    rax = v12940;

    // 0x141395917: mov rax, qword ptr [r12 + 0xc0]
    rax = v13329;

    // 0x141395926: mov rax, qword ptr [r12 + 0xe8]
    rax = v12950;

    // 0x141395932: mov rax, qword ptr [r12 + 0xf0]
    rax = v13345;

    // 0x141395941: mov rax, qword ptr [r12 + 0x158]
    rax = v12972;

    // 0x14139595a: mov rcx, qword ptr [rax + r9]
    rcx = v11650;

    // 0x141395968: mov rdx, rcx
    rdx = v14339;

    // 0x14139598b: mov rax, r9
    rax = v14354;

    // 0x1413959a2: mov rdx, r8
    rdx = v14413;

    // 0x1413959a8: imul rdx, r13
    rdx = v14417;

    // 0x1413959cc: imul r10, r13
    r10 = v14450;

    // 0x1413959d3: mov r15, r11
    r15 = v14203;

    // 0x1413959ea: mov rdx, qword ptr [rdi + rdx]
    rdx = v11650;

    // 0x1413959f2: mov rdi, rdx
    rdi = v14493;

    // 0x141395a10: mov r11, rbx
    r11 = v14085;

    // 0x141395a38: mov r9, r8
    r9 = v14413;

    // 0x141395a3e: imul r9, r13
    r9 = v14636;

    // 0x141395aa3: mov r10, qword ptr [rbp - 0x10]
    r10 = v13890;

    // 0x141395aa7: mov rdi, r10
    rdi = v14791;

    // 0x141395ab1: mov rdx, rdi
    rdx = v14802;

    // 0x141395ab8: mov r11, rdi
    r11 = v14802;

    // 0x141395adb: mov rdi, r10
    rdi = v14791;

    // 0x141395ade: mov r15, r10
    r15 = v14791;

    // 0x141395ae8: mov rdx, rdi
    rdx = v14861;

    // 0x141395aef: mov r10, rdi
    r10 = v14861;

    // 0x141395b2f: mov rsi, r15
    rsi = v14852;

    // 0x141395b32: mov r10, r15
    r10 = v14852;

    // 0x141395b3c: mov rdx, r10
    rdx = v14964;

    // 0x141395b43: mov r15, r10
    r15 = v14964;

    // 0x141395b87: mov r10, rsi
    r10 = v14953;

    // 0x141395b91: mov rdx, r10
    rdx = v15076;

    // 0x141395b98: mov r15, r10
    r15 = v15076;

    // 0x141395be5: mov r12, rsi
    r12 = v15195;

    // 0x141395beb: sub r12, r9
    r12 = v15199;

    // 0x141395bee: imul r12, r13
    r12 = v15207;

    // 0x141395bf2: add r9, r8
    r9 = v14730;

    // 0x141395c32: mov rdi, rdx
    rdi = v15286;

    // 0x141395c46: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14203;

    // 0x141395c70: mov r13, r14
    r13 = v13746;

    // 0x141395c8c: sub r8, rax
    r8 = v15338;

    // 0x141395c8f: add r14, r8
    r14 = v15383;

    // 0x141395c92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13804;

    // 0x141395c9a: add r14, rax
    r14 = v15379;

    // 0x141395caa: mov rdi, r13
    rdi = v15355;

    // 0x141395cf5: mov r10, qword ptr [rbp - 0x80]
    r10 = v14298;

    // 0x141395cf9: mov rsi, r10
    rsi = v15483;

    // 0x141395d03: mov r13, rsi
    r13 = v15494;

    // 0x141395d12: mov rax, rsi
    rax = v15494;

    // 0x141395d20: add rbx, r15
    rbx = v15469;

    // 0x141395d2d: mov r15, r10
    r15 = v15483;

    // 0x141395d37: mov r8, r15
    r8 = v15563;

    // 0x141395d3e: mov r13, r15
    r13 = v15563;

    // 0x141395d67: mov r9, r10
    r9 = v15483;

    // 0x141395d71: mov rsi, r9
    rsi = v15636;

    // 0x141395d78: mov rdi, r9
    rdi = v15636;

    // 0x141395da6: mov r8, r10
    r8 = v15483;

    // 0x141395db0: mov rsi, r8
    rsi = v15708;

    // 0x141395db7: mov r9, r8
    r9 = v15708;

    // 0x141395de8: lea r11, [r14 + rbp]
    r11 = v13721;

    // 0x141395e11: mov r8, r10
    r8 = v15824;

    // 0x141395e18: mov r9, r10
    r9 = v15824;

    // 0x141395e26: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15219;

    // 0x141395e2a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15240;

    // 0x141395e61: mov r10, qword ptr [rbp - 0x70]
    r10 = v14272;

    // 0x141395e65: mov r9, r10
    r9 = v15929;

    // 0x141395e6f: mov rsi, r9
    rsi = v15940;

    // 0x141395e76: mov r14, qword ptr [rbp - 0x48]
    r14 = v15355;

    // 0x141395e83: mov rdi, r9
    rdi = v15940;

    // 0x141395e9e: mov r11, r10
    r11 = v15929;

    // 0x141395ea8: mov rsi, r11
    rsi = v16007;

    // 0x141395eaf: mov rbx, r11
    rbx = v16007;

    // 0x141395ed7: mov r11, r10
    r11 = v15929;

    // 0x141395eda: mov r8, r10
    r8 = v15929;

    // 0x141395ee4: mov rsi, r8
    rsi = v16082;

    // 0x141395eeb: mov r9, r8
    r9 = v16082;

    // 0x141395f05: mov rsi, rcx
    rsi = v16117;

    // 0x141395f30: mov r10, qword ptr [rbp - 0x40]
    r10 = v15286;

    // 0x141395f45: sub rax, r13
    rax = v16197;

    // 0x141395f52: mov rbx, rax
    rbx = v16215;

    // 0x141395f59: mov rax, rsi
    rax = v16124;

    // 0x141395f6c: mov r9, r11
    r9 = v16071;

    // 0x141395f6f: mov r14, r11
    r14 = v16071;

    // 0x141395f79: mov rsi, r9
    rsi = v16256;

    // 0x141395f80: mov r11, r9
    r11 = v16256;

    // 0x141395f94: mov rsi, r10
    rsi = v16177;

    // 0x141395fb6: mov r10, rax
    r10 = v16343;

    // 0x141395fc7: mov r9, r14
    r9 = v16247;

    // 0x141395fd1: mov rsi, r9
    rsi = v16360;

    // 0x141395fd8: mov r11, r9
    r11 = v16360;

    // 0x141395fe8: mov r15, r10
    r15 = v16393;

    // 0x141396000: mov rax, qword ptr [rbp - 0xb0]
    rax = v14246;

    // 0x141396007: add rax, r13
    rax = v16442;

    // 0x14139600e: add r13, rbx
    r13 = v16219;

    // 0x141396011: mov rdi, r11
    rdi = v16424;

    // 0x141396014: sub rdi, r13
    rdi = v16471;

    // 0x141396021: mov r10, qword ptr [rbp - 0x78]
    r10 = v14493;

    // 0x141396025: mov r8, r10
    r8 = v16483;

    // 0x14139602f: mov rdx, r8
    rdx = v16494;

    // 0x141396036: mov rsi, r8
    rsi = v16494;

    // 0x14139605d: mov r11, r10
    r11 = v16483;

    // 0x141396067: mov rdx, r11
    rdx = v16550;

    // 0x14139606e: mov rdi, r11
    rdi = v16550;

    // 0x141396096: mov r8, r10
    r8 = v16483;

    // 0x1413960a0: mov rdx, r8
    rdx = v16623;

    // 0x1413960a7: mov r9, r8
    r9 = v16623;

    // 0x1413960db: mov r11, rax
    r11 = v16692;

    // 0x1413960ef: mov rdi, r10
    rdi = v16483;

    // 0x1413960f9: mov rdx, rdi
    rdx = v16723;

    // 0x141396100: mov r8, rdi
    r8 = v16723;

    // 0x141396122: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13804;

    // 0x141396128: mov r9, qword ptr [rbp - 0x48]
    r9 = v15355;

    // 0x14139612f: add r13, r14
    r13 = v16774;

    // 0x14139613c: sub r14, r13
    r14 = v16810;

    // 0x14139616e: mov r8, rcx
    r8 = v16880;

    // 0x14139617e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13890;

    // 0x141396189: mov rdx, rcx
    rdx = v16902;

    // 0x141396190: mov r11, rcx
    r11 = v16902;

    // 0x141396193: mov rdi, rcx
    rdi = v16902;

    // 0x1413961a0: mov rcx, rsi
    rcx = v16884;

    // 0x1413961bc: mov rax, r11
    rax = v16975;

    // 0x1413961bf: sub rax, r13
    rax = v16993;

    // 0x1413961c2: sub rax, r14
    rax = v16995;

    // 0x1413961dc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v14272;

    // 0x1413961e0: mov r12, rsi
    r12 = v17023;

    // 0x1413961ea: mov rdx, r12
    rdx = v17034;

    // 0x1413961f8: mov r11, r12
    r11 = v17034;

    // 0x141396211: add rcx, r13
    rcx = v16802;

    // 0x14139621e: sub r10, rcx
    r10 = v17109;

    // 0x14139622b: mov rdx, rsi
    rdx = v17023;

    // 0x14139622e: mov r8, rsi
    r8 = v17023;

    // 0x141396238: mov rsi, rdx
    rsi = v17132;

    // 0x14139623f: mov r9, rdx
    r9 = v17132;

    // 0x141396267: mov rdi, r8
    rdi = v17123;

    // 0x141396271: mov rdx, rdi
    rdx = v17205;

    // 0x141396278: mov r15, rdi
    r15 = v17205;

    // 0x141396282: shr r15, cl
    r15 = v17222;

    // 0x1413962a9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15355;

    // 0x1413962ad: mov r12, qword ptr [rbp - 0x20]
    r12 = v13774;

    // 0x1413962d1: mov rdi, r8
    rdi = v17123;

    // 0x1413962db: mov rdx, rdi
    rdx = v17322;

    // 0x1413962e2: mov r11, rdi
    r11 = v17322;

    // 0x14139630e: mov r12, rdx
    r12 = v17397;

    // 0x14139631b: mov rdi, r8
    rdi = v17123;

    // 0x141396325: mov rdx, rdi
    rdx = v17412;

    // 0x14139632c: mov r11, rdi
    r11 = v17412;

    // 0x14139634a: mov rax, r11
    rax = v17465;

    // 0x14139634d: sub rax, r13
    rax = v17472;

    // 0x141396350: sub rax, r14
    rax = v17474;

    // 0x141396353: sub rax, rbx
    rax = v17482;

    // 0x141396356: sub rax, r10
    rax = v17490;

    // 0x141396366: mov r13, qword ptr [rbp - 0x18]
    r13 = v16215;

    // 0x14139636a: add r13, qword ptr [rbp - 0x40]
    r13 = v16444;

    // 0x14139636e: add r13, qword ptr [rbp - 0xb8]
    r13 = v17518;

    // 0x141396375: add r13, qword ptr [rbp - 0x50]
    r13 = v17526;

    // 0x141396379: add r13, r10
    r13 = v17534;

    // 0x141396391: add r13, rcx
    r13 = v17567;

    // 0x141396394: mov r10, r13
    r10 = v17575;

    // 0x1413963a5: mov rcx, r8
    rcx = v17123;

    // 0x1413963b1: mov rsi, rdx
    rsi = v17615;

    // 0x1413963c7: mov rcx, r8
    rcx = v17123;

    // 0x1413963d9: mov r9, r8
    r9 = v17665;

    // 0x1413963dc: mov rdi, rsi
    rdi = v17635;

    // 0x141396409: mov rax, qword ptr [rbp - 0xd8]
    rax = v16325;

    // 0x141396417: mov r9, qword ptr [rbp - 0x48]
    r9 = v15355;

    // 0x141396420: mov r8, qword ptr [rbp - 0x88]
    r8 = v14259;

    // 0x141396442: mov r13, qword ptr [rbp - 0xc0]
    r13 = v16820;

    // 0x141396452: imul rdx, r8
    rdx = v17770;

    // 0x141396479: mov rsi, r8
    rsi = v17770;

    // 0x14139647f: mov rax, qword ptr [rbp - 0x30]
    rax = v16946;

    // 0x141396487: add rcx, rdi
    rcx = v17862;

    // 0x14139648a: sub rsi, rdi
    rsi = v17872;

    // 0x14139648d: mov rdx, r12
    rdx = v17447;

    // 0x141396490: or rdx, qword ptr [rbp - 0x10]
    rdx = v17285;

    // 0x141396498: add rsi, rcx
    rsi = v17886;

    // 0x14139649b: mov r15, qword ptr [rbp - 0x100]
    r15 = v13612;

    // 0x1413964a9: mov rdi, r9
    rdi = v17762;

    // 0x1413964f0: mov rdi, qword ptr [rbp - 0x120]
    rdi = v14072;

    // 0x1413964fe: mov r14, r13
    r14 = v17810;

    // 0x14139650f: sub rsi, rcx
    rsi = v18059;

    // 0x141396516: mov r12, rax
    r12 = v17880;

    // 0x141396519: add rsi, rcx
    rsi = v18051;

    // 0x14139651c: add rdi, rsi
    rdi = v18041;

    // 0x141396526: add rsi, rdi
    rsi = v18085;

    // 0x141396537: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14203;

    // 0x141396546: add rcx, rsi
    rcx = v18126;

    // 0x141396550: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14298;

    // 0x141396554: mov rax, qword ptr [rbp - 0x78]
    rax = v14493;

    // 0x141396568: mov r8, qword ptr [rbp - 0xd0]
    r8 = v16853;

    // 0x141396572: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v15158;

    // 0x141396580: mov rsi, qword ptr [rbp - 0x108]
    rsi = v15050;

    // 0x14139658e: or rcx, rdx
    rcx = v18195;

    // 0x141396594: or rsi, r8
    rsi = v18218;

    // 0x141396597: mov rcx, rdi
    rcx = v18159;

    // 0x14139659a: imul rcx, rsi
    rcx = v18232;

    // 0x14139659e: mov rdi, rsi
    rdi = v18225;

    // 0x1413965b5: add rcx, qword ptr [rbp - 0xa0]
    rcx = v18259;

    // 0x1413965bc: imul rcx, rsi
    rcx = v18261;

    // 0x1413965e6: imul rdi, qword ptr [rbp - 0x138]
    rdi = v14219;

    // 0x1413965f8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13733;

    // 0x1413965ff: mov rsi, qword ptr [rbp - 0x130]
    rsi = v14324;

    // 0x141396606: sub rsi, rdi
    rsi = t395;

    // 0x141396609: mov rbx, qword ptr [rbp - 0x38]
    rbx = v16393;

    // 0x14139660d: mov rcx, rbx
    rcx = v18335;

    // 0x141396610: mov r13, qword ptr [rbp - 0x58]
    r13 = v16179;

    // 0x141396614: or rcx, r13
    rcx = v18339;

    // 0x141396625: sub rsi, rcx
    rsi = v18352;

    // 0x141396628: mov rax, r14
    rax = v18055;

    // 0x14139662f: add rsi, rcx
    rsi = v18348;

    // 0x141396632: lea rcx, [rsi + rdi]
    rcx = v18323;

    // 0x141396644: sub rdi, rsi
    rdi = v18380;

    // 0x14139664b: add rcx, rdi
    rcx = v18376;

    // 0x14139664e: add rdi, rsi
    rdi = v18368;

    // 0x141396658: add rdi, rcx
    rdi = v18396;

    // 0x14139666f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v14246;

    // 0x141396691: sub r14, rcx
    r14 = v18454;

    // 0x1413966a5: mov r8, qword ptr [rbp - 0x28]
    r8 = v16975;

    // 0x1413966ac: sub r8, rdi
    r8 = v18508;

    // 0x1413966af: mov r9, r8
    r9 = v18516;

    // 0x1413966c7: mov r10, r14
    r10 = v18484;

    // 0x1413966ca: sub r10, r9
    r10 = v18542;

    // 0x1413966e2: sub r14, rdi
    r14 = v18566;

    // 0x1413966e5: sub r14, r8
    r14 = v18574;

    // 0x1413966e8: sub r14, rbx
    r14 = v18582;

    // 0x1413966fd: add rcx, rsi
    rcx = v18445;

    // 0x141396700: add rcx, r9
    rcx = v18612;

    // 0x141396703: add rcx, rbx
    rcx = v18620;

    // 0x141396713: add rsi, rdi
    rsi = v18638;

    // 0x141396727: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14285;

    // 0x141396758: mov r8, qword ptr [rbp - 0x38]
    r8 = v16393;

    // 0x14139675c: or r8, rax
    r8 = v18362;

    // 0x141396769: add rax, r13
    rax = v18717;

    // 0x141396776: sub r13, r8
    r13 = v18704;

    // 0x141396783: add rax, r13
    rax = v18747;

    // 0x14139678a: sub r13, rax
    r13 = v18739;

    // 0x141396797: add rsi, r13
    rsi = v18769;

    // 0x14139679e: add rcx, rdi
    rcx = v18667;

    // 0x1413967a1: add rcx, r8
    rcx = v18783;

    // 0x1413967a4: add rcx, rax
    rcx = v18791;

    // 0x1413967a7: add rcx, rsi
    rcx = v18799;

    // 0x1413967bb: mov r12, r15
    r12 = v17923;

    // 0x1413967c5: pop rbp
    rbp = v12962;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v18646;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v18677;

    // 0x14038d534: mov rsp, r12
    rsp = v18833;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t396;
    zmm0 = t397;
    zmm0 = t398;
    zmm0 = t399;
    zmm0 = t400;

    // 0x14038d56b: mov r12, rsp
    r12 = v18865;

    // 0x1429e1b2f: mov rbp, rsp
    rbp = v19956;

    // 0x1429e1b32: sub rsp, 0x1d0
    rsp = 0x7fff001feab0;

    // 0x1429e1b39: mov r15, qword ptr [r12 + 0x198]
    r15 = v19917;

    // 0x1429e1b7f: mov rax, rsi
    rax = v20040;

    // 0x1429e1b82: mov rdi, rsi
    rdi = v20040;

    // 0x1429e1cf3: mov rdi, r12
    rdi = v20434;

    // 0x1429e1cf6: xor rdi, r8
    rdi = v20436;

    // 0x1429e1cfd: mov rax, rdi
    rax = v20447;

    // 0x1429e1d11: mov rdx, rdi
    rdx = v20447;

    // 0x1429e1d3c: mov r11, r12
    r11 = v20434;

    // 0x1429e1d3f: xor r11, r10
    r11 = v20529;

    // 0x1429e1d46: mov rax, r11
    rax = v20540;

    // 0x1429e1d4d: mov r14, r11
    r14 = v20540;

    // 0x1429e1d68: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20027;

    // 0x1429e1d6c: mov rax, qword ptr [rbp - 0x60]
    rax = v20086;

    // 0x1429e1d70: imul rax, rcx
    rax = v20597;

    // 0x1429e1d78: mov rax, qword ptr [rbp - 0x10]
    rax = v20124;

    // 0x1429e1d7c: imul rax, rcx
    rax = v20614;

    // 0x1429e1d84: mov rax, qword ptr [rbp - 0x20]
    rax = v20162;

    // 0x1429e1d88: imul rax, rcx
    rax = v20631;

    // 0x1429e1d90: mov rax, qword ptr [rbp - 0x50]
    rax = v20200;

    // 0x1429e1d94: imul rax, rcx
    rax = v20648;

    // 0x1429e1d9c: mov rax, qword ptr [rbp - 0x48]
    rax = v20238;

    // 0x1429e1da0: imul rax, rcx
    rax = v20665;

    // 0x1429e1da8: mov rax, qword ptr [rbp - 0x38]
    rax = v20287;

    // 0x1429e1dac: imul rax, rcx
    rax = v20682;

    // 0x1429e1db4: imul r13, rcx
    r13 = v20325;

    // 0x1429e1dbf: imul r9, rcx
    r9 = v20352;

    // 0x1429e1dca: imul rsi, rcx
    rsi = v20379;

    // 0x1429e1dd5: mov r13, qword ptr [rbp - 0x18]
    r13 = v20406;

    // 0x1429e1de3: imul r13, rcx
    r13 = v20748;

    // 0x1429e1e47: mov rdi, r12
    rdi = v20434;

    // 0x1429e1e4a: xor rdi, rdx
    rdi = v20847;

    // 0x1429e1e51: mov rax, rdi
    rax = v20869;

    // 0x1429e1e58: mov r11, rdi
    r11 = v20869;

    // 0x1429e1ea4: xor r12, rsi
    r12 = v20980;

    // 0x1429e1eab: mov rax, r12
    rax = v20989;

    // 0x1429e1eb2: mov r11, r12
    r11 = v20989;

    // 0x1429e1f04: mov r12, qword ptr [rbp - 0x70]
    r12 = v19978;

    // 0x1429e1f0e: mov rsi, rdx
    rsi = v21117;

    // 0x1429e1f25: mov rbx, qword ptr [rbp - 0x90]
    rbx = v20040;

    // 0x1429e1f2f: mov rdi, qword ptr [rbp - 0x140]
    rdi = v19873;

    // 0x1429e1f57: sub r10, rax
    r10 = v21192;

    // 0x1429e1f5a: imul r10, rsi
    r10 = v21200;

    // 0x1429e1f5e: sub rdx, rax
    rdx = v21174;

    // 0x1429e1f71: add r8, rax
    r8 = v21143;

    // 0x1429e1f77: imul rcx, qword ptr [rbp - 0x28]
    rcx = v21230;

    // 0x1429e1fbe: mov rdx, r13
    rdx = v21277;

    // 0x1429e1fcf: mov rcx, r13
    rcx = v21277;

    // 0x1429e1fe7: mov rax, rdi
    rax = v21151;

    // 0x1429e1fea: movups xmm0, xmmword ptr [rdi + 0xd8]
    zmm0 = 0x0;

    // 0x1429e1ff1: mov r11, qword ptr [rdi]
    r11 = v19896;

    // 0x1429e2019: mov r11, qword ptr [rdi + 0x50]
    r11 = v12932;

    // 0x1429e202f: mov r8, qword ptr [rdi + 0xf8]
    r8 = v12954;

    // 0x1429e203d: mov rsi, qword ptr [rdi + 0x100]
    rsi = v12956;

    // 0x1429e204b: mov r10, qword ptr [rdi + 0x120]
    r10 = v12962;

    // 0x1429e2059: mov r9, qword ptr [rdi + 0x150]
    r9 = v13342;

    // 0x1429e2067: mov rdi, qword ptr [rdi + 0x158]
    rdi = v12972;

    // 0x1429e2083: mov rax, r15
    rax = v21182;

    // 0x1429e2086: mov r15, qword ptr [rbp - 0x60]
    r15 = v20599;

    // 0x1429e208e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v20616;

    // 0x1429e2096: mov rsi, qword ptr [rbp - 0x20]
    rsi = v20633;

    // 0x1429e209e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v20650;

    // 0x1429e20a6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v20667;

    // 0x1429e20ae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v20684;

    // 0x1429e20b6: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v20699;

    // 0x1429e20c1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v20714;

    // 0x1429e20cc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v20729;

    // 0x1429e20d7: mov rsi, rax
    rsi = v21577;

    // 0x1429e20fe: mov r8, r13
    r8 = v21277;

    // 0x1429e2122: mov rdi, qword ptr [rbp - 0x110]
    rdi = v20510;

    // 0x1429e2129: mov r9, qword ptr [rbp - 0xf0]
    r9 = v20756;

    // 0x1429e2162: mov rcx, qword ptr [rbp - 0x68]
    rcx = v21486;

    // 0x1429e2172: mov r10, rcx
    r10 = v21926;

    // 0x1429e217f: mov rax, qword ptr [rbp - 0x88]
    rax = v21447;

    // 0x1429e218c: mov r8, rax
    r8 = v21973;

    // 0x1429e219c: mov rax, qword ptr [rbp - 0x18]
    rax = v20406;

    // 0x1429e21a3: imul rax, qword ptr [rbp - 0x28]
    rax = v22009;

    // 0x1429e21af: mov r15, r10
    r15 = v21948;

    // 0x1429e21b2: mov rsi, r10
    rsi = v21948;

    // 0x1429e21f0: mov rax, r8
    rax = v21984;

    // 0x1429e21f3: mov r11, r8
    r11 = v21984;

    // 0x1429e223d: mov r15, r8
    r15 = v22145;

    // 0x1429e227c: mov r8, r11
    r8 = v22121;

    // 0x1429e22c4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v21258;

    // 0x1429e22cb: mov r11, qword ptr [rbp - 0x18]
    r11 = v22021;

    // 0x1429e232d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v21447;

    // 0x1429e2390: btr r9, 0x3f
    r9 = v22600;

    // 0x1429e2395: or r9, rax
    r9 = v22773;

    // 0x1429e239f: mov rax, r9
    rax = v22775;

    // 0x1429e23ac: mov r9, qword ptr [rbp - 0x28]
    r9 = v20027;

    // 0x1429e23b0: imul rax, r9
    rax = v22797;

    // 0x1429e23c2: mov rsi, rcx
    rsi = v22811;

    // 0x1429e23d3: mov rdi, rsi
    rdi = v22850;

    // 0x1429e23da: or rax, rdi
    rax = v22817;

    // 0x1429e23dd: mov rdi, rcx
    rdi = v22811;

    // 0x1429e240b: or rax, r8
    rax = v22930;

    // 0x1429e2426: btr rax, 0x3f
    rax = v22937;

    // 0x1429e242b: mov rdx, r12
    rdx = v22795;

    // 0x1429e2431: add rax, rcx
    rax = v22988;

    // 0x1429e2434: imul rax, r9
    rax = v22996;

    // 0x1429e2438: mov r12, r9
    r12 = v22805;

    // 0x1429e244d: mov rdx, rsi
    rdx = v23010;

    // 0x1429e2450: mov r8, rsi
    r8 = v23010;

    // 0x1429e246b: or rax, rdx
    rax = v23025;

    // 0x1429e2470: mov rdx, r8
    rdx = v23034;

    // 0x1429e2489: or rax, rdx
    rax = v23136;

    // 0x1429e248e: mov rsi, r8
    rsi = v23034;

    // 0x1429e2491: mov rdx, r8
    rdx = v23034;

    // 0x1429e24a7: btr rax, 0x3f
    rax = v23143;

    // 0x1429e24b6: mov rdi, rsi
    rdi = v23157;

    // 0x1429e24b9: mov rbx, rsi
    rbx = v23157;

    // 0x1429e24bc: xor rdi, rdx
    rdi = v23197;

    // 0x1429e24c3: mov rsi, rdi
    rsi = v23210;

    // 0x1429e24ca: mov r14, qword ptr [rbp - 0x70]
    r14 = v19978;

    // 0x1429e24d5: add r15b, 0x7a
    r15 = 0x1fc5b20;

    // 0x1429e24d9: mov r10, rdi
    r10 = v23210;

    // 0x1429e24e7: or rax, r8
    rax = v23195;

    // 0x1429e24f4: mov r11, rbx
    r11 = v23201;

    // 0x1429e24f7: xor r11, r9
    r11 = v23269;

    // 0x1429e24fe: mov rsi, r11
    rsi = v23280;

    // 0x1429e2505: mov r8, r11
    r8 = v23280;

    // 0x1429e2532: mov rdi, rbx
    rdi = v23201;

    // 0x1429e2535: xor rdi, rdx
    rdi = v23342;

    // 0x1429e253c: mov rsi, rdi
    rsi = v23364;

    // 0x1429e2543: mov r9, rdi
    r9 = v23364;

    // 0x1429e255e: mov rsi, rcx
    rsi = v23399;

    // 0x1429e258d: mov rdx, rax
    rdx = v23262;

    // 0x1429e2590: lea r13, [rbp - 0x170]
    r13 = 0x7fff001feb10;

    // 0x1429e259c: or rcx, rsi
    rcx = v23406;

    // 0x1429e259f: sete dil
    rdi = 0x1;

    // 0x1429e25ad: mov r9, rbx
    r9 = v23201;

    // 0x1429e25b0: xor r9, r8
    r9 = v23496;

    // 0x1429e25b7: mov rsi, r9
    rsi = v23507;

    // 0x1429e25be: mov r11, r9
    r11 = v23507;

    // 0x1429e25d3: xor r11, r10
    r11 = 0x407483b2def64390;

    // 0x1429e2603: imul rcx, rsi
    rcx = v23602;

    // 0x1429e260a: imul rcx, r12
    rcx = v23614;

    // 0x1429e260e: mov r8d, dword ptr [rcx + r13]
    r8 = 0x0;

    // 0x1429e261c: xor r10, r14
    r10 = 0xa4905bbef64fb19b;

    // 0x1429e261f: mov r9, qword ptr [rbp - 0x40]
    r9 = v20782;

    // 0x1429e2623: mov rdx, r9
    rdx = v23637;

    // 0x1429e2633: mov ecx, 0x1a0
    rcx = 0x1a0;

    // 0x1429e263e: imul rdx, qword ptr [rbp - 0x80]
    rdx = 0x0;

    // 0x1429e264d: xor rsi, r14
    rsi = 0xd700e9846cf0ea1;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t415;
    *(uint8_t*)0x7fff001fee96 = t416;
    *(uint8_t*)0x7fff001fee95 = t417;
    *(uint8_t*)0x7fff001fee94 = t418;
    *(uint8_t*)0x7fff001fee93 = t419;
    *(uint8_t*)0x7fff001fee92 = t420;
    *(uint8_t*)0x7fff001fee91 = t421;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t422;
    *(uint8_t*)0x7fff001feece = t423;
    *(uint8_t*)0x7fff001feecd = t424;
    *(uint8_t*)0x7fff001feecc = t425;
    *(uint8_t*)0x7fff001feecb = t426;
    *(uint8_t*)0x7fff001feeca = t427;
    *(uint8_t*)0x7fff001feec9 = t428;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t443;
    *(uint8_t*)0x7fff001fef3e = t444;
    *(uint8_t*)0x7fff001fef3d = t445;
    *(uint8_t*)0x7fff001fef3c = t446;
    *(uint8_t*)0x7fff001fef3b = t447;
    *(uint8_t*)0x7fff001fef3a = t448;
    *(uint8_t*)0x7fff001fef39 = t449;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t450;
    *(uint8_t*)0x7fff001fef46 = t451;
    *(uint8_t*)0x7fff001fef45 = t452;
    *(uint8_t*)0x7fff001fef44 = t453;
    *(uint8_t*)0x7fff001fef43 = t454;
    *(uint8_t*)0x7fff001fef42 = t455;
    *(uint8_t*)0x7fff001fef41 = t456;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t457;
    *(uint8_t*)0x7fff001fef66 = t458;
    *(uint8_t*)0x7fff001fef65 = t459;
    *(uint8_t*)0x7fff001fef64 = t460;
    *(uint8_t*)0x7fff001fef63 = t461;
    *(uint8_t*)0x7fff001fef62 = t462;
    *(uint8_t*)0x7fff001fef61 = t463;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t464;
    *(uint8_t*)0x7fff001fef96 = t465;
    *(uint8_t*)0x7fff001fef95 = t466;
    *(uint8_t*)0x7fff001fef94 = t467;
    *(uint8_t*)0x7fff001fef93 = t468;
    *(uint8_t*)0x7fff001fef92 = t469;
    *(uint8_t*)0x7fff001fef91 = t470;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t471;
    *(uint8_t*)0x7fff001fef9e = t472;
    *(uint8_t*)0x7fff001fef9d = t473;
    *(uint8_t*)0x7fff001fef9c = t474;
    *(uint8_t*)0x7fff001fef9b = t475;
    *(uint8_t*)0x7fff001fef9a = t476;
    *(uint8_t*)0x7fff001fef99 = t477;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047142a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400834e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400834f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c0457d: push rbp
    *(uint8_t*)0x7fff001fee37 = t457;
    *(uint8_t*)0x7fff001fee36 = t458;
    *(uint8_t*)0x7fff001fee35 = t459;
    *(uint8_t*)0x7fff001fee34 = t460;
    *(uint8_t*)0x7fff001fee33 = t461;
    *(uint8_t*)0x7fff001fee32 = t462;
    *(uint8_t*)0x7fff001fee31 = t463;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c0459b: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x142c045ac: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2811;

    // 0x142c045d8: mov r12d, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x142c045de: mov r9d, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x142c04618: mov ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x142c04647: mov ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x142c0468a: mov ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x142c046cd: mov ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x142c04723: movzx eax, r8b
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x142c0473b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb1308b5a8968186c;

    // 0x142c04752: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc42b33de2c648e4a;

    // 0x142c04759: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3319;

    // 0x142c0476a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc42b33de2c648e49;

    // 0x142c04771: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3349;

    // 0x142c04791: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3300;

    // 0x142c0479c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t492;
    *(uint8_t*)0x7fff001fee2e = t493;
    *(uint8_t*)0x7fff001fee2d = t494;
    *(uint8_t*)0x7fff001fee2c = t495;
    *(uint8_t*)0x7fff001fee2b = t496;
    *(uint8_t*)0x7fff001fee2a = t497;
    *(uint8_t*)0x7fff001fee29 = t498;
    *(uint64_t*)0x7fff001fee28 = v3428;

    // 0x142c047c3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t499;
    *(uint8_t*)0x7fff001fedf6 = t500;
    *(uint8_t*)0x7fff001fedf5 = t501;
    *(uint8_t*)0x7fff001fedf4 = t502;
    *(uint8_t*)0x7fff001fedf3 = t503;
    *(uint8_t*)0x7fff001fedf2 = t504;
    *(uint8_t*)0x7fff001fedf1 = t505;
    *(uint64_t*)0x7fff001fedf0 = v3279;

    // 0x142c047d5: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v3160;

    // 0x142c047ec: cmp r13, rax
    *(bytes<0>*)<sym> = 0xebd5b07a6b3b7f95;

    // 0x142c047ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0xebd5b07a6b3b7f96;

    // 0x142c04805: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3577;

    // 0x142c0481b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3592;

    // 0x142c048ec: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x142c049dd: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v3912;

    // 0x142c04a36: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4231;

    // 0x142c04a41: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t506;
    *(uint8_t*)0x7fff001fede6 = t507;
    *(uint8_t*)0x7fff001fede5 = t508;
    *(uint8_t*)0x7fff001fede4 = t509;
    *(uint8_t*)0x7fff001fede3 = t510;
    *(uint8_t*)0x7fff001fede2 = t511;
    *(uint8_t*)0x7fff001fede1 = t512;
    *(uint64_t*)0x7fff001fede0 = v4244;

    // 0x142c04a49: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t513;
    *(uint8_t*)0x7fff001fedde = t514;
    *(uint8_t*)0x7fff001feddd = t515;
    *(uint8_t*)0x7fff001feddc = t516;
    *(uint8_t*)0x7fff001feddb = t517;
    *(uint8_t*)0x7fff001fedda = t518;
    *(uint8_t*)0x7fff001fedd9 = t519;
    *(uint64_t*)0x7fff001fedd8 = v4257;

    // 0x142c04a51: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t520;
    *(uint8_t*)0x7fff001fedee = t521;
    *(uint8_t*)0x7fff001feded = t522;
    *(uint8_t*)0x7fff001fedec = t523;
    *(uint8_t*)0x7fff001fedeb = t524;
    *(uint8_t*)0x7fff001fedea = t525;
    *(uint8_t*)0x7fff001fede9 = t526;
    *(uint64_t*)0x7fff001fede8 = v4270;

    // 0x142c04a5c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t527;
    *(uint8_t*)0x7fff001fedae = t528;
    *(uint8_t*)0x7fff001fedad = t529;
    *(uint8_t*)0x7fff001fedac = t530;
    *(uint8_t*)0x7fff001fedab = t531;
    *(uint8_t*)0x7fff001fedaa = t532;
    *(uint8_t*)0x7fff001feda9 = t533;
    *(uint64_t*)0x7fff001feda8 = v4283;

    // 0x142c04a6a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t534;
    *(uint8_t*)0x7fff001fedb6 = t535;
    *(uint8_t*)0x7fff001fedb5 = t536;
    *(uint8_t*)0x7fff001fedb4 = t537;
    *(uint8_t*)0x7fff001fedb3 = t538;
    *(uint8_t*)0x7fff001fedb2 = t539;
    *(uint8_t*)0x7fff001fedb1 = t540;
    *(uint64_t*)0x7fff001fedb0 = v4296;

    // 0x142c04a75: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4309;

    // 0x142c04a83: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t541;
    *(uint8_t*)0x7fff001fed3e = t542;
    *(uint8_t*)0x7fff001fed3d = t543;
    *(uint8_t*)0x7fff001fed3c = t544;
    *(uint8_t*)0x7fff001fed3b = t545;
    *(uint8_t*)0x7fff001fed3a = t546;
    *(uint8_t*)0x7fff001fed39 = t547;
    *(uint64_t*)0x7fff001fed38 = v4322;

    // 0x142c04a91: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4335;

    // 0x142c04a9f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v4348;

    // 0x142c04aaa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t555;
    *(uint8_t*)0x7fff001fed26 = t556;
    *(uint8_t*)0x7fff001fed25 = t557;
    *(uint8_t*)0x7fff001fed24 = t558;
    *(uint8_t*)0x7fff001fed23 = t559;
    *(uint8_t*)0x7fff001fed22 = t560;
    *(uint8_t*)0x7fff001fed21 = t561;
    *(uint64_t*)0x7fff001fed20 = v4361;

    // 0x142c04ad1: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4382;

    // 0x142c04b01: mov qword ptr [r10 + rbx], r9
    *(uint64_t*)0x7fff001fed00 = v3904;

    // 0x142c04b19: cmp r15, rax
    *(bytes<0>*)<sym> = 0x74a0e19fa016d461;

    // 0x142c04b2a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4482;

    // 0x142c04b68: mov ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x142c04b9a: mov ecx, esi
    *(bytes<0>*)<sym> = t563;

    // 0x142c04bdc: mov ecx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x142c04c06: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4735;

    // 0x142c04c21: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t565;
    *(uint8_t*)0x7fff001fed4e = t566;
    *(uint8_t*)0x7fff001fed4d = t567;
    *(uint8_t*)0x7fff001fed4c = t568;
    *(uint8_t*)0x7fff001fed4b = t569;
    *(uint8_t*)0x7fff001fed4a = t570;
    *(uint8_t*)0x7fff001fed49 = t571;
    *(uint64_t*)0x7fff001fed48 = v4767;

    // 0x142c04c4e: mov ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x142c04c72: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t573;
    *(uint8_t*)0x7fff001fed5e = t574;
    *(uint8_t*)0x7fff001fed5d = t575;
    *(uint8_t*)0x7fff001fed5c = t576;
    *(uint8_t*)0x7fff001fed5b = t577;
    *(uint8_t*)0x7fff001fed5a = t578;
    *(uint8_t*)0x7fff001fed59 = t579;
    *(uint64_t*)0x7fff001fed58 = v4868;

    // 0x142c04ca6: mov ecx, esi
    *(bytes<0>*)<sym> = t580;

    // 0x142c04cb1: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4937;

    // 0x142c04cf3: mov ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x142c04d22: mov ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x142c04d46: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5124;

    // 0x142c04d5a: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4378;

    // 0x142c04d72: mov ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x142c04d9c: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5238;

    // 0x142c04dc1: mov ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x142c04de2: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5316;

    // 0x142c04e00: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5362;

    // 0x142c04e1b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5401;

    // 0x142c04e6e: mov ecx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x142c04e9c: mov ecx, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x142c04ed3: mov ecx, edx
    *(bytes<0>*)<sym> = t584;

    // 0x142c04f0a: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x142c04f3f: mov ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x142c04f58: cmp r13, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x142c04f8f: mov ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x142c04f9e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t588;
    *(uint8_t*)0x7fff001fed56 = t589;
    *(uint8_t*)0x7fff001fed55 = t590;
    *(uint8_t*)0x7fff001fed54 = t591;
    *(uint8_t*)0x7fff001fed53 = t592;
    *(uint8_t*)0x7fff001fed52 = t593;
    *(uint8_t*)0x7fff001fed51 = t594;
    *(uint64_t*)0x7fff001fed50 = v5859;

    // 0x142c04fe1: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5801;

    // 0x142c04fef: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5980;

    // 0x142c05034: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6042;

    // 0x142c050ad: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t595;
    *(uint8_t*)0x7fff001fede6 = t596;
    *(uint8_t*)0x7fff001fede5 = t597;
    *(uint8_t*)0x7fff001fede4 = t598;
    *(uint8_t*)0x7fff001fede3 = t599;
    *(uint8_t*)0x7fff001fede2 = t600;
    *(uint8_t*)0x7fff001fede1 = t601;
    *(uint64_t*)0x7fff001fede0 = v6218;

    // 0x142c05110: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t602;
    *(uint8_t*)0x7fff001fedde = t603;
    *(uint8_t*)0x7fff001feddd = t604;
    *(uint8_t*)0x7fff001feddc = t605;
    *(uint8_t*)0x7fff001feddb = t606;
    *(uint8_t*)0x7fff001fedda = t607;
    *(uint8_t*)0x7fff001fedd9 = t608;
    *(uint64_t*)0x7fff001fedd8 = v6346;

    // 0x142c05148: or ebx, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x142c0514b: cmp r9, r10
    *(bytes<0>*)<sym> = v6399;

    // 0x142c0514e: adc edx, r11d
    *(bytes<0>*)<sym> = t610;

    // 0x142c05154: cmp r9, rsi
    *(bytes<0>*)<sym> = v6399;

    // 0x142c05157: sbb edx, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x142c051ba: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t612;
    *(uint8_t*)0x7fff001fedee = t613;
    *(uint8_t*)0x7fff001feded = t614;
    *(uint8_t*)0x7fff001fedec = t615;
    *(uint8_t*)0x7fff001fedeb = t616;
    *(uint8_t*)0x7fff001fedea = t617;
    *(uint8_t*)0x7fff001fede9 = t618;
    *(uint64_t*)0x7fff001fede8 = v6580;

    // 0x142c051db: movzx eax, bl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x142c051ef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t621;
    *(uint8_t*)0x7fff001fee06 = t622;
    *(uint8_t*)0x7fff001fee05 = t623;
    *(uint8_t*)0x7fff001fee04 = t624;
    *(uint8_t*)0x7fff001fee03 = t625;
    *(uint8_t*)0x7fff001fee02 = t626;
    *(uint8_t*)0x7fff001fee01 = t627;
    *(uint64_t*)0x7fff001fee00 = v6657;

    // 0x142c05201: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t628;
    *(uint8_t*)0x7fff001fedb6 = t629;
    *(uint8_t*)0x7fff001fedb5 = t630;
    *(uint8_t*)0x7fff001fedb4 = t631;
    *(uint8_t*)0x7fff001fedb3 = t632;
    *(uint8_t*)0x7fff001fedb2 = t633;
    *(uint8_t*)0x7fff001fedb1 = t634;
    *(uint64_t*)0x7fff001fedb0 = v6690;

    // 0x142c05228: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6723;

    // 0x142c0525c: movzx eax, sil
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x142c05260: and eax, 1
    *(bytes<0>*)<sym> = t637;

    // 0x142c05266: and esi, eax
    *(bytes<0>*)<sym> = t638;

    // 0x142c0527f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t639;
    *(uint8_t*)0x7fff001fee16 = t640;
    *(uint8_t*)0x7fff001fee15 = t641;
    *(uint8_t*)0x7fff001fee14 = t642;
    *(uint8_t*)0x7fff001fee13 = t643;
    *(uint8_t*)0x7fff001fee12 = t644;
    *(uint8_t*)0x7fff001fee11 = t645;
    *(uint64_t*)0x7fff001fee10 = v6827;

    // 0x142c0529f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6858;

    // 0x142c052d5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t646;
    *(uint8_t*)0x7fff001fedc6 = t647;
    *(uint8_t*)0x7fff001fedc5 = t648;
    *(uint8_t*)0x7fff001fedc4 = t649;
    *(uint8_t*)0x7fff001fedc3 = t650;
    *(uint8_t*)0x7fff001fedc2 = t651;
    *(uint8_t*)0x7fff001fedc1 = t652;
    *(uint64_t*)0x7fff001fedc0 = v6923;

    // 0x142c0530a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6980;

    // 0x142c05366: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05397: cmp qword ptr [rbp - 0x60], r8
    *(bytes<0>*)<sym> = v6980;

    // 0x142c053bd: cmp r11, r8
    *(bytes<0>*)<sym> = v7033;

    // 0x142c053e7: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x73cb2758;

    // 0x142c0541d: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0542a: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05435: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x339f1502;

    // 0x142c05443: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v7468;

    // 0x142c0544b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t653;
    *(uint8_t*)0x7fff001fee4e = t654;
    *(uint8_t*)0x7fff001fee4d = t655;
    *(uint8_t*)0x7fff001fee4c = t656;
    *(uint8_t*)0x7fff001fee4b = t657;
    *(uint8_t*)0x7fff001fee4a = t658;
    *(uint8_t*)0x7fff001fee49 = t659;
    *(uint64_t*)0x7fff001fee48 = v7481;

    // 0x142c05454: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t660;
    *(uint8_t*)0x7fff001fee76 = t661;
    *(uint8_t*)0x7fff001fee75 = t662;
    *(uint8_t*)0x7fff001fee74 = t663;
    *(uint8_t*)0x7fff001fee73 = t664;
    *(uint8_t*)0x7fff001fee72 = t665;
    *(uint8_t*)0x7fff001fee71 = t666;
    *(uint64_t*)0x7fff001fee70 = v7494;

    // 0x142c0545d: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t667;
    *(uint8_t*)0x7fff001fee96 = t668;
    *(uint8_t*)0x7fff001fee95 = t669;
    *(uint8_t*)0x7fff001fee94 = t670;
    *(uint8_t*)0x7fff001fee93 = t671;
    *(uint8_t*)0x7fff001fee92 = t672;
    *(uint8_t*)0x7fff001fee91 = t673;
    *(uint64_t*)0x7fff001fee90 = v7507;

    // 0x142c05466: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t674;
    *(uint8_t*)0x7fff001feece = t675;
    *(uint8_t*)0x7fff001feecd = t676;
    *(uint8_t*)0x7fff001feecc = t677;
    *(uint8_t*)0x7fff001feecb = t678;
    *(uint8_t*)0x7fff001feeca = t679;
    *(uint8_t*)0x7fff001feec9 = t680;
    *(uint64_t*)0x7fff001feec8 = v7520;

    // 0x142c05472: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t681;
    *(uint8_t*)0x7fff001fef2e = t682;
    *(uint8_t*)0x7fff001fef2d = t683;
    *(uint8_t*)0x7fff001fef2c = t684;
    *(uint8_t*)0x7fff001fef2b = t685;
    *(uint8_t*)0x7fff001fef2a = t686;
    *(uint8_t*)0x7fff001fef29 = t687;
    *(uint64_t*)0x7fff001fef28 = v7533;

    // 0x142c0547e: mov qword ptr [r12 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v7546;

    // 0x142c0548a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t688;
    *(uint8_t*)0x7fff001fef66 = t689;
    *(uint8_t*)0x7fff001fef65 = t690;
    *(uint8_t*)0x7fff001fef64 = t691;
    *(uint8_t*)0x7fff001fef63 = t692;
    *(uint8_t*)0x7fff001fef62 = t693;
    *(uint8_t*)0x7fff001fef61 = t694;
    *(uint64_t*)0x7fff001fef60 = v7559;

    // 0x142c05496: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v7572;

    // 0x142c054a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t695;
    *(uint8_t*)0x7fff001fef96 = t696;
    *(uint8_t*)0x7fff001fef95 = t697;
    *(uint8_t*)0x7fff001fef94 = t698;
    *(uint8_t*)0x7fff001fef93 = t699;
    *(uint8_t*)0x7fff001fef92 = t700;
    *(uint8_t*)0x7fff001fef91 = t701;
    *(uint64_t*)0x7fff001fef90 = v7585;

    // 0x142c05535: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t702;
    *(uint8_t*)0x7fff001fefb6 = t703;
    *(uint8_t*)0x7fff001fefb5 = t704;
    *(uint8_t*)0x7fff001fefb4 = t705;
    *(uint8_t*)0x7fff001fefb3 = t706;
    *(uint8_t*)0x7fff001fefb2 = t707;
    *(uint8_t*)0x7fff001fefb1 = t708;
    *(uint64_t*)0x7fff001fefb0 = v7789;

    // 0x142c05566: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7832;

    // 0x14261bafd: push rbp
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v8053;

    // 0x14261bb10: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8080;

    // 0x14261bb29: cmp r9, rax
    *(bytes<0>*)<sym> = 0x13e3d290ea30aca5;

    // 0x14261bb3c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x13e3d290ea30aca6;

    // 0x14261bb45: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8126;

    // 0x14261bb83: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe22eb0c8b4f13cf4;

    // 0x14261bbb4: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8203;

    // 0x14261bbc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xabab2d7e221a1e55;

    // 0x14261bbd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xabab2d7e221a1e56;

    // 0x14261bc14: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v8336;

    // 0x14261bc48: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v8401;

    // 0x14261bc51: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t716;
    *(uint8_t*)0x7fff001fee0e = t717;
    *(uint8_t*)0x7fff001fee0d = t718;
    *(uint8_t*)0x7fff001fee0c = t719;
    *(uint8_t*)0x7fff001fee0b = t720;
    *(uint8_t*)0x7fff001fee0a = t721;
    *(uint8_t*)0x7fff001fee09 = t722;
    *(uint64_t*)0x7fff001fee08 = v8414;

    // 0x14261bc5a: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t723;
    *(uint8_t*)0x7fff001fed96 = t724;
    *(uint8_t*)0x7fff001fed95 = t725;
    *(uint8_t*)0x7fff001fed94 = t726;
    *(uint8_t*)0x7fff001fed93 = t727;
    *(uint8_t*)0x7fff001fed92 = t728;
    *(uint8_t*)0x7fff001fed91 = t729;
    *(uint64_t*)0x7fff001fed90 = v8427;

    // 0x14261bc69: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t730;
    *(uint8_t*)0x7fff001fed36 = t731;
    *(uint8_t*)0x7fff001fed35 = t732;
    *(uint8_t*)0x7fff001fed34 = t733;
    *(uint8_t*)0x7fff001fed33 = t734;
    *(uint8_t*)0x7fff001fed32 = t735;
    *(uint8_t*)0x7fff001fed31 = t736;
    *(uint64_t*)0x7fff001fed30 = v8440;

    // 0x14261bc78: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t737;
    *(uint8_t*)0x7fff001fed9e = t738;
    *(uint8_t*)0x7fff001fed9d = t739;
    *(uint8_t*)0x7fff001fed9c = t740;
    *(uint8_t*)0x7fff001fed9b = t741;
    *(uint8_t*)0x7fff001fed9a = t742;
    *(uint8_t*)0x7fff001fed99 = t743;
    *(uint64_t*)0x7fff001fed98 = v8453;

    // 0x14261bc87: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v8466;

    // 0x14261bc96: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v8479;

    // 0x14261bca5: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v8492;

    // 0x14261bcb4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t744;
    *(uint8_t*)0x7fff001fed86 = t745;
    *(uint8_t*)0x7fff001fed85 = t746;
    *(uint8_t*)0x7fff001fed84 = t747;
    *(uint8_t*)0x7fff001fed83 = t748;
    *(uint8_t*)0x7fff001fed82 = t749;
    *(uint8_t*)0x7fff001fed81 = t750;
    *(uint64_t*)0x7fff001fed80 = v8505;

    // 0x14261bcc3: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t751;
    *(uint8_t*)0x7fff001fed2e = t752;
    *(uint8_t*)0x7fff001fed2d = t753;
    *(uint8_t*)0x7fff001fed2c = t754;
    *(uint8_t*)0x7fff001fed2b = t755;
    *(uint8_t*)0x7fff001fed2a = t756;
    *(uint8_t*)0x7fff001fed29 = t757;
    *(uint64_t*)0x7fff001fed28 = v8518;

    // 0x14261bcca: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0x8b;
    *(uint64_t*)0x7fff001ff008 = v8371;

    // 0x14261bcee: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8563;

    // 0x14261bd3e: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14261bd6b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8702;

    // 0x14261bd80: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8724;

    // 0x14261bdb0: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v7466;

    // 0x14261bdcc: cmp r10, r12
    *(bytes<0>*)<sym> = v8790;

    // 0x14261bde3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8752;

    // 0x14261be00: cmp r14b, r15b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14261be34: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8975;

    // 0x14261be48: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14261be56: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v9040;

    // 0x14261bea2: cmp rcx, rdx
    *(bytes<0>*)<sym> = v9115;

    // 0x14261bea9: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xde9805a6;

    // 0x14261bfef: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9562;

    // 0x14261c041: mov ecx, esi
    *(bytes<0>*)<sym> = t758;

    // 0x14261c07b: mov ecx, esi
    *(bytes<0>*)<sym> = t759;

    // 0x14261c0ba: mov ecx, esi
    *(bytes<0>*)<sym> = t760;

    // 0x14261c0f9: mov ecx, esi
    *(bytes<0>*)<sym> = t761;

    // 0x14261c11d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9919;

    // 0x14261c125: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v9934;

    // 0x14261c156: mov ecx, esi
    *(bytes<0>*)<sym> = t762;

    // 0x14261c171: cmp r14, rax
    *(bytes<0>*)<sym> = t763;

    // 0x14261c177: and ebx, r9d
    *(bytes<0>*)<sym> = t764;

    // 0x14261c25a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10300;

    // 0x14261c279: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10340;

    // 0x14261c2c5: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v10438;

    // 0x14261c300: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v10506;

    // 0x14261c315: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t765;
    *(uint8_t*)0x7fff001fedf6 = t766;
    *(uint8_t*)0x7fff001fedf5 = t767;
    *(uint8_t*)0x7fff001fedf4 = t768;
    *(uint8_t*)0x7fff001fedf3 = t769;
    *(uint8_t*)0x7fff001fedf2 = t770;
    *(uint8_t*)0x7fff001fedf1 = t771;
    *(uint64_t*)0x7fff001fedf0 = v10544;

    // 0x14261c35d: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v9635;

    // 0x14261c372: mov ecx, esi
    *(bytes<0>*)<sym> = t772;

    // 0x14261c3a1: mov ecx, esi
    *(bytes<0>*)<sym> = t773;

    // 0x14261c3e0: mov ecx, esi
    *(bytes<0>*)<sym> = t774;

    // 0x14261c400: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v10825;

    // 0x14261c425: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10869;

    // 0x14261c430: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v10882;

    // 0x14261c464: mov ecx, esi
    *(bytes<0>*)<sym> = t775;

    // 0x14261c47f: cmp r12, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x14261c4a5: mov ecx, esi
    *(bytes<0>*)<sym> = t777;

    // 0x14261c4b0: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v11040;

    // 0x14261c4f7: mov ecx, edx
    *(bytes<0>*)<sym> = t778;

    // 0x14261c52c: mov ecx, r14d
    *(bytes<0>*)<sym> = t779;

    // 0x14261c566: mov ecx, edx
    *(bytes<0>*)<sym> = t780;

    // 0x14261c5b2: mov ecx, edx
    *(bytes<0>*)<sym> = t781;

    // 0x14261c605: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v11432;

    // 0x14261c61b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11467;

    // 0x14261c657: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t782;
    *(uint8_t*)0x7fff001fee1e = t783;
    *(uint8_t*)0x7fff001fee1d = t784;
    *(uint8_t*)0x7fff001fee1c = t785;
    *(uint8_t*)0x7fff001fee1b = t786;
    *(uint8_t*)0x7fff001fee1a = t787;
    *(uint8_t*)0x7fff001fee19 = t788;
    *(uint64_t*)0x7fff001fee18 = v11557;

    // 0x14261c6ae: mov dword ptr [rdi + rcx], eax
    *(uint32_t*)0x7fff001fed78 = 0xde9805a7;

    // 0x14261c6b8: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11650;

    // 0x14261c6c4: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11665;

    // 0x14261c6d8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11682;

    // 0x14261c6e3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11702;

    // 0x14261c705: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v11745;

    // 0x14261c736: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v11785;

    // 0x14261c75c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v11826;

    // 0x14261c763: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11841;

    // 0x14261c778: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11870;

    // 0x14261c7bf: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t789;
    *(uint8_t*)0x7fff001fee46 = t790;
    *(uint8_t*)0x7fff001fee45 = t791;
    *(uint8_t*)0x7fff001fee44 = t792;
    *(uint8_t*)0x7fff001fee43 = t793;
    *(uint8_t*)0x7fff001fee42 = t794;
    *(uint8_t*)0x7fff001fee41 = t795;
    *(uint64_t*)0x7fff001fee40 = v11967;

    // 0x14261c7c3: mov qword ptr [r12 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v11957;

    // 0x14261c835: mov qword ptr [r12 + 0x30], rbx
    *(uint64_t*)0x7fff001fee70 = v12127;

    // 0x14261c862: mov qword ptr [r12 + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v12180;

    // 0x14261c897: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fef28 = v12248;

    // 0x14261c8df: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v12318;

    // 0x14261c90a: mov qword ptr [r12 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v12353;

    // 0x14261c94f: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v12424;

    // 0x14261ca4a: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t796;
    *(uint8_t*)0x7fff001fef96 = t797;
    *(uint8_t*)0x7fff001fef95 = t798;
    *(uint8_t*)0x7fff001fef94 = t799;
    *(uint8_t*)0x7fff001fef93 = t800;
    *(uint8_t*)0x7fff001fef92 = t801;
    *(uint8_t*)0x7fff001fef91 = t802;
    *(uint64_t*)0x7fff001fef90 = v12696;

    // 0x14261ca65: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v12733;

    // 0x14261ca84: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12778;

    // 0x14261caa4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t803;
    *(uint8_t*)0x7fff001fefe6 = t804;
    *(uint8_t*)0x7fff001fefe5 = t805;
    *(uint8_t*)0x7fff001fefe4 = t806;
    *(uint8_t*)0x7fff001fefe3 = t807;
    *(uint8_t*)0x7fff001fefe2 = t808;
    *(uint8_t*)0x7fff001fefe1 = t809;
    *(uint64_t*)0x7fff001fefe0 = v12809;

    // 0x14039314e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x140393152;

    // 0x14046f1fd: call 0x14038d063
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x46;
    *(uint8_t*)0x7fff001fee31 = 0xf2;
    *(uint64_t*)0x7fff001fee30 = 0x14046f202;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee40 = v12920;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee68 = v12926;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x60;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x4;
    *(uint64_t*)0x7fff001fee80 = v12930;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t810;
    *(uint8_t*)0x7fff001fee8e = t811;
    *(uint8_t*)0x7fff001fee8d = t812;
    *(uint8_t*)0x7fff001fee8c = t813;
    *(uint8_t*)0x7fff001fee8b = t814;
    *(uint8_t*)0x7fff001fee8a = t815;
    *(uint8_t*)0x7fff001fee89 = t816;
    *(uint64_t*)0x7fff001fee88 = v12932;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf1;
    *(uint64_t*)0x7fff001feec0 = v12940;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v12952;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13206;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v13220;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v13254;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v13267;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t817;
    *(uint8_t*)0x7fff001fee1e = t818;
    *(uint8_t*)0x7fff001fee1d = t819;
    *(uint8_t*)0x7fff001fee1c = t820;
    *(uint8_t*)0x7fff001fee1b = t821;
    *(uint8_t*)0x7fff001fee1a = t822;
    *(uint8_t*)0x7fff001fee19 = t823;
    *(uint64_t*)0x7fff001fee18 = v12970;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x3d;
    *(uint64_t*)0x7fff001feef8 = v13329;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef20 = v12950;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v13345;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t824;
    *(uint8_t*)0x7fff001fef36 = t825;
    *(uint8_t*)0x7fff001fef35 = t826;
    *(uint8_t*)0x7fff001fef34 = t827;
    *(uint8_t*)0x7fff001fef33 = t828;
    *(uint8_t*)0x7fff001fef32 = t829;
    *(uint8_t*)0x7fff001fef31 = t830;
    *(uint64_t*)0x7fff001fef30 = v12954;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef3f = t831;
    *(uint8_t*)0x7fff001fef3e = t832;
    *(uint8_t*)0x7fff001fef3d = t833;
    *(uint8_t*)0x7fff001fef3c = t834;
    *(uint8_t*)0x7fff001fef3b = t835;
    *(uint8_t*)0x7fff001fef3a = t836;
    *(uint8_t*)0x7fff001fef39 = t837;
    *(uint64_t*)0x7fff001fef38 = v12956;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v12958;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t838;
    *(uint8_t*)0x7fff001fef5e = t839;
    *(uint8_t*)0x7fff001fef5d = t840;
    *(uint8_t*)0x7fff001fef5c = t841;
    *(uint8_t*)0x7fff001fef5b = t842;
    *(uint8_t*)0x7fff001fef5a = t843;
    *(uint8_t*)0x7fff001fef59 = t844;
    *(uint64_t*)0x7fff001fef58 = v12962;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef60 = v12964;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t845;
    *(uint8_t*)0x7fff001fef8e = t846;
    *(uint8_t*)0x7fff001fef8d = t847;
    *(uint8_t*)0x7fff001fef8c = t848;
    *(uint8_t*)0x7fff001fef8b = t849;
    *(uint8_t*)0x7fff001fef8a = t850;
    *(uint8_t*)0x7fff001fef89 = t851;
    *(uint64_t*)0x7fff001fef88 = v13342;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t852;
    *(uint8_t*)0x7fff001fef96 = t853;
    *(uint8_t*)0x7fff001fef95 = t854;
    *(uint8_t*)0x7fff001fef94 = t855;
    *(uint8_t*)0x7fff001fef93 = t856;
    *(uint8_t*)0x7fff001fef92 = t857;
    *(uint8_t*)0x7fff001fef91 = t858;
    *(uint64_t*)0x7fff001fef90 = v12972;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefa8 = v12976;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x14046f20c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v13616;

    // 0x142537a19: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v13649;

    // 0x142537a2a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd0 = v13670;

    // 0x141395735: push rbp
    *(uint8_t*)0x7fff001fee27 = t838;
    *(uint8_t*)0x7fff001fee26 = t839;
    *(uint8_t*)0x7fff001fee25 = t840;
    *(uint8_t*)0x7fff001fee24 = t841;
    *(uint8_t*)0x7fff001fee23 = t842;
    *(uint8_t*)0x7fff001fee22 = t843;
    *(uint8_t*)0x7fff001fee21 = t844;
    *(uint64_t*)0x7fff001fee20 = v12962;

    // 0x141395750: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed78 = v13733;

    // 0x141395778: cmp r14, rax
    *(bytes<0>*)<sym> = 0x34b079177b86c114;

    // 0x14139577f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee00 = v13774;

    // 0x14139578f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc5f870dfbc450a88;

    // 0x141395796: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fedf0 = v13804;

    // 0x1413957a6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc5f870dfbc450a87;

    // 0x1413957b0: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fecf8 = v13834;

    // 0x141395803: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee10 = v13890;

    // 0x14139584b: mov dword ptr [rbp - 0x28], r13d
    *(uint32_t*)0x7fff001fedf8 = 0x5a0649c6;

    // 0x14139587a: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed00 = v14072;

    // 0x1413958bc: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fece0 = v14172;

    // 0x1413958ea: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fece8 = v14219;

    // 0x1413958f8: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed70 = v14246;

    // 0x141395904: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001fed98 = v14259;

    // 0x141395913: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedb0 = v14272;

    // 0x14139591f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed88 = v14285;

    // 0x14139592e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001feda0 = v14298;

    // 0x14139593a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed80 = v14311;

    // 0x141395949: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fecf7 = t859;
    *(uint8_t*)0x7fff001fecf6 = t860;
    *(uint8_t*)0x7fff001fecf5 = t861;
    *(uint8_t*)0x7fff001fecf4 = t862;
    *(uint8_t*)0x7fff001fecf3 = t863;
    *(uint8_t*)0x7fff001fecf2 = t864;
    *(uint8_t*)0x7fff001fecf1 = t865;
    *(uint64_t*)0x7fff001fecf0 = v14324;

    // 0x141395992: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xac53d7e5c;

    // 0x1413959d6: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001fed90 = v14203;

    // 0x1413959ee: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001feda8 = v14493;

    // 0x141395a02: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xac53d7e5c;

    // 0x141395a28: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed10 = v14569;

    // 0x141395a4c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xa00;

    // 0x141395a52: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x805a7;

    // 0x141395a63: mov dword ptr [r9 + rdx], r11d
    *(uint32_t*)0x7fff001fedc0 = 0x1de5aa7;

    // 0x141395a71: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedc8 = v14732;

    // 0x141395a85: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed20 = v13612;

    // 0x141395b15: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1838234bc5b54554;

    // 0x141395b1b: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed08 = v14936;

    // 0x141395b5b: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fedd0 = v14844;

    // 0x141395b6d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdf44c2a9aef4d0ac;

    // 0x141395b73: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed18 = v15050;

    // 0x141395ba8: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141395bc1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf147c5f11e4417e7;

    // 0x141395bc7: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed28 = v15158;

    // 0x141395bd6: mov dword ptr [rbp - 0x64], eax
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141395bf5: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee08 = v15219;

    // 0x141395c0b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fede8 = v15240;

    // 0x141395c19: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8ca3b2dfd8ffc89;

    // 0x141395c2c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8ca3b2dfd8ffc8a;

    // 0x141395c35: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fede0 = v15286;

    // 0x141395cad: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fedd8 = v15355;

    // 0x141395e2e: mov qword ptr [r12 + rcx], rdx
    *(uint64_t*)0x7fff001fedc0 = v15859;

    // 0x141395e32: mov qword ptr [r14 + r11], rbx
    *(uint64_t*)0x7fff001fedc0 = v15544;

    // 0x141395e4d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x88583de456e16a40;

    // 0x141395f08: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed38 = v16117;

    // 0x141395f26: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed40 = v16157;

    // 0x141395f37: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedc8 = v16179;

    // 0x141395f55: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee08 = v16215;

    // 0x141395fac: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed48 = v16325;

    // 0x141395feb: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fede8 = v16393;

    // 0x141395ff9: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed30 = v16424;

    // 0x14139600a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fede0 = v16444;

    // 0x1413960de: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed58 = v16692;

    // 0x14139611b: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed68 = v16774;

    // 0x141396142: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed60 = v16820;

    // 0x14139615f: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed50 = v16853;

    // 0x1413961a9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fedf0 = v16946;

    // 0x1413961b8: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fedf8 = v16975;

    // 0x14139620d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fedd0 = v17088;

    // 0x1413962b8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee10 = v17285;

    // 0x141396308: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x95d5d0234f23ed6b;

    // 0x141396380: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee00 = v17447;

    // 0x141396397: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee08 = v17575;

    // 0x1413963e6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x3ffd6a000;

    // 0x1413963f0: cmp edi, 0x19d4d2fb
    *(bytes<0>*)<sym> = 0xfc007fc4;

    // 0x1413964a2: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee3f = 0xaf;
    *(uint8_t*)0x7fff001fee3e = 0x7e;
    *(uint8_t*)0x7fff001fee3d = 0xa;
    *(uint8_t*)0x7fff001fee3c = 0x5d;
    *(uint8_t*)0x7fff001fee3b = 0xb9;
    *(uint8_t*)0x7fff001fee3a = 0x58;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = v17583;

    // 0x1413964a5: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v17915;

    // 0x141396529: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x3;
    *(uint8_t*)0x7fff001fee69 = 0xf1;
    *(uint64_t*)0x7fff001fee68 = v18105;

    // 0x141396549: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xef;
    *(uint64_t*)0x7fff001feee0 = v18136;

    // 0x14139655d: cmp qword ptr [rbp - 0xc8], 0
    *(bytes<0>*)<sym> = v16692;

    // 0x1413965a4: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x1f;
    *(uint8_t*)0x7fff001fef22 = 0xff;
    *(uint8_t*)0x7fff001fef21 = 0xc0;
    *(uint64_t*)0x7fff001fef20 = v18240;

    // 0x1413965cd: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v18275;

    // 0x1413965f1: mov qword ptr [r15 + 0x128], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v18304;

    // 0x14139665b: mov qword ptr [r15 + 0x170], rdi
    *(uint64_t*)0x7fff001fefa8 = v18424;

    // 0x141396716: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd0 = v18646;

    // 0x141396735: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefd8 = v18677;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v18847;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xf0;
    *(uint8_t*)0x7fff001fec98 = 0xd0;
    *(uint128_t*)0x7fff001fec90 = 0x7fff001ff0d0af7e0a5db9585b10;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x3;
    *(uint8_t*)0x7fff001fecc1 = 0xf1;
    *(uint128_t*)0x7fff001fecc0 = 0x3f100;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t866;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = v13123;
    *(uint8_t*)0x7fff001fecee = v13124;
    *(uint8_t*)0x7fff001feced = v13125;
    *(uint8_t*)0x7fff001fecec = v13126;
    *(uint8_t*)0x7fff001feceb = v13127;
    *(uint8_t*)0x7fff001fecea = v13128;
    *(uint8_t*)0x7fff001fece9 = v13129;
    *(uint8_t*)0x7fff001fece7 = v13104;
    *(uint8_t*)0x7fff001fece6 = v13105;
    *(uint8_t*)0x7fff001fece5 = v13106;
    *(uint8_t*)0x7fff001fece4 = v13107;
    *(uint8_t*)0x7fff001fece3 = v13108;
    *(uint8_t*)0x7fff001fece2 = v13109;
    *(uint8_t*)0x7fff001fece1 = v13110;
    *(uint128_t*)0x7fff001fece0 = v19070;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf1;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x7fff001ff1000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x16;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xef;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint128_t*)0x7fff001fed50 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x1f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xc0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x1fffc0070000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t867;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = v13411;
    *(uint8_t*)0x7fff001fed8e = v13412;
    *(uint8_t*)0x7fff001fed8d = v13413;
    *(uint8_t*)0x7fff001fed8c = v13414;
    *(uint8_t*)0x7fff001fed8b = v13415;
    *(uint8_t*)0x7fff001fed8a = v13416;
    *(uint8_t*)0x7fff001fed89 = v13417;
    *(uint8_t*)0x7fff001fed87 = v18284;
    *(uint8_t*)0x7fff001fed86 = v18285;
    *(uint8_t*)0x7fff001fed85 = v18286;
    *(uint8_t*)0x7fff001fed84 = v18287;
    *(uint8_t*)0x7fff001fed83 = v18288;
    *(uint8_t*)0x7fff001fed82 = v18289;
    *(uint8_t*)0x7fff001fed81 = v18290;
    *(uint128_t*)0x7fff001fed80 = v19451;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t868;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v13433;
    *(uint8_t*)0x7fff001fed9e = v13434;
    *(uint8_t*)0x7fff001fed9d = v13435;
    *(uint8_t*)0x7fff001fed9c = v13436;
    *(uint8_t*)0x7fff001fed9b = v13437;
    *(uint8_t*)0x7fff001fed9a = v13438;
    *(uint8_t*)0x7fff001fed99 = v13439;
    *(uint8_t*)0x7fff001fed97 = v13422;
    *(uint8_t*)0x7fff001fed96 = v13423;
    *(uint8_t*)0x7fff001fed95 = v13424;
    *(uint8_t*)0x7fff001fed94 = v13425;
    *(uint8_t*)0x7fff001fed93 = v13426;
    *(uint8_t*)0x7fff001fed92 = v13427;
    *(uint8_t*)0x7fff001fed91 = v13428;
    *(uint128_t*)0x7fff001fed90 = v19490;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t869;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v18313;
    *(uint8_t*)0x7fff001fedbe = v18314;
    *(uint8_t*)0x7fff001fedbd = v18315;
    *(uint8_t*)0x7fff001fedbc = v18316;
    *(uint8_t*)0x7fff001fedbb = v18317;
    *(uint8_t*)0x7fff001fedba = v18318;
    *(uint8_t*)0x7fff001fedb9 = v18319;
    *(uint8_t*)0x7fff001fedb7 = v13463;
    *(uint8_t*)0x7fff001fedb6 = v13464;
    *(uint8_t*)0x7fff001fedb5 = v13465;
    *(uint8_t*)0x7fff001fedb4 = v13466;
    *(uint8_t*)0x7fff001fedb3 = v13467;
    *(uint8_t*)0x7fff001fedb2 = v13468;
    *(uint8_t*)0x7fff001fedb1 = v13469;
    *(uint128_t*)0x7fff001fedb0 = v19567;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t870;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v13534;
    *(uint8_t*)0x7fff001fedee = v13535;
    *(uint8_t*)0x7fff001feded = v13536;
    *(uint8_t*)0x7fff001fedec = v13537;
    *(uint8_t*)0x7fff001fedeb = v13538;
    *(uint8_t*)0x7fff001fedea = v13539;
    *(uint8_t*)0x7fff001fede9 = v13540;
    *(uint8_t*)0x7fff001fede7 = v13523;
    *(uint8_t*)0x7fff001fede6 = v13524;
    *(uint8_t*)0x7fff001fede5 = v13525;
    *(uint8_t*)0x7fff001fede4 = v13526;
    *(uint8_t*)0x7fff001fede3 = v13527;
    *(uint8_t*)0x7fff001fede2 = v13528;
    *(uint8_t*)0x7fff001fede1 = v13529;
    *(uint128_t*)0x7fff001fede0 = v19682;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x4d;
    *(uint8_t*)0x7fff001fee06 = 0x63;
    *(uint8_t*)0x7fff001fee05 = 0xb8;
    *(uint8_t*)0x7fff001fee04 = 0xac;
    *(uint8_t*)0x7fff001fee03 = 0x58;
    *(uint8_t*)0x7fff001fee02 = 0x5b;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint128_t*)0x7fff001fee00 = 0x4d63b8ac585b4bbb;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0xfffffffffffffe580000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421fcfe8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fec97 = 0xbd;
    *(uint8_t*)0x7fff001fec96 = 0x6e;
    *(uint8_t*)0x7fff001fec95 = 0xcc;
    *(uint8_t*)0x7fff001fec94 = 0xea;
    *(uint8_t*)0x7fff001fec93 = 0xb1;
    *(uint8_t*)0x7fff001fec92 = 0x6c;
    *(uint8_t*)0x7fff001fec91 = 0xf6;
    *(uint64_t*)0x7fff001fec90 = v19896;

    // 0x1421fcff9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fee2f = 0xf9;
    *(uint8_t*)0x7fff001fee2e = 0x20;
    *(uint8_t*)0x7fff001fee2d = 0x8c;
    *(uint8_t*)0x7fff001fee2c = 0x3c;
    *(uint8_t*)0x7fff001fee2b = 0x1;
    *(uint8_t*)0x7fff001fee2a = 0xfc;
    *(uint8_t*)0x7fff001fee29 = 0x5b;
    *(uint64_t*)0x7fff001fee28 = v19917;

    // 0x1429e1b2e: push rbp
    *(uint8_t*)0x7fff001fec87 = t871;
    *(uint8_t*)0x7fff001fec86 = t872;
    *(uint8_t*)0x7fff001fec85 = t873;
    *(uint8_t*)0x7fff001fec84 = t874;
    *(uint8_t*)0x7fff001fec83 = t875;
    *(uint8_t*)0x7fff001fec82 = t876;
    *(uint8_t*)0x7fff001fec81 = t877;
    *(uint64_t*)0x7fff001fec80 = v18843;

    // 0x1429e1b4d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x10ddc56cfea8dcd3;

    // 0x1429e1b53: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v19997;

    // 0x1429e1b66: cmp r15, rax
    *(bytes<0>*)<sym> = 0x10ddc56cfea8dcd4;

    // 0x1429e1b6c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v20027;

    // 0x1429e1b85: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x7f;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0xef;
    *(uint64_t*)0x7fff001febf0 = v20040;

    // 0x1429e1bac: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fec20 = v20086;

    // 0x1429e1bcd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fec70 = v20124;

    // 0x1429e1bee: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fec60 = v20162;

    // 0x1429e1c0f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fec30 = v20200;

    // 0x1429e1c30: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fec38 = v20238;

    // 0x1429e1c44: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x7f;
    *(uint8_t*)0x7fff001feb44 = 0xff;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x1f;
    *(uint8_t*)0x7fff001feb41 = 0xec;
    *(uint64_t*)0x7fff001feb40 = v19873;

    // 0x1429e1c58: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fec48 = v20287;

    // 0x1429e1cd0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fec68 = v20406;

    // 0x1429e1d07: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fec17 = 0xf9;
    *(uint8_t*)0x7fff001fec16 = 0x20;
    *(uint8_t*)0x7fff001fec15 = 0x8c;
    *(uint8_t*)0x7fff001fec14 = 0x3c;
    *(uint8_t*)0x7fff001fec13 = 0x1;
    *(uint8_t*)0x7fff001fec12 = 0xfc;
    *(uint8_t*)0x7fff001fec11 = 0x5b;
    *(uint64_t*)0x7fff001fec10 = v19978;

    // 0x1429e1d2b: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001feb70 = v20510;

    // 0x1429e1d74: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x4;
    *(uint64_t*)0x7fff001fec20 = v20599;

    // 0x1429e1d80: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fec70 = v20616;

    // 0x1429e1d8c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v20633;

    // 0x1429e1d98: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fec30 = v20650;

    // 0x1429e1da4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x4;
    *(uint64_t*)0x7fff001fec38 = v20667;

    // 0x1429e1db0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x4;
    *(uint64_t*)0x7fff001fec48 = v20684;

    // 0x1429e1db8: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001feba0 = v20699;

    // 0x1429e1dc3: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x4;
    *(uint64_t*)0x7fff001feba8 = v20714;

    // 0x1429e1dce: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001feb98 = v20729;

    // 0x1429e1de7: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001feb90 = v20756;

    // 0x1429e1e09: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0xff;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xfa;
    *(uint64_t*)0x7fff001fec40 = v20782;

    // 0x1429e1e2f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v20834;

    // 0x1429e1e40: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v20434;

    // 0x1429e1e5b: mov byte ptr [rbp - 0x98], bl
    *(uint8_t*)0x7fff001febe8 = 0xd6;

    // 0x1429e1e75: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fec57 = 0x13;
    *(uint8_t*)0x7fff001fec56 = 0xf0;
    *(uint8_t*)0x7fff001fec55 = 0xf3;
    *(uint8_t*)0x7fff001fec54 = 0xe;
    *(uint8_t*)0x7fff001fec53 = 0x3f;
    *(uint8_t*)0x7fff001fec52 = 0x3;
    *(uint8_t*)0x7fff001fec51 = 0x6c;
    *(uint64_t*)0x7fff001fec50 = v20591;

    // 0x1429e1e8b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v20951;

    // 0x1429e1ed5: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9f91541bea320306;

    // 0x1429e1edb: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v21057;

    // 0x1429e1eec: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v21074;

    // 0x1429e1f08: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6321e3b3e28f3fda;

    // 0x1429e1f11: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v21117;

    // 0x1429e1f3d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x1;
    *(uint8_t*)0x7fff001feb33 = 0x40;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x3d;
    *(uint64_t*)0x7fff001feb30 = v21153;

    // 0x1429e1f7f: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001feb88 = v21258;

    // 0x1429e1fc9: mov dword ptr [rbp - 0xd0], ebx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1;
    *(uint8_t*)0x7fff001febb1 = 0xff;
    *(uint8_t*)0x7fff001febb0 = 0xfc;
    *(uint32_t*)0x7fff001febb0 = 0x1fffc;

    // 0x1429e1fde: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xffebfe00;

    // 0x1429e1fe4: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x108a054b;

    // 0x1429e1ff4: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001feb3f = 0xbd;
    *(uint8_t*)0x7fff001feb3e = 0x6e;
    *(uint8_t*)0x7fff001feb3d = 0xcc;
    *(uint8_t*)0x7fff001feb3c = 0xea;
    *(uint8_t*)0x7fff001feb3b = 0xb1;
    *(uint8_t*)0x7fff001feb3a = 0x6c;
    *(uint8_t*)0x7fff001feb39 = 0xf6;
    *(uint64_t*)0x7fff001feb38 = v21421;

    // 0x1429e1fff: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x7f;
    *(uint8_t*)0x7fff001feb4c = 0xff;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x1f;
    *(uint8_t*)0x7fff001feb49 = 0xf0;
    *(uint64_t*)0x7fff001feb48 = v21434;

    // 0x1429e200a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x3;
    *(uint8_t*)0x7fff001febf9 = 0xf1;
    *(uint64_t*)0x7fff001febf8 = v21447;

    // 0x1429e2015: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x60;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x4;
    *(uint64_t*)0x7fff001fec28 = v21460;

    // 0x1429e201d: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001feac7 = t878;
    *(uint8_t*)0x7fff001feac6 = t879;
    *(uint8_t*)0x7fff001feac5 = t880;
    *(uint8_t*)0x7fff001feac4 = t881;
    *(uint8_t*)0x7fff001feac3 = t882;
    *(uint8_t*)0x7fff001feac2 = t883;
    *(uint8_t*)0x7fff001feac1 = t884;
    *(uint64_t*)0x7fff001feac0 = v21473;

    // 0x1429e202b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x1f;
    *(uint8_t*)0x7fff001fec1a = 0xff;
    *(uint8_t*)0x7fff001fec19 = 0xc0;
    *(uint64_t*)0x7fff001fec18 = v21486;

    // 0x1429e2036: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001feb5f = t885;
    *(uint8_t*)0x7fff001feb5e = t886;
    *(uint8_t*)0x7fff001feb5d = t887;
    *(uint8_t*)0x7fff001feb5c = t888;
    *(uint8_t*)0x7fff001feb5b = t889;
    *(uint8_t*)0x7fff001feb5a = t890;
    *(uint8_t*)0x7fff001feb59 = t891;
    *(uint64_t*)0x7fff001feb58 = v21499;

    // 0x1429e2044: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001feb57 = t892;
    *(uint8_t*)0x7fff001feb56 = t893;
    *(uint8_t*)0x7fff001feb55 = t894;
    *(uint8_t*)0x7fff001feb54 = t895;
    *(uint8_t*)0x7fff001feb53 = t896;
    *(uint8_t*)0x7fff001feb52 = t897;
    *(uint8_t*)0x7fff001feb51 = t898;
    *(uint64_t*)0x7fff001feb50 = v21512;

    // 0x1429e2052: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001feadf = t899;
    *(uint8_t*)0x7fff001feade = t900;
    *(uint8_t*)0x7fff001feadd = t901;
    *(uint8_t*)0x7fff001feadc = t902;
    *(uint8_t*)0x7fff001feadb = t903;
    *(uint8_t*)0x7fff001feada = t904;
    *(uint8_t*)0x7fff001fead9 = t905;
    *(uint64_t*)0x7fff001fead8 = v21525;

    // 0x1429e2060: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fead7 = t906;
    *(uint8_t*)0x7fff001fead6 = t907;
    *(uint8_t*)0x7fff001fead5 = t908;
    *(uint8_t*)0x7fff001fead4 = t909;
    *(uint8_t*)0x7fff001fead3 = t910;
    *(uint8_t*)0x7fff001fead2 = t911;
    *(uint8_t*)0x7fff001fead1 = t912;
    *(uint64_t*)0x7fff001fead0 = v21538;

    // 0x1429e206e: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001feacf = t913;
    *(uint8_t*)0x7fff001feace = t914;
    *(uint8_t*)0x7fff001feacd = t915;
    *(uint8_t*)0x7fff001feacc = t916;
    *(uint8_t*)0x7fff001feacb = t917;
    *(uint8_t*)0x7fff001feaca = t918;
    *(uint8_t*)0x7fff001feac9 = t919;
    *(uint64_t*)0x7fff001feac8 = v21551;

    // 0x1429e207c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001feb6f = 0x4d;
    *(uint8_t*)0x7fff001feb6e = 0x63;
    *(uint8_t*)0x7fff001feb6d = 0xb8;
    *(uint8_t*)0x7fff001feb6c = 0xac;
    *(uint8_t*)0x7fff001feb6b = 0x58;
    *(uint8_t*)0x7fff001feb6a = 0x5b;
    *(uint8_t*)0x7fff001feb69 = 0x4b;
    *(uint64_t*)0x7fff001feb68 = v21564;

    // 0x1429e208a: mov qword ptr [r15 + rax], rsi
    *(uint8_t*)0x7fff001feff7 = t892;
    *(uint8_t*)0x7fff001feff6 = t893;
    *(uint8_t*)0x7fff001feff5 = t894;
    *(uint8_t*)0x7fff001feff4 = t895;
    *(uint8_t*)0x7fff001feff3 = t896;
    *(uint8_t*)0x7fff001feff2 = t897;
    *(uint8_t*)0x7fff001feff1 = t898;
    *(uint64_t*)0x7fff001feff0 = v21512;

    // 0x1429e2092: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001fefef = t878;
    *(uint8_t*)0x7fff001fefee = t879;
    *(uint8_t*)0x7fff001fefed = t880;
    *(uint8_t*)0x7fff001fefec = t881;
    *(uint8_t*)0x7fff001fefeb = t882;
    *(uint8_t*)0x7fff001fefea = t883;
    *(uint8_t*)0x7fff001fefe9 = t884;
    *(uint64_t*)0x7fff001fefe8 = v21473;

    // 0x1429e209a: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001fefe7 = t885;
    *(uint8_t*)0x7fff001fefe6 = t886;
    *(uint8_t*)0x7fff001fefe5 = t887;
    *(uint8_t*)0x7fff001fefe4 = t888;
    *(uint8_t*)0x7fff001fefe3 = t889;
    *(uint8_t*)0x7fff001fefe2 = t890;
    *(uint8_t*)0x7fff001fefe1 = t891;
    *(uint64_t*)0x7fff001fefe0 = v21499;

    // 0x1429e20a2: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v21460;

    // 0x1429e20aa: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf1;
    *(uint64_t*)0x7fff001fefd0 = v21277;

    // 0x1429e20b2: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fefcf = t913;
    *(uint8_t*)0x7fff001fefce = t914;
    *(uint8_t*)0x7fff001fefcd = t915;
    *(uint8_t*)0x7fff001fefcc = t916;
    *(uint8_t*)0x7fff001fefcb = t917;
    *(uint8_t*)0x7fff001fefca = t918;
    *(uint8_t*)0x7fff001fefc9 = t919;
    *(uint64_t*)0x7fff001fefc8 = v21551;

    // 0x1429e20bd: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fefc7 = t899;
    *(uint8_t*)0x7fff001fefc6 = t900;
    *(uint8_t*)0x7fff001fefc5 = t901;
    *(uint8_t*)0x7fff001fefc4 = t902;
    *(uint8_t*)0x7fff001fefc3 = t903;
    *(uint8_t*)0x7fff001fefc2 = t904;
    *(uint8_t*)0x7fff001fefc1 = t905;
    *(uint64_t*)0x7fff001fefc0 = v21525;

    // 0x1429e20c8: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fefbf = t906;
    *(uint8_t*)0x7fff001fefbe = t907;
    *(uint8_t*)0x7fff001fefbd = t908;
    *(uint8_t*)0x7fff001fefbc = t909;
    *(uint8_t*)0x7fff001fefbb = t910;
    *(uint8_t*)0x7fff001fefba = t911;
    *(uint8_t*)0x7fff001fefb9 = t912;
    *(uint64_t*)0x7fff001fefb8 = v21538;

    // 0x1429e20d3: movups xmmword ptr [rsi + rax], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x1429e20fa: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xf1;
    *(uint64_t*)0x7fff001fec08 = v21277;

    // 0x1429e2111: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffe8020;

    // 0x1429e211c: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xfffe8020;

    // 0x1429e2130: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0xe;
    *(uint8_t*)0x7fff001fef9a = 0xac;
    *(uint8_t*)0x7fff001fef99 = 0x6;
    *(uint64_t*)0x7fff001fef98 = v21839;

    // 0x1429e2139: cmp edx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x3eeabff2;

    // 0x1429e2195: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001feb77 = 0xef;
    *(uint8_t*)0x7fff001feb76 = 0xba;
    *(uint8_t*)0x7fff001feb75 = 0xd0;
    *(uint8_t*)0x7fff001feb74 = 0x3;
    *(uint8_t*)0x7fff001feb73 = 0x90;
    *(uint8_t*)0x7fff001feb72 = 0x95;
    *(uint8_t*)0x7fff001feb71 = 0xf4;
    *(uint64_t*)0x7fff001feb70 = v21919;

    // 0x1429e21ab: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fec68 = v22021;

    // 0x1429e21fd: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xfffc0f00;

    // 0x1429e2220: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x3f001;

    // 0x1429e2240: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v22145;

    // 0x1429e2255: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e225c: mov dword ptr [rbp - 0x20], r14d
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1429e2286: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e2299: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e22b5: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x7f;

    // 0x1429e22cf: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v22457;

    // 0x1429e22f4: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e22fc: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e234d: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e235a: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e236e: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e237a: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e2398: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x7f;
    *(uint8_t*)0x7fff001feb8c = 0xff;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x1f;
    *(uint8_t*)0x7fff001feb89 = 0xf1;
    *(uint64_t*)0x7fff001feb88 = v22775;

    // 0x1429e23cb: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e23e7: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e2412: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e2460: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1429e247b: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e2498: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e252e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v23201;

    // 0x1429e2561: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v23399;

    // 0x1429e2572: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001febc7 = 0xd;
    *(uint8_t*)0x7fff001febc6 = 0xcc;
    *(uint8_t*)0x7fff001febc5 = 0x6e;
    *(uint8_t*)0x7fff001febc4 = 0xc4;
    *(uint8_t*)0x7fff001febc3 = 0xce;
    *(uint8_t*)0x7fff001febc2 = 0x25;
    *(uint8_t*)0x7fff001febc1 = 0x33;
    *(uint64_t*)0x7fff001febc0 = v23320;

    // 0x1429e2586: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v23450;

    // 0x1429e25e3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v23560;

    // 0x1429e25f5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v23582;
```
