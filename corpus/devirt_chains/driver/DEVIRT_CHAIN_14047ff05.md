# Devirtualized pseudocode — chain driver_14047ff05

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047ff05` |
| seed | `0x8cca4cd61b2f25bd` |
| insns_emulated | `1277` |
| expected_insns | `1065` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1160 |
| raw mem_writes | 1363 |
| stmts after lifting | 2523 |
| constant-only writes before fold | 1233 |
| constant-only writes after fold  | 1233 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 762 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2838 + v2792)
    t2 = (v2840 + v2831)
    t3 = (v2848 >> 0x3f)
    t4 = (v2863 >> 0x3f)
    t5 = zext<?>(v2872)
    t6 = concat(extract<63:8>(v2873), (extract<7:0>(v2865) ^ 0x65))
    t7 = zext<?>(v2882)
    t8 = concat(extract<63:8>(v2883), (extract<7:0>(v2865) ^ extract<7:0>(v2856)))
    t9 = concat(extract<63:8>(v2883), ((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)))
   t10 = concat(extract<63:8>(v2883), (((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856)))
   t11 = (v2908 ^ v2906)
   t12 = (v2910 * v2906)
   t13 = (v2921 >> 0x3c)
   t14 = (v2947 >> 0x34)
   t15 = zext<?>(v2958)
   t16 = (v2951 >> (zext<64>(extract<7:0>(v2923)) & 0x3f))
   t17 = (v2961 ^ v2917)
   t18 = (v2968 * v2906)
   t19 = (v2981 ^ v2979)
   t20 = (v2983 * v2979)
   t21 = (v2994 >> 0x3c)
   t22 = (v3003 >> 0x34)
   t23 = zext<?>(v3014)
   t24 = (v3007 >> (zext<64>(extract<7:0>(v2996)) & 0x3f))
   t25 = (v3017 ^ v2990)
   t26 = (v3024 * v2979)
   t27 = (v3031 ^ v2975)
   t28 = (v3042 ^ v3035)
   t29 = (v3053 ^ v3051)
   t30 = (v3055 * v3051)
   t31 = (v3066 >> 0x3c)
   t32 = (v3075 >> 0x34)
   t33 = zext<?>(v3090)
   t34 = (v3083 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t35 = (v3093 ^ v3062)
   t36 = (v3100 * v3051)
   t37 = (v3107 ^ v2975)
   t38 = (v3118 ^ v3111)
   t39 = (v2792 ^ v3127)
   t40 = (v3129 * v3127)
   t41 = (v3140 >> 0x3c)
   t42 = (v3149 >> 0x34)
   t43 = zext<?>(v3162)
   t44 = (v3153 >> (zext<64>(extract<7:0>(v3142)) & 0x3f))
   t45 = (v3120 | v3044)
   t46 = (v3165 ^ v3136)
   t47 = (v3181 * v3127)
   t48 = (v3198 ^ v2975)
   t49 = (v3221 ^ v3214)
   t50 = concat(extract<63:8>(v2883), ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856))))
   t51 = (v3223 | v3172)
   t52 = concat(extract<63:8>(v3234), ((v3239 == 0) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v3234), (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856)))))
   t54 = concat(extract<63:8>(v2865), (extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856))))))
   t55 = concat(extract<63:8>(v2865), ((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0x65)))
   t56 = concat(extract<63:8>(v2865), (((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0x65)) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856))))))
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
   t68 = (v3740 + v3758)
   t69 = (v3748 - v3758)
   t70 = (v3778 + v3770)
   t71 = (v4506 ^ v4502)
   t72 = (v4508 * v4502)
   t73 = (v4519 >> 0x3c)
   t74 = (v4547 >> 0x20)
   t75 = zext<?>(v4558)
   t76 = (v4551 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t77 = (v4561 ^ v4515)
   t78 = (v4568 * v4502)
   t79 = (v4581 ^ v4579)
   t80 = (v4585 * v4579)
   t81 = (v4596 >> 0x3c)
   t82 = (v4605 >> 0x20)
   t83 = zext<?>(v4616)
   t84 = (v4609 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t85 = (v4619 ^ v4592)
   t86 = (v4626 * v4579)
   t87 = (v4633 ^ v4575)
   t88 = (v4644 ^ v4637)
   t89 = (v4655 ^ v4653)
   t90 = (v4659 * v4653)
   t91 = (v4670 >> 0x3c)
   t92 = (v4679 >> 0x20)
   t93 = zext<?>(v4690)
   t94 = (v4683 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t95 = (v4693 ^ v4666)
   t96 = (v4700 * v4653)
   t97 = (v4707 ^ v4575)
   t98 = (v4718 ^ v4711)
   t99 = (v4720 | v4646)
  t100 = concat(extract<63:8>(v4646), ((v4772 == 1) ? 0x1 : 0x0))
  t101 = (v4789 ^ v4787)
  t102 = (v4791 * v4787)
  t103 = (v4802 >> 0x3c)
  t104 = (v4811 >> 0x20)
  t105 = zext<?>(v4822)
  t106 = (v4815 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
  t107 = (v4825 ^ v4798)
  t108 = (v4832 * v4787)
  t109 = concat(0x0, (0x1 & ((v4772 == 1) ? 0x1 : 0x0)))
  t110 = (v4839 ^ v4575)
  t111 = (v4859 ^ v4852)
  t112 = concat(0x0, ((v4873 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4891)
  t114 = (v4896 ^ v4894)
  t115 = (v4898 * v4894)
  t116 = (v4909 >> 0x3c)
  t117 = (v4918 >> 0x20)
  t118 = zext<?>(v4929)
  t119 = (v4922 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t120 = zext<?>(v4939)
  t121 = (v4932 ^ v4905)
  t122 = (v4960 * v4894)
  t123 = (v4967 ^ v4575)
  t124 = (v4971 - v4978)
  t125 = (v4994 + v4986)
  t126 = concat(extract<63:8>(v4905), 0xf4)
  t127 = zext<?>(v5032)
  t128 = zext<?>(v5088)
  t129 = zext<?>(v5184)
  t130 = (v4996 * v4947)
  t131 = zext<?>(v5280)
  t132 = (v5214 + v4978)
  t133 = (v5383 - v5355)
  t134 = concat(0x0, (0x1 & v3492))
  t135 = zext<?>(v5405)
  t136 = (v5355 + v5393)
  t137 = -(v5419)
  t138 = (v5429 * v5406)
  t139 = (v5421 - v5431)
  t140 = (v5443 + v5435)
  t141 = (v5457 ^ v5453)
  t142 = (v5459 * v5453)
  t143 = (v5470 >> 0x3c)
  t144 = (v5498 >> 0x20)
  t145 = zext<?>(v5509)
  t146 = (v5502 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
  t147 = (v5512 ^ v5466)
  t148 = (v5528 ^ v5526)
  t149 = (v5532 * v5526)
  t150 = (v5543 >> 0x3c)
  t151 = (v5552 >> 0x20)
  t152 = zext<?>(v5563)
  t153 = (v5556 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
  t154 = (v5519 * v5453)
  t155 = (v5566 ^ v5539)
  t156 = (v5577 * v5526)
  t157 = (v5584 ^ v5573)
  t158 = (v5597 ^ v5595)
  t159 = (v5599 * v5595)
  t160 = (v5610 >> 0x3c)
  t161 = (v5619 >> 0x20)
  t162 = zext<?>(v5630)
  t163 = (v5623 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
  t164 = (v5640 ^ v5588)
  t165 = (v5633 ^ v5606)
  t166 = (v5649 * v5595)
  t167 = (v5656 ^ v5573)
  t168 = (v5667 ^ v5660)
  t169 = (v5669 | v5642)
  t170 = concat(0x0, ((v5709 == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((v5709 == 1) ? 0x1 : 0x0) & 0x1))
  t172 = (v5722 ^ v5720)
  t173 = (v5724 * v5720)
  t174 = (v5735 >> 0x3c)
  t175 = (v5744 >> 0x20)
  t176 = zext<?>(v5755)
  t177 = (v5748 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
  t178 = (v5758 ^ v5731)
  t179 = (v5765 * v5720)
  t180 = (v5772 ^ v5573)
  t181 = concat(0x0, ((v5791 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5798)
  t183 = zext<?>(v5801)
  t184 = (v5813 ^ v5811)
  t185 = (v5815 * v5811)
  t186 = (v5826 >> 0x3c)
  t187 = (v5835 >> 0x20)
  t188 = zext<?>(v5846)
  t189 = (v5839 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
  t190 = (v5849 ^ v5822)
  t191 = (v5856 * v5811)
  t192 = (v5863 ^ v5573)
  t193 = (v5885 - v5355)
  t194 = (v5887 - v5393)
  t195 = (v5895 - v5431)
  t196 = (v5903 - v5700)
  t197 = (v5919 + v5911)
  t198 = (v5355 + v4231)
  t199 = (v5929 + v5393)
  t200 = (v5937 + v5431)
  t201 = (v5945 + v5700)
  t202 = (v5961 + v5953)
  t203 = (v5921 * v5809)
  t204 = (v5963 + v5984)
  t205 = (v6036 - v6038)
  t206 = (v6048 | v4735)
  t207 = (v6040 * v6050)
  t208 = (v6102 + v6057)
  t209 = -(v6104)
  t210 = (v6057 + v6124)
  t211 = -(v6128)
  t212 = (v6138 * v6146)
  t213 = (v6154 - v6120)
  t214 = (v6161 - v6136)
  t215 = (v6169 - v6148)
  t216 = (v6185 + v6177)
  t217 = (v6195 + v6120)
  t218 = (v6197 + v6148)
  t219 = (v6213 | v5687)
  t220 = (v6187 * v6215)
  t221 = (v6205 + v6222)
  t222 = (v6247 - v6254)
  t223 = (v6264 + v6256)
  t224 = (v6266 * v6061)
  t225 = (v6280 - v6254)
  t226 = (v6287 - v6274)
  t227 = (v6303 + v6295)
  t228 = (v6313 + v6274)
  t229 = (v6254 + v6317)
  t230 = (v6333 | v6215)
  t231 = -(v6317)
  t232 = (v6342 * v6335)
  t233 = (v6350 + v6325)
  t234 = (v6386 & v6396)
  t235 = (v6414 >> 0x23)
  t236 = zext<?>(v6432)
  t237 = zext<?>(v6448)
  t238 = zext<?>(v6472)
  t239 = (v6473 << 0x23)
  t240 = (v6375 - v6488)
  t241 = (v6532 - v3592)
  t242 = (v6534 - v6011)
  t243 = (v6550 + v6542)
  t244 = (v6495 * v6577)
  t245 = (v6584 + v6503)
  t246 = (v6616 | v4767)
  t247 = concat(extract<63:8>(v6433), ((v6623 == 0) ? 0x1 : 0x0))
  t248 = concat(extract<63:8>(v6433), (((v6623 == 0) ? 0x1 : 0x0) & 0x9a))
  t249 = zext<?>(v6642)
  t250 = (v6643 | v6335)
  t251 = (v6645 | v6652)
  t252 = (v6654 * v6552)
  t253 = (v6661 + v6028)
  t254 = (v6684 - v6503)
  t255 = (v6686 * v6577)
  t256 = (v6694 + v6503)
  t257 = (v6759 - v6752)
  t258 = (v6769 + v6761)
  t259 = concat(extract<63:8>(v6779), ~(v3271))
  t260 = concat(0x0, ~(v3271))
  t261 = zext<?>(v6793)
  t262 = zext<?>(v6796)
  t263 = (v6813 * v6771)
  t264 = (v6826 + v6820)
  t265 = zext<?>(v6886)
  t266 = zext<?>(v6894)
  t267 = zext<?>(v6902)
  t268 = (v6903 | v6215)
  t269 = (v6917 * v6910)
  t270 = (v6923 + v6919)
  t271 = (v6925 * v4348)
  t272 = (v7618 - v7649)
  t273 = (v7651 + v7642)
  t274 = (v7659 * v6050)
  t275 = (v7649 + v7667)
  t276 = -(v7671)
  t277 = (v7667 + v7693)
  t278 = (v7705 - v7689)
  t279 = (v7707 - v7693)
  t280 = (v7693 + v7689)
  t281 = -(v7697)
  t282 = (v7739 * v7741)
  t283 = (v7715 - v7743)
  t284 = (v7731 - v7743)
  t285 = (v7723 + v7743)
  t286 = (v7755 - v7773)
  t287 = (v7763 + v7773)
  t288 = (v7777 * v7793)
  t289 = (v7785 + v7795)
  t290 = (v7818 + v5867)
  t291 = (v7820 * v7793)
  t292 = (v7830 + v7838)
  t293 = (v7899 * v4940)
  t294 = (v7889 - v7907)
  t295 = (v7919 + v7911)
  t296 = (v7911 - v7929)
  t297 = (v7741 * v7933)
  t298 = (v7933 - v7941)
  t299 = (v7955 + v7945)
  t300 = (v7945 - v7965)
  t301 = (v7969 * v7793)
  t302 = (v7989 + v7907)
  t303 = (v7997 + v7929)
  t304 = (v8005 + v7953)
  t305 = (v8013 + v7965)
  t306 = (v8021 + v7977)
  t307 = (v8037 + v8029)
  t308 = (v8039 + v7478)
  t309 = (v8195 * v8193)
  t310 = (v8201 >> 0x20)
  t311 = (v8210 >> 0x3c)
  t312 = (v8203 >> (zext<64>(extract<7:0>(v8212)) & 0x3f))
  t313 = (v8219 ^ v8197)
  t314 = (v8226 * v8193)
  t315 = (v8233 ^ v8191)
  t316 = concat(extract<63:8>(v8131), 0x0)
  t317 = (v8248 * v8237)
  t318 = (v8254 ^ v8191)
  t319 = (v8256 ^ v8250)
  t320 = (v8270 * v8237)
  t321 = (v8276 - v8272)
  t322 = (v8406 * v8404)
  t323 = (v8412 >> 0x20)
  t324 = (v8421 >> 0x3c)
  t325 = (v8414 >> (zext<64>(extract<7:0>(v8423)) & 0x3f))
  t326 = (v8430 ^ v8408)
  t327 = (v8439 * v8404)
  t328 = (v8446 ^ v8402)
  t329 = (v8437 * v8450)
  t330 = -(v8457)
  t331 = zext<?>(v8473)
  t332 = zext<?>(v8480)
  t333 = (v8497 * v8450)
  t334 = -(v8499)
  t335 = (v8515 * v8450)
  t336 = -(v8517)
  t337 = (v8533 * v8450)
  t338 = (v8539 ^ v8402)
  t339 = (v8541 ^ v8535)
  t340 = (v8571 * v8450)
  t341 = (v8577 - v8573)
  t342 = (v8661 * v8659)
  t343 = (v8667 >> 0x20)
  t344 = (v8676 >> 0x3c)
  t345 = (v8669 >> (zext<64>(extract<7:0>(v8678)) & 0x3f))
  t346 = (v8685 ^ v8663)
  t347 = (v8694 * v8659)
  t348 = (v8701 ^ v8655)
  t349 = (v8726 * v8705)
  t350 = -(v8728)
  t351 = (v8744 * v8705)
  t352 = (v8750 ^ v8655)
  t353 = (v8752 ^ v8746)
  t354 = (v8766 * v8705)
  t355 = (v8772 - v8768)
  t356 = (v8838 * v8836)
  t357 = (v8844 >> 0x20)
  t358 = (v8853 >> 0x3c)
  t359 = (v8846 >> (zext<64>(extract<7:0>(v8855)) & 0x3f))
  t360 = (v8862 ^ v8840)
  t361 = (v8869 * v8836)
  t362 = (v8876 ^ v8834)
  t363 = (v8887 * v8880)
  t364 = (v8893 ^ v8889)
  t365 = (v8902 * v8880)
  t366 = (v8908 ^ v8904)
  t367 = (v8917 * v8880)
  t368 = (v8923 ^ v8919)
  t369 = extract<63:56>(v2048)
  t370 = extract<55:48>(v2048)
  t371 = extract<47:40>(v2048)
  t372 = extract<39:32>(v2048)
  t373 = extract<31:24>(v2048)
  t374 = extract<23:16>(v2048)
  t375 = extract<15:8>(v2048)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2054)
  t384 = extract<55:48>(v2054)
  t385 = extract<47:40>(v2054)
  t386 = extract<39:32>(v2054)
  t387 = extract<31:24>(v2054)
  t388 = extract<23:16>(v2054)
  t389 = extract<15:8>(v2054)
  t390 = extract<63:56>(v2058)
  t391 = extract<55:48>(v2058)
  t392 = extract<47:40>(v2058)
  t393 = extract<39:32>(v2058)
  t394 = extract<31:24>(v2058)
  t395 = extract<23:16>(v2058)
  t396 = extract<15:8>(v2058)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2051)
  t405 = extract<55:48>(v2051)
  t406 = extract<47:40>(v2051)
  t407 = extract<39:32>(v2051)
  t408 = extract<31:24>(v2051)
  t409 = extract<23:16>(v2051)
  t410 = extract<15:8>(v2051)
  t411 = extract<63:56>(v2053)
  t412 = extract<55:48>(v2053)
  t413 = extract<47:40>(v2053)
  t414 = extract<39:32>(v2053)
  t415 = extract<31:24>(v2053)
  t416 = extract<23:16>(v2053)
  t417 = extract<15:8>(v2053)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2057)
  t426 = extract<55:48>(v2057)
  t427 = extract<47:40>(v2057)
  t428 = extract<39:32>(v2057)
  t429 = extract<31:24>(v2057)
  t430 = extract<23:16>(v2057)
  t431 = extract<15:8>(v2057)
  t432 = extract<63:56>(v2403)
  t433 = extract<55:48>(v2403)
  t434 = extract<47:40>(v2403)
  t435 = extract<39:32>(v2403)
  t436 = extract<31:24>(v2403)
  t437 = extract<23:16>(v2403)
  t438 = extract<15:8>(v2403)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = extract<31:0>(v2865)
  t454 = extract<31:0>(v2923)
  t455 = extract<31:0>(v2996)
  t456 = extract<31:0>(v3068)
  t457 = extract<31:0>(v3142)
  t458 = (((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0x65)) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0x65)) ^ extract<7:0>(v2856)))))
  t459 = zext<?>(v3271)
  t460 = extract<63:56>(v3428)
  t461 = extract<55:48>(v3428)
  t462 = extract<47:40>(v3428)
  t463 = extract<39:32>(v3428)
  t464 = extract<31:24>(v3428)
  t465 = extract<23:16>(v3428)
  t466 = extract<15:8>(v3428)
  t467 = extract<63:56>(v3279)
  t468 = extract<55:48>(v3279)
  t469 = extract<47:40>(v3279)
  t470 = extract<39:32>(v3279)
  t471 = extract<31:24>(v3272)
  t472 = extract<23:16>(v3272)
  t473 = extract<15:8>(v3272)
  t474 = extract<63:56>(v4244)
  t475 = extract<55:48>(v4244)
  t476 = extract<47:40>(v4244)
  t477 = extract<39:32>(v4244)
  t478 = extract<31:24>(v4244)
  t479 = extract<23:16>(v4244)
  t480 = extract<15:8>(v4244)
  t481 = extract<63:56>(v4257)
  t482 = extract<55:48>(v4257)
  t483 = extract<47:40>(v4257)
  t484 = extract<39:32>(v4257)
  t485 = extract<31:24>(v4257)
  t486 = extract<23:16>(v4257)
  t487 = extract<15:8>(v4257)
  t488 = extract<63:56>(v4270)
  t489 = extract<55:48>(v4270)
  t490 = extract<47:40>(v4270)
  t491 = extract<39:32>(v4270)
  t492 = extract<31:24>(v4270)
  t493 = extract<23:16>(v4270)
  t494 = extract<15:8>(v4270)
  t495 = extract<63:56>(v4283)
  t496 = extract<55:48>(v4283)
  t497 = extract<47:40>(v4283)
  t498 = extract<39:32>(v4283)
  t499 = extract<31:24>(v4283)
  t500 = extract<23:16>(v4283)
  t501 = extract<15:8>(v4283)
  t502 = extract<63:56>(v4296)
  t503 = extract<55:48>(v4296)
  t504 = extract<47:40>(v4296)
  t505 = extract<39:32>(v4296)
  t506 = extract<31:24>(v4296)
  t507 = extract<23:16>(v4296)
  t508 = extract<15:8>(v4296)
  t509 = extract<63:56>(v4322)
  t510 = extract<55:48>(v4322)
  t511 = extract<47:40>(v4322)
  t512 = extract<39:32>(v4322)
  t513 = extract<31:24>(v4322)
  t514 = extract<23:16>(v4322)
  t515 = extract<15:8>(v4322)
  t516 = extract<63:56>(v4348)
  t517 = extract<55:48>(v4348)
  t518 = extract<47:40>(v4348)
  t519 = extract<39:32>(v4348)
  t520 = extract<31:24>(v4348)
  t521 = extract<23:16>(v4348)
  t522 = extract<15:8>(v4348)
  t523 = extract<63:56>(v4361)
  t524 = extract<55:48>(v4361)
  t525 = extract<47:40>(v4361)
  t526 = extract<39:32>(v4361)
  t527 = extract<31:24>(v4361)
  t528 = extract<23:16>(v4361)
  t529 = extract<15:8>(v4361)
  t530 = extract<31:0>(v4521)
  t531 = extract<31:0>(v4598)
  t532 = extract<31:0>(v4672)
  t533 = extract<63:56>(v4767)
  t534 = extract<55:48>(v4767)
  t535 = extract<47:40>(v4767)
  t536 = extract<39:32>(v4767)
  t537 = extract<31:24>(v4767)
  t538 = extract<23:16>(v4767)
  t539 = extract<15:8>(v4767)
  t540 = extract<31:0>(v4804)
  t541 = extract<63:56>(v4868)
  t542 = extract<55:48>(v4868)
  t543 = extract<47:40>(v4868)
  t544 = extract<39:32>(v4868)
  t545 = extract<31:24>(v4868)
  t546 = extract<23:16>(v4868)
  t547 = extract<15:8>(v4868)
  t548 = (0x1 & ((v4772 == 1) ? 0x1 : 0x0))
  t549 = zext<?>(v4890)
  t550 = extract<31:0>(v4911)
  t551 = (extract<31:0>(v4888) & v4891)
  t552 = extract<63:56>(v4940)
  t553 = extract<55:48>(v4940)
  t554 = extract<47:40>(v4940)
  t555 = extract<39:32>(v4940)
  t556 = extract<31:24>(v4939)
  t557 = extract<23:16>(v4939)
  t558 = extract<15:8>(v4939)
  t559 = extract<31:0>(v5030)
  t560 = (0x1 & v3492)
  t561 = zext<?>(v5404)
  t562 = extract<63:56>(v5406)
  t563 = extract<55:48>(v5406)
  t564 = extract<47:40>(v5406)
  t565 = extract<39:32>(v5406)
  t566 = extract<31:24>(v5405)
  t567 = extract<23:16>(v5405)
  t568 = extract<15:8>(v5405)
  t569 = extract<31:0>(v5472)
  t570 = extract<31:0>(v5545)
  t571 = extract<31:0>(v5612)
  t572 = extract<31:0>(v5737)
  t573 = (v5776 - v5783)
  t574 = (((v5709 == 1) ? 0x1 : 0x0) & 0x1)
  t575 = zext<?>(v5797)
  t576 = (extract<31:0>(v5795) & v5798)
  t577 = extract<31:0>(v5828)
  t578 = extract<63:56>(v5867)
  t579 = extract<55:48>(v5867)
  t580 = extract<47:40>(v5867)
  t581 = extract<39:32>(v5867)
  t582 = extract<31:24>(v5867)
  t583 = extract<23:16>(v5867)
  t584 = extract<15:8>(v5867)
  t585 = extract<63:56>(v5809)
  t586 = extract<55:48>(v5809)
  t587 = extract<47:40>(v5809)
  t588 = extract<39:32>(v5809)
  t589 = extract<31:24>(v5801)
  t590 = extract<23:16>(v5801)
  t591 = extract<15:8>(v5801)
  t592 = extract<63:56>(v5988)
  t593 = extract<55:48>(v5988)
  t594 = extract<47:40>(v5988)
  t595 = extract<39:32>(v5988)
  t596 = extract<31:24>(v5988)
  t597 = extract<23:16>(v5988)
  t598 = extract<15:8>(v5988)
  t599 = extract<63:56>(v6050)
  t600 = extract<55:48>(v6050)
  t601 = extract<47:40>(v6050)
  t602 = extract<39:32>(v6050)
  t603 = extract<31:24>(v6050)
  t604 = extract<23:16>(v6050)
  t605 = extract<15:8>(v6050)
  t606 = extract<63:56>(v6226)
  t607 = extract<55:48>(v6226)
  t608 = extract<47:40>(v6226)
  t609 = extract<39:32>(v6226)
  t610 = extract<31:24>(v6226)
  t611 = extract<23:16>(v6226)
  t612 = extract<15:8>(v6226)
  t613 = extract<63:56>(v6354)
  t614 = extract<55:48>(v6354)
  t615 = extract<47:40>(v6354)
  t616 = extract<39:32>(v6354)
  t617 = extract<31:24>(v6354)
  t618 = extract<23:16>(v6354)
  t619 = extract<15:8>(v6354)
  t620 = extract<31:0>(v6416)
  t621 = (extract<31:0>(v6416) + zext<?>(v6442))
  t622 = (v6448 - (v6432 + zext<?>(v6466)))
  t623 = extract<63:56>(v6588)
  t624 = extract<55:48>(v6588)
  t625 = extract<47:40>(v6588)
  t626 = extract<39:32>(v6588)
  t627 = extract<31:24>(v6588)
  t628 = extract<23:16>(v6588)
  t629 = extract<15:8>(v6588)
  t630 = (((v6623 == 0) ? 0x1 : 0x0) & 0x9a)
  t631 = zext<?>(v6641)
  t632 = extract<63:56>(v6665)
  t633 = extract<55:48>(v6665)
  t634 = extract<47:40>(v6665)
  t635 = extract<39:32>(v6665)
  t636 = extract<31:24>(v6665)
  t637 = extract<23:16>(v6665)
  t638 = extract<15:8>(v6665)
  t639 = extract<63:56>(v6698)
  t640 = extract<55:48>(v6698)
  t641 = extract<47:40>(v6698)
  t642 = extract<39:32>(v6698)
  t643 = extract<31:24>(v6698)
  t644 = extract<23:16>(v6698)
  t645 = extract<15:8>(v6698)
  t646 = ~(v3271)
  t647 = zext<?>(v6792)
  t648 = (v6793 & 0x1)
  t649 = extract<63:56>(v6834)
  t650 = extract<55:48>(v6834)
  t651 = extract<47:40>(v6834)
  t652 = extract<39:32>(v6834)
  t653 = extract<31:24>(v6834)
  t654 = extract<23:16>(v6834)
  t655 = extract<15:8>(v6834)
  t656 = extract<31:0>(v6050)
  t657 = (v6886 | 0x1)
  t658 = (v6894 & v6796)
  t659 = extract<63:56>(v6933)
  t660 = extract<55:48>(v6933)
  t661 = extract<47:40>(v6933)
  t662 = extract<39:32>(v6933)
  t663 = extract<31:24>(v6933)
  t664 = extract<23:16>(v6933)
  t665 = extract<15:8>(v6933)
  t666 = extract<63:56>(v7478)
  t667 = extract<55:48>(v7478)
  t668 = extract<47:40>(v7478)
  t669 = extract<39:32>(v7478)
  t670 = extract<31:24>(v7478)
  t671 = extract<23:16>(v7478)
  t672 = extract<15:8>(v7478)
  t673 = extract<63:56>(v7491)
  t674 = extract<55:48>(v7491)
  t675 = extract<47:40>(v7491)
  t676 = extract<39:32>(v7491)
  t677 = extract<31:24>(v7491)
  t678 = extract<23:16>(v7491)
  t679 = extract<15:8>(v7491)
  t680 = extract<63:56>(v7504)
  t681 = extract<55:48>(v7504)
  t682 = extract<47:40>(v7504)
  t683 = extract<39:32>(v7504)
  t684 = extract<31:24>(v7504)
  t685 = extract<23:16>(v7504)
  t686 = extract<15:8>(v7504)
  t687 = extract<63:56>(v7517)
  t688 = extract<55:48>(v7517)
  t689 = extract<47:40>(v7517)
  t690 = extract<39:32>(v7517)
  t691 = extract<31:24>(v7517)
  t692 = extract<23:16>(v7517)
  t693 = extract<15:8>(v7517)
  t694 = extract<63:56>(v7530)
  t695 = extract<55:48>(v7530)
  t696 = extract<47:40>(v7530)
  t697 = extract<39:32>(v7530)
  t698 = extract<31:24>(v7530)
  t699 = extract<23:16>(v7530)
  t700 = extract<15:8>(v7530)
  t701 = extract<63:56>(v7543)
  t702 = extract<55:48>(v7543)
  t703 = extract<47:40>(v7543)
  t704 = extract<39:32>(v7543)
  t705 = extract<31:24>(v7543)
  t706 = extract<23:16>(v7543)
  t707 = extract<15:8>(v7543)
  t708 = extract<63:56>(v7569)
  t709 = extract<55:48>(v7569)
  t710 = extract<47:40>(v7569)
  t711 = extract<39:32>(v7569)
  t712 = extract<31:24>(v7569)
  t713 = extract<23:16>(v7569)
  t714 = extract<15:8>(v7569)
  t715 = extract<63:56>(v7595)
  t716 = extract<55:48>(v7595)
  t717 = extract<47:40>(v7595)
  t718 = extract<39:32>(v7595)
  t719 = extract<31:24>(v7595)
  t720 = extract<23:16>(v7595)
  t721 = extract<15:8>(v7595)
  t722 = extract<63:56>(v7799)
  t723 = extract<55:48>(v7799)
  t724 = extract<47:40>(v7799)
  t725 = extract<39:32>(v7799)
  t726 = extract<31:24>(v7799)
  t727 = extract<23:16>(v7799)
  t728 = extract<15:8>(v7799)
  t729 = extract<63:56>(v7842)
  t730 = extract<55:48>(v7842)
  t731 = extract<47:40>(v7842)
  t732 = extract<39:32>(v7842)
  t733 = extract<31:24>(v7842)
  t734 = extract<23:16>(v7842)
  t735 = extract<15:8>(v7842)
  t736 = extract<63:56>(v8101)
  t737 = extract<55:48>(v8101)
  t738 = extract<47:40>(v8101)
  t739 = extract<39:32>(v8101)
  t740 = extract<31:24>(v8101)
  t741 = extract<23:16>(v8101)
  t742 = extract<15:8>(v8101)
  t743 = extract<63:56>(v8131)
  t744 = extract<55:48>(v8131)
  t745 = extract<47:40>(v8131)
  t746 = extract<39:32>(v8131)
  t747 = extract<31:24>(v8131)
  t748 = extract<23:16>(v8131)
  t749 = extract<15:8>(v8131)
  t750 = extract<63:56>(v8117)
  t751 = extract<55:48>(v8117)
  t752 = extract<47:40>(v8117)
  t753 = extract<39:32>(v8117)
  t754 = extract<31:24>(v8117)
  t755 = extract<23:16>(v8117)
  t756 = extract<15:8>(v8117)
  t757 = extract<63:56>(v8093)
  t758 = extract<55:48>(v8093)
  t759 = extract<47:40>(v8093)
  t760 = extract<39:32>(v8093)
  t761 = extract<31:24>(v8093)
  t762 = extract<23:16>(v8093)
  t763 = extract<15:8>(v8093)
  t764 = extract<63:56>(v8115)
  t765 = extract<55:48>(v8115)
  t766 = extract<47:40>(v8115)
  t767 = extract<39:32>(v8115)
  t768 = extract<31:24>(v8115)
  t769 = extract<23:16>(v8115)
  t770 = extract<15:8>(v8115)
  t771 = extract<63:56>(v8133)
  t772 = extract<55:48>(v8133)
  t773 = extract<47:40>(v8133)
  t774 = extract<39:32>(v8133)
  t775 = extract<31:24>(v8133)
  t776 = extract<23:16>(v8133)
  t777 = extract<15:8>(v8133)
  t778 = extract<63:56>(v8123)
  t779 = extract<55:48>(v8123)
  t780 = extract<47:40>(v8123)
  t781 = extract<39:32>(v8123)
  t782 = extract<31:24>(v8123)
  t783 = extract<23:16>(v8123)
  t784 = extract<15:8>(v8123)
  t785 = (extract<31:0>(v8450) * 0xcdddc476)
  t786 = (v8473 ^ 0xffffffff)
  t787 = (v8480 - 0xe2eaae55)
  t788 = extract<63:56>(v8463)
  t789 = extract<55:48>(v8463)
  t790 = extract<47:40>(v8463)
  t791 = extract<39:32>(v8463)
  t792 = extract<31:24>(v8463)
  t793 = extract<23:16>(v8463)
  t794 = extract<15:8>(v8463)
  t795 = extract<63:56>(v8402)
  t796 = extract<55:48>(v8402)
  t797 = extract<47:40>(v8402)
  t798 = extract<39:32>(v8402)
  t799 = extract<31:24>(v8402)
  t800 = extract<23:16>(v8402)
  t801 = extract<15:8>(v8402)
  t802 = extract<63:56>(v8474)
  t803 = extract<55:48>(v8474)
  t804 = extract<47:40>(v8474)
  t805 = extract<39:32>(v8474)
  t806 = extract<31:24>(v8473)
  t807 = extract<23:16>(v8473)
  t808 = extract<15:8>(v8473)
  t809 = extract<63:56>(v8655)
  t810 = extract<55:48>(v8655)
  t811 = extract<47:40>(v8655)
  t812 = extract<39:32>(v8655)
  t813 = extract<31:24>(v8655)
  t814 = extract<23:16>(v8655)
  t815 = extract<15:8>(v8655)
  t816 = extract<63:56>(v8705)
  t817 = extract<55:48>(v8705)
  t818 = extract<47:40>(v8705)
  t819 = extract<39:32>(v8705)
  t820 = extract<31:24>(v8705)
  t821 = extract<23:16>(v8705)
  t822 = extract<15:8>(v8705)
  t823 = (v8910 & v8895)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425784cd: mov rax, qword ptr [r12]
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
    r8 = v3300;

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

    // 0x142c0485f: imul rsi, rcx
    rsi = v3636;

    // 0x142c04876: imul r9, r10
    r9 = t66;

    // 0x142c0487a: add rcx, r9
    rcx = t67;

    // 0x142c0488d: mov rbx, r15
    rbx = v3362;

    // 0x142c04896: mov r15, qword ptr [rbp - 0x18]
    r15 = v3319;

    // 0x142c0489a: imul rcx, r15
    rcx = v3713;

    // 0x142c0489e: add rbx, rcx
    rbx = t68;

    // 0x142c048a1: sub rax, rcx
    rax = t69;

    // 0x142c048ae: add r10, rax
    r10 = t70;

    // 0x142c048db: imul rdx, r15
    rdx = v3816;

    // 0x142c04916: imul rsi, r11
    rsi = v3866;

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

    // 0x142c04986: xor r11, rsi
    r11 = v3993;

    // 0x142c0499a: mov rsi, r12
    rsi = v3912;

    // 0x142c0499d: xor rsi, rdi
    rsi = v4048;

    // 0x142c049a4: mov r15, rsi
    r15 = v4059;

    // 0x142c049ab: mov rax, rsi
    rax = v4059;

    // 0x142c049c6: xor rax, rsi
    rax = v4059;

    // 0x142c049da: mov rsi, r12
    rsi = v3912;

    // 0x142c049e4: xor rsi, rdi
    rsi = v4120;

    // 0x142c049eb: mov r15, rsi
    r15 = v4142;

    // 0x142c049f2: mov r13, rsi
    r13 = v4142;

    // 0x142c04a0d: xor r13, rsi
    r13 = v4142;

    // 0x142c04a24: imul r10, qword ptr [rbp - 0x10]
    r10 = v3780;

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

    // 0x142c04b05: xor r15, r12
    r15 = v4406;

    // 0x142c04b27: mov r14, rax
    r14 = v4482;

    // 0x142c04b3b: mov r11, qword ptr [rbp - 0x88]
    r11 = v4283;

    // 0x142c04b42: mov r10, r11
    r10 = v4504;

    // 0x142c04b45: xor r10, rax
    r10 = t71;

    // 0x142c04b48: imul r10, rax
    r10 = t72;

    // 0x142c04b4c: mov rsi, r10
    rsi = v4515;

    // 0x142c04b4f: shr rsi, 0x3c
    rsi = t73;

    // 0x142c04b53: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x142c04b60: mov r9, r10
    r9 = v4515;

    // 0x142c04b65: shr r9, cl
    r9 = t74;

    // 0x142c04b68: mov ecx, esi
    rcx = t75;

    // 0x142c04b6a: shr r9, cl
    r9 = t76;

    // 0x142c04b6d: xor r9, r10
    r9 = t77;

    // 0x142c04b70: imul r9, rax
    r9 = t78;

    // 0x142c04b7e: mov r10, r11
    r10 = v4504;

    // 0x142c04b81: mov rbx, r11
    rbx = v4504;

    // 0x142c04b84: xor r10, rax
    r10 = t79;

    // 0x142c04b87: imul r10, rax
    r10 = t80;

    // 0x142c04b8b: mov rsi, r10
    rsi = v4592;

    // 0x142c04b8e: shr rsi, 0x3c
    rsi = t81;

    // 0x142c04b92: mov r11, r10
    r11 = v4592;

    // 0x142c04b97: shr r11, cl
    r11 = t82;

    // 0x142c04b9a: mov ecx, esi
    rcx = t83;

    // 0x142c04b9c: shr r11, cl
    r11 = t84;

    // 0x142c04b9f: xor r11, r10
    r11 = t85;

    // 0x142c04ba2: imul r11, rax
    r11 = t86;

    // 0x142c04ba6: xor r11, r9
    r11 = t87;

    // 0x142c04bb3: xor rax, r11
    rax = t88;

    // 0x142c04bc0: mov r11, rbx
    r11 = v4583;

    // 0x142c04bc3: mov r15, rbx
    r15 = v4583;

    // 0x142c04bc6: xor r11, r10
    r11 = t89;

    // 0x142c04bc9: imul r11, r10
    r11 = t90;

    // 0x142c04bcd: mov rsi, r11
    rsi = v4666;

    // 0x142c04bd0: shr rsi, 0x3c
    rsi = t91;

    // 0x142c04bd4: mov rbx, r11
    rbx = v4666;

    // 0x142c04bd9: shr rbx, cl
    rbx = t92;

    // 0x142c04bdc: mov ecx, esi
    rcx = t93;

    // 0x142c04bde: shr rbx, cl
    rbx = t94;

    // 0x142c04be1: xor rbx, r11
    rbx = t95;

    // 0x142c04be4: imul rbx, r10
    rbx = t96;

    // 0x142c04be8: xor rbx, r9
    rbx = t97;

    // 0x142c04bf5: xor rsi, rbx
    rsi = t98;

    // 0x142c04bff: mov r12, qword ptr [rbp - 0x38]
    r12 = v3577;

    // 0x142c04c17: sub r10, r8
    r10 = v4753;

    // 0x142c04c1a: imul r10, rcx
    r10 = v4755;

    // 0x142c04c1e: or rsi, rax
    rsi = t99;

    // 0x142c04c28: sete al
    rax = t100;

    // 0x142c04c35: mov rbx, r15
    rbx = v4657;

    // 0x142c04c38: xor rbx, r11
    rbx = t101;

    // 0x142c04c3b: imul rbx, r11
    rbx = t102;

    // 0x142c04c3f: mov rsi, rbx
    rsi = v4798;

    // 0x142c04c42: shr rsi, 0x3c
    rsi = t103;

    // 0x142c04c46: mov r14, rbx
    r14 = v4798;

    // 0x142c04c4b: shr r14, cl
    r14 = t104;

    // 0x142c04c4e: mov ecx, esi
    rcx = t105;

    // 0x142c04c50: shr r14, cl
    r14 = t106;

    // 0x142c04c53: xor r14, rbx
    r14 = t107;

    // 0x142c04c56: imul r14, r11
    r14 = t108;

    // 0x142c04c5a: mov rsi, r12
    rsi = v4733;

    // 0x142c04c5d: and sil, al
    rsi = t109;

    // 0x142c04c60: xor r14, r9
    r14 = t110;

    // 0x142c04c6f: xor rcx, r14
    rcx = t111;

    // 0x142c04c79: sete al
    rax = t112;

    // 0x142c04c7c: mov r14, rax
    r14 = v4886;

    // 0x142c04c7f: movzx eax, sil
    rax = t113;

    // 0x142c04c8d: mov rbx, r15
    rbx = v4657;

    // 0x142c04c90: xor rbx, r11
    rbx = t114;

    // 0x142c04c93: imul rbx, r11
    rbx = t115;

    // 0x142c04c97: mov rsi, rbx
    rsi = v4905;

    // 0x142c04c9a: shr rsi, 0x3c
    rsi = t116;

    // 0x142c04c9e: mov r15, rbx
    r15 = v4905;

    // 0x142c04ca3: shr r15, cl
    r15 = t117;

    // 0x142c04ca6: mov ecx, esi
    rcx = t118;

    // 0x142c04ca8: shr r15, cl
    r15 = t119;

    // 0x142c04cab: and r14d, eax
    r14 = t120;

    // 0x142c04cae: mov r12, r14
    r12 = v4940;

    // 0x142c04cb5: xor r15, rbx
    r15 = t121;

    // 0x142c04cb8: imul r15, r11
    r15 = t122;

    // 0x142c04cbc: xor r15, r9
    r15 = t123;

    // 0x142c04cbf: add r10, r8
    r10 = v4763;

    // 0x142c04cc2: sub r15, r10
    r15 = t124;

    // 0x142c04ccf: add r14, r15
    r14 = t125;

    // 0x142c04cdc: mov r8, rdi
    r8 = v4378;

    // 0x142c04cdf: xor r8, rax
    r8 = v5004;

    // 0x142c04ce6: mov rdx, r8
    rdx = v5015;

    // 0x142c04ced: mov rsi, r8
    rsi = v5015;

    // 0x142c04cf0: mov bl, byte ptr [rbp - 0x28]
    rbx = t126;

    // 0x142c04cf3: mov ecx, ebx
    rcx = t127;

    // 0x142c04cfd: xor rsi, r8
    rsi = v5015;

    // 0x142c04d0e: mov r8, rdi
    r8 = v4378;

    // 0x142c04d11: xor r8, rax
    r8 = v5062;

    // 0x142c04d18: mov rdx, r8
    rdx = v5073;

    // 0x142c04d1f: mov r9, r8
    r9 = v5073;

    // 0x142c04d22: mov ecx, ebx
    rcx = t128;

    // 0x142c04d43: mov r11, rax
    r11 = v5127;

    // 0x142c04d57: mov r8, rdi
    r8 = v4378;

    // 0x142c04d61: xor r8, rax
    r8 = v5147;

    // 0x142c04d68: mov rdx, r8
    rdx = v5169;

    // 0x142c04d6f: mov r9, r8
    r9 = v5169;

    // 0x142c04d72: mov ecx, ebx
    rcx = t129;

    // 0x142c04d83: imul r14, r12
    r14 = t130;

    // 0x142c04dad: mov r9, rdi
    r9 = v4378;

    // 0x142c04db0: xor r9, rax
    r9 = v5254;

    // 0x142c04db7: mov rdx, r9
    rdx = v5265;

    // 0x142c04dbe: mov r15, r9
    r15 = v5265;

    // 0x142c04dc1: mov ecx, ebx
    rcx = t131;

    // 0x142c04df7: add r14, r10
    r14 = t132;

    // 0x142c04dfa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3319;

    // 0x142c04e0e: sub r15, r14
    r15 = t133;

    // 0x142c04e11: imul r15, rax
    r15 = v5385;

    // 0x142c04e15: and cl, byte ptr [rbp - 0x40]
    rcx = t134;

    // 0x142c04e18: movzx ecx, cl
    rcx = t135;

    // 0x142c04e1f: lea rax, [r14 + r15]
    rax = t136;

    // 0x142c04e23: neg rax
    rax = t137;

    // 0x142c04e26: mov rbx, rax
    rbx = v5421;

    // 0x142c04e29: imul rbx, rcx
    rbx = t138;

    // 0x142c04e2d: sub rax, rbx
    rax = t139;

    // 0x142c04e3a: add rdi, rax
    rdi = t140;

    // 0x142c04e47: mov r11, qword ptr [rbp - 0x48]
    r11 = v4270;

    // 0x142c04e4b: mov r13, r11
    r13 = v5455;

    // 0x142c04e4e: xor r13, r10
    r13 = t141;

    // 0x142c04e51: imul r13, r10
    r13 = t142;

    // 0x142c04e55: mov rdx, r13
    rdx = v5466;

    // 0x142c04e58: shr rdx, 0x3c
    rdx = t143;

    // 0x142c04e5c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x142c04e66: mov r8, r13
    r8 = v5466;

    // 0x142c04e6b: shr r8, cl
    r8 = t144;

    // 0x142c04e6e: mov ecx, edx
    rcx = t145;

    // 0x142c04e70: shr r8, cl
    r8 = t146;

    // 0x142c04e73: xor r8, r13
    r8 = t147;

    // 0x142c04e80: mov rdx, r11
    rdx = v5455;

    // 0x142c04e83: mov r12, r11
    r12 = v5455;

    // 0x142c04e86: xor rdx, r9
    rdx = t148;

    // 0x142c04e89: imul rdx, r9
    rdx = t149;

    // 0x142c04e8d: mov r11, rdx
    r11 = v5539;

    // 0x142c04e90: shr r11, 0x3c
    r11 = t150;

    // 0x142c04e94: mov r13, rdx
    r13 = v5539;

    // 0x142c04e99: shr r13, cl
    r13 = t151;

    // 0x142c04e9c: mov ecx, r11d
    rcx = t152;

    // 0x142c04e9f: shr r13, cl
    r13 = t153;

    // 0x142c04ea2: imul r8, r10
    r8 = t154;

    // 0x142c04ea6: xor r13, rdx
    r13 = t155;

    // 0x142c04ea9: imul r13, r9
    r13 = t156;

    // 0x142c04ead: xor r13, r8
    r13 = t157;

    // 0x142c04eba: mov r10, r12
    r10 = v5530;

    // 0x142c04ebd: xor r10, r9
    r10 = t158;

    // 0x142c04ec0: imul r10, r9
    r10 = t159;

    // 0x142c04ec4: mov rdx, r10
    rdx = v5606;

    // 0x142c04ec7: shr rdx, 0x3c
    rdx = t160;

    // 0x142c04ecb: mov r11, r10
    r11 = v5606;

    // 0x142c04ed0: shr r11, cl
    r11 = t161;

    // 0x142c04ed3: mov ecx, edx
    rcx = t162;

    // 0x142c04ed5: shr r11, cl
    r11 = t163;

    // 0x142c04ee2: xor rcx, r13
    rcx = t164;

    // 0x142c04ee5: xor r11, r10
    r11 = t165;

    // 0x142c04ee8: imul r11, r9
    r11 = t166;

    // 0x142c04eec: xor r11, r8
    r11 = t167;

    // 0x142c04ef9: xor rdx, r11
    rdx = t168;

    // 0x142c04eff: mov r10, qword ptr [rbp - 0x10]
    r10 = v3300;

    // 0x142c04f0e: imul rdi, r9
    rdi = v5445;

    // 0x142c04f12: or rdx, rcx
    rdx = t169;

    // 0x142c04f15: sete r9b
    r9 = t170;

    // 0x142c04f19: and r9b, r10b
    r9 = t171;

    // 0x142c04f26: mov r11, r12
    r11 = v5530;

    // 0x142c04f29: xor r11, r10
    r11 = t172;

    // 0x142c04f2c: imul r11, r10
    r11 = t173;

    // 0x142c04f30: mov rdx, r11
    rdx = v5731;

    // 0x142c04f33: shr rdx, 0x3c
    rdx = t174;

    // 0x142c04f37: mov r13, r11
    r13 = v5731;

    // 0x142c04f3c: shr r13, cl
    r13 = t175;

    // 0x142c04f3f: mov ecx, edx
    rcx = t176;

    // 0x142c04f41: shr r13, cl
    r13 = t177;

    // 0x142c04f44: xor r13, r11
    r13 = t178;

    // 0x142c04f47: imul r13, r10
    r13 = t179;

    // 0x142c04f4b: xor r13, r8
    r13 = t180;

    // 0x142c04f60: sete dl
    rdx = t181;

    // 0x142c04f63: movzx ecx, r9b
    rcx = t182;

    // 0x142c04f67: and edx, ecx
    rdx = t183;

    // 0x142c04f69: mov rsi, rdx
    rsi = v5802;

    // 0x142c04f76: mov r10, r12
    r10 = v5530;

    // 0x142c04f79: xor r10, r9
    r10 = t184;

    // 0x142c04f7c: imul r10, r9
    r10 = t185;

    // 0x142c04f80: mov rdx, r10
    rdx = v5822;

    // 0x142c04f83: shr rdx, 0x3c
    rdx = t186;

    // 0x142c04f87: mov r11, r10
    r11 = v5822;

    // 0x142c04f8c: shr r11, cl
    r11 = t187;

    // 0x142c04f8f: mov ecx, edx
    rcx = t188;

    // 0x142c04f91: shr r11, cl
    r11 = t189;

    // 0x142c04f94: xor r11, r10
    r11 = t190;

    // 0x142c04f97: imul r11, r9
    r11 = t191;

    // 0x142c04f9b: xor r11, r8
    r11 = t192;

    // 0x142c04fa5: mov rax, r11
    rax = v5867;

    // 0x142c04fa8: sub rax, r14
    rax = t193;

    // 0x142c04fab: sub rax, r15
    rax = t194;

    // 0x142c04fae: sub rax, rbx
    rax = t195;

    // 0x142c04fb1: sub rax, rdi
    rax = t196;

    // 0x142c04fbe: add rcx, rax
    rcx = t197;

    // 0x142c04fc1: add r14, qword ptr [rbp - 0xa8]
    r14 = t198;

    // 0x142c04fc8: add r14, r15
    r14 = t199;

    // 0x142c04fcb: add r14, rbx
    r14 = t200;

    // 0x142c04fce: add r14, rdi
    r14 = t201;

    // 0x142c04fdb: add rax, r14
    rax = t202;

    // 0x142c04fde: mov rdi, rsi
    rdi = v5809;

    // 0x142c04fe8: imul rcx, rsi
    rcx = t203;

    // 0x142c04fec: add rax, rcx
    rax = t204;

    // 0x142c05000: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x142c05018: mov rsi, r12
    rsi = v6028;

    // 0x142c0501b: mov r8, qword ptr [rbp - 0x50]
    r8 = v4244;

    // 0x142c0501f: sub rsi, r8
    rsi = t205;

    // 0x142c05022: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4940;

    // 0x142c05026: or rcx, qword ptr [rbp - 0xa0]
    rcx = t206;

    // 0x142c0502d: imul rsi, rcx
    rsi = t207;

    // 0x142c05031: mov rbx, rcx
    rbx = v6050;

    // 0x142c05041: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4378;

    // 0x142c05048: mov r10, rdx
    r10 = v6091;

    // 0x142c0504e: mov rcx, r8
    rcx = v6038;

    // 0x142c05051: add rcx, rsi
    rcx = t208;

    // 0x142c05054: sub r10, rcx
    r10 = t209;

    // 0x142c05057: mov r11, rcx
    r11 = v6104;

    // 0x142c0505a: mov rax, qword ptr [rbp - 8]
    rax = v5365;

    // 0x142c0505e: imul r10, rax
    r10 = v6112;

    // 0x142c05062: add rsi, r10
    rsi = t210;

    // 0x142c05065: mov r15, r10
    r15 = v6124;

    // 0x142c05068: neg rsi
    rsi = t211;

    // 0x142c0506b: mov r10, qword ptr [rbp - 0x28]
    r10 = v5406;

    // 0x142c0506f: imul rsi, r10
    rsi = t212;

    // 0x142c05080: sub rcx, r11
    rcx = t213;

    // 0x142c05083: sub rcx, r15
    rcx = t214;

    // 0x142c05086: sub rcx, rsi
    rcx = t215;

    // 0x142c05093: add r8, rcx
    r8 = t216;

    // 0x142c05096: mov rcx, r15
    rcx = v6136;

    // 0x142c05099: add rcx, r11
    rcx = t217;

    // 0x142c0509c: add rcx, rsi
    rcx = t218;

    // 0x142c0509f: mov r15, rdi
    r15 = v5971;

    // 0x142c050a2: or r15, qword ptr [rbp - 0x18]
    r15 = t219;

    // 0x142c050a6: imul r8, r15
    r8 = t220;

    // 0x142c050aa: add rcx, r8
    rcx = t221;

    // 0x142c050be: mov r11, qword ptr [rbp - 0x58]
    r11 = v4257;

    // 0x142c050c2: sub rcx, r11
    rcx = t222;

    // 0x142c050cf: add rsi, rcx
    rsi = t223;

    // 0x142c050d2: imul rsi, rbx
    rsi = t224;

    // 0x142c050e3: sub rcx, r11
    rcx = t225;

    // 0x142c050e6: sub rcx, rsi
    rcx = t226;

    // 0x142c050f3: add rdi, rcx
    rdi = t227;

    // 0x142c050f6: imul rdi, rax
    rdi = v6305;

    // 0x142c050fa: add rdi, rsi
    rdi = t228;

    // 0x142c050fd: add r11, rdi
    r11 = t229;

    // 0x142c05100: mov r8, r10
    r8 = v6146;

    // 0x142c05103: or r8, r15
    r8 = t230;

    // 0x142c05106: neg rdi
    rdi = t231;

    // 0x142c05109: imul rdi, r8
    rdi = t232;

    // 0x142c0510d: add rdi, r11
    rdi = t233;

    // 0x142c05114: mov rcx, rdx
    rcx = v6091;

    // 0x142c05117: mov rax, qword ptr [rbp - 0x48]
    rax = v4270;

    // 0x142c0511b: or rcx, rax
    rcx = v6375;

    // 0x142c0511e: lea rsi, [rdx + rax]
    rsi = v6375;

    // 0x142c05122: mov r9, rsi
    r9 = v6384;

    // 0x142c05132: mov r10, rdx
    r10 = v6091;

    // 0x142c05138: and r9, rcx
    r9 = t234;

    // 0x142c0513b: mov r11, rax
    r11 = v6375;

    // 0x142c0513e: shr r11, 0x23
    r11 = t235;

    // 0x142c05148: or ebx, r11d
    rbx = t236;

    // 0x142c0514e: adc edx, r11d
    rdx = t237;

    // 0x142c05157: sbb edx, ebx
    rdx = t238;

    // 0x142c05159: shl rdx, 0x23
    rdx = t239;

    // 0x142c0515d: or rdx, rsi
    rdx = v6481;

    // 0x142c05160: sub rax, rdx
    rax = t240;

    // 0x142c05163: mov rdi, rdx
    rdi = v6488;

    // 0x142c05168: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5319;

    // 0x142c05179: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5241;

    // 0x142c05183: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4283;

    // 0x142c0518a: sub rcx, qword ptr [rbp - 0x30]
    rcx = t241;

    // 0x142c0518e: sub rcx, r13
    rcx = t242;

    // 0x142c0519b: add rdx, rcx
    rdx = t243;

    // 0x142c051a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v3349;

    // 0x142c051a7: or r10, r9
    r10 = v6564;

    // 0x142c051aa: mov rsi, r10
    rsi = v6566;

    // 0x142c051ad: mov r13, r10
    r13 = v6566;

    // 0x142c051b0: or rsi, r8
    rsi = v6335;

    // 0x142c051b3: imul rax, rsi
    rax = t244;

    // 0x142c051b7: add rax, rdi
    rax = t245;

    // 0x142c051c5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4868;

    // 0x142c051cc: or r11, qword ptr [rbp - 0xe8]
    r11 = t246;

    // 0x142c051d3: setne bl
    rbx = t247;

    // 0x142c051d6: or bl, r10b
    rbx = t247;

    // 0x142c051d9: and bl, cl
    rbx = t248;

    // 0x142c051db: movzx eax, bl
    rax = t249;

    // 0x142c051de: or rax, r8
    rax = t250;

    // 0x142c051e1: mov r8, qword ptr [rbp - 8]
    r8 = v5365;

    // 0x142c051e5: or rax, r8
    rax = t251;

    // 0x142c051e8: imul rax, rdx
    rax = t252;

    // 0x142c051ec: add rax, r12
    rax = t253;

    // 0x142c051f3: mov rax, qword ptr [rbp - 0x80]
    rax = v4296;

    // 0x142c051f7: sub rax, rdi
    rax = t254;

    // 0x142c051fa: imul rax, rsi
    rax = t255;

    // 0x142c051fe: add rax, rdi
    rax = t256;

    // 0x142c0520f: mov rax, qword ptr [rbp - 0xf0]
    rax = v4309;

    // 0x142c0521a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5809;

    // 0x142c05225: add rcx, rax
    rcx = v6719;

    // 0x142c05239: mov rax, qword ptr [rbp - 0xf8]
    rax = v4322;

    // 0x142c05240: sub rax, rcx
    rax = t257;

    // 0x142c0524d: add rdx, rax
    rdx = t258;

    // 0x142c05250: mov rax, qword ptr [rbp - 0x40]
    rax = v3279;

    // 0x142c05254: not al
    rax = t259;

    // 0x142c05256: mov rsi, r9
    rsi = v6564;

    // 0x142c05259: or sil, al
    rsi = t260;

    // 0x142c0525c: movzx eax, sil
    rax = t261;

    // 0x142c05260: and eax, 1
    rax = t262;

    // 0x142c05263: mov rsi, r13
    rsi = v6575;

    // 0x142c05268: or rsi, r15
    rsi = v6215;

    // 0x142c0526b: imul rsi, rdx
    rsi = t263;

    // 0x142c0527c: add rdx, rsi
    rdx = t264;

    // 0x142c0528d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4335;

    // 0x142c0529c: add rdx, rcx
    rdx = v6855;

    // 0x142c052a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4482;

    // 0x142c052aa: or ecx, dword ptr [rbp - 0x10]
    rcx = t265;

    // 0x142c052ad: or ecx, r8d
    rcx = t266;

    // 0x142c052b0: and ecx, eax
    rcx = t267;

    // 0x142c052b2: or rcx, r15
    rcx = t268;

    // 0x142c052bf: imul rax, rcx
    rax = t269;

    // 0x142c052cd: add rcx, rax
    rcx = t270;

    // 0x142c052d0: imul rcx, qword ptr [rbp - 0x60]
    rcx = t271;

    // 0x142c052de: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3912;

    // 0x142c052e5: mov r10, rdx
    r10 = v6950;

    // 0x142c052eb: mov rsi, rdx
    rsi = v6950;

    // 0x142c052fc: mov r8, rdi
    r8 = v6977;

    // 0x142c0530e: add r8, rax
    r8 = v6990;

    // 0x142c05318: mov rax, rcx
    rax = v7013;

    // 0x142c0531f: add rax, r8
    rax = v7005;

    // 0x142c0536d: mov r15, r11
    r15 = v7043;

    // 0x142c0537c: mov rax, rdx
    rax = v6950;

    // 0x142c05438: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142c0543c: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5988;

    // 0x142c05447: mov rax, qword ptr [rbp - 0x50]
    rax = v6226;

    // 0x142c05450: mov rax, qword ptr [rbp - 0x58]
    rax = v6354;

    // 0x142c05459: mov rax, qword ptr [rbp - 0x48]
    rax = v6588;

    // 0x142c05462: mov rax, qword ptr [rbp - 0x30]
    rax = v6665;

    // 0x142c0546e: mov rax, qword ptr [rbp - 0x80]
    rax = v6698;

    // 0x142c0547a: mov rax, qword ptr [rbp - 0x68]
    rax = v6731;

    // 0x142c05486: mov rax, qword ptr [rbp - 0x20]
    rax = v6834;

    // 0x142c05492: mov rax, qword ptr [rbp - 0x40]
    rax = v6865;

    // 0x142c0549e: mov rax, qword ptr [rbp - 0x70]
    rax = v6933;

    // 0x142c054c5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4361;

    // 0x142c054cc: sub rax, rdx
    rax = t272;

    // 0x142c054cf: add rax, rcx
    rax = t273;

    // 0x142c054d2: imul rax, qword ptr [rbp - 0x10]
    rax = t274;

    // 0x142c054d7: add rdx, rax
    rdx = t275;

    // 0x142c054da: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4382;

    // 0x142c054e1: sub rsi, rdx
    rsi = t276;

    // 0x142c054e4: mov rcx, rdx
    rcx = v7671;

    // 0x142c054e7: mov r9, qword ptr [rbp - 8]
    r9 = v5365;

    // 0x142c054eb: imul rsi, r9
    rsi = v7681;

    // 0x142c054ef: add rax, rsi
    rax = t277;

    // 0x142c054f2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4283;

    // 0x142c054f9: sub rdx, rcx
    rdx = t278;

    // 0x142c054fc: sub rdx, rsi
    rdx = t279;

    // 0x142c054ff: add rsi, rcx
    rsi = t280;

    // 0x142c05502: neg rax
    rax = t281;

    // 0x142c05505: mov rcx, rax
    rcx = v7731;

    // 0x142c05508: mov r8, qword ptr [rbp - 0x28]
    r8 = v5406;

    // 0x142c0550c: imul rcx, r8
    rcx = t282;

    // 0x142c05510: sub rdx, rcx
    rdx = t283;

    // 0x142c05513: sub rax, rcx
    rax = t284;

    // 0x142c05516: add rsi, rcx
    rsi = t285;

    // 0x142c05519: mov r10, qword ptr [rbp - 0x18]
    r10 = v5687;

    // 0x142c0551d: imul rdx, r10
    rdx = v7747;

    // 0x142c05521: sub rax, rdx
    rax = t286;

    // 0x142c05524: add rsi, rdx
    rsi = t287;

    // 0x142c05527: mov r11, qword ptr [rbp - 0x90]
    r11 = v5809;

    // 0x142c0552e: imul rax, r11
    rax = t288;

    // 0x142c05532: add rsi, rax
    rsi = t289;

    // 0x142c05547: add rax, qword ptr [rbp - 0xe0]
    rax = t290;

    // 0x142c0555f: imul rax, r11
    rax = t291;

    // 0x142c05563: add rcx, rax
    rcx = t292;

    // 0x142c05578: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4482;

    // 0x142c0559b: add rdx, rcx
    rdx = v7875;

    // 0x142c0559e: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7877;

    // 0x142c055b6: imul rsi, qword ptr [rbp - 0x38]
    rsi = t293;

    // 0x142c055bb: sub rcx, rsi
    rcx = t294;

    // 0x142c055c8: add rdi, rcx
    rdi = t295;

    // 0x142c055cb: imul rdi, r9
    rdi = v7921;

    // 0x142c055cf: sub rcx, rdi
    rcx = t296;

    // 0x142c055d2: imul r8, rcx
    r8 = t297;

    // 0x142c055d6: sub rcx, r8
    rcx = t298;

    // 0x142c055d9: mov r9, r8
    r9 = v7941;

    // 0x142c055e6: add r8, rcx
    r8 = t299;

    // 0x142c055e9: imul r8, r10
    r8 = v7957;

    // 0x142c055ed: sub rcx, r8
    rcx = t300;

    // 0x142c055f0: imul rcx, r11
    rcx = t301;

    // 0x142c055f4: add rax, qword ptr [rbp - 0x120]
    rax = v3160;

    // 0x142c055fe: add rax, rsi
    rax = t302;

    // 0x142c05601: add rax, rdi
    rax = t303;

    // 0x142c05604: add rax, r9
    rax = t304;

    // 0x142c05607: add rax, r8
    rax = t305;

    // 0x142c0560a: add rax, rcx
    rax = t306;

    // 0x142c05617: add rcx, rax
    rcx = t307;

    // 0x142c0561a: add rcx, r14
    rcx = t308;

    // 0x142c05624: pop rbp
    rbp = v2057;

    // 0x1404713ff: mov rsp, r12
    rsp = v7476;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7491;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7504;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7517;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7530;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7543;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7556;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7569;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7582;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7595;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7799;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8081;

    // 0x14001610f: mov r9, rcx
    r9 = v8081;

    // 0x140016112: imul r9, r8
    r9 = t309;

    // 0x140016116: mov r10, r9
    r10 = v8197;

    // 0x140016119: shr r10, 0x20
    r10 = t310;

    // 0x14001611d: mov rcx, r9
    rcx = v8197;

    // 0x140016120: shr rcx, 0x3c
    rcx = t311;

    // 0x140016124: shr r10, cl
    r10 = t312;

    // 0x140016127: xor r10, r9
    r10 = t313;

    // 0x14001612a: imul r10, r8
    r10 = t314;

    // 0x14001612e: xor r10, rax
    r10 = t315;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t316;

    // 0x140016147: imul rdx, r10
    rdx = t317;

    // 0x140016155: xor rcx, rax
    rcx = t318;

    // 0x140016158: xor rcx, rdx
    rcx = t319;

    // 0x140016165: imul rax, r10
    rax = t320;

    // 0x140016170: sub rdx, rax
    rdx = t321;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8263;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8263;

    // 0x1400bd978: imul rdx, rax
    rdx = t322;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8408;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t323;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8408;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t324;

    // 0x1400bd98a: shr r15, cl
    r15 = t325;

    // 0x1400bd997: xor r15, rdx
    r15 = t326;

    // 0x1400bd99a: imul r15, rax
    r15 = t327;

    // 0x1400bd99e: xor r15, rsi
    r15 = t328;

    // 0x1400bd9a1: imul r14, r15
    r14 = t329;

    // 0x1400bd9ac: neg r14
    r14 = t330;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t331;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t331;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t332;

    // 0x1400bd9d4: imul rax, r15
    rax = t333;

    // 0x1400bd9df: neg rax
    rax = t334;

    // 0x1400bd9f0: imul rax, r15
    rax = t335;

    // 0x1400bd9fb: neg rax
    rax = t336;

    // 0x1400bda0c: imul rax, r15
    rax = t337;

    // 0x1400bda1a: xor r8, rsi
    r8 = t338;

    // 0x1400bda1d: xor r8, rax
    r8 = t339;

    // 0x1400bda3b: imul rax, r15
    rax = t340;

    // 0x1400bda46: sub r10, rax
    r10 = t341;

    // 0x14014ff78: mov rsi, r8
    rsi = v8548;

    // 0x14014ff7b: mov rax, rcx
    rax = v8564;

    // 0x14014ff88: mov r10, rsi
    r10 = v8655;

    // 0x14014ff8b: imul r10, r8
    r10 = t342;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8663;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t343;

    // 0x14014ff96: mov rcx, r10
    rcx = v8663;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t344;

    // 0x14014ff9d: shr rbx, cl
    rbx = t345;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8531;

    // 0x14014ffa3: xor rbx, r10
    rbx = t346;

    // 0x14014ffa6: imul rbx, r8
    rbx = t347;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t348;

    // 0x14014ffb1: or rax, r9
    rax = v8557;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t349;

    // 0x14014ffc9: neg rcx
    rcx = t350;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t351;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t352;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t353;

    // 0x14014fff8: imul rdx, rbx
    rdx = t354;

    // 0x140150003: sub r9, rdx
    r9 = t355;

    // 0x140150006: mov rdx, rax
    rdx = v8719;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8782;

    // 0x140097d94: mov rax, rcx
    rax = v8759;

    // 0x140097da1: mov r10, rcx
    r10 = v8759;

    // 0x140097da4: imul r10, rdx
    r10 = t356;

    // 0x140097da8: mov rsi, r10
    rsi = v8840;

    // 0x140097dab: shr rsi, 0x20
    rsi = t357;

    // 0x140097daf: mov rcx, r10
    rcx = v8840;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t358;

    // 0x140097db6: shr rsi, cl
    rsi = t359;

    // 0x140097db9: xor rsi, r10
    rsi = t360;

    // 0x140097dbc: imul rsi, rdx
    rsi = t361;

    // 0x140097dc0: xor rsi, rax
    rsi = t362;

    // 0x140097dcd: imul rax, rsi
    rax = t363;

    // 0x140097ddb: xor rcx, rax
    rcx = t364;

    // 0x140097de8: imul rax, rsi
    rax = t365;

    // 0x140097df6: xor r11, rax
    r11 = t366;

    // 0x140097e03: imul rax, rsi
    rax = t367;

    // 0x140097e11: xor rsi, rax
    rsi = t368;

    // 0x140097e14: mov r10, rcx
    r10 = v8895;

    // 0x140097e1c: mov rax, r10
    rax = v8932;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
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
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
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
    *(uint8_t*)0x7fff001fee97 = t383;
    *(uint8_t*)0x7fff001fee96 = t384;
    *(uint8_t*)0x7fff001fee95 = t385;
    *(uint8_t*)0x7fff001fee94 = t386;
    *(uint8_t*)0x7fff001fee93 = t387;
    *(uint8_t*)0x7fff001fee92 = t388;
    *(uint8_t*)0x7fff001fee91 = t389;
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
    *(uint8_t*)0x7fff001feecf = t390;
    *(uint8_t*)0x7fff001feece = t391;
    *(uint8_t*)0x7fff001feecd = t392;
    *(uint8_t*)0x7fff001feecc = t393;
    *(uint8_t*)0x7fff001feecb = t394;
    *(uint8_t*)0x7fff001feeca = t395;
    *(uint8_t*)0x7fff001feec9 = t396;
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
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t411;
    *(uint8_t*)0x7fff001fef3e = t412;
    *(uint8_t*)0x7fff001fef3d = t413;
    *(uint8_t*)0x7fff001fef3c = t414;
    *(uint8_t*)0x7fff001fef3b = t415;
    *(uint8_t*)0x7fff001fef3a = t416;
    *(uint8_t*)0x7fff001fef39 = t417;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t439;
    *(uint8_t*)0x7fff001fef9e = t440;
    *(uint8_t*)0x7fff001fef9d = t441;
    *(uint8_t*)0x7fff001fef9c = t442;
    *(uint8_t*)0x7fff001fef9b = t443;
    *(uint8_t*)0x7fff001fef9a = t444;
    *(uint8_t*)0x7fff001fef99 = t445;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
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

    // 0x14047ff1c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425784de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425784ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c0457d: push rbp
    *(uint8_t*)0x7fff001fee37 = t425;
    *(uint8_t*)0x7fff001fee36 = t426;
    *(uint8_t*)0x7fff001fee35 = t427;
    *(uint8_t*)0x7fff001fee34 = t428;
    *(uint8_t*)0x7fff001fee33 = t429;
    *(uint8_t*)0x7fff001fee32 = t430;
    *(uint8_t*)0x7fff001fee31 = t431;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c0459b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x142c045ac: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2811;

    // 0x142c045d8: mov r12d, r8d
    *(bytes<0>*)<sym> = t453;

    // 0x142c045de: mov r9d, r8d
    *(bytes<0>*)<sym> = t453;

    // 0x142c04618: mov ecx, edx
    *(bytes<0>*)<sym> = t454;

    // 0x142c04647: mov ecx, edx
    *(bytes<0>*)<sym> = t455;

    // 0x142c0468a: mov ecx, edx
    *(bytes<0>*)<sym> = t456;

    // 0x142c046cd: mov ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x142c04723: movzx eax, r8b
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x142c0473b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1aef57d1ba6f2b82;

    // 0x142c04752: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2dea00555d6ba160;

    // 0x142c04759: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3319;

    // 0x142c0476a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2dea00555d6ba15f;

    // 0x142c04771: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3349;

    // 0x142c04791: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3300;

    // 0x142c0479c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t460;
    *(uint8_t*)0x7fff001fee2e = t461;
    *(uint8_t*)0x7fff001fee2d = t462;
    *(uint8_t*)0x7fff001fee2c = t463;
    *(uint8_t*)0x7fff001fee2b = t464;
    *(uint8_t*)0x7fff001fee2a = t465;
    *(uint8_t*)0x7fff001fee29 = t466;
    *(uint64_t*)0x7fff001fee28 = v3428;

    // 0x142c047c3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v3279;

    // 0x142c047d5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3160;

    // 0x142c047ec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55947cf19c4292ab;

    // 0x142c047ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55947cf19c4292ac;

    // 0x142c04805: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3577;

    // 0x142c0481b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3592;

    // 0x142c048ec: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x142c049dd: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3912;

    // 0x142c04a36: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xc0;
    *(uint8_t*)0x7fff001fed8e = 0x73;
    *(uint8_t*)0x7fff001fed8d = 0x9f;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0xd9;
    *(uint8_t*)0x7fff001fed8a = 0x82;
    *(uint8_t*)0x7fff001fed89 = 0x96;
    *(uint64_t*)0x7fff001fed88 = v4231;

    // 0x142c04a41: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t474;
    *(uint8_t*)0x7fff001fede6 = t475;
    *(uint8_t*)0x7fff001fede5 = t476;
    *(uint8_t*)0x7fff001fede4 = t477;
    *(uint8_t*)0x7fff001fede3 = t478;
    *(uint8_t*)0x7fff001fede2 = t479;
    *(uint8_t*)0x7fff001fede1 = t480;
    *(uint64_t*)0x7fff001fede0 = v4244;

    // 0x142c04a49: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t481;
    *(uint8_t*)0x7fff001fedde = t482;
    *(uint8_t*)0x7fff001feddd = t483;
    *(uint8_t*)0x7fff001feddc = t484;
    *(uint8_t*)0x7fff001feddb = t485;
    *(uint8_t*)0x7fff001fedda = t486;
    *(uint8_t*)0x7fff001fedd9 = t487;
    *(uint64_t*)0x7fff001fedd8 = v4257;

    // 0x142c04a51: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t488;
    *(uint8_t*)0x7fff001fedee = t489;
    *(uint8_t*)0x7fff001feded = t490;
    *(uint8_t*)0x7fff001fedec = t491;
    *(uint8_t*)0x7fff001fedeb = t492;
    *(uint8_t*)0x7fff001fedea = t493;
    *(uint8_t*)0x7fff001fede9 = t494;
    *(uint64_t*)0x7fff001fede8 = v4270;

    // 0x142c04a5c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t495;
    *(uint8_t*)0x7fff001fedae = t496;
    *(uint8_t*)0x7fff001fedad = t497;
    *(uint8_t*)0x7fff001fedac = t498;
    *(uint8_t*)0x7fff001fedab = t499;
    *(uint8_t*)0x7fff001fedaa = t500;
    *(uint8_t*)0x7fff001feda9 = t501;
    *(uint64_t*)0x7fff001feda8 = v4283;

    // 0x142c04a6a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t502;
    *(uint8_t*)0x7fff001fedb6 = t503;
    *(uint8_t*)0x7fff001fedb5 = t504;
    *(uint8_t*)0x7fff001fedb4 = t505;
    *(uint8_t*)0x7fff001fedb3 = t506;
    *(uint8_t*)0x7fff001fedb2 = t507;
    *(uint8_t*)0x7fff001fedb1 = t508;
    *(uint64_t*)0x7fff001fedb0 = v4296;

    // 0x142c04a75: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4309;

    // 0x142c04a83: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t509;
    *(uint8_t*)0x7fff001fed3e = t510;
    *(uint8_t*)0x7fff001fed3d = t511;
    *(uint8_t*)0x7fff001fed3c = t512;
    *(uint8_t*)0x7fff001fed3b = t513;
    *(uint8_t*)0x7fff001fed3a = t514;
    *(uint8_t*)0x7fff001fed39 = t515;
    *(uint64_t*)0x7fff001fed38 = v4322;

    // 0x142c04a91: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4335;

    // 0x142c04a9f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t516;
    *(uint8_t*)0x7fff001fedd6 = t517;
    *(uint8_t*)0x7fff001fedd5 = t518;
    *(uint8_t*)0x7fff001fedd4 = t519;
    *(uint8_t*)0x7fff001fedd3 = t520;
    *(uint8_t*)0x7fff001fedd2 = t521;
    *(uint8_t*)0x7fff001fedd1 = t522;
    *(uint64_t*)0x7fff001fedd0 = v4348;

    // 0x142c04aaa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t523;
    *(uint8_t*)0x7fff001fed26 = t524;
    *(uint8_t*)0x7fff001fed25 = t525;
    *(uint8_t*)0x7fff001fed24 = t526;
    *(uint8_t*)0x7fff001fed23 = t527;
    *(uint8_t*)0x7fff001fed22 = t528;
    *(uint8_t*)0x7fff001fed21 = t529;
    *(uint64_t*)0x7fff001fed20 = v4361;

    // 0x142c04ad1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4382;

    // 0x142c04b01: mov qword ptr [r10 + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3904;

    // 0x142c04b19: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc3a335ff64067212;

    // 0x142c04b2a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4482;

    // 0x142c04b68: mov ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x142c04b9a: mov ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x142c04bdc: mov ecx, esi
    *(bytes<0>*)<sym> = t532;

    // 0x142c04c06: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4735;

    // 0x142c04c21: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t533;
    *(uint8_t*)0x7fff001fed4e = t534;
    *(uint8_t*)0x7fff001fed4d = t535;
    *(uint8_t*)0x7fff001fed4c = t536;
    *(uint8_t*)0x7fff001fed4b = t537;
    *(uint8_t*)0x7fff001fed4a = t538;
    *(uint8_t*)0x7fff001fed49 = t539;
    *(uint64_t*)0x7fff001fed48 = v4767;

    // 0x142c04c4e: mov ecx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x142c04c72: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t541;
    *(uint8_t*)0x7fff001fed5e = t542;
    *(uint8_t*)0x7fff001fed5d = t543;
    *(uint8_t*)0x7fff001fed5c = t544;
    *(uint8_t*)0x7fff001fed5b = t545;
    *(uint8_t*)0x7fff001fed5a = t546;
    *(uint8_t*)0x7fff001fed59 = t547;
    *(uint64_t*)0x7fff001fed58 = v4868;

    // 0x142c04c7f: movzx eax, sil
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x142c04ca6: mov ecx, esi
    *(bytes<0>*)<sym> = t550;

    // 0x142c04cab: and r14d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x142c04cb1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t552;
    *(uint8_t*)0x7fff001fedfe = t553;
    *(uint8_t*)0x7fff001fedfd = t554;
    *(uint8_t*)0x7fff001fedfc = t555;
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint64_t*)0x7fff001fedf8 = v4940;

    // 0x142c04cf3: mov ecx, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x142c04d22: mov ecx, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x142c04d46: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x38;
    *(uint8_t*)0x7fff001fed6e = 0xe5;
    *(uint8_t*)0x7fff001fed6d = 0x4e;
    *(uint8_t*)0x7fff001fed6c = 0x79;
    *(uint8_t*)0x7fff001fed6b = 0xd3;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xe7;
    *(uint64_t*)0x7fff001fed68 = v5127;

    // 0x142c04d5a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4378;

    // 0x142c04d72: mov ecx, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x142c04d9c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5241;

    // 0x142c04dc1: mov ecx, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x142c04de2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0x58;
    *(uint8_t*)0x7fff001fed75 = 0x4e;
    *(uint8_t*)0x7fff001fed74 = 0x99;
    *(uint8_t*)0x7fff001fed73 = 0xd5;
    *(uint8_t*)0x7fff001fed72 = 0xcc;
    *(uint8_t*)0x7fff001fed71 = 0xcc;
    *(uint64_t*)0x7fff001fed70 = v5319;

    // 0x142c04e00: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5365;

    // 0x142c04e18: movzx ecx, cl
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x142c04e1b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t562;
    *(uint8_t*)0x7fff001fee0e = t563;
    *(uint8_t*)0x7fff001fee0d = t564;
    *(uint8_t*)0x7fff001fee0c = t565;
    *(uint8_t*)0x7fff001fee0b = t566;
    *(uint8_t*)0x7fff001fee0a = t567;
    *(uint8_t*)0x7fff001fee09 = t568;
    *(uint64_t*)0x7fff001fee08 = v5406;

    // 0x142c04e6e: mov ecx, edx
    *(bytes<0>*)<sym> = t569;

    // 0x142c04e9c: mov ecx, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x142c04ed3: mov ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x142c04f0a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5687;

    // 0x142c04f3f: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x142c04f58: cmp r13, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x142c04f63: movzx ecx, r9b
    *(bytes<0>*)<sym> = t574;
    *(bytes<0>*)<sym> = t575;

    // 0x142c04f67: and edx, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x142c04f8f: mov ecx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x142c04f9e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t578;
    *(uint8_t*)0x7fff001fed56 = t579;
    *(uint8_t*)0x7fff001fed55 = t580;
    *(uint8_t*)0x7fff001fed54 = t581;
    *(uint8_t*)0x7fff001fed53 = t582;
    *(uint8_t*)0x7fff001fed52 = t583;
    *(uint8_t*)0x7fff001fed51 = t584;
    *(uint64_t*)0x7fff001fed50 = v5867;

    // 0x142c04fe1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t585;
    *(uint8_t*)0x7fff001feda6 = t586;
    *(uint8_t*)0x7fff001feda5 = t587;
    *(uint8_t*)0x7fff001feda4 = t588;
    *(uint8_t*)0x7fff001feda3 = t589;
    *(uint8_t*)0x7fff001feda2 = t590;
    *(uint8_t*)0x7fff001feda1 = t591;
    *(uint64_t*)0x7fff001feda0 = v5809;

    // 0x142c04fef: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t592;
    *(uint8_t*)0x7fff001fed66 = t593;
    *(uint8_t*)0x7fff001fed65 = t594;
    *(uint8_t*)0x7fff001fed64 = t595;
    *(uint8_t*)0x7fff001fed63 = t596;
    *(uint8_t*)0x7fff001fed62 = t597;
    *(uint8_t*)0x7fff001fed61 = t598;
    *(uint64_t*)0x7fff001fed60 = v5988;

    // 0x142c05034: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
    *(uint64_t*)0x7fff001fee20 = v6050;

    // 0x142c050ad: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t606;
    *(uint8_t*)0x7fff001fede6 = t607;
    *(uint8_t*)0x7fff001fede5 = t608;
    *(uint8_t*)0x7fff001fede4 = t609;
    *(uint8_t*)0x7fff001fede3 = t610;
    *(uint8_t*)0x7fff001fede2 = t611;
    *(uint8_t*)0x7fff001fede1 = t612;
    *(uint64_t*)0x7fff001fede0 = v6226;

    // 0x142c05110: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t613;
    *(uint8_t*)0x7fff001fedde = t614;
    *(uint8_t*)0x7fff001feddd = t615;
    *(uint8_t*)0x7fff001feddc = t616;
    *(uint8_t*)0x7fff001feddb = t617;
    *(uint8_t*)0x7fff001fedda = t618;
    *(uint8_t*)0x7fff001fedd9 = t619;
    *(uint64_t*)0x7fff001fedd8 = v6354;

    // 0x142c05148: or ebx, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x142c0514b: cmp r9, r10
    *(bytes<0>*)<sym> = v6407;

    // 0x142c0514e: adc edx, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x142c05154: cmp r9, rsi
    *(bytes<0>*)<sym> = v6407;

    // 0x142c05157: sbb edx, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x142c051ba: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t623;
    *(uint8_t*)0x7fff001fedee = t624;
    *(uint8_t*)0x7fff001feded = t625;
    *(uint8_t*)0x7fff001fedec = t626;
    *(uint8_t*)0x7fff001fedeb = t627;
    *(uint8_t*)0x7fff001fedea = t628;
    *(uint8_t*)0x7fff001fede9 = t629;
    *(uint64_t*)0x7fff001fede8 = v6588;

    // 0x142c051db: movzx eax, bl
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x142c051ef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t632;
    *(uint8_t*)0x7fff001fee06 = t633;
    *(uint8_t*)0x7fff001fee05 = t634;
    *(uint8_t*)0x7fff001fee04 = t635;
    *(uint8_t*)0x7fff001fee03 = t636;
    *(uint8_t*)0x7fff001fee02 = t637;
    *(uint8_t*)0x7fff001fee01 = t638;
    *(uint64_t*)0x7fff001fee00 = v6665;

    // 0x142c05201: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t639;
    *(uint8_t*)0x7fff001fedb6 = t640;
    *(uint8_t*)0x7fff001fedb5 = t641;
    *(uint8_t*)0x7fff001fedb4 = t642;
    *(uint8_t*)0x7fff001fedb3 = t643;
    *(uint8_t*)0x7fff001fedb2 = t644;
    *(uint8_t*)0x7fff001fedb1 = t645;
    *(uint64_t*)0x7fff001fedb0 = v6698;

    // 0x142c05228: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6731;

    // 0x142c0525c: movzx eax, sil
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x142c05260: and eax, 1
    *(bytes<0>*)<sym> = t648;

    // 0x142c0527f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t649;
    *(uint8_t*)0x7fff001fee16 = t650;
    *(uint8_t*)0x7fff001fee15 = t651;
    *(uint8_t*)0x7fff001fee14 = t652;
    *(uint8_t*)0x7fff001fee13 = t653;
    *(uint8_t*)0x7fff001fee12 = t654;
    *(uint8_t*)0x7fff001fee11 = t655;
    *(uint64_t*)0x7fff001fee10 = v6834;

    // 0x142c0529f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6865;

    // 0x142c052aa: or ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t656;

    // 0x142c052ad: or ecx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x142c052b0: and ecx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x142c052d5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t659;
    *(uint8_t*)0x7fff001fedc6 = t660;
    *(uint8_t*)0x7fff001fedc5 = t661;
    *(uint8_t*)0x7fff001fedc4 = t662;
    *(uint8_t*)0x7fff001fedc3 = t663;
    *(uint8_t*)0x7fff001fedc2 = t664;
    *(uint8_t*)0x7fff001fedc1 = t665;
    *(uint64_t*)0x7fff001fedc0 = v6933;

    // 0x142c0530a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6990;

    // 0x142c05366: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05397: cmp qword ptr [rbp - 0x60], r8
    *(bytes<0>*)<sym> = v6990;

    // 0x142c053bd: cmp r11, r8
    *(bytes<0>*)<sym> = v7043;

    // 0x142c053e7: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x73cb2758;

    // 0x142c0541d: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0542a: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05435: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x339f1502;

    // 0x142c05443: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v7478;

    // 0x142c0544b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t673;
    *(uint8_t*)0x7fff001fee4e = t674;
    *(uint8_t*)0x7fff001fee4d = t675;
    *(uint8_t*)0x7fff001fee4c = t676;
    *(uint8_t*)0x7fff001fee4b = t677;
    *(uint8_t*)0x7fff001fee4a = t678;
    *(uint8_t*)0x7fff001fee49 = t679;
    *(uint64_t*)0x7fff001fee48 = v7491;

    // 0x142c05454: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t680;
    *(uint8_t*)0x7fff001fee76 = t681;
    *(uint8_t*)0x7fff001fee75 = t682;
    *(uint8_t*)0x7fff001fee74 = t683;
    *(uint8_t*)0x7fff001fee73 = t684;
    *(uint8_t*)0x7fff001fee72 = t685;
    *(uint8_t*)0x7fff001fee71 = t686;
    *(uint64_t*)0x7fff001fee70 = v7504;

    // 0x142c0545d: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t687;
    *(uint8_t*)0x7fff001fee96 = t688;
    *(uint8_t*)0x7fff001fee95 = t689;
    *(uint8_t*)0x7fff001fee94 = t690;
    *(uint8_t*)0x7fff001fee93 = t691;
    *(uint8_t*)0x7fff001fee92 = t692;
    *(uint8_t*)0x7fff001fee91 = t693;
    *(uint64_t*)0x7fff001fee90 = v7517;

    // 0x142c05466: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t694;
    *(uint8_t*)0x7fff001feece = t695;
    *(uint8_t*)0x7fff001feecd = t696;
    *(uint8_t*)0x7fff001feecc = t697;
    *(uint8_t*)0x7fff001feecb = t698;
    *(uint8_t*)0x7fff001feeca = t699;
    *(uint8_t*)0x7fff001feec9 = t700;
    *(uint64_t*)0x7fff001feec8 = v7530;

    // 0x142c05472: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t701;
    *(uint8_t*)0x7fff001fef2e = t702;
    *(uint8_t*)0x7fff001fef2d = t703;
    *(uint8_t*)0x7fff001fef2c = t704;
    *(uint8_t*)0x7fff001fef2b = t705;
    *(uint8_t*)0x7fff001fef2a = t706;
    *(uint8_t*)0x7fff001fef29 = t707;
    *(uint64_t*)0x7fff001fef28 = v7543;

    // 0x142c0547e: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7556;

    // 0x142c0548a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t708;
    *(uint8_t*)0x7fff001fef66 = t709;
    *(uint8_t*)0x7fff001fef65 = t710;
    *(uint8_t*)0x7fff001fef64 = t711;
    *(uint8_t*)0x7fff001fef63 = t712;
    *(uint8_t*)0x7fff001fef62 = t713;
    *(uint8_t*)0x7fff001fef61 = t714;
    *(uint64_t*)0x7fff001fef60 = v7569;

    // 0x142c05496: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7582;

    // 0x142c054a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t715;
    *(uint8_t*)0x7fff001fef96 = t716;
    *(uint8_t*)0x7fff001fef95 = t717;
    *(uint8_t*)0x7fff001fef94 = t718;
    *(uint8_t*)0x7fff001fef93 = t719;
    *(uint8_t*)0x7fff001fef92 = t720;
    *(uint8_t*)0x7fff001fef91 = t721;
    *(uint64_t*)0x7fff001fef90 = v7595;

    // 0x142c05535: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v7799;

    // 0x142c05566: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v7842;

    // 0x140471402: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x140471407;

    // 0x14047140f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x140471413;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t736;
    *(uint8_t*)0x7fff001feff6 = t737;
    *(uint8_t*)0x7fff001feff5 = t738;
    *(uint8_t*)0x7fff001feff4 = t739;
    *(uint8_t*)0x7fff001feff3 = t740;
    *(uint8_t*)0x7fff001feff2 = t741;
    *(uint8_t*)0x7fff001feff1 = t742;
    *(uint64_t*)0x7fff001feff0 = v8101;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t743;
    *(uint8_t*)0x7fff001fefee = t744;
    *(uint8_t*)0x7fff001fefed = t745;
    *(uint8_t*)0x7fff001fefec = t746;
    *(uint8_t*)0x7fff001fefeb = t747;
    *(uint8_t*)0x7fff001fefea = t748;
    *(uint8_t*)0x7fff001fefe9 = t749;
    *(uint64_t*)0x7fff001fefe8 = v8131;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t750;
    *(uint8_t*)0x7fff001fefb6 = t751;
    *(uint8_t*)0x7fff001fefb5 = t752;
    *(uint8_t*)0x7fff001fefb4 = t753;
    *(uint8_t*)0x7fff001fefb3 = t754;
    *(uint8_t*)0x7fff001fefb2 = t755;
    *(uint8_t*)0x7fff001fefb1 = t756;
    *(uint64_t*)0x7fff001fefb0 = v8117;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t757;
    *(uint8_t*)0x7fff001fefae = t758;
    *(uint8_t*)0x7fff001fefad = t759;
    *(uint8_t*)0x7fff001fefac = t760;
    *(uint8_t*)0x7fff001fefab = t761;
    *(uint8_t*)0x7fff001fefaa = t762;
    *(uint8_t*)0x7fff001fefa9 = t763;
    *(uint64_t*)0x7fff001fefa8 = v8093;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t764;
    *(uint8_t*)0x7fff001fefa6 = t765;
    *(uint8_t*)0x7fff001fefa5 = t766;
    *(uint8_t*)0x7fff001fefa4 = t767;
    *(uint8_t*)0x7fff001fefa3 = t768;
    *(uint8_t*)0x7fff001fefa2 = t769;
    *(uint8_t*)0x7fff001fefa1 = t770;
    *(uint64_t*)0x7fff001fefa0 = v8115;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v8091;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8246;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t771;
    *(uint8_t*)0x7fff001fef8e = t772;
    *(uint8_t*)0x7fff001fef8d = t773;
    *(uint8_t*)0x7fff001fef8c = t774;
    *(uint8_t*)0x7fff001fef8b = t775;
    *(uint8_t*)0x7fff001fef8a = t776;
    *(uint8_t*)0x7fff001fef89 = t777;
    *(uint64_t*)0x7fff001fef88 = v8133;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t778;
    *(uint8_t*)0x7fff001fef86 = t779;
    *(uint8_t*)0x7fff001fef85 = t780;
    *(uint8_t*)0x7fff001fef84 = t781;
    *(uint8_t*)0x7fff001fef83 = t782;
    *(uint8_t*)0x7fff001fef82 = t783;
    *(uint8_t*)0x7fff001fef81 = t784;
    *(uint64_t*)0x7fff001fef80 = v8123;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t743;
    *(uint8_t*)0x7fff001fef7e = t744;
    *(uint8_t*)0x7fff001fef7d = t745;
    *(uint8_t*)0x7fff001fef7c = t746;
    *(uint8_t*)0x7fff001fef7b = t747;
    *(uint8_t*)0x7fff001fef7a = t748;
    *(uint8_t*)0x7fff001fef79 = t749;
    *(uint64_t*)0x7fff001fef78 = v8244;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t785;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t786;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t787;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t788;
    *(uint8_t*)0x7fff001fef16 = t789;
    *(uint8_t*)0x7fff001fef15 = t790;
    *(uint8_t*)0x7fff001fef14 = t791;
    *(uint8_t*)0x7fff001fef13 = t792;
    *(uint8_t*)0x7fff001fef12 = t793;
    *(uint8_t*)0x7fff001fef11 = t794;
    *(uint64_t*)0x7fff001fef10 = v8463;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t795;
    *(uint8_t*)0x7fff001fef0e = t796;
    *(uint8_t*)0x7fff001fef0d = t797;
    *(uint8_t*)0x7fff001fef0c = t798;
    *(uint8_t*)0x7fff001fef0b = t799;
    *(uint8_t*)0x7fff001fef0a = t800;
    *(uint8_t*)0x7fff001fef09 = t801;
    *(uint64_t*)0x7fff001fef08 = v8402;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t771;
    *(uint8_t*)0x7fff001fef06 = t772;
    *(uint8_t*)0x7fff001fef05 = t773;
    *(uint8_t*)0x7fff001fef04 = t774;
    *(uint8_t*)0x7fff001fef03 = t775;
    *(uint8_t*)0x7fff001fef02 = t776;
    *(uint8_t*)0x7fff001fef01 = t777;
    *(uint64_t*)0x7fff001fef00 = v8133;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t802;
    *(uint8_t*)0x7fff001feefe = t803;
    *(uint8_t*)0x7fff001feefd = t804;
    *(uint8_t*)0x7fff001feefc = t805;
    *(uint8_t*)0x7fff001feefb = t806;
    *(uint8_t*)0x7fff001feefa = t807;
    *(uint8_t*)0x7fff001feef9 = t808;
    *(uint64_t*)0x7fff001feef8 = v8474;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t809;
    *(uint8_t*)0x7fff001feec6 = t810;
    *(uint8_t*)0x7fff001feec5 = t811;
    *(uint8_t*)0x7fff001feec4 = t812;
    *(uint8_t*)0x7fff001feec3 = t813;
    *(uint8_t*)0x7fff001feec2 = t814;
    *(uint8_t*)0x7fff001feec1 = t815;
    *(uint64_t*)0x7fff001feec0 = v8655;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8692;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t816;
    *(uint8_t*)0x7fff001feeb6 = t817;
    *(uint8_t*)0x7fff001feeb5 = t818;
    *(uint8_t*)0x7fff001feeb4 = t819;
    *(uint8_t*)0x7fff001feeb3 = t820;
    *(uint8_t*)0x7fff001feeb2 = t821;
    *(uint8_t*)0x7fff001feeb1 = t822;
    *(uint64_t*)0x7fff001feeb0 = v8705;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t823;
```
