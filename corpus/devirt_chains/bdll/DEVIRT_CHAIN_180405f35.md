# Devirtualized pseudocode — chain bdll_180405f35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180405f35` |
| seed | `0x8b5f6374113217b4` |
| insns_emulated | `1431` |
| expected_insns | `1370` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f0afe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1241 |
| raw mem_writes | 1692 |
| stmts after lifting | 2933 |
| constant-only writes before fold | 1660 |
| constant-only writes after fold  | 1660 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 1179 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x0)
    t2 = (v3729 ^ v3727)
    t3 = (v3731 * v3727)
    t4 = (v3742 >> 0x3c)
    t5 = (v3751 >> 0x20)
    t6 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
    t7 = (v3760 ^ v3738)
    t8 = (v3776 * v3727)
    t9 = (v3789 ^ v3787)
   t10 = (v3791 * v3787)
   t11 = (v3802 >> 0x3c)
   t12 = (v3811 >> 0x20)
   t13 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t14 = (v3820 ^ v3798)
   t15 = (v3827 * v3787)
   t16 = (v3783 ^ v3834)
   t17 = (v3847 ^ v3845)
   t18 = (v3849 * v3845)
   t19 = (v3860 >> 0x3c)
   t20 = (v3869 >> 0x20)
   t21 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t22 = (v3885 ^ v3838)
   t23 = (v3878 ^ v3856)
   t24 = (v3894 * v3845)
   t25 = (v3901 ^ v3834)
   t26 = (v3912 ^ v3905)
   t27 = (v3914 | v3887)
   t28 = concat(extract<63:8>(v3993), ((v3998 == 1) ? 0x1 : 0x0))
   t29 = (v4004 ^ v4002)
   t30 = (v4006 * v4002)
   t31 = (v4017 >> 0x3c)
   t32 = (v4026 >> 0x20)
   t33 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t34 = (v4035 ^ v4013)
   t35 = (v4042 * v4002)
   t36 = (v4049 ^ v3834)
   t37 = concat(0x0, ((v4082 == 1) ? 0x1 : 0x0))
   t38 = (v3334 ^ v4090)
   t39 = (v4092 * v4090)
   t40 = (v4103 >> 0x3c)
   t41 = (v4112 >> 0x20)
   t42 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t43 = (v4121 ^ v4099)
   t44 = (v4148 * v4090)
   t45 = (v4155 ^ v3834)
   t46 = (v4176 + v4168)
   t47 = (v4705 ^ v4701)
   t48 = (v4707 * v4701)
   t49 = (v4718 >> 0x3c)
   t50 = (v4727 >> 0x20)
   t51 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t52 = (v4736 ^ v4714)
   t53 = (v4753 * v4701)
   t54 = (v4766 ^ v4764)
   t55 = (v4768 * v4764)
   t56 = (v4779 >> 0x3c)
   t57 = (v4788 >> 0x20)
   t58 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t59 = (v4797 ^ v4775)
   t60 = (v4804 * v4764)
   t61 = (v4760 ^ v4811)
   t62 = (v4824 ^ v4822)
   t63 = (v4826 * v4822)
   t64 = (v4837 >> 0x3c)
   t65 = (v4846 >> 0x20)
   t66 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t67 = (v4862 ^ v4815)
   t68 = (v4855 ^ v4833)
   t69 = (v4871 * v4822)
   t70 = (v4878 ^ v4811)
   t71 = (v4889 ^ v4882)
   t72 = concat(extract<63:8>(v4882), 0x0)
   t73 = zext<?>(v4900)
   t74 = concat(extract<63:8>(v4901), 0x0)
   t75 = (v4891 | v4864)
   t76 = concat(0x0, ((v4932 == 1) ? 0x1 : 0x0))
   t77 = (v4938 ^ v4936)
   t78 = (v4940 * v4936)
   t79 = (v4951 >> 0x3c)
   t80 = (v4960 >> 0x20)
   t81 = (v4962 >> (zext<64>(extract<7:0>(v4953)) & 0x3f))
   t82 = (v4969 ^ v4947)
   t83 = (v4989 * v4936)
   t84 = (v4996 ^ v4811)
   t85 = concat(0x0, ((v5029 == 1) ? 0x1 : 0x0))
   t86 = (v4703 ^ v5042)
   t87 = (v5044 * v5042)
   t88 = (v5055 >> 0x3c)
   t89 = (v5064 >> 0x20)
   t90 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
   t91 = (v5073 ^ v5051)
   t92 = (v5080 * v5042)
   t93 = (v5087 ^ v4811)
   t94 = (v5148 + v5140)
   t95 = (v4978 - v5219)
   t96 = concat(extract<63:8>(v5051), 0x1)
   t97 = (v5292 + v5219)
   t98 = -(v5219)
   t99 = (v5327 + v5219)
  t100 = zext<?>(v5343)
  t101 = (v5304 - v5344)
  t102 = (v5354 + v5344)
  t103 = (v5341 - v5463)
  t104 = (v5478 + v5470)
  t105 = (v5490 + v5498)
  t106 = -(v5344)
  t107 = (v5542 + v5344)
  t108 = (v5656 + v5648)
  t109 = zext<?>(v5869)
  t110 = zext<?>(v5930)
  t111 = zext<?>(v6051)
  t112 = zext<?>(v6082)
  t113 = zext<?>(v6173)
  t114 = zext<?>(v6264)
  t115 = zext<?>(v6295)
  t116 = zext<?>(v6326)
  t117 = zext<?>(v6387)
  t118 = zext<?>(v6418)
  t119 = zext<?>(v6539)
  t120 = zext<?>(v6630)
  t121 = (v6889 ^ v6887)
  t122 = (v6891 * v6887)
  t123 = (v6902 >> 0x3c)
  t124 = (v6911 >> 0x20)
  t125 = (v6913 >> (zext<64>(extract<7:0>(v6904)) & 0x3f))
  t126 = (v6920 ^ v6898)
  t127 = (v6936 ^ v6934)
  t128 = (v6938 * v6934)
  t129 = (v6949 >> 0x3c)
  t130 = (v6958 >> 0x20)
  t131 = (v6960 >> (zext<64>(extract<7:0>(v6951)) & 0x3f))
  t132 = (v6927 * v6887)
  t133 = (v6967 ^ v6945)
  t134 = (v6978 * v6934)
  t135 = (v6974 ^ v6985)
  t136 = (v6998 ^ v6996)
  t137 = (v7002 * v6996)
  t138 = (v7013 >> 0x3c)
  t139 = (v7022 >> 0x20)
  t140 = (v7024 >> (zext<64>(extract<7:0>(v7015)) & 0x3f))
  t141 = (v7038 + v6989)
  t142 = (v7031 ^ v7009)
  t143 = (v7048 * v6996)
  t144 = (v7055 ^ v6985)
  t145 = (v7066 ^ v7059)
  t146 = (v7077 ^ v7075)
  t147 = (v7090 * v7075)
  t148 = (v7101 >> 0x3c)
  t149 = (v7110 >> 0x20)
  t150 = (v7112 >> (zext<64>(extract<7:0>(v7103)) & 0x3f))
  t151 = (v7119 ^ v7097)
  t152 = (v7126 * v7075)
  t153 = (v7133 ^ v6985)
  t154 = (v7144 ^ v7137)
  t155 = (v7146 | v7068)
  t156 = concat(0x0, ((v7165 == 1) ? 0x1 : 0x0))
  t157 = (v7171 ^ v7169)
  t158 = (v7173 * v7169)
  t159 = (v7184 >> 0x3c)
  t160 = (v7193 >> 0x20)
  t161 = (v7195 >> (zext<64>(extract<7:0>(v7186)) & 0x3f))
  t162 = (v7202 ^ v7180)
  t163 = (v7209 * v7169)
  t164 = (v7216 ^ v6985)
  t165 = concat(0x0, ((v7242 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7484)
  t167 = (v7485 * v7040)
  t168 = (v7324 + v7492)
  t169 = (v7705 ^ v7703)
  t170 = (v7707 * v7703)
  t171 = (v7718 >> 0x3c)
  t172 = (v7727 >> 0x20)
  t173 = (v7729 >> (zext<64>(extract<7:0>(v7720)) & 0x3f))
  t174 = (v7736 ^ v7714)
  t175 = (v7752 * v7703)
  t176 = (v7765 ^ v7763)
  t177 = (v7767 * v7763)
  t178 = (v7778 >> 0x3c)
  t179 = (v7787 >> 0x20)
  t180 = (v7789 >> (zext<64>(extract<7:0>(v7780)) & 0x3f))
  t181 = (v7796 ^ v7774)
  t182 = (v7803 * v7763)
  t183 = (v7759 ^ v7810)
  t184 = (v7823 ^ v7821)
  t185 = (v7825 * v7821)
  t186 = (v7836 >> 0x3c)
  t187 = (v7845 >> 0x20)
  t188 = (v7847 >> (zext<64>(extract<7:0>(v7838)) & 0x3f))
  t189 = (v7861 ^ v7814)
  t190 = (v7854 ^ v7832)
  t191 = (v7870 * v7821)
  t192 = (v7877 ^ v7810)
  t193 = (v7888 ^ v7881)
  t194 = (v7921 - v7492)
  t195 = (v7923 + 0x60566)
  t196 = (v7890 | v7863)
  t197 = concat(extract<63:8>(v7969), ((v7974 == 1) ? 0x1 : 0x0))
  t198 = (v7980 ^ v7978)
  t199 = (v7982 * v7978)
  t200 = (v7993 >> 0x3c)
  t201 = (v8002 >> 0x20)
  t202 = (v8004 >> (zext<64>(extract<7:0>(v7995)) & 0x3f))
  t203 = (v8011 ^ v7989)
  t204 = (v8018 * v7978)
  t205 = concat(0x0, (0x1 & ((v7974 == 1) ? 0x1 : 0x0)))
  t206 = (v8025 ^ v7810)
  t207 = concat(0x0, ((v8058 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v8065)
  t209 = (v7309 ^ v8068)
  t210 = (v8070 * v8068)
  t211 = (v8081 >> 0x3c)
  t212 = (v8090 >> 0x20)
  t213 = (v8092 >> (zext<64>(extract<7:0>(v8083)) & 0x3f))
  t214 = zext<?>(v8106)
  t215 = (v8099 ^ v8077)
  t216 = (v8127 * v8068)
  t217 = (v8134 ^ v7810)
  t218 = (v7931 + v7956)
  t219 = (v8138 - v8145)
  t220 = (v8155 + v8147)
  t221 = (v8157 * v8114)
  t222 = (v8145 + v8374)
  t223 = (v8408 - v8400)
  t224 = (v8622 - v8400)
  t225 = (v8645 + v8637)
  t226 = (v8684 ^ v8680)
  t227 = (v8686 * v8680)
  t228 = (v8697 >> 0x3c)
  t229 = (v8706 >> 0x20)
  t230 = (v8708 >> (zext<64>(extract<7:0>(v8699)) & 0x3f))
  t231 = (v8722 - v8672)
  t232 = (v8715 ^ v8693)
  t233 = (v8732 * v8680)
  t234 = (v8745 ^ v8743)
  t235 = (v8747 * v8743)
  t236 = (v8758 >> 0x3c)
  t237 = (v8767 >> 0x20)
  t238 = (v8769 >> (zext<64>(extract<7:0>(v8760)) & 0x3f))
  t239 = (v8776 ^ v8754)
  t240 = (v8783 * v8743)
  t241 = (v8739 ^ v8790)
  t242 = (v8803 ^ v8801)
  t243 = (v8805 * v8801)
  t244 = (v8816 >> 0x3c)
  t245 = (v8825 >> 0x20)
  t246 = (v8827 >> (zext<64>(extract<7:0>(v8818)) & 0x3f))
  t247 = (v8841 ^ v8794)
  t248 = (v8834 ^ v8812)
  t249 = (v8850 * v8801)
  t250 = (v8857 ^ v8790)
  t251 = (v8868 ^ v8861)
  t252 = concat(extract<63:8>(v8861), 0x0)
  t253 = zext<?>(v8879)
  t254 = concat(extract<63:8>(v8880), 0x0)
  t255 = (v8870 | v8843)
  t256 = concat(0x0, ((v8911 == 1) ? 0x1 : 0x0))
  t257 = (v8917 ^ v8915)
  t258 = (v8919 * v8915)
  t259 = (v8930 >> 0x3c)
  t260 = (v8939 >> 0x20)
  t261 = (v8941 >> (zext<64>(extract<7:0>(v8932)) & 0x3f))
  t262 = (v8948 ^ v8926)
  t263 = (v8968 * v8915)
  t264 = (v8975 ^ v8790)
  t265 = concat(0x0, ((v9008 == 1) ? 0x1 : 0x0))
  t266 = (v8682 ^ v9021)
  t267 = (v9023 * v9021)
  t268 = (v9034 >> 0x3c)
  t269 = (v9043 >> 0x20)
  t270 = (v9045 >> (zext<64>(extract<7:0>(v9036)) & 0x3f))
  t271 = (v9052 ^ v9030)
  t272 = (v9059 * v9021)
  t273 = (v9066 ^ v8790)
  t274 = (v8374 + v7952)
  t275 = (v9070 - v7492)
  t276 = (v9093 - v9077)
  t277 = (v9127 + v9119)
  t278 = (v9077 + v7663)
  t279 = (v9161 + v9153)
  t280 = (v8957 - v9198)
  t281 = concat(extract<63:8>(v9030), 0x1)
  t282 = (v9271 + v9198)
  t283 = (v9296 - v9198)
  t284 = (v9306 + v9198)
  t285 = zext<?>(v9322)
  t286 = (v9283 - v9323)
  t287 = (v9333 + v9323)
  t288 = (v9320 - v9442)
  t289 = (v9457 + v9449)
  t290 = (v9469 + v9477)
  t291 = (v9511 - v9323)
  t292 = (v9521 + v9323)
  t293 = (v9613 - v7492)
  t294 = (v9635 + v9627)
  t295 = (v9651 + v9649)
  t296 = (v9671 + v9669)
  t297 = (v9700 | v7908)
  t298 = (v9718 * v9702)
  t299 = (v9702 * v9724)
  t300 = (v9730 + v9726)
  t301 = (v9754 + v9752)
  t302 = (v9720 + v9649)
  t303 = (v9792 + v9784)
  t304 = (v9794 + v9175)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2247)
  t362 = extract<55:48>(v2247)
  t363 = extract<47:40>(v2247)
  t364 = extract<39:32>(v2247)
  t365 = extract<31:24>(v2247)
  t366 = extract<23:16>(v2247)
  t367 = extract<15:8>(v2247)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v3269)
  t390 = extract<55:48>(v3269)
  t391 = extract<47:40>(v3269)
  t392 = extract<39:32>(v3269)
  t393 = extract<31:24>(v3269)
  t394 = extract<23:16>(v3269)
  t395 = extract<15:8>(v3269)
  t396 = extract<63:56>(v3295)
  t397 = extract<55:48>(v3295)
  t398 = extract<47:40>(v3295)
  t399 = extract<39:32>(v3295)
  t400 = extract<31:24>(v3295)
  t401 = extract<23:16>(v3295)
  t402 = extract<15:8>(v3295)
  t403 = extract<63:56>(v3321)
  t404 = extract<55:48>(v3321)
  t405 = extract<47:40>(v3321)
  t406 = extract<39:32>(v3321)
  t407 = extract<31:24>(v3321)
  t408 = extract<23:16>(v3321)
  t409 = extract<15:8>(v3321)
  t410 = (v4060 - v4067)
  t411 = extract<31:0>(v4898)
  t412 = extract<31:24>(v4978)
  t413 = extract<23:16>(v4978)
  t414 = extract<15:8>(v4978)
  t415 = extract<31:0>(v4978)
  t416 = (v5007 - v5014)
  t417 = extract<63:56>(v5296)
  t418 = extract<55:48>(v5296)
  t419 = extract<47:40>(v5296)
  t420 = extract<39:32>(v5296)
  t421 = extract<31:24>(v5296)
  t422 = extract<23:16>(v5296)
  t423 = extract<15:8>(v5296)
  t424 = extract<31:0>(v5341)
  t425 = extract<63:56>(v5358)
  t426 = extract<55:48>(v5358)
  t427 = extract<47:40>(v5358)
  t428 = extract<39:32>(v5358)
  t429 = extract<31:24>(v5358)
  t430 = extract<23:16>(v5358)
  t431 = extract<15:8>(v5358)
  t432 = extract<63:56>(v5502)
  t433 = extract<55:48>(v5502)
  t434 = extract<47:40>(v5502)
  t435 = extract<39:32>(v5502)
  t436 = extract<31:24>(v5502)
  t437 = extract<23:16>(v5502)
  t438 = extract<15:8>(v5502)
  t439 = extract<63:56>(v5339)
  t440 = extract<55:48>(v5339)
  t441 = extract<47:40>(v5339)
  t442 = extract<39:32>(v5339)
  t443 = extract<31:24>(v5339)
  t444 = extract<23:16>(v5339)
  t445 = extract<15:8>(v5339)
  t446 = extract<63:56>(v5546)
  t447 = extract<55:48>(v5546)
  t448 = extract<47:40>(v5546)
  t449 = extract<39:32>(v5546)
  t450 = extract<31:24>(v5546)
  t451 = extract<23:16>(v5546)
  t452 = extract<15:8>(v5546)
  t453 = concat(v5624, v5625, v5626, v5627, v5628, v5629, v5630, v5631, v5555, v5556, v5557, v5558, v5559, v5560, v5561, v5562)
  t454 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5522, v5523, v5524, v5525, v5526, v5527, v5528, v5529)
  t455 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t456 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t457 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t458 = concat(v5511, v5512, v5513, v5514, v5515, v5516, v5517, v5518, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t459 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t460 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t461 = concat(v5451, v5452, v5453, v5454, v5455, v5456, v5457, v5458, v5367, v5368, v5369, v5370, v5371, v5372, v5373, v5374)
  t462 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t463 = concat(v5307, v5308, v5309, v5310, v5311, v5312, v5313, v5314, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t464 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5273, v5274, v5275, v5276, v5277, v5278, v5279, v5280)
  t465 = extract<63:56>(v5839)
  t466 = extract<55:48>(v5839)
  t467 = extract<47:40>(v5839)
  t468 = extract<39:32>(v5839)
  t469 = extract<31:24>(v5839)
  t470 = extract<23:16>(v5839)
  t471 = extract<15:8>(v5839)
  t472 = extract<63:56>(v7000)
  t473 = extract<55:48>(v7000)
  t474 = extract<47:40>(v7000)
  t475 = extract<39:32>(v7000)
  t476 = extract<31:24>(v7000)
  t477 = extract<23:16>(v7000)
  t478 = extract<15:8>(v7000)
  t479 = (v7220 - v7227)
  t480 = extract<63:56>(v7244)
  t481 = extract<55:48>(v7244)
  t482 = extract<47:40>(v7244)
  t483 = extract<39:32>(v7244)
  t484 = extract<31:24>(v7244)
  t485 = extract<23:16>(v7244)
  t486 = extract<15:8>(v7244)
  t487 = extract<63:56>(v7270)
  t488 = extract<55:48>(v7270)
  t489 = extract<47:40>(v7270)
  t490 = extract<39:32>(v7270)
  t491 = extract<31:24>(v7270)
  t492 = extract<23:16>(v7270)
  t493 = extract<15:8>(v7270)
  t494 = extract<63:56>(v7296)
  t495 = extract<55:48>(v7296)
  t496 = extract<47:40>(v7296)
  t497 = extract<39:32>(v7296)
  t498 = extract<31:24>(v7296)
  t499 = extract<23:16>(v7296)
  t500 = extract<15:8>(v7296)
  t501 = extract<63:56>(v7311)
  t502 = extract<55:48>(v7311)
  t503 = extract<47:40>(v7311)
  t504 = extract<39:32>(v7311)
  t505 = extract<31:24>(v7311)
  t506 = extract<23:16>(v7311)
  t507 = extract<15:8>(v7311)
  t508 = (extract<31:0>(v7337) & extract<31:0>(v7167))
  t509 = extract<63:56>(v7663)
  t510 = extract<55:48>(v7663)
  t511 = extract<47:40>(v7663)
  t512 = extract<39:32>(v7663)
  t513 = extract<31:24>(v7663)
  t514 = extract<23:16>(v7663)
  t515 = extract<15:8>(v7663)
  t516 = extract<63:56>(v7492)
  t517 = extract<55:48>(v7492)
  t518 = extract<47:40>(v7492)
  t519 = extract<39:32>(v7492)
  t520 = extract<31:24>(v7492)
  t521 = extract<23:16>(v7492)
  t522 = extract<15:8>(v7492)
  t523 = extract<63:56>(v7952)
  t524 = extract<55:48>(v7952)
  t525 = extract<47:40>(v7952)
  t526 = extract<39:32>(v7952)
  t527 = extract<31:24>(v7952)
  t528 = extract<23:16>(v7952)
  t529 = extract<15:8>(v7952)
  t530 = (v8036 - v8043)
  t531 = (0x1 & ((v7974 == 1) ? 0x1 : 0x0))
  t532 = zext<?>(v8064)
  t533 = (extract<31:0>(v8062) & v8065)
  t534 = extract<63:56>(v8107)
  t535 = extract<55:48>(v8107)
  t536 = extract<47:40>(v8107)
  t537 = extract<39:32>(v8107)
  t538 = extract<31:24>(v8106)
  t539 = extract<23:16>(v8106)
  t540 = extract<15:8>(v8106)
  t541 = extract<31:0>(v8877)
  t542 = extract<31:24>(v8957)
  t543 = extract<23:16>(v8957)
  t544 = extract<15:8>(v8957)
  t545 = extract<31:0>(v8957)
  t546 = (v8986 - v8993)
  t547 = extract<63:56>(v9175)
  t548 = extract<55:48>(v9175)
  t549 = extract<47:40>(v9175)
  t550 = extract<39:32>(v9175)
  t551 = extract<31:24>(v9175)
  t552 = extract<23:16>(v9175)
  t553 = extract<15:8>(v9175)
  t554 = extract<63:56>(v9275)
  t555 = extract<55:48>(v9275)
  t556 = extract<47:40>(v9275)
  t557 = extract<39:32>(v9275)
  t558 = extract<31:24>(v9275)
  t559 = extract<23:16>(v9275)
  t560 = extract<15:8>(v9275)
  t561 = extract<31:0>(v9320)
  t562 = extract<63:56>(v9337)
  t563 = extract<55:48>(v9337)
  t564 = extract<47:40>(v9337)
  t565 = extract<39:32>(v9337)
  t566 = extract<31:24>(v9337)
  t567 = extract<23:16>(v9337)
  t568 = extract<15:8>(v9337)
  t569 = extract<63:56>(v9481)
  t570 = extract<55:48>(v9481)
  t571 = extract<47:40>(v9481)
  t572 = extract<39:32>(v9481)
  t573 = extract<31:24>(v9481)
  t574 = extract<23:16>(v9481)
  t575 = extract<15:8>(v9481)
  t576 = extract<63:56>(v9318)
  t577 = extract<55:48>(v9318)
  t578 = extract<47:40>(v9318)
  t579 = extract<39:32>(v9318)
  t580 = extract<31:24>(v9318)
  t581 = extract<23:16>(v9318)
  t582 = extract<15:8>(v9318)
  t583 = extract<63:56>(v9525)
  t584 = extract<55:48>(v9525)
  t585 = extract<47:40>(v9525)
  t586 = extract<39:32>(v9525)
  t587 = extract<31:24>(v9525)
  t588 = extract<23:16>(v9525)
  t589 = extract<15:8>(v9525)
  t590 = extract<63:56>(v9681)
  t591 = extract<55:48>(v9681)
  t592 = extract<47:40>(v9681)
  t593 = extract<39:32>(v9681)
  t594 = extract<31:24>(v9681)
  t595 = extract<23:16>(v9681)
  t596 = extract<15:8>(v9681)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021c4f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18132b98f: mov rbp, rsp
    rbp = v2770;

    // 0x18132b999: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18132b9a1: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x18132b9a9: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18132b9cb: seta sil
    rsi = t1;

    // 0x18132ba07: mov rax, r8
    rax = v2864;

    // 0x18132ba1a: imul rcx, rdi
    rcx = v2884;

    // 0x18132ba2e: mov rax, rbx
    rax = v2794;

    // 0x18132ba31: xor rax, rsi
    rax = v2912;

    // 0x18132ba38: mov rcx, rax
    rcx = v2923;

    // 0x18132ba3f: mov r9, rax
    r9 = v2923;

    // 0x18132ba56: mov r11, rbx
    r11 = v2794;

    // 0x18132ba59: xor r11, r10
    r11 = v2959;

    // 0x18132ba60: mov rcx, r11
    rcx = v2970;

    // 0x18132ba67: mov rax, r11
    rax = v2970;

    // 0x18132ba89: mov r11, rbx
    r11 = v2794;

    // 0x18132ba8c: mov r13, rbx
    r13 = v2794;

    // 0x18132ba8f: xor r11, r10
    r11 = v3021;

    // 0x18132ba96: mov rcx, r11
    rcx = v3034;

    // 0x18132ba9d: mov rbx, r11
    rbx = v3034;

    // 0x18132bad5: mov r11, r13
    r11 = v3025;

    // 0x18132badf: xor r11, r10
    r11 = v3100;

    // 0x18132bae6: mov rcx, r11
    rcx = v3122;

    // 0x18132baed: mov rbx, r11
    rbx = v3122;

    // 0x18132bb20: mov r10, r13
    r10 = v3025;

    // 0x18132bb23: xor r10, r9
    r10 = v3194;

    // 0x18132bb2a: mov rcx, r10
    rcx = v3205;

    // 0x18132bb31: mov r11, r10
    r11 = v3205;

    // 0x18132bb55: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18132bb5e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18132bb6a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18132bb88: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18132bb94: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18132bbab: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x18132bbd0: mov rdx, r8
    rdx = v2864;

    // 0x18132bbe3: imul r9, rdi
    r9 = v3385;

    // 0x18132bc0f: mov rdx, r8
    rdx = v2864;

    // 0x18132bc22: imul r10, rdi
    r10 = v3449;

    // 0x18132bc68: mov rcx, r8
    rcx = v2864;

    // 0x18132bc7b: imul rdx, rdi
    rdx = v3541;

    // 0x18132bc92: mov rcx, r8
    rcx = v2864;

    // 0x18132bca5: imul rdx, rdi
    rdx = v3590;

    // 0x18132bcd3: imul rcx, rdi
    rcx = v3648;

    // 0x18132bce1: add r11, r13
    r11 = v3349;

    // 0x18132bcf7: mov r9, r14
    r9 = v2796;

    // 0x18132bd07: mov r11, rax
    r11 = v3334;

    // 0x18132bd0a: xor r11, rdi
    r11 = t2;

    // 0x18132bd0d: imul r11, rdi
    r11 = t3;

    // 0x18132bd11: mov rcx, r11
    rcx = v3738;

    // 0x18132bd14: shr rcx, 0x3c
    rcx = t4;

    // 0x18132bd18: mov r8, r11
    r8 = v3738;

    // 0x18132bd1b: shr r8, 0x20
    r8 = t5;

    // 0x18132bd1f: shr r8, cl
    r8 = t6;

    // 0x18132bd30: xor r8, r11
    r8 = t7;

    // 0x18132bd33: imul r8, rdi
    r8 = t8;

    // 0x18132bd41: mov r11, rax
    r11 = v3334;

    // 0x18132bd44: xor r11, rsi
    r11 = t9;

    // 0x18132bd47: imul r11, rsi
    r11 = t10;

    // 0x18132bd4b: mov rcx, r11
    rcx = v3798;

    // 0x18132bd4e: shr rcx, 0x3c
    rcx = t11;

    // 0x18132bd52: mov rdi, r11
    rdi = v3798;

    // 0x18132bd55: shr rdi, 0x20
    rdi = t12;

    // 0x18132bd59: shr rdi, cl
    rdi = t13;

    // 0x18132bd5c: xor rdi, r11
    rdi = t14;

    // 0x18132bd5f: imul rdi, rsi
    rdi = t15;

    // 0x18132bd63: xor r8, rdi
    r8 = t16;

    // 0x18132bd70: mov r11, rax
    r11 = v3334;

    // 0x18132bd73: xor r11, rsi
    r11 = t17;

    // 0x18132bd76: imul r11, rsi
    r11 = t18;

    // 0x18132bd7a: mov rcx, r11
    rcx = v3856;

    // 0x18132bd7d: shr rcx, 0x3c
    rcx = t19;

    // 0x18132bd81: mov r14, r11
    r14 = v3856;

    // 0x18132bd84: shr r14, 0x20
    r14 = t20;

    // 0x18132bd88: shr r14, cl
    r14 = t21;

    // 0x18132bd95: xor rcx, r8
    rcx = t22;

    // 0x18132bd98: xor r14, r11
    r14 = t23;

    // 0x18132bd9b: imul r14, rsi
    r14 = t24;

    // 0x18132bd9f: xor r14, rdi
    r14 = t25;

    // 0x18132bdac: xor rsi, r14
    rsi = t26;

    // 0x18132bdb2: mov r14, r9
    r14 = v3723;

    // 0x18132bdcd: sub r8, r13
    r8 = v3945;

    // 0x18132bdd0: mov r10, r13
    r10 = v3516;

    // 0x18132bde2: mov r15, r8
    r15 = v3976;

    // 0x18132bde9: or rsi, rcx
    rsi = t27;

    // 0x18132bdec: sete sil
    rsi = t28;

    // 0x18132bdfa: mov r11, rax
    r11 = v3334;

    // 0x18132bdfd: xor r11, r8
    r11 = t29;

    // 0x18132be00: imul r11, r8
    r11 = t30;

    // 0x18132be04: mov rcx, r11
    rcx = v4013;

    // 0x18132be07: shr rcx, 0x3c
    rcx = t31;

    // 0x18132be0b: mov r13, r11
    r13 = v4013;

    // 0x18132be0e: shr r13, 0x20
    r13 = t32;

    // 0x18132be12: shr r13, cl
    r13 = t33;

    // 0x18132be15: xor r13, r11
    r13 = t34;

    // 0x18132be18: imul r13, r8
    r13 = t35;

    // 0x18132be1f: xor r13, rdi
    r13 = t36;

    // 0x18132be31: sete sil
    rsi = t37;

    // 0x18132be35: mov r9, rsi
    r9 = v4084;

    // 0x18132be45: xor rax, rsi
    rax = t38;

    // 0x18132be48: imul rax, rsi
    rax = t39;

    // 0x18132be4c: mov rcx, rax
    rcx = v4099;

    // 0x18132be4f: shr rcx, 0x3c
    rcx = t40;

    // 0x18132be53: mov r8, rax
    r8 = v4099;

    // 0x18132be56: shr r8, 0x20
    r8 = t41;

    // 0x18132be5a: shr r8, cl
    r8 = t42;

    // 0x18132be60: mov r11, r9
    r11 = v4128;

    // 0x18132be67: xor r8, rax
    r8 = t43;

    // 0x18132be6a: imul r8, rsi
    r8 = t44;

    // 0x18132be6e: xor r8, rdi
    r8 = t45;

    // 0x18132be75: sub r8, rax
    r8 = v4159;

    // 0x18132be82: add r10, r8
    r10 = t46;

    // 0x18132be8f: mov r8, r12
    r8 = v3426;

    // 0x18132be92: xor r8, rdx
    r8 = v4186;

    // 0x18132be99: mov rcx, r8
    rcx = v4197;

    // 0x18132bea0: mov rdi, r8
    rdi = v4197;

    // 0x18132beb4: mov r15, r12
    r15 = v3426;

    // 0x18132beb7: xor r15, r13
    r15 = v4226;

    // 0x18132bebe: mov rcx, r15
    rcx = v4237;

    // 0x18132bec5: mov r9, r15
    r9 = v4237;

    // 0x18132beed: mov r15, rcx
    r15 = v4297;

    // 0x18132befe: mov r8, r12
    r8 = v3426;

    // 0x18132bf01: xor r8, rdx
    r8 = v4317;

    // 0x18132bf08: mov rcx, r8
    rcx = v4328;

    // 0x18132bf0f: mov r9, r8
    r9 = v4328;

    // 0x18132bf16: shr r9, cl
    r9 = v4343;

    // 0x18132bf46: add rax, r10
    rax = v4395;

    // 0x18132bf53: sub r11, rax
    r11 = v4429;

    // 0x18132bf61: mov rcx, r15
    rcx = v4304;

    // 0x18132bf74: mov r13, r12
    r13 = v3426;

    // 0x18132bf77: xor r13, r9
    r13 = v4467;

    // 0x18132bf7e: mov rcx, r13
    rcx = v4478;

    // 0x18132bf85: mov r15, r13
    r15 = v4478;

    // 0x18132bfc4: mov rsi, rcx
    rsi = v4570;

    // 0x18132bfd1: xor r12, r9
    r12 = v4574;

    // 0x18132bfd8: mov rcx, r12
    rcx = v4583;

    // 0x18132bfdf: mov r15, r12
    r15 = v4583;

    // 0x18132bffc: sub r15, rax
    r15 = v4643;

    // 0x18132bfff: sub r15, r11
    r15 = v4650;

    // 0x18132c01b: add rax, rcx
    rax = v4680;

    // 0x18132c028: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3321;

    // 0x18132c02c: mov r12, rdi
    r12 = v4703;

    // 0x18132c02f: xor r12, r15
    r12 = t47;

    // 0x18132c032: imul r12, r15
    r12 = t48;

    // 0x18132c036: mov rcx, r12
    rcx = v4714;

    // 0x18132c039: shr rcx, 0x3c
    rcx = t49;

    // 0x18132c03d: mov rdx, r12
    rdx = v4714;

    // 0x18132c040: shr rdx, 0x20
    rdx = t50;

    // 0x18132c044: shr rdx, cl
    rdx = t51;

    // 0x18132c051: sub r9, rax
    r9 = v4743;

    // 0x18132c054: xor rdx, r12
    rdx = t52;

    // 0x18132c057: imul rdx, r15
    rdx = t53;

    // 0x18132c065: mov r12, rdi
    r12 = v4703;

    // 0x18132c068: xor r12, r15
    r12 = t54;

    // 0x18132c06b: imul r12, r15
    r12 = t55;

    // 0x18132c06f: mov rcx, r12
    rcx = v4775;

    // 0x18132c072: shr rcx, 0x3c
    rcx = t56;

    // 0x18132c076: mov rsi, r12
    rsi = v4775;

    // 0x18132c079: shr rsi, 0x20
    rsi = t57;

    // 0x18132c07d: shr rsi, cl
    rsi = t58;

    // 0x18132c080: xor rsi, r12
    rsi = t59;

    // 0x18132c083: imul rsi, r15
    rsi = t60;

    // 0x18132c087: xor rdx, rsi
    rdx = t61;

    // 0x18132c094: mov rax, rdi
    rax = v4703;

    // 0x18132c097: xor rax, r15
    rax = t62;

    // 0x18132c09a: imul rax, r15
    rax = t63;

    // 0x18132c09e: mov rcx, rax
    rcx = v4833;

    // 0x18132c0a1: shr rcx, 0x3c
    rcx = t64;

    // 0x18132c0a5: mov r12, rax
    r12 = v4833;

    // 0x18132c0a8: shr r12, 0x20
    r12 = t65;

    // 0x18132c0ac: shr r12, cl
    r12 = t66;

    // 0x18132c0b9: xor rcx, rdx
    rcx = t67;

    // 0x18132c0bc: xor r12, rax
    r12 = t68;

    // 0x18132c0bf: imul r12, r15
    r12 = t69;

    // 0x18132c0c3: xor r12, rsi
    r12 = t70;

    // 0x18132c0d0: xor rax, r12
    rax = t71;

    // 0x18132c0d3: mov r12b, byte ptr [rbp - 1]
    r12 = t72;

    // 0x18132c0d7: mov edx, r12d
    rdx = t73;

    // 0x18132c0da: and dl, byte ptr [rbp - 0x20]
    rdx = t74;

    // 0x18132c0e8: or rax, rcx
    rax = t75;

    // 0x18132c0eb: sete dl
    rdx = t76;

    // 0x18132c0f8: mov rbx, rdi
    rbx = v4703;

    // 0x18132c0fb: xor rbx, rax
    rbx = t77;

    // 0x18132c0fe: imul rbx, rax
    rbx = t78;

    // 0x18132c102: mov rcx, rbx
    rcx = v4947;

    // 0x18132c105: shr rcx, 0x3c
    rcx = t79;

    // 0x18132c109: mov r15, rbx
    r15 = v4947;

    // 0x18132c10c: shr r15, 0x20
    r15 = t80;

    // 0x18132c110: shr r15, cl
    r15 = t81;

    // 0x18132c11d: mov r14, qword ptr [rbp - 0x80]
    r14 = v3269;

    // 0x18132c121: mov r13, qword ptr [rbp - 0x78]
    r13 = v3668;

    // 0x18132c129: xor r15, rbx
    r15 = t82;

    // 0x18132c12c: imul r15, rax
    r15 = t83;

    // 0x18132c133: xor r15, rsi
    r15 = t84;

    // 0x18132c145: sete bl
    rbx = t85;

    // 0x18132c157: xor rdi, rax
    rdi = t86;

    // 0x18132c15a: imul rdi, rax
    rdi = t87;

    // 0x18132c15e: mov rcx, rdi
    rcx = v5051;

    // 0x18132c161: shr rcx, 0x3c
    rcx = t88;

    // 0x18132c165: mov rdx, rdi
    rdx = v5051;

    // 0x18132c168: shr rdx, 0x20
    rdx = t89;

    // 0x18132c16c: shr rdx, cl
    rdx = t90;

    // 0x18132c16f: xor rdx, rdi
    rdx = t91;

    // 0x18132c172: imul rdx, rax
    rdx = t92;

    // 0x18132c176: xor rdx, rsi
    rdx = t93;

    // 0x18132c179: add r10, qword ptr [rbp - 0x60]
    r10 = v3976;

    // 0x18132c17d: sub rdx, qword ptr [rbp - 0x30]
    rdx = v5091;

    // 0x18132c181: mov rax, rdx
    rax = v5106;

    // 0x18132c184: sub rax, r10
    rax = v5114;

    // 0x18132c187: sub rax, r11
    rax = v5116;

    // 0x18132c18a: sub rax, r8
    rax = v5124;

    // 0x18132c18d: sub rax, r9
    rax = v5132;

    // 0x18132c19a: add rsi, rax
    rsi = t94;

    // 0x18132c19d: add r10, qword ptr [rbp - 0x38]
    r10 = v3687;

    // 0x18132c1a1: add r10, qword ptr [rbp - 0x40]
    r10 = v5158;

    // 0x18132c1a5: add r10, r9
    r10 = v5166;

    // 0x18132c1b9: add rcx, rsi
    rcx = v5184;

    // 0x18132c1bc: mov rax, qword ptr [rbp - 0x48]
    rax = v4552;

    // 0x18132c1c4: mov r15, qword ptr [rbp - 0x20]
    r15 = v3923;

    // 0x18132c1ce: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3295;

    // 0x18132c1d5: sub r14, r9
    r14 = t95;

    // 0x18132c1d8: mov r13, rbx
    r13 = v5035;

    // 0x18132c1db: or r13, qword ptr [rbp - 0x10]
    r13 = v4910;

    // 0x18132c1ea: setne dil
    rdi = t96;

    // 0x18132c1ee: or dil, r8b
    rdi = t96;

    // 0x18132c1f1: and dil, sil
    rdi = t96;

    // 0x18132c1f4: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x18132c203: or rsi, r13
    rsi = v5283;

    // 0x18132c206: imul r14, rsi
    r14 = v5221;

    // 0x18132c20a: add r14, r9
    r14 = t97;

    // 0x18132c20d: mov r8, r9
    r8 = v5219;

    // 0x18132c215: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3025;

    // 0x18132c21c: sub rdi, r9
    rdi = t98;

    // 0x18132c21f: imul rdi, rsi
    rdi = v5319;

    // 0x18132c223: add rdi, r9
    rdi = t99;

    // 0x18132c226: mov r11, rdi
    r11 = v5331;

    // 0x18132c229: mov rax, qword ptr [rbp - 0x28]
    rax = v3321;

    // 0x18132c22d: mov edi, eax
    rdi = t100;

    // 0x18132c22f: sub r8, rdi
    r8 = t101;

    // 0x18132c232: imul r8, rsi
    r8 = v5346;

    // 0x18132c236: add r8, rdi
    r8 = t102;

    // 0x18132c24b: mov r14, r15
    r14 = v5213;

    // 0x18132c251: mov r10, qword ptr [rbp - 0x90]
    r10 = v2792;

    // 0x18132c258: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3308;

    // 0x18132c265: mov r15, r9
    r15 = v5400;

    // 0x18132c285: imul r9, rsi
    r9 = v5412;

    // 0x18132c2a1: sub rax, r8
    rax = t103;

    // 0x18132c2ae: add r9, rax
    r9 = t104;

    // 0x18132c2be: imul r9, rsi
    r9 = v5480;

    // 0x18132c2c2: add r10, r9
    r10 = t105;

    // 0x18132c2d5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3336;

    // 0x18132c2dc: sub r8, rdi
    r8 = t106;

    // 0x18132c2df: imul r8, rsi
    r8 = v5534;

    // 0x18132c2e3: add r8, rdi
    r8 = t107;

    // 0x18132c329: add rdi, r8
    rdi = v5603;

    // 0x18132c33b: sub rsi, qword ptr [rbp - 0x30]
    rsi = v5634;

    // 0x18132c344: sub rdx, rsi
    rdx = v5106;

    // 0x18132c351: add rdi, rdx
    rdi = t108;

    // 0x18132c358: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3282;

    // 0x18132c35f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3687;

    // 0x18132c366: add rdx, rsi
    rdx = v5674;

    // 0x18132c369: mov rsi, rdx
    rsi = v5682;

    // 0x18132c379: add rdx, rdi
    rdx = v5694;

    // 0x18132c384: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4128;

    // 0x18132c388: or rdi, qword ptr [rbp - 0x88]
    rdi = v3932;

    // 0x18132c38f: mov r9, qword ptr [rbp - 0x18]
    r9 = v4614;

    // 0x18132c393: or r9, qword ptr [rbp - 0x68]
    r9 = v4439;

    // 0x18132c3bd: add rsi, rdi
    rsi = v5751;

    // 0x18132c3c4: sub rdi, rsi
    rdi = v5747;

    // 0x18132c3c7: mov r9, rdi
    r9 = v5765;

    // 0x18132c3d4: add rdi, r9
    rdi = v5775;

    // 0x18132c3db: add rdx, r8
    rdx = v5670;

    // 0x18132c3de: add rdx, rsi
    rdx = v5789;

    // 0x18132c3e1: add rdx, rdi
    rdx = v5797;

    // 0x18132c3fb: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5615;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5702;

    // 0x18039059f: mov rsp, r12
    rsp = v5270;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t109;
    zmm0 = t110;
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;
    zmm0 = t120;

    // 0x1803905d6: mov r12, rsp
    r12 = v6653;

    // 0x18132b98f: mov rbp, rsp
    rbp = v6745;

    // 0x18132b9a1: mov rbx, qword ptr [r12 + 0x170]
    rbx = v5339;

    // 0x18132b9a9: mov r14, qword ptr [r12 + 0x198]
    r14 = v6706;

    // 0x18132ba07: mov rax, r8
    rax = v6839;

    // 0x18132ba1a: imul rcx, rdi
    rcx = v6859;

    // 0x18132ba2e: mov rax, rbx
    rax = v6769;

    // 0x18132ba31: xor rax, rsi
    rax = t121;

    // 0x18132ba34: imul rax, rsi
    rax = t122;

    // 0x18132ba38: mov rcx, rax
    rcx = v6898;

    // 0x18132ba3b: shr rcx, 0x3c
    rcx = t123;

    // 0x18132ba3f: mov r9, rax
    r9 = v6898;

    // 0x18132ba42: shr r9, 0x20
    r9 = t124;

    // 0x18132ba46: shr r9, cl
    r9 = t125;

    // 0x18132ba49: xor r9, rax
    r9 = t126;

    // 0x18132ba56: mov r11, rbx
    r11 = v6769;

    // 0x18132ba59: xor r11, r10
    r11 = t127;

    // 0x18132ba5c: imul r11, r10
    r11 = t128;

    // 0x18132ba60: mov rcx, r11
    rcx = v6945;

    // 0x18132ba63: shr rcx, 0x3c
    rcx = t129;

    // 0x18132ba67: mov rax, r11
    rax = v6945;

    // 0x18132ba6a: shr rax, 0x20
    rax = t130;

    // 0x18132ba6e: shr rax, cl
    rax = t131;

    // 0x18132ba71: imul r9, rsi
    r9 = t132;

    // 0x18132ba75: xor rax, r11
    rax = t133;

    // 0x18132ba78: imul rax, r10
    rax = t134;

    // 0x18132ba7c: xor r9, rax
    r9 = t135;

    // 0x18132ba89: mov r11, rbx
    r11 = v6769;

    // 0x18132ba8c: mov r13, rbx
    r13 = v6769;

    // 0x18132ba8f: xor r11, r10
    r11 = t136;

    // 0x18132ba92: imul r11, r10
    r11 = t137;

    // 0x18132ba96: mov rcx, r11
    rcx = v7009;

    // 0x18132ba99: shr rcx, 0x3c
    rcx = t138;

    // 0x18132ba9d: mov rbx, r11
    rbx = v7009;

    // 0x18132baa0: shr rbx, 0x20
    rbx = t139;

    // 0x18132baa4: shr rbx, cl
    rbx = t140;

    // 0x18132bab1: add rsi, r9
    rsi = t141;

    // 0x18132bab4: xor rbx, r11
    rbx = t142;

    // 0x18132bab7: imul rbx, r10
    rbx = t143;

    // 0x18132babb: xor rbx, rax
    rbx = t144;

    // 0x18132bac8: xor r9, rbx
    r9 = t145;

    // 0x18132bad5: mov r11, r13
    r11 = v7000;

    // 0x18132badf: xor r11, r10
    r11 = t146;

    // 0x18132bae2: imul r11, r10
    r11 = t147;

    // 0x18132bae6: mov rcx, r11
    rcx = v7097;

    // 0x18132bae9: shr rcx, 0x3c
    rcx = t148;

    // 0x18132baed: mov rbx, r11
    rbx = v7097;

    // 0x18132baf0: shr rbx, 0x20
    rbx = t149;

    // 0x18132baf4: shr rbx, cl
    rbx = t150;

    // 0x18132baf7: xor rbx, r11
    rbx = t151;

    // 0x18132bafa: imul rbx, r10
    rbx = t152;

    // 0x18132bafe: xor rbx, rax
    rbx = t153;

    // 0x18132bb0b: xor rcx, rbx
    rcx = t154;

    // 0x18132bb10: or rcx, r9
    rcx = t155;

    // 0x18132bb13: sete bl
    rbx = t156;

    // 0x18132bb20: mov r10, r13
    r10 = v7000;

    // 0x18132bb23: xor r10, r9
    r10 = t157;

    // 0x18132bb26: imul r10, r9
    r10 = t158;

    // 0x18132bb2a: mov rcx, r10
    rcx = v7180;

    // 0x18132bb2d: shr rcx, 0x3c
    rcx = t159;

    // 0x18132bb31: mov r11, r10
    r11 = v7180;

    // 0x18132bb34: shr r11, 0x20
    r11 = t160;

    // 0x18132bb38: shr r11, cl
    r11 = t161;

    // 0x18132bb3b: xor r11, r10
    r11 = t162;

    // 0x18132bb3e: imul r11, r9
    r11 = t163;

    // 0x18132bb42: xor r11, rax
    r11 = t164;

    // 0x18132bb55: mov rax, qword ptr [r12 + 0x38]
    rax = v5296;

    // 0x18132bb6a: mov rax, qword ptr [r12 + 0x80]
    rax = v5358;

    // 0x18132bb88: mov rax, qword ptr [r12 + 0xc8]
    rax = v5502;

    // 0x18132bb94: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18132bb9c: mov rcx, qword ptr [r12 + 0x190]
    rcx = v5546;

    // 0x18132bbab: mov r11, qword ptr [r12]
    r11 = v6685;

    // 0x18132bbbf: sete r13b
    r13 = t165;

    // 0x18132bbd0: mov rdx, r8
    rdx = v6839;

    // 0x18132bbe3: imul r9, rdi
    r9 = v7360;

    // 0x18132bc0f: mov rdx, r8
    rdx = v6839;

    // 0x18132bc22: imul r10, rdi
    r10 = v7424;

    // 0x18132bc54: and r13d, ebx
    r13 = t166;

    // 0x18132bc57: imul r13, rsi
    r13 = t167;

    // 0x18132bc68: mov rcx, r8
    rcx = v6839;

    // 0x18132bc7b: imul rdx, rdi
    rdx = v7517;

    // 0x18132bc92: mov rcx, r8
    rcx = v6839;

    // 0x18132bca5: imul rdx, rdi
    rdx = v7566;

    // 0x18132bcd3: imul rcx, rdi
    rcx = v7624;

    // 0x18132bce1: add r11, r13
    r11 = t168;

    // 0x18132bcf7: mov r9, r14
    r9 = v6771;

    // 0x18132bd07: mov r11, rax
    r11 = v7309;

    // 0x18132bd0a: xor r11, rdi
    r11 = t169;

    // 0x18132bd0d: imul r11, rdi
    r11 = t170;

    // 0x18132bd11: mov rcx, r11
    rcx = v7714;

    // 0x18132bd14: shr rcx, 0x3c
    rcx = t171;

    // 0x18132bd18: mov r8, r11
    r8 = v7714;

    // 0x18132bd1b: shr r8, 0x20
    r8 = t172;

    // 0x18132bd1f: shr r8, cl
    r8 = t173;

    // 0x18132bd30: xor r8, r11
    r8 = t174;

    // 0x18132bd33: imul r8, rdi
    r8 = t175;

    // 0x18132bd41: mov r11, rax
    r11 = v7309;

    // 0x18132bd44: xor r11, rsi
    r11 = t176;

    // 0x18132bd47: imul r11, rsi
    r11 = t177;

    // 0x18132bd4b: mov rcx, r11
    rcx = v7774;

    // 0x18132bd4e: shr rcx, 0x3c
    rcx = t178;

    // 0x18132bd52: mov rdi, r11
    rdi = v7774;

    // 0x18132bd55: shr rdi, 0x20
    rdi = t179;

    // 0x18132bd59: shr rdi, cl
    rdi = t180;

    // 0x18132bd5c: xor rdi, r11
    rdi = t181;

    // 0x18132bd5f: imul rdi, rsi
    rdi = t182;

    // 0x18132bd63: xor r8, rdi
    r8 = t183;

    // 0x18132bd70: mov r11, rax
    r11 = v7309;

    // 0x18132bd73: xor r11, rsi
    r11 = t184;

    // 0x18132bd76: imul r11, rsi
    r11 = t185;

    // 0x18132bd7a: mov rcx, r11
    rcx = v7832;

    // 0x18132bd7d: shr rcx, 0x3c
    rcx = t186;

    // 0x18132bd81: mov r14, r11
    r14 = v7832;

    // 0x18132bd84: shr r14, 0x20
    r14 = t187;

    // 0x18132bd88: shr r14, cl
    r14 = t188;

    // 0x18132bd95: xor rcx, r8
    rcx = t189;

    // 0x18132bd98: xor r14, r11
    r14 = t190;

    // 0x18132bd9b: imul r14, rsi
    r14 = t191;

    // 0x18132bd9f: xor r14, rdi
    r14 = t192;

    // 0x18132bdac: xor rsi, r14
    rsi = t193;

    // 0x18132bdb2: mov r14, r9
    r14 = v7699;

    // 0x18132bdcd: sub r8, r13
    r8 = t194;

    // 0x18132bdd0: mov r10, r13
    r10 = v7492;

    // 0x18132bdd7: add r8, 0x60566
    r8 = t195;

    // 0x18132bdde: imul r8, r9
    r8 = v7944;

    // 0x18132bde2: mov r15, r8
    r15 = v7952;

    // 0x18132bde9: or rsi, rcx
    rsi = t196;

    // 0x18132bdec: sete sil
    rsi = t197;

    // 0x18132bdfa: mov r11, rax
    r11 = v7309;

    // 0x18132bdfd: xor r11, r8
    r11 = t198;

    // 0x18132be00: imul r11, r8
    r11 = t199;

    // 0x18132be04: mov rcx, r11
    rcx = v7989;

    // 0x18132be07: shr rcx, 0x3c
    rcx = t200;

    // 0x18132be0b: mov r13, r11
    r13 = v7989;

    // 0x18132be0e: shr r13, 0x20
    r13 = t201;

    // 0x18132be12: shr r13, cl
    r13 = t202;

    // 0x18132be15: xor r13, r11
    r13 = t203;

    // 0x18132be18: imul r13, r8
    r13 = t204;

    // 0x18132be1c: and dl, sil
    rdx = t205;

    // 0x18132be1f: xor r13, rdi
    r13 = t206;

    // 0x18132be31: sete sil
    rsi = t207;

    // 0x18132be35: mov r9, rsi
    r9 = v8060;

    // 0x18132be38: movzx edx, dl
    rdx = t208;

    // 0x18132be45: xor rax, rsi
    rax = t209;

    // 0x18132be48: imul rax, rsi
    rax = t210;

    // 0x18132be4c: mov rcx, rax
    rcx = v8077;

    // 0x18132be4f: shr rcx, 0x3c
    rcx = t211;

    // 0x18132be53: mov r8, rax
    r8 = v8077;

    // 0x18132be56: shr r8, 0x20
    r8 = t212;

    // 0x18132be5a: shr r8, cl
    r8 = t213;

    // 0x18132be5d: and r9d, edx
    r9 = t214;

    // 0x18132be60: mov r11, r9
    r11 = v8107;

    // 0x18132be67: xor r8, rax
    r8 = t215;

    // 0x18132be6a: imul r8, rsi
    r8 = t216;

    // 0x18132be6e: xor r8, rdi
    r8 = t217;

    // 0x18132be71: lea rax, [r10 + r15]
    rax = t218;

    // 0x18132be75: sub r8, rax
    r8 = t219;

    // 0x18132be82: add r10, r8
    r10 = t220;

    // 0x18132be8f: mov r8, r12
    r8 = v7401;

    // 0x18132be92: xor r8, rdx
    r8 = v8165;

    // 0x18132be99: mov rcx, r8
    rcx = v8176;

    // 0x18132bea0: mov rdi, r8
    rdi = v8176;

    // 0x18132beb4: mov r15, r12
    r15 = v7401;

    // 0x18132beb7: xor r15, r13
    r15 = v8205;

    // 0x18132bebe: mov rcx, r15
    rcx = v8216;

    // 0x18132bec5: mov r9, r15
    r9 = v8216;

    // 0x18132beed: mov r15, rcx
    r15 = v8276;

    // 0x18132befe: mov r8, r12
    r8 = v7401;

    // 0x18132bf01: xor r8, rdx
    r8 = v8296;

    // 0x18132bf08: mov rcx, r8
    rcx = v8307;

    // 0x18132bf0f: mov r9, r8
    r9 = v8307;

    // 0x18132bf16: shr r9, cl
    r9 = v8322;

    // 0x18132bf34: imul r10, r11
    r10 = t221;

    // 0x18132bf46: add rax, r10
    rax = t222;

    // 0x18132bf53: sub r11, rax
    r11 = t223;

    // 0x18132bf61: mov rcx, r15
    rcx = v8283;

    // 0x18132bf74: mov r13, r12
    r13 = v7401;

    // 0x18132bf77: xor r13, r9
    r13 = v8446;

    // 0x18132bf7e: mov rcx, r13
    rcx = v8457;

    // 0x18132bf85: mov r15, r13
    r15 = v8457;

    // 0x18132bfc4: mov rsi, rcx
    rsi = v8549;

    // 0x18132bfd1: xor r12, r9
    r12 = v8553;

    // 0x18132bfd8: mov rcx, r12
    rcx = v8562;

    // 0x18132bfdf: mov r15, r12
    r15 = v8562;

    // 0x18132bffc: sub r15, rax
    r15 = t224;

    // 0x18132bfff: sub r15, r11
    r15 = v8629;

    // 0x18132c00c: add r8, r15
    r8 = t225;

    // 0x18132c01b: add rax, rcx
    rax = v8400;

    // 0x18132c028: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7296;

    // 0x18132c02c: mov r12, rdi
    r12 = v8682;

    // 0x18132c02f: xor r12, r15
    r12 = t226;

    // 0x18132c032: imul r12, r15
    r12 = t227;

    // 0x18132c036: mov rcx, r12
    rcx = v8693;

    // 0x18132c039: shr rcx, 0x3c
    rcx = t228;

    // 0x18132c03d: mov rdx, r12
    rdx = v8693;

    // 0x18132c040: shr rdx, 0x20
    rdx = t229;

    // 0x18132c044: shr rdx, cl
    rdx = t230;

    // 0x18132c051: sub r9, rax
    r9 = t231;

    // 0x18132c054: xor rdx, r12
    rdx = t232;

    // 0x18132c057: imul rdx, r15
    rdx = t233;

    // 0x18132c065: mov r12, rdi
    r12 = v8682;

    // 0x18132c068: xor r12, r15
    r12 = t234;

    // 0x18132c06b: imul r12, r15
    r12 = t235;

    // 0x18132c06f: mov rcx, r12
    rcx = v8754;

    // 0x18132c072: shr rcx, 0x3c
    rcx = t236;

    // 0x18132c076: mov rsi, r12
    rsi = v8754;

    // 0x18132c079: shr rsi, 0x20
    rsi = t237;

    // 0x18132c07d: shr rsi, cl
    rsi = t238;

    // 0x18132c080: xor rsi, r12
    rsi = t239;

    // 0x18132c083: imul rsi, r15
    rsi = t240;

    // 0x18132c087: xor rdx, rsi
    rdx = t241;

    // 0x18132c094: mov rax, rdi
    rax = v8682;

    // 0x18132c097: xor rax, r15
    rax = t242;

    // 0x18132c09a: imul rax, r15
    rax = t243;

    // 0x18132c09e: mov rcx, rax
    rcx = v8812;

    // 0x18132c0a1: shr rcx, 0x3c
    rcx = t244;

    // 0x18132c0a5: mov r12, rax
    r12 = v8812;

    // 0x18132c0a8: shr r12, 0x20
    r12 = t245;

    // 0x18132c0ac: shr r12, cl
    r12 = t246;

    // 0x18132c0b9: xor rcx, rdx
    rcx = t247;

    // 0x18132c0bc: xor r12, rax
    r12 = t248;

    // 0x18132c0bf: imul r12, r15
    r12 = t249;

    // 0x18132c0c3: xor r12, rsi
    r12 = t250;

    // 0x18132c0d0: xor rax, r12
    rax = t251;

    // 0x18132c0d3: mov r12b, byte ptr [rbp - 1]
    r12 = t252;

    // 0x18132c0d7: mov edx, r12d
    rdx = t253;

    // 0x18132c0da: and dl, byte ptr [rbp - 0x20]
    rdx = t254;

    // 0x18132c0e8: or rax, rcx
    rax = t255;

    // 0x18132c0eb: sete dl
    rdx = t256;

    // 0x18132c0f8: mov rbx, rdi
    rbx = v8682;

    // 0x18132c0fb: xor rbx, rax
    rbx = t257;

    // 0x18132c0fe: imul rbx, rax
    rbx = t258;

    // 0x18132c102: mov rcx, rbx
    rcx = v8926;

    // 0x18132c105: shr rcx, 0x3c
    rcx = t259;

    // 0x18132c109: mov r15, rbx
    r15 = v8926;

    // 0x18132c10c: shr r15, 0x20
    r15 = t260;

    // 0x18132c110: shr r15, cl
    r15 = t261;

    // 0x18132c11d: mov r14, qword ptr [rbp - 0x80]
    r14 = v7244;

    // 0x18132c121: mov r13, qword ptr [rbp - 0x78]
    r13 = v7644;

    // 0x18132c129: xor r15, rbx
    r15 = t262;

    // 0x18132c12c: imul r15, rax
    r15 = t263;

    // 0x18132c133: xor r15, rsi
    r15 = t264;

    // 0x18132c145: sete bl
    rbx = t265;

    // 0x18132c157: xor rdi, rax
    rdi = t266;

    // 0x18132c15a: imul rdi, rax
    rdi = t267;

    // 0x18132c15e: mov rcx, rdi
    rcx = v9030;

    // 0x18132c161: shr rcx, 0x3c
    rcx = t268;

    // 0x18132c165: mov rdx, rdi
    rdx = v9030;

    // 0x18132c168: shr rdx, 0x20
    rdx = t269;

    // 0x18132c16c: shr rdx, cl
    rdx = t270;

    // 0x18132c16f: xor rdx, rdi
    rdx = t271;

    // 0x18132c172: imul rdx, rax
    rdx = t272;

    // 0x18132c176: xor rdx, rsi
    rdx = t273;

    // 0x18132c179: add r10, qword ptr [rbp - 0x60]
    r10 = t274;

    // 0x18132c17d: sub rdx, qword ptr [rbp - 0x30]
    rdx = t275;

    // 0x18132c181: mov rax, rdx
    rax = v9085;

    // 0x18132c184: sub rax, r10
    rax = t276;

    // 0x18132c187: sub rax, r11
    rax = v9095;

    // 0x18132c18a: sub rax, r8
    rax = v9103;

    // 0x18132c18d: sub rax, r9
    rax = v9111;

    // 0x18132c19a: add rsi, rax
    rsi = t277;

    // 0x18132c19d: add r10, qword ptr [rbp - 0x38]
    r10 = t278;

    // 0x18132c1a1: add r10, qword ptr [rbp - 0x40]
    r10 = v9137;

    // 0x18132c1a5: add r10, r9
    r10 = v9145;

    // 0x18132c1b2: add rcx, r10
    rcx = t279;

    // 0x18132c1b9: add rcx, rsi
    rcx = v9163;

    // 0x18132c1bc: mov rax, qword ptr [rbp - 0x48]
    rax = v8531;

    // 0x18132c1c4: mov r15, qword ptr [rbp - 0x20]
    r15 = v7899;

    // 0x18132c1ce: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7270;

    // 0x18132c1d5: sub r14, r9
    r14 = t280;

    // 0x18132c1d8: mov r13, rbx
    r13 = v9014;

    // 0x18132c1db: or r13, qword ptr [rbp - 0x10]
    r13 = v8889;

    // 0x18132c1ea: setne dil
    rdi = t281;

    // 0x18132c1ee: or dil, r8b
    rdi = t281;

    // 0x18132c1f1: and dil, sil
    rdi = t281;

    // 0x18132c1f4: mov r12, qword ptr [rbp - 0x98]
    r12 = v6662;

    // 0x18132c203: or rsi, r13
    rsi = v9262;

    // 0x18132c206: imul r14, rsi
    r14 = v9200;

    // 0x18132c20a: add r14, r9
    r14 = t282;

    // 0x18132c20d: mov r8, r9
    r8 = v9198;

    // 0x18132c215: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7000;

    // 0x18132c21c: sub rdi, r9
    rdi = t283;

    // 0x18132c21f: imul rdi, rsi
    rdi = v9298;

    // 0x18132c223: add rdi, r9
    rdi = t284;

    // 0x18132c226: mov r11, rdi
    r11 = v9310;

    // 0x18132c229: mov rax, qword ptr [rbp - 0x28]
    rax = v7296;

    // 0x18132c22d: mov edi, eax
    rdi = t285;

    // 0x18132c22f: sub r8, rdi
    r8 = t286;

    // 0x18132c232: imul r8, rsi
    r8 = v9325;

    // 0x18132c236: add r8, rdi
    r8 = t287;

    // 0x18132c24b: mov r14, r15
    r14 = v9192;

    // 0x18132c251: mov r10, qword ptr [rbp - 0x90]
    r10 = v6767;

    // 0x18132c258: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7283;

    // 0x18132c265: mov r15, r9
    r15 = v9379;

    // 0x18132c285: imul r9, rsi
    r9 = v9391;

    // 0x18132c2a1: sub rax, r8
    rax = t288;

    // 0x18132c2ae: add r9, rax
    r9 = t289;

    // 0x18132c2be: imul r9, rsi
    r9 = v9459;

    // 0x18132c2c2: add r10, r9
    r10 = t290;

    // 0x18132c2d5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7311;

    // 0x18132c2dc: sub r8, rdi
    r8 = t291;

    // 0x18132c2df: imul r8, rsi
    r8 = v9513;

    // 0x18132c2e3: add r8, rdi
    r8 = t292;

    // 0x18132c329: add rdi, r8
    rdi = v9582;

    // 0x18132c33b: sub rsi, qword ptr [rbp - 0x30]
    rsi = t293;

    // 0x18132c344: sub rdx, rsi
    rdx = v9085;

    // 0x18132c351: add rdi, rdx
    rdi = t294;

    // 0x18132c358: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7257;

    // 0x18132c35f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7663;

    // 0x18132c363: add rdx, r8
    rdx = t295;

    // 0x18132c366: add rdx, rsi
    rdx = v9653;

    // 0x18132c369: mov rsi, rdx
    rsi = v9661;

    // 0x18132c376: add rdx, rsi
    rdx = t296;

    // 0x18132c379: add rdx, rdi
    rdx = v9673;

    // 0x18132c384: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8107;

    // 0x18132c388: or rdi, qword ptr [rbp - 0x88]
    rdi = t297;

    // 0x18132c38f: mov r9, qword ptr [rbp - 0x18]
    r9 = v8593;

    // 0x18132c393: or r9, qword ptr [rbp - 0x68]
    r9 = v8418;

    // 0x18132c3a1: imul rdx, rdi
    rdx = t298;

    // 0x18132c3af: imul rdi, rsi
    rdi = t299;

    // 0x18132c3bd: add rsi, rdi
    rsi = t300;

    // 0x18132c3c4: sub rdi, rsi
    rdi = v9726;

    // 0x18132c3c7: mov r9, rdi
    r9 = v9744;

    // 0x18132c3d4: add rdi, r9
    rdi = t301;

    // 0x18132c3db: add rdx, r8
    rdx = t302;

    // 0x18132c3de: add rdx, rsi
    rdx = v9768;

    // 0x18132c3e1: add rdx, rdi
    rdx = v9776;

    // 0x18132c3ee: add rax, rdx
    rax = t303;

    // 0x18132c3f1: add rax, rcx
    rax = t304;

    // 0x18132c3fb: pop rbp
    rbp = v5839;

    // 0x1803f0aee: mov rsp, r12
    rsp = v9249;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9275;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9337;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9421;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9481;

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
    rsi = v2058;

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
    rax = v9318;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9525;

    // 0x1803f0afe: ret
    rsp = 0x7fff001ff050;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t312;
    *(uint8_t*)0x7fff001fee7e = t313;
    *(uint8_t*)0x7fff001fee7d = t314;
    *(uint8_t*)0x7fff001fee7c = t315;
    *(uint8_t*)0x7fff001fee7b = t316;
    *(uint8_t*)0x7fff001fee7a = t317;
    *(uint8_t*)0x7fff001fee79 = t318;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t326;
    *(uint8_t*)0x7fff001feebe = t327;
    *(uint8_t*)0x7fff001feebd = t328;
    *(uint8_t*)0x7fff001feebc = t329;
    *(uint8_t*)0x7fff001feebb = t330;
    *(uint8_t*)0x7fff001feeba = t331;
    *(uint8_t*)0x7fff001feeb9 = t332;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t333;
    *(uint8_t*)0x7fff001feec6 = t334;
    *(uint8_t*)0x7fff001feec5 = t335;
    *(uint8_t*)0x7fff001feec4 = t336;
    *(uint8_t*)0x7fff001feec3 = t337;
    *(uint8_t*)0x7fff001feec2 = t338;
    *(uint8_t*)0x7fff001feec1 = t339;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t340;
    *(uint8_t*)0x7fff001feee6 = t341;
    *(uint8_t*)0x7fff001feee5 = t342;
    *(uint8_t*)0x7fff001feee4 = t343;
    *(uint8_t*)0x7fff001feee3 = t344;
    *(uint8_t*)0x7fff001feee2 = t345;
    *(uint8_t*)0x7fff001feee1 = t346;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t347;
    *(uint8_t*)0x7fff001feefe = t348;
    *(uint8_t*)0x7fff001feefd = t349;
    *(uint8_t*)0x7fff001feefc = t350;
    *(uint8_t*)0x7fff001feefb = t351;
    *(uint8_t*)0x7fff001feefa = t352;
    *(uint8_t*)0x7fff001feef9 = t353;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t354;
    *(uint8_t*)0x7fff001fef0e = t355;
    *(uint8_t*)0x7fff001fef0d = t356;
    *(uint8_t*)0x7fff001fef0c = t357;
    *(uint8_t*)0x7fff001fef0b = t358;
    *(uint8_t*)0x7fff001fef0a = t359;
    *(uint8_t*)0x7fff001fef09 = t360;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t375;
    *(uint8_t*)0x7fff001fef7e = t376;
    *(uint8_t*)0x7fff001fef7d = t377;
    *(uint8_t*)0x7fff001fef7c = t378;
    *(uint8_t*)0x7fff001fef7b = t379;
    *(uint8_t*)0x7fff001fef7a = t380;
    *(uint8_t*)0x7fff001fef79 = t381;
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
    *(uint8_t*)0x7fff001fefbf = t382;
    *(uint8_t*)0x7fff001fefbe = t383;
    *(uint8_t*)0x7fff001fefbd = t384;
    *(uint8_t*)0x7fff001fefbc = t385;
    *(uint8_t*)0x7fff001fefbb = t386;
    *(uint8_t*)0x7fff001fefba = t387;
    *(uint8_t*)0x7fff001fefb9 = t388;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180405f4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021c504: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021c515: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18132b98e: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18132b9c8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x349a626ac3bbde8c;

    // 0x18132b9dd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7898bb7171ab9e0c;

    // 0x18132b9ee: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7898bb7171ab9e0b;

    // 0x18132bad8: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3025;

    // 0x18132bb52: cmp r11, rax
    *(bytes<0>*)<sym> = 0x42e78f28db94a419;

    // 0x18132bb5a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t389;
    *(uint8_t*)0x7fff001fedb6 = t390;
    *(uint8_t*)0x7fff001fedb5 = t391;
    *(uint8_t*)0x7fff001fedb4 = t392;
    *(uint8_t*)0x7fff001fedb3 = t393;
    *(uint8_t*)0x7fff001fedb2 = t394;
    *(uint8_t*)0x7fff001fedb1 = t395;
    *(uint64_t*)0x7fff001fedb0 = v3269;

    // 0x18132bb63: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3282;

    // 0x18132bb72: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t396;
    *(uint8_t*)0x7fff001fed96 = t397;
    *(uint8_t*)0x7fff001fed95 = t398;
    *(uint8_t*)0x7fff001fed94 = t399;
    *(uint8_t*)0x7fff001fed93 = t400;
    *(uint8_t*)0x7fff001fed92 = t401;
    *(uint8_t*)0x7fff001fed91 = t402;
    *(uint64_t*)0x7fff001fed90 = v3295;

    // 0x18132bb81: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3308;

    // 0x18132bb90: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v3321;

    // 0x18132bba4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3336;

    // 0x18132bbbc: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18132bbf7: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x18132bc50: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed6f = 0x40;
    *(uint8_t*)0x7fff001fed6e = 0x5d;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0xb4;
    *(uint64_t*)0x7fff001fed68 = v3488;

    // 0x18132bcac: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x18132bcdd: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3668;

    // 0x18132bce4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3687;

    // 0x18132bcf4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc90ed614daa50fc6;

    // 0x18132bdbc: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3932;

    // 0x18132bdd3: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3516;

    // 0x18132bde5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3976;

    // 0x18132be2e: cmp r13, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x18132be63: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4128;

    // 0x18132bef0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4297;

    // 0x18132bf30: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4377;

    // 0x18132bf38: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3923;

    // 0x18132bf59: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4439;

    // 0x18132bfbd: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4552;

    // 0x18132bfee: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4614;

    // 0x18132c017: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4680;

    // 0x18132c0d7: mov edx, r12d
    *(bytes<0>*)<sym> = t411;

    // 0x18132c0e0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4910;

    // 0x18132c125: mov dword ptr [rcx + r13], r14d
    *(uint8_t*)0x7fff001fed6b = t412;
    *(uint8_t*)0x7fff001fed6a = t413;
    *(uint8_t*)0x7fff001fed69 = t414;
    *(uint32_t*)0x7fff001fed68 = t415;

    // 0x18132c142: cmp r15, rax
    *(bytes<0>*)<sym> = t416;

    // 0x18132c1fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v5196;

    // 0x18132c210: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t417;
    *(uint8_t*)0x7fff001fee7e = t418;
    *(uint8_t*)0x7fff001fee7d = t419;
    *(uint8_t*)0x7fff001fee7c = t420;
    *(uint8_t*)0x7fff001fee7b = t421;
    *(uint8_t*)0x7fff001fee7a = t422;
    *(uint8_t*)0x7fff001fee79 = t423;
    *(uint64_t*)0x7fff001fee78 = v5296;

    // 0x18132c22d: mov edi, eax
    *(bytes<0>*)<sym> = t424;

    // 0x18132c239: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t425;
    *(uint8_t*)0x7fff001feec6 = t426;
    *(uint8_t*)0x7fff001feec5 = t427;
    *(uint8_t*)0x7fff001feec4 = t428;
    *(uint8_t*)0x7fff001feec3 = t429;
    *(uint8_t*)0x7fff001feec2 = t430;
    *(uint8_t*)0x7fff001feec1 = t431;
    *(uint64_t*)0x7fff001feec0 = v5358;

    // 0x18132c28c: mov qword ptr [r12 + 0x88], r10
    *(uint64_t*)0x7fff001feec8 = v5442;

    // 0x18132c2c5: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t432;
    *(uint8_t*)0x7fff001fef0e = t433;
    *(uint8_t*)0x7fff001fef0d = t434;
    *(uint8_t*)0x7fff001fef0c = t435;
    *(uint8_t*)0x7fff001fef0b = t436;
    *(uint8_t*)0x7fff001fef0a = t437;
    *(uint8_t*)0x7fff001fef09 = t438;
    *(uint64_t*)0x7fff001fef08 = v5502;

    // 0x18132c2cd: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v5339;

    // 0x18132c2e6: mov qword ptr [r12 + 0x190], r8
    *(uint8_t*)0x7fff001fefd7 = t446;
    *(uint8_t*)0x7fff001fefd6 = t447;
    *(uint8_t*)0x7fff001fefd5 = t448;
    *(uint8_t*)0x7fff001fefd4 = t449;
    *(uint8_t*)0x7fff001fefd3 = t450;
    *(uint8_t*)0x7fff001fefd2 = t451;
    *(uint8_t*)0x7fff001fefd1 = t452;
    *(uint64_t*)0x7fff001fefd0 = v5546;

    // 0x18132c32c: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5615;

    // 0x18132c37c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5702;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5843;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t453;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v5624;
    *(uint8_t*)0x7fff001ff026 = v5625;
    *(uint8_t*)0x7fff001ff025 = v5626;
    *(uint8_t*)0x7fff001ff024 = v5627;
    *(uint8_t*)0x7fff001ff023 = v5628;
    *(uint8_t*)0x7fff001ff022 = v5629;
    *(uint8_t*)0x7fff001ff021 = v5630;
    *(uint8_t*)0x7fff001ff01f = v5555;
    *(uint8_t*)0x7fff001ff01e = v5556;
    *(uint8_t*)0x7fff001ff01d = v5557;
    *(uint8_t*)0x7fff001ff01c = v5558;
    *(uint8_t*)0x7fff001ff01b = v5559;
    *(uint8_t*)0x7fff001ff01a = v5560;
    *(uint8_t*)0x7fff001ff019 = v5561;
    *(uint128_t*)0x7fff001ff018 = v5869;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t454;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2633;
    *(uint8_t*)0x7fff001ff006 = v2634;
    *(uint8_t*)0x7fff001ff005 = v2635;
    *(uint8_t*)0x7fff001ff004 = v2636;
    *(uint8_t*)0x7fff001ff003 = v2637;
    *(uint8_t*)0x7fff001ff002 = v2638;
    *(uint8_t*)0x7fff001ff001 = v2639;
    *(uint8_t*)0x7fff001ff000 = v2640;
    *(uint8_t*)0x7fff001fefff = v5522;
    *(uint8_t*)0x7fff001feffe = v5523;
    *(uint8_t*)0x7fff001feffd = v5524;
    *(uint8_t*)0x7fff001feffc = v5525;
    *(uint8_t*)0x7fff001feffb = v5526;
    *(uint8_t*)0x7fff001feffa = v5527;
    *(uint8_t*)0x7fff001feff9 = v5528;
    *(uint128_t*)0x7fff001feff8 = v5930;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t455;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2554;
    *(uint8_t*)0x7fff001fefc6 = v2555;
    *(uint8_t*)0x7fff001fefc5 = v2556;
    *(uint8_t*)0x7fff001fefc4 = v2557;
    *(uint8_t*)0x7fff001fefc3 = v2558;
    *(uint8_t*)0x7fff001fefc2 = v2559;
    *(uint8_t*)0x7fff001fefc1 = v2560;
    *(uint8_t*)0x7fff001fefbf = v2535;
    *(uint8_t*)0x7fff001fefbe = v2536;
    *(uint8_t*)0x7fff001fefbd = v2537;
    *(uint8_t*)0x7fff001fefbc = v2538;
    *(uint8_t*)0x7fff001fefbb = v2539;
    *(uint8_t*)0x7fff001fefba = v2540;
    *(uint8_t*)0x7fff001fefb9 = v2541;
    *(uint128_t*)0x7fff001fefb8 = v6051;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t456;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2543;
    *(uint8_t*)0x7fff001fefb6 = v2544;
    *(uint8_t*)0x7fff001fefb5 = v2545;
    *(uint8_t*)0x7fff001fefb4 = v2546;
    *(uint8_t*)0x7fff001fefb3 = v2547;
    *(uint8_t*)0x7fff001fefb2 = v2548;
    *(uint8_t*)0x7fff001fefb1 = v2549;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v6082;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t457;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2475;
    *(uint8_t*)0x7fff001fef86 = v2476;
    *(uint8_t*)0x7fff001fef85 = v2477;
    *(uint8_t*)0x7fff001fef84 = v2478;
    *(uint8_t*)0x7fff001fef83 = v2479;
    *(uint8_t*)0x7fff001fef82 = v2480;
    *(uint8_t*)0x7fff001fef81 = v2481;
    *(uint8_t*)0x7fff001fef7f = v2464;
    *(uint8_t*)0x7fff001fef7e = v2465;
    *(uint8_t*)0x7fff001fef7d = v2466;
    *(uint8_t*)0x7fff001fef7c = v2467;
    *(uint8_t*)0x7fff001fef7b = v2468;
    *(uint8_t*)0x7fff001fef7a = v2469;
    *(uint8_t*)0x7fff001fef79 = v2470;
    *(uint128_t*)0x7fff001fef78 = v6173;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t458;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v5511;
    *(uint8_t*)0x7fff001fef56 = v5512;
    *(uint8_t*)0x7fff001fef55 = v5513;
    *(uint8_t*)0x7fff001fef54 = v5514;
    *(uint8_t*)0x7fff001fef53 = v5515;
    *(uint8_t*)0x7fff001fef52 = v5516;
    *(uint8_t*)0x7fff001fef51 = v5517;
    *(uint8_t*)0x7fff001fef4f = v2401;
    *(uint8_t*)0x7fff001fef4e = v2402;
    *(uint8_t*)0x7fff001fef4d = v2403;
    *(uint8_t*)0x7fff001fef4c = v2404;
    *(uint8_t*)0x7fff001fef4b = v2405;
    *(uint8_t*)0x7fff001fef4a = v2406;
    *(uint8_t*)0x7fff001fef49 = v2407;
    *(uint128_t*)0x7fff001fef48 = v6264;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t459;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2376;
    *(uint8_t*)0x7fff001fef46 = v2377;
    *(uint8_t*)0x7fff001fef45 = v2378;
    *(uint8_t*)0x7fff001fef44 = v2379;
    *(uint8_t*)0x7fff001fef43 = v2380;
    *(uint8_t*)0x7fff001fef42 = v2381;
    *(uint8_t*)0x7fff001fef41 = v2382;
    *(uint8_t*)0x7fff001fef3f = v2357;
    *(uint8_t*)0x7fff001fef3e = v2358;
    *(uint8_t*)0x7fff001fef3d = v2359;
    *(uint8_t*)0x7fff001fef3c = v2360;
    *(uint8_t*)0x7fff001fef3b = v2361;
    *(uint8_t*)0x7fff001fef3a = v2362;
    *(uint8_t*)0x7fff001fef39 = v2363;
    *(uint128_t*)0x7fff001fef38 = v6295;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t460;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2365;
    *(uint8_t*)0x7fff001fef36 = v2366;
    *(uint8_t*)0x7fff001fef35 = v2367;
    *(uint8_t*)0x7fff001fef34 = v2368;
    *(uint8_t*)0x7fff001fef33 = v2369;
    *(uint8_t*)0x7fff001fef32 = v2370;
    *(uint8_t*)0x7fff001fef31 = v2371;
    *(uint8_t*)0x7fff001fef2f = v2346;
    *(uint8_t*)0x7fff001fef2e = v2347;
    *(uint8_t*)0x7fff001fef2d = v2348;
    *(uint8_t*)0x7fff001fef2c = v2349;
    *(uint8_t*)0x7fff001fef2b = v2350;
    *(uint8_t*)0x7fff001fef2a = v2351;
    *(uint8_t*)0x7fff001fef29 = v2352;
    *(uint128_t*)0x7fff001fef28 = v6326;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t461;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v5451;
    *(uint8_t*)0x7fff001fef16 = v5452;
    *(uint8_t*)0x7fff001fef15 = v5453;
    *(uint8_t*)0x7fff001fef14 = v5454;
    *(uint8_t*)0x7fff001fef13 = v5455;
    *(uint8_t*)0x7fff001fef12 = v5456;
    *(uint8_t*)0x7fff001fef11 = v5457;
    *(uint8_t*)0x7fff001fef0f = v5367;
    *(uint8_t*)0x7fff001fef0e = v5368;
    *(uint8_t*)0x7fff001fef0d = v5369;
    *(uint8_t*)0x7fff001fef0c = v5370;
    *(uint8_t*)0x7fff001fef0b = v5371;
    *(uint8_t*)0x7fff001fef0a = v5372;
    *(uint8_t*)0x7fff001fef09 = v5373;
    *(uint128_t*)0x7fff001fef08 = v6387;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t462;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2294;
    *(uint8_t*)0x7fff001fef06 = v2295;
    *(uint8_t*)0x7fff001fef05 = v2296;
    *(uint8_t*)0x7fff001fef04 = v2297;
    *(uint8_t*)0x7fff001fef03 = v2298;
    *(uint8_t*)0x7fff001fef02 = v2299;
    *(uint8_t*)0x7fff001fef01 = v2300;
    *(uint8_t*)0x7fff001feeff = v2275;
    *(uint8_t*)0x7fff001feefe = v2276;
    *(uint8_t*)0x7fff001feefd = v2277;
    *(uint8_t*)0x7fff001feefc = v2278;
    *(uint8_t*)0x7fff001feefb = v2279;
    *(uint8_t*)0x7fff001feefa = v2280;
    *(uint8_t*)0x7fff001feef9 = v2281;
    *(uint128_t*)0x7fff001feef8 = v6418;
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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x7f;
    *(uint8_t*)0x7fff001feeda = 0xff;
    *(uint8_t*)0x7fff001feed9 = 0xb6;
    *(uint128_t*)0x7fff001feed8 = 0x17fffb669;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t463;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v5307;
    *(uint8_t*)0x7fff001feec6 = v5308;
    *(uint8_t*)0x7fff001feec5 = v5309;
    *(uint8_t*)0x7fff001feec4 = v5310;
    *(uint8_t*)0x7fff001feec3 = v5311;
    *(uint8_t*)0x7fff001feec2 = v5312;
    *(uint8_t*)0x7fff001feec1 = v5313;
    *(uint8_t*)0x7fff001feebf = v2146;
    *(uint8_t*)0x7fff001feebe = v2147;
    *(uint8_t*)0x7fff001feebd = v2148;
    *(uint8_t*)0x7fff001feebc = v2149;
    *(uint8_t*)0x7fff001feebb = v2150;
    *(uint8_t*)0x7fff001feeba = v2151;
    *(uint8_t*)0x7fff001feeb9 = v2152;
    *(uint128_t*)0x7fff001feeb8 = v6539;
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
    *(uint128_t*)0x7fff001fee98 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t464;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v2075;
    *(uint8_t*)0x7fff001fee96 = v2076;
    *(uint8_t*)0x7fff001fee95 = v2077;
    *(uint8_t*)0x7fff001fee94 = v2078;
    *(uint8_t*)0x7fff001fee93 = v2079;
    *(uint8_t*)0x7fff001fee92 = v2080;
    *(uint8_t*)0x7fff001fee91 = v2081;
    *(uint8_t*)0x7fff001fee8f = v5273;
    *(uint8_t*)0x7fff001fee8e = v5274;
    *(uint8_t*)0x7fff001fee8d = v5275;
    *(uint8_t*)0x7fff001fee8c = v5276;
    *(uint8_t*)0x7fff001fee8b = v5277;
    *(uint8_t*)0x7fff001fee8a = v5278;
    *(uint8_t*)0x7fff001fee89 = v5279;
    *(uint128_t*)0x7fff001fee88 = v6630;

    // 0x1810caee6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee88 = v6685;

    // 0x1810caef7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff020 = v6706;

    // 0x18132b98e: push rbp
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
    *(uint64_t*)0x7fff001fee70 = v5839;

    // 0x18132b9c8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x97f1c80b438c4ca0;

    // 0x18132b9cf: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee6f = 0x0;

    // 0x18132b9dd: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdbf02111f17c0c20;

    // 0x18132b9ee: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdbf02111f17c0c1f;

    // 0x18132b9f4: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee6e = 0x1;

    // 0x18132bad8: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fedc7 = t472;
    *(uint8_t*)0x7fff001fedc6 = t473;
    *(uint8_t*)0x7fff001fedc5 = t474;
    *(uint8_t*)0x7fff001fedc4 = t475;
    *(uint8_t*)0x7fff001fedc3 = t476;
    *(uint8_t*)0x7fff001fedc2 = t477;
    *(uint8_t*)0x7fff001fedc1 = t478;
    *(uint64_t*)0x7fff001fedc0 = v7000;

    // 0x18132bb52: cmp r11, rax
    *(bytes<0>*)<sym> = t479;

    // 0x18132bb5a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedf7 = t480;
    *(uint8_t*)0x7fff001fedf6 = t481;
    *(uint8_t*)0x7fff001fedf5 = t482;
    *(uint8_t*)0x7fff001fedf4 = t483;
    *(uint8_t*)0x7fff001fedf3 = t484;
    *(uint8_t*)0x7fff001fedf2 = t485;
    *(uint8_t*)0x7fff001fedf1 = t486;
    *(uint64_t*)0x7fff001fedf0 = v7244;

    // 0x18132bb63: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v7257;

    // 0x18132bb72: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fedd7 = t487;
    *(uint8_t*)0x7fff001fedd6 = t488;
    *(uint8_t*)0x7fff001fedd5 = t489;
    *(uint8_t*)0x7fff001fedd4 = t490;
    *(uint8_t*)0x7fff001fedd3 = t491;
    *(uint8_t*)0x7fff001fedd2 = t492;
    *(uint8_t*)0x7fff001fedd1 = t493;
    *(uint64_t*)0x7fff001fedd0 = v7270;

    // 0x18132bb81: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7283;

    // 0x18132bb90: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v7296;

    // 0x18132bba4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fedbf = t501;
    *(uint8_t*)0x7fff001fedbe = t502;
    *(uint8_t*)0x7fff001fedbd = t503;
    *(uint8_t*)0x7fff001fedbc = t504;
    *(uint8_t*)0x7fff001fedbb = t505;
    *(uint8_t*)0x7fff001fedba = t506;
    *(uint8_t*)0x7fff001fedb9 = t507;
    *(uint64_t*)0x7fff001fedb8 = v7311;

    // 0x18132bbbc: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee58 = 0x0;

    // 0x18132bbf7: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v6662;

    // 0x18132bc50: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fedaf = 0x91;
    *(uint8_t*)0x7fff001fedae = 0x44;
    *(uint8_t*)0x7fff001fedad = 0x5d;
    *(uint8_t*)0x7fff001fedac = 0x14;
    *(uint64_t*)0x7fff001feda8 = v7463;

    // 0x18132bc54: and r13d, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x18132bcac: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6767;

    // 0x18132bcdd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedff = 0x64;
    *(uint8_t*)0x7fff001fedfe = 0xe0;
    *(uint8_t*)0x7fff001fedfd = 0x82;
    *(uint8_t*)0x7fff001fedfc = 0x7c;
    *(uint8_t*)0x7fff001fedfb = 0xe8;
    *(uint8_t*)0x7fff001fedfa = 0x84;
    *(uint8_t*)0x7fff001fedf9 = 0x49;
    *(uint64_t*)0x7fff001fedf8 = v7644;

    // 0x18132bce4: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fee3f = t509;
    *(uint8_t*)0x7fff001fee3e = t510;
    *(uint8_t*)0x7fff001fee3d = t511;
    *(uint8_t*)0x7fff001fee3c = t512;
    *(uint8_t*)0x7fff001fee3b = t513;
    *(uint8_t*)0x7fff001fee3a = t514;
    *(uint8_t*)0x7fff001fee39 = t515;
    *(uint64_t*)0x7fff001fee38 = v7663;

    // 0x18132bcf4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2c663bb55a757dda;

    // 0x18132bdbc: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7908;

    // 0x18132bdd3: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee47 = t516;
    *(uint8_t*)0x7fff001fee46 = t517;
    *(uint8_t*)0x7fff001fee45 = t518;
    *(uint8_t*)0x7fff001fee44 = t519;
    *(uint8_t*)0x7fff001fee43 = t520;
    *(uint8_t*)0x7fff001fee42 = t521;
    *(uint8_t*)0x7fff001fee41 = t522;
    *(uint64_t*)0x7fff001fee40 = v7492;

    // 0x18132bde5: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fee17 = t523;
    *(uint8_t*)0x7fff001fee16 = t524;
    *(uint8_t*)0x7fff001fee15 = t525;
    *(uint8_t*)0x7fff001fee14 = t526;
    *(uint8_t*)0x7fff001fee13 = t527;
    *(uint8_t*)0x7fff001fee12 = t528;
    *(uint8_t*)0x7fff001fee11 = t529;
    *(uint64_t*)0x7fff001fee10 = v7952;

    // 0x18132be2e: cmp r13, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x18132be38: movzx edx, dl
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x18132be5d: and r9d, edx
    *(bytes<0>*)<sym> = t533;

    // 0x18132be63: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v8107;

    // 0x18132bef0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee1f = 0x4d;
    *(uint8_t*)0x7fff001fee1e = 0xe5;
    *(uint8_t*)0x7fff001fee1d = 0x62;
    *(uint8_t*)0x7fff001fee1c = 0x5e;
    *(uint8_t*)0x7fff001fee1b = 0x69;
    *(uint8_t*)0x7fff001fee1a = 0x25;
    *(uint8_t*)0x7fff001fee19 = 0x9d;
    *(uint64_t*)0x7fff001fee18 = v8276;

    // 0x18132bf30: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee27 = 0xb0;
    *(uint8_t*)0x7fff001fee26 = 0xcd;
    *(uint8_t*)0x7fff001fee25 = 0x5c;
    *(uint8_t*)0x7fff001fee24 = 0xdc;
    *(uint8_t*)0x7fff001fee23 = 0x59;
    *(uint8_t*)0x7fff001fee22 = 0xe1;
    *(uint8_t*)0x7fff001fee21 = 0x47;
    *(uint64_t*)0x7fff001fee20 = v8356;

    // 0x18132bf38: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee57 = 0x91;
    *(uint8_t*)0x7fff001fee56 = 0xb4;
    *(uint8_t*)0x7fff001fee55 = 0x74;
    *(uint8_t*)0x7fff001fee54 = 0xa0;
    *(uint8_t*)0x7fff001fee53 = 0x80;
    *(uint8_t*)0x7fff001fee52 = 0x7b;
    *(uint8_t*)0x7fff001fee51 = 0x79;
    *(uint64_t*)0x7fff001fee50 = v7899;

    // 0x18132bf59: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8418;

    // 0x18132bfbd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fee2f = 0x4e;
    *(uint8_t*)0x7fff001fee2e = 0x7c;
    *(uint8_t*)0x7fff001fee2d = 0x23;
    *(uint8_t*)0x7fff001fee2c = 0xfc;
    *(uint8_t*)0x7fff001fee2b = 0x94;
    *(uint8_t*)0x7fff001fee2a = 0x8f;
    *(uint8_t*)0x7fff001fee29 = 0x2;
    *(uint64_t*)0x7fff001fee28 = v8531;

    // 0x18132bfee: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8593;

    // 0x18132c017: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v8659;

    // 0x18132c0d7: mov edx, r12d
    *(bytes<0>*)<sym> = t541;

    // 0x18132c0e0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8889;

    // 0x18132c125: mov dword ptr [rcx + r13], r14d
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint32_t*)0x7fff001feda8 = t545;

    // 0x18132c142: cmp r15, rax
    *(bytes<0>*)<sym> = t546;

    // 0x18132c1fb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t547;
    *(uint8_t*)0x7fff001fee8e = t548;
    *(uint8_t*)0x7fff001fee8d = t549;
    *(uint8_t*)0x7fff001fee8c = t550;
    *(uint8_t*)0x7fff001fee8b = t551;
    *(uint8_t*)0x7fff001fee8a = t552;
    *(uint8_t*)0x7fff001fee89 = t553;
    *(uint64_t*)0x7fff001fee88 = v9175;

    // 0x18132c210: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001feec7 = t554;
    *(uint8_t*)0x7fff001feec6 = t555;
    *(uint8_t*)0x7fff001feec5 = t556;
    *(uint8_t*)0x7fff001feec4 = t557;
    *(uint8_t*)0x7fff001feec3 = t558;
    *(uint8_t*)0x7fff001feec2 = t559;
    *(uint8_t*)0x7fff001feec1 = t560;
    *(uint64_t*)0x7fff001feec0 = v9275;

    // 0x18132c22d: mov edi, eax
    *(bytes<0>*)<sym> = t561;

    // 0x18132c239: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fef0f = t562;
    *(uint8_t*)0x7fff001fef0e = t563;
    *(uint8_t*)0x7fff001fef0d = t564;
    *(uint8_t*)0x7fff001fef0c = t565;
    *(uint8_t*)0x7fff001fef0b = t566;
    *(uint8_t*)0x7fff001fef0a = t567;
    *(uint8_t*)0x7fff001fef09 = t568;
    *(uint64_t*)0x7fff001fef08 = v9337;

    // 0x18132c28c: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v9421;

    // 0x18132c2c5: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef57 = t569;
    *(uint8_t*)0x7fff001fef56 = t570;
    *(uint8_t*)0x7fff001fef55 = t571;
    *(uint8_t*)0x7fff001fef54 = t572;
    *(uint8_t*)0x7fff001fef53 = t573;
    *(uint8_t*)0x7fff001fef52 = t574;
    *(uint8_t*)0x7fff001fef51 = t575;
    *(uint64_t*)0x7fff001fef50 = v9481;

    // 0x18132c2cd: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefff = t576;
    *(uint8_t*)0x7fff001feffe = t577;
    *(uint8_t*)0x7fff001feffd = t578;
    *(uint8_t*)0x7fff001feffc = t579;
    *(uint8_t*)0x7fff001feffb = t580;
    *(uint8_t*)0x7fff001feffa = t581;
    *(uint8_t*)0x7fff001feff9 = t582;
    *(uint64_t*)0x7fff001feff8 = v9318;

    // 0x18132c2e6: mov qword ptr [r12 + 0x190], r8
    *(uint8_t*)0x7fff001ff01f = t583;
    *(uint8_t*)0x7fff001ff01e = t584;
    *(uint8_t*)0x7fff001ff01d = t585;
    *(uint8_t*)0x7fff001ff01c = t586;
    *(uint8_t*)0x7fff001ff01b = t587;
    *(uint8_t*)0x7fff001ff01a = t588;
    *(uint8_t*)0x7fff001ff019 = t589;
    *(uint64_t*)0x7fff001ff018 = v9525;

    // 0x18132c32c: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001ff027 = 0x88;
    *(uint8_t*)0x7fff001ff026 = 0x19;
    *(uint8_t*)0x7fff001ff025 = 0x55;
    *(uint8_t*)0x7fff001ff024 = 0x60;
    *(uint8_t*)0x7fff001ff023 = 0x7f;
    *(uint8_t*)0x7fff001ff022 = 0xcf;
    *(uint8_t*)0x7fff001ff021 = 0xee;
    *(uint64_t*)0x7fff001ff020 = v9594;

    // 0x18132c37c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff02f = t590;
    *(uint8_t*)0x7fff001ff02e = t591;
    *(uint8_t*)0x7fff001ff02d = t592;
    *(uint8_t*)0x7fff001ff02c = t593;
    *(uint8_t*)0x7fff001ff02b = t594;
    *(uint8_t*)0x7fff001ff02a = t595;
    *(uint8_t*)0x7fff001ff029 = t596;
    *(uint64_t*)0x7fff001ff028 = v9681;

    // 0x1803f0af1: call 0x180390039
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x80;
    *(uint8_t*)0x7fff001fee82 = 0x3f;
    *(uint8_t*)0x7fff001fee81 = 0xa;
    *(uint64_t*)0x7fff001fee80 = 0x1803f0af6;
```
