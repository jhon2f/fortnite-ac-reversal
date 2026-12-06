# Devirtualized pseudocode — chain driver_14044a575

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044a575` |
| seed | `0x48bf4fce050b4c7c` |
| insns_emulated | `4000` |
| expected_insns | `1725` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1686 |
| raw mem_writes | 5866 |
| stmts after lifting | 3348 |
| constant-only writes before fold | 1824 |
| constant-only writes after fold  | 1824 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 1247 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.05 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256d0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2805 - v2888)
    t3 = (v2971 - v2916)
    t4 = (v2989 + v2866)
    t5 = (v2888 - v2996)
    t6 = (v3012 + v3004)
    t7 = zext<?>(v3022)
    t8 = concat(extract<63:8>(v3023), 0x1)
    t9 = (v3047 + v2996)
   t10 = (v4851 ^ v4849)
   t11 = (v4853 * v4849)
   t12 = (v4864 >> 0x3c)
   t13 = (v4873 >> 0x20)
   t14 = (v4875 >> (zext<64>(extract<7:0>(v4866)) & 0x3f))
   t15 = (v4882 ^ v4860)
   t16 = (v4898 ^ v4896)
   t17 = (v4900 * v4896)
   t18 = (v4911 >> 0x3c)
   t19 = (v4920 >> 0x20)
   t20 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t21 = (v4889 * v4849)
   t22 = (v4929 ^ v4907)
   t23 = (v4940 * v4896)
   t24 = (v4936 ^ v4947)
   t25 = (v4960 ^ v4958)
   t26 = (v4962 * v4958)
   t27 = (v4973 >> 0x3c)
   t28 = (v4982 >> 0x20)
   t29 = (v4984 >> (zext<64>(extract<7:0>(v4975)) & 0x3f))
   t30 = (v4998 ^ v4951)
   t31 = (v4991 ^ v4969)
   t32 = (v5007 * v4958)
   t33 = (v5014 ^ v4947)
   t34 = (v5025 ^ v5018)
   t35 = (v5027 | v5000)
   t36 = concat(extract<63:8>(v5049), ((v5054 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v5049), (((v5054 == 1) ? 0x1 : 0x0) & 0x1))
   t38 = (v5067 ^ v5065)
   t39 = (v5069 * v5065)
   t40 = (v5080 >> 0x3c)
   t41 = (v5089 >> 0x20)
   t42 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t43 = (v5098 ^ v5076)
   t44 = (v5105 * v5065)
   t45 = (v5112 ^ v4947)
   t46 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5138)
   t48 = zext<?>(v5141)
   t49 = (v3472 ^ v5151)
   t50 = (v5153 * v5151)
   t51 = (v5164 >> 0x3c)
   t52 = (v5173 >> 0x20)
   t53 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
   t54 = (v5182 ^ v5160)
   t55 = (v5189 * v5151)
   t56 = (v5196 ^ v4947)
   t57 = (v5200 - v4379)
   t58 = (v5215 - v5223)
   t59 = (v5225 - v5034)
   t60 = (v5241 + v5233)
   t61 = (v5243 * v5149)
   t62 = (v5277 + v5296)
   t63 = (v4788 | v5149)
   t64 = (v5396 | v5389)
   t65 = (v5403 * v5325)
   t66 = concat(extract<63:8>(v5427), 0x63)
   t67 = concat(extract<63:8>(v5427), 0x9c)
   t68 = (v5475 * v5468)
   t69 = (v5481 + v5477)
   t70 = (v5483 * v3448)
   t71 = (v5508 * v5468)
   t72 = (v5669 + v5688)
   t73 = (v5690 & v5677)
   t74 = (v5688 >> 0x29)
   t75 = zext<?>(v5766)
   t76 = (v5692 - v5775)
   t77 = (v5791 + v5783)
   t78 = (v5767 << 0x29)
   t79 = (v5793 + v5801)
   t80 = (v5816 + v5775)
   t81 = (v5828 - v5820)
   t82 = (v5840 + v5820)
   t83 = (v5852 - v5844)
   t84 = (v5862 + v5844)
   t85 = (v5864 + v5874)
   t86 = (v6172 * v5149)
   t87 = (v6224 + v6180)
   t88 = (v6240 + v6232)
   t89 = (v6242 + v5300)
   t90 = (v6297 + v6293)
   t91 = (v6410 & v6293)
   t92 = (v6425 + v6425)
   t93 = (v6406 - v6432)
   t94 = (v6448 >> 0x27)
   t95 = (v6297 >> 0x27)
   t96 = zext<?>(v6477)
   t97 = (v6487 & v6485)
   t98 = (v6408 & v6485)
   t99 = (v6412 >> 0x28)
  t100 = (v6450 >> 0x28)
  t101 = zext<?>(v6525)
  t102 = (v6440 & v6485)
  t103 = zext<?>(v6549)
  t104 = (v6550 << 0x28)
  t105 = (v6571 | v6534)
  t106 = (v6691 + v7017)
  t107 = (v7083 - v6676)
  t108 = (v7096 - v7057)
  t109 = (v7112 + v7104)
  t110 = concat(extract<63:8>(v7104), 0x0)
  t111 = (v7057 + v6676)
  t112 = (v8335 ^ v8331)
  t113 = (v8337 * v8331)
  t114 = (v8348 >> 0x3c)
  t115 = (v8357 >> 0x20)
  t116 = (v8359 >> (zext<64>(extract<7:0>(v8350)) & 0x3f))
  t117 = (v8375 ^ v8373)
  t118 = (v8379 * v8373)
  t119 = (v8390 >> 0x3c)
  t120 = (v8399 >> 0x20)
  t121 = (v8401 >> (zext<64>(extract<7:0>(v8392)) & 0x3f))
  t122 = (v8366 ^ v8344)
  t123 = (v8415 * v8331)
  t124 = (v8408 ^ v8386)
  t125 = (v8426 * v8373)
  t126 = (v8439 ^ v8437)
  t127 = (v8441 * v8437)
  t128 = (v8452 >> 0x3c)
  t129 = (v8461 >> 0x20)
  t130 = (v8463 >> (zext<64>(extract<7:0>(v8454)) & 0x3f))
  t131 = (v8470 ^ v8448)
  t132 = (v8477 * v8437)
  t133 = (v8484 ^ v8422)
  t134 = (v8497 ^ v8495)
  t135 = (v8499 * v8495)
  t136 = (v8510 >> 0x3c)
  t137 = (v8519 >> 0x20)
  t138 = (v8521 >> (zext<64>(extract<7:0>(v8512)) & 0x3f))
  t139 = (v8535 ^ v8488)
  t140 = (v8528 ^ v8506)
  t141 = (v8544 * v8495)
  t142 = (v8551 ^ v8422)
  t143 = (v8562 ^ v8555)
  t144 = (v8433 ^ v8422)
  t145 = (v8589 + v8571)
  t146 = (v8564 | v8537)
  t147 = concat(0x0, ((v8611 == 1) ? 0x1 : 0x0))
  t148 = (v8617 ^ v8615)
  t149 = (v8619 * v8615)
  t150 = (v8630 >> 0x3c)
  t151 = (v8639 >> 0x20)
  t152 = (v8641 >> (zext<64>(extract<7:0>(v8632)) & 0x3f))
  t153 = (v8648 ^ v8626)
  t154 = (v8655 * v8615)
  t155 = (v8662 ^ v8422)
  t156 = concat(0x0, ((v8681 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v8687)
  t158 = (v8591 * v8695)
  t159 = (v8921 - v8893)
  t160 = (v8931 + v8893)
  t161 = (v9122 - v9129)
  t162 = (v9145 + v9137)
  t163 = (v9171 ^ v9167)
  t164 = (v9173 * v9167)
  t165 = (v9184 >> 0x3c)
  t166 = (v9193 >> 0x20)
  t167 = (v9195 >> (zext<64>(extract<7:0>(v9186)) & 0x3f))
  t168 = (v9202 ^ v9180)
  t169 = (v9218 ^ v9216)
  t170 = (v9220 * v9216)
  t171 = (v9231 >> 0x3c)
  t172 = (v9240 >> 0x20)
  t173 = (v9242 >> (zext<64>(extract<7:0>(v9233)) & 0x3f))
  t174 = (v9209 * v9167)
  t175 = (v9249 ^ v9227)
  t176 = (v9260 * v9216)
  t177 = (v9256 ^ v9267)
  t178 = (v9280 ^ v9278)
  t179 = (v9282 * v9278)
  t180 = (v9293 >> 0x3c)
  t181 = (v9302 >> 0x20)
  t182 = (v9304 >> (zext<64>(extract<7:0>(v9295)) & 0x3f))
  t183 = (v9318 ^ v9271)
  t184 = (v9311 ^ v9289)
  t185 = (v9327 * v9278)
  t186 = (v9334 ^ v9267)
  t187 = (v9345 ^ v9338)
  t188 = (v9347 | v9320)
  t189 = (v9363 ^ v9361)
  t190 = (v9365 * v9361)
  t191 = (v9376 >> 0x3c)
  t192 = (v9385 >> 0x20)
  t193 = (v9387 >> (zext<64>(extract<7:0>(v9378)) & 0x3f))
  t194 = (v9394 ^ v9372)
  t195 = (v9401 * v9361)
  t196 = (v9408 ^ v9267)
  t197 = (v9419 ^ v9412)
  t198 = (v9439 - v9159)
  t199 = (v9421 | v9354)
  t200 = concat(0x0, ((v9471 == 1) ? 0x1 : 0x0))
  t201 = (v9499 ^ v9497)
  t202 = (v9501 * v9497)
  t203 = (v9512 >> 0x3c)
  t204 = (v9521 >> 0x20)
  t205 = (v9523 >> (zext<64>(extract<7:0>(v9514)) & 0x3f))
  t206 = (v9530 ^ v9508)
  t207 = (v9537 * v9497)
  t208 = (v9544 ^ v9267)
  t209 = (v9566 - v9159)
  t210 = (v9584 + v9576)
  t211 = (v9598 ^ v9594)
  t212 = (v9600 * v9594)
  t213 = (v9611 >> 0x3c)
  t214 = (v9620 >> 0x20)
  t215 = (v9622 >> (zext<64>(extract<7:0>(v9613)) & 0x3f))
  t216 = (v9629 ^ v9607)
  t217 = (v9645 ^ v9643)
  t218 = (v9647 * v9643)
  t219 = (v9658 >> 0x3c)
  t220 = (v9667 >> 0x20)
  t221 = (v9669 >> (zext<64>(extract<7:0>(v9660)) & 0x3f))
  t222 = (v9636 * v9594)
  t223 = (v9676 ^ v9654)
  t224 = (v9687 * v9643)
  t225 = (v9683 ^ v9694)
  t226 = (v9707 ^ v9705)
  t227 = (v9709 * v9705)
  t228 = (v9720 >> 0x3c)
  t229 = (v9729 >> 0x20)
  t230 = (v9731 >> (zext<64>(extract<7:0>(v9722)) & 0x3f))
  t231 = (v9745 ^ v9698)
  t232 = (v9738 ^ v9716)
  t233 = (v9754 * v9705)
  t234 = (v9761 ^ v9694)
  t235 = (v9772 ^ v9765)
  t236 = (v9774 | v9747)
  t237 = (v9790 ^ v9788)
  t238 = (v9792 * v9788)
  t239 = (v9803 >> 0x3c)
  t240 = (v9812 >> 0x20)
  t241 = (v9814 >> (zext<64>(extract<7:0>(v9805)) & 0x3f))
  t242 = (v9821 ^ v9799)
  t243 = (v9828 * v9788)
  t244 = (v9835 ^ v9694)
  t245 = (v9846 ^ v9839)
  t246 = (v9880 - v9872)
  t247 = (v9848 | v9781)
  t248 = concat(0x0, ((v9912 == 1) ? 0x1 : 0x0))
  t249 = (v9933 ^ v9931)
  t250 = (v9935 * v9931)
  t251 = (v9946 >> 0x3c)
  t252 = (v9955 >> 0x20)
  t253 = (v9957 >> (zext<64>(extract<7:0>(v9948)) & 0x3f))
  t254 = (v9964 ^ v9942)
  t255 = (v9971 * v9931)
  t256 = (v9978 ^ v9694)
  t257 = (v10000 - v9159)
  t258 = (v10034 + v10026)
  t259 = (v9872 + v6558)
  t260 = (v10060 + v10052)
  t261 = (v10106 - v10108)
  t262 = (v10110 + v10097)
  t263 = -(v10108)
  t264 = (v10118 - v10171)
  t265 = (v10194 + v10186)
  t266 = (v10108 + v10210)
  t267 = -(v10210)
  t268 = (v10298 + v10296)
  t269 = (v10286 + v10312)
  t270 = (v10314 - v10308)
  t271 = (v10322 + v10294)
  t272 = (v10338 * v10312)
  t273 = (v10340 + v10296)
  t274 = (v10344 - v10308)
  t275 = (v10360 + v10308)
  t276 = (v10444 + v10436)
  t277 = zext<?>(v10481)
  t278 = zext<?>(v10489)
  t279 = zext<?>(v10515)
  t280 = (v10530 >> 0x1e)
  t281 = zext<?>(v10559)
  t282 = zext<?>(v10562)
  t283 = concat(0x0, (((~(v10579) & ~(v10583)) == 1) ? 0x1 : 0x0))
  t284 = concat(0x0, (((~(v10596) & ~(v10600)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v10604)
  t286 = zext<?>(v10615)
  t287 = zext<?>(v10623)
  t288 = zext<?>(v10632)
  t289 = zext<?>(v10641)
  t290 = (v10633 << 0x1e)
  t291 = (v10663 >> 0x3c)
  t292 = concat(0x0, extract<7:0>(v10665))
  t293 = concat(0x0, (((~(v10690) & ~(v10694)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v10698)
  t295 = concat(extract<63:8>(v10699), ((v10712 == 1) ? 0x1 : 0x0))
  t296 = concat(0x0, ((((~(v10579) & ~(v10583)) == 1) ? 0x1 : 0x0) & ((v10712 == 1) ? 0x1 : 0x0)))
  t297 = concat(0x0, (((((~(v10579) & ~(v10583)) == 1) ? 0x1 : 0x0) & ((v10712 == 1) ? 0x1 : 0x0)) | (((~(v10690) & ~(v10694)) == 1) ? 0x1 : 0x0)))
  t298 = concat(0x367266ba0b890a, (((~(v10732) & ~(v10736)) == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v10763)
  t300 = zext<?>(v10772)
  t301 = concat(0xdb630851878340, ((v10786 == 1) ? 0x1 : 0x0))
  t302 = concat(0x0, (extract<7:0>(v10665) + (((((~(v10579) & ~(v10583)) == 1) ? 0x1 : 0x0) & ((v10712 == 1) ? 0x1 : 0x0)) | (((~(v10690) & ~(v10694)) == 1) ? 0x1 : 0x0))))
  t303 = concat(0x0, ((((~(v10596) & ~(v10600)) == 1) ? 0x1 : 0x0) & ((v10786 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x0, (((((~(v10596) & ~(v10600)) == 1) ? 0x1 : 0x0) & ((v10786 == 1) ? 0x1 : 0x0)) | (((~(v10732) & ~(v10736)) == 1) ? 0x1 : 0x0)))
  t305 = concat(0x0, ((((((~(v10596) & ~(v10600)) == 1) ? 0x1 : 0x0) & ((v10786 == 1) ? 0x1 : 0x0)) | (((~(v10732) & ~(v10736)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10665)))
  t306 = concat(0x0, ((extract<7:0>(v10665) + (((((~(v10579) & ~(v10583)) == 1) ? 0x1 : 0x0) & ((v10712 == 1) ? 0x1 : 0x0)) | (((~(v10690) & ~(v10694)) == 1) ? 0x1 : 0x0))) - ((((((~(v10596) & ~(v10600)) == 1) ? 0x1 : 0x0) & ((v10786 == 1) ? 0x1 : 0x0)) | (((~(v10732) & ~(v10736)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10665))))
  t307 = (v10836 & v10656)
  t308 = zext<?>(v10846)
  t309 = (v10847 << 0x3c)
  t310 = (v10838 | v10849)
  t311 = (v10863 + v10856)
  t312 = (v10879 - v10875)
  t313 = (v10875 + v6997)
  t314 = (v10897 + v10889)
  t315 = (v11069 - v11076)
  t316 = (v11086 + v11078)
  t317 = (v11100 - v11076)
  t318 = (v11102 - v11096)
  t319 = (v11122 + v11076)
  t320 = concat(extract<63:8>(v11076), 0x0)
  t321 = (v11288 - v10856)
  t322 = -(v11321)
  t323 = (v11331 + v11321)
  t324 = (v11343 * v11345)
  t325 = (v11345 - v11335)
  t326 = (v11347 - v11335)
  t327 = (v11432 + v11430)
  t328 = (v11464 + v11456)
  t329 = (v11521 + v11430)
  t330 = (v11525 + v9548)
  t331 = (v11545 + v11430)
  t332 = (v11563 + v11555)
  t333 = (v11547 + v8571)
  t334 = (v11638 * v11640)
  t335 = (v11646 * v11640)
  t336 = (v11652 + v11648)
  t337 = (v11648 - v11662)
  t338 = (v11674 + v11666)
  t339 = (v11696 + v11688)
  t340 = (v11718 + v11710)
  t341 = (v11740 + v11732)
  t342 = (v11762 + v11754)
  t343 = (v11642 + v6635)
  t344 = (v11776 + v11662)
  t345 = (v11832 + v11824)
  t346 = (v11834 + v11182)
  t347 = (v12016 * v12014)
  t348 = (v12022 >> 0x20)
  t349 = (v12031 >> 0x3c)
  t350 = (v12024 >> (zext<64>(extract<7:0>(v12033)) & 0x3f))
  t351 = (v12040 ^ v12018)
  t352 = (v12049 * v12014)
  t353 = (v12056 ^ v12010)
  t354 = (v12012 << 0x30)
  t355 = (v12067 | v11906)
  t356 = (v12081 * v12060)
  t357 = -(v12083)
  t358 = (v12099 * v12060)
  t359 = (v12105 ^ v12010)
  t360 = (v12107 ^ v12101)
  t361 = (v12121 * v12060)
  t362 = (v12127 - v12123)
  t363 = extract<63:56>(v2048)
  t364 = extract<55:48>(v2048)
  t365 = extract<47:40>(v2048)
  t366 = extract<39:32>(v2048)
  t367 = extract<31:24>(v2048)
  t368 = extract<23:16>(v2048)
  t369 = extract<15:8>(v2048)
  t370 = extract<63:56>(v2050)
  t371 = extract<55:48>(v2050)
  t372 = extract<47:40>(v2050)
  t373 = extract<39:32>(v2050)
  t374 = extract<31:24>(v2050)
  t375 = extract<23:16>(v2050)
  t376 = extract<15:8>(v2050)
  t377 = extract<63:56>(v2054)
  t378 = extract<55:48>(v2054)
  t379 = extract<47:40>(v2054)
  t380 = extract<39:32>(v2054)
  t381 = extract<31:24>(v2054)
  t382 = extract<23:16>(v2054)
  t383 = extract<15:8>(v2054)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2053)
  t406 = extract<55:48>(v2053)
  t407 = extract<47:40>(v2053)
  t408 = extract<39:32>(v2053)
  t409 = extract<31:24>(v2053)
  t410 = extract<23:16>(v2053)
  t411 = extract<15:8>(v2053)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2057)
  t420 = extract<55:48>(v2057)
  t421 = extract<47:40>(v2057)
  t422 = extract<39:32>(v2057)
  t423 = extract<31:24>(v2057)
  t424 = extract<23:16>(v2057)
  t425 = extract<15:8>(v2057)
  t426 = extract<63:56>(v2403)
  t427 = extract<55:48>(v2403)
  t428 = extract<47:40>(v2403)
  t429 = extract<39:32>(v2403)
  t430 = extract<31:24>(v2403)
  t431 = extract<23:16>(v2403)
  t432 = extract<15:8>(v2403)
  t433 = extract<63:56>(v2059)
  t434 = extract<55:48>(v2059)
  t435 = extract<47:40>(v2059)
  t436 = extract<39:32>(v2059)
  t437 = extract<31:24>(v2059)
  t438 = extract<23:16>(v2059)
  t439 = extract<15:8>(v2059)
  t440 = extract<63:56>(v2049)
  t441 = extract<55:48>(v2049)
  t442 = extract<47:40>(v2049)
  t443 = extract<39:32>(v2049)
  t444 = extract<31:24>(v2049)
  t445 = extract<23:16>(v2049)
  t446 = extract<15:8>(v2049)
  t447 = extract<63:56>(v2805)
  t448 = extract<55:48>(v2805)
  t449 = extract<47:40>(v2805)
  t450 = extract<39:32>(v2805)
  t451 = extract<31:24>(v2805)
  t452 = extract<23:16>(v2805)
  t453 = extract<15:8>(v2805)
  t454 = extract<63:56>(v2866)
  t455 = extract<55:48>(v2866)
  t456 = extract<47:40>(v2866)
  t457 = extract<39:32>(v2866)
  t458 = extract<31:24>(v2866)
  t459 = extract<23:16>(v2866)
  t460 = extract<15:8>(v2866)
  t461 = extract<31:0>(v2830)
  t462 = extract<63:56>(v3435)
  t463 = extract<55:48>(v3435)
  t464 = extract<47:40>(v3435)
  t465 = extract<39:32>(v3435)
  t466 = extract<31:24>(v3435)
  t467 = extract<23:16>(v3435)
  t468 = extract<15:8>(v3435)
  t469 = (v5116 - v5123)
  t470 = (((v5054 == 1) ? 0x1 : 0x0) & 0x1)
  t471 = zext<?>(v5137)
  t472 = (extract<31:0>(v5135) & v5138)
  t473 = extract<63:56>(v5149)
  t474 = extract<55:48>(v5149)
  t475 = extract<47:40>(v5149)
  t476 = extract<39:32>(v5149)
  t477 = extract<31:24>(v5141)
  t478 = extract<23:16>(v5141)
  t479 = extract<15:8>(v5141)
  t480 = extract<63:56>(v5300)
  t481 = extract<55:48>(v5300)
  t482 = extract<47:40>(v5300)
  t483 = extract<39:32>(v5300)
  t484 = extract<31:24>(v5300)
  t485 = extract<23:16>(v5300)
  t486 = extract<15:8>(v5300)
  t487 = extract<63:56>(v5308)
  t488 = extract<55:48>(v5308)
  t489 = extract<47:40>(v5308)
  t490 = extract<39:32>(v5308)
  t491 = extract<31:24>(v5308)
  t492 = extract<23:16>(v5308)
  t493 = extract<15:8>(v5308)
  t494 = extract<63:56>(v5427)
  t495 = extract<55:48>(v5427)
  t496 = extract<47:40>(v5427)
  t497 = extract<39:32>(v5427)
  t498 = extract<31:24>(v5427)
  t499 = extract<23:16>(v5427)
  t500 = extract<15:8>(v5427)
  t501 = extract<63:56>(v5491)
  t502 = extract<55:48>(v5491)
  t503 = extract<47:40>(v5491)
  t504 = extract<39:32>(v5491)
  t505 = extract<31:24>(v5491)
  t506 = extract<23:16>(v5491)
  t507 = extract<15:8>(v5491)
  t508 = extract<63:56>(v5520)
  t509 = extract<55:48>(v5520)
  t510 = extract<47:40>(v5520)
  t511 = extract<39:32>(v5520)
  t512 = extract<31:24>(v5520)
  t513 = extract<23:16>(v5520)
  t514 = extract<15:8>(v5520)
  t515 = (v5692 - v5681)
  t516 = (extract<31:0>(v5744) + zext<?>(v5760))
  t517 = extract<63:56>(v5878)
  t518 = extract<55:48>(v5878)
  t519 = extract<47:40>(v5878)
  t520 = extract<39:32>(v5878)
  t521 = extract<31:24>(v5878)
  t522 = extract<23:16>(v5878)
  t523 = extract<15:8>(v5878)
  t524 = extract<63:56>(v6266)
  t525 = extract<55:48>(v6266)
  t526 = extract<47:40>(v6266)
  t527 = extract<39:32>(v6266)
  t528 = extract<31:24>(v6266)
  t529 = extract<23:16>(v6266)
  t530 = extract<15:8>(v6266)
  t531 = extract<63:56>(v6297)
  t532 = extract<55:48>(v6297)
  t533 = extract<47:40>(v6297)
  t534 = extract<39:32>(v6297)
  t535 = extract<31:24>(v6297)
  t536 = extract<23:16>(v6297)
  t537 = extract<15:8>(v6297)
  t538 = extract<63:56>(v6293)
  t539 = extract<55:48>(v6293)
  t540 = extract<47:40>(v6293)
  t541 = extract<39:32>(v6293)
  t542 = extract<31:24>(v6293)
  t543 = extract<23:16>(v6293)
  t544 = extract<15:8>(v6293)
  t545 = (extract<31:0>(v6470) & extract<31:0>(v6463))
  t546 = (v6496 - v6489)
  t547 = ((extract<31:0>(v6510) + extract<31:0>(v6503)) + zext<?>(v6519))
  t548 = (v6496 - v6534)
  t549 = (v6525 - (v6477 + zext<?>(v6543)))
  t550 = extract<63:56>(v6558)
  t551 = extract<55:48>(v6558)
  t552 = extract<47:40>(v6558)
  t553 = extract<39:32>(v6558)
  t554 = extract<31:24>(v6558)
  t555 = extract<23:16>(v6558)
  t556 = extract<15:8>(v6558)
  t557 = extract<63:56>(v6578)
  t558 = extract<55:48>(v6578)
  t559 = extract<47:40>(v6578)
  t560 = extract<39:32>(v6578)
  t561 = extract<31:24>(v6578)
  t562 = extract<23:16>(v6578)
  t563 = extract<15:8>(v6578)
  t564 = extract<63:56>(v6596)
  t565 = extract<55:48>(v6596)
  t566 = extract<47:40>(v6596)
  t567 = extract<39:32>(v6596)
  t568 = extract<31:24>(v6596)
  t569 = extract<23:16>(v6596)
  t570 = extract<15:8>(v6596)
  t571 = extract<63:56>(v6609)
  t572 = extract<55:48>(v6609)
  t573 = extract<47:40>(v6609)
  t574 = extract<39:32>(v6609)
  t575 = extract<31:24>(v6609)
  t576 = extract<23:16>(v6609)
  t577 = extract<15:8>(v6609)
  t578 = extract<63:56>(v6622)
  t579 = extract<55:48>(v6622)
  t580 = extract<47:40>(v6622)
  t581 = extract<39:32>(v6622)
  t582 = extract<31:24>(v6622)
  t583 = extract<23:16>(v6622)
  t584 = extract<15:8>(v6622)
  t585 = extract<63:56>(v6663)
  t586 = extract<55:48>(v6663)
  t587 = extract<47:40>(v6663)
  t588 = extract<39:32>(v6663)
  t589 = extract<31:24>(v6663)
  t590 = extract<23:16>(v6663)
  t591 = extract<15:8>(v6663)
  t592 = extract<63:56>(v6678)
  t593 = extract<55:48>(v6678)
  t594 = extract<47:40>(v6678)
  t595 = extract<39:32>(v6678)
  t596 = extract<31:24>(v6678)
  t597 = extract<23:16>(v6678)
  t598 = extract<15:8>(v6678)
  t599 = extract<63:56>(v7036)
  t600 = extract<55:48>(v7036)
  t601 = extract<47:40>(v7036)
  t602 = extract<39:32>(v7036)
  t603 = extract<31:24>(v7036)
  t604 = extract<23:16>(v7036)
  t605 = extract<15:8>(v7036)
  t606 = extract<63:56>(v6676)
  t607 = extract<55:48>(v6676)
  t608 = extract<47:40>(v6676)
  t609 = extract<39:32>(v6676)
  t610 = extract<31:24>(v6676)
  t611 = extract<23:16>(v6676)
  t612 = extract<15:8>(v6676)
  t613 = extract<63:56>(v8571)
  t614 = extract<55:48>(v8571)
  t615 = extract<47:40>(v8571)
  t616 = extract<39:32>(v8571)
  t617 = extract<31:24>(v8571)
  t618 = extract<23:16>(v8571)
  t619 = extract<15:8>(v8571)
  t620 = (v8666 - v8673)
  t621 = (extract<31:0>(v8685) & extract<31:0>(v8613))
  t622 = extract<63:56>(v8688)
  t623 = extract<55:48>(v8688)
  t624 = extract<47:40>(v8688)
  t625 = extract<39:32>(v8688)
  t626 = extract<31:24>(v8687)
  t627 = extract<23:16>(v8687)
  t628 = extract<15:8>(v8687)
  t629 = extract<63:56>(v9548)
  t630 = extract<55:48>(v9548)
  t631 = extract<47:40>(v9548)
  t632 = extract<39:32>(v9548)
  t633 = extract<31:24>(v9548)
  t634 = extract<23:16>(v9548)
  t635 = extract<15:8>(v9548)
  t636 = extract<63:56>(v9982)
  t637 = extract<55:48>(v9982)
  t638 = extract<47:40>(v9982)
  t639 = extract<39:32>(v9982)
  t640 = extract<31:24>(v9982)
  t641 = extract<23:16>(v9982)
  t642 = extract<15:8>(v9982)
  t643 = extract<63:56>(v10074)
  t644 = extract<55:48>(v10074)
  t645 = extract<47:40>(v10074)
  t646 = extract<39:32>(v10074)
  t647 = extract<31:24>(v10074)
  t648 = extract<23:16>(v10074)
  t649 = extract<15:8>(v10074)
  t650 = extract<63:56>(v10458)
  t651 = extract<55:48>(v10458)
  t652 = extract<47:40>(v10458)
  t653 = extract<39:32>(v10458)
  t654 = extract<31:24>(v10458)
  t655 = extract<23:16>(v10458)
  t656 = extract<15:8>(v10458)
  t657 = extract<31:0>(v10479)
  t658 = (v10489 & 0x3fffffff)
  t659 = extract<31:0>(v10534)
  t660 = -(v10515)
  t661 = (v10559 + extract<31:0>(v10585))
  t662 = (v10604 & 0x3fffffff)
  t663 = (v10604 - v10562)
  t664 = (v10623 - extract<31:0>(v10602))
  t665 = (0x3fffffff & v10632)
  t666 = -(v10615)
  t667 = (extract<31:0>(v10534) + extract<31:0>(v10585))
  t668 = (v10698 & 0x3fffffff)
  t669 = (v10641 - v10615)
  t670 = (v10562 + extract<31:0>(v10602))
  t671 = -(v10763)
  t672 = (v10772 & 0x3fffffff)
  t673 = ((extract<7:0>(v10665) + (((((~(v10579) & ~(v10583)) == 1) ? 0x1 : 0x0) & ((v10712 == 1) ? 0x1 : 0x0)) | (((~(v10690) & ~(v10694)) == 1) ? 0x1 : 0x0))) - ((((((~(v10596) & ~(v10600)) == 1) ? 0x1 : 0x0) & ((v10786 == 1) ? 0x1 : 0x0)) | (((~(v10732) & ~(v10736)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10665)))
  t674 = zext<?>(v10845)
  t675 = extract<63:56>(v11182)
  t676 = extract<55:48>(v11182)
  t677 = extract<47:40>(v11182)
  t678 = extract<39:32>(v11182)
  t679 = extract<31:24>(v11182)
  t680 = extract<23:16>(v11182)
  t681 = extract<15:8>(v11182)
  t682 = extract<63:56>(v10267)
  t683 = extract<55:48>(v10267)
  t684 = extract<47:40>(v10267)
  t685 = extract<39:32>(v10267)
  t686 = extract<31:24>(v10267)
  t687 = extract<23:16>(v10267)
  t688 = extract<15:8>(v10267)
  t689 = extract<63:56>(v11206)
  t690 = extract<55:48>(v11206)
  t691 = extract<47:40>(v11206)
  t692 = extract<39:32>(v11206)
  t693 = extract<31:24>(v11206)
  t694 = extract<23:16>(v11206)
  t695 = extract<15:8>(v11206)
  t696 = extract<63:56>(v10985)
  t697 = extract<55:48>(v10985)
  t698 = extract<47:40>(v10985)
  t699 = extract<39:32>(v10985)
  t700 = extract<31:24>(v10985)
  t701 = extract<23:16>(v10985)
  t702 = extract<15:8>(v10985)
  t703 = extract<63:56>(v11130)
  t704 = extract<55:48>(v11130)
  t705 = extract<47:40>(v11130)
  t706 = extract<39:32>(v11130)
  t707 = extract<31:24>(v11130)
  t708 = extract<23:16>(v11130)
  t709 = extract<15:8>(v11130)
  t710 = extract<63:56>(v11302)
  t711 = extract<55:48>(v11302)
  t712 = extract<47:40>(v11302)
  t713 = extract<39:32>(v11302)
  t714 = extract<31:24>(v11302)
  t715 = extract<23:16>(v11302)
  t716 = extract<15:8>(v11302)
  t717 = extract<63:56>(v11393)
  t718 = extract<55:48>(v11393)
  t719 = extract<47:40>(v11393)
  t720 = extract<39:32>(v11393)
  t721 = extract<31:24>(v11393)
  t722 = extract<23:16>(v11393)
  t723 = extract<15:8>(v11393)
  t724 = extract<63:56>(v11619)
  t725 = extract<55:48>(v11619)
  t726 = extract<47:40>(v11619)
  t727 = extract<39:32>(v11619)
  t728 = extract<31:24>(v11619)
  t729 = extract<23:16>(v11619)
  t730 = extract<15:8>(v11619)
  t731 = extract<63:56>(v11888)
  t732 = extract<55:48>(v11888)
  t733 = extract<47:40>(v11888)
  t734 = extract<39:32>(v11888)
  t735 = extract<31:24>(v11888)
  t736 = extract<23:16>(v11888)
  t737 = extract<15:8>(v11888)
  t738 = extract<63:56>(v11896)
  t739 = extract<55:48>(v11896)
  t740 = extract<47:40>(v11896)
  t741 = extract<39:32>(v11896)
  t742 = extract<31:24>(v11896)
  t743 = extract<23:16>(v11896)
  t744 = extract<15:8>(v11896)
  t745 = extract<63:56>(v11928)
  t746 = extract<55:48>(v11928)
  t747 = extract<47:40>(v11928)
  t748 = extract<39:32>(v11928)
  t749 = extract<31:24>(v11928)
  t750 = extract<23:16>(v11928)
  t751 = extract<15:8>(v11928)
  t752 = extract<63:56>(v11926)
  t753 = extract<55:48>(v11926)
  t754 = extract<47:40>(v11926)
  t755 = extract<39:32>(v11926)
  t756 = extract<31:24>(v11926)
  t757 = extract<23:16>(v11926)
  t758 = extract<15:8>(v11926)
  t759 = extract<7:0>(v12074)
  t760 = (0x2 * extract<7:0>(v12074))
  t761 = (0x3 * extract<7:0>(v12074))
  t762 = (0x4 * extract<7:0>(v12074))
  t763 = (0x5 * extract<7:0>(v12074))
  t764 = (0x6 * extract<7:0>(v12074))
  t765 = (0x7 * extract<7:0>(v12074))
  t766 = (0x8 * extract<7:0>(v12074))
  t767 = (0x9 * extract<7:0>(v12074))
  t768 = (0xa * extract<7:0>(v12074))
  t769 = (0xb * extract<7:0>(v12074))
  t770 = (0xc * extract<7:0>(v12074))
  t771 = (0xd * extract<7:0>(v12074))
  t772 = (0xe * extract<7:0>(v12074))
  t773 = (0xf * extract<7:0>(v12074))
  t774 = (0x10 * extract<7:0>(v12074))
  t775 = (0x11 * extract<7:0>(v12074))
  t776 = (0x12 * extract<7:0>(v12074))
  t777 = (0x13 * extract<7:0>(v12074))
  t778 = (0x14 * extract<7:0>(v12074))
  t779 = (0x15 * extract<7:0>(v12074))
  t780 = (0x16 * extract<7:0>(v12074))
  t781 = (0x17 * extract<7:0>(v12074))
  t782 = (0x18 * extract<7:0>(v12074))
  t783 = (0x19 * extract<7:0>(v12074))
  t784 = (0x1a * extract<7:0>(v12074))
  t785 = (0x1b * extract<7:0>(v12074))
  t786 = (0x1c * extract<7:0>(v12074))
  t787 = (0x1d * extract<7:0>(v12074))
  t788 = (0x1e * extract<7:0>(v12074))
  t789 = (0x1f * extract<7:0>(v12074))
  t790 = (0x20 * extract<7:0>(v12074))
  t791 = (0x21 * extract<7:0>(v12074))
  t792 = (0x22 * extract<7:0>(v12074))
  t793 = (0x23 * extract<7:0>(v12074))
  t794 = (0x24 * extract<7:0>(v12074))
  t795 = (0x25 * extract<7:0>(v12074))
  t796 = (0x26 * extract<7:0>(v12074))
  t797 = (0x27 * extract<7:0>(v12074))
  t798 = (0x28 * extract<7:0>(v12074))
  t799 = (0x29 * extract<7:0>(v12074))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142c1baac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141654bf0: mov rbp, rsp
    rbp = v2770;

    // 0x141654bfa: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141654c09: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141654c18: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141654c2d: setb bl
    rbx = t1;

    // 0x141654c49: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141654c7f: imul rdx, rax
    rdx = v2908;

    // 0x141654cb6: sub r8, rcx
    r8 = t2;

    // 0x141654cb9: sub r8, rdx
    r8 = t3;

    // 0x141654cc9: add rdx, r9
    rdx = t4;

    // 0x141654ccc: sub rcx, rdx
    rcx = t5;

    // 0x141654cd9: add rsi, rcx
    rsi = t6;

    // 0x141654cdc: mov ecx, ebx
    rcx = t7;

    // 0x141654cde: or cl, r10b
    rcx = t8;

    // 0x141654ce1: mov rax, r10
    rax = v2969;

    // 0x141654cec: imul r9, rsi
    r9 = v3014;

    // 0x141654cf0: add r9, rdx
    r9 = t9;

    // 0x141654cf3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141654d05: mov r11, rsi
    r11 = v3059;

    // 0x141654d08: xor r11, rdx
    r11 = v3061;

    // 0x141654d0f: mov rcx, r11
    rcx = v3072;

    // 0x141654d16: mov r10, r11
    r10 = v3072;

    // 0x141654d2d: mov rbx, rsi
    rbx = v3059;

    // 0x141654d30: xor rbx, r11
    rbx = v3108;

    // 0x141654d37: mov rcx, rbx
    rcx = v3119;

    // 0x141654d3e: mov r14, rbx
    r14 = v3119;

    // 0x141654d53: mov r15, r14
    r15 = v3159;

    // 0x141654d60: mov r11, rsi
    r11 = v3059;

    // 0x141654d63: xor r11, rdx
    r11 = v3165;

    // 0x141654d6a: mov rcx, r11
    rcx = v3176;

    // 0x141654d71: mov r14, r11
    r14 = v3176;

    // 0x141654d9c: mov r11, rsi
    r11 = v3059;

    // 0x141654d9f: xor r11, rdx
    r11 = v3232;

    // 0x141654da6: mov rcx, r11
    rcx = v3243;

    // 0x141654dad: mov r14, r11
    r14 = v3243;

    // 0x141654dce: imul r8, rax
    r8 = v2979;

    // 0x141654dfd: mov rbx, rsi
    rbx = v3059;

    // 0x141654e00: xor rbx, r11
    rbx = v3347;

    // 0x141654e07: mov rcx, rbx
    rcx = v3358;

    // 0x141654e0e: mov r15, rbx
    r15 = v3358;

    // 0x141654e32: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141654e3a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141654e59: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x141654e86: mov r9, rcx
    r9 = v3489;

    // 0x141654e89: mov r11, rcx
    r11 = v3489;

    // 0x141654e8c: xor r9, r8
    r9 = v3493;

    // 0x141654e93: mov rcx, r9
    rcx = v3506;

    // 0x141654e9a: mov rdi, r9
    rdi = v3506;

    // 0x141654ea7: mov rbx, r10
    rbx = v3535;

    // 0x141654ec2: mov r10, r11
    r10 = v3497;

    // 0x141654ec5: xor r10, r9
    r10 = v3566;

    // 0x141654ecc: mov rcx, r10
    rcx = v3577;

    // 0x141654ed3: mov r8, r10
    r8 = v3577;

    // 0x141654ef1: mov r10, r11
    r10 = v3497;

    // 0x141654ef4: mov r14, r11
    r14 = v3497;

    // 0x141654ef7: xor r10, r9
    r10 = v3624;

    // 0x141654efe: mov rcx, r10
    rcx = v3637;

    // 0x141654f05: mov r11, r10
    r11 = v3637;

    // 0x141654f42: mov r15, qword ptr [rbp - 0x10]
    r15 = v2853;

    // 0x141654f5a: sub r8, rdx
    r8 = v3750;

    // 0x141654f5d: imul r8, rcx
    r8 = v3752;

    // 0x141654f61: or rax, r9
    rax = v3706;

    // 0x141654f71: mov r10, r14
    r10 = v3628;

    // 0x141654f7b: xor r10, r9
    r10 = v3773;

    // 0x141654f82: mov rcx, r10
    rcx = v3795;

    // 0x141654f89: mov r11, r10
    r11 = v3795;

    // 0x141654fc1: mov rax, r9
    rax = v3875;

    // 0x141654fd2: mov r10, r14
    r10 = v3628;

    // 0x141654fd5: xor r10, r9
    r10 = v3895;

    // 0x141654fdc: mov rcx, r10
    rcx = v3906;

    // 0x141654fe3: mov rbx, r10
    rbx = v3906;

    // 0x141654ffe: add r8, rdx
    r8 = v3760;

    // 0x141655001: mov rcx, rbx
    rcx = v3946;

    // 0x14165501e: mov r9, rsi
    r9 = v3059;

    // 0x141655021: xor r9, rdi
    r9 = v3992;

    // 0x141655028: mov rcx, r9
    rcx = v4003;

    // 0x14165502f: mov rdx, r9
    rdx = v4003;

    // 0x141655036: shr rdx, cl
    rdx = v4018;

    // 0x141655046: mov rbx, rsi
    rbx = v3059;

    // 0x141655049: xor rbx, r9
    rbx = v4039;

    // 0x141655050: mov rcx, rbx
    rcx = v4050;

    // 0x141655057: mov r10, rbx
    r10 = v4050;

    // 0x141655079: mov r9, rsi
    r9 = v3059;

    // 0x14165507c: xor r9, rdi
    r9 = v4101;

    // 0x141655083: mov rcx, r9
    rcx = v4112;

    // 0x14165508a: mov rbx, r9
    rbx = v4112;

    // 0x1416550b8: imul r14, rax
    r14 = v3984;

    // 0x1416550d3: mov rdi, rsi
    rdi = v3059;

    // 0x1416550d6: xor rdi, rax
    rdi = v4208;

    // 0x1416550dd: mov rcx, rdi
    rcx = v4219;

    // 0x1416550e4: mov r9, rdi
    r9 = v4219;

    // 0x141655116: mov r9, rcx
    r9 = v4292;

    // 0x141655127: xor rsi, rax
    rsi = v4312;

    // 0x14165512e: mov rcx, rsi
    rcx = v4321;

    // 0x141655135: mov rdi, rsi
    rdi = v4321;

    // 0x141655150: mov rax, rdi
    rax = v4361;

    // 0x14165516d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3474;

    // 0x141655171: mov rdx, r8
    rdx = v4409;

    // 0x141655174: xor rdx, rsi
    rdx = v4407;

    // 0x14165517b: mov rcx, rdx
    rcx = v4420;

    // 0x141655182: mov rax, rdx
    rax = v4420;

    // 0x141655199: mov r10, r8
    r10 = v4409;

    // 0x14165519c: xor r10, rdi
    r10 = v4456;

    // 0x1416551a3: mov rcx, r10
    rcx = v4467;

    // 0x1416551aa: mov rdx, r10
    rdx = v4467;

    // 0x1416551b1: shr rdx, cl
    rdx = v4482;

    // 0x1416551cc: mov rdi, r8
    rdi = v4409;

    // 0x1416551cf: xor rdi, rsi
    rdi = v4518;

    // 0x1416551d6: mov rcx, rdi
    rcx = v4529;

    // 0x1416551dd: mov r10, rdi
    r10 = v4529;

    // 0x141655213: mov r15, qword ptr [rbp - 0x18]
    r15 = v2969;

    // 0x141655222: lea r13, [r14 + rbx]
    r13 = v4379;

    // 0x141655233: imul rsi, rdi
    rsi = v4628;

    // 0x141655237: mov r9, rsi
    r9 = v4636;

    // 0x14165523e: or rax, rcx
    rax = v4560;

    // 0x14165524e: mov rdi, r8
    rdi = v4409;

    // 0x141655251: xor rdi, rsi
    rdi = v4662;

    // 0x141655258: mov rcx, rdi
    rcx = v4673;

    // 0x14165525f: mov r10, rdi
    r10 = v4673;

    // 0x141655294: mov r10, r8
    r10 = v4409;

    // 0x141655297: xor r10, rdi
    r10 = v4746;

    // 0x14165529e: mov rcx, r10
    rcx = v4757;

    // 0x1416552a5: mov r8, r10
    r8 = v4757;

    // 0x1416552bf: mov rax, r8
    rax = v4806;

    // 0x1416552c5: sub rax, rbx
    rax = v4815;

    // 0x1416552e2: mov rax, r12
    rax = v3472;

    // 0x1416552e5: xor rax, r9
    rax = t10;

    // 0x1416552e8: imul rax, r9
    rax = t11;

    // 0x1416552ec: mov rcx, rax
    rcx = v4860;

    // 0x1416552ef: shr rcx, 0x3c
    rcx = t12;

    // 0x1416552f3: mov r10, rax
    r10 = v4860;

    // 0x1416552f6: shr r10, 0x20
    r10 = t13;

    // 0x1416552fa: shr r10, cl
    r10 = t14;

    // 0x1416552fd: xor r10, rax
    r10 = t15;

    // 0x14165530a: mov rax, r12
    rax = v3472;

    // 0x14165530d: xor rax, rsi
    rax = t16;

    // 0x141655310: imul rax, rsi
    rax = t17;

    // 0x141655314: mov rcx, rax
    rcx = v4907;

    // 0x141655317: shr rcx, 0x3c
    rcx = t18;

    // 0x14165531b: mov rdx, rax
    rdx = v4907;

    // 0x14165531e: shr rdx, 0x20
    rdx = t19;

    // 0x141655322: shr rdx, cl
    rdx = t20;

    // 0x141655325: imul r10, r9
    r10 = t21;

    // 0x141655329: xor rdx, rax
    rdx = t22;

    // 0x14165532c: imul rdx, rsi
    rdx = t23;

    // 0x141655330: xor r10, rdx
    r10 = t24;

    // 0x14165533d: mov rsi, r12
    rsi = v3472;

    // 0x141655340: xor rsi, rax
    rsi = t25;

    // 0x141655343: imul rsi, rax
    rsi = t26;

    // 0x141655347: mov rcx, rsi
    rcx = v4969;

    // 0x14165534a: shr rcx, 0x3c
    rcx = t27;

    // 0x14165534e: mov r9, rsi
    r9 = v4969;

    // 0x141655351: shr r9, 0x20
    r9 = t28;

    // 0x141655355: shr r9, cl
    r9 = t29;

    // 0x141655362: xor rcx, r10
    rcx = t30;

    // 0x141655365: xor r9, rsi
    r9 = t31;

    // 0x141655368: imul r9, rax
    r9 = t32;

    // 0x14165536c: xor r9, rdx
    r9 = t33;

    // 0x141655379: xor rax, r9
    rax = t34;

    // 0x14165537c: imul rdi, r11
    rdi = v4841;

    // 0x141655384: or rax, rcx
    rax = t35;

    // 0x141655387: sete al
    rax = t36;

    // 0x14165538a: and al, r15b
    rax = t37;

    // 0x141655397: mov r10, r12
    r10 = v3472;

    // 0x14165539a: xor r10, rsi
    r10 = t38;

    // 0x14165539d: imul r10, rsi
    r10 = t39;

    // 0x1416553a1: mov rcx, r10
    rcx = v5076;

    // 0x1416553a4: shr rcx, 0x3c
    rcx = t40;

    // 0x1416553a8: mov r9, r10
    r9 = v5076;

    // 0x1416553ab: shr r9, 0x20
    r9 = t41;

    // 0x1416553af: shr r9, cl
    r9 = t42;

    // 0x1416553b2: xor r9, r10
    r9 = t43;

    // 0x1416553b5: imul r9, rsi
    r9 = t44;

    // 0x1416553b9: xor r9, rdx
    r9 = t45;

    // 0x1416553ce: sete cl
    rcx = t46;

    // 0x1416553d1: movzx eax, al
    rax = t47;

    // 0x1416553d4: and ecx, eax
    rcx = t48;

    // 0x1416553d6: mov r9, rcx
    r9 = v5142;

    // 0x1416553e3: xor r12, rax
    r12 = t49;

    // 0x1416553e6: imul r12, rax
    r12 = t50;

    // 0x1416553ea: mov rcx, r12
    rcx = v5160;

    // 0x1416553ed: shr rcx, 0x3c
    rcx = t51;

    // 0x1416553f1: mov rsi, r12
    rsi = v5160;

    // 0x1416553f4: shr rsi, 0x20
    rsi = t52;

    // 0x1416553f8: shr rsi, cl
    rsi = t53;

    // 0x1416553fb: xor rsi, r12
    rsi = t54;

    // 0x1416553fe: imul rsi, rax
    rsi = t55;

    // 0x141655402: xor rsi, rdx
    rsi = t56;

    // 0x141655405: sub rsi, r14
    rsi = t57;

    // 0x141655408: sub rsi, rbx
    rsi = v5207;

    // 0x14165540b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4636;

    // 0x14165540f: sub rsi, rcx
    rsi = t58;

    // 0x141655412: sub rsi, rdi
    rsi = t59;

    // 0x14165541f: add rax, rsi
    rax = t60;

    // 0x14165543d: imul rax, r9
    rax = t61;

    // 0x141655441: add rcx, rax
    rcx = t62;

    // 0x141655444: mov rdi, rcx
    rdi = v5300;

    // 0x14165544b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3435;

    // 0x141655452: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3474;

    // 0x141655456: sub rdx, rsi
    rdx = v5321;

    // 0x141655459: mov rax, qword ptr [rbp - 0x48]
    rax = v4268;

    // 0x141655464: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3851;

    // 0x141655468: or rcx, qword ptr [rbp - 0x78]
    rcx = v3706;

    // 0x141655471: or rcx, qword ptr [rbp - 0x80]
    rcx = v3668;

    // 0x141655482: or r11, r9
    r11 = t63;

    // 0x141655485: or rax, qword ptr [rbp - 0x10]
    rax = v4611;

    // 0x141655489: or rax, r11
    rax = t64;

    // 0x14165548c: imul rax, rdx
    rax = t65;

    // 0x141655490: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x14165549b: add rax, rsi
    rax = v5410;

    // 0x14165549e: mov rdx, rsi
    rdx = v5323;

    // 0x1416554a6: mov al, byte ptr [rbp - 1]
    rax = t66;

    // 0x1416554a9: not al
    rax = t67;

    // 0x1416554b1: or rax, qword ptr [rbp - 0xc8]
    rax = v2939;

    // 0x1416554b8: or rax, r11
    rax = v5389;

    // 0x1416554c5: imul rcx, rax
    rcx = t68;

    // 0x1416554d3: add rsi, rcx
    rsi = t69;

    // 0x1416554d6: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t70;

    // 0x1416554e3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2805;

    // 0x1416554ea: sub rcx, rdx
    rcx = v5506;

    // 0x1416554ed: imul rcx, rax
    rcx = t71;

    // 0x1416554f1: add rcx, rdx
    rcx = v5516;

    // 0x141655517: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3628;

    // 0x14165551e: mov rdi, rdx
    rdi = v5551;

    // 0x141655521: xor rdi, rsi
    rdi = v5549;

    // 0x141655528: mov rcx, rdi
    rcx = v5562;

    // 0x14165552f: mov r9, rdi
    r9 = v5562;

    // 0x14165554a: xor rdx, rsi
    rdx = v5602;

    // 0x141655551: mov rcx, rdx
    rcx = v5611;

    // 0x141655558: mov rdi, rdx
    rdi = v5611;

    // 0x141655590: mov r9, rcx
    r9 = v5669;

    // 0x141655596: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2866;

    // 0x14165559d: lea rbx, [rcx + r14]
    rbx = t72;

    // 0x1416555a1: and rbx, rsi
    rbx = t73;

    // 0x1416555a4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3535;

    // 0x1416555af: mov r13, qword ptr [rbp - 0x28]
    r13 = v3422;

    // 0x1416555b3: add rax, r13
    rax = v5705;

    // 0x1416555c3: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3732;

    // 0x1416555ca: imul rdi, r15
    rdi = v5717;

    // 0x1416555ce: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3875;

    // 0x1416555d2: mov rsi, rdx
    rsi = v5731;

    // 0x1416555d5: mov r11, qword ptr [rbp - 0x50]
    r11 = v4292;

    // 0x1416555d9: or rsi, r11
    rsi = v5733;

    // 0x1416555dc: shr r14, 0x29
    r14 = t74;

    // 0x1416555e7: adc ecx, r14d
    rcx = t75;

    // 0x1416555ed: sub rbx, rdi
    rbx = t76;

    // 0x1416555fa: add rax, rbx
    rax = t77;

    // 0x1416555fd: shl rcx, 0x29
    rcx = t78;

    // 0x141655601: add rax, rcx
    rax = t79;

    // 0x141655604: imul rax, rsi
    rax = v5808;

    // 0x141655608: add rax, rdi
    rax = t80;

    // 0x141655615: sub rcx, rax
    rcx = t81;

    // 0x141655618: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4611;

    // 0x14165561c: imul rcx, rdi
    rcx = v5830;

    // 0x141655620: add rcx, rax
    rcx = t82;

    // 0x14165562d: sub rax, rcx
    rax = t83;

    // 0x14165563a: add rsi, rcx
    rsi = t84;

    // 0x14165563d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4788;

    // 0x141655641: imul rax, rbx
    rax = v5854;

    // 0x141655645: add rsi, rax
    rsi = t85;

    // 0x14165565a: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2792;

    // 0x14165566b: mov r9, rdx
    r9 = v5731;

    // 0x14165566e: imul rax, rdx
    rax = v5909;

    // 0x141655672: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4361;

    // 0x14165567c: mov rdx, rcx
    rdx = v5933;

    // 0x141655690: add rcx, rax
    rcx = v5919;

    // 0x1416556a0: imul rax, rdi
    rax = v5967;

    // 0x1416556a4: mov rdx, rdi
    rdx = v5838;

    // 0x1416556bd: imul rsi, rbx
    rsi = v5999;

    // 0x141655702: lea rsi, [rdi + rcx]
    rsi = v6068;

    // 0x141655706: imul rsi, r15
    rsi = v6070;

    // 0x14165571a: imul r8, r9
    r8 = v6086;

    // 0x141655732: sub rdi, r9
    rdi = v6098;

    // 0x141655738: imul rcx, rdx
    rcx = v6128;

    // 0x14165574c: imul r11, rbx
    r11 = v6150;

    // 0x141655760: imul rbx, qword ptr [rbp - 0x40]
    rbx = t86;

    // 0x141655765: add rax, r14
    rax = v5899;

    // 0x14165576e: add rax, r9
    rax = v6200;

    // 0x141655777: add rax, rbx
    rax = t87;

    // 0x141655784: add rcx, rax
    rcx = t88;

    // 0x141655787: add rcx, qword ptr [rbp - 0x18]
    rcx = t89;

    // 0x141655792: pop rbp
    rbp = v2057;

    // 0x1409c0ab8: mov rbp, rsp
    rbp = v6271;

    // 0x1409c0ac2: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1409c0aca: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1409c0ad2: mov r10, qword ptr [r12 + 0x100]
    r10 = v5520;

    // 0x1409c0ada: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v6037;

    // 0x1409c0b1b: mov r8, rsi
    r8 = v6343;

    // 0x1409c0b25: mov rcx, r8
    rcx = v6358;

    // 0x1409c0b38: imul rdi, r14
    rdi = v6378;

    // 0x1409c0b42: lea rcx, [r10 + rdx]
    rcx = t90;

    // 0x1409c0b46: mov rdi, rcx
    rdi = v6406;

    // 0x1409c0b49: mov r9, r10
    r9 = v6297;

    // 0x1409c0b4c: mov rbx, r10
    rbx = v6297;

    // 0x1409c0b56: and r9, rdx
    r9 = t91;

    // 0x1409c0b59: add r9, r9
    r9 = t92;

    // 0x1409c0b5c: sub rcx, r9
    rcx = t93;

    // 0x1409c0b5f: mov r9, rdx
    r9 = v6293;

    // 0x1409c0b62: mov r13, rdx
    r13 = v6293;

    // 0x1409c0b69: shr r9, 0x27
    r9 = t94;

    // 0x1409c0b6d: shr r10, 0x27
    r10 = t95;

    // 0x1409c0b71: and r10d, r9d
    r10 = t96;

    // 0x1409c0b7e: mov r11, rbx
    r11 = v6412;

    // 0x1409c0b81: and r11, r9
    r11 = t97;

    // 0x1409c0b84: and rdi, r9
    rdi = t98;

    // 0x1409c0b87: shr rbx, 0x28
    rbx = t99;

    // 0x1409c0b8b: shr r13, 0x28
    r13 = t100;

    // 0x1409c0b92: adc r13d, ebx
    r13 = t101;

    // 0x1409c0b95: and rcx, r9
    rcx = t102;

    // 0x1409c0b9b: sbb r13d, r10d
    r13 = t103;

    // 0x1409c0b9e: mov rdi, qword ptr [r12]
    rdi = v5308;

    // 0x1409c0ba9: shl r13, 0x28
    r13 = t104;

    // 0x1409c0bad: or r13, rcx
    r13 = t105;

    // 0x1409c0bb7: mov rcx, qword ptr [r12 + 8]
    rcx = v5427;

    // 0x1409c0bc3: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1409c0bcf: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1409c0bd8: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1409c0be0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1409c0bfb: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1409c0c0a: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1409c0c12: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1409c0c21: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1409c0c44: mov rax, r8
    rax = v6358;

    // 0x1409c0c74: imul r9, r14
    r9 = v6727;

    // 0x1409c0c78: mov r13, qword ptr [rbp - 0x18]
    r13 = v6295;

    // 0x1409c0c88: mov rbx, rax
    rbx = v6754;

    // 0x1409c0cb3: mov rdi, r8
    rdi = v6358;

    // 0x1409c0cc6: imul r9, r14
    r9 = v6855;

    // 0x1409c0cfc: mov rcx, r8
    rcx = v6358;

    // 0x1409c0d0f: imul rdi, r14
    rdi = v6941;

    // 0x1409c0d5d: add rdx, rcx
    rdx = t106;

    // 0x1409c0d86: mov rax, rsi
    rax = v6343;

    // 0x1409c0d8d: sub rax, r11
    rax = t107;

    // 0x1409c0d90: sub rax, rcx
    rax = t108;

    // 0x1409c0d9d: add rdi, rax
    rdi = t109;

    // 0x1409c0da0: mov al, byte ptr [rbp - 1]
    rax = t110;

    // 0x1409c0da3: or al, dl
    rax = t110;

    // 0x1409c0da5: mov r9, rdx
    r9 = v7081;

    // 0x1409c0db3: add rcx, r11
    rcx = t111;

    // 0x1409c0db6: add rcx, rdi
    rcx = v7150;

    // 0x1409c0ddf: mov rcx, rsi
    rcx = v7198;

    // 0x1409c0df9: add rdx, rdi
    rdx = v7230;

    // 0x1409c0e28: add rdx, rcx
    rdx = v7288;

    // 0x1409c0e5c: mov rdi, r14
    rdi = v6341;

    // 0x1409c0e63: imul rdx, r14
    rdx = v7354;

    // 0x1409c0e87: mov rax, r10
    rax = v6635;

    // 0x1409c0eaf: sub r8, rcx
    r8 = v7469;

    // 0x1409c0ec2: add rdx, rcx
    rdx = v7495;

    // 0x1409c0ec9: add rdx, rax
    rdx = v7503;

    // 0x1409c0f01: mov rdx, rcx
    rdx = v7573;

    // 0x1409c0f09: mov r8, qword ptr [rbp - 0x68]
    r8 = v6637;

    // 0x1409c0f0d: mov r14, r8
    r14 = v7585;

    // 0x1409c0f1a: imul rdx, rdi
    rdx = v7581;

    // 0x1409c0f34: mov r12, rax
    r12 = v7625;

    // 0x1409c0f46: add r12, rax
    r12 = v7660;

    // 0x1409c0f50: mov rdi, r10
    rdi = v7683;

    // 0x1409c0f57: add rdi, r12
    rdi = v7675;

    // 0x1409c0f96: mov rsi, rdx
    rsi = v7724;

    // 0x1409c1007: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7625;

    // 0x1409c100f: mov r14, qword ptr [rbp - 0x68]
    r14 = v6637;

    // 0x1409c1013: mov rax, r14
    rax = v7996;

    // 0x1409c1025: mov rcx, rdx
    rcx = v7724;

    // 0x1409c102f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7706;

    // 0x1409c109c: mov rdx, rax
    rdx = v8224;

    // 0x1409c10a6: mov rax, qword ptr [rbp - 0x50]
    rax = v7416;

    // 0x1409c10ad: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7610;

    // 0x1409c10dd: add rax, rcx
    rax = v8292;

    // 0x1409c10f1: mov r9, qword ptr [rbp - 0x80]
    r9 = v6676;

    // 0x1409c10f5: mov rsi, r9
    rsi = v8333;

    // 0x1409c10f8: xor rsi, rdx
    rsi = t112;

    // 0x1409c10fb: imul rsi, rdx
    rsi = t113;

    // 0x1409c10ff: mov rcx, rsi
    rcx = v8344;

    // 0x1409c1102: shr rcx, 0x3c
    rcx = t114;

    // 0x1409c1106: mov rax, rsi
    rax = v8344;

    // 0x1409c1109: shr rax, 0x20
    rax = t115;

    // 0x1409c110d: shr rax, cl
    rax = t116;

    // 0x1409c111a: mov r8, r9
    r8 = v8333;

    // 0x1409c111d: mov r10, r9
    r10 = v8333;

    // 0x1409c1120: xor r8, rdi
    r8 = t117;

    // 0x1409c1123: imul r8, rdi
    r8 = t118;

    // 0x1409c1127: mov rcx, r8
    rcx = v8386;

    // 0x1409c112a: shr rcx, 0x3c
    rcx = t119;

    // 0x1409c112e: mov r9, r8
    r9 = v8386;

    // 0x1409c1131: shr r9, 0x20
    r9 = t120;

    // 0x1409c1135: shr r9, cl
    r9 = t121;

    // 0x1409c1138: xor rax, rsi
    rax = t122;

    // 0x1409c113b: imul rax, rdx
    rax = t123;

    // 0x1409c113f: xor r9, r8
    r9 = t124;

    // 0x1409c1142: imul r9, rdi
    r9 = t125;

    // 0x1409c1150: mov rdi, r10
    rdi = v8377;

    // 0x1409c1153: xor rdi, rsi
    rdi = t126;

    // 0x1409c1156: imul rdi, rsi
    rdi = t127;

    // 0x1409c115a: mov rcx, rdi
    rcx = v8448;

    // 0x1409c115d: shr rcx, 0x3c
    rcx = t128;

    // 0x1409c1161: mov rdx, rdi
    rdx = v8448;

    // 0x1409c1164: shr rdx, 0x20
    rdx = t129;

    // 0x1409c1168: shr rdx, cl
    rdx = t130;

    // 0x1409c116b: xor rdx, rdi
    rdx = t131;

    // 0x1409c116e: imul rdx, rsi
    rdx = t132;

    // 0x1409c1172: xor rdx, rax
    rdx = t133;

    // 0x1409c117f: mov rdi, r10
    rdi = v8377;

    // 0x1409c1182: xor rdi, rsi
    rdi = t134;

    // 0x1409c1185: imul rdi, rsi
    rdi = t135;

    // 0x1409c1189: mov rcx, rdi
    rcx = v8506;

    // 0x1409c118c: shr rcx, 0x3c
    rcx = t136;

    // 0x1409c1190: mov r8, rdi
    r8 = v8506;

    // 0x1409c1193: shr r8, 0x20
    r8 = t137;

    // 0x1409c1197: shr r8, cl
    r8 = t138;

    // 0x1409c11a4: xor rcx, rdx
    rcx = t139;

    // 0x1409c11a7: xor r8, rdi
    r8 = t140;

    // 0x1409c11aa: imul r8, rsi
    r8 = t141;

    // 0x1409c11ae: xor r8, rax
    r8 = t142;

    // 0x1409c11bb: xor rdi, r8
    rdi = t143;

    // 0x1409c11be: xor r9, rax
    r9 = t144;

    // 0x1409c11cf: add rdx, r9
    rdx = t145;

    // 0x1409c11d4: or rdi, rcx
    rdi = t146;

    // 0x1409c11d7: sete sil
    rsi = t147;

    // 0x1409c11e5: mov r8, r10
    r8 = v8377;

    // 0x1409c11e8: xor r8, rdi
    r8 = t148;

    // 0x1409c11eb: imul r8, rdi
    r8 = t149;

    // 0x1409c11ef: mov rcx, r8
    rcx = v8626;

    // 0x1409c11f2: shr rcx, 0x3c
    rcx = t150;

    // 0x1409c11f6: mov r9, r8
    r9 = v8626;

    // 0x1409c11f9: shr r9, 0x20
    r9 = t151;

    // 0x1409c11fd: shr r9, cl
    r9 = t152;

    // 0x1409c1200: xor r9, r8
    r9 = t153;

    // 0x1409c1203: imul r9, rdi
    r9 = t154;

    // 0x1409c1207: xor r9, rax
    r9 = t155;

    // 0x1409c121c: sete al
    rax = t156;

    // 0x1409c121f: and eax, esi
    rax = t157;

    // 0x1409c1221: mov r11, rax
    r11 = v8688;

    // 0x1409c1235: mov r8, r14
    r8 = v7996;

    // 0x1409c1238: xor r8, rdi
    r8 = v8708;

    // 0x1409c123f: mov rcx, r8
    rcx = v8719;

    // 0x1409c1246: mov rsi, r8
    rsi = v8719;

    // 0x1409c125a: mov r10, r14
    r10 = v7996;

    // 0x1409c125d: xor r10, r9
    r10 = v8748;

    // 0x1409c1264: mov rcx, r10
    rcx = v8759;

    // 0x1409c126b: mov rax, r10
    rax = v8759;

    // 0x1409c129d: mov rdi, r14
    rdi = v7996;

    // 0x1409c12a0: xor rdi, rsi
    rdi = v8826;

    // 0x1409c12a7: mov rcx, rdi
    rcx = v8837;

    // 0x1409c12ae: mov r9, rdi
    r9 = v8837;

    // 0x1409c12cf: imul rdx, r11
    rdx = t158;

    // 0x1409c12d3: mov r13, qword ptr [rbp - 0x78]
    r13 = v6299;

    // 0x1409c12da: mov r11, qword ptr [rbp - 0x48]
    r11 = v6341;

    // 0x1409c12ef: sub rdi, rdx
    rdi = t159;

    // 0x1409c12f2: imul rdi, rcx
    rdi = v8923;

    // 0x1409c130d: mov r8, r14
    r8 = v7996;

    // 0x1409c1310: xor r8, rsi
    r8 = v8955;

    // 0x1409c1317: mov rcx, r8
    rcx = v8966;

    // 0x1409c131e: mov r9, r8
    r9 = v8966;

    // 0x1409c134e: mov r10, rcx
    r10 = v9047;

    // 0x1409c135b: mov r8, r14
    r8 = v7996;

    // 0x1409c135e: xor r8, rsi
    r8 = v9051;

    // 0x1409c1365: mov rcx, r8
    rcx = v9062;

    // 0x1409c136c: mov r9, r8
    r9 = v9062;

    // 0x1409c138b: add rdi, rdx
    rdi = t160;

    // 0x1409c138e: sub r9, rdi
    r9 = t161;

    // 0x1409c139b: add r12, r9
    r12 = t162;

    // 0x1409c13a2: add r12, rdi
    r12 = v9129;

    // 0x1409c13af: mov r15, qword ptr [rbp - 0x40]
    r15 = v6622;

    // 0x1409c13b3: mov rax, r15
    rax = v9169;

    // 0x1409c13b6: xor rax, rsi
    rax = t163;

    // 0x1409c13b9: imul rax, rsi
    rax = t164;

    // 0x1409c13bd: mov rcx, rax
    rcx = v9180;

    // 0x1409c13c0: shr rcx, 0x3c
    rcx = t165;

    // 0x1409c13c4: mov rdx, rax
    rdx = v9180;

    // 0x1409c13c7: shr rdx, 0x20
    rdx = t166;

    // 0x1409c13cb: shr rdx, cl
    rdx = t167;

    // 0x1409c13ce: xor rdx, rax
    rdx = t168;

    // 0x1409c13db: mov r8, r15
    r8 = v9169;

    // 0x1409c13de: xor r8, rdi
    r8 = t169;

    // 0x1409c13e1: imul r8, rdi
    r8 = t170;

    // 0x1409c13e5: mov rcx, r8
    rcx = v9227;

    // 0x1409c13e8: shr rcx, 0x3c
    rcx = t171;

    // 0x1409c13ec: mov rax, r8
    rax = v9227;

    // 0x1409c13ef: shr rax, 0x20
    rax = t172;

    // 0x1409c13f3: shr rax, cl
    rax = t173;

    // 0x1409c13f6: imul rdx, rsi
    rdx = t174;

    // 0x1409c13fa: xor rax, r8
    rax = t175;

    // 0x1409c13fd: imul rax, rdi
    rax = t176;

    // 0x1409c1401: xor rdx, rax
    rdx = t177;

    // 0x1409c140e: mov rdi, r15
    rdi = v9169;

    // 0x1409c1411: xor rdi, rsi
    rdi = t178;

    // 0x1409c1414: imul rdi, rsi
    rdi = t179;

    // 0x1409c1418: mov rcx, rdi
    rcx = v9289;

    // 0x1409c141b: shr rcx, 0x3c
    rcx = t180;

    // 0x1409c141f: mov r8, rdi
    r8 = v9289;

    // 0x1409c1422: shr r8, 0x20
    r8 = t181;

    // 0x1409c1426: shr r8, cl
    r8 = t182;

    // 0x1409c1433: xor rcx, rdx
    rcx = t183;

    // 0x1409c1436: xor r8, rdi
    r8 = t184;

    // 0x1409c1439: imul r8, rsi
    r8 = t185;

    // 0x1409c143d: xor r8, rax
    r8 = t186;

    // 0x1409c144a: xor rdx, r8
    rdx = t187;

    // 0x1409c144d: or rdx, rcx
    rdx = t188;

    // 0x1409c145a: mov rdi, r15
    rdi = v9169;

    // 0x1409c145d: xor rdi, rsi
    rdi = t189;

    // 0x1409c1460: imul rdi, rsi
    rdi = t190;

    // 0x1409c1464: mov rcx, rdi
    rcx = v9372;

    // 0x1409c1467: shr rcx, 0x3c
    rcx = t191;

    // 0x1409c146b: mov r8, rdi
    r8 = v9372;

    // 0x1409c146e: shr r8, 0x20
    r8 = t192;

    // 0x1409c1472: shr r8, cl
    r8 = t193;

    // 0x1409c1475: xor r8, rdi
    r8 = t194;

    // 0x1409c1478: imul r8, rsi
    r8 = t195;

    // 0x1409c147c: xor r8, rax
    r8 = t196;

    // 0x1409c1489: xor rcx, r8
    rcx = t197;

    // 0x1409c148f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7081;

    // 0x1409c14a0: sub r14, r12
    r14 = t198;

    // 0x1409c14ae: or rcx, rdx
    rcx = t199;

    // 0x1409c14b6: sete cl
    rcx = t200;

    // 0x1409c14bb: mov rbx, rcx
    rbx = v9477;

    // 0x1409c14cc: mov rsi, r15
    rsi = v9169;

    // 0x1409c14cf: xor rsi, rdx
    rsi = t201;

    // 0x1409c14d2: imul rsi, rdx
    rsi = t202;

    // 0x1409c14d6: mov rcx, rsi
    rcx = v9508;

    // 0x1409c14d9: shr rcx, 0x3c
    rcx = t203;

    // 0x1409c14dd: mov rdi, rsi
    rdi = v9508;

    // 0x1409c14e0: shr rdi, 0x20
    rdi = t204;

    // 0x1409c14e4: shr rdi, cl
    rdi = t205;

    // 0x1409c14e7: xor rdi, rsi
    rdi = t206;

    // 0x1409c14ea: imul rdi, rdx
    rdi = t207;

    // 0x1409c14ee: xor rdi, rax
    rdi = t208;

    // 0x1409c14f8: mov rcx, rdi
    rcx = v9548;

    // 0x1409c14fb: sub rcx, r12
    rcx = t209;

    // 0x1409c14fe: sub rcx, r14
    rcx = v9568;

    // 0x1409c150b: add r8, rcx
    r8 = t210;

    // 0x1409c1518: mov r11, qword ptr [rbp - 0x20]
    r11 = v6293;

    // 0x1409c151c: mov rdi, r11
    rdi = v9596;

    // 0x1409c151f: xor rdi, rsi
    rdi = t211;

    // 0x1409c1522: imul rdi, rsi
    rdi = t212;

    // 0x1409c1526: mov rcx, rdi
    rcx = v9607;

    // 0x1409c1529: shr rcx, 0x3c
    rcx = t213;

    // 0x1409c152d: mov rdx, rdi
    rdx = v9607;

    // 0x1409c1530: shr rdx, 0x20
    rdx = t214;

    // 0x1409c1534: shr rdx, cl
    rdx = t215;

    // 0x1409c1537: xor rdx, rdi
    rdx = t216;

    // 0x1409c1544: mov r10, r11
    r10 = v9596;

    // 0x1409c1547: xor r10, rdi
    r10 = t217;

    // 0x1409c154a: imul r10, rdi
    r10 = t218;

    // 0x1409c154e: mov rcx, r10
    rcx = v9654;

    // 0x1409c1551: shr rcx, 0x3c
    rcx = t219;

    // 0x1409c1555: mov r9, r10
    r9 = v9654;

    // 0x1409c1558: shr r9, 0x20
    r9 = t220;

    // 0x1409c155c: shr r9, cl
    r9 = t221;

    // 0x1409c155f: imul rdx, rsi
    rdx = t222;

    // 0x1409c1563: xor r9, r10
    r9 = t223;

    // 0x1409c1566: imul r9, rdi
    r9 = t224;

    // 0x1409c156a: xor rdx, r9
    rdx = t225;

    // 0x1409c1577: mov rdi, r11
    rdi = v9596;

    // 0x1409c157a: xor rdi, rsi
    rdi = t226;

    // 0x1409c157d: imul rdi, rsi
    rdi = t227;

    // 0x1409c1581: mov rcx, rdi
    rcx = v9716;

    // 0x1409c1584: shr rcx, 0x3c
    rcx = t228;

    // 0x1409c1588: mov r10, rdi
    r10 = v9716;

    // 0x1409c158b: shr r10, 0x20
    r10 = t229;

    // 0x1409c158f: shr r10, cl
    r10 = t230;

    // 0x1409c159c: xor rcx, rdx
    rcx = t231;

    // 0x1409c159f: xor r10, rdi
    r10 = t232;

    // 0x1409c15a2: imul r10, rsi
    r10 = t233;

    // 0x1409c15a6: xor r10, r9
    r10 = t234;

    // 0x1409c15b3: xor rdx, r10
    rdx = t235;

    // 0x1409c15b6: or rdx, rcx
    rdx = t236;

    // 0x1409c15c3: mov rdi, r11
    rdi = v9596;

    // 0x1409c15c6: xor rdi, rsi
    rdi = t237;

    // 0x1409c15c9: imul rdi, rsi
    rdi = t238;

    // 0x1409c15cd: mov rcx, rdi
    rcx = v9799;

    // 0x1409c15d0: shr rcx, 0x3c
    rcx = t239;

    // 0x1409c15d4: mov r10, rdi
    r10 = v9799;

    // 0x1409c15d7: shr r10, 0x20
    r10 = t240;

    // 0x1409c15db: shr r10, cl
    r10 = t241;

    // 0x1409c15de: xor r10, rdi
    r10 = t242;

    // 0x1409c15e1: imul r10, rsi
    r10 = t243;

    // 0x1409c15e5: xor r10, r9
    r10 = t244;

    // 0x1409c15f2: xor rcx, r10
    rcx = t245;

    // 0x1409c15f9: mov rax, qword ptr [rbp - 0x58]
    rax = v7456;

    // 0x1409c1606: add r10, r12
    r10 = v9159;

    // 0x1409c1613: sub rbx, r10
    rbx = t246;

    // 0x1409c1622: or rcx, rdx
    rcx = t247;

    // 0x1409c162f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7238;

    // 0x1409c163d: sete r15b
    r15 = t248;

    // 0x1409c164e: mov rsi, r11
    rsi = v9596;

    // 0x1409c1651: xor rsi, rdx
    rsi = t249;

    // 0x1409c1654: imul rsi, rdx
    rsi = t250;

    // 0x1409c1658: mov rcx, rsi
    rcx = v9942;

    // 0x1409c165b: shr rcx, 0x3c
    rcx = t251;

    // 0x1409c165f: mov rax, rsi
    rax = v9942;

    // 0x1409c1662: shr rax, 0x20
    rax = t252;

    // 0x1409c1666: shr rax, cl
    rax = t253;

    // 0x1409c1669: xor rax, rsi
    rax = t254;

    // 0x1409c166c: imul rax, rdx
    rax = t255;

    // 0x1409c1670: xor rax, r9
    rax = t256;

    // 0x1409c167a: mov rcx, rax
    rcx = v9982;

    // 0x1409c167d: sub rcx, r12
    rcx = t257;

    // 0x1409c1680: sub rcx, r14
    rcx = v10002;

    // 0x1409c1683: sub rcx, r8
    rcx = v10010;

    // 0x1409c1686: sub rcx, rbx
    rcx = v10018;

    // 0x1409c1693: add rax, rcx
    rax = t258;

    // 0x1409c1696: add r10, qword ptr [rbp - 0x90]
    r10 = t259;

    // 0x1409c169d: add r10, rbx
    r10 = v10044;

    // 0x1409c16aa: add rcx, r10
    rcx = t260;

    // 0x1409c16b1: add rcx, rax
    rcx = v10062;

    // 0x1409c16c2: mov r8, r13
    r8 = v8897;

    // 0x1409c16c8: mov r13, qword ptr [rbp - 0x70]
    r13 = v6635;

    // 0x1409c16cc: mov rdx, r13
    rdx = v10104;

    // 0x1409c16cf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6596;

    // 0x1409c16d6: sub rdx, r9
    rdx = t261;

    // 0x1409c16d9: add rdx, rax
    rdx = t262;

    // 0x1409c16df: mov r10, r8
    r10 = v10095;

    // 0x1409c16e8: mov rax, rdi
    rax = v9918;

    // 0x1409c16ee: sub rax, r9
    rax = t263;

    // 0x1409c16f1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9093;

    // 0x1409c16f5: or rsi, qword ptr [rbp - 0x18]
    rsi = v8903;

    // 0x1409c16f9: imul rax, rsi
    rax = v10154;

    // 0x1409c1701: sub rdx, rax
    rdx = t264;

    // 0x1409c170e: add r8, rdx
    r8 = t265;

    // 0x1409c1711: mov r14, qword ptr [rbp - 0x38]
    r14 = v9449;

    // 0x1409c1719: add r8, rax
    r8 = v10171;

    // 0x1409c171c: add r9, r8
    r9 = t266;

    // 0x1409c171f: mov r12, qword ptr [rbp - 0x30]
    r12 = v9477;

    // 0x1409c1723: mov rax, r12
    rax = v10226;

    // 0x1409c1726: or rax, qword ptr [rbp - 0x10]
    rax = v9890;

    // 0x1409c172a: or rax, r15
    rax = v9924;

    // 0x1409c1731: neg r8
    r8 = t267;

    // 0x1409c1738: add r8, r9
    r8 = v10218;

    // 0x1409c1748: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7416;

    // 0x1409c175d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6622;

    // 0x1409c1761: add rdx, rcx
    rdx = t268;

    // 0x1409c1764: imul rdx, rsi
    rdx = v10300;

    // 0x1409c1768: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6609;

    // 0x1409c176f: add rbx, r10
    rbx = t269;

    // 0x1409c1772: sub rbx, rdx
    rbx = t270;

    // 0x1409c1775: add rbx, rax
    rbx = t271;

    // 0x1409c1782: imul rax, r10
    rax = t272;

    // 0x1409c1786: add rax, rcx
    rax = t273;

    // 0x1409c1789: sub rax, rdx
    rax = t274;

    // 0x1409c178f: add r9, rdx
    r9 = t275;

    // 0x1409c1792: or r12, r14
    r12 = v10204;

    // 0x1409c1799: mov rcx, rbx
    rcx = v10330;

    // 0x1409c17a0: sub rax, rcx
    rax = v10352;

    // 0x1409c17a3: sub rbx, rcx
    rbx = v10330;

    // 0x1409c17a6: add r9, rcx
    r9 = v10368;

    // 0x1409c17ae: sub rbx, rax
    rbx = v10408;

    // 0x1409c17b1: add r9, rax
    r9 = v10416;

    // 0x1409c17be: add rax, r9
    rax = t276;

    // 0x1409c17c5: add rax, rbx
    rax = v10446;

    // 0x1409c17ce: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6663;

    // 0x1409c17d5: or eax, ecx
    rax = t277;

    // 0x1409c17d7: lea r10d, [rdi + rcx]
    r10 = t278;

    // 0x1409c17db: mov rsi, rcx
    rsi = v10479;

    // 0x1409c17de: mov ecx, r10d
    rcx = t278;

    // 0x1409c17ef: and ecx, r9d
    rcx = t279;

    // 0x1409c17f5: mov rax, rsi
    rax = v10492;

    // 0x1409c17f8: mov r15, rsi
    r15 = v10492;

    // 0x1409c17fb: shr rax, 0x1e
    rax = t280;

    // 0x1409c17ff: mov r13, rdi
    r13 = v9918;

    // 0x1409c180c: lea ebx, [rax + r13]
    rbx = t281;

    // 0x1409c1810: or r13d, eax
    r13 = t282;

    // 0x1409c1818: seta r14b
    r14 = t283;

    // 0x1409c1822: seta r12b
    r12 = t284;

    // 0x1409c1826: add ebx, r14d
    rbx = t285;

    // 0x1409c1829: mov ecx, ebx
    rcx = t285;

    // 0x1409c182b: and ecx, r9d
    rcx = t286;

    // 0x1409c182e: sub ebx, r13d
    rbx = t287;

    // 0x1409c1831: sub ebx, r12d
    rbx = t288;

    // 0x1409c1834: and r9d, ebx
    r9 = t289;

    // 0x1409c1837: shl rbx, 0x1e
    rbx = t290;

    // 0x1409c183b: or r10, rbx
    r10 = v10649;

    // 0x1409c183e: mov rdx, r15
    rdx = v10532;

    // 0x1409c1841: shr rdx, 0x3c
    rdx = t291;

    // 0x1409c184b: or bl, dl
    rbx = t292;

    // 0x1409c184f: seta sil
    rsi = t293;

    // 0x1409c1853: add eax, r14d
    rax = t294;

    // 0x1409c185b: sete al
    rax = t295;

    // 0x1409c185e: and r14b, al
    r14 = t296;

    // 0x1409c1861: or r14b, sil
    r14 = t297;

    // 0x1409c1871: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7307;

    // 0x1409c187c: seta al
    rax = t298;

    // 0x1409c1889: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7515;

    // 0x1409c1890: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8312;

    // 0x1409c189b: add r13d, r12d
    r13 = t299;

    // 0x1409c189e: neg r13d
    r13 = t300;

    // 0x1409c18a8: sete cl
    rcx = t301;

    // 0x1409c18ab: add dil, dl
    rdi = t292;

    // 0x1409c18ae: add dil, r14b
    rdi = t302;

    // 0x1409c18b1: and r12b, cl
    r12 = t303;

    // 0x1409c18b4: or r12b, al
    r12 = t304;

    // 0x1409c18b7: add r12b, bl
    r12 = t305;

    // 0x1409c18ba: sub dil, r12b
    rdi = t306;

    // 0x1409c18c7: and r13, r10
    r13 = t307;

    // 0x1409c18ca: movzx eax, dil
    rax = t308;

    // 0x1409c18ce: shl rax, 0x3c
    rax = t309;

    // 0x1409c18d2: or r13, rax
    r13 = t310;

    // 0x1409c18d5: mov rax, qword ptr [rbp - 0xf8]
    rax = v7017;

    // 0x1409c18dc: add rax, r13
    rax = t311;

    // 0x1409c18df: mov r10, qword ptr [rbp - 0x20]
    r10 = v10164;

    // 0x1409c18e3: imul rax, r10
    rax = v10865;

    // 0x1409c18e7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7036;

    // 0x1409c18ee: sub rsi, rax
    rsi = t312;

    // 0x1409c18f1: add rax, qword ptr [rbp - 0x108]
    rax = t313;

    // 0x1409c1902: add r9, rax
    r9 = t314;

    // 0x1409c190f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6637;

    // 0x1409c1925: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6795;

    // 0x1409c192f: imul rdx, r10
    rdx = v10923;

    // 0x1409c1933: mov rax, r10
    rax = v10873;

    // 0x1409c1939: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8224;

    // 0x1409c1940: sub rdi, rdx
    rdi = v10945;

    // 0x1409c1943: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10376;

    // 0x1409c194b: mov r15, qword ptr [rbp - 0x10]
    r15 = v9890;

    // 0x1409c194f: or rbx, r15
    rbx = v10961;

    // 0x1409c1952: mov r12, qword ptr [rbp - 0x28]
    r12 = v9924;

    // 0x1409c1956: mov r10, r12
    r10 = v10970;

    // 0x1409c1959: or r10, rbx
    r10 = v10963;

    // 0x1409c1960: add r9, rsi
    r9 = v10899;

    // 0x1409c1963: sub rcx, rdx
    rcx = v10911;

    // 0x1409c1966: sub r14, rdx
    r14 = v10917;

    // 0x1409c1969: add rdx, rdi
    rdx = v10957;

    // 0x1409c196c: sub rcx, rdi
    rcx = v10993;

    // 0x1409c196f: sub r14, rdi
    r14 = v11001;

    // 0x1409c1976: add rdx, rcx
    rdx = v11033;

    // 0x1409c1979: sub r14, rcx
    r14 = v11025;

    // 0x1409c1980: add r14, rdx
    r14 = v11037;

    // 0x1409c198d: mov r15, qword ptr [rbp - 0x78]
    r15 = v6299;

    // 0x1409c1994: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6578;

    // 0x1409c199b: sub rcx, rdi
    rcx = t315;

    // 0x1409c19a8: add rdx, rcx
    rdx = t316;

    // 0x1409c19ab: imul rdx, rax
    rdx = v11088;

    // 0x1409c19af: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6297;

    // 0x1409c19b6: sub rsi, rdi
    rsi = t317;

    // 0x1409c19b9: sub rsi, rdx
    rsi = t318;

    // 0x1409c19c0: add rsi, rdx
    rsi = v11096;

    // 0x1409c19c3: add rsi, rdi
    rsi = t319;

    // 0x1409c19d0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6650;

    // 0x1409c19df: add rcx, rdx
    rcx = v11140;

    // 0x1409c19e7: mov dil, byte ptr [rbp - 1]
    rdi = t320;

    // 0x1409c19ee: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9029;

    // 0x1409c19fc: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5414;

    // 0x1409c1a03: mov r15, qword ptr [rbp - 0x58]
    r15 = v10074;

    // 0x1409c1a10: mov r8, qword ptr [rbp - 0x50]
    r8 = v10458;

    // 0x1409c1a44: or rax, r10
    rax = v10974;

    // 0x1409c1a47: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6663;

    // 0x1409c1a4e: sub rcx, r13
    rcx = t321;

    // 0x1409c1a55: add rcx, r13
    rcx = v10856;

    // 0x1409c1a60: mov rax, qword ptr [rbp - 0x80]
    rax = v6676;

    // 0x1409c1a64: sub r11, rax
    r11 = t322;

    // 0x1409c1a67: imul r11, qword ptr [rbp - 0x20]
    r11 = v11323;

    // 0x1409c1a6c: add r11, rax
    r11 = t323;

    // 0x1409c1a79: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6678;

    // 0x1409c1a80: imul rax, rcx
    rax = t324;

    // 0x1409c1a84: sub rcx, r11
    rcx = t325;

    // 0x1409c1a8b: sub rax, r11
    rax = t326;

    // 0x1409c1a8e: sub rax, rcx
    rax = v11363;

    // 0x1409c1a91: add rcx, r11
    rcx = v11335;

    // 0x1409c1a94: mov r11, qword ptr [rbp - 0x28]
    r11 = v9924;

    // 0x1409c1a9c: add rcx, rax
    rcx = v11379;

    // 0x1409c1ab1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9477;

    // 0x1409c1ac3: add rcx, rax
    rcx = v11420;

    // 0x1409c1ac6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6558;

    // 0x1409c1acd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9982;

    // 0x1409c1ad4: add rdx, rsi
    rdx = t327;

    // 0x1409c1ad7: add rdx, rax
    rdx = v11434;

    // 0x1409c1ada: mov r10, qword ptr [rbp - 0x10]
    r10 = v9890;

    // 0x1409c1ae2: sub rdx, rcx
    rdx = v11442;

    // 0x1409c1aef: add rax, rdx
    rax = t328;

    // 0x1409c1b00: add rcx, rdx
    rcx = v11476;

    // 0x1409c1b0d: add rdx, rcx
    rdx = v11488;

    // 0x1409c1b14: add rdx, rax
    rdx = v11490;

    // 0x1409c1b29: mov rdx, rsi
    rdx = v11430;

    // 0x1409c1b2c: add rax, rsi
    rax = t329;

    // 0x1409c1b2f: add rax, qword ptr [rbp - 0xa0]
    rax = t330;

    // 0x1409c1b44: add rcx, rsi
    rcx = t331;

    // 0x1409c1b47: sub rdx, rax
    rdx = v11523;

    // 0x1409c1b54: add rsi, rdx
    rsi = t332;

    // 0x1409c1b61: add rdx, rax
    rdx = v11573;

    // 0x1409c1b68: add rdx, rsi
    rdx = v11575;

    // 0x1409c1b85: add rcx, qword ptr [rbp - 0x60]
    rcx = t333;

    // 0x1409c1b9b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8688;

    // 0x1409c1ba2: imul rax, rcx
    rax = t334;

    // 0x1409c1bb0: imul rdx, rcx
    rdx = t335;

    // 0x1409c1bbe: add rcx, rdx
    rcx = t336;

    // 0x1409c1bc1: imul rcx, qword ptr [rbp - 0x18]
    rcx = v11654;

    // 0x1409c1bc6: sub rdx, rcx
    rdx = t337;

    // 0x1409c1bd3: add rsi, rdx
    rsi = t338;

    // 0x1409c1bdb: sub rdx, rsi
    rdx = v11666;

    // 0x1409c1be8: add rdi, rdx
    rdi = t339;

    // 0x1409c1bf0: sub rdx, rdi
    rdx = v11688;

    // 0x1409c1bfd: add r8, rdx
    r8 = t340;

    // 0x1409c1c04: sub rdx, r8
    rdx = v11710;

    // 0x1409c1c11: add r9, rdx
    r9 = t341;

    // 0x1409c1c18: sub rdx, r9
    rdx = v11732;

    // 0x1409c1c25: add r10, rdx
    r10 = t342;

    // 0x1409c1c2c: add rax, qword ptr [rbp - 0x70]
    rax = t343;

    // 0x1409c1c30: add rax, rcx
    rax = t344;

    // 0x1409c1c33: add rax, rsi
    rax = v11784;

    // 0x1409c1c36: add rax, rdi
    rax = v11792;

    // 0x1409c1c39: add rax, r8
    rax = v11800;

    // 0x1409c1c3c: add rax, r9
    rax = v11808;

    // 0x1409c1c3f: add rax, r10
    rax = v11816;

    // 0x1409c1c4c: add rcx, rax
    rcx = t345;

    // 0x1409c1c4f: add rcx, r15
    rcx = t346;

    // 0x1409c1c59: pop rbp
    rbp = v6266;

    // 0x1403fe533: mov rsp, r12
    rsp = v11180;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10267;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11206;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5491;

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
    r9 = v10985;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11057;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11130;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11150;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11302;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11393;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11882;

    // 0x14014ff7b: mov rax, rcx
    rax = v11876;

    // 0x14014ff88: mov r10, rsi
    r10 = v12010;

    // 0x14014ff8b: imul r10, r8
    r10 = t347;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12018;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t348;

    // 0x14014ff96: mov rcx, r10
    rcx = v12018;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t349;

    // 0x14014ff9d: shr rbx, cl
    rbx = t350;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11932;

    // 0x14014ffa3: xor rbx, r10
    rbx = t351;

    // 0x14014ffa6: imul rbx, r8
    rbx = t352;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t353;

    // 0x14014ffad: shl rax, 0x30
    rax = t354;

    // 0x14014ffb1: or rax, r9
    rax = t355;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t356;

    // 0x14014ffc9: neg rcx
    rcx = t357;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t358;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t359;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t360;

    // 0x14014fff8: imul rdx, rbx
    rdx = t361;

    // 0x140150003: sub r9, rdx
    r9 = t362;

    // 0x140150006: mov rdx, rax
    rdx = v12074;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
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
    *(uint8_t*)0x7fff001fee77 = t370;
    *(uint8_t*)0x7fff001fee76 = t371;
    *(uint8_t*)0x7fff001fee75 = t372;
    *(uint8_t*)0x7fff001fee74 = t373;
    *(uint8_t*)0x7fff001fee73 = t374;
    *(uint8_t*)0x7fff001fee72 = t375;
    *(uint8_t*)0x7fff001fee71 = t376;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t377;
    *(uint8_t*)0x7fff001fee96 = t378;
    *(uint8_t*)0x7fff001fee95 = t379;
    *(uint8_t*)0x7fff001fee94 = t380;
    *(uint8_t*)0x7fff001fee93 = t381;
    *(uint8_t*)0x7fff001fee92 = t382;
    *(uint8_t*)0x7fff001fee91 = t383;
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
    *(uint8_t*)0x7fff001feecf = t384;
    *(uint8_t*)0x7fff001feece = t385;
    *(uint8_t*)0x7fff001feecd = t386;
    *(uint8_t*)0x7fff001feecc = t387;
    *(uint8_t*)0x7fff001feecb = t388;
    *(uint8_t*)0x7fff001feeca = t389;
    *(uint8_t*)0x7fff001feec9 = t390;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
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
    *(uint8_t*)0x7fff001fef2f = t398;
    *(uint8_t*)0x7fff001fef2e = t399;
    *(uint8_t*)0x7fff001fef2d = t400;
    *(uint8_t*)0x7fff001fef2c = t401;
    *(uint8_t*)0x7fff001fef2b = t402;
    *(uint8_t*)0x7fff001fef2a = t403;
    *(uint8_t*)0x7fff001fef29 = t404;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t405;
    *(uint8_t*)0x7fff001fef3e = t406;
    *(uint8_t*)0x7fff001fef3d = t407;
    *(uint8_t*)0x7fff001fef3c = t408;
    *(uint8_t*)0x7fff001fef3b = t409;
    *(uint8_t*)0x7fff001fef3a = t410;
    *(uint8_t*)0x7fff001fef39 = t411;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t412;
    *(uint8_t*)0x7fff001fef46 = t413;
    *(uint8_t*)0x7fff001fef45 = t414;
    *(uint8_t*)0x7fff001fef44 = t415;
    *(uint8_t*)0x7fff001fef43 = t416;
    *(uint8_t*)0x7fff001fef42 = t417;
    *(uint8_t*)0x7fff001fef41 = t418;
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
    *(uint8_t*)0x7fff001fef67 = t419;
    *(uint8_t*)0x7fff001fef66 = t420;
    *(uint8_t*)0x7fff001fef65 = t421;
    *(uint8_t*)0x7fff001fef64 = t422;
    *(uint8_t*)0x7fff001fef63 = t423;
    *(uint8_t*)0x7fff001fef62 = t424;
    *(uint8_t*)0x7fff001fef61 = t425;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t426;
    *(uint8_t*)0x7fff001fef96 = t427;
    *(uint8_t*)0x7fff001fef95 = t428;
    *(uint8_t*)0x7fff001fef94 = t429;
    *(uint8_t*)0x7fff001fef93 = t430;
    *(uint8_t*)0x7fff001fef92 = t431;
    *(uint8_t*)0x7fff001fef91 = t432;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t433;
    *(uint8_t*)0x7fff001fef9e = t434;
    *(uint8_t*)0x7fff001fef9d = t435;
    *(uint8_t*)0x7fff001fef9c = t436;
    *(uint8_t*)0x7fff001fef9b = t437;
    *(uint8_t*)0x7fff001fef9a = t438;
    *(uint8_t*)0x7fff001fef99 = t439;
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
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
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

    // 0x14044a58c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142c1babd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142c1bace: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141654bef: push rbp
    *(uint8_t*)0x7fff001fee37 = t419;
    *(uint8_t*)0x7fff001fee36 = t420;
    *(uint8_t*)0x7fff001fee35 = t421;
    *(uint8_t*)0x7fff001fee34 = t422;
    *(uint8_t*)0x7fff001fee33 = t423;
    *(uint8_t*)0x7fff001fee32 = t424;
    *(uint8_t*)0x7fff001fee31 = t425;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141654c02: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141654c11: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t447;
    *(uint8_t*)0x7fff001fed66 = t448;
    *(uint8_t*)0x7fff001fed65 = t449;
    *(uint8_t*)0x7fff001fed64 = t450;
    *(uint8_t*)0x7fff001fed63 = t451;
    *(uint8_t*)0x7fff001fed62 = t452;
    *(uint8_t*)0x7fff001fed61 = t453;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x141654c2a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x56f9df3f47230f4b;

    // 0x141654c30: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141654c3f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x56f9df3f47230f4c;

    // 0x141654c45: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2853;

    // 0x141654c51: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t454;
    *(uint8_t*)0x7fff001fed5e = t455;
    *(uint8_t*)0x7fff001fed5d = t456;
    *(uint8_t*)0x7fff001fed5c = t457;
    *(uint8_t*)0x7fff001fed5b = t458;
    *(uint8_t*)0x7fff001fed5a = t459;
    *(uint8_t*)0x7fff001fed59 = t460;
    *(uint64_t*)0x7fff001fed58 = v2866;

    // 0x141654c94: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x6a8b13a28623a03;

    // 0x141654c9b: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v2939;

    // 0x141654caf: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x6a8b13a28623a04;

    // 0x141654cdc: mov ecx, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x141654ce4: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2969;

    // 0x141654dd5: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v3303;

    // 0x141654e2f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9194caecf73233bf;

    // 0x141654e36: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3422;

    // 0x141654e3f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t462;
    *(uint8_t*)0x7fff001feda6 = t463;
    *(uint8_t*)0x7fff001feda5 = t464;
    *(uint8_t*)0x7fff001feda4 = t465;
    *(uint8_t*)0x7fff001feda3 = t466;
    *(uint8_t*)0x7fff001feda2 = t467;
    *(uint8_t*)0x7fff001feda1 = t468;
    *(uint64_t*)0x7fff001feda0 = v3435;

    // 0x141654e4b: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3448;

    // 0x141654e52: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141654e65: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3474;

    // 0x141654eaa: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3535;

    // 0x141654f1c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3668;

    // 0x141654f37: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3706;

    // 0x141654f49: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3732;

    // 0x141654f74: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3628;

    // 0x141654fad: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3851;

    // 0x141654fc4: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3875;

    // 0x141654ff7: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v3946;

    // 0x1416550bf: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4181;

    // 0x141655105: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4268;

    // 0x141655119: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4292;

    // 0x141655149: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4361;

    // 0x14165521e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4611;

    // 0x14165523a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4636;

    // 0x141655283: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141655380: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4788;

    // 0x1416553c6: cmp r9, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x1416553d1: movzx eax, al
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x1416553d4: and ecx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x141655439: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t473;
    *(uint8_t*)0x7fff001fedf6 = t474;
    *(uint8_t*)0x7fff001fedf5 = t475;
    *(uint8_t*)0x7fff001fedf4 = t476;
    *(uint8_t*)0x7fff001fedf3 = t477;
    *(uint8_t*)0x7fff001fedf2 = t478;
    *(uint8_t*)0x7fff001fedf1 = t479;
    *(uint64_t*)0x7fff001fedf0 = v5149;

    // 0x141655447: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t480;
    *(uint8_t*)0x7fff001fee1e = t481;
    *(uint8_t*)0x7fff001fee1d = t482;
    *(uint8_t*)0x7fff001fee1c = t483;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v5300;

    // 0x141655497: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v5308;

    // 0x1416554a1: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v5427;

    // 0x1416554de: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t501;
    *(uint8_t*)0x7fff001fee8e = t502;
    *(uint8_t*)0x7fff001fee8d = t503;
    *(uint8_t*)0x7fff001fee8c = t504;
    *(uint8_t*)0x7fff001fee8b = t505;
    *(uint8_t*)0x7fff001fee8a = t506;
    *(uint8_t*)0x7fff001fee89 = t507;
    *(uint64_t*)0x7fff001fee88 = v5491;

    // 0x1416554f4: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t508;
    *(uint8_t*)0x7fff001fef46 = t509;
    *(uint8_t*)0x7fff001fef45 = t510;
    *(uint8_t*)0x7fff001fef44 = t511;
    *(uint8_t*)0x7fff001fef43 = t512;
    *(uint8_t*)0x7fff001fef42 = t513;
    *(uint8_t*)0x7fff001fef41 = t514;
    *(uint64_t*)0x7fff001fef40 = v5520;

    // 0x1416555e4: cmp rbx, r9
    *(bytes<0>*)<sym> = t515;

    // 0x1416555e7: adc ecx, r14d
    *(bytes<0>*)<sym> = t516;

    // 0x141655648: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint8_t*)0x7fff001fefdb = t521;
    *(uint8_t*)0x7fff001fefda = t522;
    *(uint8_t*)0x7fff001fefd9 = t523;
    *(uint64_t*)0x7fff001fefd8 = v5878;

    // 0x1416556d4: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6037;

    // 0x1409c0ab7: push rbp
    *(uint8_t*)0x7fff001fee37 = t524;
    *(uint8_t*)0x7fff001fee36 = t525;
    *(uint8_t*)0x7fff001fee35 = t526;
    *(uint8_t*)0x7fff001fee34 = t527;
    *(uint8_t*)0x7fff001fee33 = t528;
    *(uint8_t*)0x7fff001fee32 = t529;
    *(uint8_t*)0x7fff001fee31 = t530;
    *(uint64_t*)0x7fff001fee30 = v6266;

    // 0x1409c0af9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x212b5c1061cd2907;

    // 0x1409c0afc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1409c0b0d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x212b5c1061cd2908;

    // 0x1409c0b1e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6295;

    // 0x1409c0b4f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t531;
    *(uint8_t*)0x7fff001fed0e = t532;
    *(uint8_t*)0x7fff001fed0d = t533;
    *(uint8_t*)0x7fff001fed0c = t534;
    *(uint8_t*)0x7fff001fed0b = t535;
    *(uint8_t*)0x7fff001fed0a = t536;
    *(uint8_t*)0x7fff001fed09 = t537;
    *(uint64_t*)0x7fff001fed08 = v6297;

    // 0x1409c0b65: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t538;
    *(uint8_t*)0x7fff001fee16 = t539;
    *(uint8_t*)0x7fff001fee15 = t540;
    *(uint8_t*)0x7fff001fee14 = t541;
    *(uint8_t*)0x7fff001fee13 = t542;
    *(uint8_t*)0x7fff001fee12 = t543;
    *(uint8_t*)0x7fff001fee11 = t544;
    *(uint64_t*)0x7fff001fee10 = v6293;

    // 0x1409c0b71: and r10d, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x1409c0b8f: cmp rdi, r11
    *(bytes<0>*)<sym> = t546;

    // 0x1409c0b92: adc r13d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1409c0b98: cmp rdi, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x1409c0b9b: sbb r13d, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x1409c0ba2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t550;
    *(uint8_t*)0x7fff001feda6 = t551;
    *(uint8_t*)0x7fff001feda5 = t552;
    *(uint8_t*)0x7fff001feda4 = t553;
    *(uint8_t*)0x7fff001feda3 = t554;
    *(uint8_t*)0x7fff001feda2 = t555;
    *(uint8_t*)0x7fff001feda1 = t556;
    *(uint64_t*)0x7fff001feda0 = v6558;

    // 0x1409c0bb0: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t557;
    *(uint8_t*)0x7fff001fed1e = t558;
    *(uint8_t*)0x7fff001fed1d = t559;
    *(uint8_t*)0x7fff001fed1c = t560;
    *(uint8_t*)0x7fff001fed1b = t561;
    *(uint8_t*)0x7fff001fed1a = t562;
    *(uint8_t*)0x7fff001fed19 = t563;
    *(uint64_t*)0x7fff001fed18 = v6578;

    // 0x1409c0bbc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t564;
    *(uint8_t*)0x7fff001fed56 = t565;
    *(uint8_t*)0x7fff001fed55 = t566;
    *(uint8_t*)0x7fff001fed54 = t567;
    *(uint8_t*)0x7fff001fed53 = t568;
    *(uint8_t*)0x7fff001fed52 = t569;
    *(uint8_t*)0x7fff001fed51 = t570;
    *(uint64_t*)0x7fff001fed50 = v6596;

    // 0x1409c0bc8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t571;
    *(uint8_t*)0x7fff001fed4e = t572;
    *(uint8_t*)0x7fff001fed4d = t573;
    *(uint8_t*)0x7fff001fed4c = t574;
    *(uint8_t*)0x7fff001fed4b = t575;
    *(uint8_t*)0x7fff001fed4a = t576;
    *(uint8_t*)0x7fff001fed49 = t577;
    *(uint64_t*)0x7fff001fed48 = v6609;

    // 0x1409c0bd4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t578;
    *(uint8_t*)0x7fff001fedf6 = t579;
    *(uint8_t*)0x7fff001fedf5 = t580;
    *(uint8_t*)0x7fff001fedf4 = t581;
    *(uint8_t*)0x7fff001fedf3 = t582;
    *(uint8_t*)0x7fff001fedf2 = t583;
    *(uint8_t*)0x7fff001fedf1 = t584;
    *(uint64_t*)0x7fff001fedf0 = v6622;

    // 0x1409c0be8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6637;

    // 0x1409c0bf4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6650;

    // 0x1409c0c03: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t585;
    *(uint8_t*)0x7fff001fedae = t586;
    *(uint8_t*)0x7fff001fedad = t587;
    *(uint8_t*)0x7fff001fedac = t588;
    *(uint8_t*)0x7fff001fedab = t589;
    *(uint8_t*)0x7fff001fedaa = t590;
    *(uint8_t*)0x7fff001feda9 = t591;
    *(uint64_t*)0x7fff001feda8 = v6663;

    // 0x1409c0c1a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t592;
    *(uint8_t*)0x7fff001fed06 = t593;
    *(uint8_t*)0x7fff001fed05 = t594;
    *(uint8_t*)0x7fff001fed04 = t595;
    *(uint8_t*)0x7fff001fed03 = t596;
    *(uint8_t*)0x7fff001fed02 = t597;
    *(uint8_t*)0x7fff001fed01 = t598;
    *(uint64_t*)0x7fff001fed00 = v6678;

    // 0x1409c0c33: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecff = t557;
    *(uint8_t*)0x7fff001fecfe = t558;
    *(uint8_t*)0x7fff001fecfd = t559;
    *(uint8_t*)0x7fff001fecfc = t560;
    *(uint8_t*)0x7fff001fecfb = t561;
    *(uint8_t*)0x7fff001fecfa = t562;
    *(uint8_t*)0x7fff001fecf9 = t563;
    *(uint64_t*)0x7fff001fecf8 = v6578;

    // 0x1409c0c8e: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x53;
    *(uint8_t*)0x7fff001fed22 = 0xbb;
    *(uint8_t*)0x7fff001fed21 = 0x61;
    *(uint64_t*)0x7fff001fed20 = v6795;

    // 0x1409c0ca2: mov qword ptr [rcx + rdi], rbx
    *(uint64_t*)0x7fff001fecf8 = v6795;

    // 0x1409c0ceb: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6900;

    // 0x1409c0d32: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x7fff001fecfb = 0x35;
    *(uint8_t*)0x7fff001fecfa = 0x66;
    *(uint8_t*)0x7fff001fecf9 = 0xc8;
    *(uint32_t*)0x7fff001fecf8 = 0x3566c886;

    // 0x1409c0d42: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xf3;
    *(uint8_t*)0x7fff001fed2e = 0x5b;
    *(uint8_t*)0x7fff001fed2d = 0xfd;
    *(uint8_t*)0x7fff001fed2c = 0x9e;
    *(uint8_t*)0x7fff001fed2b = 0x8e;
    *(uint8_t*)0x7fff001fed2a = 0x35;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v6997;

    // 0x1409c0d56: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xb8;
    *(uint8_t*)0x7fff001fed3e = 0x7d;
    *(uint8_t*)0x7fff001fed3d = 0x4f;
    *(uint8_t*)0x7fff001fed3c = 0x69;
    *(uint8_t*)0x7fff001fed3b = 0x6f;
    *(uint8_t*)0x7fff001fed3a = 0xd3;
    *(uint8_t*)0x7fff001fed39 = 0xf7;
    *(uint64_t*)0x7fff001fed38 = v7017;

    // 0x1409c0d60: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t599;
    *(uint8_t*)0x7fff001fed36 = t600;
    *(uint8_t*)0x7fff001fed35 = t601;
    *(uint8_t*)0x7fff001fed34 = t602;
    *(uint8_t*)0x7fff001fed33 = t603;
    *(uint8_t*)0x7fff001fed32 = t604;
    *(uint8_t*)0x7fff001fed31 = t605;
    *(uint64_t*)0x7fff001fed30 = v7036;

    // 0x1409c0d80: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf46605dc3ba98c3a;

    // 0x1409c0d89: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t606;
    *(uint8_t*)0x7fff001fedb6 = t607;
    *(uint8_t*)0x7fff001fedb5 = t608;
    *(uint8_t*)0x7fff001fedb4 = t609;
    *(uint8_t*)0x7fff001fedb3 = t610;
    *(uint8_t*)0x7fff001fedb2 = t611;
    *(uint8_t*)0x7fff001fedb1 = t612;
    *(uint64_t*)0x7fff001fedb0 = v6676;

    // 0x1409c0da8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7081;

    // 0x1409c0dcc: mov byte ptr [rdi + rcx], bl
    *(uint8_t*)0xb2 = 0x1;

    // 0x1409c0dfc: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7238;

    // 0x1409c0e24: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v6635;

    // 0x1409c0e2b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xc9;
    *(uint8_t*)0x7fff001fed5e = 0x8d;
    *(uint8_t*)0x7fff001fed5d = 0x99;
    *(uint8_t*)0x7fff001fed5c = 0x47;
    *(uint8_t*)0x7fff001fed5b = 0x34;
    *(uint8_t*)0x7fff001fed5a = 0xaa;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v7307;

    // 0x1409c0e5f: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6341;

    // 0x1409c0e8d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7416;

    // 0x1409c0ea1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xddbc592a11413fce;

    // 0x1409c0ea8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7456;

    // 0x1409c0ecc: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x24;
    *(uint8_t*)0x7fff001fed66 = 0x9d;
    *(uint8_t*)0x7fff001fed65 = 0x77;
    *(uint8_t*)0x7fff001fed64 = 0xad;
    *(uint8_t*)0x7fff001fed63 = 0x78;
    *(uint8_t*)0x7fff001fed62 = 0x9c;
    *(uint8_t*)0x7fff001fed61 = 0xaf;
    *(uint64_t*)0x7fff001fed60 = v7515;

    // 0x1409c0edd: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0xc3;
    *(uint8_t*)0x7fff001fedbe = 0xaf;
    *(uint8_t*)0x7fff001fedbd = 0xd2;
    *(uint8_t*)0x7fff001fedbc = 0x60;
    *(uint8_t*)0x7fff001fedbb = 0x37;
    *(uint8_t*)0x7fff001fedba = 0xd5;
    *(uint8_t*)0x7fff001fedb9 = 0xb8;
    *(uint64_t*)0x7fff001fedb8 = v6299;

    // 0x1409c0f1e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7610;

    // 0x1409c0f29: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7625;

    // 0x1409c0f2d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v5414;

    // 0x1409c0f42: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7660;

    // 0x1409c0f67: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v7706;

    // 0x1409c0fa9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c0fb2: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c0fd9: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c0feb: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c1033: cmp qword ptr [rbp - 0x38], rsi
    *(bytes<0>*)<sym> = v7660;

    // 0x1409c103b: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7724;

    // 0x1409c105a: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c1068: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409c109f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfe;
    *(uint8_t*)0x7fff001fed6e = 0x35;
    *(uint8_t*)0x7fff001fed6d = 0x73;
    *(uint8_t*)0x7fff001fed6c = 0x3f;
    *(uint8_t*)0x7fff001fed6b = 0x51;
    *(uint8_t*)0x7fff001fed6a = 0xdf;
    *(uint8_t*)0x7fff001fed69 = 0x71;
    *(uint64_t*)0x7fff001fed68 = v8224;

    // 0x1409c10e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v8312;

    // 0x1409c11c1: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t613;
    *(uint8_t*)0x7fff001fedd6 = t614;
    *(uint8_t*)0x7fff001fedd5 = t615;
    *(uint8_t*)0x7fff001fedd4 = t616;
    *(uint8_t*)0x7fff001fedd3 = t617;
    *(uint8_t*)0x7fff001fedd2 = t618;
    *(uint8_t*)0x7fff001fedd1 = t619;
    *(uint64_t*)0x7fff001fedd0 = v8571;

    // 0x1409c1214: cmp r9, rax
    *(bytes<0>*)<sym> = t620;

    // 0x1409c121f: and eax, esi
    *(bytes<0>*)<sym> = t621;

    // 0x1409c1224: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t622;
    *(uint8_t*)0x7fff001fed76 = t623;
    *(uint8_t*)0x7fff001fed75 = t624;
    *(uint8_t*)0x7fff001fed74 = t625;
    *(uint8_t*)0x7fff001fed73 = t626;
    *(uint8_t*)0x7fff001fed72 = t627;
    *(uint8_t*)0x7fff001fed71 = t628;
    *(uint64_t*)0x7fff001fed70 = v8688;

    // 0x1409c12e1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8903;

    // 0x1409c12f9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xd7;
    *(uint8_t*)0x7fff001fed85 = 0xef;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0xfc;
    *(uint8_t*)0x7fff001fed81 = 0x6f;
    *(uint64_t*)0x7fff001fed80 = v8935;

    // 0x1409c1344: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x65;
    *(uint8_t*)0x7fff001fed8e = 0x63;
    *(uint8_t*)0x7fff001fed8d = 0xea;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0x41;
    *(uint8_t*)0x7fff001fed8a = 0x9d;
    *(uint8_t*)0x7fff001fed89 = 0x41;
    *(uint64_t*)0x7fff001fed88 = v9029;

    // 0x1409c137d: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9093;

    // 0x1409c14a6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9449;

    // 0x1409c14be: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9477;

    // 0x1409c14f1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t629;
    *(uint8_t*)0x7fff001fed96 = t630;
    *(uint8_t*)0x7fff001fed95 = t631;
    *(uint8_t*)0x7fff001fed94 = t632;
    *(uint8_t*)0x7fff001fed93 = t633;
    *(uint8_t*)0x7fff001fed92 = t634;
    *(uint8_t*)0x7fff001fed91 = t635;
    *(uint64_t*)0x7fff001fed90 = v9548;

    // 0x1409c161a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9890;

    // 0x1409c1673: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t636;
    *(uint8_t*)0x7fff001fed9e = t637;
    *(uint8_t*)0x7fff001fed9d = t638;
    *(uint8_t*)0x7fff001fed9c = t639;
    *(uint8_t*)0x7fff001fed9b = t640;
    *(uint8_t*)0x7fff001fed9a = t641;
    *(uint8_t*)0x7fff001fed99 = t642;
    *(uint64_t*)0x7fff001fed98 = v9982;

    // 0x1409c16b4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t643;
    *(uint8_t*)0x7fff001fedde = t644;
    *(uint8_t*)0x7fff001feddd = t645;
    *(uint8_t*)0x7fff001feddc = t646;
    *(uint8_t*)0x7fff001feddb = t647;
    *(uint8_t*)0x7fff001fedda = t648;
    *(uint8_t*)0x7fff001fedd9 = t649;
    *(uint64_t*)0x7fff001fedd8 = v10074;

    // 0x1409c16fd: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10164;

    // 0x1409c172d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9924;

    // 0x1409c1795: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10376;

    // 0x1409c17c8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t650;
    *(uint8_t*)0x7fff001fede6 = t651;
    *(uint8_t*)0x7fff001fede5 = t652;
    *(uint8_t*)0x7fff001fede4 = t653;
    *(uint8_t*)0x7fff001fede3 = t654;
    *(uint8_t*)0x7fff001fede2 = t655;
    *(uint8_t*)0x7fff001fede1 = t656;
    *(uint64_t*)0x7fff001fede0 = v10458;

    // 0x1409c17d5: or eax, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x1409c17d7: lea r10d, [rdi + rcx]
    *(bytes<0>*)<sym> = t657;

    // 0x1409c17ef: and ecx, r9d
    *(bytes<0>*)<sym> = t658;

    // 0x1409c180c: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t659;

    // 0x1409c1810: or r13d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x1409c1816: cmp edx, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x1409c181f: cmp r10d, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x1409c1826: add ebx, r14d
    *(bytes<0>*)<sym> = t661;

    // 0x1409c182b: and ecx, r9d
    *(bytes<0>*)<sym> = t662;

    // 0x1409c182e: sub ebx, r13d
    *(bytes<0>*)<sym> = t663;

    // 0x1409c1831: sub ebx, r12d
    *(bytes<0>*)<sym> = t664;

    // 0x1409c1834: and r9d, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x1409c184d: cmp esi, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x1409c1853: add eax, r14d
    *(bytes<0>*)<sym> = t667;

    // 0x1409c1856: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t668;

    // 0x1409c1864: cmp r9d, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x1409c1897: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10750;

    // 0x1409c189b: add r13d, r12d
    *(bytes<0>*)<sym> = t670;

    // 0x1409c189e: neg r13d
    *(bytes<0>*)<sym> = t671;

    // 0x1409c18a1: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t672;

    // 0x1409c18ca: movzx eax, dil
    *(bytes<0>*)<sym> = t673;
    *(bytes<0>*)<sym> = t674;

    // 0x1409c1a07: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v11182;

    // 0x1409c1a0b: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v10267;

    // 0x1409c1a14: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t689;
    *(uint8_t*)0x7fff001fee76 = t690;
    *(uint8_t*)0x7fff001fee75 = t691;
    *(uint8_t*)0x7fff001fee74 = t692;
    *(uint8_t*)0x7fff001fee73 = t693;
    *(uint8_t*)0x7fff001fee72 = t694;
    *(uint8_t*)0x7fff001fee71 = t695;
    *(uint64_t*)0x7fff001fee70 = v11206;

    // 0x1409c1a19: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v10985;

    // 0x1409c1a21: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11057;

    // 0x1409c1a29: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v11130;

    // 0x1409c1a31: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11150;

    // 0x1409c1a58: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t710;
    *(uint8_t*)0x7fff001fef96 = t711;
    *(uint8_t*)0x7fff001fef95 = t712;
    *(uint8_t*)0x7fff001fef94 = t713;
    *(uint8_t*)0x7fff001fef93 = t714;
    *(uint8_t*)0x7fff001fef92 = t715;
    *(uint8_t*)0x7fff001fef91 = t716;
    *(uint64_t*)0x7fff001fef90 = v11302;

    // 0x1409c1a9f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t717;
    *(uint8_t*)0x7fff001fefb6 = t718;
    *(uint8_t*)0x7fff001fefb5 = t719;
    *(uint8_t*)0x7fff001fefb4 = t720;
    *(uint8_t*)0x7fff001fefb3 = t721;
    *(uint8_t*)0x7fff001fefb2 = t722;
    *(uint8_t*)0x7fff001fefb1 = t723;
    *(uint64_t*)0x7fff001fefb0 = v11393;

    // 0x1409c1b17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11502;

    // 0x1409c1b6b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11587;

    // 0x1409c1b7d: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v11606;

    // 0x1409c1b89: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t724;
    *(uint8_t*)0x7fff001feff6 = t725;
    *(uint8_t*)0x7fff001feff5 = t726;
    *(uint8_t*)0x7fff001feff4 = t727;
    *(uint8_t*)0x7fff001feff3 = t728;
    *(uint8_t*)0x7fff001feff2 = t729;
    *(uint8_t*)0x7fff001feff1 = t730;
    *(uint64_t*)0x7fff001feff0 = v11619;

    // 0x1403fe536: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe53b;

    // 0x1403fe543: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe547;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t731;
    *(uint8_t*)0x7fff001feff6 = t732;
    *(uint8_t*)0x7fff001feff5 = t733;
    *(uint8_t*)0x7fff001feff4 = t734;
    *(uint8_t*)0x7fff001feff3 = t735;
    *(uint8_t*)0x7fff001feff2 = t736;
    *(uint8_t*)0x7fff001feff1 = t737;
    *(uint64_t*)0x7fff001feff0 = v11888;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefea = t743;
    *(uint8_t*)0x7fff001fefe9 = t744;
    *(uint64_t*)0x7fff001fefe8 = v11896;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t745;
    *(uint8_t*)0x7fff001fefe6 = t746;
    *(uint8_t*)0x7fff001fefe5 = t747;
    *(uint8_t*)0x7fff001fefe4 = t748;
    *(uint8_t*)0x7fff001fefe3 = t749;
    *(uint8_t*)0x7fff001fefe2 = t750;
    *(uint8_t*)0x7fff001fefe1 = t751;
    *(uint64_t*)0x7fff001fefe0 = v11928;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v11926;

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
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;
```
