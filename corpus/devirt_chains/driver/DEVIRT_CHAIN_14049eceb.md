# Devirtualized pseudocode — chain driver_14049eceb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049eceb` |
| seed | `0x503eb0d3aa56808d` |
| insns_emulated | `4000` |
| expected_insns | `1444` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d08dd0546897726` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1323 |
| raw mem_writes | 6607 |
| stmts after lifting | 3022 |
| constant-only writes before fold | 1289 |
| constant-only writes after fold  | 1289 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 89 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0x7d08dd05468963aa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d08dd0546897728
```

## CSE common sub-expressions

```
    t1 = (v3492 * v3409)
    t2 = zext<?>(v3500)
    t3 = zext<?>(v3503)
    t4 = (v3524 * v3511)
    t5 = zext<?>(v3530)
    t6 = zext<?>(v3533)
    t7 = (v3541 >> 0x17)
    t8 = zext<?>(v3550)
    t9 = zext<?>(v3553)
   t10 = (v3563 >> 0x17)
   t11 = concat(0x0, (((~(v3581) & ~(v3585)) == 1) ? 0x1 : 0x0))
   t12 = (v3589 >> 0x2e)
   t13 = (v3598 >> 0x2e)
   t14 = zext<?>(v3607)
   t15 = zext<?>(v3616)
   t16 = zext<?>(v3625)
   t17 = zext<?>(v3630)
   t18 = concat(0x0, (((~(v3647) & ~(v3651)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3655)
   t20 = zext<?>(v3658)
   t21 = zext<?>(v3667)
   t22 = zext<?>(v3676)
   t23 = concat(0x0, ((v3697 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3701)
   t25 = zext<?>(v3709)
   t26 = (v3717 << 0x17)
   t27 = (v3534 + v3719)
   t28 = zext<?>(v3728)
   t29 = (v3731 << 0x2e)
   t30 = (v3726 & v3740)
   t31 = (v3742 | v3733)
   t32 = (v3767 * v3749)
   t33 = (v3769 + 0x600000000400)
   t34 = zext<?>(v3796)
   t35 = concat(0x0, ((v3813 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3821)
   t37 = (v3830 << 0x17)
   t38 = (v3797 | v3832)
   t39 = concat(0x0, ((v3858 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3862)
   t41 = zext<?>(v3870)
   t42 = (v3871 << 0x2e)
   t43 = (v3839 & v3740)
   t44 = (v3886 | v3879)
   t45 = (v3911 * v3893)
   t46 = (v3913 + v2053)
   t47 = zext<?>(v4002)
   t48 = zext<?>(v4018)
   t49 = (v4019 << 0x17)
   t50 = (v4003 | v4029)
   t51 = zext<?>(v4043)
   t52 = zext<?>(v4059)
   t53 = (v4060 << 0x2e)
   t54 = (v4036 & v3740)
   t55 = (v4075 - v4082)
   t56 = (v4098 ^ v4096)
   t57 = (v4102 * v4096)
   t58 = (v4113 >> 0x3c)
   t59 = (v4122 >> 0x20)
   t60 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t61 = (v4084 + v4068)
   t62 = (v4131 ^ v4109)
   t63 = (v4146 * v4096)
   t64 = (v4161 ^ v4159)
   t65 = (v4163 * v4159)
   t66 = (v4174 >> 0x3c)
   t67 = (v4183 >> 0x20)
   t68 = (v4185 >> (zext<64>(extract<7:0>(v4176)) & 0x3f))
   t69 = (v4192 ^ v4170)
   t70 = (v4208 ^ v4206)
   t71 = (v4210 * v4206)
   t72 = (v4221 >> 0x3c)
   t73 = (v4230 >> 0x20)
   t74 = (v4232 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t75 = (v4199 * v4159)
   t76 = (v4239 ^ v4217)
   t77 = (v4250 * v4206)
   t78 = (v4157 ^ v4246)
   t79 = (v4294 + v4276)
   t80 = (v4257 ^ v4246)
   t81 = (v4311 ^ v4304)
   t82 = concat(0x0, ((v4325 == 0) ? 0x1 : 0x0))
   t83 = (v4353 ^ v4340)
   t84 = (v4355 * v4340)
   t85 = (v4366 >> 0x3c)
   t86 = (v4375 >> 0x20)
   t87 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t88 = (v4384 ^ v4362)
   t89 = (v4391 * v4340)
   t90 = (v4398 ^ v4246)
   t91 = (v4409 ^ v4402)
   t92 = concat(0x0, ((v4423 == 0) ? 0x1 : 0x0))
   t93 = (v4418 | v4320)
   t94 = concat(0x0, ((v4450 == 1) ? 0x1 : 0x0))
   t95 = (v4456 ^ v4454)
   t96 = (v4458 * v4454)
   t97 = (v4469 >> 0x3c)
   t98 = (v4478 >> 0x20)
   t99 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
  t100 = (v4487 ^ v4465)
  t101 = (v4494 * v4454)
  t102 = (v4501 ^ v4246)
  t103 = concat(0x0, ((v4534 == 0) ? 0x1 : 0x0))
  t104 = concat(0x0, ((v4534 == 1) ? 0x1 : 0x0))
  t105 = (v4557 ^ v4555)
  t106 = (v4559 * v4555)
  t107 = (v4570 >> 0x3c)
  t108 = (v4579 >> 0x20)
  t109 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
  t110 = zext<?>(v4595)
  t111 = (v4588 ^ v4566)
  t112 = (v4614 * v4555)
  t113 = (v4627 ^ v4625)
  t114 = (v4629 * v4625)
  t115 = (v4640 >> 0x3c)
  t116 = (v4649 >> 0x20)
  t117 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
  t118 = (v4658 ^ v4636)
  t119 = (v4665 * v4625)
  t120 = (v4621 ^ v4672)
  t121 = (v4683 ^ v4676)
  t122 = (v4694 ^ v4692)
  t123 = (v4696 * v4692)
  t124 = (v4707 >> 0x3c)
  t125 = (v4716 >> 0x20)
  t126 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
  t127 = (v4725 ^ v4703)
  t128 = (v4732 * v4692)
  t129 = (v4739 ^ v4672)
  t130 = (v4752 ^ v4750)
  t131 = (v4754 * v4750)
  t132 = (v4765 >> 0x3c)
  t133 = (v4774 >> 0x20)
  t134 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
  t135 = (v4790 ^ v4743)
  t136 = (v4792 | v4685)
  t137 = (v4783 ^ v4761)
  t138 = (v4806 * v4750)
  t139 = (v4813 ^ v4672)
  t140 = (v4824 ^ v4817)
  t141 = (v4296 * v4596)
  t142 = (v4859 - v4833)
  t143 = (v4826 | v4799)
  t144 = concat(0x0, ((v4885 == 1) ? 0x1 : 0x0))
  t145 = (v4891 ^ v4889)
  t146 = (v4893 * v4889)
  t147 = (v4904 >> 0x3c)
  t148 = (v4913 >> 0x20)
  t149 = (v4915 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
  t150 = (v4922 ^ v4900)
  t151 = (v4929 * v4889)
  t152 = (v4936 ^ v4672)
  t153 = (v4966 - v4958)
  t154 = (v4976 + v4968)
  t155 = (v5027 - v5008)
  t156 = (v5048 >> 0x2e)
  t157 = (v5057 >> 0x17)
  t158 = zext<?>(v5066)
  t159 = zext<?>(v5071)
  t160 = concat(0x0, ((v5092 == 0) ? 0x1 : 0x0))
  t161 = zext<?>(v5096)
  t162 = zext<?>(v5101)
  t163 = concat(0x0, ((v5129 == 0) ? 0x1 : 0x0))
  t164 = concat(0x0, ((v5129 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5135)
  t166 = zext<?>(v5143)
  t167 = (v5166 * v5153)
  t168 = zext<?>(v5183)
  t169 = zext<?>(v5186)
  t170 = zext<?>(v5194)
  t171 = zext<?>(v5199)
  t172 = zext<?>(v5207)
  t173 = zext<?>(v5210)
  t174 = zext<?>(v5234)
  t175 = concat(0x0, (((~(v5253) & ~(v5257)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v5261)
  t177 = zext<?>(v5264)
  t178 = zext<?>(v5273)
  t179 = zext<?>(v5278)
  t180 = concat(0x0, (((~(v5295) & ~(v5299)) == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, ((v5315 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5319)
  t183 = zext<?>(v5327)
  t184 = zext<?>(v5335)
  t185 = zext<?>(v5344)
  t186 = zext<?>(v5353)
  t187 = zext<?>(v5363)
  t188 = concat(0x0, (((~(v5380) & ~(v5384)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v5470)
  t190 = zext<?>(v5473)
  t191 = zext<?>(v5481)
  t192 = concat(extract<63:8>(v5482), (((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, ((((~(v5380) & ~(v5384)) == 1) ? 0x1 : 0x0) | (((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0)))
  t194 = zext<?>(v5507)
  t195 = zext<?>(v5510)
  t196 = zext<?>(v5519)
  t197 = zext<?>(v5527)
  t198 = zext<?>(v5535)
  t199 = zext<?>(v5543)
  t200 = zext<?>(v5553)
  t201 = concat(0x0, ((v5559 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v5574)
  t203 = concat(0x0, ((v5599 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v5605)
  t205 = zext<?>(v5613)
  t206 = zext<?>(v5635)
  t207 = zext<?>(v5643)
  t208 = concat(extract<63:8>(v5651), (extract<7:0>(v5643) & extract<7:0>(v5535)))
  t209 = concat(extract<63:8>(v5651), ((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535)))
  t210 = (v5274 << 0x17)
  t211 = (v5235 | v5667)
  t212 = (v5345 << 0x2e)
  t213 = (v5674 & v5688)
  t214 = (v5690 | v5681)
  t215 = (v5706 ^ v5704)
  t216 = (v5708 * v5704)
  t217 = (v5719 >> 0x3c)
  t218 = (v5728 >> 0x20)
  t219 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
  t220 = (v5746 ^ v5744)
  t221 = (v5748 * v5744)
  t222 = (v5759 >> 0x3c)
  t223 = (v5768 >> 0x20)
  t224 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
  t225 = (v5737 ^ v5715)
  t226 = (v5784 * v5704)
  t227 = (v5777 ^ v5755)
  t228 = (v5795 * v5744)
  t229 = (v5791 ^ v5802)
  t230 = (v5813 ^ v5806)
  t231 = (v5824 ^ v5822)
  t232 = (v5826 * v5822)
  t233 = (v5837 >> 0x3c)
  t234 = (v5846 >> 0x20)
  t235 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
  t236 = (v5855 ^ v5833)
  t237 = (v5862 * v5822)
  t238 = (v5869 ^ v5802)
  t239 = (v5880 ^ v5873)
  t240 = (v5882 | v5815)
  t241 = (v5697 ^ v5896)
  t242 = (v5898 * v5896)
  t243 = (v5909 >> 0x3c)
  t244 = (v5918 >> 0x20)
  t245 = (v5920 >> (zext<64>(extract<7:0>(v5911)) & 0x3f))
  t246 = (v5927 ^ v5905)
  t247 = (v5934 * v5896)
  t248 = (v5941 ^ v5802)
  t249 = (v5952 ^ v5945)
  t250 = (v5954 | v5889)
  t251 = concat(extract<63:8>(v5651), ~(((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535))))
  t252 = concat(0x7fff001fec, ((v5966 == 0) ? 0x1 : 0x0))
  t253 = concat(0x7fff001fec, (((v5966 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535)))))
  t254 = concat(extract<63:8>(v5644), (extract<7:0>(v5643) & (((v5966 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535))))))
  t255 = concat(extract<63:8>(v5644), ((extract<7:0>(v5643) & (((v5966 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535))))) ^ (((v5966 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535))))))
  t256 = zext<?>(v6000)
  t257 = (v6069 - v6067)
  t258 = (v6437 - v6067)
  t259 = (v6467 ^ v6463)
  t260 = (v6469 * v6463)
  t261 = (v6480 >> 0x3c)
  t262 = (v6489 >> 0x20)
  t263 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t264 = (v6505 + v6455)
  t265 = (v6498 ^ v6476)
  t266 = (v6515 * v6463)
  t267 = (v6528 ^ v6526)
  t268 = (v6530 * v6526)
  t269 = (v6541 >> 0x3c)
  t270 = (v6550 >> 0x20)
  t271 = (v6552 >> (zext<64>(extract<7:0>(v6543)) & 0x3f))
  t272 = (v6559 ^ v6537)
  t273 = (v6566 * v6526)
  t274 = (v6573 ^ v6522)
  t275 = (v6584 ^ v6577)
  t276 = (v6595 ^ v6593)
  t277 = (v6597 * v6593)
  t278 = (v6608 >> 0x3c)
  t279 = (v6617 >> 0x20)
  t280 = (v6619 >> (zext<64>(extract<7:0>(v6610)) & 0x3f))
  t281 = (v6626 ^ v6604)
  t282 = (v6633 * v6593)
  t283 = (v6640 ^ v6522)
  t284 = (v6651 ^ v6644)
  t285 = (v6653 | v6586)
  t286 = concat(extract<63:8>(v6586), ((v6669 == 1) ? 0x1 : 0x0))
  t287 = (v6675 ^ v6673)
  t288 = (v6677 * v6673)
  t289 = (v6688 >> 0x3c)
  t290 = (v6697 >> 0x20)
  t291 = (v6699 >> (zext<64>(extract<7:0>(v6690)) & 0x3f))
  t292 = concat(extract<63:8>(v6586), 0x0)
  t293 = (v6706 ^ v6684)
  t294 = (v6720 * v6673)
  t295 = (v6727 ^ v6522)
  t296 = concat(0x0, ((v6746 == 1) ? 0x1 : 0x0))
  t297 = (v6783 * v6465)
  t298 = (v6785 ^ v6839)
  t299 = (v6841 * v6839)
  t300 = (v6852 >> 0x3c)
  t301 = (v6861 >> 0x20)
  t302 = (v6863 >> (zext<64>(extract<7:0>(v6854)) & 0x3f))
  t303 = (v6870 ^ v6848)
  t304 = (v6877 * v6839)
  t305 = (v6884 ^ v6522)
  t306 = (v6906 - v6908)
  t307 = (v6942 + v6934)
  t308 = (v6952 + v5388)
  t309 = (v6986 + v6978)
  t310 = (v7021 * v7023)
  t311 = (v7025 - v7029)
  t312 = (v7031 * v7039)
  t313 = (v7041 + v7029)
  t314 = (v7053 * v7023)
  t315 = (v7059 * v7023)
  t316 = (v7065 * v7023)
  t317 = (v7084 - v7045)
  t318 = (v7055 - v7045)
  t319 = (v7061 - v7045)
  t320 = (v7067 - v7045)
  t321 = (v7272 << 0x17)
  t322 = (v7281 | v7274)
  t323 = (v7283 & v7290)
  t324 = (v7299 << 0x2e)
  t325 = (v7292 | v7301)
  t326 = (v7317 * v7319)
  t327 = (v7325 * v7321)
  t328 = (v7331 * v7321)
  t329 = (v7327 + v7319)
  t330 = (v7345 - v7319)
  t331 = (v7355 * v7315)
  t332 = (v7361 * v7315)
  t333 = (v7357 + v7347)
  t334 = (v7363 + v7347)
  t335 = (v7498 | v4536)
  t336 = (v7507 | v7500)
  t337 = (v7623 * v3749)
  t338 = (v7631 + v7625)
  t339 = (v7656 * v7658)
  t340 = (v7547 * v7658)
  t341 = (v7670 * v7668)
  t342 = (v7672 + v7660)
  t343 = (v7664 * v7654)
  t344 = (v7688 * v7658)
  t345 = (v7658 * v7668)
  t346 = (v7690 + v7684)
  t347 = (v7694 + v7684)
  t348 = (v7757 * v7591)
  t349 = (v7763 + v7759)
  t350 = (v7765 * v2792)
  t351 = (v7792 * v7788)
  t352 = (v7804 * v7806)
  t353 = (v7862 * v7845)
  t354 = (v7843 + v7869)
  t355 = -(v7873)
  t356 = (v7845 - v7912)
  t357 = (v7993 * v3893)
  t358 = (v8001 + v7995)
  t359 = (v7471 - v8024)
  t360 = (v8034 + v8026)
  t361 = (v8048 * v8024)
  t362 = (v8113 * v7853)
  t363 = (v8130 - v8115)
  t364 = (v8188 * v7790)
  t365 = zext<?>(v8329)
  t366 = zext<?>(v8332)
  t367 = zext<?>(v8342)
  t368 = zext<?>(v8356)
  t369 = zext<?>(v8404)
  t370 = zext<?>(v8411)
  t371 = zext<?>(v8421)
  t372 = zext<?>(v8430)
  t373 = zext<?>(v8479)
  t374 = zext<?>(v8490)
  t375 = zext<?>(v8498)
  t376 = (v8616 >> 0x16)
  t377 = zext<?>(v8625)
  t378 = zext<?>(v8633)
  t379 = zext<?>(v8645)
  t380 = zext<?>(v8661)
  t381 = zext<?>(v8728)
  t382 = zext<?>(v8745)
  t383 = zext<?>(v8752)
  t384 = concat(0x0, (((~(v8834) & ~(v8838)) == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v8842)
  t386 = concat(0x0, (((~(v8863) & ~(v8867)) == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v8871)
  t388 = zext<?>(v8903)
  t389 = zext<?>(v8922)
  t390 = zext<?>(v8951)
  t391 = zext<?>(v8960)
  t392 = (v8961 << 0x16)
  t393 = (v8859 | v8976)
  t394 = (v9019 >> 0x2c)
  t395 = zext<?>(v9032)
  t396 = zext<?>(v9037)
  t397 = zext<?>(v9045)
  t398 = zext<?>(v9055)
  t399 = zext<?>(v9060)
  t400 = zext<?>(v9212)
  t401 = zext<?>(v9234)
  t402 = concat(0x0, (((~(v9251) & ~(v9255)) == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v9300)
  t404 = zext<?>(v9303)
  t405 = concat(0x0, (((~(v9320) & ~(v9324)) == 1) ? 0x1 : 0x0))
  t406 = zext<?>(v9336)
  t407 = zext<?>(v9345)
  t408 = zext<?>(v9362)
  t409 = zext<?>(v9371)
  t410 = zext<?>(v9382)
  t411 = concat(0x0, (((~(v9399) & ~(v9403)) == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v9495)
  t413 = zext<?>(v9512)
  t414 = zext<?>(v9528)
  t415 = zext<?>(v9545)
  t416 = zext<?>(v9554)
  t417 = zext<?>(v9703)
  t418 = (v9725 & v8983)
  t419 = (v9704 << 0x2c)
  t420 = (v9727 | v9734)
  t421 = (v9748 + v6765)
  t422 = (v9768 * v9741)
  t423 = (v9774 * v9741)
  t424 = (v9780 - v9766)
  t425 = (v9770 + v9782)
  t426 = (v9776 + v9782)
  t427 = (v9828 + v9820)
  t428 = (v9909 + v4940)
  t429 = (v9931 + v6888)
  t430 = (v10055 + v10047)
  t431 = (v9881 + v4276)
  t432 = (v10151 * v10153)
  t433 = (v10159 * v10153)
  t434 = (v10165 + v10161)
  t435 = (v10187 + v10179)
  t436 = (v10209 + v10201)
  t437 = (v10231 + v10223)
  t438 = (v10253 + v10245)
  t439 = (v10275 + v10267)
  t440 = (v10155 + v9897)
  t441 = (v10337 + v7002)
  t442 = (v10353 + v10345)
  t443 = extract<63:56>(v2048)
  t444 = extract<55:48>(v2048)
  t445 = extract<47:40>(v2048)
  t446 = extract<39:32>(v2048)
  t447 = extract<31:24>(v2048)
  t448 = extract<23:16>(v2048)
  t449 = extract<15:8>(v2048)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2054)
  t458 = extract<55:48>(v2054)
  t459 = extract<47:40>(v2054)
  t460 = extract<39:32>(v2054)
  t461 = extract<31:24>(v2054)
  t462 = extract<23:16>(v2054)
  t463 = extract<15:8>(v2054)
  t464 = extract<63:56>(v2058)
  t465 = extract<55:48>(v2058)
  t466 = extract<47:40>(v2058)
  t467 = extract<39:32>(v2058)
  t468 = extract<31:24>(v2058)
  t469 = extract<23:16>(v2058)
  t470 = extract<15:8>(v2058)
  t471 = extract<63:56>(v2056)
  t472 = extract<55:48>(v2056)
  t473 = extract<47:40>(v2056)
  t474 = extract<39:32>(v2056)
  t475 = extract<31:24>(v2056)
  t476 = extract<23:16>(v2056)
  t477 = extract<15:8>(v2056)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2053)
  t486 = extract<55:48>(v2053)
  t487 = extract<47:40>(v2053)
  t488 = extract<39:32>(v2053)
  t489 = extract<31:24>(v2053)
  t490 = extract<23:16>(v2053)
  t491 = extract<15:8>(v2053)
  t492 = extract<63:56>(v2055)
  t493 = extract<55:48>(v2055)
  t494 = extract<47:40>(v2055)
  t495 = extract<39:32>(v2055)
  t496 = extract<31:24>(v2055)
  t497 = extract<23:16>(v2055)
  t498 = extract<15:8>(v2055)
  t499 = extract<63:56>(v2057)
  t500 = extract<55:48>(v2057)
  t501 = extract<47:40>(v2057)
  t502 = extract<39:32>(v2057)
  t503 = extract<31:24>(v2057)
  t504 = extract<23:16>(v2057)
  t505 = extract<15:8>(v2057)
  t506 = extract<63:56>(v2403)
  t507 = extract<55:48>(v2403)
  t508 = extract<47:40>(v2403)
  t509 = extract<39:32>(v2403)
  t510 = extract<31:24>(v2403)
  t511 = extract<23:16>(v2403)
  t512 = extract<15:8>(v2403)
  t513 = extract<63:56>(v2059)
  t514 = extract<55:48>(v2059)
  t515 = extract<47:40>(v2059)
  t516 = extract<39:32>(v2059)
  t517 = extract<31:24>(v2059)
  t518 = extract<23:16>(v2059)
  t519 = extract<15:8>(v2059)
  t520 = extract<63:56>(v2049)
  t521 = extract<55:48>(v2049)
  t522 = extract<47:40>(v2049)
  t523 = extract<39:32>(v2049)
  t524 = extract<31:24>(v2049)
  t525 = extract<23:16>(v2049)
  t526 = extract<15:8>(v2049)
  t527 = extract<63:56>(v3409)
  t528 = extract<55:48>(v3409)
  t529 = extract<47:40>(v3409)
  t530 = extract<39:32>(v3409)
  t531 = extract<31:24>(v3409)
  t532 = extract<23:16>(v3409)
  t533 = extract<15:8>(v3409)
  t534 = extract<31:0>(v3494)
  t535 = (v3500 & 0x7fffff)
  t536 = extract<63:56>(v3511)
  t537 = extract<55:48>(v3511)
  t538 = extract<47:40>(v3511)
  t539 = extract<39:32>(v3511)
  t540 = extract<31:24>(v3511)
  t541 = extract<23:16>(v3511)
  t542 = extract<15:8>(v3511)
  t543 = extract<31:0>((v3526 + v3494))
  t544 = (v3530 & 0x7fffff)
  t545 = extract<31:0>(v3543)
  t546 = (v3550 & 0x7fffff)
  t547 = (v3503 - v3533)
  t548 = (extract<31:0>(v3600) + extract<31:0>(v3591))
  t549 = (extract<31:0>(v3565) + extract<31:0>(v3587))
  t550 = extract<31:0>((v3617 + v3543))
  t551 = (v3625 & 0x7fffff)
  t552 = (v3553 - v3630)
  t553 = extract<31:0>((v3494 + v3526))
  t554 = (v3655 + 0x8)
  t555 = (extract<31:0>(v3494) + extract<31:0>(v3526))
  t556 = (v3667 + 0x4)
  t557 = (v3616 & 0x7fffff)
  t558 = (extract<31:0>(v3699) & extract<31:0>(v3587))
  t559 = (v3701 | extract<31:0>(v3653))
  t560 = extract<31:0>((v3710 + v3608))
  t561 = extract<63:56>(v3749)
  t562 = extract<55:48>(v3749)
  t563 = extract<47:40>(v3749)
  t564 = extract<39:32>(v3749)
  t565 = extract<31:24>(v3749)
  t566 = extract<23:16>(v3749)
  t567 = extract<15:8>(v3749)
  t568 = extract<63:56>(v3775)
  t569 = extract<55:48>(v3775)
  t570 = extract<47:40>(v3775)
  t571 = extract<39:32>(v3775)
  t572 = extract<31:24>(v3775)
  t573 = extract<23:16>(v3775)
  t574 = extract<15:8>(v3775)
  t575 = (v3658 & 0x7fffff)
  t576 = (v3796 - 0x8)
  t577 = (v3625 + extract<31:0>(v3819))
  t578 = (v3821 & 0x7fffff)
  t579 = (extract<31:0>(v3860) & extract<31:0>(v3819))
  t580 = (v3862 + v3728)
  t581 = extract<63:56>(v3893)
  t582 = extract<55:48>(v3893)
  t583 = extract<47:40>(v3893)
  t584 = extract<39:32>(v3893)
  t585 = extract<31:24>(v3893)
  t586 = extract<23:16>(v3893)
  t587 = extract<15:8>(v3893)
  t588 = extract<63:56>(v3917)
  t589 = extract<55:48>(v3917)
  t590 = extract<47:40>(v3917)
  t591 = extract<39:32>(v3917)
  t592 = extract<31:24>(v3917)
  t593 = extract<23:16>(v3917)
  t594 = extract<15:8>(v3917)
  t595 = (v3676 & 0x7fffff)
  t596 = (v4002 - v3533)
  t597 = ((v3616 + extract<31:0>(v3543)) + zext<?>(v4012))
  t598 = (v4018 & 0x7fffff)
  t599 = (v4043 - v3630)
  t600 = ((v3709 + v3607) + zext<?>(v4053))
  t601 = extract<63:56>(v4276)
  t602 = extract<55:48>(v4276)
  t603 = extract<47:40>(v4276)
  t604 = extract<39:32>(v4276)
  t605 = extract<31:24>(v4276)
  t606 = extract<23:16>(v4276)
  t607 = extract<15:8>(v4276)
  t608 = extract<63:56>(v4100)
  t609 = extract<55:48>(v4100)
  t610 = extract<47:40>(v4100)
  t611 = extract<39:32>(v4100)
  t612 = extract<31:24>(v4100)
  t613 = extract<23:16>(v4100)
  t614 = extract<15:8>(v4100)
  t615 = (v4505 - v4512)
  t616 = (extract<31:0>(v4551) & extract<31:0>(v4452))
  t617 = extract<63:56>(v4596)
  t618 = extract<55:48>(v4596)
  t619 = extract<47:40>(v4596)
  t620 = extract<39:32>(v4596)
  t621 = extract<31:24>(v4595)
  t622 = extract<23:16>(v4595)
  t623 = extract<15:8>(v4595)
  t624 = extract<63:56>(v4940)
  t625 = extract<55:48>(v4940)
  t626 = extract<47:40>(v4940)
  t627 = extract<39:32>(v4940)
  t628 = extract<31:24>(v4940)
  t629 = extract<23:16>(v4940)
  t630 = extract<15:8>(v4940)
  t631 = extract<63:56>(v5008)
  t632 = extract<55:48>(v5008)
  t633 = extract<47:40>(v5008)
  t634 = extract<39:32>(v5008)
  t635 = extract<31:24>(v5008)
  t636 = extract<23:16>(v5008)
  t637 = extract<15:8>(v5008)
  t638 = extract<63:56>(v5029)
  t639 = extract<55:48>(v5029)
  t640 = extract<47:40>(v5029)
  t641 = extract<39:32>(v5029)
  t642 = extract<31:24>(v5029)
  t643 = extract<23:16>(v5029)
  t644 = extract<15:8>(v5029)
  t645 = extract<31:0>(v4553)
  t646 = -(v5066)
  t647 = (v5071 & 0x7fffff)
  t648 = extract<31:0>((v5059 + v5094))
  t649 = -(v5096)
  t650 = (v5101 & 0x7fffff)
  t651 = (extract<31:0>(v5133) & extract<31:0>(v5094))
  t652 = (v5135 | extract<31:0>(v5131))
  t653 = extract<63:56>(v5153)
  t654 = extract<55:48>(v5153)
  t655 = extract<47:40>(v5153)
  t656 = extract<39:32>(v5153)
  t657 = extract<31:24>(v5153)
  t658 = extract<23:16>(v5153)
  t659 = extract<15:8>(v5153)
  t660 = extract<63:56>(v5168)
  t661 = extract<55:48>(v5168)
  t662 = extract<47:40>(v5168)
  t663 = extract<39:32>(v5168)
  t664 = extract<31:24>(v5168)
  t665 = extract<23:16>(v5168)
  t666 = extract<15:8>(v5168)
  t667 = extract<31:0>(v5168)
  t668 = (v5183 >> 0x17)
  t669 = (v5194 & 0x7fffff)
  t670 = (v5207 - extract<31:0>(v5069))
  t671 = extract<63:56>(v5069)
  t672 = extract<55:48>(v5069)
  t673 = extract<47:40>(v5069)
  t674 = extract<39:32>(v5069)
  t675 = extract<31:24>(v5069)
  t676 = extract<23:16>(v5069)
  t677 = extract<15:8>(v5069)
  t678 = (v5210 & 0x7fffff)
  t679 = (v5199 - v5234)
  t680 = extract<31:0>(v5259)
  t681 = (v5261 - v5096)
  t682 = extract<31:0>((v5265 + v5187))
  t683 = (v5273 & 0x7fffff)
  t684 = (v5186 - v5278)
  t685 = (v5264 & 0x7fffff)
  t686 = (extract<31:0>(v5317) & extract<31:0>(v5259))
  t687 = (v5319 | extract<31:0>(v5301))
  t688 = (v5143 + extract<31:0>(v5050))
  t689 = (v5327 - v5335)
  t690 = (v5210 - 0x1)
  t691 = (v5353 & 0x7fffff)
  t692 = (v5234 - v5363)
  t693 = extract<63:56>(v5414)
  t694 = extract<55:48>(v5414)
  t695 = extract<47:40>(v5414)
  t696 = extract<39:32>(v5414)
  t697 = extract<31:24>(v5414)
  t698 = extract<23:16>(v5414)
  t699 = extract<15:8>(v5414)
  t700 = extract<63:56>(v5427)
  t701 = extract<55:48>(v5427)
  t702 = extract<47:40>(v5427)
  t703 = extract<39:32>(v5427)
  t704 = extract<31:24>(v5427)
  t705 = extract<23:16>(v5427)
  t706 = extract<15:8>(v5427)
  t707 = extract<63:56>(v5440)
  t708 = extract<55:48>(v5440)
  t709 = extract<47:40>(v5440)
  t710 = extract<39:32>(v5440)
  t711 = extract<31:24>(v5440)
  t712 = extract<23:16>(v5440)
  t713 = extract<15:8>(v5440)
  t714 = extract<31:0>((v5386 + v5274))
  t715 = (v5470 - 0x1)
  t716 = (v5473 & 0x7fffff)
  t717 = (v5278 - v5481)
  t718 = ((((~(v5380) & ~(v5384)) == 1) ? 0x1 : 0x0) | (((~(v5491) & ~(v5495)) == 1) ? 0x1 : 0x0))
  t719 = zext<?>(v5506)
  t720 = (v5507 + v5344)
  t721 = (v5510 - 0x1)
  t722 = (v5519 >> 0x11)
  t723 = (v5527 & 0x1)
  t724 = extract<31:0>((0x1 + v5219))
  t725 = (v5543 & 0x7fffff)
  t726 = extract<63:56>(v5554)
  t727 = extract<55:48>(v5554)
  t728 = extract<47:40>(v5554)
  t729 = extract<39:32>(v5554)
  t730 = extract<31:24>(v5553)
  t731 = extract<23:16>(v5553)
  t732 = extract<15:8>(v5553)
  t733 = (extract<31:0>(v5059) + extract<31:0>(v5572))
  t734 = extract<63:56>(v5575)
  t735 = extract<55:48>(v5575)
  t736 = extract<47:40>(v5575)
  t737 = extract<39:32>(v5575)
  t738 = extract<31:24>(v5574)
  t739 = extract<23:16>(v5574)
  t740 = extract<15:8>(v5574)
  t741 = (v5574 & 0x7fffff)
  t742 = (extract<31:0>(v5603) & extract<31:0>(v5572))
  t743 = (v5605 + extract<31:0>(v5050))
  t744 = extract<63:56>(v5614)
  t745 = extract<55:48>(v5614)
  t746 = extract<47:40>(v5614)
  t747 = extract<39:32>(v5614)
  t748 = extract<31:24>(v5613)
  t749 = extract<23:16>(v5613)
  t750 = extract<15:8>(v5613)
  t751 = (v5613 >> 0x11)
  t752 = (v5635 & 0x1)
  t753 = ((extract<7:0>(v5643) & (((v5966 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535))))) ^ (((v5966 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5643) & extract<7:0>(v5535)) ^ extract<7:0>(v5535)))))
  t754 = zext<?>(v5999)
  t755 = (v6731 - v6738)
  t756 = extract<63:56>(v6801)
  t757 = extract<55:48>(v6801)
  t758 = extract<47:40>(v6801)
  t759 = extract<39:32>(v6801)
  t760 = extract<31:24>(v6801)
  t761 = extract<23:16>(v6801)
  t762 = extract<15:8>(v6801)
  t763 = extract<63:56>(v6820)
  t764 = extract<55:48>(v6820)
  t765 = extract<47:40>(v6820)
  t766 = extract<39:32>(v6820)
  t767 = extract<31:24>(v6820)
  t768 = extract<23:16>(v6820)
  t769 = extract<15:8>(v6820)
  t770 = extract<63:56>(v6888)
  t771 = extract<55:48>(v6888)
  t772 = extract<47:40>(v6888)
  t773 = extract<39:32>(v6888)
  t774 = extract<31:24>(v6888)
  t775 = extract<23:16>(v6888)
  t776 = extract<15:8>(v6888)
  t777 = extract<63:56>(v7002)
  t778 = extract<55:48>(v7002)
  t779 = extract<47:40>(v7002)
  t780 = extract<39:32>(v7002)
  t781 = extract<31:24>(v7002)
  t782 = extract<23:16>(v7002)
  t783 = extract<15:8>(v7002)
  t784 = extract<63:56>(v7253)
  t785 = extract<55:48>(v7253)
  t786 = extract<47:40>(v7253)
  t787 = extract<39:32>(v7253)
  t788 = extract<31:24>(v7253)
  t789 = extract<23:16>(v7253)
  t790 = extract<15:8>(v7253)
  t791 = extract<63:56>(v7604)
  t792 = extract<55:48>(v7604)
  t793 = extract<47:40>(v7604)
  t794 = extract<39:32>(v7604)
  t795 = extract<31:24>(v7604)
  t796 = extract<23:16>(v7604)
  t797 = extract<15:8>(v7604)
  t798 = extract<63:56>(v7635)
  t799 = extract<55:48>(v7635)
  t800 = extract<47:40>(v7635)
  t801 = extract<39:32>(v7635)
  t802 = extract<31:24>(v7635)
  t803 = extract<23:16>(v7635)
  t804 = extract<15:8>(v7635)
  t805 = extract<63:56>(v7738)
  t806 = extract<55:48>(v7738)
  t807 = extract<47:40>(v7738)
  t808 = extract<39:32>(v7738)
  t809 = extract<31:24>(v7738)
  t810 = extract<23:16>(v7738)
  t811 = extract<15:8>(v7738)
  t812 = extract<63:56>(v7773)
  t813 = extract<55:48>(v7773)
  t814 = extract<47:40>(v7773)
  t815 = extract<39:32>(v7773)
  t816 = extract<31:24>(v7773)
  t817 = extract<23:16>(v7773)
  t818 = extract<15:8>(v7773)
  t819 = extract<63:56>(v7816)
  t820 = extract<55:48>(v7816)
  t821 = extract<47:40>(v7816)
  t822 = extract<39:32>(v7816)
  t823 = extract<31:24>(v7816)
  t824 = extract<23:16>(v7816)
  t825 = extract<15:8>(v7816)
  t826 = extract<63:56>(v7974)
  t827 = extract<55:48>(v7974)
  t828 = extract<47:40>(v7974)
  t829 = extract<39:32>(v7974)
  t830 = extract<31:24>(v7974)
  t831 = extract<23:16>(v7974)
  t832 = extract<15:8>(v7974)
  t833 = extract<63:56>(v8005)
  t834 = extract<55:48>(v8005)
  t835 = extract<47:40>(v8005)
  t836 = extract<39:32>(v8005)
  t837 = extract<31:24>(v8005)
  t838 = extract<23:16>(v8005)
  t839 = extract<15:8>(v8005)
  t840 = extract<63:56>(v8094)
  t841 = extract<55:48>(v8094)
  t842 = extract<47:40>(v8094)
  t843 = extract<39:32>(v8094)
  t844 = extract<31:24>(v8094)
  t845 = extract<23:16>(v8094)
  t846 = extract<15:8>(v8094)
  t847 = extract<63:56>(v8115)
  t848 = extract<55:48>(v8115)
  t849 = extract<47:40>(v8115)
  t850 = extract<39:32>(v8115)
  t851 = extract<31:24>(v8115)
  t852 = extract<23:16>(v8115)
  t853 = extract<15:8>(v8115)
  t854 = extract<63:56>(v8169)
  t855 = extract<55:48>(v8169)
  t856 = extract<47:40>(v8169)
  t857 = extract<39:32>(v8169)
  t858 = extract<31:24>(v8169)
  t859 = extract<23:16>(v8169)
  t860 = extract<15:8>(v8169)
  t861 = extract<31:0>(v8195)
  t862 = (v8329 & 0x3ff800)
  t863 = extract<63:56>(v8195)
  t864 = extract<55:48>(v8195)
  t865 = extract<47:40>(v8195)
  t866 = extract<39:32>(v8195)
  t867 = extract<31:24>(v8195)
  t868 = extract<23:16>(v8195)
  t869 = extract<15:8>(v8195)
  t870 = (v8342 & 0x7ff)
  t871 = (0x9 * v8356)
  t872 = (v8332 >> 0xb)
  t873 = (0x9 * v8411)
  t874 = (v8421 << 0xb)
  t875 = (v8404 + v8430)
  t876 = (v8404 & 0x3fffff)
  t877 = (v8479 & 0x3fffff)
  t878 = extract<63:56>(v8499)
  t879 = extract<55:48>(v8499)
  t880 = extract<47:40>(v8499)
  t881 = extract<39:32>(v8499)
  t882 = extract<31:24>(v8498)
  t883 = extract<23:16>(v8498)
  t884 = extract<15:8>(v8498)
  t885 = extract<31:24>(v8356)
  t886 = extract<23:16>(v8356)
  t887 = extract<15:8>(v8356)
  t888 = extract<7:0>(v8356)
  t889 = extract<31:24>(v8411)
  t890 = extract<23:16>(v8411)
  t891 = extract<15:8>(v8411)
  t892 = (0x3ff800 & extract<31:0>(v8618))
  t893 = (extract<31:0>(v8618) & 0x7ff)
  t894 = (0x9 * v8633)
  t895 = extract<63:56>(v8646)
  t896 = extract<55:48>(v8646)
  t897 = extract<47:40>(v8646)
  t898 = extract<39:32>(v8646)
  t899 = extract<31:24>(v8645)
  t900 = extract<23:16>(v8645)
  t901 = extract<15:8>(v8645)
  t902 = (v8421 >> 0xb)
  t903 = (v8625 >> 0xb)
  t904 = extract<31:24>(v8728)
  t905 = extract<23:16>(v8728)
  t906 = extract<15:8>(v8728)
  t907 = (0x9 * v8728)
  t908 = (v8745 << 0xb)
  t909 = extract<63:56>(v8753)
  t910 = extract<55:48>(v8753)
  t911 = extract<47:40>(v8753)
  t912 = extract<39:32>(v8753)
  t913 = extract<31:24>(v8752)
  t914 = extract<23:16>(v8752)
  t915 = extract<15:8>(v8752)
  t916 = (v8404 - v8490)
  t917 = extract<31:0>(v8840)
  t918 = (((~(v8834) & ~(v8838)) == 1) ? 0x1 : 0x0)
  t919 = (v8490 - v8498)
  t920 = extract<31:0>(v8869)
  t921 = (((~(v8863) & ~(v8867)) == 1) ? 0x1 : 0x0)
  t922 = (v8661 + v8645)
  t923 = (v8903 + v8752)
  t924 = (v8922 + v8842)
  t925 = (v8951 + v8871)
  t926 = extract<31:24>(v8960)
  t927 = extract<23:16>(v8960)
  t928 = extract<15:8>(v8960)
  t929 = extract<63:56>(v8983)
  t930 = extract<55:48>(v8983)
  t931 = extract<47:40>(v8983)
  t932 = extract<39:32>(v8983)
  t933 = extract<31:24>(v8983)
  t934 = extract<23:16>(v8983)
  t935 = extract<15:8>(v8983)
  t936 = extract<31:0>(v9025)
  t937 = (v9032 & 0x7ff)
  t938 = (extract<31:0>(v9025) >> 0xb)
  t939 = (v9045 * 0x9)
  t940 = (0x9 * v9037)
  t941 = extract<31:24>(v9060)
  t942 = extract<23:16>(v9060)
  t943 = extract<15:8>(v9060)
  t944 = extract<31:24>((v8960 & 0x3fffff))
  t945 = extract<23:16>((v8960 & 0x3fffff))
  t946 = extract<15:8>((v8960 & 0x3fffff))
  t947 = (v8960 & 0x3fffff)
  t948 = (v8745 >> 0xb)
  t949 = (v8645 & 0x3fffff)
  t950 = (v8645 - v9234)
  t951 = extract<31:0>(v9257)
  t952 = extract<31:0>((v9224 + v9298))
  t953 = (v9300 & 0x3fffff)
  t954 = (v9234 - v9303)
  t955 = (v8661 + v8752)
  t956 = (v9336 + v8645)
  t957 = (v9345 + extract<31:0>(v8840))
  t958 = (v9362 + extract<31:0>(v8869))
  t959 = (v9371 & 0x3fffff)
  t960 = (v9303 - v9382)
  t961 = (v9212 + v9060)
  t962 = (v9055 << 0xb)
  t963 = (v9495 + extract<31:0>(v9257))
  t964 = (v9528 + extract<31:0>(v9326))
  t965 = (v9545 + v9512)
  t966 = extract<63:56>(v9573)
  t967 = extract<55:48>(v9573)
  t968 = extract<47:40>(v9573)
  t969 = extract<39:32>(v9573)
  t970 = extract<31:24>(v9573)
  t971 = extract<23:16>(v9573)
  t972 = extract<15:8>(v9573)
  t973 = extract<63:56>(v9586)
  t974 = extract<55:48>(v9586)
  t975 = extract<47:40>(v9586)
  t976 = extract<39:32>(v9586)
  t977 = extract<31:24>(v9586)
  t978 = extract<23:16>(v9586)
  t979 = extract<15:8>(v9586)
  t980 = extract<63:56>(v9599)
  t981 = extract<55:48>(v9599)
  t982 = extract<47:40>(v9599)
  t983 = extract<39:32>(v9599)
  t984 = extract<31:24>(v9599)
  t985 = extract<23:16>(v9599)
  t986 = extract<15:8>(v9599)
  t987 = extract<63:56>(v9612)
  t988 = extract<55:48>(v9612)
  t989 = extract<47:40>(v9612)
  t990 = extract<39:32>(v9612)
  t991 = extract<31:24>(v9612)
  t992 = extract<23:16>(v9612)
  t993 = extract<15:8>(v9612)
  t994 = extract<63:56>(v9625)
  t995 = extract<55:48>(v9625)
  t996 = extract<47:40>(v9625)
  t997 = extract<39:32>(v9625)
  t998 = extract<31:24>(v9625)
  t999 = extract<23:16>(v9625)
  t1000 = extract<15:8>(v9625)
  t1001 = extract<63:56>(v9638)
  t1002 = extract<55:48>(v9638)
  t1003 = extract<47:40>(v9638)
  t1004 = extract<39:32>(v9638)
  t1005 = extract<31:24>(v9638)
  t1006 = extract<23:16>(v9638)
  t1007 = extract<15:8>(v9638)
  t1008 = extract<63:56>(v9651)
  t1009 = extract<55:48>(v9651)
  t1010 = extract<47:40>(v9651)
  t1011 = extract<39:32>(v9651)
  t1012 = extract<31:24>(v9651)
  t1013 = extract<23:16>(v9651)
  t1014 = extract<15:8>(v9651)
  t1015 = extract<63:56>(v9664)
  t1016 = extract<55:48>(v9664)
  t1017 = extract<47:40>(v9664)
  t1018 = extract<39:32>(v9664)
  t1019 = extract<31:24>(v9664)
  t1020 = extract<23:16>(v9664)
  t1021 = extract<15:8>(v9664)
  t1022 = extract<63:56>(v9677)
  t1023 = extract<55:48>(v9677)
  t1024 = extract<47:40>(v9677)
  t1025 = extract<39:32>(v9677)
  t1026 = extract<31:24>(v9677)
  t1027 = extract<23:16>(v9677)
  t1028 = extract<15:8>(v9677)
  t1029 = extract<63:56>(v9690)
  t1030 = extract<55:48>(v9690)
  t1031 = extract<47:40>(v9690)
  t1032 = extract<39:32>(v9690)
  t1033 = extract<31:24>(v9690)
  t1034 = extract<23:16>(v9690)
  t1035 = extract<15:8>(v9690)
  t1036 = ((v9554 + extract<31:0>(v9405)) + zext<?>(v9565))
  t1037 = extract<63:56>(v9712)
  t1038 = extract<55:48>(v9712)
  t1039 = extract<47:40>(v9712)
  t1040 = extract<39:32>(v9712)
  t1041 = extract<31:24>(v9712)
  t1042 = extract<23:16>(v9712)
  t1043 = extract<15:8>(v9712)
  t1044 = extract<63:56>(v9844)
  t1045 = extract<55:48>(v9844)
  t1046 = extract<47:40>(v9844)
  t1047 = extract<39:32>(v9844)
  t1048 = extract<31:24>(v9844)
  t1049 = extract<23:16>(v9844)
  t1050 = extract<15:8>(v9844)
  t1051 = extract<63:56>(v10132)
  t1052 = extract<55:48>(v10132)
  t1053 = extract<47:40>(v10132)
  t1054 = extract<39:32>(v10132)
  t1055 = extract<31:24>(v10132)
  t1056 = extract<23:16>(v10132)
  t1057 = extract<15:8>(v10132)
  t1058 = extract<7:0>(v10423)
  t1059 = (0x2 * extract<7:0>(v10423))
  t1060 = (0x3 * extract<7:0>(v10423))
  t1061 = (0x4 * extract<7:0>(v10423))
  t1062 = (0x5 * extract<7:0>(v10423))
  t1063 = (0x6 * extract<7:0>(v10423))
  t1064 = (0x7 * extract<7:0>(v10423))
  t1065 = (0x8 * extract<7:0>(v10423))
  t1066 = (0x9 * extract<7:0>(v10423))
  t1067 = (0xa * extract<7:0>(v10423))
  t1068 = (0xb * extract<7:0>(v10423))
  t1069 = (0xc * extract<7:0>(v10423))
  t1070 = (0xd * extract<7:0>(v10423))
  t1071 = (0xe * extract<7:0>(v10423))
  t1072 = (0xf * extract<7:0>(v10423))
  t1073 = (0x10 * extract<7:0>(v10423))
  t1074 = (0x11 * extract<7:0>(v10423))
  t1075 = (0x12 * extract<7:0>(v10423))
  t1076 = (0x13 * extract<7:0>(v10423))
  t1077 = (0x14 * extract<7:0>(v10423))
  t1078 = (0x15 * extract<7:0>(v10423))
  t1079 = (0x16 * extract<7:0>(v10423))
  t1080 = (0x17 * extract<7:0>(v10423))
  t1081 = (0x18 * extract<7:0>(v10423))
  t1082 = (0x19 * extract<7:0>(v10423))
  t1083 = (0x1a * extract<7:0>(v10423))
  t1084 = (0x1b * extract<7:0>(v10423))
  t1085 = (0x1c * extract<7:0>(v10423))
  t1086 = (0x1d * extract<7:0>(v10423))
  t1087 = (0x1e * extract<7:0>(v10423))
  t1088 = (0x1f * extract<7:0>(v10423))
  t1089 = (0x20 * extract<7:0>(v10423))
  t1090 = (0x21 * extract<7:0>(v10423))
  t1091 = (0x22 * extract<7:0>(v10423))
  t1092 = (0x23 * extract<7:0>(v10423))
  t1093 = (0x24 * extract<7:0>(v10423))
  t1094 = (0x25 * extract<7:0>(v10423))
  t1095 = (0x26 * extract<7:0>(v10423))
  t1096 = (0x27 * extract<7:0>(v10423))
  t1097 = (0x28 * extract<7:0>(v10423))
  t1098 = (0x29 * extract<7:0>(v10423))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423f1990: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142875329: mov rbp, rsp
    rbp = v2770;

    // 0x142875333: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14287533f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142875347: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142875395: add rdx, rax
    rdx = v2859;

    // 0x1428753a1: mov r13, rsi
    r13 = v2805;

    // 0x1428753ae: mov rdx, r9
    rdx = v2921;

    // 0x1428753b5: mov rax, rsi
    rax = v2805;

    // 0x1428753b8: mov r8, rsi
    r8 = v2805;

    // 0x1428753cd: mov rdi, r15
    rdi = v2963;

    // 0x1428753db: add rdi, r11
    rdi = v2976;

    // 0x1428753de: mov r14, rdi
    r14 = v2980;

    // 0x1428753e1: add rdi, rdx
    rdi = v2927;

    // 0x142875440: mov rax, r8
    rax = v2936;

    // 0x142875457: mov rax, rdx
    rax = v3007;

    // 0x1428754c9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x1428754cd: mov rsi, qword ptr [rdi + 0xe8]
    rsi = v2051;

    // 0x14287550a: imul r11, rsi
    r11 = t1;

    // 0x142875513: mov esi, r11d
    rsi = t2;

    // 0x142875516: and esi, edx
    rsi = t3;

    // 0x142875518: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x14287552d: imul r14, rax
    r14 = t4;

    // 0x142875531: lea ecx, [r14 + r11]
    rcx = t5;

    // 0x142875535: and ecx, edx
    rcx = t6;

    // 0x142875537: mov r9, r11
    r9 = v3494;

    // 0x14287553a: shr r9, 0x17
    r9 = t7;

    // 0x14287553e: mov eax, r9d
    rax = t8;

    // 0x142875541: and eax, edx
    rax = t9;

    // 0x142875548: mov rdx, r14
    rdx = v3526;

    // 0x14287554b: shr rdx, 0x17
    rdx = t10;

    // 0x142875554: seta r12b
    r12 = t11;

    // 0x142875558: mov rsi, r11
    rsi = v3494;

    // 0x14287555b: shr rsi, 0x2e
    rsi = t12;

    // 0x14287555f: mov r10, r14
    r10 = v3526;

    // 0x142875562: shr r10, 0x2e
    r10 = t13;

    // 0x142875566: add r10d, esi
    r10 = t14;

    // 0x142875569: add edx, r12d
    rdx = t15;

    // 0x14287556c: lea r15d, [rdx + r9]
    r15 = t16;

    // 0x142875570: mov ebx, r15d
    rbx = t16;

    // 0x142875573: and ebx, edi
    rbx = t17;

    // 0x14287557a: seta r13b
    r13 = t18;

    // 0x14287557e: lea edi, [r11 + r14]
    rdi = t19;

    // 0x142875582: add edi, 8
    rdi = t20;

    // 0x142875585: add r11d, r14d
    r11 = t21;

    // 0x142875588: add r11d, 4
    r11 = t22;

    // 0x142875595: sete r14b
    r14 = t23;

    // 0x142875599: and r14d, r12d
    r14 = t24;

    // 0x14287559c: or r14d, r13d
    r14 = t25;

    // 0x14287559f: mov rax, r15
    rax = v3626;

    // 0x1428755a2: shl rax, 0x17
    rax = t26;

    // 0x1428755a6: lea r8, [rcx + rax]
    r8 = t27;

    // 0x1428755aa: lea eax, [r14 + r10]
    rax = t28;

    // 0x1428755ae: mov rsi, rax
    rsi = v3729;

    // 0x1428755b1: shl rsi, 0x2e
    rsi = t29;

    // 0x1428755bf: and r8, r13
    r8 = t30;

    // 0x1428755c2: or r8, rsi
    r8 = t31;

    // 0x1428755d6: imul rsi, r8
    rsi = t32;

    // 0x1428755da: mov r8, qword ptr [rbp - 0x38]
    r8 = v2673;

    // 0x1428755de: add rsi, qword ptr [r8 + 0x48]
    rsi = t33;

    // 0x1428755ee: and edi, esi
    rdi = t34;

    // 0x1428755f5: setb sil
    rsi = t35;

    // 0x1428755f9: add r15d, esi
    r15 = t36;

    // 0x1428755fc: mov r12, r15
    r12 = v3822;

    // 0x1428755ff: shl r12, 0x17
    r12 = t37;

    // 0x142875603: or rdi, r12
    rdi = t38;

    // 0x142875610: sete r12b
    r12 = t39;

    // 0x142875614: and r12d, esi
    r12 = t40;

    // 0x142875617: add r12d, eax
    r12 = t41;

    // 0x14287561a: shl r12, 0x2e
    r12 = t42;

    // 0x14287561e: and rdi, r13
    rdi = t43;

    // 0x142875621: or rdi, r12
    rdi = t44;

    // 0x142875632: imul rax, rdi
    rax = t45;

    // 0x142875636: add rax, qword ptr [r8 + 0xf8]
    rax = t46;

    // 0x142875650: mov r15, qword ptr [rbp - 8]
    r15 = v2807;

    // 0x142875675: mov r12, rdi
    r12 = v3985;

    // 0x142875684: and r11d, esi
    r11 = t47;

    // 0x14287568a: adc edx, r9d
    rdx = t48;

    // 0x14287568d: mov eax, edx
    rax = t48;

    // 0x14287568f: shl rdx, 0x17
    rdx = t49;

    // 0x142875693: or r11, rdx
    r11 = t50;

    // 0x142875696: and eax, esi
    rax = t51;

    // 0x14287569a: adc r14d, r10d
    r14 = t52;

    // 0x14287569d: shl r14, 0x2e
    r14 = t53;

    // 0x1428756a1: and r11, r13
    r11 = t54;

    // 0x1428756ab: sub r11, rax
    r11 = t55;

    // 0x1428756ae: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x1428756b2: mov r13, r8
    r13 = v3773;

    // 0x1428756bf: mov rdx, rcx
    rdx = v4092;

    // 0x1428756c2: mov r8, rcx
    r8 = v4092;

    // 0x1428756c5: xor rdx, rax
    rdx = t56;

    // 0x1428756c8: imul rdx, rax
    rdx = t57;

    // 0x1428756cc: mov rcx, rdx
    rcx = v4109;

    // 0x1428756cf: shr rcx, 0x3c
    rcx = t58;

    // 0x1428756d3: mov rsi, rdx
    rsi = v4109;

    // 0x1428756d6: shr rsi, 0x20
    rsi = t59;

    // 0x1428756da: shr rsi, cl
    rsi = t60;

    // 0x1428756dd: add r11, r14
    r11 = t61;

    // 0x1428756e0: xor rsi, rdx
    rsi = t62;

    // 0x1428756e3: imul rsi, rax
    rsi = t63;

    // 0x1428756e7: mov rdi, rsi
    rdi = v4153;

    // 0x1428756f4: mov rdx, r8
    rdx = v4100;

    // 0x1428756f7: xor rdx, rax
    rdx = t64;

    // 0x1428756fa: imul rdx, rax
    rdx = t65;

    // 0x1428756fe: mov rcx, rdx
    rcx = v4170;

    // 0x142875701: shr rcx, 0x3c
    rcx = t66;

    // 0x142875705: mov r9, rdx
    r9 = v4170;

    // 0x142875708: shr r9, 0x20
    r9 = t67;

    // 0x14287570c: shr r9, cl
    r9 = t68;

    // 0x14287570f: xor r9, rdx
    r9 = t69;

    // 0x14287571c: mov rsi, r8
    rsi = v4100;

    // 0x14287571f: xor rsi, rdx
    rsi = t70;

    // 0x142875722: imul rsi, rdx
    rsi = t71;

    // 0x142875726: mov rcx, rsi
    rcx = v4217;

    // 0x142875729: shr rcx, 0x3c
    rcx = t72;

    // 0x14287572d: mov r10, rsi
    r10 = v4217;

    // 0x142875730: shr r10, 0x20
    r10 = t73;

    // 0x142875734: shr r10, cl
    r10 = t74;

    // 0x142875737: imul r9, rax
    r9 = t75;

    // 0x14287573b: xor r10, rsi
    r10 = t76;

    // 0x14287573e: imul r10, rdx
    r10 = t77;

    // 0x14287574d: xor rdi, r9
    rdi = t78;

    // 0x142875761: add rdx, rdi
    rdx = t79;

    // 0x142875764: xor r10, r9
    r10 = t80;

    // 0x142875773: xor rax, r10
    rax = t81;

    // 0x142875776: setne cl
    rcx = t82;

    // 0x14287578e: mov r10, r8
    r10 = v4100;

    // 0x142875791: xor r10, rsi
    r10 = t83;

    // 0x142875794: imul r10, rsi
    r10 = t84;

    // 0x142875798: mov rcx, r10
    rcx = v4362;

    // 0x14287579b: shr rcx, 0x3c
    rcx = t85;

    // 0x14287579f: mov rbx, r10
    rbx = v4362;

    // 0x1428757a2: shr rbx, 0x20
    rbx = t86;

    // 0x1428757a6: shr rbx, cl
    rbx = t87;

    // 0x1428757a9: xor rbx, r10
    rbx = t88;

    // 0x1428757ac: imul rbx, rsi
    rbx = t89;

    // 0x1428757b0: xor rbx, r9
    rbx = t90;

    // 0x1428757bf: xor rcx, rbx
    rcx = t91;

    // 0x1428757c2: setne sil
    rsi = t92;

    // 0x1428757cc: or rcx, rax
    rcx = t93;

    // 0x1428757cf: sete bl
    rbx = t94;

    // 0x1428757dc: mov rsi, r8
    rsi = v4100;

    // 0x1428757df: xor rsi, rax
    rsi = t95;

    // 0x1428757e2: imul rsi, rax
    rsi = t96;

    // 0x1428757e6: mov rcx, rsi
    rcx = v4465;

    // 0x1428757e9: shr rcx, 0x3c
    rcx = t97;

    // 0x1428757ed: mov r10, rsi
    r10 = v4465;

    // 0x1428757f0: shr r10, 0x20
    r10 = t98;

    // 0x1428757f4: shr r10, cl
    r10 = t99;

    // 0x1428757f7: xor r10, rsi
    r10 = t100;

    // 0x1428757fa: imul r10, rax
    r10 = t101;

    // 0x1428757fe: xor r10, r9
    r10 = t102;

    // 0x142875812: setne sil
    rsi = t103;

    // 0x14287581a: sete cl
    rcx = t104;

    // 0x14287581d: mov rdi, rcx
    rdi = v4549;

    // 0x142875820: mov r12, qword ptr [r13 + 0x30]
    r12 = v2050;

    // 0x14287582e: mov rsi, r12
    rsi = v4553;

    // 0x142875831: xor rsi, rax
    rsi = t105;

    // 0x142875834: imul rsi, rax
    rsi = t106;

    // 0x142875838: mov rcx, rsi
    rcx = v4566;

    // 0x14287583b: shr rcx, 0x3c
    rcx = t107;

    // 0x14287583f: mov r10, rsi
    r10 = v4566;

    // 0x142875842: shr r10, 0x20
    r10 = t108;

    // 0x142875846: shr r10, cl
    r10 = t109;

    // 0x142875849: and edi, ebx
    rdi = t110;

    // 0x142875852: xor r10, rsi
    r10 = t111;

    // 0x142875855: imul r10, rax
    r10 = t112;

    // 0x142875863: mov rsi, r12
    rsi = v4553;

    // 0x142875866: xor rsi, rax
    rsi = t113;

    // 0x142875869: imul rsi, rax
    rsi = t114;

    // 0x14287586d: mov rcx, rsi
    rcx = v4636;

    // 0x142875870: shr rcx, 0x3c
    rcx = t115;

    // 0x142875874: mov r9, rsi
    r9 = v4636;

    // 0x142875877: shr r9, 0x20
    r9 = t116;

    // 0x14287587b: shr r9, cl
    r9 = t117;

    // 0x14287587e: xor r9, rsi
    r9 = t118;

    // 0x142875881: imul r9, rax
    r9 = t119;

    // 0x142875885: xor r10, r9
    r10 = t120;

    // 0x142875892: xor rax, r10
    rax = t121;

    // 0x14287589f: mov rbx, r12
    rbx = v4553;

    // 0x1428758a2: xor rbx, rsi
    rbx = t122;

    // 0x1428758a5: imul rbx, rsi
    rbx = t123;

    // 0x1428758a9: mov rcx, rbx
    rcx = v4703;

    // 0x1428758ac: shr rcx, 0x3c
    rcx = t124;

    // 0x1428758b0: mov r10, rbx
    r10 = v4703;

    // 0x1428758b3: shr r10, 0x20
    r10 = t125;

    // 0x1428758b7: shr r10, cl
    r10 = t126;

    // 0x1428758ba: xor r10, rbx
    r10 = t127;

    // 0x1428758bd: imul r10, rsi
    r10 = t128;

    // 0x1428758c1: xor r10, r9
    r10 = t129;

    // 0x1428758ce: mov rbx, r12
    rbx = v4553;

    // 0x1428758d1: xor rbx, rsi
    rbx = t130;

    // 0x1428758d4: imul rbx, rsi
    rbx = t131;

    // 0x1428758d8: mov rcx, rbx
    rcx = v4761;

    // 0x1428758db: shr rcx, 0x3c
    rcx = t132;

    // 0x1428758df: mov r14, rbx
    r14 = v4761;

    // 0x1428758e2: shr r14, 0x20
    r14 = t133;

    // 0x1428758e6: shr r14, cl
    r14 = t134;

    // 0x1428758f3: xor rcx, r10
    rcx = t135;

    // 0x1428758f6: or rcx, rax
    rcx = t136;

    // 0x1428758f9: xor r14, rbx
    r14 = t137;

    // 0x1428758fc: imul r14, rsi
    r14 = t138;

    // 0x142875900: xor r14, r9
    r14 = t139;

    // 0x14287590d: xor rsi, r14
    rsi = t140;

    // 0x142875910: imul rdx, rdi
    rdx = t141;

    // 0x142875917: mov r11, qword ptr [rbp - 0x30]
    r11 = v2846;

    // 0x14287592f: sub rax, rdx
    rax = t142;

    // 0x142875938: or rsi, rcx
    rsi = t143;

    // 0x14287593b: sete dil
    rdi = t144;

    // 0x142875949: mov r10, r12
    r10 = v4553;

    // 0x14287594c: xor r10, rsi
    r10 = t145;

    // 0x14287594f: imul r10, rsi
    r10 = t146;

    // 0x142875953: mov rcx, r10
    rcx = v4900;

    // 0x142875956: shr rcx, 0x3c
    rcx = t147;

    // 0x14287595a: mov r8, r10
    r8 = v4900;

    // 0x14287595d: shr r8, 0x20
    r8 = t148;

    // 0x142875961: shr r8, cl
    r8 = t149;

    // 0x142875964: xor r8, r10
    r8 = t150;

    // 0x142875967: imul r8, rsi
    r8 = t151;

    // 0x14287596b: xor r8, r9
    r8 = t152;

    // 0x142875975: add rax, rdx
    rax = v4833;

    // 0x142875978: mov rcx, r8
    rcx = v4940;

    // 0x14287597b: sub rcx, rax
    rcx = t153;

    // 0x142875988: add rdx, rcx
    rdx = t154;

    // 0x142875999: add rdx, rax
    rdx = v4958;

    // 0x1428759aa: sub rax, rdx
    rax = t155;

    // 0x1428759b4: mov r13, r12
    r13 = v4553;

    // 0x1428759b7: shr r13, 0x2e
    r13 = t156;

    // 0x1428759bb: mov r11, r12
    r11 = v4553;

    // 0x1428759be: shr r11, 0x17
    r11 = t157;

    // 0x1428759c2: mov eax, r12d
    rax = t158;

    // 0x1428759c5: mov rcx, r12
    rcx = v4553;

    // 0x1428759c8: neg eax
    rax = t159;

    // 0x1428759d1: setne dl
    rdx = t160;

    // 0x1428759d4: lea r12d, [r11 + rdx]
    r12 = t161;

    // 0x1428759d8: mov r9d, r12d
    r9 = t161;

    // 0x1428759db: neg r9d
    r9 = t162;

    // 0x1428759ea: setne r10b
    r10 = t163;

    // 0x1428759ee: sete bl
    rbx = t164;

    // 0x1428759f1: and ebx, edx
    rbx = t165;

    // 0x1428759f3: or ebx, r10d
    rbx = t166;

    // 0x1428759f6: mov r8, qword ptr [rbp - 0x38]
    r8 = v2673;

    // 0x1428759fa: mov rdx, qword ptr [r8 + 8]
    rdx = v2048;

    // 0x142875a0f: imul rax, rdx
    rax = t167;

    // 0x142875a1a: mov r9d, eax
    r9 = t168;

    // 0x142875a1d: shr r9d, 0x17
    r9 = t169;

    // 0x142875a21: mov r15d, eax
    r15 = t170;

    // 0x142875a29: and r15d, edx
    r15 = t171;

    // 0x142875a2c: mov r14d, eax
    r14 = t172;

    // 0x142875a2f: sub r14d, ecx
    r14 = t173;

    // 0x142875a32: mov r10, rcx
    r10 = v5069;

    // 0x142875a3c: mov esi, r14d
    rsi = t173;

    // 0x142875a3f: and esi, edx
    rsi = t174;

    // 0x142875a4b: seta dl
    rdx = t175;

    // 0x142875a4e: mov eax, edx
    rax = t176;

    // 0x142875a50: sub eax, r12d
    rax = t177;

    // 0x142875a53: lea r15d, [rax + r9]
    r15 = t178;

    // 0x142875a57: mov edi, r15d
    rdi = t178;

    // 0x142875a5a: and edi, ecx
    rdi = t179;

    // 0x142875a61: seta cl
    rcx = t180;

    // 0x142875a6c: sete r12b
    r12 = t181;

    // 0x142875a70: and r12d, edx
    r12 = t182;

    // 0x142875a73: or r12d, ecx
    r12 = t183;

    // 0x142875a76: add ebx, r13d
    rbx = t184;

    // 0x142875a79: sub r12d, ebx
    r12 = t185;

    // 0x142875a7c: dec r14d
    r14 = t186;

    // 0x142875a84: and r14d, ebx
    r14 = t187;

    // 0x142875a8c: seta al
    rax = t188;

    // 0x142875a8f: mov rdx, qword ptr [r8]
    rdx = v2710;

    // 0x142875a99: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x142875aa7: mov rdx, qword ptr [r8 + 0x150]
    rdx = v2403;

    // 0x142875ab5: mov rdx, qword ptr [r8 + 0x158]
    rdx = v2059;

    // 0x142875ac0: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x142875ad8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3472;

    // 0x142875adc: mov r9, qword ptr [rbp - 0x70]
    r9 = v2891;

    // 0x142875ae4: lea ecx, [rax + r15]
    rcx = t189;

    // 0x142875ae8: dec ecx
    rcx = t190;

    // 0x142875aea: and ecx, ebx
    rcx = t191;

    // 0x142875aee: seta cl
    rcx = t192;

    // 0x142875af1: or al, cl
    rax = t193;

    // 0x142875af3: movzx eax, al
    rax = t194;

    // 0x142875af6: add eax, r12d
    rax = t195;

    // 0x142875af9: dec eax
    rax = t196;

    // 0x142875afb: shr eax, 0x11
    rax = t197;

    // 0x142875afe: and eax, 1
    rax = t198;

    // 0x142875b01: lea edx, [r10 + 1]
    rdx = t199;

    // 0x142875b07: and edx, ebx
    rdx = t200;

    // 0x142875b10: sete cl
    rcx = t201;

    // 0x142875b13: add r11d, ecx
    r11 = t202;

    // 0x142875b29: sete dl
    rdx = t203;

    // 0x142875b2c: and edx, ecx
    rdx = t204;

    // 0x142875b2e: add edx, r13d
    rdx = t205;

    // 0x142875b38: mov edi, edx
    rdi = t205;

    // 0x142875b3a: shr edi, 0x11
    rdi = t206;

    // 0x142875b3d: and edi, 1
    rdi = t207;

    // 0x142875b40: mov r14d, edi
    r14 = t207;

    // 0x142875b43: and r14b, al
    r14 = t208;

    // 0x142875b46: xor r14b, al
    r14 = t209;

    // 0x142875b49: shl r15, 0x17
    r15 = t210;

    // 0x142875b4d: or rsi, r15
    rsi = t211;

    // 0x142875b50: shl r12, 0x2e
    r12 = t212;

    // 0x142875b5e: and rsi, rax
    rsi = t213;

    // 0x142875b61: or rsi, r12
    rsi = t214;

    // 0x142875b6e: mov r9, rsi
    r9 = v5697;

    // 0x142875b71: xor r9, r12
    r9 = t215;

    // 0x142875b74: imul r9, r12
    r9 = t216;

    // 0x142875b78: mov rcx, r9
    rcx = v5715;

    // 0x142875b7b: shr rcx, 0x3c
    rcx = t217;

    // 0x142875b7f: mov rax, r9
    rax = v5715;

    // 0x142875b82: shr rax, 0x20
    rax = t218;

    // 0x142875b86: shr rax, cl
    rax = t219;

    // 0x142875b93: mov r13, rsi
    r13 = v5697;

    // 0x142875b96: xor r13, rdx
    r13 = t220;

    // 0x142875b99: imul r13, rdx
    r13 = t221;

    // 0x142875b9d: mov rcx, r13
    rcx = v5755;

    // 0x142875ba0: shr rcx, 0x3c
    rcx = t222;

    // 0x142875ba4: mov r15, r13
    r15 = v5755;

    // 0x142875ba7: shr r15, 0x20
    r15 = t223;

    // 0x142875bab: shr r15, cl
    r15 = t224;

    // 0x142875bae: xor rax, r9
    rax = t225;

    // 0x142875bb1: imul rax, r12
    rax = t226;

    // 0x142875bb5: xor r15, r13
    r15 = t227;

    // 0x142875bb8: imul r15, rdx
    r15 = t228;

    // 0x142875bbc: xor rax, r15
    rax = t229;

    // 0x142875bc9: xor rdx, rax
    rdx = t230;

    // 0x142875bd6: mov r9, rsi
    r9 = v5697;

    // 0x142875bd9: xor r9, rax
    r9 = t231;

    // 0x142875bdc: imul r9, rax
    r9 = t232;

    // 0x142875be0: mov rcx, r9
    rcx = v5833;

    // 0x142875be3: shr rcx, 0x3c
    rcx = t233;

    // 0x142875be7: mov r12, r9
    r12 = v5833;

    // 0x142875bea: shr r12, 0x20
    r12 = t234;

    // 0x142875bee: shr r12, cl
    r12 = t235;

    // 0x142875bf1: xor r12, r9
    r12 = t236;

    // 0x142875bf4: imul r12, rax
    r12 = t237;

    // 0x142875bf8: xor r12, r15
    r12 = t238;

    // 0x142875c05: xor rax, r12
    rax = t239;

    // 0x142875c08: or rax, rdx
    rax = t240;

    // 0x142875c15: xor rsi, rdx
    rsi = t241;

    // 0x142875c18: imul rsi, rdx
    rsi = t242;

    // 0x142875c1c: mov rcx, rsi
    rcx = v5905;

    // 0x142875c1f: shr rcx, 0x3c
    rcx = t243;

    // 0x142875c23: mov r9, rsi
    r9 = v5905;

    // 0x142875c26: shr r9, 0x20
    r9 = t244;

    // 0x142875c2a: shr r9, cl
    r9 = t245;

    // 0x142875c2d: xor r9, rsi
    r9 = t246;

    // 0x142875c30: imul r9, rdx
    r9 = t247;

    // 0x142875c34: xor r9, r15
    r9 = t248;

    // 0x142875c41: xor rcx, r9
    rcx = t249;

    // 0x142875c44: or rcx, rax
    rcx = t250;

    // 0x142875c4e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4261;

    // 0x142875c59: not r14b
    r14 = t251;

    // 0x142875c5c: setne al
    rax = t252;

    // 0x142875c5f: and al, r14b
    rax = t253;

    // 0x142875c62: and dil, al
    rdi = t254;

    // 0x142875c65: xor dil, al
    rdi = t255;

    // 0x142875c68: movzx eax, dil
    rax = t256;

    // 0x142875c76: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5029;

    // 0x142875c8b: mov rsi, r9
    rsi = v5972;

    // 0x142875c8e: xor rsi, rdx
    rsi = v6027;

    // 0x142875c95: mov rcx, rsi
    rcx = v6038;

    // 0x142875c9c: mov rax, rsi
    rax = v6038;

    // 0x142875ca6: mov r14, qword ptr [rbp - 0x20]
    r14 = v5008;

    // 0x142875cb4: sub r15, r14
    r15 = t257;

    // 0x142875cb7: sub r15, r10
    r15 = v6071;

    // 0x142875ccb: mov rdi, r9
    rdi = v5972;

    // 0x142875cce: xor rdi, rsi
    rdi = v6098;

    // 0x142875cd5: mov rcx, rdi
    rcx = v6109;

    // 0x142875cdc: mov rdx, rdi
    rdx = v6109;

    // 0x142875cfa: mov rdi, r9
    rdi = v5972;

    // 0x142875cfd: xor rdi, rsi
    rdi = v6156;

    // 0x142875d04: mov rcx, rdi
    rcx = v6167;

    // 0x142875d0b: mov r11, rdi
    r11 = v6167;

    // 0x142875d39: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3985;

    // 0x142875d42: mov r12, qword ptr [rbp - 8]
    r12 = v2807;

    // 0x142875d51: or rdx, rcx
    rdx = v6198;

    // 0x142875d61: mov rdi, r9
    rdi = v5972;

    // 0x142875d68: xor rdi, rsi
    rdi = v6260;

    // 0x142875d6f: mov rcx, rdi
    rcx = v6282;

    // 0x142875d76: mov r11, rdi
    r11 = v6282;

    // 0x142875db7: xor r9, rdx
    r9 = v6370;

    // 0x142875dbe: mov rcx, r9
    rcx = v6379;

    // 0x142875dc5: mov rdi, r9
    rdi = v6379;

    // 0x142875de0: mov rdx, rdi
    rdx = v6419;

    // 0x142875de3: sub rdx, r14
    rdx = t258;

    // 0x142875de6: sub rdx, r10
    rdx = v6439;

    // 0x142875de9: sub rdx, r15
    rdx = v6447;

    // 0x142875df6: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5440;

    // 0x142875dfd: mov rdi, r9
    rdi = v6465;

    // 0x142875e00: xor rdi, rsi
    rdi = t259;

    // 0x142875e03: imul rdi, rsi
    rdi = t260;

    // 0x142875e07: mov rcx, rdi
    rcx = v6476;

    // 0x142875e0a: shr rcx, 0x3c
    rcx = t261;

    // 0x142875e0e: mov rax, rdi
    rax = v6476;

    // 0x142875e11: shr rax, 0x20
    rax = t262;

    // 0x142875e15: shr rax, cl
    rax = t263;

    // 0x142875e22: add r11, rdx
    r11 = t264;

    // 0x142875e25: xor rax, rdi
    rax = t265;

    // 0x142875e28: imul rax, rsi
    rax = t266;

    // 0x142875e36: mov rsi, r9
    rsi = v6465;

    // 0x142875e39: xor rsi, rdx
    rsi = t267;

    // 0x142875e3c: imul rsi, rdx
    rsi = t268;

    // 0x142875e40: mov rcx, rsi
    rcx = v6537;

    // 0x142875e43: shr rcx, 0x3c
    rcx = t269;

    // 0x142875e47: mov rdi, rsi
    rdi = v6537;

    // 0x142875e4a: shr rdi, 0x20
    rdi = t270;

    // 0x142875e4e: shr rdi, cl
    rdi = t271;

    // 0x142875e51: xor rdi, rsi
    rdi = t272;

    // 0x142875e54: imul rdi, rdx
    rdi = t273;

    // 0x142875e58: xor rdi, rax
    rdi = t274;

    // 0x142875e65: xor rdx, rdi
    rdx = t275;

    // 0x142875e72: mov rdi, r9
    rdi = v6465;

    // 0x142875e75: xor rdi, rsi
    rdi = t276;

    // 0x142875e78: imul rdi, rsi
    rdi = t277;

    // 0x142875e7c: mov rcx, rdi
    rcx = v6604;

    // 0x142875e7f: shr rcx, 0x3c
    rcx = t278;

    // 0x142875e83: mov r14, rdi
    r14 = v6604;

    // 0x142875e86: shr r14, 0x20
    r14 = t279;

    // 0x142875e8a: shr r14, cl
    r14 = t280;

    // 0x142875e8d: xor r14, rdi
    r14 = t281;

    // 0x142875e90: imul r14, rsi
    r14 = t282;

    // 0x142875e94: xor r14, rax
    r14 = t283;

    // 0x142875ea1: xor rcx, r14
    rcx = t284;

    // 0x142875ea8: or rcx, rdx
    rcx = t285;

    // 0x142875eab: sete dl
    rdx = t286;

    // 0x142875eb8: mov rdi, r9
    rdi = v6465;

    // 0x142875ebb: xor rdi, rsi
    rdi = t287;

    // 0x142875ebe: imul rdi, rsi
    rdi = t288;

    // 0x142875ec2: mov rcx, rdi
    rcx = v6684;

    // 0x142875ec5: shr rcx, 0x3c
    rcx = t289;

    // 0x142875ec9: mov r14, rdi
    r14 = v6684;

    // 0x142875ecc: shr r14, 0x20
    r14 = t290;

    // 0x142875ed0: shr r14, cl
    r14 = t291;

    // 0x142875ed3: and dl, bl
    rdx = t292;

    // 0x142875ed5: xor r14, rdi
    r14 = t293;

    // 0x142875ed8: imul r14, rsi
    r14 = t294;

    // 0x142875edc: xor r14, rax
    r14 = t295;

    // 0x142875ef1: sete sil
    rsi = t296;

    // 0x142875efa: mov r8, rsi
    r8 = v6754;

    // 0x142875f1b: mov rdx, r9
    rdx = v6465;

    // 0x142875f1e: imul rdi, r9
    rdi = t297;

    // 0x142875f2f: add rdi, rcx
    rdi = v6787;

    // 0x142875f36: add rcx, r9
    rcx = v6465;

    // 0x142875f4a: xor rdx, rsi
    rdx = t298;

    // 0x142875f4d: imul rdx, rsi
    rdx = t299;

    // 0x142875f51: mov rcx, rdx
    rcx = v6848;

    // 0x142875f54: shr rcx, 0x3c
    rcx = t300;

    // 0x142875f58: mov rdi, rdx
    rdi = v6848;

    // 0x142875f5b: shr rdi, 0x20
    rdi = t301;

    // 0x142875f5f: shr rdi, cl
    rdi = t302;

    // 0x142875f62: xor rdi, rdx
    rdi = t303;

    // 0x142875f65: imul rdi, rsi
    rdi = t304;

    // 0x142875f69: xor rdi, rax
    rdi = t305;

    // 0x142875f73: mov rax, rdi
    rax = v6888;

    // 0x142875f76: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5008;

    // 0x142875f7a: sub rax, rsi
    rax = t306;

    // 0x142875f7d: sub rax, r10
    rax = v6910;

    // 0x142875f80: sub rax, r15
    rax = v6918;

    // 0x142875f83: sub rax, r11
    rax = v6926;

    // 0x142875f90: add rcx, rax
    rcx = t307;

    // 0x142875f93: mov rax, rsi
    rax = v6908;

    // 0x142875f96: add rax, qword ptr [rbp - 0x140]
    rax = t308;

    // 0x142875f9d: add rax, r10
    rax = v6954;

    // 0x142875fa0: add rax, r15
    rax = v6962;

    // 0x142875fa3: add rax, r11
    rax = v6970;

    // 0x142875fb0: add rdx, rax
    rdx = t309;

    // 0x142875fb3: mov r15, r8
    r15 = v6761;

    // 0x142875fba: add rdx, rcx
    rdx = v6988;

    // 0x142875fce: mov rax, qword ptr [rbp - 0xf8]
    rax = v5153;

    // 0x142875fd5: imul rcx, rax
    rcx = t310;

    // 0x142875fd9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5414;

    // 0x142875fe0: sub rcx, rdx
    rcx = t311;

    // 0x142875fe3: mov r9, qword ptr [rbp - 0x110]
    r9 = v4596;

    // 0x142875fea: imul rcx, r9
    rcx = t312;

    // 0x142875fee: add rcx, rdx
    rcx = t313;

    // 0x142875ffb: imul rdx, rax
    rdx = t314;

    // 0x142876009: imul rdi, rax
    rdi = t315;

    // 0x142876017: imul rsi, rax
    rsi = t316;

    // 0x14287601b: mov r14, qword ptr [rbp - 0x108]
    r14 = v4986;

    // 0x142876022: mov rax, r14
    rax = v7071;

    // 0x142876025: mov r11, qword ptr [rbp - 0x118]
    r11 = v4841;

    // 0x14287602c: or rax, r11
    rax = v7075;

    // 0x14287602f: mov r10, qword ptr [rbp - 0x100]
    r10 = v5168;

    // 0x142876036: sub r10, rcx
    r10 = t317;

    // 0x14287603d: sub rdx, rcx
    rdx = t318;

    // 0x142876040: sub rdi, rcx
    rdi = t319;

    // 0x142876043: sub rsi, rcx
    rsi = t320;

    // 0x142876046: add rcx, r10
    rcx = v7045;

    // 0x142876049: sub rdx, r10
    rdx = v7098;

    // 0x14287604c: sub rdi, r10
    rdi = v7106;

    // 0x14287604f: sub rsi, r10
    rsi = v7114;

    // 0x142876052: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6003;

    // 0x14287605d: add rcx, rdx
    rcx = v7122;

    // 0x142876060: mov r10, rdi
    r10 = v7138;

    // 0x142876063: sub r10, rdx
    r10 = v7168;

    // 0x142876066: sub rsi, rdx
    rsi = v7146;

    // 0x142876069: mov rdx, r10
    rdx = v7170;

    // 0x142876070: add rcx, rdx
    rcx = v7160;

    // 0x142876073: sub rsi, rdx
    rsi = v7178;

    // 0x142876076: sub r10, rdx
    r10 = v7170;

    // 0x142876079: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6352;

    // 0x142876081: add rcx, rsi
    rcx = v7192;

    // 0x142876084: sub r10, rsi
    r10 = v7208;

    // 0x142876092: add r10, rcx
    r10 = v7222;

    // 0x14287609c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5575;

    // 0x1428760a3: shl rcx, 0x17
    rcx = t321;

    // 0x1428760a7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5554;

    // 0x1428760ae: or rdx, rcx
    rdx = t322;

    // 0x1428760bb: and rdx, rcx
    rdx = t323;

    // 0x1428760be: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5614;

    // 0x1428760c5: shl rcx, 0x2e
    rcx = t324;

    // 0x1428760c9: or rdx, rcx
    rdx = t325;

    // 0x1428760cc: mov r10, rdx
    r10 = v7308;

    // 0x1428760cf: mov rcx, r9
    rcx = v7039;

    // 0x1428760d2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5069;

    // 0x1428760d9: imul rcx, rsi
    rcx = t326;

    // 0x1428760e7: imul rdx, rcx
    rdx = t327;

    // 0x1428760f5: imul rbx, rcx
    rbx = t328;

    // 0x1428760f9: add rdx, rsi
    rdx = t329;

    // 0x1428760fc: mov rcx, rbx
    rcx = v7333;

    // 0x1428760ff: sub rcx, rsi
    rcx = t330;

    // 0x14287610c: imul rsi, r10
    rsi = t331;

    // 0x14287611a: imul r8, r10
    r8 = t332;

    // 0x14287611e: add rsi, rcx
    rsi = t333;

    // 0x142876121: add r8, rcx
    r8 = t334;

    // 0x142876128: mov r9, r11
    r9 = v7075;

    // 0x14287612b: add rdx, rsi
    rdx = v7337;

    // 0x14287612e: sub rbx, rsi
    rbx = v7333;

    // 0x142876131: sub r8, rsi
    r8 = v7375;

    // 0x142876134: mov rcx, rbx
    rcx = v7397;

    // 0x142876137: mov r10, r14
    r10 = v7071;

    // 0x14287613e: add rdx, rcx
    rdx = v7389;

    // 0x142876141: sub r8, rcx
    r8 = v7405;

    // 0x142876144: sub rbx, rcx
    rbx = v7397;

    // 0x14287614b: add rdx, r8
    rdx = v7421;

    // 0x14287614e: sub rbx, r8
    rbx = v7437;

    // 0x142876151: mov r14, rbx
    r14 = v7457;

    // 0x14287615e: mov rsi, qword ptr [rbp - 8]
    rsi = v2807;

    // 0x142876171: or r8, qword ptr [rbp - 0x88]
    r8 = v3955;

    // 0x142876178: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4327;

    // 0x14287617c: or rsi, qword ptr [rbp - 0x78]
    rsi = t335;

    // 0x142876180: mov r11, qword ptr [rbp - 0x18]
    r11 = v4425;

    // 0x142876184: or r11, rsi
    r11 = t336;

    // 0x142876187: mov rsi, rdi
    rsi = v7216;

    // 0x14287618a: or rsi, r15
    rsi = v6996;

    // 0x14287618d: or r8, rsi
    r8 = v7491;

    // 0x142876190: mov rbx, r8
    rbx = v7525;

    // 0x142876197: mov r8, rax
    r8 = v7077;

    // 0x14287619a: or r8, r11
    r8 = v7509;

    // 0x14287619d: mov rdi, r9
    rdi = v7387;

    // 0x1428761a0: or rdi, r13
    rdi = v6245;

    // 0x1428761a3: or r11, rdi
    r11 = v7509;

    // 0x1428761a6: or r11, r10
    r11 = v7563;

    // 0x1428761a9: or r11, r12
    r11 = v7570;

    // 0x1428761ac: or r11, rsi
    r11 = v7577;

    // 0x1428761af: mov r15, r11
    r15 = v7584;

    // 0x1428761b2: or rsi, r13
    rsi = v6245;

    // 0x1428761b9: add r14, rdx
    r14 = v7449;

    // 0x1428761cd: imul rdx, qword ptr [rbp - 0x90]
    rdx = t337;

    // 0x1428761d5: mov r9, qword ptr [rbp - 0x128]
    r9 = v3775;

    // 0x1428761dc: imul r9, rbx
    r9 = v7629;

    // 0x1428761e0: add r9, rdx
    r9 = t338;

    // 0x1428761f8: mov r9, qword ptr [rbp - 0x120]
    r9 = v4100;

    // 0x1428761ff: imul r10, r9
    r10 = t339;

    // 0x142876203: imul r8, r9
    r8 = t340;

    // 0x142876211: mov rbx, r8
    rbx = v7664;

    // 0x142876214: imul rbx, r11
    rbx = t341;

    // 0x142876218: add rbx, r10
    rbx = t342;

    // 0x14287621b: imul r8, rdx
    r8 = t343;

    // 0x142876229: imul rdx, r9
    rdx = t344;

    // 0x14287622d: imul r9, r11
    r9 = t345;

    // 0x142876231: add rdx, r8
    rdx = t346;

    // 0x142876234: add r9, r8
    r9 = t347;

    // 0x14287623b: add rbx, rdx
    rbx = v7676;

    // 0x14287623e: sub r9, rdx
    r9 = v7706;

    // 0x142876245: add r9, rbx
    r9 = v7718;

    // 0x142876259: imul rdx, r15
    rdx = t348;

    // 0x142876267: add r8, rdx
    r8 = t349;

    // 0x14287626a: imul r8, qword ptr [rbp - 0x68]
    r8 = t350;

    // 0x142876280: mov r10, qword ptr [rbp - 0x50]
    r10 = v3511;

    // 0x142876284: mov rdx, r10
    rdx = v7790;

    // 0x142876287: imul rdx, r15
    rdx = t351;

    // 0x14287628f: mov r14, rdx
    r14 = v7798;

    // 0x14287629c: mov r8, qword ptr [rbp - 0x58]
    r8 = v3409;

    // 0x1428762a0: imul rdx, r8
    rdx = t352;

    // 0x1428762a8: add rdx, r8
    rdx = v7806;

    // 0x1428762bc: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x1428762c4: mov r11, qword ptr [rbp - 0x28]
    r11 = v3472;

    // 0x1428762cb: mov r8, qword ptr [rbp - 0x110]
    r8 = v4596;

    // 0x1428762d2: or rax, r8
    rax = v7853;

    // 0x1428762d5: or rax, r12
    rax = v7855;

    // 0x1428762d8: imul rax, rdx
    rax = t353;

    // 0x1428762dc: add r11, rax
    r11 = t354;

    // 0x1428762e9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5972;

    // 0x1428762f1: sub rsi, r11
    rsi = t355;

    // 0x1428762ff: add rax, rsi
    rax = v7869;

    // 0x142876302: sub rdx, rax
    rdx = t356;

    // 0x142876305: sub r9, r11
    r9 = t355;

    // 0x142876308: lea rax, [r11 + rsi]
    rax = v7873;

    // 0x14287630c: sub r9, rsi
    r9 = v7928;

    // 0x14287630f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6352;

    // 0x142876317: add rax, rdx
    rax = v7936;

    // 0x14287631a: sub r9, rdx
    r9 = v7938;

    // 0x14287631d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6761;

    // 0x142876328: add r9, rax
    r9 = v7952;

    // 0x14287633c: imul rax, qword ptr [rbp - 0x48]
    rax = t357;

    // 0x142876341: mov r9, qword ptr [rbp - 8]
    r9 = v7525;

    // 0x142876345: imul r9, qword ptr [rbp - 0x98]
    r9 = v3917;

    // 0x14287634d: add r9, rax
    r9 = t358;

    // 0x142876354: mov r9, qword ptr [rbp - 0x10]
    r9 = v5427;

    // 0x142876358: sub rcx, r9
    rcx = t359;

    // 0x142876365: add rax, rcx
    rax = t360;

    // 0x142876376: imul rcx, r9
    rcx = t361;

    // 0x14287637a: sub rcx, rax
    rcx = v8050;

    // 0x142876381: add rcx, rax
    rcx = v8044;

    // 0x142876384: add r9, rcx
    r9 = v8024;

    // 0x14287638e: add rcx, r9
    rcx = v8074;

    // 0x142876398: mov rax, qword ptr [rbp - 0x70]
    rax = v6801;

    // 0x14287639c: imul rax, r8
    rax = t362;

    // 0x1428763a4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6820;

    // 0x1428763ab: sub rcx, rax
    rcx = t363;

    // 0x1428763ae: or rdi, qword ptr [rbp - 0x108]
    rdi = v4986;

    // 0x1428763b5: or rdi, r12
    rdi = v7154;

    // 0x1428763c3: add r14, r10
    r14 = v7790;

    // 0x1428763d0: imul r15, r10
    r15 = t364;

    // 0x1428763de: mov r8, rbx
    r8 = v7883;

    // 0x1428763e1: mov rsi, rbx
    rsi = v7883;

    // 0x1428763e4: xor rsi, rax
    rsi = v8199;

    // 0x1428763eb: mov rcx, rsi
    rcx = v8212;

    // 0x1428763f2: mov rdx, rsi
    rdx = v8212;

    // 0x142876409: xor r8, rsi
    r8 = v8248;

    // 0x142876410: mov rcx, r8
    rcx = v8257;

    // 0x142876417: mov rdi, r8
    rdi = v8257;

    // 0x14287644e: mov eax, r15d
    rax = t365;

    // 0x142876451: and eax, edi
    rax = t366;

    // 0x142876458: mov ecx, r15d
    rcx = t367;

    // 0x142876462: and ecx, ebx
    rcx = t368;

    // 0x14287646c: mov r9, rsi
    r9 = v8319;

    // 0x14287647e: imul r14d, ecx
    r14 = t369;

    // 0x142876482: mov esi, ecx
    rsi = t368;

    // 0x142876484: shr eax, 0xb
    rax = t370;

    // 0x14287648a: imul r8d, eax
    r8 = t371;

    // 0x14287648e: mov r11d, eax
    r11 = t370;

    // 0x142876491: mov edx, r8d
    rdx = t371;

    // 0x142876494: shl edx, 0xb
    rdx = t372;

    // 0x1428764a8: add eax, r14d
    rax = t369;

    // 0x1428764ab: mov ebx, eax
    rbx = t369;

    // 0x1428764ad: add eax, edx
    rax = t373;

    // 0x1428764b4: and ebx, edx
    rbx = t374;

    // 0x1428764b6: and eax, edx
    rax = t375;

    // 0x1428764bc: mov rax, r9
    rax = v8375;

    // 0x1428764f0: mov r9d, r11d
    r9 = t370;

    // 0x1428764ff: mov r11, r15
    r11 = v8195;

    // 0x142876502: shr r11, 0x16
    r11 = t376;

    // 0x142876506: and edi, r11d
    rdi = t377;

    // 0x142876509: and r11d, edx
    r11 = t378;

    // 0x142876511: imul edx, r11d
    rdx = t379;

    // 0x142876519: shr r8d, 0xb
    r8 = t380;

    // 0x142876546: mov edx, edi
    rdx = t377;

    // 0x142876548: shr edx, 0xb
    rdx = t381;

    // 0x142876550: imul edi, edx
    rdi = t382;

    // 0x142876553: mov r9d, edi
    r9 = t382;

    // 0x142876556: shl r9d, 0xb
    r9 = t383;

    // 0x142876561: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8447;

    // 0x142876587: seta al
    rax = t384;

    // 0x14287658a: mov r10d, eax
    r10 = t385;

    // 0x142876595: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8499;

    // 0x14287659b: seta al
    rax = t386;

    // 0x14287659e: mov ebx, eax
    rbx = t387;

    // 0x1428765a6: mov rax, qword ptr [rbp - 0x80]
    rax = v8601;

    // 0x1428765aa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8646;

    // 0x1428765ae: add eax, ecx
    rax = t379;

    // 0x1428765b0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8568;

    // 0x1428765b4: add ecx, r8d
    rcx = t380;

    // 0x1428765b7: add ecx, eax
    rcx = t388;

    // 0x1428765b9: mov rax, qword ptr [rbp - 0x78]
    rax = v8708;

    // 0x1428765bd: add eax, r9d
    rax = t383;

    // 0x1428765c0: add ecx, eax
    rcx = t389;

    // 0x1428765c2: mov r9, qword ptr [rbp - 0x150]
    r9 = v8682;

    // 0x1428765d0: add eax, ecx
    rax = t389;

    // 0x1428765d2: add eax, r10d
    rax = t390;

    // 0x1428765d5: add eax, ebx
    rax = t391;

    // 0x1428765dd: shl rax, 0x16
    rax = t392;

    // 0x1428765e1: or rsi, rax
    rsi = t393;

    // 0x1428765e8: mov r14, qword ptr [rbp - 0x158]
    r14 = v8319;

    // 0x1428765f9: mov rax, qword ptr [rbp - 0xb8]
    rax = v8195;

    // 0x142876603: shr rax, 0x2c
    rax = t394;

    // 0x142876607: mov r10d, eax
    r10 = t395;

    // 0x14287660f: and r10d, ecx
    r10 = t396;

    // 0x142876612: shr eax, 0xb
    rax = t397;

    // 0x142876618: imul eax, edx
    rax = t398;

    // 0x14287661b: imul edx, r10d
    rdx = t399;

    // 0x14287662c: mov edx, dword ptr [rbp - 0x50]
    rdx = t381;

    // 0x142876650: mov rdx, r14
    rdx = v9003;

    // 0x14287665f: mov ecx, dword ptr [rbp - 0x60]
    rcx = t370;

    // 0x14287668f: shr edi, 0xb
    rdi = t400;

    // 0x142876692: mov r11, qword ptr [rbp - 0x78]
    r11 = v8708;

    // 0x142876696: mov r12, qword ptr [rbp - 0x18]
    r12 = v8646;

    // 0x14287669a: add r11d, r12d
    r11 = t379;

    // 0x14287669d: mov edx, r11d
    rdx = t379;

    // 0x1428766a0: and edx, r14d
    rdx = t401;

    // 0x1428766a8: seta cl
    rcx = t402;

    // 0x1428766be: mov r9, qword ptr [rbp - 0x160]
    r9 = v8753;

    // 0x1428766c5: lea ecx, [r11 + r9]
    rcx = t403;

    // 0x1428766c9: and ecx, r14d
    rcx = t404;

    // 0x1428766d1: seta r14b
    r14 = t405;

    // 0x1428766d5: add r8d, dword ptr [rbp - 0x80]
    r8 = t380;

    // 0x1428766d9: add r8d, r9d
    r8 = t406;

    // 0x1428766dc: add r8d, r11d
    r8 = t407;

    // 0x1428766df: add r8d, dword ptr [rbp - 0x58]
    r8 = t407;

    // 0x1428766e3: add r8d, dword ptr [rbp - 0x134]
    r8 = t408;

    // 0x1428766ea: add r8d, dword ptr [rbp - 0x130]
    r8 = t409;

    // 0x1428766f6: and r8d, edx
    r8 = t410;

    // 0x1428766fe: seta dl
    rdx = t411;

    // 0x142876701: add eax, r10d
    rax = t398;

    // 0x142876704: add eax, dword ptr [rbp - 0x48]
    rax = t398;

    // 0x14287670d: add esi, eax
    rsi = t398;

    // 0x14287670f: add ebx, dword ptr [rbp - 0xb8]
    rbx = t399;

    // 0x142876715: add ebx, dword ptr [rbp - 0x68]
    rbx = t399;

    // 0x14287671c: add r13d, ebx
    r13 = t399;

    // 0x14287671f: add edi, dword ptr [rbp - 0x88]
    rdi = t400;

    // 0x142876725: add edi, dword ptr [rbp - 0x10]
    rdi = t400;

    // 0x142876728: add edi, r13d
    rdi = t412;

    // 0x14287672b: add edi, dword ptr [rbp - 0x98]
    rdi = t412;

    // 0x142876731: shl esi, 0xb
    rsi = t413;

    // 0x142876738: adc edi, dword ptr [rbp - 0x18]
    rdi = t414;

    // 0x14287673e: adc edi, r14d
    rdi = t415;

    // 0x142876741: add edi, esi
    rdi = t416;

    // 0x14287674a: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x14287674e: mov rax, qword ptr [rbp - 0xa8]
    rax = v7002;

    // 0x142876759: mov rax, qword ptr [rbp - 0x100]
    rax = v7253;

    // 0x142876765: mov rax, qword ptr [rbp - 0xf8]
    rax = v7604;

    // 0x142876771: mov rax, qword ptr [rbp - 0x128]
    rax = v7635;

    // 0x14287677d: mov rax, qword ptr [rbp - 0x120]
    rax = v7738;

    // 0x142876789: mov rax, qword ptr [rbp - 0xc0]
    rax = v8169;

    // 0x142876798: mov rax, qword ptr [rbp - 0xf0]
    rax = v7773;

    // 0x1428767a7: mov rax, qword ptr [rbp - 0xe8]
    rax = v7816;

    // 0x1428767b6: mov rax, qword ptr [rbp - 0xe0]
    rax = v7974;

    // 0x1428767c5: mov rax, qword ptr [rbp - 8]
    rax = v8005;

    // 0x1428767d1: adc edi, edx
    rdi = t417;

    // 0x1428767d3: mov rax, qword ptr [rbp - 0xc8]
    rax = v8094;

    // 0x1428767ec: and rax, qword ptr [rbp - 0x28]
    rax = t418;

    // 0x1428767f0: shl rdi, 0x2c
    rdi = t419;

    // 0x1428767f4: or rax, rdi
    rax = t420;

    // 0x1428767f7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8115;

    // 0x1428767fb: add rcx, qword ptr [rbp - 0x170]
    rcx = t421;

    // 0x142876802: add rcx, qword ptr [rbp - 0xd8]
    rcx = v9750;

    // 0x142876809: mov rsi, rcx
    rsi = v9758;

    // 0x142876816: imul rcx, rax
    rcx = t422;

    // 0x142876824: imul rdx, rax
    rdx = t423;

    // 0x142876832: sub rax, rsi
    rax = t424;

    // 0x142876835: add rcx, rax
    rcx = t425;

    // 0x142876838: add rdx, rax
    rdx = t426;

    // 0x14287683b: mov r15, qword ptr [rbp - 0x30]
    r15 = v6352;

    // 0x142876843: sub rdx, rcx
    rdx = v9798;

    // 0x142876846: add rcx, rsi
    rcx = v9766;

    // 0x142876853: add rax, rcx
    rax = t427;

    // 0x142876856: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6761;

    // 0x142876861: add rax, rdx
    rax = v9830;

    // 0x142876876: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5388;

    // 0x142876895: sub rsi, rax
    rsi = v9865;

    // 0x142876898: mov r12, qword ptr [rbp - 0x180]
    r12 = v5401;

    // 0x1428768af: add rdx, qword ptr [rbp - 0x188]
    rdx = t428;

    // 0x1428768b6: mov r14, qword ptr [rbp - 0x108]
    r14 = v4986;

    // 0x1428768c1: sub rsi, rdx
    rsi = v9889;

    // 0x1428768d1: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6003;

    // 0x1428768dc: mov r8, rsi
    r8 = v9931;

    // 0x1428768df: sub r8, rdi
    r8 = v9955;

    // 0x1428768ef: mov rbx, qword ptr [rbp - 0x168]
    rbx = v6245;

    // 0x1428768fa: mov r8, qword ptr [rbp - 0x178]
    r8 = v6419;

    // 0x142876904: sub r8, rdi
    r8 = v9983;

    // 0x142876907: sub r8, r9
    r8 = v9991;

    // 0x14287690a: mov r10, r8
    r10 = v9999;

    // 0x14287691a: add rsi, qword ptr [rbp - 0xd0]
    rsi = t429;

    // 0x142876925: sub rsi, rdi
    rsi = v10019;

    // 0x142876928: sub rsi, r9
    rsi = v10031;

    // 0x14287692b: sub rsi, r8
    rsi = v10039;

    // 0x142876938: add r10, rsi
    r10 = t430;

    // 0x14287693b: add rdx, rax
    rdx = v9875;

    // 0x14287693e: add rdx, rdi
    rdx = v9951;

    // 0x142876941: add rdx, r9
    rdx = v9977;

    // 0x142876944: add rdx, r8
    rdx = v10027;

    // 0x142876951: add rax, rdx
    rax = v10097;

    // 0x142876958: add rax, r10
    rax = v10099;

    // 0x14287695b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x142876966: add rcx, qword ptr [rbp - 0x190]
    rcx = t431;

    // 0x14287697e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4596;

    // 0x142876985: imul rax, rcx
    rax = t432;

    // 0x142876993: imul rdx, rcx
    rdx = t433;

    // 0x1428769a1: add rcx, rdx
    rcx = t434;

    // 0x1428769ac: sub rdx, rcx
    rdx = v10161;

    // 0x1428769b9: add rsi, rdx
    rsi = t435;

    // 0x1428769c0: sub rdx, rsi
    rdx = v10179;

    // 0x1428769cd: add rdi, rdx
    rdi = t436;

    // 0x1428769d4: sub rdx, rdi
    rdx = v10201;

    // 0x1428769e1: add r8, rdx
    r8 = t437;

    // 0x1428769e8: sub rdx, r8
    rdx = v10223;

    // 0x1428769f5: add r9, rdx
    r9 = t438;

    // 0x1428769fc: sub rdx, r9
    rdx = v10245;

    // 0x142876a09: add r10, rdx
    r10 = t439;

    // 0x142876a10: add rax, r12
    rax = t440;

    // 0x142876a13: add rax, rcx
    rax = v10289;

    // 0x142876a16: add rax, rsi
    rax = v10297;

    // 0x142876a19: add rax, rdi
    rax = v10305;

    // 0x142876a1c: add rax, r8
    rax = v10313;

    // 0x142876a1f: add rax, r9
    rax = v10321;

    // 0x142876a22: add rax, r10
    rax = v10329;

    // 0x142876a25: add rax, qword ptr [rbp - 0xa8]
    rax = t441;

    // 0x142876a36: add rcx, rax
    rcx = t442;

    // 0x142876a39: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x142876a44: pop rbp
    rbp = v2057;

    // 0x140428e2d: mov rsp, r12
    rsp = v10363;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9586;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9599;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9612;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9625;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9638;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9664;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9677;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9690;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9712;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9844;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140428e3d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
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
    *(uint8_t*)0x7fff001fee77 = t450;
    *(uint8_t*)0x7fff001fee76 = t451;
    *(uint8_t*)0x7fff001fee75 = t452;
    *(uint8_t*)0x7fff001fee74 = t453;
    *(uint8_t*)0x7fff001fee73 = t454;
    *(uint8_t*)0x7fff001fee72 = t455;
    *(uint8_t*)0x7fff001fee71 = t456;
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
    *(uint8_t*)0x7fff001fee97 = t457;
    *(uint8_t*)0x7fff001fee96 = t458;
    *(uint8_t*)0x7fff001fee95 = t459;
    *(uint8_t*)0x7fff001fee94 = t460;
    *(uint8_t*)0x7fff001fee93 = t461;
    *(uint8_t*)0x7fff001fee92 = t462;
    *(uint8_t*)0x7fff001fee91 = t463;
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
    *(uint8_t*)0x7fff001feecf = t464;
    *(uint8_t*)0x7fff001feece = t465;
    *(uint8_t*)0x7fff001feecd = t466;
    *(uint8_t*)0x7fff001feecc = t467;
    *(uint8_t*)0x7fff001feecb = t468;
    *(uint8_t*)0x7fff001feeca = t469;
    *(uint8_t*)0x7fff001feec9 = t470;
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
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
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
    *(uint8_t*)0x7fff001fef2f = t478;
    *(uint8_t*)0x7fff001fef2e = t479;
    *(uint8_t*)0x7fff001fef2d = t480;
    *(uint8_t*)0x7fff001fef2c = t481;
    *(uint8_t*)0x7fff001fef2b = t482;
    *(uint8_t*)0x7fff001fef2a = t483;
    *(uint8_t*)0x7fff001fef29 = t484;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t485;
    *(uint8_t*)0x7fff001fef3e = t486;
    *(uint8_t*)0x7fff001fef3d = t487;
    *(uint8_t*)0x7fff001fef3c = t488;
    *(uint8_t*)0x7fff001fef3b = t489;
    *(uint8_t*)0x7fff001fef3a = t490;
    *(uint8_t*)0x7fff001fef39 = t491;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t492;
    *(uint8_t*)0x7fff001fef46 = t493;
    *(uint8_t*)0x7fff001fef45 = t494;
    *(uint8_t*)0x7fff001fef44 = t495;
    *(uint8_t*)0x7fff001fef43 = t496;
    *(uint8_t*)0x7fff001fef42 = t497;
    *(uint8_t*)0x7fff001fef41 = t498;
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
    *(uint8_t*)0x7fff001fef67 = t499;
    *(uint8_t*)0x7fff001fef66 = t500;
    *(uint8_t*)0x7fff001fef65 = t501;
    *(uint8_t*)0x7fff001fef64 = t502;
    *(uint8_t*)0x7fff001fef63 = t503;
    *(uint8_t*)0x7fff001fef62 = t504;
    *(uint8_t*)0x7fff001fef61 = t505;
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
    *(uint8_t*)0x7fff001fef97 = t506;
    *(uint8_t*)0x7fff001fef96 = t507;
    *(uint8_t*)0x7fff001fef95 = t508;
    *(uint8_t*)0x7fff001fef94 = t509;
    *(uint8_t*)0x7fff001fef93 = t510;
    *(uint8_t*)0x7fff001fef92 = t511;
    *(uint8_t*)0x7fff001fef91 = t512;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t513;
    *(uint8_t*)0x7fff001fef9e = t514;
    *(uint8_t*)0x7fff001fef9d = t515;
    *(uint8_t*)0x7fff001fef9c = t516;
    *(uint8_t*)0x7fff001fef9b = t517;
    *(uint8_t*)0x7fff001fef9a = t518;
    *(uint8_t*)0x7fff001fef99 = t519;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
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

    // 0x14049ed02: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423f19a1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423f19b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142875328: push rbp
    *(uint8_t*)0x7fff001fee37 = t499;
    *(uint8_t*)0x7fff001fee36 = t500;
    *(uint8_t*)0x7fff001fee35 = t501;
    *(uint8_t*)0x7fff001fee34 = t502;
    *(uint8_t*)0x7fff001fee33 = t503;
    *(uint8_t*)0x7fff001fee32 = t504;
    *(uint8_t*)0x7fff001fee31 = t505;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14287533b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x14287534f: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x14287536c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf631ee786ffd3adc;

    // 0x142875373: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x142875398: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2891;

    // 0x1428753bb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x14287540e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x142875424: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142875461: cmp r11, r14
    *(bytes<0>*)<sym> = v2976;

    // 0x142875468: cmp rdx, r14
    *(bytes<0>*)<sym> = v3007;

    // 0x14287548e: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x68963aa;

    // 0x1428754be: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428754d4: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t527;
    *(uint8_t*)0x7fff001fedde = t528;
    *(uint8_t*)0x7fff001feddd = t529;
    *(uint8_t*)0x7fff001feddc = t530;
    *(uint8_t*)0x7fff001feddb = t531;
    *(uint8_t*)0x7fff001fedda = t532;
    *(uint8_t*)0x7fff001fedd9 = t533;
    *(uint64_t*)0x7fff001fedd8 = v3409;

    // 0x1428754d8: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x8dd054;

    // 0x1428754f8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3472;

    // 0x142875513: mov esi, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x142875516: and esi, edx
    *(bytes<0>*)<sym> = t535;

    // 0x14287551f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t536;
    *(uint8_t*)0x7fff001fede6 = t537;
    *(uint8_t*)0x7fff001fede5 = t538;
    *(uint8_t*)0x7fff001fede4 = t539;
    *(uint8_t*)0x7fff001fede3 = t540;
    *(uint8_t*)0x7fff001fede2 = t541;
    *(uint8_t*)0x7fff001fede1 = t542;
    *(uint64_t*)0x7fff001fede0 = v3511;

    // 0x142875531: lea ecx, [r14 + r11]
    *(bytes<0>*)<sym> = t543;

    // 0x142875535: and ecx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x14287553e: mov eax, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x142875541: and eax, edx
    *(bytes<0>*)<sym> = t546;

    // 0x142875552: cmp esi, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x142875566: add r10d, esi
    *(bytes<0>*)<sym> = t548;

    // 0x142875569: add edx, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x14287556c: lea r15d, [rdx + r9]
    *(bytes<0>*)<sym> = t550;

    // 0x142875573: and ebx, edi
    *(bytes<0>*)<sym> = t551;

    // 0x142875578: cmp eax, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x14287557e: lea edi, [r11 + r14]
    *(bytes<0>*)<sym> = t553;

    // 0x142875582: add edi, 8
    *(bytes<0>*)<sym> = t554;

    // 0x142875585: add r11d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x142875588: add r11d, 4
    *(bytes<0>*)<sym> = t556;

    // 0x14287558f: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t557;

    // 0x142875599: and r14d, r12d
    *(bytes<0>*)<sym> = t558;

    // 0x14287559c: or r14d, r13d
    *(bytes<0>*)<sym> = t559;

    // 0x1428755aa: lea eax, [r14 + r10]
    *(bytes<0>*)<sym> = t560;

    // 0x1428755c5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t561;
    *(uint8_t*)0x7fff001feda6 = t562;
    *(uint8_t*)0x7fff001feda5 = t563;
    *(uint8_t*)0x7fff001feda4 = t564;
    *(uint8_t*)0x7fff001feda3 = t565;
    *(uint8_t*)0x7fff001feda2 = t566;
    *(uint8_t*)0x7fff001feda1 = t567;
    *(uint64_t*)0x7fff001feda0 = v3749;

    // 0x1428755e2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t568;
    *(uint8_t*)0x7fff001fed0e = t569;
    *(uint8_t*)0x7fff001fed0d = t570;
    *(uint8_t*)0x7fff001fed0c = t571;
    *(uint8_t*)0x7fff001fed0b = t572;
    *(uint8_t*)0x7fff001fed0a = t573;
    *(uint8_t*)0x7fff001fed09 = t574;
    *(uint64_t*)0x7fff001fed08 = v3775;

    // 0x1428755ee: and edi, esi
    *(bytes<0>*)<sym> = t575;

    // 0x1428755f2: cmp edi, 8
    *(bytes<0>*)<sym> = t576;

    // 0x1428755f9: add r15d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x142875609: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t578;

    // 0x142875614: and r12d, esi
    *(bytes<0>*)<sym> = t579;

    // 0x142875617: add r12d, eax
    *(bytes<0>*)<sym> = t580;

    // 0x142875624: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t581;
    *(uint8_t*)0x7fff001fedee = t582;
    *(uint8_t*)0x7fff001feded = t583;
    *(uint8_t*)0x7fff001fedec = t584;
    *(uint8_t*)0x7fff001fedeb = t585;
    *(uint8_t*)0x7fff001fedea = t586;
    *(uint8_t*)0x7fff001fede9 = t587;
    *(uint64_t*)0x7fff001fede8 = v3893;

    // 0x14287563d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t588;
    *(uint8_t*)0x7fff001fed9e = t589;
    *(uint8_t*)0x7fff001fed9d = t590;
    *(uint8_t*)0x7fff001fed9c = t591;
    *(uint8_t*)0x7fff001fed9b = t592;
    *(uint8_t*)0x7fff001fed9a = t593;
    *(uint8_t*)0x7fff001fed99 = t594;
    *(uint64_t*)0x7fff001fed98 = v3917;

    // 0x142875654: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa879e0a2f68949cb;

    // 0x14287565b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3955;

    // 0x14287566e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa879e0a2f68949cc;

    // 0x142875678: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3985;

    // 0x142875684: and r11d, esi
    *(bytes<0>*)<sym> = t595;

    // 0x142875687: cmp r11d, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x14287568a: adc edx, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x142875696: and eax, esi
    *(bytes<0>*)<sym> = t598;

    // 0x142875698: cmp eax, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x14287569a: adc r14d, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x142875746: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4261;

    // 0x142875750: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t601;
    *(uint8_t*)0x7fff001feca6 = t602;
    *(uint8_t*)0x7fff001feca5 = t603;
    *(uint8_t*)0x7fff001feca4 = t604;
    *(uint8_t*)0x7fff001feca3 = t605;
    *(uint8_t*)0x7fff001feca2 = t606;
    *(uint8_t*)0x7fff001feca1 = t607;
    *(uint64_t*)0x7fff001feca0 = v4276;

    // 0x142875779: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4327;

    // 0x142875787: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t608;
    *(uint8_t*)0x7fff001fed16 = t609;
    *(uint8_t*)0x7fff001fed15 = t610;
    *(uint8_t*)0x7fff001fed14 = t611;
    *(uint8_t*)0x7fff001fed13 = t612;
    *(uint8_t*)0x7fff001fed12 = t613;
    *(uint8_t*)0x7fff001fed11 = t614;
    *(uint64_t*)0x7fff001fed10 = v4100;

    // 0x1428757c6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4425;

    // 0x14287580f: cmp r10, rax
    *(bytes<0>*)<sym> = t615;

    // 0x142875816: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4536;

    // 0x142875849: and edi, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x14287584b: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t617;
    *(uint8_t*)0x7fff001fed26 = t618;
    *(uint8_t*)0x7fff001fed25 = t619;
    *(uint8_t*)0x7fff001fed24 = t620;
    *(uint8_t*)0x7fff001fed23 = t621;
    *(uint8_t*)0x7fff001fed22 = t622;
    *(uint8_t*)0x7fff001fed21 = t623;
    *(uint64_t*)0x7fff001fed20 = v4596;

    // 0x14287591e: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4841;

    // 0x14287596e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t624;
    *(uint8_t*)0x7fff001fecae = t625;
    *(uint8_t*)0x7fff001fecad = t626;
    *(uint8_t*)0x7fff001fecac = t627;
    *(uint8_t*)0x7fff001fecab = t628;
    *(uint8_t*)0x7fff001fecaa = t629;
    *(uint8_t*)0x7fff001feca9 = t630;
    *(uint64_t*)0x7fff001feca8 = v4940;

    // 0x14287598e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4986;

    // 0x14287599c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t631;
    *(uint8_t*)0x7fff001fee16 = t632;
    *(uint8_t*)0x7fff001fee15 = t633;
    *(uint8_t*)0x7fff001fee14 = t634;
    *(uint8_t*)0x7fff001fee13 = t635;
    *(uint8_t*)0x7fff001fee12 = t636;
    *(uint8_t*)0x7fff001fee11 = t637;
    *(uint64_t*)0x7fff001fee10 = v5008;

    // 0x1428759ad: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t638;
    *(uint8_t*)0x7fff001fed96 = t639;
    *(uint8_t*)0x7fff001fed95 = t640;
    *(uint8_t*)0x7fff001fed94 = t641;
    *(uint8_t*)0x7fff001fed93 = t642;
    *(uint8_t*)0x7fff001fed92 = t643;
    *(uint8_t*)0x7fff001fed91 = t644;
    *(uint64_t*)0x7fff001fed90 = v5029;

    // 0x1428759c2: mov eax, r12d
    *(bytes<0>*)<sym> = t645;

    // 0x1428759c8: neg eax
    *(bytes<0>*)<sym> = t646;

    // 0x1428759cc: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t647;

    // 0x1428759d4: lea r12d, [r11 + rdx]
    *(bytes<0>*)<sym> = t648;

    // 0x1428759db: neg r9d
    *(bytes<0>*)<sym> = t649;

    // 0x1428759e3: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t650;

    // 0x1428759f1: and ebx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x1428759f3: or ebx, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x1428759fe: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t653;
    *(uint8_t*)0x7fff001fed3e = t654;
    *(uint8_t*)0x7fff001fed3d = t655;
    *(uint8_t*)0x7fff001fed3c = t656;
    *(uint8_t*)0x7fff001fed3b = t657;
    *(uint8_t*)0x7fff001fed3a = t658;
    *(uint8_t*)0x7fff001fed39 = t659;
    *(uint64_t*)0x7fff001fed38 = v5153;

    // 0x142875a13: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t660;
    *(uint8_t*)0x7fff001fed36 = t661;
    *(uint8_t*)0x7fff001fed35 = t662;
    *(uint8_t*)0x7fff001fed34 = t663;
    *(uint8_t*)0x7fff001fed33 = t664;
    *(uint8_t*)0x7fff001fed32 = t665;
    *(uint8_t*)0x7fff001fed31 = t666;
    *(uint64_t*)0x7fff001fed30 = v5168;

    // 0x142875a1a: mov r9d, eax
    *(bytes<0>*)<sym> = t667;

    // 0x142875a1d: shr r9d, 0x17
    *(bytes<0>*)<sym> = t668;

    // 0x142875a21: mov r15d, eax
    *(bytes<0>*)<sym> = t667;

    // 0x142875a29: and r15d, edx
    *(bytes<0>*)<sym> = t669;

    // 0x142875a2c: mov r14d, eax
    *(bytes<0>*)<sym> = t667;

    // 0x142875a2f: sub r14d, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x142875a35: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t671;
    *(uint8_t*)0x7fff001fed46 = t672;
    *(uint8_t*)0x7fff001fed45 = t673;
    *(uint8_t*)0x7fff001fed44 = t674;
    *(uint8_t*)0x7fff001fed43 = t675;
    *(uint8_t*)0x7fff001fed42 = t676;
    *(uint8_t*)0x7fff001fed41 = t677;
    *(uint64_t*)0x7fff001fed40 = v5069;

    // 0x142875a3f: and esi, edx
    *(bytes<0>*)<sym> = t678;

    // 0x142875a48: cmp r15d, esi
    *(bytes<0>*)<sym> = t679;

    // 0x142875a4e: mov eax, edx
    *(bytes<0>*)<sym> = t680;

    // 0x142875a50: sub eax, r12d
    *(bytes<0>*)<sym> = t681;

    // 0x142875a53: lea r15d, [rax + r9]
    *(bytes<0>*)<sym> = t682;

    // 0x142875a5a: and edi, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x142875a5e: cmp r9d, edi
    *(bytes<0>*)<sym> = t684;

    // 0x142875a67: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t685;

    // 0x142875a70: and r12d, edx
    *(bytes<0>*)<sym> = t686;

    // 0x142875a73: or r12d, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x142875a76: add ebx, r13d
    *(bytes<0>*)<sym> = t688;

    // 0x142875a79: sub r12d, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x142875a7c: dec r14d
    *(bytes<0>*)<sym> = t690;

    // 0x142875a84: and r14d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x142875a89: cmp esi, r14d
    *(bytes<0>*)<sym> = t692;

    // 0x142875a92: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x14;
    *(uint8_t*)0x7fff001fecf6 = 0xf1;
    *(uint8_t*)0x7fff001fecf5 = 0x1b;
    *(uint8_t*)0x7fff001fecf4 = 0x31;
    *(uint8_t*)0x7fff001fecf3 = 0x84;
    *(uint8_t*)0x7fff001fecf2 = 0x5c;
    *(uint8_t*)0x7fff001fecf1 = 0xbb;
    *(uint64_t*)0x7fff001fecf0 = v5388;

    // 0x142875aa0: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v5401;

    // 0x142875aae: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t693;
    *(uint8_t*)0x7fff001fed56 = t694;
    *(uint8_t*)0x7fff001fed55 = t695;
    *(uint8_t*)0x7fff001fed54 = t696;
    *(uint8_t*)0x7fff001fed53 = t697;
    *(uint8_t*)0x7fff001fed52 = t698;
    *(uint8_t*)0x7fff001fed51 = t699;
    *(uint64_t*)0x7fff001fed50 = v5414;

    // 0x142875abc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t700;
    *(uint8_t*)0x7fff001fee26 = t701;
    *(uint8_t*)0x7fff001fee25 = t702;
    *(uint8_t*)0x7fff001fee24 = t703;
    *(uint8_t*)0x7fff001fee23 = t704;
    *(uint8_t*)0x7fff001fee22 = t705;
    *(uint8_t*)0x7fff001fee21 = t706;
    *(uint64_t*)0x7fff001fee20 = v5427;

    // 0x142875ac7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t707;
    *(uint8_t*)0x7fff001fed66 = t708;
    *(uint8_t*)0x7fff001fed65 = t709;
    *(uint8_t*)0x7fff001fed64 = t710;
    *(uint8_t*)0x7fff001fed63 = t711;
    *(uint8_t*)0x7fff001fed62 = t712;
    *(uint8_t*)0x7fff001fed61 = t713;
    *(uint64_t*)0x7fff001fed60 = v5440;

    // 0x142875ae0: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x8;
    *(uint8_t*)0x7fff001ff00d = 0xdd;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x89;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v5455;

    // 0x142875ae4: lea ecx, [rax + r15]
    *(bytes<0>*)<sym> = t714;

    // 0x142875ae8: dec ecx
    *(bytes<0>*)<sym> = t715;

    // 0x142875aea: and ecx, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x142875aec: cmp edi, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x142875af3: movzx eax, al
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x142875af6: add eax, r12d
    *(bytes<0>*)<sym> = t720;

    // 0x142875af9: dec eax
    *(bytes<0>*)<sym> = t721;

    // 0x142875afb: shr eax, 0x11
    *(bytes<0>*)<sym> = t722;

    // 0x142875afe: and eax, 1
    *(bytes<0>*)<sym> = t723;

    // 0x142875b01: lea edx, [r10 + 1]
    *(bytes<0>*)<sym> = t724;

    // 0x142875b07: and edx, ebx
    *(bytes<0>*)<sym> = t725;

    // 0x142875b09: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t726;
    *(uint8_t*)0x7fff001fed4e = t727;
    *(uint8_t*)0x7fff001fed4d = t728;
    *(uint8_t*)0x7fff001fed4c = t729;
    *(uint8_t*)0x7fff001fed4b = t730;
    *(uint8_t*)0x7fff001fed4a = t731;
    *(uint8_t*)0x7fff001fed49 = t732;
    *(uint64_t*)0x7fff001fed48 = v5554;

    // 0x142875b13: add r11d, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x142875b16: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t734;
    *(uint8_t*)0x7fff001fed5e = t735;
    *(uint8_t*)0x7fff001fed5d = t736;
    *(uint8_t*)0x7fff001fed5c = t737;
    *(uint8_t*)0x7fff001fed5b = t738;
    *(uint8_t*)0x7fff001fed5a = t739;
    *(uint8_t*)0x7fff001fed59 = t740;
    *(uint64_t*)0x7fff001fed58 = v5575;

    // 0x142875b1d: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t741;

    // 0x142875b2c: and edx, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x142875b2e: add edx, r13d
    *(bytes<0>*)<sym> = t743;

    // 0x142875b31: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t744;
    *(uint8_t*)0x7fff001fed6e = t745;
    *(uint8_t*)0x7fff001fed6d = t746;
    *(uint8_t*)0x7fff001fed6c = t747;
    *(uint8_t*)0x7fff001fed6b = t748;
    *(uint8_t*)0x7fff001fed6a = t749;
    *(uint8_t*)0x7fff001fed69 = t750;
    *(uint64_t*)0x7fff001fed68 = v5614;

    // 0x142875b3a: shr edi, 0x11
    *(bytes<0>*)<sym> = t751;

    // 0x142875b3d: and edi, 1
    *(bytes<0>*)<sym> = t752;

    // 0x142875c68: movzx eax, dil
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x142875c6f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6003;

    // 0x142875d64: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5972;

    // 0x142875d96: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142875da9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6352;

    // 0x142875dd9: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x40;
    *(uint8_t*)0x7fff001fecbe = 0xdb;
    *(uint8_t*)0x7fff001fecbd = 0x8;
    *(uint8_t*)0x7fff001fecbc = 0x1b;
    *(uint8_t*)0x7fff001fecbb = 0xee;
    *(uint8_t*)0x7fff001fecba = 0xcb;
    *(uint8_t*)0x7fff001fecb9 = 0x35;
    *(uint64_t*)0x7fff001fecb8 = v6419;

    // 0x142875ee9: cmp r14, rcx
    *(bytes<0>*)<sym> = t755;

    // 0x142875f0a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xdd;
    *(uint8_t*)0x7fff001fecc6 = 0xf9;
    *(uint8_t*)0x7fff001fecc5 = 0xc9;
    *(uint8_t*)0x7fff001fecc4 = 0xb5;
    *(uint8_t*)0x7fff001fecc3 = 0x78;
    *(uint8_t*)0x7fff001fecc2 = 0xea;
    *(uint8_t*)0x7fff001fecc1 = 0x50;
    *(uint64_t*)0x7fff001fecc0 = v6765;

    // 0x142875f32: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t756;
    *(uint8_t*)0x7fff001fedc6 = t757;
    *(uint8_t*)0x7fff001fedc5 = t758;
    *(uint8_t*)0x7fff001fedc4 = t759;
    *(uint8_t*)0x7fff001fedc3 = t760;
    *(uint8_t*)0x7fff001fedc2 = t761;
    *(uint8_t*)0x7fff001fedc1 = t762;
    *(uint64_t*)0x7fff001fedc0 = v6801;

    // 0x142875f39: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t763;
    *(uint8_t*)0x7fff001fed76 = t764;
    *(uint8_t*)0x7fff001fed75 = t765;
    *(uint8_t*)0x7fff001fed74 = t766;
    *(uint8_t*)0x7fff001fed73 = t767;
    *(uint8_t*)0x7fff001fed72 = t768;
    *(uint8_t*)0x7fff001fed71 = t769;
    *(uint64_t*)0x7fff001fed70 = v6820;

    // 0x142875f6c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t770;
    *(uint8_t*)0x7fff001fed66 = t771;
    *(uint8_t*)0x7fff001fed65 = t772;
    *(uint8_t*)0x7fff001fed64 = t773;
    *(uint8_t*)0x7fff001fed63 = t774;
    *(uint8_t*)0x7fff001fed62 = t775;
    *(uint8_t*)0x7fff001fed61 = t776;
    *(uint64_t*)0x7fff001fed60 = v6888;

    // 0x142875fbd: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t777;
    *(uint8_t*)0x7fff001fed8e = t778;
    *(uint8_t*)0x7fff001fed8d = t779;
    *(uint8_t*)0x7fff001fed8c = t780;
    *(uint8_t*)0x7fff001fed8b = t781;
    *(uint8_t*)0x7fff001fed8a = t782;
    *(uint8_t*)0x7fff001fed89 = t783;
    *(uint64_t*)0x7fff001fed88 = v7002;

    // 0x14287608b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6761;

    // 0x142876095: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t784;
    *(uint8_t*)0x7fff001fed36 = t785;
    *(uint8_t*)0x7fff001fed35 = t786;
    *(uint8_t*)0x7fff001fed34 = t787;
    *(uint8_t*)0x7fff001fed33 = t788;
    *(uint8_t*)0x7fff001fed32 = t789;
    *(uint8_t*)0x7fff001fed31 = t790;
    *(uint64_t*)0x7fff001fed30 = v7253;

    // 0x142876193: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v7525;

    // 0x1428761bc: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t791;
    *(uint8_t*)0x7fff001fed3e = t792;
    *(uint8_t*)0x7fff001fed3d = t793;
    *(uint8_t*)0x7fff001fed3c = t794;
    *(uint8_t*)0x7fff001fed3b = t795;
    *(uint8_t*)0x7fff001fed3a = t796;
    *(uint8_t*)0x7fff001fed39 = t797;
    *(uint64_t*)0x7fff001fed38 = v7604;

    // 0x1428761e3: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t798;
    *(uint8_t*)0x7fff001fed0e = t799;
    *(uint8_t*)0x7fff001fed0d = t800;
    *(uint8_t*)0x7fff001fed0c = t801;
    *(uint8_t*)0x7fff001fed0b = t802;
    *(uint8_t*)0x7fff001fed0a = t803;
    *(uint8_t*)0x7fff001fed09 = t804;
    *(uint64_t*)0x7fff001fed08 = v7635;

    // 0x142876248: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t805;
    *(uint8_t*)0x7fff001fed16 = t806;
    *(uint8_t*)0x7fff001fed15 = t807;
    *(uint8_t*)0x7fff001fed14 = t808;
    *(uint8_t*)0x7fff001fed13 = t809;
    *(uint8_t*)0x7fff001fed12 = t810;
    *(uint8_t*)0x7fff001fed11 = t811;
    *(uint64_t*)0x7fff001fed10 = v7738;

    // 0x14287626f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t812;
    *(uint8_t*)0x7fff001fed46 = t813;
    *(uint8_t*)0x7fff001fed45 = t814;
    *(uint8_t*)0x7fff001fed44 = t815;
    *(uint8_t*)0x7fff001fed43 = t816;
    *(uint8_t*)0x7fff001fed42 = t817;
    *(uint8_t*)0x7fff001fed41 = t818;
    *(uint64_t*)0x7fff001fed40 = v7773;

    // 0x1428762ab: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t819;
    *(uint8_t*)0x7fff001fed4e = t820;
    *(uint8_t*)0x7fff001fed4d = t821;
    *(uint8_t*)0x7fff001fed4c = t822;
    *(uint8_t*)0x7fff001fed4b = t823;
    *(uint8_t*)0x7fff001fed4a = t824;
    *(uint8_t*)0x7fff001fed49 = t825;
    *(uint64_t*)0x7fff001fed48 = v7816;

    // 0x1428762f4: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6245;

    // 0x14287632b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t826;
    *(uint8_t*)0x7fff001fed56 = t827;
    *(uint8_t*)0x7fff001fed55 = t828;
    *(uint8_t*)0x7fff001fed54 = t829;
    *(uint8_t*)0x7fff001fed53 = t830;
    *(uint8_t*)0x7fff001fed52 = t831;
    *(uint8_t*)0x7fff001fed51 = t832;
    *(uint64_t*)0x7fff001fed50 = v7974;

    // 0x142876350: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t833;
    *(uint8_t*)0x7fff001fee2e = t834;
    *(uint8_t*)0x7fff001fee2d = t835;
    *(uint8_t*)0x7fff001fee2c = t836;
    *(uint8_t*)0x7fff001fee2b = t837;
    *(uint8_t*)0x7fff001fee2a = t838;
    *(uint8_t*)0x7fff001fee29 = t839;
    *(uint64_t*)0x7fff001fee28 = v8005;

    // 0x142876391: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t840;
    *(uint8_t*)0x7fff001fed6e = t841;
    *(uint8_t*)0x7fff001fed6d = t842;
    *(uint8_t*)0x7fff001fed6c = t843;
    *(uint8_t*)0x7fff001fed6b = t844;
    *(uint8_t*)0x7fff001fed6a = t845;
    *(uint8_t*)0x7fff001fed69 = t846;
    *(uint64_t*)0x7fff001fed68 = v8094;

    // 0x1428763a0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t847;
    *(uint8_t*)0x7fff001fedc6 = t848;
    *(uint8_t*)0x7fff001fedc5 = t849;
    *(uint8_t*)0x7fff001fedc4 = t850;
    *(uint8_t*)0x7fff001fedc3 = t851;
    *(uint8_t*)0x7fff001fedc2 = t852;
    *(uint8_t*)0x7fff001fedc1 = t853;
    *(uint64_t*)0x7fff001fedc0 = v8115;

    // 0x1428763bc: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8154;

    // 0x1428763c6: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t854;
    *(uint8_t*)0x7fff001fed76 = t855;
    *(uint8_t*)0x7fff001fed75 = t856;
    *(uint8_t*)0x7fff001fed74 = t857;
    *(uint8_t*)0x7fff001fed73 = t858;
    *(uint8_t*)0x7fff001fed72 = t859;
    *(uint8_t*)0x7fff001fed71 = t860;
    *(uint64_t*)0x7fff001fed70 = v8169;

    // 0x14287644e: mov eax, r15d
    *(bytes<0>*)<sym> = t861;

    // 0x142876451: and eax, edi
    *(bytes<0>*)<sym> = t862;

    // 0x142876458: mov ecx, r15d
    *(bytes<0>*)<sym> = t861;

    // 0x14287645b: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t863;
    *(uint8_t*)0x7fff001fed7e = t864;
    *(uint8_t*)0x7fff001fed7d = t865;
    *(uint8_t*)0x7fff001fed7c = t866;
    *(uint8_t*)0x7fff001fed7b = t867;
    *(uint8_t*)0x7fff001fed7a = t868;
    *(uint8_t*)0x7fff001fed79 = t869;
    *(uint64_t*)0x7fff001fed78 = v8195;

    // 0x142876462: and ecx, ebx
    *(bytes<0>*)<sym> = t870;

    // 0x14287646f: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8319;

    // 0x14287647e: imul r14d, ecx
    *(bytes<0>*)<sym> = t871;

    // 0x142876484: shr eax, 0xb
    *(bytes<0>*)<sym> = t872;

    // 0x14287648a: imul r8d, eax
    *(bytes<0>*)<sym> = t873;

    // 0x142876494: shl edx, 0xb
    *(bytes<0>*)<sym> = t874;

    // 0x1428764a1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8447;

    // 0x1428764ad: add eax, edx
    *(bytes<0>*)<sym> = t875;

    // 0x1428764b4: and ebx, edx
    *(bytes<0>*)<sym> = t876;

    // 0x1428764b6: and eax, edx
    *(bytes<0>*)<sym> = t877;

    // 0x1428764b8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t878;
    *(uint8_t*)0x7fff001fee0e = t879;
    *(uint8_t*)0x7fff001fee0d = t880;
    *(uint8_t*)0x7fff001fee0c = t881;
    *(uint8_t*)0x7fff001fee0b = t882;
    *(uint8_t*)0x7fff001fee0a = t883;
    *(uint8_t*)0x7fff001fee09 = t884;
    *(uint64_t*)0x7fff001fee08 = v8499;

    // 0x1428764c3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8519;

    // 0x1428764e3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8568;

    // 0x1428764e7: mov dword ptr [rbp - 0x12c], esi
    *(uint8_t*)0x7fff001fed07 = t885;
    *(uint8_t*)0x7fff001fed06 = t886;
    *(uint8_t*)0x7fff001fed05 = t887;
    *(uint8_t*)0x7fff001fed04 = t888;
    *(uint32_t*)0x7fff001fed04 = v8356;

    // 0x1428764f3: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = t889;
    *(uint8_t*)0x7fff001fedd2 = t890;
    *(uint8_t*)0x7fff001fedd1 = t891;
    *(uint32_t*)0x7fff001fedd0 = v8411;

    // 0x1428764fb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8601;

    // 0x142876506: and edi, r11d
    *(bytes<0>*)<sym> = t892;

    // 0x142876509: and r11d, edx
    *(bytes<0>*)<sym> = t893;

    // 0x142876511: imul edx, r11d
    *(bytes<0>*)<sym> = t894;

    // 0x142876515: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t895;
    *(uint8_t*)0x7fff001fee1e = t896;
    *(uint8_t*)0x7fff001fee1d = t897;
    *(uint8_t*)0x7fff001fee1c = t898;
    *(uint8_t*)0x7fff001fee1b = t899;
    *(uint8_t*)0x7fff001fee1a = t900;
    *(uint8_t*)0x7fff001fee19 = t901;
    *(uint64_t*)0x7fff001fee18 = v8646;

    // 0x142876519: shr r8d, 0xb
    *(bytes<0>*)<sym> = t902;

    // 0x14287652e: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8682;

    // 0x142876542: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8708;

    // 0x142876548: shr edx, 0xb
    *(bytes<0>*)<sym> = t903;

    // 0x14287654b: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t904;
    *(uint8_t*)0x7fff001fede2 = t905;
    *(uint8_t*)0x7fff001fede1 = t906;
    *(uint32_t*)0x7fff001fede0 = v8728;

    // 0x142876550: imul edi, edx
    *(bytes<0>*)<sym> = t907;

    // 0x142876556: shl r9d, 0xb
    *(bytes<0>*)<sym> = t908;

    // 0x14287655a: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t909;
    *(uint8_t*)0x7fff001fecd6 = t910;
    *(uint8_t*)0x7fff001fecd5 = t911;
    *(uint8_t*)0x7fff001fecd4 = t912;
    *(uint8_t*)0x7fff001fecd3 = t913;
    *(uint8_t*)0x7fff001fecd2 = t914;
    *(uint8_t*)0x7fff001fecd1 = t915;
    *(uint64_t*)0x7fff001fecd0 = v8753;

    // 0x142876568: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8773;

    // 0x142876584: cmp r14d, ebx
    *(bytes<0>*)<sym> = t916;

    // 0x14287658a: mov r10d, eax
    *(bytes<0>*)<sym> = t917;

    // 0x14287658d: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = t918;
    *(uint32_t*)0x7fff001fecfc = t917;

    // 0x142876599: cmp ebx, esi
    *(bytes<0>*)<sym> = t919;

    // 0x14287659e: mov ebx, eax
    *(bytes<0>*)<sym> = t920;

    // 0x1428765a0: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = t921;
    *(uint32_t*)0x7fff001fed00 = t920;

    // 0x1428765b7: add ecx, eax
    *(bytes<0>*)<sym> = t922;

    // 0x1428765c0: add ecx, eax
    *(bytes<0>*)<sym> = t923;

    // 0x1428765d2: add eax, r10d
    *(bytes<0>*)<sym> = t924;

    // 0x1428765d5: add eax, ebx
    *(bytes<0>*)<sym> = t925;

    // 0x1428765d7: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t926;
    *(uint8_t*)0x7fff001feda2 = t927;
    *(uint8_t*)0x7fff001feda1 = t928;
    *(uint32_t*)0x7fff001feda0 = v8960;

    // 0x1428765e4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t929;
    *(uint8_t*)0x7fff001fee0e = t930;
    *(uint8_t*)0x7fff001fee0d = t931;
    *(uint8_t*)0x7fff001fee0c = t932;
    *(uint8_t*)0x7fff001fee0b = t933;
    *(uint8_t*)0x7fff001fee0a = t934;
    *(uint8_t*)0x7fff001fee09 = t935;
    *(uint64_t*)0x7fff001fee08 = v8983;

    // 0x142876607: mov r10d, eax
    *(bytes<0>*)<sym> = t936;

    // 0x14287660f: and r10d, ecx
    *(bytes<0>*)<sym> = t937;

    // 0x142876612: shr eax, 0xb
    *(bytes<0>*)<sym> = t938;

    // 0x142876618: imul eax, edx
    *(bytes<0>*)<sym> = t939;

    // 0x14287661b: imul edx, r10d
    *(bytes<0>*)<sym> = t940;

    // 0x14287661f: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = t941;
    *(uint8_t*)0x7fff001fed7a = t942;
    *(uint8_t*)0x7fff001fed79 = t943;
    *(uint32_t*)0x7fff001fed78 = v9060;

    // 0x142876636: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142876640: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14287664d: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14287665c: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x142876666: mov dword ptr [rbp - 0x40], r12d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14287666d: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142876676: and dword ptr [rbp - 0x90], r14d
    *(uint8_t*)0x7fff001feda3 = t944;
    *(uint8_t*)0x7fff001feda2 = t945;
    *(uint8_t*)0x7fff001feda1 = t946;
    *(uint32_t*)0x7fff001feda0 = t947;

    // 0x14287667d: shr dword ptr [rbp - 0x88], 0xb
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142876688: shr dword ptr [rbp - 0x98], 0xb
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14287668f: shr edi, 0xb
    *(bytes<0>*)<sym> = t948;

    // 0x1428766a0: and edx, r14d
    *(bytes<0>*)<sym> = t949;

    // 0x1428766a5: cmp r12d, edx
    *(bytes<0>*)<sym> = t950;

    // 0x1428766ab: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = t951;

    // 0x1428766c5: lea ecx, [r11 + r9]
    *(bytes<0>*)<sym> = t952;

    // 0x1428766c9: and ecx, r14d
    *(bytes<0>*)<sym> = t953;

    // 0x1428766cf: cmp edx, ecx
    *(bytes<0>*)<sym> = t954;

    // 0x1428766d9: add r8d, r9d
    *(bytes<0>*)<sym> = t955;

    // 0x1428766dc: add r8d, r11d
    *(bytes<0>*)<sym> = t956;

    // 0x1428766e3: add r8d, dword ptr [rbp - 0x134]
    *(bytes<0>*)<sym> = t957;

    // 0x1428766ea: add r8d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t958;

    // 0x1428766f6: and r8d, edx
    *(bytes<0>*)<sym> = t959;

    // 0x1428766fb: cmp ecx, r8d
    *(bytes<0>*)<sym> = t960;

    // 0x142876728: add edi, r13d
    *(bytes<0>*)<sym> = t961;

    // 0x142876731: shl esi, 0xb
    *(bytes<0>*)<sym> = t962;

    // 0x142876734: cmp r12d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142876738: adc edi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t963;

    // 0x14287673b: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287673e: adc edi, r14d
    *(bytes<0>*)<sym> = t964;

    // 0x142876741: add edi, esi
    *(bytes<0>*)<sym> = t965;

    // 0x142876743: cmp dword ptr [rbp - 0x90], r15d
    *(bytes<0>*)<sym> = t947;

    // 0x142876755: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t966;
    *(uint8_t*)0x7fff001fee46 = t967;
    *(uint8_t*)0x7fff001fee45 = t968;
    *(uint8_t*)0x7fff001fee44 = t969;
    *(uint8_t*)0x7fff001fee43 = t970;
    *(uint8_t*)0x7fff001fee42 = t971;
    *(uint8_t*)0x7fff001fee41 = t972;
    *(uint64_t*)0x7fff001fee40 = v9573;

    // 0x142876760: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t973;
    *(uint8_t*)0x7fff001fee4e = t974;
    *(uint8_t*)0x7fff001fee4d = t975;
    *(uint8_t*)0x7fff001fee4c = t976;
    *(uint8_t*)0x7fff001fee4b = t977;
    *(uint8_t*)0x7fff001fee4a = t978;
    *(uint8_t*)0x7fff001fee49 = t979;
    *(uint64_t*)0x7fff001fee48 = v9586;

    // 0x14287676c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t980;
    *(uint8_t*)0x7fff001fee76 = t981;
    *(uint8_t*)0x7fff001fee75 = t982;
    *(uint8_t*)0x7fff001fee74 = t983;
    *(uint8_t*)0x7fff001fee73 = t984;
    *(uint8_t*)0x7fff001fee72 = t985;
    *(uint8_t*)0x7fff001fee71 = t986;
    *(uint64_t*)0x7fff001fee70 = v9599;

    // 0x142876778: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t987;
    *(uint8_t*)0x7fff001fee8e = t988;
    *(uint8_t*)0x7fff001fee8d = t989;
    *(uint8_t*)0x7fff001fee8c = t990;
    *(uint8_t*)0x7fff001fee8b = t991;
    *(uint8_t*)0x7fff001fee8a = t992;
    *(uint8_t*)0x7fff001fee89 = t993;
    *(uint64_t*)0x7fff001fee88 = v9612;

    // 0x142876784: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t994;
    *(uint8_t*)0x7fff001fee96 = t995;
    *(uint8_t*)0x7fff001fee95 = t996;
    *(uint8_t*)0x7fff001fee94 = t997;
    *(uint8_t*)0x7fff001fee93 = t998;
    *(uint8_t*)0x7fff001fee92 = t999;
    *(uint8_t*)0x7fff001fee91 = t1000;
    *(uint64_t*)0x7fff001fee90 = v9625;

    // 0x142876790: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1001;
    *(uint8_t*)0x7fff001feece = t1002;
    *(uint8_t*)0x7fff001feecd = t1003;
    *(uint8_t*)0x7fff001feecc = t1004;
    *(uint8_t*)0x7fff001feecb = t1005;
    *(uint8_t*)0x7fff001feeca = t1006;
    *(uint8_t*)0x7fff001feec9 = t1007;
    *(uint64_t*)0x7fff001feec8 = v9638;

    // 0x14287679f: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t1008;
    *(uint8_t*)0x7fff001feeee = t1009;
    *(uint8_t*)0x7fff001feeed = t1010;
    *(uint8_t*)0x7fff001feeec = t1011;
    *(uint8_t*)0x7fff001feeeb = t1012;
    *(uint8_t*)0x7fff001feeea = t1013;
    *(uint8_t*)0x7fff001feee9 = t1014;
    *(uint64_t*)0x7fff001feee8 = v9651;

    // 0x1428767ae: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1015;
    *(uint8_t*)0x7fff001fef2e = t1016;
    *(uint8_t*)0x7fff001fef2d = t1017;
    *(uint8_t*)0x7fff001fef2c = t1018;
    *(uint8_t*)0x7fff001fef2b = t1019;
    *(uint8_t*)0x7fff001fef2a = t1020;
    *(uint8_t*)0x7fff001fef29 = t1021;
    *(uint64_t*)0x7fff001fef28 = v9664;

    // 0x1428767bd: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1022;
    *(uint8_t*)0x7fff001fef36 = t1023;
    *(uint8_t*)0x7fff001fef35 = t1024;
    *(uint8_t*)0x7fff001fef34 = t1025;
    *(uint8_t*)0x7fff001fef33 = t1026;
    *(uint8_t*)0x7fff001fef32 = t1027;
    *(uint8_t*)0x7fff001fef31 = t1028;
    *(uint64_t*)0x7fff001fef30 = v9677;

    // 0x1428767c9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t1029;
    *(uint8_t*)0x7fff001fef3e = t1030;
    *(uint8_t*)0x7fff001fef3d = t1031;
    *(uint8_t*)0x7fff001fef3c = t1032;
    *(uint8_t*)0x7fff001fef3b = t1033;
    *(uint8_t*)0x7fff001fef3a = t1034;
    *(uint8_t*)0x7fff001fef39 = t1035;
    *(uint64_t*)0x7fff001fef38 = v9690;

    // 0x1428767d1: adc edi, edx
    *(bytes<0>*)<sym> = t1036;

    // 0x1428767da: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1037;
    *(uint8_t*)0x7fff001fef9e = t1038;
    *(uint8_t*)0x7fff001fef9d = t1039;
    *(uint8_t*)0x7fff001fef9c = t1040;
    *(uint8_t*)0x7fff001fef9b = t1041;
    *(uint8_t*)0x7fff001fef9a = t1042;
    *(uint8_t*)0x7fff001fef99 = t1043;
    *(uint64_t*)0x7fff001fef98 = v9712;

    // 0x142876864: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1044;
    *(uint8_t*)0x7fff001fefb6 = t1045;
    *(uint8_t*)0x7fff001fefb5 = t1046;
    *(uint8_t*)0x7fff001fefb4 = t1047;
    *(uint8_t*)0x7fff001fefb3 = t1048;
    *(uint8_t*)0x7fff001fefb2 = t1049;
    *(uint8_t*)0x7fff001fefb1 = t1050;
    *(uint64_t*)0x7fff001fefb0 = v9844;

    // 0x14287695f: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x20;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0xe5;
    *(uint8_t*)0x7fff001fefdc = 0xb2;
    *(uint8_t*)0x7fff001fefdb = 0x5d;
    *(uint8_t*)0x7fff001fefda = 0xb3;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint64_t*)0x7fff001fefd8 = v10111;

    // 0x14287696d: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1051;
    *(uint8_t*)0x7fff001fefe6 = t1052;
    *(uint8_t*)0x7fff001fefe5 = t1053;
    *(uint8_t*)0x7fff001fefe4 = t1054;
    *(uint8_t*)0x7fff001fefe3 = t1055;
    *(uint8_t*)0x7fff001fefe2 = t1056;
    *(uint8_t*)0x7fff001fefe1 = t1057;
    *(uint64_t*)0x7fff001fefe0 = v10132;

    // 0x140428e30: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140428e35;

    // 0x140428e3d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140428e41;

    // 0x7d08dd05468963aa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1058;
    *(uint8_t*)0x7d08dd05468963aa = t1058;

    // 0x7d08dd05468963ac: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1059;
    *(uint8_t*)0x7d08dd05468963aa = t1059;

    // 0x7d08dd05468963ae: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1060;
    *(uint8_t*)0x7d08dd05468963aa = t1060;

    // 0x7d08dd05468963b0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1061;
    *(uint8_t*)0x7d08dd05468963aa = t1061;

    // 0x7d08dd05468963b2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1062;
    *(uint8_t*)0x7d08dd05468963aa = t1062;

    // 0x7d08dd05468963b4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1063;
    *(uint8_t*)0x7d08dd05468963aa = t1063;

    // 0x7d08dd05468963b6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1064;
    *(uint8_t*)0x7d08dd05468963aa = t1064;

    // 0x7d08dd05468963b8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1065;
    *(uint8_t*)0x7d08dd05468963aa = t1065;

    // 0x7d08dd05468963ba: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1066;
    *(uint8_t*)0x7d08dd05468963aa = t1066;

    // 0x7d08dd05468963bc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1067;
    *(uint8_t*)0x7d08dd05468963aa = t1067;

    // 0x7d08dd05468963be: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1068;
    *(uint8_t*)0x7d08dd05468963aa = t1068;

    // 0x7d08dd05468963c0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1069;
    *(uint8_t*)0x7d08dd05468963aa = t1069;

    // 0x7d08dd05468963c2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1070;
    *(uint8_t*)0x7d08dd05468963aa = t1070;

    // 0x7d08dd05468963c4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1071;
    *(uint8_t*)0x7d08dd05468963aa = t1071;

    // 0x7d08dd05468963c6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1072;
    *(uint8_t*)0x7d08dd05468963aa = t1072;

    // 0x7d08dd05468963c8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1073;
    *(uint8_t*)0x7d08dd05468963aa = t1073;

    // 0x7d08dd05468963ca: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1074;
    *(uint8_t*)0x7d08dd05468963aa = t1074;

    // 0x7d08dd05468963cc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1075;
    *(uint8_t*)0x7d08dd05468963aa = t1075;

    // 0x7d08dd05468963ce: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1076;
    *(uint8_t*)0x7d08dd05468963aa = t1076;

    // 0x7d08dd05468963d0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1077;
    *(uint8_t*)0x7d08dd05468963aa = t1077;

    // 0x7d08dd05468963d2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1078;
    *(uint8_t*)0x7d08dd05468963aa = t1078;

    // 0x7d08dd05468963d4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1079;
    *(uint8_t*)0x7d08dd05468963aa = t1079;

    // 0x7d08dd05468963d6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1080;
    *(uint8_t*)0x7d08dd05468963aa = t1080;

    // 0x7d08dd05468963d8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1081;
    *(uint8_t*)0x7d08dd05468963aa = t1081;

    // 0x7d08dd05468963da: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1082;
    *(uint8_t*)0x7d08dd05468963aa = t1082;

    // 0x7d08dd05468963dc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1083;
    *(uint8_t*)0x7d08dd05468963aa = t1083;

    // 0x7d08dd05468963de: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1084;
    *(uint8_t*)0x7d08dd05468963aa = t1084;

    // 0x7d08dd05468963e0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1085;
    *(uint8_t*)0x7d08dd05468963aa = t1085;

    // 0x7d08dd05468963e2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1086;
    *(uint8_t*)0x7d08dd05468963aa = t1086;

    // 0x7d08dd05468963e4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1087;
    *(uint8_t*)0x7d08dd05468963aa = t1087;

    // 0x7d08dd05468963e6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1088;
    *(uint8_t*)0x7d08dd05468963aa = t1088;

    // 0x7d08dd05468963e8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1089;
    *(uint8_t*)0x7d08dd05468963aa = t1089;

    // 0x7d08dd05468963ea: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1090;
    *(uint8_t*)0x7d08dd05468963aa = t1090;

    // 0x7d08dd05468963ec: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1091;
    *(uint8_t*)0x7d08dd05468963aa = t1091;

    // 0x7d08dd05468963ee: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1092;
    *(uint8_t*)0x7d08dd05468963aa = t1092;

    // 0x7d08dd05468963f0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1093;
    *(uint8_t*)0x7d08dd05468963aa = t1093;

    // 0x7d08dd05468963f2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1094;
    *(uint8_t*)0x7d08dd05468963aa = t1094;

    // 0x7d08dd05468963f4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1095;
    *(uint8_t*)0x7d08dd05468963aa = t1095;

    // 0x7d08dd05468963f6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1096;
    *(uint8_t*)0x7d08dd05468963aa = t1096;

    // 0x7d08dd05468963f8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1097;
    *(uint8_t*)0x7d08dd05468963aa = t1097;

    // 0x7d08dd05468963fa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t1098;
    *(uint8_t*)0x7d08dd05468963aa = t1098;
```
