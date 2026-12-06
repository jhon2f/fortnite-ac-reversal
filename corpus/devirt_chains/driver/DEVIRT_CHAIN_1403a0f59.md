# Devirtualized pseudocode — chain driver_1403a0f59

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0f59` |
| seed | `0x206057ca45bfd869` |
| insns_emulated | `3491` |
| expected_insns | `1062` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5ff1c49444c545e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 5859 |
| stmts after lifting | 2337 |
| constant-only writes before fold | 1154 |
| constant-only writes after fold  | 1154 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 577 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.20 |

## Final register state (meta.final_regs)

```
   rax = 0xc7c956b06b31c15c
   rcx = 0x0
   rdx = 0xd78d0efa4c2cfdfb
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5ff1c49444c545e5
```

## CSE common sub-expressions

```
    t1 = (v2914 - v2831)
    t2 = (v4020 * v2945)
    t3 = zext<?>(v4034)
    t4 = zext<?>(v4037)
    t5 = zext<?>(v4045)
    t6 = zext<?>(v4048)
    t7 = (v4065 >> 0x1a)
    t8 = zext<?>(v4074)
    t9 = zext<?>(v4077)
   t10 = zext<?>(v4110)
   t11 = zext<?>(v4119)
   t12 = (v4111 << 0x1a)
   t13 = (v4049 | v4127)
   t14 = (v4028 >> 0x34)
   t15 = zext<?>(v4157)
   t16 = (v4221 & v4134)
   t17 = (v4213 << 0x34)
   t18 = (v4223 | v4230)
   t19 = (v4246 ^ v4244)
   t20 = (v4248 * v4244)
   t21 = (v4259 >> 0x3c)
   t22 = (v4268 >> 0x20)
   t23 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
   t24 = (v4286 ^ v4284)
   t25 = (v4288 * v4284)
   t26 = (v4299 >> 0x3c)
   t27 = (v4308 >> 0x20)
   t28 = (v4310 >> (zext<64>(extract<7:0>(v4301)) & 0x3f))
   t29 = (v4277 ^ v4255)
   t30 = (v4324 * v4244)
   t31 = (v4317 ^ v4295)
   t32 = (v4335 * v4284)
   t33 = (v4331 ^ v4342)
   t34 = (v4376 ^ v4374)
   t35 = (v4378 * v4374)
   t36 = (v4389 >> 0x3c)
   t37 = (v4398 >> 0x20)
   t38 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t39 = (v4414 + v4366)
   t40 = (v4407 ^ v4385)
   t41 = (v4424 * v4374)
   t42 = (v4431 ^ v4342)
   t43 = (v4442 ^ v4435)
   t44 = concat(0x0, ((v4456 == 0) ? 0x1 : 0x0))
   t45 = (v4473 ^ v4471)
   t46 = (v4475 * v4471)
   t47 = (v4486 >> 0x3c)
   t48 = (v4495 >> 0x20)
   t49 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t50 = (v4504 ^ v4482)
   t51 = (v4511 * v4471)
   t52 = (v4518 ^ v4342)
   t53 = (v4529 ^ v4522)
   t54 = concat(0x0, ((v4543 == 0) ? 0x1 : 0x0))
   t55 = (v4538 | v4451)
   t56 = concat(extract<63:8>(v4482), ((v4563 == 1) ? 0x1 : 0x0))
   t57 = (v4237 ^ v4567)
   t58 = (v4569 * v4567)
   t59 = (v4580 >> 0x3c)
   t60 = (v4589 >> 0x20)
   t61 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t62 = (v4598 ^ v4576)
   t63 = (v4605 * v4567)
   t64 = (v4612 ^ v4342)
   t65 = concat(extract<63:8>(v4482), 0x0)
   t66 = concat(0x0, ((v4663 == 0) ? 0x1 : 0x0))
   t67 = concat(0x0, ((v4663 == 1) ? 0x1 : 0x0))
   t68 = (v4686 ^ v4682)
   t69 = (v4688 * v4682)
   t70 = (v4699 >> 0x3c)
   t71 = (v4708 >> 0x20)
   t72 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
   t73 = (v4717 ^ v4695)
   t74 = (v4746 * v4682)
   t75 = (v4759 ^ v4757)
   t76 = (v4761 * v4757)
   t77 = (v4772 >> 0x3c)
   t78 = (v4781 >> 0x20)
   t79 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t80 = (v4790 ^ v4768)
   t81 = (v4797 * v4757)
   t82 = (v4753 ^ v4804)
   t83 = (v4815 ^ v4808)
   t84 = (v4826 ^ v4824)
   t85 = (v4828 * v4824)
   t86 = (v4839 >> 0x3c)
   t87 = (v4848 >> 0x20)
   t88 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t89 = (v4857 ^ v4835)
   t90 = (v4864 * v4824)
   t91 = (v4871 ^ v4804)
   t92 = (v4882 ^ v4875)
   t93 = (v4884 | v4817)
   t94 = concat(extract<63:8>(v4875), ((v4900 == 1) ? 0x1 : 0x0))
   t95 = (v4906 ^ v4904)
   t96 = (v4910 * v4904)
   t97 = (v4921 >> 0x3c)
   t98 = (v4930 >> 0x20)
   t99 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
  t100 = concat(extract<63:8>(v4875), 0x0)
  t101 = (v4939 ^ v4917)
  t102 = (v4953 * v4904)
  t103 = (v4960 ^ v4804)
  t104 = concat(0x0, ((v4979 == 1) ? 0x1 : 0x0))
  t105 = (v5009 ^ v5007)
  t106 = (v5011 * v5007)
  t107 = (v5022 >> 0x3c)
  t108 = (v5031 >> 0x20)
  t109 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
  t110 = (v5040 ^ v5018)
  t111 = (v5047 * v5007)
  t112 = (v5054 ^ v4804)
  t113 = (v5121 + v5073)
  t114 = (v5530 * v3023)
  t115 = (v5536 >> 0x20)
  t116 = zext<?>(v5549)
  t117 = zext<?>(v5552)
  t118 = zext<?>(v5560)
  t119 = zext<?>(v5563)
  t120 = (v5618 >> 0x35)
  t121 = concat(extract<63:16>(v5620), (extract<15:0>(v5620) + zext<?>(v5629)))
  t122 = zext<?>(v5643)
  t123 = zext<?>(v5651)
  t124 = zext<?>(v5659)
  t125 = (v5667 >> 0x3f)
  t126 = zext<?>(v5676)
  t127 = concat(extract<63:8>(v5677), (extract<7:0>(v5669) ^ extract<7:0>(v5659)))
  t128 = concat(extract<63:8>(v5677), ((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)))
  t129 = (v5695 ^ v5693)
  t130 = (v5697 * v5693)
  t131 = (v5708 >> 0x3c)
  t132 = (v5717 >> 0x20)
  t133 = (v5719 >> (zext<64>(extract<7:0>(v5710)) & 0x3f))
  t134 = concat(extract<63:8>(v5677), (((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659)))
  t135 = (v5726 ^ v5704)
  t136 = (v5740 * v5693)
  t137 = (v5753 ^ v5751)
  t138 = (v5755 * v5751)
  t139 = (v5766 >> 0x3c)
  t140 = (v5775 >> 0x20)
  t141 = (v5777 >> (zext<64>(extract<7:0>(v5768)) & 0x3f))
  t142 = (v5784 ^ v5762)
  t143 = (v5791 * v5751)
  t144 = (v5798 ^ v5747)
  t145 = (v5809 ^ v5802)
  t146 = (v5820 ^ v5818)
  t147 = (v5833 * v5818)
  t148 = (v5844 >> 0x3c)
  t149 = (v5853 >> 0x20)
  t150 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
  t151 = (v5862 ^ v5840)
  t152 = (v5869 * v5818)
  t153 = (v5876 ^ v5747)
  t154 = (v5540 ^ v5887)
  t155 = (v5889 * v5887)
  t156 = (v5900 >> 0x3c)
  t157 = (v5909 >> 0x20)
  t158 = (v5911 >> (zext<64>(extract<7:0>(v5902)) & 0x3f))
  t159 = (v5925 ^ v5880)
  t160 = (v5927 | v5811)
  t161 = (v5918 ^ v5896)
  t162 = (v5941 * v5887)
  t163 = (v5948 ^ v5747)
  t164 = (v5959 ^ v5952)
  t165 = (v5961 | v5934)
  t166 = concat(extract<63:8>(v5677), ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659))))
  t167 = concat(extract<63:8>(v5934), ((v5973 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v5934), (((v5973 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659)))))
  t169 = zext<?>(v5986)
  t170 = concat(extract<63:8>(v5987), (extract<7:0>(v5669) ^ (((v5973 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659))))))
  t171 = concat(extract<63:8>(v5987), ((extract<7:0>(v5669) ^ (((v5973 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659))))) & extract<7:0>(v5669)))
  t172 = concat(extract<63:8>(v5987), (((extract<7:0>(v5669) ^ (((v5973 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659))))) & extract<7:0>(v5669)) ^ (((v5973 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659))))))
  t173 = zext<?>(v6063)
  t174 = (v6107 & v6109)
  t175 = (v6111 + v6111)
  t176 = (v6109 + v6126)
  t177 = (v6128 - v6118)
  t178 = (v6130 & v6140)
  t179 = (v6149 >> 0x2a)
  t180 = (v6109 >> 0x29)
  t181 = zext<?>(v6165)
  t182 = zext<?>(v6181)
  t183 = (v6132 & v6140)
  t184 = zext<?>(v6205)
  t185 = zext<?>(v6214)
  t186 = (v6215 << 0x2a)
  t187 = (v6223 | v6190)
  t188 = (v6250 - v6243)
  t189 = zext<?>(v6264)
  t190 = (v6265 + v6254)
  t191 = zext<?>(v6269)
  t192 = (v6267 - v6270)
  t193 = (v6287 - v6230)
  t194 = (v6252 & v6338)
  t195 = (v6262 & v6338)
  t196 = (v6277 & v6338)
  t197 = (v6377 >> 0x23)
  t198 = zext<?>(v6386)
  t199 = concat(0x0, (((~(v6405) & ~(v6409)) == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, (((~(v6422) & ~(v6426)) == 1) ? 0x1 : 0x0))
  t201 = (v6279 & v6338)
  t202 = zext<?>(v6445)
  t203 = zext<?>(v6454)
  t204 = zext<?>(v6471)
  t205 = zext<?>(v6480)
  t206 = (v6481 << 0x23)
  t207 = (v6430 - v6330)
  t208 = (v6496 + v6489)
  t209 = (v6512 + 0x1)
  t210 = zext<?>(v6521)
  t211 = zext<?>(v6524)
  t212 = zext<?>(v6532)
  t213 = (v6540 << 0x22)
  t214 = zext<?>(v6549)
  t215 = zext<?>(v6552)
  t216 = (v6553 << 0x20)
  t217 = (v6560 | v6542)
  t218 = (v6574 & v6567)
  t219 = zext<?>(v6583)
  t220 = (v6567 | v6584)
  t221 = zext<?>(v6593)
  t222 = zext<?>(v6601)
  t223 = zext<?>(v6609)
  t224 = zext<?>(v6623)
  t225 = (v6586 & v6338)
  t226 = zext<?>(v6646)
  t227 = (v6647 << 0x23)
  t228 = (v6631 - v6330)
  t229 = (v6670 + v6655)
  t230 = (v6759 * v6761)
  t231 = (v6790 * v6792)
  t232 = (v6821 | v4545)
  t233 = (v6839 | v6832)
  t234 = (v6823 | v6841)
  t235 = (v6848 * v6877)
  t236 = (v6885 * v6877)
  t237 = (v6879 * v6891)
  t238 = (v6887 + v6895)
  t239 = (v6945 * v6937)
  t240 = (v6939 * v6956)
  t241 = (v6952 + v6969)
  t242 = (v7055 * v7057)
  t243 = (v7075 * v7077)
  t244 = (v7106 * v6877)
  t245 = (v6893 * v6883)
  t246 = (v7117 + v7113)
  t247 = (v7131 + v6899)
  t248 = (v7154 + v7146)
  t249 = (v6877 * v6883)
  t250 = (v7170 + v7164)
  t251 = (v7261 >> 0x11)
  t252 = (v7270 & v7263)
  t253 = (v7281 * v3010)
  t254 = (v7287 * v7289)
  t255 = zext<?>(v7297)
  t256 = (v7272 | v7298)
  t257 = (v7259 >> 0x33)
  t258 = concat(0x0, (((~(v7330) & ~(v7334)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v7338)
  t260 = (v7347 << 0x22)
  t261 = (v7349 | v7305)
  t262 = (v7363 & v7356)
  t263 = (v7374 + 0x10)
  t264 = zext<?>(v7391)
  t265 = (v7372 & v7407)
  t266 = concat(0x0, (((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0))
  t267 = (v7376 & v7407)
  t268 = zext<?>(v7559)
  t269 = (v7544 + v6973)
  t270 = (v7560 << 0x23)
  t271 = (v7585 + v7576)
  t272 = (v7601 * v7603)
  t273 = (v7609 + v7605)
  t274 = (v7291 + v7283)
  t275 = (v7706 - v7700)
  t276 = (v7755 + v4346)
  t277 = (v8294 * v8292)
  t278 = (v8300 >> 0x20)
  t279 = (v8309 >> 0x3c)
  t280 = (v8302 >> (zext<64>(extract<7:0>(v8311)) & 0x3f))
  t281 = (v8318 ^ v8296)
  t282 = (v8325 * v8292)
  t283 = (v8332 ^ v8288)
  t284 = (v8290 * v8336)
  t285 = -(v8343)
  t286 = (v8368 * v8336)
  t287 = (v8374 ^ v8370)
  t288 = (v8391 * v8336)
  t289 = (v8397 ^ v8288)
  t290 = (v8399 ^ v8393)
  t291 = zext<?>(v8413)
  t292 = zext<?>(v8418)
  t293 = (v8426 * v8336)
  t294 = (v8432 - v8428)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2805)
  t380 = extract<55:48>(v2805)
  t381 = extract<47:40>(v2805)
  t382 = extract<39:32>(v2805)
  t383 = extract<31:24>(v2805)
  t384 = extract<23:16>(v2805)
  t385 = extract<15:8>(v2805)
  t386 = extract<63:56>(v2818)
  t387 = extract<55:48>(v2818)
  t388 = extract<47:40>(v2818)
  t389 = extract<39:32>(v2818)
  t390 = extract<31:24>(v2818)
  t391 = extract<23:16>(v2818)
  t392 = extract<15:8>(v2818)
  t393 = extract<63:56>(v2833)
  t394 = extract<55:48>(v2833)
  t395 = extract<47:40>(v2833)
  t396 = extract<39:32>(v2833)
  t397 = extract<31:24>(v2833)
  t398 = extract<23:16>(v2833)
  t399 = extract<15:8>(v2833)
  t400 = extract<63:56>(v2930)
  t401 = extract<55:48>(v2930)
  t402 = extract<47:40>(v2930)
  t403 = extract<39:32>(v2930)
  t404 = extract<31:24>(v2930)
  t405 = extract<23:16>(v2930)
  t406 = extract<15:8>(v2930)
  t407 = extract<63:56>(v2945)
  t408 = extract<55:48>(v2945)
  t409 = extract<47:40>(v2945)
  t410 = extract<39:32>(v2945)
  t411 = extract<31:24>(v2945)
  t412 = extract<23:16>(v2945)
  t413 = extract<15:8>(v2945)
  t414 = extract<63:56>(v2958)
  t415 = extract<55:48>(v2958)
  t416 = extract<47:40>(v2958)
  t417 = extract<39:32>(v2958)
  t418 = extract<31:24>(v2958)
  t419 = extract<23:16>(v2958)
  t420 = extract<15:8>(v2958)
  t421 = extract<63:56>(v2997)
  t422 = extract<55:48>(v2997)
  t423 = extract<47:40>(v2997)
  t424 = extract<39:32>(v2997)
  t425 = extract<31:24>(v2997)
  t426 = extract<23:16>(v2997)
  t427 = extract<15:8>(v2997)
  t428 = extract<63:56>(v3010)
  t429 = extract<55:48>(v3010)
  t430 = extract<47:40>(v3010)
  t431 = extract<39:32>(v3010)
  t432 = extract<31:24>(v3010)
  t433 = extract<23:16>(v3010)
  t434 = extract<15:8>(v3010)
  t435 = extract<63:56>(v3023)
  t436 = extract<55:48>(v3023)
  t437 = extract<47:40>(v3023)
  t438 = extract<39:32>(v3023)
  t439 = extract<31:24>(v3023)
  t440 = extract<23:16>(v3023)
  t441 = extract<15:8>(v3023)
  t442 = extract<31:0>(v4028)
  t443 = (v4034 & 0x3ffffff)
  t444 = (v4045 & 0x3ffffff)
  t445 = extract<31:0>(v4067)
  t446 = (v4074 & 0x3ffffff)
  t447 = (0x3ffffff & v4110)
  t448 = extract<31:0>(v4150)
  t449 = extract<63:56>(v4346)
  t450 = extract<55:48>(v4346)
  t451 = extract<47:40>(v4346)
  t452 = extract<39:32>(v4346)
  t453 = extract<31:24>(v4346)
  t454 = extract<23:16>(v4346)
  t455 = extract<15:8>(v4346)
  t456 = (v4616 - v4630)
  t457 = (v4964 - v4971)
  t458 = extract<31:0>(v5540)
  t459 = (v5549 & 0x1fffff)
  t460 = extract<31:0>((0x1ffff9 + v5540))
  t461 = (v5560 & 0x1fffff)
  t462 = extract<63:56>(v5538)
  t463 = extract<55:48>(v5538)
  t464 = extract<47:40>(v5538)
  t465 = extract<39:32>(v5538)
  t466 = extract<31:24>(v5538)
  t467 = extract<23:16>(v5538)
  t468 = extract<15:8>(v5538)
  t469 = (v5563 - v5552)
  t470 = (extract<31:0>(v5635) - 0x1)
  t471 = (v5643 >> 0xa)
  t472 = (v5651 & 0x1)
  t473 = extract<31:0>(v5669)
  t474 = extract<63:56>(v5540)
  t475 = extract<55:48>(v5540)
  t476 = extract<47:40>(v5540)
  t477 = extract<39:32>(v5540)
  t478 = extract<31:24>(v5540)
  t479 = extract<23:16>(v5540)
  t480 = extract<15:8>(v5540)
  t481 = (((extract<7:0>(v5669) ^ (((v5973 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659))))) & extract<7:0>(v5669)) ^ (((v5973 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5669) ^ extract<7:0>(v5659)) & extract<7:0>(v5669)) ^ extract<7:0>(v5659)))))
  t482 = zext<?>(v6062)
  t483 = (extract<31:0>(v6158) & 0x13608d)
  t484 = (v6142 - v6126)
  t485 = (extract<31:0>(v6151) + zext<?>(v6175))
  t486 = (v6142 - v6190)
  t487 = (v6181 - (v6165 + zext<?>(v6199)))
  t488 = (v6205 + 0x29b046)
  t489 = extract<31:0>((0x1 + v6237))
  t490 = (extract<31:0>(v6254) & v6264)
  t491 = extract<63:56>(v6289)
  t492 = extract<55:48>(v6289)
  t493 = extract<47:40>(v6289)
  t494 = extract<39:32>(v6289)
  t495 = extract<31:24>(v6289)
  t496 = extract<23:16>(v6289)
  t497 = extract<15:8>(v6289)
  t498 = extract<31:0>(v6379)
  t499 = -(v6349)
  t500 = (v6356 - v6349)
  t501 = (v6363 - v6430)
  t502 = ((extract<31:0>(v6428) + v6386) + zext<?>(v6439))
  t503 = (v6363 - v6356)
  t504 = ((v6454 + extract<31:0>(v6411)) + zext<?>(v6465))
  t505 = (v6471 - v6445)
  t506 = extract<31:0>(v6514)
  t507 = (v6521 & 0x1fffc)
  t508 = (v6524 >> 0x2)
  t509 = (extract<31:0>(v6514) & 0x3)
  t510 = extract<31:0>(v6237)
  t511 = (v6549 >> 0x2)
  t512 = (v6593 & 0x3fff8000)
  t513 = (v6532 | v6601)
  t514 = (v6609 >> 0x1)
  t515 = (v6631 - v6576)
  t516 = (v6623 + zext<?>(v6640))
  t517 = extract<63:56>(v6740)
  t518 = extract<55:48>(v6740)
  t519 = extract<47:40>(v6740)
  t520 = extract<39:32>(v6740)
  t521 = extract<31:24>(v6740)
  t522 = extract<23:16>(v6740)
  t523 = extract<15:8>(v6740)
  t524 = extract<63:56>(v6771)
  t525 = extract<55:48>(v6771)
  t526 = extract<47:40>(v6771)
  t527 = extract<39:32>(v6771)
  t528 = extract<31:24>(v6771)
  t529 = extract<23:16>(v6771)
  t530 = extract<15:8>(v6771)
  t531 = extract<63:56>(v6802)
  t532 = extract<55:48>(v6802)
  t533 = extract<47:40>(v6802)
  t534 = extract<39:32>(v6802)
  t535 = extract<31:24>(v6802)
  t536 = extract<23:16>(v6802)
  t537 = extract<15:8>(v6802)
  t538 = extract<63:56>(v6939)
  t539 = extract<55:48>(v6939)
  t540 = extract<47:40>(v6939)
  t541 = extract<39:32>(v6939)
  t542 = extract<31:24>(v6939)
  t543 = extract<23:16>(v6939)
  t544 = extract<15:8>(v6939)
  t545 = extract<63:56>(v6973)
  t546 = extract<55:48>(v6973)
  t547 = extract<47:40>(v6973)
  t548 = extract<39:32>(v6973)
  t549 = extract<31:24>(v6973)
  t550 = extract<23:16>(v6973)
  t551 = extract<15:8>(v6973)
  t552 = (extract<31:0>(v7295) << 0xf)
  t553 = (v7312 - v7305)
  t554 = (extract<31:0>(v7336) + extract<31:0>(v7314))
  t555 = (v7338 >> 0x1)
  t556 = (v7365 - v7409)
  t557 = extract<63:56>(v7446)
  t558 = extract<55:48>(v7446)
  t559 = extract<47:40>(v7446)
  t560 = extract<39:32>(v7446)
  t561 = extract<31:24>(v7446)
  t562 = extract<23:16>(v7446)
  t563 = extract<15:8>(v7446)
  t564 = extract<63:56>(v7459)
  t565 = extract<55:48>(v7459)
  t566 = extract<47:40>(v7459)
  t567 = extract<39:32>(v7459)
  t568 = extract<31:24>(v7459)
  t569 = extract<23:16>(v7459)
  t570 = extract<15:8>(v7459)
  t571 = extract<63:56>(v7472)
  t572 = extract<55:48>(v7472)
  t573 = extract<47:40>(v7472)
  t574 = extract<39:32>(v7472)
  t575 = extract<31:24>(v7472)
  t576 = extract<23:16>(v7472)
  t577 = extract<15:8>(v7472)
  t578 = extract<63:56>(v7067)
  t579 = extract<55:48>(v7067)
  t580 = extract<47:40>(v7067)
  t581 = extract<39:32>(v7067)
  t582 = extract<31:24>(v7067)
  t583 = extract<23:16>(v7067)
  t584 = extract<15:8>(v7067)
  t585 = extract<63:56>(v7098)
  t586 = extract<55:48>(v7098)
  t587 = extract<47:40>(v7098)
  t588 = extract<39:32>(v7098)
  t589 = extract<31:24>(v7098)
  t590 = extract<23:16>(v7098)
  t591 = extract<15:8>(v7098)
  t592 = extract<63:56>(v7218)
  t593 = extract<55:48>(v7218)
  t594 = extract<47:40>(v7218)
  t595 = extract<39:32>(v7218)
  t596 = extract<31:24>(v7218)
  t597 = extract<23:16>(v7218)
  t598 = extract<15:8>(v7218)
  t599 = (v7544 - 0x10)
  t600 = ((extract<31:0>(v7542) + v7391) + zext<?>(v7553))
  t601 = extract<63:56>(v7669)
  t602 = extract<55:48>(v7669)
  t603 = extract<47:40>(v7669)
  t604 = extract<39:32>(v7669)
  t605 = extract<31:24>(v7669)
  t606 = extract<23:16>(v7669)
  t607 = extract<15:8>(v7669)
  t608 = extract<63:56>(v7736)
  t609 = extract<55:48>(v7736)
  t610 = extract<47:40>(v7736)
  t611 = extract<39:32>(v7736)
  t612 = extract<31:24>(v7736)
  t613 = extract<23:16>(v7736)
  t614 = extract<15:8>(v7736)
  t615 = extract<63:56>(v8186)
  t616 = extract<55:48>(v8186)
  t617 = extract<47:40>(v8186)
  t618 = extract<39:32>(v8186)
  t619 = extract<31:24>(v8186)
  t620 = extract<23:16>(v8186)
  t621 = extract<15:8>(v8186)
  t622 = extract<63:56>(v8218)
  t623 = extract<55:48>(v8218)
  t624 = extract<47:40>(v8218)
  t625 = extract<39:32>(v8218)
  t626 = extract<31:24>(v8218)
  t627 = extract<23:16>(v8218)
  t628 = extract<15:8>(v8218)
  t629 = extract<63:56>(v8216)
  t630 = extract<55:48>(v8216)
  t631 = extract<47:40>(v8216)
  t632 = extract<39:32>(v8216)
  t633 = extract<31:24>(v8216)
  t634 = extract<23:16>(v8216)
  t635 = extract<15:8>(v8216)
  t636 = (extract<31:0>(v8336) * 0x56306e04)
  t637 = (v8413 ^ 0x6df3b34b)
  t638 = extract<7:0>(v8428)
  t639 = (0x2 * extract<7:0>(v8428))
  t640 = (0x3 * extract<7:0>(v8428))
  t641 = (0x4 * extract<7:0>(v8428))
  t642 = (0x5 * extract<7:0>(v8428))
  t643 = (0x6 * extract<7:0>(v8428))
  t644 = (0x7 * extract<7:0>(v8428))
  t645 = (0x8 * extract<7:0>(v8428))
  t646 = (0x9 * extract<7:0>(v8428))
  t647 = (0xa * extract<7:0>(v8428))
  t648 = (0xb * extract<7:0>(v8428))
  t649 = (0xc * extract<7:0>(v8428))
  t650 = (0xd * extract<7:0>(v8428))
  t651 = (0xe * extract<7:0>(v8428))
  t652 = (0xf * extract<7:0>(v8428))
  t653 = (0x10 * extract<7:0>(v8428))
  t654 = (0x11 * extract<7:0>(v8428))
  t655 = (0x12 * extract<7:0>(v8428))
  t656 = (0x13 * extract<7:0>(v8428))
  t657 = (0x14 * extract<7:0>(v8428))
  t658 = (0x15 * extract<7:0>(v8428))
  t659 = (0x16 * extract<7:0>(v8428))
  t660 = (0x17 * extract<7:0>(v8428))
  t661 = (0x18 * extract<7:0>(v8428))
  t662 = (0x19 * extract<7:0>(v8428))
  t663 = (0x1a * extract<7:0>(v8428))
  t664 = (0x1b * extract<7:0>(v8428))
  t665 = (0x1c * extract<7:0>(v8428))
  t666 = (0x1d * extract<7:0>(v8428))
  t667 = (0x1e * extract<7:0>(v8428))
  t668 = (0x1f * extract<7:0>(v8428))
  t669 = (0x20 * extract<7:0>(v8428))
  t670 = (0x21 * extract<7:0>(v8428))
  t671 = (0x22 * extract<7:0>(v8428))
  t672 = (0x23 * extract<7:0>(v8428))
  t673 = (0x24 * extract<7:0>(v8428))
  t674 = (0x25 * extract<7:0>(v8428))
  t675 = (0x26 * extract<7:0>(v8428))
  t676 = (0x27 * extract<7:0>(v8428))
  t677 = (0x28 * extract<7:0>(v8428))
  t678 = (0x29 * extract<7:0>(v8428))
  t679 = (0x2a * extract<7:0>(v8428))
  t680 = (0x2b * extract<7:0>(v8428))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14163b9eb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b91e72: mov rbp, rsp
    rbp = v2770;

    // 0x140b91e7c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b91e87: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b91e90: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140b91e99: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140b91e9e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b91eaa: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140b91eb2: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140b91ee5: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140b91efb: mov rsi, rax
    rsi = v2912;

    // 0x140b91efe: mov r11, rax
    r11 = v2912;

    // 0x140b91f01: sub rsi, rdx
    rsi = t1;

    // 0x140b91f08: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140b91f14: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x140b91f1c: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x140b91f2b: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140b91f55: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140b91f64: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140b91f70: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140b91f93: mov rsi, r11
    rsi = v2916;

    // 0x140b91faa: add rdi, rdx
    rdi = v3056;

    // 0x140b9203b: mov r10, rcx
    r10 = v3214;

    // 0x140b9203e: mov rbx, rcx
    rbx = v3214;

    // 0x140b92041: xor r10, rdi
    r10 = v3224;

    // 0x140b92048: mov rcx, r10
    rcx = v3237;

    // 0x140b9204f: mov rdx, r10
    rdx = v3237;

    // 0x140b92060: add r8, rcx
    r8 = v3266;

    // 0x140b92074: mov r11, rbx
    r11 = v3228;

    // 0x140b92077: mov r14, rbx
    r14 = v3228;

    // 0x140b9207e: xor r11, r10
    r11 = v3287;

    // 0x140b92085: mov rcx, r11
    rcx = v3311;

    // 0x140b9208c: mov rdi, r11
    rdi = v3311;

    // 0x140b920aa: mov r11, rbx
    r11 = v3228;

    // 0x140b920ad: xor r11, r10
    r11 = v3358;

    // 0x140b920b4: mov rcx, r11
    rcx = v3369;

    // 0x140b920bb: mov rbx, r11
    rbx = v3369;

    // 0x140b920e9: mov r10, r14
    r10 = v3291;

    // 0x140b920f8: or r11, rcx
    r11 = v3400;

    // 0x140b92109: mov rbx, r14
    rbx = v3291;

    // 0x140b9210c: xor rbx, r11
    rbx = v3462;

    // 0x140b92113: mov rcx, rbx
    rcx = v3473;

    // 0x140b9211a: mov r14, rbx
    r14 = v3473;

    // 0x140b92149: imul r8, rax
    r8 = v3268;

    // 0x140b92157: mov rax, r15
    rax = v2943;

    // 0x140b9215a: mov rbx, r15
    rbx = v2943;

    // 0x140b9215d: xor rbx, r11
    rbx = v3556;

    // 0x140b92164: mov rcx, rbx
    rcx = v3569;

    // 0x140b9216b: mov rdi, rbx
    rdi = v3569;

    // 0x140b92189: mov r11, r15
    r11 = v2943;

    // 0x140b9218c: xor r11, r10
    r11 = v3617;

    // 0x140b92193: mov rcx, r11
    rcx = v3628;

    // 0x140b9219a: mov rbx, r11
    rbx = v3628;

    // 0x140b921c5: mov r14, r15
    r14 = v2943;

    // 0x140b921c8: xor r14, rbx
    r14 = v3685;

    // 0x140b921cf: mov rcx, r14
    rcx = v3696;

    // 0x140b921d6: mov r11, r14
    r11 = v3696;

    // 0x140b921f4: mov r14, r15
    r14 = v2943;

    // 0x140b921fb: xor r14, rbx
    r14 = v3743;

    // 0x140b92202: mov rcx, r14
    rcx = v3765;

    // 0x140b92209: mov r15, r14
    r15 = v3765;

    // 0x140b92237: sub r8, rsi
    r8 = v3598;

    // 0x140b92251: xor rax, r11
    rax = v3858;

    // 0x140b92258: mov rcx, rax
    rcx = v3867;

    // 0x140b9225f: mov r15, rax
    r15 = v3867;

    // 0x140b92287: lea rax, [rsi + rax]
    rax = v3924;

    // 0x140b922c2: sub r11, r10
    r11 = v3987;

    // 0x140b922c9: add r11, r10
    r11 = v3952;

    // 0x140b922e6: imul rax, qword ptr [rbp - 0xa0]
    rax = t2;

    // 0x140b922f3: mov r8d, eax
    r8 = t3;

    // 0x140b922f6: and r8d, esi
    r8 = t4;

    // 0x140b922f9: lea ecx, [rdi + rax]
    rcx = t5;

    // 0x140b922fc: and ecx, esi
    rcx = t6;

    // 0x140b922fe: mov r15, rdi
    r15 = v3928;

    // 0x140b92305: mov r10, rax
    r10 = v4028;

    // 0x140b92308: shr r10, 0x1a
    r10 = t7;

    // 0x140b9230c: mov r14d, r10d
    r14 = t8;

    // 0x140b9230f: and r14d, esi
    r14 = t9;

    // 0x140b9231c: add r10d, edi
    r10 = t10;

    // 0x140b9231f: and esi, r10d
    rsi = t11;

    // 0x140b92322: shl r10, 0x1a
    r10 = t12;

    // 0x140b92326: or rcx, r10
    rcx = t13;

    // 0x140b92329: mov r8, r15
    r8 = v4056;

    // 0x140b92330: shr rax, 0x34
    rax = t14;

    // 0x140b92334: add eax, r8d
    rax = t15;

    // 0x140b92352: add esi, eax
    rsi = t15;

    // 0x140b9235e: and rax, rcx
    rax = t16;

    // 0x140b92361: shl rsi, 0x34
    rsi = t17;

    // 0x140b92365: or rax, rsi
    rax = t18;

    // 0x140b92372: mov r8, rax
    r8 = v4237;

    // 0x140b92375: xor r8, rdi
    r8 = t19;

    // 0x140b92378: imul r8, rdi
    r8 = t20;

    // 0x140b9237c: mov rcx, r8
    rcx = v4255;

    // 0x140b9237f: shr rcx, 0x3c
    rcx = t21;

    // 0x140b92383: mov r14, r8
    r14 = v4255;

    // 0x140b92386: shr r14, 0x20
    r14 = t22;

    // 0x140b9238a: shr r14, cl
    r14 = t23;

    // 0x140b92397: mov rbx, rax
    rbx = v4237;

    // 0x140b9239a: xor rbx, r10
    rbx = t24;

    // 0x140b9239d: imul rbx, r10
    rbx = t25;

    // 0x140b923a1: mov rcx, rbx
    rcx = v4295;

    // 0x140b923a4: shr rcx, 0x3c
    rcx = t26;

    // 0x140b923a8: mov rsi, rbx
    rsi = v4295;

    // 0x140b923ab: shr rsi, 0x20
    rsi = t27;

    // 0x140b923af: shr rsi, cl
    rsi = t28;

    // 0x140b923b2: xor r14, r8
    r14 = t29;

    // 0x140b923b5: imul r14, rdi
    r14 = t30;

    // 0x140b923b9: xor rsi, rbx
    rsi = t31;

    // 0x140b923bc: imul rsi, r10
    rsi = t32;

    // 0x140b923c0: xor r14, rsi
    r14 = t33;

    // 0x140b923ca: mov rdi, r14
    rdi = v4346;

    // 0x140b923cd: sub rdi, r11
    rdi = v4364;

    // 0x140b923da: mov rbx, rax
    rbx = v4237;

    // 0x140b923dd: xor rbx, r10
    rbx = t34;

    // 0x140b923e0: imul rbx, r10
    rbx = t35;

    // 0x140b923e4: mov rcx, rbx
    rcx = v4385;

    // 0x140b923e7: shr rcx, 0x3c
    rcx = t36;

    // 0x140b923eb: mov r14, rbx
    r14 = v4385;

    // 0x140b923ee: shr r14, 0x20
    r14 = t37;

    // 0x140b923f2: shr r14, cl
    r14 = t38;

    // 0x140b923ff: add r8, rdi
    r8 = t39;

    // 0x140b92402: xor r14, rbx
    r14 = t40;

    // 0x140b92405: imul r14, r10
    r14 = t41;

    // 0x140b92409: xor r14, rsi
    r14 = t42;

    // 0x140b92418: xor rdi, r14
    rdi = t43;

    // 0x140b9241b: setne cl
    rcx = t44;

    // 0x140b9242c: mov rbx, rax
    rbx = v4237;

    // 0x140b9242f: xor rbx, r10
    rbx = t45;

    // 0x140b92432: imul rbx, r10
    rbx = t46;

    // 0x140b92436: mov rcx, rbx
    rcx = v4482;

    // 0x140b92439: shr rcx, 0x3c
    rcx = t47;

    // 0x140b9243d: mov r14, rbx
    r14 = v4482;

    // 0x140b92440: shr r14, 0x20
    r14 = t48;

    // 0x140b92444: shr r14, cl
    r14 = t49;

    // 0x140b92447: xor r14, rbx
    r14 = t50;

    // 0x140b9244a: imul r14, r10
    r14 = t51;

    // 0x140b9244e: xor r14, rsi
    r14 = t52;

    // 0x140b9245e: xor rcx, r14
    rcx = t53;

    // 0x140b92461: setne r10b
    r10 = t54;

    // 0x140b9246c: or rcx, rdi
    rcx = t55;

    // 0x140b9246f: sete bl
    rbx = t56;

    // 0x140b9247c: xor rax, rdi
    rax = t57;

    // 0x140b9247f: imul rax, rdi
    rax = t58;

    // 0x140b92483: mov rcx, rax
    rcx = v4576;

    // 0x140b92486: shr rcx, 0x3c
    rcx = t59;

    // 0x140b9248a: mov r10, rax
    r10 = v4576;

    // 0x140b9248d: shr r10, 0x20
    r10 = t60;

    // 0x140b92491: shr r10, cl
    r10 = t61;

    // 0x140b92494: xor r10, rax
    r10 = t62;

    // 0x140b92497: imul r10, rdi
    r10 = t63;

    // 0x140b9249b: xor r10, rsi
    r10 = t64;

    // 0x140b9249e: and bl, r9b
    rbx = t65;

    // 0x140b924b9: setne sil
    rsi = t66;

    // 0x140b924c4: sete cl
    rcx = t67;

    // 0x140b924c7: mov r10, rcx
    r10 = v4678;

    // 0x140b924d4: mov r14, qword ptr [rbp - 0x20]
    r14 = v3010;

    // 0x140b924d8: mov rdi, r14
    rdi = v4684;

    // 0x140b924db: xor rdi, rax
    rdi = t68;

    // 0x140b924de: imul rdi, rax
    rdi = t69;

    // 0x140b924e2: mov rcx, rdi
    rcx = v4695;

    // 0x140b924e5: shr rcx, 0x3c
    rcx = t70;

    // 0x140b924e9: mov rsi, rdi
    rsi = v4695;

    // 0x140b924ec: shr rsi, 0x20
    rsi = t71;

    // 0x140b924f0: shr rsi, cl
    rsi = t72;

    // 0x140b924f9: mov r13, r10
    r13 = v4726;

    // 0x140b92500: xor rsi, rdi
    rsi = t73;

    // 0x140b92503: imul rsi, rax
    rsi = t74;

    // 0x140b92511: mov r10, r14
    r10 = v4684;

    // 0x140b92514: xor r10, rdi
    r10 = t75;

    // 0x140b92517: imul r10, rdi
    r10 = t76;

    // 0x140b9251b: mov rcx, r10
    rcx = v4768;

    // 0x140b9251e: shr rcx, 0x3c
    rcx = t77;

    // 0x140b92522: mov rax, r10
    rax = v4768;

    // 0x140b92525: shr rax, 0x20
    rax = t78;

    // 0x140b92529: shr rax, cl
    rax = t79;

    // 0x140b9252c: xor rax, r10
    rax = t80;

    // 0x140b9252f: imul rax, rdi
    rax = t81;

    // 0x140b92533: xor rsi, rax
    rsi = t82;

    // 0x140b92540: xor rdi, rsi
    rdi = t83;

    // 0x140b9254d: mov r10, r14
    r10 = v4684;

    // 0x140b92550: xor r10, rsi
    r10 = t84;

    // 0x140b92553: imul r10, rsi
    r10 = t85;

    // 0x140b92557: mov rcx, r10
    rcx = v4835;

    // 0x140b9255a: shr rcx, 0x3c
    rcx = t86;

    // 0x140b9255e: mov rbx, r10
    rbx = v4835;

    // 0x140b92561: shr rbx, 0x20
    rbx = t87;

    // 0x140b92565: shr rbx, cl
    rbx = t88;

    // 0x140b92568: xor rbx, r10
    rbx = t89;

    // 0x140b9256b: imul rbx, rsi
    rbx = t90;

    // 0x140b9256f: xor rbx, rax
    rbx = t91;

    // 0x140b9257c: xor rcx, rbx
    rcx = t92;

    // 0x140b92583: or rcx, rdi
    rcx = t93;

    // 0x140b92586: sete bl
    rbx = t94;

    // 0x140b92593: mov rdi, r14
    rdi = v4684;

    // 0x140b92596: mov r13, r14
    r13 = v4684;

    // 0x140b92599: xor rdi, rsi
    rdi = t95;

    // 0x140b9259c: imul rdi, rsi
    rdi = t96;

    // 0x140b925a0: mov rcx, rdi
    rcx = v4917;

    // 0x140b925a3: shr rcx, 0x3c
    rcx = t97;

    // 0x140b925a7: mov r10, rdi
    r10 = v4917;

    // 0x140b925aa: shr r10, 0x20
    r10 = t98;

    // 0x140b925ae: shr r10, cl
    r10 = t99;

    // 0x140b925b1: and bl, r9b
    rbx = t100;

    // 0x140b925b4: xor r10, rdi
    r10 = t101;

    // 0x140b925b7: imul r10, rsi
    r10 = t102;

    // 0x140b925bb: xor r10, rax
    r10 = t103;

    // 0x140b925d0: sete sil
    rsi = t104;

    // 0x140b925d9: mov r14, rsi
    r14 = v4987;

    // 0x140b925ea: mov rdi, r13
    rdi = v4908;

    // 0x140b925ed: xor rdi, rsi
    rdi = t105;

    // 0x140b925f0: imul rdi, rsi
    rdi = t106;

    // 0x140b925f4: mov rcx, rdi
    rcx = v5018;

    // 0x140b925f7: shr rcx, 0x3c
    rcx = t107;

    // 0x140b925fb: mov r9, rdi
    r9 = v5018;

    // 0x140b925fe: shr r9, 0x20
    r9 = t108;

    // 0x140b92602: shr r9, cl
    r9 = t109;

    // 0x140b92605: xor r9, rdi
    r9 = t110;

    // 0x140b92608: imul r9, rsi
    r9 = t111;

    // 0x140b9260c: xor r9, rax
    r9 = t112;

    // 0x140b9260f: sub r9, r11
    r9 = v5058;

    // 0x140b92612: sub r9, r8
    r9 = v5065;

    // 0x140b9261f: mov r10, r15
    r10 = v4056;

    // 0x140b92622: xor r10, rax
    r10 = v5081;

    // 0x140b92629: mov rcx, r10
    rcx = v5092;

    // 0x140b92630: mov rsi, r10
    rsi = v5092;

    // 0x140b92644: add r12, r9
    r12 = t113;

    // 0x140b92658: mov r10, r15
    r10 = v4056;

    // 0x140b9265b: xor r10, r9
    r10 = v5142;

    // 0x140b92662: mov rcx, r10
    rcx = v5153;

    // 0x140b92669: mov rax, r10
    rax = v5153;

    // 0x140b92687: mov r10, r15
    r10 = v4056;

    // 0x140b92691: xor r10, r9
    r10 = v5200;

    // 0x140b92698: mov rcx, r10
    rcx = v5222;

    // 0x140b9269f: mov rbx, r10
    rbx = v5222;

    // 0x140b926da: mov r10, r15
    r10 = v4056;

    // 0x140b926dd: xor r10, r9
    r10 = v5294;

    // 0x140b926e4: mov rcx, r10
    rcx = v5305;

    // 0x140b926eb: mov rbx, r10
    rbx = v5305;

    // 0x140b92718: mov r9, rcx
    r9 = v5379;

    // 0x140b92725: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3228;

    // 0x140b92729: xor rsi, rax
    rsi = v5383;

    // 0x140b92730: mov rcx, rsi
    rcx = v5394;

    // 0x140b92737: mov r10, rsi
    r10 = v5394;

    // 0x140b92741: mov rcx, qword ptr [rbp - 8]
    rcx = v3192;

    // 0x140b92748: mov r14, r9
    r14 = v5425;

    // 0x140b92752: mov r9, qword ptr [rbp - 0x10]
    r9 = v3534;

    // 0x140b92772: add rdi, r11
    rdi = v4001;

    // 0x140b92775: mov rsi, r10
    rsi = v5476;

    // 0x140b92778: sub rsi, r11
    rsi = v5504;

    // 0x140b9277b: sub rsi, r8
    rsi = v5506;

    // 0x140b9277e: sub rsi, r12
    rsi = v5514;

    // 0x140b9278b: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t114;

    // 0x140b92793: mov rax, rcx
    rax = v5532;

    // 0x140b92796: mov rdx, rcx
    rdx = v5532;

    // 0x140b92799: shr rax, 0x20
    rax = t115;

    // 0x140b927a2: mov ebx, eax
    rbx = t116;

    // 0x140b927a4: and ebx, ecx
    rbx = t117;

    // 0x140b927a6: lea r8d, [rax + 0x1ffff9]
    r8 = t118;

    // 0x140b927ad: and r8d, ecx
    r8 = t119;

    // 0x140b927ba: sub r12, rdi
    r12 = v5571;

    // 0x140b927c1: sub rsi, r12
    rsi = v5522;

    // 0x140b927d9: mov r10, rdx
    r10 = v5538;

    // 0x140b927dc: shr r10, 0x35
    r10 = t120;

    // 0x140b927e3: adc r10w, 0
    r10 = t121;

    // 0x140b927e8: dec r10d
    r10 = t122;

    // 0x140b927eb: shr r10d, 0xa
    r10 = t123;

    // 0x140b927ef: and r10d, 1
    r10 = t124;

    // 0x140b927f3: mov r8, rdx
    r8 = v5538;

    // 0x140b927f6: shr r8, 0x3f
    r8 = t125;

    // 0x140b927fa: mov r11d, r8d
    r11 = t126;

    // 0x140b927fd: xor r11b, r10b
    r11 = t127;

    // 0x140b92800: and r11b, r8b
    r11 = t128;

    // 0x140b9280d: mov r14, rax
    r14 = v5540;

    // 0x140b92810: xor r14, rbx
    r14 = t129;

    // 0x140b92813: imul r14, rbx
    r14 = t130;

    // 0x140b92817: mov rcx, r14
    rcx = v5704;

    // 0x140b9281a: shr rcx, 0x3c
    rcx = t131;

    // 0x140b9281e: mov r9, r14
    r9 = v5704;

    // 0x140b92821: shr r9, 0x20
    r9 = t132;

    // 0x140b92825: shr r9, cl
    r9 = t133;

    // 0x140b92828: xor r11b, r10b
    r11 = t134;

    // 0x140b9282b: xor r9, r14
    r9 = t135;

    // 0x140b9282e: imul r9, rbx
    r9 = t136;

    // 0x140b9283c: mov rbx, rax
    rbx = v5540;

    // 0x140b9283f: xor rbx, r10
    rbx = t137;

    // 0x140b92842: imul rbx, r10
    rbx = t138;

    // 0x140b92846: mov rcx, rbx
    rcx = v5762;

    // 0x140b92849: shr rcx, 0x3c
    rcx = t139;

    // 0x140b9284d: mov r14, rbx
    r14 = v5762;

    // 0x140b92850: shr r14, 0x20
    r14 = t140;

    // 0x140b92854: shr r14, cl
    r14 = t141;

    // 0x140b92857: xor r14, rbx
    r14 = t142;

    // 0x140b9285a: imul r14, r10
    r14 = t143;

    // 0x140b9285e: xor r14, r9
    r14 = t144;

    // 0x140b9286b: xor r10, r14
    r10 = t145;

    // 0x140b92878: mov r13, rax
    r13 = v5540;

    // 0x140b9287f: xor r13, r14
    r13 = t146;

    // 0x140b92882: imul r13, r14
    r13 = t147;

    // 0x140b92886: mov rcx, r13
    rcx = v5840;

    // 0x140b92889: shr rcx, 0x3c
    rcx = t148;

    // 0x140b9288d: mov rbx, r13
    rbx = v5840;

    // 0x140b92890: shr rbx, 0x20
    rbx = t149;

    // 0x140b92894: shr rbx, cl
    rbx = t150;

    // 0x140b92897: xor rbx, r13
    rbx = t151;

    // 0x140b9289a: imul rbx, r14
    rbx = t152;

    // 0x140b9289e: xor rbx, r9
    rbx = t153;

    // 0x140b928ab: xor rax, r14
    rax = t154;

    // 0x140b928ae: imul rax, r14
    rax = t155;

    // 0x140b928b2: mov rcx, rax
    rcx = v5896;

    // 0x140b928b5: shr rcx, 0x3c
    rcx = t156;

    // 0x140b928b9: mov r13, rax
    r13 = v5896;

    // 0x140b928bc: shr r13, 0x20
    r13 = t157;

    // 0x140b928c0: shr r13, cl
    r13 = t158;

    // 0x140b928cd: xor rcx, rbx
    rcx = t159;

    // 0x140b928d0: or rcx, r10
    rcx = t160;

    // 0x140b928d3: xor r13, rax
    r13 = t161;

    // 0x140b928d6: imul r13, r14
    r13 = t162;

    // 0x140b928da: xor r13, r9
    r13 = t163;

    // 0x140b928e7: xor rax, r13
    rax = t164;

    // 0x140b928ea: or rax, rcx
    rax = t165;

    // 0x140b928ed: not r11b
    r11 = t166;

    // 0x140b928f0: setne cl
    rcx = t167;

    // 0x140b928f3: and cl, r11b
    rcx = t168;

    // 0x140b928f6: mov eax, r8d
    rax = t169;

    // 0x140b928f9: xor al, cl
    rax = t170;

    // 0x140b928fb: and al, r8b
    rax = t171;

    // 0x140b928fe: sub rsi, r15
    rsi = v5585;

    // 0x140b9290e: add rdi, qword ptr [rbp - 0xb0]
    rdi = v2792;

    // 0x140b92915: add rdi, r12
    rdi = v6021;

    // 0x140b92918: add rdi, r15
    rdi = v6029;

    // 0x140b92928: xor al, cl
    rax = t172;

    // 0x140b9292a: movzx eax, al
    rax = t173;

    // 0x140b92938: add rdx, r8
    rdx = v6047;

    // 0x140b9294c: mov r8, qword ptr [rbp - 0x38]
    r8 = v2833;

    // 0x140b92950: and rax, r8
    rax = t174;

    // 0x140b92953: add rax, rax
    rax = t175;

    // 0x140b92960: lea rcx, [r8 + rdx]
    rcx = t176;

    // 0x140b92964: mov rsi, rcx
    rsi = v6128;

    // 0x140b92967: sub rcx, rax
    rcx = t177;

    // 0x140b92974: and rsi, rdi
    rsi = t178;

    // 0x140b92977: mov rax, r8
    rax = v6109;

    // 0x140b9297a: shr rax, 0x2a
    rax = t179;

    // 0x140b9297e: shr r8, 0x29
    r8 = t180;

    // 0x140b92982: and r8d, 0x13608d
    r8 = t181;

    // 0x140b9298c: adc eax, 0
    rax = t182;

    // 0x140b9298f: and rcx, rdi
    rcx = t183;

    // 0x140b92995: sbb eax, r8d
    rax = t184;

    // 0x140b92998: add eax, 0x29b046
    rax = t185;

    // 0x140b9299d: shl rax, 0x2a
    rax = t186;

    // 0x140b929a1: or rax, rcx
    rax = t187;

    // 0x140b929a4: mov r14, qword ptr [rbp - 0x68]
    r14 = v5538;

    // 0x140b929a8: mov rcx, r14
    rcx = v6237;

    // 0x140b929ab: mov r15, qword ptr [rbp - 0x40]
    r15 = v2984;

    // 0x140b929af: or rcx, r15
    rcx = v6239;

    // 0x140b929b2: lea rdx, [r14 + r15]
    rdx = v6237;

    // 0x140b929b6: mov rdi, rdx
    rdi = v6250;

    // 0x140b929b9: sub rdx, rcx
    rdx = t188;

    // 0x140b929bc: mov rsi, rdx
    rsi = v6254;

    // 0x140b929bf: lea r8d, [r14 + 1]
    r8 = t189;

    // 0x140b929c3: lea rcx, [r8 + rdx]
    rcx = t190;

    // 0x140b929c7: and edx, r8d
    rdx = t191;

    // 0x140b929ca: mov r8, rcx
    r8 = v6267;

    // 0x140b929cd: sub rcx, rdx
    rcx = t192;

    // 0x140b929d0: mov r9, qword ptr [rbp - 0x18]
    r9 = v2805;

    // 0x140b929d4: sub r9, rax
    r9 = t193;

    // 0x140b929db: mov r13, qword ptr [rbp - 0x78]
    r13 = v4987;

    // 0x140b929df: mov rdx, r13
    rdx = v6308;

    // 0x140b929e2: or rdx, qword ptr [rbp - 0x98]
    rdx = v3969;

    // 0x140b929e9: or rdx, qword ptr [rbp - 0x70]
    rdx = v4726;

    // 0x140b929f1: add rax, rdx
    rax = v6230;

    // 0x140b929fe: mov r10, r15
    r10 = v6241;

    // 0x140b92a04: and rdi, r12
    rdi = t194;

    // 0x140b92a07: and rsi, r12
    rsi = t195;

    // 0x140b92a0a: and r8, r12
    r8 = t196;

    // 0x140b92a11: mov r9, r14
    r9 = v6237;

    // 0x140b92a14: shr r9, 0x23
    r9 = t197;

    // 0x140b92a18: mov ebx, r9d
    rbx = t198;

    // 0x140b92a1b: or ebx, r15d
    rbx = t198;

    // 0x140b92a24: seta r11b
    r11 = t199;

    // 0x140b92a2e: seta r10b
    r10 = t200;

    // 0x140b92a32: and rcx, r12
    rcx = t201;

    // 0x140b92a38: adc r10d, ebx
    r10 = t202;

    // 0x140b92a3b: add r9d, r15d
    r9 = t203;

    // 0x140b92a41: adc r9d, r11d
    r9 = t204;

    // 0x140b92a44: sub r9d, r10d
    r9 = t205;

    // 0x140b92a47: shl r9, 0x23
    r9 = t206;

    // 0x140b92a4b: sub rcx, rax
    rcx = t207;

    // 0x140b92a4e: add rcx, r9
    rcx = t208;

    // 0x140b92a51: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5540;

    // 0x140b92a55: inc rsi
    rsi = t209;

    // 0x140b92a58: mov edi, esi
    rdi = t210;

    // 0x140b92a5a: and edi, 0x1fffc
    rdi = t211;

    // 0x140b92a60: shr edi, 2
    rdi = t212;

    // 0x140b92a63: mov r8, rdi
    r8 = v6533;

    // 0x140b92a66: shl r8, 0x22
    r8 = t213;

    // 0x140b92a6a: mov ebx, esi
    rbx = t214;

    // 0x140b92a6c: and esi, 3
    rsi = t215;

    // 0x140b92a6f: shl rsi, 0x20
    rsi = t216;

    // 0x140b92a73: or rsi, r8
    rsi = t217;

    // 0x140b92a80: and r8, rsi
    r8 = t218;

    // 0x140b92a83: mov r9d, r14d
    r9 = t219;

    // 0x140b92a86: or rsi, r9
    rsi = t220;

    // 0x140b92a89: shr ebx, 2
    rbx = t221;

    // 0x140b92a8c: and ebx, 0x3fff8000
    rbx = t222;

    // 0x140b92a92: or edi, ebx
    rdi = t223;

    // 0x140b92a94: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5425;

    // 0x140b92a9f: shr edi, 1
    rdi = t224;

    // 0x140b92aa1: and rsi, r12
    rsi = t225;

    // 0x140b92aa7: adc edi, 0
    rdi = t226;

    // 0x140b92aaa: shl rdi, 0x23
    rdi = t227;

    // 0x140b92aae: sub rsi, rax
    rsi = t228;

    // 0x140b92ab1: sub rsi, rcx
    rsi = v6662;

    // 0x140b92ab4: add rsi, rdi
    rsi = t229;

    // 0x140b92ab7: add rax, rcx
    rax = v6330;

    // 0x140b92aba: add rcx, rdx
    rcx = v6326;

    // 0x140b92abd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6289;

    // 0x140b92ac1: sub rdx, rcx
    rdx = v6702;

    // 0x140b92ac4: mov r8, qword ptr [rbp - 0x10]
    r8 = v5447;

    // 0x140b92acc: add rax, rsi
    rax = v6686;

    // 0x140b92acf: sub rdx, rsi
    rdx = v6704;

    // 0x140b92ad2: mov rcx, qword ptr [rbp - 8]
    rcx = v6066;

    // 0x140b92ada: add rdx, rax
    rdx = v6718;

    // 0x140b92aeb: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x140b92aef: imul rdx, rax
    rdx = t230;

    // 0x140b92af7: add rdx, rax
    rdx = v6761;

    // 0x140b92b08: mov rax, qword ptr [rbp - 0x50]
    rax = v2930;

    // 0x140b92b0c: imul rdx, rax
    rdx = t231;

    // 0x140b92b14: add rdx, rax
    rdx = v6792;

    // 0x140b92b1b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4665;

    // 0x140b92b22: or r12, qword ptr [rbp - 0xe0]
    r12 = t232;

    // 0x140b92b29: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2867;

    // 0x140b92b2d: or rcx, r13
    rcx = v6830;

    // 0x140b92b30: mov rax, qword ptr [rbp - 0x30]
    rax = v4458;

    // 0x140b92b34: or rax, rcx
    rax = t233;

    // 0x140b92b37: or r12, rax
    r12 = t234;

    // 0x140b92b3a: mov r11, qword ptr [rbp - 0x90]
    r11 = v2848;

    // 0x140b92b4e: or r10, rcx
    r10 = v6832;

    // 0x140b92b51: mov r15, qword ptr [rbp - 0x100]
    r15 = v2997;

    // 0x140b92b58: imul r12, r15
    r12 = t235;

    // 0x140b92b6a: imul rax, r15
    rax = t236;

    // 0x140b92b78: mov r14, r12
    r14 = v6879;

    // 0x140b92b7b: imul r12, rcx
    r12 = t237;

    // 0x140b92b7f: add rax, r12
    rax = t238;

    // 0x140b92b82: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4056;

    // 0x140b92b89: lea rsi, [rax + rdx]
    rsi = v6899;

    // 0x140b92b8d: mov rdi, r9
    rdi = v6617;

    // 0x140b92b94: mov r9, r10
    r9 = v6870;

    // 0x140b92b97: or r9, qword ptr [rbp - 0x70]
    r9 = v6917;

    // 0x140b92b9f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3010;

    // 0x140b92ba3: imul r9, rdx
    r9 = v6937;

    // 0x140b92bb4: imul r10, rdx
    r10 = t239;

    // 0x140b92bc6: imul r9, rdx
    r9 = t240;

    // 0x140b92bca: add r10, r9
    r10 = t241;

    // 0x140b92bd1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3228;

    // 0x140b92bd5: add rdx, r10
    rdx = v6973;

    // 0x140b92be0: or rdi, r8
    rdi = v6712;

    // 0x140b92bed: mov r10, qword ptr [rbp - 0x48]
    r10 = v2943;

    // 0x140b92bf9: add rdx, r10
    rdx = v7026;

    // 0x140b92c0a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2945;

    // 0x140b92c11: imul rbx, rdx
    rbx = t242;

    // 0x140b92c19: add rbx, rdx
    rbx = v7057;

    // 0x140b92c26: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2958;

    // 0x140b92c2d: imul r10, rdx
    r10 = t243;

    // 0x140b92c39: add r10, rdx
    r10 = v7077;

    // 0x140b92c3f: imul rcx, r15
    rcx = t244;

    // 0x140b92c43: imul r14, r13
    r14 = t245;

    // 0x140b92c47: add r14, rcx
    r14 = t246;

    // 0x140b92c57: add rcx, rax
    rcx = t247;

    // 0x140b92c5a: sub rcx, rsi
    rcx = v7138;

    // 0x140b92c67: add rax, rcx
    rax = t248;

    // 0x140b92c6a: imul r15, r13
    r15 = t249;

    // 0x140b92c6e: mov rcx, r12
    rcx = v6895;

    // 0x140b92c71: sub rcx, rsi
    rcx = v7168;

    // 0x140b92c74: add rcx, r15
    rcx = t250;

    // 0x140b92c77: add rsi, r14
    rsi = v7121;

    // 0x140b92c7e: sub rcx, rax
    rcx = v7178;

    // 0x140b92c81: add rsi, rax
    rsi = v7186;

    // 0x140b92c89: add rsi, rcx
    rsi = v7206;

    // 0x140b92c96: mov rax, qword ptr [rbp - 0x110]
    rax = v2971;

    // 0x140b92c9d: mov r13, rax
    r13 = v7228;

    // 0x140b92ca8: add r13, rax
    r13 = v7228;

    // 0x140b92cb2: mov r12, qword ptr [rbp - 0x68]
    r12 = v5538;

    // 0x140b92cb6: mov rax, r12
    rax = v7259;

    // 0x140b92cb9: shr rax, 0x11
    rax = t251;

    // 0x140b92cc7: and r15, rax
    r15 = t252;

    // 0x140b92cd8: imul r14, qword ptr [rbp - 0x20]
    r14 = t253;

    // 0x140b92cdd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6939;

    // 0x140b92ceb: imul rdi, rax
    rdi = t254;

    // 0x140b92cef: mov rax, qword ptr [rbp - 0x80]
    rax = v5540;

    // 0x140b92cf3: shl eax, 0xf
    rax = t255;

    // 0x140b92cf6: or r15, rax
    r15 = t256;

    // 0x140b92cf9: mov rdx, rax
    rdx = v7298;

    // 0x140b92cfc: shr r12, 0x33
    r12 = t257;

    // 0x140b92d05: seta al
    rax = t258;

    // 0x140b92d08: add eax, r12d
    rax = t259;

    // 0x140b92d0b: mov r12, rax
    r12 = v7339;

    // 0x140b92d0e: shl r12, 0x22
    r12 = t260;

    // 0x140b92d12: or r12, r15
    r12 = t261;

    // 0x140b92d1f: and r15, r12
    r15 = t262;

    // 0x140b92d22: lea rdx, [r12 + rcx]
    rdx = v7356;

    // 0x140b92d26: lea r11, [rcx + r12]
    r11 = v7356;

    // 0x140b92d2a: add r11, 0x10
    r11 = t263;

    // 0x140b92d32: shr eax, 1
    rax = t264;

    // 0x140b92d34: add eax, ecx
    rax = t264;

    // 0x140b92d40: and rdx, r8
    rdx = t265;

    // 0x140b92d48: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x140b92d4f: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6088;

    // 0x140b92d5a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6740;

    // 0x140b92d63: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6771;

    // 0x140b92d6c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6802;

    // 0x140b92d78: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7036;

    // 0x140b92da4: seta cl
    rcx = t266;

    // 0x140b92da7: and r11, r8
    r11 = t267;

    // 0x140b92dae: adc ecx, eax
    rcx = t268;

    // 0x140b92db0: add r11, qword ptr [rbp - 0x38]
    r11 = t269;

    // 0x140b92db4: shl rcx, 0x23
    rcx = t270;

    // 0x140b92db8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7002;

    // 0x140b92dbc: sub r11, rdx
    r11 = v7568;

    // 0x140b92dbf: add r11, rcx
    r11 = t271;

    // 0x140b92dc2: mov rax, qword ptr [rbp - 0x20]
    rax = v3010;

    // 0x140b92dd0: imul rax, rcx
    rax = t272;

    // 0x140b92dd4: sub r9, rdx
    r9 = v6969;

    // 0x140b92dd7: add r9, rax
    r9 = t273;

    // 0x140b92dda: add rdi, r14
    rdi = t274;

    // 0x140b92ddd: add rdi, rdx
    rdi = v7625;

    // 0x140b92de0: mov r14, qword ptr [rbp - 0x10]
    r14 = v5447;

    // 0x140b92de8: sub r9, r11
    r9 = v7617;

    // 0x140b92deb: add rdi, r11
    rdi = v7633;

    // 0x140b92dee: mov r11, qword ptr [rbp - 8]
    r11 = v6066;

    // 0x140b92df6: add rdi, r9
    rdi = v7655;

    // 0x140b92e01: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3023;

    // 0x140b92e08: mov rax, qword ptr [rbp - 0x88]
    rax = v4056;

    // 0x140b92e0f: sub rcx, rax
    rcx = v7688;

    // 0x140b92e12: imul rcx, qword ptr [rbp - 0x60]
    rcx = v7692;

    // 0x140b92e17: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5538;

    // 0x140b92e1b: sub rdx, rax
    rdx = v7704;

    // 0x140b92e1e: add rax, rcx
    rax = v7700;

    // 0x140b92e21: sub rdx, rcx
    rdx = t275;

    // 0x140b92e24: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7017;

    // 0x140b92e2c: add rdx, rax
    rdx = v7714;

    // 0x140b92e41: add rax, qword ptr [rbp - 0xf0]
    rax = t276;

    // 0x140b92e66: mov r9, qword ptr [rbp - 0x70]
    r9 = v4726;

    // 0x140b92e6e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2899;

    // 0x140b92e75: mov rcx, rdi
    rcx = v7790;

    // 0x140b92e78: sub rcx, rax
    rcx = v7792;

    // 0x140b92e7b: mov rsi, rcx
    rsi = v7794;

    // 0x140b92e7e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2792;

    // 0x140b92e8f: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5476;

    // 0x140b92e99: sub rcx, rdx
    rcx = v7828;

    // 0x140b92ea9: add rax, r8
    rax = v7804;

    // 0x140b92eac: add rax, rdx
    rax = v7854;

    // 0x140b92ec0: add rcx, rsi
    rcx = v7872;

    // 0x140b92edc: mov rdx, r8
    rdx = v7804;

    // 0x140b92ee2: mov r10, rdi
    r10 = v7790;

    // 0x140b92ef2: add rcx, rax
    rcx = v7931;

    // 0x140b92f07: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3934;

    // 0x140b92f2a: add rcx, rdx
    rcx = v7972;

    // 0x140b92f35: sub rdx, rcx
    rdx = v7968;

    // 0x140b92f42: add rsi, rdx
    rsi = v7994;

    // 0x140b92f49: sub rdx, rsi
    rdx = v7986;

    // 0x140b92f56: add rdi, rdx
    rdi = v8016;

    // 0x140b92f5e: sub rdx, rdi
    rdx = v8008;

    // 0x140b92f6b: add r8, rdx
    r8 = v8038;

    // 0x140b92f72: sub rdx, r8
    rdx = v8030;

    // 0x140b92f7f: add r9, rdx
    r9 = v8060;

    // 0x140b92f86: add rax, r10
    rax = v7927;

    // 0x140b92f89: add rax, rcx
    rax = v8074;

    // 0x140b92f8c: add rax, rsi
    rax = v8082;

    // 0x140b92f8f: add rax, rdi
    rax = v8090;

    // 0x140b92f92: add rax, r8
    rax = v8098;

    // 0x140b92f95: add rax, r9
    rax = v8106;

    // 0x140b92faf: pop rbp
    rbp = v2057;

    // 0x14039a1ff: mov rsp, r12
    rsp = v7431;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7446;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7459;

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
    r9 = v7472;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7485;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7067;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7098;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7240;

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
    rbx = v7218;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7669;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7736;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400cb87f: mov rsi, rcx
    rsi = v8166;

    // 0x1400cb896: mov rdx, rcx
    rdx = v8166;

    // 0x1400cb899: imul rdx, rax
    rdx = t277;

    // 0x1400cb89d: mov rbx, rdx
    rbx = v8296;

    // 0x1400cb8a0: shr rbx, 0x20
    rbx = t278;

    // 0x1400cb8a4: mov rcx, rdx
    rcx = v8296;

    // 0x1400cb8a7: shr rcx, 0x3c
    rcx = t279;

    // 0x1400cb8ab: shr rbx, cl
    rbx = t280;

    // 0x1400cb8ae: xor rbx, rdx
    rbx = t281;

    // 0x1400cb8b1: imul rbx, rax
    rbx = t282;

    // 0x1400cb8b5: xor rbx, rsi
    rbx = t283;

    // 0x1400cb8b8: imul rdi, rbx
    rdi = t284;

    // 0x1400cb8c3: neg rdi
    rdi = t285;

    // 0x1400cb8de: imul rcx, rbx
    rcx = t286;

    // 0x1400cb8ec: xor rdx, rcx
    rdx = t287;

    // 0x1400cb902: imul rax, rbx
    rax = t288;

    // 0x1400cb910: xor rdx, rsi
    rdx = t289;

    // 0x1400cb913: xor rdx, rax
    rdx = t290;

    // 0x1400cb916: imul r8d, ebx, 0x56306e04
    r8 = t291;

    // 0x1400cb91d: xor r8d, 0x6df3b34b
    r8 = t292;

    // 0x1400cb92e: imul rax, rbx
    rax = t293;

    // 0x1400cb939: sub r9, rax
    r9 = t294;

    // 0x1400cb93c: xor ecx, ecx
    rcx = 0x0;

    // 0x1400cb93e: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x1403a0f70: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14163b9fc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14163ba0d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b91e71: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b91e80: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xcb;
    *(uint8_t*)0x7fff001fed86 = 0x9f;
    *(uint8_t*)0x7fff001fed85 = 0xd2;
    *(uint8_t*)0x7fff001fed84 = 0x7d;
    *(uint8_t*)0x7fff001fed83 = 0x1b;
    *(uint8_t*)0x7fff001fed82 = 0x73;
    *(uint8_t*)0x7fff001fed81 = 0xba;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140b91e8c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t379;
    *(uint8_t*)0x7fff001fee1e = t380;
    *(uint8_t*)0x7fff001fee1d = t381;
    *(uint8_t*)0x7fff001fee1c = t382;
    *(uint8_t*)0x7fff001fee1b = t383;
    *(uint8_t*)0x7fff001fee1a = t384;
    *(uint8_t*)0x7fff001fee19 = t385;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x140b91e95: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t386;
    *(uint8_t*)0x7fff001fedde = t387;
    *(uint8_t*)0x7fff001feddd = t388;
    *(uint8_t*)0x7fff001feddc = t389;
    *(uint8_t*)0x7fff001feddb = t390;
    *(uint8_t*)0x7fff001fedda = t391;
    *(uint8_t*)0x7fff001fedd9 = t392;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x140b91ea6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t393;
    *(uint8_t*)0x7fff001fedfe = t394;
    *(uint8_t*)0x7fff001fedfd = t395;
    *(uint8_t*)0x7fff001fedfc = t396;
    *(uint8_t*)0x7fff001fedfb = t397;
    *(uint8_t*)0x7fff001fedfa = t398;
    *(uint8_t*)0x7fff001fedf9 = t399;
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x140b91ec6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeca8d19a4c6e070d;

    // 0x140b91ecd: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2867;

    // 0x140b91ede: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeca8d19a4c6e070e;

    // 0x140b91eed: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2899;

    // 0x140b91f10: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t400;
    *(uint8_t*)0x7fff001fede6 = t401;
    *(uint8_t*)0x7fff001fede5 = t402;
    *(uint8_t*)0x7fff001fede4 = t403;
    *(uint8_t*)0x7fff001fede3 = t404;
    *(uint8_t*)0x7fff001fede2 = t405;
    *(uint8_t*)0x7fff001fede1 = t406;
    *(uint64_t*)0x7fff001fede0 = v2930;

    // 0x140b91f24: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t407;
    *(uint8_t*)0x7fff001fed96 = t408;
    *(uint8_t*)0x7fff001fed95 = t409;
    *(uint8_t*)0x7fff001fed94 = t410;
    *(uint8_t*)0x7fff001fed93 = t411;
    *(uint8_t*)0x7fff001fed92 = t412;
    *(uint8_t*)0x7fff001fed91 = t413;
    *(uint64_t*)0x7fff001fed90 = v2945;

    // 0x140b91f33: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t414;
    *(uint8_t*)0x7fff001fed2e = t415;
    *(uint8_t*)0x7fff001fed2d = t416;
    *(uint8_t*)0x7fff001fed2c = t417;
    *(uint8_t*)0x7fff001fed2b = t418;
    *(uint8_t*)0x7fff001fed2a = t419;
    *(uint8_t*)0x7fff001fed29 = t420;
    *(uint64_t*)0x7fff001fed28 = v2958;

    // 0x140b91f42: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2971;

    // 0x140b91f51: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2984;

    // 0x140b91f5d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t421;
    *(uint8_t*)0x7fff001fed36 = t422;
    *(uint8_t*)0x7fff001fed35 = t423;
    *(uint8_t*)0x7fff001fed34 = t424;
    *(uint8_t*)0x7fff001fed33 = t425;
    *(uint8_t*)0x7fff001fed32 = t426;
    *(uint8_t*)0x7fff001fed31 = t427;
    *(uint64_t*)0x7fff001fed30 = v2997;

    // 0x140b91f6c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t428;
    *(uint8_t*)0x7fff001fee16 = t429;
    *(uint8_t*)0x7fff001fee15 = t430;
    *(uint8_t*)0x7fff001fee14 = t431;
    *(uint8_t*)0x7fff001fee13 = t432;
    *(uint8_t*)0x7fff001fee12 = t433;
    *(uint8_t*)0x7fff001fee11 = t434;
    *(uint64_t*)0x7fff001fee10 = v3010;

    // 0x140b91f78: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t435;
    *(uint8_t*)0x7fff001fed8e = t436;
    *(uint8_t*)0x7fff001fed8d = t437;
    *(uint8_t*)0x7fff001fed8c = t438;
    *(uint8_t*)0x7fff001fed8b = t439;
    *(uint8_t*)0x7fff001fed8a = t440;
    *(uint8_t*)0x7fff001fed89 = t441;
    *(uint64_t*)0x7fff001fed88 = v3023;

    // 0x140b91f7f: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2943;

    // 0x140b91fd4: mov qword ptr [rdx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xb8;
    *(uint64_t*)0x7fff001ff008 = v3115;

    // 0x140b92008: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa745ea4e4324a9fc;

    // 0x140b9200e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3192;

    // 0x140b9207a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3228;

    // 0x140b92138: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b92145: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3534;

    // 0x140b921f7: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2943;

    // 0x140b9227d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc32c3efa72ffbaf;

    // 0x140b92299: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3934;

    // 0x140b922a4: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x6c;
    *(uint8_t*)0x7fff001feda6 = 0x1e;
    *(uint8_t*)0x7fff001feda5 = 0xb;
    *(uint8_t*)0x7fff001feda4 = 0x74;
    *(uint8_t*)0x7fff001feda3 = 0x2b;
    *(uint8_t*)0x7fff001feda2 = 0xf;
    *(uint8_t*)0x7fff001feda1 = 0xdc;
    *(uint64_t*)0x7fff001feda0 = v2848;

    // 0x140b922b1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3969;

    // 0x140b922f3: mov r8d, eax
    *(bytes<0>*)<sym> = t442;

    // 0x140b922f6: and r8d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x140b922f9: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t442;

    // 0x140b922fc: and ecx, esi
    *(bytes<0>*)<sym> = t444;

    // 0x140b9230c: mov r14d, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x140b9230f: and r14d, esi
    *(bytes<0>*)<sym> = t446;

    // 0x140b92314: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9231c: add r10d, edi
    *(bytes<0>*)<sym> = t445;

    // 0x140b9231f: and esi, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x140b92334: add eax, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x140b9233a: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b92343: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b923c3: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t449;
    *(uint8_t*)0x7fff001fed46 = t450;
    *(uint8_t*)0x7fff001fed45 = t451;
    *(uint8_t*)0x7fff001fed44 = t452;
    *(uint8_t*)0x7fff001fed43 = t453;
    *(uint8_t*)0x7fff001fed42 = t454;
    *(uint8_t*)0x7fff001fed41 = t455;
    *(uint64_t*)0x7fff001fed40 = v4346;

    // 0x140b9241e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4458;

    // 0x140b92465: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4545;

    // 0x140b924ab: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x140b924b6: cmp r10, rax
    *(bytes<0>*)<sym> = t456;

    // 0x140b924bd: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4665;

    // 0x140b924fc: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4726;

    // 0x140b925c8: cmp r10, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x140b925dc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4987;

    // 0x140b9268a: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4056;

    // 0x140b9274b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5425;

    // 0x140b92759: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5447;

    // 0x140b92767: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x3a;
    *(uint8_t*)0x7fff001fed5e = 0xbf;
    *(uint8_t*)0x7fff001fed5d = 0xb2;
    *(uint8_t*)0x7fff001fed5c = 0x80;
    *(uint8_t*)0x7fff001fed5b = 0x9f;
    *(uint8_t*)0x7fff001fed5a = 0xcf;
    *(uint8_t*)0x7fff001fed59 = 0x9c;
    *(uint64_t*)0x7fff001fed58 = v5476;

    // 0x140b927a2: mov ebx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x140b927a4: and ebx, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x140b927a6: lea r8d, [rax + 0x1ffff9]
    *(bytes<0>*)<sym> = t460;

    // 0x140b927ad: and r8d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x140b927d5: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t462;
    *(uint8_t*)0x7fff001fedce = t463;
    *(uint8_t*)0x7fff001fedcd = t464;
    *(uint8_t*)0x7fff001fedcc = t465;
    *(uint8_t*)0x7fff001fedcb = t466;
    *(uint8_t*)0x7fff001fedca = t467;
    *(uint8_t*)0x7fff001fedc9 = t468;
    *(uint64_t*)0x7fff001fedc8 = v5538;

    // 0x140b927e0: cmp r8d, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x140b927e8: dec r10d
    *(bytes<0>*)<sym> = t470;

    // 0x140b927eb: shr r10d, 0xa
    *(bytes<0>*)<sym> = t471;

    // 0x140b927ef: and r10d, 1
    *(bytes<0>*)<sym> = t472;

    // 0x140b927fa: mov r11d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x140b9287b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t474;
    *(uint8_t*)0x7fff001fedb6 = t475;
    *(uint8_t*)0x7fff001fedb5 = t476;
    *(uint8_t*)0x7fff001fedb4 = t477;
    *(uint8_t*)0x7fff001fedb3 = t478;
    *(uint8_t*)0x7fff001fedb2 = t479;
    *(uint8_t*)0x7fff001fedb1 = t480;
    *(uint64_t*)0x7fff001fedb0 = v5540;

    // 0x140b928f6: mov eax, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x140b9292a: movzx eax, al
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x140b92930: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6066;

    // 0x140b9293b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x16;
    *(uint8_t*)0x7fff001fed6e = 0xc;
    *(uint8_t*)0x7fff001fed6d = 0x3c;
    *(uint8_t*)0x7fff001fed6c = 0x6f;
    *(uint8_t*)0x7fff001fed6b = 0xab;
    *(uint8_t*)0x7fff001fed6a = 0x89;
    *(uint8_t*)0x7fff001fed69 = 0x40;
    *(uint64_t*)0x7fff001fed68 = v6088;

    // 0x140b92982: and r8d, 0x13608d
    *(bytes<0>*)<sym> = t483;

    // 0x140b92989: cmp rsi, rdx
    *(bytes<0>*)<sym> = t484;

    // 0x140b9298c: adc eax, 0
    *(bytes<0>*)<sym> = t485;

    // 0x140b92992: cmp rsi, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x140b92995: sbb eax, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x140b92998: add eax, 0x29b046
    *(bytes<0>*)<sym> = t488;

    // 0x140b929bf: lea r8d, [r14 + 1]
    *(bytes<0>*)<sym> = t489;

    // 0x140b929c7: and edx, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x140b929d7: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t491;
    *(uint8_t*)0x7fff001fee1e = t492;
    *(uint8_t*)0x7fff001fee1d = t493;
    *(uint8_t*)0x7fff001fee1c = t494;
    *(uint8_t*)0x7fff001fee1b = t495;
    *(uint8_t*)0x7fff001fee1a = t496;
    *(uint8_t*)0x7fff001fee19 = t497;
    *(uint64_t*)0x7fff001fee18 = v6289;

    // 0x140b92a18: mov ebx, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x140b92a21: cmp r10, rdi
    *(bytes<0>*)<sym> = t499;

    // 0x140b92a2b: cmp rsi, rdi
    *(bytes<0>*)<sym> = t500;

    // 0x140b92a35: cmp r8, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x140b92a38: adc r10d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x140b92a3b: add r9d, r15d
    *(bytes<0>*)<sym> = t498;

    // 0x140b92a3e: cmp r8, rsi
    *(bytes<0>*)<sym> = t503;

    // 0x140b92a41: adc r9d, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x140b92a44: sub r9d, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x140b92a58: mov edi, esi
    *(bytes<0>*)<sym> = t506;

    // 0x140b92a5a: and edi, 0x1fffc
    *(bytes<0>*)<sym> = t507;

    // 0x140b92a60: shr edi, 2
    *(bytes<0>*)<sym> = t508;

    // 0x140b92a6a: mov ebx, esi
    *(bytes<0>*)<sym> = t506;

    // 0x140b92a6c: and esi, 3
    *(bytes<0>*)<sym> = t509;

    // 0x140b92a83: mov r9d, r14d
    *(bytes<0>*)<sym> = t510;

    // 0x140b92a89: shr ebx, 2
    *(bytes<0>*)<sym> = t511;

    // 0x140b92a8c: and ebx, 0x3fff8000
    *(bytes<0>*)<sym> = t512;

    // 0x140b92a92: or edi, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x140b92a9f: shr edi, 1
    *(bytes<0>*)<sym> = t514;

    // 0x140b92aa4: cmp rsi, r8
    *(bytes<0>*)<sym> = t515;

    // 0x140b92aa7: adc edi, 0
    *(bytes<0>*)<sym> = t516;

    // 0x140b92add: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v6740;

    // 0x140b92afa: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t524;
    *(uint8_t*)0x7fff001fedde = t525;
    *(uint8_t*)0x7fff001feddd = t526;
    *(uint8_t*)0x7fff001feddc = t527;
    *(uint8_t*)0x7fff001feddb = t528;
    *(uint8_t*)0x7fff001fedda = t529;
    *(uint8_t*)0x7fff001fedd9 = t530;
    *(uint64_t*)0x7fff001fedd8 = v6771;

    // 0x140b92b17: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t531;
    *(uint8_t*)0x7fff001fede6 = t532;
    *(uint8_t*)0x7fff001fede5 = t533;
    *(uint8_t*)0x7fff001fede4 = t534;
    *(uint8_t*)0x7fff001fede3 = t535;
    *(uint8_t*)0x7fff001fede2 = t536;
    *(uint8_t*)0x7fff001fede1 = t537;
    *(uint64_t*)0x7fff001fede0 = v6802;

    // 0x140b92b9b: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6919;

    // 0x140b92bc2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t542;
    *(uint8_t*)0x7fff001fee02 = t543;
    *(uint8_t*)0x7fff001fee01 = t544;
    *(uint64_t*)0x7fff001fee00 = v6939;

    // 0x140b92bcd: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t545;
    *(uint8_t*)0x7fff001fedfe = t546;
    *(uint8_t*)0x7fff001fedfd = t547;
    *(uint8_t*)0x7fff001fedfc = t548;
    *(uint8_t*)0x7fff001fedfb = t549;
    *(uint8_t*)0x7fff001fedfa = t550;
    *(uint8_t*)0x7fff001fedf9 = t551;
    *(uint64_t*)0x7fff001fedf8 = v6973;

    // 0x140b92bdc: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7002;

    // 0x140b92bfc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7036;

    // 0x140b92c35: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7017;

    // 0x140b92cf3: shl eax, 0xf
    *(bytes<0>*)<sym> = t552;

    // 0x140b92d02: cmp rdx, r15
    *(bytes<0>*)<sym> = t553;

    // 0x140b92d08: add eax, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x140b92d32: shr eax, 1
    *(bytes<0>*)<sym> = t555;

    // 0x140b92d45: cmp r15, rdx
    *(bytes<0>*)<sym> = t556;

    // 0x140b92d56: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x16;
    *(uint8_t*)0x7fff001fee46 = 0xc;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0x6f;
    *(uint8_t*)0x7fff001fee43 = 0xab;
    *(uint8_t*)0x7fff001fee42 = 0x89;
    *(uint8_t*)0x7fff001fee41 = 0x40;
    *(uint64_t*)0x7fff001fee40 = v7433;

    // 0x140b92d5e: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t557;
    *(uint8_t*)0x7fff001fee4e = t558;
    *(uint8_t*)0x7fff001fee4d = t559;
    *(uint8_t*)0x7fff001fee4c = t560;
    *(uint8_t*)0x7fff001fee4b = t561;
    *(uint8_t*)0x7fff001fee4a = t562;
    *(uint8_t*)0x7fff001fee49 = t563;
    *(uint64_t*)0x7fff001fee48 = v7446;

    // 0x140b92d67: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t564;
    *(uint8_t*)0x7fff001fee76 = t565;
    *(uint8_t*)0x7fff001fee75 = t566;
    *(uint8_t*)0x7fff001fee74 = t567;
    *(uint8_t*)0x7fff001fee73 = t568;
    *(uint8_t*)0x7fff001fee72 = t569;
    *(uint8_t*)0x7fff001fee71 = t570;
    *(uint64_t*)0x7fff001fee70 = v7459;

    // 0x140b92d70: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t571;
    *(uint8_t*)0x7fff001fef2e = t572;
    *(uint8_t*)0x7fff001fef2d = t573;
    *(uint8_t*)0x7fff001fef2c = t574;
    *(uint8_t*)0x7fff001fef2b = t575;
    *(uint8_t*)0x7fff001fef2a = t576;
    *(uint8_t*)0x7fff001fef29 = t577;
    *(uint64_t*)0x7fff001fef28 = v7472;

    // 0x140b92d7c: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7485;

    // 0x140b92d84: mov qword ptr [r12 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t578;
    *(uint8_t*)0x7fff001fef3e = t579;
    *(uint8_t*)0x7fff001fef3d = t580;
    *(uint8_t*)0x7fff001fef3c = t581;
    *(uint8_t*)0x7fff001fef3b = t582;
    *(uint8_t*)0x7fff001fef3a = t583;
    *(uint8_t*)0x7fff001fef39 = t584;
    *(uint64_t*)0x7fff001fef38 = v7067;

    // 0x140b92d8c: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t585;
    *(uint8_t*)0x7fff001fef46 = t586;
    *(uint8_t*)0x7fff001fef45 = t587;
    *(uint8_t*)0x7fff001fef44 = t588;
    *(uint8_t*)0x7fff001fef43 = t589;
    *(uint8_t*)0x7fff001fef42 = t590;
    *(uint8_t*)0x7fff001fef41 = t591;
    *(uint64_t*)0x7fff001fef40 = v7098;

    // 0x140b92d94: mov qword ptr [r12 + 0x108], r13
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7240;

    // 0x140b92d9c: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t592;
    *(uint8_t*)0x7fff001fef96 = t593;
    *(uint8_t*)0x7fff001fef95 = t594;
    *(uint8_t*)0x7fff001fef94 = t595;
    *(uint8_t*)0x7fff001fef93 = t596;
    *(uint8_t*)0x7fff001fef92 = t597;
    *(uint8_t*)0x7fff001fef91 = t598;
    *(uint64_t*)0x7fff001fef90 = v7218;

    // 0x140b92daa: cmp r11, 0x10
    *(bytes<0>*)<sym> = t599;

    // 0x140b92dae: adc ecx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x140b92df9: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t601;
    *(uint8_t*)0x7fff001fef9e = t602;
    *(uint8_t*)0x7fff001fef9d = t603;
    *(uint8_t*)0x7fff001fef9c = t604;
    *(uint8_t*)0x7fff001fef9b = t605;
    *(uint8_t*)0x7fff001fef9a = t606;
    *(uint8_t*)0x7fff001fef99 = t607;
    *(uint64_t*)0x7fff001fef98 = v7669;

    // 0x140b92e2f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t608;
    *(uint8_t*)0x7fff001fefb6 = t609;
    *(uint8_t*)0x7fff001fefb5 = t610;
    *(uint8_t*)0x7fff001fefb4 = t611;
    *(uint8_t*)0x7fff001fefb3 = t612;
    *(uint8_t*)0x7fff001fefb2 = t613;
    *(uint8_t*)0x7fff001fefb1 = t614;
    *(uint64_t*)0x7fff001fefb0 = v7736;

    // 0x140b92ec3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xcb;
    *(uint8_t*)0x7fff001fefde = 0xed;
    *(uint8_t*)0x7fff001fefdd = 0xb9;
    *(uint8_t*)0x7fff001fefdc = 0xa8;
    *(uint8_t*)0x7fff001fefdb = 0x73;
    *(uint8_t*)0x7fff001fefda = 0x16;
    *(uint8_t*)0x7fff001fefd9 = 0x6a;
    *(uint64_t*)0x7fff001fefd8 = v7884;

    // 0x140b92ef5: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7939;

    // 0x14039a202: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x14039a207;

    // 0x14039a20f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x14039a213;

    // 0x1400cb878: push rsi
    *(uint8_t*)0x7fff001feff7 = t615;
    *(uint8_t*)0x7fff001feff6 = t616;
    *(uint8_t*)0x7fff001feff5 = t617;
    *(uint8_t*)0x7fff001feff4 = t618;
    *(uint8_t*)0x7fff001feff3 = t619;
    *(uint8_t*)0x7fff001feff2 = t620;
    *(uint8_t*)0x7fff001feff1 = t621;
    *(uint64_t*)0x7fff001feff0 = v8186;

    // 0x1400cb879: push rdi
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v8218;

    // 0x1400cb87a: push rbx
    *(uint8_t*)0x7fff001fefe7 = t629;
    *(uint8_t*)0x7fff001fefe6 = t630;
    *(uint8_t*)0x7fff001fefe5 = t631;
    *(uint8_t*)0x7fff001fefe4 = t632;
    *(uint8_t*)0x7fff001fefe3 = t633;
    *(uint8_t*)0x7fff001fefe2 = t634;
    *(uint8_t*)0x7fff001fefe1 = t635;
    *(uint64_t*)0x7fff001fefe0 = v8216;

    // 0x1400cb8c6: cmp dword ptr [rax + rdi], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cb8ef: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cb916: imul r8d, ebx, 0x56306e04
    *(bytes<0>*)<sym> = t636;

    // 0x1400cb91d: xor r8d, 0x6df3b34b
    *(bytes<0>*)<sym> = t637;

    // 0x1400cb93e: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xc;
    *(uint8_t*)0x7fff001fefb9 = 0xb9;
    *(uint64_t*)0x7fff001fefb8 = 0x1400cb941;

    // 0x5ff1c49444c533b9: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t638;
    *(uint8_t*)0xc7c956b06b31c15c = t638;

    // 0x5ff1c49444c533bb: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t639;
    *(uint8_t*)0xc7c956b06b31c15c = t639;

    // 0x5ff1c49444c533bd: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t640;
    *(uint8_t*)0xc7c956b06b31c15c = t640;

    // 0x5ff1c49444c533bf: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t641;
    *(uint8_t*)0xc7c956b06b31c15c = t641;

    // 0x5ff1c49444c533c1: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t642;
    *(uint8_t*)0xc7c956b06b31c15c = t642;

    // 0x5ff1c49444c533c3: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t643;
    *(uint8_t*)0xc7c956b06b31c15c = t643;

    // 0x5ff1c49444c533c5: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t644;
    *(uint8_t*)0xc7c956b06b31c15c = t644;

    // 0x5ff1c49444c533c7: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t645;
    *(uint8_t*)0xc7c956b06b31c15c = t645;

    // 0x5ff1c49444c533c9: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t646;
    *(uint8_t*)0xc7c956b06b31c15c = t646;

    // 0x5ff1c49444c533cb: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t647;
    *(uint8_t*)0xc7c956b06b31c15c = t647;

    // 0x5ff1c49444c533cd: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t648;
    *(uint8_t*)0xc7c956b06b31c15c = t648;

    // 0x5ff1c49444c533cf: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t649;
    *(uint8_t*)0xc7c956b06b31c15c = t649;

    // 0x5ff1c49444c533d1: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t650;
    *(uint8_t*)0xc7c956b06b31c15c = t650;

    // 0x5ff1c49444c533d3: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t651;
    *(uint8_t*)0xc7c956b06b31c15c = t651;

    // 0x5ff1c49444c533d5: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t652;
    *(uint8_t*)0xc7c956b06b31c15c = t652;

    // 0x5ff1c49444c533d7: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t653;
    *(uint8_t*)0xc7c956b06b31c15c = t653;

    // 0x5ff1c49444c533d9: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t654;
    *(uint8_t*)0xc7c956b06b31c15c = t654;

    // 0x5ff1c49444c533db: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t655;
    *(uint8_t*)0xc7c956b06b31c15c = t655;

    // 0x5ff1c49444c533dd: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t656;
    *(uint8_t*)0xc7c956b06b31c15c = t656;

    // 0x5ff1c49444c533df: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t657;
    *(uint8_t*)0xc7c956b06b31c15c = t657;

    // 0x5ff1c49444c533e1: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t658;
    *(uint8_t*)0xc7c956b06b31c15c = t658;

    // 0x5ff1c49444c533e3: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t659;
    *(uint8_t*)0xc7c956b06b31c15c = t659;

    // 0x5ff1c49444c533e5: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t660;
    *(uint8_t*)0xc7c956b06b31c15c = t660;

    // 0x5ff1c49444c533e7: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t661;
    *(uint8_t*)0xc7c956b06b31c15c = t661;

    // 0x5ff1c49444c533e9: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t662;
    *(uint8_t*)0xc7c956b06b31c15c = t662;

    // 0x5ff1c49444c533eb: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t663;
    *(uint8_t*)0xc7c956b06b31c15c = t663;

    // 0x5ff1c49444c533ed: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t664;
    *(uint8_t*)0xc7c956b06b31c15c = t664;

    // 0x5ff1c49444c533ef: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t665;
    *(uint8_t*)0xc7c956b06b31c15c = t665;

    // 0x5ff1c49444c533f1: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t666;
    *(uint8_t*)0xc7c956b06b31c15c = t666;

    // 0x5ff1c49444c533f3: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t667;
    *(uint8_t*)0xc7c956b06b31c15c = t667;

    // 0x5ff1c49444c533f5: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t668;
    *(uint8_t*)0xc7c956b06b31c15c = t668;

    // 0x5ff1c49444c533f7: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t669;
    *(uint8_t*)0xc7c956b06b31c15c = t669;

    // 0x5ff1c49444c533f9: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t670;
    *(uint8_t*)0xc7c956b06b31c15c = t670;

    // 0x5ff1c49444c533fb: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t671;
    *(uint8_t*)0xc7c956b06b31c15c = t671;

    // 0x5ff1c49444c533fd: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t672;
    *(uint8_t*)0xc7c956b06b31c15c = t672;

    // 0x5ff1c49444c533ff: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t673;
    *(uint8_t*)0xc7c956b06b31c15c = t673;

    // 0x5ff1c49444c53401: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t674;
    *(uint8_t*)0xc7c956b06b31c15c = t674;

    // 0x5ff1c49444c53403: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t675;
    *(uint8_t*)0xc7c956b06b31c15c = t675;

    // 0x5ff1c49444c53405: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t676;
    *(uint8_t*)0xc7c956b06b31c15c = t676;

    // 0x5ff1c49444c53407: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t677;
    *(uint8_t*)0xc7c956b06b31c15c = t677;

    // 0x5ff1c49444c53409: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t678;
    *(uint8_t*)0xc7c956b06b31c15c = t678;

    // 0x5ff1c49444c5340b: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t679;
    *(uint8_t*)0xc7c956b06b31c15c = t679;

    // 0x5ff1c49444c5340d: add byte ptr [rax], al
    *(uint8_t*)0xc7c956b06b31c15c = t680;
    *(uint8_t*)0xc7c956b06b31c15c = t680;
```
