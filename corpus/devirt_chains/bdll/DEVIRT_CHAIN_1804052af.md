# Devirtualized pseudocode — chain bdll_1804052af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804052af` |
| seed | `0x3af9eabef3bdc9e9` |
| insns_emulated | `4000` |
| expected_insns | `957` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa8851602342786c5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 936 |
| raw mem_writes | 7126 |
| stmts after lifting | 8062 |
| constant-only writes before fold | 7019 |
| constant-only writes after fold  | 7019 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6450 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa8851602342786c7
```

## CSE common sub-expressions

```
    t1 = (0x8 + v3068)
    t2 = (v3384 & v3382)
    t3 = (v3369 >> 0x21)
    t4 = zext<?>(v3429)
    t5 = (v3430 << 0x21)
    t6 = (v3438 | v3386)
    t7 = (v2818 - v3445)
    t8 = (v3521 - v3445)
    t9 = (v3529 - v3506)
   t10 = (v3545 + v3537)
   t11 = (v3445 + v3506)
   t12 = (v3496 - v3506)
   t13 = (v3555 + v3571)
   t14 = (v3563 - v3571)
   t15 = (v3673 ^ v3671)
   t16 = (v3675 * v3671)
   t17 = (v3686 >> 0x3c)
   t18 = (v3695 >> 0x20)
   t19 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t20 = (v3704 ^ v3682)
   t21 = (v3720 ^ v3718)
   t22 = (v3722 * v3718)
   t23 = (v3733 >> 0x3c)
   t24 = (v3742 >> 0x20)
   t25 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t26 = (v3711 * v3671)
   t27 = (v3751 ^ v3729)
   t28 = (v3762 * v3718)
   t29 = (v3777 ^ v3775)
   t30 = (v3779 * v3775)
   t31 = (v3790 >> 0x3c)
   t32 = (v3799 >> 0x20)
   t33 = (v3801 >> (zext<64>(extract<7:0>(v3792)) & 0x3f))
   t34 = (v3808 ^ v3786)
   t35 = (v3815 * v3775)
   t36 = (v3822 ^ v3758)
   t37 = (v3833 ^ v3826)
   t38 = (v3844 ^ v3842)
   t39 = (v3857 * v3842)
   t40 = (v3868 >> 0x3c)
   t41 = (v3877 >> 0x20)
   t42 = (v3879 >> (zext<64>(extract<7:0>(v3870)) & 0x3f))
   t43 = (v3886 ^ v3864)
   t44 = (v3893 * v3842)
   t45 = (v3900 ^ v3758)
   t46 = (v3911 ^ v3904)
   t47 = (v3773 ^ v3758)
   t48 = (v3953 + v3935)
   t49 = (v3913 | v3835)
   t50 = concat(0x0, ((v3975 == 1) ? 0x1 : 0x0))
   t51 = (v3001 ^ v3979)
   t52 = (v3981 * v3979)
   t53 = (v3992 >> 0x3c)
   t54 = (v4001 >> 0x20)
   t55 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
   t56 = (v4010 ^ v3988)
   t57 = (v4017 * v3979)
   t58 = (v4024 ^ v3758)
   t59 = concat(0x0, ((v4043 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4049)
   t61 = (v3955 * v4050)
   t62 = (v4096 - v4068)
   t63 = (v4154 + v4068)
   t64 = (v4398 - v4158)
   t65 = (v4441 * v3042)
   t66 = (v4454 & v4452)
   t67 = (0x3f + v4448)
   t68 = (v4467 & v4452)
   t69 = concat(0x0, (((~(v4485) & ~(v4489)) == 1) ? 0x1 : 0x0))
   t70 = (v4465 + v4452)
   t71 = (v4510 & v4452)
   t72 = concat(0x0, (((~(v4528) & ~(v4532)) == 1) ? 0x1 : 0x0))
   t73 = (v4536 | v4463)
   t74 = -(v4545)
   t75 = (v4547 & v4452)
   t76 = (v4508 - v4538)
   t77 = (v4562 & v4452)
   t78 = zext<?>(v4596)
   t79 = zext<?>(v4599)
   t80 = zext<?>(v4627)
   t81 = zext<?>(v4630)
   t82 = zext<?>(v4647)
   t83 = (v4465 >> 0x26)
   t84 = zext<?>(v4665)
   t85 = zext<?>(v4687)
   t86 = (v4656 >> 0x3f)
   t87 = zext<?>(v4704)
   t88 = zext<?>(v4712)
   t89 = concat(extract<63:8>(v4695), (extract<7:0>(v4695) ^ extract<7:0>(v4712)))
   t90 = concat(extract<63:8>(v4727), (extract<7:0>(v4712) ^ extract<7:0>(v4687)))
   t91 = concat(extract<63:8>(v4727), ((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))))
   t92 = concat(extract<63:8>(v4727), (((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687)))
   t93 = (v4648 << 0x26)
   t94 = (v4750 | v4597)
   t95 = (v4766 ^ v4764)
   t96 = (v4768 * v4764)
   t97 = (v4779 >> 0x3c)
   t98 = (v4788 >> 0x20)
   t99 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
  t100 = (v4797 ^ v4775)
  t101 = (v4824 ^ v4822)
  t102 = (v4826 * v4822)
  t103 = (v4837 >> 0x3c)
  t104 = (v4846 >> 0x20)
  t105 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
  t106 = (v4804 * v4764)
  t107 = (v4855 ^ v4833)
  t108 = (v4866 * v4822)
  t109 = (v4862 ^ v4873)
  t110 = (v4886 ^ v4884)
  t111 = (v4888 * v4884)
  t112 = (v4899 >> 0x3c)
  t113 = (v4908 >> 0x20)
  t114 = (v4910 >> (zext<64>(extract<7:0>(v4901)) & 0x3f))
  t115 = (v4924 ^ v4877)
  t116 = (v4917 ^ v4895)
  t117 = (v4933 * v4884)
  t118 = (v4940 ^ v4873)
  t119 = (v4951 ^ v4944)
  t120 = (v4953 | v4926)
  t121 = (v4757 ^ v4967)
  t122 = (v4969 * v4967)
  t123 = (v4980 >> 0x3c)
  t124 = (v4989 >> 0x20)
  t125 = (v4991 >> (zext<64>(extract<7:0>(v4982)) & 0x3f))
  t126 = (v4998 ^ v4976)
  t127 = (v5005 * v4967)
  t128 = (v5012 ^ v4873)
  t129 = (v5023 ^ v5016)
  t130 = (v5025 | v4960)
  t131 = concat(extract<63:8>(v4727), ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687))))
  t132 = concat(extract<63:8>(v4960), ((v5037 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v4960), (((v5037 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687)))))
  t134 = concat(extract<63:8>(v4713), (extract<7:0>(v4712) ^ (((v5037 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687))))))
  t135 = concat(extract<63:8>(v4713), ((extract<7:0>(v4712) ^ (((v5037 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687))))) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))))
  t136 = concat(extract<63:8>(v4713), (((extract<7:0>(v4712) ^ (((v5037 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687))))) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ (((v5037 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687))))))
  t137 = zext<?>(v5261)
  t138 = zext<?>(v5273)
  t139 = (v5292 * v5274)
  t140 = (v4166 + v5294)
  t141 = (v5341 - v5337)
  t142 = -(v5337)
  t143 = (v5567 - v5324)
  t144 = (v5569 - v5339)
  t145 = (v5577 - v5372)
  t146 = (v5593 + v5585)
  t147 = (v5351 - v5607)
  t148 = (v5621 ^ v5617)
  t149 = (v5623 * v5617)
  t150 = (v5634 >> 0x3c)
  t151 = (v5643 >> 0x20)
  t152 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
  t153 = (v5659 + v5609)
  t154 = (v5652 ^ v5630)
  t155 = (v5669 * v5617)
  t156 = (v5682 ^ v5680)
  t157 = (v5684 * v5680)
  t158 = (v5695 >> 0x3c)
  t159 = (v5704 >> 0x20)
  t160 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
  t161 = (v5713 ^ v5691)
  t162 = (v5720 * v5680)
  t163 = (v5676 ^ v5727)
  t164 = (v5738 ^ v5731)
  t165 = (v5749 ^ v5747)
  t166 = (v5751 * v5747)
  t167 = (v5762 >> 0x3c)
  t168 = (v5771 >> 0x20)
  t169 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
  t170 = (v5780 ^ v5758)
  t171 = (v5787 * v5747)
  t172 = (v5794 ^ v5727)
  t173 = (v5807 ^ v5805)
  t174 = (v5809 * v5805)
  t175 = (v5820 >> 0x3c)
  t176 = (v5829 >> 0x20)
  t177 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
  t178 = (v5845 ^ v5798)
  t179 = (v5847 | v5740)
  t180 = (v5838 ^ v5816)
  t181 = (v5861 * v5805)
  t182 = (v5868 ^ v5727)
  t183 = (v5879 ^ v5872)
  t184 = (v5881 | v5854)
  t185 = concat(0x0, ((v5912 == 1) ? 0x1 : 0x0))
  t186 = (v5946 ^ v5944)
  t187 = (v5948 * v5944)
  t188 = (v5959 >> 0x3c)
  t189 = (v5968 >> 0x20)
  t190 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t191 = (v5977 ^ v5955)
  t192 = (v5984 * v5944)
  t193 = (v5991 ^ v5727)
  t194 = (v5995 - v6002)
  t195 = (v6004 - v5339)
  t196 = (v6012 - v5372)
  t197 = (v6044 + v6036)
  t198 = (v6002 + v2882)
  t199 = (v6054 + v5339)
  t200 = (v6062 + v5607)
  t201 = (v6088 + v6086)
  t202 = (v5619 - v6123)
  t203 = (v6138 + v6130)
  t204 = concat(extract<63:8>(v6086), 0x0)
  t205 = concat(extract<63:8>(v6170), ~(v5260))
  t206 = concat(0x0, (0x1c & ~(v5260)))
  t207 = zext<?>(v6210)
  t208 = zext<?>(v6213)
  t209 = (v6214 | v6254)
  t210 = (v6140 * v6261)
  t211 = (v6201 + v6279)
  t212 = concat(extract<63:8>(v6517), 0x0)
  t213 = (v6637 * v6633)
  t214 = (v6643 * v6633)
  t215 = (v6639 + v6631)
  t216 = (v6668 * v6631)
  t217 = (v6670 + v6645)
  t218 = (v6674 * v6682)
  t219 = (v6645 - v6684)
  t220 = (v6696 - v6631)
  t221 = (v6708 + v6698)
  t222 = (v6684 + v6666)
  t223 = (v6688 - v6734)
  t224 = (v6724 + v6734)
  t225 = (v6779 | v6682)
  t226 = (v6793 * v6786)
  t227 = (v6799 + v6795)
  t228 = (v6826 - v6824)
  t229 = zext<?>(v6861)
  t230 = (v6862 << 0x26)
  t231 = (v6870 + v4570)
  t232 = (v6887 * v6885)
  t233 = (v6889 - v6893)
  t234 = (v6895 * v6682)
  t235 = -(v6893)
  t236 = (v6907 - v6903)
  t237 = (v6923 + v6903)
  t238 = (v6893 + v6927)
  t239 = -(v6927)
  t240 = (v6974 * v6261)
  t241 = (v6980 + v6976)
  t242 = (v6982 * v3083)
  t243 = (v7007 | v6682)
  t244 = (v7026 * v7018)
  t245 = (v7058 + v3935)
  t246 = (v7060 * v7068)
  t247 = (v7074 + v7070)
  t248 = (v7078 - v7076)
  t249 = (v7094 * v7068)
  t250 = (v7100 + v7096)
  t251 = (v7070 + v7088)
  t252 = (v7274 - v7266)
  t253 = (v7284 - v7266)
  t254 = (v7276 * v7033)
  t255 = (v7286 - v7294)
  t256 = (v7308 + v7306)
  t257 = (v7088 + v7076)
  t258 = (v7318 + v7294)
  t259 = (v7334 + v7326)
  t260 = (v7390 * v7068)
  t261 = (v7096 - v7110)
  t262 = (v7404 + v7396)
  t263 = (v7406 * v7033)
  t264 = (v7396 - v7414)
  t265 = (v7426 + v7418)
  t266 = (v7418 - v7436)
  t267 = (v7448 + v7440)
  t268 = (v7470 + v7462)
  t269 = (v7392 + v3016)
  t270 = (v7484 + v7110)
  t271 = (v7492 + v7414)
  t272 = (v7500 + v7436)
  t273 = (v7532 + v7524)
  t274 = (v7534 + v6102)
  t275 = concat(extract<63:8>(v7610), 0x1)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2056)
  t291 = extract<55:48>(v2056)
  t292 = extract<47:40>(v2056)
  t293 = extract<39:32>(v2056)
  t294 = extract<31:24>(v2056)
  t295 = extract<23:16>(v2056)
  t296 = extract<15:8>(v2056)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2055)
  t312 = extract<55:48>(v2055)
  t313 = extract<47:40>(v2055)
  t314 = extract<39:32>(v2055)
  t315 = extract<31:24>(v2055)
  t316 = extract<23:16>(v2055)
  t317 = extract<15:8>(v2055)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2247)
  t333 = extract<55:48>(v2247)
  t334 = extract<47:40>(v2247)
  t335 = extract<39:32>(v2247)
  t336 = extract<31:24>(v2247)
  t337 = extract<23:16>(v2247)
  t338 = extract<15:8>(v2247)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v3003)
  t361 = extract<55:48>(v3003)
  t362 = extract<47:40>(v3003)
  t363 = extract<39:32>(v3003)
  t364 = extract<31:24>(v3003)
  t365 = extract<23:16>(v3003)
  t366 = extract<15:8>(v3003)
  t367 = extract<63:56>(v3029)
  t368 = extract<55:48>(v3029)
  t369 = extract<47:40>(v3029)
  t370 = extract<39:32>(v3029)
  t371 = extract<31:24>(v3029)
  t372 = extract<23:16>(v3029)
  t373 = extract<15:8>(v3029)
  t374 = extract<63:56>(v3042)
  t375 = extract<55:48>(v3042)
  t376 = extract<47:40>(v3042)
  t377 = extract<39:32>(v3042)
  t378 = extract<31:24>(v3042)
  t379 = extract<23:16>(v3042)
  t380 = extract<15:8>(v3042)
  t381 = extract<63:56>(v3070)
  t382 = extract<55:48>(v3070)
  t383 = extract<47:40>(v3070)
  t384 = extract<39:32>(v3070)
  t385 = extract<31:24>(v3070)
  t386 = extract<23:16>(v3070)
  t387 = extract<15:8>(v3070)
  t388 = extract<63:56>(v3083)
  t389 = extract<55:48>(v3083)
  t390 = extract<47:40>(v3083)
  t391 = extract<39:32>(v3083)
  t392 = extract<31:24>(v3083)
  t393 = extract<23:16>(v3083)
  t394 = extract<15:8>(v3083)
  t395 = extract<63:56>(v3096)
  t396 = extract<55:48>(v3096)
  t397 = extract<47:40>(v3096)
  t398 = extract<39:32>(v3096)
  t399 = extract<31:24>(v3096)
  t400 = extract<23:16>(v3096)
  t401 = extract<15:8>(v3096)
  t402 = extract<63:56>(v3068)
  t403 = extract<55:48>(v3068)
  t404 = extract<47:40>(v3068)
  t405 = extract<39:32>(v3068)
  t406 = extract<31:24>(v3068)
  t407 = extract<23:16>(v3068)
  t408 = extract<15:8>(v3068)
  t409 = (v3386 - 0x8)
  t410 = (extract<31:0>(v3414) + zext<?>(v3423))
  t411 = extract<63:56>(v3575)
  t412 = extract<55:48>(v3575)
  t413 = extract<47:40>(v3575)
  t414 = extract<39:32>(v3575)
  t415 = extract<31:24>(v3575)
  t416 = extract<23:16>(v3575)
  t417 = extract<15:8>(v3575)
  t418 = extract<63:56>(v3001)
  t419 = extract<55:48>(v3001)
  t420 = extract<47:40>(v3001)
  t421 = extract<39:32>(v3001)
  t422 = extract<31:24>(v3001)
  t423 = extract<23:16>(v3001)
  t424 = extract<15:8>(v3001)
  t425 = extract<63:56>(v3935)
  t426 = extract<55:48>(v3935)
  t427 = extract<47:40>(v3935)
  t428 = extract<39:32>(v3935)
  t429 = extract<31:24>(v3935)
  t430 = extract<23:16>(v3935)
  t431 = extract<15:8>(v3935)
  t432 = (v4028 - v4035)
  t433 = (extract<31:0>(v4047) & extract<31:0>(v3977))
  t434 = extract<63:56>(v4050)
  t435 = extract<55:48>(v4050)
  t436 = extract<47:40>(v4050)
  t437 = extract<39:32>(v4050)
  t438 = extract<31:24>(v4049)
  t439 = extract<23:16>(v4049)
  t440 = extract<15:8>(v4049)
  t441 = extract<63:56>(v4400)
  t442 = extract<55:48>(v4400)
  t443 = extract<47:40>(v4400)
  t444 = extract<39:32>(v4400)
  t445 = extract<31:24>(v4400)
  t446 = extract<23:16>(v4400)
  t447 = extract<15:8>(v4400)
  t448 = (v4456 - v4469)
  t449 = (v4469 - v4512)
  t450 = extract<63:56>(v4570)
  t451 = extract<55:48>(v4570)
  t452 = extract<47:40>(v4570)
  t453 = extract<39:32>(v4570)
  t454 = extract<31:24>(v4570)
  t455 = extract<23:16>(v4570)
  t456 = extract<15:8>(v4570)
  t457 = (v4512 - v4570)
  t458 = ~(extract<31:0>(v4538))
  t459 = (extract<31:0>(v4534) - zext<?>(v4590))
  t460 = extract<63:56>(v4600)
  t461 = extract<55:48>(v4600)
  t462 = extract<47:40>(v4600)
  t463 = extract<39:32>(v4600)
  t464 = extract<31:24>(v4599)
  t465 = extract<23:16>(v4599)
  t466 = extract<15:8>(v4599)
  t467 = (v4555 - 0x1)
  t468 = extract<31:0>((v4600 + v4491))
  t469 = ((v4627 + 0xffffffff) + zext<?>(v4621))
  t470 = (v4597 - v4555)
  t471 = (v4630 + zext<?>(v4641))
  t472 = (extract<31:0>(v4658) + extract<31:0>(v4491))
  t473 = extract<63:56>(v4666)
  t474 = extract<55:48>(v4666)
  t475 = extract<47:40>(v4666)
  t476 = extract<39:32>(v4666)
  t477 = extract<31:24>(v4665)
  t478 = extract<23:16>(v4665)
  t479 = extract<15:8>(v4665)
  t480 = (v4647 >> 0x1f)
  t481 = (v4665 >> 0x19)
  t482 = (v4704 & 0x1)
  t483 = (((extract<7:0>(v4712) ^ (((v5037 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687))))) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ (((v5037 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4712) ^ extract<7:0>(v4687)) & (extract<7:0>(v4695) ^ extract<7:0>(v4712))) ^ extract<7:0>(v4687)))))
  t484 = zext<?>(v5260)
  t485 = extract<31:24>(v5261)
  t486 = extract<23:16>(v5261)
  t487 = extract<15:8>(v5261)
  t488 = (0x1 & v5261)
  t489 = extract<63:56>(v5274)
  t490 = extract<55:48>(v5274)
  t491 = extract<47:40>(v5274)
  t492 = extract<39:32>(v5274)
  t493 = extract<31:24>(v5273)
  t494 = extract<23:16>(v5273)
  t495 = extract<15:8>(v5273)
  t496 = extract<63:56>(v4166)
  t497 = extract<55:48>(v4166)
  t498 = extract<47:40>(v4166)
  t499 = extract<39:32>(v4166)
  t500 = extract<31:24>(v4166)
  t501 = extract<23:16>(v4166)
  t502 = extract<15:8>(v4166)
  t503 = extract<63:56>(v6102)
  t504 = extract<55:48>(v6102)
  t505 = extract<47:40>(v6102)
  t506 = extract<39:32>(v6102)
  t507 = extract<31:24>(v6102)
  t508 = extract<23:16>(v6102)
  t509 = extract<15:8>(v6102)
  t510 = (0x1c & ~(v5260))
  t511 = zext<?>(v6209)
  t512 = (v6210 & 0x1)
  t513 = extract<63:56>(v6261)
  t514 = extract<55:48>(v6261)
  t515 = extract<47:40>(v6261)
  t516 = extract<39:32>(v6261)
  t517 = extract<31:24>(v6261)
  t518 = extract<23:16>(v6261)
  t519 = extract<15:8>(v6261)
  t520 = extract<63:56>(v6517)
  t521 = extract<55:48>(v6517)
  t522 = extract<47:40>(v6517)
  t523 = extract<39:32>(v6517)
  t524 = extract<31:24>(v6517)
  t525 = extract<23:16>(v6517)
  t526 = extract<15:8>(v6517)
  t527 = extract<63:56>(v6283)
  t528 = extract<55:48>(v6283)
  t529 = extract<47:40>(v6283)
  t530 = extract<39:32>(v6283)
  t531 = extract<31:24>(v6283)
  t532 = extract<23:16>(v6283)
  t533 = extract<15:8>(v6283)
  t534 = extract<63:56>(v6760)
  t535 = extract<55:48>(v6760)
  t536 = extract<47:40>(v6760)
  t537 = extract<39:32>(v6760)
  t538 = extract<31:24>(v6760)
  t539 = extract<23:16>(v6760)
  t540 = extract<15:8>(v6760)
  t541 = extract<63:56>(v6840)
  t542 = extract<55:48>(v6840)
  t543 = extract<47:40>(v6840)
  t544 = extract<39:32>(v6840)
  t545 = extract<31:24>(v6840)
  t546 = extract<23:16>(v6840)
  t547 = extract<15:8>(v6840)
  t548 = (v4665 + v4599)
  t549 = extract<63:56>(v6955)
  t550 = extract<55:48>(v6955)
  t551 = extract<47:40>(v6955)
  t552 = extract<39:32>(v6955)
  t553 = extract<31:24>(v6955)
  t554 = extract<23:16>(v6955)
  t555 = extract<15:8>(v6955)
  t556 = extract<63:56>(v6990)
  t557 = extract<55:48>(v6990)
  t558 = extract<47:40>(v6990)
  t559 = extract<39:32>(v6990)
  t560 = extract<31:24>(v6990)
  t561 = extract<23:16>(v6990)
  t562 = extract<15:8>(v6990)
  t563 = extract<63:56>(v7039)
  t564 = extract<55:48>(v7039)
  t565 = extract<47:40>(v7039)
  t566 = extract<39:32>(v7039)
  t567 = extract<31:24>(v7039)
  t568 = extract<23:16>(v7039)
  t569 = extract<15:8>(v7039)
  t570 = extract<63:56>(v7350)
  t571 = extract<55:48>(v7350)
  t572 = extract<47:40>(v7350)
  t573 = extract<39:32>(v7350)
  t574 = extract<31:24>(v7350)
  t575 = extract<23:16>(v7350)
  t576 = extract<15:8>(v7350)
  t577 = extract<63:56>(v7598)
  t578 = extract<55:48>(v7598)
  t579 = extract<47:40>(v7598)
  t580 = extract<39:32>(v7598)
  t581 = extract<31:24>(v7598)
  t582 = extract<23:16>(v7598)
  t583 = extract<15:8>(v7598)
  t584 = extract<63:56>(v7602)
  t585 = extract<55:48>(v7602)
  t586 = extract<47:40>(v7602)
  t587 = extract<39:32>(v7602)
  t588 = extract<31:24>(v7602)
  t589 = extract<23:16>(v7602)
  t590 = extract<15:8>(v7602)
  t591 = extract<63:56>(v7622)
  t592 = extract<55:48>(v7622)
  t593 = extract<47:40>(v7622)
  t594 = extract<39:32>(v7622)
  t595 = extract<31:24>(v7622)
  t596 = extract<23:16>(v7622)
  t597 = extract<15:8>(v7622)
  t598 = extract<63:56>(v7618)
  t599 = extract<55:48>(v7618)
  t600 = extract<47:40>(v7618)
  t601 = extract<39:32>(v7618)
  t602 = extract<31:24>(v7618)
  t603 = extract<23:16>(v7618)
  t604 = extract<15:8>(v7618)
  t605 = extract<63:56>(v7576)
  t606 = extract<55:48>(v7576)
  t607 = extract<47:40>(v7576)
  t608 = extract<39:32>(v7576)
  t609 = extract<31:24>(v7576)
  t610 = extract<23:16>(v7576)
  t611 = extract<15:8>(v7576)
  t612 = extract<63:56>(v7632)
  t613 = extract<55:48>(v7632)
  t614 = extract<47:40>(v7632)
  t615 = extract<39:32>(v7632)
  t616 = extract<31:24>(v7632)
  t617 = extract<23:16>(v7632)
  t618 = extract<15:8>(v7632)
  t619 = extract<63:56>(v7610)
  t620 = extract<55:48>(v7610)
  t621 = extract<47:40>(v7610)
  t622 = extract<39:32>(v7610)
  t623 = extract<31:24>(v7610)
  t624 = extract<23:16>(v7610)
  t625 = extract<15:8>(v7610)
  t626 = extract<31:24>(v7604)
  t627 = extract<23:16>(v7604)
  t628 = extract<15:8>(v7604)
  t629 = extract<31:0>(v7604)
  t630 = extract<7:0>(v7604)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18113bfe6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18043e8da: mov rbp, rsp
    rbp = v2783;

    // 0x18043e8e4: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x18043e8ec: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x18043e908: mov rdi, r15
    rdi = v2818;

    // 0x18043e90e: mov rsi, rdi
    rsi = v2822;

    // 0x18043e935: mov rdx, r8
    rdx = v2867;

    // 0x18043e93c: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x18043e977: or r8, rdx
    r8 = v2869;

    // 0x18043e981: add rax, rcx
    rax = v2966;

    // 0x18043e99e: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x18043e9a3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18043e9af: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18043e9bb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18043e9c7: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18043e9e5: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x18043e9ed: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18043e9fc: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18043ea0b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18043ea1a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18043ea35: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18043ea62: mov rcx, r15
    rcx = v2818;

    // 0x18043ea79: add rsi, rax
    rsi = v3170;

    // 0x18043ea9b: mov rax, rdi
    rax = v2822;

    // 0x18043eab5: add rsi, rcx
    rsi = v3258;

    // 0x18043eac5: mov rax, rdi
    rax = v2822;

    // 0x18043eadf: add r9, rcx
    r9 = v3307;

    // 0x18043eaf6: mov rcx, r10
    rcx = v3068;

    // 0x18043eb00: lea rax, [r10 + 8]
    rax = t1;

    // 0x18043eb0e: and r9, rax
    r9 = t2;

    // 0x18043eb1b: shr rcx, 0x21
    rcx = t3;

    // 0x18043eb23: adc ecx, 0
    rcx = t4;

    // 0x18043eb26: shl rcx, 0x21
    rcx = t5;

    // 0x18043eb2a: or rcx, r9
    rcx = t6;

    // 0x18043eb54: sub r15, rcx
    r15 = t7;

    // 0x18043eb57: mov r9, r15
    r9 = v3496;

    // 0x18043eb5a: imul r9, rax
    r9 = v3504;

    // 0x18043eb6b: mov rax, r11
    rax = v2807;

    // 0x18043eb71: sub r10, rcx
    r10 = t8;

    // 0x18043eb74: sub r10, r9
    r10 = t9;

    // 0x18043eb81: add r11, r10
    r11 = t10;

    // 0x18043eb84: add rcx, r9
    rcx = t11;

    // 0x18043eb87: sub r15, r9
    r15 = t12;

    // 0x18043eb8a: imul r11, r14
    r11 = v3547;

    // 0x18043eb8e: add rcx, r11
    rcx = t13;

    // 0x18043eb95: sub r15, r11
    r15 = t14;

    // 0x18043ebc0: add r9, rcx
    r9 = v3644;

    // 0x18043ebd4: mov r8, r13
    r8 = v3001;

    // 0x18043ebd7: xor r8, rdi
    r8 = t15;

    // 0x18043ebda: imul r8, rdi
    r8 = t16;

    // 0x18043ebde: mov rcx, r8
    rcx = v3682;

    // 0x18043ebe1: shr rcx, 0x3c
    rcx = t17;

    // 0x18043ebe5: mov rdx, r8
    rdx = v3682;

    // 0x18043ebe8: shr rdx, 0x20
    rdx = t18;

    // 0x18043ebec: shr rdx, cl
    rdx = t19;

    // 0x18043ebef: xor rdx, r8
    rdx = t20;

    // 0x18043ebfc: mov r9, r13
    r9 = v3001;

    // 0x18043ebff: xor r9, r8
    r9 = t21;

    // 0x18043ec02: imul r9, r8
    r9 = t22;

    // 0x18043ec06: mov rcx, r9
    rcx = v3729;

    // 0x18043ec09: shr rcx, 0x3c
    rcx = t23;

    // 0x18043ec0d: mov r10, r9
    r10 = v3729;

    // 0x18043ec10: shr r10, 0x20
    r10 = t24;

    // 0x18043ec14: shr r10, cl
    r10 = t25;

    // 0x18043ec17: imul rdx, rdi
    rdx = t26;

    // 0x18043ec1b: xor r10, r9
    r10 = t27;

    // 0x18043ec1e: imul r10, r8
    r10 = t28;

    // 0x18043ec22: mov r11, r10
    r11 = v3769;

    // 0x18043ec2f: mov r8, r13
    r8 = v3001;

    // 0x18043ec32: xor r8, rdi
    r8 = t29;

    // 0x18043ec35: imul r8, rdi
    r8 = t30;

    // 0x18043ec39: mov rcx, r8
    rcx = v3786;

    // 0x18043ec3c: shr rcx, 0x3c
    rcx = t31;

    // 0x18043ec40: mov r9, r8
    r9 = v3786;

    // 0x18043ec43: shr r9, 0x20
    r9 = t32;

    // 0x18043ec47: shr r9, cl
    r9 = t33;

    // 0x18043ec4a: xor r9, r8
    r9 = t34;

    // 0x18043ec4d: imul r9, rdi
    r9 = t35;

    // 0x18043ec51: xor r9, rdx
    r9 = t36;

    // 0x18043ec5e: xor r8, r9
    r8 = t37;

    // 0x18043ec6b: mov r9, r13
    r9 = v3001;

    // 0x18043ec75: xor r9, rdi
    r9 = t38;

    // 0x18043ec78: imul r9, rdi
    r9 = t39;

    // 0x18043ec7c: mov rcx, r9
    rcx = v3864;

    // 0x18043ec7f: shr rcx, 0x3c
    rcx = t40;

    // 0x18043ec83: mov r10, r9
    r10 = v3864;

    // 0x18043ec86: shr r10, 0x20
    r10 = t41;

    // 0x18043ec8a: shr r10, cl
    r10 = t42;

    // 0x18043ec8d: xor r10, r9
    r10 = t43;

    // 0x18043ec90: imul r10, rdi
    r10 = t44;

    // 0x18043ec94: xor r10, rdx
    r10 = t45;

    // 0x18043eca1: xor rcx, r10
    rcx = t46;

    // 0x18043ecad: xor r11, rdx
    r11 = t47;

    // 0x18043ecc1: add rdi, r11
    rdi = t48;

    // 0x18043ecc6: or rcx, r8
    rcx = t49;

    // 0x18043ecc9: sete bl
    rbx = t50;

    // 0x18043ecd6: xor r13, r8
    r13 = t51;

    // 0x18043ecd9: imul r13, r8
    r13 = t52;

    // 0x18043ecdd: mov rcx, r13
    rcx = v3988;

    // 0x18043ece0: shr rcx, 0x3c
    rcx = t53;

    // 0x18043ece4: mov r10, r13
    r10 = v3988;

    // 0x18043ece7: shr r10, 0x20
    r10 = t54;

    // 0x18043eceb: shr r10, cl
    r10 = t55;

    // 0x18043ecee: xor r10, r13
    r10 = t56;

    // 0x18043ecf1: imul r10, r8
    r10 = t57;

    // 0x18043ecf5: xor r10, rdx
    r10 = t58;

    // 0x18043ed0a: sete cl
    rcx = t59;

    // 0x18043ed0d: and ecx, ebx
    rcx = t60;

    // 0x18043ed16: imul rdi, rcx
    rdi = t61;

    // 0x18043ed1c: mov rax, qword ptr [rbp - 0x50]
    rax = v3483;

    // 0x18043ed22: mov r11, rcx
    r11 = v4076;

    // 0x18043ed36: sub rbx, rdi
    rbx = t62;

    // 0x18043ed52: mov r10, rcx
    r10 = v4108;

    // 0x18043ed55: mov r9, rcx
    r9 = v4108;

    // 0x18043ed58: xor r10, rdx
    r10 = v4112;

    // 0x18043ed5f: mov rcx, r10
    rcx = v4125;

    // 0x18043ed66: mov r8, r10
    r8 = v4125;

    // 0x18043ed70: imul rbx, r11
    rbx = v4098;

    // 0x18043ed74: add rbx, rdi
    rbx = t63;

    // 0x18043ed77: mov r15, rbx
    r15 = v4158;

    // 0x18043ed8b: mov r10, r9
    r10 = v4116;

    // 0x18043ed8e: xor r10, rdi
    r10 = v4179;

    // 0x18043ed95: mov rcx, r10
    rcx = v4190;

    // 0x18043ed9c: mov rdx, r10
    rdx = v4190;

    // 0x18043edba: mov r10, r9
    r10 = v4116;

    // 0x18043edc4: xor r10, rdi
    r10 = v4237;

    // 0x18043edcb: mov rcx, r10
    rcx = v4259;

    // 0x18043edd2: mov r11, r10
    r11 = v4259;

    // 0x18043ee0d: mov r10, r9
    r10 = v4116;

    // 0x18043ee10: xor r10, r8
    r10 = v4331;

    // 0x18043ee17: mov rcx, r10
    rcx = v4342;

    // 0x18043ee1e: mov r11, r10
    r11 = v4342;

    // 0x18043ee49: sub rdx, rbx
    rdx = t64;

    // 0x18043ee69: imul rcx, qword ptr [rbp - 0x88]
    rcx = t65;

    // 0x18043ee7b: mov rdi, rcx
    rdi = v4448;

    // 0x18043ee7e: and rdi, rdx
    rdi = t66;

    // 0x18043ee81: lea r8, [rcx + 0x3f]
    r8 = t67;

    // 0x18043ee85: mov r10, rcx
    r10 = v4448;

    // 0x18043ee88: mov r11, r8
    r11 = v4463;

    // 0x18043ee8b: and r11, rdx
    r11 = t68;

    // 0x18043ee93: seta cl
    rcx = t69;

    // 0x18043eea0: mov r9, qword ptr [rbp - 0x78]
    r9 = v3351;

    // 0x18043eea8: lea r9, [r10 + rdx]
    r9 = t70;

    // 0x18043eeac: mov rsi, r9
    rsi = v4508;

    // 0x18043eeaf: and rsi, rdx
    rsi = t71;

    // 0x18043eeb7: seta bl
    rbx = t72;

    // 0x18043eec4: or rdi, r8
    rdi = t73;

    // 0x18043eec7: mov r8, r10
    r8 = v4465;

    // 0x18043eeca: neg r8
    r8 = t74;

    // 0x18043eecd: and r8, rdx
    r8 = t75;

    // 0x18043eed0: sub r9, rdi
    r9 = t76;

    // 0x18043eed3: and r9, rdx
    r9 = t77;

    // 0x18043eedd: not edi
    rdi = t78;

    // 0x18043eedf: sbb ebx, 0
    rbx = t79;

    // 0x18043eeed: lea edx, [rbx + rcx]
    rdx = t80;

    // 0x18043eef0: adc edx, -1
    rdx = t81;

    // 0x18043eef6: adc edx, 0
    rdx = t82;

    // 0x18043eef9: mov r8, r10
    r8 = v4465;

    // 0x18043eefc: shr r10, 0x26
    r10 = t83;

    // 0x18043ef00: add r10d, ecx
    r10 = t84;

    // 0x18043ef0a: mov ecx, edx
    rcx = t82;

    // 0x18043ef0c: shr ecx, 0x1f
    rcx = t85;

    // 0x18043ef0f: shr r8, 0x3f
    r8 = t86;

    // 0x18043ef13: mov esi, r10d
    rsi = t84;

    // 0x18043ef16: shr esi, 0x19
    rsi = t87;

    // 0x18043ef19: and esi, 1
    rsi = t88;

    // 0x18043ef1c: xor r8b, sil
    r8 = t89;

    // 0x18043ef1f: mov ebx, esi
    rbx = t88;

    // 0x18043ef21: xor bl, cl
    rbx = t90;

    // 0x18043ef23: and bl, r8b
    rbx = t91;

    // 0x18043ef26: xor bl, cl
    rbx = t92;

    // 0x18043ef28: shl rdx, 0x26
    rdx = t93;

    // 0x18043ef2c: or rdx, rdi
    rdx = t94;

    // 0x18043ef39: mov rdi, rdx
    rdi = v4757;

    // 0x18043ef3c: xor rdi, r14
    rdi = t95;

    // 0x18043ef3f: imul rdi, r14
    rdi = t96;

    // 0x18043ef43: mov rcx, rdi
    rcx = v4775;

    // 0x18043ef46: shr rcx, 0x3c
    rcx = t97;

    // 0x18043ef4a: mov r11, rdi
    r11 = v4775;

    // 0x18043ef4d: shr r11, 0x20
    r11 = t98;

    // 0x18043ef51: shr r11, cl
    r11 = t99;

    // 0x18043ef54: xor r11, rdi
    r11 = t100;

    // 0x18043ef68: mov r13, rdx
    r13 = v4757;

    // 0x18043ef6b: xor r13, r12
    r13 = t101;

    // 0x18043ef6e: imul r13, r12
    r13 = t102;

    // 0x18043ef72: mov rcx, r13
    rcx = v4833;

    // 0x18043ef75: shr rcx, 0x3c
    rcx = t103;

    // 0x18043ef79: mov rdi, r13
    rdi = v4833;

    // 0x18043ef7c: shr rdi, 0x20
    rdi = t104;

    // 0x18043ef80: shr rdi, cl
    rdi = t105;

    // 0x18043ef83: imul r11, r14
    r11 = t106;

    // 0x18043ef87: xor rdi, r13
    rdi = t107;

    // 0x18043ef8a: imul rdi, r12
    rdi = t108;

    // 0x18043ef8e: xor r11, rdi
    r11 = t109;

    // 0x18043ef9b: mov r12, rdx
    r12 = v4757;

    // 0x18043ef9e: xor r12, r14
    r12 = t110;

    // 0x18043efa1: imul r12, r14
    r12 = t111;

    // 0x18043efa5: mov rcx, r12
    rcx = v4895;

    // 0x18043efa8: shr rcx, 0x3c
    rcx = t112;

    // 0x18043efac: mov r13, r12
    r13 = v4895;

    // 0x18043efaf: shr r13, 0x20
    r13 = t113;

    // 0x18043efb3: shr r13, cl
    r13 = t114;

    // 0x18043efc0: xor rcx, r11
    rcx = t115;

    // 0x18043efc3: xor r13, r12
    r13 = t116;

    // 0x18043efc6: imul r13, r14
    r13 = t117;

    // 0x18043efca: xor r13, rdi
    r13 = t118;

    // 0x18043efd7: xor r11, r13
    r11 = t119;

    // 0x18043efda: or r11, rcx
    r11 = t120;

    // 0x18043efe7: xor rdx, r14
    rdx = t121;

    // 0x18043efea: imul rdx, r14
    rdx = t122;

    // 0x18043efee: mov rcx, rdx
    rcx = v4976;

    // 0x18043eff1: shr rcx, 0x3c
    rcx = t123;

    // 0x18043eff5: mov r12, rdx
    r12 = v4976;

    // 0x18043eff8: shr r12, 0x20
    r12 = t124;

    // 0x18043effc: shr r12, cl
    r12 = t125;

    // 0x18043efff: xor r12, rdx
    r12 = t126;

    // 0x18043f002: imul r12, r14
    r12 = t127;

    // 0x18043f006: xor r12, rdi
    r12 = t128;

    // 0x18043f013: xor rcx, r12
    rcx = t129;

    // 0x18043f016: or rcx, r11
    rcx = t130;

    // 0x18043f019: not bl
    rbx = t131;

    // 0x18043f01b: setne r11b
    r11 = t132;

    // 0x18043f01f: and r11b, bl
    r11 = t133;

    // 0x18043f02c: mov r9, qword ptr [rbp - 0x70]
    r9 = v3212;

    // 0x18043f030: mov rbx, r9
    rbx = v5052;

    // 0x18043f033: xor rbx, rdi
    rbx = v5050;

    // 0x18043f03a: mov rcx, rbx
    rcx = v5063;

    // 0x18043f041: mov rdx, rbx
    rdx = v5063;

    // 0x18043f04b: xor sil, r11b
    rsi = t134;

    // 0x18043f04e: and sil, r8b
    rsi = t135;

    // 0x18043f062: mov r8, r9
    r8 = v5052;

    // 0x18043f065: mov r10, r9
    r10 = v5052;

    // 0x18043f068: xor r8, rdi
    r8 = v5117;

    // 0x18043f06f: mov rcx, r8
    rcx = v5130;

    // 0x18043f076: mov rbx, r8
    rbx = v5130;

    // 0x18043f094: mov r8, r9
    r8 = v5052;

    // 0x18043f097: xor r8, rdi
    r8 = v5177;

    // 0x18043f09e: mov rcx, r8
    rcx = v5188;

    // 0x18043f0a5: mov r14, r8
    r14 = v5188;

    // 0x18043f0ac: shr r14, cl
    r14 = v5203;

    // 0x18043f0d3: xor sil, r11b
    rsi = t136;

    // 0x18043f0d6: movzx esi, sil
    rsi = t137;

    // 0x18043f0e0: and eax, esi
    rax = t138;

    // 0x18043f0e9: mov r9, qword ptr [rbp - 0x18]
    r9 = v4400;

    // 0x18043f0ed: imul r9, rax
    r9 = t139;

    // 0x18043f0f1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3519;

    // 0x18043f0fe: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2912;

    // 0x18043f105: mov r13, r15
    r13 = v4166;

    // 0x18043f10f: lea r14, [r15 + r9]
    r14 = t140;

    // 0x18043f113: mov r15, r9
    r15 = v5294;

    // 0x18043f120: sub r12, r14
    r12 = t141;

    // 0x18043f123: neg r14
    r14 = t142;

    // 0x18043f12d: imul r12, rax
    r12 = v5343;

    // 0x18043f141: mov r9, r10
    r9 = v5121;

    // 0x18043f144: mov r8, r10
    r8 = v5121;

    // 0x18043f147: xor r8, rsi
    r8 = v5385;

    // 0x18043f14e: mov rcx, r8
    rcx = v5398;

    // 0x18043f155: mov r11, r8
    r11 = v5398;

    // 0x18043f169: mov r10, qword ptr [rbp - 0x38]
    r10 = v3315;

    // 0x18043f19b: mov r8, rcx
    r8 = v5478;

    // 0x18043f1ac: mov rsi, r9
    rsi = v5387;

    // 0x18043f1af: xor rsi, rax
    rsi = v5498;

    // 0x18043f1b6: mov rcx, rsi
    rcx = v5509;

    // 0x18043f1bd: mov rdi, rsi
    rdi = v5509;

    // 0x18043f1d5: mov rax, rdi
    rax = v5549;

    // 0x18043f1d8: sub rax, r13
    rax = t143;

    // 0x18043f1db: sub rax, r15
    rax = t144;

    // 0x18043f1de: sub rax, r12
    rax = t145;

    // 0x18043f1eb: add r9, rax
    r9 = t146;

    // 0x18043f1f2: lea r11, [r12 + r9]
    r11 = v5372;

    // 0x18043f1f6: sub r14, r11
    r14 = t147;

    // 0x18043f203: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3001;

    // 0x18043f20a: mov rbx, r10
    rbx = v5619;

    // 0x18043f20d: xor rbx, rax
    rbx = t148;

    // 0x18043f210: imul rbx, rax
    rbx = t149;

    // 0x18043f214: mov rcx, rbx
    rcx = v5630;

    // 0x18043f217: shr rcx, 0x3c
    rcx = t150;

    // 0x18043f21b: mov r13, rbx
    r13 = v5630;

    // 0x18043f21e: shr r13, 0x20
    r13 = t151;

    // 0x18043f222: shr r13, cl
    r13 = t152;

    // 0x18043f22f: add rdi, r14
    rdi = t153;

    // 0x18043f232: xor r13, rbx
    r13 = t154;

    // 0x18043f235: imul r13, rax
    r13 = t155;

    // 0x18043f243: mov r14, r10
    r14 = v5619;

    // 0x18043f246: xor r14, rbx
    r14 = t156;

    // 0x18043f249: imul r14, rbx
    r14 = t157;

    // 0x18043f24d: mov rcx, r14
    rcx = v5691;

    // 0x18043f250: shr rcx, 0x3c
    rcx = t158;

    // 0x18043f254: mov rdx, r14
    rdx = v5691;

    // 0x18043f257: shr rdx, 0x20
    rdx = t159;

    // 0x18043f25b: shr rdx, cl
    rdx = t160;

    // 0x18043f25e: xor rdx, r14
    rdx = t161;

    // 0x18043f261: imul rdx, rbx
    rdx = t162;

    // 0x18043f265: xor r13, rdx
    r13 = t163;

    // 0x18043f272: xor rbx, r13
    rbx = t164;

    // 0x18043f27f: mov rax, r10
    rax = v5619;

    // 0x18043f282: xor rax, r13
    rax = t165;

    // 0x18043f285: imul rax, r13
    rax = t166;

    // 0x18043f289: mov rcx, rax
    rcx = v5758;

    // 0x18043f28c: shr rcx, 0x3c
    rcx = t167;

    // 0x18043f290: mov r14, rax
    r14 = v5758;

    // 0x18043f293: shr r14, 0x20
    r14 = t168;

    // 0x18043f297: shr r14, cl
    r14 = t169;

    // 0x18043f29a: xor r14, rax
    r14 = t170;

    // 0x18043f29d: imul r14, r13
    r14 = t171;

    // 0x18043f2a1: xor r14, rdx
    r14 = t172;

    // 0x18043f2ae: mov rax, r10
    rax = v5619;

    // 0x18043f2b1: xor rax, rsi
    rax = t173;

    // 0x18043f2b4: imul rax, rsi
    rax = t174;

    // 0x18043f2b8: mov rcx, rax
    rcx = v5816;

    // 0x18043f2bb: shr rcx, 0x3c
    rcx = t175;

    // 0x18043f2bf: mov r13, rax
    r13 = v5816;

    // 0x18043f2c2: shr r13, 0x20
    r13 = t176;

    // 0x18043f2c6: shr r13, cl
    r13 = t177;

    // 0x18043f2d3: xor rcx, r14
    rcx = t178;

    // 0x18043f2d6: or rcx, rbx
    rcx = t179;

    // 0x18043f2d9: xor r13, rax
    r13 = t180;

    // 0x18043f2dc: imul r13, rsi
    r13 = t181;

    // 0x18043f2e0: xor r13, rdx
    r13 = t182;

    // 0x18043f2ed: xor rax, r13
    rax = t183;

    // 0x18043f2f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2867;

    // 0x18043f2f6: mov r8, qword ptr [rbp - 0x58]
    r8 = v3519;

    // 0x18043f304: or rax, rcx
    rax = t184;

    // 0x18043f307: mov rax, qword ptr [rbp - 0x30]
    rax = v3575;

    // 0x18043f30b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3920;

    // 0x18043f31c: sete al
    rax = t185;

    // 0x18043f321: mov r14, rax
    r14 = v5935;

    // 0x18043f32e: mov rsi, r10
    rsi = v5619;

    // 0x18043f331: xor rsi, rax
    rsi = t186;

    // 0x18043f334: imul rsi, rax
    rsi = t187;

    // 0x18043f338: mov rcx, rsi
    rcx = v5955;

    // 0x18043f33b: shr rcx, 0x3c
    rcx = t188;

    // 0x18043f33f: mov r13, rsi
    r13 = v5955;

    // 0x18043f342: shr r13, 0x20
    r13 = t189;

    // 0x18043f346: shr r13, cl
    r13 = t190;

    // 0x18043f349: xor r13, rsi
    r13 = t191;

    // 0x18043f34c: imul r13, rax
    r13 = t192;

    // 0x18043f350: xor r13, rdx
    r13 = t193;

    // 0x18043f353: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4166;

    // 0x18043f35a: sub r13, rcx
    r13 = t194;

    // 0x18043f35d: sub r13, r15
    r13 = t195;

    // 0x18043f360: sub r13, r12
    r13 = t196;

    // 0x18043f363: sub r13, r9
    r13 = v6020;

    // 0x18043f366: sub r13, rdi
    r13 = v6028;

    // 0x18043f373: add rax, r13
    rax = t197;

    // 0x18043f376: add rcx, qword ptr [rbp - 0x60]
    rcx = t198;

    // 0x18043f37a: add rcx, r15
    rcx = t199;

    // 0x18043f37d: add rcx, r11
    rcx = t200;

    // 0x18043f380: add rcx, rdi
    rcx = v6070;

    // 0x18043f383: mov rdx, rcx
    rdx = v6078;

    // 0x18043f390: add rcx, rdx
    rcx = t201;

    // 0x18043f397: add rcx, rax
    rcx = v6090;

    // 0x18043f3ab: sub r10, rax
    r10 = t202;

    // 0x18043f3b8: add rsi, r10
    rsi = t203;

    // 0x18043f3c2: mov dl, byte ptr [rbp - 0x40]
    rdx = t204;

    // 0x18043f3ce: mov edx, dword ptr [rbp - 0x64]
    rdx = t137;

    // 0x18043f3d1: not dl
    rdx = t205;

    // 0x18043f3d3: or dl, dil
    rdx = t205;

    // 0x18043f3dc: and cl, dl
    rcx = t206;

    // 0x18043f3de: or r14, rbx
    r14 = v5901;

    // 0x18043f3ee: movzx ecx, cl
    rcx = t207;

    // 0x18043f3f1: and ecx, 1
    rcx = t208;

    // 0x18043f3f4: mov r9, r14
    r9 = v6192;

    // 0x18043f3fb: mov rax, qword ptr [rbp - 0x38]
    rax = v5478;

    // 0x18043f3ff: or r9, rax
    r9 = v6234;

    // 0x18043f406: or r9, qword ptr [rbp - 0x18]
    r9 = v5359;

    // 0x18043f40a: or rcx, r9
    rcx = t209;

    // 0x18043f411: imul rsi, rcx
    rsi = t210;

    // 0x18043f415: add rdi, rsi
    rdi = t211;

    // 0x18043f41c: or r11, qword ptr [rbp - 0xe8]
    r11 = v2942;

    // 0x18043f427: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3003;

    // 0x18043f42e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5918;

    // 0x18043f432: sub rdx, rcx
    rdx = v6312;

    // 0x18043f435: or r11, r14
    r11 = v6192;

    // 0x18043f438: or r11, rax
    r11 = v6234;

    // 0x18043f43f: add rdx, rcx
    rdx = v6314;

    // 0x18043f442: mov r14, rdx
    r14 = v6342;

    // 0x18043f44a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3212;

    // 0x18043f454: mov r12, rdx
    r12 = v6354;

    // 0x18043f489: or rdx, r13
    rdx = v6431;

    // 0x18043f4bb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3652;

    // 0x18043f4c5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x18043f4cc: mov rax, qword ptr [rbp - 0x10]
    rax = v6102;

    // 0x18043f4de: seta al
    rax = t212;

    // 0x18043f4fb: or rax, rcx
    rax = v6580;

    // 0x18043f4fe: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3029;

    // 0x18043f505: sub rcx, rax
    rcx = v6594;

    // 0x18043f50c: add rcx, rax
    rcx = v6587;

    // 0x18043f514: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4076;

    // 0x18043f51b: mov rax, rdx
    rax = v6627;

    // 0x18043f51e: mov r11, qword ptr [rbp - 0x88]
    r11 = v3042;

    // 0x18043f525: imul rax, r11
    rax = v6631;

    // 0x18043f533: imul rcx, rax
    rcx = t213;

    // 0x18043f541: imul rdi, rax
    rdi = t214;

    // 0x18043f553: add rcx, r11
    rcx = t215;

    // 0x18043f556: mov r10, rcx
    r10 = v6658;

    // 0x18043f563: imul rcx, r11
    rcx = t216;

    // 0x18043f567: add rcx, rdi
    rcx = t217;

    // 0x18043f56a: mov r14, qword ptr [rbp - 0x98]
    r14 = v5274;

    // 0x18043f571: imul rcx, r14
    rcx = t218;

    // 0x18043f575: sub rdi, rcx
    rdi = t219;

    // 0x18043f578: mov r8, rdi
    r8 = v6688;

    // 0x18043f57b: sub r8, r11
    r8 = t220;

    // 0x18043f58b: add r11, r8
    r11 = t221;

    // 0x18043f58e: add rcx, r10
    rcx = t222;

    // 0x18043f591: mov r8, qword ptr [rbp - 0x18]
    r8 = v5359;

    // 0x18043f595: imul r11, r8
    r11 = v6716;

    // 0x18043f599: sub rdi, r11
    rdi = t223;

    // 0x18043f59c: add rcx, r11
    rcx = t224;

    // 0x18043f59f: mov r10, qword ptr [rbp - 0x20]
    r10 = v6236;

    // 0x18043f5a7: add rcx, rdi
    rcx = v6746;

    // 0x18043f5b2: or r15, r9
    r15 = v6254;

    // 0x18043f5b5: or r15, r14
    r15 = t225;

    // 0x18043f5c2: imul rax, r15
    rax = t226;

    // 0x18043f5d0: add rcx, rax
    rcx = t227;

    // 0x18043f5e3: mov rax, qword ptr [rbp - 0xf8]
    rax = v3068;

    // 0x18043f5ea: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3135;

    // 0x18043f5f1: sub rcx, rax
    rcx = t228;

    // 0x18043f5f9: add rcx, rax
    rcx = v6824;

    // 0x18043f604: mov rax, qword ptr [rbp - 0xb0]
    rax = v4666;

    // 0x18043f60b: add eax, dword ptr [rbp - 0xb8]
    rax = t229;

    // 0x18043f611: shl rax, 0x26
    rax = t230;

    // 0x18043f615: add rax, qword ptr [rbp - 0x50]
    rax = t231;

    // 0x18043f619: mov rcx, rax
    rcx = v6877;

    // 0x18043f626: imul rax, rcx
    rax = t232;

    // 0x18043f62a: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3070;

    // 0x18043f631: sub rax, rcx
    rax = t233;

    // 0x18043f634: imul rax, r14
    rax = t234;

    // 0x18043f638: sub rsi, rcx
    rsi = t235;

    // 0x18043f63b: sub rsi, rax
    rsi = t236;

    // 0x18043f63e: imul rsi, r8
    rsi = v6915;

    // 0x18043f642: add rsi, rax
    rsi = t237;

    // 0x18043f645: add rcx, rsi
    rcx = t238;

    // 0x18043f648: neg rsi
    rsi = t239;

    // 0x18043f64f: add rsi, rcx
    rsi = v6935;

    // 0x18043f664: imul rax, qword ptr [rbp - 0x30]
    rax = t240;

    // 0x18043f673: add rcx, rax
    rcx = t241;

    // 0x18043f676: imul rcx, qword ptr [rbp - 0x120]
    rcx = t242;

    // 0x18043f686: mov rcx, rdx
    rcx = v6627;

    // 0x18043f689: or r9, rdx
    r9 = v6254;

    // 0x18043f68c: mov rax, qword ptr [rbp - 0x128]
    rax = v3096;

    // 0x18043f693: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5918;

    // 0x18043f697: sub rax, rdx
    rax = v7014;

    // 0x18043f69a: or r9, r14
    r9 = t243;

    // 0x18043f69d: mov r10, r14
    r10 = v6682;

    // 0x18043f6a0: imul r9, rax
    r9 = t244;

    // 0x18043f6a4: add r9, rdx
    r9 = v7035;

    // 0x18043f6b9: add r9, qword ptr [rbp - 0xf0]
    r9 = t245;

    // 0x18043f6c0: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4050;

    // 0x18043f6c7: imul r9, r13
    r9 = t246;

    // 0x18043f6cb: mov rax, qword ptr [rbp - 0x60]
    rax = v2882;

    // 0x18043f6cf: lea r15, [rax + r9]
    r15 = t247;

    // 0x18043f6dd: sub rsi, r15
    rsi = t248;

    // 0x18043f6e0: imul rsi, rcx
    rsi = v7080;

    // 0x18043f6e4: mov rax, rcx
    rax = v7005;

    // 0x18043f6f1: imul r11, r13
    r11 = t249;

    // 0x18043f6ff: add rdi, r11
    rdi = t250;

    // 0x18043f702: imul rdi, rcx
    rdi = v7102;

    // 0x18043f706: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3109;

    // 0x18043f72d: add rcx, rdx
    rcx = v7114;

    // 0x18043f73e: add rax, r8
    rax = v7128;

    // 0x18043f745: sub r8, rax
    r8 = v7128;

    // 0x18043f748: mov rbx, r8
    rbx = v7158;

    // 0x18043f74b: sub rbx, rdx
    rbx = v7166;

    // 0x18043f74e: add rbx, qword ptr [rbp - 0x78]
    rbx = v3351;

    // 0x18043f752: mov r14, qword ptr [rbp - 0x18]
    r14 = v5359;

    // 0x18043f75a: sub r8, rbx
    r8 = v7158;

    // 0x18043f762: add rax, rcx
    rax = v7132;

    // 0x18043f765: add rax, rbx
    rax = v7186;

    // 0x18043f768: add rax, r8
    rax = v7198;

    // 0x18043f787: add rax, qword ptr [rbp - 0xd0]
    rax = v4116;

    // 0x18043f796: add r9, rsi
    r9 = t251;

    // 0x18043f7a3: sub rax, r9
    rax = t252;

    // 0x18043f7a6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5549;

    // 0x18043f7aa: sub rcx, r9
    rcx = t253;

    // 0x18043f7ad: imul rax, r10
    rax = t254;

    // 0x18043f7b1: sub rcx, rax
    rcx = t255;

    // 0x18043f7b4: mov rdx, rcx
    rdx = v7298;

    // 0x18043f7c1: add rcx, rdx
    rcx = t256;

    // 0x18043f7c4: add rsi, r15
    rsi = t257;

    // 0x18043f7c7: add rsi, rax
    rsi = t258;

    // 0x18043f7d4: add rax, rsi
    rax = t259;

    // 0x18043f7d7: mov r8, qword ptr [rbp - 0x38]
    r8 = v5478;

    // 0x18043f7df: add rax, rcx
    rax = v7336;

    // 0x18043f80a: imul rax, r13
    rax = t260;

    // 0x18043f80e: sub r11, rdi
    r11 = t261;

    // 0x18043f81b: add rcx, r11
    rcx = t262;

    // 0x18043f81e: imul rcx, r10
    rcx = t263;

    // 0x18043f822: sub r11, rcx
    r11 = t264;

    // 0x18043f82f: add rdx, r11
    rdx = t265;

    // 0x18043f832: imul rdx, r14
    rdx = v7428;

    // 0x18043f836: sub r11, rdx
    r11 = t266;

    // 0x18043f843: add rsi, r11
    rsi = t267;

    // 0x18043f84a: sub r11, rsi
    r11 = v7440;

    // 0x18043f857: add r8, r11
    r8 = t268;

    // 0x18043f85f: add rax, qword ptr [rbp - 0x138]
    rax = t269;

    // 0x18043f866: add rax, rdi
    rax = t270;

    // 0x18043f869: add rax, rcx
    rax = t271;

    // 0x18043f86c: add rax, rdx
    rax = t272;

    // 0x18043f86f: add rax, rsi
    rax = v7508;

    // 0x18043f872: add rax, r8
    rax = v7516;

    // 0x18043f87f: add rcx, rax
    rcx = t273;

    // 0x18043f882: add rcx, qword ptr [rbp - 0x10]
    rcx = t274;

    // 0x18043f88d: pop rbp
    rbp = v2057;

    // 0x1803a14f7: mov rsp, r12
    rsp = v6515;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6283;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6350;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6608;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6760;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6809;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6840;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6955;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6990;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7039;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7218;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7247;

    // 0x1801ddadf: mov r15, r8
    r15 = v7582;

    // 0x1801ddae2: mov r14, rdx
    r14 = v7592;

    // 0x1801ddae5: mov rax, rcx
    rax = v7590;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t275;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v4495;

    // 0x1801ddb05: mov rdi, r8
    rdi = v7770;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v7770;

    // 0x1801ddb16: xor rdi, r8
    rdi = v7792;

    // 0x1801ddb1d: xor rdi, r15
    rdi = v7806;

    // 0x1801ddb24: or rsi, rax
    rsi = v7762;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = 0x23e0;

    // 0x1801ddb50: xor rcx, r15
    rcx = v7853;

    // 0x1801ddb53: xor rcx, rax
    rcx = v7855;

    // 0x1801ddb60: imul rax, rdi
    rax = 0x0;

    // 0x1801ddb6b: sub r8, rax
    r8 = v7875;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v7845;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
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
    *(uint8_t*)0x7fff001fee7f = t283;
    *(uint8_t*)0x7fff001fee7e = t284;
    *(uint8_t*)0x7fff001fee7d = t285;
    *(uint8_t*)0x7fff001fee7c = t286;
    *(uint8_t*)0x7fff001fee7b = t287;
    *(uint8_t*)0x7fff001fee7a = t288;
    *(uint8_t*)0x7fff001fee79 = t289;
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
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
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
    *(uint8_t*)0x7fff001feebf = t297;
    *(uint8_t*)0x7fff001feebe = t298;
    *(uint8_t*)0x7fff001feebd = t299;
    *(uint8_t*)0x7fff001feebc = t300;
    *(uint8_t*)0x7fff001feebb = t301;
    *(uint8_t*)0x7fff001feeba = t302;
    *(uint8_t*)0x7fff001feeb9 = t303;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t304;
    *(uint8_t*)0x7fff001feec6 = t305;
    *(uint8_t*)0x7fff001feec5 = t306;
    *(uint8_t*)0x7fff001feec4 = t307;
    *(uint8_t*)0x7fff001feec3 = t308;
    *(uint8_t*)0x7fff001feec2 = t309;
    *(uint8_t*)0x7fff001feec1 = t310;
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
    *(uint8_t*)0x7fff001feee7 = t311;
    *(uint8_t*)0x7fff001feee6 = t312;
    *(uint8_t*)0x7fff001feee5 = t313;
    *(uint8_t*)0x7fff001feee4 = t314;
    *(uint8_t*)0x7fff001feee3 = t315;
    *(uint8_t*)0x7fff001feee2 = t316;
    *(uint8_t*)0x7fff001feee1 = t317;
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
    *(uint8_t*)0x7fff001feeff = t318;
    *(uint8_t*)0x7fff001feefe = t319;
    *(uint8_t*)0x7fff001feefd = t320;
    *(uint8_t*)0x7fff001feefc = t321;
    *(uint8_t*)0x7fff001feefb = t322;
    *(uint8_t*)0x7fff001feefa = t323;
    *(uint8_t*)0x7fff001feef9 = t324;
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
    *(uint8_t*)0x7fff001fef0f = t325;
    *(uint8_t*)0x7fff001fef0e = t326;
    *(uint8_t*)0x7fff001fef0d = t327;
    *(uint8_t*)0x7fff001fef0c = t328;
    *(uint8_t*)0x7fff001fef0b = t329;
    *(uint8_t*)0x7fff001fef0a = t330;
    *(uint8_t*)0x7fff001fef09 = t331;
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
    *(uint8_t*)0x7fff001fef37 = t332;
    *(uint8_t*)0x7fff001fef36 = t333;
    *(uint8_t*)0x7fff001fef35 = t334;
    *(uint8_t*)0x7fff001fef34 = t335;
    *(uint8_t*)0x7fff001fef33 = t336;
    *(uint8_t*)0x7fff001fef32 = t337;
    *(uint8_t*)0x7fff001fef31 = t338;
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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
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
    *(uint8_t*)0x7fff001fef7f = t346;
    *(uint8_t*)0x7fff001fef7e = t347;
    *(uint8_t*)0x7fff001fef7d = t348;
    *(uint8_t*)0x7fff001fef7c = t349;
    *(uint8_t*)0x7fff001fef7b = t350;
    *(uint8_t*)0x7fff001fef7a = t351;
    *(uint8_t*)0x7fff001fef79 = t352;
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
    *(uint8_t*)0x7fff001fefbf = t353;
    *(uint8_t*)0x7fff001fefbe = t354;
    *(uint8_t*)0x7fff001fefbd = t355;
    *(uint8_t*)0x7fff001fefbc = t356;
    *(uint8_t*)0x7fff001fefbb = t357;
    *(uint8_t*)0x7fff001fefba = t358;
    *(uint8_t*)0x7fff001fefb9 = t359;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804052c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18113bff7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18113c005: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18113c01a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18043e8d9: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18043e92e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xf265980aa8ae696c;

    // 0x18043e938: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x18043e940: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x72;
    *(uint8_t*)0x7fff001fedd6 = 0x90;
    *(uint8_t*)0x7fff001fedd5 = 0x68;
    *(uint8_t*)0x7fff001fedd4 = 0xa2;
    *(uint8_t*)0x7fff001fedd3 = 0x3e;
    *(uint8_t*)0x7fff001fedd2 = 0xfb;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v2882;

    // 0x18043e951: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x3f74a10eacb7fe52;

    // 0x18043e958: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2912;

    // 0x18043e969: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x3f74a10eacb7fe51;

    // 0x18043e970: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2942;

    // 0x18043e9a8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t360;
    *(uint8_t*)0x7fff001fed56 = t361;
    *(uint8_t*)0x7fff001fed55 = t362;
    *(uint8_t*)0x7fff001fed54 = t363;
    *(uint8_t*)0x7fff001fed53 = t364;
    *(uint8_t*)0x7fff001fed52 = t365;
    *(uint8_t*)0x7fff001fed51 = t366;
    *(uint64_t*)0x7fff001fed50 = v3003;

    // 0x18043e9b4: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v3016;

    // 0x18043e9c0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t367;
    *(uint8_t*)0x7fff001fed36 = t368;
    *(uint8_t*)0x7fff001fed35 = t369;
    *(uint8_t*)0x7fff001fed34 = t370;
    *(uint8_t*)0x7fff001fed33 = t371;
    *(uint8_t*)0x7fff001fed32 = t372;
    *(uint8_t*)0x7fff001fed31 = t373;
    *(uint64_t*)0x7fff001fed30 = v3029;

    // 0x18043e9cf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t374;
    *(uint8_t*)0x7fff001fedae = t375;
    *(uint8_t*)0x7fff001fedad = t376;
    *(uint8_t*)0x7fff001fedac = t377;
    *(uint8_t*)0x7fff001fedab = t378;
    *(uint8_t*)0x7fff001fedaa = t379;
    *(uint8_t*)0x7fff001feda9 = t380;
    *(uint64_t*)0x7fff001feda8 = v3042;

    // 0x18043e9de: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3055;

    // 0x18043e9f5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t381;
    *(uint8_t*)0x7fff001fed1e = t382;
    *(uint8_t*)0x7fff001fed1d = t383;
    *(uint8_t*)0x7fff001fed1c = t384;
    *(uint8_t*)0x7fff001fed1b = t385;
    *(uint8_t*)0x7fff001fed1a = t386;
    *(uint8_t*)0x7fff001fed19 = t387;
    *(uint64_t*)0x7fff001fed18 = v3070;

    // 0x18043ea04: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t388;
    *(uint8_t*)0x7fff001fed16 = t389;
    *(uint8_t*)0x7fff001fed15 = t390;
    *(uint8_t*)0x7fff001fed14 = t391;
    *(uint8_t*)0x7fff001fed13 = t392;
    *(uint8_t*)0x7fff001fed12 = t393;
    *(uint8_t*)0x7fff001fed11 = t394;
    *(uint64_t*)0x7fff001fed10 = v3083;

    // 0x18043ea13: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t395;
    *(uint8_t*)0x7fff001fed0e = t396;
    *(uint8_t*)0x7fff001fed0d = t397;
    *(uint8_t*)0x7fff001fed0c = t398;
    *(uint8_t*)0x7fff001fed0b = t399;
    *(uint8_t*)0x7fff001fed0a = t400;
    *(uint8_t*)0x7fff001fed09 = t401;
    *(uint64_t*)0x7fff001fed08 = v3096;

    // 0x18043ea22: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3109;

    // 0x18043ea31: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3122;

    // 0x18043ea3d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xbd;
    *(uint8_t*)0x7fff001fed2e = 0x2f;
    *(uint8_t*)0x7fff001fed2d = 0x5e;
    *(uint8_t*)0x7fff001fed2c = 0x85;
    *(uint8_t*)0x7fff001fed2b = 0x49;
    *(uint8_t*)0x7fff001fed2a = 0x1e;
    *(uint8_t*)0x7fff001fed29 = 0xea;
    *(uint64_t*)0x7fff001fed28 = v3135;

    // 0x18043ea4e: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v2993;

    // 0x18043ea8a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3212;

    // 0x18043eae2: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3315;

    // 0x18043eaf2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3351;

    // 0x18043eaf9: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t402;
    *(uint8_t*)0x7fff001fed3e = t403;
    *(uint8_t*)0x7fff001fed3d = t404;
    *(uint8_t*)0x7fff001fed3c = t405;
    *(uint8_t*)0x7fff001fed3b = t406;
    *(uint8_t*)0x7fff001fed3a = t407;
    *(uint8_t*)0x7fff001fed39 = t408;
    *(uint64_t*)0x7fff001fed38 = v3068;

    // 0x18043eb1f: cmp r9, 8
    *(bytes<0>*)<sym> = t409;

    // 0x18043eb23: adc ecx, 0
    *(bytes<0>*)<sym> = t410;

    // 0x18043eb37: cmp r11, rax
    *(bytes<0>*)<sym> = 0x78b67298b8364655;

    // 0x18043eb4a: cmp r11, r9
    *(bytes<0>*)<sym> = 0x78b67298b8364656;

    // 0x18043eb50: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3483;

    // 0x18043eb91: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t411;
    *(uint8_t*)0x7fff001fee06 = t412;
    *(uint8_t*)0x7fff001fee05 = t413;
    *(uint8_t*)0x7fff001fee04 = t414;
    *(uint8_t*)0x7fff001fee03 = t415;
    *(uint8_t*)0x7fff001fee02 = t416;
    *(uint8_t*)0x7fff001fee01 = t417;
    *(uint64_t*)0x7fff001fee00 = v3575;

    // 0x18043eba5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc1;
    *(uint8_t*)0x7fff001fedde = 0x7a;
    *(uint8_t*)0x7fff001feddd = 0x21;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0xe7;
    *(uint8_t*)0x7fff001fedda = 0xbe;
    *(uint8_t*)0x7fff001fedd9 = 0x4c;
    *(uint64_t*)0x7fff001fedd8 = v3519;

    // 0x18043ebc3: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xf2;
    *(uint8_t*)0x7fff001fed6e = 0x93;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0xe9;
    *(uint8_t*)0x7fff001fed6b = 0x2d;
    *(uint8_t*)0x7fff001fed6a = 0x40;
    *(uint8_t*)0x7fff001fed69 = 0x39;
    *(uint64_t*)0x7fff001fed68 = v3652;

    // 0x18043ec6e: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t418;
    *(uint8_t*)0x7fff001fed96 = t419;
    *(uint8_t*)0x7fff001fed95 = t420;
    *(uint8_t*)0x7fff001fed94 = t421;
    *(uint8_t*)0x7fff001fed93 = t422;
    *(uint8_t*)0x7fff001fed92 = t423;
    *(uint8_t*)0x7fff001fed91 = t424;
    *(uint64_t*)0x7fff001fed90 = v3001;

    // 0x18043eca9: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3920;

    // 0x18043ecb0: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t425;
    *(uint8_t*)0x7fff001fed46 = t426;
    *(uint8_t*)0x7fff001fed45 = t427;
    *(uint8_t*)0x7fff001fed44 = t428;
    *(uint8_t*)0x7fff001fed43 = t429;
    *(uint8_t*)0x7fff001fed42 = t430;
    *(uint8_t*)0x7fff001fed41 = t431;
    *(uint64_t*)0x7fff001fed40 = v3935;

    // 0x18043ed02: cmp r10, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x18043ed0d: and ecx, ebx
    *(bytes<0>*)<sym> = t433;

    // 0x18043ed0f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t434;
    *(uint8_t*)0x7fff001fed5e = t435;
    *(uint8_t*)0x7fff001fed5d = t436;
    *(uint8_t*)0x7fff001fed5c = t437;
    *(uint8_t*)0x7fff001fed5b = t438;
    *(uint8_t*)0x7fff001fed5a = t439;
    *(uint8_t*)0x7fff001fed59 = t440;
    *(uint64_t*)0x7fff001fed58 = v4050;

    // 0x18043ed25: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4076;

    // 0x18043edbd: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4116;

    // 0x18043ee4c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t441;
    *(uint8_t*)0x7fff001fee1e = t442;
    *(uint8_t*)0x7fff001fee1d = t443;
    *(uint8_t*)0x7fff001fee1c = t444;
    *(uint8_t*)0x7fff001fee1b = t445;
    *(uint8_t*)0x7fff001fee1a = t446;
    *(uint8_t*)0x7fff001fee19 = t447;
    *(uint64_t*)0x7fff001fee18 = v4400;

    // 0x18043ee56: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18043ee90: cmp rdi, r11
    *(bytes<0>*)<sym> = t448;

    // 0x18043eea4: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4495;

    // 0x18043eeb4: cmp r11, rsi
    *(bytes<0>*)<sym> = t449;

    // 0x18043eed6: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v4570;

    // 0x18043eeda: cmp rsi, r9
    *(bytes<0>*)<sym> = t457;

    // 0x18043eedd: not edi
    *(bytes<0>*)<sym> = t458;

    // 0x18043eedf: sbb ebx, 0
    *(bytes<0>*)<sym> = t459;

    // 0x18043eee2: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t460;
    *(uint8_t*)0x7fff001fed7e = t461;
    *(uint8_t*)0x7fff001fed7d = t462;
    *(uint8_t*)0x7fff001fed7c = t463;
    *(uint8_t*)0x7fff001fed7b = t464;
    *(uint8_t*)0x7fff001fed7a = t465;
    *(uint8_t*)0x7fff001fed79 = t466;
    *(uint64_t*)0x7fff001fed78 = v4600;

    // 0x18043eee9: cmp r8, 1
    *(bytes<0>*)<sym> = t467;

    // 0x18043eeed: lea edx, [rbx + rcx]
    *(bytes<0>*)<sym> = t468;

    // 0x18043eef0: adc edx, -1
    *(bytes<0>*)<sym> = t469;

    // 0x18043eef3: cmp rdi, r8
    *(bytes<0>*)<sym> = t470;

    // 0x18043eef6: adc edx, 0
    *(bytes<0>*)<sym> = t471;

    // 0x18043ef00: add r10d, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x18043ef03: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t473;
    *(uint8_t*)0x7fff001fed86 = t474;
    *(uint8_t*)0x7fff001fed85 = t475;
    *(uint8_t*)0x7fff001fed84 = t476;
    *(uint8_t*)0x7fff001fed83 = t477;
    *(uint8_t*)0x7fff001fed82 = t478;
    *(uint8_t*)0x7fff001fed81 = t479;
    *(uint64_t*)0x7fff001fed80 = v4666;

    // 0x18043ef0c: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t480;

    // 0x18043ef16: shr esi, 0x19
    *(bytes<0>*)<sym> = t481;

    // 0x18043ef19: and esi, 1
    *(bytes<0>*)<sym> = t482;

    // 0x18043ef57: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18043f0d6: movzx esi, sil
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x18043f0da: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = v5260;
    *(uint32_t*)0x7fff001fedcc = v5261;

    // 0x18043f0e0: and eax, esi
    *(bytes<0>*)<sym> = t488;

    // 0x18043f0e2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t489;
    *(uint8_t*)0x7fff001fed9e = t490;
    *(uint8_t*)0x7fff001fed9d = t491;
    *(uint8_t*)0x7fff001fed9c = t492;
    *(uint8_t*)0x7fff001fed9b = t493;
    *(uint8_t*)0x7fff001fed9a = t494;
    *(uint8_t*)0x7fff001fed99 = t495;
    *(uint64_t*)0x7fff001fed98 = v5274;

    // 0x18043f0f9: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1c;

    // 0x18043f108: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t496;
    *(uint8_t*)0x7fff001feda6 = t497;
    *(uint8_t*)0x7fff001feda5 = t498;
    *(uint8_t*)0x7fff001feda4 = t499;
    *(uint8_t*)0x7fff001feda3 = t500;
    *(uint8_t*)0x7fff001feda2 = t501;
    *(uint8_t*)0x7fff001feda1 = t502;
    *(uint64_t*)0x7fff001feda0 = v4166;

    // 0x18043f129: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5359;

    // 0x18043f170: mov byte ptr [rcx + r10], bl
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x18043f18b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2acff3c94d7a6b09;

    // 0x18043f19e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5478;

    // 0x18043f1d1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x4d;
    *(uint8_t*)0x7fff001fedee = 0x55;
    *(uint8_t*)0x7fff001feded = 0xef;
    *(uint8_t*)0x7fff001fedec = 0xf3;
    *(uint8_t*)0x7fff001fedeb = 0x97;
    *(uint8_t*)0x7fff001fedea = 0x98;
    *(uint8_t*)0x7fff001fede9 = 0xc2;
    *(uint64_t*)0x7fff001fede8 = v5549;

    // 0x18043f313: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5918;

    // 0x18043f39a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
    *(uint64_t*)0x7fff001fee20 = v6102;

    // 0x18043f3ee: movzx ecx, cl
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x18043f3f1: and ecx, 1
    *(bytes<0>*)<sym> = t512;

    // 0x18043f3f7: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6192;

    // 0x18043f402: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6236;

    // 0x18043f40d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v6261;

    // 0x18043f464: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043f46c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x18043f48e: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043f4a4: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043f4ae: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x18043f4d0: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t520;
    *(uint8_t*)0x7fff001fee46 = t521;
    *(uint8_t*)0x7fff001fee45 = t522;
    *(uint8_t*)0x7fff001fee44 = t523;
    *(uint8_t*)0x7fff001fee43 = t524;
    *(uint8_t*)0x7fff001fee42 = t525;
    *(uint8_t*)0x7fff001fee41 = t526;
    *(uint64_t*)0x7fff001fee40 = v6517;

    // 0x18043f4d4: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t527;
    *(uint8_t*)0x7fff001fee4e = t528;
    *(uint8_t*)0x7fff001fee4d = t529;
    *(uint8_t*)0x7fff001fee4c = t530;
    *(uint8_t*)0x7fff001fee4b = t531;
    *(uint8_t*)0x7fff001fee4a = t532;
    *(uint8_t*)0x7fff001fee49 = t533;
    *(uint64_t*)0x7fff001fee48 = v6283;

    // 0x18043f4d9: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6350;

    // 0x18043f50f: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6608;

    // 0x18043f5aa: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t534;
    *(uint8_t*)0x7fff001feec6 = t535;
    *(uint8_t*)0x7fff001feec5 = t536;
    *(uint8_t*)0x7fff001feec4 = t537;
    *(uint8_t*)0x7fff001feec3 = t538;
    *(uint8_t*)0x7fff001feec2 = t539;
    *(uint8_t*)0x7fff001feec1 = t540;
    *(uint64_t*)0x7fff001feec0 = v6760;

    // 0x18043f5db: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6809;

    // 0x18043f5fc: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t541;
    *(uint8_t*)0x7fff001feee6 = t542;
    *(uint8_t*)0x7fff001feee5 = t543;
    *(uint8_t*)0x7fff001feee4 = t544;
    *(uint8_t*)0x7fff001feee3 = t545;
    *(uint8_t*)0x7fff001feee2 = t546;
    *(uint8_t*)0x7fff001feee1 = t547;
    *(uint64_t*)0x7fff001feee0 = v6840;

    // 0x18043f60b: add eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t548;

    // 0x18043f652: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t549;
    *(uint8_t*)0x7fff001fef0e = t550;
    *(uint8_t*)0x7fff001fef0d = t551;
    *(uint8_t*)0x7fff001fef0c = t552;
    *(uint8_t*)0x7fff001fef0b = t553;
    *(uint8_t*)0x7fff001fef0a = t554;
    *(uint8_t*)0x7fff001fef09 = t555;
    *(uint64_t*)0x7fff001fef08 = v6955;

    // 0x18043f67e: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v6990;

    // 0x18043f6a7: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t563;
    *(uint8_t*)0x7fff001fef7e = t564;
    *(uint8_t*)0x7fff001fef7d = t565;
    *(uint8_t*)0x7fff001fef7c = t566;
    *(uint8_t*)0x7fff001fef7b = t567;
    *(uint8_t*)0x7fff001fef7a = t568;
    *(uint8_t*)0x7fff001fef79 = t569;
    *(uint64_t*)0x7fff001fef78 = v7039;

    // 0x18043f76b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7218;

    // 0x18043f78e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7247;

    // 0x18043f7e2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t570;
    *(uint8_t*)0x7fff001fefde = t571;
    *(uint8_t*)0x7fff001fefdd = t572;
    *(uint8_t*)0x7fff001fefdc = t573;
    *(uint8_t*)0x7fff001fefdb = t574;
    *(uint8_t*)0x7fff001fefda = t575;
    *(uint8_t*)0x7fff001fefd9 = t576;
    *(uint64_t*)0x7fff001fefd8 = v7350;

    // 0x18043f7f8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7371;

    // 0x1803a14fa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x1803a14ff;

    // 0x1803a1507: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1803a150c;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v7598;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v7602;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v7622;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7612;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t598;
    *(uint8_t*)0x7fff001fefd6 = t599;
    *(uint8_t*)0x7fff001fefd5 = t600;
    *(uint8_t*)0x7fff001fefd4 = t601;
    *(uint8_t*)0x7fff001fefd3 = t602;
    *(uint8_t*)0x7fff001fefd2 = t603;
    *(uint8_t*)0x7fff001fefd1 = t604;
    *(uint64_t*)0x7fff001fefd0 = v7618;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t605;
    *(uint8_t*)0x7fff001fefce = t606;
    *(uint8_t*)0x7fff001fefcd = t607;
    *(uint8_t*)0x7fff001fefcc = t608;
    *(uint8_t*)0x7fff001fefcb = t609;
    *(uint8_t*)0x7fff001fefca = t610;
    *(uint8_t*)0x7fff001fefc9 = t611;
    *(uint64_t*)0x7fff001fefc8 = v7576;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t612;
    *(uint8_t*)0x7fff001fefc6 = t613;
    *(uint8_t*)0x7fff001fefc5 = t614;
    *(uint8_t*)0x7fff001fefc4 = t615;
    *(uint8_t*)0x7fff001fefc3 = t616;
    *(uint8_t*)0x7fff001fefc2 = t617;
    *(uint8_t*)0x7fff001fefc1 = t618;
    *(uint64_t*)0x7fff001fefc0 = v7632;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t619;
    *(uint8_t*)0x7fff001fefbe = t620;
    *(uint8_t*)0x7fff001fefbd = t621;
    *(uint8_t*)0x7fff001fefbc = t622;
    *(uint8_t*)0x7fff001fefbb = t623;
    *(uint8_t*)0x7fff001fefba = t624;
    *(uint8_t*)0x7fff001fefb9 = t625;
    *(uint64_t*)0x7fff001fefb8 = v7610;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t626;
    *(uint8_t*)0x7fff001fef42 = t627;
    *(uint8_t*)0x7fff001fef41 = t628;
    *(uint32_t*)0x7fff001fef40 = t629;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t626;
    *(uint8_t*)0x7fff001fef7e = t627;
    *(uint8_t*)0x7fff001fef7d = t628;
    *(uint8_t*)0x7fff001fef7c = t630;
    *(uint32_t*)0x7fff001fef7c = t629;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa8851602342786c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
