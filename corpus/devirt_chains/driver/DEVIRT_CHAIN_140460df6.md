# Devirtualized pseudocode — chain driver_140460df6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140460df6` |
| seed | `0xdf28262d9813f7e1` |
| insns_emulated | `3424` |
| expected_insns | `723` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xadde58064a3325a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 721 |
| raw mem_writes | 6205 |
| stmts after lifting | 1786 |
| constant-only writes before fold | 811 |
| constant-only writes after fold  | 811 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 367 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x6041cf61267b226
   rcx = 0x1612a3a537e9ba9c
   rdx = 0xadde58064a33113f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xadde58064a3325a9
```

## CSE common sub-expressions

```
    t1 = (v3590 ^ v3588)
    t2 = (v3592 * v3588)
    t3 = (v3603 >> 0x3c)
    t4 = (v3612 >> 0x20)
    t5 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
    t6 = (v3621 ^ v3599)
    t7 = (v3637 ^ v3635)
    t8 = (v3639 * v3635)
    t9 = (v3650 >> 0x3c)
   t10 = (v3659 >> 0x20)
   t11 = (v3661 >> (zext<64>(extract<7:0>(v3652)) & 0x3f))
   t12 = (v3628 * v3588)
   t13 = (v3668 ^ v3646)
   t14 = (v3679 * v3635)
   t15 = (v3686 ^ v3675)
   t16 = (v3699 ^ v3697)
   t17 = (v3712 * v3697)
   t18 = (v3723 >> 0x3c)
   t19 = (v3732 >> 0x20)
   t20 = (v3734 >> (zext<64>(extract<7:0>(v3725)) & 0x3f))
   t21 = (v3748 ^ v3690)
   t22 = (v3741 ^ v3719)
   t23 = (v3759 * v3697)
   t24 = (v3766 ^ v3675)
   t25 = (v3777 ^ v3770)
   t26 = (v3788 ^ v3786)
   t27 = (v3790 * v3786)
   t28 = (v3801 >> 0x3c)
   t29 = (v3810 >> 0x20)
   t30 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t31 = (v3819 ^ v3797)
   t32 = (v3826 * v3786)
   t33 = (v3833 ^ v3675)
   t34 = (v3844 ^ v3837)
   t35 = concat(0x0, ((v3858 == 1) ? 0x1 : 0x0))
   t36 = (v3879 ^ v3877)
   t37 = (v3881 * v3877)
   t38 = (v3892 >> 0x3c)
   t39 = (v3901 >> 0x20)
   t40 = (v3903 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
   t41 = (v3910 ^ v3888)
   t42 = (v3926 ^ v3924)
   t43 = (v3928 * v3924)
   t44 = (v3939 >> 0x3c)
   t45 = (v3948 >> 0x20)
   t46 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t47 = (v3917 * v3877)
   t48 = (v3957 ^ v3935)
   t49 = (v3968 * v3924)
   t50 = (v3975 ^ v3964)
   t51 = (v3988 ^ v3986)
   t52 = (v3990 * v3986)
   t53 = (v4001 >> 0x3c)
   t54 = (v4010 >> 0x20)
   t55 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t56 = (v4026 ^ v3979)
   t57 = (v4019 ^ v3997)
   t58 = (v4035 * v3986)
   t59 = (v4042 ^ v3964)
   t60 = (v4053 ^ v4046)
   t61 = (v4055 | v4028)
   t62 = (v4071 ^ v4069)
   t63 = (v4073 * v4069)
   t64 = (v4084 >> 0x3c)
   t65 = (v4093 >> 0x20)
   t66 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t67 = (v4102 ^ v4080)
   t68 = (v4109 * v4069)
   t69 = (v4116 ^ v3964)
   t70 = (v4127 ^ v4120)
   t71 = (v4129 | v4062)
   t72 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4167)
   t74 = (v4199 | v4186)
   t75 = (v3853 | v3757)
   t76 = (v4243 | v3779)
   t77 = concat(0x0, ((v4257 == 0) ? 0x1 : 0x0))
   t78 = concat(0x0, (((v4257 == 0) ? 0x1 : 0x0) & 0xae))
   t79 = zext<?>(v4276)
   t80 = (v4277 | v4201)
   t81 = (v4297 * v4279)
   t82 = (v4320 ^ v4318)
   t83 = (v4324 * v4318)
   t84 = (v4335 >> 0x3c)
   t85 = (v4344 >> 0x20)
   t86 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t87 = (v4360 + v4299)
   t88 = (v4353 ^ v4331)
   t89 = (v4370 * v4318)
   t90 = (v4383 ^ v4381)
   t91 = (v4385 * v4381)
   t92 = (v4396 >> 0x3c)
   t93 = (v4405 >> 0x20)
   t94 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
   t95 = (v4414 ^ v4392)
   t96 = (v4421 * v4381)
   t97 = (v4428 ^ v4377)
   t98 = (v4322 ^ v4439)
   t99 = (v4443 * v4439)
  t100 = (v4454 >> 0x3c)
  t101 = (v4463 >> 0x20)
  t102 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
  t103 = (v4479 + v4432)
  t104 = (v4472 ^ v4450)
  t105 = (v4489 * v4439)
  t106 = (v4496 ^ v4377)
  t107 = (v4509 ^ v4507)
  t108 = (v4522 * v4507)
  t109 = (v4533 >> 0x3c)
  t110 = (v4542 >> 0x20)
  t111 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
  t112 = (v4558 ^ v4500)
  t113 = (v4551 ^ v4529)
  t114 = (v4567 * v4507)
  t115 = (v4362 * v2051)
  t116 = (v4574 ^ v4377)
  t117 = (v4600 ^ v4593)
  t118 = (v4602 | v4560)
  t119 = concat(0x0, ((v4621 == 1) ? 0x1 : 0x0))
  t120 = (v4627 ^ v4625)
  t121 = (v4629 * v4625)
  t122 = (v4640 >> 0x3c)
  t123 = (v4649 >> 0x20)
  t124 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
  t125 = (v4658 ^ v4636)
  t126 = (v4665 * v4625)
  t127 = (v4672 ^ v4377)
  t128 = concat(0x0, ((v4691 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v4697)
  t130 = (v4481 * v4698)
  t131 = (v4744 - v4716)
  t132 = (v3779 | v4250)
  t133 = concat(0xcc038dbc4a82af, ((v4763 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (0x1 & ((v4763 == 1) ? 0x1 : 0x0)))
  t135 = zext<?>(v4775)
  t136 = (v4780 ^ v4778)
  t137 = (v4782 * v4778)
  t138 = (v4793 >> 0x3c)
  t139 = (v4802 >> 0x20)
  t140 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
  t141 = zext<?>(v4820)
  t142 = (v4811 ^ v4789)
  t143 = (v4828 * v4778)
  t144 = (v4835 ^ v3675)
  t145 = (v4754 + v4716)
  t146 = (v4839 - v4857)
  t147 = (v4875 ^ v4873)
  t148 = (v4877 * v4873)
  t149 = (v4888 >> 0x3c)
  t150 = (v4897 >> 0x20)
  t151 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
  t152 = (v4913 + v4865)
  t153 = (v4915 * v4821)
  t154 = (v4927 - v4857)
  t155 = (v4929 - v4923)
  t156 = (v4906 ^ v4884)
  t157 = (v4945 * v4873)
  t158 = (v4952 ^ v3964)
  t159 = (v4980 - v4857)
  t160 = (v4982 - v4923)
  t161 = (v4990 - v4976)
  t162 = (v5006 + v4998)
  t163 = (v4857 + v5018)
  t164 = (v5031 + v4923)
  t165 = (v5039 + v4976)
  t166 = (v5055 + v5047)
  t167 = (v5008 * v5065)
  t168 = (v5057 + v5067)
  t169 = (v5121 * v5117)
  t170 = (v5109 + v5117)
  t171 = (v5131 * v5127)
  t172 = (v5137 * v3875)
  t173 = (v5109 + v5139)
  t174 = (v5143 - v5133)
  t175 = (v5123 + v5109)
  t176 = (v5153 - v5133)
  t177 = (v5171 - v5133)
  t178 = (v5127 - v5133)
  t179 = (v5133 + v5099)
  t180 = (v5161 - v5205)
  t181 = (v5179 - v5205)
  t182 = (v5187 - v5205)
  t183 = (v5195 + v5205)
  t184 = (v5209 * v4821)
  t185 = (v5217 - v5241)
  t186 = (v5225 - v5241)
  t187 = (v5233 + v5241)
  t188 = (v5253 - v5269)
  t189 = (v5261 + v5269)
  t190 = (v5289 + v5281)
  t191 = (v5273 * v5065)
  t192 = (v5291 + v5301)
  t193 = (v5324 * v5326)
  t194 = (v5332 + v5328)
  t195 = (v5334 * v5169)
  t196 = (v5357 * v3875)
  t197 = (v5359 * v5326)
  t198 = (v5363 + v5139)
  t199 = (v5408 * v5129)
  t200 = (v5416 | v5203)
  t201 = (v5440 - v5412)
  t202 = (v5448 * v5433)
  t203 = (v5412 + v5398)
  t204 = (v5400 - v5412)
  t205 = (v5460 + v5456)
  t206 = (v5462 - v5456)
  t207 = (v5478 * v4201)
  t208 = (v5486 + v5470)
  t209 = (v5528 * v5511)
  t210 = (v5549 * v5547)
  t211 = (v5547 - v5555)
  t212 = (v5410 * v5557)
  t213 = (v5555 + v5565)
  t214 = (v5588 - v5580)
  t215 = (v5580 + v5598)
  t216 = (v5551 - v5613)
  t217 = (v5632 * v5418)
  t218 = zext<?>(v5646)
  t219 = zext<?>(v5649)
  t220 = zext<?>(v5659)
  t221 = zext<?>(v5662)
  t222 = zext<?>(v5670)
  t223 = zext<?>(v5679)
  t224 = zext<?>(v5688)
  t225 = zext<?>(v5696)
  t226 = zext<?>(v5705)
  t227 = zext<?>(v5708)
  t228 = zext<?>(v5717)
  t229 = (v5725 >> 0x1f)
  t230 = zext<?>(v5734)
  t231 = zext<?>(v5737)
  t232 = (v5745 >> 0x1e)
  t233 = zext<?>(v5754)
  t234 = concat(0x0, (((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v5787)
  t236 = zext<?>(v5798)
  t237 = zext<?>(v5807)
  t238 = (v5808 << 0x1f)
  t239 = (v5718 | v5818)
  t240 = zext<?>(v5832)
  t241 = zext<?>(v5840)
  t242 = (v5850 >> 0x3e)
  t243 = (v5848 >> 0x3d)
  t244 = concat(extract<63:8>(v5859), (extract<7:0>(v5859) & 0x2))
  t245 = concat(extract<63:8>(v5818), (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v5900)
  t247 = concat(0xeb1f571e3b1b41, ((v5906 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, ((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5906 == 1) ? 0x1 : 0x0)))
  t249 = concat(0x0, (((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5906 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)))
  t250 = concat(0x0, ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5906 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x2)))
  t251 = concat(extract<63:8>(v5852), (extract<7:0>(v5852) + zext<?>(v5933)))
  t252 = concat(extract<63:8>(v5852), ((extract<7:0>(v5852) + zext<?>(v5933)) - ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5906 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x2))))
  t253 = (v6044 & v5825)
  t254 = concat(extract<63:8>(v5852), (((extract<7:0>(v5852) + zext<?>(v5933)) - ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5906 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x2))) + 0x1))
  t255 = zext<?>(v6061)
  t256 = (v6062 << 0x3e)
  t257 = (v6046 - v6071)
  t258 = (v6073 + v6064)
  t259 = (v6089 + v5565)
  t260 = (v5557 - v6091)
  t261 = (v6071 + v5640)
  t262 = (v6081 - v5640)
  t263 = (v6099 - v5640)
  t264 = (v6107 + v6127)
  t265 = (v6117 - v6127)
  t266 = (v6139 * v6147)
  t267 = (v6149 + v6131)
  t268 = (v6174 - v6172)
  t269 = (v6184 + v6176)
  t270 = (v6172 + v5018)
  t271 = (v6204 + v6202)
  t272 = (v6186 * v6147)
  t273 = (v6206 + v6214)
  t274 = (v6237 * v6239)
  t275 = (v6245 * v6239)
  t276 = (v6251 + v6247)
  t277 = (v6247 - v6261)
  t278 = (v6273 + v6265)
  t279 = (v6275 * v4821)
  t280 = (v6265 - v6283)
  t281 = (v6295 + v6287)
  t282 = (v6287 - v6305)
  t283 = (v6317 + v6309)
  t284 = (v6319 * v6147)
  t285 = (v6241 + v3394)
  t286 = (v6331 + v6261)
  t287 = (v6339 + v6283)
  t288 = (v6347 + v6305)
  t289 = (v6355 + v6327)
  t290 = (v6371 + v6363)
  t291 = (v6373 + v5941)
  t292 = (v6529 * v6527)
  t293 = (v6535 >> 0x20)
  t294 = (v6544 >> 0x3c)
  t295 = (v6537 >> (zext<64>(extract<7:0>(v6546)) & 0x3f))
  t296 = (v6553 ^ v6531)
  t297 = (v6560 * v6527)
  t298 = (v6567 ^ v6471)
  t299 = concat(extract<63:8>(v6465), vip_ctx_208)
  t300 = (v6582 * v6571)
  t301 = (v6588 ^ v6471)
  t302 = (v6590 ^ v6584)
  t303 = (v6604 * v6571)
  t304 = (v6610 - v6606)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<63:56>(v3409)
  t390 = extract<55:48>(v3409)
  t391 = extract<47:40>(v3409)
  t392 = extract<39:32>(v3409)
  t393 = extract<31:24>(v3409)
  t394 = extract<23:16>(v3409)
  t395 = extract<15:8>(v3409)
  t396 = (extract<31:0>(v4165) & 0x1)
  t397 = extract<63:56>(v4168)
  t398 = extract<55:48>(v4168)
  t399 = extract<47:40>(v4168)
  t400 = extract<39:32>(v4168)
  t401 = extract<31:24>(v4167)
  t402 = extract<23:16>(v4167)
  t403 = extract<15:8>(v4167)
  t404 = extract<63:56>(v4201)
  t405 = extract<55:48>(v4201)
  t406 = extract<47:40>(v4201)
  t407 = extract<39:32>(v4201)
  t408 = extract<31:24>(v4201)
  t409 = extract<23:16>(v4201)
  t410 = extract<15:8>(v4201)
  t411 = (((v4257 == 0) ? 0x1 : 0x0) & 0xae)
  t412 = zext<?>(v4275)
  t413 = extract<63:56>(v4279)
  t414 = extract<55:48>(v4279)
  t415 = extract<47:40>(v4279)
  t416 = extract<39:32>(v4279)
  t417 = extract<31:24>(v4279)
  t418 = extract<23:16>(v4279)
  t419 = extract<15:8>(v4279)
  t420 = extract<63:56>(v4441)
  t421 = extract<55:48>(v4441)
  t422 = extract<47:40>(v4441)
  t423 = extract<39:32>(v4441)
  t424 = extract<31:24>(v4441)
  t425 = extract<23:16>(v4441)
  t426 = extract<15:8>(v4441)
  t427 = extract<63:56>(v4578)
  t428 = extract<55:48>(v4578)
  t429 = extract<47:40>(v4578)
  t430 = extract<39:32>(v4578)
  t431 = extract<31:24>(v4578)
  t432 = extract<23:16>(v4578)
  t433 = extract<15:8>(v4578)
  t434 = (v4676 - v4683)
  t435 = (extract<31:0>(v4695) & extract<31:0>(v4623))
  t436 = extract<63:56>(v4698)
  t437 = extract<55:48>(v4698)
  t438 = extract<47:40>(v4698)
  t439 = extract<39:32>(v4698)
  t440 = extract<31:24>(v4697)
  t441 = extract<23:16>(v4697)
  t442 = extract<15:8>(v4697)
  t443 = (0x1 & ((v4763 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v4774)
  t445 = (extract<31:0>(v4818) & v4775)
  t446 = extract<63:56>(v4839)
  t447 = extract<55:48>(v4839)
  t448 = extract<47:40>(v4839)
  t449 = extract<39:32>(v4839)
  t450 = extract<31:24>(v4839)
  t451 = extract<23:16>(v4839)
  t452 = extract<15:8>(v4839)
  t453 = extract<63:56>(v4956)
  t454 = extract<55:48>(v4956)
  t455 = extract<47:40>(v4956)
  t456 = extract<39:32>(v4956)
  t457 = extract<31:24>(v4956)
  t458 = extract<23:16>(v4956)
  t459 = extract<15:8>(v4956)
  t460 = extract<63:56>(v5071)
  t461 = extract<55:48>(v5071)
  t462 = extract<47:40>(v5071)
  t463 = extract<39:32>(v5071)
  t464 = extract<31:24>(v5071)
  t465 = extract<23:16>(v5071)
  t466 = extract<15:8>(v5071)
  t467 = extract<63:56>(v5305)
  t468 = extract<55:48>(v5305)
  t469 = extract<47:40>(v5305)
  t470 = extract<39:32>(v5305)
  t471 = extract<31:24>(v5305)
  t472 = extract<23:16>(v5305)
  t473 = extract<15:8>(v5305)
  t474 = extract<63:56>(v5342)
  t475 = extract<55:48>(v5342)
  t476 = extract<47:40>(v5342)
  t477 = extract<39:32>(v5342)
  t478 = extract<31:24>(v5342)
  t479 = extract<23:16>(v5342)
  t480 = extract<15:8>(v5342)
  t481 = extract<63:56>(v5367)
  t482 = extract<55:48>(v5367)
  t483 = extract<47:40>(v5367)
  t484 = extract<39:32>(v5367)
  t485 = extract<31:24>(v5367)
  t486 = extract<23:16>(v5367)
  t487 = extract<15:8>(v5367)
  t488 = extract<63:56>(v4821)
  t489 = extract<55:48>(v4821)
  t490 = extract<47:40>(v4821)
  t491 = extract<39:32>(v4821)
  t492 = extract<31:24>(v4820)
  t493 = extract<23:16>(v4820)
  t494 = extract<15:8>(v4820)
  t495 = extract<63:56>(v5565)
  t496 = extract<55:48>(v5565)
  t497 = extract<47:40>(v5565)
  t498 = extract<39:32>(v5565)
  t499 = extract<31:24>(v5565)
  t500 = extract<23:16>(v5565)
  t501 = extract<15:8>(v5565)
  t502 = extract<63:56>(v5598)
  t503 = extract<55:48>(v5598)
  t504 = extract<47:40>(v5598)
  t505 = extract<39:32>(v5598)
  t506 = extract<31:24>(v5598)
  t507 = extract<23:16>(v5598)
  t508 = extract<15:8>(v5598)
  t509 = extract<63:56>(v5613)
  t510 = extract<55:48>(v5613)
  t511 = extract<47:40>(v5613)
  t512 = extract<39:32>(v5613)
  t513 = extract<31:24>(v5613)
  t514 = extract<23:16>(v5613)
  t515 = extract<15:8>(v5613)
  t516 = extract<31:0>(v3875)
  t517 = (v5646 & 0x7fffffff)
  t518 = (v5659 & 0x3538ff11)
  t519 = (v5662 + v5662)
  t520 = (0x3538ff11 + extract<31:0>(v3875))
  t521 = (v5679 & 0x7fffffff)
  t522 = -(v5670)
  t523 = extract<31:0>((v3875 + v5697))
  t524 = (v5705 + 0x3538ff11)
  t525 = (v5708 & 0x7fffffff)
  t526 = extract<31:0>(v5727)
  t527 = (v5734 & 0x7fffffff)
  t528 = (extract<31:0>(v5747) & 0x4751d7c)
  t529 = (v5717 - v5688)
  t530 = (v5688 - v5649)
  t531 = ((extract<31:0>(v5727) + 0x23a8ebe) + zext<?>(v5781))
  t532 = (v5787 - v5754)
  t533 = (v5798 - extract<31:0>(v5777))
  t534 = (v5807 & 0x7fffffff)
  t535 = (v5787 & 0x7fffffff)
  t536 = (v5832 - v5840)
  t537 = (v5754 | extract<31:0>(v5777))
  t538 = (v5840 - v5737)
  t539 = extract<63:56>(v5941)
  t540 = extract<55:48>(v5941)
  t541 = extract<47:40>(v5941)
  t542 = extract<39:32>(v5941)
  t543 = extract<31:24>(v5941)
  t544 = extract<23:16>(v5941)
  t545 = extract<15:8>(v5941)
  t546 = extract<63:56>(v5954)
  t547 = extract<55:48>(v5954)
  t548 = extract<47:40>(v5954)
  t549 = extract<39:32>(v5954)
  t550 = extract<31:24>(v5954)
  t551 = extract<23:16>(v5954)
  t552 = extract<15:8>(v5954)
  t553 = extract<63:56>(v5967)
  t554 = extract<55:48>(v5967)
  t555 = extract<47:40>(v5967)
  t556 = extract<39:32>(v5967)
  t557 = extract<31:24>(v5967)
  t558 = extract<23:16>(v5967)
  t559 = extract<15:8>(v5967)
  t560 = extract<63:56>(v5980)
  t561 = extract<55:48>(v5980)
  t562 = extract<47:40>(v5980)
  t563 = extract<39:32>(v5980)
  t564 = extract<31:24>(v5980)
  t565 = extract<23:16>(v5980)
  t566 = extract<15:8>(v5980)
  t567 = extract<63:56>(v5993)
  t568 = extract<55:48>(v5993)
  t569 = extract<47:40>(v5993)
  t570 = extract<39:32>(v5993)
  t571 = extract<31:24>(v5993)
  t572 = extract<23:16>(v5993)
  t573 = extract<15:8>(v5993)
  t574 = extract<63:56>(v5490)
  t575 = extract<55:48>(v5490)
  t576 = extract<47:40>(v5490)
  t577 = extract<39:32>(v5490)
  t578 = extract<31:24>(v5490)
  t579 = extract<23:16>(v5490)
  t580 = extract<15:8>(v5490)
  t581 = extract<63:56>(v5539)
  t582 = extract<55:48>(v5539)
  t583 = extract<47:40>(v5539)
  t584 = extract<39:32>(v5539)
  t585 = extract<31:24>(v5539)
  t586 = extract<23:16>(v5539)
  t587 = extract<15:8>(v5539)
  t588 = (((extract<7:0>(v5852) + zext<?>(v5933)) - ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5906 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x2))) + 0x1)
  t589 = zext<?>(v6060)
  t590 = extract<63:56>(v6153)
  t591 = extract<55:48>(v6153)
  t592 = extract<47:40>(v6153)
  t593 = extract<39:32>(v6153)
  t594 = extract<31:24>(v6153)
  t595 = extract<23:16>(v6153)
  t596 = extract<15:8>(v6153)
  t597 = extract<63:56>(v6218)
  t598 = extract<55:48>(v6218)
  t599 = extract<47:40>(v6218)
  t600 = extract<39:32>(v6218)
  t601 = extract<31:24>(v6218)
  t602 = extract<23:16>(v6218)
  t603 = extract<15:8>(v6218)
  t604 = extract<63:56>(v6435)
  t605 = extract<55:48>(v6435)
  t606 = extract<47:40>(v6435)
  t607 = extract<39:32>(v6435)
  t608 = extract<31:24>(v6435)
  t609 = extract<23:16>(v6435)
  t610 = extract<15:8>(v6435)
  t611 = extract<63:56>(v6465)
  t612 = extract<55:48>(v6465)
  t613 = extract<47:40>(v6465)
  t614 = extract<39:32>(v6465)
  t615 = extract<31:24>(v6465)
  t616 = extract<23:16>(v6465)
  t617 = extract<15:8>(v6465)
  t618 = extract<7:0>(v6606)
  t619 = (0x2 * extract<7:0>(v6606))
  t620 = (0x3 * extract<7:0>(v6606))
  t621 = (0x4 * extract<7:0>(v6606))
  t622 = (0x5 * extract<7:0>(v6606))
  t623 = (0x6 * extract<7:0>(v6606))
  t624 = (0x7 * extract<7:0>(v6606))
  t625 = (0x8 * extract<7:0>(v6606))
  t626 = (0x9 * extract<7:0>(v6606))
  t627 = (0xa * extract<7:0>(v6606))
  t628 = (0xb * extract<7:0>(v6606))
  t629 = (0xc * extract<7:0>(v6606))
  t630 = (0xd * extract<7:0>(v6606))
  t631 = (0xe * extract<7:0>(v6606))
  t632 = (0xf * extract<7:0>(v6606))
  t633 = (0x10 * extract<7:0>(v6606))
  t634 = (0x11 * extract<7:0>(v6606))
  t635 = (0x12 * extract<7:0>(v6606))
  t636 = (0x13 * extract<7:0>(v6606))
  t637 = (0x14 * extract<7:0>(v6606))
  t638 = (0x15 * extract<7:0>(v6606))
  t639 = (0x16 * extract<7:0>(v6606))
  t640 = (0x17 * extract<7:0>(v6606))
  t641 = (0x18 * extract<7:0>(v6606))
  t642 = (0x19 * extract<7:0>(v6606))
  t643 = (0x1a * extract<7:0>(v6606))
  t644 = (0x1b * extract<7:0>(v6606))
  t645 = (0x1c * extract<7:0>(v6606))
  t646 = (0x1d * extract<7:0>(v6606))
  t647 = (0x1e * extract<7:0>(v6606))
  t648 = (0x1f * extract<7:0>(v6606))
  t649 = (0x20 * extract<7:0>(v6606))
  t650 = (0x21 * extract<7:0>(v6606))
  t651 = (0x22 * extract<7:0>(v6606))
  t652 = (0x23 * extract<7:0>(v6606))
  t653 = (0x24 * extract<7:0>(v6606))
  t654 = (0x25 * extract<7:0>(v6606))
  t655 = (0x26 * extract<7:0>(v6606))
  t656 = (0x27 * extract<7:0>(v6606))
  t657 = (0x28 * extract<7:0>(v6606))
  t658 = (0x29 * extract<7:0>(v6606))
  t659 = (0x2a * extract<7:0>(v6606))
  t660 = (0x2b * extract<7:0>(v6606))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022a1f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b6263: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1423b629c: mov rdx, rcx
    rdx = v2832;

    // 0x1423b62a4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1423b62c9: imul rcx, rdx
    rcx = v2868;

    // 0x1423b6313: imul rdx, r9
    rdx = v2940;

    // 0x1423b6337: mov rsi, rdi
    rsi = v2847;

    // 0x1423b6353: mov rax, rsi
    rax = v3009;

    // 0x1423b6359: mov rdi, rax
    rdi = v3020;

    // 0x1423b636c: mov rax, rcx
    rax = v3002;

    // 0x1423b6375: add rax, rdi
    rax = v3025;

    // 0x1423b63a0: mov r8, rax
    r8 = v3054;

    // 0x1423b63a7: mov rdi, rax
    rdi = v3054;

    // 0x1423b63c9: mov rbp, r12
    rbp = v2673;

    // 0x1423b63ef: mov r15, rax
    r15 = v3054;

    // 0x1423b6437: mov rsi, qword ptr [rbp + 0xc0]
    rsi = v2390;

    // 0x1423b6447: mov r12, qword ptr [rbp + 0x100]
    r12 = v2055;

    // 0x1423b644e: mov r11, rbp
    r11 = v3205;

    // 0x1423b6482: mov rcx, rsi
    rcx = v3394;

    // 0x1423b64a0: imul rdx, qword ptr [rsp + 0x10]
    rdx = v3514;

    // 0x1423b64b7: mov r15, r10
    r15 = v2790;

    // 0x1423b64cd: imul rcx, r9
    rcx = v3557;

    // 0x1423b64e6: mov rsi, r12
    rsi = v3409;

    // 0x1423b64e9: xor rsi, rdx
    rsi = t1;

    // 0x1423b64ec: imul rsi, rdx
    rsi = t2;

    // 0x1423b64f0: mov rcx, rsi
    rcx = v3599;

    // 0x1423b64f3: shr rcx, 0x3c
    rcx = t3;

    // 0x1423b64f7: mov r10, rsi
    r10 = v3599;

    // 0x1423b64fa: shr r10, 0x20
    r10 = t4;

    // 0x1423b64fe: shr r10, cl
    r10 = t5;

    // 0x1423b6501: xor r10, rsi
    r10 = t6;

    // 0x1423b650e: mov rdi, r12
    rdi = v3409;

    // 0x1423b6511: xor rdi, rsi
    rdi = t7;

    // 0x1423b6514: imul rdi, rsi
    rdi = t8;

    // 0x1423b6518: mov rcx, rdi
    rcx = v3646;

    // 0x1423b651b: shr rcx, 0x3c
    rcx = t9;

    // 0x1423b651f: mov r8, rdi
    r8 = v3646;

    // 0x1423b6522: shr r8, 0x20
    r8 = t10;

    // 0x1423b6526: shr r8, cl
    r8 = t11;

    // 0x1423b6529: imul r10, rdx
    r10 = t12;

    // 0x1423b652d: xor r8, rdi
    r8 = t13;

    // 0x1423b6530: imul r8, rsi
    r8 = t14;

    // 0x1423b6534: xor r8, r10
    r8 = t15;

    // 0x1423b6541: mov rsi, r12
    rsi = v3409;

    // 0x1423b6549: xor rsi, rdx
    rsi = t16;

    // 0x1423b654c: imul rsi, rdx
    rsi = t17;

    // 0x1423b6550: mov rcx, rsi
    rcx = v3719;

    // 0x1423b6553: shr rcx, 0x3c
    rcx = t18;

    // 0x1423b6557: mov rdi, rsi
    rdi = v3719;

    // 0x1423b655a: shr rdi, 0x20
    rdi = t19;

    // 0x1423b655e: shr rdi, cl
    rdi = t20;

    // 0x1423b656b: xor rax, r8
    rax = t21;

    // 0x1423b656e: mov r13, rax
    r13 = v3750;

    // 0x1423b6571: xor rdi, rsi
    rdi = t22;

    // 0x1423b6574: imul rdi, rdx
    rdi = t23;

    // 0x1423b6578: xor rdi, r10
    rdi = t24;

    // 0x1423b6585: xor rbp, rdi
    rbp = t25;

    // 0x1423b6592: mov rdi, r12
    rdi = v3409;

    // 0x1423b6595: xor rdi, rsi
    rdi = t26;

    // 0x1423b6598: imul rdi, rsi
    rdi = t27;

    // 0x1423b659c: mov rcx, rdi
    rcx = v3797;

    // 0x1423b659f: shr rcx, 0x3c
    rcx = t28;

    // 0x1423b65a3: mov r8, rdi
    r8 = v3797;

    // 0x1423b65a6: shr r8, 0x20
    r8 = t29;

    // 0x1423b65aa: shr r8, cl
    r8 = t30;

    // 0x1423b65ad: xor r8, rdi
    r8 = t31;

    // 0x1423b65b0: imul r8, rsi
    r8 = t32;

    // 0x1423b65b4: xor r8, r10
    r8 = t33;

    // 0x1423b65c3: xor rsi, r8
    rsi = t34;

    // 0x1423b65c6: sete al
    rax = t35;

    // 0x1423b65ce: mov rax, r11
    rax = v3411;

    // 0x1423b65d1: mov r12, qword ptr [r11 + 0x88]
    r12 = v2058;

    // 0x1423b65e2: mov r11, r12
    r11 = v3875;

    // 0x1423b65e5: xor r11, r8
    r11 = t36;

    // 0x1423b65e8: imul r11, r8
    r11 = t37;

    // 0x1423b65ec: mov rcx, r11
    rcx = v3888;

    // 0x1423b65ef: shr rcx, 0x3c
    rcx = t38;

    // 0x1423b65f3: mov rdi, r11
    rdi = v3888;

    // 0x1423b65f6: shr rdi, 0x20
    rdi = t39;

    // 0x1423b65fa: shr rdi, cl
    rdi = t40;

    // 0x1423b65fd: xor rdi, r11
    rdi = t41;

    // 0x1423b660a: mov rbx, r12
    rbx = v3875;

    // 0x1423b660d: xor rbx, r11
    rbx = t42;

    // 0x1423b6610: imul rbx, r11
    rbx = t43;

    // 0x1423b6614: mov rcx, rbx
    rcx = v3935;

    // 0x1423b6617: shr rcx, 0x3c
    rcx = t44;

    // 0x1423b661b: mov r14, rbx
    r14 = v3935;

    // 0x1423b661e: shr r14, 0x20
    r14 = t45;

    // 0x1423b6622: shr r14, cl
    r14 = t46;

    // 0x1423b6625: imul rdi, r8
    rdi = t47;

    // 0x1423b6629: xor r14, rbx
    r14 = t48;

    // 0x1423b662c: imul r14, r11
    r14 = t49;

    // 0x1423b6630: xor r14, rdi
    r14 = t50;

    // 0x1423b663d: mov r11, r12
    r11 = v3875;

    // 0x1423b6640: xor r11, r8
    r11 = t51;

    // 0x1423b6643: imul r11, r8
    r11 = t52;

    // 0x1423b6647: mov rcx, r11
    rcx = v3997;

    // 0x1423b664a: shr rcx, 0x3c
    rcx = t53;

    // 0x1423b664e: mov rbx, r11
    rbx = v3997;

    // 0x1423b6651: shr rbx, 0x20
    rbx = t54;

    // 0x1423b6655: shr rbx, cl
    rbx = t55;

    // 0x1423b6662: xor rcx, r14
    rcx = t56;

    // 0x1423b6665: xor rbx, r11
    rbx = t57;

    // 0x1423b6668: imul rbx, r8
    rbx = t58;

    // 0x1423b666c: xor rbx, rdi
    rbx = t59;

    // 0x1423b6679: xor r8, rbx
    r8 = t60;

    // 0x1423b667c: or r8, rcx
    r8 = t61;

    // 0x1423b6689: mov rbx, r12
    rbx = v3875;

    // 0x1423b668c: xor rbx, r11
    rbx = t62;

    // 0x1423b668f: imul rbx, r11
    rbx = t63;

    // 0x1423b6693: mov rcx, rbx
    rcx = v4080;

    // 0x1423b6696: shr rcx, 0x3c
    rcx = t64;

    // 0x1423b669a: mov r14, rbx
    r14 = v4080;

    // 0x1423b669d: shr r14, 0x20
    r14 = t65;

    // 0x1423b66a1: shr r14, cl
    r14 = t66;

    // 0x1423b66a4: xor r14, rbx
    r14 = t67;

    // 0x1423b66a7: imul r14, r11
    r14 = t68;

    // 0x1423b66ab: xor r14, rdi
    r14 = t69;

    // 0x1423b66b8: xor rcx, r14
    rcx = t70;

    // 0x1423b66c6: or rcx, r8
    rcx = t71;

    // 0x1423b66ce: sete cl
    rcx = t72;

    // 0x1423b66d1: and ecx, r9d
    rcx = t73;

    // 0x1423b66e2: mov r9, rcx
    r9 = v4168;

    // 0x1423b66e5: or r9, r8
    r9 = t74;

    // 0x1423b6704: or rsi, r13
    rsi = t75;

    // 0x1423b6707: mov r15, r13
    r15 = v3757;

    // 0x1423b670a: or rsi, rbp
    rsi = t76;

    // 0x1423b670d: setne bl
    rbx = t77;

    // 0x1423b6710: or bl, r8b
    rbx = t77;

    // 0x1423b6713: and bl, cl
    rbx = t78;

    // 0x1423b6715: movzx ecx, bl
    rcx = t79;

    // 0x1423b6718: or rcx, r9
    rcx = t80;

    // 0x1423b672a: imul rsi, rcx
    rsi = t81;

    // 0x1423b672e: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1423b6732: mov rdx, rax
    rdx = v3873;

    // 0x1423b6744: mov r11, rcx
    r11 = v4303;

    // 0x1423b6747: mov rbx, rcx
    rbx = v4303;

    // 0x1423b674a: xor r11, r8
    r11 = t82;

    // 0x1423b674d: imul r11, r8
    r11 = t83;

    // 0x1423b6751: mov rcx, r11
    rcx = v4331;

    // 0x1423b6754: shr rcx, 0x3c
    rcx = t84;

    // 0x1423b6758: mov r9, r11
    r9 = v4331;

    // 0x1423b675b: shr r9, 0x20
    r9 = t85;

    // 0x1423b675f: shr r9, cl
    r9 = t86;

    // 0x1423b676c: add rax, rsi
    rax = t87;

    // 0x1423b676f: xor r9, r11
    r9 = t88;

    // 0x1423b6772: imul r9, r8
    r9 = t89;

    // 0x1423b6780: mov r8, rbx
    r8 = v4322;

    // 0x1423b6783: xor r8, rsi
    r8 = t90;

    // 0x1423b6786: imul r8, rsi
    r8 = t91;

    // 0x1423b678a: mov rcx, r8
    rcx = v4392;

    // 0x1423b678d: shr rcx, 0x3c
    rcx = t92;

    // 0x1423b6791: mov r11, r8
    r11 = v4392;

    // 0x1423b6794: shr r11, 0x20
    r11 = t93;

    // 0x1423b6798: shr r11, cl
    r11 = t94;

    // 0x1423b679b: xor r11, r8
    r11 = t95;

    // 0x1423b679e: imul r11, rsi
    r11 = t96;

    // 0x1423b67a2: xor r11, r9
    r11 = t97;

    // 0x1423b67af: mov r13, rbx
    r13 = v4322;

    // 0x1423b67b2: xor rbx, r8
    rbx = t98;

    // 0x1423b67b5: imul rbx, r8
    rbx = t99;

    // 0x1423b67b9: mov rcx, rbx
    rcx = v4450;

    // 0x1423b67bc: shr rcx, 0x3c
    rcx = t100;

    // 0x1423b67c0: mov r14, rbx
    r14 = v4450;

    // 0x1423b67c3: shr r14, 0x20
    r14 = t101;

    // 0x1423b67c7: shr r14, cl
    r14 = t102;

    // 0x1423b67d4: add rsi, r11
    rsi = t103;

    // 0x1423b67d7: xor r14, rbx
    r14 = t104;

    // 0x1423b67da: imul r14, r8
    r14 = t105;

    // 0x1423b67de: xor r14, r9
    r14 = t106;

    // 0x1423b67eb: mov r11, r13
    r11 = v4441;

    // 0x1423b67f3: xor r11, r8
    r11 = t107;

    // 0x1423b67f6: imul r11, r8
    r11 = t108;

    // 0x1423b67fa: mov rcx, r11
    rcx = v4529;

    // 0x1423b67fd: shr rcx, 0x3c
    rcx = t109;

    // 0x1423b6801: mov rbx, r11
    rbx = v4529;

    // 0x1423b6804: shr rbx, 0x20
    rbx = t110;

    // 0x1423b6808: shr rbx, cl
    rbx = t111;

    // 0x1423b6815: xor rcx, r14
    rcx = t112;

    // 0x1423b6818: xor rbx, r11
    rbx = t113;

    // 0x1423b681b: imul rbx, r8
    rbx = t114;

    // 0x1423b681f: imul rax, qword ptr [rdx + 0xe8]
    rax = t115;

    // 0x1423b682f: xor rbx, r9
    rbx = t116;

    // 0x1423b683c: xor r8, rbx
    r8 = t117;

    // 0x1423b6841: or r8, rcx
    r8 = t118;

    // 0x1423b6844: sete bl
    rbx = t119;

    // 0x1423b6851: mov r11, r13
    r11 = v4441;

    // 0x1423b6854: xor r11, r8
    r11 = t120;

    // 0x1423b6857: imul r11, r8
    r11 = t121;

    // 0x1423b685b: mov rcx, r11
    rcx = v4636;

    // 0x1423b685e: shr rcx, 0x3c
    rcx = t122;

    // 0x1423b6862: mov r14, r11
    r14 = v4636;

    // 0x1423b6865: shr r14, 0x20
    r14 = t123;

    // 0x1423b6869: shr r14, cl
    r14 = t124;

    // 0x1423b686c: xor r14, r11
    r14 = t125;

    // 0x1423b686f: imul r14, r8
    r14 = t126;

    // 0x1423b6873: xor r14, r9
    r14 = t127;

    // 0x1423b6888: sete al
    rax = t128;

    // 0x1423b688b: and eax, ebx
    rax = t129;

    // 0x1423b6892: imul rsi, rax
    rsi = t130;

    // 0x1423b6896: mov r13, qword ptr [rsp + 0x20]
    r13 = v3537;

    // 0x1423b689e: mov r8, qword ptr [rsp + 0x10]
    r8 = v2832;

    // 0x1423b68b5: sub r9, rsi
    r9 = t131;

    // 0x1423b68b8: imul r9, rax
    r9 = v4746;

    // 0x1423b68bc: or rbp, r15
    rbp = t132;

    // 0x1423b68bf: sete cl
    rcx = t133;

    // 0x1423b68c2: and r8b, cl
    r8 = t134;

    // 0x1423b68c5: movzx edx, r8b
    rdx = t135;

    // 0x1423b68d3: mov rax, qword ptr [rsp + 0x18]
    rax = v3409;

    // 0x1423b68d8: xor rax, r8
    rax = t136;

    // 0x1423b68db: imul rax, r8
    rax = t137;

    // 0x1423b68df: mov rcx, rax
    rcx = v4789;

    // 0x1423b68e2: shr rcx, 0x3c
    rcx = t138;

    // 0x1423b68e6: mov r11, rax
    r11 = v4789;

    // 0x1423b68e9: shr r11, 0x20
    r11 = t139;

    // 0x1423b68ed: shr r11, cl
    r11 = t140;

    // 0x1423b68f0: mov r14, qword ptr [rsp + 0x38]
    r14 = v3860;

    // 0x1423b68f5: and r14d, edx
    r14 = t141;

    // 0x1423b68f8: xor r11, rax
    r11 = t142;

    // 0x1423b68fb: imul r11, r8
    r11 = t143;

    // 0x1423b68ff: xor r11, r10
    r11 = t144;

    // 0x1423b6907: add r9, rsi
    r9 = t145;

    // 0x1423b690a: sub r11, r9
    r11 = t146;

    // 0x1423b6917: mov rsi, r12
    rsi = v3875;

    // 0x1423b691a: xor rsi, rdx
    rsi = t147;

    // 0x1423b691d: imul rsi, rdx
    rsi = t148;

    // 0x1423b6921: mov rcx, rsi
    rcx = v4884;

    // 0x1423b6924: shr rcx, 0x3c
    rcx = t149;

    // 0x1423b6928: mov r10, rsi
    r10 = v4884;

    // 0x1423b692b: shr r10, 0x20
    r10 = t150;

    // 0x1423b692f: shr r10, cl
    r10 = t151;

    // 0x1423b693c: add rcx, r11
    rcx = t152;

    // 0x1423b693f: imul rcx, r14
    rcx = t153;

    // 0x1423b694d: sub r8, r9
    r8 = t154;

    // 0x1423b6950: sub r8, rcx
    r8 = t155;

    // 0x1423b6953: xor r10, rsi
    r10 = t156;

    // 0x1423b6956: imul r10, rdx
    r10 = t157;

    // 0x1423b695a: xor r10, rdi
    r10 = t158;

    // 0x1423b6965: mov rbx, qword ptr [rsp + 0x58]
    rbx = v4186;

    // 0x1423b696a: imul r8, rbx
    r8 = v4937;

    // 0x1423b696e: mov rax, r10
    rax = v4956;

    // 0x1423b6971: sub rax, r9
    rax = t159;

    // 0x1423b6974: sub rax, rcx
    rax = t160;

    // 0x1423b6977: sub rax, r8
    rax = t161;

    // 0x1423b6984: add rdx, rax
    rdx = t162;

    // 0x1423b6987: mov rsi, qword ptr [rsp + 0x40]
    rsi = v3873;

    // 0x1423b698c: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1423b6997: add r9, rax
    r9 = t163;

    // 0x1423b699a: add r9, rcx
    r9 = t164;

    // 0x1423b699d: add r9, r8
    r9 = t165;

    // 0x1423b69aa: add rax, r9
    rax = t166;

    // 0x1423b69ad: mov r15, qword ptr [rsp + 0x60]
    r15 = v4168;

    // 0x1423b69b2: imul rdx, r15
    rdx = t167;

    // 0x1423b69b6: add rax, rdx
    rax = t168;

    // 0x1423b69dd: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1423b69e1: mov r13, rsi
    r13 = v5016;

    // 0x1423b69ee: imul r10, rax
    r10 = t169;

    // 0x1423b69f2: lea rsi, [rcx + rax]
    rsi = t170;

    // 0x1423b69f6: mov rbp, qword ptr [rsp + 0x48]
    rbp = v4698;

    // 0x1423b69fb: mov r9, rbp
    r9 = v5129;

    // 0x1423b69fe: imul r9, rsi
    r9 = t171;

    // 0x1423b6a0c: imul rax, r12
    rax = t172;

    // 0x1423b6a10: lea r11, [rcx + rax]
    r11 = t173;

    // 0x1423b6a14: sub r11, r9
    r11 = t174;

    // 0x1423b6a17: add r10, rcx
    r10 = t175;

    // 0x1423b6a1a: sub r10, r9
    r10 = t176;

    // 0x1423b6a24: sub rcx, r9
    rcx = t177;

    // 0x1423b6a27: sub rsi, r9
    rsi = t178;

    // 0x1423b6a2a: add r9, rdx
    r9 = t179;

    // 0x1423b6a2d: mov r8, qword ptr [rsp + 0x50]
    r8 = v4726;

    // 0x1423b6a32: imul r11, r8
    r11 = v5145;

    // 0x1423b6a36: sub r10, r11
    r10 = t180;

    // 0x1423b6a39: sub rcx, r11
    rcx = t181;

    // 0x1423b6a3c: sub rsi, r11
    rsi = t182;

    // 0x1423b6a3f: add r9, r11
    r9 = t183;

    // 0x1423b6a42: imul r10, r14
    r10 = t184;

    // 0x1423b6a46: sub rcx, r10
    rcx = t185;

    // 0x1423b6a49: sub rsi, r10
    rsi = t186;

    // 0x1423b6a4c: add r9, r10
    r9 = t187;

    // 0x1423b6a4f: imul rcx, rbx
    rcx = v5245;

    // 0x1423b6a53: sub rsi, rcx
    rsi = t188;

    // 0x1423b6a56: add r9, rcx
    r9 = t189;

    // 0x1423b6a63: add rcx, r9
    rcx = t190;

    // 0x1423b6a66: mov r9, r15
    r9 = v5065;

    // 0x1423b6a69: imul rsi, r15
    rsi = t191;

    // 0x1423b6a6d: add rcx, rsi
    rcx = t192;

    // 0x1423b6a7f: mov rdx, qword ptr [rsp + 0x28]
    rdx = v4279;

    // 0x1423b6a84: imul rcx, rdx
    rcx = t193;

    // 0x1423b6a92: add rsi, rcx
    rsi = t194;

    // 0x1423b6a95: imul rsi, rdi
    rsi = t195;

    // 0x1423b6aa8: imul rcx, r12
    rcx = t196;

    // 0x1423b6aac: imul rcx, rdx
    rcx = t197;

    // 0x1423b6ab0: add rcx, rax
    rcx = t198;

    // 0x1423b6ac2: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v2847;

    // 0x1423b6ace: mov r15, rcx
    r15 = v5388;

    // 0x1423b6ad1: mov rsi, rcx
    rsi = v5388;

    // 0x1423b6ad4: mov rdi, qword ptr [rsp + 0xa0]
    rdi = v3467;

    // 0x1423b6adf: mov rcx, r15
    rcx = v5400;

    // 0x1423b6ae2: mov r10, rbp
    r10 = v5129;

    // 0x1423b6ae5: imul rcx, rbp
    rcx = t199;

    // 0x1423b6ae9: mov rdx, r14
    rdx = v4821;

    // 0x1423b6aec: mov r11, r14
    r11 = v4821;

    // 0x1423b6af4: mov r14, r8
    r14 = v5203;

    // 0x1423b6af7: or rdx, r8
    rdx = t200;

    // 0x1423b6afd: sub rax, rcx
    rax = t201;

    // 0x1423b6b00: imul rax, rdx
    rax = t202;

    // 0x1423b6b04: lea rdx, [rcx + rdi]
    rdx = t203;

    // 0x1423b6b08: sub r15, rcx
    r15 = t204;

    // 0x1423b6b0b: add rdx, rax
    rdx = t205;

    // 0x1423b6b0e: sub r15, rax
    r15 = t206;

    // 0x1423b6b11: imul r15, qword ptr [rsp + 0x90]
    r15 = t207;

    // 0x1423b6b1a: add r15, rdx
    r15 = t208;

    // 0x1423b6b27: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1423b6b2e: sub rcx, rax
    rcx = v5509;

    // 0x1423b6b37: or rdi, r9
    rdi = v5299;

    // 0x1423b6b3a: imul rdi, rcx
    rdi = t209;

    // 0x1423b6b3e: add rdi, rax
    rdi = v5535;

    // 0x1423b6b41: mov r13, qword ptr [r13 + 0x170]
    r13 = v2049;

    // 0x1423b6b52: imul r8, r13
    r8 = t210;

    // 0x1423b6b56: mov rcx, qword ptr [rsp + 8]
    rcx = v4441;

    // 0x1423b6b5b: sub r13, rcx
    r13 = t211;

    // 0x1423b6b5e: imul r10, r13
    r10 = t212;

    // 0x1423b6b67: add rcx, r10
    rcx = t213;

    // 0x1423b6b6a: mov rax, qword ptr [rsp + 0x18]
    rax = v3409;

    // 0x1423b6b6f: sub rax, rcx
    rax = t214;

    // 0x1423b6b72: imul rax, r14
    rax = v5590;

    // 0x1423b6b7b: add rcx, rax
    rcx = t215;

    // 0x1423b6b83: sub r8, rcx
    r8 = t216;

    // 0x1423b6b86: imul r8, r11
    r8 = t217;

    // 0x1423b6b8f: mov edx, r12d
    rdx = t218;

    // 0x1423b6b92: and edx, ebx
    rdx = t219;

    // 0x1423b6b99: mov ecx, r12d
    rcx = t220;

    // 0x1423b6b9c: and ecx, eax
    rcx = t221;

    // 0x1423b6b9e: add ecx, ecx
    rcx = t222;

    // 0x1423b6ba0: add eax, r12d
    rax = t223;

    // 0x1423b6ba3: and eax, ebx
    rax = t224;

    // 0x1423b6ba5: neg ecx
    rcx = t225;

    // 0x1423b6ba7: lea esi, [r12 + rcx]
    rsi = t226;

    // 0x1423b6bab: add esi, 0x3538ff11
    rsi = t227;

    // 0x1423b6bb1: and esi, ebx
    rsi = t228;

    // 0x1423b6bb3: mov r14, r12
    r14 = v3875;

    // 0x1423b6bb6: shr r14, 0x1f
    r14 = t229;

    // 0x1423b6bba: mov r10d, r14d
    r10 = t230;

    // 0x1423b6bbd: and r10d, ebx
    r10 = t231;

    // 0x1423b6bc0: mov r11, r12
    r11 = v3875;

    // 0x1423b6bc3: shr r11, 0x1e
    r11 = t232;

    // 0x1423b6bc7: and r11d, 0x4751d7c
    r11 = t233;

    // 0x1423b6bd2: seta cl
    rcx = t234;

    // 0x1423b6bd7: adc r14d, 0x23a8ebe
    r14 = t235;

    // 0x1423b6bde: mov eax, r14d
    rax = t235;

    // 0x1423b6be1: sub eax, r11d
    rax = t236;

    // 0x1423b6be4: sub eax, ecx
    rax = t237;

    // 0x1423b6be6: mov edx, eax
    rdx = t237;

    // 0x1423b6be8: shl rax, 0x1f
    rax = t238;

    // 0x1423b6bec: or rsi, rax
    rsi = t239;

    // 0x1423b6bef: and edx, ebx
    rdx = t240;

    // 0x1423b6bf1: and r14d, ebx
    r14 = t241;

    // 0x1423b6bf4: mov r9, r12
    r9 = v3875;

    // 0x1423b6bf7: mov rbx, r12
    rbx = v3875;

    // 0x1423b6bfa: shr rbx, 0x3e
    rbx = t242;

    // 0x1423b6bfe: shr r9, 0x3d
    r9 = t243;

    // 0x1423b6c02: and r9b, 2
    r9 = t244;

    // 0x1423b6c09: seta al
    rax = t245;

    // 0x1423b6c16: mov rbp, qword ptr [rsp + 0xb8]
    rbp = v2968;

    // 0x1423b6c1e: mov r12, qword ptr [rsp + 0xa8]
    r12 = v3569;

    // 0x1423b6c2a: or r11d, ecx
    r11 = t246;

    // 0x1423b6c2d: sete dl
    rdx = t247;

    // 0x1423b6c30: and cl, dl
    rcx = t248;

    // 0x1423b6c32: or cl, al
    rcx = t249;

    // 0x1423b6c34: or cl, r9b
    rcx = t250;

    // 0x1423b6c3a: mov r12, qword ptr [rsp + 0x40]
    r12 = v3873;

    // 0x1423b6c3f: mov r11, qword ptr [rsp + 0x78]
    r11 = v5071;

    // 0x1423b6c48: mov rax, qword ptr [rsp + 0x20]
    rax = v5305;

    // 0x1423b6c52: mov rax, qword ptr [rsp + 0x70]
    rax = v5342;

    // 0x1423b6c5c: mov rax, qword ptr [rsp + 0x28]
    rax = v5367;

    // 0x1423b6c69: mov rax, qword ptr [rsp + 0x98]
    rax = v4578;

    // 0x1423b6c89: adc bl, 0
    rbx = t251;

    // 0x1423b6c8c: sub bl, cl
    rbx = t252;

    // 0x1423b6c98: and rax, rsi
    rax = t253;

    // 0x1423b6c9b: inc bl
    rbx = t254;

    // 0x1423b6c9d: movzx ecx, bl
    rcx = t255;

    // 0x1423b6ca0: shl rcx, 0x3e
    rcx = t256;

    // 0x1423b6ca4: mov rdx, qword ptr [rsp + 8]
    rdx = v5613;

    // 0x1423b6ca9: sub rax, rdx
    rax = t257;

    // 0x1423b6cac: add rax, rcx
    rax = t258;

    // 0x1423b6caf: mov rcx, qword ptr [rsp + 0x18]
    rcx = v5598;

    // 0x1423b6cb4: add rcx, qword ptr [rsp + 0x30]
    rcx = t259;

    // 0x1423b6cb9: sub r13, rcx
    r13 = t260;

    // 0x1423b6cbc: lea rcx, [rdx + r8]
    rcx = t261;

    // 0x1423b6cc0: sub rax, r8
    rax = t262;

    // 0x1423b6cc3: sub r13, r8
    r13 = t263;

    // 0x1423b6cc6: mov r8, qword ptr [rsp + 0x58]
    r8 = v4186;

    // 0x1423b6ccb: imul rax, r8
    rax = v6109;

    // 0x1423b6ccf: add rcx, rax
    rcx = t264;

    // 0x1423b6cd2: sub r13, rax
    r13 = t265;

    // 0x1423b6cd5: mov r10, qword ptr [rsp + 0x60]
    r10 = v4168;

    // 0x1423b6cda: imul r13, r10
    r13 = t266;

    // 0x1423b6cde: add r13, rcx
    r13 = t267;

    // 0x1423b6ce9: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4839;

    // 0x1423b6cee: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4956;

    // 0x1423b6cf6: sub rdx, rcx
    rdx = t268;

    // 0x1423b6d03: add rax, rdx
    rax = t269;

    // 0x1423b6d06: add rcx, qword ptr [rsp + 0x80]
    rcx = t270;

    // 0x1423b6d0e: mov rdx, rcx
    rdx = v6194;

    // 0x1423b6d1b: add rcx, rdx
    rcx = t271;

    // 0x1423b6d1e: imul rax, r10
    rax = t272;

    // 0x1423b6d22: add rcx, rax
    rcx = t273;

    // 0x1423b6d37: mov rdx, qword ptr [rsp + 0x48]
    rdx = v4698;

    // 0x1423b6d3c: imul rax, rdx
    rax = t274;

    // 0x1423b6d4a: imul rcx, rdx
    rcx = t275;

    // 0x1423b6d58: add rdx, rcx
    rdx = t276;

    // 0x1423b6d5b: imul rdx, qword ptr [rsp + 0x50]
    rdx = v6253;

    // 0x1423b6d61: sub rcx, rdx
    rcx = t277;

    // 0x1423b6d6e: add rsi, rcx
    rsi = t278;

    // 0x1423b6d71: imul rsi, qword ptr [rsp + 0x38]
    rsi = t279;

    // 0x1423b6d77: sub rcx, rsi
    rcx = t280;

    // 0x1423b6d84: add rdi, rcx
    rdi = t281;

    // 0x1423b6d87: imul rdi, r8
    rdi = v6297;

    // 0x1423b6d8b: sub rcx, rdi
    rcx = t282;

    // 0x1423b6d98: add r8, rcx
    r8 = t283;

    // 0x1423b6d9b: imul r8, r10
    r8 = t284;

    // 0x1423b6d9f: add rax, qword ptr [rsp + 0x68]
    rax = t285;

    // 0x1423b6da4: add rax, rdx
    rax = t286;

    // 0x1423b6da7: add rax, rsi
    rax = t287;

    // 0x1423b6daa: add rax, rdi
    rax = t288;

    // 0x1423b6dad: add rax, r8
    rax = t289;

    // 0x1423b6dba: add rcx, rax
    rcx = t290;

    // 0x1423b6dbd: add rcx, r11
    rcx = t291;

    // 0x1423b6dc7: pop rbp
    rbp = v2057;

    // 0x140451504: mov rsp, r12
    rsp = v5939;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5954;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5967;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5980;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5993;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5490;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5539;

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
    rdx = v6153;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v6415;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v6471;

    // 0x14000fc5a: imul r9, r8
    r9 = t292;

    // 0x14000fc5e: mov r10, r9
    r10 = v6531;

    // 0x14000fc61: shr r10, 0x20
    r10 = t293;

    // 0x14000fc65: mov rcx, r9
    rcx = v6531;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t294;

    // 0x14000fc6c: shr r10, cl
    r10 = t295;

    // 0x14000fc6f: xor r10, r9
    r10 = t296;

    // 0x14000fc72: imul r10, r8
    r10 = t297;

    // 0x14000fc76: xor r10, rdx
    r10 = t298;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t299;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t300;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t301;

    // 0x14000fca0: xor rcx, rax
    rcx = t302;

    // 0x14000fcad: imul rax, r10
    rax = t303;

    // 0x14000fcb8: sub rdx, rax
    rdx = t304;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x140460e0d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022a20a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022a21b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b625b: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b6282: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe789b975869ef1f;

    // 0x1423b6296: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe789b975869ef20;

    // 0x1423b629f: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fed80 = v2832;

    // 0x1423b62d7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x58077874eb7a817;

    // 0x1423b62ec: cmp r10, rax
    *(bytes<0>*)<sym> = 0x58077874eb7a818;

    // 0x1423b6325: mov qword ptr [rsp + 0xb8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x14;
    *(uint8_t*)0x7fff001fee2e = 0xe1;
    *(uint8_t*)0x7fff001fee2d = 0x28;
    *(uint8_t*)0x7fff001fee2c = 0xe0;
    *(uint8_t*)0x7fff001fee2b = 0xc5;
    *(uint8_t*)0x7fff001fee2a = 0x4;
    *(uint8_t*)0x7fff001fee29 = 0xae;
    *(uint64_t*)0x7fff001fee28 = v2968;

    // 0x1423b633a: mov qword ptr [rsp + 0xb0], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x1423b63b7: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b63c0: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b6405: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b640e: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b6425: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b6434: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b643e: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3394;

    // 0x1423b6488: mov qword ptr [rsp + 0xa0], rdi
    *(uint8_t*)0x7fff001fee17 = 0x46;
    *(uint8_t*)0x7fff001fee16 = 0x50;
    *(uint8_t*)0x7fff001fee15 = 0x54;
    *(uint8_t*)0x7fff001fee14 = 0x5b;
    *(uint8_t*)0x7fff001fee13 = 0x62;
    *(uint8_t*)0x7fff001fee12 = 0x92;
    *(uint8_t*)0x7fff001fee11 = 0x1b;
    *(uint64_t*)0x7fff001fee10 = v3467;

    // 0x1423b64d4: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0xfc;
    *(uint64_t*)0x7fff001fee18 = v3569;

    // 0x1423b6544: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fed8f = t389;
    *(uint8_t*)0x7fff001fed8e = t390;
    *(uint8_t*)0x7fff001fed8d = t391;
    *(uint8_t*)0x7fff001fed8c = t392;
    *(uint8_t*)0x7fff001fed8b = t393;
    *(uint8_t*)0x7fff001fed8a = t394;
    *(uint8_t*)0x7fff001fed89 = t395;
    *(uint64_t*)0x7fff001fed88 = v3409;

    // 0x1423b65c9: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001feda8 = v3860;

    // 0x1423b66be: mov qword ptr [rsp + 0x20], r15
    *(uint64_t*)0x7fff001fed90 = v3537;

    // 0x1423b66d1: and ecx, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x1423b66d4: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t397;
    *(uint8_t*)0x7fff001fedd6 = t398;
    *(uint8_t*)0x7fff001fedd5 = t399;
    *(uint8_t*)0x7fff001fedd4 = t400;
    *(uint8_t*)0x7fff001fedd3 = t401;
    *(uint8_t*)0x7fff001fedd2 = t402;
    *(uint8_t*)0x7fff001fedd1 = t403;
    *(uint64_t*)0x7fff001fedd0 = v4168;

    // 0x1423b66dd: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4186;

    // 0x1423b66e8: mov qword ptr [rsp + 0x90], r9
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v4201;

    // 0x1423b66f6: mov byte ptr [rsp + 7], dl
    *(uint8_t*)0x7fff001fed77 = 0xae;

    // 0x1423b6715: movzx ecx, bl
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x1423b671b: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed9f = t413;
    *(uint8_t*)0x7fff001fed9e = t414;
    *(uint8_t*)0x7fff001fed9d = t415;
    *(uint8_t*)0x7fff001fed9c = t416;
    *(uint8_t*)0x7fff001fed9b = t417;
    *(uint8_t*)0x7fff001fed9a = t418;
    *(uint8_t*)0x7fff001fed99 = t419;
    *(uint64_t*)0x7fff001fed98 = v4279;

    // 0x1423b6735: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v3873;

    // 0x1423b67ee: mov qword ptr [rsp + 8], r13
    *(uint8_t*)0x7fff001fed7f = t420;
    *(uint8_t*)0x7fff001fed7e = t421;
    *(uint8_t*)0x7fff001fed7d = t422;
    *(uint8_t*)0x7fff001fed7c = t423;
    *(uint8_t*)0x7fff001fed7b = t424;
    *(uint8_t*)0x7fff001fed7a = t425;
    *(uint8_t*)0x7fff001fed79 = t426;
    *(uint64_t*)0x7fff001fed78 = v4441;

    // 0x1423b6827: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fee0f = t427;
    *(uint8_t*)0x7fff001fee0e = t428;
    *(uint8_t*)0x7fff001fee0d = t429;
    *(uint8_t*)0x7fff001fee0c = t430;
    *(uint8_t*)0x7fff001fee0b = t431;
    *(uint8_t*)0x7fff001fee0a = t432;
    *(uint8_t*)0x7fff001fee09 = t433;
    *(uint64_t*)0x7fff001fee08 = v4578;

    // 0x1423b6880: cmp r14, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x1423b688b: and eax, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1423b688d: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fedbf = t436;
    *(uint8_t*)0x7fff001fedbe = t437;
    *(uint8_t*)0x7fff001fedbd = t438;
    *(uint8_t*)0x7fff001fedbc = t439;
    *(uint8_t*)0x7fff001fedbb = t440;
    *(uint8_t*)0x7fff001fedba = t441;
    *(uint8_t*)0x7fff001fedb9 = t442;
    *(uint64_t*)0x7fff001fedb8 = v4698;

    // 0x1423b68a6: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4726;

    // 0x1423b68c5: movzx edx, r8b
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1423b68f5: and r14d, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1423b6902: mov qword ptr [rsp + 0x10], r11
    *(uint8_t*)0x7fff001fed87 = t446;
    *(uint8_t*)0x7fff001fed86 = t447;
    *(uint8_t*)0x7fff001fed85 = t448;
    *(uint8_t*)0x7fff001fed84 = t449;
    *(uint8_t*)0x7fff001fed83 = t450;
    *(uint8_t*)0x7fff001fed82 = t451;
    *(uint8_t*)0x7fff001fed81 = t452;
    *(uint64_t*)0x7fff001fed80 = v4839;

    // 0x1423b695d: mov qword ptr [rsp + 0x88], r10
    *(uint8_t*)0x7fff001fedff = t453;
    *(uint8_t*)0x7fff001fedfe = t454;
    *(uint8_t*)0x7fff001fedfd = t455;
    *(uint8_t*)0x7fff001fedfc = t456;
    *(uint8_t*)0x7fff001fedfb = t457;
    *(uint8_t*)0x7fff001fedfa = t458;
    *(uint8_t*)0x7fff001fedf9 = t459;
    *(uint64_t*)0x7fff001fedf8 = v4956;

    // 0x1423b698f: mov qword ptr [rsp + 0x80], rax
    *(uint8_t*)0x7fff001fedf7 = 0x41;
    *(uint8_t*)0x7fff001fedf6 = 0xd2;
    *(uint8_t*)0x7fff001fedf5 = 0xb0;
    *(uint8_t*)0x7fff001fedf4 = 0x19;
    *(uint8_t*)0x7fff001fedf3 = 0x3;
    *(uint8_t*)0x7fff001fedf2 = 0xa;
    *(uint8_t*)0x7fff001fedf1 = 0x8c;
    *(uint64_t*)0x7fff001fedf0 = v5018;

    // 0x1423b69b9: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fedef = t460;
    *(uint8_t*)0x7fff001fedee = t461;
    *(uint8_t*)0x7fff001feded = t462;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint8_t*)0x7fff001fedeb = t464;
    *(uint8_t*)0x7fff001fedea = t465;
    *(uint8_t*)0x7fff001fede9 = t466;
    *(uint64_t*)0x7fff001fede8 = v5071;

    // 0x1423b6a70: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed97 = t467;
    *(uint8_t*)0x7fff001fed96 = t468;
    *(uint8_t*)0x7fff001fed95 = t469;
    *(uint8_t*)0x7fff001fed94 = t470;
    *(uint8_t*)0x7fff001fed93 = t471;
    *(uint8_t*)0x7fff001fed92 = t472;
    *(uint8_t*)0x7fff001fed91 = t473;
    *(uint64_t*)0x7fff001fed90 = v5305;

    // 0x1423b6a99: mov qword ptr [rsp + 0x70], rsi
    *(uint8_t*)0x7fff001fede7 = t474;
    *(uint8_t*)0x7fff001fede6 = t475;
    *(uint8_t*)0x7fff001fede5 = t476;
    *(uint8_t*)0x7fff001fede4 = t477;
    *(uint8_t*)0x7fff001fede3 = t478;
    *(uint8_t*)0x7fff001fede2 = t479;
    *(uint8_t*)0x7fff001fede1 = t480;
    *(uint64_t*)0x7fff001fede0 = v5342;

    // 0x1423b6ab3: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed9f = t481;
    *(uint8_t*)0x7fff001fed9e = t482;
    *(uint8_t*)0x7fff001fed9d = t483;
    *(uint8_t*)0x7fff001fed9c = t484;
    *(uint8_t*)0x7fff001fed9b = t485;
    *(uint8_t*)0x7fff001fed9a = t486;
    *(uint8_t*)0x7fff001fed99 = t487;
    *(uint64_t*)0x7fff001fed98 = v5367;

    // 0x1423b6aef: mov qword ptr [rsp + 0x38], r14
    *(uint8_t*)0x7fff001fedaf = t488;
    *(uint8_t*)0x7fff001fedae = t489;
    *(uint8_t*)0x7fff001fedad = t490;
    *(uint8_t*)0x7fff001fedac = t491;
    *(uint8_t*)0x7fff001fedab = t492;
    *(uint8_t*)0x7fff001fedaa = t493;
    *(uint8_t*)0x7fff001feda9 = t494;
    *(uint64_t*)0x7fff001feda8 = v4821;

    // 0x1423b6b62: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001feda7 = t495;
    *(uint8_t*)0x7fff001feda6 = t496;
    *(uint8_t*)0x7fff001feda5 = t497;
    *(uint8_t*)0x7fff001feda4 = t498;
    *(uint8_t*)0x7fff001feda3 = t499;
    *(uint8_t*)0x7fff001feda2 = t500;
    *(uint8_t*)0x7fff001feda1 = t501;
    *(uint64_t*)0x7fff001feda0 = v5565;

    // 0x1423b6b76: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed8f = t502;
    *(uint8_t*)0x7fff001fed8e = t503;
    *(uint8_t*)0x7fff001fed8d = t504;
    *(uint8_t*)0x7fff001fed8c = t505;
    *(uint8_t*)0x7fff001fed8b = t506;
    *(uint8_t*)0x7fff001fed8a = t507;
    *(uint8_t*)0x7fff001fed89 = t508;
    *(uint64_t*)0x7fff001fed88 = v5598;

    // 0x1423b6b7e: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed7f = t509;
    *(uint8_t*)0x7fff001fed7e = t510;
    *(uint8_t*)0x7fff001fed7d = t511;
    *(uint8_t*)0x7fff001fed7c = t512;
    *(uint8_t*)0x7fff001fed7b = t513;
    *(uint8_t*)0x7fff001fed7a = t514;
    *(uint8_t*)0x7fff001fed79 = t515;
    *(uint64_t*)0x7fff001fed78 = v5613;

    // 0x1423b6b8f: mov edx, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x1423b6b92: and edx, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x1423b6b99: mov ecx, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x1423b6b9c: and ecx, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1423b6b9e: add ecx, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1423b6ba0: add eax, r12d
    *(bytes<0>*)<sym> = t520;

    // 0x1423b6ba3: and eax, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1423b6ba5: neg ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1423b6ba7: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t523;

    // 0x1423b6bab: add esi, 0x3538ff11
    *(bytes<0>*)<sym> = t524;

    // 0x1423b6bb1: and esi, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x1423b6bba: mov r10d, r14d
    *(bytes<0>*)<sym> = t526;

    // 0x1423b6bbd: and r10d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x1423b6bc7: and r11d, 0x4751d7c
    *(bytes<0>*)<sym> = t528;

    // 0x1423b6bd0: cmp esi, eax
    *(bytes<0>*)<sym> = t529;

    // 0x1423b6bd5: cmp eax, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1423b6bd7: adc r14d, 0x23a8ebe
    *(bytes<0>*)<sym> = t531;

    // 0x1423b6be1: sub eax, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x1423b6be4: sub eax, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1423b6bef: and edx, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x1423b6bf1: and r14d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x1423b6c06: cmp edx, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x1423b6c26: mov qword ptr [rdx + rbp], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v5887;

    // 0x1423b6c2a: or r11d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x1423b6c37: cmp r14d, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x1423b6c44: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t539;
    *(uint8_t*)0x7fff001fee46 = t540;
    *(uint8_t*)0x7fff001fee45 = t541;
    *(uint8_t*)0x7fff001fee44 = t542;
    *(uint8_t*)0x7fff001fee43 = t543;
    *(uint8_t*)0x7fff001fee42 = t544;
    *(uint8_t*)0x7fff001fee41 = t545;
    *(uint64_t*)0x7fff001fee40 = v5941;

    // 0x1423b6c4d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t546;
    *(uint8_t*)0x7fff001fee4e = t547;
    *(uint8_t*)0x7fff001fee4d = t548;
    *(uint8_t*)0x7fff001fee4c = t549;
    *(uint8_t*)0x7fff001fee4b = t550;
    *(uint8_t*)0x7fff001fee4a = t551;
    *(uint8_t*)0x7fff001fee49 = t552;
    *(uint64_t*)0x7fff001fee48 = v5954;

    // 0x1423b6c57: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t553;
    *(uint8_t*)0x7fff001fee8e = t554;
    *(uint8_t*)0x7fff001fee8d = t555;
    *(uint8_t*)0x7fff001fee8c = t556;
    *(uint8_t*)0x7fff001fee8b = t557;
    *(uint8_t*)0x7fff001fee8a = t558;
    *(uint8_t*)0x7fff001fee89 = t559;
    *(uint64_t*)0x7fff001fee88 = v5967;

    // 0x1423b6c61: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t560;
    *(uint8_t*)0x7fff001feece = t561;
    *(uint8_t*)0x7fff001feecd = t562;
    *(uint8_t*)0x7fff001feecc = t563;
    *(uint8_t*)0x7fff001feecb = t564;
    *(uint8_t*)0x7fff001feeca = t565;
    *(uint8_t*)0x7fff001feec9 = t566;
    *(uint64_t*)0x7fff001feec8 = v5980;

    // 0x1423b6c71: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t567;
    *(uint8_t*)0x7fff001fef2e = t568;
    *(uint8_t*)0x7fff001fef2d = t569;
    *(uint8_t*)0x7fff001fef2c = t570;
    *(uint8_t*)0x7fff001fef2b = t571;
    *(uint8_t*)0x7fff001fef2a = t572;
    *(uint8_t*)0x7fff001fef29 = t573;
    *(uint64_t*)0x7fff001fef28 = v5993;

    // 0x1423b6c79: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v5490;

    // 0x1423b6c81: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t581;
    *(uint8_t*)0x7fff001fef66 = t582;
    *(uint8_t*)0x7fff001fef65 = t583;
    *(uint8_t*)0x7fff001fef64 = t584;
    *(uint8_t*)0x7fff001fef63 = t585;
    *(uint8_t*)0x7fff001fef62 = t586;
    *(uint8_t*)0x7fff001fef61 = t587;
    *(uint64_t*)0x7fff001fef60 = v5539;

    // 0x1423b6c9d: movzx ecx, bl
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x1423b6ce1: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t590;
    *(uint8_t*)0x7fff001fefb6 = t591;
    *(uint8_t*)0x7fff001fefb5 = t592;
    *(uint8_t*)0x7fff001fefb4 = t593;
    *(uint8_t*)0x7fff001fefb3 = t594;
    *(uint8_t*)0x7fff001fefb2 = t595;
    *(uint8_t*)0x7fff001fefb1 = t596;
    *(uint64_t*)0x7fff001fefb0 = v6153;

    // 0x1423b6d25: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v6218;

    // 0x140451507: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x14045150c;

    // 0x140451514: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x140451518;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t604;
    *(uint8_t*)0x7fff001feff6 = t605;
    *(uint8_t*)0x7fff001feff5 = t606;
    *(uint8_t*)0x7fff001feff4 = t607;
    *(uint8_t*)0x7fff001feff3 = t608;
    *(uint8_t*)0x7fff001feff2 = t609;
    *(uint8_t*)0x7fff001feff1 = t610;
    *(uint64_t*)0x7fff001feff0 = v6435;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t611;
    *(uint8_t*)0x7fff001fefee = t612;
    *(uint8_t*)0x7fff001fefed = t613;
    *(uint8_t*)0x7fff001fefec = t614;
    *(uint8_t*)0x7fff001fefeb = t615;
    *(uint8_t*)0x7fff001fefea = t616;
    *(uint8_t*)0x7fff001fefe9 = t617;
    *(uint64_t*)0x7fff001fefe8 = v6465;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xadde58064a33113f: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t618;
    *(uint8_t*)0x6041cf61267b226 = t618;

    // 0xadde58064a331141: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t619;
    *(uint8_t*)0x6041cf61267b226 = t619;

    // 0xadde58064a331143: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t620;
    *(uint8_t*)0x6041cf61267b226 = t620;

    // 0xadde58064a331145: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t621;
    *(uint8_t*)0x6041cf61267b226 = t621;

    // 0xadde58064a331147: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t622;
    *(uint8_t*)0x6041cf61267b226 = t622;

    // 0xadde58064a331149: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t623;
    *(uint8_t*)0x6041cf61267b226 = t623;

    // 0xadde58064a33114b: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t624;
    *(uint8_t*)0x6041cf61267b226 = t624;

    // 0xadde58064a33114d: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t625;
    *(uint8_t*)0x6041cf61267b226 = t625;

    // 0xadde58064a33114f: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t626;
    *(uint8_t*)0x6041cf61267b226 = t626;

    // 0xadde58064a331151: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t627;
    *(uint8_t*)0x6041cf61267b226 = t627;

    // 0xadde58064a331153: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t628;
    *(uint8_t*)0x6041cf61267b226 = t628;

    // 0xadde58064a331155: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t629;
    *(uint8_t*)0x6041cf61267b226 = t629;

    // 0xadde58064a331157: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t630;
    *(uint8_t*)0x6041cf61267b226 = t630;

    // 0xadde58064a331159: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t631;
    *(uint8_t*)0x6041cf61267b226 = t631;

    // 0xadde58064a33115b: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t632;
    *(uint8_t*)0x6041cf61267b226 = t632;

    // 0xadde58064a33115d: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t633;
    *(uint8_t*)0x6041cf61267b226 = t633;

    // 0xadde58064a33115f: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t634;
    *(uint8_t*)0x6041cf61267b226 = t634;

    // 0xadde58064a331161: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t635;
    *(uint8_t*)0x6041cf61267b226 = t635;

    // 0xadde58064a331163: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t636;
    *(uint8_t*)0x6041cf61267b226 = t636;

    // 0xadde58064a331165: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t637;
    *(uint8_t*)0x6041cf61267b226 = t637;

    // 0xadde58064a331167: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t638;
    *(uint8_t*)0x6041cf61267b226 = t638;

    // 0xadde58064a331169: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t639;
    *(uint8_t*)0x6041cf61267b226 = t639;

    // 0xadde58064a33116b: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t640;
    *(uint8_t*)0x6041cf61267b226 = t640;

    // 0xadde58064a33116d: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t641;
    *(uint8_t*)0x6041cf61267b226 = t641;

    // 0xadde58064a33116f: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t642;
    *(uint8_t*)0x6041cf61267b226 = t642;

    // 0xadde58064a331171: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t643;
    *(uint8_t*)0x6041cf61267b226 = t643;

    // 0xadde58064a331173: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t644;
    *(uint8_t*)0x6041cf61267b226 = t644;

    // 0xadde58064a331175: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t645;
    *(uint8_t*)0x6041cf61267b226 = t645;

    // 0xadde58064a331177: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t646;
    *(uint8_t*)0x6041cf61267b226 = t646;

    // 0xadde58064a331179: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t647;
    *(uint8_t*)0x6041cf61267b226 = t647;

    // 0xadde58064a33117b: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t648;
    *(uint8_t*)0x6041cf61267b226 = t648;

    // 0xadde58064a33117d: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t649;
    *(uint8_t*)0x6041cf61267b226 = t649;

    // 0xadde58064a33117f: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t650;
    *(uint8_t*)0x6041cf61267b226 = t650;

    // 0xadde58064a331181: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t651;
    *(uint8_t*)0x6041cf61267b226 = t651;

    // 0xadde58064a331183: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t652;
    *(uint8_t*)0x6041cf61267b226 = t652;

    // 0xadde58064a331185: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t653;
    *(uint8_t*)0x6041cf61267b226 = t653;

    // 0xadde58064a331187: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t654;
    *(uint8_t*)0x6041cf61267b226 = t654;

    // 0xadde58064a331189: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t655;
    *(uint8_t*)0x6041cf61267b226 = t655;

    // 0xadde58064a33118b: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t656;
    *(uint8_t*)0x6041cf61267b226 = t656;

    // 0xadde58064a33118d: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t657;
    *(uint8_t*)0x6041cf61267b226 = t657;

    // 0xadde58064a33118f: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t658;
    *(uint8_t*)0x6041cf61267b226 = t658;

    // 0xadde58064a331191: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t659;
    *(uint8_t*)0x6041cf61267b226 = t659;

    // 0xadde58064a331193: add byte ptr [rax], al
    *(uint8_t*)0x6041cf61267b226 = t660;
    *(uint8_t*)0x6041cf61267b226 = t660;
```
