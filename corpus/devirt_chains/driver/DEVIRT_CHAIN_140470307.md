# Devirtualized pseudocode — chain driver_140470307

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140470307` |
| seed | `0xbd2bfe263cbeeddd` |
| insns_emulated | `4000` |
| expected_insns | `5399` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a16` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1290 |
| raw mem_writes | 6475 |
| stmts after lifting | 2725 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 769 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a18
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2800)
    t2 = zext<?>(v2803)
    t3 = zext<?>(v2811)
    t4 = zext<?>(v2814)
    t5 = (v2822 >> 0x1a)
    t6 = zext<?>(v2831)
    t7 = zext<?>(v2834)
    t8 = zext<?>(v2850)
    t9 = zext<?>(v2859)
   t10 = (v2851 << 0x1a)
   t11 = (v2815 | v2867)
   t12 = (v2881 >> 0x34)
   t13 = concat(extract<63:16>(v2883), (extract<15:0>(v2883) + zext<?>(v2892)))
   t14 = zext<?>(v2907)
   t15 = (v2908 << 0x34)
   t16 = (v2917 & v2874)
   t17 = (v2919 | v2910)
   t18 = (v3016 - v2933)
   t19 = zext<?>(v3054)
   t20 = zext<?>(v3057)
   t21 = zext<?>(v3060)
   t22 = zext<?>(v3069)
   t23 = (v3087 * v3001)
   t24 = (v3089 + v2403)
   t25 = (v3337 - v2794)
   t26 = (v2794 - v3018)
   t27 = (v3452 + v3349)
   t28 = (v3811 & v3809)
   t29 = (v3807 >> 0x23)
   t30 = (v3799 ^ v3936)
   t31 = (v3949 * v3772)
   t32 = (v3973 & v3971)
   t33 = (v3991 & v3971)
   t34 = (v3967 >> 0x21)
   t35 = zext<?>(v4022)
   t36 = (v4023 << 0x21)
   t37 = (v4031 | v3993)
   t38 = (v4047 ^ v4045)
   t39 = (v4049 * v4045)
   t40 = (v4060 >> 0x3c)
   t41 = (v4069 >> 0x20)
   t42 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t43 = (v4078 ^ v4056)
   t44 = (v4094 ^ v4092)
   t45 = (v4096 * v4092)
   t46 = (v4107 >> 0x3c)
   t47 = (v4116 >> 0x20)
   t48 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t49 = (v4085 * v4045)
   t50 = (v4125 ^ v4103)
   t51 = (v4136 * v4092)
   t52 = (v4143 ^ v4132)
   t53 = (v4154 ^ v4147)
   t54 = (v4169 ^ v4167)
   t55 = (v4171 * v4167)
   t56 = (v4182 >> 0x3c)
   t57 = (v4191 >> 0x20)
   t58 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
   t59 = (v4200 ^ v4178)
   t60 = (v4282 * v4167)
   t61 = (v4289 ^ v4132)
   t62 = (v4300 ^ v4293)
   t63 = (v4302 | v4156)
   t64 = (v4038 ^ v4320)
   t65 = (v4322 * v4320)
   t66 = (v4333 >> 0x3c)
   t67 = (v4342 >> 0x20)
   t68 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t69 = (v4351 ^ v4329)
   t70 = (v4358 * v4320)
   t71 = (v4365 ^ v4132)
   t72 = (v4376 ^ v4369)
   t73 = concat(0x0, ((v4390 == 1) ? 0x1 : 0x0))
   t74 = (v4385 | v4313)
   t75 = concat(0x0, ((v4413 == 0) ? 0x1 : 0x0))
   t76 = (v3772 * v3936)
   t77 = (v4425 & v4433)
   t78 = (v4419 >> 0x21)
   t79 = zext<?>(v4457)
   t80 = (v4458 << 0x21)
   t81 = (v4474 | v4435)
   t82 = (v4490 ^ v4488)
   t83 = (v4492 * v4488)
   t84 = (v4503 >> 0x3c)
   t85 = (v4512 >> 0x20)
   t86 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t87 = (v4521 ^ v4499)
   t88 = (v4537 ^ v4535)
   t89 = (v4539 * v4535)
   t90 = (v4550 >> 0x3c)
   t91 = (v4559 >> 0x20)
   t92 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t93 = (v4528 * v4488)
   t94 = (v4568 ^ v4546)
   t95 = (v4579 * v4535)
   t96 = (v4575 ^ v4586)
   t97 = (v4597 ^ v4590)
   t98 = concat(0x0, ((v4611 == 1) ? 0x1 : 0x0))
   t99 = (v4624 ^ v4622)
  t100 = (v4626 * v4622)
  t101 = (v4637 >> 0x3c)
  t102 = (v4646 >> 0x20)
  t103 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
  t104 = (v4655 ^ v4633)
  t105 = (v4662 * v4622)
  t106 = (v4669 ^ v4586)
  t107 = (v4680 ^ v4673)
  t108 = (v4481 ^ v4702)
  t109 = (v4704 * v4702)
  t110 = (v4715 >> 0x3c)
  t111 = (v4724 >> 0x20)
  t112 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
  t113 = (v4733 ^ v4711)
  t114 = (v4740 * v4702)
  t115 = (v4747 ^ v4586)
  t116 = (v4758 ^ v4751)
  t117 = (v4606 | v4689)
  t118 = (v4778 | v4760)
  t119 = concat(0x0, ((v4797 == 0) ? 0x1 : 0x0))
  t120 = zext<?>(v4801)
  t121 = (v4960 * v4802)
  t122 = (v4973 + v4977)
  t123 = (v4859 * v4802)
  t124 = (v5001 + v4977)
  t125 = (v4925 * v4802)
  t126 = (v5025 + v4977)
  t127 = (v4993 - v5070)
  t128 = (v5070 + v4468)
  t129 = (v5017 - v5101)
  t130 = (v5101 + v4468)
  t131 = (v5051 + v5121)
  t132 = (v5049 - v5121)
  t133 = zext<?>(v5871)
  t134 = (v5861 * v5872)
  t135 = (v6214 - v5890)
  t136 = (v6272 + v6222)
  t137 = (v5851 + v6359)
  t138 = (v6374 - v6372)
  t139 = (v6681 - v5890)
  t140 = (v6697 - v6397)
  t141 = (v6713 + v6705)
  t142 = (v6372 + v6727)
  t143 = (v6737 - v6729)
  t144 = (v6805 - v5890)
  t145 = (v6821 - v6397)
  t146 = (v6886 + v6878)
  t147 = (v6896 + v6359)
  t148 = (v6904 + v6727)
  t149 = (v6928 + v6920)
  t150 = (v6930 + v6958)
  t151 = zext<?>(v6981)
  t152 = concat(extract<63:8>(v6982), (((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v6982), ((((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)) & ((v4161 == 1) ? 0x1 : 0x0)))
  t154 = (v7004 & v7002)
  t155 = zext<?>(v7016)
  t156 = (v7017 | v7006)
  t157 = (v7026 * v7019)
  t158 = (v7036 * v7032)
  t159 = (v7028 + v7038)
  t160 = (v7086 - v7082)
  t161 = (v7104 * v7034)
  t162 = (v7110 * v7034)
  t163 = (v7118 * v7034)
  t164 = (v7116 & v7013)
  t165 = (v7136 | v7129)
  t166 = (v7145 * v7138)
  t167 = (v7096 * v7151)
  t168 = (v7082 + v7153)
  t169 = (v7112 - v7157)
  t170 = (v7125 - v7157)
  t171 = (v7038 - v7157)
  t172 = (v7147 + v7201)
  t173 = (v7082 + v7106)
  t174 = (v7225 + v7153)
  t175 = (v7255 - v7288)
  t176 = (v7263 - v7288)
  t177 = (v7271 + v7288)
  t178 = (v7330 + v7340)
  t179 = (v7365 * v7367)
  t180 = (v7377 * v7379)
  t181 = (v7381 + v7369)
  t182 = (v7373 * v7363)
  t183 = (v7397 * v7367)
  t184 = (v7367 * v7379)
  t185 = (v7407 + v7393)
  t186 = (v7417 * v7409)
  t187 = (v7393 - v7419)
  t188 = (v7399 + v7423)
  t189 = (v7403 + v7423)
  t190 = (v7478 - v7474)
  t191 = (v7409 - v7419)
  t192 = (v7510 + v7419)
  t193 = (v7532 - v7474)
  t194 = (v7518 + v7474)
  t195 = (v7556 + v7564)
  t196 = (v7591 & v7603)
  t197 = (v7628 >> 0x21)
  t198 = zext<?>(v7639)
  t199 = zext<?>(v7655)
  t200 = zext<?>(v7679)
  t201 = (v7680 << 0x21)
  t202 = (v7713 - v7695)
  t203 = concat(0x0, ((v4307 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, (((v4307 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)))
  t205 = zext<?>(v7733)
  t206 = zext<?>(v7736)
  t207 = (v7751 | v4682)
  t208 = concat(0x0, ((v7758 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7769)
  t210 = zext<?>(v7772)
  t211 = (v7789 | v7773)
  t212 = (v7796 | v7737)
  t213 = (v7810 * v7715)
  t214 = zext<?>(v7834)
  t215 = zext<?>(v7844)
  t216 = zext<?>(v7849)
  t217 = zext<?>(v7858)
  t218 = zext<?>(v7865)
  t219 = zext<?>(v7873)
  t220 = zext<?>(v7881)
  t221 = (v7900 >> 0x18)
  t222 = zext<?>(v7911)
  t223 = zext<?>(v7914)
  t224 = zext<?>(v7922)
  t225 = zext<?>(v7925)
  t226 = concat(0x0, (((~(v7942) & ~(v7946)) == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((~(v7959) & ~(v7963)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v7967)
  t229 = zext<?>(v7978)
  t230 = zext<?>(v7986)
  t231 = zext<?>(v7995)
  t232 = zext<?>(v8004)
  t233 = (v7996 << 0x18)
  t234 = (v7882 | v8012)
  t235 = (v8033 >> 0x30)
  t236 = zext<?>(v8044)
  t237 = concat(0x0, (((~(v8068) & ~(v8072)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v8093)
  t239 = concat(0x0, ((v8114 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v8118)
  t241 = zext<?>(v8126)
  t242 = concat(0x0, (((~(v8143) & ~(v8147)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v8190)
  t244 = zext<?>(v8199)
  t245 = concat(0x0, ((v8220 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v8224)
  t247 = zext<?>(v8232)
  t248 = zext<?>(v8240)
  t249 = zext<?>(v8249)
  t250 = zext<?>(v8258)
  t251 = zext<?>(v8267)
  t252 = (v8019 & v8276)
  t253 = (v8268 << 0x30)
  t254 = (v8278 | v8285)
  t255 = (v8299 - v8301)
  t256 = (v8301 + v8311)
  t257 = (v8303 - v8311)
  t258 = (v8331 + v8313)
  t259 = zext<?>(v8424)
  t260 = concat(extract<63:8>(v8425), (((v4611 == 1) ? 0x1 : 0x0) & v7766))
  t261 = concat(0x8cd75496a71d14, ((v4161 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v8436)
  t263 = concat(extract<63:8>(v8437), (((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)))
  t264 = concat(extract<63:8>(v8437), ((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)))
  t265 = concat(0x8cd75496a71d14, (((v4161 == 1) ? 0x1 : 0x0) & (((v4611 == 1) ? 0x1 : 0x0) & v7766)))
  t266 = concat(0x8cd75496a71d14, ((((v4161 == 1) ? 0x1 : 0x0) & (((v4611 == 1) ? 0x1 : 0x0) & v7766)) & (((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0))))
  t267 = zext<?>(v8467)
  t268 = concat(extract<63:8>(v8437), (((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)))
  t269 = zext<?>(v8478)
  t270 = concat(extract<63:8>(v8479), ((((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)) - ((((v4161 == 1) ? 0x1 : 0x0) & (((v4611 == 1) ? 0x1 : 0x0) & v7766)) & (((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)))))
  t271 = concat(extract<63:8>(v8468), (((~(v8513) & ~(v8517)) == 1) ? 0x1 : 0x0))
  t272 = concat(extract<63:8>(v8468), ((((~(v8513) & ~(v8517)) == 1) ? 0x1 : 0x0) - zext<?>(v8523)))
  t273 = concat(extract<63:8>(v8468), (((((~(v8513) & ~(v8517)) == 1) ? 0x1 : 0x0) - zext<?>(v8523)) << 0x5))
  t274 = concat(extract<63:8>(v8479), (((((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)) - ((((v4161 == 1) ? 0x1 : 0x0) & (((v4611 == 1) ? 0x1 : 0x0) & v7766)) & (((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)))) & 0x1f))
  t275 = concat(extract<63:8>(v8479), ((((((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)) - ((((v4161 == 1) ? 0x1 : 0x0) & (((v4611 == 1) ? 0x1 : 0x0) & v7766)) & (((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v8513) & ~(v8517)) == 1) ? 0x1 : 0x0) - zext<?>(v8523)) << 0x5)))
  t276 = zext<?>(v8584)
  t277 = (v8575 + v8585)
  t278 = (v8619 * v8621)
  t279 = (v8503 + v8623)
  t280 = (v8603 - v8623)
  t281 = (v8611 - v8623)
  t282 = (v8657 + v8685)
  t283 = (v8673 - v8685)
  t284 = (v8665 - v8685)
  t285 = (v8735 + v8719)
  t286 = (v8292 - v8758)
  t287 = (v8768 + v8758)
  t288 = (v8793 * v8795)
  t289 = (v8809 * v8807)
  t290 = (v8811 + v8797)
  t291 = (v8803 * v8791)
  t292 = (v8827 * v8795)
  t293 = (v8829 + v8823)
  t294 = (v8851 * v8795)
  t295 = (v8795 * v8807)
  t296 = (v8861 * v8621)
  t297 = (v8869 * v8863)
  t298 = (v8863 * v8843)
  t299 = (v8841 - v8875)
  t300 = (v8853 + v8879)
  t301 = (v8857 + v8879)
  t302 = (v8871 + v8903)
  t303 = (v8940 - v8936)
  t304 = (v8843 - v8875)
  t305 = (v8972 + v8875)
  t306 = (v8992 - v8936)
  t307 = (v8980 + v8936)
  t308 = (v9016 + v9024)
  t309 = (v9543 + v9535)
  t310 = (v9535 - v9553)
  t311 = (v8903 + v9557)
  t312 = (v9585 + v9577)
  t313 = (v8865 + v9494)
  t314 = (v9607 + v9553)
  t315 = (v9623 + v9595)
  t316 = (v9639 + v9631)
  t317 = (v9641 + v6962)
  t318 = (v9823 * v9821)
  t319 = (v9829 >> 0x20)
  t320 = (v9838 >> 0x3c)
  t321 = (v9831 >> (zext<64>(extract<7:0>(v9840)) & 0x3f))
  t322 = (v9847 ^ v9825)
  t323 = (v9856 * v9821)
  t324 = (v9863 ^ v9817)
  t325 = (v9819 << 0x30)
  t326 = (v9874 | v9713)
  t327 = (v9888 * v9867)
  t328 = -(v9890)
  t329 = (v9906 * v9867)
  t330 = (v9912 ^ v9817)
  t331 = (v9914 ^ v9908)
  t332 = (v9928 * v9867)
  t333 = (v9934 - v9930)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<31:0>(v2794)
  t419 = (v2800 & 0x3ffffff)
  t420 = extract<31:0>((0x1 + v2794))
  t421 = (v2811 & 0x3ffffff)
  t422 = extract<31:0>(v2824)
  t423 = (v2831 & 0x3ffffff)
  t424 = (v2814 - v2803)
  t425 = (extract<31:0>(v2824) + zext<?>(v2844))
  t426 = (0x3ffffff & v2850)
  t427 = (v2859 - v2834)
  t428 = (extract<15:0>(v2883) + zext<?>(v2892))
  t429 = zext<?>(v2906)
  t430 = extract<63:56>(v2926)
  t431 = extract<55:48>(v2926)
  t432 = extract<47:40>(v2926)
  t433 = extract<39:32>(v2926)
  t434 = extract<31:24>(v2926)
  t435 = extract<23:16>(v2926)
  t436 = extract<15:8>(v2926)
  t437 = extract<63:56>(v3001)
  t438 = extract<55:48>(v3001)
  t439 = extract<47:40>(v3001)
  t440 = extract<39:32>(v3001)
  t441 = extract<31:24>(v3001)
  t442 = extract<23:16>(v3001)
  t443 = extract<15:8>(v3001)
  t444 = extract<63:56>(v3028)
  t445 = extract<55:48>(v3028)
  t446 = extract<47:40>(v3028)
  t447 = extract<39:32>(v3028)
  t448 = extract<31:24>(v3028)
  t449 = extract<23:16>(v3028)
  t450 = extract<15:8>(v3028)
  t451 = extract<63:56>(v2792)
  t452 = extract<55:48>(v2792)
  t453 = extract<47:40>(v2792)
  t454 = extract<39:32>(v2792)
  t455 = extract<31:24>(v2792)
  t456 = extract<23:16>(v2792)
  t457 = extract<15:8>(v2792)
  t458 = extract<31:0>((v2792 + (v2792 * 0x8)))
  t459 = extract<31:0>((v3055 + (v3055 * 0x2)))
  t460 = (v3057 + extract<31:0>(v2792))
  t461 = (v3060 + extract<31:0>(v2792))
  t462 = extract<31:24>(v3069)
  t463 = extract<23:16>(v3069)
  t464 = extract<15:8>(v3069)
  t465 = extract<63:56>(v3093)
  t466 = extract<55:48>(v3093)
  t467 = extract<47:40>(v3093)
  t468 = extract<39:32>(v3093)
  t469 = extract<31:24>(v3093)
  t470 = extract<23:16>(v3093)
  t471 = extract<15:8>(v3093)
  t472 = extract<63:56>(v3936)
  t473 = extract<55:48>(v3936)
  t474 = extract<47:40>(v3936)
  t475 = extract<39:32>(v3936)
  t476 = extract<31:24>(v3936)
  t477 = extract<23:16>(v3936)
  t478 = extract<15:8>(v3936)
  t479 = extract<63:56>(v3949)
  t480 = extract<55:48>(v3949)
  t481 = extract<47:40>(v3949)
  t482 = extract<39:32>(v3949)
  t483 = extract<31:24>(v3949)
  t484 = extract<23:16>(v3949)
  t485 = extract<15:8>(v3949)
  t486 = extract<31:0>(v4000)
  t487 = ((v4161 == 1) ? 0x1 : 0x0)
  t488 = extract<63:56>(v4233)
  t489 = extract<55:48>(v4233)
  t490 = extract<47:40>(v4233)
  t491 = extract<39:32>(v4233)
  t492 = extract<31:24>(v4233)
  t493 = extract<23:16>(v4233)
  t494 = extract<15:8>(v4233)
  t495 = extract<63:56>(v4246)
  t496 = extract<55:48>(v4246)
  t497 = extract<47:40>(v4246)
  t498 = extract<39:32>(v4246)
  t499 = extract<31:24>(v4246)
  t500 = extract<23:16>(v4246)
  t501 = extract<15:8>(v4246)
  t502 = extract<63:56>(v4259)
  t503 = extract<55:48>(v4259)
  t504 = extract<47:40>(v4259)
  t505 = extract<39:32>(v4259)
  t506 = extract<31:24>(v4259)
  t507 = extract<23:16>(v4259)
  t508 = extract<15:8>(v4259)
  t509 = extract<7:0>(v3069)
  t510 = ((v4390 == 1) ? 0x1 : 0x0)
  t511 = extract<31:0>(v4392)
  t512 = (extract<31:0>(v4442) + zext<?>(v4451))
  t513 = extract<31:0>(v4613)
  t514 = extract<63:56>(v4682)
  t515 = extract<55:48>(v4682)
  t516 = extract<47:40>(v4682)
  t517 = extract<39:32>(v4682)
  t518 = extract<31:24>(v4682)
  t519 = extract<23:16>(v4682)
  t520 = extract<15:8>(v4682)
  t521 = extract<63:56>(v4760)
  t522 = extract<55:48>(v4760)
  t523 = extract<47:40>(v4760)
  t524 = extract<39:32>(v4760)
  t525 = extract<31:24>(v4760)
  t526 = extract<23:16>(v4760)
  t527 = extract<15:8>(v4760)
  t528 = (extract<31:0>(v4417) & extract<31:0>(v4799))
  t529 = extract<63:56>(v4802)
  t530 = extract<55:48>(v4802)
  t531 = extract<47:40>(v4802)
  t532 = extract<39:32>(v4802)
  t533 = extract<31:24>(v4801)
  t534 = extract<23:16>(v4801)
  t535 = extract<15:8>(v4801)
  t536 = extract<63:56>(v5082)
  t537 = extract<55:48>(v5082)
  t538 = extract<47:40>(v5082)
  t539 = extract<39:32>(v5082)
  t540 = extract<31:24>(v5082)
  t541 = extract<23:16>(v5082)
  t542 = extract<15:8>(v5082)
  t543 = extract<63:56>(v5125)
  t544 = extract<55:48>(v5125)
  t545 = extract<47:40>(v5125)
  t546 = extract<39:32>(v5125)
  t547 = extract<31:24>(v5125)
  t548 = extract<23:16>(v5125)
  t549 = extract<15:8>(v5125)
  t550 = extract<63:56>(v5411)
  t551 = extract<55:48>(v5411)
  t552 = extract<47:40>(v5411)
  t553 = extract<39:32>(v5411)
  t554 = extract<31:24>(v5411)
  t555 = extract<23:16>(v5411)
  t556 = extract<15:8>(v5411)
  t557 = (v4801 & 0x1)
  t558 = extract<63:56>(v5872)
  t559 = extract<55:48>(v5872)
  t560 = extract<47:40>(v5872)
  t561 = extract<39:32>(v5872)
  t562 = extract<31:24>(v5871)
  t563 = extract<23:16>(v5871)
  t564 = extract<15:8>(v5871)
  t565 = extract<63:56>(v6359)
  t566 = extract<55:48>(v6359)
  t567 = extract<47:40>(v6359)
  t568 = extract<39:32>(v6359)
  t569 = extract<31:24>(v6359)
  t570 = extract<23:16>(v6359)
  t571 = extract<15:8>(v6359)
  t572 = extract<63:56>(v6962)
  t573 = extract<55:48>(v6962)
  t574 = extract<47:40>(v6962)
  t575 = extract<39:32>(v6962)
  t576 = extract<31:24>(v6962)
  t577 = extract<23:16>(v6962)
  t578 = extract<15:8>(v6962)
  t579 = ((((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)) & ((v4161 == 1) ? 0x1 : 0x0))
  t580 = zext<?>(v7015)
  t581 = extract<63:56>(v7344)
  t582 = extract<55:48>(v7344)
  t583 = extract<47:40>(v7344)
  t584 = extract<39:32>(v7344)
  t585 = extract<31:24>(v7344)
  t586 = extract<23:16>(v7344)
  t587 = extract<15:8>(v7344)
  t588 = extract<31:0>(v7630)
  t589 = (extract<31:0>(v7630) + zext<?>(v7649))
  t590 = (v7655 - (v7639 + zext<?>(v7673)))
  t591 = extract<63:56>(v7695)
  t592 = extract<55:48>(v7695)
  t593 = extract<47:40>(v7695)
  t594 = extract<39:32>(v7695)
  t595 = extract<31:24>(v7695)
  t596 = extract<23:16>(v7695)
  t597 = extract<15:8>(v7695)
  t598 = (((v4307 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0))
  t599 = zext<?>(v7732)
  t600 = (v7733 & extract<31:0>(v4392))
  t601 = extract<31:0>(v7760)
  t602 = (v7769 & extract<31:0>(v4613))
  t603 = extract<63:56>(v7817)
  t604 = extract<55:48>(v7817)
  t605 = extract<47:40>(v7817)
  t606 = extract<39:32>(v7817)
  t607 = extract<31:24>(v7817)
  t608 = extract<23:16>(v7817)
  t609 = extract<15:8>(v7817)
  t610 = extract<31:0>(v7832)
  t611 = extract<31:0>(v7580)
  t612 = (v7844 - v7834)
  t613 = (v7858 & 0xffffff)
  t614 = (v7844 & 0xffffff)
  t615 = (v7849 & 0xffffff)
  t616 = extract<31:0>(v7904)
  t617 = (v7911 & 0xffffff)
  t618 = (v7865 - v7873)
  t619 = (v7881 - v7873)
  t620 = (v7922 + extract<31:0>(v7948))
  t621 = (v7967 & 0xffffff)
  t622 = (v7967 - v7925)
  t623 = (v7986 - extract<31:0>(v7965))
  t624 = (0xffffff & v7995)
  t625 = extract<31:0>(v8035)
  t626 = extract<31:24>(v8035)
  t627 = extract<23:16>(v8035)
  t628 = extract<15:8>(v8035)
  t629 = (v7914 - v7978)
  t630 = extract<31:0>(v7948)
  t631 = (v8093 & 0xffffff)
  t632 = (extract<31:0>(v8116) & extract<31:0>(v7948))
  t633 = (v8118 | extract<31:0>(v8074))
  t634 = (v8004 - v7978)
  t635 = extract<63:56>(v8151)
  t636 = extract<55:48>(v8151)
  t637 = extract<47:40>(v8151)
  t638 = extract<39:32>(v8151)
  t639 = extract<31:24>(v8151)
  t640 = extract<23:16>(v8151)
  t641 = extract<15:8>(v8151)
  t642 = extract<63:56>(v8164)
  t643 = extract<55:48>(v8164)
  t644 = extract<47:40>(v8164)
  t645 = extract<39:32>(v8164)
  t646 = extract<31:24>(v8164)
  t647 = extract<23:16>(v8164)
  t648 = extract<15:8>(v8164)
  t649 = extract<63:56>(v7568)
  t650 = extract<55:48>(v7568)
  t651 = extract<47:40>(v7568)
  t652 = extract<39:32>(v7568)
  t653 = extract<31:24>(v7568)
  t654 = extract<23:16>(v7568)
  t655 = extract<15:8>(v7568)
  t656 = (v7925 + extract<31:0>(v7965))
  t657 = -(v8190)
  t658 = (v8199 & 0xffffff)
  t659 = (extract<31:0>(v8222) & extract<31:0>(v7965))
  t660 = (v8224 | extract<31:0>(v8188))
  t661 = (v8232 + v8044)
  t662 = (v8249 + v8126)
  t663 = (v8258 - v8240)
  t664 = extract<63:56>(v8335)
  t665 = extract<55:48>(v8335)
  t666 = extract<47:40>(v8335)
  t667 = extract<39:32>(v8335)
  t668 = extract<31:24>(v8335)
  t669 = extract<23:16>(v8335)
  t670 = extract<15:8>(v8335)
  t671 = extract<31:0>(v8460)
  t672 = extract<31:0>(v8470)
  t673 = ((((v4611 == 1) ? 0x1 : 0x0) & v7766) - (((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)))
  t674 = ((((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)) - ((((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)) - ((((v4161 == 1) ? 0x1 : 0x0) & (((v4611 == 1) ? 0x1 : 0x0) & v7766)) & (((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)))))
  t675 = ((((((((v4390 == 1) ? 0x1 : 0x0) & ((v4161 == 1) ? 0x1 : 0x0)) & ((v4307 == 1) ? 0x1 : 0x0)) + (((v4611 == 1) ? 0x1 : 0x0) & v7766)) - ((((v4161 == 1) ? 0x1 : 0x0) & (((v4611 == 1) ? 0x1 : 0x0) & v7766)) & (((v4390 == 1) ? 0x1 : 0x0) & ((v4307 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v8513) & ~(v8517)) == 1) ? 0x1 : 0x0) - zext<?>(v8523)) << 0x5))
  t676 = zext<?>(v8583)
  t677 = extract<63:56>(v8739)
  t678 = extract<55:48>(v8739)
  t679 = extract<47:40>(v8739)
  t680 = extract<39:32>(v8739)
  t681 = extract<31:24>(v8739)
  t682 = extract<23:16>(v8739)
  t683 = extract<15:8>(v8739)
  t684 = extract<63:56>(v8772)
  t685 = extract<55:48>(v8772)
  t686 = extract<47:40>(v8772)
  t687 = extract<39:32>(v8772)
  t688 = extract<31:24>(v8772)
  t689 = extract<23:16>(v8772)
  t690 = extract<15:8>(v8772)
  t691 = extract<63:56>(v9028)
  t692 = extract<55:48>(v9028)
  t693 = extract<47:40>(v9028)
  t694 = extract<39:32>(v9028)
  t695 = extract<31:24>(v9028)
  t696 = extract<23:16>(v9028)
  t697 = extract<15:8>(v9028)
  t698 = extract<63:56>(v9695)
  t699 = extract<55:48>(v9695)
  t700 = extract<47:40>(v9695)
  t701 = extract<39:32>(v9695)
  t702 = extract<31:24>(v9695)
  t703 = extract<23:16>(v9695)
  t704 = extract<15:8>(v9695)
  t705 = extract<63:56>(v9703)
  t706 = extract<55:48>(v9703)
  t707 = extract<47:40>(v9703)
  t708 = extract<39:32>(v9703)
  t709 = extract<31:24>(v9703)
  t710 = extract<23:16>(v9703)
  t711 = extract<15:8>(v9703)
  t712 = extract<63:56>(v9735)
  t713 = extract<55:48>(v9735)
  t714 = extract<47:40>(v9735)
  t715 = extract<39:32>(v9735)
  t716 = extract<31:24>(v9735)
  t717 = extract<23:16>(v9735)
  t718 = extract<15:8>(v9735)
  t719 = extract<63:56>(v9733)
  t720 = extract<55:48>(v9733)
  t721 = extract<47:40>(v9733)
  t722 = extract<39:32>(v9733)
  t723 = extract<31:24>(v9733)
  t724 = extract<23:16>(v9733)
  t725 = extract<15:8>(v9733)
  t726 = extract<7:0>(v9881)
  t727 = (0x2 * extract<7:0>(v9881))
  t728 = (0x3 * extract<7:0>(v9881))
  t729 = (0x4 * extract<7:0>(v9881))
  t730 = (0x5 * extract<7:0>(v9881))
  t731 = (0x6 * extract<7:0>(v9881))
  t732 = (0x7 * extract<7:0>(v9881))
  t733 = (0x8 * extract<7:0>(v9881))
  t734 = (0x9 * extract<7:0>(v9881))
  t735 = (0xa * extract<7:0>(v9881))
  t736 = (0xb * extract<7:0>(v9881))
  t737 = (0xc * extract<7:0>(v9881))
  t738 = (0xd * extract<7:0>(v9881))
  t739 = (0xe * extract<7:0>(v9881))
  t740 = (0xf * extract<7:0>(v9881))
  t741 = (0x10 * extract<7:0>(v9881))
  t742 = (0x11 * extract<7:0>(v9881))
  t743 = (0x12 * extract<7:0>(v9881))
  t744 = (0x13 * extract<7:0>(v9881))
  t745 = (0x14 * extract<7:0>(v9881))
  t746 = (0x15 * extract<7:0>(v9881))
  t747 = (0x16 * extract<7:0>(v9881))
  t748 = (0x17 * extract<7:0>(v9881))
  t749 = (0x18 * extract<7:0>(v9881))
  t750 = (0x19 * extract<7:0>(v9881))
  t751 = (0x1a * extract<7:0>(v9881))
  t752 = (0x1b * extract<7:0>(v9881))
  t753 = (0x1c * extract<7:0>(v9881))
  t754 = (0x1d * extract<7:0>(v9881))
  t755 = (0x1e * extract<7:0>(v9881))
  t756 = (0x1f * extract<7:0>(v9881))
  t757 = (0x20 * extract<7:0>(v9881))
  t758 = (0x21 * extract<7:0>(v9881))
  t759 = (0x22 * extract<7:0>(v9881))
  t760 = (0x23 * extract<7:0>(v9881))
  t761 = (0x24 * extract<7:0>(v9881))
  t762 = (0x25 * extract<7:0>(v9881))
  t763 = (0x26 * extract<7:0>(v9881))
  t764 = (0x27 * extract<7:0>(v9881))
  t765 = (0x28 * extract<7:0>(v9881))
  t766 = (0x29 * extract<7:0>(v9881))
  t767 = (0x2a * extract<7:0>(v9881))
  t768 = (0x2b * extract<7:0>(v9881))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414a173b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422247cd: mov rbp, rsp
    rbp = v2770;

    // 0x1422247d7: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x1422247dc: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1422247e4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1422247f1: mov edx, edi
    rdx = t1;

    // 0x1422247f3: and edx, ecx
    rdx = t2;

    // 0x1422247f5: lea eax, [rdi + 1]
    rax = t3;

    // 0x1422247f8: and eax, ecx
    rax = t4;

    // 0x1422247fa: mov rsi, rdi
    rsi = v2794;

    // 0x1422247fd: shr rsi, 0x1a
    rsi = t5;

    // 0x142224801: mov ebx, esi
    rbx = t6;

    // 0x142224803: and ebx, ecx
    rbx = t7;

    // 0x142224807: adc esi, 0
    rsi = t8;

    // 0x14222480a: and ecx, esi
    rcx = t9;

    // 0x14222480c: shl rsi, 0x1a
    rsi = t10;

    // 0x142224810: or rax, rsi
    rax = t11;

    // 0x142224813: mov rdx, rdi
    rdx = v2794;

    // 0x142224816: shr rdx, 0x34
    rdx = t12;

    // 0x14222481c: adc dx, 0
    rdx = t13;

    // 0x142224820: movzx ecx, dx
    rcx = t14;

    // 0x142224823: shl rcx, 0x34
    rcx = t15;

    // 0x142224831: and rdx, rax
    rdx = t16;

    // 0x142224834: or rdx, rcx
    rdx = t17;

    // 0x142224837: mov rsi, rdx
    rsi = v2926;

    // 0x142224873: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142224886: mov r8, rcx
    r8 = v3014;

    // 0x142224889: mov r15, rcx
    r15 = v3014;

    // 0x14222488c: sub r8, rsi
    r8 = t18;

    // 0x14222488f: imul r8, rax
    r8 = v3020;

    // 0x14222489e: lea eax, [r10 + r10*8]
    rax = t19;

    // 0x1422248a2: lea ecx, [rax + rax*2]
    rcx = t20;

    // 0x1422248a5: add ecx, r10d
    rcx = t21;

    // 0x1422248a8: add ecx, r10d
    rcx = t22;

    // 0x1422248bc: imul rcx, rdx
    rcx = t23;

    // 0x1422248c0: add rcx, qword ptr [r12 + 0x150]
    rcx = t24;

    // 0x1422248e1: mov r14, rcx
    r14 = v3129;

    // 0x1422248e4: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1422248f6: mov rdx, r10
    rdx = v3133;

    // 0x1422248f9: xor rdx, rax
    rdx = v3135;

    // 0x142224900: mov rcx, rdx
    rcx = v3146;

    // 0x142224907: mov rsi, rdx
    rsi = v3146;

    // 0x14222490e: shr rsi, cl
    rsi = v3161;

    // 0x142224918: mov r8, rsi
    r8 = v3182;

    // 0x142224925: mov rdx, r10
    rdx = v3133;

    // 0x142224928: xor rdx, rax
    rdx = v3188;

    // 0x14222492f: mov rcx, rdx
    rcx = v3199;

    // 0x142224936: mov rsi, rdx
    rsi = v3199;

    // 0x14222494a: mov r11, r8
    r11 = v3186;

    // 0x142224964: mov rsi, r10
    rsi = v3133;

    // 0x142224967: xor rsi, rax
    rsi = v3257;

    // 0x14222496e: mov rcx, rsi
    rcx = v3268;

    // 0x142224975: mov r8, rsi
    r8 = v3268;

    // 0x1422249a1: mov rbx, rax
    rbx = v3335;

    // 0x1422249a4: mov r13, rax
    r13 = v3335;

    // 0x1422249a7: sub rbx, rdi
    rbx = t25;

    // 0x1422249aa: sub rdi, r15
    rdi = t26;

    // 0x1422249af: or rcx, rdx
    rcx = v3250;

    // 0x1422249bf: mov rsi, r10
    rsi = v3133;

    // 0x1422249c2: xor rsi, rdx
    rsi = v3373;

    // 0x1422249c9: mov rcx, rsi
    rcx = v3384;

    // 0x1422249d0: mov r8, rsi
    r8 = v3384;

    // 0x1422249fb: imul rbx, rcx
    rbx = v3341;

    // 0x1422249ff: mov r11, rcx
    r11 = v3445;

    // 0x142224a06: add rbx, rdi
    rbx = t27;

    // 0x142224a09: mov r8, r14
    r8 = v3131;

    // 0x142224a10: imul rbx, r14
    rbx = v3469;

    // 0x142224a2e: mov rdx, r10
    rdx = v3133;

    // 0x142224a44: or rax, rdx
    rax = v3528;

    // 0x142224a49: mov rdx, r10
    rdx = v3133;

    // 0x142224a6a: or rax, rcx
    rax = v3628;

    // 0x142224a6d: mov rcx, r13
    rcx = v3339;

    // 0x142224a76: imul rcx, r11
    rcx = v3644;

    // 0x142224a7d: mov r14, rcx
    r14 = v3664;

    // 0x142224a80: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142224a88: mov rsi, rax
    rsi = v3674;

    // 0x142224a8b: mov rdx, rax
    rdx = v3674;

    // 0x142224aa6: mov rcx, r9
    rcx = v2796;

    // 0x142224afb: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142224b0d: mov rdx, rax
    rdx = v3807;

    // 0x142224b10: and rdx, rcx
    rdx = t28;

    // 0x142224b21: mov r11, r10
    r11 = v3133;

    // 0x142224b2c: shr rax, 0x23
    rax = t29;

    // 0x142224b3b: add r11, rcx
    r11 = v3838;

    // 0x142224b45: imul r14, r8
    r14 = v3672;

    // 0x142224b4d: mov rax, r13
    rax = v3339;

    // 0x142224b57: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142224b60: xor rsi, rax
    rsi = t30;

    // 0x142224b6a: imul rsi, r9
    rsi = t31;

    // 0x142224b78: mov rcx, rsi
    rcx = v3967;

    // 0x142224b7b: and rcx, rdx
    rcx = t32;

    // 0x142224b7e: mov r13, r11
    r13 = v3881;

    // 0x142224b84: lea rax, [rsi + r11]
    rax = v3967;

    // 0x142224b88: and rax, rdx
    rax = t33;

    // 0x142224b8b: shr rsi, 0x21
    rsi = t34;

    // 0x142224b96: adc esi, r11d
    rsi = t35;

    // 0x142224b99: shl rsi, 0x21
    rsi = t36;

    // 0x142224b9d: or rsi, rax
    rsi = t37;

    // 0x142224baa: mov r8, rsi
    r8 = v4038;

    // 0x142224bad: xor r8, r10
    r8 = t38;

    // 0x142224bb0: imul r8, r10
    r8 = t39;

    // 0x142224bb4: mov rcx, r8
    rcx = v4056;

    // 0x142224bb7: shr rcx, 0x3c
    rcx = t40;

    // 0x142224bbb: mov rdi, r8
    rdi = v4056;

    // 0x142224bbe: shr rdi, 0x20
    rdi = t41;

    // 0x142224bc2: shr rdi, cl
    rdi = t42;

    // 0x142224bc5: xor rdi, r8
    rdi = t43;

    // 0x142224bd2: mov rdx, rsi
    rdx = v4038;

    // 0x142224bd5: xor rdx, r8
    rdx = t44;

    // 0x142224bd8: imul rdx, r8
    rdx = t45;

    // 0x142224bdc: mov rcx, rdx
    rcx = v4103;

    // 0x142224bdf: shr rcx, 0x3c
    rcx = t46;

    // 0x142224be3: mov rax, rdx
    rax = v4103;

    // 0x142224be6: shr rax, 0x20
    rax = t47;

    // 0x142224bea: shr rax, cl
    rax = t48;

    // 0x142224bed: imul rdi, r10
    rdi = t49;

    // 0x142224bf1: xor rax, rdx
    rax = t50;

    // 0x142224bf4: imul rax, r8
    rax = t51;

    // 0x142224bf8: xor rax, rdi
    rax = t52;

    // 0x142224c05: xor r8, rax
    r8 = t53;

    // 0x142224c16: mov rdx, rsi
    rdx = v4038;

    // 0x142224c19: xor rdx, rax
    rdx = t54;

    // 0x142224c1c: imul rdx, rax
    rdx = t55;

    // 0x142224c20: mov rcx, rdx
    rcx = v4178;

    // 0x142224c23: shr rcx, 0x3c
    rcx = t56;

    // 0x142224c27: mov r10, rdx
    r10 = v4178;

    // 0x142224c2a: shr r10, 0x20
    r10 = t57;

    // 0x142224c2e: shr r10, cl
    r10 = t58;

    // 0x142224c31: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142224c3c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142224c48: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142224c57: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142224c66: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142224c75: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2926;

    // 0x142224c79: mov r14, qword ptr [rbp - 0x50]
    r14 = v3028;

    // 0x142224c7d: mov r15d, dword ptr [rbp - 8]
    r15 = t22;

    // 0x142224c85: xor r10, rdx
    r10 = t59;

    // 0x142224c88: imul r10, rax
    r10 = t60;

    // 0x142224c8c: xor r10, rdi
    r10 = t61;

    // 0x142224c99: xor rax, r10
    rax = t62;

    // 0x142224ca0: or rax, r8
    rax = t63;

    // 0x142224cad: xor rsi, rdx
    rsi = t64;

    // 0x142224cb0: imul rsi, rdx
    rsi = t65;

    // 0x142224cb4: mov rcx, rsi
    rcx = v4329;

    // 0x142224cb7: shr rcx, 0x3c
    rcx = t66;

    // 0x142224cbb: mov r8, rsi
    r8 = v4329;

    // 0x142224cbe: shr r8, 0x20
    r8 = t67;

    // 0x142224cc2: shr r8, cl
    r8 = t68;

    // 0x142224cc5: xor r8, rsi
    r8 = t69;

    // 0x142224cc8: imul r8, rdx
    r8 = t70;

    // 0x142224ccc: xor r8, rdi
    r8 = t71;

    // 0x142224cdb: xor rcx, r8
    rcx = t72;

    // 0x142224cde: sete dl
    rdx = t73;

    // 0x142224ce6: or rcx, rax
    rcx = t74;

    // 0x142224ce9: setne dl
    rdx = t75;

    // 0x142224cec: mov r10, rdx
    r10 = v4415;

    // 0x142224cef: imul r9, qword ptr [rbp - 0x78]
    r9 = t76;

    // 0x142224cf4: mov rax, qword ptr [rbp - 0xd8]
    rax = v3881;

    // 0x142224cfb: add rax, r9
    rax = v4419;

    // 0x142224d08: and rax, rcx
    rax = t77;

    // 0x142224d0b: shr r9, 0x21
    r9 = t78;

    // 0x142224d12: adc r9d, r11d
    r9 = t79;

    // 0x142224d23: shl r9, 0x21
    r9 = t80;

    // 0x142224d27: or r9, rax
    r9 = t81;

    // 0x142224d34: mov rax, r9
    rax = v4481;

    // 0x142224d37: xor rax, rdx
    rax = t82;

    // 0x142224d3a: imul rax, rdx
    rax = t83;

    // 0x142224d3e: mov rcx, rax
    rcx = v4499;

    // 0x142224d41: shr rcx, 0x3c
    rcx = t84;

    // 0x142224d45: mov rsi, rax
    rsi = v4499;

    // 0x142224d48: shr rsi, 0x20
    rsi = t85;

    // 0x142224d4c: shr rsi, cl
    rsi = t86;

    // 0x142224d4f: xor rsi, rax
    rsi = t87;

    // 0x142224d5c: mov r8, r9
    r8 = v4481;

    // 0x142224d5f: xor r8, rdi
    r8 = t88;

    // 0x142224d62: imul r8, rdi
    r8 = t89;

    // 0x142224d66: mov rcx, r8
    rcx = v4546;

    // 0x142224d69: shr rcx, 0x3c
    rcx = t90;

    // 0x142224d6d: mov rax, r8
    rax = v4546;

    // 0x142224d70: shr rax, 0x20
    rax = t91;

    // 0x142224d74: shr rax, cl
    rax = t92;

    // 0x142224d77: imul rsi, rdx
    rsi = t93;

    // 0x142224d7b: xor rax, r8
    rax = t94;

    // 0x142224d7e: imul rax, rdi
    rax = t95;

    // 0x142224d82: xor rsi, rax
    rsi = t96;

    // 0x142224d91: xor rdx, rsi
    rdx = t97;

    // 0x142224d94: sete cl
    rcx = t98;

    // 0x142224da4: mov rdi, r9
    rdi = v4481;

    // 0x142224da7: xor rdi, rsi
    rdi = t99;

    // 0x142224daa: imul rdi, rsi
    rdi = t100;

    // 0x142224dae: mov rcx, rdi
    rcx = v4633;

    // 0x142224db1: shr rcx, 0x3c
    rcx = t101;

    // 0x142224db5: mov r8, rdi
    r8 = v4633;

    // 0x142224db8: shr r8, 0x20
    r8 = t102;

    // 0x142224dbc: shr r8, cl
    r8 = t103;

    // 0x142224dbf: xor r8, rdi
    r8 = t104;

    // 0x142224dc2: imul r8, rsi
    r8 = t105;

    // 0x142224dc6: xor r8, rax
    r8 = t106;

    // 0x142224dd3: xor rcx, r8
    rcx = t107;

    // 0x142224dd6: mov r8, rcx
    r8 = v4682;

    // 0x142224dea: xor r9, rsi
    r9 = t108;

    // 0x142224ded: imul r9, rsi
    r9 = t109;

    // 0x142224df1: mov rcx, r9
    rcx = v4711;

    // 0x142224df4: shr rcx, 0x3c
    rcx = t110;

    // 0x142224df8: mov rdi, r9
    rdi = v4711;

    // 0x142224dfb: shr rdi, 0x20
    rdi = t111;

    // 0x142224dff: shr rdi, cl
    rdi = t112;

    // 0x142224e02: xor rdi, r9
    rdi = t113;

    // 0x142224e05: imul rdi, rsi
    rdi = t114;

    // 0x142224e09: xor rdi, rax
    rdi = t115;

    // 0x142224e16: xor rcx, rdi
    rcx = t116;

    // 0x142224e20: or rdx, r8
    rdx = t117;

    // 0x142224e25: or rdx, rcx
    rdx = t118;

    // 0x142224e28: setne al
    rax = t119;

    // 0x142224e2b: and r10d, eax
    r10 = t120;

    // 0x142224e38: mov r9, qword ptr [rbp - 0x20]
    r9 = v2796;

    // 0x142224e3f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3691;

    // 0x142224e94: mov r8, qword ptr [rbp - 0x60]
    r8 = v4220;

    // 0x142224ed5: mov r11, qword ptr [rbp - 0x10]
    r11 = v3742;

    // 0x142224edd: imul r11, r10
    r11 = t121;

    // 0x142224ee1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3917;

    // 0x142224ee5: add r11, rbx
    r11 = t122;

    // 0x142224ee8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3445;

    // 0x142224eec: imul rsi, rdi
    rsi = v4832;

    // 0x142224ef3: imul rax, r10
    rax = t123;

    // 0x142224ef7: add rax, rbx
    rax = t124;

    // 0x142224efa: imul rdx, rdi
    rdx = v4886;

    // 0x142224f01: imul rcx, r10
    rcx = t125;

    // 0x142224f05: add rcx, rbx
    rcx = t126;

    // 0x142224f08: imul r8, rdi
    r8 = v4952;

    // 0x142224f0f: mov r10, r8
    r10 = v5041;

    // 0x142224f12: mov r8, r14
    r8 = v4468;

    // 0x142224f15: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3900;

    // 0x142224f22: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2988;

    // 0x142224f29: imul r11, rdi
    r11 = v4979;

    // 0x142224f2d: sub rsi, r11
    rsi = t127;

    // 0x142224f30: add r11, r14
    r11 = t128;

    // 0x142224f37: imul rax, rdi
    rax = v5005;

    // 0x142224f3b: sub rdx, rax
    rdx = t129;

    // 0x142224f3e: add rax, r14
    rax = t130;

    // 0x142224f41: imul rcx, rdi
    rcx = v5029;

    // 0x142224f45: add r8, rcx
    r8 = t131;

    // 0x142224f4f: sub r10, rcx
    r10 = t132;

    // 0x142224f52: mov r14, r10
    r14 = v5144;

    // 0x142224f93: mov r15, qword ptr [rbp - 0x80]
    r15 = v3131;

    // 0x142224f97: imul r8, r15
    r8 = v5182;

    // 0x142224fc1: mov r9, r13
    r9 = v5235;

    // 0x142224fc4: xor r9, r8
    r9 = v5239;

    // 0x142224fcb: mov rcx, r9
    rcx = v5250;

    // 0x142224fd2: mov r10, r9
    r10 = v5250;

    // 0x142224fe6: mov rbx, r13
    rbx = v5235;

    // 0x142224fe9: xor rbx, r11
    rbx = v5279;

    // 0x142224ff0: mov rcx, rbx
    rcx = v5290;

    // 0x142224ffe: mov r12, rbx
    r12 = v5290;

    // 0x142225020: mov r9, r13
    r9 = v5235;

    // 0x142225023: xor r9, r8
    r9 = v5352;

    // 0x14222502a: mov rcx, r9
    rcx = v5363;

    // 0x142225031: mov rbx, r9
    rbx = v5363;

    // 0x142225042: imul rsi, r15
    rsi = v5074;

    // 0x142225046: imul rdx, r15
    rdx = v5105;

    // 0x14222504a: imul r14, r15
    r14 = v5152;

    // 0x142225065: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2796;

    // 0x142225069: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2988;

    // 0x142225073: mov r14, rcx
    r14 = v5447;

    // 0x1422250a4: mov r9, r13
    r9 = v5235;

    // 0x1422250ae: xor r9, r8
    r9 = v5504;

    // 0x1422250b5: mov rcx, r9
    rcx = v5526;

    // 0x1422250bc: mov rbx, r9
    rbx = v5526;

    // 0x1422250cd: mov r8, rdi
    r8 = v5491;

    // 0x1422250d0: or r8, r14
    r8 = v5566;

    // 0x1422250fb: xor r13, rdi
    r13 = v5612;

    // 0x142225102: mov rcx, r13
    rcx = v5621;

    // 0x142225109: mov r14, r13
    r14 = v5621;

    // 0x14222512a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5082;

    // 0x14222514a: or rdi, r9
    rdi = v5697;

    // 0x14222515a: mov r8, r14
    r8 = v5693;

    // 0x14222515d: xor r8, rax
    r8 = v5724;

    // 0x142225164: mov rcx, r8
    rcx = v5735;

    // 0x14222516b: mov rdx, r8
    rdx = v5735;

    // 0x142225175: imul rdi, r11
    rdi = v5435;

    // 0x14222518a: mov r9, r14
    r9 = v5693;

    // 0x14222518d: xor r9, r8
    r9 = v5779;

    // 0x142225194: mov rcx, r9
    rcx = v5790;

    // 0x14222519b: mov rax, r9
    rax = v5790;

    // 0x1422251ac: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4207;

    // 0x1422251ca: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4802;

    // 0x1422251ce: and ecx, r15d
    rcx = t133;

    // 0x1422251d5: imul r8, rcx
    r8 = t134;

    // 0x1422251fe: mov r9, r14
    r9 = v5693;

    // 0x142225201: xor r9, rdx
    r9 = v5929;

    // 0x142225208: mov rcx, r9
    rcx = v5940;

    // 0x14222520f: mov r10, r9
    r10 = v5940;

    // 0x142225251: mov r9, r14
    r9 = v5693;

    // 0x142225254: xor r9, rdx
    r9 = v6022;

    // 0x14222525b: mov rcx, r9
    rcx = v6044;

    // 0x142225262: mov r10, r9
    r10 = v6044;

    // 0x142225295: mov r10, rdx
    r10 = v6114;

    // 0x1422252a2: mov r9, r14
    r9 = v5693;

    // 0x1422252a5: xor r9, rdx
    r9 = v6123;

    // 0x1422252ac: mov rcx, r9
    rcx = v6134;

    // 0x1422252b3: mov rsi, r9
    rsi = v6134;

    // 0x1422252c0: mov r11, r10
    r11 = v6163;

    // 0x1422252d8: mov rax, rsi
    rax = v6194;

    // 0x1422252de: sub rax, r8
    rax = t135;

    // 0x1422252eb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5055;

    // 0x1422252ef: mov r10, rbx
    r10 = v6232;

    // 0x1422252f9: mov rcx, r10
    rcx = v6243;

    // 0x142225300: mov r13, r10
    r13 = v6243;

    // 0x142225314: add r9, rax
    r9 = t136;

    // 0x142225328: mov rdx, rbx
    rdx = v6232;

    // 0x142225332: mov rcx, rdx
    rcx = v6304;

    // 0x142225339: mov r10, rdx
    r10 = v6304;

    // 0x14222534e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3131;

    // 0x142225357: lea rcx, [r8 + r9]
    rcx = v5890;

    // 0x142225362: lea r11, [r12 + rcx]
    r11 = t137;

    // 0x142225370: sub rsi, r11
    rsi = t138;

    // 0x14222537a: imul rsi, rax
    rsi = v6376;

    // 0x14222539f: mov r15, rbx
    r15 = v6232;

    // 0x1422253a9: mov rcx, r15
    rcx = v6438;

    // 0x1422253b0: mov r10, r15
    r10 = v6438;

    // 0x1422253e3: mov rax, rbx
    rax = v6232;

    // 0x1422253ed: mov rcx, rax
    rcx = v6522;

    // 0x1422253f4: mov r15, rax
    r15 = v6522;

    // 0x142225422: mov r10, rax
    r10 = v6590;

    // 0x142225433: mov rdx, rbx
    rdx = v6232;

    // 0x14222543d: mov rcx, rdx
    rcx = v6621;

    // 0x142225444: mov r14, rdx
    r14 = v6621;

    // 0x14222545f: mov rcx, r14
    rcx = v6661;

    // 0x142225465: sub rcx, r8
    rcx = t139;

    // 0x142225468: sub rcx, r9
    rcx = v6689;

    // 0x14222546b: sub rcx, rsi
    rcx = t140;

    // 0x142225478: add rax, rcx
    rax = t141;

    // 0x14222547f: lea r14, [rsi + rax]
    r14 = v6397;

    // 0x142225483: add r11, r14
    r11 = t142;

    // 0x142225490: sub r13, r11
    r13 = t143;

    // 0x14222549d: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3133;

    // 0x1422254a4: xor r11, rdx
    r11 = v6747;

    // 0x1422254ab: mov rcx, r11
    rcx = v6758;

    // 0x1422254b2: mov r10, r11
    r10 = v6758;

    // 0x1422254ca: sub r10, r8
    r10 = t144;

    // 0x1422254cd: sub r10, r9
    r10 = v6813;

    // 0x1422254d0: sub r10, rsi
    r10 = t145;

    // 0x1422254d3: sub r10, rax
    r10 = v6829;

    // 0x1422254dc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3131;

    // 0x1422254ea: sub r10, r13
    r10 = v6837;

    // 0x1422254f7: add rax, r10
    rax = t146;

    // 0x1422254fe: add rdi, qword ptr [rbp - 0x88]
    rdi = t147;

    // 0x142225505: add rdi, r14
    rdi = t148;

    // 0x142225508: add rdi, r13
    rdi = v6912;

    // 0x142225515: add rsi, rdi
    rsi = t149;

    // 0x142225518: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3445;

    // 0x142225522: imul rax, rcx
    rax = v6888;

    // 0x142225526: add rsi, rax
    rsi = t150;

    // 0x14222552d: mov eax, dword ptr [rbp - 0x24]
    rax = t151;

    // 0x142225530: and al, byte ptr [rbp - 8]
    rax = t152;

    // 0x142225539: and al, byte ptr [rbp - 1]
    rax = t153;

    // 0x142225543: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3949;

    // 0x14222554a: and rcx, rdx
    rcx = t154;

    // 0x142225554: movzx eax, al
    rax = t155;

    // 0x142225557: or rax, rcx
    rax = t156;

    // 0x142225564: imul r8, rax
    r8 = t157;

    // 0x142225572: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2792;

    // 0x142225579: mov rdx, rdi
    rdx = v7034;

    // 0x14222557c: imul rdx, rax
    rdx = t158;

    // 0x142225580: mov r10, qword ptr [rbp - 0x20]
    r10 = v2796;

    // 0x14222558d: mov r15, qword ptr [rbp - 0x58]
    r15 = v5680;

    // 0x142225591: mov rsi, r15
    rsi = v7061;

    // 0x142225597: add r8, rdx
    r8 = t159;

    // 0x14222559a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5447;

    // 0x1422255a1: imul r8, r12
    r8 = v7072;

    // 0x1422255a5: mov r9, rdx
    r9 = v7038;

    // 0x1422255a8: sub r9, r8
    r9 = t160;

    // 0x1422255ab: add r9, rsi
    r9 = v7088;

    // 0x1422255b8: imul rbx, rdi
    rbx = t161;

    // 0x1422255c6: imul r11, rdi
    r11 = t162;

    // 0x1422255ca: mov rsi, rdi
    rsi = v7034;

    // 0x1422255d0: imul rax, rdi
    rax = t163;

    // 0x1422255d4: and rsi, r14
    rsi = t164;

    // 0x1422255db: or rcx, rsi
    rcx = t165;

    // 0x1422255e8: imul r14, rcx
    r14 = t166;

    // 0x1422255ec: mov r13, qword ptr [rbp - 0x18]
    r13 = v5872;

    // 0x1422255f0: imul r9, r13
    r9 = t167;

    // 0x1422255f4: lea rdi, [r8 + r9]
    rdi = t168;

    // 0x1422255f8: sub r11, rdi
    r11 = t169;

    // 0x1422255fb: sub rax, rdi
    rax = t170;

    // 0x142225607: mov rsi, r15
    rsi = v7061;

    // 0x14222560d: sub rdx, rdi
    rdx = t171;

    // 0x142225610: add r14, rdx
    r14 = t172;

    // 0x142225613: add rsi, rdx
    rsi = v7201;

    // 0x142225616: add r8, rbx
    r8 = t173;

    // 0x142225619: add r8, r9
    r8 = t174;

    // 0x14222561c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6163;

    // 0x142225624: sub rax, r11
    rax = v7167;

    // 0x142225627: sub r14, r11
    r14 = v7209;

    // 0x14222562a: sub rsi, r11
    rsi = v7217;

    // 0x14222562d: add r8, r11
    r8 = v7233;

    // 0x142225630: mov r15, qword ptr [rbp - 0x10]
    r15 = v6384;

    // 0x142225634: or r15, qword ptr [rbp - 0x60]
    r15 = v7279;

    // 0x142225638: imul rax, r15
    rax = v7247;

    // 0x14222563c: sub r14, rax
    r14 = t175;

    // 0x14222563f: sub rsi, rax
    rsi = t176;

    // 0x142225642: add r8, rax
    r8 = t177;

    // 0x142225645: mov r10, qword ptr [rbp - 0x40]
    r10 = v6856;

    // 0x14222564d: sub rsi, r14
    rsi = v7300;

    // 0x142225650: add r8, r14
    r8 = v7308;

    // 0x142225653: mov r14, qword ptr [rbp - 0x38]
    r14 = v6940;

    // 0x142225657: imul rsi, r14
    rsi = v7322;

    // 0x14222565b: add r8, rsi
    r8 = t178;

    // 0x142225670: mov r8, qword ptr [rbp - 0x90]
    r8 = v3001;

    // 0x142225677: imul rsi, r8
    rsi = t179;

    // 0x14222567b: imul r12, r8
    r12 = v7367;

    // 0x14222567f: mov rcx, r12
    rcx = v7373;

    // 0x14222568c: imul rcx, rdi
    rcx = t180;

    // 0x142225690: add rcx, rsi
    rcx = t181;

    // 0x142225693: imul r12, rdx
    r12 = t182;

    // 0x1422256a1: imul rdx, r8
    rdx = t183;

    // 0x1422256a5: imul r8, rdi
    r8 = t184;

    // 0x1422256a9: mov r9, qword ptr [rbp - 0x98]
    r9 = v3093;

    // 0x1422256b0: add r9, r12
    r9 = t185;

    // 0x1422256b3: mov rsi, r13
    rsi = v7151;

    // 0x1422256b6: imul rsi, r9
    rsi = t186;

    // 0x1422256ba: sub r12, rsi
    r12 = t187;

    // 0x1422256bd: add rdx, r12
    rdx = t188;

    // 0x1422256c0: add r8, r12
    r8 = t189;

    // 0x1422256c3: mov rax, rbx
    rax = v7241;

    // 0x1422256c6: mov r12, rbx
    r12 = v7241;

    // 0x1422256cd: sub r8, rax
    r8 = v7439;

    // 0x1422256d4: imul r8, r15
    r8 = v7455;

    // 0x1422256d8: sub rdx, rax
    rdx = v7431;

    // 0x1422256db: sub rdx, r8
    rdx = t190;

    // 0x1422256de: sub r9, rsi
    r9 = t191;

    // 0x1422256e1: sub r9, rax
    r9 = v7494;

    // 0x1422256e4: add rax, rcx
    rax = v7385;

    // 0x1422256e7: add rax, rsi
    rax = t192;

    // 0x1422256ee: mov rcx, r9
    rcx = v7502;

    // 0x1422256f1: sub rcx, rdx
    rcx = v7530;

    // 0x1422256f4: sub rcx, r8
    rcx = t193;

    // 0x1422256f7: add rax, r8
    rax = t194;

    // 0x1422256fa: add rax, rdx
    rax = v7548;

    // 0x1422256fd: imul rcx, r14
    rcx = v7540;

    // 0x142225701: add rax, rcx
    rax = t195;

    // 0x142225704: mov r9, qword ptr [rbp - 0x58]
    r9 = v5680;

    // 0x142225708: mov rcx, r9
    rcx = v7576;

    // 0x14222570b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4246;

    // 0x142225712: or rcx, r11
    rcx = v7580;

    // 0x142225715: lea rdx, [r9 + r11]
    rdx = v7580;

    // 0x142225719: mov rsi, rdx
    rsi = v7589;

    // 0x14222571f: mov rcx, r9
    rcx = v7576;

    // 0x14222572f: and rsi, r8
    rsi = t196;

    // 0x142225732: mov r14, r9
    r14 = v7576;

    // 0x142225739: mov rdi, r11
    rdi = v7580;

    // 0x14222573c: shr rdi, 0x21
    rdi = t197;

    // 0x142225743: or ebx, edi
    rbx = t198;

    // 0x142225748: adc r14d, edi
    r14 = t199;

    // 0x142225751: sbb r14d, ebx
    r14 = t200;

    // 0x142225754: shl r14, 0x21
    r14 = t201;

    // 0x142225758: or r14, rdx
    r14 = v7688;

    // 0x142225762: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4233;

    // 0x142225769: sub rdi, r14
    rdi = t202;

    // 0x14222576c: mov cl, byte ptr [rbp - 8]
    rcx = t203;

    // 0x14222576f: and cl, byte ptr [rbp - 1]
    rcx = t204;

    // 0x142225772: movzx ecx, cl
    rcx = t205;

    // 0x142225775: and ecx, dword ptr [rbp - 0x24]
    rcx = t206;

    // 0x14222577a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4760;

    // 0x142225781: or rdx, qword ptr [rbp - 0x128]
    rdx = t207;

    // 0x142225788: sete sil
    rsi = t208;

    // 0x142225792: mov edx, esi
    rdx = t209;

    // 0x142225794: and edx, dword ptr [rbp - 0x78]
    rdx = t210;

    // 0x142225797: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2963;

    // 0x14222579e: or rsi, r10
    rsi = v7316;

    // 0x1422257a1: or rsi, r15
    rsi = v7281;

    // 0x1422257a4: or rsi, rdx
    rsi = t211;

    // 0x1422257a7: or rsi, rcx
    rsi = t212;

    // 0x1422257aa: or rsi, r12
    rsi = v7803;

    // 0x1422257ad: imul rsi, rdi
    rsi = t213;

    // 0x1422257b8: mov rdx, r11
    rdx = v7580;

    // 0x1422257bb: mov ecx, edx
    rcx = t214;

    // 0x1422257bd: or ecx, r9d
    rcx = t214;

    // 0x1422257c0: lea edi, [r9 + r11]
    rdi = t215;

    // 0x1422257c4: mov r8d, edi
    r8 = t215;

    // 0x1422257c7: sub edi, ecx
    rdi = t216;

    // 0x1422257c9: mov ecx, edx
    rcx = t217;

    // 0x1422257cb: mov rsi, r11
    rsi = v7580;

    // 0x1422257d3: and ecx, edx
    rcx = t218;

    // 0x1422257d5: and r8d, edx
    r8 = t219;

    // 0x1422257d8: and edi, edx
    rdi = t220;

    // 0x1422257e0: mov r11, r9
    r11 = v7576;

    // 0x1422257e7: mov rdx, rsi
    rdx = v7861;

    // 0x1422257ea: mov r14, rsi
    r14 = v7861;

    // 0x1422257ed: shr rdx, 0x18
    rdx = t221;

    // 0x1422257f1: mov r13d, edx
    r13 = t222;

    // 0x1422257f4: and r13d, r10d
    r13 = t223;

    // 0x1422257f7: lea r15d, [r11 + rdx]
    r15 = t224;

    // 0x1422257fb: or edx, r11d
    rdx = t225;

    // 0x142225803: seta sil
    rsi = t226;

    // 0x14222580c: seta bl
    rbx = t227;

    // 0x14222580f: add r15d, esi
    r15 = t228;

    // 0x142225812: mov ecx, r15d
    rcx = t228;

    // 0x142225815: and ecx, r10d
    rcx = t229;

    // 0x142225818: sub r15d, edx
    r15 = t230;

    // 0x14222581b: sub r15d, ebx
    r15 = t231;

    // 0x14222581e: and r10d, r15d
    r10 = t232;

    // 0x142225821: shl r15, 0x18
    r15 = t233;

    // 0x142225825: or rdi, r15
    rdi = t234;

    // 0x14222582c: mov r15, r14
    r15 = v7902;

    // 0x14222582f: shr r15, 0x30
    r15 = t235;

    // 0x142225836: or r8d, r15d
    r8 = t236;

    // 0x142225843: seta r12b
    r12 = t237;

    // 0x142225847: mov r13, qword ptr [rbp - 0x110]
    r13 = v5125;

    // 0x14222584e: mov r14, qword ptr [rbp - 0x108]
    r14 = v5214;

    // 0x142225855: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5411;

    // 0x142225860: add r11d, esi
    r11 = t238;

    // 0x14222586d: sete r13b
    r13 = t239;

    // 0x142225871: and r13d, esi
    r13 = t240;

    // 0x142225874: or r13d, r12d
    r13 = t241;

    // 0x14222587c: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x142225883: mov r10, qword ptr [rbp - 0x30]
    r10 = v6962;

    // 0x14222588b: mov r8, qword ptr [rbp - 0x68]
    r8 = v7344;

    // 0x142225899: seta sil
    rsi = t242;

    // 0x14222589d: add edx, ebx
    rdx = t243;

    // 0x14222589f: neg edx
    rdx = t244;

    // 0x1422258a9: sete al
    rax = t245;

    // 0x1422258ac: and eax, ebx
    rax = t246;

    // 0x1422258ae: or eax, esi
    rax = t247;

    // 0x1422258b0: add eax, dword ptr [rbp - 0x58]
    rax = t248;

    // 0x1422258b3: add r9d, r15d
    r9 = t249;

    // 0x1422258b6: add r9d, r13d
    r9 = t250;

    // 0x1422258b9: sub r9d, eax
    r9 = t251;

    // 0x1422258c6: and rdi, rax
    rdi = t252;

    // 0x1422258c9: shl r9, 0x30
    r9 = t253;

    // 0x1422258cd: or rdi, r9
    rdi = t254;

    // 0x1422258d0: mov rax, rdi
    rax = v8292;

    // 0x1422258d3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7695;

    // 0x1422258da: sub rax, rcx
    rax = t255;

    // 0x1422258dd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7817;

    // 0x1422258e4: add rcx, rdx
    rcx = t256;

    // 0x1422258e7: sub rax, rdx
    rax = t257;

    // 0x1422258ea: mov r13, qword ptr [rbp - 0x38]
    r13 = v6940;

    // 0x1422258ee: imul rax, r13
    rax = v8321;

    // 0x1422258f2: add rax, rcx
    rax = t258;

    // 0x1422258fd: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2796;

    // 0x142225907: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5235;

    // 0x14222591b: or rcx, rdx
    rcx = v8384;

    // 0x142225954: mov r9d, dword ptr [rbp - 0x78]
    r9 = t259;

    // 0x142225958: and r9b, byte ptr [rbp - 0x98]
    r9 = t260;

    // 0x14222595f: mov cl, byte ptr [rbp - 1]
    rcx = t261;

    // 0x142225962: mov r8d, dword ptr [rbp - 0x24]
    r8 = t262;

    // 0x142225966: and r8b, cl
    r8 = t263;

    // 0x142225969: and r8b, byte ptr [rbp - 8]
    r8 = t264;

    // 0x14222596d: and cl, r9b
    rcx = t265;

    // 0x142225970: and cl, byte ptr [rbp - 0x88]
    rcx = t266;

    // 0x142225976: mov ebx, ecx
    rbx = t267;

    // 0x142225978: add r8b, r9b
    r8 = t268;

    // 0x14222597b: mov ecx, r8d
    rcx = t269;

    // 0x14222597e: sub cl, bl
    rcx = t270;

    // 0x142225983: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5447;

    // 0x14222598a: imul rsi, r10
    rsi = v8489;

    // 0x142225994: seta bl
    rbx = t271;

    // 0x14222599a: sbb bl, 0
    rbx = t272;

    // 0x14222599d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3881;

    // 0x1422259aa: shl bl, 5
    rbx = t273;

    // 0x1422259ad: and cl, 0x1f
    rcx = t274;

    // 0x1422259b0: or cl, bl
    rcx = t275;

    // 0x1422259b2: add r8, rdx
    r8 = v8546;

    // 0x1422259b5: movzx ecx, cl
    rcx = t276;

    // 0x1422259b8: add r8, rcx
    r8 = t277;

    // 0x1422259c5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3133;

    // 0x1422259d0: add rsi, rdx
    rsi = v8546;

    // 0x1422259d3: add rdx, rcx
    rdx = v8546;

    // 0x1422259d6: mov rcx, r8
    rcx = v8587;

    // 0x1422259d9: mov r9, qword ptr [rbp - 0x18]
    r9 = v5872;

    // 0x1422259dd: imul rcx, r9
    rcx = t278;

    // 0x1422259e1: add rax, rcx
    rax = t279;

    // 0x1422259e4: sub rsi, rcx
    rsi = t280;

    // 0x1422259e7: sub rdx, rcx
    rdx = t281;

    // 0x1422259ea: mov rcx, rsi
    rcx = v8635;

    // 0x1422259f2: add rax, rcx
    rax = v8627;

    // 0x1422259f5: sub rdx, rcx
    rdx = v8643;

    // 0x1422259f8: sub rsi, rcx
    rsi = v8635;

    // 0x1422259fb: mov rcx, rdx
    rcx = v8665;

    // 0x1422259fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7281;

    // 0x142225a02: imul rcx, rbx
    rcx = v8681;

    // 0x142225a06: add rax, rcx
    rax = t282;

    // 0x142225a09: sub rsi, rcx
    rsi = t283;

    // 0x142225a0c: sub rdx, rcx
    rdx = t284;

    // 0x142225a0f: mov r15, qword ptr [rbp - 0x40]
    r15 = v6856;

    // 0x142225a17: add rax, rsi
    rax = v8689;

    // 0x142225a1a: sub rdx, rsi
    rdx = v8705;

    // 0x142225a1d: imul rdx, r13
    rdx = v8727;

    // 0x142225a21: add rdx, rax
    rdx = t285;

    // 0x142225a2c: mov rax, qword ptr [rbp - 0xd0]
    rax = v4246;

    // 0x142225a33: sub rdi, rax
    rdi = t286;

    // 0x142225a36: imul rdi, r13
    rdi = v8760;

    // 0x142225a3a: add rdi, rax
    rdi = t287;

    // 0x142225a53: mov r14, qword ptr [rbp - 0x168]
    r14 = v4259;

    // 0x142225a5a: imul rdx, r14
    rdx = t288;

    // 0x142225a5e: mov rdi, r10
    rdi = v8497;

    // 0x142225a61: imul rdi, r14
    rdi = v8795;

    // 0x142225a6f: mov rax, rdi
    rax = v8803;

    // 0x142225a72: imul rax, rsi
    rax = t289;

    // 0x142225a76: add rax, rdx
    rax = t290;

    // 0x142225a79: imul rdi, rcx
    rdi = t291;

    // 0x142225a81: imul rcx, r14
    rcx = t292;

    // 0x142225a85: add rcx, rdi
    rcx = t293;

    // 0x142225a88: mov r8, rdi
    r8 = v8823;

    // 0x142225a8b: add rcx, qword ptr [rbp - 0x100]
    rcx = v8833;

    // 0x142225a9c: imul rdi, r14
    rdi = t294;

    // 0x142225aa0: imul r14, rsi
    r14 = t295;

    // 0x142225aae: mov rsi, r9
    rsi = v8621;

    // 0x142225ab1: imul rdx, r9
    rdx = t296;

    // 0x142225abf: imul r9, rsi
    r9 = t297;

    // 0x142225ac3: imul rsi, rcx
    rsi = t298;

    // 0x142225ac7: sub r8, rsi
    r8 = t299;

    // 0x142225aca: add rdi, r8
    rdi = t300;

    // 0x142225acd: add r14, r8
    r14 = t301;

    // 0x142225ada: lea r10, [r9 + r8]
    r10 = t302;

    // 0x142225ade: mov r11, qword ptr [rbp - 0x48]
    r11 = v6163;

    // 0x142225aee: sub r14, r11
    r14 = v8895;

    // 0x142225af1: imul r14, rbx
    r14 = v8928;

    // 0x142225af5: sub rdi, r11
    rdi = v8887;

    // 0x142225af8: sub rdi, r14
    rdi = t303;

    // 0x142225afb: sub rcx, rsi
    rcx = t304;

    // 0x142225afe: sub rcx, r11
    rcx = v8956;

    // 0x142225b01: add r11, rax
    r11 = v8815;

    // 0x142225b04: add r11, rsi
    r11 = t305;

    // 0x142225b0b: sub rcx, rdi
    rcx = v8964;

    // 0x142225b0e: sub rcx, r14
    rcx = t306;

    // 0x142225b11: add r11, r14
    r11 = t307;

    // 0x142225b14: add r11, rdi
    r11 = v9008;

    // 0x142225b17: imul rcx, r13
    rcx = v9000;

    // 0x142225b1b: add r11, rcx
    r11 = t308;

    // 0x142225b34: mov r11, qword ptr [rbp - 0x20]
    r11 = v2796;

    // 0x142225b3e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2988;

    // 0x142225b55: mov r10, qword ptr [rbp - 0x148]
    r10 = v5599;

    // 0x142225b81: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4207;

    // 0x142225bdf: mov r14, qword ptr [rbp - 0x60]
    r14 = v6590;

    // 0x142225bf7: mov r15, qword ptr [rbp - 0x40]
    r15 = v6856;

    // 0x142225c02: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2673;

    // 0x142225c2a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2796;

    // 0x142225c5a: mov r12, rbx
    r12 = v9319;

    // 0x142225c79: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3674;

    // 0x142225c90: add rcx, rax
    rcx = v9506;

    // 0x142225c9a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8909;

    // 0x142225c9e: sub r9, rdi
    r9 = v8871;

    // 0x142225cab: add rax, r9
    rax = t309;

    // 0x142225cae: imul rax, qword ptr [rbp - 0x10]
    rax = v9545;

    // 0x142225cb3: sub r9, rax
    r9 = t310;

    // 0x142225cb6: add r8, r9
    r8 = t311;

    // 0x142225cbd: sub r9, r8
    r9 = v9557;

    // 0x142225cca: add rcx, r9
    rcx = t312;

    // 0x142225ccd: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9587;

    // 0x142225cd2: add rdx, rsi
    rdx = t313;

    // 0x142225cd5: add rdx, rdi
    rdx = v9599;

    // 0x142225cd8: add rdx, rax
    rdx = t314;

    // 0x142225cdb: add rdx, r8
    rdx = v9615;

    // 0x142225cde: add rdx, rcx
    rdx = t315;

    // 0x142225ceb: add rax, rdx
    rax = t316;

    // 0x142225cee: add rax, qword ptr [rbp - 0x30]
    rax = t317;

    // 0x142225cf9: pop rbp
    rbp = v2057;

    // 0x1403d0650: mov rsp, r12
    rsp = v9471;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8164;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7568;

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
    r9 = v8335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8739;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8772;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9028;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9689;

    // 0x14014ff7b: mov rax, rcx
    rax = v9683;

    // 0x14014ff88: mov r10, rsi
    r10 = v9817;

    // 0x14014ff8b: imul r10, r8
    r10 = t318;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9825;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t319;

    // 0x14014ff96: mov rcx, r10
    rcx = v9825;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t320;

    // 0x14014ff9d: shr rbx, cl
    rbx = t321;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9739;

    // 0x14014ffa3: xor rbx, r10
    rbx = t322;

    // 0x14014ffa6: imul rbx, r8
    rbx = t323;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t324;

    // 0x14014ffad: shl rax, 0x30
    rax = t325;

    // 0x14014ffb1: or rax, r9
    rax = t326;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t327;

    // 0x14014ffc9: neg rcx
    rcx = t328;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t329;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t330;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t331;

    // 0x14014fff8: imul rdx, rbx
    rdx = t332;

    // 0x140150003: sub r9, rdx
    r9 = t333;

    // 0x140150006: mov rdx, rax
    rdx = v9881;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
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
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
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
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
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
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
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
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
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

    // 0x14047031e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414a174c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414a175d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422247cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422247f1: mov edx, edi
    *(bytes<0>*)<sym> = t418;

    // 0x1422247f3: and edx, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x1422247f5: lea eax, [rdi + 1]
    *(bytes<0>*)<sym> = t420;

    // 0x1422247f8: and eax, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x142224801: mov ebx, esi
    *(bytes<0>*)<sym> = t422;

    // 0x142224803: and ebx, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x142224805: cmp eax, edx
    *(bytes<0>*)<sym> = t424;

    // 0x142224807: adc esi, 0
    *(bytes<0>*)<sym> = t425;

    // 0x14222480a: and ecx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x14222481a: cmp ecx, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x142224820: movzx ecx, dx
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x14222483a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t430;
    *(uint8_t*)0x7fff001fee1e = t431;
    *(uint8_t*)0x7fff001fee1d = t432;
    *(uint8_t*)0x7fff001fee1c = t433;
    *(uint8_t*)0x7fff001fee1b = t434;
    *(uint8_t*)0x7fff001fee1a = t435;
    *(uint8_t*)0x7fff001fee19 = t436;
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x14222484a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2e5faa2bfe6ef85b;

    // 0x142224850: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2963;

    // 0x142224861: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2e5faa2bfe6ef85c;

    // 0x14222486c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2988;

    // 0x142224878: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t437;
    *(uint8_t*)0x7fff001feda6 = t438;
    *(uint8_t*)0x7fff001feda5 = t439;
    *(uint8_t*)0x7fff001feda4 = t440;
    *(uint8_t*)0x7fff001feda3 = t441;
    *(uint8_t*)0x7fff001feda2 = t442;
    *(uint8_t*)0x7fff001feda1 = t443;
    *(uint64_t*)0x7fff001feda0 = v3001;

    // 0x142224893: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t444;
    *(uint8_t*)0x7fff001fede6 = t445;
    *(uint8_t*)0x7fff001fede5 = t446;
    *(uint8_t*)0x7fff001fede4 = t447;
    *(uint8_t*)0x7fff001fede3 = t448;
    *(uint8_t*)0x7fff001fede2 = t449;
    *(uint8_t*)0x7fff001fede1 = t450;
    *(uint64_t*)0x7fff001fede0 = v3028;

    // 0x142224897: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t451;
    *(uint8_t*)0x7fff001fecde = t452;
    *(uint8_t*)0x7fff001fecdd = t453;
    *(uint8_t*)0x7fff001fecdc = t454;
    *(uint8_t*)0x7fff001fecdb = t455;
    *(uint8_t*)0x7fff001fecda = t456;
    *(uint8_t*)0x7fff001fecd9 = t457;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x14222489e: lea eax, [r10 + r10*8]
    *(bytes<0>*)<sym> = t458;

    // 0x1422248a2: lea ecx, [rax + rax*2]
    *(bytes<0>*)<sym> = t459;

    // 0x1422248a5: add ecx, r10d
    *(bytes<0>*)<sym> = t460;

    // 0x1422248a8: add ecx, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x1422248ab: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t462;
    *(uint8_t*)0x7fff001fee2a = t463;
    *(uint8_t*)0x7fff001fee29 = t464;
    *(uint32_t*)0x7fff001fee28 = v3069;

    // 0x1422248c8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t465;
    *(uint8_t*)0x7fff001fed9e = t466;
    *(uint8_t*)0x7fff001fed9d = t467;
    *(uint8_t*)0x7fff001fed9c = t468;
    *(uint8_t*)0x7fff001fed9b = t469;
    *(uint8_t*)0x7fff001fed9a = t470;
    *(uint8_t*)0x7fff001fed99 = t471;
    *(uint64_t*)0x7fff001fed98 = v3093;

    // 0x1422248db: cmp r9, rax
    *(bytes<0>*)<sym> = 0x34835fc5e336c68;

    // 0x142224989: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3246;

    // 0x1422249ee: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142224a02: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3445;

    // 0x142224a0c: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3131;

    // 0x142224a39: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x25;

    // 0x142224a50: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142224a8e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3674;

    // 0x142224a98: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3691;

    // 0x142224aa9: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xab;
    *(uint8_t*)0x7fff001fee16 = 0x9;
    *(uint8_t*)0x7fff001fee15 = 0xfd;
    *(uint8_t*)0x7fff001fee14 = 0x95;
    *(uint8_t*)0x7fff001fee13 = 0x30;
    *(uint8_t*)0x7fff001fee12 = 0xe0;
    *(uint8_t*)0x7fff001fee11 = 0x69;
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x142224ac0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3742;

    // 0x142224b13: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3133;

    // 0x142224b3e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3881;

    // 0x142224b49: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3900;

    // 0x142224b53: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3917;

    // 0x142224b5c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t472;
    *(uint8_t*)0x7fff001fedbe = t473;
    *(uint8_t*)0x7fff001fedbd = t474;
    *(uint8_t*)0x7fff001fedbc = t475;
    *(uint8_t*)0x7fff001fedbb = t476;
    *(uint8_t*)0x7fff001fedba = t477;
    *(uint8_t*)0x7fff001fedb9 = t478;
    *(uint64_t*)0x7fff001fedb8 = v3936;

    // 0x142224b63: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t479;
    *(uint8_t*)0x7fff001fed1e = t480;
    *(uint8_t*)0x7fff001fed1d = t481;
    *(uint8_t*)0x7fff001fed1c = t482;
    *(uint8_t*)0x7fff001fed1b = t483;
    *(uint8_t*)0x7fff001fed1a = t484;
    *(uint8_t*)0x7fff001fed19 = t485;
    *(uint64_t*)0x7fff001fed18 = v3949;

    // 0x142224b93: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142224b96: adc esi, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x142224c08: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t487;
    *(uint8_t*)0x7fff001fee2f = t487;

    // 0x142224c35: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xe0;
    *(uint8_t*)0x7fff001fed56 = 0x7d;
    *(uint8_t*)0x7fff001fed55 = 0x2e;
    *(uint8_t*)0x7fff001fed54 = 0x55;
    *(uint8_t*)0x7fff001fed53 = 0x7a;
    *(uint8_t*)0x7fff001fed52 = 0x71;
    *(uint8_t*)0x7fff001fed51 = 0x49;
    *(uint64_t*)0x7fff001fed50 = v4207;

    // 0x142224c44: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4220;

    // 0x142224c50: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t488;
    *(uint8_t*)0x7fff001fecf6 = t489;
    *(uint8_t*)0x7fff001fecf5 = t490;
    *(uint8_t*)0x7fff001fecf4 = t491;
    *(uint8_t*)0x7fff001fecf3 = t492;
    *(uint8_t*)0x7fff001fecf2 = t493;
    *(uint8_t*)0x7fff001fecf1 = t494;
    *(uint64_t*)0x7fff001fecf0 = v4233;

    // 0x142224c5f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t495;
    *(uint8_t*)0x7fff001fed66 = t496;
    *(uint8_t*)0x7fff001fed65 = t497;
    *(uint8_t*)0x7fff001fed64 = t498;
    *(uint8_t*)0x7fff001fed63 = t499;
    *(uint8_t*)0x7fff001fed62 = t500;
    *(uint8_t*)0x7fff001fed61 = t501;
    *(uint64_t*)0x7fff001fed60 = v4246;

    // 0x142224c6e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t502;
    *(uint8_t*)0x7fff001fecce = t503;
    *(uint8_t*)0x7fff001feccd = t504;
    *(uint8_t*)0x7fff001feccc = t505;
    *(uint8_t*)0x7fff001feccb = t506;
    *(uint8_t*)0x7fff001fecca = t507;
    *(uint8_t*)0x7fff001fecc9 = t508;
    *(uint64_t*)0x7fff001fecc8 = v4259;

    // 0x142224c81: mov byte ptr [r14 + rcx], r15b
    *(uint8_t*)0x7fff001fecb8 = t509;
    *(uint8_t*)0x7fff001fecb8 = t509;

    // 0x142224ce1: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t510;
    *(uint32_t*)0x7fff001fee0c = t511;

    // 0x142224d0f: cmp rax, r13
    *(bytes<0>*)<sym> = v4435;

    // 0x142224d12: adc r9d, r11d
    *(bytes<0>*)<sym> = t512;

    // 0x142224d1f: mov byte ptr [rbx + r14], cl
    *(uint8_t*)0x7fff001fecc0 = 0x1;

    // 0x142224d97: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t513;

    // 0x142224dd9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t514;
    *(uint8_t*)0x7fff001fed0e = t515;
    *(uint8_t*)0x7fff001fed0d = t516;
    *(uint8_t*)0x7fff001fed0c = t517;
    *(uint8_t*)0x7fff001fed0b = t518;
    *(uint8_t*)0x7fff001fed0a = t519;
    *(uint8_t*)0x7fff001fed09 = t520;
    *(uint64_t*)0x7fff001fed08 = v4682;

    // 0x142224e19: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t521;
    *(uint8_t*)0x7fff001fed16 = t522;
    *(uint8_t*)0x7fff001fed15 = t523;
    *(uint8_t*)0x7fff001fed14 = t524;
    *(uint8_t*)0x7fff001fed13 = t525;
    *(uint8_t*)0x7fff001fed12 = t526;
    *(uint8_t*)0x7fff001fed11 = t527;
    *(uint64_t*)0x7fff001fed10 = v4760;

    // 0x142224e2b: and r10d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x142224ed9: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t529;
    *(uint8_t*)0x7fff001fee1e = t530;
    *(uint8_t*)0x7fff001fee1d = t531;
    *(uint8_t*)0x7fff001fee1c = t532;
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint64_t*)0x7fff001fee18 = v4802;

    // 0x142224f1e: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5055;

    // 0x142224f33: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t536;
    *(uint8_t*)0x7fff001fee26 = t537;
    *(uint8_t*)0x7fff001fee25 = t538;
    *(uint8_t*)0x7fff001fee24 = t539;
    *(uint8_t*)0x7fff001fee23 = t540;
    *(uint8_t*)0x7fff001fee22 = t541;
    *(uint8_t*)0x7fff001fee21 = t542;
    *(uint64_t*)0x7fff001fee20 = v5082;

    // 0x142224f48: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t543;
    *(uint8_t*)0x7fff001fed26 = t544;
    *(uint8_t*)0x7fff001fed25 = t545;
    *(uint8_t*)0x7fff001fed24 = t546;
    *(uint8_t*)0x7fff001fed23 = t547;
    *(uint8_t*)0x7fff001fed22 = t548;
    *(uint8_t*)0x7fff001fed21 = t549;
    *(uint64_t*)0x7fff001fed20 = v5125;

    // 0x142224f9e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5214;

    // 0x142224ff7: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14222504e: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t550;
    *(uint8_t*)0x7fff001fed46 = t551;
    *(uint8_t*)0x7fff001fed45 = t552;
    *(uint8_t*)0x7fff001fed44 = t553;
    *(uint8_t*)0x7fff001fed43 = t554;
    *(uint8_t*)0x7fff001fed42 = t555;
    *(uint8_t*)0x7fff001fed41 = t556;
    *(uint64_t*)0x7fff001fed40 = v5411;

    // 0x142225076: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5447;

    // 0x14222508c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd1ec201fdb9c3a18;

    // 0x142225093: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5491;

    // 0x1422250a7: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5235;

    // 0x1422250e3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9b85ee0158fc036d;

    // 0x1422250ea: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5599;

    // 0x142225127: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcff5ea0388eaee17;

    // 0x142225132: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5680;

    // 0x142225143: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5697;

    // 0x1422251b6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xbb;
    *(uint8_t*)0x7fff001fedc6 = 0x86;
    *(uint8_t*)0x7fff001fedc5 = 0x1f;
    *(uint8_t*)0x7fff001fedc4 = 0xdb;
    *(uint8_t*)0x7fff001fedc3 = 0x59;
    *(uint8_t*)0x7fff001fedc2 = 0x6e;
    *(uint8_t*)0x7fff001fedc1 = 0xfa;
    *(uint64_t*)0x7fff001fedc0 = v5832;

    // 0x1422251ce: and ecx, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x1422251d1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v5872;

    // 0x1422251e8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf7c02cf02efeb1b5;

    // 0x142225232: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x623fb783e4e18b0d;

    // 0x14222523a: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14222524a: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5693;

    // 0x142225280: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x54772889d378dca5;

    // 0x14222528b: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1422252c3: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6163;

    // 0x1422252d1: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x15;
    *(uint8_t*)0x7fff001fecfe = 0x61;
    *(uint8_t*)0x7fff001fecfd = 0x34;
    *(uint8_t*)0x7fff001fecfc = 0x48;
    *(uint8_t*)0x7fff001fecfb = 0x1d;
    *(uint8_t*)0x7fff001fecfa = 0xf8;
    *(uint8_t*)0x7fff001fecf9 = 0xc9;
    *(uint64_t*)0x7fff001fecf8 = v6194;

    // 0x14222535b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t565;
    *(uint8_t*)0x7fff001fedae = t566;
    *(uint8_t*)0x7fff001fedad = t567;
    *(uint8_t*)0x7fff001fedac = t568;
    *(uint8_t*)0x7fff001fedab = t569;
    *(uint8_t*)0x7fff001fedaa = t570;
    *(uint8_t*)0x7fff001feda9 = t571;
    *(uint64_t*)0x7fff001feda8 = v6359;

    // 0x142225376: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6384;

    // 0x14222538e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc9f7b1250403f778;

    // 0x1422253d3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9685e1ac1b25f0a5;

    // 0x142225412: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4a82b9286342dfbe;

    // 0x142225425: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6590;

    // 0x142225458: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x9f;
    *(uint8_t*)0x7fff001fed06 = 0xe0;
    *(uint8_t*)0x7fff001fed05 = 0x57;
    *(uint8_t*)0x7fff001fed04 = 0x75;
    *(uint8_t*)0x7fff001fed03 = 0xf6;
    *(uint8_t*)0x7fff001fed02 = 0x66;
    *(uint8_t*)0x7fff001fed01 = 0xeb;
    *(uint64_t*)0x7fff001fed00 = v6661;

    // 0x1422254e2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6856;

    // 0x14222551e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6940;

    // 0x142225529: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t572;
    *(uint8_t*)0x7fff001fee06 = t573;
    *(uint8_t*)0x7fff001fee05 = t574;
    *(uint8_t*)0x7fff001fee04 = t575;
    *(uint8_t*)0x7fff001fee03 = t576;
    *(uint8_t*)0x7fff001fee02 = t577;
    *(uint8_t*)0x7fff001fee01 = t578;
    *(uint64_t*)0x7fff001fee00 = v6962;

    // 0x14222552d: mov eax, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t511;

    // 0x142225554: movzx eax, al
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x14222565e: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t581;
    *(uint8_t*)0x7fff001fedce = t582;
    *(uint8_t*)0x7fff001fedcd = t583;
    *(uint8_t*)0x7fff001fedcc = t584;
    *(uint8_t*)0x7fff001fedcb = t585;
    *(uint8_t*)0x7fff001fedca = t586;
    *(uint8_t*)0x7fff001fedc9 = t587;
    *(uint64_t*)0x7fff001fedc8 = v7344;

    // 0x1422256d0: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7281;

    // 0x142225743: or ebx, edi
    *(bytes<0>*)<sym> = t588;

    // 0x142225745: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7612;

    // 0x142225748: adc r14d, edi
    *(bytes<0>*)<sym> = t589;

    // 0x14222574e: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7612;

    // 0x142225751: sbb r14d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x14222575b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t591;
    *(uint8_t*)0x7fff001feda6 = t592;
    *(uint8_t*)0x7fff001feda5 = t593;
    *(uint8_t*)0x7fff001feda4 = t594;
    *(uint8_t*)0x7fff001feda3 = t595;
    *(uint8_t*)0x7fff001feda2 = t596;
    *(uint8_t*)0x7fff001feda1 = t597;
    *(uint64_t*)0x7fff001feda0 = v7695;

    // 0x142225772: movzx ecx, cl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x142225775: and ecx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t600;

    // 0x14222578c: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t601;

    // 0x142225792: mov edx, esi
    *(bytes<0>*)<sym> = t601;

    // 0x142225794: and edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t602;

    // 0x1422257b1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t603;
    *(uint8_t*)0x7fff001fed86 = t604;
    *(uint8_t*)0x7fff001fed85 = t605;
    *(uint8_t*)0x7fff001fed84 = t606;
    *(uint8_t*)0x7fff001fed83 = t607;
    *(uint8_t*)0x7fff001fed82 = t608;
    *(uint8_t*)0x7fff001fed81 = t609;
    *(uint64_t*)0x7fff001fed80 = v7817;

    // 0x1422257bb: mov ecx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x1422257c0: lea edi, [r9 + r11]
    *(bytes<0>*)<sym> = t611;

    // 0x1422257c7: sub edi, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1422257c9: mov ecx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x1422257d3: and ecx, edx
    *(bytes<0>*)<sym> = t613;

    // 0x1422257d5: and r8d, edx
    *(bytes<0>*)<sym> = t614;

    // 0x1422257d8: and edi, edx
    *(bytes<0>*)<sym> = t615;

    // 0x1422257f1: mov r13d, edx
    *(bytes<0>*)<sym> = t616;

    // 0x1422257f4: and r13d, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x1422257f7: lea r15d, [r11 + rdx]
    *(bytes<0>*)<sym> = t616;

    // 0x1422257fb: or edx, r11d
    *(bytes<0>*)<sym> = t616;

    // 0x142225800: cmp ecx, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x142225809: cmp edi, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x14222580f: add r15d, esi
    *(bytes<0>*)<sym> = t620;

    // 0x142225815: and ecx, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x142225818: sub r15d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x14222581b: sub r15d, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x14222581e: and r10d, r15d
    *(bytes<0>*)<sym> = t624;

    // 0x142225836: or r8d, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x142225839: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = t626;
    *(uint8_t*)0x7fff001fedda = t627;
    *(uint8_t*)0x7fff001fedd9 = t628;
    *(uint32_t*)0x7fff001fedd8 = v8044;

    // 0x142225840: cmp r13d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x14222585c: mov qword ptr [r8 + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8078;

    // 0x142225860: add r11d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x142225866: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t631;

    // 0x142225871: and r13d, esi
    *(bytes<0>*)<sym> = t632;

    // 0x142225874: or r13d, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x142225879: cmp r10d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x142225887: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t635;
    *(uint8_t*)0x7fff001fee46 = t636;
    *(uint8_t*)0x7fff001fee45 = t637;
    *(uint8_t*)0x7fff001fee44 = t638;
    *(uint8_t*)0x7fff001fee43 = t639;
    *(uint8_t*)0x7fff001fee42 = t640;
    *(uint8_t*)0x7fff001fee41 = t641;
    *(uint64_t*)0x7fff001fee40 = v8151;

    // 0x14222588f: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t642;
    *(uint8_t*)0x7fff001fee4e = t643;
    *(uint8_t*)0x7fff001fee4d = t644;
    *(uint8_t*)0x7fff001fee4c = t645;
    *(uint8_t*)0x7fff001fee4b = t646;
    *(uint8_t*)0x7fff001fee4a = t647;
    *(uint8_t*)0x7fff001fee49 = t648;
    *(uint64_t*)0x7fff001fee48 = v8164;

    // 0x142225894: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t649;
    *(uint8_t*)0x7fff001fee76 = t650;
    *(uint8_t*)0x7fff001fee75 = t651;
    *(uint8_t*)0x7fff001fee74 = t652;
    *(uint8_t*)0x7fff001fee73 = t653;
    *(uint8_t*)0x7fff001fee72 = t654;
    *(uint8_t*)0x7fff001fee71 = t655;
    *(uint64_t*)0x7fff001fee70 = v7568;

    // 0x14222589d: add edx, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x14222589f: neg edx
    *(bytes<0>*)<sym> = t657;

    // 0x1422258a3: test edx, 0xffffff
    *(bytes<0>*)<sym> = t658;

    // 0x1422258ac: and eax, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x1422258ae: or eax, esi
    *(bytes<0>*)<sym> = t660;

    // 0x1422258b0: add eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t661;

    // 0x1422258b3: add r9d, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x1422258b6: add r9d, r13d
    *(bytes<0>*)<sym> = t662;

    // 0x1422258b9: sub r9d, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1422258f5: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t664;
    *(uint8_t*)0x7fff001fef2e = t665;
    *(uint8_t*)0x7fff001fef2d = t666;
    *(uint8_t*)0x7fff001fef2c = t667;
    *(uint8_t*)0x7fff001fef2b = t668;
    *(uint8_t*)0x7fff001fef2a = t669;
    *(uint8_t*)0x7fff001fef29 = t670;
    *(uint64_t*)0x7fff001fef28 = v8335;

    // 0x142225954: mov r9d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t513;

    // 0x142225962: mov r8d, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t511;

    // 0x142225976: mov ebx, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x14222597b: mov ecx, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x142225991: cmp r9b, r8b
    *(bytes<0>*)<sym> = t673;

    // 0x142225997: cmp r8b, cl
    *(bytes<0>*)<sym> = t674;

    // 0x1422259b5: movzx ecx, cl
    *(bytes<0>*)<sym> = t675;
    *(bytes<0>*)<sym> = t676;

    // 0x142225a24: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t677;
    *(uint8_t*)0x7fff001fef36 = t678;
    *(uint8_t*)0x7fff001fef35 = t679;
    *(uint8_t*)0x7fff001fef34 = t680;
    *(uint8_t*)0x7fff001fef33 = t681;
    *(uint8_t*)0x7fff001fef32 = t682;
    *(uint8_t*)0x7fff001fef31 = t683;
    *(uint64_t*)0x7fff001fef30 = v8739;

    // 0x142225a3d: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t684;
    *(uint8_t*)0x7fff001fef9e = t685;
    *(uint8_t*)0x7fff001fef9d = t686;
    *(uint8_t*)0x7fff001fef9c = t687;
    *(uint8_t*)0x7fff001fef9b = t688;
    *(uint8_t*)0x7fff001fef9a = t689;
    *(uint8_t*)0x7fff001fef99 = t690;
    *(uint64_t*)0x7fff001fef98 = v8772;

    // 0x142225ae6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8909;

    // 0x142225b1e: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t691;
    *(uint8_t*)0x7fff001fefb6 = t692;
    *(uint8_t*)0x7fff001fefb5 = t693;
    *(uint8_t*)0x7fff001fefb4 = t694;
    *(uint8_t*)0x7fff001fefb3 = t695;
    *(uint8_t*)0x7fff001fefb2 = t696;
    *(uint8_t*)0x7fff001fefb1 = t697;
    *(uint64_t*)0x7fff001fefb0 = v9028;

    // 0x142225b74: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142225c09: mov dword ptr [rbx + 0x198], r12d
    *(uint32_t*)0x7fff001fefd8 = 0x7;

    // 0x142225c5d: mov dword ptr [rbx + 0x19c], r11d
    *(uint32_t*)0x7fff001fefdc = 0x0;

    // 0x142225c93: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9514;

    // 0x1403d0653: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403d0658;

    // 0x1403d0660: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403d0664;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t698;
    *(uint8_t*)0x7fff001feff6 = t699;
    *(uint8_t*)0x7fff001feff5 = t700;
    *(uint8_t*)0x7fff001feff4 = t701;
    *(uint8_t*)0x7fff001feff3 = t702;
    *(uint8_t*)0x7fff001feff2 = t703;
    *(uint8_t*)0x7fff001feff1 = t704;
    *(uint64_t*)0x7fff001feff0 = v9695;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t705;
    *(uint8_t*)0x7fff001fefee = t706;
    *(uint8_t*)0x7fff001fefed = t707;
    *(uint8_t*)0x7fff001fefec = t708;
    *(uint8_t*)0x7fff001fefeb = t709;
    *(uint8_t*)0x7fff001fefea = t710;
    *(uint8_t*)0x7fff001fefe9 = t711;
    *(uint64_t*)0x7fff001fefe8 = v9703;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t712;
    *(uint8_t*)0x7fff001fefe6 = t713;
    *(uint8_t*)0x7fff001fefe5 = t714;
    *(uint8_t*)0x7fff001fefe4 = t715;
    *(uint8_t*)0x7fff001fefe3 = t716;
    *(uint8_t*)0x7fff001fefe2 = t717;
    *(uint8_t*)0x7fff001fefe1 = t718;
    *(uint64_t*)0x7fff001fefe0 = v9735;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t719;
    *(uint8_t*)0x7fff001fefde = t720;
    *(uint8_t*)0x7fff001fefdd = t721;
    *(uint8_t*)0x7fff001fefdc = t722;
    *(uint8_t*)0x7fff001fefdb = t723;
    *(uint8_t*)0x7fff001fefda = t724;
    *(uint8_t*)0x7fff001fefd9 = t725;
    *(uint64_t*)0x7fff001fefd8 = v9733;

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
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;
```
