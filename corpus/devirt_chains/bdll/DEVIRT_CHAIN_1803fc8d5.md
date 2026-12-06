# Devirtualized pseudocode — chain bdll_1803fc8d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fc8d5` |
| seed | `0x9e813c268730ab7a` |
| insns_emulated | `3873` |
| expected_insns | `1127` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf6a45016fee5486b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1087 |
| raw mem_writes | 6789 |
| stmts after lifting | 2726 |
| constant-only writes before fold | 1536 |
| constant-only writes after fold  | 1536 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 787 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x745ed6dfc336d792
   rcx = 0x7fff001fef58
   rdx = 0x109187d2bcd57a6c
   r12 = 0x7fff001fef60
   r13 = 0xf0608926
   rsp = 0x7fff001feee8
   rip = 0xf6a45016fee5486d
```

## CSE common sub-expressions

```
    t1 = (v2850 + v2844)
    t2 = (v2893 - v2844)
    t3 = (v2903 - v2850)
    t4 = (v2905 + v2913)
    t5 = (v3034 + v2857)
    t6 = (v3200 - v3193)
    t7 = (v3210 + v3202)
    t8 = (v3193 + v2844)
    t9 = (v3283 - v3276)
   t10 = (v3293 + v3285)
   t11 = (v3276 + v2844)
   t12 = (v3332 - v3325)
   t13 = (v3342 + v3334)
   t14 = (v3325 + v2844)
   t15 = (v3178 + v3405)
   t16 = (v3530 - v3523)
   t17 = (v3540 + v3532)
   t18 = (v3523 + v2844)
   t19 = (v3579 - v3572)
   t20 = (v3589 + v3581)
   t21 = (v3572 + v2844)
   t22 = (v3639 - v3632)
   t23 = (v3649 + v3641)
   t24 = (v3632 + v2844)
   t25 = (v2895 - v3692)
   t26 = (v3707 + v3699)
   t27 = (v3692 + v2844)
   t28 = (v3917 & v3113)
   t29 = (v3925 ^ v3898)
   t30 = (v3989 ^ v3987)
   t31 = (v3991 * v3987)
   t32 = (v4002 >> 0x3c)
   t33 = (v4011 >> 0x20)
   t34 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t35 = (v4020 ^ v3998)
   t36 = (v4050 * v3987)
   t37 = (v4063 ^ v4061)
   t38 = (v4065 * v4061)
   t39 = (v4076 >> 0x3c)
   t40 = (v4085 >> 0x20)
   t41 = (v4087 >> (zext<64>(extract<7:0>(v4078)) & 0x3f))
   t42 = (v4103 ^ v4101)
   t43 = (v4105 * v4101)
   t44 = (v4116 >> 0x3c)
   t45 = (v4125 >> 0x20)
   t46 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t47 = (v4094 ^ v4072)
   t48 = (v4141 * v4061)
   t49 = (v4134 ^ v4112)
   t50 = (v4152 * v4101)
   t51 = (v4159 ^ v4057)
   t52 = (v4170 ^ v4163)
   t53 = (v4181 ^ v4179)
   t54 = (v4183 * v4179)
   t55 = (v4194 >> 0x3c)
   t56 = (v4203 >> 0x20)
   t57 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
   t58 = (v4212 ^ v4190)
   t59 = (v4219 * v4179)
   t60 = (v4226 ^ v4057)
   t61 = (v4237 ^ v4230)
   t62 = (v4148 ^ v4057)
   t63 = (v4339 + v4321)
   t64 = (v4239 | v4172)
   t65 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t66 = (v4367 ^ v4365)
   t67 = (v4369 * v4365)
   t68 = (v4380 >> 0x3c)
   t69 = (v4389 >> 0x20)
   t70 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t71 = (v4398 ^ v4376)
   t72 = (v4420 * v4365)
   t73 = (v4427 ^ v4057)
   t74 = concat(0x0, ((v4453 == 1) ? 0x1 : 0x0))
   t75 = (v4467 ^ v4465)
   t76 = (v4469 * v4465)
   t77 = (v4480 >> 0x3c)
   t78 = (v4489 >> 0x20)
   t79 = (v4491 >> (zext<64>(extract<7:0>(v4482)) & 0x3f))
   t80 = zext<?>(v4528)
   t81 = (v4498 ^ v4476)
   t82 = (v4549 * v4465)
   t83 = (v4562 ^ v4560)
   t84 = (v4564 * v4560)
   t85 = (v4575 >> 0x3c)
   t86 = (v4584 >> 0x20)
   t87 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t88 = (v4593 ^ v4571)
   t89 = (v4600 * v4560)
   t90 = (v4341 * v4536)
   t91 = (v4635 - v4611)
   t92 = (v4607 ^ v4556)
   t93 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t94 = (v4674 ^ v4672)
   t95 = (v4676 * v4672)
   t96 = (v4687 >> 0x3c)
   t97 = (v4696 >> 0x20)
   t98 = (v4698 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
   t99 = (v4705 ^ v4683)
  t100 = (v4733 * v4672)
  t101 = (v4740 ^ v4556)
  t102 = concat(extract<63:8>(v4536), ((v4759 == 1) ? 0x1 : 0x0))
  t103 = (v4769 ^ v4767)
  t104 = (v4771 * v4767)
  t105 = (v4782 >> 0x3c)
  t106 = (v4791 >> 0x20)
  t107 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
  t108 = (v4800 ^ v4778)
  t109 = (v4816 * v4767)
  t110 = (v4823 ^ v4556)
  t111 = concat(extract<63:8>(v4827), ((v4842 == 1) ? 0x1 : 0x0))
  t112 = (v3070 ^ v4850)
  t113 = (v4852 * v4850)
  t114 = (v4863 >> 0x3c)
  t115 = (v4872 >> 0x20)
  t116 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
  t117 = (v4881 ^ v4859)
  t118 = (v4905 * v4850)
  t119 = (v4912 ^ v4556)
  t120 = (v4942 - v4934)
  t121 = (v4994 + v4944)
  t122 = zext<?>(v5066)
  t123 = concat(extract<63:8>(v5067), (((v4759 == 1) ? 0x1 : 0x0) & ((v4664 == 1) ? 0x1 : 0x0)))
  t124 = concat(extract<63:8>(v5067), ((((v4759 == 1) ? 0x1 : 0x0) & ((v4664 == 1) ? 0x1 : 0x0)) & ((v4842 == 1) ? 0x1 : 0x0)))
  t125 = zext<?>(v5084)
  t126 = (v5423 - v5415)
  t127 = (v5446 + v5425)
  t128 = (v5625 - v5623)
  t129 = (v5957 - v5415)
  t130 = (v5983 + v5975)
  t131 = (v6423 - v5415)
  t132 = (v6457 + v6449)
  t133 = (v5623 + v3057)
  t134 = (v6491 + v6483)
  t135 = zext<?>(v6556)
  t136 = zext<?>(v6573)
  t137 = zext<?>(v6576)
  t138 = zext<?>(v6581)
  t139 = (v6603 >> 0x1b)
  t140 = zext<?>(v6614)
  t141 = (v6712 - v6714)
  t142 = (v6716 + v6724)
  t143 = (v6746 - v6738)
  t144 = (v6748 + v6724)
  t145 = zext<?>(v6822)
  t146 = zext<?>(v6830)
  t147 = (v6856 >> 0x1c)
  t148 = zext<?>(v6867)
  t149 = concat(0x0, (((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6910)
  t152 = zext<?>(v6921)
  t153 = zext<?>(v6929)
  t154 = zext<?>(v6938)
  t155 = zext<?>(v6947)
  t156 = (v6939 << 0x1c)
  t157 = (v6831 | v6955)
  t158 = (v6982 >> 0x37)
  t159 = zext<?>(v7002)
  t160 = (v6980 >> 0x38)
  t161 = concat(0xaa1ad, (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7051)
  t163 = concat(extract<63:8>(v7052), ((v7065 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0) & ((v7065 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, (((((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0) & ((v7065 == 1) ? 0x1 : 0x0)) | (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0)))
  t166 = concat(extract<63:8>(v7093), (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7121)
  t168 = zext<?>(v7130)
  t169 = concat(0x0, ((v7144 == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, ((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) & ((v7144 == 1) ? 0x1 : 0x0)))
  t171 = concat(0x0, (((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) & ((v7144 == 1) ? 0x1 : 0x0)) | (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)))
  t172 = concat(0x0, ((((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) & ((v7144 == 1) ? 0x1 : 0x0)) | (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7002)))
  t173 = concat(0x0, (zext<16>(((((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) & ((v7144 == 1) ? 0x1 : 0x0)) | (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7002))) * 0xa1))
  t174 = concat(0x0, (0xe4 + extract<7:0>(v7010)))
  t175 = concat(0x0, ((0xe4 + extract<7:0>(v7010)) + (((((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0) & ((v7065 == 1) ? 0x1 : 0x0)) | (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0))))
  t176 = (v7190 & v6962)
  t177 = concat(0x0, (((0xe4 + extract<7:0>(v7010)) + (((((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0) & ((v7065 == 1) ? 0x1 : 0x0)) | (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) & ((v7144 == 1) ? 0x1 : 0x0)) | (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7002))) * 0xa1))))
  t178 = zext<?>(v7208)
  t179 = (v7209 << 0x38)
  t180 = (v7192 | v7211)
  t181 = (v7225 - v6792)
  t182 = (v7227 + v7235)
  t183 = (v7356 + v2844)
  t184 = (v7390 >> 0x3f)
  t185 = (v7363 - v7392)
  t186 = (v7407 + v7399)
  t187 = (v7431 - v7423)
  t188 = (v7447 - v7423)
  t189 = (v7554 + v7556)
  t190 = (v7566 - v7556)
  t191 = (v7580 + v7558)
  t192 = (v7218 - v7622)
  t193 = (v7630 + v7638)
  t194 = concat(0x80f727fa0348e1, ((v4759 == 1) ? 0x1 : 0x0))
  t195 = concat(0x80f727fa0348e1, (((v4759 == 1) ? 0x1 : 0x0) & ((v4842 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x80f727fa0348e1, ((((v4759 == 1) ? 0x1 : 0x0) & ((v4842 == 1) ? 0x1 : 0x0)) & ((v4664 == 1) ? 0x1 : 0x0)))
  t197 = zext<?>(v7873)
  t198 = (v8091 - v8093)
  t199 = (v8071 + v8095)
  t200 = (v8119 - v8117)
  t201 = (v8129 + v8121)
  t202 = (v8117 + v8079)
  t203 = (v8157 - v8149)
  t204 = (v8167 - v8117)
  t205 = (v8197 + v8189)
  t206 = (v8207 + v8147)
  t207 = (v8241 + v8233)
  t208 = (v8083 - v8274)
  t209 = (v8284 + v8276)
  t210 = (v8274 + v8147)
  t211 = (v8302 + v8294)
  t212 = (v8377 * v8379)
  t213 = (v8385 + v8381)
  t214 = (v8407 + v8399)
  t215 = (v8379 * v8421)
  t216 = (v8421 + v8427)
  t217 = (v8455 + v8447)
  t218 = (v8477 + v8469)
  t219 = (v8499 + v8491)
  t220 = (v8423 + v2831)
  t221 = (v8569 + v8561)
  t222 = (v8571 + v6527)
  t223 = (v8795 << 0x3f)
  t224 = (v8797 | v5815)
  t225 = (v8815 * v8813)
  t226 = (v8821 >> 0x20)
  t227 = (v8830 >> 0x3c)
  t228 = (v8823 >> (zext<64>(extract<7:0>(v8832)) & 0x3f))
  t229 = concat(extract<63:8>(v8629), 0x1)
  t230 = (v8817 ^ v8839)
  t231 = (v8871 * v8813)
  t232 = (v8878 ^ v8804)
  t233 = zext<?>(v8897)
  t234 = zext<?>(v8917)
  t235 = (v9033 * v8882)
  t236 = (v9039 ^ v8804)
  t237 = (v9041 ^ v9035)
  t238 = (v9055 * v8882)
  t239 = (v9061 - v9057)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2054)
  t283 = extract<55:48>(v2054)
  t284 = extract<47:40>(v2054)
  t285 = extract<39:32>(v2054)
  t286 = extract<31:24>(v2054)
  t287 = extract<23:16>(v2054)
  t288 = extract<15:8>(v2054)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2247)
  t297 = extract<55:48>(v2247)
  t298 = extract<47:40>(v2247)
  t299 = extract<39:32>(v2247)
  t300 = extract<31:24>(v2247)
  t301 = extract<23:16>(v2247)
  t302 = extract<15:8>(v2247)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2053)
  t311 = extract<55:48>(v2053)
  t312 = extract<47:40>(v2053)
  t313 = extract<39:32>(v2053)
  t314 = extract<31:24>(v2053)
  t315 = extract<23:16>(v2053)
  t316 = extract<15:8>(v2053)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2857)
  t325 = extract<55:48>(v2857)
  t326 = extract<47:40>(v2857)
  t327 = extract<39:32>(v2857)
  t328 = extract<31:24>(v2857)
  t329 = extract<23:16>(v2857)
  t330 = extract<15:8>(v2857)
  t331 = extract<63:56>(v2975)
  t332 = extract<55:48>(v2975)
  t333 = extract<47:40>(v2975)
  t334 = extract<39:32>(v2975)
  t335 = extract<31:24>(v2975)
  t336 = extract<23:16>(v2975)
  t337 = extract<15:8>(v2975)
  t338 = extract<63:56>(v3036)
  t339 = extract<55:48>(v3036)
  t340 = extract<47:40>(v3036)
  t341 = extract<39:32>(v3036)
  t342 = extract<31:24>(v3036)
  t343 = extract<23:16>(v3036)
  t344 = extract<15:8>(v3036)
  t345 = extract<63:56>(v3072)
  t346 = extract<55:48>(v3072)
  t347 = extract<47:40>(v3072)
  t348 = extract<39:32>(v3072)
  t349 = extract<31:24>(v3072)
  t350 = extract<23:16>(v3072)
  t351 = extract<15:8>(v3072)
  t352 = extract<63:56>(v3085)
  t353 = extract<55:48>(v3085)
  t354 = extract<47:40>(v3085)
  t355 = extract<39:32>(v3085)
  t356 = extract<31:24>(v3085)
  t357 = extract<23:16>(v3085)
  t358 = extract<15:8>(v3085)
  t359 = extract<63:56>(v3100)
  t360 = extract<55:48>(v3100)
  t361 = extract<47:40>(v3100)
  t362 = extract<39:32>(v3100)
  t363 = extract<31:24>(v3100)
  t364 = extract<23:16>(v3100)
  t365 = extract<15:8>(v3100)
  t366 = extract<63:56>(v3113)
  t367 = extract<55:48>(v3113)
  t368 = extract<47:40>(v3113)
  t369 = extract<39:32>(v3113)
  t370 = extract<31:24>(v3113)
  t371 = extract<23:16>(v3113)
  t372 = extract<15:8>(v3113)
  t373 = extract<63:56>(v3364)
  t374 = extract<55:48>(v3364)
  t375 = extract<47:40>(v3364)
  t376 = extract<39:32>(v3364)
  t377 = extract<31:24>(v3364)
  t378 = extract<23:16>(v3364)
  t379 = extract<15:8>(v3364)
  t380 = extract<63:56>(v3424)
  t381 = extract<55:48>(v3424)
  t382 = extract<47:40>(v3424)
  t383 = extract<39:32>(v3424)
  t384 = extract<31:24>(v3424)
  t385 = extract<23:16>(v3424)
  t386 = extract<15:8>(v3424)
  t387 = extract<63:56>(v2844)
  t388 = extract<55:48>(v2844)
  t389 = extract<47:40>(v2844)
  t390 = extract<39:32>(v2844)
  t391 = extract<31:24>(v2844)
  t392 = extract<23:16>(v2844)
  t393 = extract<15:8>(v2844)
  t394 = extract<63:56>(v3671)
  t395 = extract<55:48>(v3671)
  t396 = extract<47:40>(v3671)
  t397 = extract<39:32>(v3671)
  t398 = extract<31:24>(v3671)
  t399 = extract<23:16>(v3671)
  t400 = extract<15:8>(v3671)
  t401 = extract<63:56>(v3729)
  t402 = extract<55:48>(v3729)
  t403 = extract<47:40>(v3729)
  t404 = extract<39:32>(v3729)
  t405 = extract<31:24>(v3729)
  t406 = extract<23:16>(v3729)
  t407 = extract<15:8>(v3729)
  t408 = extract<63:56>(v3932)
  t409 = extract<55:48>(v3932)
  t410 = extract<47:40>(v3932)
  t411 = extract<39:32>(v3932)
  t412 = extract<31:24>(v3932)
  t413 = extract<23:16>(v3932)
  t414 = extract<15:8>(v3932)
  t415 = extract<63:56>(v4321)
  t416 = extract<55:48>(v4321)
  t417 = extract<47:40>(v4321)
  t418 = extract<39:32>(v4321)
  t419 = extract<31:24>(v4321)
  t420 = extract<23:16>(v4321)
  t421 = extract<15:8>(v4321)
  t422 = (v4431 - v4438)
  t423 = (extract<31:0>(v4463) & extract<31:0>(v4363))
  t424 = extract<63:56>(v4529)
  t425 = extract<55:48>(v4529)
  t426 = extract<47:40>(v4529)
  t427 = extract<39:32>(v4529)
  t428 = extract<31:24>(v4528)
  t429 = extract<23:16>(v4528)
  t430 = extract<15:8>(v4528)
  t431 = (v4649 - v4656)
  t432 = ((v4664 == 1) ? 0x1 : 0x0)
  t433 = (v4744 - v4751)
  t434 = ((v4759 == 1) ? 0x1 : 0x0)
  t435 = (v4827 - v4834)
  t436 = ((v4842 == 1) ? 0x1 : 0x0)
  t437 = extract<63:56>(v4916)
  t438 = extract<55:48>(v4916)
  t439 = extract<47:40>(v4916)
  t440 = extract<39:32>(v4916)
  t441 = extract<31:24>(v4916)
  t442 = extract<23:16>(v4916)
  t443 = extract<15:8>(v4916)
  t444 = extract<31:0>(v4761)
  t445 = ((((v4759 == 1) ? 0x1 : 0x0) & ((v4664 == 1) ? 0x1 : 0x0)) & ((v4842 == 1) ? 0x1 : 0x0))
  t446 = zext<?>(v5083)
  t447 = extract<63:56>(v5415)
  t448 = extract<55:48>(v5415)
  t449 = extract<47:40>(v5415)
  t450 = extract<39:32>(v5415)
  t451 = extract<31:24>(v5415)
  t452 = extract<23:16>(v5415)
  t453 = extract<15:8>(v5415)
  t454 = extract<63:56>(v5815)
  t455 = extract<55:48>(v5815)
  t456 = extract<47:40>(v5815)
  t457 = extract<39:32>(v5815)
  t458 = extract<31:24>(v5815)
  t459 = extract<23:16>(v5815)
  t460 = extract<15:8>(v5815)
  t461 = extract<63:56>(v6527)
  t462 = extract<55:48>(v6527)
  t463 = extract<47:40>(v6527)
  t464 = extract<39:32>(v6527)
  t465 = extract<31:24>(v6527)
  t466 = extract<23:16>(v6527)
  t467 = extract<15:8>(v6527)
  t468 = (0x9070441e & extract<31:0>(v6554))
  t469 = extract<31:0>((v6557 * 0x2))
  t470 = extract<31:0>((v6550 + v6554))
  t471 = (v6576 - v6573)
  t472 = (0x95435b32 & extract<31:0>(v6607))
  t473 = extract<63:56>(v6756)
  t474 = extract<55:48>(v6756)
  t475 = extract<47:40>(v6756)
  t476 = extract<39:32>(v6756)
  t477 = extract<31:24>(v6756)
  t478 = extract<23:16>(v6756)
  t479 = extract<15:8>(v6756)
  t480 = extract<63:56>(v6792)
  t481 = extract<55:48>(v6792)
  t482 = extract<47:40>(v6792)
  t483 = extract<39:32>(v6792)
  t484 = extract<31:24>(v6792)
  t485 = extract<23:16>(v6792)
  t486 = extract<15:8>(v6792)
  t487 = (v6576 & 0xfffffff)
  t488 = (v6581 & 0xfffffff)
  t489 = (0x4aa1ad99 + extract<31:0>(v6860))
  t490 = (0x70441e - v6822)
  t491 = (v6830 - v6822)
  t492 = (v6867 + extract<31:0>(v6891))
  t493 = (v6910 & 0xfffffff)
  t494 = (v6910 - v6614)
  t495 = (v6929 - extract<31:0>(v6908))
  t496 = (0xfffffff & v6938)
  t497 = extract<63:56>(v6962)
  t498 = extract<55:48>(v6962)
  t499 = extract<47:40>(v6962)
  t500 = extract<39:32>(v6962)
  t501 = extract<31:24>(v6962)
  t502 = extract<23:16>(v6962)
  t503 = extract<15:8>(v6962)
  t504 = (0x1c9 & extract<31:0>(v6984))
  t505 = (0xaa1ad99 - v6921)
  t506 = (extract<31:0>(v6860) + extract<31:0>(v6891))
  t507 = (v7051 & 0xfffffff)
  t508 = (v6947 - v6921)
  t509 = extract<63:56>(v7093)
  t510 = extract<55:48>(v7093)
  t511 = extract<47:40>(v7093)
  t512 = extract<39:32>(v7093)
  t513 = extract<31:24>(v7093)
  t514 = extract<23:16>(v7093)
  t515 = extract<15:8>(v7093)
  t516 = (v6614 + extract<31:0>(v6908))
  t517 = -(v7121)
  t518 = (v7130 & 0xfffffff)
  t519 = (((0xe4 + extract<7:0>(v7010)) + (((((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0) & ((v7065 == 1) ? 0x1 : 0x0)) | (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) & ((v7144 == 1) ? 0x1 : 0x0)) | (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7002))) * 0xa1)))
  t520 = zext<?>(v7207)
  t521 = extract<63:56>(v7333)
  t522 = extract<55:48>(v7333)
  t523 = extract<47:40>(v7333)
  t524 = extract<39:32>(v7333)
  t525 = extract<31:24>(v7333)
  t526 = extract<23:16>(v7333)
  t527 = extract<15:8>(v7333)
  t528 = extract<63:56>(v7535)
  t529 = extract<55:48>(v7535)
  t530 = extract<47:40>(v7535)
  t531 = extract<39:32>(v7535)
  t532 = extract<31:24>(v7535)
  t533 = extract<23:16>(v7535)
  t534 = extract<15:8>(v7535)
  t535 = extract<63:56>(v7590)
  t536 = extract<55:48>(v7590)
  t537 = extract<47:40>(v7590)
  t538 = extract<39:32>(v7590)
  t539 = extract<31:24>(v7590)
  t540 = extract<23:16>(v7590)
  t541 = extract<15:8>(v7590)
  t542 = extract<63:56>(v7720)
  t543 = extract<55:48>(v7720)
  t544 = extract<47:40>(v7720)
  t545 = extract<39:32>(v7720)
  t546 = extract<31:24>(v7720)
  t547 = extract<23:16>(v7720)
  t548 = extract<15:8>(v7720)
  t549 = ((((v4759 == 1) ? 0x1 : 0x0) & ((v4842 == 1) ? 0x1 : 0x0)) & ((v4664 == 1) ? 0x1 : 0x0))
  t550 = zext<?>(v7872)
  t551 = extract<63:56>(v8255)
  t552 = extract<55:48>(v8255)
  t553 = extract<47:40>(v8255)
  t554 = extract<39:32>(v8255)
  t555 = extract<31:24>(v8255)
  t556 = extract<23:16>(v8255)
  t557 = extract<15:8>(v8255)
  t558 = extract<63:56>(v8316)
  t559 = extract<55:48>(v8316)
  t560 = extract<47:40>(v8316)
  t561 = extract<39:32>(v8316)
  t562 = extract<31:24>(v8316)
  t563 = extract<23:16>(v8316)
  t564 = extract<15:8>(v8316)
  t565 = extract<63:56>(v8635)
  t566 = extract<55:48>(v8635)
  t567 = extract<47:40>(v8635)
  t568 = extract<39:32>(v8635)
  t569 = extract<31:24>(v8635)
  t570 = extract<23:16>(v8635)
  t571 = extract<15:8>(v8635)
  t572 = extract<63:56>(v8639)
  t573 = extract<55:48>(v8639)
  t574 = extract<47:40>(v8639)
  t575 = extract<39:32>(v8639)
  t576 = extract<31:24>(v8639)
  t577 = extract<23:16>(v8639)
  t578 = extract<15:8>(v8639)
  t579 = extract<63:56>(v8659)
  t580 = extract<55:48>(v8659)
  t581 = extract<47:40>(v8659)
  t582 = extract<39:32>(v8659)
  t583 = extract<31:24>(v8659)
  t584 = extract<23:16>(v8659)
  t585 = extract<15:8>(v8659)
  t586 = extract<63:56>(v8655)
  t587 = extract<55:48>(v8655)
  t588 = extract<47:40>(v8655)
  t589 = extract<39:32>(v8655)
  t590 = extract<31:24>(v8655)
  t591 = extract<23:16>(v8655)
  t592 = extract<15:8>(v8655)
  t593 = extract<63:56>(v8613)
  t594 = extract<55:48>(v8613)
  t595 = extract<47:40>(v8613)
  t596 = extract<39:32>(v8613)
  t597 = extract<31:24>(v8613)
  t598 = extract<23:16>(v8613)
  t599 = extract<15:8>(v8613)
  t600 = extract<63:56>(v8669)
  t601 = extract<55:48>(v8669)
  t602 = extract<47:40>(v8669)
  t603 = extract<39:32>(v8669)
  t604 = extract<31:24>(v8669)
  t605 = extract<23:16>(v8669)
  t606 = extract<15:8>(v8669)
  t607 = extract<63:56>(v8647)
  t608 = extract<55:48>(v8647)
  t609 = extract<47:40>(v8647)
  t610 = extract<39:32>(v8647)
  t611 = extract<31:24>(v8647)
  t612 = extract<23:16>(v8647)
  t613 = extract<15:8>(v8647)
  t614 = (extract<31:0>(v8882) * 0xcbd00d83)
  t615 = extract<31:24>(v8897)
  t616 = extract<23:16>(v8897)
  t617 = extract<15:8>(v8897)
  t618 = (v8897 ^ 0xf11301e0)
  t619 = extract<7:0>(v9057)
  t620 = (0x2 * extract<7:0>(v9057))
  t621 = (0x3 * extract<7:0>(v9057))
  t622 = (0x4 * extract<7:0>(v9057))
  t623 = (0x5 * extract<7:0>(v9057))
  t624 = (0x6 * extract<7:0>(v9057))
  t625 = (0x7 * extract<7:0>(v9057))
  t626 = (0x8 * extract<7:0>(v9057))
  t627 = (0x9 * extract<7:0>(v9057))
  t628 = (0xa * extract<7:0>(v9057))
  t629 = (0xb * extract<7:0>(v9057))
  t630 = (0xc * extract<7:0>(v9057))
  t631 = (0xd * extract<7:0>(v9057))
  t632 = (0xe * extract<7:0>(v9057))
  t633 = (0xf * extract<7:0>(v9057))
  t634 = (0x10 * extract<7:0>(v9057))
  t635 = (0x11 * extract<7:0>(v9057))
  t636 = (0x12 * extract<7:0>(v9057))
  t637 = (0x13 * extract<7:0>(v9057))
  t638 = (0x14 * extract<7:0>(v9057))
  t639 = (0x15 * extract<7:0>(v9057))
  t640 = (0x16 * extract<7:0>(v9057))
  t641 = (0x17 * extract<7:0>(v9057))
  t642 = (0x18 * extract<7:0>(v9057))
  t643 = (0x19 * extract<7:0>(v9057))
  t644 = (0x1a * extract<7:0>(v9057))
  t645 = (0x1b * extract<7:0>(v9057))
  t646 = (0x1c * extract<7:0>(v9057))
  t647 = (0x1d * extract<7:0>(v9057))
  t648 = (0x1e * extract<7:0>(v9057))
  t649 = (0x1f * extract<7:0>(v9057))
  t650 = (0x20 * extract<7:0>(v9057))
  t651 = (0x21 * extract<7:0>(v9057))
  t652 = (0x22 * extract<7:0>(v9057))
  t653 = (0x23 * extract<7:0>(v9057))
  t654 = (0x24 * extract<7:0>(v9057))
  t655 = (0x25 * extract<7:0>(v9057))
  t656 = (0x26 * extract<7:0>(v9057))
  t657 = (0x27 * extract<7:0>(v9057))
  t658 = (0x28 * extract<7:0>(v9057))
  t659 = (0x29 * extract<7:0>(v9057))
  t660 = (0x2a * extract<7:0>(v9057))
  t661 = (0x2b * extract<7:0>(v9057))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180027647: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c81d7d: mov rbp, rsp
    rbp = v2809;

    // 0x180c81d87: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180c81d93: mov rbx, qword ptr [r12 + 0x178]
    rbx = v2057;

    // 0x180c81d9b: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x180c81db0: lea r14, [rdx + rbx]
    r14 = t1;

    // 0x180c81dca: mov r11, rcx
    r11 = v2887;

    // 0x180c81dd4: mov r8, rcx
    r8 = v2891;

    // 0x180c81dd7: sub r8, rbx
    r8 = t2;

    // 0x180c81dda: mov rax, r8
    rax = v2895;

    // 0x180c81ddd: sub rax, rdx
    rax = t3;

    // 0x180c81dea: add rax, rdx
    rax = t4;

    // 0x180c81e28: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x180c81e2d: add r9, rdx
    r9 = v2973;

    // 0x180c81e37: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180c81e3f: add r9, rdx
    r9 = v2965;

    // 0x180c81e49: add rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x180c81e62: add rdx, r14
    rdx = t5;

    // 0x180c81e65: mov r15, rdx
    r15 = v3036;

    // 0x180c81e6f: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180c81e7a: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180c81e7f: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180c81e88: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180c81e97: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180c81e9f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180c81eae: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180c81edb: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x180c81ee7: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2755;

    // 0x180c81ef3: mov r13, qword ptr [r12 + 0xc8]
    r13 = v2051;

    // 0x180c81f0c: mov rdi, r8
    rdi = v2895;

    // 0x180c81f0f: sub rdi, rax
    rdi = t6;

    // 0x180c81f1c: add r9, rdi
    r9 = t7;

    // 0x180c81f23: add rax, rbx
    rax = t8;

    // 0x180c81f26: add rax, r9
    rax = v3224;

    // 0x180c81f55: mov rax, r8
    rax = v2895;

    // 0x180c81f58: sub rax, r9
    rax = t9;

    // 0x180c81f65: add rsi, rax
    rsi = t10;

    // 0x180c81f6c: add r9, rbx
    r9 = t11;

    // 0x180c81f6f: add r9, rsi
    r9 = v3307;

    // 0x180c81f7f: mov rax, r8
    rax = v2895;

    // 0x180c81f82: sub rax, rdi
    rax = t12;

    // 0x180c81f8f: add rsi, rax
    rsi = t13;

    // 0x180c81f96: add rdi, rbx
    rdi = t14;

    // 0x180c81f99: add rdi, rsi
    rdi = v3356;

    // 0x180c81fc8: add r13, rax
    r13 = t15;

    // 0x180c8201b: mov rax, r8
    rax = v2895;

    // 0x180c8201e: sub rax, r12
    rax = t16;

    // 0x180c8202b: add rsi, rax
    rsi = t17;

    // 0x180c82032: add r12, rbx
    r12 = t18;

    // 0x180c82035: add r12, rsi
    r12 = v3554;

    // 0x180c82045: mov rax, r8
    rax = v2895;

    // 0x180c82048: sub rax, r13
    rax = t19;

    // 0x180c82055: add rsi, rax
    rsi = t20;

    // 0x180c8205c: add r13, rbx
    r13 = t21;

    // 0x180c82066: add r13, rsi
    r13 = v3603;

    // 0x180c82076: mov rax, r8
    rax = v2895;

    // 0x180c82079: sub rax, rdi
    rax = t22;

    // 0x180c82086: add rsi, rax
    rsi = t23;

    // 0x180c8208d: add rdi, rbx
    rdi = t24;

    // 0x180c82090: add rdi, rsi
    rdi = v3663;

    // 0x180c820a4: sub r8, rsi
    r8 = t25;

    // 0x180c820b1: add rax, r8
    rax = t26;

    // 0x180c820b8: add rsi, rbx
    rsi = t27;

    // 0x180c820bb: add rsi, rax
    rsi = v3721;

    // 0x180c820d2: mov rax, rcx
    rax = v3757;

    // 0x180c820ec: add rdi, rsi
    rdi = v3789;

    // 0x180c82100: mov rax, rcx
    rax = v3757;

    // 0x180c8211e: add rdi, rsi
    rdi = v3860;

    // 0x180c82159: and rdi, qword ptr [rbp - 0x90]
    rdi = t28;

    // 0x180c82160: xor rdi, rsi
    rdi = t29;

    // 0x180c82187: mov r8, rax
    r8 = v3977;

    // 0x180c82194: mov rdi, r14
    rdi = v3070;

    // 0x180c82197: xor rdi, rdx
    rdi = t30;

    // 0x180c8219a: imul rdi, rdx
    rdi = t31;

    // 0x180c8219e: mov rcx, rdi
    rcx = v3998;

    // 0x180c821a1: shr rcx, 0x3c
    rcx = t32;

    // 0x180c821a5: mov rax, rdi
    rax = v3998;

    // 0x180c821a8: shr rax, 0x20
    rax = t33;

    // 0x180c821ac: shr rax, cl
    rax = t34;

    // 0x180c821b3: add r8, rsi
    r8 = v3985;

    // 0x180c821ba: xor rax, rdi
    rax = t35;

    // 0x180c821bd: imul rax, rdx
    rax = t36;

    // 0x180c821cb: mov rsi, r14
    rsi = v3070;

    // 0x180c821ce: xor rsi, rdx
    rsi = t37;

    // 0x180c821d1: imul rsi, rdx
    rsi = t38;

    // 0x180c821d5: mov rcx, rsi
    rcx = v4072;

    // 0x180c821d8: shr rcx, 0x3c
    rcx = t39;

    // 0x180c821dc: mov r11, rsi
    r11 = v4072;

    // 0x180c821df: shr r11, 0x20
    r11 = t40;

    // 0x180c821e3: shr r11, cl
    r11 = t41;

    // 0x180c821f0: mov r8, r14
    r8 = v3070;

    // 0x180c821f3: xor r8, rdi
    r8 = t42;

    // 0x180c821f6: imul r8, rdi
    r8 = t43;

    // 0x180c821fa: mov rcx, r8
    rcx = v4112;

    // 0x180c821fd: shr rcx, 0x3c
    rcx = t44;

    // 0x180c82201: mov rbx, r8
    rbx = v4112;

    // 0x180c82204: shr rbx, 0x20
    rbx = t45;

    // 0x180c82208: shr rbx, cl
    rbx = t46;

    // 0x180c8220b: xor r11, rsi
    r11 = t47;

    // 0x180c8220e: imul r11, rdx
    r11 = t48;

    // 0x180c82212: xor rbx, r8
    rbx = t49;

    // 0x180c82215: imul rbx, rdi
    rbx = t50;

    // 0x180c82219: xor rbx, rax
    rbx = t51;

    // 0x180c82226: xor rdx, rbx
    rdx = t52;

    // 0x180c82233: mov rdi, r14
    rdi = v3070;

    // 0x180c82236: xor rdi, rsi
    rdi = t53;

    // 0x180c82239: imul rdi, rsi
    rdi = t54;

    // 0x180c8223d: mov rcx, rdi
    rcx = v4190;

    // 0x180c82240: shr rcx, 0x3c
    rcx = t55;

    // 0x180c82244: mov r8, rdi
    r8 = v4190;

    // 0x180c82247: shr r8, 0x20
    r8 = t56;

    // 0x180c8224b: shr r8, cl
    r8 = t57;

    // 0x180c8224e: xor r8, rdi
    r8 = t58;

    // 0x180c82251: imul r8, rsi
    r8 = t59;

    // 0x180c82255: xor r8, rax
    r8 = t60;

    // 0x180c82262: xor rcx, r8
    rcx = t61;

    // 0x180c82265: mov r15, r10
    r15 = v2846;

    // 0x180c82299: xor r11, rax
    r11 = t62;

    // 0x180c822ad: add r8, r11
    r8 = t63;

    // 0x180c822b2: or rcx, rdx
    rcx = t64;

    // 0x180c822b5: sete sil
    rsi = t65;

    // 0x180c822c3: mov r11, r14
    r11 = v3070;

    // 0x180c822c6: xor r11, rdx
    r11 = t66;

    // 0x180c822c9: imul r11, rdx
    r11 = t67;

    // 0x180c822cd: mov rcx, r11
    rcx = v4376;

    // 0x180c822d0: shr rcx, 0x3c
    rcx = t68;

    // 0x180c822d4: mov r10, r11
    r10 = v4376;

    // 0x180c822d7: shr r10, 0x20
    r10 = t69;

    // 0x180c822db: shr r10, cl
    r10 = t70;

    // 0x180c822e8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3242;

    // 0x180c822f0: xor r10, r11
    r10 = t71;

    // 0x180c822f3: imul r10, rdx
    r10 = t72;

    // 0x180c822f7: xor r10, rax
    r10 = t73;

    // 0x180c8231c: sete cl
    rcx = t74;

    // 0x180c8231f: mov r10, rcx
    r10 = v4461;

    // 0x180c8232c: mov r9, r14
    r9 = v3070;

    // 0x180c8232f: xor r9, rdx
    r9 = t75;

    // 0x180c82332: imul r9, rdx
    r9 = t76;

    // 0x180c82336: mov rcx, r9
    rcx = v4476;

    // 0x180c82339: shr rcx, 0x3c
    rcx = t77;

    // 0x180c8233d: mov rax, r9
    rax = v4476;

    // 0x180c82340: shr rax, 0x20
    rax = t78;

    // 0x180c82344: shr rax, cl
    rax = t79;

    // 0x180c82351: mov r11, qword ptr [rbp - 0x18]
    r11 = v3364;

    // 0x180c8235a: and r10d, esi
    r10 = t80;

    // 0x180c8235d: mov r11, r10
    r11 = v4529;

    // 0x180c82367: xor rax, r9
    rax = t81;

    // 0x180c8236a: imul rax, rdx
    rax = t82;

    // 0x180c82378: mov rsi, r14
    rsi = v3070;

    // 0x180c8237b: xor rsi, rdx
    rsi = t83;

    // 0x180c8237e: imul rsi, rdx
    rsi = t84;

    // 0x180c82382: mov rcx, rsi
    rcx = v4571;

    // 0x180c82385: shr rcx, 0x3c
    rcx = t85;

    // 0x180c82389: mov r10, rsi
    r10 = v4571;

    // 0x180c8238c: shr r10, 0x20
    r10 = t86;

    // 0x180c82390: shr r10, cl
    r10 = t87;

    // 0x180c82393: xor r10, rsi
    r10 = t88;

    // 0x180c82396: imul r10, rdx
    r10 = t89;

    // 0x180c8239a: imul r8, r11
    r8 = t90;

    // 0x180c823b2: sub r9, r8
    r9 = t91;

    // 0x180c823b9: xor r10, rax
    r10 = t92;

    // 0x180c823c9: sete bl
    rbx = t93;

    // 0x180c823d9: mov rsi, r14
    rsi = v3070;

    // 0x180c823dc: xor rsi, rdx
    rsi = t94;

    // 0x180c823df: imul rsi, rdx
    rsi = t95;

    // 0x180c823e3: mov rcx, rsi
    rcx = v4683;

    // 0x180c823e6: shr rcx, 0x3c
    rcx = t96;

    // 0x180c823ea: mov r10, rsi
    r10 = v4683;

    // 0x180c823ed: shr r10, 0x20
    r10 = t97;

    // 0x180c823f1: shr r10, cl
    r10 = t98;

    // 0x180c82403: xor r10, rsi
    r10 = t99;

    // 0x180c82406: imul r10, rdx
    r10 = t100;

    // 0x180c8240a: xor r10, rax
    r10 = t101;

    // 0x180c8241a: sete r11b
    r11 = t102;

    // 0x180c8242c: mov rsi, r14
    rsi = v3070;

    // 0x180c8242f: xor rsi, rdx
    rsi = t103;

    // 0x180c82432: imul rsi, rdx
    rsi = t104;

    // 0x180c82436: mov rcx, rsi
    rcx = v4778;

    // 0x180c82439: shr rcx, 0x3c
    rcx = t105;

    // 0x180c8243d: mov r10, rsi
    r10 = v4778;

    // 0x180c82440: shr r10, 0x20
    r10 = t106;

    // 0x180c82444: shr r10, cl
    r10 = t107;

    // 0x180c82455: xor r10, rsi
    r10 = t108;

    // 0x180c82458: imul r10, rdx
    r10 = t109;

    // 0x180c8245c: xor r10, rax
    r10 = t110;

    // 0x180c8246c: sete r10b
    r10 = t111;

    // 0x180c8247e: xor r14, rdx
    r14 = t112;

    // 0x180c82481: imul r14, rdx
    r14 = t113;

    // 0x180c82485: mov rcx, r14
    rcx = v4859;

    // 0x180c82488: shr rcx, 0x3c
    rcx = t114;

    // 0x180c8248c: mov rdi, r14
    rdi = v4859;

    // 0x180c8248f: shr rdi, 0x20
    rdi = t115;

    // 0x180c82493: shr rdi, cl
    rdi = t116;

    // 0x180c824a0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3242;

    // 0x180c824a4: mov r15, qword ptr [rbp - 0x30]
    r15 = v3671;

    // 0x180c824ac: xor rdi, r14
    rdi = t117;

    // 0x180c824af: imul rdi, rdx
    rdi = t118;

    // 0x180c824b3: xor rdi, rax
    rdi = t119;

    // 0x180c824bd: add r9, r8
    r9 = v4611;

    // 0x180c824c0: mov rax, rdi
    rax = v4916;

    // 0x180c824c3: sub rax, r9
    rax = t120;

    // 0x180c824d0: mov r13, qword ptr [rbp - 0x68]
    r13 = v3152;

    // 0x180c824d4: mov rdi, r13
    rdi = v4954;

    // 0x180c824de: mov rcx, rdi
    rcx = v4965;

    // 0x180c824e5: mov rdx, rdi
    rdx = v4965;

    // 0x180c824f9: add r14, rax
    r14 = t121;

    // 0x180c8250d: mov rsi, r13
    rsi = v4954;

    // 0x180c82517: mov rcx, rsi
    rcx = v5026;

    // 0x180c8251e: mov rdi, rsi
    rdi = v5026;

    // 0x180c8252f: mov eax, r11d
    rax = t122;

    // 0x180c82532: and al, bl
    rax = t123;

    // 0x180c82534: and al, r10b
    rax = t124;

    // 0x180c82537: movzx eax, al
    rax = t125;

    // 0x180c8253a: mov r8, qword ptr [rbp - 0x70]
    r8 = v2889;

    // 0x180c82569: mov rsi, r13
    rsi = v4954;

    // 0x180c82573: mov rcx, rsi
    rcx = v5145;

    // 0x180c8257a: mov rdi, rsi
    rdi = v5145;

    // 0x180c8258e: mov r10, qword ptr [rbp - 0x10]
    r10 = v3729;

    // 0x180c825c9: mov rsi, r13
    rsi = v4954;

    // 0x180c825d3: mov rcx, rsi
    rcx = v5244;

    // 0x180c825da: mov rdi, rsi
    rdi = v5244;

    // 0x180c825ee: mov r11, qword ptr [rbp - 0x28]
    r11 = v3797;

    // 0x180c8262d: mov rdi, r13
    rdi = v4954;

    // 0x180c82637: mov rcx, rdi
    rcx = v5357;

    // 0x180c8263e: mov r8, rdi
    r8 = v5357;

    // 0x180c82659: add r14, r9
    r14 = v4934;

    // 0x180c8265c: mov rcx, r8
    rcx = v5397;

    // 0x180c8265f: sub rcx, r14
    rcx = t126;

    // 0x180c82662: mov r15, r14
    r15 = v5415;

    // 0x180c82673: add r13, rcx
    r13 = t127;

    // 0x180c8268f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2846;

    // 0x180c826a6: mov rax, qword ptr [rbp - 0x50]
    rax = v3165;

    // 0x180c826aa: mov rsi, rax
    rsi = v5505;

    // 0x180c826b4: mov rcx, rsi
    rcx = v5516;

    // 0x180c826bb: mov rdi, rsi
    rdi = v5516;

    // 0x180c826cf: mov r9, rax
    r9 = v5505;

    // 0x180c826d9: mov rcx, r9
    rcx = v5556;

    // 0x180c826e0: mov r10, r9
    r10 = v5556;

    // 0x180c82701: lea rsi, [r15 + r13]
    rsi = v5433;

    // 0x180c8270f: sub r11, rsi
    r11 = t128;

    // 0x180c82745: mov r9, rax
    r9 = v5505;

    // 0x180c8274f: mov rcx, r9
    rcx = v5696;

    // 0x180c82756: mov r10, r9
    r10 = v5696;

    // 0x180c82792: mov r9, rax
    r9 = v5505;

    // 0x180c8279c: mov rcx, r9
    rcx = v5782;

    // 0x180c827a3: mov r10, r9
    r10 = v5782;

    // 0x180c827b7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3868;

    // 0x180c827bb: mov r12, qword ptr [rbp - 0x60]
    r12 = v3932;

    // 0x180c827f8: mov r10, rax
    r10 = v5505;

    // 0x180c82802: mov rcx, r10
    rcx = v5899;

    // 0x180c82809: mov rbx, r10
    rbx = v5899;

    // 0x180c82821: mov rcx, rbx
    rcx = v5939;

    // 0x180c82824: sub rcx, qword ptr [rbp - 0x10]
    rcx = t129;

    // 0x180c82828: sub rcx, r13
    rcx = v5959;

    // 0x180c8282b: sub rcx, r11
    rcx = v5967;

    // 0x180c82838: add rbx, rcx
    rbx = t130;

    // 0x180c82845: mov r10, rax
    r10 = v5505;

    // 0x180c8284f: mov rcx, r10
    rcx = v6004;

    // 0x180c82856: mov rdi, r10
    rdi = v6004;

    // 0x180c8286a: mov r15, rax
    r15 = v5505;

    // 0x180c82874: mov rcx, r15
    rcx = v6044;

    // 0x180c8287b: mov r12, r15
    r12 = v6044;

    // 0x180c828c6: mov r9, rax
    r9 = v5505;

    // 0x180c828d0: mov rcx, r9
    rcx = v6163;

    // 0x180c828d7: mov r10, r9
    r10 = v6163;

    // 0x180c828ff: mov r14, r8
    r14 = v6227;

    // 0x180c82913: mov r9, rax
    r9 = v5505;

    // 0x180c8291d: mov rcx, r9
    rcx = v6253;

    // 0x180c82924: mov r10, r9
    r10 = v6253;

    // 0x180c8296e: mov rcx, rax
    rcx = v6353;

    // 0x180c82975: mov r14, rax
    r14 = v6353;

    // 0x180c82978: mov r10, rax
    r10 = v6353;

    // 0x180c8298c: mov rax, qword ptr [rbp - 0x58]
    rax = v4031;

    // 0x180c829a4: mov rcx, r14
    rcx = v6405;

    // 0x180c829a7: sub rcx, qword ptr [rbp - 0x10]
    rcx = t131;

    // 0x180c829ab: sub rcx, r13
    rcx = v6425;

    // 0x180c829ae: sub rcx, r11
    rcx = v6433;

    // 0x180c829b1: sub rcx, rbx
    rcx = v6441;

    // 0x180c829be: add rdx, rcx
    rdx = t132;

    // 0x180c829c1: add rsi, qword ptr [rbp - 0xd8]
    rsi = t133;

    // 0x180c829c8: add rsi, r11
    rsi = v6467;

    // 0x180c829cb: add rsi, rbx
    rsi = v6475;

    // 0x180c829d8: add rax, rsi
    rax = t134;

    // 0x180c829e6: mov r8, rcx
    r8 = v6503;

    // 0x180c829f0: add rax, rdx
    rax = v6493;

    // 0x180c829f7: mov rax, qword ptr [rbp - 0x38]
    rax = v2846;

    // 0x180c829fd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3152;

    // 0x180c82a03: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3100;

    // 0x180c82a0a: and ecx, esi
    rcx = t135;

    // 0x180c82a12: lea eax, [rax + rcx*2]
    rax = t136;

    // 0x180c82a15: lea ecx, [rdx + rsi]
    rcx = t137;

    // 0x180c82a18: mov r12d, ecx
    r12 = t137;

    // 0x180c82a1b: sub ecx, eax
    rcx = t138;

    // 0x180c82a1d: mov r14, rcx
    r14 = v6582;

    // 0x180c82a20: mov r11, rdx
    r11 = v6550;

    // 0x180c82a23: mov rdi, rdx
    rdi = v6550;

    // 0x180c82a2a: mov rax, rsi
    rax = v6554;

    // 0x180c82a2d: mov r9, rsi
    r9 = v6554;

    // 0x180c82a30: shr rax, 0x1b
    rax = t139;

    // 0x180c82a34: and r11d, eax
    r11 = t140;

    // 0x180c82a37: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4617;

    // 0x180c82a3b: mov rax, rsi
    rax = v6622;

    // 0x180c82a3e: or rax, qword ptr [rbp - 0xb8]
    rax = v5635;

    // 0x180c82a45: mov r13, qword ptr [rbp - 0x28]
    r13 = v5458;

    // 0x180c82a49: or r13, qword ptr [rbp - 0x30]
    r13 = v5089;

    // 0x180c82a4d: or rax, r13
    rax = v6635;

    // 0x180c82a54: mov rcx, r8
    rcx = v6514;

    // 0x180c82a57: or rcx, qword ptr [rbp - 0x20]
    rcx = v6097;

    // 0x180c82a5b: or rcx, rax
    rcx = v6642;

    // 0x180c82a62: mov rax, qword ptr [rbp - 0x88]
    rax = v2975;

    // 0x180c82a6d: add rax, qword ptr [rbp - 0x40]
    rax = v3242;

    // 0x180c82a78: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3113;

    // 0x180c82a7f: mov rax, qword ptr [rbp - 0x78]
    rax = v2857;

    // 0x180c82a83: sub rcx, rax
    rcx = t141;

    // 0x180c82a90: add rcx, rdx
    rcx = t142;

    // 0x180c82a97: add rax, rcx
    rax = v6714;

    // 0x180c82a9a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3072;

    // 0x180c82a9e: sub rsi, rax
    rsi = t143;

    // 0x180c82aa1: add rsi, rdx
    rsi = t144;

    // 0x180c82aa8: mov rdx, r13
    rdx = v6635;

    // 0x180c82ab6: add rax, rdx
    rax = v6738;

    // 0x180c82ac6: and r12d, esi
    r12 = t145;

    // 0x180c82ac9: and r14d, esi
    r14 = t146;

    // 0x180c82acc: mov rdx, rdi
    rdx = v6594;

    // 0x180c82ad9: mov r8, r9
    r8 = v6605;

    // 0x180c82adc: mov r10, r9
    r10 = v6605;

    // 0x180c82adf: shr r8, 0x1c
    r8 = t147;

    // 0x180c82ae3: add edx, r8d
    rdx = t148;

    // 0x180c82aeb: seta bl
    rbx = t149;

    // 0x180c82af3: seta al
    rax = t150;

    // 0x180c82af6: add edx, ebx
    rdx = t151;

    // 0x180c82af8: mov r9d, edx
    r9 = t151;

    // 0x180c82afb: and r9d, esi
    r9 = t152;

    // 0x180c82afe: sub edx, r11d
    rdx = t153;

    // 0x180c82b01: sub edx, eax
    rdx = t154;

    // 0x180c82b03: and esi, edx
    rsi = t155;

    // 0x180c82b05: shl rdx, 0x1c
    rdx = t156;

    // 0x180c82b09: or r14, rdx
    r14 = t157;

    // 0x180c82b13: mov r14, r10
    r14 = v6858;

    // 0x180c82b16: mov rdx, r10
    rdx = v6858;

    // 0x180c82b19: shr rdx, 0x37
    rdx = t158;

    // 0x180c82b1d: mov r12, rdi
    r12 = v6594;

    // 0x180c82b20: mov r10, rdi
    r10 = v6594;

    // 0x180c82b27: and r10d, edx
    r10 = t159;

    // 0x180c82b2a: shr r14, 0x38
    r14 = t160;

    // 0x180c82b32: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2846;

    // 0x180c82b3f: seta r15b
    r15 = t161;

    // 0x180c82b43: add r8d, ebx
    r8 = t162;

    // 0x180c82b4d: sete r8b
    r8 = t163;

    // 0x180c82b51: and bl, r8b
    rbx = t164;

    // 0x180c82b54: or bl, r15b
    rbx = t165;

    // 0x180c82b5a: mov r9, qword ptr [rbp - 0x110]
    r9 = v2673;

    // 0x180c82b61: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6527;

    // 0x180c82b68: seta sil
    rsi = t166;

    // 0x180c82b6c: mov r8, qword ptr [rbp - 0x88]
    r8 = v6693;

    // 0x180c82b77: add r11d, eax
    r11 = t167;

    // 0x180c82b7a: neg r11d
    r11 = t168;

    // 0x180c82b84: sete r8b
    r8 = t169;

    // 0x180c82b88: and al, r8b
    rax = t170;

    // 0x180c82b8b: or al, sil
    rax = t171;

    // 0x180c82b8e: add al, r10b
    rax = t172;

    // 0x180c82b91: mul dl
    rax = t173;

    // 0x180c82b93: add r12b, r14b
    r12 = t174;

    // 0x180c82b96: add r12b, bl
    r12 = t175;

    // 0x180c82ba3: and rbx, qword ptr [rbp - 0xe0]
    rbx = t176;

    // 0x180c82baa: add r12b, al
    r12 = t177;

    // 0x180c82bad: movzx eax, r12b
    rax = t178;

    // 0x180c82bb1: shl rax, 0x38
    rax = t179;

    // 0x180c82bb5: or rbx, rax
    rbx = t180;

    // 0x180c82bb8: mov rax, rbx
    rax = v7218;

    // 0x180c82bbb: sub rax, qword ptr [rbp - 0x78]
    rax = t181;

    // 0x180c82bc9: add rax, rdx
    rax = t182;

    // 0x180c82bcc: add rcx, qword ptr [rbp - 0x130]
    rcx = v3036;

    // 0x180c82bd3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6756;

    // 0x180c82bd7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6777;

    // 0x180c82bde: sub rsi, rdx
    rsi = v7253;

    // 0x180c82be1: add rcx, rdx
    rcx = v7245;

    // 0x180c82be4: mov rdx, rax
    rdx = v7237;

    // 0x180c82be7: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5635;

    // 0x180c82bf2: sub rsi, rdx
    rsi = v7257;

    // 0x180c82bf5: sub rax, rdx
    rax = v7237;

    // 0x180c82bf8: add rcx, rdx
    rcx = v7265;

    // 0x180c82bfb: mov r15, qword ptr [rbp - 0x20]
    r15 = v6097;

    // 0x180c82c03: sub rax, rsi
    rax = v7289;

    // 0x180c82c06: add rcx, rsi
    rcx = v7297;

    // 0x180c82c09: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6503;

    // 0x180c82c14: add rcx, rax
    rcx = v7319;

    // 0x180c82c25: mov r8, qword ptr [rbp - 0x38]
    r8 = v2846;

    // 0x180c82c2c: add rdx, qword ptr [rbp - 0x118]
    rdx = t183;

    // 0x180c82c3c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3113;

    // 0x180c82c43: mov rsi, rdi
    rsi = v7388;

    // 0x180c82c46: shr rsi, cl
    rsi = t184;

    // 0x180c82c49: sub rdx, rsi
    rdx = t185;

    // 0x180c82c56: add rax, rdx
    rax = t186;

    // 0x180c82c59: mov r10, qword ptr [rbp - 0x18]
    r10 = v4617;

    // 0x180c82c61: add rax, rsi
    rax = v7392;

    // 0x180c82c64: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3085;

    // 0x180c82c6b: sub rsi, rax
    rsi = t187;

    // 0x180c82c6e: mov rcx, r13
    rcx = v6635;

    // 0x180c82c75: mov rdx, rdi
    rdx = v7388;

    // 0x180c82c78: sub rdx, rax
    rdx = t188;

    // 0x180c82c7b: add rax, rcx
    rax = v7423;

    // 0x180c82c7e: sub rdx, rcx
    rdx = v7449;

    // 0x180c82c81: sub rsi, rcx
    rsi = v7433;

    // 0x180c82c84: mov rcx, rdx
    rcx = v7465;

    // 0x180c82c8b: add rax, rcx
    rax = v7457;

    // 0x180c82c8e: sub rsi, rcx
    rsi = v7473;

    // 0x180c82c91: sub rdx, rcx
    rdx = v7465;

    // 0x180c82c98: add rax, rsi
    rax = v7487;

    // 0x180c82c9b: sub rdx, rsi
    rdx = v7503;

    // 0x180c82ca2: add rdx, rax
    rdx = v7515;

    // 0x180c82cac: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3385;

    // 0x180c82cb3: mov rax, qword ptr [rbp - 0xc0]
    rax = v3100;

    // 0x180c82cba: add rdx, rax
    rdx = t189;

    // 0x180c82cbd: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3424;

    // 0x180c82cc4: sub rcx, rax
    rcx = t190;

    // 0x180c82cd6: add rax, rdx
    rax = t191;

    // 0x180c82cd9: add rcx, rax
    rcx = v7582;

    // 0x180c82ce3: or r13, r10
    r13 = v7417;

    // 0x180c82ce6: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3405;

    // 0x180c82cf1: add rdx, r13
    rdx = v7558;

    // 0x180c82cf4: sub rbx, rdx
    rbx = t192;

    // 0x180c82d01: add rbx, rdx
    rbx = t193;

    // 0x180c82d04: sub rcx, r13
    rcx = v7616;

    // 0x180c82d07: add r13, rax
    r13 = v7582;

    // 0x180c82d0a: mov rax, rbx
    rax = v7640;

    // 0x180c82d11: sub rcx, rax
    rcx = v7648;

    // 0x180c82d14: sub rbx, rax
    rbx = v7640;

    // 0x180c82d17: add r13, rax
    r13 = v7656;

    // 0x180c82d1a: mov rax, rcx
    rax = v7670;

    // 0x180c82d21: sub rbx, rax
    rbx = v7678;

    // 0x180c82d24: add r13, rax
    r13 = v7686;

    // 0x180c82d2b: add r13, rbx
    r13 = v7708;

    // 0x180c82d35: mov rax, qword ptr [rbp - 0x160]
    rax = v2996;

    // 0x180c82d3c: mov r10, qword ptr [rbp - 0x50]
    r10 = v6642;

    // 0x180c82d44: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3015;

    // 0x180c82d4b: sub rcx, r10
    rcx = v7747;

    // 0x180c82d4e: sub rax, r10
    rax = v7739;

    // 0x180c82d51: add r10, qword ptr [rbp - 0x40]
    r10 = v3242;

    // 0x180c82d59: sub rax, rcx
    rax = v7757;

    // 0x180c82d5c: add r10, rcx
    r10 = v7773;

    // 0x180c82d63: mov r13, r11
    r13 = v7327;

    // 0x180c82d66: add r10, rax
    r10 = v7793;

    // 0x180c82d69: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3139;

    // 0x180c82d81: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3126;

    // 0x180c82d9b: mov al, byte ptr [rbp - 3]
    rax = t194;

    // 0x180c82d9e: and al, byte ptr [rbp - 2]
    rax = t195;

    // 0x180c82da1: and al, byte ptr [rbp - 4]
    rax = t196;

    // 0x180c82dae: movzx eax, al
    rax = t197;

    // 0x180c82db1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2889;

    // 0x180c82dfc: mov rax, qword ptr [rbp - 0xf8]
    rax = v6227;

    // 0x180c82e14: add rdx, rsi
    rdx = v8001;

    // 0x180c82e17: add rax, qword ptr [rbp - 0xd0]
    rax = v3472;

    // 0x180c82e25: mov r12, r9
    r12 = v7091;

    // 0x180c82e4b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3057;

    // 0x180c82e52: mov rax, r8
    rax = v8079;

    // 0x180c82e58: mov rdx, rax
    rdx = v8083;

    // 0x180c82e5b: mov r10, qword ptr [rbp - 0x128]
    r10 = v4321;

    // 0x180c82e62: sub rdx, r10
    rdx = t198;

    // 0x180c82e65: add rcx, rdx
    rcx = t199;

    // 0x180c82e68: mov r11, qword ptr [rbp - 0x30]
    r11 = v5089;

    // 0x180c82e70: lea rsi, [r10 + rcx]
    rsi = v8093;

    // 0x180c82e74: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5397;

    // 0x180c82e7b: sub rdi, rsi
    rdi = t200;

    // 0x180c82e88: add rdx, rdi
    rdx = t201;

    // 0x180c82e8b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5458;

    // 0x180c82e93: lea rdi, [rsi + r8]
    rdi = t202;

    // 0x180c82e97: mov r9, r8
    r9 = v8079;

    // 0x180c82e9a: add rdi, rdx
    rdi = v8145;

    // 0x180c82ea7: sub r8, rdi
    r8 = t203;

    // 0x180c82eaa: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6405;

    // 0x180c82eae: sub rdi, rsi
    rdi = t204;

    // 0x180c82eb5: sub rdi, rdx
    rdi = v8169;

    // 0x180c82eb8: sub rdi, r8
    rdi = v8181;

    // 0x180c82ec5: add rsi, rdi
    rsi = t205;

    // 0x180c82ec8: mov rdi, r10
    rdi = v8093;

    // 0x180c82ecb: add rdi, r9
    rdi = t206;

    // 0x180c82ece: add rdi, rcx
    rdi = v8209;

    // 0x180c82ed1: add rdi, rdx
    rdi = v8217;

    // 0x180c82ed4: add rdi, r8
    rdi = v8225;

    // 0x180c82ee1: add rcx, rdi
    rcx = t207;

    // 0x180c82ee8: add rcx, rsi
    rcx = v8243;

    // 0x180c82ef3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4916;

    // 0x180c82efa: sub rax, rdx
    rax = t208;

    // 0x180c82f07: add rcx, rax
    rcx = t209;

    // 0x180c82f0a: add rdx, r9
    rdx = t210;

    // 0x180c82f17: add rax, rdx
    rax = t211;

    // 0x180c82f1e: add rax, rcx
    rax = v8304;

    // 0x180c82f5e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4529;

    // 0x180c82f65: imul rdx, rcx
    rdx = t212;

    // 0x180c82f73: add rax, rdx
    rax = t213;

    // 0x180c82f7b: sub rdx, rax
    rdx = v8381;

    // 0x180c82f88: add rsi, rdx
    rsi = t214;

    // 0x180c82f99: imul rcx, rdi
    rcx = t215;

    // 0x180c82f9d: sub rdx, rsi
    rdx = v8399;

    // 0x180c82fa0: add rdi, rdx
    rdi = t216;

    // 0x180c82fa7: sub rdx, rdi
    rdx = v8427;

    // 0x180c82fb4: add r8, rdx
    r8 = t217;

    // 0x180c82fbb: sub rdx, r8
    rdx = v8447;

    // 0x180c82fc8: add r9, rdx
    r9 = t218;

    // 0x180c82fcf: sub rdx, r9
    rdx = v8469;

    // 0x180c82fdc: add r10, rdx
    r10 = t219;

    // 0x180c82fe3: add rcx, qword ptr [rbp - 0x180]
    rcx = t220;

    // 0x180c82fea: add rcx, rax
    rcx = v8513;

    // 0x180c82fed: add rcx, rsi
    rcx = v8521;

    // 0x180c82ff0: add rcx, rdi
    rcx = v8529;

    // 0x180c82ff3: add rcx, r8
    rcx = v8537;

    // 0x180c82ff6: add rcx, r9
    rcx = v8545;

    // 0x180c82ff9: add rcx, r10
    rcx = v8553;

    // 0x180c83006: add rax, rcx
    rax = t221;

    // 0x180c83009: add rax, qword ptr [rbp - 0x10]
    rax = t222;

    // 0x180c83014: pop rbp
    rbp = v2057;

    // 0x1803fcab7: mov rsp, r12
    rsp = v8034;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7108;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7333;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7535;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7590;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7720;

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
    rax = v7799;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18002e1a7: mov rsi, rdx
    rsi = v8629;

    // 0x18002e1aa: shl rsi, 0x3f
    rsi = t223;

    // 0x18002e1ae: or rsi, qword ptr [rsp + 0x130]
    rsi = t224;

    // 0x18002e1b6: mov rax, rcx
    rax = v8627;

    // 0x18002e1c3: mov rdi, rsi
    rdi = v8804;

    // 0x18002e1c6: imul rdi, r10
    rdi = t225;

    // 0x18002e1ca: mov r11, rdi
    r11 = v8817;

    // 0x18002e1cd: shr r11, 0x20
    r11 = t226;

    // 0x18002e1d1: mov rcx, rdi
    rcx = v8817;

    // 0x18002e1d4: shr rcx, 0x3c
    rcx = t227;

    // 0x18002e1d8: shr r11, cl
    r11 = t228;

    // 0x18002e1e5: mov rbx, r9
    rbx = v8641;

    // 0x18002e1f6: mov ebp, r8d
    rbp = 0x0;

    // 0x18002e200: mov dl, byte ptr [rsp + 0x138]
    rdx = t229;

    // 0x18002e207: xor rdi, r11
    rdi = t230;

    // 0x18002e20a: imul rdi, r10
    rdi = t231;

    // 0x18002e20e: xor rdi, rsi
    rdi = t232;

    // 0x18002e219: mov r10, qword ptr [rax + 0x30]
    r10 = v4407;

    // 0x18002e21d: mov r9d, dword ptr [rax + 0x48]
    r9 = 0x0;

    // 0x18002e221: imul r13d, edi, 0xcbd00d83
    r13 = t233;

    // 0x18002e249: xor r13d, 0xf11301e0
    r13 = t234;

    // 0x18002e253: mov r11, qword ptr [rax + 0x18]
    r11 = 0x0;

    // 0x18002e257: movups xmm0, xmmword ptr [rax]
    zmm0 = 0x1801c1fa2;

    // 0x18002e25a: lea r12, [rsp + 0x70]
    r12 = 0x7fff001fef60;

    // 0x18002e29b: imul rax, rdi
    rax = t235;

    // 0x18002e2a9: xor rdx, rsi
    rdx = t236;

    // 0x18002e2ac: xor rdx, rax
    rdx = t237;

    // 0x18002e2b9: imul rax, rdi
    rax = t238;

    // 0x18002e2c4: sub r8, rax
    r8 = t239;

    // 0x18002e2c7: lea r14, [rsp + 0x68]
    r14 = 0x7fff001fef58;

    // 0x18002e2cc: mov rcx, r14
    rcx = v9071;

    // 0x18002e2cf: call r8
    rsp = 0x7fff001feee8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee7f = t247;
    *(uint8_t*)0x7fff001fee7e = t248;
    *(uint8_t*)0x7fff001fee7d = t249;
    *(uint8_t*)0x7fff001fee7c = t250;
    *(uint8_t*)0x7fff001fee7b = t251;
    *(uint8_t*)0x7fff001fee7a = t252;
    *(uint8_t*)0x7fff001fee79 = t253;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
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
    *(uint8_t*)0x7fff001feebf = t261;
    *(uint8_t*)0x7fff001feebe = t262;
    *(uint8_t*)0x7fff001feebd = t263;
    *(uint8_t*)0x7fff001feebc = t264;
    *(uint8_t*)0x7fff001feebb = t265;
    *(uint8_t*)0x7fff001feeba = t266;
    *(uint8_t*)0x7fff001feeb9 = t267;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t268;
    *(uint8_t*)0x7fff001feec6 = t269;
    *(uint8_t*)0x7fff001feec5 = t270;
    *(uint8_t*)0x7fff001feec4 = t271;
    *(uint8_t*)0x7fff001feec3 = t272;
    *(uint8_t*)0x7fff001feec2 = t273;
    *(uint8_t*)0x7fff001feec1 = t274;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t275;
    *(uint8_t*)0x7fff001feee6 = t276;
    *(uint8_t*)0x7fff001feee5 = t277;
    *(uint8_t*)0x7fff001feee4 = t278;
    *(uint8_t*)0x7fff001feee3 = t279;
    *(uint8_t*)0x7fff001feee2 = t280;
    *(uint8_t*)0x7fff001feee1 = t281;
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
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t282;
    *(uint8_t*)0x7fff001feefe = t283;
    *(uint8_t*)0x7fff001feefd = t284;
    *(uint8_t*)0x7fff001feefc = t285;
    *(uint8_t*)0x7fff001feefb = t286;
    *(uint8_t*)0x7fff001feefa = t287;
    *(uint8_t*)0x7fff001feef9 = t288;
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
    *(uint8_t*)0x7fff001fef0f = t289;
    *(uint8_t*)0x7fff001fef0e = t290;
    *(uint8_t*)0x7fff001fef0d = t291;
    *(uint8_t*)0x7fff001fef0c = t292;
    *(uint8_t*)0x7fff001fef0b = t293;
    *(uint8_t*)0x7fff001fef0a = t294;
    *(uint8_t*)0x7fff001fef09 = t295;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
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
    *(uint8_t*)0x7fff001fef37 = t296;
    *(uint8_t*)0x7fff001fef36 = t297;
    *(uint8_t*)0x7fff001fef35 = t298;
    *(uint8_t*)0x7fff001fef34 = t299;
    *(uint8_t*)0x7fff001fef33 = t300;
    *(uint8_t*)0x7fff001fef32 = t301;
    *(uint8_t*)0x7fff001fef31 = t302;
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
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t310;
    *(uint8_t*)0x7fff001fef7e = t311;
    *(uint8_t*)0x7fff001fef7d = t312;
    *(uint8_t*)0x7fff001fef7c = t313;
    *(uint8_t*)0x7fff001fef7b = t314;
    *(uint8_t*)0x7fff001fef7a = t315;
    *(uint8_t*)0x7fff001fef79 = t316;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t317;
    *(uint8_t*)0x7fff001fefbe = t318;
    *(uint8_t*)0x7fff001fefbd = t319;
    *(uint8_t*)0x7fff001fefbc = t320;
    *(uint8_t*)0x7fff001fefbb = t321;
    *(uint8_t*)0x7fff001fefba = t322;
    *(uint8_t*)0x7fff001fefb9 = t323;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fc8ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180027658: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180027666: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180027678: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18002768a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18002769f: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180c81d7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c81d8c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v2831;

    // 0x180c81db4: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t324;
    *(uint8_t*)0x7fff001fedbe = t325;
    *(uint8_t*)0x7fff001fedbd = t326;
    *(uint8_t*)0x7fff001fedbc = t327;
    *(uint8_t*)0x7fff001fedbb = t328;
    *(uint8_t*)0x7fff001fedba = t329;
    *(uint8_t*)0x7fff001fedb9 = t330;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x180c81dc4: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd999cea3eaae3622;

    // 0x180c81e30: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t331;
    *(uint8_t*)0x7fff001fedae = t332;
    *(uint8_t*)0x7fff001fedad = t333;
    *(uint8_t*)0x7fff001fedac = t334;
    *(uint8_t*)0x7fff001fedab = t335;
    *(uint8_t*)0x7fff001fedaa = t336;
    *(uint8_t*)0x7fff001feda9 = t337;
    *(uint64_t*)0x7fff001feda8 = v2975;

    // 0x180c81e42: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2996;

    // 0x180c81e51: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0xf6;
    *(uint8_t*)0x7fff001fecce = 0x2b;
    *(uint8_t*)0x7fff001feccd = 0xc3;
    *(uint8_t*)0x7fff001feccc = 0xd;
    *(uint8_t*)0x7fff001feccb = 0x4e;
    *(uint8_t*)0x7fff001fecca = 0x17;
    *(uint8_t*)0x7fff001fecc9 = 0xa8;
    *(uint64_t*)0x7fff001fecc8 = v3015;

    // 0x180c81e68: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t338;
    *(uint8_t*)0x7fff001fed06 = t339;
    *(uint8_t*)0x7fff001fed05 = t340;
    *(uint8_t*)0x7fff001fed04 = t341;
    *(uint8_t*)0x7fff001fed03 = t342;
    *(uint8_t*)0x7fff001fed02 = t343;
    *(uint8_t*)0x7fff001fed01 = t344;
    *(uint64_t*)0x7fff001fed00 = v3036;

    // 0x180c81e73: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0xcd;
    *(uint8_t*)0x7fff001fed5d = 0x3d;
    *(uint8_t*)0x7fff001fed5c = 0x63;
    *(uint8_t*)0x7fff001fed5b = 0x2b;
    *(uint8_t*)0x7fff001fed5a = 0xf7;
    *(uint8_t*)0x7fff001fed59 = 0xa5;
    *(uint64_t*)0x7fff001fed58 = v3057;

    // 0x180c81e84: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t345;
    *(uint8_t*)0x7fff001fedb6 = t346;
    *(uint8_t*)0x7fff001fedb5 = t347;
    *(uint8_t*)0x7fff001fedb4 = t348;
    *(uint8_t*)0x7fff001fedb3 = t349;
    *(uint8_t*)0x7fff001fedb2 = t350;
    *(uint8_t*)0x7fff001fedb1 = t351;
    *(uint64_t*)0x7fff001fedb0 = v3072;

    // 0x180c81e90: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t352;
    *(uint8_t*)0x7fff001fece6 = t353;
    *(uint8_t*)0x7fff001fece5 = t354;
    *(uint8_t*)0x7fff001fece4 = t355;
    *(uint8_t*)0x7fff001fece3 = t356;
    *(uint8_t*)0x7fff001fece2 = t357;
    *(uint8_t*)0x7fff001fece1 = t358;
    *(uint64_t*)0x7fff001fece0 = v3085;

    // 0x180c81ea7: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v3100;

    // 0x180c81eb6: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t366;
    *(uint8_t*)0x7fff001feda6 = t367;
    *(uint8_t*)0x7fff001feda5 = t368;
    *(uint8_t*)0x7fff001feda4 = t369;
    *(uint8_t*)0x7fff001feda3 = t370;
    *(uint8_t*)0x7fff001feda2 = t371;
    *(uint8_t*)0x7fff001feda1 = t372;
    *(uint64_t*)0x7fff001feda0 = v3113;

    // 0x180c81ec5: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3126;

    // 0x180c81ed4: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3139;

    // 0x180c81ee3: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xe4;
    *(uint8_t*)0x7fff001fedce = 0xaa;
    *(uint8_t*)0x7fff001fedcd = 0x1a;
    *(uint8_t*)0x7fff001fedcc = 0xd9;
    *(uint8_t*)0x7fff001fedcb = 0x90;
    *(uint8_t*)0x7fff001fedca = 0x70;
    *(uint8_t*)0x7fff001fedc9 = 0x44;
    *(uint64_t*)0x7fff001fedc8 = v3152;

    // 0x180c81eef: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3165;

    // 0x180c81efb: mov qword ptr [rax + r15], rdi
    *(uint8_t*)0x357 = 0x0;
    *(uint8_t*)0x356 = 0x0;
    *(uint8_t*)0x355 = 0x0;
    *(uint8_t*)0x354 = 0x1;
    *(uint8_t*)0x353 = 0x80;
    *(uint8_t*)0x352 = 0x1c;
    *(uint8_t*)0x351 = 0x1f;
    *(uint64_t*)0x350 = v2946;

    // 0x180c81f36: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3242;

    // 0x180c81f44: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x37b = 0x0;
    *(uint8_t*)0x37a = 0x0;
    *(uint8_t*)0x379 = 0x0;
    *(uint8_t*)0x378 = 0x0;
    *(uint8_t*)0x377 = 0x0;
    *(uint8_t*)0x376 = 0x0;
    *(uint8_t*)0x375 = 0x0;
    *(uint64_t*)0x374 = v3242;

    // 0x180c81f9c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t373;
    *(uint8_t*)0x7fff001fee1e = t374;
    *(uint8_t*)0x7fff001fee1d = t375;
    *(uint8_t*)0x7fff001fee1c = t376;
    *(uint8_t*)0x7fff001fee1b = t377;
    *(uint8_t*)0x7fff001fee1a = t378;
    *(uint8_t*)0x7fff001fee19 = t379;
    *(uint64_t*)0x7fff001fee18 = v3364;

    // 0x180c81fad: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x25;
    *(uint8_t*)0x7fff001fecfe = 0x23;
    *(uint8_t*)0x7fff001fecfd = 0x5a;
    *(uint8_t*)0x7fff001fecfc = 0x41;
    *(uint8_t*)0x7fff001fecfb = 0x5;
    *(uint8_t*)0x7fff001fecfa = 0x36;
    *(uint8_t*)0x7fff001fecf9 = 0x4e;
    *(uint64_t*)0x7fff001fecf8 = v3385;

    // 0x180c81fc1: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xe5;
    *(uint64_t*)0x7fff001fece8 = v3405;

    // 0x180c81fcb: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = t380;
    *(uint8_t*)0x7fff001fecf6 = t381;
    *(uint8_t*)0x7fff001fecf5 = t382;
    *(uint8_t*)0x7fff001fecf4 = t383;
    *(uint8_t*)0x7fff001fecf3 = t384;
    *(uint8_t*)0x7fff001fecf2 = t385;
    *(uint8_t*)0x7fff001fecf1 = t386;
    *(uint64_t*)0x7fff001fecf0 = v3424;

    // 0x180c81fdf: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x8;
    *(uint8_t*)0x7fff001fecde = 0xa8;
    *(uint8_t*)0x7fff001fecdd = 0xf;
    *(uint8_t*)0x7fff001fecdc = 0x82;
    *(uint8_t*)0x7fff001fecdb = 0xed;
    *(uint8_t*)0x7fff001fecda = 0xa3;
    *(uint8_t*)0x7fff001fecd9 = 0xbd;
    *(uint64_t*)0x7fff001fecd8 = v3445;

    // 0x180c81ff5: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3472;

    // 0x180c82000: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3491;

    // 0x180c82007: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x180c8205f: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t387;
    *(uint8_t*)0x7fff001fed1e = t388;
    *(uint8_t*)0x7fff001fed1d = t389;
    *(uint8_t*)0x7fff001fed1c = t390;
    *(uint8_t*)0x7fff001fed1b = t391;
    *(uint8_t*)0x7fff001fed1a = t392;
    *(uint8_t*)0x7fff001fed19 = t393;
    *(uint64_t*)0x7fff001fed18 = v2844;

    // 0x180c82093: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t394;
    *(uint8_t*)0x7fff001fee06 = t395;
    *(uint8_t*)0x7fff001fee05 = t396;
    *(uint8_t*)0x7fff001fee04 = t397;
    *(uint8_t*)0x7fff001fee03 = t398;
    *(uint8_t*)0x7fff001fee02 = t399;
    *(uint8_t*)0x7fff001fee01 = t400;
    *(uint64_t*)0x7fff001fee00 = v3671;

    // 0x180c820be: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v3729;

    // 0x180c820ef: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3797;

    // 0x180c82117: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2889;

    // 0x180c82121: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3868;

    // 0x180c82163: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t408;
    *(uint8_t*)0x7fff001fedd6 = t409;
    *(uint8_t*)0x7fff001fedd5 = t410;
    *(uint8_t*)0x7fff001fedd4 = t411;
    *(uint8_t*)0x7fff001fedd3 = t412;
    *(uint8_t*)0x7fff001fedd2 = t413;
    *(uint8_t*)0x7fff001fedd1 = t414;
    *(uint64_t*)0x7fff001fedd0 = v3932;

    // 0x180c821b6: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4031;

    // 0x180c8228c: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x26;
    *(uint8_t*)0x7fff001fedfe = 0x5e;
    *(uint8_t*)0x7fff001fedfd = 0x38;
    *(uint8_t*)0x7fff001fedfc = 0x96;
    *(uint8_t*)0x7fff001fedfb = 0x18;
    *(uint8_t*)0x7fff001fedfa = 0xc1;
    *(uint8_t*)0x7fff001fedf9 = 0xf4;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x180c8229c: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t415;
    *(uint8_t*)0x7fff001fed0e = t416;
    *(uint8_t*)0x7fff001fed0d = t417;
    *(uint8_t*)0x7fff001fed0c = t418;
    *(uint8_t*)0x7fff001fed0b = t419;
    *(uint8_t*)0x7fff001fed0a = t420;
    *(uint8_t*)0x7fff001fed09 = t421;
    *(uint64_t*)0x7fff001fed08 = v4321;

    // 0x180c822ec: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x387 = 0x0;
    *(uint8_t*)0x386 = 0x0;
    *(uint8_t*)0x385 = 0x0;
    *(uint8_t*)0x384 = 0x0;
    *(uint8_t*)0x383 = 0x0;
    *(uint8_t*)0x382 = 0x0;
    *(uint8_t*)0x381 = 0x0;
    *(uint64_t*)0x380 = v4407;

    // 0x180c82306: cmp r10, rax
    *(bytes<0>*)<sym> = t422;

    // 0x180c82355: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x360 = 0x0;
    *(uint8_t*)0x35f = 0x0;
    *(uint8_t*)0x35e = 0x0;
    *(uint8_t*)0x35d = 0x0;
    *(uint8_t*)0x35c = 0x0;
    *(uint8_t*)0x35b = 0x0;
    *(uint8_t*)0x35a = 0x0;
    *(uint8_t*)0x359 = 0x0;
    *(uint128_t*)0x358 = 0x0;

    // 0x180c8235a: and r10d, esi
    *(bytes<0>*)<sym> = t423;

    // 0x180c82360: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t424;
    *(uint8_t*)0x7fff001fed16 = t425;
    *(uint8_t*)0x7fff001fed15 = t426;
    *(uint8_t*)0x7fff001fed14 = t427;
    *(uint8_t*)0x7fff001fed13 = t428;
    *(uint8_t*)0x7fff001fed12 = t429;
    *(uint8_t*)0x7fff001fed11 = t430;
    *(uint64_t*)0x7fff001fed10 = v4529;

    // 0x180c823a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4617;

    // 0x180c823c6: cmp r10, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x180c823cc: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t432;
    *(uint8_t*)0x7fff001fee2c = t432;

    // 0x180c823fe: movups xmmword ptr [rcx + r12], xmm0
    *(uint8_t*)0x370 = 0x0;
    *(uint8_t*)0x36f = 0x0;
    *(uint8_t*)0x36e = 0x0;
    *(uint8_t*)0x36d = 0x0;
    *(uint8_t*)0x36c = 0x0;
    *(uint8_t*)0x36b = 0x0;
    *(uint8_t*)0x36a = 0x0;
    *(uint8_t*)0x369 = 0x0;
    *(uint8_t*)0x368 = 0x0;
    *(uint8_t*)0x367 = 0x0;
    *(uint8_t*)0x366 = 0x0;
    *(uint8_t*)0x365 = 0x0;
    *(uint8_t*)0x364 = 0x0;
    *(uint8_t*)0x363 = 0x0;
    *(uint8_t*)0x362 = 0x0;
    *(uint128_t*)0x361 = 0x0;

    // 0x180c82417: cmp r10, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x180c8241e: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t434;
    *(uint8_t*)0x7fff001fee2d = t434;

    // 0x180c82451: mov dword ptr [rcx + r13], edi
    *(uint8_t*)0x38b = 0x0;
    *(uint8_t*)0x38a = 0x0;
    *(uint8_t*)0x389 = 0x0;
    *(uint8_t*)0x388 = 0x1;
    *(uint32_t*)0x388 = 0x1;

    // 0x180c82469: cmp r10, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x180c82470: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t436;
    *(uint8_t*)0x7fff001fee2e = t436;

    // 0x180c824a8: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x397 = 0x0;
    *(uint8_t*)0x396 = 0x0;
    *(uint8_t*)0x395 = 0x0;
    *(uint8_t*)0x394 = 0x0;
    *(uint8_t*)0x393 = 0x0;
    *(uint8_t*)0x392 = 0x0;
    *(uint8_t*)0x391 = 0x0;
    *(uint64_t*)0x390 = v4890;

    // 0x180c824b6: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
    *(uint64_t*)0x7fff001fed28 = v4916;

    // 0x180c8252f: mov eax, r11d
    *(bytes<0>*)<sym> = t444;

    // 0x180c82537: movzx eax, al
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x180c82541: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5089;

    // 0x180c82556: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3ded60e18d564dcf;

    // 0x180c8255c: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c82596: mov dword ptr [rcx + r10], r15d
    *(uint8_t*)0x39b = 0x0;
    *(uint8_t*)0x39a = 0x0;
    *(uint8_t*)0x399 = 0x0;
    *(uint8_t*)0x398 = 0x0;
    *(uint32_t*)0x398 = 0x0;

    // 0x180c825b0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x67f9a3a5c9446931;

    // 0x180c825b9: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180c825f2: mov dword ptr [rcx + r11], r15d
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x0;

    // 0x180c82614: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf019afb6059340ec;

    // 0x180c8261d: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180c82652: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xfb;
    *(uint8_t*)0x7fff001fed36 = 0xa1;
    *(uint8_t*)0x7fff001fed35 = 0xda;
    *(uint8_t*)0x7fff001fed34 = 0xc9;
    *(uint8_t*)0x7fff001fed33 = 0x98;
    *(uint8_t*)0x7fff001fed32 = 0x33;
    *(uint8_t*)0x7fff001fed31 = 0xb4;
    *(uint64_t*)0x7fff001fed30 = v5397;

    // 0x180c82665: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t447;
    *(uint8_t*)0x7fff001fee26 = t448;
    *(uint8_t*)0x7fff001fee25 = t449;
    *(uint8_t*)0x7fff001fee24 = t450;
    *(uint8_t*)0x7fff001fee23 = t451;
    *(uint8_t*)0x7fff001fee22 = t452;
    *(uint8_t*)0x7fff001fee21 = t453;
    *(uint64_t*)0x7fff001fee20 = v5415;

    // 0x180c8267b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5458;

    // 0x180c82693: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8d0d8fb416bc286e;

    // 0x180c826fa: mov dword ptr [rbp - 8], r14d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180c82715: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5635;

    // 0x180c8272f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe723e3b62d755224;

    // 0x180c82735: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180c82777: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f726fec34039e94;

    // 0x180c82781: mov dword ptr [rbp - 0xa0], r8d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180c827bf: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001ff027 = t454;
    *(uint8_t*)0x7fff001ff026 = t455;
    *(uint8_t*)0x7fff001ff025 = t456;
    *(uint8_t*)0x7fff001ff024 = t457;
    *(uint8_t*)0x7fff001ff023 = t458;
    *(uint8_t*)0x7fff001ff022 = t459;
    *(uint8_t*)0x7fff001ff021 = t460;
    *(uint64_t*)0x7fff001ff020 = v5815;

    // 0x180c827e2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd3a2547ae121f0bb;

    // 0x180c827e8: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180c8281d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xe6;
    *(uint8_t*)0x7fff001fedd6 = 0x15;
    *(uint8_t*)0x7fff001fedd5 = 0x34;
    *(uint8_t*)0x7fff001fedd4 = 0xf5;
    *(uint8_t*)0x7fff001fedd3 = 0x10;
    *(uint8_t*)0x7fff001fedd2 = 0x97;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v5939;

    // 0x180c82899: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6097;

    // 0x180c828b0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7daf1fac0c90e8f;

    // 0x180c828b6: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180c828f8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c4c28df33eccfd3;

    // 0x180c82902: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6227;

    // 0x180c8294e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x49075d3ce32d685c;

    // 0x180c82957: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180c82993: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x180c829a0: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x21;
    *(uint8_t*)0x7fff001fedde = 0xcf;
    *(uint8_t*)0x7fff001feddd = 0x1f;
    *(uint8_t*)0x7fff001feddc = 0xbb;
    *(uint8_t*)0x7fff001feddb = 0x43;
    *(uint8_t*)0x7fff001fedda = 0xe8;
    *(uint8_t*)0x7fff001fedd9 = 0x6f;
    *(uint64_t*)0x7fff001fedd8 = v6405;

    // 0x180c829e9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6503;

    // 0x180c829f3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
    *(uint64_t*)0x7fff001fee20 = v6527;

    // 0x180c82a0a: and ecx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x180c82a12: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t469;

    // 0x180c82a15: lea ecx, [rdx + rsi]
    *(bytes<0>*)<sym> = t470;

    // 0x180c82a1b: sub ecx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x180c82a34: and r11d, eax
    *(bytes<0>*)<sym> = t472;

    // 0x180c82a50: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6642;

    // 0x180c82a5e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6669;

    // 0x180c82a71: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6693;

    // 0x180c82aa4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t473;
    *(uint8_t*)0x7fff001fedb6 = t474;
    *(uint8_t*)0x7fff001fedb5 = t475;
    *(uint8_t*)0x7fff001fedb4 = t476;
    *(uint8_t*)0x7fff001fedb3 = t477;
    *(uint8_t*)0x7fff001fedb2 = t478;
    *(uint8_t*)0x7fff001fedb1 = t479;
    *(uint64_t*)0x7fff001fedb0 = v6756;

    // 0x180c82aaf: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6777;

    // 0x180c82ab9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t480;
    *(uint8_t*)0x7fff001fedbe = t481;
    *(uint8_t*)0x7fff001fedbd = t482;
    *(uint8_t*)0x7fff001fedbc = t483;
    *(uint8_t*)0x7fff001fedbb = t484;
    *(uint8_t*)0x7fff001fedba = t485;
    *(uint8_t*)0x7fff001fedb9 = t486;
    *(uint64_t*)0x7fff001fedb8 = v6792;

    // 0x180c82ac6: and r12d, esi
    *(bytes<0>*)<sym> = t487;

    // 0x180c82ac9: and r14d, esi
    *(bytes<0>*)<sym> = t488;

    // 0x180c82ae3: add edx, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x180c82ae8: cmp eax, r12d
    *(bytes<0>*)<sym> = t490;

    // 0x180c82af0: cmp r14d, r12d
    *(bytes<0>*)<sym> = t491;

    // 0x180c82af6: add edx, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x180c82afb: and r9d, esi
    *(bytes<0>*)<sym> = t493;

    // 0x180c82afe: sub edx, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x180c82b01: sub edx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x180c82b03: and esi, edx
    *(bytes<0>*)<sym> = t496;

    // 0x180c82b0c: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t497;
    *(uint8_t*)0x7fff001fed56 = t498;
    *(uint8_t*)0x7fff001fed55 = t499;
    *(uint8_t*)0x7fff001fed54 = t500;
    *(uint8_t*)0x7fff001fed53 = t501;
    *(uint8_t*)0x7fff001fed52 = t502;
    *(uint8_t*)0x7fff001fed51 = t503;
    *(uint64_t*)0x7fff001fed50 = v6962;

    // 0x180c82b27: and r10d, edx
    *(bytes<0>*)<sym> = t504;

    // 0x180c82b3c: cmp r15d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x180c82b43: add r8d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x180c82b46: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t507;

    // 0x180c82b57: cmp esi, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x180c82b65: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t509;
    *(uint8_t*)0x7fff001fee46 = t510;
    *(uint8_t*)0x7fff001fee45 = t511;
    *(uint8_t*)0x7fff001fee44 = t512;
    *(uint8_t*)0x7fff001fee43 = t513;
    *(uint8_t*)0x7fff001fee42 = t514;
    *(uint8_t*)0x7fff001fee41 = t515;
    *(uint64_t*)0x7fff001fee40 = v7093;

    // 0x180c82b73: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7108;

    // 0x180c82b77: add r11d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x180c82b7a: neg r11d
    *(bytes<0>*)<sym> = t517;

    // 0x180c82b7d: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t518;

    // 0x180c82bad: movzx eax, r12b
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x180c82c17: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t521;
    *(uint8_t*)0x7fff001feebe = t522;
    *(uint8_t*)0x7fff001feebd = t523;
    *(uint8_t*)0x7fff001feebc = t524;
    *(uint8_t*)0x7fff001feebb = t525;
    *(uint8_t*)0x7fff001feeba = t526;
    *(uint8_t*)0x7fff001feeb9 = t527;
    *(uint64_t*)0x7fff001feeb8 = v7333;

    // 0x180c82ca5: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t528;
    *(uint8_t*)0x7fff001feec6 = t529;
    *(uint8_t*)0x7fff001feec5 = t530;
    *(uint8_t*)0x7fff001feec4 = t531;
    *(uint8_t*)0x7fff001feec3 = t532;
    *(uint8_t*)0x7fff001feec2 = t533;
    *(uint8_t*)0x7fff001feec1 = t534;
    *(uint64_t*)0x7fff001feec0 = v7535;

    // 0x180c82cdc: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t535;
    *(uint8_t*)0x7fff001fef0e = t536;
    *(uint8_t*)0x7fff001fef0d = t537;
    *(uint8_t*)0x7fff001fef0c = t538;
    *(uint8_t*)0x7fff001fef0b = t539;
    *(uint8_t*)0x7fff001fef0a = t540;
    *(uint8_t*)0x7fff001fef09 = t541;
    *(uint64_t*)0x7fff001fef08 = v7590;

    // 0x180c82d2e: mov qword ptr [r9 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
    *(uint64_t*)0x7fff001fef30 = v7720;

    // 0x180c82dae: movzx eax, al
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x180c82e28: mov qword ptr [r9 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7799;

    // 0x180c82e2f: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8018;

    // 0x180c82e36: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8026;

    // 0x180c82eeb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t551;
    *(uint8_t*)0x7fff001fefde = t552;
    *(uint8_t*)0x7fff001fefdd = t553;
    *(uint8_t*)0x7fff001fefdc = t554;
    *(uint8_t*)0x7fff001fefdb = t555;
    *(uint8_t*)0x7fff001fefda = t556;
    *(uint8_t*)0x7fff001fefd9 = t557;
    *(uint64_t*)0x7fff001fefd8 = v8255;

    // 0x180c82f21: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t558;
    *(uint8_t*)0x7fff001fefe6 = t559;
    *(uint8_t*)0x7fff001fefe5 = t560;
    *(uint8_t*)0x7fff001fefe4 = t561;
    *(uint8_t*)0x7fff001fefe3 = t562;
    *(uint8_t*)0x7fff001fefe2 = t563;
    *(uint8_t*)0x7fff001fefe1 = t564;
    *(uint64_t*)0x7fff001fefe0 = v8316;

    // 0x180c82f33: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8335;

    // 0x180c82f4c: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8358;

    // 0x1803fcaba: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803fcabf;

    // 0x1803fcac7: call 0x18002e194
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1803fcacc;

    // 0x18002e194: push r15
    *(uint8_t*)0x7fff001feff7 = t565;
    *(uint8_t*)0x7fff001feff6 = t566;
    *(uint8_t*)0x7fff001feff5 = t567;
    *(uint8_t*)0x7fff001feff4 = t568;
    *(uint8_t*)0x7fff001feff3 = t569;
    *(uint8_t*)0x7fff001feff2 = t570;
    *(uint8_t*)0x7fff001feff1 = t571;
    *(uint64_t*)0x7fff001feff0 = v8635;

    // 0x18002e196: push r14
    *(uint8_t*)0x7fff001fefef = t572;
    *(uint8_t*)0x7fff001fefee = t573;
    *(uint8_t*)0x7fff001fefed = t574;
    *(uint8_t*)0x7fff001fefec = t575;
    *(uint8_t*)0x7fff001fefeb = t576;
    *(uint8_t*)0x7fff001fefea = t577;
    *(uint8_t*)0x7fff001fefe9 = t578;
    *(uint64_t*)0x7fff001fefe8 = v8639;

    // 0x18002e198: push r13
    *(uint8_t*)0x7fff001fefe7 = t579;
    *(uint8_t*)0x7fff001fefe6 = t580;
    *(uint8_t*)0x7fff001fefe5 = t581;
    *(uint8_t*)0x7fff001fefe4 = t582;
    *(uint8_t*)0x7fff001fefe3 = t583;
    *(uint8_t*)0x7fff001fefe2 = t584;
    *(uint8_t*)0x7fff001fefe1 = t585;
    *(uint64_t*)0x7fff001fefe0 = v8659;

    // 0x18002e19a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8649;

    // 0x18002e19c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t586;
    *(uint8_t*)0x7fff001fefd6 = t587;
    *(uint8_t*)0x7fff001fefd5 = t588;
    *(uint8_t*)0x7fff001fefd4 = t589;
    *(uint8_t*)0x7fff001fefd3 = t590;
    *(uint8_t*)0x7fff001fefd2 = t591;
    *(uint8_t*)0x7fff001fefd1 = t592;
    *(uint64_t*)0x7fff001fefd0 = v8655;

    // 0x18002e19d: push rdi
    *(uint8_t*)0x7fff001fefcf = t593;
    *(uint8_t*)0x7fff001fefce = t594;
    *(uint8_t*)0x7fff001fefcd = t595;
    *(uint8_t*)0x7fff001fefcc = t596;
    *(uint8_t*)0x7fff001fefcb = t597;
    *(uint8_t*)0x7fff001fefca = t598;
    *(uint8_t*)0x7fff001fefc9 = t599;
    *(uint64_t*)0x7fff001fefc8 = v8613;

    // 0x18002e19e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t600;
    *(uint8_t*)0x7fff001fefc6 = t601;
    *(uint8_t*)0x7fff001fefc5 = t602;
    *(uint8_t*)0x7fff001fefc4 = t603;
    *(uint8_t*)0x7fff001fefc3 = t604;
    *(uint8_t*)0x7fff001fefc2 = t605;
    *(uint8_t*)0x7fff001fefc1 = t606;
    *(uint64_t*)0x7fff001fefc0 = v8669;

    // 0x18002e19f: push rbx
    *(uint8_t*)0x7fff001fefbf = t607;
    *(uint8_t*)0x7fff001fefbe = t608;
    *(uint8_t*)0x7fff001fefbd = t609;
    *(uint8_t*)0x7fff001fefbc = t610;
    *(uint8_t*)0x7fff001fefbb = t611;
    *(uint8_t*)0x7fff001fefba = t612;
    *(uint8_t*)0x7fff001fefb9 = t613;
    *(uint64_t*)0x7fff001fefb8 = v8647;

    // 0x18002e1db: cmp qword ptr [rax], 0
    *(bytes<0>*)<sym> = v2946;

    // 0x18002e1e8: test byte ptr [r9 + 0xd0], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18002e221: imul r13d, edi, 0xcbd00d83
    *(bytes<0>*)<sym> = t614;

    // 0x18002e228: test r11, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x18002e244: mov dword ptr [rsp + 0x20], r13d
    *(uint8_t*)0x7fff001fef13 = t615;
    *(uint8_t*)0x7fff001fef12 = t616;
    *(uint8_t*)0x7fff001fef11 = t617;
    *(uint32_t*)0x7fff001fef10 = v8897;

    // 0x18002e249: xor r13d, 0xf11301e0
    *(bytes<0>*)<sym> = t618;

    // 0x18002e25f: movaps xmmword ptr [r12], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x1;
    *(uint8_t*)0x7fff001fef63 = 0x80;
    *(uint8_t*)0x7fff001fef62 = 0x1c;
    *(uint8_t*)0x7fff001fef61 = 0x1f;
    *(uint128_t*)0x7fff001fef60 = 0x1801c1fa2;

    // 0x18002e264: mov qword ptr [rsp + 0x28], r14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8925;

    // 0x18002e269: mov qword ptr [r12 + 0x10], r14
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v8925;

    // 0x18002e26e: mov qword ptr [r12 + 0x18], r11
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v8932;

    // 0x18002e278: mov dword ptr [r12 + 0x24], ebp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint32_t*)0x7fff001fef84 = 0x0;

    // 0x18002e27d: mov dword ptr [r12 + 0x28], ecx
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint32_t*)0x7fff001fef88 = 0x0;

    // 0x18002e282: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8893;

    // 0x18002e287: mov dword ptr [r12 + 0x38], r8d
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x1;
    *(uint32_t*)0x7fff001fef98 = 0x1;

    // 0x18002e28c: mov dword ptr [r12 + 0x48], r9d
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint32_t*)0x7fff001fefa8 = 0x0;

    // 0x18002e2cf: call r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x80;
    *(uint8_t*)0x7fff001feeea = 0x2;
    *(uint8_t*)0x7fff001feee9 = 0xe2;
    *(uint64_t*)0x7fff001feee8 = 0x18002e2d2;

    // 0xf6a45016fee533f9: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t619;
    *(uint8_t*)0x745ed6dfc336d792 = t619;

    // 0xf6a45016fee533fb: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t620;
    *(uint8_t*)0x745ed6dfc336d792 = t620;

    // 0xf6a45016fee533fd: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t621;
    *(uint8_t*)0x745ed6dfc336d792 = t621;

    // 0xf6a45016fee533ff: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t622;
    *(uint8_t*)0x745ed6dfc336d792 = t622;

    // 0xf6a45016fee53401: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t623;
    *(uint8_t*)0x745ed6dfc336d792 = t623;

    // 0xf6a45016fee53403: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t624;
    *(uint8_t*)0x745ed6dfc336d792 = t624;

    // 0xf6a45016fee53405: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t625;
    *(uint8_t*)0x745ed6dfc336d792 = t625;

    // 0xf6a45016fee53407: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t626;
    *(uint8_t*)0x745ed6dfc336d792 = t626;

    // 0xf6a45016fee53409: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t627;
    *(uint8_t*)0x745ed6dfc336d792 = t627;

    // 0xf6a45016fee5340b: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t628;
    *(uint8_t*)0x745ed6dfc336d792 = t628;

    // 0xf6a45016fee5340d: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t629;
    *(uint8_t*)0x745ed6dfc336d792 = t629;

    // 0xf6a45016fee5340f: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t630;
    *(uint8_t*)0x745ed6dfc336d792 = t630;

    // 0xf6a45016fee53411: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t631;
    *(uint8_t*)0x745ed6dfc336d792 = t631;

    // 0xf6a45016fee53413: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t632;
    *(uint8_t*)0x745ed6dfc336d792 = t632;

    // 0xf6a45016fee53415: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t633;
    *(uint8_t*)0x745ed6dfc336d792 = t633;

    // 0xf6a45016fee53417: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t634;
    *(uint8_t*)0x745ed6dfc336d792 = t634;

    // 0xf6a45016fee53419: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t635;
    *(uint8_t*)0x745ed6dfc336d792 = t635;

    // 0xf6a45016fee5341b: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t636;
    *(uint8_t*)0x745ed6dfc336d792 = t636;

    // 0xf6a45016fee5341d: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t637;
    *(uint8_t*)0x745ed6dfc336d792 = t637;

    // 0xf6a45016fee5341f: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t638;
    *(uint8_t*)0x745ed6dfc336d792 = t638;

    // 0xf6a45016fee53421: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t639;
    *(uint8_t*)0x745ed6dfc336d792 = t639;

    // 0xf6a45016fee53423: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t640;
    *(uint8_t*)0x745ed6dfc336d792 = t640;

    // 0xf6a45016fee53425: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t641;
    *(uint8_t*)0x745ed6dfc336d792 = t641;

    // 0xf6a45016fee53427: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t642;
    *(uint8_t*)0x745ed6dfc336d792 = t642;

    // 0xf6a45016fee53429: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t643;
    *(uint8_t*)0x745ed6dfc336d792 = t643;

    // 0xf6a45016fee5342b: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t644;
    *(uint8_t*)0x745ed6dfc336d792 = t644;

    // 0xf6a45016fee5342d: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t645;
    *(uint8_t*)0x745ed6dfc336d792 = t645;

    // 0xf6a45016fee5342f: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t646;
    *(uint8_t*)0x745ed6dfc336d792 = t646;

    // 0xf6a45016fee53431: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t647;
    *(uint8_t*)0x745ed6dfc336d792 = t647;

    // 0xf6a45016fee53433: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t648;
    *(uint8_t*)0x745ed6dfc336d792 = t648;

    // 0xf6a45016fee53435: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t649;
    *(uint8_t*)0x745ed6dfc336d792 = t649;

    // 0xf6a45016fee53437: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t650;
    *(uint8_t*)0x745ed6dfc336d792 = t650;

    // 0xf6a45016fee53439: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t651;
    *(uint8_t*)0x745ed6dfc336d792 = t651;

    // 0xf6a45016fee5343b: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t652;
    *(uint8_t*)0x745ed6dfc336d792 = t652;

    // 0xf6a45016fee5343d: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t653;
    *(uint8_t*)0x745ed6dfc336d792 = t653;

    // 0xf6a45016fee5343f: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t654;
    *(uint8_t*)0x745ed6dfc336d792 = t654;

    // 0xf6a45016fee53441: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t655;
    *(uint8_t*)0x745ed6dfc336d792 = t655;

    // 0xf6a45016fee53443: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t656;
    *(uint8_t*)0x745ed6dfc336d792 = t656;

    // 0xf6a45016fee53445: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t657;
    *(uint8_t*)0x745ed6dfc336d792 = t657;

    // 0xf6a45016fee53447: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t658;
    *(uint8_t*)0x745ed6dfc336d792 = t658;

    // 0xf6a45016fee53449: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t659;
    *(uint8_t*)0x745ed6dfc336d792 = t659;

    // 0xf6a45016fee5344b: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t660;
    *(uint8_t*)0x745ed6dfc336d792 = t660;

    // 0xf6a45016fee5344d: add byte ptr [rax], al
    *(uint8_t*)0x745ed6dfc336d792 = t661;
    *(uint8_t*)0x745ed6dfc336d792 = t661;
```
