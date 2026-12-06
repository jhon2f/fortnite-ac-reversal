# Devirtualized pseudocode — chain driver_1403aa9b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aa9b2` |
| seed | `0x5cd0e4077b386568` |
| insns_emulated | `4000` |
| expected_insns | `830` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4749e42421f719a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 792 |
| raw mem_writes | 7207 |
| stmts after lifting | 7999 |
| constant-only writes before fold | 7266 |
| constant-only writes after fold  | 7266 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 6715 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x4749e42421f5952
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4749e42421f719c
```

## CSE common sub-expressions

```
    t1 = (v3808 ^ v3806)
    t2 = (v3810 * v3806)
    t3 = (v3821 >> 0x3c)
    t4 = (v3830 >> 0x20)
    t5 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
    t6 = (v3848 ^ v3846)
    t7 = (v3850 * v3846)
    t8 = (v3861 >> 0x3c)
    t9 = (v3870 >> 0x20)
   t10 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
   t11 = (v3839 ^ v3817)
   t12 = (v3886 * v3806)
   t13 = (v3879 ^ v3857)
   t14 = (v3897 * v3846)
   t15 = (v3910 ^ v3908)
   t16 = (v3912 * v3908)
   t17 = (v3923 >> 0x3c)
   t18 = (v3932 >> 0x20)
   t19 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t20 = (v3941 ^ v3919)
   t21 = (v3948 * v3908)
   t22 = (v3955 ^ v3893)
   t23 = (v3968 ^ v3966)
   t24 = (v3970 * v3966)
   t25 = (v3981 >> 0x3c)
   t26 = (v3990 >> 0x20)
   t27 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t28 = (v4006 ^ v3959)
   t29 = (v3999 ^ v3977)
   t30 = (v4015 * v3966)
   t31 = (v4022 ^ v3893)
   t32 = (v4033 ^ v4026)
   t33 = (v3904 ^ v3893)
   t34 = (v4060 + v4042)
   t35 = (v4035 | v4008)
   t36 = concat(0x0, ((v4082 == 1) ? 0x1 : 0x0))
   t37 = (v4088 ^ v4086)
   t38 = (v4090 * v4086)
   t39 = (v4101 >> 0x3c)
   t40 = (v4110 >> 0x20)
   t41 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t42 = (v4119 ^ v4097)
   t43 = (v4126 * v4086)
   t44 = (v4133 ^ v3893)
   t45 = concat(0x0, ((v4159 == 1) ? 0x1 : 0x0))
   t46 = (v4167 ^ v4165)
   t47 = (v4169 * v4165)
   t48 = (v4180 >> 0x3c)
   t49 = (v4189 >> 0x20)
   t50 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t51 = zext<?>(v4205)
   t52 = (v4198 ^ v4176)
   t53 = (v4224 * v4165)
   t54 = (v4237 ^ v4235)
   t55 = (v4239 * v4235)
   t56 = (v4250 >> 0x3c)
   t57 = (v4259 >> 0x20)
   t58 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t59 = (v4268 ^ v4246)
   t60 = (v4275 * v4235)
   t61 = (v4282 ^ v4231)
   t62 = (v4293 ^ v4286)
   t63 = (v4317 ^ v4315)
   t64 = (v4319 * v4315)
   t65 = (v4330 >> 0x3c)
   t66 = (v4339 >> 0x20)
   t67 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
   t68 = (v4348 ^ v4326)
   t69 = (v4355 * v4315)
   t70 = (v4362 ^ v4231)
   t71 = (v4375 ^ v4373)
   t72 = (v4377 * v4373)
   t73 = (v4388 >> 0x3c)
   t74 = (v4397 >> 0x20)
   t75 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t76 = (v4413 ^ v4366)
   t77 = (v4406 ^ v4384)
   t78 = (v4435 * v4373)
   t79 = (v4442 ^ v4231)
   t80 = (v4453 ^ v4446)
   t81 = (v4062 * v4206)
   t82 = (v4503 - v4475)
   t83 = (v4517 | v4302)
   t84 = (v4519 | v4462)
   t85 = concat(0x0, ((v4538 == 1) ? 0x1 : 0x0))
   t86 = (v3804 ^ v4544)
   t87 = (v4546 * v4544)
   t88 = (v4557 >> 0x3c)
   t89 = (v4566 >> 0x20)
   t90 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t91 = (v4575 ^ v4553)
   t92 = (v4600 * v4544)
   t93 = (v4607 ^ v4231)
   t94 = (v4611 - v4618)
   t95 = (v4634 + v4626)
   t96 = (v4867 - v4656)
   t97 = (v5080 - v4656)
   t98 = (v5166 + v5116)
   t99 = (v5346 - v5338)
  t100 = (v5623 - v4656)
  t101 = (v5657 + v5649)
  t102 = (v5338 + v5424)
  t103 = (v5683 + v5675)
  t104 = (v5749 & v5439)
  t105 = (v5751 + v5751)
  t106 = (v5766 + v5439)
  t107 = (v5768 - v5758)
  t108 = (v5437 - v5786)
  t109 = (v5832 & v5830)
  t110 = (v5776 & v5830)
  t111 = (v5848 >> 0x26)
  t112 = (v5857 >> 0x25)
  t113 = zext<?>(v5866)
  t114 = zext<?>(v5882)
  t115 = (v5778 & v5830)
  t116 = zext<?>(v5906)
  t117 = zext<?>(v5915)
  t118 = (v5916 << 0x26)
  t119 = (v5891 - v5800)
  t120 = (v5931 + v5924)
  t121 = zext<?>(v5958)
  t122 = zext<?>(v5961)
  t123 = zext<?>(v5969)
  t124 = zext<?>(v5980)
  t125 = zext<?>(v5985)
  t126 = zext<?>(v5993)
  t127 = zext<?>(v6002)
  t128 = zext<?>(v6011)
  t129 = zext<?>(v6020)
  t130 = (v6030 >> 0x1d)
  t131 = (v6039 >> 0x1c)
  t132 = zext<?>(v6048)
  t133 = concat(0x0, ((v6065 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6090)
  t136 = zext<?>(v6101)
  t137 = zext<?>(v6106)
  t138 = zext<?>(v6114)
  t139 = zext<?>(v6123)
  t140 = zext<?>(v6132)
  t141 = (v6124 << 0x1d)
  t142 = (v6021 | v6140)
  t143 = (v6154 >> 0x3a)
  t144 = (v5439 >> 0x39)
  t145 = concat(extract<63:8>(v6163), (extract<7:0>(v6163) & 0xb))
  t146 = concat(0x1cd61d, ((v6179 == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v6091), ((v6192 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v6065 == 1) ? 0x1 : 0x0) & ((v6192 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((v6065 == 1) ? 0x1 : 0x0) & ((v6192 == 1) ? 0x1 : 0x0)) | ((v6179 == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v6107), (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6220)
  t152 = zext<?>(v6229)
  t153 = concat(extract<63:8>(v6091), ((v6243 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, ((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, (((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0)) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, ((((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0)) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6163) & 0xb)))
  t157 = concat(0x0, (((((v6065 == 1) ? 0x1 : 0x0) & ((v6192 == 1) ? 0x1 : 0x0)) | ((v6179 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6156)))
  t158 = concat(0x0, ((((((v6065 == 1) ? 0x1 : 0x0) & ((v6192 == 1) ? 0x1 : 0x0)) | ((v6179 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6156)) - ((((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0)) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6163) & 0xb))))
  t159 = (v6147 & v6285)
  t160 = concat(0x0, (((((((v6065 == 1) ? 0x1 : 0x0) & ((v6192 == 1) ? 0x1 : 0x0)) | ((v6179 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6156)) - ((((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0)) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6163) & 0xb))) + 0x5))
  t161 = zext<?>(v6303)
  t162 = (v6304 << 0x3a)
  t163 = (v6287 - v5800)
  t164 = (v6313 + v6306)
  t165 = (v6444 | v4415)
  t166 = (v6461 - v6459)
  t167 = concat(extract<63:8>(v6230), 0x1)
  t168 = (v6446 | v4295)
  t169 = concat(extract<63:8>(v6345), ((v6485 == 0) ? 0x1 : 0x0))
  t170 = (v6539 - v6546)
  t171 = (v6556 + v6548)
  t172 = concat(extract<63:8>(v6345), (((v6485 == 0) ? 0x1 : 0x0) | 0x1))
  t173 = concat(extract<63:8>(v6345), ((((v6485 == 0) ? 0x1 : 0x0) | 0x1) & 0x4b))
  t174 = zext<?>(v6594)
  t175 = (v6606 * v6463)
  t176 = (v6613 + v6459)
  t177 = (v6636 - v6546)
  t178 = (v6687 - v6685)
  t179 = (v6697 + v6689)
  t180 = (v5616 - v6685)
  t181 = (v6729 + v6721)
  t182 = (v6685 + v5424)
  t183 = (v6759 + v6751)
  t184 = (v6790 * v6792)
  t185 = (v6798 + v6794)
  t186 = (v6820 + v6812)
  t187 = (v6834 + v6788)
  t188 = (v6856 + v6848)
  t189 = (v6792 * v6788)
  t190 = (v6874 + v6788)
  t191 = (v6870 + v3690)
  t192 = (v6942 + v6934)
  t193 = (v6944 + v5710)
  t194 = extract<63:56>(v2048)
  t195 = extract<55:48>(v2048)
  t196 = extract<47:40>(v2048)
  t197 = extract<39:32>(v2048)
  t198 = extract<31:24>(v2048)
  t199 = extract<23:16>(v2048)
  t200 = extract<15:8>(v2048)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2054)
  t209 = extract<55:48>(v2054)
  t210 = extract<47:40>(v2054)
  t211 = extract<39:32>(v2054)
  t212 = extract<31:24>(v2054)
  t213 = extract<23:16>(v2054)
  t214 = extract<15:8>(v2054)
  t215 = extract<63:56>(v2058)
  t216 = extract<55:48>(v2058)
  t217 = extract<47:40>(v2058)
  t218 = extract<39:32>(v2058)
  t219 = extract<31:24>(v2058)
  t220 = extract<23:16>(v2058)
  t221 = extract<15:8>(v2058)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2053)
  t237 = extract<55:48>(v2053)
  t238 = extract<47:40>(v2053)
  t239 = extract<39:32>(v2053)
  t240 = extract<31:24>(v2053)
  t241 = extract<23:16>(v2053)
  t242 = extract<15:8>(v2053)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2057)
  t251 = extract<55:48>(v2057)
  t252 = extract<47:40>(v2057)
  t253 = extract<39:32>(v2057)
  t254 = extract<31:24>(v2057)
  t255 = extract<23:16>(v2057)
  t256 = extract<15:8>(v2057)
  t257 = extract<63:56>(v2403)
  t258 = extract<55:48>(v2403)
  t259 = extract<47:40>(v2403)
  t260 = extract<39:32>(v2403)
  t261 = extract<31:24>(v2403)
  t262 = extract<23:16>(v2403)
  t263 = extract<15:8>(v2403)
  t264 = extract<63:56>(v2059)
  t265 = extract<55:48>(v2059)
  t266 = extract<47:40>(v2059)
  t267 = extract<39:32>(v2059)
  t268 = extract<31:24>(v2059)
  t269 = extract<23:16>(v2059)
  t270 = extract<15:8>(v2059)
  t271 = extract<63:56>(v2049)
  t272 = extract<55:48>(v2049)
  t273 = extract<47:40>(v2049)
  t274 = extract<39:32>(v2049)
  t275 = extract<31:24>(v2049)
  t276 = extract<23:16>(v2049)
  t277 = extract<15:8>(v2049)
  t278 = extract<63:56>(v4042)
  t279 = extract<55:48>(v4042)
  t280 = extract<47:40>(v4042)
  t281 = extract<39:32>(v4042)
  t282 = extract<31:24>(v4042)
  t283 = extract<23:16>(v4042)
  t284 = extract<15:8>(v4042)
  t285 = (v4137 - v4144)
  t286 = (extract<31:0>(v4163) & extract<31:0>(v4084))
  t287 = extract<63:56>(v4206)
  t288 = extract<55:48>(v4206)
  t289 = extract<47:40>(v4206)
  t290 = extract<39:32>(v4206)
  t291 = extract<31:24>(v4205)
  t292 = extract<23:16>(v4205)
  t293 = extract<15:8>(v4205)
  t294 = extract<63:56>(v4295)
  t295 = extract<55:48>(v4295)
  t296 = extract<47:40>(v4295)
  t297 = extract<39:32>(v4295)
  t298 = extract<31:24>(v4295)
  t299 = extract<23:16>(v4295)
  t300 = extract<15:8>(v4295)
  t301 = extract<63:56>(v4415)
  t302 = extract<55:48>(v4415)
  t303 = extract<47:40>(v4415)
  t304 = extract<39:32>(v4415)
  t305 = extract<31:24>(v4415)
  t306 = extract<23:16>(v4415)
  t307 = extract<15:8>(v4415)
  t308 = extract<63:56>(v4455)
  t309 = extract<55:48>(v4455)
  t310 = extract<47:40>(v4455)
  t311 = extract<39:32>(v4455)
  t312 = extract<31:24>(v4455)
  t313 = extract<23:16>(v4455)
  t314 = extract<15:8>(v4455)
  t315 = extract<63:56>(v4656)
  t316 = extract<55:48>(v4656)
  t317 = extract<47:40>(v4656)
  t318 = extract<39:32>(v4656)
  t319 = extract<31:24>(v4656)
  t320 = extract<23:16>(v4656)
  t321 = extract<15:8>(v4656)
  t322 = extract<63:56>(v5441)
  t323 = extract<55:48>(v5441)
  t324 = extract<47:40>(v5441)
  t325 = extract<39:32>(v5441)
  t326 = extract<31:24>(v5441)
  t327 = extract<23:16>(v5441)
  t328 = extract<15:8>(v5441)
  t329 = extract<63:56>(v5454)
  t330 = extract<55:48>(v5454)
  t331 = extract<47:40>(v5454)
  t332 = extract<39:32>(v5454)
  t333 = extract<31:24>(v5454)
  t334 = extract<23:16>(v5454)
  t335 = extract<15:8>(v5454)
  t336 = extract<63:56>(v5467)
  t337 = extract<55:48>(v5467)
  t338 = extract<47:40>(v5467)
  t339 = extract<39:32>(v5467)
  t340 = extract<31:24>(v5467)
  t341 = extract<23:16>(v5467)
  t342 = extract<15:8>(v5467)
  t343 = extract<63:56>(v5710)
  t344 = extract<55:48>(v5710)
  t345 = extract<47:40>(v5710)
  t346 = extract<39:32>(v5710)
  t347 = extract<31:24>(v5710)
  t348 = extract<23:16>(v5710)
  t349 = extract<15:8>(v5710)
  t350 = (extract<31:0>(v5859) & 0x38cf359)
  t351 = (v5841 - v5834)
  t352 = (extract<31:0>(v5850) + zext<?>(v5876))
  t353 = (v5841 - v5891)
  t354 = (v5882 - (v5866 + zext<?>(v5900)))
  t355 = (v5906 + 0x1c679ac)
  t356 = extract<31:0>(v5439)
  t357 = (v5958 & 0xdc18ec1)
  t358 = (v5961 + v5961)
  t359 = extract<31:0>((v5439 + v5978))
  t360 = (v5980 & 0x1fffffff)
  t361 = -(v5969)
  t362 = (v5993 + extract<31:0>(v5439))
  t363 = (v6002 + 0x1dc18ec1)
  t364 = (v6011 & 0x1fffffff)
  t365 = (extract<31:0>(v6041) & 0x19ac3a4b)
  t366 = (v5985 - 0x1dc18ec1)
  t367 = (v6020 - v5985)
  t368 = (extract<31:0>(v6032) + extract<31:0>(v6071))
  t369 = extract<31:0>((v6091 + v6099))
  t370 = (v6101 & 0x1fffffff)
  t371 = (v6101 - v6048)
  t372 = (v6114 - extract<31:0>(v6088))
  t373 = (0x1fffffff & v6123)
  t374 = (v6106 - 0x1cd61d25)
  t375 = (v6090 & 0x1fffffff)
  t376 = (v6132 - v6106)
  t377 = (v6048 + extract<31:0>(v6088))
  t378 = -(v6220)
  t379 = (v6229 & 0x1fffffff)
  t380 = (((((((v6065 == 1) ? 0x1 : 0x0) & ((v6192 == 1) ? 0x1 : 0x0)) | ((v6179 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6156)) - ((((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6243 == 1) ? 0x1 : 0x0)) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6163) & 0xb))) + 0x5)
  t381 = zext<?>(v6302)
  t382 = extract<63:56>(v6489)
  t383 = extract<55:48>(v6489)
  t384 = extract<47:40>(v6489)
  t385 = extract<39:32>(v6489)
  t386 = extract<31:24>(v6489)
  t387 = extract<23:16>(v6489)
  t388 = extract<15:8>(v6489)
  t389 = extract<63:56>(v6345)
  t390 = extract<55:48>(v6345)
  t391 = extract<47:40>(v6345)
  t392 = extract<39:32>(v6345)
  t393 = extract<31:24>(v6345)
  t394 = extract<23:16>(v6345)
  t395 = extract<15:8>(v6345)
  t396 = ((((v6485 == 0) ? 0x1 : 0x0) | 0x1) & 0x4b)
  t397 = zext<?>(v6593)
  t398 = extract<63:56>(v6617)
  t399 = extract<55:48>(v6617)
  t400 = extract<47:40>(v6617)
  t401 = extract<39:32>(v6617)
  t402 = extract<31:24>(v6617)
  t403 = extract<23:16>(v6617)
  t404 = extract<15:8>(v6617)
  t405 = extract<63:56>(v6666)
  t406 = extract<55:48>(v6666)
  t407 = extract<47:40>(v6666)
  t408 = extract<39:32>(v6666)
  t409 = extract<31:24>(v6666)
  t410 = extract<23:16>(v6666)
  t411 = extract<15:8>(v6666)
  t412 = extract<63:56>(v6769)
  t413 = extract<55:48>(v6769)
  t414 = extract<47:40>(v6769)
  t415 = extract<39:32>(v6769)
  t416 = extract<31:24>(v6769)
  t417 = extract<23:16>(v6769)
  t418 = extract<15:8>(v6769)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b49eea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425992e2: mov rbp, rsp
    rbp = v2783;

    // 0x1425992ec: mov r15, r12
    r15 = v2673;

    // 0x1425992ef: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x14259932c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14259937d: add rdx, r11
    rdx = v2811;

    // 0x1425993cb: mov r9, rax
    r9 = v2993;

    // 0x142599411: sub rdi, r11
    rdi = v3134;

    // 0x142599414: add r11, r8
    r11 = v2864;

    // 0x142599417: sub rdi, rdx
    rdi = v3142;

    // 0x14259941a: add r11, rdx
    r11 = v3150;

    // 0x142599428: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142599430: mov rsi, r9
    rsi = v3189;

    // 0x142599441: mov rax, rsi
    rax = v3193;

    // 0x142599447: mov rcx, rax
    rcx = v3204;

    // 0x14259944a: add r11, rdi
    r11 = v3166;

    // 0x142599482: add rax, rcx
    rax = v3209;

    // 0x1425994b5: mov rcx, rax
    rcx = v3294;

    // 0x1425994c0: mov r10, rax
    r10 = v3294;

    // 0x1425994f5: mov r11, rax
    r11 = v3294;

    // 0x142599553: mov rdx, rax
    rdx = v3649;

    // 0x142599560: mov r12, r14
    r12 = v2807;

    // 0x142599577: mov rax, qword ptr [r15 + 0xc0]
    rax = v2390;

    // 0x142599588: mov rsi, rdx
    rsi = v3656;

    // 0x1425995a5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2918;

    // 0x1425995ad: sub rdx, rcx
    rdx = v3741;

    // 0x1425995c1: add rdi, rsi
    rdi = v3711;

    // 0x1425995c4: add rdi, rcx
    rdi = v3777;

    // 0x1425995cb: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x1425995d9: mov rdi, rax
    rdi = v3804;

    // 0x1425995dc: xor rdi, rdx
    rdi = t1;

    // 0x1425995df: imul rdi, rdx
    rdi = t2;

    // 0x1425995e3: mov rcx, rdi
    rcx = v3817;

    // 0x1425995e6: shr rcx, 0x3c
    rcx = t3;

    // 0x1425995ea: mov rsi, rdi
    rsi = v3817;

    // 0x1425995ed: shr rsi, 0x20
    rsi = t4;

    // 0x1425995f1: shr rsi, cl
    rsi = t5;

    // 0x1425995fe: mov r10, rax
    r10 = v3804;

    // 0x142599601: xor r10, r9
    r10 = t6;

    // 0x142599604: imul r10, r9
    r10 = t7;

    // 0x142599608: mov rcx, r10
    rcx = v3857;

    // 0x14259960b: shr rcx, 0x3c
    rcx = t8;

    // 0x14259960f: mov r8, r10
    r8 = v3857;

    // 0x142599612: shr r8, 0x20
    r8 = t9;

    // 0x142599616: shr r8, cl
    r8 = t10;

    // 0x142599619: xor rsi, rdi
    rsi = t11;

    // 0x14259961c: imul rsi, rdx
    rsi = t12;

    // 0x142599620: xor r8, r10
    r8 = t13;

    // 0x142599623: imul r8, r9
    r8 = t14;

    // 0x142599631: mov r9, rax
    r9 = v3804;

    // 0x142599634: xor r9, rdi
    r9 = t15;

    // 0x142599637: imul r9, rdi
    r9 = t16;

    // 0x14259963b: mov rcx, r9
    rcx = v3919;

    // 0x14259963e: shr rcx, 0x3c
    rcx = t17;

    // 0x142599642: mov rdx, r9
    rdx = v3919;

    // 0x142599645: shr rdx, 0x20
    rdx = t18;

    // 0x142599649: shr rdx, cl
    rdx = t19;

    // 0x14259964c: xor rdx, r9
    rdx = t20;

    // 0x14259964f: imul rdx, rdi
    rdx = t21;

    // 0x142599653: xor rdx, rsi
    rdx = t22;

    // 0x142599660: mov r9, rax
    r9 = v3804;

    // 0x142599663: xor r9, rdi
    r9 = t23;

    // 0x142599666: imul r9, rdi
    r9 = t24;

    // 0x14259966a: mov rcx, r9
    rcx = v3977;

    // 0x14259966d: shr rcx, 0x3c
    rcx = t25;

    // 0x142599671: mov r10, r9
    r10 = v3977;

    // 0x142599674: shr r10, 0x20
    r10 = t26;

    // 0x142599678: shr r10, cl
    r10 = t27;

    // 0x142599685: xor rcx, rdx
    rcx = t28;

    // 0x142599688: xor r10, r9
    r10 = t29;

    // 0x14259968b: imul r10, rdi
    r10 = t30;

    // 0x14259968f: xor r10, rsi
    r10 = t31;

    // 0x14259969c: xor r9, r10
    r9 = t32;

    // 0x14259969f: xor r8, rsi
    r8 = t33;

    // 0x1425996b3: add rdx, r8
    rdx = t34;

    // 0x1425996b8: or r9, rcx
    r9 = t35;

    // 0x1425996bb: sete dil
    rdi = t36;

    // 0x1425996c9: mov r10, rax
    r10 = v3804;

    // 0x1425996cc: xor r10, r9
    r10 = t37;

    // 0x1425996cf: imul r10, r9
    r10 = t38;

    // 0x1425996d3: mov rcx, r10
    rcx = v4097;

    // 0x1425996d6: shr rcx, 0x3c
    rcx = t39;

    // 0x1425996da: mov r11, r10
    r11 = v4097;

    // 0x1425996dd: shr r11, 0x20
    r11 = t40;

    // 0x1425996e1: shr r11, cl
    r11 = t41;

    // 0x1425996e4: xor r11, r10
    r11 = t42;

    // 0x1425996e7: imul r11, r9
    r11 = t43;

    // 0x1425996eb: xor r11, rsi
    r11 = t44;

    // 0x1425996fd: sete sil
    rsi = t45;

    // 0x142599701: mov r8, rsi
    r8 = v4161;

    // 0x14259970e: mov r10, rax
    r10 = v3804;

    // 0x142599711: xor r10, r9
    r10 = t46;

    // 0x142599714: imul r10, r9
    r10 = t47;

    // 0x142599718: mov rcx, r10
    rcx = v4176;

    // 0x14259971b: shr rcx, 0x3c
    rcx = t48;

    // 0x14259971f: mov rsi, r10
    rsi = v4176;

    // 0x142599722: shr rsi, 0x20
    rsi = t49;

    // 0x142599726: shr rsi, cl
    rsi = t50;

    // 0x142599729: and r8d, edi
    r8 = t51;

    // 0x142599733: xor rsi, r10
    rsi = t52;

    // 0x142599736: imul rsi, r9
    rsi = t53;

    // 0x142599744: mov r9, rax
    r9 = v3804;

    // 0x142599747: xor r9, rdi
    r9 = t54;

    // 0x14259974a: imul r9, rdi
    r9 = t55;

    // 0x14259974e: mov rcx, r9
    rcx = v4246;

    // 0x142599751: shr rcx, 0x3c
    rcx = t56;

    // 0x142599755: mov r10, r9
    r10 = v4246;

    // 0x142599758: shr r10, 0x20
    r10 = t57;

    // 0x14259975c: shr r10, cl
    r10 = t58;

    // 0x14259975f: xor r10, r9
    r10 = t59;

    // 0x142599762: imul r10, rdi
    r10 = t60;

    // 0x142599766: xor r10, rsi
    r10 = t61;

    // 0x142599773: xor rcx, r10
    rcx = t62;

    // 0x142599776: mov r14, rcx
    r14 = v4295;

    // 0x14259978a: mov r10, rax
    r10 = v3804;

    // 0x14259978d: xor r10, r9
    r10 = t63;

    // 0x142599790: imul r10, r9
    r10 = t64;

    // 0x142599794: mov rcx, r10
    rcx = v4326;

    // 0x142599797: shr rcx, 0x3c
    rcx = t65;

    // 0x14259979b: mov rdi, r10
    rdi = v4326;

    // 0x14259979e: shr rdi, 0x20
    rdi = t66;

    // 0x1425997a2: shr rdi, cl
    rdi = t67;

    // 0x1425997a5: xor rdi, r10
    rdi = t68;

    // 0x1425997a8: imul rdi, r9
    rdi = t69;

    // 0x1425997ac: xor rdi, rsi
    rdi = t70;

    // 0x1425997b9: mov r10, rax
    r10 = v3804;

    // 0x1425997bc: xor r10, r9
    r10 = t71;

    // 0x1425997bf: imul r10, r9
    r10 = t72;

    // 0x1425997c3: mov rcx, r10
    rcx = v4384;

    // 0x1425997c6: shr rcx, 0x3c
    rcx = t73;

    // 0x1425997ca: mov r11, r10
    r11 = v4384;

    // 0x1425997cd: shr r11, 0x20
    r11 = t74;

    // 0x1425997d1: shr r11, cl
    r11 = t75;

    // 0x1425997de: xor rcx, rdi
    rcx = t76;

    // 0x1425997e1: mov r15, rcx
    r15 = v4415;

    // 0x1425997eb: xor r11, r10
    r11 = t77;

    // 0x1425997ee: imul r11, r9
    r11 = t78;

    // 0x1425997f2: xor r11, rsi
    r11 = t79;

    // 0x1425997ff: xor rcx, r11
    rcx = t80;

    // 0x142599802: mov r10, rcx
    r10 = v4455;

    // 0x14259980c: imul rdx, r8
    rdx = t81;

    // 0x142599810: mov r8, r12
    r8 = v3660;

    // 0x142599816: mov r12, qword ptr [rbp - 0x18]
    r12 = v2849;

    // 0x14259982e: sub rdi, rdx
    rdi = t82;

    // 0x142599835: mov rcx, r15
    rcx = v4422;

    // 0x142599838: or rcx, r14
    rcx = t83;

    // 0x14259983e: or rcx, r10
    rcx = t84;

    // 0x142599841: sete r9b
    r9 = t85;

    // 0x142599845: mov r10, r9
    r10 = v4540;

    // 0x142599852: xor rax, r9
    rax = t86;

    // 0x142599855: imul rax, r9
    rax = t87;

    // 0x142599859: mov rcx, rax
    rcx = v4553;

    // 0x14259985c: shr rcx, 0x3c
    rcx = t88;

    // 0x142599860: mov r11, rax
    r11 = v4553;

    // 0x142599863: shr r11, 0x20
    r11 = t89;

    // 0x142599867: shr r11, cl
    r11 = t90;

    // 0x142599871: xor r11, rax
    r11 = t91;

    // 0x142599874: imul r11, r9
    r11 = t92;

    // 0x142599878: xor r11, rsi
    r11 = t93;

    // 0x14259987b: add rdi, rdx
    rdi = v4475;

    // 0x14259987e: sub r11, rdi
    r11 = t94;

    // 0x14259988b: add rax, r11
    rax = t95;

    // 0x142599892: add rax, rdi
    rax = v4618;

    // 0x142599895: mov r11, rax
    r11 = v4648;

    // 0x1425998a2: mov r13, qword ptr [rbp - 0x50]
    r13 = v3189;

    // 0x1425998a6: mov rsi, r13
    rsi = v4660;

    // 0x1425998a9: xor rsi, rax
    rsi = v4658;

    // 0x1425998b0: mov rcx, rsi
    rcx = v4671;

    // 0x1425998b7: mov rdx, rsi
    rdx = v4671;

    // 0x1425998ce: mov r9, r13
    r9 = v4660;

    // 0x1425998d1: xor r9, rdi
    r9 = v4707;

    // 0x1425998d8: mov rcx, r9
    rcx = v4718;

    // 0x1425998df: mov rsi, r9
    rsi = v4718;

    // 0x142599901: mov rdi, r13
    rdi = v4660;

    // 0x142599904: xor rdi, rax
    rdi = v4769;

    // 0x14259990b: mov rcx, rdi
    rcx = v4780;

    // 0x142599912: mov r9, rdi
    r9 = v4780;

    // 0x142599940: mov rsi, rbx
    rsi = v3749;

    // 0x142599946: mov r10, r8
    r10 = v4479;

    // 0x142599957: sub r8, r11
    r8 = t96;

    // 0x142599965: mov rbx, r8
    rbx = v4890;

    // 0x14259997b: mov rdi, r13
    rdi = v4660;

    // 0x14259997e: xor rdi, rsi
    rdi = v4912;

    // 0x142599985: mov rcx, rdi
    rcx = v4923;

    // 0x14259998c: mov r9, rdi
    r9 = v4923;

    // 0x1425999b3: mov r8, rsi
    r8 = v4987;

    // 0x1425999c0: mov rdi, r13
    rdi = v4660;

    // 0x1425999c3: xor rdi, rsi
    rdi = v4991;

    // 0x1425999ca: mov rcx, rdi
    rcx = v5002;

    // 0x1425999d1: mov r9, rdi
    r9 = v5002;

    // 0x1425999f6: mov rax, r9
    rax = v5062;

    // 0x1425999f9: mov r15, r11
    r15 = v4656;

    // 0x142599a00: sub rax, r11
    rax = t97;

    // 0x142599a03: mov r12, rbx
    r12 = v4894;

    // 0x142599a0a: sub rax, rbx
    rax = v5095;

    // 0x142599a17: mov r11, qword ptr [rbp - 0x10]
    r11 = v2993;

    // 0x142599a1b: mov rdi, r11
    rdi = v5126;

    // 0x142599a25: mov rcx, rdi
    rcx = v5137;

    // 0x142599a2c: mov rdx, rdi
    rdx = v5137;

    // 0x142599a40: add r14, rax
    r14 = t98;

    // 0x142599a54: mov rdi, r11
    rdi = v5126;

    // 0x142599a5e: mov rcx, rdi
    rcx = v5198;

    // 0x142599a65: mov rsi, rdi
    rsi = v5198;

    // 0x142599a90: mov rdi, r11
    rdi = v5126;

    // 0x142599a9a: mov rcx, rdi
    rcx = v5265;

    // 0x142599aa1: mov r9, rdi
    r9 = v5265;

    // 0x142599ac9: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2987;

    // 0x142599ad7: add rdx, r15
    rdx = v5082;

    // 0x142599ae4: sub rdi, rdx
    rdi = t99;

    // 0x142599b03: mov rax, r11
    rax = v5126;

    // 0x142599b0d: mov rcx, rax
    rcx = v5393;

    // 0x142599b14: mov r13, rax
    r13 = v5393;

    // 0x142599b1e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2805;

    // 0x142599b22: mov r8, qword ptr [rcx]
    r8 = v2710;

    // 0x142599b29: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x142599b2d: mov r8, qword ptr [rcx + 0x88]
    r8 = v2058;

    // 0x142599b34: mov r10, qword ptr [rcx + 0x100]
    r10 = v2055;

    // 0x142599b3f: mov r10, qword ptr [rcx + 0x158]
    r10 = v2059;

    // 0x142599b4d: mov r10, qword ptr [rcx + 0x170]
    r10 = v2049;

    // 0x142599b5b: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x142599b70: mov r11, qword ptr [rbp - 0x30]
    r11 = v3211;

    // 0x142599b74: mov r10, qword ptr [rbp - 0x28]
    r10 = v3785;

    // 0x142599b9b: mov r10, rcx
    r10 = v5552;

    // 0x142599ba8: mov r9, qword ptr [rbp - 0x10]
    r9 = v2993;

    // 0x142599bb3: mov rcx, r9
    rcx = v5567;

    // 0x142599bba: mov r12, r9
    r12 = v5567;

    // 0x142599bd4: mov rax, r12
    rax = v5616;

    // 0x142599bd7: sub rax, qword ptr [rbp - 0x68]
    rax = t100;

    // 0x142599bdb: sub rax, qword ptr [rbp - 0x70]
    rax = v5625;

    // 0x142599bdf: sub rax, r14
    rax = v5633;

    // 0x142599be2: sub rax, rdi
    rax = v5641;

    // 0x142599bef: add rcx, rax
    rcx = t101;

    // 0x142599bf2: add rdx, qword ptr [rbp - 0x48]
    rdx = t102;

    // 0x142599bf6: add rdx, rdi
    rdx = v5667;

    // 0x142599c03: add rax, rdx
    rax = t103;

    // 0x142599c0a: mov r14, r10
    r14 = v5598;

    // 0x142599c11: add rax, rcx
    rax = v5685;

    // 0x142599c18: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4582;

    // 0x142599c1c: or rdx, qword ptr [rbp - 0x98]
    rdx = v4485;

    // 0x142599c31: and rax, r8
    rax = t104;

    // 0x142599c34: add rax, rax
    rax = t105;

    // 0x142599c41: add r13, r8
    r13 = t106;

    // 0x142599c44: mov rcx, r13
    rcx = v5768;

    // 0x142599c47: sub r13, rax
    r13 = t107;

    // 0x142599c4a: mov rax, qword ptr [rbp - 0x38]
    rax = v5441;

    // 0x142599c4e: sub r15, rax
    r15 = t108;

    // 0x142599c55: add r15, rax
    r15 = v5786;

    // 0x142599c58: mov rax, qword ptr [rbp - 0x20]
    rax = v5033;

    // 0x142599c5c: or rax, qword ptr [rbp - 0x60]
    rax = v4877;

    // 0x142599c60: mov rsi, rax
    rsi = v5810;

    // 0x142599c71: mov rdx, r8
    rdx = v5439;

    // 0x142599c74: and rdx, rax
    rdx = t109;

    // 0x142599c77: and rcx, rax
    rcx = t110;

    // 0x142599c7a: mov rdi, r8
    rdi = v5439;

    // 0x142599c7d: shr rdi, 0x26
    rdi = t111;

    // 0x142599c81: mov r10, r8
    r10 = v5439;

    // 0x142599c84: shr r10, 0x25
    r10 = t112;

    // 0x142599c88: and r10d, 0x38cf359
    r10 = t113;

    // 0x142599c92: adc edi, 0
    rdi = t114;

    // 0x142599c95: and r13, rax
    r13 = t115;

    // 0x142599c9b: sbb edi, r10d
    rdi = t116;

    // 0x142599c9e: add edi, 0x1c679ac
    rdi = t117;

    // 0x142599ca4: shl rdi, 0x26
    rdi = t118;

    // 0x142599ca8: sub r13, r15
    r13 = t119;

    // 0x142599cab: add r13, rdi
    r13 = t120;

    // 0x142599cb2: or r14, qword ptr [rbp - 0x40]
    r14 = v5356;

    // 0x142599cb6: mov eax, r8d
    rax = t121;

    // 0x142599cb9: and eax, 0xdc18ec1
    rax = t122;

    // 0x142599cbe: add eax, eax
    rax = t123;

    // 0x142599cc5: lea edx, [r8 + rcx]
    rdx = t124;

    // 0x142599cce: and edx, esi
    rdx = t125;

    // 0x142599cd0: neg eax
    rax = t126;

    // 0x142599cd2: add eax, r8d
    rax = t127;

    // 0x142599cd5: add eax, 0x1dc18ec1
    rax = t128;

    // 0x142599cda: and eax, esi
    rax = t129;

    // 0x142599ce2: mov rbx, r8
    rbx = v5439;

    // 0x142599ce5: shr rbx, 0x1d
    rbx = t130;

    // 0x142599ce9: mov r11, r8
    r11 = v5439;

    // 0x142599cec: shr r11, 0x1c
    r11 = t131;

    // 0x142599cf0: and r11d, 0x19ac3a4b
    r11 = t132;

    // 0x142599cfb: setb dil
    rdi = t133;

    // 0x142599d04: seta r10b
    r10 = t134;

    // 0x142599d08: add ebx, edi
    rbx = t135;

    // 0x142599d0f: lea edx, [rbx + rsi]
    rdx = t136;

    // 0x142599d12: mov ecx, edx
    rcx = t136;

    // 0x142599d14: and ecx, r9d
    rcx = t137;

    // 0x142599d17: sub edx, r11d
    rdx = t138;

    // 0x142599d1a: sub edx, r10d
    rdx = t139;

    // 0x142599d1d: and r9d, edx
    r9 = t140;

    // 0x142599d20: shl rdx, 0x1d
    rdx = t141;

    // 0x142599d24: or rax, rdx
    rax = t142;

    // 0x142599d27: mov rdx, r8
    rdx = v5439;

    // 0x142599d2a: shr rdx, 0x3a
    rdx = t143;

    // 0x142599d2e: shr r8, 0x39
    r8 = t144;

    // 0x142599d32: and r8b, 0xb
    r8 = t145;

    // 0x142599d38: setb sil
    rsi = t146;

    // 0x142599d42: sete bl
    rbx = t147;

    // 0x142599d45: and dil, bl
    rdi = t148;

    // 0x142599d48: or dil, sil
    rdi = t149;

    // 0x142599d4e: seta cl
    rcx = t150;

    // 0x142599d51: add r11d, r10d
    r11 = t151;

    // 0x142599d54: neg r11d
    r11 = t152;

    // 0x142599d5e: sete bl
    rbx = t153;

    // 0x142599d61: and r10b, bl
    r10 = t154;

    // 0x142599d64: or r10b, cl
    r10 = t155;

    // 0x142599d67: add r10b, r8b
    r10 = t156;

    // 0x142599d6a: add dil, dl
    rdi = t157;

    // 0x142599d6d: sub dil, r10b
    rdi = t158;

    // 0x142599d7a: and rax, rcx
    rax = t159;

    // 0x142599d7d: add dil, 5
    rdi = t160;

    // 0x142599d81: movzx ecx, dil
    rcx = t161;

    // 0x142599d85: shl rcx, 0x3a
    rcx = t162;

    // 0x142599d89: sub rax, r15
    rax = t163;

    // 0x142599d8c: add rax, rcx
    rax = t164;

    // 0x142599d8f: lea rcx, [r15 + r13]
    rcx = v5800;

    // 0x142599d93: sub rax, r13
    rax = v6321;

    // 0x142599d96: mov r15, r14
    r15 = v5951;

    // 0x142599d9d: add rax, rcx
    rax = v6329;

    // 0x142599da0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2862;

    // 0x142599db9: add rdi, rcx
    rdi = v6353;

    // 0x142599dbc: mov r14, qword ptr [rbp - 0x28]
    r14 = v5810;

    // 0x142599dc0: mov rdx, r14
    rdx = v6373;

    // 0x142599dc3: mov r13, qword ptr [rbp - 0x18]
    r13 = v5731;

    // 0x142599dc7: or rdx, r13
    rdx = v6377;

    // 0x142599dd4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3189;

    // 0x142599ddc: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3656;

    // 0x142599ded: sub rcx, rsi
    rcx = v6408;

    // 0x142599df4: add rcx, rsi
    rcx = v6404;

    // 0x142599df7: add rcx, r8
    rcx = v6394;

    // 0x142599dfa: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4455;

    // 0x142599e01: or r8, qword ptr [rbp - 0xb8]
    r8 = t165;

    // 0x142599e08: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4479;

    // 0x142599e10: mov r9, qword ptr [rbp - 0x78]
    r9 = v5480;

    // 0x142599e14: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5441;

    // 0x142599e18: sub rsi, r9
    rsi = t166;

    // 0x142599e1b: mov r11b, byte ptr [rbp - 1]
    r11 = t167;

    // 0x142599e22: or r8, qword ptr [rbp - 0xc0]
    r8 = t168;

    // 0x142599e29: mov r10, qword ptr [rbp - 0x58]
    r10 = v2805;

    // 0x142599e2d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5710;

    // 0x142599e46: setne al
    rax = t169;

    // 0x142599e56: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5467;

    // 0x142599e5d: sub rcx, rdi
    rcx = t170;

    // 0x142599e6a: add rdx, rcx
    rdx = t171;

    // 0x142599e6d: or al, r11b
    rax = t172;

    // 0x142599e70: and al, bl
    rax = t173;

    // 0x142599e76: mov r11, qword ptr [rbp - 0x40]
    r11 = v5356;

    // 0x142599e7a: or r14, r11
    r14 = v6584;

    // 0x142599e7d: movzx eax, al
    rax = t174;

    // 0x142599e80: or r14, rax
    r14 = v6595;

    // 0x142599e83: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5598;

    // 0x142599e87: or r14, rbx
    r14 = v6597;

    // 0x142599e8a: imul r14, rsi
    r14 = t175;

    // 0x142599e8e: add r14, r9
    r14 = t176;

    // 0x142599e98: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5454;

    // 0x142599e9f: sub rcx, rdi
    rcx = t177;

    // 0x142599ea2: sub rcx, rdx
    rcx = v6638;

    // 0x142599ea9: add rcx, rdx
    rcx = v6580;

    // 0x142599eac: add rcx, rdi
    rcx = v6546;

    // 0x142599eb6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4042;

    // 0x142599ebd: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5062;

    // 0x142599ec4: sub rcx, rdx
    rcx = t178;

    // 0x142599ed1: add rax, rcx
    rax = t179;

    // 0x142599ed4: mov r8, qword ptr [rbp - 0x20]
    r8 = v5033;

    // 0x142599edc: sub r12, rdx
    r12 = t180;

    // 0x142599edf: sub r12, rax
    r12 = v6713;

    // 0x142599eec: add rcx, r12
    rcx = t181;

    // 0x142599eef: add rdx, qword ptr [rbp - 0x48]
    rdx = t182;

    // 0x142599ef7: add rdx, rax
    rdx = v6739;

    // 0x142599f04: add rax, rdx
    rax = t183;

    // 0x142599f07: add rax, rcx
    rax = v6761;

    // 0x142599f25: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4206;

    // 0x142599f2c: imul rax, r9
    rax = t184;

    // 0x142599f3a: add rsi, rax
    rsi = t185;

    // 0x142599f41: sub rax, rsi
    rax = v6794;

    // 0x142599f4e: add rcx, rax
    rcx = t186;

    // 0x142599f56: sub rax, rcx
    rax = v6812;

    // 0x142599f59: lea rdi, [rax + rdx]
    rdi = t187;

    // 0x142599f61: sub rax, rdi
    rax = v6834;

    // 0x142599f6e: add r8, rax
    r8 = t188;

    // 0x142599f75: imul r9, rdx
    r9 = t189;

    // 0x142599f79: sub rax, r8
    rax = v6848;

    // 0x142599f7c: add rax, rdx
    rax = t190;

    // 0x142599f83: add r9, qword ptr [rbp - 0xe0]
    r9 = t191;

    // 0x142599f8a: add r9, rsi
    r9 = v6894;

    // 0x142599f8d: add r9, rcx
    r9 = v6902;

    // 0x142599f90: add r9, rdi
    r9 = v6910;

    // 0x142599f93: add r9, r8
    r9 = v6918;

    // 0x142599f96: add r9, rax
    r9 = v6926;

    // 0x142599fa3: add rax, r9
    rax = t192;

    // 0x142599fa6: add rax, qword ptr [rbp - 0x10]
    rax = t193;

    // 0x142599faa: mov r12, r10
    r12 = v6487;

    // 0x142599fb4: pop rbp
    rbp = v2057;

    // 0x140431ba2: mov rsp, r12
    rsp = v6960;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6345;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6436;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6617;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6666;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140431bb2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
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
    *(uint8_t*)0x7fff001fee77 = t201;
    *(uint8_t*)0x7fff001fee76 = t202;
    *(uint8_t*)0x7fff001fee75 = t203;
    *(uint8_t*)0x7fff001fee74 = t204;
    *(uint8_t*)0x7fff001fee73 = t205;
    *(uint8_t*)0x7fff001fee72 = t206;
    *(uint8_t*)0x7fff001fee71 = t207;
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
    *(uint8_t*)0x7fff001fee97 = t208;
    *(uint8_t*)0x7fff001fee96 = t209;
    *(uint8_t*)0x7fff001fee95 = t210;
    *(uint8_t*)0x7fff001fee94 = t211;
    *(uint8_t*)0x7fff001fee93 = t212;
    *(uint8_t*)0x7fff001fee92 = t213;
    *(uint8_t*)0x7fff001fee91 = t214;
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
    *(uint8_t*)0x7fff001feecf = t215;
    *(uint8_t*)0x7fff001feece = t216;
    *(uint8_t*)0x7fff001feecd = t217;
    *(uint8_t*)0x7fff001feecc = t218;
    *(uint8_t*)0x7fff001feecb = t219;
    *(uint8_t*)0x7fff001feeca = t220;
    *(uint8_t*)0x7fff001feec9 = t221;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001fef2f = t229;
    *(uint8_t*)0x7fff001fef2e = t230;
    *(uint8_t*)0x7fff001fef2d = t231;
    *(uint8_t*)0x7fff001fef2c = t232;
    *(uint8_t*)0x7fff001fef2b = t233;
    *(uint8_t*)0x7fff001fef2a = t234;
    *(uint8_t*)0x7fff001fef29 = t235;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t236;
    *(uint8_t*)0x7fff001fef3e = t237;
    *(uint8_t*)0x7fff001fef3d = t238;
    *(uint8_t*)0x7fff001fef3c = t239;
    *(uint8_t*)0x7fff001fef3b = t240;
    *(uint8_t*)0x7fff001fef3a = t241;
    *(uint8_t*)0x7fff001fef39 = t242;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t243;
    *(uint8_t*)0x7fff001fef46 = t244;
    *(uint8_t*)0x7fff001fef45 = t245;
    *(uint8_t*)0x7fff001fef44 = t246;
    *(uint8_t*)0x7fff001fef43 = t247;
    *(uint8_t*)0x7fff001fef42 = t248;
    *(uint8_t*)0x7fff001fef41 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef97 = t257;
    *(uint8_t*)0x7fff001fef96 = t258;
    *(uint8_t*)0x7fff001fef95 = t259;
    *(uint8_t*)0x7fff001fef94 = t260;
    *(uint8_t*)0x7fff001fef93 = t261;
    *(uint8_t*)0x7fff001fef92 = t262;
    *(uint8_t*)0x7fff001fef91 = t263;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t264;
    *(uint8_t*)0x7fff001fef9e = t265;
    *(uint8_t*)0x7fff001fef9d = t266;
    *(uint8_t*)0x7fff001fef9c = t267;
    *(uint8_t*)0x7fff001fef9b = t268;
    *(uint8_t*)0x7fff001fef9a = t269;
    *(uint8_t*)0x7fff001fef99 = t270;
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
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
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

    // 0x1403aa9c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b49efb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b49f09: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b49f1e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x20;
    *(uint8_t*)0x7fff001fefe6 = 0xb6;
    *(uint8_t*)0x7fff001fefe5 = 0xd8;
    *(uint8_t*)0x7fff001fefe4 = 0xbd;
    *(uint8_t*)0x7fff001fefe3 = 0xa4;
    *(uint8_t*)0x7fff001fefe2 = 0xfa;
    *(uint8_t*)0x7fff001fefe1 = 0x18;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1425992e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t250;
    *(uint8_t*)0x7fff001fee36 = t251;
    *(uint8_t*)0x7fff001fee35 = t252;
    *(uint8_t*)0x7fff001fee34 = t253;
    *(uint8_t*)0x7fff001fee33 = t254;
    *(uint8_t*)0x7fff001fee32 = t255;
    *(uint8_t*)0x7fff001fee31 = t256;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14259930e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf70fef372a9f1aed;

    // 0x142599311: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142599321: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf70fef372a9f1aee;

    // 0x142599328: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2849;

    // 0x142599338: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2862;

    // 0x142599366: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xa55c45e8c38f9e04;

    // 0x14259936c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2918;

    // 0x1425993a1: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x349be4185b8af3fe;

    // 0x1425993ce: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2993;

    // 0x1425993dc: cmp edi, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1425993f3: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142599421: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2987;

    // 0x14259944d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3211;

    // 0x142599463: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3189;

    // 0x1425994d0: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425994d6: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x1f5952;

    // 0x14259950f: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14259951d: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14259952e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x4f2121;

    // 0x142599573: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14259957e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3690;

    // 0x14259958b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x4;
    *(uint8_t*)0x7fff001fed5e = 0x74;
    *(uint8_t*)0x7fff001fed5d = 0x9e;
    *(uint8_t*)0x7fff001fed5c = 0x42;
    *(uint8_t*)0x7fff001fed5b = 0x42;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0x59;
    *(uint64_t*)0x7fff001fed58 = v3656;

    // 0x1425995c7: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3785;

    // 0x1425996a2: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t278;
    *(uint8_t*)0x7fff001fed66 = t279;
    *(uint8_t*)0x7fff001fed65 = t280;
    *(uint8_t*)0x7fff001fed64 = t281;
    *(uint8_t*)0x7fff001fed63 = t282;
    *(uint8_t*)0x7fff001fed62 = t283;
    *(uint8_t*)0x7fff001fed61 = t284;
    *(uint64_t*)0x7fff001fed60 = v4042;

    // 0x1425996fa: cmp r11, rcx
    *(bytes<0>*)<sym> = t285;

    // 0x142599729: and r8d, edi
    *(bytes<0>*)<sym> = t286;

    // 0x14259972c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t287;
    *(uint8_t*)0x7fff001fed6e = t288;
    *(uint8_t*)0x7fff001fed6d = t289;
    *(uint8_t*)0x7fff001fed6c = t290;
    *(uint8_t*)0x7fff001fed6b = t291;
    *(uint8_t*)0x7fff001fed6a = t292;
    *(uint8_t*)0x7fff001fed69 = t293;
    *(uint64_t*)0x7fff001fed68 = v4206;

    // 0x142599779: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t294;
    *(uint8_t*)0x7fff001fed76 = t295;
    *(uint8_t*)0x7fff001fed75 = t296;
    *(uint8_t*)0x7fff001fed74 = t297;
    *(uint8_t*)0x7fff001fed73 = t298;
    *(uint8_t*)0x7fff001fed72 = t299;
    *(uint8_t*)0x7fff001fed71 = t300;
    *(uint64_t*)0x7fff001fed70 = v4295;

    // 0x1425997e4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t301;
    *(uint8_t*)0x7fff001fed7e = t302;
    *(uint8_t*)0x7fff001fed7d = t303;
    *(uint8_t*)0x7fff001fed7c = t304;
    *(uint8_t*)0x7fff001fed7b = t305;
    *(uint8_t*)0x7fff001fed7a = t306;
    *(uint8_t*)0x7fff001fed79 = t307;
    *(uint64_t*)0x7fff001fed78 = v4415;

    // 0x142599805: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t308;
    *(uint8_t*)0x7fff001fed86 = t309;
    *(uint8_t*)0x7fff001fed85 = t310;
    *(uint8_t*)0x7fff001fed84 = t311;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v4455;

    // 0x14259981d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4485;

    // 0x14259986d: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4582;

    // 0x142599949: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x20;
    *(uint8_t*)0x7fff001fedb6 = 0xb6;
    *(uint8_t*)0x7fff001fedb5 = 0xd8;
    *(uint8_t*)0x7fff001fedb4 = 0xbd;
    *(uint8_t*)0x7fff001fedb3 = 0xa4;
    *(uint8_t*)0x7fff001fedb2 = 0xfa;
    *(uint8_t*)0x7fff001fedb1 = 0x18;
    *(uint64_t*)0x7fff001fedb0 = v4479;

    // 0x14259995d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4877;

    // 0x1425999ac: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x967f4a428de37bf9;

    // 0x1425999e1: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5033;

    // 0x1425999ef: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x8e;
    *(uint8_t*)0x7fff001fed96 = 0x86;
    *(uint8_t*)0x7fff001fed95 = 0xed;
    *(uint8_t*)0x7fff001fed94 = 0xd0;
    *(uint8_t*)0x7fff001fed93 = 0xaa;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0xbc;
    *(uint64_t*)0x7fff001fed90 = v5062;

    // 0x1425999fc: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t315;
    *(uint8_t*)0x7fff001fedce = t316;
    *(uint8_t*)0x7fff001fedcd = t317;
    *(uint8_t*)0x7fff001fedcc = t318;
    *(uint8_t*)0x7fff001fedcb = t319;
    *(uint8_t*)0x7fff001fedca = t320;
    *(uint8_t*)0x7fff001fedc9 = t321;
    *(uint64_t*)0x7fff001fedc8 = v4656;

    // 0x142599a06: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4894;

    // 0x142599aeb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5356;

    // 0x142599b25: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0x9;
    *(uint8_t*)0x7fff001feded = 0x2b;
    *(uint8_t*)0x7fff001fedec = 0x77;
    *(uint8_t*)0x7fff001fedeb = 0x81;
    *(uint8_t*)0x7fff001fedea = 0x55;
    *(uint8_t*)0x7fff001fede9 = 0x92;
    *(uint64_t*)0x7fff001fede8 = v5424;

    // 0x142599b3b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t322;
    *(uint8_t*)0x7fff001fedfe = t323;
    *(uint8_t*)0x7fff001fedfd = t324;
    *(uint8_t*)0x7fff001fedfc = t325;
    *(uint8_t*)0x7fff001fedfb = t326;
    *(uint8_t*)0x7fff001fedfa = t327;
    *(uint8_t*)0x7fff001fedf9 = t328;
    *(uint64_t*)0x7fff001fedf8 = v5441;

    // 0x142599b46: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t329;
    *(uint8_t*)0x7fff001feda6 = t330;
    *(uint8_t*)0x7fff001feda5 = t331;
    *(uint8_t*)0x7fff001feda4 = t332;
    *(uint8_t*)0x7fff001feda3 = t333;
    *(uint8_t*)0x7fff001feda2 = t334;
    *(uint8_t*)0x7fff001feda1 = t335;
    *(uint64_t*)0x7fff001feda0 = v5454;

    // 0x142599b54: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t336;
    *(uint8_t*)0x7fff001fedae = t337;
    *(uint8_t*)0x7fff001fedad = t338;
    *(uint8_t*)0x7fff001fedac = t339;
    *(uint8_t*)0x7fff001fedab = t340;
    *(uint8_t*)0x7fff001fedaa = t341;
    *(uint8_t*)0x7fff001feda9 = t342;
    *(uint64_t*)0x7fff001feda8 = v5467;

    // 0x142599b62: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x12;
    *(uint8_t*)0x7fff001fedbe = 0xdd;
    *(uint8_t*)0x7fff001fedbd = 0xee;
    *(uint8_t*)0x7fff001fedbc = 0x85;
    *(uint8_t*)0x7fff001fedbb = 0xde;
    *(uint8_t*)0x7fff001fedba = 0x57;
    *(uint8_t*)0x7fff001fedb9 = 0x3e;
    *(uint64_t*)0x7fff001fedb8 = v5480;

    // 0x142599b78: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x4;
    *(uint8_t*)0x7fff001ff00e = 0x74;
    *(uint8_t*)0x7fff001ff00d = 0x9e;
    *(uint8_t*)0x7fff001ff00c = 0x42;
    *(uint8_t*)0x7fff001ff00b = 0x42;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v5497;

    // 0x142599b95: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdff46774d61e13ec;

    // 0x142599c0d: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5598;

    // 0x142599c14: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v5710;

    // 0x142599c23: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5731;

    // 0x142599c63: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5810;

    // 0x142599c88: and r10d, 0x38cf359
    *(bytes<0>*)<sym> = t350;

    // 0x142599c8f: cmp rcx, rdx
    *(bytes<0>*)<sym> = t351;

    // 0x142599c92: adc edi, 0
    *(bytes<0>*)<sym> = t352;

    // 0x142599c98: cmp rcx, r13
    *(bytes<0>*)<sym> = t353;

    // 0x142599c9b: sbb edi, r10d
    *(bytes<0>*)<sym> = t354;

    // 0x142599c9e: add edi, 0x1c679ac
    *(bytes<0>*)<sym> = t355;

    // 0x142599cb6: mov eax, r8d
    *(bytes<0>*)<sym> = t356;

    // 0x142599cb9: and eax, 0xdc18ec1
    *(bytes<0>*)<sym> = t357;

    // 0x142599cbe: add eax, eax
    *(bytes<0>*)<sym> = t358;

    // 0x142599cc5: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t359;

    // 0x142599cce: and edx, esi
    *(bytes<0>*)<sym> = t360;

    // 0x142599cd0: neg eax
    *(bytes<0>*)<sym> = t361;

    // 0x142599cd2: add eax, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x142599cd5: add eax, 0x1dc18ec1
    *(bytes<0>*)<sym> = t363;

    // 0x142599cda: and eax, esi
    *(bytes<0>*)<sym> = t364;

    // 0x142599cf0: and r11d, 0x19ac3a4b
    *(bytes<0>*)<sym> = t365;

    // 0x142599cf9: cmp edx, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x142599d02: cmp eax, edx
    *(bytes<0>*)<sym> = t367;

    // 0x142599d08: add ebx, edi
    *(bytes<0>*)<sym> = t368;

    // 0x142599d0f: lea edx, [rbx + rsi]
    *(bytes<0>*)<sym> = t369;

    // 0x142599d14: and ecx, r9d
    *(bytes<0>*)<sym> = t370;

    // 0x142599d17: sub edx, r11d
    *(bytes<0>*)<sym> = t371;

    // 0x142599d1a: sub edx, r10d
    *(bytes<0>*)<sym> = t372;

    // 0x142599d1d: and r9d, edx
    *(bytes<0>*)<sym> = t373;

    // 0x142599d36: cmp ecx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x142599d3c: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t375;

    // 0x142599d4b: cmp r9d, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x142599d51: add r11d, r10d
    *(bytes<0>*)<sym> = t377;

    // 0x142599d54: neg r11d
    *(bytes<0>*)<sym> = t378;

    // 0x142599d57: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t379;

    // 0x142599d81: movzx ecx, dil
    *(bytes<0>*)<sym> = t380;
    *(bytes<0>*)<sym> = t381;

    // 0x142599e31: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = t382;
    *(uint8_t*)0x7fff001fee46 = t383;
    *(uint8_t*)0x7fff001fee45 = t384;
    *(uint8_t*)0x7fff001fee44 = t385;
    *(uint8_t*)0x7fff001fee43 = t386;
    *(uint8_t*)0x7fff001fee42 = t387;
    *(uint8_t*)0x7fff001fee41 = t388;
    *(uint64_t*)0x7fff001fee40 = v6489;

    // 0x142599e34: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
    *(uint64_t*)0x7fff001fee48 = v6345;

    // 0x142599e38: mov qword ptr [r10 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6365;

    // 0x142599e3f: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x4;
    *(uint8_t*)0x7fff001fef36 = 0x74;
    *(uint8_t*)0x7fff001fef35 = 0x9e;
    *(uint8_t*)0x7fff001fef34 = 0x42;
    *(uint8_t*)0x7fff001fef33 = 0x42;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v6436;

    // 0x142599e7d: movzx eax, al
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x142599e91: mov qword ptr [r10 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t398;
    *(uint8_t*)0x7fff001fef46 = t399;
    *(uint8_t*)0x7fff001fef45 = t400;
    *(uint8_t*)0x7fff001fef44 = t401;
    *(uint8_t*)0x7fff001fef43 = t402;
    *(uint8_t*)0x7fff001fef42 = t403;
    *(uint8_t*)0x7fff001fef41 = t404;
    *(uint64_t*)0x7fff001fef40 = v6617;

    // 0x142599eaf: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
    *(uint64_t*)0x7fff001fefb0 = v6666;

    // 0x142599f0a: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t412;
    *(uint8_t*)0x7fff001fefde = t413;
    *(uint8_t*)0x7fff001fefdd = t414;
    *(uint8_t*)0x7fff001fefdc = t415;
    *(uint8_t*)0x7fff001fefdb = t416;
    *(uint8_t*)0x7fff001fefda = t417;
    *(uint8_t*)0x7fff001fefd9 = t418;
    *(uint64_t*)0x7fff001fefd8 = v6769;

    // 0x140431ba5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140431baa;

    // 0x140431bb2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140431bb6;

    // 0x4749e42421f719a: add byte ptr [rax], al
    *(uint8_t*)0x4749e42421f5952 = 0xda;
```
