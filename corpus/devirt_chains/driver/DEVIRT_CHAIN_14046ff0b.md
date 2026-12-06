# Devirtualized pseudocode — chain driver_14046ff0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046ff0b` |
| seed | `0xea847a743544d1d9` |
| insns_emulated | `1903` |
| expected_insns | `1772` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1741 |
| raw mem_writes | 1607 |
| stmts after lifting | 3348 |
| constant-only writes before fold | 2071 |
| constant-only writes after fold  | 2071 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1433 |
| CSE duplicate RHS avoided | 8 |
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
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4176 ^ v4174)
    t2 = (v4178 * v4174)
    t3 = (v4189 >> 0x3c)
    t4 = (v4215 >> 0x38)
    t5 = zext<?>(v4226)
    t6 = (v4219 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
    t7 = (v4229 ^ v4185)
    t8 = (v4236 * v4174)
    t9 = (v4249 ^ v4247)
   t10 = (v4251 * v4247)
   t11 = (v4262 >> 0x3c)
   t12 = (v4271 >> 0x38)
   t13 = zext<?>(v4282)
   t14 = (v4275 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t15 = (v4285 ^ v4258)
   t16 = (v4292 * v4247)
   t17 = (v4243 ^ v4299)
   t18 = (v4310 ^ v4303)
   t19 = (v4321 ^ v4319)
   t20 = (v4323 * v4319)
   t21 = (v4334 >> 0x3c)
   t22 = (v4343 >> 0x38)
   t23 = zext<?>(v4354)
   t24 = (v4347 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t25 = (v4357 ^ v4330)
   t26 = (v4364 * v4319)
   t27 = (v4371 ^ v4299)
   t28 = (v4382 ^ v4375)
   t29 = (v4384 | v4312)
   t30 = concat(0xd8d6cec92b4d36, ((v4432 == 1) ? 0x1 : 0x0))
   t31 = (v4438 ^ v4436)
   t32 = (v4440 * v4436)
   t33 = (v4451 >> 0x3c)
   t34 = (v4460 >> 0x38)
   t35 = zext<?>(v4471)
   t36 = (v4464 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
   t37 = (v4474 ^ v4447)
   t38 = (v4481 * v4436)
   t39 = (v4488 ^ v4299)
   t40 = concat(0x0, ((v4521 == 1) ? 0x1 : 0x0))
   t41 = (v4529 ^ v4527)
   t42 = (v4531 * v4527)
   t43 = (v4542 >> 0x3c)
   t44 = (v4551 >> 0x38)
   t45 = zext<?>(v4562)
   t46 = (v4555 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t47 = (v4565 ^ v4538)
   t48 = (v4594 * v4527)
   t49 = (v4601 ^ v4299)
   t50 = (v4628 + v4620)
   t51 = (v4670 ^ v4668)
   t52 = (v4672 * v4668)
   t53 = (v4683 >> 0x3c)
   t54 = (v4703 >> 0x10)
   t55 = zext<?>(v4714)
   t56 = (v4707 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t57 = (v4726 ^ v4724)
   t58 = (v4728 * v4724)
   t59 = (v4739 >> 0x3c)
   t60 = (v4748 >> 0x10)
   t61 = zext<?>(v4759)
   t62 = (v4752 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t63 = (v4717 ^ v4679)
   t64 = (v4769 * v4668)
   t65 = (v4762 ^ v4735)
   t66 = (v4780 * v4724)
   t67 = (v4776 ^ v4787)
   t68 = (v4800 ^ v4798)
   t69 = (v4802 * v4798)
   t70 = (v4813 >> 0x3c)
   t71 = (v4822 >> 0x10)
   t72 = zext<?>(v4833)
   t73 = (v4826 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t74 = (v4843 ^ v4791)
   t75 = (v4836 ^ v4809)
   t76 = (v4852 * v4798)
   t77 = (v4859 ^ v4787)
   t78 = (v4172 ^ v4870)
   t79 = (v4872 * v4870)
   t80 = (v4883 >> 0x3c)
   t81 = (v4892 >> 0x10)
   t82 = zext<?>(v4903)
   t83 = (v4896 >> (zext<64>(extract<7:0>(v4885)) & 0x3f))
   t84 = (v4913 ^ v4863)
   t85 = (v4915 | v4845)
   t86 = (v4906 ^ v4879)
   t87 = (v4929 * v4870)
   t88 = (v4936 ^ v4787)
   t89 = (v4947 ^ v4940)
   t90 = (v4949 | v4922)
   t91 = concat(0xfdffffff8fdfff, ((v5007 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5305)
   t93 = (v5516 - v5509)
   t94 = (v5526 + v5518)
   t95 = (v5538 + v5635)
   t96 = (v5711 - v5704)
   t97 = (v5721 + v5713)
   t98 = (v5731 - v5733)
   t99 = (v5753 + v5747)
  t100 = (v5743 + v5733)
  t101 = (v6024 * v5870)
  t102 = (v6074 * v5870)
  t103 = (v5870 * v6054)
  t104 = (v6076 + v5733)
  t105 = (v6862 & v6860)
  t106 = (0x30 + v6843)
  t107 = (v6871 & v6860)
  t108 = (v6880 >> 0x25)
  t109 = zext<?>(v6897)
  t110 = zext<?>(v6900)
  t111 = (v6901 << 0x25)
  t112 = (v6909 | v6873)
  t113 = concat(extract<63:8>(v6873), 0x0)
  t114 = (v6980 - v6916)
  t115 = (v7022 * v6845)
  t116 = (v7039 >> 0x25)
  t117 = (v7024 + 0x14)
  t118 = (v7048 & v6860)
  t119 = zext<?>(v7071)
  t120 = (v7072 << 0x25)
  t121 = (v7080 | v7056)
  t122 = (v7094 - v7087)
  t123 = (v6843 + 0x38)
  t124 = (v7119 & v6860)
  t125 = zext<?>(v7142)
  t126 = (v7143 << 0x25)
  t127 = (v7151 | v7127)
  t128 = (v7306 - v7158)
  t129 = (v8971 ^ v8967)
  t130 = (v8973 * v8967)
  t131 = (v8984 >> 0x3c)
  t132 = (v9010 >> 0x20)
  t133 = zext<?>(v9021)
  t134 = (v9014 >> (zext<64>(extract<7:0>(v8986)) & 0x3f))
  t135 = (v9043 ^ v9041)
  t136 = (v9045 * v9041)
  t137 = (v9056 >> 0x3c)
  t138 = (v9065 >> 0x20)
  t139 = zext<?>(v9076)
  t140 = (v9069 >> (zext<64>(extract<7:0>(v9058)) & 0x3f))
  t141 = (v9024 ^ v8980)
  t142 = (v9086 * v8967)
  t143 = (v9079 ^ v9052)
  t144 = (v9097 * v9041)
  t145 = (v9093 ^ v9104)
  t146 = (v9117 ^ v9115)
  t147 = (v9119 * v9115)
  t148 = (v9130 >> 0x3c)
  t149 = (v9139 >> 0x20)
  t150 = zext<?>(v9150)
  t151 = (v9143 >> (zext<64>(extract<7:0>(v9132)) & 0x3f))
  t152 = (v9160 ^ v9108)
  t153 = (v9153 ^ v9126)
  t154 = (v9169 * v9115)
  t155 = (v9176 ^ v9104)
  t156 = (v9187 ^ v9180)
  t157 = concat(extract<63:8>(v9180), 0x1)
  t158 = (v9196 | v9162)
  t159 = concat(extract<63:8>(v9052), ((v9271 == 1) ? 0x1 : 0x0))
  t160 = (v9288 ^ v9286)
  t161 = (v9290 * v9286)
  t162 = (v9301 >> 0x3c)
  t163 = (v9310 >> 0x20)
  t164 = zext<?>(v9321)
  t165 = (v9314 >> (zext<64>(extract<7:0>(v9303)) & 0x3f))
  t166 = (v9324 ^ v9297)
  t167 = (v9331 * v9286)
  t168 = concat(extract<63:8>(v9052), (((v9271 == 1) ? 0x1 : 0x0) & 0x1))
  t169 = (v9338 ^ v9104)
  t170 = (v9356 ^ v9349)
  t171 = concat(0x0, ((v9370 == 1) ? 0x1 : 0x0))
  t172 = (v9389 ^ v9387)
  t173 = (v9391 * v9387)
  t174 = (v9402 >> 0x3c)
  t175 = (v9411 >> 0x20)
  t176 = zext<?>(v9422)
  t177 = (v9415 >> (zext<64>(extract<7:0>(v9404)) & 0x3f))
  t178 = zext<?>(v9433)
  t179 = zext<?>(v9436)
  t180 = (v9425 ^ v9398)
  t181 = (v9457 * v9387)
  t182 = (v9464 ^ v9104)
  t183 = (v9486 - v9234)
  t184 = (v9488 - v9253)
  t185 = (v9517 + v9509)
  t186 = (v9519 * v9444)
  t187 = concat(extract<63:8>(v9444), 0x0)
  t188 = zext<?>(v9751)
  t189 = concat(extract<63:8>(v9752), 0x0)
  t190 = (v9761 + v9745)
  t191 = (v9763 + v9496)
  t192 = (v9779 - v9771)
  t193 = (v9997 - v9745)
  t194 = (v10021 + v10013)
  t195 = (v9771 + v7810)
  t196 = (v10047 + v10039)
  t197 = (v10119 * v10178)
  t198 = (v10208 - v10084)
  t199 = (v10218 + v10210)
  t200 = (v10220 * v10178)
  t201 = (v10230 + v10238)
  t202 = (v10257 | v9266)
  t203 = concat(0x7b567b3d614329, ((v10264 == 0) ? 0x1 : 0x0))
  t204 = concat(0x7b567b3d614329, (((v10264 == 0) ? 0x1 : 0x0) & 0x5a))
  t205 = zext<?>(v10283)
  t206 = (v10295 * v10286)
  t207 = (v10299 + v7346)
  t208 = (v10372 * v10178)
  t209 = (v10633 * v6845)
  t210 = (v10635 * v10286)
  t211 = (v10639 + v7024)
  t212 = (v10653 * v10178)
  t213 = (v10941 + v9468)
  t214 = (v10949 - v10969)
  t215 = (v10989 + v10981)
  t216 = (v10991 * v10999)
  t217 = (v11001 + v10973)
  t218 = (v10911 - v11005)
  t219 = (v11319 * v10999)
  t220 = (v11309 - v11327)
  t221 = (v11339 + v11331)
  t222 = (v11359 + v11353)
  t223 = (v11395 + v11327)
  t224 = (v11427 + v11419)
  t225 = (v11429 + v10784)
  t226 = (v11613 * v11611)
  t227 = (v11619 >> 0x20)
  t228 = (v11628 >> 0x3c)
  t229 = (v11621 >> (zext<64>(extract<7:0>(v11630)) & 0x3f))
  t230 = (v11637 ^ v11615)
  t231 = (v11646 * v11611)
  t232 = (v11653 ^ v11607)
  t233 = (v11609 << 0x30)
  t234 = (v11664 | v11503)
  t235 = (v11678 * v11657)
  t236 = -(v11680)
  t237 = (v11696 * v11657)
  t238 = (v11702 ^ v11607)
  t239 = (v11704 ^ v11698)
  t240 = (v11718 * v11657)
  t241 = (v11724 - v11720)
  t242 = (v11790 * v11788)
  t243 = (v11796 >> 0x20)
  t244 = (v11805 >> 0x3c)
  t245 = (v11798 >> (zext<64>(extract<7:0>(v11807)) & 0x3f))
  t246 = (v11814 ^ v11792)
  t247 = (v11821 * v11788)
  t248 = (v11828 ^ v11786)
  t249 = (v11839 * v11832)
  t250 = (v11845 ^ v11841)
  t251 = (v11854 * v11832)
  t252 = (v11860 ^ v11856)
  t253 = (v11869 * v11832)
  t254 = (v11875 ^ v11871)
  t255 = (v11894 * v11784)
  t256 = extract<127:64>((zext<?>(v11894) * zext<?>(v11784)))
  t257 = extract<63:0>(bvudiv(concat(v11897, v11896), 0x0))
  t258 = extract<63:0>(bvurem(concat(v11897, v11896), 0x0))
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2403)
  t323 = extract<55:48>(v2403)
  t324 = extract<47:40>(v2403)
  t325 = extract<39:32>(v2403)
  t326 = extract<31:24>(v2403)
  t327 = extract<23:16>(v2403)
  t328 = extract<15:8>(v2403)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<31:0>(v4191)
  t344 = extract<31:0>(v4264)
  t345 = extract<31:0>(v4336)
  t346 = extract<31:0>(v4453)
  t347 = (v4499 - v4506)
  t348 = extract<31:0>(v4544)
  t349 = extract<31:0>(v4685)
  t350 = extract<31:0>(v4741)
  t351 = extract<31:0>(v4815)
  t352 = extract<31:0>(v4885)
  t353 = ((v5007 == 1) ? 0x1 : 0x0)
  t354 = zext<?>(v5304)
  t355 = extract<63:56>(v5792)
  t356 = extract<55:48>(v5792)
  t357 = extract<47:40>(v5792)
  t358 = extract<39:32>(v5792)
  t359 = extract<31:24>(v5792)
  t360 = extract<23:16>(v5792)
  t361 = extract<15:8>(v5792)
  t362 = extract<63:56>(v5639)
  t363 = extract<55:48>(v5639)
  t364 = extract<47:40>(v5639)
  t365 = extract<39:32>(v5639)
  t366 = extract<31:24>(v5639)
  t367 = extract<23:16>(v5639)
  t368 = extract<15:8>(v5639)
  t369 = extract<63:56>(v5761)
  t370 = extract<55:48>(v5761)
  t371 = extract<47:40>(v5761)
  t372 = extract<39:32>(v5761)
  t373 = extract<31:24>(v5761)
  t374 = extract<23:16>(v5761)
  t375 = extract<15:8>(v5761)
  t376 = extract<63:56>(v6143)
  t377 = extract<55:48>(v6143)
  t378 = extract<47:40>(v6143)
  t379 = extract<39:32>(v6143)
  t380 = extract<31:24>(v6143)
  t381 = extract<23:16>(v6143)
  t382 = extract<15:8>(v6143)
  t383 = extract<63:56>(v6816)
  t384 = extract<55:48>(v6816)
  t385 = extract<47:40>(v6816)
  t386 = extract<39:32>(v6816)
  t387 = extract<31:24>(v6816)
  t388 = extract<23:16>(v6816)
  t389 = extract<15:8>(v6816)
  t390 = extract<63:56>(v6845)
  t391 = extract<55:48>(v6845)
  t392 = extract<47:40>(v6845)
  t393 = extract<39:32>(v6845)
  t394 = extract<31:24>(v6845)
  t395 = extract<23:16>(v6845)
  t396 = extract<15:8>(v6845)
  t397 = (v6873 - v6864)
  t398 = extract<31:0>(v6882)
  t399 = (v6897 + zext<?>(v6891))
  t400 = extract<63:56>(v7024)
  t401 = extract<55:48>(v7024)
  t402 = extract<47:40>(v7024)
  t403 = extract<39:32>(v7024)
  t404 = extract<31:24>(v7024)
  t405 = extract<23:16>(v7024)
  t406 = extract<15:8>(v7024)
  t407 = (v7056 - 0x14)
  t408 = (extract<31:0>(v7041) + zext<?>(v7065))
  t409 = (v7127 - 0x38)
  t410 = (extract<31:0>(v6882) + zext<?>(v7136))
  t411 = extract<63:56>(v7823)
  t412 = extract<55:48>(v7823)
  t413 = extract<47:40>(v7823)
  t414 = extract<39:32>(v7823)
  t415 = extract<31:24>(v7823)
  t416 = extract<23:16>(v7823)
  t417 = extract<15:8>(v7823)
  t418 = extract<63:56>(v7836)
  t419 = extract<55:48>(v7836)
  t420 = extract<47:40>(v7836)
  t421 = extract<39:32>(v7836)
  t422 = extract<31:24>(v7836)
  t423 = extract<23:16>(v7836)
  t424 = extract<15:8>(v7836)
  t425 = extract<63:56>(v7849)
  t426 = extract<55:48>(v7849)
  t427 = extract<47:40>(v7849)
  t428 = extract<39:32>(v7849)
  t429 = extract<31:24>(v7849)
  t430 = extract<23:16>(v7849)
  t431 = extract<15:8>(v7849)
  t432 = extract<63:56>(v7875)
  t433 = extract<55:48>(v7875)
  t434 = extract<47:40>(v7875)
  t435 = extract<39:32>(v7875)
  t436 = extract<31:24>(v7875)
  t437 = extract<23:16>(v7875)
  t438 = extract<15:8>(v7875)
  t439 = extract<31:0>(v8986)
  t440 = extract<31:0>(v9058)
  t441 = extract<31:0>(v9132)
  t442 = extract<63:56>(v9266)
  t443 = extract<55:48>(v9266)
  t444 = extract<47:40>(v9266)
  t445 = extract<39:32>(v9266)
  t446 = extract<31:24>(v9266)
  t447 = extract<23:16>(v9266)
  t448 = extract<15:8>(v9266)
  t449 = extract<31:0>(v9303)
  t450 = extract<63:56>(v9365)
  t451 = extract<55:48>(v9365)
  t452 = extract<47:40>(v9365)
  t453 = extract<39:32>(v9365)
  t454 = extract<31:24>(v9365)
  t455 = extract<23:16>(v9365)
  t456 = extract<15:8>(v9365)
  t457 = extract<31:0>(v9404)
  t458 = (((v9271 == 1) ? 0x1 : 0x0) & 0x1)
  t459 = zext<?>(v9432)
  t460 = (extract<31:0>(v9385) & v9433)
  t461 = extract<63:56>(v9437)
  t462 = extract<55:48>(v9437)
  t463 = extract<47:40>(v9437)
  t464 = extract<39:32>(v9437)
  t465 = extract<31:24>(v9436)
  t466 = extract<23:16>(v9436)
  t467 = extract<15:8>(v9436)
  t468 = extract<63:56>(v9468)
  t469 = extract<55:48>(v9468)
  t470 = extract<47:40>(v9468)
  t471 = extract<39:32>(v9468)
  t472 = extract<31:24>(v9468)
  t473 = extract<23:16>(v9468)
  t474 = extract<15:8>(v9468)
  t475 = extract<31:0>(v9749)
  t476 = extract<63:56>(v10061)
  t477 = extract<55:48>(v10061)
  t478 = extract<47:40>(v10061)
  t479 = extract<39:32>(v10061)
  t480 = extract<31:24>(v10061)
  t481 = extract<23:16>(v10061)
  t482 = extract<15:8>(v10061)
  t483 = extract<63:56>(v10189)
  t484 = extract<55:48>(v10189)
  t485 = extract<47:40>(v10189)
  t486 = extract<39:32>(v10189)
  t487 = extract<31:24>(v10189)
  t488 = extract<23:16>(v10189)
  t489 = extract<15:8>(v10189)
  t490 = (((v10264 == 0) ? 0x1 : 0x0) & 0x5a)
  t491 = zext<?>(v10282)
  t492 = extract<63:56>(v10384)
  t493 = extract<55:48>(v10384)
  t494 = extract<47:40>(v10384)
  t495 = extract<39:32>(v10384)
  t496 = extract<31:24>(v10384)
  t497 = extract<23:16>(v10384)
  t498 = extract<15:8>(v10384)
  t499 = extract<63:56>(v10784)
  t500 = extract<55:48>(v10784)
  t501 = extract<47:40>(v10784)
  t502 = extract<39:32>(v10784)
  t503 = extract<31:24>(v10784)
  t504 = extract<23:16>(v10784)
  t505 = extract<15:8>(v10784)
  t506 = extract<63:56>(v10797)
  t507 = extract<55:48>(v10797)
  t508 = extract<47:40>(v10797)
  t509 = extract<39:32>(v10797)
  t510 = extract<31:24>(v10797)
  t511 = extract<23:16>(v10797)
  t512 = extract<15:8>(v10797)
  t513 = extract<63:56>(v10242)
  t514 = extract<55:48>(v10242)
  t515 = extract<47:40>(v10242)
  t516 = extract<39:32>(v10242)
  t517 = extract<31:24>(v10242)
  t518 = extract<23:16>(v10242)
  t519 = extract<15:8>(v10242)
  t520 = extract<63:56>(v10303)
  t521 = extract<55:48>(v10303)
  t522 = extract<47:40>(v10303)
  t523 = extract<39:32>(v10303)
  t524 = extract<31:24>(v10303)
  t525 = extract<23:16>(v10303)
  t526 = extract<15:8>(v10303)
  t527 = extract<63:56>(v10832)
  t528 = extract<55:48>(v10832)
  t529 = extract<47:40>(v10832)
  t530 = extract<39:32>(v10832)
  t531 = extract<31:24>(v10832)
  t532 = extract<23:16>(v10832)
  t533 = extract<15:8>(v10832)
  t534 = extract<63:56>(v10643)
  t535 = extract<55:48>(v10643)
  t536 = extract<47:40>(v10643)
  t537 = extract<39:32>(v10643)
  t538 = extract<31:24>(v10643)
  t539 = extract<23:16>(v10643)
  t540 = extract<15:8>(v10643)
  t541 = extract<63:56>(v10665)
  t542 = extract<55:48>(v10665)
  t543 = extract<47:40>(v10665)
  t544 = extract<39:32>(v10665)
  t545 = extract<31:24>(v10665)
  t546 = extract<23:16>(v10665)
  t547 = extract<15:8>(v10665)
  t548 = extract<63:56>(v11027)
  t549 = extract<55:48>(v11027)
  t550 = extract<47:40>(v11027)
  t551 = extract<39:32>(v11027)
  t552 = extract<31:24>(v11027)
  t553 = extract<23:16>(v11027)
  t554 = extract<15:8>(v11027)
  t555 = extract<63:56>(v11485)
  t556 = extract<55:48>(v11485)
  t557 = extract<47:40>(v11485)
  t558 = extract<39:32>(v11485)
  t559 = extract<31:24>(v11485)
  t560 = extract<23:16>(v11485)
  t561 = extract<15:8>(v11485)
  t562 = extract<63:56>(v11493)
  t563 = extract<55:48>(v11493)
  t564 = extract<47:40>(v11493)
  t565 = extract<39:32>(v11493)
  t566 = extract<31:24>(v11493)
  t567 = extract<23:16>(v11493)
  t568 = extract<15:8>(v11493)
  t569 = extract<63:56>(v11525)
  t570 = extract<55:48>(v11525)
  t571 = extract<47:40>(v11525)
  t572 = extract<39:32>(v11525)
  t573 = extract<31:24>(v11525)
  t574 = extract<23:16>(v11525)
  t575 = extract<15:8>(v11525)
  t576 = extract<63:56>(v11523)
  t577 = extract<55:48>(v11523)
  t578 = extract<47:40>(v11523)
  t579 = extract<39:32>(v11523)
  t580 = extract<31:24>(v11523)
  t581 = extract<23:16>(v11523)
  t582 = extract<15:8>(v11523)
  t583 = extract<63:56>(v11607)
  t584 = extract<55:48>(v11607)
  t585 = extract<47:40>(v11607)
  t586 = extract<39:32>(v11607)
  t587 = extract<31:24>(v11607)
  t588 = extract<23:16>(v11607)
  t589 = extract<15:8>(v11607)
  t590 = extract<63:56>(v11644)
  t591 = extract<55:48>(v11644)
  t592 = extract<47:40>(v11644)
  t593 = extract<39:32>(v11644)
  t594 = extract<31:24>(v11644)
  t595 = extract<23:16>(v11644)
  t596 = extract<15:8>(v11644)
  t597 = extract<63:56>(v11657)
  t598 = extract<55:48>(v11657)
  t599 = extract<47:40>(v11657)
  t600 = extract<39:32>(v11657)
  t601 = extract<31:24>(v11657)
  t602 = extract<23:16>(v11657)
  t603 = extract<15:8>(v11657)
  t604 = (v11862 & v11847)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422a1597: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415a8ef9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1415a8f01: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2755;

    // 0x1415a8f09: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x1415a8f1b: mov rsi, rax
    rsi = v2840;

    // 0x1415a8f1e: mov rbx, rax
    rbx = v2840;

    // 0x1415a8f21: xor rsi, rdi
    rsi = v2846;

    // 0x1415a8f28: mov rdx, rsi
    rdx = v2859;

    // 0x1415a8f36: mov r8, rsi
    r8 = v2859;

    // 0x1415a8f40: shr r8, cl
    r8 = v2893;

    // 0x1415a8f50: mov r11, rbx
    r11 = v2850;

    // 0x1415a8f53: mov r14, rbx
    r14 = v2850;

    // 0x1415a8f56: xor r11, r10
    r11 = v2916;

    // 0x1415a8f5d: mov rdx, r11
    rdx = v2929;

    // 0x1415a8f64: mov rsi, r11
    rsi = v2929;

    // 0x1415a8f93: xor rbx, r11
    rbx = v2986;

    // 0x1415a8f9a: mov rdx, rbx
    rdx = v2995;

    // 0x1415a8fa1: mov r10, rbx
    r10 = v2995;

    // 0x1415a8fcf: mov rbx, r14
    rbx = v2920;

    // 0x1415a8fd2: mov r13, r14
    r13 = v2920;

    // 0x1415a8fda: xor rbx, r11
    rbx = v3056;

    // 0x1415a8fe1: mov rdx, rbx
    rdx = v3080;

    // 0x1415a8fe8: mov r14, rbx
    r14 = v3080;

    // 0x1415a9021: mov r10, r13
    r10 = v3060;

    // 0x1415a9024: xor r10, r8
    r10 = v3163;

    // 0x1415a902b: mov rdx, r10
    rdx = v3174;

    // 0x1415a9032: mov r11, r10
    r11 = v3174;

    // 0x1415a90a0: mov r11, r9
    r11 = v2842;

    // 0x1415a90aa: mov rdx, r11
    rdx = v3321;

    // 0x1415a90b4: mov rsi, r15
    rsi = v2844;

    // 0x1415a90c0: mov r10, r11
    r10 = v3321;

    // 0x1415a90de: mov rbx, r9
    rbx = v2842;

    // 0x1415a90e8: mov rdx, rbx
    rdx = v3406;

    // 0x1415a90ef: mov r8, rbx
    r8 = v3406;

    // 0x1415a9113: mov r14, rcx
    r14 = v3459;

    // 0x1415a9128: mov r11, r9
    r11 = v2842;

    // 0x1415a9132: mov rdx, r11
    rdx = v3490;

    // 0x1415a9139: mov rbx, r11
    rbx = v3490;

    // 0x1415a915d: mov r15, rcx
    r15 = v3543;

    // 0x1415a9172: mov r11, r9
    r11 = v2842;

    // 0x1415a917c: mov rdx, r11
    rdx = v3574;

    // 0x1415a9183: mov rbx, r11
    rbx = v3574;

    // 0x1415a91c2: sub r10, r12
    r10 = v3665;

    // 0x1415a91c9: mov rcx, r15
    rcx = v3550;

    // 0x1415a91df: mov r15, r9
    r15 = v2842;

    // 0x1415a91e9: mov rdx, r15
    rdx = v3708;

    // 0x1415a91f0: mov r14, r15
    r14 = v3708;

    // 0x1415a920e: mov r13, r9
    r13 = v2842;

    // 0x1415a9218: mov rdx, r13
    rdx = v3763;

    // 0x1415a921f: mov r11, r13
    r11 = v3763;

    // 0x1415a9252: mov r15, r9
    r15 = v2842;

    // 0x1415a925c: mov rdx, r15
    rdx = v3845;

    // 0x1415a9263: mov r13, r15
    r13 = v3845;

    // 0x1415a926d: shr r13, cl
    r13 = v3862;

    // 0x1415a9296: mov r15, r9
    r15 = v2842;

    // 0x1415a92a0: mov rdx, r15
    rdx = v3927;

    // 0x1415a92a7: mov r13, r15
    r13 = v3927;

    // 0x1415a92e7: mov r14, r9
    r14 = v2842;

    // 0x1415a92f1: mov rdx, r14
    rdx = v4032;

    // 0x1415a92f8: mov r15, r14
    r15 = v4032;

    // 0x1415a930b: mov rcx, rax
    rcx = v4067;

    // 0x1415a9325: add r10, r12
    r10 = v3257;

    // 0x1415a9328: mov rax, r15
    rax = v4098;

    // 0x1415a932b: sub rax, r10
    rax = v4124;

    // 0x1415a9349: mov rbp, qword ptr [rsp + 0x20]
    rbp = v2844;

    // 0x1415a9354: add r8, r10
    r8 = v4116;

    // 0x1415a9357: mov rax, qword ptr [rsp + 0x30]
    rax = v2673;

    // 0x1415a935c: mov rdi, qword ptr [rax + 0x88]
    rdi = v2058;

    // 0x1415a936d: mov r11, rdi
    r11 = v4172;

    // 0x1415a9370: xor r11, rsi
    r11 = t1;

    // 0x1415a9373: imul r11, rsi
    r11 = t2;

    // 0x1415a9377: mov rdx, r11
    rdx = v4185;

    // 0x1415a937a: shr rdx, 0x3c
    rdx = t3;

    // 0x1415a9384: mov r10, r11
    r10 = v4185;

    // 0x1415a9389: shr r10, cl
    r10 = t4;

    // 0x1415a938c: mov ecx, edx
    rcx = t5;

    // 0x1415a938e: shr r10, cl
    r10 = t6;

    // 0x1415a9391: xor r10, r11
    r10 = t7;

    // 0x1415a9394: imul r10, rsi
    r10 = t8;

    // 0x1415a93a2: mov r14, rdi
    r14 = v4172;

    // 0x1415a93a5: xor r14, r11
    r14 = t9;

    // 0x1415a93a8: imul r14, r11
    r14 = t10;

    // 0x1415a93ac: mov rdx, r14
    rdx = v4258;

    // 0x1415a93af: shr rdx, 0x3c
    rdx = t11;

    // 0x1415a93b3: mov rsi, r14
    rsi = v4258;

    // 0x1415a93b8: shr rsi, cl
    rsi = t12;

    // 0x1415a93bb: mov ecx, edx
    rcx = t13;

    // 0x1415a93bd: shr rsi, cl
    rsi = t14;

    // 0x1415a93c0: xor rsi, r14
    rsi = t15;

    // 0x1415a93c3: imul rsi, r11
    rsi = t16;

    // 0x1415a93c7: xor r10, rsi
    r10 = t17;

    // 0x1415a93d4: xor r11, r10
    r11 = t18;

    // 0x1415a93e1: mov r14, rdi
    r14 = v4172;

    // 0x1415a93e4: xor r14, r10
    r14 = t19;

    // 0x1415a93e7: imul r14, r10
    r14 = t20;

    // 0x1415a93eb: mov rdx, r14
    rdx = v4330;

    // 0x1415a93ee: shr rdx, 0x3c
    rdx = t21;

    // 0x1415a93f2: mov r15, r14
    r15 = v4330;

    // 0x1415a93f7: shr r15, cl
    r15 = t22;

    // 0x1415a93fa: mov ecx, edx
    rcx = t23;

    // 0x1415a93fc: shr r15, cl
    r15 = t24;

    // 0x1415a93ff: xor r15, r14
    r15 = t25;

    // 0x1415a9402: imul r15, r10
    r15 = t26;

    // 0x1415a9406: xor r15, rsi
    r15 = t27;

    // 0x1415a9413: xor rcx, r15
    rcx = t28;

    // 0x1415a9424: sub r12, r8
    r12 = v4400;

    // 0x1415a9433: or rcx, r11
    rcx = t29;

    // 0x1415a9436: sete r10b
    r10 = t30;

    // 0x1415a9444: mov r14, rdi
    r14 = v4172;

    // 0x1415a9447: xor r14, r11
    r14 = t31;

    // 0x1415a944a: imul r14, r11
    r14 = t32;

    // 0x1415a944e: mov rdx, r14
    rdx = v4447;

    // 0x1415a9451: shr rdx, 0x3c
    rdx = t33;

    // 0x1415a9455: mov r13, r14
    r13 = v4447;

    // 0x1415a945a: shr r13, cl
    r13 = t34;

    // 0x1415a945d: mov ecx, edx
    rcx = t35;

    // 0x1415a945f: shr r13, cl
    r13 = t36;

    // 0x1415a9462: xor r13, r14
    r13 = t37;

    // 0x1415a9465: imul r13, r11
    r13 = t38;

    // 0x1415a946c: xor r13, rsi
    r13 = t39;

    // 0x1415a947e: sete dl
    rdx = t40;

    // 0x1415a9481: mov r15, rdx
    r15 = v4523;

    // 0x1415a948e: mov rbx, rdi
    rbx = v4172;

    // 0x1415a9491: xor rbx, r11
    rbx = t41;

    // 0x1415a9494: imul rbx, r11
    rbx = t42;

    // 0x1415a9498: mov rdx, rbx
    rdx = v4538;

    // 0x1415a949b: shr rdx, 0x3c
    rdx = t43;

    // 0x1415a949f: mov r14, rbx
    r14 = v4538;

    // 0x1415a94a4: shr r14, cl
    r14 = t44;

    // 0x1415a94a7: mov ecx, edx
    rcx = t45;

    // 0x1415a94a9: shr r14, cl
    r14 = t46;

    // 0x1415a94b0: mov rcx, r15
    rcx = v4525;

    // 0x1415a94ba: xor r14, rbx
    r14 = t47;

    // 0x1415a94bd: imul r14, r11
    r14 = t48;

    // 0x1415a94c1: xor r14, rsi
    r14 = t49;

    // 0x1415a94c4: sub r14, r8
    r14 = v4605;

    // 0x1415a94c7: sub r14, r12
    r14 = v4612;

    // 0x1415a94d4: add r15, r14
    r15 = t50;

    // 0x1415a94fa: mov rdx, rdi
    rdx = v4172;

    // 0x1415a94fd: xor rdx, r14
    rdx = t51;

    // 0x1415a9500: imul rdx, r14
    rdx = t52;

    // 0x1415a9504: mov r10, rdx
    r10 = v4679;

    // 0x1415a9507: shr r10, 0x3c
    r10 = t53;

    // 0x1415a950d: mov rsi, rbp
    rsi = v4150;

    // 0x1415a9512: mov r11, rdx
    r11 = v4679;

    // 0x1415a9517: shr r11, cl
    r11 = t54;

    // 0x1415a951a: mov ecx, r10d
    rcx = t55;

    // 0x1415a951d: shr r11, cl
    r11 = t56;

    // 0x1415a952a: mov rbx, rdi
    rbx = v4172;

    // 0x1415a952d: xor rbx, r13
    rbx = t57;

    // 0x1415a9530: imul rbx, r13
    rbx = t58;

    // 0x1415a9534: mov rbp, rbx
    rbp = v4735;

    // 0x1415a9537: shr rbp, 0x3c
    rbp = t59;

    // 0x1415a953b: mov r10, rbx
    r10 = v4735;

    // 0x1415a9540: shr r10, cl
    r10 = t60;

    // 0x1415a9543: mov ecx, ebp
    rcx = t61;

    // 0x1415a9545: shr r10, cl
    r10 = t62;

    // 0x1415a9548: xor r11, rdx
    r11 = t63;

    // 0x1415a954b: imul r11, r14
    r11 = t64;

    // 0x1415a954f: xor r10, rbx
    r10 = t65;

    // 0x1415a9552: imul r10, r13
    r10 = t66;

    // 0x1415a9556: xor r11, r10
    r11 = t67;

    // 0x1415a9563: mov r13, rdi
    r13 = v4172;

    // 0x1415a9566: xor r13, rbx
    r13 = t68;

    // 0x1415a9569: imul r13, rbx
    r13 = t69;

    // 0x1415a956d: mov rdx, r13
    rdx = v4809;

    // 0x1415a9570: shr rdx, 0x3c
    rdx = t70;

    // 0x1415a9574: mov r14, r13
    r14 = v4809;

    // 0x1415a9579: shr r14, cl
    r14 = t71;

    // 0x1415a957c: mov ecx, edx
    rcx = t72;

    // 0x1415a957e: shr r14, cl
    r14 = t73;

    // 0x1415a958b: xor rbp, r11
    rbp = t74;

    // 0x1415a958e: xor r14, r13
    r14 = t75;

    // 0x1415a9591: imul r14, rbx
    r14 = t76;

    // 0x1415a9595: xor r14, r10
    r14 = t77;

    // 0x1415a95a2: xor rdi, r11
    rdi = t78;

    // 0x1415a95a5: imul rdi, r11
    rdi = t79;

    // 0x1415a95a9: mov rdx, rdi
    rdx = v4879;

    // 0x1415a95ac: shr rdx, 0x3c
    rdx = t80;

    // 0x1415a95b0: mov rbx, rdi
    rbx = v4879;

    // 0x1415a95b5: shr rbx, cl
    rbx = t81;

    // 0x1415a95b8: mov ecx, edx
    rcx = t82;

    // 0x1415a95ba: shr rbx, cl
    rbx = t83;

    // 0x1415a95c7: xor rcx, r14
    rcx = t84;

    // 0x1415a95ca: or rcx, rbp
    rcx = t85;

    // 0x1415a95cd: xor rbx, rdi
    rbx = t86;

    // 0x1415a95d0: imul rbx, r11
    rbx = t87;

    // 0x1415a95d4: xor rbx, r10
    rbx = t88;

    // 0x1415a95e1: xor rdx, rbx
    rdx = t89;

    // 0x1415a95f6: add r10, r8
    r10 = v4162;

    // 0x1415a9603: sub r11, r10
    r11 = v4988;

    // 0x1415a960a: or rdx, rcx
    rdx = t90;

    // 0x1415a961c: mov rdx, r9
    rdx = v2842;

    // 0x1415a9626: mov rdi, rdx
    rdi = v5024;

    // 0x1415a962d: mov r14, rdx
    r14 = v5024;

    // 0x1415a9644: mov r13, r9
    r13 = v2842;

    // 0x1415a964e: mov rbx, r13
    rbx = v5068;

    // 0x1415a9655: mov rdi, r13
    rdi = v5068;

    // 0x1415a967d: mov rbx, r9
    rbx = v2842;

    // 0x1415a9687: mov rdx, rbx
    rdx = v5141;

    // 0x1415a968e: mov r13, rbx
    r13 = v5141;

    // 0x1415a96cc: mov rbx, r9
    rbx = v2842;

    // 0x1415a96d6: mov rdx, rbx
    rdx = v5228;

    // 0x1415a96dd: mov r13, rbx
    r13 = v5228;

    // 0x1415a9707: or cl, byte ptr [rsp + 0x18]
    rcx = t91;

    // 0x1415a970b: movzx ecx, cl
    rcx = t92;

    // 0x1415a9711: mov r13, rcx
    r13 = v5308;

    // 0x1415a9725: mov rdx, r9
    rdx = v5326;

    // 0x1415a972c: mov rdi, r9
    rdi = v5326;

    // 0x1415a9748: mov rax, rdi
    rax = v5370;

    // 0x1415a974b: sub rax, r8
    rax = v5388;

    // 0x1415a974e: sub rax, r12
    rax = v5390;

    // 0x1415a9751: sub rax, r15
    rax = v5398;

    // 0x1415a9754: sub rax, r11
    rax = v5406;

    // 0x1415a9764: mov r9, qword ptr [rsp + 0x30]
    r9 = v2673;

    // 0x1415a9769: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1415a9771: add r10, rax
    r10 = v5434;

    // 0x1415a9774: add r10, r11
    r10 = v5447;

    // 0x1415a9788: add rax, rdx
    rax = v5465;

    // 0x1415a978f: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4576;

    // 0x1415a9794: or rdi, qword ptr [rsp + 0x60]
    rdi = v4410;

    // 0x1415a97a3: mov rcx, qword ptr [rsp + 0x20]
    rcx = v2844;

    // 0x1415a97ab: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x1415a97af: sub rdx, rax
    rdx = t93;

    // 0x1415a97bc: add rsi, rdx
    rsi = t94;

    // 0x1415a97ce: mov r10, rcx
    r10 = v5507;

    // 0x1415a97d9: mov rcx, qword ptr [rsp + 0x38]
    rcx = v3278;

    // 0x1415a97de: or rcx, rdi
    rcx = v5561;

    // 0x1415a97eb: mov rdx, qword ptr [rsp + 0x28]
    rdx = v4965;

    // 0x1415a97f0: or rax, rdx
    rax = v5592;

    // 0x1415a97f8: or rax, r13
    rax = v5315;

    // 0x1415a97fb: or rax, rcx
    rax = v5563;

    // 0x1415a97fe: mov rcx, qword ptr [rsp + 0x40]
    rcx = v4067;

    // 0x1415a9803: or rax, rcx
    rax = v5619;

    // 0x1415a9806: imul rsi, rax
    rsi = v5528;

    // 0x1415a980a: add rbx, rsi
    rbx = t95;

    // 0x1415a980d: or rdx, qword ptr [rsp + 0x48]
    rdx = v3616;

    // 0x1415a9812: mov rbp, qword ptr [rsp + 0x98]
    rbp = v3239;

    // 0x1415a981a: or rdx, rbp
    rdx = v5654;

    // 0x1415a981d: or rdx, rdi
    rdx = v5498;

    // 0x1415a9820: mov rsi, r13
    rsi = v5315;

    // 0x1415a9823: or rsi, rcx
    rsi = v5626;

    // 0x1415a9826: or rsi, rdx
    rsi = v5663;

    // 0x1415a9841: add r14, rdx
    r14 = v5692;

    // 0x1415a9851: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x1415a9858: sub rdx, r8
    rdx = t96;

    // 0x1415a9865: add r10, rdx
    r10 = t97;

    // 0x1415a9868: mov rdx, qword ptr [r9 + 8]
    rdx = v2048;

    // 0x1415a986c: mov rdi, qword ptr [r9 + 0x198]
    rdi = v2729;

    // 0x1415a9873: sub rdx, rdi
    rdx = t98;

    // 0x1415a9876: imul rdx, rax
    rdx = v5735;

    // 0x1415a987a: imul r10, rax
    r10 = v5723;

    // 0x1415a988b: add rcx, r10
    rcx = t99;

    // 0x1415a988e: mov r8, qword ptr [r9 + 0x1a0]
    r8 = v2742;

    // 0x1415a98b1: mov rax, qword ptr [rsp + 0x80]
    rax = v3647;

    // 0x1415a98c1: add rdx, rdi
    rdx = t100;

    // 0x1415a98c4: mov r8, qword ptr [r9 + 0xa8]
    r8 = v2315;

    // 0x1415a98cf: mov rsi, qword ptr [rsp + 8]
    rsi = v2920;

    // 0x1415a98d4: add rsi, r15
    rsi = v5779;

    // 0x1415a98e6: mov rax, qword ptr [rsp + 0x68]
    rax = v3980;

    // 0x1415a98f8: mov rax, r9
    rax = v5432;

    // 0x1415a98fb: mov r9, qword ptr [r9 + 0xc0]
    r9 = v2390;

    // 0x1415a9907: mov r10, qword ptr [rax + 0x120]
    r10 = v2057;

    // 0x1415a990e: mov r9, qword ptr [rsp]
    r9 = v5477;

    // 0x1415a9937: imul r13, rsi
    r13 = v5808;

    // 0x1415a9941: mov rbx, qword ptr [rsp + 0x28]
    rbx = v4965;

    // 0x1415a994a: add r15, r13
    r15 = v5945;

    // 0x1415a9953: mov rcx, qword ptr [rsp + 0x50]
    rcx = v5315;

    // 0x1415a995c: add r15, r11
    r15 = v5979;

    // 0x1415a9966: mov rsi, rax
    rsi = v5855;

    // 0x1415a9977: imul r11, r10
    r11 = t101;

    // 0x1415a997b: mov rdx, rbp
    rdx = v5654;

    // 0x1415a997e: mov r15, qword ptr [rsp + 0x48]
    r15 = v3616;

    // 0x1415a9983: or rdx, r15
    rdx = v6032;

    // 0x1415a9986: mov r13, qword ptr [rsp + 0x40]
    r13 = v4067;

    // 0x1415a998b: or rdx, r13
    rdx = v6041;

    // 0x1415a999c: mov rax, rdx
    rax = v6050;

    // 0x1415a99a3: add rax, r11
    rax = v6026;

    // 0x1415a99ae: imul r9, r10
    r9 = t102;

    // 0x1415a99b2: imul r10, r14
    r10 = t103;

    // 0x1415a99b6: add r9, rdi
    r9 = t104;

    // 0x1415a99b9: add r9, rdx
    r9 = v6084;

    // 0x1415a99bc: add r10, rdx
    r10 = v6080;

    // 0x1415a99c5: add rax, r9
    rax = v6062;

    // 0x1415a99c8: sub r10, r9
    r10 = v6100;

    // 0x1415a99cb: mov rdx, rcx
    rdx = v5995;

    // 0x1415a99ce: mov r12, rcx
    r12 = v5995;

    // 0x1415a99d1: or rdx, rbx
    rdx = v5965;

    // 0x1415a99d8: add r10, rax
    r10 = v6112;

    // 0x1415a99db: mov rcx, rsi
    rcx = v6020;

    // 0x1415a99fc: mov r14, qword ptr [rsp + 0x20]
    r14 = v2844;

    // 0x1415a9a11: mov rdx, rdi
    rdx = v5733;

    // 0x1415a9a2f: sub rax, r9
    rax = v6217;

    // 0x1415a9a32: mov r10, r13
    r10 = v6041;

    // 0x1415a9a54: add r9, r10
    r9 = v6229;

    // 0x1415a9a57: sub r8, r9
    r8 = v6206;

    // 0x1415a9a61: sub rax, rdx
    rax = v6219;

    // 0x1415a9a64: sub rax, r10
    rax = v6301;

    // 0x1415a9a67: add rdx, r9
    rdx = v6273;

    // 0x1415a9a74: add rsi, rdx
    rsi = v6325;

    // 0x1415a9a7b: mov rdi, r12
    rdi = v6130;

    // 0x1415a9a7e: add rsi, rax
    rsi = v6327;

    // 0x1415a9a9f: mov rcx, qword ptr [rsp + 8]
    rcx = v5857;

    // 0x1415a9aaa: mov rdx, qword ptr [rsp + 0x58]
    rdx = v5434;

    // 0x1415a9ad1: sub rdx, r9
    rdx = v6389;

    // 0x1415a9af7: mov rbx, rbp
    rbx = v5654;

    // 0x1415a9b08: add r10, rcx
    r10 = v6455;

    // 0x1415a9b19: sub r12, rsi
    r12 = v6469;

    // 0x1415a9b20: sub rcx, r10
    rcx = v6451;

    // 0x1415a9b2d: lea r11, [rcx + r15]
    r11 = v6491;

    // 0x1415a9b39: add rsi, r13
    rsi = v6499;

    // 0x1415a9b3c: sub r8, rsi
    r8 = v6391;

    // 0x1415a9b4c: mov r8, qword ptr [rsp + 0x28]
    r8 = v4965;

    // 0x1415a9b55: sub r12, rbp
    r12 = v6471;

    // 0x1415a9b58: sub r12, r13
    r12 = v6535;

    // 0x1415a9b5b: add rbp, rsi
    rbp = v6503;

    // 0x1415a9b68: add rsi, rbp
    rsi = v6559;

    // 0x1415a9b6f: add rsi, r12
    rsi = v6561;

    // 0x1415a9b72: mov r12, qword ptr [rsp + 0x30]
    r12 = v2673;

    // 0x1415a9b84: sub rdx, rax
    rdx = v6594;

    // 0x1415a9b94: add rax, r9
    rax = v6403;

    // 0x1415a9ba1: add rdx, rax
    rdx = v6628;

    // 0x1415a9ba8: add rdx, rsi
    rdx = v6630;

    // 0x1415a9bc9: sub rcx, r11
    rcx = v6483;

    // 0x1415a9bd6: add rdx, rcx
    rdx = v6686;

    // 0x1415a9bdf: sub rcx, rdx
    rcx = v6678;

    // 0x1415a9bec: add rsi, rcx
    rsi = v6708;

    // 0x1415a9bf3: sub rcx, rsi
    rcx = v6700;

    // 0x1415a9bf6: add rcx, r15
    rcx = v6491;

    // 0x1415a9bfd: add rax, qword ptr [rsp + 8]
    rax = v5857;

    // 0x1415a9c02: add rax, r10
    rax = v6742;

    // 0x1415a9c05: add rax, r11
    rax = v6750;

    // 0x1415a9c08: add rax, rdx
    rax = v6758;

    // 0x1415a9c0b: add rax, rsi
    rax = v6766;

    // 0x1415a9c0e: add rax, rcx
    rax = v6774;

    // 0x1415a9c29: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6821;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6143;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6409;

    // 0x1418a23a5: mov rax, rcx
    rax = v6843;

    // 0x1418a23a8: and rax, r10
    rax = t105;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t106;

    // 0x1418a23af: and rdx, r10
    rdx = t107;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6843;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t108;

    // 0x1418a23bc: mov esi, r13d
    rsi = t109;

    // 0x1418a23bf: adc esi, 0
    rsi = t110;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t111;

    // 0x1418a23c6: or rsi, rdx
    rsi = t112;

    // 0x1418a23d6: seta dl
    rdx = t113;

    // 0x1418a240c: mov rdx, r9
    rdx = v6978;

    // 0x1418a240f: sub rdx, rsi
    rdx = t114;

    // 0x1418a2433: imul rdx, rdi
    rdx = t115;

    // 0x1418a243e: mov r11, rdx
    r11 = v7024;

    // 0x1418a2441: shr r11, 0x25
    r11 = t116;

    // 0x1418a2445: add rdx, 0x14
    rdx = t117;

    // 0x1418a2449: and rdx, r10
    rdx = t118;

    // 0x1418a2450: adc r11d, 0
    r11 = t119;

    // 0x1418a2454: shl r11, 0x25
    r11 = t120;

    // 0x1418a2458: or r11, rdx
    r11 = t121;

    // 0x1418a245b: mov rdx, r9
    rdx = v6978;

    // 0x1418a245e: sub rdx, r11
    rdx = t122;

    // 0x1418a2469: add rcx, 0x38
    rcx = t123;

    // 0x1418a246d: and rcx, r10
    rcx = t124;

    // 0x1418a2474: adc r13d, 0
    r13 = t125;

    // 0x1418a2478: shl r13, 0x25
    r13 = t126;

    // 0x1418a247c: or r13, rcx
    r13 = t127;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6978;

    // 0x1418a249a: mov rdx, rcx
    rdx = v7178;

    // 0x1418a24b4: add r14, r8
    r14 = v7210;

    // 0x1418a24e9: add r8, rdx
    r8 = v7268;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6978;

    // 0x1418a24f6: sub rcx, r13
    rcx = t128;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5802;

    // 0x1418a2525: mov rdx, r8
    rdx = v7346;

    // 0x1418a2574: mov rdi, rax
    rdi = v7465;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6642;

    // 0x1418a258d: mov r12, r14
    r12 = v7475;

    // 0x1418a2597: mov rdx, r12
    rdx = v7499;

    // 0x1418a25a5: mov r15, r12
    r15 = v7499;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7475;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7579;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7579;

    // 0x1418a25fd: mov r8, r14
    r8 = v7475;

    // 0x1418a2607: mov rdx, r8
    rdx = v7645;

    // 0x1418a260e: mov r9, r8
    r9 = v7645;

    // 0x1418a2663: mov rdx, r14
    rdx = v7475;

    // 0x1418a266d: mov r8, rdx
    r8 = v7775;

    // 0x1418a2674: mov r9, rdx
    r9 = v7775;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6581;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5872;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v5792;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v5639;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v5761;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v6001;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6341;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6573;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6990;

    // 0x1418a2714: mov rdx, r14
    rdx = v7975;

    // 0x1418a271b: mov r8, r14
    r8 = v7975;

    // 0x1418a275d: mov rsi, r10
    rsi = v7901;

    // 0x1418a2760: mov r15, r10
    r15 = v7901;

    // 0x1418a276a: mov rdx, r15
    rdx = v8084;

    // 0x1418a2771: mov r10, r15
    r10 = v8084;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7104;

    // 0x1418a2797: mov r8, rsi
    r8 = v8073;

    // 0x1418a279a: mov r12, rsi
    r12 = v8073;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8145;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8145;

    // 0x1418a27d3: mov r8, r12
    r8 = v8136;

    // 0x1418a27dd: mov rdx, r8
    rdx = v8218;

    // 0x1418a27e4: mov r9, r8
    r9 = v8218;

    // 0x1418a27fe: mov r14, rcx
    r14 = v8253;

    // 0x1418a2835: mov r8, r12
    r8 = v8136;

    // 0x1418a283f: mov rdx, r8
    rdx = v8331;

    // 0x1418a2846: mov r9, r8
    r9 = v8331;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7709;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v6858;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7316;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7862;

    // 0x1418a28b9: mov r8, r10
    r8 = v8485;

    // 0x1418a28bc: xor r8, rsi
    r8 = v8483;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8496;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8496;

    // 0x1418a28ef: mov r9, r10
    r9 = v8485;

    // 0x1418a28f2: xor r9, r8
    r9 = v8557;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8568;

    // 0x1418a2900: mov rsi, r9
    rsi = v8568;

    // 0x1418a292e: mov r8, r10
    r8 = v8485;

    // 0x1418a2931: mov r11, r10
    r11 = v8485;

    // 0x1418a2934: xor r8, rdi
    r8 = v8628;

    // 0x1418a293b: mov rdx, r8
    rdx = v8641;

    // 0x1418a2942: mov r10, r8
    r10 = v8641;

    // 0x1418a297c: mov r13, r14
    r13 = v8445;

    // 0x1418a297f: sub rdi, r14
    rdi = v8723;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8727;

    // 0x1418a2997: mov r10, r11
    r10 = v8632;

    // 0x1418a299a: mov r14, r11
    r14 = v8632;

    // 0x1418a299d: xor r10, r9
    r10 = v8748;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8761;

    // 0x1418a29ab: mov r11, r10
    r11 = v8761;

    // 0x1418a29d7: mov r10, rdx
    r10 = v8836;

    // 0x1418a29e7: mov r9, r14
    r9 = v8752;

    // 0x1418a29ea: xor r9, r8
    r9 = v8842;

    // 0x1418a29f1: mov rdx, r9
    rdx = v8853;

    // 0x1418a29f8: mov r11, r9
    r11 = v8853;

    // 0x1418a2a1d: add rdi, r13
    rdi = v8735;

    // 0x1418a2a20: mov rax, r11
    rax = v8915;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8961;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7836;

    // 0x1418a2a48: mov r9, r14
    r9 = v8969;

    // 0x1418a2a4b: xor r9, r8
    r9 = t129;

    // 0x1418a2a4e: imul r9, r8
    r9 = t130;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8980;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t131;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8980;

    // 0x1418a2a65: shr rsi, cl
    rsi = t132;

    // 0x1418a2a68: mov ecx, edx
    rcx = t133;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t134;

    // 0x1418a2a6d: add r10, rdi
    r10 = v8933;

    // 0x1418a2a70: mov r11, r10
    r11 = v9031;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8969;

    // 0x1418a2a80: xor rbx, r10
    rbx = t135;

    // 0x1418a2a83: imul rbx, r10
    rbx = t136;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v9052;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t137;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v9052;

    // 0x1418a2a93: shr rdi, cl
    rdi = t138;

    // 0x1418a2a96: mov ecx, edx
    rcx = t139;

    // 0x1418a2a98: shr rdi, cl
    rdi = t140;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t141;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t142;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t143;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t144;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t145;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8969;

    // 0x1418a2ab9: xor r9, r8
    r9 = t146;

    // 0x1418a2abc: imul r9, r8
    r9 = t147;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9126;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t148;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9126;

    // 0x1418a2acc: shr r10, cl
    r10 = t149;

    // 0x1418a2acf: mov ecx, edx
    rcx = t150;

    // 0x1418a2ad1: shr r10, cl
    r10 = t151;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t152;

    // 0x1418a2ae1: xor r10, r9
    r10 = t153;

    // 0x1418a2ae4: imul r10, r8
    r10 = t154;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t155;

    // 0x1418a2af5: xor rdx, r10
    rdx = t156;

    // 0x1418a2af8: mov r8, rdx
    r8 = v9189;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8458;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t157;

    // 0x1418a2b1c: mov r15, r11
    r15 = v9039;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v9226;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v9249;

    // 0x1418a2b31: or r8, rcx
    r8 = t158;

    // 0x1418a2b3b: sete bl
    rbx = t159;

    // 0x1418a2b48: mov r8, r14
    r8 = v8969;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t160;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t161;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9297;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t162;

    // 0x1418a2b59: mov r9, r8
    r9 = v9297;

    // 0x1418a2b5e: shr r9, cl
    r9 = t163;

    // 0x1418a2b61: mov ecx, edx
    rcx = t164;

    // 0x1418a2b63: shr r9, cl
    r9 = t165;

    // 0x1418a2b66: xor r9, r8
    r9 = t166;

    // 0x1418a2b69: imul r9, rsi
    r9 = t167;

    // 0x1418a2b6d: and bl, r10b
    rbx = t168;

    // 0x1418a2b70: xor r9, rdi
    r9 = t169;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t170;

    // 0x1418a2b89: sete cl
    rcx = t171;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9383;

    // 0x1418a2b99: mov r8, r14
    r8 = v8969;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t172;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t173;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9398;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t174;

    // 0x1418a2baa: mov r11, r8
    r11 = v9398;

    // 0x1418a2baf: shr r11, cl
    r11 = t175;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t176;

    // 0x1418a2bb4: shr r11, cl
    r11 = t177;

    // 0x1418a2bb7: movzx eax, bl
    rax = t178;

    // 0x1418a2bba: and r9d, eax
    r9 = t179;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9437;

    // 0x1418a2bc4: xor r11, r8
    r11 = t180;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t181;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t182;

    // 0x1418a2bd5: mov rax, r11
    rax = v9468;

    // 0x1418a2bd8: sub rax, r15
    rax = t183;

    // 0x1418a2bdb: mov r14, r15
    r14 = v9234;

    // 0x1418a2be2: sub rax, r13
    rax = t184;

    // 0x1418a2bef: add r13, rax
    r13 = t185;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8136;

    // 0x1418a2bff: mov r8, r12
    r8 = v8136;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9540;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v6858;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9540;

    // 0x1418a2c39: mov r8, r12
    r8 = v8136;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9614;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9614;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8136;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9685;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9685;

    // 0x1418a2cad: imul r13, r10
    r13 = t186;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t187;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t188;

    // 0x1418a2cb8: and dl, r15b
    rdx = t189;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9249;

    // 0x1418a2cbf: add rsi, r13
    rsi = t190;

    // 0x1418a2cc2: add rsi, r14
    rsi = t191;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t192;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v9835;

    // 0x1418a2d02: mov r15, r12
    r15 = v9835;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7218;

    // 0x1418a2d56: mov r8, r11
    r8 = v9927;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9927;

    // 0x1418a2d7b: mov rax, r12
    rax = v9980;

    // 0x1418a2d86: sub rax, r13
    rax = t193;

    // 0x1418a2d89: sub rax, rdi
    rax = v10005;

    // 0x1418a2d96: add rcx, rax
    rcx = t194;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t195;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v10031;

    // 0x1418a2daa: add rax, rsi
    rax = t196;

    // 0x1418a2db1: add rax, rcx
    rax = v10049;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v6858;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9914;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7823;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10117;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9789;

    // 0x1418a2e00: or r9, r14
    r9 = v9962;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9437;

    // 0x1418a2e07: imul rax, r9
    rax = t197;

    // 0x1418a2e0b: add rax, rsi
    rax = v10185;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7836;

    // 0x1418a2e16: sub rax, rdx
    rax = t198;

    // 0x1418a2e23: add rsi, rax
    rsi = t199;

    // 0x1418a2e33: imul rsi, r9
    rsi = t200;

    // 0x1418a2e37: add r13, rsi
    r13 = t201;

    // 0x1418a2e3a: or r14, r8
    r14 = v10138;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9365;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t202;

    // 0x1418a2e4b: setne bl
    rbx = t203;

    // 0x1418a2e4e: or bl, dil
    rbx = t203;

    // 0x1418a2e51: and bl, r10b
    rbx = t204;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t205;

    // 0x1418a2e58: or r8, r14
    r8 = v10284;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t206;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t207;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9914;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10356;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v7849;

    // 0x1418a2ea4: sub rax, r15
    rax = v10370;

    // 0x1418a2ea7: imul rax, r9
    rax = t208;

    // 0x1418a2eab: add rax, r15
    rax = v10380;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8136;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7862;

    // 0x1418a2ed9: add r15, r14
    r15 = v10407;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8384;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7287;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8307;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7946;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v10462;

    // 0x1418a2f22: or rcx, rax
    rcx = v10469;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8710;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v10483;

    // 0x1418a2f31: or rcx, rax
    rcx = v10476;

    // 0x1418a2f34: mov rax, r15
    rax = v10419;

    // 0x1418a2f37: imul rcx, r15
    rcx = v10419;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8119;

    // 0x1418a2f45: add rbx, r14
    rbx = v10516;

    // 0x1418a2f50: sub rax, rbx
    rax = v10538;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9437;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10554;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7888;

    // 0x1418a2f6a: add rsi, r14
    rsi = v10569;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v10573;

    // 0x1418a2f73: add rcx, rbx
    rcx = v10534;

    // 0x1418a2f76: sub rsi, rax
    rsi = v10589;

    // 0x1418a2f79: add rcx, rax
    rcx = v10563;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10621;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t209;

    // 0x1418a2f96: imul rsi, r8
    rsi = t210;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t211;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7875;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10651;

    // 0x1418a2fab: imul rax, r9
    rax = t212;

    // 0x1418a2faf: add rax, rdi
    rax = v10661;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10567;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10567;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7402;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7428;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7549;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v6581;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v10061;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v10189;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10384;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10911;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8425;

    // 0x1418a307a: add rdx, rsi
    rdx = v10904;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7810;

    // 0x1418a3081: mov rsi, r8
    rsi = v10937;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t213;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10485;

    // 0x1418a309f: imul rdi, r9
    rdi = v10959;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t214;

    // 0x1418a30b3: add rdi, rsi
    rdi = t215;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9437;

    // 0x1418a30ba: imul rdi, rax
    rdi = t216;

    // 0x1418a30be: add rdi, rdx
    rdi = t217;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t218;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9962;

    // 0x1418a30cc: add rcx, rdi
    rcx = v11005;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v7174;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10937;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v11052;

    // 0x1418a30f8: add rsi, rcx
    rsi = v11048;

    // 0x1418a3108: imul rcx, r9
    rcx = v11078;

    // 0x1418a3123: add rsi, rdx
    rsi = v11108;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7689;

    // 0x1418a3155: imul rsi, r9
    rsi = v11163;

    // 0x1418a317d: add rdx, rdi
    rdx = v11203;

    // 0x1418a319d: add rcx, rdx
    rcx = v11141;

    // 0x1418a31bf: add rdx, rcx
    rdx = v11273;

    // 0x1418a31c2: imul rdx, r9
    rdx = v11275;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11297;

    // 0x1418a31eb: imul rdi, rax
    rdi = t219;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t220;

    // 0x1418a31fc: add r8, rcx
    r8 = t221;

    // 0x1418a3212: sub rcx, r8
    rcx = v11331;

    // 0x1418a3215: add rcx, r9
    rcx = t222;

    // 0x1418a321c: add r10, rbx
    r10 = v11046;

    // 0x1418a3225: add r10, rdi
    r10 = t223;

    // 0x1418a3228: add r10, r8
    r10 = v11403;

    // 0x1418a322b: add r10, rcx
    r10 = v11411;

    // 0x1418a3238: add rcx, r10
    rcx = t224;

    // 0x1418a323b: add rcx, r14
    rcx = t225;

    // 0x1418a323e: mov r12, r11
    r12 = v10782;

    // 0x1418a3248: pop rbp
    rbp = v6816;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11445;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10797;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10242;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v10832;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10625;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10643;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10665;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11479;

    // 0x14014ff7b: mov rax, rcx
    rax = v11473;

    // 0x14014ff88: mov r10, rsi
    r10 = v11607;

    // 0x14014ff8b: imul r10, r8
    r10 = t226;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11615;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t227;

    // 0x14014ff96: mov rcx, r10
    rcx = v11615;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t228;

    // 0x14014ff9d: shr rbx, cl
    rbx = t229;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11529;

    // 0x14014ffa3: xor rbx, r10
    rbx = t230;

    // 0x14014ffa6: imul rbx, r8
    rbx = t231;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t232;

    // 0x14014ffad: shl rax, 0x30
    rax = t233;

    // 0x14014ffb1: or rax, r9
    rax = t234;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t235;

    // 0x14014ffc9: neg rcx
    rcx = t236;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t237;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t238;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t239;

    // 0x14014fff8: imul rdx, rbx
    rdx = t240;

    // 0x140150003: sub r9, rdx
    r9 = t241;

    // 0x140150006: mov rdx, rax
    rdx = v11671;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11734;

    // 0x140097d94: mov rax, rcx
    rax = v11711;

    // 0x140097da1: mov r10, rcx
    r10 = v11711;

    // 0x140097da4: imul r10, rdx
    r10 = t242;

    // 0x140097da8: mov rsi, r10
    rsi = v11792;

    // 0x140097dab: shr rsi, 0x20
    rsi = t243;

    // 0x140097daf: mov rcx, r10
    rcx = v11792;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t244;

    // 0x140097db6: shr rsi, cl
    rsi = t245;

    // 0x140097db9: xor rsi, r10
    rsi = t246;

    // 0x140097dbc: imul rsi, rdx
    rsi = t247;

    // 0x140097dc0: xor rsi, rax
    rsi = t248;

    // 0x140097dcd: imul rax, rsi
    rax = t249;

    // 0x140097ddb: xor rcx, rax
    rcx = t250;

    // 0x140097de8: imul rax, rsi
    rax = t251;

    // 0x140097df6: xor r11, rax
    r11 = t252;

    // 0x140097e03: imul rax, rsi
    rax = t253;

    // 0x140097e11: xor rsi, rax
    rsi = t254;

    // 0x140097e14: mov r10, rcx
    r10 = v11847;

    // 0x140097e1c: mov rax, r10
    rax = v11884;

    // 0x140097e1f: mul r9
    rax = t255;
    rdx = t256;

    // 0x140097e22: div r8
    rax = t257;
    rdx = t258;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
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
    *(uint8_t*)0x7fff001fee77 = t266;
    *(uint8_t*)0x7fff001fee76 = t267;
    *(uint8_t*)0x7fff001fee75 = t268;
    *(uint8_t*)0x7fff001fee74 = t269;
    *(uint8_t*)0x7fff001fee73 = t270;
    *(uint8_t*)0x7fff001fee72 = t271;
    *(uint8_t*)0x7fff001fee71 = t272;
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
    *(uint8_t*)0x7fff001fee97 = t273;
    *(uint8_t*)0x7fff001fee96 = t274;
    *(uint8_t*)0x7fff001fee95 = t275;
    *(uint8_t*)0x7fff001fee94 = t276;
    *(uint8_t*)0x7fff001fee93 = t277;
    *(uint8_t*)0x7fff001fee92 = t278;
    *(uint8_t*)0x7fff001fee91 = t279;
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
    *(uint8_t*)0x7fff001feecf = t280;
    *(uint8_t*)0x7fff001feece = t281;
    *(uint8_t*)0x7fff001feecd = t282;
    *(uint8_t*)0x7fff001feecc = t283;
    *(uint8_t*)0x7fff001feecb = t284;
    *(uint8_t*)0x7fff001feeca = t285;
    *(uint8_t*)0x7fff001feec9 = t286;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t301;
    *(uint8_t*)0x7fff001fef3e = t302;
    *(uint8_t*)0x7fff001fef3d = t303;
    *(uint8_t*)0x7fff001fef3c = t304;
    *(uint8_t*)0x7fff001fef3b = t305;
    *(uint8_t*)0x7fff001fef3a = t306;
    *(uint8_t*)0x7fff001fef39 = t307;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t308;
    *(uint8_t*)0x7fff001fef46 = t309;
    *(uint8_t*)0x7fff001fef45 = t310;
    *(uint8_t*)0x7fff001fef44 = t311;
    *(uint8_t*)0x7fff001fef43 = t312;
    *(uint8_t*)0x7fff001fef42 = t313;
    *(uint8_t*)0x7fff001fef41 = t314;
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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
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

    // 0x14046ff22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422a15a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422a15b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1422a15c8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1422a15da: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1422a15ef: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1415a8eec: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415a8ef4: mov qword ptr [rsp + 0x30], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1415a8fd5: mov qword ptr [rsp + 8], r14
    *(uint64_t*)0x7fff001fed90 = v2920;

    // 0x1415a9053: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4d8a3f80e6492ddb;

    // 0x1415a9060: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x1415a9078: cmp r15, rax
    *(bytes<0>*)<sym> = 0xef719dbdb74836d9;

    // 0x1415a907e: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fedc0 = v3278;

    // 0x1415a908f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xef719dbdb74836da;

    // 0x1415a90b7: mov qword ptr [rsp + 0x20], r15
    *(uint64_t*)0x7fff001feda8 = v2844;

    // 0x1415a9116: mov qword ptr [rsp + 0x88], rcx
    *(uint64_t*)0x7fff001fee10 = v3459;

    // 0x1415a9160: mov qword ptr [rsp + 0x90], rcx
    *(uint64_t*)0x7fff001fee18 = v3543;

    // 0x1415a9197: mov qword ptr [rsp + 0x48], rcx
    *(uint64_t*)0x7fff001fedd0 = v3616;

    // 0x1415a91b0: mov qword ptr [rsp + 0x80], rdx
    *(uint64_t*)0x7fff001fee08 = v3647;

    // 0x1415a9243: mov qword ptr [rsp + 0x70], rdi
    *(uint64_t*)0x7fff001fedf8 = v3816;

    // 0x1415a9287: mov qword ptr [rsp + 0x78], rsi
    *(uint64_t*)0x7fff001fee00 = v3898;

    // 0x1415a92cb: mov qword ptr [rsp + 0x68], rdx
    *(uint64_t*)0x7fff001fedf0 = v3980;

    // 0x1415a930e: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001fedc8 = v4067;

    // 0x1415a931d: mov qword ptr [rsp + 0xa0], r15
    *(uint8_t*)0x7fff001fee2d = 0x9c;
    *(uint8_t*)0x7fff001fee2c = 0xda;
    *(uint8_t*)0x7fff001fee2b = 0xe3;
    *(uint8_t*)0x7fff001fee2a = 0x8b;
    *(uint8_t*)0x7fff001fee29 = 0xc1;
    *(uint64_t*)0x7fff001fee28 = v4098;

    // 0x1415a934e: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xe6119d09ddb7e6ae;

    // 0x1415a938c: mov ecx, edx
    *(bytes<0>*)<sym> = t343;

    // 0x1415a93bb: mov ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x1415a93fa: mov ecx, edx
    *(bytes<0>*)<sym> = t345;

    // 0x1415a942a: mov qword ptr [rsp + 0x60], rdx
    *(uint64_t*)0x7fff001fede8 = v4410;

    // 0x1415a945d: mov ecx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x1415a947b: cmp r13, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x1415a94a7: mov ecx, edx
    *(bytes<0>*)<sym> = t348;

    // 0x1415a94b5: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fed98 = v4576;

    // 0x1415a94e7: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xca12e6ee8fd11a18;

    // 0x1415a94ed: mov dword ptr [rsp], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1415a951a: mov ecx, r10d
    *(bytes<0>*)<sym> = t349;

    // 0x1415a9543: mov ecx, ebp
    *(bytes<0>*)<sym> = t350;

    // 0x1415a957c: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x1415a95b8: mov ecx, edx
    *(bytes<0>*)<sym> = t352;

    // 0x1415a95ed: mov qword ptr [rsp + 0x28], rsi
    *(uint64_t*)0x7fff001fedb0 = v4965;

    // 0x1415a970b: movzx ecx, cl
    *(bytes<0>*)<sym> = t353;
    *(bytes<0>*)<sym> = t354;

    // 0x1415a9743: mov qword ptr [rsp + 0x18], rdi
    *(uint64_t*)0x7fff001feda0 = v5370;

    // 0x1415a976c: mov qword ptr [rsp + 0x58], rax
    *(uint64_t*)0x7fff001fede0 = v5434;

    // 0x1415a978b: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001fed88 = v5477;

    // 0x1415a97e1: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fedc0 = v5563;

    // 0x1415a97e6: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001fed98 = v5498;

    // 0x1415a97f3: mov qword ptr [rsp + 0x50], r13
    *(uint64_t*)0x7fff001fedd8 = v5315;

    // 0x1415a9902: mov qword ptr [rsp + 8], r9
    *(uint64_t*)0x7fff001fed90 = v5857;

    // 0x1415a9912: mov qword ptr [rax], r9
    *(uint64_t*)0x7fff001fee40 = v5872;

    // 0x1415a9915: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
    *(uint64_t*)0x7fff001fee48 = v5792;

    // 0x1415a9919: mov qword ptr [rax + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
    *(uint64_t*)0x7fff001fee70 = v5639;

    // 0x1415a991d: mov qword ptr [rax + 0xa8], r14
    *(uint64_t*)0x7fff001feee8 = v5802;

    // 0x1415a9924: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v5761;

    // 0x1415a995f: mov qword ptr [rax + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v6001;

    // 0x1415a99de: mov qword ptr [rsi + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
    *(uint64_t*)0x7fff001fef60 = v6143;

    // 0x1415a9a3d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x598;

    // 0x1415a9a81: mov qword ptr [rcx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6341;

    // 0x1415a9b77: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6573;

    // 0x1415a9bab: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6642;

    // 0x1415a9bb3: mov qword ptr [r12 + 0x1b0], r14
    *(uint64_t*)0x7fff001feff0 = v6409;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v6816;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t390;
    *(uint8_t*)0x7fff001fece6 = t391;
    *(uint8_t*)0x7fff001fece5 = t392;
    *(uint8_t*)0x7fff001fece4 = t393;
    *(uint8_t*)0x7fff001fece3 = t394;
    *(uint8_t*)0x7fff001fece2 = t395;
    *(uint8_t*)0x7fff001fece1 = t396;
    *(uint64_t*)0x7fff001fece0 = v6845;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t397;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t398;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t399;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6990;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t400;
    *(uint8_t*)0x7fff001fecee = t401;
    *(uint8_t*)0x7fff001feced = t402;
    *(uint8_t*)0x7fff001fecec = t403;
    *(uint8_t*)0x7fff001feceb = t404;
    *(uint8_t*)0x7fff001fecea = t405;
    *(uint8_t*)0x7fff001fece9 = t406;
    *(uint64_t*)0x7fff001fece8 = v7024;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t407;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t408;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7104;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t409;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t410;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v7218;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7174;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7287;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7316;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v7331;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v7346;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v7402;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7428;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6858;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6581;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7549;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v7689;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7709;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7751;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v7810;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t411;
    *(uint8_t*)0x7fff001fede6 = t412;
    *(uint8_t*)0x7fff001fede5 = t413;
    *(uint8_t*)0x7fff001fede4 = t414;
    *(uint8_t*)0x7fff001fede3 = t415;
    *(uint8_t*)0x7fff001fede2 = t416;
    *(uint8_t*)0x7fff001fede1 = t417;
    *(uint64_t*)0x7fff001fede0 = v7823;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t418;
    *(uint8_t*)0x7fff001fedd6 = t419;
    *(uint8_t*)0x7fff001fedd5 = t420;
    *(uint8_t*)0x7fff001fedd4 = t421;
    *(uint8_t*)0x7fff001fedd3 = t422;
    *(uint8_t*)0x7fff001fedd2 = t423;
    *(uint8_t*)0x7fff001fedd1 = t424;
    *(uint64_t*)0x7fff001fedd0 = v7836;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v7849;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7862;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t432;
    *(uint8_t*)0x7fff001fed36 = t433;
    *(uint8_t*)0x7fff001fed35 = t434;
    *(uint8_t*)0x7fff001fed34 = t435;
    *(uint8_t*)0x7fff001fed33 = t436;
    *(uint8_t*)0x7fff001fed32 = t437;
    *(uint8_t*)0x7fff001fed31 = t438;
    *(uint64_t*)0x7fff001fed30 = v7875;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v7888;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7946;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8042;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8119;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v8253;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8307;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v8384;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8425;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8119;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8710;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8886;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8915;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t441;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9236;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9249;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t442;
    *(uint8_t*)0x7fff001fed9e = t443;
    *(uint8_t*)0x7fff001fed9d = t444;
    *(uint8_t*)0x7fff001fed9c = t445;
    *(uint8_t*)0x7fff001fed9b = t446;
    *(uint8_t*)0x7fff001fed9a = t447;
    *(uint8_t*)0x7fff001fed99 = t448;
    *(uint64_t*)0x7fff001fed98 = v9266;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t450;
    *(uint8_t*)0x7fff001feda6 = t451;
    *(uint8_t*)0x7fff001feda5 = t452;
    *(uint8_t*)0x7fff001feda4 = t453;
    *(uint8_t*)0x7fff001feda3 = t454;
    *(uint8_t*)0x7fff001feda2 = t455;
    *(uint8_t*)0x7fff001feda1 = t456;
    *(uint64_t*)0x7fff001feda0 = v9365;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t461;
    *(uint8_t*)0x7fff001fee1e = t462;
    *(uint8_t*)0x7fff001fee1d = t463;
    *(uint8_t*)0x7fff001fee1c = t464;
    *(uint8_t*)0x7fff001fee1b = t465;
    *(uint8_t*)0x7fff001fee1a = t466;
    *(uint8_t*)0x7fff001fee19 = t467;
    *(uint64_t*)0x7fff001fee18 = v9437;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t468;
    *(uint8_t*)0x7fff001fed96 = t469;
    *(uint8_t*)0x7fff001fed95 = t470;
    *(uint8_t*)0x7fff001fed94 = t471;
    *(uint8_t*)0x7fff001fed93 = t472;
    *(uint8_t*)0x7fff001fed92 = t473;
    *(uint8_t*)0x7fff001fed91 = t474;
    *(uint64_t*)0x7fff001fed90 = v9468;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v9234;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9789;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v8136;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t476;
    *(uint8_t*)0x7fff001fee0e = t477;
    *(uint8_t*)0x7fff001fee0d = t478;
    *(uint8_t*)0x7fff001fee0c = t479;
    *(uint8_t*)0x7fff001fee0b = t480;
    *(uint8_t*)0x7fff001fee0a = t481;
    *(uint8_t*)0x7fff001fee09 = t482;
    *(uint64_t*)0x7fff001fee08 = v10061;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9962;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t483;
    *(uint8_t*)0x7fff001fede6 = t484;
    *(uint8_t*)0x7fff001fede5 = t485;
    *(uint8_t*)0x7fff001fede4 = t486;
    *(uint8_t*)0x7fff001fede3 = t487;
    *(uint8_t*)0x7fff001fede2 = t488;
    *(uint8_t*)0x7fff001fede1 = t489;
    *(uint64_t*)0x7fff001fede0 = v10189;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t492;
    *(uint8_t*)0x7fff001fedde = t493;
    *(uint8_t*)0x7fff001feddd = t494;
    *(uint8_t*)0x7fff001feddc = t495;
    *(uint8_t*)0x7fff001feddb = t496;
    *(uint8_t*)0x7fff001fedda = t497;
    *(uint8_t*)0x7fff001fedd9 = t498;
    *(uint64_t*)0x7fff001fedd8 = v10384;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10485;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10733;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t499;
    *(uint8_t*)0x7fff001fee46 = t500;
    *(uint8_t*)0x7fff001fee45 = t501;
    *(uint8_t*)0x7fff001fee44 = t502;
    *(uint8_t*)0x7fff001fee43 = t503;
    *(uint8_t*)0x7fff001fee42 = t504;
    *(uint8_t*)0x7fff001fee41 = t505;
    *(uint64_t*)0x7fff001fee40 = v10784;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t506;
    *(uint8_t*)0x7fff001fee4e = t507;
    *(uint8_t*)0x7fff001fee4d = t508;
    *(uint8_t*)0x7fff001fee4c = t509;
    *(uint8_t*)0x7fff001fee4b = t510;
    *(uint8_t*)0x7fff001fee4a = t511;
    *(uint8_t*)0x7fff001fee49 = t512;
    *(uint64_t*)0x7fff001fee48 = v10797;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t513;
    *(uint8_t*)0x7fff001fee76 = t514;
    *(uint8_t*)0x7fff001fee75 = t515;
    *(uint8_t*)0x7fff001fee74 = t516;
    *(uint8_t*)0x7fff001fee73 = t517;
    *(uint8_t*)0x7fff001fee72 = t518;
    *(uint8_t*)0x7fff001fee71 = t519;
    *(uint64_t*)0x7fff001fee70 = v10242;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t520;
    *(uint8_t*)0x7fff001feeee = t521;
    *(uint8_t*)0x7fff001feeed = t522;
    *(uint8_t*)0x7fff001feeec = t523;
    *(uint8_t*)0x7fff001feeeb = t524;
    *(uint8_t*)0x7fff001feeea = t525;
    *(uint8_t*)0x7fff001feee9 = t526;
    *(uint64_t*)0x7fff001feee8 = v10303;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t527;
    *(uint8_t*)0x7fff001fef2e = t528;
    *(uint8_t*)0x7fff001fef2d = t529;
    *(uint8_t*)0x7fff001fef2c = t530;
    *(uint8_t*)0x7fff001fef2b = t531;
    *(uint8_t*)0x7fff001fef2a = t532;
    *(uint8_t*)0x7fff001fef29 = t533;
    *(uint64_t*)0x7fff001fef28 = v10832;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10625;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
    *(uint64_t*)0x7fff001fef60 = v10643;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t541;
    *(uint8_t*)0x7fff001fefb6 = t542;
    *(uint8_t*)0x7fff001fefb5 = t543;
    *(uint8_t*)0x7fff001fefb4 = t544;
    *(uint8_t*)0x7fff001fefb3 = t545;
    *(uint8_t*)0x7fff001fefb2 = t546;
    *(uint8_t*)0x7fff001fefb1 = t547;
    *(uint64_t*)0x7fff001fefb0 = v10665;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t548;
    *(uint8_t*)0x7fff001fefde = t549;
    *(uint8_t*)0x7fff001fefdd = t550;
    *(uint8_t*)0x7fff001fefdc = t551;
    *(uint8_t*)0x7fff001fefdb = t552;
    *(uint8_t*)0x7fff001fefda = t553;
    *(uint8_t*)0x7fff001fefd9 = t554;
    *(uint64_t*)0x7fff001fefd8 = v11027;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11120;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11215;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v11248;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t555;
    *(uint8_t*)0x7fff001feff6 = t556;
    *(uint8_t*)0x7fff001feff5 = t557;
    *(uint8_t*)0x7fff001feff4 = t558;
    *(uint8_t*)0x7fff001feff3 = t559;
    *(uint8_t*)0x7fff001feff2 = t560;
    *(uint8_t*)0x7fff001feff1 = t561;
    *(uint64_t*)0x7fff001feff0 = v11485;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t562;
    *(uint8_t*)0x7fff001fefee = t563;
    *(uint8_t*)0x7fff001fefed = t564;
    *(uint8_t*)0x7fff001fefec = t565;
    *(uint8_t*)0x7fff001fefeb = t566;
    *(uint8_t*)0x7fff001fefea = t567;
    *(uint8_t*)0x7fff001fefe9 = t568;
    *(uint64_t*)0x7fff001fefe8 = v11493;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t569;
    *(uint8_t*)0x7fff001fefe6 = t570;
    *(uint8_t*)0x7fff001fefe5 = t571;
    *(uint8_t*)0x7fff001fefe4 = t572;
    *(uint8_t*)0x7fff001fefe3 = t573;
    *(uint8_t*)0x7fff001fefe2 = t574;
    *(uint8_t*)0x7fff001fefe1 = t575;
    *(uint64_t*)0x7fff001fefe0 = v11525;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t576;
    *(uint8_t*)0x7fff001fefde = t577;
    *(uint8_t*)0x7fff001fefdd = t578;
    *(uint8_t*)0x7fff001fefdc = t579;
    *(uint8_t*)0x7fff001fefdb = t580;
    *(uint8_t*)0x7fff001fefda = t581;
    *(uint8_t*)0x7fff001fefd9 = t582;
    *(uint64_t*)0x7fff001fefd8 = v11523;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t583;
    *(uint8_t*)0x7fff001fefa6 = t584;
    *(uint8_t*)0x7fff001fefa5 = t585;
    *(uint8_t*)0x7fff001fefa4 = t586;
    *(uint8_t*)0x7fff001fefa3 = t587;
    *(uint8_t*)0x7fff001fefa2 = t588;
    *(uint8_t*)0x7fff001fefa1 = t589;
    *(uint64_t*)0x7fff001fefa0 = v11607;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t590;
    *(uint8_t*)0x7fff001fef9e = t591;
    *(uint8_t*)0x7fff001fef9d = t592;
    *(uint8_t*)0x7fff001fef9c = t593;
    *(uint8_t*)0x7fff001fef9b = t594;
    *(uint8_t*)0x7fff001fef9a = t595;
    *(uint8_t*)0x7fff001fef99 = t596;
    *(uint64_t*)0x7fff001fef98 = v11644;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t597;
    *(uint8_t*)0x7fff001fef96 = t598;
    *(uint8_t*)0x7fff001fef95 = t599;
    *(uint8_t*)0x7fff001fef94 = t600;
    *(uint8_t*)0x7fff001fef93 = t601;
    *(uint8_t*)0x7fff001fef92 = t602;
    *(uint8_t*)0x7fff001fef91 = t603;
    *(uint64_t*)0x7fff001fef90 = v11657;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t604;
```
