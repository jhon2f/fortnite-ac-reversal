# Devirtualized pseudocode — chain driver_1403f5675

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f5675` |
| seed | `0xc1c1fb2a03c42605` |
| insns_emulated | `4000` |
| expected_insns | `4940` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6bca965e8af3592a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2030 |
| raw mem_writes | 5524 |
| stmts after lifting | 4158 |
| constant-only writes before fold | 2063 |
| constant-only writes after fold  | 2063 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 1419 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4c5432be8336ae4e
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6bca965e8af3592c
```

## CSE common sub-expressions

```
    t1 = (v4096 * v3840)
    t2 = zext<?>(v4102)
    t3 = zext<?>(v4107)
    t4 = zext<?>(v4117)
    t5 = zext<?>(v4126)
    t6 = (v4152 >> 0x16)
    t7 = concat(0x0, (((~(v4170) & ~(v4174)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v4178)
    t9 = zext<?>(v4194)
   t10 = zext<?>(v4210)
   t11 = (v4211 << 0x16)
   t12 = (v4221 | v4127)
   t13 = zext<?>(v4235)
   t14 = (v4250 >> 0x2c)
   t15 = zext<?>(v4278)
   t16 = concat(0x0, (((~(v4296) & ~(v4300)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((v4316 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4320)
   t19 = zext<?>(v4328)
   t20 = zext<?>(v4336)
   t21 = (v4337 << 0x2c)
   t22 = (v4228 & v4352)
   t23 = (v4354 | v4345)
   t24 = (v4370 - v4361)
   t25 = concat(extract<63:8>(v4380), 0x0)
   t26 = zext<?>(v4439)
   t27 = zext<?>(v4444)
   t28 = zext<?>(v4462)
   t29 = zext<?>(v4470)
   t30 = concat(0x0, (((~(v4518) & ~(v4522)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4526)
   t32 = zext<?>(v4537)
   t33 = zext<?>(v4553)
   t34 = zext<?>(v4564)
   t35 = (v4554 << 0x16)
   t36 = (v4572 | v4471)
   t37 = zext<?>(v4603)
   t38 = concat(0x0, (((~(v4621) & ~(v4625)) == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4645)
   t41 = zext<?>(v4653)
   t42 = zext<?>(v4661)
   t43 = (v4579 & v4670)
   t44 = (v4662 << 0x2c)
   t45 = (v4672 | v4679)
   t46 = (v4695 - v4686)
   t47 = zext<?>(v4726)
   t48 = concat(extract<63:8>(v4727), 0x0)
   t49 = zext<?>(v4736)
   t50 = zext<?>(v4741)
   t51 = concat(extract<63:8>(v4737), -(extract<7:0>((v4729 + v4729))))
   t52 = concat(extract<63:8>(v4739), 0x0)
   t53 = concat(extract<63:8>(v4737), (-(extract<7:0>((v4729 + v4729))) & 0x1f))
   t54 = concat(0x0, -(zext<?>(v4814)))
   t55 = concat(0x0, (-(zext<?>(v4814)) << 0x5))
   t56 = concat(0x0, ((-(zext<?>(v4814)) << 0x5) | (-(extract<7:0>((v4729 + v4729))) & 0x1f)))
   t57 = (v4925 ^ v4921)
   t58 = (v4927 * v4921)
   t59 = (v4938 >> 0x3c)
   t60 = (v4947 >> 0x20)
   t61 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t62 = (v4956 ^ v4934)
   t63 = (v4984 * v4921)
   t64 = (v4997 ^ v4995)
   t65 = (v4999 * v4995)
   t66 = (v5010 >> 0x3c)
   t67 = (v5019 >> 0x20)
   t68 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t69 = (v5028 ^ v5006)
   t70 = (v5035 * v4995)
   t71 = (v5042 ^ v4991)
   t72 = (v5110 ^ v5103)
   t73 = concat(0x0, ((v5124 == 0) ? 0x1 : 0x0))
   t74 = (v5141 ^ v5139)
   t75 = (v5143 * v5139)
   t76 = (v5154 >> 0x3c)
   t77 = (v5163 >> 0x20)
   t78 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t79 = (v5172 ^ v5150)
   t80 = (v5183 * v5139)
   t81 = (v5190 ^ v4991)
   t82 = (v5214 ^ v5207)
   t83 = concat(0x0, ((v5228 == 0) ? 0x1 : 0x0))
   t84 = (v5223 | v5119)
   t85 = concat(0x0, ((v5255 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5259)
   t87 = (v4923 ^ v5269)
   t88 = (v5271 * v5269)
   t89 = (v5282 >> 0x3c)
   t90 = (v5291 >> 0x20)
   t91 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t92 = (v5300 ^ v5278)
   t93 = (v5322 * v5269)
   t94 = (v5329 ^ v5194)
   t95 = concat(0x0, ((v5355 == 0) ? 0x1 : 0x0))
   t96 = concat(0x0, ((v5355 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5383)
   t98 = (v5402 * v4965)
   t99 = (v5404 + v5095)
  t100 = (v5568 - v5530)
  t101 = (v5580 - v5578)
  t102 = (v5596 + v5588)
  t103 = (v5665 ^ v5661)
  t104 = (v5667 * v5661)
  t105 = (v5678 >> 0x3c)
  t106 = (v5687 >> 0x20)
  t107 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
  t108 = (v5696 ^ v5674)
  t109 = (v5712 ^ v5710)
  t110 = (v5714 * v5710)
  t111 = (v5725 >> 0x3c)
  t112 = (v5734 >> 0x20)
  t113 = (v5736 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
  t114 = (v5703 * v5661)
  t115 = (v5743 ^ v5721)
  t116 = (v5754 * v5710)
  t117 = (v5750 ^ v5761)
  t118 = (v5774 ^ v5772)
  t119 = (v5776 * v5772)
  t120 = (v5787 >> 0x3c)
  t121 = (v5796 >> 0x20)
  t122 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
  t123 = (v5812 + v5765)
  t124 = (v5805 ^ v5783)
  t125 = (v5822 * v5772)
  t126 = (v5829 ^ v5761)
  t127 = concat(extract<63:8>(v5833), ((v5848 == 1) ? 0x1 : 0x0))
  t128 = (v5858 ^ v5856)
  t129 = (v5860 * v5856)
  t130 = (v5871 >> 0x3c)
  t131 = (v5880 >> 0x20)
  t132 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t133 = (v5889 ^ v5867)
  t134 = (v5896 * v5856)
  t135 = (v5903 ^ v5761)
  t136 = concat(0x0, ((v5929 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v5933)
  t138 = (v5945 ^ v5943)
  t139 = (v5947 * v5943)
  t140 = (v5958 >> 0x3c)
  t141 = (v5967 >> 0x20)
  t142 = (v5969 >> (zext<64>(extract<7:0>(v5960)) & 0x3f))
  t143 = (v5976 ^ v5954)
  t144 = (v5983 * v5943)
  t145 = (v5990 ^ v5761)
  t146 = concat(extract<63:8>(v6001), (((v5929 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, ((v6025 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6029)
  t149 = zext<?>(v6144)
  t150 = zext<?>(v6147)
  t151 = (v5814 * v6148)
  t152 = (v6352 ^ v6350)
  t153 = (v6354 * v6350)
  t154 = (v6365 >> 0x3c)
  t155 = (v6374 >> 0x20)
  t156 = (v6376 >> (zext<64>(extract<7:0>(v6367)) & 0x3f))
  t157 = (v6383 ^ v6361)
  t158 = (v6390 * v6350)
  t159 = (v6397 ^ v4991)
  t160 = (v6426 - v6166)
  t161 = (v6401 - v6442)
  t162 = (v6452 + v6444)
  t163 = (v6516 - v6508)
  t164 = (v6612 - v6508)
  t165 = (v6630 + v6622)
  t166 = (v6677 - v6508)
  t167 = (v6744 - v6508)
  t168 = (v6789 + v6781)
  t169 = (v6166 + v3827)
  t170 = (v6831 + v6843)
  t171 = -(v6922)
  t172 = (v6893 + v6924)
  t173 = (v6944 * v6922)
  t174 = (v6966 + v6974)
  t175 = (v7000 + v6966)
  t176 = (v7031 + v7023)
  t177 = (v7069 + v7061)
  t178 = (v7148 - v7141)
  t179 = (v7158 + v7150)
  t180 = (v7168 | v5230)
  t181 = (v7188 | v7181)
  t182 = (v7170 | v7190)
  t183 = (v7213 | v7199)
  t184 = (v7160 * v7220)
  t185 = (v7240 + v7248)
  t186 = (v7273 * v6974)
  t187 = (v7279 * v6974)
  t188 = (v7294 * v7292)
  t189 = (v7296 + v7275)
  t190 = (v7288 * v7271)
  t191 = (v7312 * v6974)
  t192 = (v6974 * v7292)
  t193 = (v7314 + v7308)
  t194 = (v7318 + v7308)
  t195 = zext<?>(v7383)
  t196 = concat(extract<63:8>(v7384), (((v6025 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0)))
  t197 = zext<?>(v7394)
  t198 = zext<?>(v7397)
  t199 = zext<?>(v7400)
  t200 = zext<?>(v7448)
  t201 = concat(extract<63:8>(v7449), (((v5355 == 1) ? 0x1 : 0x0) & v5266))
  t202 = zext<?>(v7486)
  t203 = (v7540 * v7533)
  t204 = (v7533 * v7546)
  t205 = extract<127:64>((zext<?>(v7533) * 0x479a93ed78ef3376))
  t206 = (v7549 + v7542)
  t207 = (v7548 + v7561)
  t208 = ((v7571 + v7553) + zext<?>(v7565))
  t209 = (v7663 ^ v7659)
  t210 = (v7665 * v7659)
  t211 = (v7676 >> 0x3c)
  t212 = (v7685 >> 0x20)
  t213 = (v7687 >> (zext<64>(extract<7:0>(v7678)) & 0x3f))
  t214 = zext<?>(v7701)
  t215 = (v7661 ^ v7709)
  t216 = (v7711 * v7709)
  t217 = (v7722 >> 0x3c)
  t218 = (v7731 >> 0x20)
  t219 = (v7733 >> (zext<64>(extract<7:0>(v7724)) & 0x3f))
  t220 = zext<?>(v7747)
  t221 = zext<?>(v7752)
  t222 = zext<?>(v7760)
  t223 = zext<?>(v7765)
  t224 = concat(extract<63:8>(v7766), (extract<7:0>(v7765) ^ 0x27))
  t225 = concat(extract<63:8>(v7766), ((extract<7:0>(v7765) ^ 0x27) + 0xb6))
  t226 = zext<?>(v7802)
  t227 = (v8099 - v8097)
  t228 = (v8101 - v8039)
  t229 = (v8117 + v8109)
  t230 = (v8119 * v7220)
  t231 = (v8153 & v8149)
  t232 = (v8155 + v8155)
  t233 = (v8149 + v8151)
  t234 = (v8170 - v8162)
  t235 = (v8190 & v8188)
  t236 = (v8178 & v8188)
  t237 = (v8180 & v8188)
  t238 = (v8127 + v8141)
  t239 = (v8141 - v8221)
  t240 = (v8237 >> 0x24)
  t241 = (v8151 >> 0x23)
  t242 = zext<?>(v8253)
  t243 = concat(0x0, (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v8278)
  t245 = zext<?>(v8418)
  t246 = zext<?>(v8427)
  t247 = zext<?>(v8436)
  t248 = (v8437 << 0x24)
  t249 = (v8206 - v8221)
  t250 = (v8452 + v8445)
  t251 = (v8647 * v8649)
  t252 = (v8655 * v8649)
  t253 = (v8661 + v8657)
  t254 = (v8663 + 0x824bc)
  t255 = (v8691 + v8683)
  t256 = (v8713 + v8705)
  t257 = (v8735 + v8727)
  t258 = (v8757 + v8749)
  t259 = (v8779 + v8771)
  t260 = (v8651 + v3892)
  t261 = (v8849 + v8841)
  t262 = (v8851 + v8296)
  t263 = (v8919 - v8917)
  t264 = zext<?>(v9100)
  t265 = zext<?>(v9103)
  t266 = zext<?>(v9111)
  t267 = zext<?>(v9114)
  t268 = (v9122 >> 0x18)
  t269 = zext<?>(v9131)
  t270 = zext<?>(v9134)
  t271 = zext<?>(v9150)
  t272 = zext<?>(v9159)
  t273 = (v9151 << 0x18)
  t274 = (v9115 | v9167)
  t275 = (v9192 >> 0x30)
  t276 = concat(extract<63:16>(v9194), (extract<15:0>(v9194) + zext<?>(v9203)))
  t277 = (v9413 & v9174)
  t278 = zext<?>(v9423)
  t279 = (v9424 << 0x30)
  t280 = (v9415 | v9426)
  t281 = (v9442 - v9433)
  t282 = (v10343 * v10328)
  t283 = (v10345 - v10326)
  t284 = (v10462 - v10464)
  t285 = (v10466 + v10442)
  t286 = (v10482 + v10474)
  t287 = (v10496 ^ v10492)
  t288 = (v10498 * v10492)
  t289 = (v10509 >> 0x3c)
  t290 = (v10518 >> 0x20)
  t291 = (v10520 >> (zext<64>(extract<7:0>(v10511)) & 0x3f))
  t292 = (v10536 ^ v10534)
  t293 = (v10540 * v10534)
  t294 = (v10551 >> 0x3c)
  t295 = (v10560 >> 0x20)
  t296 = (v10562 >> (zext<64>(extract<7:0>(v10553)) & 0x3f))
  t297 = (v10527 ^ v10505)
  t298 = (v10576 * v10492)
  t299 = (v10569 ^ v10547)
  t300 = (v10587 * v10534)
  t301 = (v10600 ^ v10598)
  t302 = (v10602 * v10598)
  t303 = (v10613 >> 0x3c)
  t304 = (v10622 >> 0x20)
  t305 = (v10624 >> (zext<64>(extract<7:0>(v10615)) & 0x3f))
  t306 = (v10631 ^ v10609)
  t307 = (v10638 * v10598)
  t308 = (v10645 ^ v10583)
  t309 = (v10658 ^ v10656)
  t310 = (v10660 * v10656)
  t311 = (v10671 >> 0x3c)
  t312 = (v10680 >> 0x20)
  t313 = (v10682 >> (zext<64>(extract<7:0>(v10673)) & 0x3f))
  t314 = (v10696 ^ v10649)
  t315 = (v10689 ^ v10667)
  t316 = (v10705 * v10656)
  t317 = (v10712 ^ v10583)
  t318 = (v10723 ^ v10716)
  t319 = (v10747 + v10464)
  t320 = (v10594 ^ v10583)
  t321 = (v10788 + v10770)
  t322 = (v10725 | v10698)
  t323 = concat(0x0, ((v10810 == 1) ? 0x1 : 0x0))
  t324 = (v10816 ^ v10814)
  t325 = (v10818 * v10814)
  t326 = (v10829 >> 0x3c)
  t327 = (v10838 >> 0x20)
  t328 = (v10840 >> (zext<64>(extract<7:0>(v10831)) & 0x3f))
  t329 = (v10847 ^ v10825)
  t330 = (v10854 * v10814)
  t331 = (v10861 ^ v10583)
  t332 = concat(0x0, ((v10880 == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v10886)
  t334 = (v10790 * v10894)
  t335 = (v11275 - v11094)
  t336 = (v11285 + v11277)
  t337 = (v11295 + v11094)
  t338 = (v11516 - v11299)
  t339 = (v11720 - v11299)
  t340 = (v11722 - v11530)
  t341 = (v11778 + v11730)
  t342 = (v11803 + v11299)
  t343 = (v11824 - v11816)
  t344 = (v11845 - v11299)
  t345 = (v11856 - v11530)
  t346 = (v11872 - v11852)
  t347 = (v11888 + v11880)
  t348 = (v11902 ^ v11898)
  t349 = (v11904 * v11898)
  t350 = (v11915 >> 0x3c)
  t351 = (v11924 >> 0x20)
  t352 = (v11926 >> (zext<64>(extract<7:0>(v11917)) & 0x3f))
  t353 = (v11942 ^ v11940)
  t354 = (v11944 * v11940)
  t355 = (v11955 >> 0x3c)
  t356 = (v11964 >> 0x20)
  t357 = (v11966 >> (zext<64>(extract<7:0>(v11957)) & 0x3f))
  t358 = (v11933 ^ v11911)
  t359 = (v11980 * v11898)
  t360 = (v11973 ^ v11951)
  t361 = (v11991 * v11940)
  t362 = (v11998 ^ v11987)
  t363 = concat(0x0, ((v12050 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v12054)
  t365 = (v11900 ^ v12064)
  t366 = (v12068 * v12064)
  t367 = (v12079 >> 0x3c)
  t368 = (v12088 >> 0x20)
  t369 = (v12090 >> (zext<64>(extract<7:0>(v12081)) & 0x3f))
  t370 = (v12097 ^ v12075)
  t371 = (v12104 * v12064)
  t372 = zext<?>(v12117)
  t373 = (v12111 ^ v11987)
  t374 = concat(0x0, ((v12147 == 1) ? 0x1 : 0x0))
  t375 = (v12153 ^ v12151)
  t376 = (v12157 * v12151)
  t377 = (v12168 >> 0x3c)
  t378 = (v12177 >> 0x20)
  t379 = (v12179 >> (zext<64>(extract<7:0>(v12170)) & 0x3f))
  t380 = (v12186 ^ v12164)
  t381 = (v12210 * v12151)
  t382 = (v12217 ^ v11987)
  t383 = concat(0x0, ((v12243 == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v12247)
  t385 = zext<?>(v12250)
  t386 = zext<?>(v12258)
  t387 = (v12155 ^ v12268)
  t388 = (v12270 * v12268)
  t389 = (v12281 >> 0x3c)
  t390 = (v12290 >> 0x20)
  t391 = (v12292 >> (zext<64>(extract<7:0>(v12283)) & 0x3f))
  t392 = (v12299 ^ v12277)
  t393 = (v12306 * v12268)
  t394 = (v12313 ^ v11987)
  t395 = (v12317 - v11299)
  t396 = (v12324 - v11530)
  t397 = (v12340 - v11852)
  t398 = (v12348 - v12024)
  t399 = (v12364 + v12356)
  t400 = (v11299 + v9213)
  t401 = (v12374 + v11803)
  t402 = (v12382 + v11852)
  t403 = (v12390 + v12024)
  t404 = (v12406 + v12398)
  t405 = (v12366 * v12266)
  t406 = (v12408 + v12416)
  t407 = (v12498 + v12496)
  t408 = (v12506 * v12498)
  t409 = (v12508 + v12540)
  t410 = (v12540 + v12498)
  t411 = (v12556 - v12574)
  t412 = (v12564 - v12574)
  t413 = (v12586 - v12604)
  t414 = (v12594 + v12604)
  t415 = (v12624 + v12616)
  t416 = (v12608 * v12266)
  t417 = (v12626 + v12634)
  t418 = (v12670 & v12672)
  t419 = (v12674 + v12674)
  t420 = (v12689 + v12672)
  t421 = (v12691 - v12681)
  t422 = (v12711 & v12709)
  t423 = (v12699 & v12709)
  t424 = (v12727 >> 0x26)
  t425 = (v12672 >> 0x25)
  t426 = zext<?>(v12743)
  t427 = zext<?>(v12759)
  t428 = (v12701 & v12709)
  t429 = zext<?>(v12783)
  t430 = zext<?>(v12792)
  t431 = (v12793 << 0x26)
  t432 = (v12801 | v12768)
  t433 = (v12860 - v12808)
  t434 = (v12862 * v12853)
  t435 = (v12870 + v12808)
  t436 = (v12893 | v12420)
  t437 = (v12902 | v12602)
  t438 = (v12918 * v12909)
  t439 = (v12924 + v12920)
  t440 = (v12926 * v9254)
  t441 = zext<?>(v12949)
  t442 = zext<?>(v12959)
  t443 = zext<?>(v12967)
  t444 = zext<?>(v12986)
  t445 = zext<?>(v13008)
  t446 = (v13176 * v12853)
  t447 = (v13225 * v12909)
  t448 = (v13245 + v13233)
  t449 = (v13272 - v9706)
  t450 = (v13282 + v13274)
  t451 = (v13284 * v12853)
  t452 = (v13292 + v9727)
  t453 = (v13315 | v12916)
  t454 = (v13329 * v13322)
  t455 = (v13335 + v13331)
  t456 = (v13337 * v9360)
  t457 = (v13381 & 0xffffffffffffff00)
  t458 = (v13390 | v13383)
  t459 = (v13441 * v13392)
  t460 = (v13443 - v13379)
  t461 = (v13383 - v13379)
  t462 = (v13547 - v13526)
  t463 = (v13555 + v13545)
  t464 = (v13571 + v13526)
  t465 = (v13514 + v13575)
  t466 = -(v13575)
  t467 = (v13591 * v13599)
  t468 = (v13601 + v13583)
  t469 = (v13624 * v10328)
  t470 = (v13626 + v9373)
  t471 = (v13630 + v13640)
  t472 = (v13654 - v13652)
  t473 = (v13656 * v13599)
  t474 = (v13664 + v13644)
  t475 = (v13687 + v10770)
  t476 = (v13689 * v13697)
  t477 = (v13703 - v13699)
  t478 = (v13713 + v13705)
  t479 = (v13725 + v13699)
  t480 = (v13737 - v13729)
  t481 = (v13749 + v13729)
  t482 = (v13761 - v13753)
  t483 = (v13771 + v13763)
  t484 = (v13795 - v13787)
  t485 = (v13787 + v9213)
  t486 = (v13813 + v13805)
  t487 = (v13815 + v13823)
  t488 = (v13846 | v13697)
  t489 = (v13855 * v13848)
  t490 = (v13868 * v13848)
  t491 = (v13874 + v13870)
  t492 = (v13870 - v13884)
  t493 = (v13896 + v13888)
  t494 = (v13888 - v13906)
  t495 = (v13918 + v13910)
  t496 = (v13910 - v13928)
  t497 = (v13940 + v13932)
  t498 = (v13942 * v13599)
  t499 = (v13857 + v13219)
  t500 = (v13954 + v13884)
  t501 = (v13962 + v13906)
  t502 = (v13970 + v13928)
  t503 = (v13978 + v13950)
  t504 = (v13994 + v13986)
  t505 = (v13996 + v12422)
  t506 = (v14178 * v14176)
  t507 = (v14184 >> 0x20)
  t508 = (v14193 >> 0x3c)
  t509 = (v14186 >> (zext<64>(extract<7:0>(v14195)) & 0x3f))
  t510 = (v14202 ^ v14180)
  t511 = (v14211 * v14176)
  t512 = (v14218 ^ v14172)
  t513 = (v14174 << 0x30)
  t514 = (v14229 | v14068)
  t515 = (v14243 * v14222)
  t516 = -(v14245)
  t517 = (v14261 * v14222)
  t518 = (v14267 ^ v14172)
  t519 = (v14269 ^ v14263)
  t520 = (v14283 * v14222)
  t521 = (v14289 - v14285)
  t522 = extract<63:56>(v2048)
  t523 = extract<55:48>(v2048)
  t524 = extract<47:40>(v2048)
  t525 = extract<39:32>(v2048)
  t526 = extract<31:24>(v2048)
  t527 = extract<23:16>(v2048)
  t528 = extract<15:8>(v2048)
  t529 = extract<63:56>(v2050)
  t530 = extract<55:48>(v2050)
  t531 = extract<47:40>(v2050)
  t532 = extract<39:32>(v2050)
  t533 = extract<31:24>(v2050)
  t534 = extract<23:16>(v2050)
  t535 = extract<15:8>(v2050)
  t536 = extract<63:56>(v2054)
  t537 = extract<55:48>(v2054)
  t538 = extract<47:40>(v2054)
  t539 = extract<39:32>(v2054)
  t540 = extract<31:24>(v2054)
  t541 = extract<23:16>(v2054)
  t542 = extract<15:8>(v2054)
  t543 = extract<63:56>(v2058)
  t544 = extract<55:48>(v2058)
  t545 = extract<47:40>(v2058)
  t546 = extract<39:32>(v2058)
  t547 = extract<31:24>(v2058)
  t548 = extract<23:16>(v2058)
  t549 = extract<15:8>(v2058)
  t550 = extract<63:56>(v2056)
  t551 = extract<55:48>(v2056)
  t552 = extract<47:40>(v2056)
  t553 = extract<39:32>(v2056)
  t554 = extract<31:24>(v2056)
  t555 = extract<23:16>(v2056)
  t556 = extract<15:8>(v2056)
  t557 = extract<63:56>(v2051)
  t558 = extract<55:48>(v2051)
  t559 = extract<47:40>(v2051)
  t560 = extract<39:32>(v2051)
  t561 = extract<31:24>(v2051)
  t562 = extract<23:16>(v2051)
  t563 = extract<15:8>(v2051)
  t564 = extract<63:56>(v2053)
  t565 = extract<55:48>(v2053)
  t566 = extract<47:40>(v2053)
  t567 = extract<39:32>(v2053)
  t568 = extract<31:24>(v2053)
  t569 = extract<23:16>(v2053)
  t570 = extract<15:8>(v2053)
  t571 = extract<63:56>(v2055)
  t572 = extract<55:48>(v2055)
  t573 = extract<47:40>(v2055)
  t574 = extract<39:32>(v2055)
  t575 = extract<31:24>(v2055)
  t576 = extract<23:16>(v2055)
  t577 = extract<15:8>(v2055)
  t578 = extract<63:56>(v2057)
  t579 = extract<55:48>(v2057)
  t580 = extract<47:40>(v2057)
  t581 = extract<39:32>(v2057)
  t582 = extract<31:24>(v2057)
  t583 = extract<23:16>(v2057)
  t584 = extract<15:8>(v2057)
  t585 = extract<63:56>(v2403)
  t586 = extract<55:48>(v2403)
  t587 = extract<47:40>(v2403)
  t588 = extract<39:32>(v2403)
  t589 = extract<31:24>(v2403)
  t590 = extract<23:16>(v2403)
  t591 = extract<15:8>(v2403)
  t592 = extract<63:56>(v2059)
  t593 = extract<55:48>(v2059)
  t594 = extract<47:40>(v2059)
  t595 = extract<39:32>(v2059)
  t596 = extract<31:24>(v2059)
  t597 = extract<23:16>(v2059)
  t598 = extract<15:8>(v2059)
  t599 = extract<63:56>(v2049)
  t600 = extract<55:48>(v2049)
  t601 = extract<47:40>(v2049)
  t602 = extract<39:32>(v2049)
  t603 = extract<31:24>(v2049)
  t604 = extract<23:16>(v2049)
  t605 = extract<15:8>(v2049)
  t606 = extract<63:56>(v3812)
  t607 = extract<55:48>(v3812)
  t608 = extract<47:40>(v3812)
  t609 = extract<39:32>(v3812)
  t610 = extract<31:24>(v3812)
  t611 = extract<23:16>(v3812)
  t612 = extract<15:8>(v3812)
  t613 = extract<63:56>(v3840)
  t614 = extract<55:48>(v3840)
  t615 = extract<47:40>(v3840)
  t616 = extract<39:32>(v3840)
  t617 = extract<31:24>(v3840)
  t618 = extract<23:16>(v3840)
  t619 = extract<15:8>(v3840)
  t620 = extract<63:56>(v3853)
  t621 = extract<55:48>(v3853)
  t622 = extract<47:40>(v3853)
  t623 = extract<39:32>(v3853)
  t624 = extract<31:24>(v3853)
  t625 = extract<23:16>(v3853)
  t626 = extract<15:8>(v3853)
  t627 = extract<63:56>(v3866)
  t628 = extract<55:48>(v3866)
  t629 = extract<47:40>(v3866)
  t630 = extract<39:32>(v3866)
  t631 = extract<31:24>(v3866)
  t632 = extract<23:16>(v3866)
  t633 = extract<15:8>(v3866)
  t634 = extract<63:56>(v3879)
  t635 = extract<55:48>(v3879)
  t636 = extract<47:40>(v3879)
  t637 = extract<39:32>(v3879)
  t638 = extract<31:24>(v3879)
  t639 = extract<23:16>(v3879)
  t640 = extract<15:8>(v3879)
  t641 = extract<63:56>(v3931)
  t642 = extract<55:48>(v3931)
  t643 = extract<47:40>(v3931)
  t644 = extract<39:32>(v3931)
  t645 = extract<31:24>(v3931)
  t646 = extract<23:16>(v3931)
  t647 = extract<15:8>(v3931)
  t648 = extract<63:56>(v3944)
  t649 = extract<55:48>(v3944)
  t650 = extract<47:40>(v3944)
  t651 = extract<39:32>(v3944)
  t652 = extract<31:24>(v3944)
  t653 = extract<23:16>(v3944)
  t654 = extract<15:8>(v3944)
  t655 = extract<63:56>(v3957)
  t656 = extract<55:48>(v3957)
  t657 = extract<47:40>(v3957)
  t658 = extract<39:32>(v3957)
  t659 = extract<31:24>(v3957)
  t660 = extract<23:16>(v3957)
  t661 = extract<15:8>(v3957)
  t662 = extract<31:0>(v4098)
  t663 = (v4102 & 0x3fffff)
  t664 = (v4102 + 0xbc)
  t665 = (v4117 & 0x3fffff)
  t666 = -(v4107)
  t667 = extract<31:0>((v4176 + v4154))
  t668 = (v4178 & 0x3fffff)
  t669 = (v4126 - v4107)
  t670 = (v4178 + zext<?>(v4204))
  t671 = (v4210 & 0x3fffff)
  t672 = extract<63:56>(v4098)
  t673 = extract<55:48>(v4098)
  t674 = extract<47:40>(v4098)
  t675 = extract<39:32>(v4098)
  t676 = extract<31:24>(v4098)
  t677 = extract<23:16>(v4098)
  t678 = extract<15:8>(v4098)
  t679 = (v4235 - v4194)
  t680 = (extract<31:0>(v4263) + zext<?>(v4272))
  t681 = -(v4194)
  t682 = (extract<31:0>(v4318) & extract<31:0>(v4176))
  t683 = (v4320 | extract<31:0>(v4302))
  t684 = (v4328 + v4278)
  t685 = (v4439 + 0xbc)
  t686 = (v4439 & 0x3fffff)
  t687 = (v4444 & 0x3fffff)
  t688 = -(v4462)
  t689 = (extract<31:0>(v4154) + extract<31:0>(v4524))
  t690 = (v4526 & 0x3fffff)
  t691 = (v4470 - v4462)
  t692 = (v4526 + zext<?>(v4547))
  t693 = (v4553 & 0x3fffff)
  t694 = (v4564 - v4537)
  t695 = (extract<31:0>(v4263) + zext<?>(v4597))
  t696 = -(v4537)
  t697 = (extract<31:0>(v4643) & extract<31:0>(v4524))
  t698 = (v4645 | extract<31:0>(v4627))
  t699 = (v4653 + v4603)
  t700 = extract<31:0>(v4384)
  t701 = extract<31:0>((v4729 + v4729))
  t702 = -((-(extract<7:0>((v4729 + v4729))) & 0x1f))
  t703 = extract<63:56>(v4991)
  t704 = extract<55:48>(v4991)
  t705 = extract<47:40>(v4991)
  t706 = extract<39:32>(v4991)
  t707 = extract<31:24>(v4991)
  t708 = extract<23:16>(v4991)
  t709 = extract<15:8>(v4991)
  t710 = extract<31:0>(v5257)
  t711 = ((v5255 == 1) ? 0x1 : 0x0)
  t712 = (v5333 - v5340)
  t713 = extract<31:0>(v5372)
  t714 = (v5259 & extract<31:0>(v5372))
  t715 = extract<63:56>(v5384)
  t716 = extract<55:48>(v5384)
  t717 = extract<47:40>(v5384)
  t718 = extract<39:32>(v5384)
  t719 = extract<31:24>(v5383)
  t720 = extract<23:16>(v5383)
  t721 = extract<15:8>(v5383)
  t722 = (v5833 - v5840)
  t723 = ((v5848 == 1) ? 0x1 : 0x0)
  t724 = (v5907 - v5914)
  t725 = extract<31:0>(v5931)
  t726 = (v5994 - v6010)
  t727 = extract<31:0>(v6027)
  t728 = ((v6025 == 1) ? 0x1 : 0x0)
  t729 = (((v5929 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0))
  t730 = zext<?>(v6143)
  t731 = (v6144 & v6029)
  t732 = extract<63:56>(v6148)
  t733 = extract<55:48>(v6148)
  t734 = extract<47:40>(v6148)
  t735 = extract<39:32>(v6148)
  t736 = extract<31:24>(v6147)
  t737 = extract<23:16>(v6147)
  t738 = extract<15:8>(v6147)
  t739 = extract<63:56>(v6853)
  t740 = extract<55:48>(v6853)
  t741 = extract<47:40>(v6853)
  t742 = extract<39:32>(v6853)
  t743 = extract<31:24>(v6853)
  t744 = extract<23:16>(v6853)
  t745 = extract<15:8>(v6853)
  t746 = extract<63:56>(v7220)
  t747 = extract<55:48>(v7220)
  t748 = extract<47:40>(v7220)
  t749 = extract<39:32>(v7220)
  t750 = extract<31:24>(v7220)
  t751 = extract<23:16>(v7220)
  t752 = extract<15:8>(v7220)
  t753 = extract<63:56>(v7252)
  t754 = extract<55:48>(v7252)
  t755 = extract<47:40>(v7252)
  t756 = extract<39:32>(v7252)
  t757 = extract<31:24>(v7252)
  t758 = extract<23:16>(v7252)
  t759 = extract<15:8>(v7252)
  t760 = extract<63:56>(v7364)
  t761 = extract<55:48>(v7364)
  t762 = extract<47:40>(v7364)
  t763 = extract<39:32>(v7364)
  t764 = extract<31:24>(v7364)
  t765 = extract<23:16>(v7364)
  t766 = extract<15:8>(v7364)
  t767 = (((v6025 == 1) ? 0x1 : 0x0) & ((v5848 == 1) ? 0x1 : 0x0))
  t768 = zext<?>(v7393)
  t769 = (v7397 & v7394)
  t770 = (((v5355 == 1) ? 0x1 : 0x0) & v5266)
  t771 = zext<?>(v7485)
  t772 = (extract<31:0>(v7672) ^ extract<31:0>(v7694))
  t773 = (0x6cdda255 * v7701)
  t774 = (extract<31:0>(v7718) ^ extract<31:0>(v7740))
  t775 = (0x58da562f * v7752)
  t776 = (v7760 ^ v7747)
  t777 = extract<31:0>(v7794)
  t778 = (extract<31:0>(v8246) & 0x6e97364)
  t779 = (v8206 - v8199)
  t780 = (extract<31:0>(v8276) | v8253)
  t781 = (v8199 - v8192)
  t782 = extract<63:56>(v8296)
  t783 = extract<55:48>(v8296)
  t784 = extract<47:40>(v8296)
  t785 = extract<39:32>(v8296)
  t786 = extract<31:24>(v8296)
  t787 = extract<23:16>(v8296)
  t788 = extract<15:8>(v8296)
  t789 = extract<63:56>(v7131)
  t790 = extract<55:48>(v7131)
  t791 = extract<47:40>(v7131)
  t792 = extract<39:32>(v7131)
  t793 = extract<31:24>(v7131)
  t794 = extract<23:16>(v7131)
  t795 = extract<15:8>(v7131)
  t796 = extract<63:56>(v8320)
  t797 = extract<55:48>(v8320)
  t798 = extract<47:40>(v8320)
  t799 = extract<39:32>(v8320)
  t800 = extract<31:24>(v8320)
  t801 = extract<23:16>(v8320)
  t802 = extract<15:8>(v8320)
  t803 = extract<63:56>(v8333)
  t804 = extract<55:48>(v8333)
  t805 = extract<47:40>(v8333)
  t806 = extract<39:32>(v8333)
  t807 = extract<31:24>(v8333)
  t808 = extract<23:16>(v8333)
  t809 = extract<15:8>(v8333)
  t810 = extract<63:56>(v8370)
  t811 = extract<55:48>(v8370)
  t812 = extract<47:40>(v8370)
  t813 = extract<39:32>(v8370)
  t814 = extract<31:24>(v8370)
  t815 = extract<23:16>(v8370)
  t816 = extract<15:8>(v8370)
  t817 = extract<63:56>(v8089)
  t818 = extract<55:48>(v8089)
  t819 = extract<47:40>(v8089)
  t820 = extract<39:32>(v8089)
  t821 = extract<31:24>(v8089)
  t822 = extract<23:16>(v8089)
  t823 = extract<15:8>(v8089)
  t824 = extract<63:56>(v8213)
  t825 = extract<55:48>(v8213)
  t826 = extract<47:40>(v8213)
  t827 = extract<39:32>(v8213)
  t828 = extract<31:24>(v8213)
  t829 = extract<23:16>(v8213)
  t830 = extract<15:8>(v8213)
  t831 = (extract<31:0>(v8239) + zext<?>(v8288))
  t832 = (v8418 - v8278)
  t833 = (v8427 + 0x374b9b2)
  t834 = extract<63:56>(v8521)
  t835 = extract<55:48>(v8521)
  t836 = extract<47:40>(v8521)
  t837 = extract<39:32>(v8521)
  t838 = extract<31:24>(v8521)
  t839 = extract<23:16>(v8521)
  t840 = extract<15:8>(v8521)
  t841 = extract<63:56>(v8877)
  t842 = extract<55:48>(v8877)
  t843 = extract<47:40>(v8877)
  t844 = extract<39:32>(v8877)
  t845 = extract<31:24>(v8877)
  t846 = extract<23:16>(v8877)
  t847 = extract<15:8>(v8877)
  t848 = extract<31:0>(v8917)
  t849 = (v9100 & 0xffffff)
  t850 = extract<31:0>((0x10 + v8917))
  t851 = (v9111 & 0xffffff)
  t852 = extract<31:0>(v9124)
  t853 = (v9131 & 0xffffff)
  t854 = (v9114 - v9103)
  t855 = (extract<31:0>(v9124) + zext<?>(v9144))
  t856 = (0xffffff & v9150)
  t857 = extract<63:56>(v8917)
  t858 = extract<55:48>(v8917)
  t859 = extract<47:40>(v8917)
  t860 = extract<39:32>(v8917)
  t861 = extract<31:24>(v8917)
  t862 = extract<23:16>(v8917)
  t863 = extract<15:8>(v8917)
  t864 = (v9159 - v9134)
  t865 = extract<63:56>(v9213)
  t866 = extract<55:48>(v9213)
  t867 = extract<47:40>(v9213)
  t868 = extract<39:32>(v9213)
  t869 = extract<31:24>(v9213)
  t870 = extract<23:16>(v9213)
  t871 = extract<15:8>(v9213)
  t872 = extract<63:56>(v9228)
  t873 = extract<55:48>(v9228)
  t874 = extract<47:40>(v9228)
  t875 = extract<39:32>(v9228)
  t876 = extract<31:24>(v9228)
  t877 = extract<23:16>(v9228)
  t878 = extract<15:8>(v9228)
  t879 = extract<63:56>(v9241)
  t880 = extract<55:48>(v9241)
  t881 = extract<47:40>(v9241)
  t882 = extract<39:32>(v9241)
  t883 = extract<31:24>(v9241)
  t884 = extract<23:16>(v9241)
  t885 = extract<15:8>(v9241)
  t886 = extract<63:56>(v9254)
  t887 = extract<55:48>(v9254)
  t888 = extract<47:40>(v9254)
  t889 = extract<39:32>(v9254)
  t890 = extract<31:24>(v9254)
  t891 = extract<23:16>(v9254)
  t892 = extract<15:8>(v9254)
  t893 = extract<63:56>(v9267)
  t894 = extract<55:48>(v9267)
  t895 = extract<47:40>(v9267)
  t896 = extract<39:32>(v9267)
  t897 = extract<31:24>(v9267)
  t898 = extract<23:16>(v9267)
  t899 = extract<15:8>(v9267)
  t900 = extract<63:56>(v9321)
  t901 = extract<55:48>(v9321)
  t902 = extract<47:40>(v9321)
  t903 = extract<39:32>(v9321)
  t904 = extract<31:24>(v9321)
  t905 = extract<23:16>(v9321)
  t906 = extract<15:8>(v9321)
  t907 = extract<63:56>(v9347)
  t908 = extract<55:48>(v9347)
  t909 = extract<47:40>(v9347)
  t910 = extract<39:32>(v9347)
  t911 = extract<31:24>(v9347)
  t912 = extract<23:16>(v9347)
  t913 = extract<15:8>(v9347)
  t914 = extract<63:56>(v9360)
  t915 = extract<55:48>(v9360)
  t916 = extract<47:40>(v9360)
  t917 = extract<39:32>(v9360)
  t918 = extract<31:24>(v9360)
  t919 = extract<23:16>(v9360)
  t920 = extract<15:8>(v9360)
  t921 = extract<63:56>(v9373)
  t922 = extract<55:48>(v9373)
  t923 = extract<47:40>(v9373)
  t924 = extract<39:32>(v9373)
  t925 = extract<31:24>(v9373)
  t926 = extract<23:16>(v9373)
  t927 = extract<15:8>(v9373)
  t928 = (extract<15:0>(v9194) + zext<?>(v9203))
  t929 = zext<?>(v9422)
  t930 = extract<63:56>(v10328)
  t931 = extract<55:48>(v10328)
  t932 = extract<47:40>(v10328)
  t933 = extract<39:32>(v10328)
  t934 = extract<31:24>(v10328)
  t935 = extract<23:16>(v10328)
  t936 = extract<15:8>(v10328)
  t937 = extract<63:56>(v10345)
  t938 = extract<55:48>(v10345)
  t939 = extract<47:40>(v10345)
  t940 = extract<39:32>(v10345)
  t941 = extract<31:24>(v10345)
  t942 = extract<23:16>(v10345)
  t943 = extract<15:8>(v10345)
  t944 = extract<63:56>(v10368)
  t945 = extract<55:48>(v10368)
  t946 = extract<47:40>(v10368)
  t947 = extract<39:32>(v10368)
  t948 = extract<31:24>(v10368)
  t949 = extract<23:16>(v10368)
  t950 = extract<15:8>(v10368)
  t951 = extract<63:56>(v10751)
  t952 = extract<55:48>(v10751)
  t953 = extract<47:40>(v10751)
  t954 = extract<39:32>(v10751)
  t955 = extract<31:24>(v10751)
  t956 = extract<23:16>(v10751)
  t957 = extract<15:8>(v10751)
  t958 = extract<63:56>(v10770)
  t959 = extract<55:48>(v10770)
  t960 = extract<47:40>(v10770)
  t961 = extract<39:32>(v10770)
  t962 = extract<31:24>(v10770)
  t963 = extract<23:16>(v10770)
  t964 = extract<15:8>(v10770)
  t965 = (v10865 - v10872)
  t966 = (extract<31:0>(v10884) & extract<31:0>(v10812))
  t967 = extract<63:56>(v10887)
  t968 = extract<55:48>(v10887)
  t969 = extract<47:40>(v10887)
  t970 = extract<39:32>(v10887)
  t971 = extract<31:24>(v10886)
  t972 = extract<23:16>(v10886)
  t973 = extract<15:8>(v10886)
  t974 = extract<63:56>(v11530)
  t975 = extract<55:48>(v11530)
  t976 = extract<47:40>(v11530)
  t977 = extract<39:32>(v11530)
  t978 = extract<31:24>(v11530)
  t979 = extract<23:16>(v11530)
  t980 = extract<15:8>(v11530)
  t981 = extract<63:56>(v11803)
  t982 = extract<55:48>(v11803)
  t983 = extract<47:40>(v11803)
  t984 = extract<39:32>(v11803)
  t985 = extract<31:24>(v11803)
  t986 = extract<23:16>(v11803)
  t987 = extract<15:8>(v11803)
  t988 = (v12028 - v12035)
  t989 = extract<31:0>(v12052)
  t990 = ((v12050 == 1) ? 0x1 : 0x0)
  t991 = (v12054 & 0x1)
  t992 = (v12125 - v12132)
  t993 = extract<63:56>(v12195)
  t994 = extract<55:48>(v12195)
  t995 = extract<47:40>(v12195)
  t996 = extract<39:32>(v12195)
  t997 = extract<31:24>(v12195)
  t998 = extract<23:16>(v12195)
  t999 = extract<15:8>(v12195)
  t1000 = (v12221 - v12228)
  t1001 = extract<31:0>(v12149)
  t1002 = (v12247 & extract<31:0>(v12245))
  t1003 = (v12250 & v12117)
  t1004 = extract<63:56>(v12422)
  t1005 = extract<55:48>(v12422)
  t1006 = extract<47:40>(v12422)
  t1007 = extract<39:32>(v12422)
  t1008 = extract<31:24>(v12422)
  t1009 = extract<23:16>(v12422)
  t1010 = extract<15:8>(v12422)
  t1011 = extract<63:56>(v12430)
  t1012 = extract<55:48>(v12430)
  t1013 = extract<47:40>(v12430)
  t1014 = extract<39:32>(v12430)
  t1015 = extract<31:24>(v12430)
  t1016 = extract<23:16>(v12430)
  t1017 = extract<15:8>(v12430)
  t1018 = extract<63:56>(v12638)
  t1019 = extract<55:48>(v12638)
  t1020 = extract<47:40>(v12638)
  t1021 = extract<39:32>(v12638)
  t1022 = extract<31:24>(v12638)
  t1023 = extract<23:16>(v12638)
  t1024 = extract<15:8>(v12638)
  t1025 = (extract<31:0>(v12736) & 0x3ca1a4d)
  t1026 = (v12720 - v12713)
  t1027 = (extract<31:0>(v12729) + zext<?>(v12753))
  t1028 = (v12720 - v12768)
  t1029 = (v12759 - (v12743 + zext<?>(v12777)))
  t1030 = (v12783 + 0x3e50d26)
  t1031 = extract<63:56>(v12420)
  t1032 = extract<55:48>(v12420)
  t1033 = extract<47:40>(v12420)
  t1034 = extract<39:32>(v12420)
  t1035 = extract<31:24>(v12258)
  t1036 = extract<23:16>(v12258)
  t1037 = extract<15:8>(v12258)
  t1038 = extract<63:56>(v12874)
  t1039 = extract<55:48>(v12874)
  t1040 = extract<47:40>(v12874)
  t1041 = extract<39:32>(v12874)
  t1042 = extract<31:24>(v12874)
  t1043 = extract<23:16>(v12874)
  t1044 = extract<15:8>(v12874)
  t1045 = extract<63:56>(v12934)
  t1046 = extract<55:48>(v12934)
  t1047 = extract<47:40>(v12934)
  t1048 = extract<39:32>(v12934)
  t1049 = extract<31:24>(v12934)
  t1050 = extract<23:16>(v12934)
  t1051 = extract<15:8>(v12934)
  t1052 = (extract<31:0>(v12149) & extract<31:0>(v12052))
  t1053 = (extract<31:0>(v12245) & 0x1)
  t1054 = (v12949 & v12959)
  t1055 = (v12967 | 0x1)
  t1056 = (0x1 | v12986)
  t1057 = extract<63:56>(v13188)
  t1058 = extract<55:48>(v13188)
  t1059 = extract<47:40>(v13188)
  t1060 = extract<39:32>(v13188)
  t1061 = extract<31:24>(v13188)
  t1062 = extract<23:16>(v13188)
  t1063 = extract<15:8>(v13188)
  t1064 = extract<63:56>(v13253)
  t1065 = extract<55:48>(v13253)
  t1066 = extract<47:40>(v13253)
  t1067 = extract<39:32>(v13253)
  t1068 = extract<31:24>(v13253)
  t1069 = extract<23:16>(v13253)
  t1070 = extract<15:8>(v13253)
  t1071 = extract<63:56>(v13296)
  t1072 = extract<55:48>(v13296)
  t1073 = extract<47:40>(v13296)
  t1074 = extract<39:32>(v13296)
  t1075 = extract<31:24>(v13296)
  t1076 = extract<23:16>(v13296)
  t1077 = extract<15:8>(v13296)
  t1078 = extract<63:56>(v13345)
  t1079 = extract<55:48>(v13345)
  t1080 = extract<47:40>(v13345)
  t1081 = extract<39:32>(v13345)
  t1082 = extract<31:24>(v13345)
  t1083 = extract<23:16>(v13345)
  t1084 = extract<15:8>(v13345)
  t1085 = extract<63:56>(v13605)
  t1086 = extract<55:48>(v13605)
  t1087 = extract<47:40>(v13605)
  t1088 = extract<39:32>(v13605)
  t1089 = extract<31:24>(v13605)
  t1090 = extract<23:16>(v13605)
  t1091 = extract<15:8>(v13605)
  t1092 = extract<63:56>(v13668)
  t1093 = extract<55:48>(v13668)
  t1094 = extract<47:40>(v13668)
  t1095 = extract<39:32>(v13668)
  t1096 = extract<31:24>(v13668)
  t1097 = extract<23:16>(v13668)
  t1098 = extract<15:8>(v13668)
  t1099 = extract<63:56>(v13827)
  t1100 = extract<55:48>(v13827)
  t1101 = extract<47:40>(v13827)
  t1102 = extract<39:32>(v13827)
  t1103 = extract<31:24>(v13827)
  t1104 = extract<23:16>(v13827)
  t1105 = extract<15:8>(v13827)
  t1106 = extract<63:56>(v14050)
  t1107 = extract<55:48>(v14050)
  t1108 = extract<47:40>(v14050)
  t1109 = extract<39:32>(v14050)
  t1110 = extract<31:24>(v14050)
  t1111 = extract<23:16>(v14050)
  t1112 = extract<15:8>(v14050)
  t1113 = extract<63:56>(v14058)
  t1114 = extract<55:48>(v14058)
  t1115 = extract<47:40>(v14058)
  t1116 = extract<39:32>(v14058)
  t1117 = extract<31:24>(v14058)
  t1118 = extract<23:16>(v14058)
  t1119 = extract<15:8>(v14058)
  t1120 = extract<63:56>(v14090)
  t1121 = extract<55:48>(v14090)
  t1122 = extract<47:40>(v14090)
  t1123 = extract<39:32>(v14090)
  t1124 = extract<31:24>(v14090)
  t1125 = extract<23:16>(v14090)
  t1126 = extract<15:8>(v14090)
  t1127 = extract<63:56>(v14088)
  t1128 = extract<55:48>(v14088)
  t1129 = extract<47:40>(v14088)
  t1130 = extract<39:32>(v14088)
  t1131 = extract<31:24>(v14088)
  t1132 = extract<23:16>(v14088)
  t1133 = extract<15:8>(v14088)
  t1134 = extract<7:0>(v14236)
  t1135 = (0x2 * extract<7:0>(v14236))
  t1136 = (0x3 * extract<7:0>(v14236))
  t1137 = (0x4 * extract<7:0>(v14236))
  t1138 = (0x5 * extract<7:0>(v14236))
  t1139 = (0x6 * extract<7:0>(v14236))
  t1140 = (0x7 * extract<7:0>(v14236))
  t1141 = (0x8 * extract<7:0>(v14236))
  t1142 = (0x9 * extract<7:0>(v14236))
  t1143 = (0xa * extract<7:0>(v14236))
  t1144 = (0xb * extract<7:0>(v14236))
  t1145 = (0xc * extract<7:0>(v14236))
  t1146 = (0xd * extract<7:0>(v14236))
  t1147 = (0xe * extract<7:0>(v14236))
  t1148 = (0xf * extract<7:0>(v14236))
  t1149 = (0x10 * extract<7:0>(v14236))
  t1150 = (0x11 * extract<7:0>(v14236))
  t1151 = (0x12 * extract<7:0>(v14236))
  t1152 = (0x13 * extract<7:0>(v14236))
  t1153 = (0x14 * extract<7:0>(v14236))
  t1154 = (0x15 * extract<7:0>(v14236))
  t1155 = (0x16 * extract<7:0>(v14236))
  t1156 = (0x17 * extract<7:0>(v14236))
  t1157 = (0x18 * extract<7:0>(v14236))
  t1158 = (0x19 * extract<7:0>(v14236))
  t1159 = (0x1a * extract<7:0>(v14236))
  t1160 = (0x1b * extract<7:0>(v14236))
  t1161 = (0x1c * extract<7:0>(v14236))
  t1162 = (0x1d * extract<7:0>(v14236))
  t1163 = (0x1e * extract<7:0>(v14236))
  t1164 = (0x1f * extract<7:0>(v14236))
  t1165 = (0x20 * extract<7:0>(v14236))
  t1166 = (0x21 * extract<7:0>(v14236))
  t1167 = (0x22 * extract<7:0>(v14236))
  t1168 = (0x23 * extract<7:0>(v14236))
  t1169 = (0x24 * extract<7:0>(v14236))
  t1170 = (0x25 * extract<7:0>(v14236))
  t1171 = (0x26 * extract<7:0>(v14236))
  t1172 = (0x27 * extract<7:0>(v14236))
  t1173 = (0x28 * extract<7:0>(v14236))
  t1174 = (0x29 * extract<7:0>(v14236))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14011b4bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141904ad5: mov rbp, rsp
    rbp = v2770;

    // 0x141904adf: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141904aeb: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141904af3: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141904b32: mov rax, rsi
    rax = v2865;

    // 0x141904b4a: mov rcx, rsi
    rcx = v2882;

    // 0x141904b64: add r13, rsi
    r13 = v2925;

    // 0x141904ba4: mov rdi, r9
    rdi = v2805;

    // 0x141904ba7: xor rdi, rsi
    rdi = v3012;

    // 0x141904bae: mov rcx, rdi
    rcx = v3023;

    // 0x141904bb5: mov rax, rdi
    rax = v3023;

    // 0x141904bcc: mov r8, r9
    r8 = v2805;

    // 0x141904bcf: mov r10, r9
    r10 = v2805;

    // 0x141904bd2: xor r8, rdi
    r8 = v3059;

    // 0x141904bd9: mov rcx, r8
    rcx = v3072;

    // 0x141904be0: mov r9, r8
    r9 = v3072;

    // 0x141904c1c: mov r8, r10
    r8 = v3063;

    // 0x141904c1f: xor r8, rdi
    r8 = v3163;

    // 0x141904c26: mov rcx, r8
    rcx = v3174;

    // 0x141904c2d: mov r9, r8
    r9 = v3174;

    // 0x141904c6d: mov r9, r10
    r9 = v3063;

    // 0x141904c70: mov r11, r10
    r11 = v3063;

    // 0x141904c73: xor r9, rdi
    r9 = v3261;

    // 0x141904c7a: mov rcx, r9
    rcx = v3274;

    // 0x141904c81: mov r10, r9
    r10 = v3274;

    // 0x141904cbc: mov r10, r11
    r10 = v3265;

    // 0x141904cbf: xor r10, rdi
    r10 = v3360;

    // 0x141904cc6: mov rcx, r10
    rcx = v3371;

    // 0x141904ccd: mov rdx, r10
    rdx = v3371;

    // 0x141904ce8: mov r10, r11
    r10 = v3265;

    // 0x141904ceb: mov rax, r11
    rax = v3265;

    // 0x141904cee: xor r10, rdi
    r10 = v3411;

    // 0x141904cf5: mov rcx, r10
    rcx = v3424;

    // 0x141904cfc: mov r11, r10
    r11 = v3424;

    // 0x141904d10: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2999;

    // 0x141904d39: mov r10, rax
    r10 = v3415;

    // 0x141904d43: xor r10, rdi
    r10 = v3498;

    // 0x141904d4a: mov rcx, r10
    rcx = v3520;

    // 0x141904d51: mov r11, r10
    r11 = v3520;

    // 0x141904d8f: xor rax, rsi
    rax = v3604;

    // 0x141904d96: mov rcx, rax
    rcx = v3613;

    // 0x141904d9d: mov r11, rax
    r11 = v3613;

    // 0x141904dcf: or r9, qword ptr [rbp - 0x20]
    r9 = v3358;

    // 0x141904dee: mov rdi, rcx
    rdi = v3716;

    // 0x141904df1: or rdi, rax
    rdi = v3734;

    // 0x141904dfb: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2958;

    // 0x141904e02: or r15, rdi
    r15 = v3767;

    // 0x141904e19: imul rcx, r14
    rcx = v3794;

    // 0x141904e33: imul rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141904e43: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141904e4e: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141904e5a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141904e66: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141904e72: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141904e81: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141904eab: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141904eba: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141904ec9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141904ef1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2807;

    // 0x141904f0e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2882;

    // 0x141904f22: mov r13, qword ptr [rbp - 0x58]
    r13 = v2835;

    // 0x141904f26: or r13, rax
    r13 = v4052;

    // 0x141904f29: imul rsi, r13
    rsi = v4044;

    // 0x141904f57: imul rcx, rdi
    rcx = t1;

    // 0x141904f5b: lea r11d, [r8 + rcx]
    r11 = t2;

    // 0x141904f5f: mov r15d, r11d
    r15 = t2;

    // 0x141904f62: and r15d, edx
    r15 = t3;

    // 0x141904f6a: add r11d, edi
    r11 = t4;

    // 0x141904f6d: and r11d, edx
    r11 = t5;

    // 0x141904f70: mov r9, r8
    r9 = v4083;

    // 0x141904f7c: mov rsi, rcx
    rsi = v4098;

    // 0x141904f7f: shr rsi, 0x16
    rsi = t6;

    // 0x141904f89: seta r10b
    r10 = t7;

    // 0x141904f8d: lea r14d, [r10 + rsi]
    r14 = t8;

    // 0x141904f98: lea r12d, [r14 + r9]
    r12 = t8;

    // 0x141904f9c: and r12d, edx
    r12 = t9;

    // 0x141904fa2: adc r9d, r14d
    r9 = t10;

    // 0x141904fa5: mov r15d, r9d
    r15 = t10;

    // 0x141904fa8: shl r9, 0x16
    r9 = t11;

    // 0x141904fac: or r9, r11
    r9 = t12;

    // 0x141904faf: and r15d, edx
    r15 = t13;

    // 0x141904fb6: mov r11, rcx
    r11 = v4098;

    // 0x141904fbd: shr r11, 0x2c
    r11 = t14;

    // 0x141904fc4: adc r8d, r11d
    r8 = t15;

    // 0x141904fcd: seta r15b
    r15 = t16;

    // 0x141904fdb: sete r12b
    r12 = t17;

    // 0x141904fdf: and r12d, r10d
    r12 = t18;

    // 0x141904fe2: or r12d, r15d
    r12 = t19;

    // 0x141904fe5: add r12d, r8d
    r12 = t20;

    // 0x141904fe8: shl r12, 0x2c
    r12 = t21;

    // 0x141904ff6: and r9, rax
    r9 = t22;

    // 0x141904ff9: or r9, r12
    r9 = t23;

    // 0x141905003: mov r8, rbx
    r8 = v4368;

    // 0x141905006: sub r8, r9
    r8 = t24;

    // 0x141905009: imul r8, r13
    r8 = v4372;

    // 0x14190500d: mov r8b, byte ptr [r8 + r9]
    r8 = t25;

    // 0x14190501f: mov rax, qword ptr [rbp - 0x10]
    rax = v2882;

    // 0x141905033: imul r10, r13
    r10 = v4407;

    // 0x14190504c: lea r14d, [rax + rcx]
    r14 = t26;

    // 0x141905050: mov r15d, r14d
    r15 = t26;

    // 0x141905053: add r14d, edi
    r14 = t27;

    // 0x14190505c: and r15d, edx
    r15 = t28;

    // 0x14190505f: and r14d, edx
    r14 = t29;

    // 0x141905062: mov r10, rax
    r10 = v4437;

    // 0x141905065: mov r9, rax
    r9 = v4437;

    // 0x14190507a: seta al
    rax = t30;

    // 0x14190507d: add esi, eax
    rsi = t31;

    // 0x14190507f: lea r12d, [rsi + r10]
    r12 = t31;

    // 0x141905083: and r12d, edx
    r12 = t32;

    // 0x141905089: adc r10d, esi
    r10 = t33;

    // 0x14190508c: mov r15d, r10d
    r15 = t33;

    // 0x14190508f: and r15d, edx
    r15 = t34;

    // 0x141905092: shl r10, 0x16
    r10 = t35;

    // 0x141905096: or r10, r14
    r10 = t36;

    // 0x141905099: mov rdx, r9
    rdx = v4480;

    // 0x1419050a3: adc edx, r11d
    rdx = t37;

    // 0x1419050ac: seta r11b
    r11 = t38;

    // 0x1419050b8: sete dil
    rdi = t39;

    // 0x1419050bc: and edi, eax
    rdi = t40;

    // 0x1419050be: or edi, r11d
    rdi = t41;

    // 0x1419050c1: add edi, edx
    rdi = t42;

    // 0x1419050cd: and r10, rax
    r10 = t43;

    // 0x1419050d0: shl rdi, 0x2c
    rdi = t44;

    // 0x1419050d4: or r10, rdi
    r10 = t45;

    // 0x1419050d7: mov r14, rbx
    r14 = v4368;

    // 0x1419050da: mov r9, rbx
    r9 = v4368;

    // 0x1419050dd: sub r9, r10
    r9 = t46;

    // 0x1419050e0: imul r9, r13
    r9 = v4697;

    // 0x1419050fd: mov ecx, r8d
    rcx = t47;

    // 0x141905100: and cl, sil
    rcx = t48;

    // 0x141905103: lea edx, [r8 + rsi]
    rdx = t49;

    // 0x141905107: mov ebx, edx
    rbx = t49;

    // 0x141905109: lea eax, [rcx + rcx]
    rax = t50;

    // 0x14190510c: sub dl, al
    rdx = t51;

    // 0x141905114: and bl, 0x1f
    rbx = t52;

    // 0x141905117: shr r8b, 5
    r8 = t25;

    // 0x14190511f: shr cl, 4
    rcx = t48;

    // 0x141905128: and dl, 0x1f
    rdx = t53;

    // 0x14190512d: sbb sil, cl
    rsi = t54;

    // 0x141905130: shl sil, 5
    rsi = t55;

    // 0x141905134: or sil, dl
    rsi = t56;

    // 0x141905137: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x14190513b: mov rdx, r11
    rdx = v4842;

    // 0x14190514f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2807;

    // 0x14190518a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4098;

    // 0x14190518e: mov r12, rdi
    r12 = v4923;

    // 0x141905191: xor r12, rbx
    r12 = t57;

    // 0x141905194: imul r12, rbx
    r12 = t58;

    // 0x141905198: mov rcx, r12
    rcx = v4934;

    // 0x14190519b: shr rcx, 0x3c
    rcx = t59;

    // 0x14190519f: mov r8, r12
    r8 = v4934;

    // 0x1419051a2: shr r8, 0x20
    r8 = t60;

    // 0x1419051a6: shr r8, cl
    r8 = t61;

    // 0x1419051ba: xor r8, r12
    r8 = t62;

    // 0x1419051bd: imul r8, rbx
    r8 = t63;

    // 0x1419051cb: mov rbx, rdi
    rbx = v4923;

    // 0x1419051ce: xor rbx, r11
    rbx = t64;

    // 0x1419051d1: imul rbx, r11
    rbx = t65;

    // 0x1419051d5: mov rcx, rbx
    rcx = v5006;

    // 0x1419051d8: shr rcx, 0x3c
    rcx = t66;

    // 0x1419051dc: mov r12, rbx
    r12 = v5006;

    // 0x1419051df: shr r12, 0x20
    r12 = t67;

    // 0x1419051e3: shr r12, cl
    r12 = t68;

    // 0x1419051e6: xor r12, rbx
    r12 = t69;

    // 0x1419051e9: imul r12, r11
    r12 = t70;

    // 0x1419051ff: mov r14, rax
    r14 = v5052;

    // 0x141905228: xor r12, r8
    r12 = t71;

    // 0x141905237: xor r11, r12
    r11 = t72;

    // 0x14190523a: setne al
    rax = t73;

    // 0x14190524b: mov rdx, rdi
    rdx = v4923;

    // 0x14190524e: xor rdx, r12
    rdx = t74;

    // 0x141905251: imul rdx, r12
    rdx = t75;

    // 0x141905255: mov rcx, rdx
    rcx = v5150;

    // 0x141905258: shr rcx, 0x3c
    rcx = t76;

    // 0x14190525c: mov rax, rdx
    rax = v5150;

    // 0x14190525f: shr rax, 0x20
    rax = t77;

    // 0x141905263: shr rax, cl
    rax = t78;

    // 0x14190526a: xor rax, rdx
    rax = t79;

    // 0x14190526d: imul rax, r12
    rax = t80;

    // 0x141905271: mov r10, r8
    r10 = v4991;

    // 0x141905278: xor rax, r8
    rax = t81;

    // 0x141905287: xor rcx, rax
    rcx = t82;

    // 0x14190528a: setne dl
    rdx = t83;

    // 0x141905296: or rcx, r11
    rcx = t84;

    // 0x141905299: sete al
    rax = t85;

    // 0x14190529c: mov r9d, eax
    r9 = t86;

    // 0x1419052af: xor rdi, rax
    rdi = t87;

    // 0x1419052b2: imul rdi, rax
    rdi = t88;

    // 0x1419052b6: mov rcx, rdi
    rcx = v5278;

    // 0x1419052b9: shr rcx, 0x3c
    rcx = t89;

    // 0x1419052bd: mov rsi, rdi
    rsi = v5278;

    // 0x1419052c0: shr rsi, 0x20
    rsi = t90;

    // 0x1419052c4: shr rsi, cl
    rsi = t91;

    // 0x1419052d7: xor rsi, rdi
    rsi = t92;

    // 0x1419052da: imul rsi, rax
    rsi = t93;

    // 0x1419052de: xor rsi, r10
    rsi = t94;

    // 0x1419052f0: setne cl
    rcx = t95;

    // 0x1419052ff: sete al
    rax = t96;

    // 0x141905308: mov ecx, r9d
    rcx = t86;

    // 0x14190530b: and ecx, eax
    rcx = t97;

    // 0x141905311: mov rax, rcx
    rax = v5384;

    // 0x141905314: imul rax, qword ptr [rbp - 0x60]
    rax = t98;

    // 0x141905319: add rax, r15
    rax = t99;

    // 0x14190531c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2865;

    // 0x141905331: mov r11, qword ptr [rbp - 0x28]
    r11 = v2807;

    // 0x141905338: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4846;

    // 0x14190533f: sub rcx, rax
    rcx = v5435;

    // 0x14190535f: add r8, rax
    r8 = v5309;

    // 0x141905362: sub rcx, rax
    rcx = v5470;

    // 0x141905365: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4019;

    // 0x14190536d: add r8, rdx
    r8 = v5478;

    // 0x141905370: mov r9, r8
    r9 = v5500;

    // 0x141905373: sub rcx, rdx
    rcx = v5486;

    // 0x1419053b1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3944;

    // 0x1419053b8: sub rdx, rcx
    rdx = t100;

    // 0x1419053bb: mov r8, qword ptr [rbp - 0x20]
    r8 = v3892;

    // 0x1419053bf: sub rdx, rsi
    rdx = v5570;

    // 0x1419053c2: sub rdx, r8
    rdx = t101;

    // 0x1419053cf: add rdi, rdx
    rdi = t102;

    // 0x1419053d5: add rcx, rsi
    rcx = v5606;

    // 0x1419053e5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2999;

    // 0x1419053ed: add rdx, rdi
    rdx = v5624;

    // 0x141905402: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3879;

    // 0x141905409: mov rdx, r9
    rdx = v5663;

    // 0x14190540c: xor rdx, rsi
    rdx = t103;

    // 0x14190540f: imul rdx, rsi
    rdx = t104;

    // 0x141905413: mov rcx, rdx
    rcx = v5674;

    // 0x141905416: shr rcx, 0x3c
    rcx = t105;

    // 0x14190541a: mov rax, rdx
    rax = v5674;

    // 0x14190541d: shr rax, 0x20
    rax = t106;

    // 0x141905421: shr rax, cl
    rax = t107;

    // 0x141905424: xor rax, rdx
    rax = t108;

    // 0x141905431: mov r8, r9
    r8 = v5663;

    // 0x141905434: xor r8, rdi
    r8 = t109;

    // 0x141905437: imul r8, rdi
    r8 = t110;

    // 0x14190543b: mov rcx, r8
    rcx = v5721;

    // 0x14190543e: shr rcx, 0x3c
    rcx = t111;

    // 0x141905442: mov rdx, r8
    rdx = v5721;

    // 0x141905445: shr rdx, 0x20
    rdx = t112;

    // 0x141905449: shr rdx, cl
    rdx = t113;

    // 0x14190544c: imul rax, rsi
    rax = t114;

    // 0x141905450: xor rdx, r8
    rdx = t115;

    // 0x141905453: imul rdx, rdi
    rdx = t116;

    // 0x141905457: xor rax, rdx
    rax = t117;

    // 0x141905464: mov rdi, r9
    rdi = v5663;

    // 0x141905467: xor rdi, rsi
    rdi = t118;

    // 0x14190546a: imul rdi, rsi
    rdi = t119;

    // 0x14190546e: mov rcx, rdi
    rcx = v5783;

    // 0x141905471: shr rcx, 0x3c
    rcx = t120;

    // 0x141905475: mov r8, rdi
    r8 = v5783;

    // 0x141905478: shr r8, 0x20
    r8 = t121;

    // 0x14190547c: shr r8, cl
    r8 = t122;

    // 0x141905489: add r13, rax
    r13 = t123;

    // 0x14190548c: xor r8, rdi
    r8 = t124;

    // 0x14190548f: imul r8, rsi
    r8 = t125;

    // 0x141905493: xor r8, rdx
    r8 = t126;

    // 0x1419054a3: sete r8b
    r8 = t127;

    // 0x1419054b5: mov rsi, r9
    rsi = v5663;

    // 0x1419054b8: xor rsi, rax
    rsi = t128;

    // 0x1419054bb: imul rsi, rax
    rsi = t129;

    // 0x1419054bf: mov rcx, rsi
    rcx = v5867;

    // 0x1419054c2: shr rcx, 0x3c
    rcx = t130;

    // 0x1419054c6: mov rdi, rsi
    rdi = v5867;

    // 0x1419054c9: shr rdi, 0x20
    rdi = t131;

    // 0x1419054cd: shr rdi, cl
    rdi = t132;

    // 0x1419054d0: xor rdi, rsi
    rdi = t133;

    // 0x1419054d3: imul rdi, rax
    rdi = t134;

    // 0x1419054d7: xor rdi, rdx
    rdi = t135;

    // 0x1419054e9: sete cl
    rcx = t136;

    // 0x1419054ec: mov ebx, ecx
    rbx = t137;

    // 0x1419054fb: mov rsi, r9
    rsi = v5663;

    // 0x1419054fe: xor rsi, rax
    rsi = t138;

    // 0x141905501: imul rsi, rax
    rsi = t139;

    // 0x141905505: mov rcx, rsi
    rcx = v5954;

    // 0x141905508: shr rcx, 0x3c
    rcx = t140;

    // 0x14190550c: mov rdi, rsi
    rdi = v5954;

    // 0x14190550f: shr rdi, 0x20
    rdi = t141;

    // 0x141905513: shr rdi, cl
    rdi = t142;

    // 0x141905516: xor rdi, rsi
    rdi = t143;

    // 0x141905519: imul rdi, rax
    rdi = t144;

    // 0x14190551d: xor rdi, rdx
    rdi = t145;

    // 0x141905520: mov eax, ebx
    rax = t137;

    // 0x141905522: and al, r8b
    rax = t146;

    // 0x141905534: sete dl
    rdx = t147;

    // 0x141905537: mov r15d, edx
    r15 = t148;

    // 0x14190554a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4437;

    // 0x14190554e: mov rsi, rbx
    rsi = v6041;

    // 0x141905551: xor rsi, rdx
    rsi = v6039;

    // 0x141905558: mov rcx, rsi
    rcx = v6052;

    // 0x14190555f: mov rdi, rsi
    rdi = v6052;

    // 0x141905573: mov r9, rbx
    r9 = v6041;

    // 0x141905576: xor r9, r8
    r9 = v6081;

    // 0x14190557d: mov rcx, r9
    rcx = v6092;

    // 0x141905584: mov r14, r9
    r14 = v6092;

    // 0x14190559c: movzx eax, al
    rax = t149;

    // 0x14190559f: and eax, r15d
    rax = t150;

    // 0x1419055a6: imul r13, rax
    r13 = t151;

    // 0x1419055cc: mov rdx, rbx
    rdx = v6041;

    // 0x1419055cf: xor rdx, rax
    rdx = v6193;

    // 0x1419055d6: mov rcx, rdx
    rcx = v6204;

    // 0x1419055dd: mov rsi, rdx
    rsi = v6204;

    // 0x141905610: mov rsi, rbx
    rsi = v6041;

    // 0x141905613: xor rsi, rax
    rsi = v6267;

    // 0x14190561a: mov rcx, rsi
    rcx = v6278;

    // 0x141905621: mov rdx, rsi
    rdx = v6278;

    // 0x141905658: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4098;

    // 0x14190565c: xor rsi, rdx
    rsi = t152;

    // 0x14190565f: imul rsi, rdx
    rsi = t153;

    // 0x141905663: mov rcx, rsi
    rcx = v6361;

    // 0x141905666: shr rcx, 0x3c
    rcx = t154;

    // 0x14190566a: mov r8, rsi
    r8 = v6361;

    // 0x14190566d: shr r8, 0x20
    r8 = t155;

    // 0x141905671: shr r8, cl
    r8 = t156;

    // 0x141905674: xor r8, rsi
    r8 = t157;

    // 0x141905677: imul r8, rdx
    r8 = t158;

    // 0x14190567b: xor r8, qword ptr [rbp - 0x40]
    r8 = t159;

    // 0x141905684: mov rax, r10
    rax = v5416;

    // 0x141905693: sub rbx, r13
    rbx = t160;

    // 0x14190569a: mov r12, rcx
    r12 = v6419;

    // 0x14190569d: lea r10, [rbx + r13]
    r10 = v6166;

    // 0x1419056a1: sub r8, r10
    r8 = t161;

    // 0x1419056ae: add r15, r8
    r15 = t162;

    // 0x1419056b1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5384;

    // 0x1419056c2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4019;

    // 0x1419056cc: add r10, r15
    r10 = v6442;

    // 0x1419056d9: sub r9, r10
    r9 = t163;

    // 0x1419056e0: mov rax, qword ptr [rbp - 0x138]
    rax = v3241;

    // 0x1419056f8: mov r11, qword ptr [rbp - 0x88]
    r11 = v3415;

    // 0x1419056ff: mov r8, r11
    r8 = v6543;

    // 0x141905702: xor r8, rax
    r8 = v6541;

    // 0x141905709: mov rcx, r8
    rcx = v6554;

    // 0x141905710: mov rsi, r8
    rsi = v6554;

    // 0x14190572c: mov rcx, rsi
    rcx = v6594;

    // 0x14190572f: sub rcx, r10
    rcx = t164;

    // 0x141905732: sub rcx, r9
    rcx = v6614;

    // 0x14190573f: add rsi, rcx
    rsi = t165;

    // 0x141905742: mov rax, rdi
    rax = v6488;

    // 0x14190574a: mov rax, qword ptr [rbp - 0x38]
    rax = v3345;

    // 0x141905766: sub rdi, r10
    rdi = t166;

    // 0x141905769: sub rdi, r8
    rdi = v6679;

    // 0x141905776: xor r11, r14
    r11 = v6695;

    // 0x14190577d: mov rcx, r11
    rcx = v6704;

    // 0x141905784: mov rax, r11
    rax = v6704;

    // 0x14190579c: sub rax, r10
    rax = t167;

    // 0x14190579f: sub rax, r9
    rax = v6751;

    // 0x1419057a2: sub rax, rsi
    rax = v6759;

    // 0x1419057a5: mov r10, qword ptr [rbp - 0x90]
    r10 = v3734;

    // 0x1419057b0: sub rax, rdi
    rax = v6767;

    // 0x1419057bd: add rcx, rax
    rcx = t168;

    // 0x1419057c0: add r13, qword ptr [rbp - 0xf0]
    r13 = t169;

    // 0x1419057c7: add r13, rbx
    r13 = v6799;

    // 0x1419057ca: add r13, r15
    r13 = v6807;

    // 0x1419057cd: add r13, r8
    r13 = v6815;

    // 0x1419057d0: add r13, rdi
    r13 = v6823;

    // 0x1419057e5: add r13, rax
    r13 = t170;

    // 0x1419057e8: add r13, rcx
    r13 = v6845;

    // 0x1419057f9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2807;

    // 0x14190581b: mov r9, r12
    r9 = v6440;

    // 0x141905826: mov rsi, rax
    rsi = v6916;

    // 0x141905829: mov r12, qword ptr [rbp - 0x118]
    r12 = v3840;

    // 0x141905830: sub rsi, r12
    rsi = t171;

    // 0x141905833: add rcx, rsi
    rcx = t172;

    // 0x141905845: imul rdx, r12
    rdx = t173;

    // 0x141905849: sub rax, rcx
    rax = v6916;

    // 0x14190584c: add rax, rdx
    rax = v6946;

    // 0x14190584f: sub rsi, rcx
    rsi = v6924;

    // 0x141905852: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3866;

    // 0x141905859: lea rdx, [rsi + r13]
    rdx = t174;

    // 0x14190585d: mov r11, qword ptr [rbp - 0x40]
    r11 = v6490;

    // 0x141905865: sub rax, rdx
    rax = v6958;

    // 0x141905868: mov r14, qword ptr [rbp - 0x38]
    r14 = v6653;

    // 0x14190587d: add rdi, rsi
    rdi = t175;

    // 0x141905880: sub rsi, rdx
    rsi = v6966;

    // 0x141905883: sub rsi, rax
    rsi = v7015;

    // 0x141905890: add r8, rsi
    r8 = t176;

    // 0x141905897: sub rdi, rdx
    rdi = v7007;

    // 0x14190589a: sub rdi, rax
    rdi = v7045;

    // 0x14190589d: sub rdi, r8
    rdi = v7053;

    // 0x1419058aa: add rsi, rdi
    rsi = t177;

    // 0x1419058bb: add r15, r12
    r15 = v6922;

    // 0x1419058be: add r15, rcx
    r15 = v7085;

    // 0x1419058c1: add r15, rdx
    r15 = v7093;

    // 0x1419058c4: add r15, rax
    r15 = v7101;

    // 0x1419058c7: add r15, r8
    r15 = v7109;

    // 0x1419058ca: mov r8, qword ptr [rbp - 0x98]
    r8 = v3716;

    // 0x1419058d5: add r15, rsi
    r15 = v7117;

    // 0x1419058e5: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3853;

    // 0x1419058ec: sub rdx, rax
    rdx = t178;

    // 0x1419058f9: add rcx, rdx
    rcx = t179;

    // 0x1419058fc: mov r12, qword ptr [rbp - 0x108]
    r12 = v5357;

    // 0x141905903: or r12, qword ptr [rbp - 0x110]
    r12 = t180;

    // 0x14190590a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2835;

    // 0x14190590e: mov rdi, r11
    rdi = v6978;

    // 0x141905911: or rdx, r11
    rdx = v7177;

    // 0x141905914: mov r9, qword ptr [rbp - 0x80]
    r9 = v5126;

    // 0x141905918: or r9, rdx
    r9 = t181;

    // 0x14190591b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3749;

    // 0x141905922: or rdx, r12
    rdx = v7170;

    // 0x141905925: or r12, r9
    r12 = t182;

    // 0x141905928: or r9, r14
    r9 = v7190;

    // 0x14190592b: or r9, rdx
    r9 = t183;

    // 0x14190593f: imul rcx, r9
    rcx = t184;

    // 0x141905943: add rdx, rcx
    rdx = t185;

    // 0x141905958: imul rdx, r13
    rdx = t186;

    // 0x14190595c: or r12, r14
    r12 = v7206;

    // 0x14190595f: mov r11, r14
    r11 = v6992;

    // 0x141905962: imul r12, r13
    r12 = t187;

    // 0x141905970: mov rax, r12
    rax = v7288;

    // 0x141905973: imul rax, rsi
    rax = t188;

    // 0x141905977: add rax, rdx
    rax = t189;

    // 0x14190597a: imul r12, rcx
    r12 = t190;

    // 0x141905988: imul rcx, r13
    rcx = t191;

    // 0x14190598c: imul r13, rsi
    r13 = t192;

    // 0x141905990: add rcx, r12
    rcx = t193;

    // 0x141905993: add r13, r12
    r13 = t194;

    // 0x14190599a: add rax, rcx
    rax = v7300;

    // 0x14190599d: sub r13, rcx
    r13 = v7330;

    // 0x1419059a4: mov r14, r8
    r14 = v7125;

    // 0x1419059a7: add r13, rax
    r13 = v7342;

    // 0x1419059b1: mov eax, dword ptr [rbp - 0xb4]
    rax = t195;

    // 0x1419059b7: and al, byte ptr [rbp - 4]
    rax = t196;

    // 0x1419059ba: movzx eax, al
    rax = t197;

    // 0x1419059bd: mov r8d, dword ptr [rbp - 0x60]
    r8 = t198;

    // 0x1419059c1: and r8d, eax
    r8 = t199;

    // 0x1419059cd: mov r10, rbx
    r10 = v6874;

    // 0x1419059d3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2999;

    // 0x1419059e6: mov edx, dword ptr [rbp - 0xb8]
    rdx = t200;

    // 0x1419059ec: and dl, byte ptr [rbp - 0xbc]
    rdx = t201;

    // 0x1419059fe: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2865;

    // 0x141905a08: movzx edx, dl
    rdx = t202;

    // 0x141905a10: mov rbx, rdi
    rbx = v7179;

    // 0x141905a13: or eax, r8d
    rax = t199;

    // 0x141905a16: or eax, r11d
    rax = t199;

    // 0x141905a19: or eax, esi
    rax = t199;

    // 0x141905a1b: or eax, edx
    rax = t199;

    // 0x141905a1d: or eax, ecx
    rax = t199;

    // 0x141905a29: imul rcx, rax
    rcx = t203;

    // 0x141905a37: mul rdx
    rax = t204;
    rdx = t205;

    // 0x141905a3a: add rdx, rcx
    rdx = t206;

    // 0x141905a47: add rax, rcx
    rax = t207;

    // 0x141905a54: adc rsi, rdx
    rsi = t208;

    // 0x141905a57: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3905;

    // 0x141905a62: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3918;

    // 0x141905a76: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4711;

    // 0x141905a8a: add rdx, rdi
    rdx = v7589;

    // 0x141905a8d: add rdx, rsi
    rdx = v7583;

    // 0x141905aa8: mov rax, qword ptr [rbp - 0x78]
    rax = v4098;

    // 0x141905aac: mov r10, rax
    r10 = v7661;

    // 0x141905aaf: xor r10, r8
    r10 = t209;

    // 0x141905ab2: imul r10, r8
    r10 = t210;

    // 0x141905ab6: mov rcx, r10
    rcx = v7672;

    // 0x141905ab9: shr rcx, 0x3c
    rcx = t211;

    // 0x141905abd: mov rsi, r10
    rsi = v7672;

    // 0x141905ac0: shr rsi, 0x20
    rsi = t212;

    // 0x141905ac4: shr rsi, cl
    rsi = t213;

    // 0x141905ac7: xor r10d, esi
    r10 = t214;

    // 0x141905ad4: xor rax, rsi
    rax = t215;

    // 0x141905ad7: imul rax, rsi
    rax = t216;

    // 0x141905adb: mov rcx, rax
    rcx = v7718;

    // 0x141905ade: shr rcx, 0x3c
    rcx = t217;

    // 0x141905ae2: mov r11, rax
    r11 = v7718;

    // 0x141905ae5: shr r11, 0x20
    r11 = t218;

    // 0x141905ae9: shr r11, cl
    r11 = t219;

    // 0x141905aec: imul r8d, r10d
    r8 = t220;

    // 0x141905af0: xor eax, r11d
    rax = t221;

    // 0x141905af3: imul esi, eax
    rsi = t222;

    // 0x141905af6: xor esi, r8d
    rsi = t223;

    // 0x141905af9: mov r11, qword ptr [rbp - 0x88]
    r11 = v3415;

    // 0x141905b00: sub r9, r11
    r9 = v7655;

    // 0x141905b08: xor sil, 0x27
    rsi = t224;

    // 0x141905b0c: add sil, 0xb6
    rsi = t225;

    // 0x141905b10: mov ecx, esi
    rcx = t226;

    // 0x141905b19: sub r12, rcx
    r12 = v7805;

    // 0x141905b1c: mov r13, qword ptr [rbp - 0x10]
    r13 = v6464;

    // 0x141905b24: add r9, r12
    r9 = v7824;

    // 0x141905b35: sub rsi, r9
    rsi = v7838;

    // 0x141905b47: sub r8, r9
    r8 = v7852;

    // 0x141905b4a: mov rax, qword ptr [rbp - 0x120]
    rax = v5074;

    // 0x141905b51: sub rax, r9
    rax = v7864;

    // 0x141905b5b: sub rsi, r9
    rsi = v7842;

    // 0x141905b5e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6653;

    // 0x141905b66: sub r8, r11
    r8 = v7856;

    // 0x141905b69: sub r8, r9
    r8 = v7900;

    // 0x141905b6c: sub r8, rsi
    r8 = v7908;

    // 0x141905b7c: sub rax, r11
    rax = v7866;

    // 0x141905b86: mov r8, r12
    r8 = v7824;

    // 0x141905b89: add r8, rcx
    r8 = v7812;

    // 0x141905b8c: sub rax, r9
    rax = v7942;

    // 0x141905b8f: add r8, r9
    r8 = v7882;

    // 0x141905b92: sub rax, rsi
    rax = v7960;

    // 0x141905b95: add r8, rsi
    r8 = v7896;

    // 0x141905ba0: sub rax, r10
    rax = v7976;

    // 0x141905ba3: add r8, r10
    r8 = v7992;

    // 0x141905baa: add r8, rax
    r8 = v8012;

    // 0x141905bbe: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x141905bcf: or rsi, rdi
    rsi = v7894;

    // 0x141905bd2: or rsi, qword ptr [rbp - 0xb0]
    rsi = v3769;

    // 0x141905bdc: mov rax, qword ptr [rbp - 0x168]
    rax = v3931;

    // 0x141905be3: sub rax, rcx
    rax = v8075;

    // 0x141905be6: imul rsi, rax
    rsi = v8077;

    // 0x141905bea: add rsi, rcx
    rsi = v8085;

    // 0x141905bed: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x141905bf1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3944;

    // 0x141905bf8: sub rax, r9
    rax = t227;

    // 0x141905bfb: sub rax, r8
    rax = t228;

    // 0x141905c08: add rbx, rax
    rbx = t229;

    // 0x141905c0b: imul rbx, qword ptr [rbp - 0x80]
    rbx = t230;

    // 0x141905c2a: mov rax, qword ptr [rbp - 0xd8]
    rax = v3879;

    // 0x141905c31: mov r8, rax
    r8 = v8151;

    // 0x141905c34: and r8, r9
    r8 = t231;

    // 0x141905c37: add r8, r8
    r8 = t232;

    // 0x141905c3a: add r9, rax
    r9 = t233;

    // 0x141905c3d: mov r10, r9
    r10 = v8170;

    // 0x141905c40: sub r9, r8
    r9 = t234;

    // 0x141905c4d: mov r11, rax
    r11 = v8151;

    // 0x141905c50: and r11, r8
    r11 = t235;

    // 0x141905c53: and r10, r8
    r10 = t236;

    // 0x141905c56: and r9, r8
    r9 = t237;

    // 0x141905c59: add rbx, rcx
    rbx = t238;

    // 0x141905c5c: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3957;

    // 0x141905c63: sub rcx, rdi
    rcx = t239;

    // 0x141905c66: mov r12, r13
    r12 = v7822;

    // 0x141905c6d: mov r8, rax
    r8 = v8151;

    // 0x141905c70: shr r8, 0x24
    r8 = t240;

    // 0x141905c74: shr rax, 0x23
    rax = t241;

    // 0x141905c78: and eax, 0x6e97364
    rax = t242;

    // 0x141905c83: seta r14b
    r14 = t243;

    // 0x141905c87: or r14d, eax
    r14 = t244;

    // 0x141905c8d: mov r11, qword ptr [rbp - 0x160]
    r11 = v2673;

    // 0x141905c94: mov r13, qword ptr [rbp - 0x48]
    r13 = v6853;

    // 0x141905c9f: mov rax, qword ptr [rbp - 0x58]
    rax = v7252;

    // 0x141905ca7: mov rax, qword ptr [rbp - 0xa8]
    rax = v7364;

    // 0x141905cb9: mov rax, qword ptr [rbp - 0x18]
    rax = v7621;

    // 0x141905cc4: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3812;

    // 0x141905cd2: mov rax, qword ptr [rbp - 0xa0]
    rax = v8016;

    // 0x141905cee: adc r8d, 0
    r8 = t245;

    // 0x141905cf2: sub r8d, r14d
    r8 = t246;

    // 0x141905cf5: add r8d, 0x374b9b2
    r8 = t247;

    // 0x141905cfc: shl r8, 0x24
    r8 = t248;

    // 0x141905d00: sub r9, rdi
    r9 = t249;

    // 0x141905d03: add r9, r8
    r9 = t250;

    // 0x141905d06: sub r9, rcx
    r9 = v8460;

    // 0x141905d09: mov r8, qword ptr [rbp - 0x40]
    r8 = v6490;

    // 0x141905d11: add r9, rcx
    r9 = v8233;

    // 0x141905d14: add rdi, r9
    rdi = v8221;

    // 0x141905d17: mov rax, qword ptr [rbp - 0xe8]
    rax = v3749;

    // 0x141905d1e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6653;

    // 0x141905d22: or rax, rdx
    rax = v8500;

    // 0x141905d2c: add r9, rdi
    r9 = v8490;

    // 0x141905d4e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6440;

    // 0x141905d56: add rax, rcx
    rax = v8542;

    // 0x141905d5d: mov r9, rdx
    r9 = v8500;

    // 0x141905d60: sub rcx, rax
    rcx = v8554;

    // 0x141905d6d: add rdx, rcx
    rdx = v8580;

    // 0x141905d7e: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3827;

    // 0x141905d85: add rcx, rax
    rcx = v8596;

    // 0x141905d95: mov r10, qword ptr [rbp - 0x90]
    r10 = v3734;

    // 0x141905da0: add rax, rdx
    rax = v8614;

    // 0x141905db4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6148;

    // 0x141905db8: imul rax, rcx
    rax = t251;

    // 0x141905dc6: imul rdx, rcx
    rdx = t252;

    // 0x141905dd4: add rcx, rdx
    rcx = t253;

    // 0x141905dd7: add rcx, 0x824bc
    rcx = t254;

    // 0x141905de2: sub rdx, rcx
    rdx = v8657;

    // 0x141905def: add rsi, rdx
    rsi = t255;

    // 0x141905df6: sub rdx, rsi
    rdx = v8683;

    // 0x141905e03: add rdi, rdx
    rdi = t256;

    // 0x141905e0a: sub rdx, rdi
    rdx = v8705;

    // 0x141905e17: add r8, rdx
    r8 = t257;

    // 0x141905e1e: sub rdx, r8
    rdx = v8727;

    // 0x141905e2b: add r9, rdx
    r9 = t258;

    // 0x141905e32: sub rdx, r9
    rdx = v8749;

    // 0x141905e3f: add r10, rdx
    r10 = t259;

    // 0x141905e4a: add rax, qword ptr [rbp - 0x20]
    rax = t260;

    // 0x141905e4e: add rax, rcx
    rax = v8793;

    // 0x141905e51: add rax, rsi
    rax = v8801;

    // 0x141905e54: add rax, rdi
    rax = v8809;

    // 0x141905e57: add rax, r8
    rax = v8817;

    // 0x141905e5a: add rax, r9
    rax = v8825;

    // 0x141905e5d: add rax, r10
    rax = v8833;

    // 0x141905e6a: add rcx, rax
    rcx = t261;

    // 0x141905e6d: add rcx, r13
    rcx = t262;

    // 0x141905e70: mov r12, r11
    r12 = v8294;

    // 0x141905e7a: pop rbp
    rbp = v2057;

    // 0x1406addb4: mov rbp, rsp
    rbp = v8882;

    // 0x1406addbe: mov r13, r12
    r13 = v8867;

    // 0x1406addc8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v8213;

    // 0x1406addd7: sub rcx, rdx
    rcx = t263;

    // 0x1406addda: mov r14, qword ptr [r12 + 0x198]
    r14 = v8628;

    // 0x1406ade3e: mov rsi, rdi
    rsi = v9027;

    // 0x1406ade41: or rsi, r12
    rsi = v8978;

    // 0x1406ade48: imul rcx, rsi
    rcx = v8921;

    // 0x1406ade71: mov r9d, edx
    r9 = t264;

    // 0x1406ade74: and r9d, ebx
    r9 = t265;

    // 0x1406ade77: lea edi, [rdx + 0x10]
    rdi = t266;

    // 0x1406ade7a: and edi, ebx
    rdi = t267;

    // 0x1406ade7c: mov r10, rdx
    r10 = v8917;

    // 0x1406ade7f: shr r10, 0x18
    r10 = t268;

    // 0x1406ade83: mov r11d, r10d
    r11 = t269;

    // 0x1406ade86: and r11d, ebx
    r11 = t270;

    // 0x1406ade8c: adc r10d, 0
    r10 = t271;

    // 0x1406ade90: and ebx, r10d
    rbx = t272;

    // 0x1406ade93: shl r10, 0x18
    r10 = t273;

    // 0x1406ade97: or rdi, r10
    rdi = t274;

    // 0x1406ade9e: mov r9, rdx
    r9 = v8917;

    // 0x1406adea1: shr r9, 0x30
    r9 = t275;

    // 0x1406adeb2: mov rax, qword ptr [r13]
    rax = v8296;

    // 0x1406adec1: mov rax, qword ptr [r13 + 8]
    rax = v7131;

    // 0x1406adecc: mov rax, qword ptr [r13 + 0x30]
    rax = v8320;

    // 0x1406aded7: mov rax, qword ptr [r13 + 0x50]
    rax = v8333;

    // 0x1406adee2: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1406adeed: mov r15, qword ptr [r13 + 0xa8]
    r15 = v2315;

    // 0x1406adef4: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1406adeff: mov rax, qword ptr [r13 + 0xd8]
    rax = v8357;

    // 0x1406adf0d: mov rax, qword ptr [r13 + 0xe0]
    rax = v7645;

    // 0x1406adf1b: mov rax, qword ptr [r13 + 0xe8]
    rax = v8370;

    // 0x1406adf29: mov rax, qword ptr [r13 + 0xf0]
    rax = v8383;

    // 0x1406adf34: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x1406adf42: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x1406adf50: mov rax, qword ptr [r13 + 0x170]
    rax = v8521;

    // 0x1406adf60: adc r9w, 0
    r9 = t276;

    // 0x1406adf6f: and rcx, rdi
    rcx = t277;

    // 0x1406adf72: movzx edi, r9w
    rdi = t278;

    // 0x1406adf76: shl rdi, 0x30
    rdi = t279;

    // 0x1406adf7a: or rcx, rdi
    rcx = t280;

    // 0x1406adf84: mov rdi, r10
    rdi = v9440;

    // 0x1406adf87: sub rdi, rcx
    rdi = t281;

    // 0x1406adf8a: imul rdi, rsi
    rdi = v9444;

    // 0x1406adfa1: mov rax, r15
    rax = v9280;

    // 0x1406adfb7: mov rdx, rax
    rdx = v9480;

    // 0x1406adfcb: imul rsi, r12
    rsi = v9520;

    // 0x1406adfee: mov r9, rax
    r9 = v9532;

    // 0x1406adff1: xor r9, rdi
    r9 = v9551;

    // 0x1406adff8: mov rcx, r9
    rcx = v9562;

    // 0x1406adfff: mov rdx, r9
    rdx = v9562;

    // 0x1406ae027: mov rdi, rax
    rdi = v9532;

    // 0x1406ae02a: xor rdi, rsi
    rdi = v9612;

    // 0x1406ae031: mov rcx, rdi
    rcx = v9623;

    // 0x1406ae038: mov r11, rdi
    r11 = v9623;

    // 0x1406ae049: imul rbx, qword ptr [rbp - 8]
    rbx = v9593;

    // 0x1406ae055: mov r8, r12
    r8 = v9667;

    // 0x1406ae05b: mov r13, r8
    r13 = v9671;

    // 0x1406ae092: mov rsi, rdx
    rsi = v9608;

    // 0x1406ae0bb: mov rdi, rax
    rdi = v9532;

    // 0x1406ae0c5: mov rdx, rax
    rdx = v9532;

    // 0x1406ae0c8: xor rdx, r11
    rdx = v9792;

    // 0x1406ae0cf: mov rcx, rdx
    rcx = v9816;

    // 0x1406ae0d6: mov rax, rdx
    rax = v9816;

    // 0x1406ae0dd: shr rax, cl
    rax = v9831;

    // 0x1406ae109: or rcx, r10
    rcx = v9772;

    // 0x1406ae11f: xor rdi, rax
    rdi = v9928;

    // 0x1406ae126: mov rcx, rdi
    rcx = v9937;

    // 0x1406ae12d: mov r10, rdi
    r10 = v9937;

    // 0x1406ae16a: imul r9, rcx
    r9 = v9746;

    // 0x1406ae16e: mov r11, rcx
    r11 = v10027;

    // 0x1406ae18e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9282;

    // 0x1406ae195: mov rdx, rcx
    rdx = v10059;

    // 0x1406ae1b5: mov r13, qword ptr [rbp - 0x30]
    r13 = v8978;

    // 0x1406ae1b9: imul r10, r13
    r10 = v10088;

    // 0x1406ae1c0: imul r9, r13
    r9 = v10040;

    // 0x1406ae1ce: mov rax, rsi
    rax = v10066;

    // 0x1406ae1d1: mov r9, rsi
    r9 = v10066;

    // 0x1406ae22f: imul rdx, r11
    rdx = v10182;

    // 0x1406ae236: imul rdx, r13
    rdx = v10248;

    // 0x1406ae249: imul rcx, r11
    rcx = v10209;

    // 0x1406ae254: imul rcx, r13
    rcx = v10290;

    // 0x1406ae265: mov rsi, rax
    rsi = v10311;

    // 0x1406ae268: mov rax, qword ptr [rbp - 0x80]
    rax = v9373;

    // 0x1406ae26c: imul rsi, rax
    rsi = v10326;

    // 0x1406ae281: imul rdx, rsi
    rdx = t282;

    // 0x1406ae28c: sub rdx, rax
    rdx = t283;

    // 0x1406ae28f: add rdx, qword ptr [rcx + r10]
    rdx = v10360;

    // 0x1406ae29a: imul rdi, qword ptr [rbp - 8]
    rdi = v10236;

    // 0x1406ae2b6: imul rbx, r11
    rbx = v10420;

    // 0x1406ae2ca: mov r15, r14
    r15 = v8929;

    // 0x1406ae2d4: mov rcx, r9
    rcx = v10153;

    // 0x1406ae2d7: mov r14, qword ptr [rbp - 0x58]
    r14 = v8917;

    // 0x1406ae2db: sub rcx, r14
    rcx = t284;

    // 0x1406ae2de: add rcx, rax
    rcx = t285;

    // 0x1406ae2eb: add r11, rcx
    r11 = t286;

    // 0x1406ae2f8: mov r9, qword ptr [rbp - 0x68]
    r9 = v9267;

    // 0x1406ae2fc: mov rsi, r9
    rsi = v10494;

    // 0x1406ae2ff: xor rsi, rax
    rsi = t287;

    // 0x1406ae302: imul rsi, rax
    rsi = t288;

    // 0x1406ae306: mov rcx, rsi
    rcx = v10505;

    // 0x1406ae309: shr rcx, 0x3c
    rcx = t289;

    // 0x1406ae30d: mov rdx, rsi
    rdx = v10505;

    // 0x1406ae310: shr rdx, 0x20
    rdx = t290;

    // 0x1406ae314: shr rdx, cl
    rdx = t291;

    // 0x1406ae321: mov r8, r9
    r8 = v10494;

    // 0x1406ae324: mov r10, r9
    r10 = v10494;

    // 0x1406ae327: xor r8, rdi
    r8 = t292;

    // 0x1406ae32a: imul r8, rdi
    r8 = t293;

    // 0x1406ae32e: mov rcx, r8
    rcx = v10547;

    // 0x1406ae331: shr rcx, 0x3c
    rcx = t294;

    // 0x1406ae335: mov r9, r8
    r9 = v10547;

    // 0x1406ae338: shr r9, 0x20
    r9 = t295;

    // 0x1406ae33c: shr r9, cl
    r9 = t296;

    // 0x1406ae33f: xor rdx, rsi
    rdx = t297;

    // 0x1406ae342: imul rdx, rax
    rdx = t298;

    // 0x1406ae346: xor r9, r8
    r9 = t299;

    // 0x1406ae349: imul r9, rdi
    r9 = t300;

    // 0x1406ae357: mov rdi, r10
    rdi = v10538;

    // 0x1406ae35a: xor rdi, rsi
    rdi = t301;

    // 0x1406ae35d: imul rdi, rsi
    rdi = t302;

    // 0x1406ae361: mov rcx, rdi
    rcx = v10609;

    // 0x1406ae364: shr rcx, 0x3c
    rcx = t303;

    // 0x1406ae368: mov rax, rdi
    rax = v10609;

    // 0x1406ae36b: shr rax, 0x20
    rax = t304;

    // 0x1406ae36f: shr rax, cl
    rax = t305;

    // 0x1406ae372: xor rax, rdi
    rax = t306;

    // 0x1406ae375: imul rax, rsi
    rax = t307;

    // 0x1406ae379: xor rax, rdx
    rax = t308;

    // 0x1406ae386: mov rdi, r10
    rdi = v10538;

    // 0x1406ae389: xor rdi, rsi
    rdi = t309;

    // 0x1406ae38c: imul rdi, rsi
    rdi = t310;

    // 0x1406ae390: mov rcx, rdi
    rcx = v10667;

    // 0x1406ae393: shr rcx, 0x3c
    rcx = t311;

    // 0x1406ae397: mov r8, rdi
    r8 = v10667;

    // 0x1406ae39a: shr r8, 0x20
    r8 = t312;

    // 0x1406ae39e: shr r8, cl
    r8 = t313;

    // 0x1406ae3ab: xor rcx, rax
    rcx = t314;

    // 0x1406ae3ae: xor r8, rdi
    r8 = t315;

    // 0x1406ae3b1: imul r8, rsi
    r8 = t316;

    // 0x1406ae3b5: xor r8, rdx
    r8 = t317;

    // 0x1406ae3c2: xor rdi, r8
    rdi = t318;

    // 0x1406ae3c5: imul rbx, r13
    rbx = v10432;

    // 0x1406ae3d0: imul r11, r13
    r11 = v10484;

    // 0x1406ae3d4: add r11, r14
    r11 = t319;

    // 0x1406ae3db: xor r9, rdx
    r9 = t320;

    // 0x1406ae3ef: add rax, r9
    rax = t321;

    // 0x1406ae3f4: or rdi, rcx
    rdi = t322;

    // 0x1406ae3f7: sete sil
    rsi = t323;

    // 0x1406ae405: mov r8, r10
    r8 = v10538;

    // 0x1406ae408: xor r8, rdi
    r8 = t324;

    // 0x1406ae40b: imul r8, rdi
    r8 = t325;

    // 0x1406ae40f: mov rcx, r8
    rcx = v10825;

    // 0x1406ae412: shr rcx, 0x3c
    rcx = t326;

    // 0x1406ae416: mov r9, r8
    r9 = v10825;

    // 0x1406ae419: shr r9, 0x20
    r9 = t327;

    // 0x1406ae41d: shr r9, cl
    r9 = t328;

    // 0x1406ae420: xor r9, r8
    r9 = t329;

    // 0x1406ae423: imul r9, rdi
    r9 = t330;

    // 0x1406ae427: xor r9, rdx
    r9 = t331;

    // 0x1406ae43c: sete cl
    rcx = t332;

    // 0x1406ae43f: and ecx, esi
    rcx = t333;

    // 0x1406ae441: mov r11, rcx
    r11 = v10887;

    // 0x1406ae455: mov r10, qword ptr [rbp - 0x60]
    r10 = v9334;

    // 0x1406ae459: mov rdx, r10
    rdx = v10909;

    // 0x1406ae45c: xor rdx, rdi
    rdx = v10907;

    // 0x1406ae463: mov rcx, rdx
    rcx = v10920;

    // 0x1406ae46a: mov rsi, rdx
    rsi = v10920;

    // 0x1406ae481: mov r9, r10
    r9 = v10909;

    // 0x1406ae484: xor r9, r8
    r9 = v10956;

    // 0x1406ae48b: mov rcx, r9
    rcx = v10967;

    // 0x1406ae492: mov rdx, r9
    rdx = v10967;

    // 0x1406ae4b4: mov r8, r10
    r8 = v10909;

    // 0x1406ae4b7: xor r8, rdi
    r8 = v11018;

    // 0x1406ae4be: mov rcx, r8
    rcx = v11029;

    // 0x1406ae4c5: mov r9, r8
    r9 = v11029;

    // 0x1406ae4f3: imul rax, r11
    rax = t334;

    // 0x1406ae4f9: or rdi, rcx
    rdi = v11060;

    // 0x1406ae50a: mov r8, r10
    r8 = v10909;

    // 0x1406ae50d: xor r8, rdi
    r8 = v11114;

    // 0x1406ae514: mov rcx, r8
    rcx = v11125;

    // 0x1406ae51b: mov r9, r8
    r9 = v11125;

    // 0x1406ae546: mov r8, rcx
    r8 = v11186;

    // 0x1406ae55a: mov rdi, r10
    rdi = v10909;

    // 0x1406ae55d: xor rdi, rsi
    rdi = v11206;

    // 0x1406ae564: mov rcx, rdi
    rcx = v11217;

    // 0x1406ae56b: mov r9, rdi
    r9 = v11217;

    // 0x1406ae586: mov rcx, r9
    rcx = v11257;

    // 0x1406ae589: sub rcx, rax
    rcx = t335;

    // 0x1406ae596: add rsi, rcx
    rsi = t336;

    // 0x1406ae599: imul rsi, r8
    rsi = v11287;

    // 0x1406ae59d: add rsi, rax
    rsi = t337;

    // 0x1406ae5aa: mov rdi, r10
    rdi = v10909;

    // 0x1406ae5ad: xor rdi, rdx
    rdi = v11307;

    // 0x1406ae5b4: mov rcx, rdi
    rcx = v11318;

    // 0x1406ae5bb: mov rax, rdi
    rax = v11318;

    // 0x1406ae5cf: mov r9, r10
    r9 = v10909;

    // 0x1406ae5d2: mov r11, r10
    r11 = v10909;

    // 0x1406ae5d5: xor r9, r8
    r9 = v11347;

    // 0x1406ae5dc: mov rcx, r9
    rcx = v11360;

    // 0x1406ae5e3: mov r10, r9
    r10 = v11360;

    // 0x1406ae615: mov r8, r11
    r8 = v11351;

    // 0x1406ae618: xor r8, rdi
    r8 = v11427;

    // 0x1406ae61f: mov rcx, r8
    rcx = v11438;

    // 0x1406ae626: mov r9, r8
    r9 = v11438;

    // 0x1406ae64a: mov r10, qword ptr [rbp - 8]
    r10 = v8997;

    // 0x1406ae662: sub r8, rsi
    r8 = t338;

    // 0x1406ae665: imul r8, rdi
    r8 = v11518;

    // 0x1406ae669: mov rbx, r8
    rbx = v11526;

    // 0x1406ae67c: mov r8, r11
    r8 = v11351;

    // 0x1406ae67f: xor r8, rdi
    r8 = v11541;

    // 0x1406ae686: mov rcx, r8
    rcx = v11552;

    // 0x1406ae68d: mov r9, r8
    r9 = v11552;

    // 0x1406ae69e: mov rdi, r10
    rdi = v11496;

    // 0x1406ae6b9: mov r9, rdx
    r9 = v11625;

    // 0x1406ae6ca: mov r8, r11
    r8 = v11351;

    // 0x1406ae6cd: xor r8, rdi
    r8 = v11631;

    // 0x1406ae6d4: mov rcx, r8
    rcx = v11642;

    // 0x1406ae6db: mov r10, r8
    r10 = v11642;

    // 0x1406ae6e8: mov r12, r9
    r12 = v11671;

    // 0x1406ae700: mov rax, r10
    rax = v11702;

    // 0x1406ae703: sub rax, rsi
    rax = t339;

    // 0x1406ae706: sub rax, rbx
    rax = t340;

    // 0x1406ae713: mov r11, qword ptr [rbp - 0x88]
    r11 = v9532;

    // 0x1406ae71a: xor r11, r9
    r11 = v11738;

    // 0x1406ae721: mov rcx, r11
    rcx = v11749;

    // 0x1406ae728: mov rdx, r11
    rdx = v11749;

    // 0x1406ae73c: add r8, rax
    r8 = t341;

    // 0x1406ae74a: lea rax, [rbx + r8]
    rax = v11530;

    // 0x1406ae755: add rax, rsi
    rax = t342;

    // 0x1406ae762: sub r15, rax
    r15 = t343;

    // 0x1406ae770: imul r15, qword ptr [rbp - 0x10]
    r15 = v11826;

    // 0x1406ae775: sub rdx, rsi
    rdx = t344;

    // 0x1406ae778: sub rdx, rbx
    rdx = t345;

    // 0x1406ae77b: sub rdx, r8
    rdx = v11864;

    // 0x1406ae77e: sub rdx, r15
    rdx = t346;

    // 0x1406ae78b: add r9, rdx
    r9 = t347;

    // 0x1406ae798: mov r10, r14
    r10 = v10464;

    // 0x1406ae79b: mov r11, r14
    r11 = v10464;

    // 0x1406ae79e: xor r11, r12
    r11 = t348;

    // 0x1406ae7a1: imul r11, r12
    r11 = t349;

    // 0x1406ae7a5: mov rcx, r11
    rcx = v11911;

    // 0x1406ae7a8: shr rcx, 0x3c
    rcx = t350;

    // 0x1406ae7ac: mov rdx, r11
    rdx = v11911;

    // 0x1406ae7af: shr rdx, 0x20
    rdx = t351;

    // 0x1406ae7b3: shr rdx, cl
    rdx = t352;

    // 0x1406ae7c0: mov rax, r14
    rax = v10464;

    // 0x1406ae7c3: xor rax, rbx
    rax = t353;

    // 0x1406ae7c6: imul rax, rbx
    rax = t354;

    // 0x1406ae7ca: mov rcx, rax
    rcx = v11951;

    // 0x1406ae7cd: shr rcx, 0x3c
    rcx = t355;

    // 0x1406ae7d1: mov r14, rax
    r14 = v11951;

    // 0x1406ae7d4: shr r14, 0x20
    r14 = t356;

    // 0x1406ae7d8: shr r14, cl
    r14 = t357;

    // 0x1406ae7db: xor rdx, r11
    rdx = t358;

    // 0x1406ae7de: imul rdx, r12
    rdx = t359;

    // 0x1406ae7e2: xor r14, rax
    r14 = t360;

    // 0x1406ae7e5: imul r14, rbx
    r14 = t361;

    // 0x1406ae7e9: mov rax, qword ptr [rbp - 0x38]
    rax = v10038;

    // 0x1406ae7ed: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8978;

    // 0x1406ae7f7: imul r9, rax
    r9 = v11890;

    // 0x1406ae7fb: xor r14, rdx
    r14 = t362;

    // 0x1406ae80d: sete cl
    rcx = t363;

    // 0x1406ae810: mov edi, ecx
    rdi = t364;

    // 0x1406ae81f: mov r14, r10
    r14 = v11900;

    // 0x1406ae822: xor r10, rax
    r10 = t365;

    // 0x1406ae825: imul r10, rax
    r10 = t366;

    // 0x1406ae829: mov rcx, r10
    rcx = v12075;

    // 0x1406ae82c: shr rcx, 0x3c
    rcx = t367;

    // 0x1406ae830: mov r11, r10
    r11 = v12075;

    // 0x1406ae833: shr r11, 0x20
    r11 = t368;

    // 0x1406ae837: shr r11, cl
    r11 = t369;

    // 0x1406ae83a: xor r11, r10
    r11 = t370;

    // 0x1406ae83d: imul r11, rax
    r11 = t371;

    // 0x1406ae841: mov eax, edi
    rax = t364;

    // 0x1406ae843: and eax, ebx
    rax = t372;

    // 0x1406ae845: xor r11, rdx
    r11 = t373;

    // 0x1406ae857: sete bl
    rbx = t374;

    // 0x1406ae864: mov r11, r14
    r11 = v12066;

    // 0x1406ae867: mov rdi, r14
    rdi = v12066;

    // 0x1406ae86a: xor r11, r10
    r11 = t375;

    // 0x1406ae86d: imul r11, r10
    r11 = t376;

    // 0x1406ae871: mov rcx, r11
    rcx = v12164;

    // 0x1406ae874: shr rcx, 0x3c
    rcx = t377;

    // 0x1406ae878: mov r14, r11
    r14 = v12164;

    // 0x1406ae87b: shr r14, 0x20
    r14 = t378;

    // 0x1406ae87f: shr r14, cl
    r14 = t379;

    // 0x1406ae882: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10399;

    // 0x1406ae886: mov r12, qword ptr [rbp - 0x18]
    r12 = v10751;

    // 0x1406ae88a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v10732;

    // 0x1406ae896: xor r14, r11
    r14 = t380;

    // 0x1406ae899: imul r14, r10
    r14 = t381;

    // 0x1406ae89d: xor r14, rdx
    r14 = t382;

    // 0x1406ae8b0: sete r11b
    r11 = t383;

    // 0x1406ae8b4: mov ecx, ebx
    rcx = t384;

    // 0x1406ae8b6: and ecx, r11d
    rcx = t385;

    // 0x1406ae8b9: and ecx, eax
    rcx = t386;

    // 0x1406ae8bb: mov r12, rcx
    r12 = v12259;

    // 0x1406ae8c8: xor rdi, rax
    rdi = t387;

    // 0x1406ae8cb: imul rdi, rax
    rdi = t388;

    // 0x1406ae8cf: mov rcx, rdi
    rcx = v12277;

    // 0x1406ae8d2: shr rcx, 0x3c
    rcx = t389;

    // 0x1406ae8d6: mov r14, rdi
    r14 = v12277;

    // 0x1406ae8d9: shr r14, 0x20
    r14 = t390;

    // 0x1406ae8dd: shr r14, cl
    r14 = t391;

    // 0x1406ae8e0: xor r14, rdi
    r14 = t392;

    // 0x1406ae8e3: imul r14, rax
    r14 = t393;

    // 0x1406ae8e7: xor r14, rdx
    r14 = t394;

    // 0x1406ae8ea: sub r14, rsi
    r14 = t395;

    // 0x1406ae8ed: sub r14, qword ptr [rbp - 0x98]
    r14 = t396;

    // 0x1406ae8f4: sub r14, r8
    r14 = v12332;

    // 0x1406ae8f7: sub r14, r15
    r14 = t397;

    // 0x1406ae8fa: sub r14, r9
    r14 = t398;

    // 0x1406ae907: add rax, r14
    rax = t399;

    // 0x1406ae90a: add rsi, qword ptr [rbp - 0x90]
    rsi = t400;

    // 0x1406ae911: add rsi, qword ptr [rbp - 0xa0]
    rsi = t401;

    // 0x1406ae918: add rsi, r15
    rsi = t402;

    // 0x1406ae91b: add rsi, r9
    rsi = t403;

    // 0x1406ae928: add rcx, rsi
    rcx = t404;

    // 0x1406ae92b: imul rax, r12
    rax = t405;

    // 0x1406ae92f: mov r15, r12
    r15 = v12266;

    // 0x1406ae932: add rcx, rax
    rcx = t406;

    // 0x1406ae935: mov r14, rcx
    r14 = v12422;

    // 0x1406ae93c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8929;

    // 0x1406ae952: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9027;

    // 0x1406ae956: or rdx, rax
    rdx = v12451;

    // 0x1406ae959: or rdx, qword ptr [rbp - 8]
    rdx = v11671;

    // 0x1406ae96b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9228;

    // 0x1406ae972: lea rdi, [rsi + rax]
    rdi = t407;

    // 0x1406ae984: imul rdx, rsi
    rdx = t408;

    // 0x1406ae98b: mov r13, r8
    r13 = v12443;

    // 0x1406ae994: mov r9, qword ptr [rbp - 0x78]
    r9 = v10262;

    // 0x1406ae99b: sub rax, rdi
    rax = v12496;

    // 0x1406ae99e: add rdx, rax
    rdx = t409;

    // 0x1406ae9a1: add r9, rax
    r9 = v12540;

    // 0x1406ae9a4: add rax, rsi
    rax = t410;

    // 0x1406ae9a7: mov r10, qword ptr [rbp - 0x10]
    r10 = v10311;

    // 0x1406ae9ab: imul rdx, r10
    rdx = v12548;

    // 0x1406ae9af: sub r9, rdx
    r9 = t411;

    // 0x1406ae9b2: sub rax, rdx
    rax = t412;

    // 0x1406ae9b5: add rdx, rdi
    rdx = v12574;

    // 0x1406ae9b8: mov r8, qword ptr [rbp - 0x38]
    r8 = v12006;

    // 0x1406ae9bc: imul r9, r8
    r9 = v12578;

    // 0x1406ae9c0: sub rax, r9
    rax = t413;

    // 0x1406ae9c3: add rdx, r9
    rdx = t414;

    // 0x1406ae9d0: add rcx, rdx
    rcx = t415;

    // 0x1406ae9d3: imul rax, r12
    rax = t416;

    // 0x1406ae9d7: add rcx, rax
    rcx = t417;

    // 0x1406ae9da: mov r12, qword ptr [rbp - 0xb0]
    r12 = v8867;

    // 0x1406ae9f4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9267;

    // 0x1406ae9f8: and rax, rsi
    rax = t418;

    // 0x1406ae9fb: add rax, rax
    rax = t419;

    // 0x1406aea08: add rcx, rsi
    rcx = t420;

    // 0x1406aea0b: mov rdx, rcx
    rdx = v12691;

    // 0x1406aea0e: sub rcx, rax
    rcx = t421;

    // 0x1406aea1b: mov r9, rsi
    r9 = v12672;

    // 0x1406aea1e: and r9, r14
    r9 = t422;

    // 0x1406aea21: and rdx, r14
    rdx = t423;

    // 0x1406aea24: mov rax, rsi
    rax = v12672;

    // 0x1406aea27: shr rax, 0x26
    rax = t424;

    // 0x1406aea2b: shr rsi, 0x25
    rsi = t425;

    // 0x1406aea2f: and esi, 0x3ca1a4d
    rsi = t426;

    // 0x1406aea38: adc eax, 0
    rax = t427;

    // 0x1406aea3b: and rcx, r14
    rcx = t428;

    // 0x1406aea41: sbb eax, esi
    rax = t429;

    // 0x1406aea43: add eax, 0x3e50d26
    rax = t430;

    // 0x1406aea48: shl rax, 0x26
    rax = t431;

    // 0x1406aea4c: or rax, rcx
    rax = t432;

    // 0x1406aea4f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10001;

    // 0x1406aea56: or rcx, qword ptr [rbp - 0xf8]
    rcx = v9890;

    // 0x1406aea5d: mov rdi, qword ptr [rbp - 0x158]
    rdi = v8948;

    // 0x1406aea68: or rdi, r15
    rdi = v12420;

    // 0x1406aea6b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9779;

    // 0x1406aea72: or rsi, rdi
    rsi = v12837;

    // 0x1406aea75: or rsi, rcx
    rsi = v12846;

    // 0x1406aea78: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9241;

    // 0x1406aea7f: sub rcx, rax
    rcx = t433;

    // 0x1406aea82: imul rcx, rsi
    rcx = t434;

    // 0x1406aea86: add rcx, rax
    rcx = t435;

    // 0x1406aea8e: mov r9, r10
    r9 = v12572;

    // 0x1406aea91: or r9, r15
    r9 = t436;

    // 0x1406aea94: or r9, qword ptr [rbp - 0x40]
    r9 = v12895;

    // 0x1406aea98: or r9, r8
    r9 = t437;

    // 0x1406aea9b: mov r15, r8
    r15 = v12602;

    // 0x1406aeaa8: imul rax, r9
    rax = t438;

    // 0x1406aeab6: add rcx, rax
    rcx = t439;

    // 0x1406aeab9: imul rcx, qword ptr [rbp - 0x140]
    rcx = t440;

    // 0x1406aeac6: and ebx, dword ptr [rbp - 0x44]
    rbx = t441;

    // 0x1406aeac9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8978;

    // 0x1406aeacd: and r11d, ecx
    r11 = t442;

    // 0x1406aead0: and ebx, r11d
    rbx = t443;

    // 0x1406aead3: mov r11, r13
    r11 = v12514;

    // 0x1406aeadb: or ebx, eax
    rbx = t444;

    // 0x1406aeae3: or ecx, ebx
    rcx = t445;

    // 0x1406aeae5: mov rbx, qword ptr [rbp - 0x148]
    rbx = v9308;

    // 0x1406aeaec: mov r10, rbx
    r10 = v13016;

    // 0x1406aeaf3: mov r13, qword ptr [rbp - 0x150]
    r13 = v9295;

    // 0x1406aeafa: mov rax, r13
    rax = v13024;

    // 0x1406aeb00: mov rcx, rdx
    rcx = v13029;

    // 0x1406aeb03: or rcx, r10
    rcx = v13020;

    // 0x1406aeb25: add rdx, r10
    rdx = v13050;

    // 0x1406aeb28: add rdx, rcx
    rdx = v13044;

    // 0x1406aeb2b: add rax, r13
    rax = v13024;

    // 0x1406aeb41: mov r8, qword ptr [rbp - 0x78]
    r8 = v10262;

    // 0x1406aeb45: mov rax, r8
    rax = v13113;

    // 0x1406aeb59: mov rcx, r8
    rcx = v13113;

    // 0x1406aeb63: or rcx, rax
    rcx = v13160;

    // 0x1406aeb66: mov rax, qword ptr [rbp - 0x160]
    rax = v9321;

    // 0x1406aeb6d: sub rax, rcx
    rax = v13174;

    // 0x1406aeb70: imul rax, rsi
    rax = t446;

    // 0x1406aeb74: add rax, rcx
    rax = v13184;

    // 0x1406aeb89: add rax, qword ptr [rbp - 0x60]
    rax = v13207;

    // 0x1406aeb97: mov r14, qword ptr [rbp - 0x70]
    r14 = v9282;

    // 0x1406aeba2: imul rax, r9
    rax = t447;

    // 0x1406aebc1: add rdx, rax
    rdx = t448;

    // 0x1406aebcc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9347;

    // 0x1406aebd3: sub rcx, qword ptr [rbp - 0x128]
    rcx = t449;

    // 0x1406aebe4: add rax, rcx
    rax = t450;

    // 0x1406aebe7: imul rax, rsi
    rax = t451;

    // 0x1406aebeb: add rax, qword ptr [rbp - 0x138]
    rax = t452;

    // 0x1406aebfa: or rdi, qword ptr [rbp - 0x18]
    rdi = v12837;

    // 0x1406aebfe: or rdi, r15
    rdi = t453;

    // 0x1406aec0b: imul rax, rdi
    rax = t454;

    // 0x1406aec19: add rcx, rax
    rcx = t455;

    // 0x1406aec1c: imul rcx, qword ptr [rbp - 0x170]
    rcx = t456;

    // 0x1406aec2c: mov rax, r11
    rax = v12975;

    // 0x1406aec33: mov rcx, rax
    rcx = v13369;

    // 0x1406aec36: mov r8, qword ptr [rbp - 0x58]
    r8 = v8917;

    // 0x1406aec3a: mov rax, r8
    rax = v13379;

    // 0x1406aec3d: and rax, 0xffffffffffffff00
    rax = t457;

    // 0x1406aec47: or r9, rax
    r9 = t458;

    // 0x1406aec54: mov r13, qword ptr [rbp - 0x88]
    r13 = v9532;

    // 0x1406aec5b: mov rdi, r13
    rdi = v13401;

    // 0x1406aec5e: xor rdi, rsi
    rdi = v13399;

    // 0x1406aec65: mov rcx, rdi
    rcx = v13412;

    // 0x1406aec6c: mov r10, rdi
    r10 = v13412;

    // 0x1406aec73: shr r10, cl
    r10 = v13427;

    // 0x1406aec80: imul rdx, r9
    rdx = t459;

    // 0x1406aec8e: xor r13, r9
    r13 = v13447;

    // 0x1406aec95: mov rcx, r13
    rcx = v13456;

    // 0x1406aec9c: mov rbx, r13
    rbx = v13456;

    // 0x1406aeca3: shr rbx, cl
    rbx = v13471;

    // 0x1406aecb6: mov rsi, r8
    rsi = v13379;

    // 0x1406aecb9: sub rdx, r8
    rdx = t460;

    // 0x1406aecbc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10311;

    // 0x1406aecc0: imul rdx, rdi
    rdx = v13516;

    // 0x1406aecd0: sub rax, r8
    rax = t461;

    // 0x1406aecd3: sub rax, rdx
    rax = t462;

    // 0x1406aecd6: add rax, rcx
    rax = t463;

    // 0x1406aecd9: imul rax, r15
    rax = v13563;

    // 0x1406aecdd: add rax, rdx
    rax = t464;

    // 0x1406aece0: add rsi, rax
    rsi = t465;

    // 0x1406aece3: neg rax
    rax = t466;

    // 0x1406aece6: mov r11, qword ptr [rbp - 0x20]
    r11 = v12420;

    // 0x1406aecea: imul rax, r11
    rax = t467;

    // 0x1406aecee: add rax, rsi
    rax = t468;

    // 0x1406aed03: imul rax, qword ptr [rbp - 0x118]
    rax = t469;

    // 0x1406aed0b: add rax, qword ptr [rbp - 0x80]
    rax = t470;

    // 0x1406aed0f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10368;

    // 0x1406aed16: imul rcx, r15
    rcx = v13638;

    // 0x1406aed1a: add rax, rcx
    rax = t471;

    // 0x1406aed1d: mov rdx, rcx
    rdx = v13640;

    // 0x1406aed20: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10345;

    // 0x1406aed27: sub rcx, rdx
    rcx = t472;

    // 0x1406aed2a: imul rcx, r11
    rcx = t473;

    // 0x1406aed2e: add rcx, rax
    rcx = t474;

    // 0x1406aed43: add rax, qword ptr [rbp - 0xf0]
    rax = t475;

    // 0x1406aed4a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10887;

    // 0x1406aed51: imul rax, rsi
    rax = t476;

    // 0x1406aed55: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11257;

    // 0x1406aed5c: sub rdx, rax
    rdx = t477;

    // 0x1406aed69: add rcx, rdx
    rcx = t478;

    // 0x1406aed6c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11186;

    // 0x1406aed73: imul rcx, r8
    rcx = v13715;

    // 0x1406aed77: add rcx, rax
    rcx = t479;

    // 0x1406aed84: sub rax, rcx
    rax = t480;

    // 0x1406aed87: mov r9, qword ptr [rbp - 0xc8]
    r9 = v11498;

    // 0x1406aed8e: imul rax, r9
    rax = v13739;

    // 0x1406aed92: add rax, rcx
    rax = t481;

    // 0x1406aed95: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11702;

    // 0x1406aed9c: sub rdx, rax
    rdx = t482;

    // 0x1406aeda9: add rcx, rdx
    rcx = t483;

    // 0x1406aedac: mov r10, qword ptr [rbp - 8]
    r10 = v11671;

    // 0x1406aedb4: add rcx, rax
    rcx = v13753;

    // 0x1406aedc1: sub rax, rcx
    rax = t484;

    // 0x1406aedc4: add rcx, qword ptr [rbp - 0x90]
    rcx = t485;

    // 0x1406aedd5: add rdx, rcx
    rdx = t486;

    // 0x1406aedd8: imul rax, rdi
    rax = v13797;

    // 0x1406aeddc: add rdx, rax
    rdx = t487;

    // 0x1406aede7: mov rcx, r8
    rcx = v13723;

    // 0x1406aedea: or rcx, rsi
    rcx = t488;

    // 0x1406aedf7: imul rax, rcx
    rax = t489;

    // 0x1406aedfb: or r10, r9
    r10 = v13747;

    // 0x1406aee08: imul rdx, rcx
    rdx = t490;

    // 0x1406aee16: add rcx, rdx
    rcx = t491;

    // 0x1406aee19: imul rcx, r10
    rcx = v13876;

    // 0x1406aee1d: sub rdx, rcx
    rdx = t492;

    // 0x1406aee2a: add rsi, rdx
    rsi = t493;

    // 0x1406aee2d: imul rsi, rdi
    rsi = v13898;

    // 0x1406aee31: sub rdx, rsi
    rdx = t494;

    // 0x1406aee3e: add rdi, rdx
    rdi = t495;

    // 0x1406aee41: imul rdi, r15
    rdi = v13920;

    // 0x1406aee45: sub rdx, rdi
    rdx = t496;

    // 0x1406aee52: add r9, rdx
    r9 = t497;

    // 0x1406aee55: imul r9, r11
    r9 = t498;

    // 0x1406aee59: add rax, r14
    rax = t499;

    // 0x1406aee5c: add rax, rcx
    rax = t500;

    // 0x1406aee5f: add rax, rsi
    rax = t501;

    // 0x1406aee62: add rax, rdi
    rax = t502;

    // 0x1406aee65: add rax, r9
    rax = t503;

    // 0x1406aee72: add rcx, rax
    rcx = t504;

    // 0x1406aee75: add rcx, qword ptr [rbp - 0x28]
    rcx = t505;

    // 0x1406aee80: pop rbp
    rbp = v8877;

    // 0x140432358: mov rsp, r12
    rsp = v12646;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12638;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12874;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12934;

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
    r9 = v13188;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13253;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13296;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8089;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13345;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13605;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13668;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14044;

    // 0x14014ff7b: mov rax, rcx
    rax = v14038;

    // 0x14014ff88: mov r10, rsi
    r10 = v14172;

    // 0x14014ff8b: imul r10, r8
    r10 = t506;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14180;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t507;

    // 0x14014ff96: mov rcx, r10
    rcx = v14180;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t508;

    // 0x14014ff9d: shr rbx, cl
    rbx = t509;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14094;

    // 0x14014ffa3: xor rbx, r10
    rbx = t510;

    // 0x14014ffa6: imul rbx, r8
    rbx = t511;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t512;

    // 0x14014ffad: shl rax, 0x30
    rax = t513;

    // 0x14014ffb1: or rax, r9
    rax = t514;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t515;

    // 0x14014ffc9: neg rcx
    rcx = t516;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t517;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t518;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t519;

    // 0x14014fff8: imul rdx, rbx
    rdx = t520;

    // 0x140150003: sub r9, rdx
    r9 = t521;

    // 0x140150006: mov rdx, rax
    rdx = v14236;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t522;
    *(uint8_t*)0x7fff001fee4e = t523;
    *(uint8_t*)0x7fff001fee4d = t524;
    *(uint8_t*)0x7fff001fee4c = t525;
    *(uint8_t*)0x7fff001fee4b = t526;
    *(uint8_t*)0x7fff001fee4a = t527;
    *(uint8_t*)0x7fff001fee49 = t528;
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
    *(uint8_t*)0x7fff001fee77 = t529;
    *(uint8_t*)0x7fff001fee76 = t530;
    *(uint8_t*)0x7fff001fee75 = t531;
    *(uint8_t*)0x7fff001fee74 = t532;
    *(uint8_t*)0x7fff001fee73 = t533;
    *(uint8_t*)0x7fff001fee72 = t534;
    *(uint8_t*)0x7fff001fee71 = t535;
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
    *(uint8_t*)0x7fff001fee97 = t536;
    *(uint8_t*)0x7fff001fee96 = t537;
    *(uint8_t*)0x7fff001fee95 = t538;
    *(uint8_t*)0x7fff001fee94 = t539;
    *(uint8_t*)0x7fff001fee93 = t540;
    *(uint8_t*)0x7fff001fee92 = t541;
    *(uint8_t*)0x7fff001fee91 = t542;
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
    *(uint8_t*)0x7fff001feecf = t543;
    *(uint8_t*)0x7fff001feece = t544;
    *(uint8_t*)0x7fff001feecd = t545;
    *(uint8_t*)0x7fff001feecc = t546;
    *(uint8_t*)0x7fff001feecb = t547;
    *(uint8_t*)0x7fff001feeca = t548;
    *(uint8_t*)0x7fff001feec9 = t549;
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
    *(uint8_t*)0x7fff001fee27 = t550;
    *(uint8_t*)0x7fff001fee26 = t551;
    *(uint8_t*)0x7fff001fee25 = t552;
    *(uint8_t*)0x7fff001fee24 = t553;
    *(uint8_t*)0x7fff001fee23 = t554;
    *(uint8_t*)0x7fff001fee22 = t555;
    *(uint8_t*)0x7fff001fee21 = t556;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t557;
    *(uint8_t*)0x7fff001fef2e = t558;
    *(uint8_t*)0x7fff001fef2d = t559;
    *(uint8_t*)0x7fff001fef2c = t560;
    *(uint8_t*)0x7fff001fef2b = t561;
    *(uint8_t*)0x7fff001fef2a = t562;
    *(uint8_t*)0x7fff001fef29 = t563;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t564;
    *(uint8_t*)0x7fff001fef3e = t565;
    *(uint8_t*)0x7fff001fef3d = t566;
    *(uint8_t*)0x7fff001fef3c = t567;
    *(uint8_t*)0x7fff001fef3b = t568;
    *(uint8_t*)0x7fff001fef3a = t569;
    *(uint8_t*)0x7fff001fef39 = t570;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t571;
    *(uint8_t*)0x7fff001fef46 = t572;
    *(uint8_t*)0x7fff001fef45 = t573;
    *(uint8_t*)0x7fff001fef44 = t574;
    *(uint8_t*)0x7fff001fef43 = t575;
    *(uint8_t*)0x7fff001fef42 = t576;
    *(uint8_t*)0x7fff001fef41 = t577;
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
    *(uint8_t*)0x7fff001fef67 = t578;
    *(uint8_t*)0x7fff001fef66 = t579;
    *(uint8_t*)0x7fff001fef65 = t580;
    *(uint8_t*)0x7fff001fef64 = t581;
    *(uint8_t*)0x7fff001fef63 = t582;
    *(uint8_t*)0x7fff001fef62 = t583;
    *(uint8_t*)0x7fff001fef61 = t584;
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
    *(uint8_t*)0x7fff001fef97 = t585;
    *(uint8_t*)0x7fff001fef96 = t586;
    *(uint8_t*)0x7fff001fef95 = t587;
    *(uint8_t*)0x7fff001fef94 = t588;
    *(uint8_t*)0x7fff001fef93 = t589;
    *(uint8_t*)0x7fff001fef92 = t590;
    *(uint8_t*)0x7fff001fef91 = t591;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t592;
    *(uint8_t*)0x7fff001fef9e = t593;
    *(uint8_t*)0x7fff001fef9d = t594;
    *(uint8_t*)0x7fff001fef9c = t595;
    *(uint8_t*)0x7fff001fef9b = t596;
    *(uint8_t*)0x7fff001fef9a = t597;
    *(uint8_t*)0x7fff001fef99 = t598;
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
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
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

    // 0x1403f568c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011b4cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011b4dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141904ad4: push rbp
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141904ae7: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141904b14: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe5eadc2e8db3e553;

    // 0x141904b1b: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2835;

    // 0x141904b2b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe5eadc2e8db3e554;

    // 0x141904b35: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2865;

    // 0x141904b46: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x141904b73: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdae1f218ecefdf29;

    // 0x141904b79: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2958;

    // 0x141904b8c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb35b0684ed290590;

    // 0x141904b8f: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x141904b96: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2999;

    // 0x141904c07: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3132;

    // 0x141904c0e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x141904c41: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3101;

    // 0x141904c58: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3241;

    // 0x141904ca4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2001d50bb55a47;

    // 0x141904caa: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3345;

    // 0x141904d24: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee5b58ae701fffa4;

    // 0x141904d3c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3415;

    // 0x141904d65: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3407;

    // 0x141904d78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x212381dc13391f2c;

    // 0x141904d7f: mov dword ptr [rbp - 0xc4], edi
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141904dc3: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x9d589458a753c859;

    // 0x141904dc9: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141904ddc: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3716;

    // 0x141904de7: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3734;

    // 0x141904df4: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3749;

    // 0x141904e05: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3769;

    // 0x141904e3c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t606;
    *(uint8_t*)0x7fff001fecbe = t607;
    *(uint8_t*)0x7fff001fecbd = t608;
    *(uint8_t*)0x7fff001fecbc = t609;
    *(uint8_t*)0x7fff001fecbb = t610;
    *(uint8_t*)0x7fff001fecba = t611;
    *(uint8_t*)0x7fff001fecb9 = t612;
    *(uint64_t*)0x7fff001fecb8 = v3812;

    // 0x141904e47: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3827;

    // 0x141904e53: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t613;
    *(uint8_t*)0x7fff001fed1e = t614;
    *(uint8_t*)0x7fff001fed1d = t615;
    *(uint8_t*)0x7fff001fed1c = t616;
    *(uint8_t*)0x7fff001fed1b = t617;
    *(uint8_t*)0x7fff001fed1a = t618;
    *(uint8_t*)0x7fff001fed19 = t619;
    *(uint64_t*)0x7fff001fed18 = v3840;

    // 0x141904e5f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t620;
    *(uint8_t*)0x7fff001fecee = t621;
    *(uint8_t*)0x7fff001feced = t622;
    *(uint8_t*)0x7fff001fecec = t623;
    *(uint8_t*)0x7fff001feceb = t624;
    *(uint8_t*)0x7fff001fecea = t625;
    *(uint8_t*)0x7fff001fece9 = t626;
    *(uint64_t*)0x7fff001fece8 = v3853;

    // 0x141904e6b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t627;
    *(uint8_t*)0x7fff001fed8e = t628;
    *(uint8_t*)0x7fff001fed8d = t629;
    *(uint8_t*)0x7fff001fed8c = t630;
    *(uint8_t*)0x7fff001fed8b = t631;
    *(uint8_t*)0x7fff001fed8a = t632;
    *(uint8_t*)0x7fff001fed89 = t633;
    *(uint64_t*)0x7fff001fed88 = v3866;

    // 0x141904e7a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t634;
    *(uint8_t*)0x7fff001fed5e = t635;
    *(uint8_t*)0x7fff001fed5d = t636;
    *(uint8_t*)0x7fff001fed5c = t637;
    *(uint8_t*)0x7fff001fed5b = t638;
    *(uint8_t*)0x7fff001fed5a = t639;
    *(uint8_t*)0x7fff001fed59 = t640;
    *(uint64_t*)0x7fff001fed58 = v3879;

    // 0x141904e89: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3892;

    // 0x141904e95: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3905;

    // 0x141904ea4: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3918;

    // 0x141904eb3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t641;
    *(uint8_t*)0x7fff001fecce = t642;
    *(uint8_t*)0x7fff001feccd = t643;
    *(uint8_t*)0x7fff001feccc = t644;
    *(uint8_t*)0x7fff001feccb = t645;
    *(uint8_t*)0x7fff001fecca = t646;
    *(uint8_t*)0x7fff001fecc9 = t647;
    *(uint64_t*)0x7fff001fecc8 = v3931;

    // 0x141904ec2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t648;
    *(uint8_t*)0x7fff001fed56 = t649;
    *(uint8_t*)0x7fff001fed55 = t650;
    *(uint8_t*)0x7fff001fed54 = t651;
    *(uint8_t*)0x7fff001fed53 = t652;
    *(uint8_t*)0x7fff001fed52 = t653;
    *(uint8_t*)0x7fff001fed51 = t654;
    *(uint64_t*)0x7fff001fed50 = v3944;

    // 0x141904ed1: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t655;
    *(uint8_t*)0x7fff001fecc6 = t656;
    *(uint8_t*)0x7fff001fecc5 = t657;
    *(uint8_t*)0x7fff001fecc4 = t658;
    *(uint8_t*)0x7fff001fecc3 = t659;
    *(uint8_t*)0x7fff001fecc2 = t660;
    *(uint8_t*)0x7fff001fecc1 = t661;
    *(uint64_t*)0x7fff001fecc0 = v3957;

    // 0x141904ee2: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x141904f04: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdae1f218ecefdf2a;

    // 0x141904f0a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4019;

    // 0x141904f5b: lea r11d, [r8 + rcx]
    *(bytes<0>*)<sym> = t662;

    // 0x141904f62: and r15d, edx
    *(bytes<0>*)<sym> = t663;

    // 0x141904f6a: add r11d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x141904f6d: and r11d, edx
    *(bytes<0>*)<sym> = t665;

    // 0x141904f86: cmp r14d, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x141904f8d: lea r14d, [r10 + rsi]
    *(bytes<0>*)<sym> = t667;

    // 0x141904f91: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x141904f9c: and r12d, edx
    *(bytes<0>*)<sym> = t668;

    // 0x141904f9f: cmp r11d, r15d
    *(bytes<0>*)<sym> = t669;

    // 0x141904fa2: adc r9d, r14d
    *(bytes<0>*)<sym> = t670;

    // 0x141904faf: and r15d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x141904fb9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t672;
    *(uint8_t*)0x7fff001fedbe = t673;
    *(uint8_t*)0x7fff001fedbd = t674;
    *(uint8_t*)0x7fff001fedbc = t675;
    *(uint8_t*)0x7fff001fedbb = t676;
    *(uint8_t*)0x7fff001fedba = t677;
    *(uint8_t*)0x7fff001fedb9 = t678;
    *(uint64_t*)0x7fff001fedb8 = v4098;

    // 0x141904fc1: cmp r15d, r12d
    *(bytes<0>*)<sym> = t679;

    // 0x141904fc4: adc r8d, r11d
    *(bytes<0>*)<sym> = t680;

    // 0x141904fca: cmp ebx, r12d
    *(bytes<0>*)<sym> = t681;

    // 0x141904fd4: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t668;

    // 0x141904fdf: and r12d, r10d
    *(bytes<0>*)<sym> = t682;

    // 0x141904fe2: or r12d, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x141904fe5: add r12d, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x14190504c: lea r14d, [rax + rcx]
    *(bytes<0>*)<sym> = t662;

    // 0x141905053: add r14d, edi
    *(bytes<0>*)<sym> = t685;

    // 0x14190505c: and r15d, edx
    *(bytes<0>*)<sym> = t686;

    // 0x14190505f: and r14d, edx
    *(bytes<0>*)<sym> = t687;

    // 0x141905068: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4437;

    // 0x141905077: cmp r12d, r15d
    *(bytes<0>*)<sym> = t688;

    // 0x14190507d: add esi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x141905083: and r12d, edx
    *(bytes<0>*)<sym> = t690;

    // 0x141905086: cmp r14d, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x141905089: adc r10d, esi
    *(bytes<0>*)<sym> = t692;

    // 0x14190508f: and r15d, edx
    *(bytes<0>*)<sym> = t693;

    // 0x1419050a0: cmp r15d, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x1419050a3: adc edx, r11d
    *(bytes<0>*)<sym> = t695;

    // 0x1419050a9: cmp edi, r12d
    *(bytes<0>*)<sym> = t696;

    // 0x1419050b2: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t690;

    // 0x1419050bc: and edi, eax
    *(bytes<0>*)<sym> = t697;

    // 0x1419050be: or edi, r11d
    *(bytes<0>*)<sym> = t698;

    // 0x1419050c1: add edi, edx
    *(bytes<0>*)<sym> = t699;

    // 0x1419050f6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4711;

    // 0x1419050fd: mov ecx, r8d
    *(bytes<0>*)<sym> = t700;

    // 0x141905103: lea edx, [r8 + rsi]
    *(bytes<0>*)<sym> = t700;

    // 0x141905109: lea eax, [rcx + rcx]
    *(bytes<0>*)<sym> = t701;

    // 0x141905122: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14190512b: cmp bl, dl
    *(bytes<0>*)<sym> = t702;

    // 0x141905141: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4846;

    // 0x1419051b6: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4965;

    // 0x141905202: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5052;

    // 0x141905217: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v5074;

    // 0x14190523d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5126;

    // 0x141905274: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t703;
    *(uint8_t*)0x7fff001fedf6 = t704;
    *(uint8_t*)0x7fff001fedf5 = t705;
    *(uint8_t*)0x7fff001fedf4 = t706;
    *(uint8_t*)0x7fff001fedf3 = t707;
    *(uint8_t*)0x7fff001fedf2 = t708;
    *(uint8_t*)0x7fff001fedf1 = t709;
    *(uint64_t*)0x7fff001fedf0 = v4991;

    // 0x14190528d: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v5230;

    // 0x14190529c: mov r9d, eax
    *(bytes<0>*)<sym> = t710;

    // 0x14190529f: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed74 = t711;
    *(uint32_t*)0x7fff001fed74 = t710;

    // 0x1419052d2: mov qword ptr [r13 + r8], rcx
    *(uint64_t*)0x7fff001fed30 = v5307;

    // 0x1419052ed: cmp rsi, rax
    *(bytes<0>*)<sym> = t712;

    // 0x1419052f3: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5357;

    // 0x141905302: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = t713;

    // 0x14190530b: and ecx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x14190530d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t715;
    *(uint8_t*)0x7fff001fee26 = t716;
    *(uint8_t*)0x7fff001fee25 = t717;
    *(uint8_t*)0x7fff001fee24 = t718;
    *(uint8_t*)0x7fff001fee23 = t719;
    *(uint8_t*)0x7fff001fee22 = t720;
    *(uint8_t*)0x7fff001fee21 = t721;
    *(uint64_t*)0x7fff001fee20 = v5384;

    // 0x1419053f4: mov qword ptr [rax + r9], rdx
    *(uint64_t*)0x7fff001fed30 = v5638;

    // 0x1419054a0: cmp r8, rax
    *(bytes<0>*)<sym> = t722;

    // 0x1419054a7: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t723;
    *(uint8_t*)0x7fff001fee2c = t723;

    // 0x1419054e6: cmp rdi, rax
    *(bytes<0>*)<sym> = t724;

    // 0x1419054ec: mov ebx, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x1419054ee: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = t725;

    // 0x141905531: cmp rdi, rcx
    *(bytes<0>*)<sym> = t726;

    // 0x141905537: mov r15d, edx
    *(bytes<0>*)<sym> = t727;

    // 0x14190553a: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7c = t728;
    *(uint32_t*)0x7fff001fed7c = t727;

    // 0x14190559c: movzx eax, al
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x14190559f: and eax, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x1419055a2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t732;
    *(uint8_t*)0x7fff001fedce = t733;
    *(uint8_t*)0x7fff001fedcd = t734;
    *(uint8_t*)0x7fff001fedcc = t735;
    *(uint8_t*)0x7fff001fedcb = t736;
    *(uint8_t*)0x7fff001fedca = t737;
    *(uint8_t*)0x7fff001fedc9 = t738;
    *(uint64_t*)0x7fff001fedc8 = v6148;

    // 0x1419055b7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x858beb194e94db4f;

    // 0x1419055fb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3052a06389c4e30c;

    // 0x141905645: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa16d171e0f2a05a4;

    // 0x1419056b7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6464;

    // 0x1419056c8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6490;

    // 0x141905728: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6594;

    // 0x141905750: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6653;

    // 0x1419057eb: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t739;
    *(uint8_t*)0x7fff001fedee = t740;
    *(uint8_t*)0x7fff001feded = t741;
    *(uint8_t*)0x7fff001fedec = t742;
    *(uint8_t*)0x7fff001fedeb = t743;
    *(uint8_t*)0x7fff001fedea = t744;
    *(uint8_t*)0x7fff001fede9 = t745;
    *(uint64_t*)0x7fff001fede8 = v6853;

    // 0x14190581e: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6440;

    // 0x14190592e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t746;
    *(uint8_t*)0x7fff001fedb6 = t747;
    *(uint8_t*)0x7fff001fedb5 = t748;
    *(uint8_t*)0x7fff001fedb4 = t749;
    *(uint8_t*)0x7fff001fedb3 = t750;
    *(uint8_t*)0x7fff001fedb2 = t751;
    *(uint8_t*)0x7fff001fedb1 = t752;
    *(uint64_t*)0x7fff001fedb0 = v7220;

    // 0x141905946: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t753;
    *(uint8_t*)0x7fff001fedde = t754;
    *(uint8_t*)0x7fff001feddd = t755;
    *(uint8_t*)0x7fff001feddc = t756;
    *(uint8_t*)0x7fff001feddb = t757;
    *(uint8_t*)0x7fff001fedda = t758;
    *(uint8_t*)0x7fff001fedd9 = t759;
    *(uint64_t*)0x7fff001fedd8 = v7252;

    // 0x1419059aa: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t760;
    *(uint8_t*)0x7fff001fed8e = t761;
    *(uint8_t*)0x7fff001fed8d = t762;
    *(uint8_t*)0x7fff001fed8c = t763;
    *(uint8_t*)0x7fff001fed8b = t764;
    *(uint8_t*)0x7fff001fed8a = t765;
    *(uint8_t*)0x7fff001fed89 = t766;
    *(uint64_t*)0x7fff001fed88 = v7364;

    // 0x1419059b1: mov eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t727;

    // 0x1419059ba: movzx eax, al
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x1419059bd: mov r8d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t725;

    // 0x1419059c1: and r8d, eax
    *(bytes<0>*)<sym> = t769;

    // 0x1419059e6: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t713;

    // 0x141905a08: movzx edx, dl
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x141905a86: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7621;

    // 0x141905ac7: xor r10d, esi
    *(bytes<0>*)<sym> = t772;

    // 0x141905aec: imul r8d, r10d
    *(bytes<0>*)<sym> = t773;

    // 0x141905af0: xor eax, r11d
    *(bytes<0>*)<sym> = t774;

    // 0x141905af3: imul esi, eax
    *(bytes<0>*)<sym> = t775;

    // 0x141905af6: xor esi, r8d
    *(bytes<0>*)<sym> = t776;

    // 0x141905b10: mov ecx, esi
    *(bytes<0>*)<sym> = t777;

    // 0x141905bad: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v8016;

    // 0x141905c78: and eax, 0x6e97364
    *(bytes<0>*)<sym> = t778;

    // 0x141905c80: cmp r9, r10
    *(bytes<0>*)<sym> = t779;

    // 0x141905c87: or r14d, eax
    *(bytes<0>*)<sym> = t780;

    // 0x141905c8a: cmp r10, r11
    *(bytes<0>*)<sym> = t781;

    // 0x141905c98: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t782;
    *(uint8_t*)0x7fff001fee46 = t783;
    *(uint8_t*)0x7fff001fee45 = t784;
    *(uint8_t*)0x7fff001fee44 = t785;
    *(uint8_t*)0x7fff001fee43 = t786;
    *(uint8_t*)0x7fff001fee42 = t787;
    *(uint8_t*)0x7fff001fee41 = t788;
    *(uint64_t*)0x7fff001fee40 = v8296;

    // 0x141905c9b: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t789;
    *(uint8_t*)0x7fff001fee4e = t790;
    *(uint8_t*)0x7fff001fee4d = t791;
    *(uint8_t*)0x7fff001fee4c = t792;
    *(uint8_t*)0x7fff001fee4b = t793;
    *(uint8_t*)0x7fff001fee4a = t794;
    *(uint8_t*)0x7fff001fee49 = t795;
    *(uint64_t*)0x7fff001fee48 = v7131;

    // 0x141905ca3: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t796;
    *(uint8_t*)0x7fff001fee76 = t797;
    *(uint8_t*)0x7fff001fee75 = t798;
    *(uint8_t*)0x7fff001fee74 = t799;
    *(uint8_t*)0x7fff001fee73 = t800;
    *(uint8_t*)0x7fff001fee72 = t801;
    *(uint8_t*)0x7fff001fee71 = t802;
    *(uint64_t*)0x7fff001fee70 = v8320;

    // 0x141905cae: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t803;
    *(uint8_t*)0x7fff001fee96 = t804;
    *(uint8_t*)0x7fff001fee95 = t805;
    *(uint8_t*)0x7fff001fee94 = t806;
    *(uint8_t*)0x7fff001fee93 = t807;
    *(uint8_t*)0x7fff001fee92 = t808;
    *(uint8_t*)0x7fff001fee91 = t809;
    *(uint64_t*)0x7fff001fee90 = v8333;

    // 0x141905cb2: mov qword ptr [r11 + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v7645;

    // 0x141905cbd: mov qword ptr [r11 + 0xd8], rax
    *(uint64_t*)0x7fff001fef18 = v8357;

    // 0x141905ccb: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t810;
    *(uint8_t*)0x7fff001fef2e = t811;
    *(uint8_t*)0x7fff001fef2d = t812;
    *(uint8_t*)0x7fff001fef2c = t813;
    *(uint8_t*)0x7fff001fef2b = t814;
    *(uint8_t*)0x7fff001fef2a = t815;
    *(uint8_t*)0x7fff001fef29 = t816;
    *(uint64_t*)0x7fff001fef28 = v8370;

    // 0x141905cd9: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8383;

    // 0x141905ce0: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t817;
    *(uint8_t*)0x7fff001fef66 = t818;
    *(uint8_t*)0x7fff001fef65 = t819;
    *(uint8_t*)0x7fff001fef64 = t820;
    *(uint8_t*)0x7fff001fef63 = t821;
    *(uint8_t*)0x7fff001fef62 = t822;
    *(uint8_t*)0x7fff001fef61 = t823;
    *(uint64_t*)0x7fff001fef60 = v8089;

    // 0x141905ce7: mov qword ptr [r11 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t824;
    *(uint8_t*)0x7fff001fef9e = t825;
    *(uint8_t*)0x7fff001fef9d = t826;
    *(uint8_t*)0x7fff001fef9c = t827;
    *(uint8_t*)0x7fff001fef9b = t828;
    *(uint8_t*)0x7fff001fef9a = t829;
    *(uint8_t*)0x7fff001fef99 = t830;
    *(uint64_t*)0x7fff001fef98 = v8213;

    // 0x141905cee: adc r8d, 0
    *(bytes<0>*)<sym> = t831;

    // 0x141905cf2: sub r8d, r14d
    *(bytes<0>*)<sym> = t832;

    // 0x141905cf5: add r8d, 0x374b9b2
    *(bytes<0>*)<sym> = t833;

    // 0x141905d2f: mov qword ptr [r11 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v8521;

    // 0x141905da3: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8628;

    // 0x1406addb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t841;
    *(uint8_t*)0x7fff001fee36 = t842;
    *(uint8_t*)0x7fff001fee35 = t843;
    *(uint8_t*)0x7fff001fee34 = t844;
    *(uint8_t*)0x7fff001fee33 = t845;
    *(uint8_t*)0x7fff001fee32 = t846;
    *(uint8_t*)0x7fff001fee31 = t847;
    *(uint64_t*)0x7fff001fee30 = v8877;

    // 0x1406addc1: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v8867;

    // 0x1406addee: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe2dfc77e2be89fb;

    // 0x1406addf5: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8948;

    // 0x1406ade09: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe2dfc77e2be89fc;

    // 0x1406ade1c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ced2711b85934fa;

    // 0x1406ade23: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8997;

    // 0x1406ade33: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ced2711b85934f9;

    // 0x1406ade3a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9027;

    // 0x1406ade44: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8978;

    // 0x1406ade71: mov r9d, edx
    *(bytes<0>*)<sym> = t848;

    // 0x1406ade74: and r9d, ebx
    *(bytes<0>*)<sym> = t849;

    // 0x1406ade77: lea edi, [rdx + 0x10]
    *(bytes<0>*)<sym> = t850;

    // 0x1406ade7a: and edi, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x1406ade83: mov r11d, r10d
    *(bytes<0>*)<sym> = t852;

    // 0x1406ade86: and r11d, ebx
    *(bytes<0>*)<sym> = t853;

    // 0x1406ade89: cmp edi, r9d
    *(bytes<0>*)<sym> = t854;

    // 0x1406ade8c: adc r10d, 0
    *(bytes<0>*)<sym> = t855;

    // 0x1406ade90: and ebx, r10d
    *(bytes<0>*)<sym> = t856;

    // 0x1406ade9a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t857;
    *(uint8_t*)0x7fff001fedde = t858;
    *(uint8_t*)0x7fff001feddd = t859;
    *(uint8_t*)0x7fff001feddc = t860;
    *(uint8_t*)0x7fff001feddb = t861;
    *(uint8_t*)0x7fff001fedda = t862;
    *(uint8_t*)0x7fff001fedd9 = t863;
    *(uint64_t*)0x7fff001fedd8 = v8917;

    // 0x1406adea5: cmp ebx, r11d
    *(bytes<0>*)<sym> = t864;

    // 0x1406adeb6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t865;
    *(uint8_t*)0x7fff001feda6 = t866;
    *(uint8_t*)0x7fff001feda5 = t867;
    *(uint8_t*)0x7fff001feda4 = t868;
    *(uint8_t*)0x7fff001feda3 = t869;
    *(uint8_t*)0x7fff001feda2 = t870;
    *(uint8_t*)0x7fff001feda1 = t871;
    *(uint64_t*)0x7fff001feda0 = v9213;

    // 0x1406adec5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t872;
    *(uint8_t*)0x7fff001fed2e = t873;
    *(uint8_t*)0x7fff001fed2d = t874;
    *(uint8_t*)0x7fff001fed2c = t875;
    *(uint8_t*)0x7fff001fed2b = t876;
    *(uint8_t*)0x7fff001fed2a = t877;
    *(uint8_t*)0x7fff001fed29 = t878;
    *(uint64_t*)0x7fff001fed28 = v9228;

    // 0x1406aded0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t879;
    *(uint8_t*)0x7fff001fed06 = t880;
    *(uint8_t*)0x7fff001fed05 = t881;
    *(uint8_t*)0x7fff001fed04 = t882;
    *(uint8_t*)0x7fff001fed03 = t883;
    *(uint8_t*)0x7fff001fed02 = t884;
    *(uint8_t*)0x7fff001fed01 = t885;
    *(uint64_t*)0x7fff001fed00 = v9241;

    // 0x1406adedb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t886;
    *(uint8_t*)0x7fff001fecf6 = t887;
    *(uint8_t*)0x7fff001fecf5 = t888;
    *(uint8_t*)0x7fff001fecf4 = t889;
    *(uint8_t*)0x7fff001fecf3 = t890;
    *(uint8_t*)0x7fff001fecf2 = t891;
    *(uint8_t*)0x7fff001fecf1 = t892;
    *(uint64_t*)0x7fff001fecf0 = v9254;

    // 0x1406adee9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t893;
    *(uint8_t*)0x7fff001fedce = t894;
    *(uint8_t*)0x7fff001fedcd = t895;
    *(uint8_t*)0x7fff001fedcc = t896;
    *(uint8_t*)0x7fff001fedcb = t897;
    *(uint8_t*)0x7fff001fedca = t898;
    *(uint8_t*)0x7fff001fedc9 = t899;
    *(uint64_t*)0x7fff001fedc8 = v9267;

    // 0x1406adefb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v9282;

    // 0x1406adf06: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9295;

    // 0x1406adf14: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9308;

    // 0x1406adf22: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t900;
    *(uint8_t*)0x7fff001fecd6 = t901;
    *(uint8_t*)0x7fff001fecd5 = t902;
    *(uint8_t*)0x7fff001fecd4 = t903;
    *(uint8_t*)0x7fff001fecd3 = t904;
    *(uint8_t*)0x7fff001fecd2 = t905;
    *(uint8_t*)0x7fff001fecd1 = t906;
    *(uint64_t*)0x7fff001fecd0 = v9321;

    // 0x1406adf30: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9334;

    // 0x1406adf3b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t907;
    *(uint8_t*)0x7fff001fecce = t908;
    *(uint8_t*)0x7fff001feccd = t909;
    *(uint8_t*)0x7fff001feccc = t910;
    *(uint8_t*)0x7fff001feccb = t911;
    *(uint8_t*)0x7fff001fecca = t912;
    *(uint8_t*)0x7fff001fecc9 = t913;
    *(uint64_t*)0x7fff001fecc8 = v9347;

    // 0x1406adf49: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t914;
    *(uint8_t*)0x7fff001fecc6 = t915;
    *(uint8_t*)0x7fff001fecc5 = t916;
    *(uint8_t*)0x7fff001fecc4 = t917;
    *(uint8_t*)0x7fff001fecc3 = t918;
    *(uint8_t*)0x7fff001fecc2 = t919;
    *(uint8_t*)0x7fff001fecc1 = t920;
    *(uint64_t*)0x7fff001fecc0 = v9360;

    // 0x1406adf57: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t921;
    *(uint8_t*)0x7fff001fedb6 = t922;
    *(uint8_t*)0x7fff001fedb5 = t923;
    *(uint8_t*)0x7fff001fedb4 = t924;
    *(uint8_t*)0x7fff001fedb3 = t925;
    *(uint8_t*)0x7fff001fedb2 = t926;
    *(uint8_t*)0x7fff001fedb1 = t927;
    *(uint64_t*)0x7fff001fedb0 = v9373;

    // 0x1406adf5b: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x57;
    *(uint8_t*)0x7fff001fecb6 = 0x40;
    *(uint8_t*)0x7fff001fecb5 = 0x51;
    *(uint8_t*)0x7fff001fecb4 = 0xe4;
    *(uint8_t*)0x7fff001fecb3 = 0x90;
    *(uint8_t*)0x7fff001fecb2 = 0x6a;
    *(uint128_t*)0x7fff001fecb0 = 0x574051e4906ad04c;

    // 0x1406adf72: movzx edi, r9w
    *(bytes<0>*)<sym> = t928;
    *(bytes<0>*)<sym> = t929;

    // 0x1406adf9d: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001fecb1 = 0x30;
    *(uint16_t*)0x7fff001fecb0 = 0x3094;

    // 0x1406adfba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9480;

    // 0x1406ae074: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc8;
    *(uint8_t*)0x7fff001fed0e = 0xa;
    *(uint8_t*)0x7fff001fed0d = 0xd7;
    *(uint8_t*)0x7fff001fed0c = 0xbd;
    *(uint8_t*)0x7fff001fed0b = 0xbb;
    *(uint8_t*)0x7fff001fed0a = 0x4d;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v9706;

    // 0x1406ae088: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf1;
    *(uint64_t*)0x7fff001fecf8 = v9727;

    // 0x1406ae0aa: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9779;

    // 0x1406ae0be: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9532;

    // 0x1406ae0ea: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9754;

    // 0x1406ae100: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9890;

    // 0x1406ae112: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1406ae14d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ae153: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10001;

    // 0x1406ae162: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1406ae1c4: mov qword ptr [r9 + rbx], rdx
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v10112;

    // 0x1406ae245: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10262;

    // 0x1406ae24d: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v10038;

    // 0x1406ae261: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10311;

    // 0x1406ae270: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t930;
    *(uint8_t*)0x7fff001fed1e = t931;
    *(uint8_t*)0x7fff001fed1d = t932;
    *(uint8_t*)0x7fff001fed1c = t933;
    *(uint8_t*)0x7fff001fed1b = t934;
    *(uint8_t*)0x7fff001fed1a = t935;
    *(uint8_t*)0x7fff001fed19 = t936;
    *(uint64_t*)0x7fff001fed18 = v10328;

    // 0x1406ae285: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t937;
    *(uint8_t*)0x7fff001fed16 = t938;
    *(uint8_t*)0x7fff001fed15 = t939;
    *(uint8_t*)0x7fff001fed14 = t940;
    *(uint8_t*)0x7fff001fed13 = t941;
    *(uint8_t*)0x7fff001fed12 = t942;
    *(uint8_t*)0x7fff001fed11 = t943;
    *(uint64_t*)0x7fff001fed10 = v10345;

    // 0x1406ae293: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t944;
    *(uint8_t*)0x7fff001fed26 = t945;
    *(uint8_t*)0x7fff001fed25 = t946;
    *(uint8_t*)0x7fff001fed24 = t947;
    *(uint8_t*)0x7fff001fed23 = t948;
    *(uint8_t*)0x7fff001fed22 = t949;
    *(uint8_t*)0x7fff001fed21 = t950;
    *(uint64_t*)0x7fff001fed20 = v10368;

    // 0x1406ae2a5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10399;

    // 0x1406ae2cd: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0x26;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xc3;
    *(uint8_t*)0x7fff001fed8a = 0xc3;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v8929;

    // 0x1406ae3c9: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x2d;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x19;
    *(uint8_t*)0x7fff001fed7c = 0xe4;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0xb5;
    *(uint8_t*)0x7fff001fed79 = 0x50;
    *(uint64_t*)0x7fff001fed78 = v10732;

    // 0x1406ae3d7: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t951;
    *(uint8_t*)0x7fff001fee1e = t952;
    *(uint8_t*)0x7fff001fee1d = t953;
    *(uint8_t*)0x7fff001fee1c = t954;
    *(uint8_t*)0x7fff001fee1b = t955;
    *(uint8_t*)0x7fff001fee1a = t956;
    *(uint8_t*)0x7fff001fee19 = t957;
    *(uint64_t*)0x7fff001fee18 = v10751;

    // 0x1406ae3de: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t958;
    *(uint8_t*)0x7fff001fed46 = t959;
    *(uint8_t*)0x7fff001fed45 = t960;
    *(uint8_t*)0x7fff001fed44 = t961;
    *(uint8_t*)0x7fff001fed43 = t962;
    *(uint8_t*)0x7fff001fed42 = t963;
    *(uint8_t*)0x7fff001fed41 = t964;
    *(uint64_t*)0x7fff001fed40 = v10770;

    // 0x1406ae434: cmp r9, rcx
    *(bytes<0>*)<sym> = t965;

    // 0x1406ae43f: and ecx, esi
    *(bytes<0>*)<sym> = t966;

    // 0x1406ae444: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t967;
    *(uint8_t*)0x7fff001fed56 = t968;
    *(uint8_t*)0x7fff001fed55 = t969;
    *(uint8_t*)0x7fff001fed54 = t970;
    *(uint8_t*)0x7fff001fed53 = t971;
    *(uint8_t*)0x7fff001fed52 = t972;
    *(uint8_t*)0x7fff001fed51 = t973;
    *(uint64_t*)0x7fff001fed50 = v10887;

    // 0x1406ae539: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406ae549: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11186;

    // 0x1406ae57f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xaf;
    *(uint8_t*)0x7fff001fed5e = 0x67;
    *(uint8_t*)0x7fff001fed5d = 0x5b;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xf4;
    *(uint8_t*)0x7fff001fed5a = 0x17;
    *(uint8_t*)0x7fff001fed59 = 0x5b;
    *(uint64_t*)0x7fff001fed58 = v11257;

    // 0x1406ae651: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11498;

    // 0x1406ae6b3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e1eeebabebdda4f;

    // 0x1406ae6eb: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11671;

    // 0x1406ae6f9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x66;
    *(uint8_t*)0x7fff001fed76 = 0xe6;
    *(uint8_t*)0x7fff001fed75 = 0x88;
    *(uint8_t*)0x7fff001fed74 = 0xdb;
    *(uint8_t*)0x7fff001fed73 = 0xc6;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v11702;

    // 0x1406ae743: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t974;
    *(uint8_t*)0x7fff001fed9e = t975;
    *(uint8_t*)0x7fff001fed9d = t976;
    *(uint8_t*)0x7fff001fed9c = t977;
    *(uint8_t*)0x7fff001fed9b = t978;
    *(uint8_t*)0x7fff001fed9a = t979;
    *(uint8_t*)0x7fff001fed99 = t980;
    *(uint64_t*)0x7fff001fed98 = v11530;

    // 0x1406ae74e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t981;
    *(uint8_t*)0x7fff001fed96 = t982;
    *(uint8_t*)0x7fff001fed95 = t983;
    *(uint8_t*)0x7fff001fed94 = t984;
    *(uint8_t*)0x7fff001fed93 = t985;
    *(uint8_t*)0x7fff001fed92 = t986;
    *(uint8_t*)0x7fff001fed91 = t987;
    *(uint64_t*)0x7fff001fed90 = v11803;

    // 0x1406ae7f3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12006;

    // 0x1406ae80a: cmp r14, rax
    *(bytes<0>*)<sym> = t988;

    // 0x1406ae810: mov edi, ecx
    *(bytes<0>*)<sym> = t989;

    // 0x1406ae812: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t990;
    *(uint32_t*)0x7fff001fedec = t989;

    // 0x1406ae843: and eax, ebx
    *(bytes<0>*)<sym> = t991;

    // 0x1406ae854: cmp r11, rcx
    *(bytes<0>*)<sym> = t992;

    // 0x1406ae891: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = t993;
    *(uint8_t*)0x7fff001ff00e = t994;
    *(uint8_t*)0x7fff001ff00d = t995;
    *(uint8_t*)0x7fff001ff00c = t996;
    *(uint8_t*)0x7fff001ff00b = t997;
    *(uint8_t*)0x7fff001ff00a = t998;
    *(uint8_t*)0x7fff001ff009 = t999;
    *(uint64_t*)0x7fff001ff008 = v12195;

    // 0x1406ae8ad: cmp r14, rcx
    *(bytes<0>*)<sym> = t1000;

    // 0x1406ae8b4: mov ecx, ebx
    *(bytes<0>*)<sym> = t1001;

    // 0x1406ae8b6: and ecx, r11d
    *(bytes<0>*)<sym> = t1002;

    // 0x1406ae8b9: and ecx, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x1406ae938: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1004;
    *(uint8_t*)0x7fff001fee0e = t1005;
    *(uint8_t*)0x7fff001fee0d = t1006;
    *(uint8_t*)0x7fff001fee0c = t1007;
    *(uint8_t*)0x7fff001fee0b = t1008;
    *(uint8_t*)0x7fff001fee0a = t1009;
    *(uint8_t*)0x7fff001fee09 = t1010;
    *(uint64_t*)0x7fff001fee08 = v12422;

    // 0x1406ae94e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12451;

    // 0x1406ae95d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12478;

    // 0x1406ae9e1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t1011;
    *(uint8_t*)0x7fff001fee46 = t1012;
    *(uint8_t*)0x7fff001fee45 = t1013;
    *(uint8_t*)0x7fff001fee44 = t1014;
    *(uint8_t*)0x7fff001fee43 = t1015;
    *(uint8_t*)0x7fff001fee42 = t1016;
    *(uint8_t*)0x7fff001fee41 = t1017;
    *(uint64_t*)0x7fff001fee40 = v12430;

    // 0x1406ae9e5: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1018;
    *(uint8_t*)0x7fff001fee4e = t1019;
    *(uint8_t*)0x7fff001fee4d = t1020;
    *(uint8_t*)0x7fff001fee4c = t1021;
    *(uint8_t*)0x7fff001fee4b = t1022;
    *(uint8_t*)0x7fff001fee4a = t1023;
    *(uint8_t*)0x7fff001fee49 = t1024;
    *(uint64_t*)0x7fff001fee48 = v12638;

    // 0x1406aea2f: and esi, 0x3ca1a4d
    *(bytes<0>*)<sym> = t1025;

    // 0x1406aea35: cmp rdx, r9
    *(bytes<0>*)<sym> = t1026;

    // 0x1406aea38: adc eax, 0
    *(bytes<0>*)<sym> = t1027;

    // 0x1406aea3e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1028;

    // 0x1406aea41: sbb eax, esi
    *(bytes<0>*)<sym> = t1029;

    // 0x1406aea43: add eax, 0x3e50d26
    *(bytes<0>*)<sym> = t1030;

    // 0x1406aea64: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t1031;
    *(uint8_t*)0x7fff001fee16 = t1032;
    *(uint8_t*)0x7fff001fee15 = t1033;
    *(uint8_t*)0x7fff001fee14 = t1034;
    *(uint8_t*)0x7fff001fee13 = t1035;
    *(uint8_t*)0x7fff001fee12 = t1036;
    *(uint8_t*)0x7fff001fee11 = t1037;
    *(uint64_t*)0x7fff001fee10 = v12420;

    // 0x1406aea89: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1038;
    *(uint8_t*)0x7fff001fee76 = t1039;
    *(uint8_t*)0x7fff001fee75 = t1040;
    *(uint8_t*)0x7fff001fee74 = t1041;
    *(uint8_t*)0x7fff001fee73 = t1042;
    *(uint8_t*)0x7fff001fee72 = t1043;
    *(uint8_t*)0x7fff001fee71 = t1044;
    *(uint64_t*)0x7fff001fee70 = v12874;

    // 0x1406aeac1: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t1045;
    *(uint8_t*)0x7fff001fee96 = t1046;
    *(uint8_t*)0x7fff001fee95 = t1047;
    *(uint8_t*)0x7fff001fee94 = t1048;
    *(uint8_t*)0x7fff001fee93 = t1049;
    *(uint8_t*)0x7fff001fee92 = t1050;
    *(uint8_t*)0x7fff001fee91 = t1051;
    *(uint64_t*)0x7fff001fee90 = v12934;

    // 0x1406aeac6: and ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t1052;

    // 0x1406aeacd: and r11d, ecx
    *(bytes<0>*)<sym> = t1053;

    // 0x1406aead0: and ebx, r11d
    *(bytes<0>*)<sym> = t1054;

    // 0x1406aeadb: or ebx, eax
    *(bytes<0>*)<sym> = t1055;

    // 0x1406aeae3: or ecx, ebx
    *(bytes<0>*)<sym> = t1056;

    // 0x1406aeb31: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v13083;

    // 0x1406aeb39: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v13075;

    // 0x1406aeb77: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1057;
    *(uint8_t*)0x7fff001fef2e = t1058;
    *(uint8_t*)0x7fff001fef2d = t1059;
    *(uint8_t*)0x7fff001fef2c = t1060;
    *(uint8_t*)0x7fff001fef2b = t1061;
    *(uint8_t*)0x7fff001fef2a = t1062;
    *(uint8_t*)0x7fff001fef29 = t1063;
    *(uint64_t*)0x7fff001fef28 = v13188;

    // 0x1406aebc4: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t1064;
    *(uint8_t*)0x7fff001fef36 = t1065;
    *(uint8_t*)0x7fff001fef35 = t1066;
    *(uint8_t*)0x7fff001fef34 = t1067;
    *(uint8_t*)0x7fff001fef33 = t1068;
    *(uint8_t*)0x7fff001fef32 = t1069;
    *(uint8_t*)0x7fff001fef31 = t1070;
    *(uint64_t*)0x7fff001fef30 = v13253;

    // 0x1406aebf2: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t1071;
    *(uint8_t*)0x7fff001fef46 = t1072;
    *(uint8_t*)0x7fff001fef45 = t1073;
    *(uint8_t*)0x7fff001fef44 = t1074;
    *(uint8_t*)0x7fff001fef43 = t1075;
    *(uint8_t*)0x7fff001fef42 = t1076;
    *(uint8_t*)0x7fff001fef41 = t1077;
    *(uint64_t*)0x7fff001fef40 = v13296;

    // 0x1406aec24: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1078;
    *(uint8_t*)0x7fff001fef96 = t1079;
    *(uint8_t*)0x7fff001fef95 = t1080;
    *(uint8_t*)0x7fff001fef94 = t1081;
    *(uint8_t*)0x7fff001fef93 = t1082;
    *(uint8_t*)0x7fff001fef92 = t1083;
    *(uint8_t*)0x7fff001fef91 = t1084;
    *(uint64_t*)0x7fff001fef90 = v13345;

    // 0x1406aecf1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1085;
    *(uint8_t*)0x7fff001fef9e = t1086;
    *(uint8_t*)0x7fff001fef9d = t1087;
    *(uint8_t*)0x7fff001fef9c = t1088;
    *(uint8_t*)0x7fff001fef9b = t1089;
    *(uint8_t*)0x7fff001fef9a = t1090;
    *(uint8_t*)0x7fff001fef99 = t1091;
    *(uint64_t*)0x7fff001fef98 = v13605;

    // 0x1406aed31: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1092;
    *(uint8_t*)0x7fff001fefb6 = t1093;
    *(uint8_t*)0x7fff001fefb5 = t1094;
    *(uint8_t*)0x7fff001fefb4 = t1095;
    *(uint8_t*)0x7fff001fefb3 = t1096;
    *(uint8_t*)0x7fff001fefb2 = t1097;
    *(uint8_t*)0x7fff001fefb1 = t1098;
    *(uint64_t*)0x7fff001fefb0 = v13668;

    // 0x1406aeddf: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1099;
    *(uint8_t*)0x7fff001fefde = t1100;
    *(uint8_t*)0x7fff001fefdd = t1101;
    *(uint8_t*)0x7fff001fefdc = t1102;
    *(uint8_t*)0x7fff001fefdb = t1103;
    *(uint8_t*)0x7fff001fefda = t1104;
    *(uint8_t*)0x7fff001fefd9 = t1105;
    *(uint64_t*)0x7fff001fefd8 = v13827;

    // 0x14043235b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x23;
    *(uint64_t*)0x7fff001fee38 = 0x140432360;

    // 0x140432368: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x23;
    *(uint64_t*)0x7fff001feff8 = 0x14043236c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1106;
    *(uint8_t*)0x7fff001feff6 = t1107;
    *(uint8_t*)0x7fff001feff5 = t1108;
    *(uint8_t*)0x7fff001feff4 = t1109;
    *(uint8_t*)0x7fff001feff3 = t1110;
    *(uint8_t*)0x7fff001feff2 = t1111;
    *(uint8_t*)0x7fff001feff1 = t1112;
    *(uint64_t*)0x7fff001feff0 = v14050;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1113;
    *(uint8_t*)0x7fff001fefee = t1114;
    *(uint8_t*)0x7fff001fefed = t1115;
    *(uint8_t*)0x7fff001fefec = t1116;
    *(uint8_t*)0x7fff001fefeb = t1117;
    *(uint8_t*)0x7fff001fefea = t1118;
    *(uint8_t*)0x7fff001fefe9 = t1119;
    *(uint64_t*)0x7fff001fefe8 = v14058;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1120;
    *(uint8_t*)0x7fff001fefe6 = t1121;
    *(uint8_t*)0x7fff001fefe5 = t1122;
    *(uint8_t*)0x7fff001fefe4 = t1123;
    *(uint8_t*)0x7fff001fefe3 = t1124;
    *(uint8_t*)0x7fff001fefe2 = t1125;
    *(uint8_t*)0x7fff001fefe1 = t1126;
    *(uint64_t*)0x7fff001fefe0 = v14090;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1127;
    *(uint8_t*)0x7fff001fefde = t1128;
    *(uint8_t*)0x7fff001fefdd = t1129;
    *(uint8_t*)0x7fff001fefdc = t1130;
    *(uint8_t*)0x7fff001fefdb = t1131;
    *(uint8_t*)0x7fff001fefda = t1132;
    *(uint8_t*)0x7fff001fefd9 = t1133;
    *(uint64_t*)0x7fff001fefd8 = v14088;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x6bca965e8af34b96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x6bca965e8af34b98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x6bca965e8af34b9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x6bca965e8af34b9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x6bca965e8af34b9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x6bca965e8af34ba0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x6bca965e8af34ba2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x6bca965e8af34ba4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x6bca965e8af34ba6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x6bca965e8af34ba8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x6bca965e8af34baa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x6bca965e8af34bac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x6bca965e8af34bae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x6bca965e8af34bb0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x6bca965e8af34bb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x6bca965e8af34bb4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x6bca965e8af34bb6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x6bca965e8af34bb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x6bca965e8af34bba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x6bca965e8af34bbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x6bca965e8af34bbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x6bca965e8af34bc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x6bca965e8af34bc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x6bca965e8af34bc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x6bca965e8af34bc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x6bca965e8af34bc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x6bca965e8af34bca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x6bca965e8af34bcc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x6bca965e8af34bce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x6bca965e8af34bd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x6bca965e8af34bd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x6bca965e8af34bd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x6bca965e8af34bd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x6bca965e8af34bd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x6bca965e8af34bda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x6bca965e8af34bdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x6bca965e8af34bde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x6bca965e8af34be0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0x6bca965e8af34be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0x6bca965e8af34be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0x6bca965e8af34be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;
```
