# Devirtualized pseudocode — chain driver_1403a5cd9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a5cd9` |
| seed | `0x69ec8ffed83edc18` |
| insns_emulated | `1280` |
| expected_insns | `1065` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1162 |
| raw mem_writes | 1385 |
| stmts after lifting | 2547 |
| constant-only writes before fold | 1282 |
| constant-only writes after fold  | 1282 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 812 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2838 + v2792)
    t2 = (v2840 + v2831)
    t3 = (v2848 >> 0x3f)
    t4 = (v2863 >> 0x3f)
    t5 = zext<?>(v2872)
    t6 = concat(extract<63:8>(v2873), (extract<7:0>(v2865) ^ 0xa5))
    t7 = zext<?>(v2882)
    t8 = concat(extract<63:8>(v2883), (extract<7:0>(v2865) ^ extract<7:0>(v2856)))
    t9 = concat(extract<63:8>(v2883), ((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)))
   t10 = concat(extract<63:8>(v2883), (((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856)))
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
   t50 = concat(extract<63:8>(v2883), ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856))))
   t51 = (v3223 | v3172)
   t52 = concat(extract<63:8>(v3234), ((v3239 == 0) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v3234), (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856)))))
   t54 = concat(extract<63:8>(v2865), (extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856))))))
   t55 = concat(extract<63:8>(v2865), ((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0xa5)))
   t56 = concat(extract<63:8>(v2865), (((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0xa5)) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856))))))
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
   t71 = (v4547 >> 0x20)
   t72 = zext<?>(v4558)
   t73 = (v4551 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t74 = (v4561 ^ v4515)
   t75 = (v4568 * v4502)
   t76 = (v4581 ^ v4579)
   t77 = (v4585 * v4579)
   t78 = (v4596 >> 0x3c)
   t79 = (v4605 >> 0x20)
   t80 = zext<?>(v4616)
   t81 = (v4609 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t82 = (v4619 ^ v4592)
   t83 = (v4626 * v4579)
   t84 = (v4633 ^ v4575)
   t85 = (v4644 ^ v4637)
   t86 = (v4655 ^ v4653)
   t87 = (v4659 * v4653)
   t88 = (v4670 >> 0x3c)
   t89 = (v4679 >> 0x20)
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
  t101 = (v4811 >> 0x20)
  t102 = zext<?>(v4822)
  t103 = (v4815 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
  t104 = (v4825 ^ v4798)
  t105 = (v4832 * v4787)
  t106 = concat(0x0, (0x1 & ((v4772 == 1) ? 0x1 : 0x0)))
  t107 = (v4839 ^ v4575)
  t108 = (v4859 ^ v4852)
  t109 = concat(0x0, ((v4873 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4891)
  t111 = (v4896 ^ v4894)
  t112 = (v4898 * v4894)
  t113 = (v4909 >> 0x3c)
  t114 = (v4918 >> 0x20)
  t115 = zext<?>(v4929)
  t116 = (v4922 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t117 = zext<?>(v4939)
  t118 = (v4932 ^ v4905)
  t119 = (v4960 * v4894)
  t120 = (v4967 ^ v4575)
  t121 = (v4971 - v4978)
  t122 = (v4994 + v4986)
  t123 = concat(extract<63:8>(v4905), 0x34)
  t124 = zext<?>(v5032)
  t125 = zext<?>(v5088)
  t126 = zext<?>(v5184)
  t127 = (v4996 * v4947)
  t128 = zext<?>(v5280)
  t129 = (v5214 + v4978)
  t130 = (v5383 - v5355)
  t131 = -(v5417)
  t132 = (v5441 + v5433)
  t133 = (v5455 ^ v5451)
  t134 = (v5457 * v5451)
  t135 = (v5468 >> 0x3c)
  t136 = (v5496 >> 0x20)
  t137 = zext<?>(v5507)
  t138 = (v5500 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
  t139 = (v5510 ^ v5464)
  t140 = (v5526 ^ v5524)
  t141 = (v5530 * v5524)
  t142 = (v5541 >> 0x3c)
  t143 = (v5550 >> 0x20)
  t144 = zext<?>(v5561)
  t145 = (v5554 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t146 = (v5517 * v5451)
  t147 = (v5564 ^ v5537)
  t148 = (v5575 * v5524)
  t149 = (v5582 ^ v5571)
  t150 = (v5595 ^ v5593)
  t151 = (v5597 * v5593)
  t152 = (v5608 >> 0x3c)
  t153 = (v5617 >> 0x20)
  t154 = zext<?>(v5628)
  t155 = (v5621 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
  t156 = (v5638 ^ v5586)
  t157 = (v5631 ^ v5604)
  t158 = (v5647 * v5593)
  t159 = (v5654 ^ v5571)
  t160 = (v5665 ^ v5658)
  t161 = (v5667 | v5640)
  t162 = concat(0x0, ((v5707 == 1) ? 0x1 : 0x0))
  t163 = (v5720 ^ v5718)
  t164 = (v5722 * v5718)
  t165 = (v5733 >> 0x3c)
  t166 = (v5742 >> 0x20)
  t167 = zext<?>(v5753)
  t168 = (v5746 >> (zext<64>(extract<7:0>(v5735)) & 0x3f))
  t169 = (v5756 ^ v5729)
  t170 = (v5763 * v5718)
  t171 = (v5770 ^ v5571)
  t172 = concat(0x0, ((v5789 == 1) ? 0x1 : 0x0))
  t173 = (v5808 ^ v5806)
  t174 = (v5810 * v5806)
  t175 = (v5821 >> 0x3c)
  t176 = (v5830 >> 0x20)
  t177 = zext<?>(v5841)
  t178 = (v5834 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t179 = (v5844 ^ v5817)
  t180 = (v5851 * v5806)
  t181 = (v5858 ^ v5571)
  t182 = (v5880 - v5355)
  t183 = (v5914 + v5906)
  t184 = (v5355 + v4231)
  t185 = (v5956 + v5948)
  t186 = (v6031 - v6033)
  t187 = (v6043 | v4735)
  t188 = (v6035 * v6045)
  t189 = (v6097 + v6052)
  t190 = -(v6099)
  t191 = -(v6123)
  t192 = (v6149 - v6115)
  t193 = (v6180 + v6172)
  t194 = (v6242 - v6249)
  t195 = (v6259 + v6251)
  t196 = (v6261 * v6056)
  t197 = (v6275 - v6249)
  t198 = (v6282 - v6269)
  t199 = (v6298 + v6290)
  t200 = (v6249 + v6312)
  t201 = -(v6312)
  t202 = (v6381 & v6391)
  t203 = (v6409 >> 0x23)
  t204 = zext<?>(v6427)
  t205 = zext<?>(v6443)
  t206 = zext<?>(v6467)
  t207 = (v6468 << 0x23)
  t208 = (v6370 - v6483)
  t209 = (v6527 - v3592)
  t210 = (v6529 - v6006)
  t211 = (v6545 + v6537)
  t212 = (v6579 + v6498)
  t213 = (v6611 | v4767)
  t214 = concat(extract<63:8>(v6428), ((v6618 == 0) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v6428), (((v6618 == 0) ? 0x1 : 0x0) & 0x5a))
  t216 = zext<?>(v6637)
  t217 = (v6649 * v6547)
  t218 = (v6656 + v6023)
  t219 = (v6679 - v6498)
  t220 = (v6689 + v6498)
  t221 = (v6754 - v6747)
  t222 = (v6764 + v6756)
  t223 = concat(extract<63:8>(v6774), ~(v3271))
  t224 = concat(0x0, (0x1 | ~(v3271)))
  t225 = zext<?>(v6788)
  t226 = zext<?>(v6791)
  t227 = zext<?>(v6801)
  t228 = (v6809 * v6766)
  t229 = (v6822 + v6816)
  t230 = zext<?>(v6882)
  t231 = zext<?>(v6897)
  t232 = (v6912 * v6905)
  t233 = (v6918 + v6914)
  t234 = (v6920 * v4348)
  t235 = (v7613 - v7644)
  t236 = (v7646 + v7637)
  t237 = (v7654 * v6045)
  t238 = (v7644 + v7662)
  t239 = -(v7666)
  t240 = (v7700 - v7684)
  t241 = -(v7692)
  t242 = (v7813 + v5862)
  t243 = (v7894 * v4940)
  t244 = (v7884 - v7902)
  t245 = (v7914 + v7906)
  t246 = (v7950 + v7940)
  t247 = (v7984 + v7902)
  t248 = (v8032 + v8024)
  t249 = (v8034 + v7473)
  t250 = (v8216 * v8214)
  t251 = (v8222 >> 0x20)
  t252 = (v8231 >> 0x3c)
  t253 = (v8224 >> (zext<64>(extract<7:0>(v8233)) & 0x3f))
  t254 = (v8240 ^ v8218)
  t255 = (v8247 * v8214)
  t256 = (v8254 ^ v8082)
  t257 = (v8278 * v8258)
  t258 = (v8284 ^ v8082)
  t259 = (v8286 ^ v8280)
  t260 = (v8258 * v8212)
  t261 = (v8304 - v8300)
  t262 = (v8436 * v8434)
  t263 = (v8442 >> 0x20)
  t264 = (v8451 >> 0x3c)
  t265 = (v8444 >> (zext<64>(extract<7:0>(v8453)) & 0x3f))
  t266 = (v8460 ^ v8438)
  t267 = (v8469 * v8434)
  t268 = (v8476 ^ v8432)
  t269 = (v8467 * v8480)
  t270 = -(v8487)
  t271 = zext<?>(v8503)
  t272 = zext<?>(v8510)
  t273 = (v8527 * v8480)
  t274 = -(v8529)
  t275 = (v8545 * v8480)
  t276 = -(v8547)
  t277 = (v8563 * v8480)
  t278 = (v8569 ^ v8432)
  t279 = (v8571 ^ v8565)
  t280 = (v8601 * v8480)
  t281 = (v8607 - v8603)
  t282 = (v8691 * v8689)
  t283 = (v8697 >> 0x20)
  t284 = (v8706 >> 0x3c)
  t285 = (v8699 >> (zext<64>(extract<7:0>(v8708)) & 0x3f))
  t286 = (v8715 ^ v8693)
  t287 = (v8724 * v8689)
  t288 = (v8731 ^ v8685)
  t289 = (v8756 * v8735)
  t290 = -(v8758)
  t291 = (v8774 * v8735)
  t292 = (v8780 ^ v8685)
  t293 = (v8782 ^ v8776)
  t294 = (v8796 * v8735)
  t295 = (v8802 - v8798)
  t296 = (v8868 * v8866)
  t297 = (v8874 >> 0x20)
  t298 = (v8883 >> 0x3c)
  t299 = (v8876 >> (zext<64>(extract<7:0>(v8885)) & 0x3f))
  t300 = (v8892 ^ v8870)
  t301 = (v8899 * v8866)
  t302 = (v8906 ^ v8864)
  t303 = (v8917 * v8910)
  t304 = (v8923 ^ v8919)
  t305 = (v8932 * v8910)
  t306 = (v8938 ^ v8934)
  t307 = (v8947 * v8910)
  t308 = (v8953 ^ v8949)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2056)
  t338 = extract<55:48>(v2056)
  t339 = extract<47:40>(v2056)
  t340 = extract<39:32>(v2056)
  t341 = extract<31:24>(v2056)
  t342 = extract<23:16>(v2056)
  t343 = extract<15:8>(v2056)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2055)
  t359 = extract<55:48>(v2055)
  t360 = extract<47:40>(v2055)
  t361 = extract<39:32>(v2055)
  t362 = extract<31:24>(v2055)
  t363 = extract<23:16>(v2055)
  t364 = extract<15:8>(v2055)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v2403)
  t373 = extract<55:48>(v2403)
  t374 = extract<47:40>(v2403)
  t375 = extract<39:32>(v2403)
  t376 = extract<31:24>(v2403)
  t377 = extract<23:16>(v2403)
  t378 = extract<15:8>(v2403)
  t379 = extract<63:56>(v2059)
  t380 = extract<55:48>(v2059)
  t381 = extract<47:40>(v2059)
  t382 = extract<39:32>(v2059)
  t383 = extract<31:24>(v2059)
  t384 = extract<23:16>(v2059)
  t385 = extract<15:8>(v2059)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<31:0>(v2865)
  t394 = extract<31:0>(v2923)
  t395 = extract<31:0>(v2996)
  t396 = extract<31:0>(v3068)
  t397 = extract<31:0>(v3142)
  t398 = (((extract<7:0>(v2865) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856))))) & (extract<7:0>(v2865) ^ 0xa5)) ^ (((v3239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v2865) ^ extract<7:0>(v2856)) & (extract<7:0>(v2865) ^ 0xa5)) ^ extract<7:0>(v2856)))))
  t399 = zext<?>(v3271)
  t400 = extract<63:56>(v3428)
  t401 = extract<55:48>(v3428)
  t402 = extract<47:40>(v3428)
  t403 = extract<39:32>(v3428)
  t404 = extract<31:24>(v3428)
  t405 = extract<23:16>(v3428)
  t406 = extract<15:8>(v3428)
  t407 = extract<63:56>(v3279)
  t408 = extract<55:48>(v3279)
  t409 = extract<47:40>(v3279)
  t410 = extract<39:32>(v3279)
  t411 = extract<31:24>(v3272)
  t412 = extract<23:16>(v3272)
  t413 = extract<15:8>(v3272)
  t414 = extract<63:56>(v4244)
  t415 = extract<55:48>(v4244)
  t416 = extract<47:40>(v4244)
  t417 = extract<39:32>(v4244)
  t418 = extract<31:24>(v4244)
  t419 = extract<23:16>(v4244)
  t420 = extract<15:8>(v4244)
  t421 = extract<63:56>(v4257)
  t422 = extract<55:48>(v4257)
  t423 = extract<47:40>(v4257)
  t424 = extract<39:32>(v4257)
  t425 = extract<31:24>(v4257)
  t426 = extract<23:16>(v4257)
  t427 = extract<15:8>(v4257)
  t428 = extract<63:56>(v4270)
  t429 = extract<55:48>(v4270)
  t430 = extract<47:40>(v4270)
  t431 = extract<39:32>(v4270)
  t432 = extract<31:24>(v4270)
  t433 = extract<23:16>(v4270)
  t434 = extract<15:8>(v4270)
  t435 = extract<63:56>(v4283)
  t436 = extract<55:48>(v4283)
  t437 = extract<47:40>(v4283)
  t438 = extract<39:32>(v4283)
  t439 = extract<31:24>(v4283)
  t440 = extract<23:16>(v4283)
  t441 = extract<15:8>(v4283)
  t442 = extract<63:56>(v4296)
  t443 = extract<55:48>(v4296)
  t444 = extract<47:40>(v4296)
  t445 = extract<39:32>(v4296)
  t446 = extract<31:24>(v4296)
  t447 = extract<23:16>(v4296)
  t448 = extract<15:8>(v4296)
  t449 = extract<63:56>(v4322)
  t450 = extract<55:48>(v4322)
  t451 = extract<47:40>(v4322)
  t452 = extract<39:32>(v4322)
  t453 = extract<31:24>(v4322)
  t454 = extract<23:16>(v4322)
  t455 = extract<15:8>(v4322)
  t456 = extract<63:56>(v4348)
  t457 = extract<55:48>(v4348)
  t458 = extract<47:40>(v4348)
  t459 = extract<39:32>(v4348)
  t460 = extract<31:24>(v4348)
  t461 = extract<23:16>(v4348)
  t462 = extract<15:8>(v4348)
  t463 = extract<63:56>(v4361)
  t464 = extract<55:48>(v4361)
  t465 = extract<47:40>(v4361)
  t466 = extract<39:32>(v4361)
  t467 = extract<31:24>(v4361)
  t468 = extract<23:16>(v4361)
  t469 = extract<15:8>(v4361)
  t470 = extract<31:0>(v4521)
  t471 = extract<31:0>(v4598)
  t472 = extract<31:0>(v4672)
  t473 = extract<63:56>(v4767)
  t474 = extract<55:48>(v4767)
  t475 = extract<47:40>(v4767)
  t476 = extract<39:32>(v4767)
  t477 = extract<31:24>(v4767)
  t478 = extract<23:16>(v4767)
  t479 = extract<15:8>(v4767)
  t480 = extract<31:0>(v4804)
  t481 = extract<63:56>(v4868)
  t482 = extract<55:48>(v4868)
  t483 = extract<47:40>(v4868)
  t484 = extract<39:32>(v4868)
  t485 = extract<31:24>(v4868)
  t486 = extract<23:16>(v4868)
  t487 = extract<15:8>(v4868)
  t488 = (0x1 & ((v4772 == 1) ? 0x1 : 0x0))
  t489 = zext<?>(v4890)
  t490 = extract<31:0>(v4911)
  t491 = (extract<31:0>(v4888) & v4891)
  t492 = extract<63:56>(v4940)
  t493 = extract<55:48>(v4940)
  t494 = extract<47:40>(v4940)
  t495 = extract<39:32>(v4940)
  t496 = extract<31:24>(v4939)
  t497 = extract<23:16>(v4939)
  t498 = extract<15:8>(v4939)
  t499 = extract<31:0>(v5030)
  t500 = extract<31:0>(v5470)
  t501 = extract<31:0>(v5543)
  t502 = extract<31:0>(v5610)
  t503 = extract<31:0>(v5735)
  t504 = (v5774 - v5781)
  t505 = extract<31:0>(v5823)
  t506 = extract<63:56>(v5862)
  t507 = extract<55:48>(v5862)
  t508 = extract<47:40>(v5862)
  t509 = extract<39:32>(v5862)
  t510 = extract<31:24>(v5862)
  t511 = extract<23:16>(v5862)
  t512 = extract<15:8>(v5862)
  t513 = extract<63:56>(v5983)
  t514 = extract<55:48>(v5983)
  t515 = extract<47:40>(v5983)
  t516 = extract<39:32>(v5983)
  t517 = extract<31:24>(v5983)
  t518 = extract<23:16>(v5983)
  t519 = extract<15:8>(v5983)
  t520 = extract<63:56>(v6045)
  t521 = extract<55:48>(v6045)
  t522 = extract<47:40>(v6045)
  t523 = extract<39:32>(v6045)
  t524 = extract<31:24>(v6045)
  t525 = extract<23:16>(v6045)
  t526 = extract<15:8>(v6045)
  t527 = extract<63:56>(v6221)
  t528 = extract<55:48>(v6221)
  t529 = extract<47:40>(v6221)
  t530 = extract<39:32>(v6221)
  t531 = extract<31:24>(v6221)
  t532 = extract<23:16>(v6221)
  t533 = extract<15:8>(v6221)
  t534 = extract<63:56>(v6349)
  t535 = extract<55:48>(v6349)
  t536 = extract<47:40>(v6349)
  t537 = extract<39:32>(v6349)
  t538 = extract<31:24>(v6349)
  t539 = extract<23:16>(v6349)
  t540 = extract<15:8>(v6349)
  t541 = extract<31:0>(v6411)
  t542 = (extract<31:0>(v6411) + zext<?>(v6437))
  t543 = (v6443 - (v6427 + zext<?>(v6461)))
  t544 = extract<63:56>(v6583)
  t545 = extract<55:48>(v6583)
  t546 = extract<47:40>(v6583)
  t547 = extract<39:32>(v6583)
  t548 = extract<31:24>(v6583)
  t549 = extract<23:16>(v6583)
  t550 = extract<15:8>(v6583)
  t551 = (((v6618 == 0) ? 0x1 : 0x0) & 0x5a)
  t552 = zext<?>(v6636)
  t553 = extract<63:56>(v6660)
  t554 = extract<55:48>(v6660)
  t555 = extract<47:40>(v6660)
  t556 = extract<39:32>(v6660)
  t557 = extract<31:24>(v6660)
  t558 = extract<23:16>(v6660)
  t559 = extract<15:8>(v6660)
  t560 = extract<63:56>(v6693)
  t561 = extract<55:48>(v6693)
  t562 = extract<47:40>(v6693)
  t563 = extract<39:32>(v6693)
  t564 = extract<31:24>(v6693)
  t565 = extract<23:16>(v6693)
  t566 = extract<15:8>(v6693)
  t567 = (0x1 | ~(v3271))
  t568 = zext<?>(v6787)
  t569 = (v6788 & 0x1)
  t570 = (0x1 & v6791)
  t571 = extract<63:56>(v6830)
  t572 = extract<55:48>(v6830)
  t573 = extract<47:40>(v6830)
  t574 = extract<39:32>(v6830)
  t575 = extract<31:24>(v6830)
  t576 = extract<23:16>(v6830)
  t577 = extract<15:8>(v6830)
  t578 = extract<31:0>(v6045)
  t579 = (v6882 & v6791)
  t580 = extract<63:56>(v6928)
  t581 = extract<55:48>(v6928)
  t582 = extract<47:40>(v6928)
  t583 = extract<39:32>(v6928)
  t584 = extract<31:24>(v6928)
  t585 = extract<23:16>(v6928)
  t586 = extract<15:8>(v6928)
  t587 = extract<63:56>(v7473)
  t588 = extract<55:48>(v7473)
  t589 = extract<47:40>(v7473)
  t590 = extract<39:32>(v7473)
  t591 = extract<31:24>(v7473)
  t592 = extract<23:16>(v7473)
  t593 = extract<15:8>(v7473)
  t594 = extract<63:56>(v7486)
  t595 = extract<55:48>(v7486)
  t596 = extract<47:40>(v7486)
  t597 = extract<39:32>(v7486)
  t598 = extract<31:24>(v7486)
  t599 = extract<23:16>(v7486)
  t600 = extract<15:8>(v7486)
  t601 = extract<63:56>(v7499)
  t602 = extract<55:48>(v7499)
  t603 = extract<47:40>(v7499)
  t604 = extract<39:32>(v7499)
  t605 = extract<31:24>(v7499)
  t606 = extract<23:16>(v7499)
  t607 = extract<15:8>(v7499)
  t608 = extract<63:56>(v7512)
  t609 = extract<55:48>(v7512)
  t610 = extract<47:40>(v7512)
  t611 = extract<39:32>(v7512)
  t612 = extract<31:24>(v7512)
  t613 = extract<23:16>(v7512)
  t614 = extract<15:8>(v7512)
  t615 = extract<63:56>(v7525)
  t616 = extract<55:48>(v7525)
  t617 = extract<47:40>(v7525)
  t618 = extract<39:32>(v7525)
  t619 = extract<31:24>(v7525)
  t620 = extract<23:16>(v7525)
  t621 = extract<15:8>(v7525)
  t622 = extract<63:56>(v7538)
  t623 = extract<55:48>(v7538)
  t624 = extract<47:40>(v7538)
  t625 = extract<39:32>(v7538)
  t626 = extract<31:24>(v7538)
  t627 = extract<23:16>(v7538)
  t628 = extract<15:8>(v7538)
  t629 = extract<63:56>(v7564)
  t630 = extract<55:48>(v7564)
  t631 = extract<47:40>(v7564)
  t632 = extract<39:32>(v7564)
  t633 = extract<31:24>(v7564)
  t634 = extract<23:16>(v7564)
  t635 = extract<15:8>(v7564)
  t636 = extract<63:56>(v7590)
  t637 = extract<55:48>(v7590)
  t638 = extract<47:40>(v7590)
  t639 = extract<39:32>(v7590)
  t640 = extract<31:24>(v7590)
  t641 = extract<23:16>(v7590)
  t642 = extract<15:8>(v7590)
  t643 = extract<63:56>(v7794)
  t644 = extract<55:48>(v7794)
  t645 = extract<47:40>(v7794)
  t646 = extract<39:32>(v7794)
  t647 = extract<31:24>(v7794)
  t648 = extract<23:16>(v7794)
  t649 = extract<15:8>(v7794)
  t650 = extract<63:56>(v8088)
  t651 = extract<55:48>(v8088)
  t652 = extract<47:40>(v8088)
  t653 = extract<39:32>(v8088)
  t654 = extract<31:24>(v8088)
  t655 = extract<23:16>(v8088)
  t656 = extract<15:8>(v8088)
  t657 = extract<63:56>(v8096)
  t658 = extract<55:48>(v8096)
  t659 = extract<47:40>(v8096)
  t660 = extract<39:32>(v8096)
  t661 = extract<31:24>(v8096)
  t662 = extract<23:16>(v8096)
  t663 = extract<15:8>(v8096)
  t664 = extract<63:56>(v8128)
  t665 = extract<55:48>(v8128)
  t666 = extract<47:40>(v8128)
  t667 = extract<39:32>(v8128)
  t668 = extract<31:24>(v8128)
  t669 = extract<23:16>(v8128)
  t670 = extract<15:8>(v8128)
  t671 = extract<63:56>(v8126)
  t672 = extract<55:48>(v8126)
  t673 = extract<47:40>(v8126)
  t674 = extract<39:32>(v8126)
  t675 = extract<31:24>(v8126)
  t676 = extract<23:16>(v8126)
  t677 = extract<15:8>(v8126)
  t678 = extract<63:56>(v8132)
  t679 = extract<55:48>(v8132)
  t680 = extract<47:40>(v8132)
  t681 = extract<39:32>(v8132)
  t682 = extract<31:24>(v8132)
  t683 = extract<23:16>(v8132)
  t684 = extract<15:8>(v8132)
  t685 = extract<63:56>(v8112)
  t686 = extract<55:48>(v8112)
  t687 = extract<47:40>(v8112)
  t688 = extract<39:32>(v8112)
  t689 = extract<31:24>(v8112)
  t690 = extract<23:16>(v8112)
  t691 = extract<15:8>(v8112)
  t692 = extract<63:56>(v8110)
  t693 = extract<55:48>(v8110)
  t694 = extract<47:40>(v8110)
  t695 = extract<39:32>(v8110)
  t696 = extract<31:24>(v8110)
  t697 = extract<23:16>(v8110)
  t698 = extract<15:8>(v8110)
  t699 = extract<63:56>(v8210)
  t700 = extract<55:48>(v8210)
  t701 = extract<47:40>(v8210)
  t702 = extract<39:32>(v8210)
  t703 = extract<31:24>(v8210)
  t704 = extract<23:16>(v8210)
  t705 = extract<15:8>(v8210)
  t706 = extract<63:56>(v8293)
  t707 = extract<55:48>(v8293)
  t708 = extract<47:40>(v8293)
  t709 = extract<39:32>(v8293)
  t710 = extract<31:24>(v8293)
  t711 = extract<23:16>(v8293)
  t712 = extract<15:8>(v8293)
  t713 = extract<63:56>(v8118)
  t714 = extract<55:48>(v8118)
  t715 = extract<47:40>(v8118)
  t716 = extract<39:32>(v8118)
  t717 = extract<31:24>(v8118)
  t718 = extract<23:16>(v8118)
  t719 = extract<15:8>(v8118)
  t720 = extract<63:56>(v8300)
  t721 = extract<55:48>(v8300)
  t722 = extract<47:40>(v8300)
  t723 = extract<39:32>(v8300)
  t724 = extract<31:24>(v8300)
  t725 = extract<23:16>(v8300)
  t726 = extract<15:8>(v8300)
  t727 = (extract<31:0>(v8480) * 0xcdddc476)
  t728 = (v8503 ^ 0xffffffff)
  t729 = (v8510 - 0xe2eaae55)
  t730 = extract<63:56>(v8493)
  t731 = extract<55:48>(v8493)
  t732 = extract<47:40>(v8493)
  t733 = extract<39:32>(v8493)
  t734 = extract<31:24>(v8493)
  t735 = extract<23:16>(v8493)
  t736 = extract<15:8>(v8493)
  t737 = extract<63:56>(v8432)
  t738 = extract<55:48>(v8432)
  t739 = extract<47:40>(v8432)
  t740 = extract<39:32>(v8432)
  t741 = extract<31:24>(v8432)
  t742 = extract<23:16>(v8432)
  t743 = extract<15:8>(v8432)
  t744 = extract<63:56>(v8504)
  t745 = extract<55:48>(v8504)
  t746 = extract<47:40>(v8504)
  t747 = extract<39:32>(v8504)
  t748 = extract<31:24>(v8503)
  t749 = extract<23:16>(v8503)
  t750 = extract<15:8>(v8503)
  t751 = extract<63:56>(v8685)
  t752 = extract<55:48>(v8685)
  t753 = extract<47:40>(v8685)
  t754 = extract<39:32>(v8685)
  t755 = extract<31:24>(v8685)
  t756 = extract<23:16>(v8685)
  t757 = extract<15:8>(v8685)
  t758 = extract<63:56>(v8735)
  t759 = extract<55:48>(v8735)
  t760 = extract<47:40>(v8735)
  t761 = extract<39:32>(v8735)
  t762 = extract<31:24>(v8735)
  t763 = extract<23:16>(v8735)
  t764 = extract<15:8>(v8735)
  t765 = (v8940 & v8925)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142615782: mov rax, qword ptr [r12]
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

    // 0x142c04c1a: imul r10, rcx
    r10 = v4755;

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

    // 0x142c04c5d: and sil, al
    rsi = t106;

    // 0x142c04c60: xor r14, r9
    r14 = t107;

    // 0x142c04c6f: xor rcx, r14
    rcx = t108;

    // 0x142c04c79: sete al
    rax = t109;

    // 0x142c04c7c: mov r14, rax
    r14 = v4886;

    // 0x142c04c7f: movzx eax, sil
    rax = t110;

    // 0x142c04c8d: mov rbx, r15
    rbx = v4657;

    // 0x142c04c90: xor rbx, r11
    rbx = t111;

    // 0x142c04c93: imul rbx, r11
    rbx = t112;

    // 0x142c04c97: mov rsi, rbx
    rsi = v4905;

    // 0x142c04c9a: shr rsi, 0x3c
    rsi = t113;

    // 0x142c04c9e: mov r15, rbx
    r15 = v4905;

    // 0x142c04ca3: shr r15, cl
    r15 = t114;

    // 0x142c04ca6: mov ecx, esi
    rcx = t115;

    // 0x142c04ca8: shr r15, cl
    r15 = t116;

    // 0x142c04cab: and r14d, eax
    r14 = t117;

    // 0x142c04cae: mov r12, r14
    r12 = v4940;

    // 0x142c04cb5: xor r15, rbx
    r15 = t118;

    // 0x142c04cb8: imul r15, r11
    r15 = t119;

    // 0x142c04cbc: xor r15, r9
    r15 = t120;

    // 0x142c04cbf: add r10, r8
    r10 = v4763;

    // 0x142c04cc2: sub r15, r10
    r15 = t121;

    // 0x142c04ccf: add r14, r15
    r14 = t122;

    // 0x142c04cdc: mov r8, rdi
    r8 = v4378;

    // 0x142c04cdf: xor r8, rax
    r8 = v5004;

    // 0x142c04ce6: mov rdx, r8
    rdx = v5015;

    // 0x142c04ced: mov rsi, r8
    rsi = v5015;

    // 0x142c04cf0: mov bl, byte ptr [rbp - 0x28]
    rbx = t123;

    // 0x142c04cf3: mov ecx, ebx
    rcx = t124;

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
    rcx = t125;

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
    rcx = t126;

    // 0x142c04d83: imul r14, r12
    r14 = t127;

    // 0x142c04dad: mov r9, rdi
    r9 = v4378;

    // 0x142c04db0: xor r9, rax
    r9 = v5254;

    // 0x142c04db7: mov rdx, r9
    rdx = v5265;

    // 0x142c04dbe: mov r15, r9
    r15 = v5265;

    // 0x142c04dc1: mov ecx, ebx
    rcx = t128;

    // 0x142c04df7: add r14, r10
    r14 = t129;

    // 0x142c04dfa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3319;

    // 0x142c04e0e: sub r15, r14
    r15 = t130;

    // 0x142c04e1f: lea rax, [r14 + r15]
    rax = v5355;

    // 0x142c04e23: neg rax
    rax = t131;

    // 0x142c04e26: mov rbx, rax
    rbx = v5419;

    // 0x142c04e2d: sub rax, rbx
    rax = v5419;

    // 0x142c04e3a: add rdi, rax
    rdi = t132;

    // 0x142c04e47: mov r11, qword ptr [rbp - 0x48]
    r11 = v4270;

    // 0x142c04e4b: mov r13, r11
    r13 = v5453;

    // 0x142c04e4e: xor r13, r10
    r13 = t133;

    // 0x142c04e51: imul r13, r10
    r13 = t134;

    // 0x142c04e55: mov rdx, r13
    rdx = v5464;

    // 0x142c04e58: shr rdx, 0x3c
    rdx = t135;

    // 0x142c04e5c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x142c04e66: mov r8, r13
    r8 = v5464;

    // 0x142c04e6b: shr r8, cl
    r8 = t136;

    // 0x142c04e6e: mov ecx, edx
    rcx = t137;

    // 0x142c04e70: shr r8, cl
    r8 = t138;

    // 0x142c04e73: xor r8, r13
    r8 = t139;

    // 0x142c04e80: mov rdx, r11
    rdx = v5453;

    // 0x142c04e83: mov r12, r11
    r12 = v5453;

    // 0x142c04e86: xor rdx, r9
    rdx = t140;

    // 0x142c04e89: imul rdx, r9
    rdx = t141;

    // 0x142c04e8d: mov r11, rdx
    r11 = v5537;

    // 0x142c04e90: shr r11, 0x3c
    r11 = t142;

    // 0x142c04e94: mov r13, rdx
    r13 = v5537;

    // 0x142c04e99: shr r13, cl
    r13 = t143;

    // 0x142c04e9c: mov ecx, r11d
    rcx = t144;

    // 0x142c04e9f: shr r13, cl
    r13 = t145;

    // 0x142c04ea2: imul r8, r10
    r8 = t146;

    // 0x142c04ea6: xor r13, rdx
    r13 = t147;

    // 0x142c04ea9: imul r13, r9
    r13 = t148;

    // 0x142c04ead: xor r13, r8
    r13 = t149;

    // 0x142c04eba: mov r10, r12
    r10 = v5528;

    // 0x142c04ebd: xor r10, r9
    r10 = t150;

    // 0x142c04ec0: imul r10, r9
    r10 = t151;

    // 0x142c04ec4: mov rdx, r10
    rdx = v5604;

    // 0x142c04ec7: shr rdx, 0x3c
    rdx = t152;

    // 0x142c04ecb: mov r11, r10
    r11 = v5604;

    // 0x142c04ed0: shr r11, cl
    r11 = t153;

    // 0x142c04ed3: mov ecx, edx
    rcx = t154;

    // 0x142c04ed5: shr r11, cl
    r11 = t155;

    // 0x142c04ee2: xor rcx, r13
    rcx = t156;

    // 0x142c04ee5: xor r11, r10
    r11 = t157;

    // 0x142c04ee8: imul r11, r9
    r11 = t158;

    // 0x142c04eec: xor r11, r8
    r11 = t159;

    // 0x142c04ef9: xor rdx, r11
    rdx = t160;

    // 0x142c04eff: mov r10, qword ptr [rbp - 0x10]
    r10 = v3300;

    // 0x142c04f12: or rdx, rcx
    rdx = t161;

    // 0x142c04f15: sete r9b
    r9 = t162;

    // 0x142c04f26: mov r11, r12
    r11 = v5528;

    // 0x142c04f29: xor r11, r10
    r11 = t163;

    // 0x142c04f2c: imul r11, r10
    r11 = t164;

    // 0x142c04f30: mov rdx, r11
    rdx = v5729;

    // 0x142c04f33: shr rdx, 0x3c
    rdx = t165;

    // 0x142c04f37: mov r13, r11
    r13 = v5729;

    // 0x142c04f3c: shr r13, cl
    r13 = t166;

    // 0x142c04f3f: mov ecx, edx
    rcx = t167;

    // 0x142c04f41: shr r13, cl
    r13 = t168;

    // 0x142c04f44: xor r13, r11
    r13 = t169;

    // 0x142c04f47: imul r13, r10
    r13 = t170;

    // 0x142c04f4b: xor r13, r8
    r13 = t171;

    // 0x142c04f60: sete dl
    rdx = t172;

    // 0x142c04f69: mov rsi, rdx
    rsi = v5797;

    // 0x142c04f76: mov r10, r12
    r10 = v5528;

    // 0x142c04f79: xor r10, r9
    r10 = t173;

    // 0x142c04f7c: imul r10, r9
    r10 = t174;

    // 0x142c04f80: mov rdx, r10
    rdx = v5817;

    // 0x142c04f83: shr rdx, 0x3c
    rdx = t175;

    // 0x142c04f87: mov r11, r10
    r11 = v5817;

    // 0x142c04f8c: shr r11, cl
    r11 = t176;

    // 0x142c04f8f: mov ecx, edx
    rcx = t177;

    // 0x142c04f91: shr r11, cl
    r11 = t178;

    // 0x142c04f94: xor r11, r10
    r11 = t179;

    // 0x142c04f97: imul r11, r9
    r11 = t180;

    // 0x142c04f9b: xor r11, r8
    r11 = t181;

    // 0x142c04fa5: mov rax, r11
    rax = v5862;

    // 0x142c04fa8: sub rax, r14
    rax = t182;

    // 0x142c04fab: sub rax, r15
    rax = v5882;

    // 0x142c04fae: sub rax, rbx
    rax = v5890;

    // 0x142c04fb1: sub rax, rdi
    rax = v5898;

    // 0x142c04fbe: add rcx, rax
    rcx = t183;

    // 0x142c04fc1: add r14, qword ptr [rbp - 0xa8]
    r14 = t184;

    // 0x142c04fc8: add r14, r15
    r14 = v5924;

    // 0x142c04fcb: add r14, rbx
    r14 = v5932;

    // 0x142c04fce: add r14, rdi
    r14 = v5940;

    // 0x142c04fdb: add rax, r14
    rax = t185;

    // 0x142c04fde: mov rdi, rsi
    rdi = v5804;

    // 0x142c04fec: add rax, rcx
    rax = v5958;

    // 0x142c05000: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x142c05018: mov rsi, r12
    rsi = v6023;

    // 0x142c0501b: mov r8, qword ptr [rbp - 0x50]
    r8 = v4244;

    // 0x142c0501f: sub rsi, r8
    rsi = t186;

    // 0x142c05022: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4940;

    // 0x142c05026: or rcx, qword ptr [rbp - 0xa0]
    rcx = t187;

    // 0x142c0502d: imul rsi, rcx
    rsi = t188;

    // 0x142c05031: mov rbx, rcx
    rbx = v6045;

    // 0x142c05041: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4378;

    // 0x142c05048: mov r10, rdx
    r10 = v6086;

    // 0x142c0504e: mov rcx, r8
    rcx = v6033;

    // 0x142c05051: add rcx, rsi
    rcx = t189;

    // 0x142c05054: sub r10, rcx
    r10 = t190;

    // 0x142c05057: mov r11, rcx
    r11 = v6099;

    // 0x142c0505a: mov rax, qword ptr [rbp - 8]
    rax = v5365;

    // 0x142c05062: add rsi, r10
    rsi = v6052;

    // 0x142c05065: mov r15, r10
    r15 = v6119;

    // 0x142c05068: neg rsi
    rsi = t191;

    // 0x142c0506b: mov r10, qword ptr [rbp - 0x28]
    r10 = v5404;

    // 0x142c05080: sub rcx, r11
    rcx = t192;

    // 0x142c05083: sub rcx, r15
    rcx = v6156;

    // 0x142c05086: sub rcx, rsi
    rcx = v6164;

    // 0x142c05093: add r8, rcx
    r8 = t193;

    // 0x142c05096: mov rcx, r15
    rcx = v6131;

    // 0x142c05099: add rcx, r11
    rcx = v6115;

    // 0x142c0509c: add rcx, rsi
    rcx = v6192;

    // 0x142c0509f: mov r15, rdi
    r15 = v5966;

    // 0x142c050a2: or r15, qword ptr [rbp - 0x18]
    r15 = v5685;

    // 0x142c050aa: add rcx, r8
    rcx = v6200;

    // 0x142c050be: mov r11, qword ptr [rbp - 0x58]
    r11 = v4257;

    // 0x142c050c2: sub rcx, r11
    rcx = t194;

    // 0x142c050cf: add rsi, rcx
    rsi = t195;

    // 0x142c050d2: imul rsi, rbx
    rsi = t196;

    // 0x142c050e3: sub rcx, r11
    rcx = t197;

    // 0x142c050e6: sub rcx, rsi
    rcx = t198;

    // 0x142c050f3: add rdi, rcx
    rdi = t199;

    // 0x142c050fa: add rdi, rsi
    rdi = v6269;

    // 0x142c050fd: add r11, rdi
    r11 = t200;

    // 0x142c05100: mov r8, r10
    r8 = v6141;

    // 0x142c05103: or r8, r15
    r8 = v6210;

    // 0x142c05106: neg rdi
    rdi = t201;

    // 0x142c0510d: add rdi, r11
    rdi = v6320;

    // 0x142c05114: mov rcx, rdx
    rcx = v6086;

    // 0x142c05117: mov rax, qword ptr [rbp - 0x48]
    rax = v4270;

    // 0x142c0511b: or rcx, rax
    rcx = v6370;

    // 0x142c0511e: lea rsi, [rdx + rax]
    rsi = v6370;

    // 0x142c05122: mov r9, rsi
    r9 = v6379;

    // 0x142c05132: mov r10, rdx
    r10 = v6086;

    // 0x142c05138: and r9, rcx
    r9 = t202;

    // 0x142c0513b: mov r11, rax
    r11 = v6370;

    // 0x142c0513e: shr r11, 0x23
    r11 = t203;

    // 0x142c05148: or ebx, r11d
    rbx = t204;

    // 0x142c0514e: adc edx, r11d
    rdx = t205;

    // 0x142c05157: sbb edx, ebx
    rdx = t206;

    // 0x142c05159: shl rdx, 0x23
    rdx = t207;

    // 0x142c0515d: or rdx, rsi
    rdx = v6476;

    // 0x142c05160: sub rax, rdx
    rax = t208;

    // 0x142c05163: mov rdi, rdx
    rdi = v6483;

    // 0x142c05168: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5319;

    // 0x142c05179: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5241;

    // 0x142c05183: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4283;

    // 0x142c0518a: sub rcx, qword ptr [rbp - 0x30]
    rcx = t209;

    // 0x142c0518e: sub rcx, r13
    rcx = t210;

    // 0x142c0519b: add rdx, rcx
    rdx = t211;

    // 0x142c051a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v3349;

    // 0x142c051a7: or r10, r9
    r10 = v6559;

    // 0x142c051aa: mov rsi, r10
    rsi = v6561;

    // 0x142c051ad: mov r13, r10
    r13 = v6561;

    // 0x142c051b0: or rsi, r8
    rsi = v6568;

    // 0x142c051b3: imul rax, rsi
    rax = v6490;

    // 0x142c051b7: add rax, rdi
    rax = t212;

    // 0x142c051c5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4868;

    // 0x142c051cc: or r11, qword ptr [rbp - 0xe8]
    r11 = t213;

    // 0x142c051d3: setne bl
    rbx = t214;

    // 0x142c051d6: or bl, r10b
    rbx = t214;

    // 0x142c051d9: and bl, cl
    rbx = t215;

    // 0x142c051db: movzx eax, bl
    rax = t216;

    // 0x142c051de: or rax, r8
    rax = v6638;

    // 0x142c051e1: mov r8, qword ptr [rbp - 8]
    r8 = v5365;

    // 0x142c051e5: or rax, r8
    rax = v6640;

    // 0x142c051e8: imul rax, rdx
    rax = t217;

    // 0x142c051ec: add rax, r12
    rax = t218;

    // 0x142c051f3: mov rax, qword ptr [rbp - 0x80]
    rax = v4296;

    // 0x142c051f7: sub rax, rdi
    rax = t219;

    // 0x142c051fa: imul rax, rsi
    rax = v6681;

    // 0x142c051fe: add rax, rdi
    rax = t220;

    // 0x142c0520f: mov rax, qword ptr [rbp - 0xf0]
    rax = v4309;

    // 0x142c0521a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5804;

    // 0x142c05225: add rcx, rax
    rcx = v6714;

    // 0x142c05239: mov rax, qword ptr [rbp - 0xf8]
    rax = v4322;

    // 0x142c05240: sub rax, rcx
    rax = t221;

    // 0x142c0524d: add rdx, rax
    rdx = t222;

    // 0x142c05250: mov rax, qword ptr [rbp - 0x40]
    rax = v3279;

    // 0x142c05254: not al
    rax = t223;

    // 0x142c05256: mov rsi, r9
    rsi = v6559;

    // 0x142c05259: or sil, al
    rsi = t224;

    // 0x142c0525c: movzx eax, sil
    rax = t225;

    // 0x142c05260: and eax, 1
    rax = t226;

    // 0x142c05263: mov rsi, r13
    rsi = v6570;

    // 0x142c05266: and esi, eax
    rsi = t227;

    // 0x142c05268: or rsi, r15
    rsi = v6802;

    // 0x142c0526b: imul rsi, rdx
    rsi = t228;

    // 0x142c0527c: add rdx, rsi
    rdx = t229;

    // 0x142c0528d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4335;

    // 0x142c0529c: add rdx, rcx
    rdx = v6851;

    // 0x142c052a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4482;

    // 0x142c052aa: or ecx, dword ptr [rbp - 0x10]
    rcx = t230;

    // 0x142c052ad: or ecx, r8d
    rcx = t230;

    // 0x142c052b0: and ecx, eax
    rcx = t231;

    // 0x142c052b2: or rcx, r15
    rcx = v6898;

    // 0x142c052bf: imul rax, rcx
    rax = t232;

    // 0x142c052cd: add rcx, rax
    rcx = t233;

    // 0x142c052d0: imul rcx, qword ptr [rbp - 0x60]
    rcx = t234;

    // 0x142c052de: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3912;

    // 0x142c052e5: mov r10, rdx
    r10 = v6945;

    // 0x142c052eb: mov rsi, rdx
    rsi = v6945;

    // 0x142c052fc: mov r8, rdi
    r8 = v6972;

    // 0x142c0530e: add r8, rax
    r8 = v6985;

    // 0x142c05318: mov rax, rcx
    rax = v7008;

    // 0x142c0531f: add rax, r8
    rax = v7000;

    // 0x142c0536d: mov r15, r11
    r15 = v7038;

    // 0x142c0537c: mov rax, rdx
    rax = v6945;

    // 0x142c05438: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142c0543c: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5983;

    // 0x142c05447: mov rax, qword ptr [rbp - 0x50]
    rax = v6221;

    // 0x142c05450: mov rax, qword ptr [rbp - 0x58]
    rax = v6349;

    // 0x142c05459: mov rax, qword ptr [rbp - 0x48]
    rax = v6583;

    // 0x142c05462: mov rax, qword ptr [rbp - 0x30]
    rax = v6660;

    // 0x142c0546e: mov rax, qword ptr [rbp - 0x80]
    rax = v6693;

    // 0x142c0547a: mov rax, qword ptr [rbp - 0x68]
    rax = v6726;

    // 0x142c05486: mov rax, qword ptr [rbp - 0x20]
    rax = v6830;

    // 0x142c05492: mov rax, qword ptr [rbp - 0x40]
    rax = v6861;

    // 0x142c0549e: mov rax, qword ptr [rbp - 0x70]
    rax = v6928;

    // 0x142c054c5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4361;

    // 0x142c054cc: sub rax, rdx
    rax = t235;

    // 0x142c054cf: add rax, rcx
    rax = t236;

    // 0x142c054d2: imul rax, qword ptr [rbp - 0x10]
    rax = t237;

    // 0x142c054d7: add rdx, rax
    rdx = t238;

    // 0x142c054da: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4382;

    // 0x142c054e1: sub rsi, rdx
    rsi = t239;

    // 0x142c054e4: mov rcx, rdx
    rcx = v7666;

    // 0x142c054e7: mov r9, qword ptr [rbp - 8]
    r9 = v5365;

    // 0x142c054ef: add rax, rsi
    rax = v7662;

    // 0x142c054f2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4283;

    // 0x142c054f9: sub rdx, rcx
    rdx = t240;

    // 0x142c054fc: sub rdx, rsi
    rdx = v7702;

    // 0x142c054ff: add rsi, rcx
    rsi = v7684;

    // 0x142c05502: neg rax
    rax = t241;

    // 0x142c05505: mov rcx, rax
    rcx = v7726;

    // 0x142c05508: mov r8, qword ptr [rbp - 0x28]
    r8 = v5404;

    // 0x142c05510: sub rdx, rcx
    rdx = v7710;

    // 0x142c05513: sub rax, rcx
    rax = v7726;

    // 0x142c05516: add rsi, rcx
    rsi = v7718;

    // 0x142c05519: mov r10, qword ptr [rbp - 0x18]
    r10 = v5685;

    // 0x142c05521: sub rax, rdx
    rax = v7750;

    // 0x142c05524: add rsi, rdx
    rsi = v7758;

    // 0x142c05527: mov r11, qword ptr [rbp - 0x90]
    r11 = v5804;

    // 0x142c05532: add rsi, rax
    rsi = v7780;

    // 0x142c05547: add rax, qword ptr [rbp - 0xe0]
    rax = t242;

    // 0x142c05563: add rcx, rax
    rcx = v7825;

    // 0x142c05578: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4482;

    // 0x142c0559b: add rdx, rcx
    rdx = v7870;

    // 0x142c0559e: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7872;

    // 0x142c055b6: imul rsi, qword ptr [rbp - 0x38]
    rsi = t243;

    // 0x142c055bb: sub rcx, rsi
    rcx = t244;

    // 0x142c055c8: add rdi, rcx
    rdi = t245;

    // 0x142c055cf: sub rcx, rdi
    rcx = v7906;

    // 0x142c055d6: sub rcx, r8
    rcx = v7928;

    // 0x142c055d9: mov r9, r8
    r9 = v7936;

    // 0x142c055e6: add r8, rcx
    r8 = t246;

    // 0x142c055ed: sub rcx, r8
    rcx = v7940;

    // 0x142c055f4: add rax, qword ptr [rbp - 0x120]
    rax = v3160;

    // 0x142c055fe: add rax, rsi
    rax = t247;

    // 0x142c05601: add rax, rdi
    rax = v7992;

    // 0x142c05604: add rax, r9
    rax = v8000;

    // 0x142c05607: add rax, r8
    rax = v8008;

    // 0x142c0560a: add rax, rcx
    rax = v8016;

    // 0x142c05617: add rcx, rax
    rcx = t248;

    // 0x142c0561a: add rcx, r14
    rcx = t249;

    // 0x142c05624: pop rbp
    rbp = v2057;

    // 0x14049aa65: mov rsp, r12
    rsp = v7471;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7486;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7499;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7512;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7525;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7538;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7551;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7564;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7577;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7590;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7794;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023bdd: mov rsi, rcx
    rsi = v8076;

    // 0x140023bf4: mov r10, r8
    r10 = v8082;

    // 0x140023bf7: imul r10, r9
    r10 = t250;

    // 0x140023bfb: mov rbx, r10
    rbx = v8218;

    // 0x140023bfe: shr rbx, 0x20
    rbx = t251;

    // 0x140023c02: mov rcx, r10
    rcx = v8218;

    // 0x140023c05: shr rcx, 0x3c
    rcx = t252;

    // 0x140023c09: shr rbx, cl
    rbx = t253;

    // 0x140023c0c: xor rbx, r10
    rbx = t254;

    // 0x140023c0f: imul rbx, r9
    rbx = t255;

    // 0x140023c13: xor rbx, r8
    rbx = t256;

    // 0x140023c2c: imul rcx, rbx
    rcx = t257;

    // 0x140023c3a: xor rdi, r8
    rdi = t258;

    // 0x140023c3d: xor rdi, rcx
    rdi = t259;

    // 0x140023c40: imul rbx, rax
    rbx = t260;

    // 0x140023c4b: sub rax, rbx
    rax = t261;

    // 0x140023c4e: mov rcx, rdi
    rcx = v8293;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8314;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8314;

    // 0x1400bd978: imul rdx, rax
    rdx = t262;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8438;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t263;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8438;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t264;

    // 0x1400bd98a: shr r15, cl
    r15 = t265;

    // 0x1400bd997: xor r15, rdx
    r15 = t266;

    // 0x1400bd99a: imul r15, rax
    r15 = t267;

    // 0x1400bd99e: xor r15, rsi
    r15 = t268;

    // 0x1400bd9a1: imul r14, r15
    r14 = t269;

    // 0x1400bd9ac: neg r14
    r14 = t270;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t271;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t271;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t272;

    // 0x1400bd9d4: imul rax, r15
    rax = t273;

    // 0x1400bd9df: neg rax
    rax = t274;

    // 0x1400bd9f0: imul rax, r15
    rax = t275;

    // 0x1400bd9fb: neg rax
    rax = t276;

    // 0x1400bda0c: imul rax, r15
    rax = t277;

    // 0x1400bda1a: xor r8, rsi
    r8 = t278;

    // 0x1400bda1d: xor r8, rax
    r8 = t279;

    // 0x1400bda3b: imul rax, r15
    rax = t280;

    // 0x1400bda46: sub r10, rax
    r10 = t281;

    // 0x14014ff78: mov rsi, r8
    rsi = v8578;

    // 0x14014ff7b: mov rax, rcx
    rax = v8594;

    // 0x14014ff88: mov r10, rsi
    r10 = v8685;

    // 0x14014ff8b: imul r10, r8
    r10 = t282;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8693;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t283;

    // 0x14014ff96: mov rcx, r10
    rcx = v8693;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t284;

    // 0x14014ff9d: shr rbx, cl
    rbx = t285;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8561;

    // 0x14014ffa3: xor rbx, r10
    rbx = t286;

    // 0x14014ffa6: imul rbx, r8
    rbx = t287;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t288;

    // 0x14014ffb1: or rax, r9
    rax = v8587;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t289;

    // 0x14014ffc9: neg rcx
    rcx = t290;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t291;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t292;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t293;

    // 0x14014fff8: imul rdx, rbx
    rdx = t294;

    // 0x140150003: sub r9, rdx
    r9 = t295;

    // 0x140150006: mov rdx, rax
    rdx = v8749;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v8812;

    // 0x140097d94: mov rax, rcx
    rax = v8789;

    // 0x140097da1: mov r10, rcx
    r10 = v8789;

    // 0x140097da4: imul r10, rdx
    r10 = t296;

    // 0x140097da8: mov rsi, r10
    rsi = v8870;

    // 0x140097dab: shr rsi, 0x20
    rsi = t297;

    // 0x140097daf: mov rcx, r10
    rcx = v8870;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t298;

    // 0x140097db6: shr rsi, cl
    rsi = t299;

    // 0x140097db9: xor rsi, r10
    rsi = t300;

    // 0x140097dbc: imul rsi, rdx
    rsi = t301;

    // 0x140097dc0: xor rsi, rax
    rsi = t302;

    // 0x140097dcd: imul rax, rsi
    rax = t303;

    // 0x140097ddb: xor rcx, rax
    rcx = t304;

    // 0x140097de8: imul rax, rsi
    rax = t305;

    // 0x140097df6: xor r11, rax
    r11 = t306;

    // 0x140097e03: imul rax, rsi
    rax = t307;

    // 0x140097e11: xor rsi, rax
    rsi = t308;

    // 0x140097e14: mov r10, rcx
    r10 = v8925;

    // 0x140097e1c: mov rax, r10
    rax = v8962;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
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
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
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
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t330;
    *(uint8_t*)0x7fff001feece = t331;
    *(uint8_t*)0x7fff001feecd = t332;
    *(uint8_t*)0x7fff001feecc = t333;
    *(uint8_t*)0x7fff001feecb = t334;
    *(uint8_t*)0x7fff001feeca = t335;
    *(uint8_t*)0x7fff001feec9 = t336;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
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
    *(uint8_t*)0x7fff001fef3f = t351;
    *(uint8_t*)0x7fff001fef3e = t352;
    *(uint8_t*)0x7fff001fef3d = t353;
    *(uint8_t*)0x7fff001fef3c = t354;
    *(uint8_t*)0x7fff001fef3b = t355;
    *(uint8_t*)0x7fff001fef3a = t356;
    *(uint8_t*)0x7fff001fef39 = t357;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t358;
    *(uint8_t*)0x7fff001fef46 = t359;
    *(uint8_t*)0x7fff001fef45 = t360;
    *(uint8_t*)0x7fff001fef44 = t361;
    *(uint8_t*)0x7fff001fef43 = t362;
    *(uint8_t*)0x7fff001fef42 = t363;
    *(uint8_t*)0x7fff001fef41 = t364;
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
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t379;
    *(uint8_t*)0x7fff001fef9e = t380;
    *(uint8_t*)0x7fff001fef9d = t381;
    *(uint8_t*)0x7fff001fef9c = t382;
    *(uint8_t*)0x7fff001fef9b = t383;
    *(uint8_t*)0x7fff001fef9a = t384;
    *(uint8_t*)0x7fff001fef99 = t385;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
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

    // 0x1403a5cf0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142615793: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426157a4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c0457d: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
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
    *(bytes<0>*)<sym> = t393;

    // 0x142c045de: mov r9d, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x142c04618: mov ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x142c04647: mov ecx, edx
    *(bytes<0>*)<sym> = t395;

    // 0x142c0468a: mov ecx, edx
    *(bytes<0>*)<sym> = t396;

    // 0x142c046cd: mov ecx, edx
    *(bytes<0>*)<sym> = t397;

    // 0x142c04723: movzx eax, r8b
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x142c0473b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc92ad9859ec0f0c2;

    // 0x142c04752: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdc25820941bd66a0;

    // 0x142c04759: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3319;

    // 0x142c0476a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdc25820941bd669f;

    // 0x142c04771: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3349;

    // 0x142c04791: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3300;

    // 0x142c0479c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2e = t401;
    *(uint8_t*)0x7fff001fee2d = t402;
    *(uint8_t*)0x7fff001fee2c = t403;
    *(uint8_t*)0x7fff001fee2b = t404;
    *(uint8_t*)0x7fff001fee2a = t405;
    *(uint8_t*)0x7fff001fee29 = t406;
    *(uint64_t*)0x7fff001fee28 = v3428;

    // 0x142c047c3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t407;
    *(uint8_t*)0x7fff001fedf6 = t408;
    *(uint8_t*)0x7fff001fedf5 = t409;
    *(uint8_t*)0x7fff001fedf4 = t410;
    *(uint8_t*)0x7fff001fedf3 = t411;
    *(uint8_t*)0x7fff001fedf2 = t412;
    *(uint8_t*)0x7fff001fedf1 = t413;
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
    *(bytes<0>*)<sym> = 0x3cffea5809457eb;

    // 0x142c047ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3cffea5809457ec;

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
    *(uint8_t*)0x7fff001fede7 = t414;
    *(uint8_t*)0x7fff001fede6 = t415;
    *(uint8_t*)0x7fff001fede5 = t416;
    *(uint8_t*)0x7fff001fede4 = t417;
    *(uint8_t*)0x7fff001fede3 = t418;
    *(uint8_t*)0x7fff001fede2 = t419;
    *(uint8_t*)0x7fff001fede1 = t420;
    *(uint64_t*)0x7fff001fede0 = v4244;

    // 0x142c04a49: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t421;
    *(uint8_t*)0x7fff001fedde = t422;
    *(uint8_t*)0x7fff001feddd = t423;
    *(uint8_t*)0x7fff001feddc = t424;
    *(uint8_t*)0x7fff001feddb = t425;
    *(uint8_t*)0x7fff001fedda = t426;
    *(uint8_t*)0x7fff001fedd9 = t427;
    *(uint64_t*)0x7fff001fedd8 = v4257;

    // 0x142c04a51: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t428;
    *(uint8_t*)0x7fff001fedee = t429;
    *(uint8_t*)0x7fff001feded = t430;
    *(uint8_t*)0x7fff001fedec = t431;
    *(uint8_t*)0x7fff001fedeb = t432;
    *(uint8_t*)0x7fff001fedea = t433;
    *(uint8_t*)0x7fff001fede9 = t434;
    *(uint64_t*)0x7fff001fede8 = v4270;

    // 0x142c04a5c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t435;
    *(uint8_t*)0x7fff001fedae = t436;
    *(uint8_t*)0x7fff001fedad = t437;
    *(uint8_t*)0x7fff001fedac = t438;
    *(uint8_t*)0x7fff001fedab = t439;
    *(uint8_t*)0x7fff001fedaa = t440;
    *(uint8_t*)0x7fff001feda9 = t441;
    *(uint64_t*)0x7fff001feda8 = v4283;

    // 0x142c04a6a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t442;
    *(uint8_t*)0x7fff001fedb6 = t443;
    *(uint8_t*)0x7fff001fedb5 = t444;
    *(uint8_t*)0x7fff001fedb4 = t445;
    *(uint8_t*)0x7fff001fedb3 = t446;
    *(uint8_t*)0x7fff001fedb2 = t447;
    *(uint8_t*)0x7fff001fedb1 = t448;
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
    *(uint8_t*)0x7fff001fed3f = t449;
    *(uint8_t*)0x7fff001fed3e = t450;
    *(uint8_t*)0x7fff001fed3d = t451;
    *(uint8_t*)0x7fff001fed3c = t452;
    *(uint8_t*)0x7fff001fed3b = t453;
    *(uint8_t*)0x7fff001fed3a = t454;
    *(uint8_t*)0x7fff001fed39 = t455;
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
    *(uint8_t*)0x7fff001fedd7 = t456;
    *(uint8_t*)0x7fff001fedd6 = t457;
    *(uint8_t*)0x7fff001fedd5 = t458;
    *(uint8_t*)0x7fff001fedd4 = t459;
    *(uint8_t*)0x7fff001fedd3 = t460;
    *(uint8_t*)0x7fff001fedd2 = t461;
    *(uint8_t*)0x7fff001fedd1 = t462;
    *(uint64_t*)0x7fff001fedd0 = v4348;

    // 0x142c04aaa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t463;
    *(uint8_t*)0x7fff001fed26 = t464;
    *(uint8_t*)0x7fff001fed25 = t465;
    *(uint8_t*)0x7fff001fed24 = t466;
    *(uint8_t*)0x7fff001fed23 = t467;
    *(uint8_t*)0x7fff001fed22 = t468;
    *(uint8_t*)0x7fff001fed21 = t469;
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
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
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
    *(bytes<0>*)<sym> = t470;

    // 0x142c04b9a: mov ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x142c04bdc: mov ecx, esi
    *(bytes<0>*)<sym> = t472;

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
    *(uint8_t*)0x7fff001fed4f = t473;
    *(uint8_t*)0x7fff001fed4e = t474;
    *(uint8_t*)0x7fff001fed4d = t475;
    *(uint8_t*)0x7fff001fed4c = t476;
    *(uint8_t*)0x7fff001fed4b = t477;
    *(uint8_t*)0x7fff001fed4a = t478;
    *(uint8_t*)0x7fff001fed49 = t479;
    *(uint64_t*)0x7fff001fed48 = v4767;

    // 0x142c04c4e: mov ecx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x142c04c72: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t481;
    *(uint8_t*)0x7fff001fed5e = t482;
    *(uint8_t*)0x7fff001fed5d = t483;
    *(uint8_t*)0x7fff001fed5c = t484;
    *(uint8_t*)0x7fff001fed5b = t485;
    *(uint8_t*)0x7fff001fed5a = t486;
    *(uint8_t*)0x7fff001fed59 = t487;
    *(uint64_t*)0x7fff001fed58 = v4868;

    // 0x142c04c7f: movzx eax, sil
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x142c04ca6: mov ecx, esi
    *(bytes<0>*)<sym> = t490;

    // 0x142c04cab: and r14d, eax
    *(bytes<0>*)<sym> = t491;

    // 0x142c04cb1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v4940;

    // 0x142c04cf3: mov ecx, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x142c04d22: mov ecx, ebx
    *(bytes<0>*)<sym> = t499;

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
    *(bytes<0>*)<sym> = t499;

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
    *(bytes<0>*)<sym> = t499;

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

    // 0x142c04e1b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5404;

    // 0x142c04e6e: mov ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x142c04e9c: mov ecx, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x142c04ed3: mov ecx, edx
    *(bytes<0>*)<sym> = t502;

    // 0x142c04f0a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5685;

    // 0x142c04f3f: mov ecx, edx
    *(bytes<0>*)<sym> = t503;

    // 0x142c04f58: cmp r13, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x142c04f8f: mov ecx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x142c04f9e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t506;
    *(uint8_t*)0x7fff001fed56 = t507;
    *(uint8_t*)0x7fff001fed55 = t508;
    *(uint8_t*)0x7fff001fed54 = t509;
    *(uint8_t*)0x7fff001fed53 = t510;
    *(uint8_t*)0x7fff001fed52 = t511;
    *(uint8_t*)0x7fff001fed51 = t512;
    *(uint64_t*)0x7fff001fed50 = v5862;

    // 0x142c04fe1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5804;

    // 0x142c04fef: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t513;
    *(uint8_t*)0x7fff001fed66 = t514;
    *(uint8_t*)0x7fff001fed65 = t515;
    *(uint8_t*)0x7fff001fed64 = t516;
    *(uint8_t*)0x7fff001fed63 = t517;
    *(uint8_t*)0x7fff001fed62 = t518;
    *(uint8_t*)0x7fff001fed61 = t519;
    *(uint64_t*)0x7fff001fed60 = v5983;

    // 0x142c05034: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t520;
    *(uint8_t*)0x7fff001fee26 = t521;
    *(uint8_t*)0x7fff001fee25 = t522;
    *(uint8_t*)0x7fff001fee24 = t523;
    *(uint8_t*)0x7fff001fee23 = t524;
    *(uint8_t*)0x7fff001fee22 = t525;
    *(uint8_t*)0x7fff001fee21 = t526;
    *(uint64_t*)0x7fff001fee20 = v6045;

    // 0x142c050ad: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t527;
    *(uint8_t*)0x7fff001fede6 = t528;
    *(uint8_t*)0x7fff001fede5 = t529;
    *(uint8_t*)0x7fff001fede4 = t530;
    *(uint8_t*)0x7fff001fede3 = t531;
    *(uint8_t*)0x7fff001fede2 = t532;
    *(uint8_t*)0x7fff001fede1 = t533;
    *(uint64_t*)0x7fff001fede0 = v6221;

    // 0x142c05110: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t534;
    *(uint8_t*)0x7fff001fedde = t535;
    *(uint8_t*)0x7fff001feddd = t536;
    *(uint8_t*)0x7fff001feddc = t537;
    *(uint8_t*)0x7fff001feddb = t538;
    *(uint8_t*)0x7fff001fedda = t539;
    *(uint8_t*)0x7fff001fedd9 = t540;
    *(uint64_t*)0x7fff001fedd8 = v6349;

    // 0x142c05148: or ebx, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x142c0514b: cmp r9, r10
    *(bytes<0>*)<sym> = v6402;

    // 0x142c0514e: adc edx, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x142c05154: cmp r9, rsi
    *(bytes<0>*)<sym> = v6402;

    // 0x142c05157: sbb edx, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x142c051ba: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t544;
    *(uint8_t*)0x7fff001fedee = t545;
    *(uint8_t*)0x7fff001feded = t546;
    *(uint8_t*)0x7fff001fedec = t547;
    *(uint8_t*)0x7fff001fedeb = t548;
    *(uint8_t*)0x7fff001fedea = t549;
    *(uint8_t*)0x7fff001fede9 = t550;
    *(uint64_t*)0x7fff001fede8 = v6583;

    // 0x142c051db: movzx eax, bl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x142c051ef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t553;
    *(uint8_t*)0x7fff001fee06 = t554;
    *(uint8_t*)0x7fff001fee05 = t555;
    *(uint8_t*)0x7fff001fee04 = t556;
    *(uint8_t*)0x7fff001fee03 = t557;
    *(uint8_t*)0x7fff001fee02 = t558;
    *(uint8_t*)0x7fff001fee01 = t559;
    *(uint64_t*)0x7fff001fee00 = v6660;

    // 0x142c05201: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t560;
    *(uint8_t*)0x7fff001fedb6 = t561;
    *(uint8_t*)0x7fff001fedb5 = t562;
    *(uint8_t*)0x7fff001fedb4 = t563;
    *(uint8_t*)0x7fff001fedb3 = t564;
    *(uint8_t*)0x7fff001fedb2 = t565;
    *(uint8_t*)0x7fff001fedb1 = t566;
    *(uint64_t*)0x7fff001fedb0 = v6693;

    // 0x142c05228: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6726;

    // 0x142c0525c: movzx eax, sil
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x142c05260: and eax, 1
    *(bytes<0>*)<sym> = t569;

    // 0x142c05266: and esi, eax
    *(bytes<0>*)<sym> = t570;

    // 0x142c0527f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t571;
    *(uint8_t*)0x7fff001fee16 = t572;
    *(uint8_t*)0x7fff001fee15 = t573;
    *(uint8_t*)0x7fff001fee14 = t574;
    *(uint8_t*)0x7fff001fee13 = t575;
    *(uint8_t*)0x7fff001fee12 = t576;
    *(uint8_t*)0x7fff001fee11 = t577;
    *(uint64_t*)0x7fff001fee10 = v6830;

    // 0x142c0529f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6861;

    // 0x142c052aa: or ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t578;

    // 0x142c052b0: and ecx, eax
    *(bytes<0>*)<sym> = t579;

    // 0x142c052d5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t580;
    *(uint8_t*)0x7fff001fedc6 = t581;
    *(uint8_t*)0x7fff001fedc5 = t582;
    *(uint8_t*)0x7fff001fedc4 = t583;
    *(uint8_t*)0x7fff001fedc3 = t584;
    *(uint8_t*)0x7fff001fedc2 = t585;
    *(uint8_t*)0x7fff001fedc1 = t586;
    *(uint64_t*)0x7fff001fedc0 = v6928;

    // 0x142c0530a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6985;

    // 0x142c05366: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05397: cmp qword ptr [rbp - 0x60], r8
    *(bytes<0>*)<sym> = v6985;

    // 0x142c053bd: cmp r11, r8
    *(bytes<0>*)<sym> = v7038;

    // 0x142c053e7: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x73cb2758;

    // 0x142c0541d: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0542a: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c05435: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x339f1502;

    // 0x142c05443: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v7473;

    // 0x142c0544b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t594;
    *(uint8_t*)0x7fff001fee4e = t595;
    *(uint8_t*)0x7fff001fee4d = t596;
    *(uint8_t*)0x7fff001fee4c = t597;
    *(uint8_t*)0x7fff001fee4b = t598;
    *(uint8_t*)0x7fff001fee4a = t599;
    *(uint8_t*)0x7fff001fee49 = t600;
    *(uint64_t*)0x7fff001fee48 = v7486;

    // 0x142c05454: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t601;
    *(uint8_t*)0x7fff001fee76 = t602;
    *(uint8_t*)0x7fff001fee75 = t603;
    *(uint8_t*)0x7fff001fee74 = t604;
    *(uint8_t*)0x7fff001fee73 = t605;
    *(uint8_t*)0x7fff001fee72 = t606;
    *(uint8_t*)0x7fff001fee71 = t607;
    *(uint64_t*)0x7fff001fee70 = v7499;

    // 0x142c0545d: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t608;
    *(uint8_t*)0x7fff001fee96 = t609;
    *(uint8_t*)0x7fff001fee95 = t610;
    *(uint8_t*)0x7fff001fee94 = t611;
    *(uint8_t*)0x7fff001fee93 = t612;
    *(uint8_t*)0x7fff001fee92 = t613;
    *(uint8_t*)0x7fff001fee91 = t614;
    *(uint64_t*)0x7fff001fee90 = v7512;

    // 0x142c05466: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t615;
    *(uint8_t*)0x7fff001feece = t616;
    *(uint8_t*)0x7fff001feecd = t617;
    *(uint8_t*)0x7fff001feecc = t618;
    *(uint8_t*)0x7fff001feecb = t619;
    *(uint8_t*)0x7fff001feeca = t620;
    *(uint8_t*)0x7fff001feec9 = t621;
    *(uint64_t*)0x7fff001feec8 = v7525;

    // 0x142c05472: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t622;
    *(uint8_t*)0x7fff001fef2e = t623;
    *(uint8_t*)0x7fff001fef2d = t624;
    *(uint8_t*)0x7fff001fef2c = t625;
    *(uint8_t*)0x7fff001fef2b = t626;
    *(uint8_t*)0x7fff001fef2a = t627;
    *(uint8_t*)0x7fff001fef29 = t628;
    *(uint64_t*)0x7fff001fef28 = v7538;

    // 0x142c0547e: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7551;

    // 0x142c0548a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v7564;

    // 0x142c05496: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v7577;

    // 0x142c054a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t636;
    *(uint8_t*)0x7fff001fef96 = t637;
    *(uint8_t*)0x7fff001fef95 = t638;
    *(uint8_t*)0x7fff001fef94 = t639;
    *(uint8_t*)0x7fff001fef93 = t640;
    *(uint8_t*)0x7fff001fef92 = t641;
    *(uint8_t*)0x7fff001fef91 = t642;
    *(uint64_t*)0x7fff001fef90 = v7590;

    // 0x142c05535: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v7794;

    // 0x142c05566: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7837;

    // 0x14049aa68: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x14049aa6d;

    // 0x14049aa75: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x14049aa79;

    // 0x140023bd4: push r14
    *(uint8_t*)0x7fff001feff7 = t650;
    *(uint8_t*)0x7fff001feff6 = t651;
    *(uint8_t*)0x7fff001feff5 = t652;
    *(uint8_t*)0x7fff001feff4 = t653;
    *(uint8_t*)0x7fff001feff3 = t654;
    *(uint8_t*)0x7fff001feff2 = t655;
    *(uint8_t*)0x7fff001feff1 = t656;
    *(uint64_t*)0x7fff001feff0 = v8088;

    // 0x140023bd6: push rsi
    *(uint8_t*)0x7fff001fefef = t657;
    *(uint8_t*)0x7fff001fefee = t658;
    *(uint8_t*)0x7fff001fefed = t659;
    *(uint8_t*)0x7fff001fefec = t660;
    *(uint8_t*)0x7fff001fefeb = t661;
    *(uint8_t*)0x7fff001fefea = t662;
    *(uint8_t*)0x7fff001fefe9 = t663;
    *(uint64_t*)0x7fff001fefe8 = v8096;

    // 0x140023bd7: push rdi
    *(uint8_t*)0x7fff001fefe7 = t664;
    *(uint8_t*)0x7fff001fefe6 = t665;
    *(uint8_t*)0x7fff001fefe5 = t666;
    *(uint8_t*)0x7fff001fefe4 = t667;
    *(uint8_t*)0x7fff001fefe3 = t668;
    *(uint8_t*)0x7fff001fefe2 = t669;
    *(uint8_t*)0x7fff001fefe1 = t670;
    *(uint64_t*)0x7fff001fefe0 = v8128;

    // 0x140023bd8: push rbx
    *(uint8_t*)0x7fff001fefdf = t671;
    *(uint8_t*)0x7fff001fefde = t672;
    *(uint8_t*)0x7fff001fefdd = t673;
    *(uint8_t*)0x7fff001fefdc = t674;
    *(uint8_t*)0x7fff001fefdb = t675;
    *(uint8_t*)0x7fff001fefda = t676;
    *(uint8_t*)0x7fff001fefd9 = t677;
    *(uint64_t*)0x7fff001fefd8 = v8126;

    // 0x140023c16: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff067 = t678;
    *(uint8_t*)0x7fff001ff066 = t679;
    *(uint8_t*)0x7fff001ff065 = t680;
    *(uint8_t*)0x7fff001ff064 = t681;
    *(uint8_t*)0x7fff001ff063 = t682;
    *(uint8_t*)0x7fff001ff062 = t683;
    *(uint8_t*)0x7fff001ff061 = t684;
    *(uint64_t*)0x7fff001ff060 = v8132;

    // 0x140023c51: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x3c;
    *(uint64_t*)0x7fff001fefa8 = 0x140023c53;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t685;
    *(uint8_t*)0x7fff001fefa6 = t686;
    *(uint8_t*)0x7fff001fefa5 = t687;
    *(uint8_t*)0x7fff001fefa4 = t688;
    *(uint8_t*)0x7fff001fefa3 = t689;
    *(uint8_t*)0x7fff001fefa2 = t690;
    *(uint8_t*)0x7fff001fefa1 = t691;
    *(uint64_t*)0x7fff001fefa0 = v8112;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8276;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t692;
    *(uint8_t*)0x7fff001fef96 = t693;
    *(uint8_t*)0x7fff001fef95 = t694;
    *(uint8_t*)0x7fff001fef94 = t695;
    *(uint8_t*)0x7fff001fef93 = t696;
    *(uint8_t*)0x7fff001fef92 = t697;
    *(uint8_t*)0x7fff001fef91 = t698;
    *(uint64_t*)0x7fff001fef90 = v8110;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v8086;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t699;
    *(uint8_t*)0x7fff001fef86 = t700;
    *(uint8_t*)0x7fff001fef85 = t701;
    *(uint8_t*)0x7fff001fef84 = t702;
    *(uint8_t*)0x7fff001fef83 = t703;
    *(uint8_t*)0x7fff001fef82 = t704;
    *(uint8_t*)0x7fff001fef81 = t705;
    *(uint64_t*)0x7fff001fef80 = v8210;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t706;
    *(uint8_t*)0x7fff001fef7e = t707;
    *(uint8_t*)0x7fff001fef7d = t708;
    *(uint8_t*)0x7fff001fef7c = t709;
    *(uint8_t*)0x7fff001fef7b = t710;
    *(uint8_t*)0x7fff001fef7a = t711;
    *(uint8_t*)0x7fff001fef79 = t712;
    *(uint64_t*)0x7fff001fef78 = v8293;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t713;
    *(uint8_t*)0x7fff001fef76 = t714;
    *(uint8_t*)0x7fff001fef75 = t715;
    *(uint8_t*)0x7fff001fef74 = t716;
    *(uint8_t*)0x7fff001fef73 = t717;
    *(uint8_t*)0x7fff001fef72 = t718;
    *(uint8_t*)0x7fff001fef71 = t719;
    *(uint64_t*)0x7fff001fef70 = v8118;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t720;
    *(uint8_t*)0x7fff001fef6e = t721;
    *(uint8_t*)0x7fff001fef6d = t722;
    *(uint8_t*)0x7fff001fef6c = t723;
    *(uint8_t*)0x7fff001fef6b = t724;
    *(uint8_t*)0x7fff001fef6a = t725;
    *(uint8_t*)0x7fff001fef69 = t726;
    *(uint64_t*)0x7fff001fef68 = v8300;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t727;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t729;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t730;
    *(uint8_t*)0x7fff001fef06 = t731;
    *(uint8_t*)0x7fff001fef05 = t732;
    *(uint8_t*)0x7fff001fef04 = t733;
    *(uint8_t*)0x7fff001fef03 = t734;
    *(uint8_t*)0x7fff001fef02 = t735;
    *(uint8_t*)0x7fff001fef01 = t736;
    *(uint64_t*)0x7fff001fef00 = v8493;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t737;
    *(uint8_t*)0x7fff001feefe = t738;
    *(uint8_t*)0x7fff001feefd = t739;
    *(uint8_t*)0x7fff001feefc = t740;
    *(uint8_t*)0x7fff001feefb = t741;
    *(uint8_t*)0x7fff001feefa = t742;
    *(uint8_t*)0x7fff001feef9 = t743;
    *(uint64_t*)0x7fff001feef8 = v8432;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t706;
    *(uint8_t*)0x7fff001feef6 = t707;
    *(uint8_t*)0x7fff001feef5 = t708;
    *(uint8_t*)0x7fff001feef4 = t709;
    *(uint8_t*)0x7fff001feef3 = t710;
    *(uint8_t*)0x7fff001feef2 = t711;
    *(uint8_t*)0x7fff001feef1 = t712;
    *(uint64_t*)0x7fff001feef0 = v8293;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t744;
    *(uint8_t*)0x7fff001feeee = t745;
    *(uint8_t*)0x7fff001feeed = t746;
    *(uint8_t*)0x7fff001feeec = t747;
    *(uint8_t*)0x7fff001feeeb = t748;
    *(uint8_t*)0x7fff001feeea = t749;
    *(uint8_t*)0x7fff001feee9 = t750;
    *(uint64_t*)0x7fff001feee8 = v8504;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t751;
    *(uint8_t*)0x7fff001feeb6 = t752;
    *(uint8_t*)0x7fff001feeb5 = t753;
    *(uint8_t*)0x7fff001feeb4 = t754;
    *(uint8_t*)0x7fff001feeb3 = t755;
    *(uint8_t*)0x7fff001feeb2 = t756;
    *(uint8_t*)0x7fff001feeb1 = t757;
    *(uint64_t*)0x7fff001feeb0 = v8685;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8722;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t758;
    *(uint8_t*)0x7fff001feea6 = t759;
    *(uint8_t*)0x7fff001feea5 = t760;
    *(uint8_t*)0x7fff001feea4 = t761;
    *(uint8_t*)0x7fff001feea3 = t762;
    *(uint8_t*)0x7fff001feea2 = t763;
    *(uint8_t*)0x7fff001feea1 = t764;
    *(uint64_t*)0x7fff001feea0 = v8735;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t765;
```
