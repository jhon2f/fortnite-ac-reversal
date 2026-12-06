# Devirtualized pseudocode — chain driver_14046308a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046308a` |
| seed | `0x785cae0c22eda7e1` |
| insns_emulated | `3683` |
| expected_insns | `985` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9df70b599b738da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 969 |
| raw mem_writes | 6316 |
| stmts after lifting | 2159 |
| constant-only writes before fold | 1051 |
| constant-only writes after fold  | 1051 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 533 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0xb9df70b599b72480
   rcx = 0x2c89cba8c1280efb
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb9df70b599b738dc
```

## CSE common sub-expressions

```
    t1 = (v3632 ^ v3630)
    t2 = (v3634 * v3630)
    t3 = (v3645 >> 0x3c)
    t4 = (v3654 >> 0x20)
    t5 = (v3656 >> (zext<64>(extract<7:0>(v3647)) & 0x3f))
    t6 = (v3663 ^ v3641)
    t7 = (v3679 ^ v3677)
    t8 = (v3681 * v3677)
    t9 = (v3692 >> 0x3c)
   t10 = (v3701 >> 0x20)
   t11 = (v3703 >> (zext<64>(extract<7:0>(v3694)) & 0x3f))
   t12 = (v3670 * v3630)
   t13 = (v3710 ^ v3688)
   t14 = (v3721 * v3677)
   t15 = (v3717 ^ v3728)
   t16 = (v3741 ^ v3739)
   t17 = (v3745 * v3739)
   t18 = (v3756 >> 0x3c)
   t19 = (v3765 >> 0x20)
   t20 = (v3767 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t21 = (v3781 ^ v3732)
   t22 = (v3774 ^ v3752)
   t23 = (v3801 * v3739)
   t24 = (v3808 ^ v3728)
   t25 = (v3819 ^ v3812)
   t26 = (v3843 ^ v3841)
   t27 = (v3856 * v3841)
   t28 = (v3867 >> 0x3c)
   t29 = (v3876 >> 0x20)
   t30 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t31 = (v3885 ^ v3863)
   t32 = (v3892 * v3841)
   t33 = (v3899 ^ v3728)
   t34 = (v3910 ^ v3903)
   t35 = (v3972 | v3783)
   t36 = (v3974 | v3919)
   t37 = concat(0x0, ((v3993 == 1) ? 0x1 : 0x0))
   t38 = (v4001 ^ v3999)
   t39 = (v4003 * v3999)
   t40 = (v4014 >> 0x3c)
   t41 = (v4023 >> 0x20)
   t42 = (v4025 >> (zext<64>(extract<7:0>(v4016)) & 0x3f))
   t43 = zext<?>(v4039)
   t44 = (v4032 ^ v4010)
   t45 = (v4058 * v3999)
   t46 = (v4065 ^ v3728)
   t47 = (v4069 - v4076)
   t48 = (v4092 + v4084)
   t49 = (v4094 * v4040)
   t50 = (v4102 + v4076)
   t51 = (v4120 ^ v4118)
   t52 = (v4124 * v4118)
   t53 = (v4135 >> 0x3c)
   t54 = (v4144 >> 0x20)
   t55 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t56 = (v4162 ^ v4160)
   t57 = (v4166 * v4160)
   t58 = (v4177 >> 0x3c)
   t59 = (v4186 >> 0x20)
   t60 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
   t61 = (v4153 ^ v4131)
   t62 = (v4202 * v4118)
   t63 = (v4195 ^ v4173)
   t64 = (v4213 * v4160)
   t65 = (v4220 ^ v4209)
   t66 = (v4231 ^ v4224)
   t67 = (v4244 ^ v4240)
   t68 = (v4246 * v4240)
   t69 = (v4257 >> 0x3c)
   t70 = (v4266 >> 0x20)
   t71 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t72 = (v4275 ^ v4253)
   t73 = (v4282 * v4240)
   t74 = (v4289 ^ v4209)
   t75 = (v4300 ^ v4293)
   t76 = (v4318 - v4106)
   t77 = (v4302 | v4233)
   t78 = concat(extract<63:8>(v4233), ((v4350 == 1) ? 0x1 : 0x0))
   t79 = (v4356 ^ v4354)
   t80 = (v4369 * v4354)
   t81 = (v4380 >> 0x3c)
   t82 = (v4389 >> 0x20)
   t83 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t84 = concat(extract<63:8>(v4233), 0x0)
   t85 = (v4398 ^ v4376)
   t86 = (v4516 * v4354)
   t87 = (v4523 ^ v4209)
   t88 = concat(0x0, ((v4542 == 1) ? 0x1 : 0x0))
   t89 = (v4242 ^ v4570)
   t90 = (v4572 * v4570)
   t91 = (v4583 >> 0x3c)
   t92 = (v4592 >> 0x20)
   t93 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
   t94 = (v4601 ^ v4579)
   t95 = (v4608 * v4570)
   t96 = (v4615 ^ v4209)
   t97 = (v4637 - v4106)
   t98 = (v4655 + v4647)
   t99 = (v4903 - v4895)
  t100 = (v5112 - v4106)
  t101 = (v5146 + v5138)
  t102 = (v4895 + v4405)
  t103 = zext<?>(v5197)
  t104 = zext<?>(v5200)
  t105 = zext<?>(v5208)
  t106 = zext<?>(v5219)
  t107 = zext<?>(v5224)
  t108 = zext<?>(v5232)
  t109 = zext<?>(v5241)
  t110 = zext<?>(v5244)
  t111 = zext<?>(v5253)
  t112 = (v5261 >> 0x1d)
  t113 = (v5270 >> 0x1c)
  t114 = zext<?>(v5279)
  t115 = concat(0x0, ((v5296 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, (((~(v5313) & ~(v5317)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5321)
  t118 = zext<?>(v5326)
  t119 = zext<?>(v5331)
  t120 = zext<?>(v5339)
  t121 = zext<?>(v5348)
  t122 = zext<?>(v5357)
  t123 = (v5349 << 0x1d)
  t124 = (v5254 | v5365)
  t125 = (v5379 >> 0x3a)
  t126 = (v5388 >> 0x39)
  t127 = concat(extract<63:8>(v5390), (extract<7:0>(v5390) & 0x1f))
  t128 = concat(0x144cd5, ((v5406 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v5322), ((v5419 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((v5296 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, ((((v5296 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)) | ((v5406 == 1) ? 0x1 : 0x0)))
  t132 = zext<?>(v5437)
  t133 = zext<?>(v5446)
  t134 = concat(extract<63:8>(v5447), ((v5460 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, ((((~(v5313) & ~(v5317)) == 1) ? 0x1 : 0x0) & ((v5460 == 1) ? 0x1 : 0x0)))
  t136 = concat(extract<63:8>(v5447), (((~(v5473) & ~(v5477)) == 1) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v5447), ((((~(v5473) & ~(v5477)) == 1) ? 0x1 : 0x0) | ((((~(v5313) & ~(v5317)) == 1) ? 0x1 : 0x0) & ((v5460 == 1) ? 0x1 : 0x0))))
  t138 = concat(extract<63:8>(v5447), (((((~(v5473) & ~(v5477)) == 1) ? 0x1 : 0x0) | ((((~(v5313) & ~(v5317)) == 1) ? 0x1 : 0x0) & ((v5460 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5390) & 0x1f)))
  t139 = concat(0x0, (((((v5296 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)) | ((v5406 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5381)))
  t140 = (v5504 & v5372)
  t141 = concat(0x0, ((((((v5296 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)) | ((v5406 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5381)) - (((((~(v5473) & ~(v5477)) == 1) ? 0x1 : 0x0) | ((((~(v5313) & ~(v5317)) == 1) ? 0x1 : 0x0) & ((v5460 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5390) & 0x1f))))
  t142 = concat(0x0, (((((((v5296 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)) | ((v5406 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5381)) - (((((~(v5473) & ~(v5477)) == 1) ? 0x1 : 0x0) | ((((~(v5313) & ~(v5317)) == 1) ? 0x1 : 0x0) & ((v5460 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5390) & 0x1f))) + 0xf))
  t143 = zext<?>(v5530)
  t144 = (v5531 << 0x3a)
  t145 = (v5506 | v5533)
  t146 = (v5547 | v3955)
  t147 = (v5567 & v5195)
  t148 = (v5569 + v5569)
  t149 = (v5195 + v5584)
  t150 = (v5586 - v5576)
  t151 = (v5598 - v5540)
  t152 = (v5588 & v5624)
  t153 = (v5633 >> 0x25)
  t154 = (v5642 >> 0x24)
  t155 = zext<?>(v5651)
  t156 = zext<?>(v5654)
  t157 = zext<?>(v5670)
  t158 = (v5590 & v5624)
  t159 = zext<?>(v5694)
  t160 = zext<?>(v5703)
  t161 = (v5704 << 0x25)
  t162 = (v5679 - v5616)
  t163 = (v5719 + v5712)
  t164 = (v5727 * v5549)
  t165 = (v5610 - v5739)
  t166 = (v5777 - v5616)
  t167 = (v5790 - v5735)
  t168 = (v5798 + v5806)
  t169 = (v5616 + v5735)
  t170 = zext<?>(v5863)
  t171 = zext<?>(v5866)
  t172 = zext<?>(v5874)
  t173 = zext<?>(v5885)
  t174 = zext<?>(v5890)
  t175 = zext<?>(v5898)
  t176 = zext<?>(v5907)
  t177 = zext<?>(v5910)
  t178 = zext<?>(v5919)
  t179 = (v5927 >> 0x1e)
  t180 = zext<?>(v5936)
  t181 = concat(0x0, ((v5953 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v5978)
  t184 = zext<?>(v5989)
  t185 = zext<?>(v5994)
  t186 = zext<?>(v6002)
  t187 = zext<?>(v6011)
  t188 = zext<?>(v6020)
  t189 = (v6012 << 0x1e)
  t190 = (v5920 | v6028)
  t191 = (v6042 >> 0x3c)
  t192 = concat(extract<63:8>(v5979), ((v6056 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((v5953 == 1) ? 0x1 : 0x0) & ((v6056 == 1) ? 0x1 : 0x0)))
  t194 = concat(0xc8796, ((v6071 == 1) ? 0x1 : 0x0))
  t195 = concat(0xc8796, (((v6071 == 1) ? 0x1 : 0x0) | (((v5953 == 1) ? 0x1 : 0x0) & ((v6056 == 1) ? 0x1 : 0x0))))
  t196 = concat(0xc8796, ((((v6071 == 1) ? 0x1 : 0x0) | (((v5953 == 1) ? 0x1 : 0x0) & ((v6056 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6044)))
  t197 = concat(extract<63:8>(v5995), (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6104)
  t199 = zext<?>(v6113)
  t200 = concat(0x0, ((v6127 == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, ((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, (((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) | (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0)))
  t203 = concat(0xc8796, (((((v6071 == 1) ? 0x1 : 0x0) | (((v5953 == 1) ? 0x1 : 0x0) & ((v6056 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6044)) - (((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) | (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0))))
  t204 = (v6153 & v6035)
  t205 = (v6155 - v5616)
  t206 = zext<?>(v6171)
  t207 = (v6172 << 0x3c)
  t208 = (v6162 + v6174)
  t209 = (v6181 - v5735)
  t210 = (v6469 - v6507)
  t211 = (v6509 + v6500)
  t212 = (v6527 & v6525)
  t213 = (v6529 + v6529)
  t214 = (v5195 + v6525)
  t215 = (v6544 - v6536)
  t216 = (v6517 * v6556)
  t217 = (v6546 & v6562)
  t218 = (v5195 >> 0x23)
  t219 = zext<?>(v6578)
  t220 = (v6548 & v6562)
  t221 = concat(0x0, (((~(v6602) & ~(v6606)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6610)
  t223 = zext<?>(v6626)
  t224 = zext<?>(v6635)
  t225 = zext<?>(v6644)
  t226 = (v6645 << 0x24)
  t227 = (v6586 - v6507)
  t228 = (v6662 + v6653)
  t229 = (v6670 - v6558)
  t230 = (v6660 + v6692)
  t231 = -(v6692)
  t232 = (v6873 * v6840)
  t233 = (v6903 - v6750)
  t234 = (v6905 - v6896)
  t235 = (v6921 + v6913)
  t236 = (v6931 | v3821)
  t237 = (v6933 | v3783)
  t238 = (0x49aff + (v6956 + v6958))
  t239 = concat(extract<63:8>(v6742), ((v6954 == 0) ? 0x1 : 0x0))
  t240 = concat(extract<63:8>(v6742), (((v6954 == 0) ? 0x1 : 0x0) & 0xca))
  t241 = zext<?>(v7049)
  t242 = (v7059 * v6923)
  t243 = (v7066 + v7080)
  t244 = (v7169 - v7171)
  t245 = (v7080 - v7187)
  t246 = (v7195 * v5549)
  t247 = (v7284 - v7187)
  t248 = (v7388 - v7203)
  t249 = (v7396 + v7381)
  t250 = (v7173 - v7412)
  t251 = (v7428 - v7187)
  t252 = (v7203 + v7187)
  t253 = (v7430 - v7203)
  t254 = (v7561 - v7559)
  t255 = (v7571 + v7563)
  t256 = (v7691 * v5549)
  t257 = -(v7699)
  t258 = (v7711 + v7703)
  t259 = (v6956 + v7725)
  t260 = (v7753 + v7745)
  t261 = (v7775 + v7767)
  t262 = (v7789 + v7699)
  t263 = (v7837 + v7829)
  t264 = (v7839 + v6960)
  t265 = (v8025 * v8023)
  t266 = (v8031 >> 0x20)
  t267 = (v8040 >> 0x3c)
  t268 = (v8033 >> (zext<64>(extract<7:0>(v8042)) & 0x3f))
  t269 = (v8049 ^ v8027)
  t270 = (v8056 * v8023)
  t271 = (v8063 ^ v8019)
  t272 = (v8087 * v8067)
  t273 = (v8093 ^ v8019)
  t274 = (v8095 ^ v8089)
  t275 = (v8067 * v8021)
  t276 = (v8113 - v8109)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v3783)
  t362 = extract<55:48>(v3783)
  t363 = extract<47:40>(v3783)
  t364 = extract<39:32>(v3783)
  t365 = extract<31:24>(v3783)
  t366 = extract<23:16>(v3783)
  t367 = extract<15:8>(v3783)
  t368 = extract<63:56>(v3821)
  t369 = extract<55:48>(v3821)
  t370 = extract<47:40>(v3821)
  t371 = extract<39:32>(v3821)
  t372 = extract<31:24>(v3821)
  t373 = extract<23:16>(v3821)
  t374 = extract<15:8>(v3821)
  t375 = extract<63:56>(v3743)
  t376 = extract<55:48>(v3743)
  t377 = extract<47:40>(v3743)
  t378 = extract<39:32>(v3743)
  t379 = extract<31:24>(v3743)
  t380 = extract<23:16>(v3743)
  t381 = extract<15:8>(v3743)
  t382 = extract<63:56>(v3912)
  t383 = extract<55:48>(v3912)
  t384 = extract<47:40>(v3912)
  t385 = extract<39:32>(v3912)
  t386 = extract<31:24>(v3912)
  t387 = extract<23:16>(v3912)
  t388 = extract<15:8>(v3912)
  t389 = (extract<31:0>(v3997) & 0x1)
  t390 = extract<63:56>(v4040)
  t391 = extract<55:48>(v4040)
  t392 = extract<47:40>(v4040)
  t393 = extract<39:32>(v4040)
  t394 = extract<31:24>(v4039)
  t395 = extract<23:16>(v4039)
  t396 = extract<15:8>(v4039)
  t397 = extract<63:56>(v4242)
  t398 = extract<55:48>(v4242)
  t399 = extract<47:40>(v4242)
  t400 = extract<39:32>(v4242)
  t401 = extract<31:24>(v4242)
  t402 = extract<23:16>(v4242)
  t403 = extract<15:8>(v4242)
  t404 = extract<63:56>(v4418)
  t405 = extract<55:48>(v4418)
  t406 = extract<47:40>(v4418)
  t407 = extract<39:32>(v4418)
  t408 = extract<31:24>(v4418)
  t409 = extract<23:16>(v4418)
  t410 = extract<15:8>(v4418)
  t411 = extract<63:56>(v4431)
  t412 = extract<55:48>(v4431)
  t413 = extract<47:40>(v4431)
  t414 = extract<39:32>(v4431)
  t415 = extract<31:24>(v4431)
  t416 = extract<23:16>(v4431)
  t417 = extract<15:8>(v4431)
  t418 = extract<63:56>(v4457)
  t419 = extract<55:48>(v4457)
  t420 = extract<47:40>(v4457)
  t421 = extract<39:32>(v4457)
  t422 = extract<31:24>(v4457)
  t423 = extract<23:16>(v4457)
  t424 = extract<15:8>(v4457)
  t425 = extract<63:56>(v4470)
  t426 = extract<55:48>(v4470)
  t427 = extract<47:40>(v4470)
  t428 = extract<39:32>(v4470)
  t429 = extract<31:24>(v4470)
  t430 = extract<23:16>(v4470)
  t431 = extract<15:8>(v4470)
  t432 = extract<63:56>(v4483)
  t433 = extract<55:48>(v4483)
  t434 = extract<47:40>(v4483)
  t435 = extract<39:32>(v4483)
  t436 = extract<31:24>(v4483)
  t437 = extract<23:16>(v4483)
  t438 = extract<15:8>(v4483)
  t439 = (v4527 - v4534)
  t440 = extract<63:56>(v4619)
  t441 = extract<55:48>(v4619)
  t442 = extract<47:40>(v4619)
  t443 = extract<39:32>(v4619)
  t444 = extract<31:24>(v4619)
  t445 = extract<23:16>(v4619)
  t446 = extract<15:8>(v4619)
  t447 = extract<63:56>(v5176)
  t448 = extract<55:48>(v5176)
  t449 = extract<47:40>(v5176)
  t450 = extract<39:32>(v5176)
  t451 = extract<31:24>(v5176)
  t452 = extract<23:16>(v5176)
  t453 = extract<15:8>(v5176)
  t454 = extract<31:0>(v5195)
  t455 = (v5197 & 0x420d797)
  t456 = (v5200 + v5200)
  t457 = extract<31:0>((v5195 + v5217))
  t458 = (v5219 & 0x1fffffff)
  t459 = -(v5208)
  t460 = extract<31:0>((v5195 + v5233))
  t461 = (v5241 + 0x1420d797)
  t462 = (v5244 & 0x1fffffff)
  t463 = (extract<31:0>(v5272) & 0x899ab0f)
  t464 = (v5224 - 0x1420d797)
  t465 = (v5253 - v5224)
  t466 = extract<31:0>((v5302 + v5263))
  t467 = extract<31:0>((v5322 + v5324))
  t468 = (v5326 & 0x1fffffff)
  t469 = (v5326 - v5279)
  t470 = (v5339 - extract<31:0>(v5319))
  t471 = (0x1fffffff & v5348)
  t472 = (v5331 - 0x144cd587)
  t473 = (v5321 & 0x1fffffff)
  t474 = (v5279 + extract<31:0>(v5319))
  t475 = -(v5437)
  t476 = (v5446 & 0x1fffffff)
  t477 = (v5357 - v5331)
  t478 = (((((((v5296 == 1) ? 0x1 : 0x0) & ((v5419 == 1) ? 0x1 : 0x0)) | ((v5406 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5381)) - (((((~(v5473) & ~(v5477)) == 1) ? 0x1 : 0x0) | ((((~(v5313) & ~(v5317)) == 1) ? 0x1 : 0x0) & ((v5460 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5390) & 0x1f))) + 0xf)
  t479 = zext<?>(v5529)
  t480 = extract<63:56>(v5549)
  t481 = extract<55:48>(v5549)
  t482 = extract<47:40>(v5549)
  t483 = extract<39:32>(v5549)
  t484 = extract<31:24>(v5549)
  t485 = extract<23:16>(v5549)
  t486 = extract<15:8>(v5549)
  t487 = extract<31:0>(v5644)
  t488 = (v5651 & 0x3325ee3)
  t489 = (v5626 - v5584)
  t490 = (extract<31:0>(v5635) + zext<?>(v5664))
  t491 = (v5626 - v5679)
  t492 = (v5670 - (v5654 + zext<?>(v5688)))
  t493 = (v5694 + 0x5992f71)
  t494 = extract<63:56>(v5832)
  t495 = extract<55:48>(v5832)
  t496 = extract<47:40>(v5832)
  t497 = extract<39:32>(v5832)
  t498 = extract<31:24>(v5832)
  t499 = extract<23:16>(v5832)
  t500 = extract<15:8>(v5832)
  t501 = (v5863 & 0xce1d6ae)
  t502 = (v5866 + v5866)
  t503 = extract<31:0>((v5195 + v5883))
  t504 = (v5885 & 0x3fffffff)
  t505 = -(v5874)
  t506 = extract<31:0>((v5195 + v5899))
  t507 = (v5907 + 0x2ce1d6ae)
  t508 = (v5910 & 0x3fffffff)
  t509 = (extract<31:0>(v5263) & 0x190f2d3f)
  t510 = (v5890 - 0x2ce1d6ae)
  t511 = (v5919 - v5890)
  t512 = (extract<31:0>(v5929) + extract<31:0>(v5959))
  t513 = extract<31:0>((v5979 + v5987))
  t514 = (v5989 & 0x3fffffff)
  t515 = (v5989 - v5936)
  t516 = (v6002 - extract<31:0>(v5976))
  t517 = (0x3fffffff & v6011)
  t518 = (v5978 & 0x3fffffff)
  t519 = (v5994 - 0xc87969f)
  t520 = (v6020 - v5994)
  t521 = (v5936 + extract<31:0>(v5976))
  t522 = -(v6104)
  t523 = (v6113 & 0x3fffffff)
  t524 = (((((v6071 == 1) ? 0x1 : 0x0) | (((v5953 == 1) ? 0x1 : 0x0) & ((v6056 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6044)) - (((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) & ((v6127 == 1) ? 0x1 : 0x0)) | (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0)))
  t525 = zext<?>(v6170)
  t526 = extract<63:56>(v6251)
  t527 = extract<55:48>(v6251)
  t528 = extract<47:40>(v6251)
  t529 = extract<39:32>(v6251)
  t530 = extract<31:24>(v6251)
  t531 = extract<23:16>(v6251)
  t532 = extract<15:8>(v6251)
  t533 = (extract<31:0>(v6571) & 0x539dff2)
  t534 = (v6586 - v6564)
  t535 = (extract<31:0>(v6608) | v6578)
  t536 = (v6564 - v6525)
  t537 = (extract<31:0>(v5644) + zext<?>(v6620))
  t538 = (v6626 - v6610)
  t539 = (v6635 + 0x29ceff9)
  t540 = extract<63:56>(v6960)
  t541 = extract<55:48>(v6960)
  t542 = extract<47:40>(v6960)
  t543 = extract<39:32>(v6960)
  t544 = extract<31:24>(v6960)
  t545 = extract<23:16>(v6960)
  t546 = extract<15:8>(v6960)
  t547 = extract<63:56>(v6986)
  t548 = extract<55:48>(v6986)
  t549 = extract<47:40>(v6986)
  t550 = extract<39:32>(v6986)
  t551 = extract<31:24>(v6986)
  t552 = extract<23:16>(v6986)
  t553 = extract<15:8>(v6986)
  t554 = extract<63:56>(v6742)
  t555 = extract<55:48>(v6742)
  t556 = extract<47:40>(v6742)
  t557 = extract<39:32>(v6742)
  t558 = extract<31:24>(v6742)
  t559 = extract<23:16>(v6742)
  t560 = extract<15:8>(v6742)
  t561 = extract<63:56>(v6886)
  t562 = extract<55:48>(v6886)
  t563 = extract<47:40>(v6886)
  t564 = extract<39:32>(v6886)
  t565 = extract<31:24>(v6886)
  t566 = extract<23:16>(v6886)
  t567 = extract<15:8>(v6886)
  t568 = (((v6954 == 0) ? 0x1 : 0x0) & 0xca)
  t569 = zext<?>(v7048)
  t570 = extract<63:56>(v7161)
  t571 = extract<55:48>(v7161)
  t572 = extract<47:40>(v7161)
  t573 = extract<39:32>(v7161)
  t574 = extract<31:24>(v7161)
  t575 = extract<23:16>(v7161)
  t576 = extract<15:8>(v7161)
  t577 = extract<63:56>(v7540)
  t578 = extract<55:48>(v7540)
  t579 = extract<47:40>(v7540)
  t580 = extract<39:32>(v7540)
  t581 = extract<31:24>(v7540)
  t582 = extract<23:16>(v7540)
  t583 = extract<15:8>(v7540)
  t584 = extract<63:56>(v7895)
  t585 = extract<55:48>(v7895)
  t586 = extract<47:40>(v7895)
  t587 = extract<39:32>(v7895)
  t588 = extract<31:24>(v7895)
  t589 = extract<23:16>(v7895)
  t590 = extract<15:8>(v7895)
  t591 = extract<63:56>(v7903)
  t592 = extract<55:48>(v7903)
  t593 = extract<47:40>(v7903)
  t594 = extract<39:32>(v7903)
  t595 = extract<31:24>(v7903)
  t596 = extract<23:16>(v7903)
  t597 = extract<15:8>(v7903)
  t598 = extract<63:56>(v7935)
  t599 = extract<55:48>(v7935)
  t600 = extract<47:40>(v7935)
  t601 = extract<39:32>(v7935)
  t602 = extract<31:24>(v7935)
  t603 = extract<23:16>(v7935)
  t604 = extract<15:8>(v7935)
  t605 = extract<63:56>(v7933)
  t606 = extract<55:48>(v7933)
  t607 = extract<47:40>(v7933)
  t608 = extract<39:32>(v7933)
  t609 = extract<31:24>(v7933)
  t610 = extract<23:16>(v7933)
  t611 = extract<15:8>(v7933)
  t612 = extract<63:56>(v7889)
  t613 = extract<55:48>(v7889)
  t614 = extract<47:40>(v7889)
  t615 = extract<39:32>(v7889)
  t616 = extract<31:24>(v7889)
  t617 = extract<23:16>(v7889)
  t618 = extract<15:8>(v7889)
  t619 = extract<7:0>(v8115)
  t620 = (0x2 * extract<7:0>(v8115))
  t621 = (0x3 * extract<7:0>(v8115))
  t622 = (0x4 * extract<7:0>(v8115))
  t623 = (0x5 * extract<7:0>(v8115))
  t624 = (0x6 * extract<7:0>(v8115))
  t625 = (0x7 * extract<7:0>(v8115))
  t626 = (0x8 * extract<7:0>(v8115))
  t627 = (0x9 * extract<7:0>(v8115))
  t628 = (0xa * extract<7:0>(v8115))
  t629 = (0xb * extract<7:0>(v8115))
  t630 = (0xc * extract<7:0>(v8115))
  t631 = (0xd * extract<7:0>(v8115))
  t632 = (0xe * extract<7:0>(v8115))
  t633 = (0xf * extract<7:0>(v8115))
  t634 = (0x10 * extract<7:0>(v8115))
  t635 = (0x11 * extract<7:0>(v8115))
  t636 = (0x12 * extract<7:0>(v8115))
  t637 = (0x13 * extract<7:0>(v8115))
  t638 = (0x14 * extract<7:0>(v8115))
  t639 = (0x15 * extract<7:0>(v8115))
  t640 = (0x16 * extract<7:0>(v8115))
  t641 = (0x17 * extract<7:0>(v8115))
  t642 = (0x18 * extract<7:0>(v8115))
  t643 = (0x19 * extract<7:0>(v8115))
  t644 = (0x1a * extract<7:0>(v8115))
  t645 = (0x1b * extract<7:0>(v8115))
  t646 = (0x1c * extract<7:0>(v8115))
  t647 = (0x1d * extract<7:0>(v8115))
  t648 = (0x1e * extract<7:0>(v8115))
  t649 = (0x1f * extract<7:0>(v8115))
  t650 = (0x20 * extract<7:0>(v8115))
  t651 = (0x21 * extract<7:0>(v8115))
  t652 = (0x22 * extract<7:0>(v8115))
  t653 = (0x23 * extract<7:0>(v8115))
  t654 = (0x24 * extract<7:0>(v8115))
  t655 = (0x25 * extract<7:0>(v8115))
  t656 = (0x26 * extract<7:0>(v8115))
  t657 = (0x27 * extract<7:0>(v8115))
  t658 = (0x28 * extract<7:0>(v8115))
  t659 = (0x29 * extract<7:0>(v8115))
  t660 = (0x2a * extract<7:0>(v8115))
  t661 = (0x2b * extract<7:0>(v8115))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bbe6c3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c266b1: mov rax, r12
    rax = v2673;

    // 0x141c266b4: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141c266c1: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141c266d1: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141c266d9: mov rdx, qword ptr [rax + 0x198]
    rdx = v2731;

    // 0x141c266e0: mov rbp, rax
    rbp = v2790;

    // 0x141c26738: imul rsi, r9
    rsi = v2896;

    // 0x141c2679f: mov rbx, r8
    rbx = v3013;

    // 0x141c267b2: sub rcx, rax
    rcx = v3026;

    // 0x141c267ce: add rsi, rax
    rsi = v3067;

    // 0x141c267d1: add rsi, r8
    rsi = v3075;

    // 0x141c267fe: imul rax, r9
    rax = v3119;

    // 0x141c26836: sub r8, rcx
    r8 = v3179;

    // 0x141c2684d: add rax, rcx
    rax = v3209;

    // 0x141c2685d: add r11, r10
    r11 = v3227;

    // 0x141c2686a: mov r10, r12
    r10 = v2818;

    // 0x141c2686d: xor r10, rax
    r10 = v3243;

    // 0x141c26874: mov rcx, r10
    rcx = v3254;

    // 0x141c2687b: mov r8, r10
    r8 = v3254;

    // 0x141c2688f: mov r14, r12
    r14 = v2818;

    // 0x141c26892: xor r14, rbx
    r14 = v3283;

    // 0x141c26899: mov rcx, r14
    rcx = v3294;

    // 0x141c268a0: mov r15, r14
    r15 = v3294;

    // 0x141c268c2: mov r10, r12
    r10 = v2818;

    // 0x141c268c5: xor r10, rax
    r10 = v3345;

    // 0x141c268cc: mov rcx, r10
    rcx = v3356;

    // 0x141c268d3: mov rbx, r10
    rbx = v3356;

    // 0x141c268da: shr rbx, cl
    rbx = v3371;

    // 0x141c268f1: mov r10, r12
    r10 = v2818;

    // 0x141c268f4: mov r13, r12
    r13 = v2818;

    // 0x141c268fc: xor r10, rax
    r10 = v3403;

    // 0x141c26903: mov rcx, r10
    rcx = v3427;

    // 0x141c2690a: mov r14, r10
    r14 = v3427;

    // 0x141c26962: mov r14, r13
    r14 = v3407;

    // 0x141c26965: xor r14, r10
    r14 = v3536;

    // 0x141c2696c: mov rcx, r14
    rcx = v3547;

    // 0x141c26973: mov r15, r14
    r15 = v3547;

    // 0x141c2699e: mov r13, rcx
    r13 = v3608;

    // 0x141c269a6: mov rax, qword ptr [rbp + 0x88]
    rax = v2058;

    // 0x141c269b7: mov r10, rax
    r10 = v3628;

    // 0x141c269ba: xor r10, rbx
    r10 = t1;

    // 0x141c269bd: imul r10, rbx
    r10 = t2;

    // 0x141c269c1: mov rcx, r10
    rcx = v3641;

    // 0x141c269c4: shr rcx, 0x3c
    rcx = t3;

    // 0x141c269c8: mov r8, r10
    r8 = v3641;

    // 0x141c269cb: shr r8, 0x20
    r8 = t4;

    // 0x141c269cf: shr r8, cl
    r8 = t5;

    // 0x141c269d2: xor r8, r10
    r8 = t6;

    // 0x141c269df: mov r15, rax
    r15 = v3628;

    // 0x141c269e2: xor r15, r14
    r15 = t7;

    // 0x141c269e5: imul r15, r14
    r15 = t8;

    // 0x141c269e9: mov rcx, r15
    rcx = v3688;

    // 0x141c269ec: shr rcx, 0x3c
    rcx = t9;

    // 0x141c269f0: mov r10, r15
    r10 = v3688;

    // 0x141c269f3: shr r10, 0x20
    r10 = t10;

    // 0x141c269f7: shr r10, cl
    r10 = t11;

    // 0x141c269fa: imul r8, rbx
    r8 = t12;

    // 0x141c269fe: xor r10, r15
    r10 = t13;

    // 0x141c26a01: imul r10, r14
    r10 = t14;

    // 0x141c26a05: xor r8, r10
    r8 = t15;

    // 0x141c26a12: mov r14, rax
    r14 = v3628;

    // 0x141c26a15: mov rbp, rax
    rbp = v3628;

    // 0x141c26a18: xor r14, rbx
    r14 = t16;

    // 0x141c26a1b: imul r14, rbx
    r14 = t17;

    // 0x141c26a1f: mov rcx, r14
    rcx = v3752;

    // 0x141c26a22: shr rcx, 0x3c
    rcx = t18;

    // 0x141c26a26: mov r15, r14
    r15 = v3752;

    // 0x141c26a29: shr r15, 0x20
    r15 = t19;

    // 0x141c26a2d: shr r15, cl
    r15 = t20;

    // 0x141c26a3a: xor rax, r8
    rax = t21;

    // 0x141c26a45: xor r15, r14
    r15 = t22;

    // 0x141c26a48: imul r15, rbx
    r15 = t23;

    // 0x141c26a4c: xor r15, r10
    r15 = t24;

    // 0x141c26a59: xor rcx, r15
    rcx = t25;

    // 0x141c26a5c: mov r15, rcx
    r15 = v3821;

    // 0x141c26a71: mov rbx, rbp
    rbx = v3743;

    // 0x141c26a7c: xor rbx, r8
    rbx = t26;

    // 0x141c26a7f: imul rbx, r8
    rbx = t27;

    // 0x141c26a83: mov rcx, rbx
    rcx = v3863;

    // 0x141c26a86: shr rcx, 0x3c
    rcx = t28;

    // 0x141c26a8a: mov r14, rbx
    r14 = v3863;

    // 0x141c26a8d: shr r14, 0x20
    r14 = t29;

    // 0x141c26a91: shr r14, cl
    r14 = t30;

    // 0x141c26a94: xor r14, rbx
    r14 = t31;

    // 0x141c26a97: imul r14, r8
    r14 = t32;

    // 0x141c26a9b: xor r14, r10
    r14 = t33;

    // 0x141c26aa8: xor rcx, r14
    rcx = t34;

    // 0x141c26aab: mov r14, rcx
    r14 = v3912;

    // 0x141c26ac9: sub r8, r12
    r8 = v3945;

    // 0x141c26ad4: imul r8, rcx
    r8 = v3947;

    // 0x141c26ad8: mov rcx, r15
    rcx = v3828;

    // 0x141c26adb: or rcx, rax
    rcx = t35;

    // 0x141c26ae0: or rcx, r14
    rcx = t36;

    // 0x141c26ae3: sete bl
    rbx = t37;

    // 0x141c26ae6: mov r13, rbx
    r13 = v3995;

    // 0x141c26af3: mov r14, rbp
    r14 = v3743;

    // 0x141c26af6: xor r14, rbx
    r14 = t38;

    // 0x141c26af9: imul r14, rbx
    r14 = t39;

    // 0x141c26afd: mov rcx, r14
    rcx = v4010;

    // 0x141c26b00: shr rcx, 0x3c
    rcx = t40;

    // 0x141c26b04: mov r15, r14
    r15 = v4010;

    // 0x141c26b07: shr r15, 0x20
    r15 = t41;

    // 0x141c26b0b: shr r15, cl
    r15 = t42;

    // 0x141c26b0e: and r13d, r9d
    r13 = t43;

    // 0x141c26b16: xor r15, r14
    r15 = t44;

    // 0x141c26b19: imul r15, rbx
    r15 = t45;

    // 0x141c26b1d: xor r15, r10
    r15 = t46;

    // 0x141c26b20: add r8, r12
    r8 = v3968;

    // 0x141c26b23: sub r15, r8
    r15 = t47;

    // 0x141c26b30: add rbp, r15
    rbp = t48;

    // 0x141c26b33: imul rbp, r13
    rbp = t49;

    // 0x141c26b37: add rbp, r8
    rbp = t50;

    // 0x141c26b3a: mov r12, qword ptr [rsp + 0x50]
    r12 = v2790;

    // 0x141c26b3f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141c26b51: mov r9, rcx
    r9 = v4116;

    // 0x141c26b54: mov r15, rcx
    r15 = v4116;

    // 0x141c26b57: xor r9, r8
    r9 = t51;

    // 0x141c26b5a: imul r9, r8
    r9 = t52;

    // 0x141c26b5e: mov rcx, r9
    rcx = v4131;

    // 0x141c26b61: shr rcx, 0x3c
    rcx = t53;

    // 0x141c26b65: mov rbx, r9
    rbx = v4131;

    // 0x141c26b68: shr rbx, 0x20
    rbx = t54;

    // 0x141c26b6c: shr rbx, cl
    rbx = t55;

    // 0x141c26b79: mov r14, r15
    r14 = v4122;

    // 0x141c26b7c: mov r13, r15
    r13 = v4122;

    // 0x141c26b7f: xor r14, r10
    r14 = t56;

    // 0x141c26b82: imul r14, r10
    r14 = t57;

    // 0x141c26b86: mov rcx, r14
    rcx = v4173;

    // 0x141c26b89: shr rcx, 0x3c
    rcx = t58;

    // 0x141c26b8d: mov r15, r14
    r15 = v4173;

    // 0x141c26b90: shr r15, 0x20
    r15 = t59;

    // 0x141c26b94: shr r15, cl
    r15 = t60;

    // 0x141c26b97: xor rbx, r9
    rbx = t61;

    // 0x141c26b9a: imul rbx, r8
    rbx = t62;

    // 0x141c26b9e: xor r15, r14
    r15 = t63;

    // 0x141c26ba1: imul r15, r10
    r15 = t64;

    // 0x141c26ba5: xor r15, rbx
    r15 = t65;

    // 0x141c26bb2: xor r8, r15
    r8 = t66;

    // 0x141c26bbf: mov r15, r13
    r15 = v4164;

    // 0x141c26bc2: mov r10, r13
    r10 = v4164;

    // 0x141c26bc5: xor r10, r9
    r10 = t67;

    // 0x141c26bc8: imul r10, r9
    r10 = t68;

    // 0x141c26bcc: mov rcx, r10
    rcx = v4253;

    // 0x141c26bcf: shr rcx, 0x3c
    rcx = t69;

    // 0x141c26bd3: mov r14, r10
    r14 = v4253;

    // 0x141c26bd6: shr r14, 0x20
    r14 = t70;

    // 0x141c26bda: shr r14, cl
    r14 = t71;

    // 0x141c26bdd: xor r14, r10
    r14 = t72;

    // 0x141c26be0: imul r14, r9
    r14 = t73;

    // 0x141c26be4: xor r14, rbx
    r14 = t74;

    // 0x141c26bf1: xor rcx, r14
    rcx = t75;

    // 0x141c26c04: sub r13, rbp
    r13 = t76;

    // 0x141c26c14: or rcx, r8
    rcx = t77;

    // 0x141c26c17: sete r8b
    r8 = t78;

    // 0x141c26c25: mov r10, r15
    r10 = v4242;

    // 0x141c26c2d: xor r10, r9
    r10 = t79;

    // 0x141c26c30: imul r10, r9
    r10 = t80;

    // 0x141c26c34: mov rcx, r10
    rcx = v4376;

    // 0x141c26c37: shr rcx, 0x3c
    rcx = t81;

    // 0x141c26c3b: mov r14, r10
    r14 = v4376;

    // 0x141c26c3e: shr r14, 0x20
    r14 = t82;

    // 0x141c26c42: shr r14, cl
    r14 = t83;

    // 0x141c26c45: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141c26c4e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c26c58: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141c26c72: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c26c82: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c26c92: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c26cb0: and r8b, dil
    r8 = t84;

    // 0x141c26cb3: xor r14, r10
    r14 = t85;

    // 0x141c26cb6: imul r14, r9
    r14 = t86;

    // 0x141c26cba: xor r14, rbx
    r14 = t87;

    // 0x141c26ccf: sete sil
    rsi = t88;

    // 0x141c26cd9: mov r14, rsi
    r14 = v4550;

    // 0x141c26ceb: xor r15, rsi
    r15 = t89;

    // 0x141c26cee: imul r15, rsi
    r15 = t90;

    // 0x141c26cf2: mov rcx, r15
    rcx = v4579;

    // 0x141c26cf5: shr rcx, 0x3c
    rcx = t91;

    // 0x141c26cf9: mov r8, r15
    r8 = v4579;

    // 0x141c26cfc: shr r8, 0x20
    r8 = t92;

    // 0x141c26d00: shr r8, cl
    r8 = t93;

    // 0x141c26d03: xor r8, r15
    r8 = t94;

    // 0x141c26d06: imul r8, rsi
    r8 = t95;

    // 0x141c26d0a: xor r8, rbx
    r8 = t96;

    // 0x141c26d15: mov rcx, r8
    rcx = v4619;

    // 0x141c26d18: sub rcx, rbp
    rcx = t97;

    // 0x141c26d1b: sub rcx, r13
    rcx = v4639;

    // 0x141c26d28: add rsi, rcx
    rsi = t98;

    // 0x141c26d35: mov rax, qword ptr [rsp + 0x40]
    rax = v2818;

    // 0x141c26d3a: mov rdi, rax
    rdi = v4667;

    // 0x141c26d3d: xor rdi, r9
    rdi = v4665;

    // 0x141c26d44: mov rcx, rdi
    rcx = v4678;

    // 0x141c26d4b: mov r8, rdi
    r8 = v4678;

    // 0x141c26d62: mov r11, rax
    r11 = v4667;

    // 0x141c26d65: xor r11, r10
    r11 = v4714;

    // 0x141c26d6c: mov rcx, r11
    rcx = v4725;

    // 0x141c26d73: mov rdi, r11
    rdi = v4725;

    // 0x141c26d95: mov r10, rax
    r10 = v4667;

    // 0x141c26d98: xor r10, r9
    r10 = v4776;

    // 0x141c26d9f: mov rcx, r10
    rcx = v4787;

    // 0x141c26da6: mov r11, r10
    r11 = v4787;

    // 0x141c26dd8: mov r12, rdx
    r12 = v2820;

    // 0x141c26df0: mov r15, qword ptr [rsp + 0x18]
    r15 = v3015;

    // 0x141c26dfc: add r14, rbp
    r14 = v4106;

    // 0x141c26e09: sub r9, r14
    r9 = t99;

    // 0x141c26e28: mov r10, rax
    r10 = v4667;

    // 0x141c26e2b: xor r10, r8
    r10 = v4939;

    // 0x141c26e32: mov rcx, r10
    rcx = v4950;

    // 0x141c26e39: mov r11, r10
    r11 = v4950;

    // 0x141c26e62: mov r11, rdx
    r11 = v5021;

    // 0x141c26e6f: xor rax, rdx
    rax = v5025;

    // 0x141c26e76: mov rcx, rax
    rcx = v5034;

    // 0x141c26e7d: mov r10, rax
    r10 = v5034;

    // 0x141c26ea4: mov rcx, r10
    rcx = v5094;

    // 0x141c26ea7: sub rcx, rbp
    rcx = t100;

    // 0x141c26eaa: sub rcx, r13
    rcx = v5114;

    // 0x141c26ead: sub rcx, rsi
    rcx = v5122;

    // 0x141c26eb0: sub rcx, r9
    rcx = v5130;

    // 0x141c26ebd: add rax, rcx
    rax = t101;

    // 0x141c26ec0: add r14, qword ptr [rsp + 0x68]
    r14 = t102;

    // 0x141c26ec5: add r14, r9
    r14 = v5156;

    // 0x141c26ecc: add r14, rax
    r14 = v5164;

    // 0x141c26ed7: mov r14, qword ptr [rsp + 0x88]
    r14 = v3743;

    // 0x141c26edf: mov eax, r14d
    rax = t103;

    // 0x141c26ee2: and eax, 0x420d797
    rax = t104;

    // 0x141c26ee7: add eax, eax
    rax = t105;

    // 0x141c26eee: lea ebx, [r14 + rdi]
    rbx = t106;

    // 0x141c26ef7: and ebx, ecx
    rbx = t107;

    // 0x141c26ef9: neg eax
    rax = t108;

    // 0x141c26efb: lea edx, [r14 + rax]
    rdx = t109;

    // 0x141c26eff: add edx, 0x1420d797
    rdx = t110;

    // 0x141c26f05: and edx, ecx
    rdx = t111;

    // 0x141c26f07: mov r15, r14
    r15 = v5195;

    // 0x141c26f0a: shr r15, 0x1d
    r15 = t112;

    // 0x141c26f0e: mov rax, r14
    rax = v5195;

    // 0x141c26f11: shr rax, 0x1c
    rax = t113;

    // 0x141c26f15: and eax, 0x899ab0f
    rax = t114;

    // 0x141c26f1e: setb sil
    rsi = t115;

    // 0x141c26f26: seta dil
    rdi = t116;

    // 0x141c26f2a: lea r9d, [rsi + r15]
    r9 = t117;

    // 0x141c26f34: lea r8d, [r9 + r10]
    r8 = t118;

    // 0x141c26f38: mov ebx, r8d
    rbx = t118;

    // 0x141c26f3b: and ebx, ecx
    rbx = t119;

    // 0x141c26f3d: sub r8d, eax
    r8 = t120;

    // 0x141c26f40: sub r8d, edi
    r8 = t121;

    // 0x141c26f43: and ecx, r8d
    rcx = t122;

    // 0x141c26f46: shl r8, 0x1d
    r8 = t123;

    // 0x141c26f4a: or rdx, r8
    rdx = t124;

    // 0x141c26f4d: mov r8, r14
    r8 = v5195;

    // 0x141c26f50: shr r8, 0x3a
    r8 = t125;

    // 0x141c26f54: mov r11, r14
    r11 = v5195;

    // 0x141c26f57: shr r11, 0x39
    r11 = t126;

    // 0x141c26f5b: and r11b, 0x1f
    r11 = t127;

    // 0x141c26f62: setb r10b
    r10 = t128;

    // 0x141c26f6d: sete r9b
    r9 = t129;

    // 0x141c26f71: and sil, r9b
    rsi = t130;

    // 0x141c26f74: or sil, r10b
    rsi = t131;

    // 0x141c26f77: add eax, edi
    rax = t132;

    // 0x141c26f79: neg eax
    rax = t133;

    // 0x141c26f80: sete al
    rax = t134;

    // 0x141c26f83: and dil, al
    rdi = t135;

    // 0x141c26f88: seta al
    rax = t136;

    // 0x141c26f8b: or al, dil
    rax = t137;

    // 0x141c26f8e: add al, r11b
    rax = t138;

    // 0x141c26f91: add sil, r8b
    rsi = t139;

    // 0x141c26f9e: and r9, rdx
    r9 = t140;

    // 0x141c26fa1: sub sil, al
    rsi = t141;

    // 0x141c26fa4: add sil, 0xf
    rsi = t142;

    // 0x141c26fa8: movzx eax, sil
    rax = t143;

    // 0x141c26fac: shl rax, 0x3a
    rax = t144;

    // 0x141c26fb0: or r9, rax
    r9 = t145;

    // 0x141c26fb3: mov rdx, qword ptr [rsp + 0x10]
    rdx = v4040;

    // 0x141c26fb8: or rdx, qword ptr [rsp + 0x20]
    rdx = t146;

    // 0x141c26fcc: and rax, r14
    rax = t147;

    // 0x141c26fcf: add rax, rax
    rax = t148;

    // 0x141c26fdc: lea r8, [r14 + rcx]
    r8 = t149;

    // 0x141c26fe0: mov rsi, r8
    rsi = v5586;

    // 0x141c26fe3: sub r8, rax
    r8 = t150;

    // 0x141c26fe6: mov rbp, qword ptr [rsp + 8]
    rbp = v4418;

    // 0x141c26feb: sub rbp, r9
    rbp = t151;

    // 0x141c26fee: mov rax, rbp
    rax = v5600;

    // 0x141c26ff1: mov r13, rbp
    r13 = v5600;

    // 0x141c26ffa: add r9, rax
    r9 = v5540;

    // 0x141c27007: and rsi, r10
    rsi = t152;

    // 0x141c2700a: mov rdi, r14
    rdi = v5195;

    // 0x141c2700d: shr rdi, 0x25
    rdi = t153;

    // 0x141c27011: mov rbp, r14
    rbp = v5195;

    // 0x141c27014: shr rbp, 0x24
    rbp = t154;

    // 0x141c27018: mov ebx, ebp
    rbx = t155;

    // 0x141c2701a: and ebx, 0x3325ee3
    rbx = t156;

    // 0x141c27023: adc edi, 0
    rdi = t157;

    // 0x141c27026: and r8, r10
    r8 = t158;

    // 0x141c2702c: sbb edi, ebx
    rdi = t159;

    // 0x141c2702e: add edi, 0x5992f71
    rdi = t160;

    // 0x141c27034: shl rdi, 0x25
    rdi = t161;

    // 0x141c27038: sub r8, r9
    r8 = t162;

    // 0x141c2703b: add r8, rdi
    r8 = t163;

    // 0x141c2703e: imul r8, rdx
    r8 = t164;

    // 0x141c27042: add rax, r8
    rax = v5735;

    // 0x141c27045: sub r13, rax
    r13 = t165;

    // 0x141c2705a: mov rax, qword ptr [rsp + 0x70]
    rax = v2792;

    // 0x141c27068: sub r11, r9
    r11 = t166;

    // 0x141c2706b: sub r11, r8
    r11 = t167;

    // 0x141c27078: add r11, rax
    r11 = t168;

    // 0x141c27081: lea r10, [r9 + r8]
    r10 = t169;

    // 0x141c27085: add r10, r11
    r10 = v5820;

    // 0x141c27088: mov rbx, r13
    rbx = v5747;

    // 0x141c2708b: sub rbx, r11
    rbx = v5830;

    // 0x141c27099: add r10, rbx
    r10 = v5822;

    // 0x141c2709c: mov eax, r14d
    rax = t170;

    // 0x141c2709f: and eax, 0xce1d6ae
    rax = t171;

    // 0x141c270a4: add eax, eax
    rax = t172;

    // 0x141c270ac: lea ecx, [r14 + r13]
    rcx = t173;

    // 0x141c270b5: and ecx, esi
    rcx = t174;

    // 0x141c270b7: neg eax
    rax = t175;

    // 0x141c270b9: lea edi, [r14 + rax]
    rdi = t176;

    // 0x141c270bd: add edi, 0x2ce1d6ae
    rdi = t177;

    // 0x141c270c3: and edi, esi
    rdi = t178;

    // 0x141c270c5: mov r12, r14
    r12 = v5195;

    // 0x141c270c8: shr r12, 0x1e
    r12 = t179;

    // 0x141c270cc: and r15d, 0x190f2d3f
    r15 = t180;

    // 0x141c270d8: setb dl
    rdx = t181;

    // 0x141c270df: seta al
    rax = t182;

    // 0x141c270e2: add r12d, edx
    r12 = t183;

    // 0x141c270ea: lea r13d, [r12 + rcx]
    r13 = t184;

    // 0x141c270ee: mov ecx, r13d
    rcx = t184;

    // 0x141c270f1: and ecx, esi
    rcx = t185;

    // 0x141c270f3: sub r13d, r15d
    r13 = t186;

    // 0x141c270f6: sub r13d, eax
    r13 = t187;

    // 0x141c270f9: and esi, r13d
    rsi = t188;

    // 0x141c270fc: shl r13, 0x1e
    r13 = t189;

    // 0x141c27100: or rdi, r13
    rdi = t190;

    // 0x141c27103: mov r13, r14
    r13 = v5195;

    // 0x141c27106: shr r13, 0x3c
    r13 = t191;

    // 0x141c27111: sete r12b
    r12 = t192;

    // 0x141c27115: and dl, r12b
    rdx = t193;

    // 0x141c27121: setb r12b
    r12 = t194;

    // 0x141c27125: or r12b, dl
    r12 = t195;

    // 0x141c27128: add r12b, r13b
    r12 = t196;

    // 0x141c2712d: seta cl
    rcx = t197;

    // 0x141c27130: add r15d, eax
    r15 = t198;

    // 0x141c27133: neg r15d
    r15 = t199;

    // 0x141c2713d: sete dl
    rdx = t200;

    // 0x141c27140: and al, dl
    rax = t201;

    // 0x141c27142: or al, cl
    rax = t202;

    // 0x141c27144: sub r12b, al
    r12 = t203;

    // 0x141c27151: and rax, rdi
    rax = t204;

    // 0x141c27154: sub rax, r9
    rax = t205;

    // 0x141c27157: movzx ecx, r12b
    rcx = t206;

    // 0x141c2715b: shl rcx, 0x3c
    rcx = t207;

    // 0x141c2715f: add rax, rcx
    rax = t208;

    // 0x141c27162: sub rax, r8
    rax = t209;

    // 0x141c27165: sub rax, r11
    rax = v6189;

    // 0x141c27168: sub rax, rbx
    rax = v6197;

    // 0x141c2716b: mov rcx, qword ptr [rsp + 8]
    rcx = v5832;

    // 0x141c27170: sub rcx, rbx
    rcx = v6213;

    // 0x141c27173: mov r8, qword ptr [rsp + 0x48]
    r8 = v4913;

    // 0x141c2717c: add r10, rax
    r10 = v5855;

    // 0x141c2717f: sub rcx, rax
    rcx = v6215;

    // 0x141c27182: mov r9, qword ptr [rsp + 0x18]
    r9 = v5065;

    // 0x141c2718b: add rcx, r10
    rcx = v6229;

    // 0x141c27193: mov r13, qword ptr [rsp + 0x40]
    r13 = v2818;

    // 0x141c27198: mov rsi, r13
    rsi = v6270;

    // 0x141c271a9: mov rax, rsi
    rax = v6274;

    // 0x141c271af: mov rcx, rax
    rcx = v6285;

    // 0x141c271df: add rax, rcx
    rax = v6290;

    // 0x141c271ee: add rcx, rax
    rcx = v6361;

    // 0x141c271fe: add rsi, rsi
    rsi = v6373;

    // 0x141c27201: mov rdi, rcx
    rdi = v6363;

    // 0x141c27204: sub rcx, rsi
    rcx = v6363;

    // 0x141c2720a: mov rsi, rax
    rsi = v6345;

    // 0x141c27213: mov rdx, rax
    rdx = v6345;

    // 0x141c27247: mov r11, qword ptr [rsp + 0x98]
    r11 = v4431;

    // 0x141c2724f: sub rcx, r11
    rcx = t210;

    // 0x141c27252: add rcx, rsi
    rcx = t211;

    // 0x141c2725f: mov rsi, r14
    rsi = v5195;

    // 0x141c27262: and rsi, rdx
    rsi = t212;

    // 0x141c27265: add rsi, rsi
    rsi = t213;

    // 0x141c27268: lea rax, [r14 + rdx]
    rax = t214;

    // 0x141c2726c: mov rdi, rax
    rdi = v6544;

    // 0x141c2726f: sub rax, rsi
    rax = t215;

    // 0x141c27272: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5549;

    // 0x141c27277: imul rcx, rbx
    rcx = t216;

    // 0x141c27285: and rdi, rsi
    rdi = t217;

    // 0x141c27288: shr r14, 0x23
    r14 = t218;

    // 0x141c2728c: and r14d, 0x539dff2
    r14 = t219;

    // 0x141c27293: and rax, rsi
    rax = t220;

    // 0x141c2729b: seta sil
    rsi = t221;

    // 0x141c2729f: or esi, r14d
    rsi = t222;

    // 0x141c272a5: adc ebp, 0
    rbp = t223;

    // 0x141c272a8: sub ebp, esi
    rbp = t224;

    // 0x141c272aa: add ebp, 0x29ceff9
    rbp = t225;

    // 0x141c272b0: shl rbp, 0x24
    rbp = t226;

    // 0x141c272b4: mov rdx, r11
    rdx = v6507;

    // 0x141c272b7: sub rax, r11
    rax = t227;

    // 0x141c272ba: add rax, rbp
    rax = t228;

    // 0x141c272bd: sub rax, rcx
    rax = t229;

    // 0x141c272c0: mov r11, qword ptr [rsp + 0x38]
    r11 = v4328;

    // 0x141c272c9: add rax, rcx
    rax = v6558;

    // 0x141c272cc: add rdx, rax
    rdx = t230;

    // 0x141c272cf: mov rsi, rdx
    rsi = v6700;

    // 0x141c272d2: mov r10, r9
    r10 = v6245;

    // 0x141c272d5: or r10, r8
    r10 = v6223;

    // 0x141c272d8: mov rdx, r10
    rdx = v6712;

    // 0x141c272db: mov rcx, qword ptr [rsp + 0x30]
    rcx = v4550;

    // 0x141c272e0: or rdx, rcx
    rdx = v6721;

    // 0x141c272e3: neg rax
    rax = t231;

    // 0x141c272ea: add rax, rsi
    rax = v6708;

    // 0x141c272ed: mov r14, qword ptr [rsp + 0x70]
    r14 = v2792;

    // 0x141c272f2: mov rdx, qword ptr [rsp + 0xa0]
    rdx = v4444;

    // 0x141c27319: or rdi, qword ptr [rsp + 0x28]
    rdi = v2925;

    // 0x141c2731e: or rdi, rcx
    rdi = v6791;

    // 0x141c27321: or rdi, r10
    rdi = v6798;

    // 0x141c27324: imul rdi, rsi
    rdi = v6772;

    // 0x141c27328: mov rbp, qword ptr [rsp + 0x20]
    rbp = v5777;

    // 0x141c27340: mov r8, qword ptr [rsp + 0xa8]
    r8 = v4457;

    // 0x141c27348: sub r8, rsi
    r8 = v6838;

    // 0x141c2734b: or r10, r11
    r10 = v6686;

    // 0x141c2734e: mov rdi, rbx
    rdi = v6556;

    // 0x141c27351: mov r15, qword ptr [rsp + 0x60]
    r15 = v3608;

    // 0x141c27356: or rdi, r15
    rdi = v6855;

    // 0x141c27359: or rdi, r10
    rdi = v6859;

    // 0x141c2735c: or rdi, rcx
    rdi = v6866;

    // 0x141c2735f: mov rbx, rcx
    rbx = v6721;

    // 0x141c27362: imul rdi, r8
    rdi = t232;

    // 0x141c27366: add rdi, rsi
    rdi = v6882;

    // 0x141c2737b: mov r8, qword ptr [rsp + 0x58]
    r8 = v4242;

    // 0x141c27380: sub r8, r14
    r8 = t233;

    // 0x141c27383: sub r8, rsi
    r8 = t234;

    // 0x141c27390: add r9, r8
    r9 = t235;

    // 0x141c27393: mov r8, qword ptr [rsp + 0xc8]
    r8 = v3912;

    // 0x141c2739b: or r8, qword ptr [rsp + 0xd0]
    r8 = t236;

    // 0x141c273ab: or r8, qword ptr [rsp + 0xd8]
    r8 = t237;

    // 0x141c273bd: mov r8, qword ptr [rsp + 0x90]
    r8 = v5176;

    // 0x141c273c5: lea rcx, [r12 + r8 + 0x49aff]
    rcx = t238;

    // 0x141c273d2: mov r8, qword ptr [rsp + 0x50]
    r8 = v2790;

    // 0x141c273da: mov rcx, qword ptr [rsp + 8]
    rcx = v6251;

    // 0x141c273f2: setne al
    rax = t239;

    // 0x141c273f5: or al, r11b
    rax = t239;

    // 0x141c273f8: and al, dl
    rax = t240;

    // 0x141c273fa: movzx r11d, al
    r11 = t241;

    // 0x141c273fe: or r11, rbx
    r11 = v7050;

    // 0x141c27401: or r11, r10
    r11 = v7052;

    // 0x141c27404: imul r11, r9
    r11 = t242;

    // 0x141c2743c: mov rax, r13
    rax = v7114;

    // 0x141c27442: mov rdi, rax
    rdi = v7125;

    // 0x141c27459: mov rax, rcx
    rax = v7090;

    // 0x141c27461: add r11, r9
    r11 = t243;

    // 0x141c27464: mov r13, qword ptr [rsp + 0xb8]
    r13 = v4483;

    // 0x141c2746c: mov rbp, qword ptr [rsp + 0xc0]
    rbp = v4470;

    // 0x141c27474: sub r13, rbp
    r13 = t244;

    // 0x141c27477: mov rsi, r15
    rsi = v6857;

    // 0x141c2747e: add rbp, rsi
    rbp = v7171;

    // 0x141c27481: sub r9, rbp
    r9 = t245;

    // 0x141c27484: imul r9, qword ptr [rsp + 0x10]
    r9 = t246;

    // 0x141c2748a: add rax, rdi
    rax = v7130;

    // 0x141c2749a: lea rcx, [rax + rdi]
    rcx = v7223;

    // 0x141c274a1: add rdi, rdi
    rdi = v7227;

    // 0x141c274a4: mov r10, rcx
    r10 = v7225;

    // 0x141c274a7: sub rcx, rdi
    rcx = v7225;

    // 0x141c274ad: mov rdi, rax
    rdi = v7207;

    // 0x141c274cf: mov rdx, r10
    rdx = v7277;

    // 0x141c274fd: sub rcx, rbp
    rcx = t247;

    // 0x141c27500: sub rcx, r9
    rcx = t248;

    // 0x141c27503: add rcx, rdi
    rcx = t249;

    // 0x141c27506: add rsi, r9
    rsi = v7203;

    // 0x141c27509: sub r13, rsi
    r13 = t250;

    // 0x141c2750c: mov rdx, qword ptr [rsp + 0x58]
    rdx = v4242;

    // 0x141c27511: sub rdx, rbp
    rdx = t251;

    // 0x141c27514: lea rax, [r9 + rbp]
    rax = t252;

    // 0x141c27518: sub rdx, r9
    rdx = t253;

    // 0x141c2751b: mov r11, qword ptr [rsp + 0x38]
    r11 = v4328;

    // 0x141c27524: add rax, rcx
    rax = v7438;

    // 0x141c27527: sub r13, rcx
    r13 = v7420;

    // 0x141c2752a: sub rdx, rcx
    rdx = v7440;

    // 0x141c2752d: mov rcx, r13
    rcx = v7462;

    // 0x141c27530: mov rdi, qword ptr [rsp + 0x30]
    rdi = v4550;

    // 0x141c27539: add rax, rcx
    rax = v7454;

    // 0x141c2753c: sub rdx, rcx
    rdx = v7470;

    // 0x141c2753f: sub r13, rcx
    r13 = v7462;

    // 0x141c27542: mov r9, qword ptr [rsp + 0x48]
    r9 = v4913;

    // 0x141c2754b: add rax, rdx
    rax = v7486;

    // 0x141c2754e: mov rcx, r13
    rcx = v7502;

    // 0x141c27551: sub rcx, rdx
    rcx = v7524;

    // 0x141c27554: mov r10, qword ptr [rsp + 0x18]
    r10 = v5065;

    // 0x141c2755d: add rcx, rax
    rcx = v7516;

    // 0x141c27567: mov rcx, qword ptr [rsp + 0xe8]
    rcx = v3492;

    // 0x141c2756f: mov rdx, qword ptr [rsp + 0xe0]
    rdx = v4619;

    // 0x141c27577: sub rdx, rcx
    rdx = t254;

    // 0x141c27584: add rax, rdx
    rax = t255;

    // 0x141c2758b: mov rsi, qword ptr [rsp + 0x68]
    rsi = v4405;

    // 0x141c27593: add rcx, rax
    rcx = v7587;

    // 0x141c275a3: mov rdx, rcx
    rdx = v7595;

    // 0x141c275b7: add rcx, rax
    rcx = v7617;

    // 0x141c27603: add rcx, rdx
    rcx = v7689;

    // 0x141c27606: imul rcx, qword ptr [rsp + 0x10]
    rcx = t256;

    // 0x141c2760c: sub rdx, rcx
    rdx = t257;

    // 0x141c27619: add rsi, rdx
    rsi = t258;

    // 0x141c27620: sub rdx, rsi
    rdx = v7703;

    // 0x141c27623: add r12, rdx
    r12 = t259;

    // 0x141c2762a: sub rdx, r12
    rdx = v7725;

    // 0x141c27637: add rdi, rdx
    rdi = t260;

    // 0x141c2763e: sub rdx, rdi
    rdx = v7745;

    // 0x141c2764b: add r9, rdx
    r9 = t261;

    // 0x141c27652: add rax, qword ptr [rsp + 0xf0]
    rax = v2805;

    // 0x141c2765a: add rax, rcx
    rax = t262;

    // 0x141c2765d: add rax, rsi
    rax = v7797;

    // 0x141c27660: add rax, r12
    rax = v7805;

    // 0x141c27663: add rax, rdi
    rax = v7813;

    // 0x141c27666: add rax, r9
    rax = v7821;

    // 0x141c27673: add rcx, rax
    rcx = t263;

    // 0x141c27676: add rcx, qword ptr [rsp + 0x28]
    rcx = t264;

    // 0x141c2767b: mov r12, r8
    r12 = v6973;

    // 0x141c27685: pop rbp
    rbp = v2057;

    // 0x14040e757: mov rsp, r12
    rsp = v7855;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6986;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6742;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6828;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6886;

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
    rdi = v7161;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7540;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7939;

    // 0x14001603c: mov rax, rcx
    rax = v7883;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7883;

    // 0x140016056: imul r10, r9
    r10 = t265;

    // 0x14001605a: mov rbx, r10
    rbx = v8027;

    // 0x14001605d: shr rbx, 0x20
    rbx = t266;

    // 0x140016061: mov rcx, r10
    rcx = v8027;

    // 0x140016064: shr rcx, 0x3c
    rcx = t267;

    // 0x140016068: shr rbx, cl
    rbx = t268;

    // 0x14001606b: xor rbx, r10
    rbx = t269;

    // 0x14001606e: imul rbx, r9
    rbx = t270;

    // 0x140016072: xor rbx, rax
    rbx = t271;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t272;

    // 0x140016099: xor rdi, rax
    rdi = t273;

    // 0x14001609c: xor rdi, rcx
    rdi = t274;

    // 0x14001609f: imul rbx, rdx
    rbx = t275;

    // 0x1400160aa: sub rax, rbx
    rax = t276;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8102;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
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
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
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

    // 0x1404630a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bbe6d4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bbe6e5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c266a9: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c266bc: mov qword ptr [rsp + 0x70], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141c266c9: mov qword ptr [rsp + 0xf0], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x141c266e3: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2790;

    // 0x141c266ff: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1e41e8a03afe48f7;

    // 0x141c26702: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed3f = 0x0;

    // 0x141c26714: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1e41e8a03afe48f8;

    // 0x141c26748: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x99cf2dfae6a283b1;

    // 0x141c2674f: mov qword ptr [rsp + 0x28], rdi
    *(uint64_t*)0x7fff001fed60 = v2925;

    // 0x141c26760: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x99cf2dfae6a283b2;

    // 0x141c26798: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x96d38acbddf4a4dc;

    // 0x141c267c6: mov qword ptr [rsp + 0x18], rbx
    *(uint64_t*)0x7fff001fed50 = v3015;

    // 0x141c268f7: mov qword ptr [rsp + 0x40], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141c2693b: mov qword ptr [rsp + 0xe8], r15
    *(uint8_t*)0x7fff001fee27 = 0x8b;
    *(uint8_t*)0x7fff001fee26 = 0x1c;
    *(uint8_t*)0x7fff001fee25 = 0xa0;
    *(uint8_t*)0x7fff001fee24 = 0x9d;
    *(uint8_t*)0x7fff001fee23 = 0x38;
    *(uint8_t*)0x7fff001fee22 = 0xde;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v3492;

    // 0x141c26991: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2714da083f555cf8;

    // 0x141c269a1: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3608;

    // 0x141c26a3d: mov qword ptr [rsp + 0xd8], rax
    *(uint8_t*)0x7fff001fee17 = t361;
    *(uint8_t*)0x7fff001fee16 = t362;
    *(uint8_t*)0x7fff001fee15 = t363;
    *(uint8_t*)0x7fff001fee14 = t364;
    *(uint8_t*)0x7fff001fee13 = t365;
    *(uint8_t*)0x7fff001fee12 = t366;
    *(uint8_t*)0x7fff001fee11 = t367;
    *(uint64_t*)0x7fff001fee10 = v3783;

    // 0x141c26a5f: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fee0f = t368;
    *(uint8_t*)0x7fff001fee0e = t369;
    *(uint8_t*)0x7fff001fee0d = t370;
    *(uint8_t*)0x7fff001fee0c = t371;
    *(uint8_t*)0x7fff001fee0b = t372;
    *(uint8_t*)0x7fff001fee0a = t373;
    *(uint8_t*)0x7fff001fee09 = t374;
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x141c26a74: mov qword ptr [rsp + 0x88], rbp
    *(uint8_t*)0x7fff001fedc7 = t375;
    *(uint8_t*)0x7fff001fedc6 = t376;
    *(uint8_t*)0x7fff001fedc5 = t377;
    *(uint8_t*)0x7fff001fedc4 = t378;
    *(uint8_t*)0x7fff001fedc3 = t379;
    *(uint8_t*)0x7fff001fedc2 = t380;
    *(uint8_t*)0x7fff001fedc1 = t381;
    *(uint64_t*)0x7fff001fedc0 = v3743;

    // 0x141c26aae: mov qword ptr [rsp + 0xc8], rcx
    *(uint8_t*)0x7fff001fee07 = t382;
    *(uint8_t*)0x7fff001fee06 = t383;
    *(uint8_t*)0x7fff001fee05 = t384;
    *(uint8_t*)0x7fff001fee04 = t385;
    *(uint8_t*)0x7fff001fee03 = t386;
    *(uint8_t*)0x7fff001fee02 = t387;
    *(uint8_t*)0x7fff001fee01 = t388;
    *(uint64_t*)0x7fff001fee00 = v3912;

    // 0x141c26acf: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fed58 = v3955;

    // 0x141c26b0e: and r13d, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x141c26b11: mov qword ptr [rsp + 0x10], r13
    *(uint8_t*)0x7fff001fed4f = t390;
    *(uint8_t*)0x7fff001fed4e = t391;
    *(uint8_t*)0x7fff001fed4d = t392;
    *(uint8_t*)0x7fff001fed4c = t393;
    *(uint8_t*)0x7fff001fed4b = t394;
    *(uint8_t*)0x7fff001fed4a = t395;
    *(uint8_t*)0x7fff001fed49 = t396;
    *(uint64_t*)0x7fff001fed48 = v4040;

    // 0x141c26c0b: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4328;

    // 0x141c26c28: mov qword ptr [rsp + 0x58], r15
    *(uint8_t*)0x7fff001fed97 = t397;
    *(uint8_t*)0x7fff001fed96 = t398;
    *(uint8_t*)0x7fff001fed95 = t399;
    *(uint8_t*)0x7fff001fed94 = t400;
    *(uint8_t*)0x7fff001fed93 = t401;
    *(uint8_t*)0x7fff001fed92 = t402;
    *(uint8_t*)0x7fff001fed91 = t403;
    *(uint64_t*)0x7fff001fed90 = v4242;

    // 0x141c26c49: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7f;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0xb6;
    *(uint8_t*)0x7fff001feda3 = 0xe4;
    *(uint8_t*)0x7fff001feda2 = 0x27;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint64_t*)0x7fff001feda0 = v4405;

    // 0x141c26c53: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed47 = t404;
    *(uint8_t*)0x7fff001fed46 = t405;
    *(uint8_t*)0x7fff001fed45 = t406;
    *(uint8_t*)0x7fff001fed44 = t407;
    *(uint8_t*)0x7fff001fed43 = t408;
    *(uint8_t*)0x7fff001fed42 = t409;
    *(uint8_t*)0x7fff001fed41 = t410;
    *(uint64_t*)0x7fff001fed40 = v4418;

    // 0x141c26c5d: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v4431;

    // 0x141c26c6a: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v4444;

    // 0x141c26c7a: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fede7 = t418;
    *(uint8_t*)0x7fff001fede6 = t419;
    *(uint8_t*)0x7fff001fede5 = t420;
    *(uint8_t*)0x7fff001fede4 = t421;
    *(uint8_t*)0x7fff001fede3 = t422;
    *(uint8_t*)0x7fff001fede2 = t423;
    *(uint8_t*)0x7fff001fede1 = t424;
    *(uint64_t*)0x7fff001fede0 = v4457;

    // 0x141c26c8a: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fedff = t425;
    *(uint8_t*)0x7fff001fedfe = t426;
    *(uint8_t*)0x7fff001fedfd = t427;
    *(uint8_t*)0x7fff001fedfc = t428;
    *(uint8_t*)0x7fff001fedfb = t429;
    *(uint8_t*)0x7fff001fedfa = t430;
    *(uint8_t*)0x7fff001fedf9 = t431;
    *(uint64_t*)0x7fff001fedf8 = v4470;

    // 0x141c26c9a: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v4483;

    // 0x141c26cac: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3235;

    // 0x141c26cc7: cmp r14, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x141c26cdc: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4550;

    // 0x141c26d0d: mov qword ptr [rsp + 0xe0], r8
    *(uint8_t*)0x7fff001fee1f = t440;
    *(uint8_t*)0x7fff001fee1e = t441;
    *(uint8_t*)0x7fff001fee1d = t442;
    *(uint8_t*)0x7fff001fee1c = t443;
    *(uint8_t*)0x7fff001fee1b = t444;
    *(uint8_t*)0x7fff001fee1a = t445;
    *(uint8_t*)0x7fff001fee19 = t446;
    *(uint64_t*)0x7fff001fee18 = v4619;

    // 0x141c26de1: mov byte ptr [rsp + 6], bl
    *(uint8_t*)0x7fff001fed3e = 0xca;

    // 0x141c26de8: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001fedbf = 0x62;
    *(uint8_t*)0x7fff001fedbe = 0x5e;
    *(uint8_t*)0x7fff001fedbd = 0x90;
    *(uint8_t*)0x7fff001fedbc = 0xdf;
    *(uint8_t*)0x7fff001fedbb = 0xc;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0x32;
    *(uint64_t*)0x7fff001fedb8 = v2820;

    // 0x141c26e0f: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4913;

    // 0x141c26e5c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd90e86308f6939b3;

    // 0x141c26e8d: mov qword ptr [rsp + 0x18], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5065;

    // 0x141c26e9c: mov qword ptr [rsp + 0xb0], r10
    *(uint8_t*)0x7fff001fedef = 0xad;
    *(uint8_t*)0x7fff001fedee = 0x19;
    *(uint8_t*)0x7fff001feded = 0xaa;
    *(uint8_t*)0x7fff001fedec = 0xc6;
    *(uint8_t*)0x7fff001fedeb = 0x65;
    *(uint8_t*)0x7fff001fedea = 0x6f;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v5094;

    // 0x141c26ecf: mov qword ptr [rsp + 0x90], r14
    *(uint8_t*)0x7fff001fedcf = t447;
    *(uint8_t*)0x7fff001fedce = t448;
    *(uint8_t*)0x7fff001fedcd = t449;
    *(uint8_t*)0x7fff001fedcc = t450;
    *(uint8_t*)0x7fff001fedcb = t451;
    *(uint8_t*)0x7fff001fedca = t452;
    *(uint8_t*)0x7fff001fedc9 = t453;
    *(uint64_t*)0x7fff001fedc8 = v5176;

    // 0x141c26edf: mov eax, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x141c26ee2: and eax, 0x420d797
    *(bytes<0>*)<sym> = t455;

    // 0x141c26ee7: add eax, eax
    *(bytes<0>*)<sym> = t456;

    // 0x141c26eee: lea ebx, [r14 + rdi]
    *(bytes<0>*)<sym> = t457;

    // 0x141c26ef7: and ebx, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x141c26ef9: neg eax
    *(bytes<0>*)<sym> = t459;

    // 0x141c26efb: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t460;

    // 0x141c26eff: add edx, 0x1420d797
    *(bytes<0>*)<sym> = t461;

    // 0x141c26f05: and edx, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x141c26f15: and eax, 0x899ab0f
    *(bytes<0>*)<sym> = t463;

    // 0x141c26f1c: cmp ebx, edi
    *(bytes<0>*)<sym> = t464;

    // 0x141c26f24: cmp edx, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x141c26f2a: lea r9d, [rsi + r15]
    *(bytes<0>*)<sym> = t466;

    // 0x141c26f34: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t467;

    // 0x141c26f3b: and ebx, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x141c26f3d: sub r8d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x141c26f40: sub r8d, edi
    *(bytes<0>*)<sym> = t470;

    // 0x141c26f43: and ecx, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x141c26f5f: cmp ebx, r10d
    *(bytes<0>*)<sym> = t472;

    // 0x141c26f66: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t473;

    // 0x141c26f77: add eax, edi
    *(bytes<0>*)<sym> = t474;

    // 0x141c26f79: neg eax
    *(bytes<0>*)<sym> = t475;

    // 0x141c26f7b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t476;

    // 0x141c26f86: cmp ecx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x141c26fa8: movzx eax, sil
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x141c26fbd: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fed4f = t480;
    *(uint8_t*)0x7fff001fed4e = t481;
    *(uint8_t*)0x7fff001fed4d = t482;
    *(uint8_t*)0x7fff001fed4c = t483;
    *(uint8_t*)0x7fff001fed4b = t484;
    *(uint8_t*)0x7fff001fed4a = t485;
    *(uint8_t*)0x7fff001fed49 = t486;
    *(uint64_t*)0x7fff001fed48 = v5549;

    // 0x141c27018: mov ebx, ebp
    *(bytes<0>*)<sym> = t487;

    // 0x141c2701a: and ebx, 0x3325ee3
    *(bytes<0>*)<sym> = t488;

    // 0x141c27020: cmp rsi, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x141c27023: adc edi, 0
    *(bytes<0>*)<sym> = t490;

    // 0x141c27029: cmp rsi, r8
    *(bytes<0>*)<sym> = t491;

    // 0x141c2702c: sbb edi, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x141c2702e: add edi, 0x5992f71
    *(bytes<0>*)<sym> = t493;

    // 0x141c27055: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x39;
    *(uint8_t*)0x7fff001fedb6 = 0xed;
    *(uint8_t*)0x7fff001fedb5 = 0x9a;
    *(uint8_t*)0x7fff001fedb4 = 0xf6;
    *(uint8_t*)0x7fff001fedb3 = 0x97;
    *(uint8_t*)0x7fff001fedb2 = 0xa4;
    *(uint8_t*)0x7fff001fedb1 = 0x18;
    *(uint64_t*)0x7fff001fedb0 = v5757;

    // 0x141c27063: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fed5f = 0x39;
    *(uint8_t*)0x7fff001fed5e = 0xee;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0xf5;
    *(uint8_t*)0x7fff001fed5b = 0x97;
    *(uint8_t*)0x7fff001fed5a = 0xc4;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v5777;

    // 0x141c2708e: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001fed47 = t494;
    *(uint8_t*)0x7fff001fed46 = t495;
    *(uint8_t*)0x7fff001fed45 = t496;
    *(uint8_t*)0x7fff001fed44 = t497;
    *(uint8_t*)0x7fff001fed43 = t498;
    *(uint8_t*)0x7fff001fed42 = t499;
    *(uint8_t*)0x7fff001fed41 = t500;
    *(uint64_t*)0x7fff001fed40 = v5832;

    // 0x141c2709c: mov eax, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x141c2709f: and eax, 0xce1d6ae
    *(bytes<0>*)<sym> = t501;

    // 0x141c270a4: add eax, eax
    *(bytes<0>*)<sym> = t502;

    // 0x141c270ac: lea ecx, [r14 + r13]
    *(bytes<0>*)<sym> = t503;

    // 0x141c270b5: and ecx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x141c270b7: neg eax
    *(bytes<0>*)<sym> = t505;

    // 0x141c270b9: lea edi, [r14 + rax]
    *(bytes<0>*)<sym> = t506;

    // 0x141c270bd: add edi, 0x2ce1d6ae
    *(bytes<0>*)<sym> = t507;

    // 0x141c270c3: and edi, esi
    *(bytes<0>*)<sym> = t508;

    // 0x141c270cc: and r15d, 0x190f2d3f
    *(bytes<0>*)<sym> = t509;

    // 0x141c270d5: cmp ecx, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x141c270dd: cmp edi, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x141c270e2: add r12d, edx
    *(bytes<0>*)<sym> = t512;

    // 0x141c270ea: lea r13d, [r12 + rcx]
    *(bytes<0>*)<sym> = t513;

    // 0x141c270f1: and ecx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x141c270f3: sub r13d, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x141c270f6: sub r13d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x141c270f9: and esi, r13d
    *(bytes<0>*)<sym> = t517;

    // 0x141c2710a: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t518;

    // 0x141c2711e: cmp ecx, r12d
    *(bytes<0>*)<sym> = t519;

    // 0x141c2712b: cmp esi, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x141c27130: add r15d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x141c27133: neg r15d
    *(bytes<0>*)<sym> = t522;

    // 0x141c27136: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t523;

    // 0x141c27157: movzx ecx, r12b
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x141c2718e: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed47 = t526;
    *(uint8_t*)0x7fff001fed46 = t527;
    *(uint8_t*)0x7fff001fed45 = t528;
    *(uint8_t*)0x7fff001fed44 = t529;
    *(uint8_t*)0x7fff001fed43 = t530;
    *(uint8_t*)0x7fff001fed42 = t531;
    *(uint8_t*)0x7fff001fed41 = t532;
    *(uint64_t*)0x7fff001fed40 = v6251;

    // 0x141c2722f: cmp rdi, rdx
    *(bytes<0>*)<sym> = v6432;

    // 0x141c27238: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c2728c: and r14d, 0x539dff2
    *(bytes<0>*)<sym> = t533;

    // 0x141c27298: cmp rax, rdi
    *(bytes<0>*)<sym> = t534;

    // 0x141c2729f: or esi, r14d
    *(bytes<0>*)<sym> = t535;

    // 0x141c272a2: cmp rdi, rdx
    *(bytes<0>*)<sym> = t536;

    // 0x141c272a5: adc ebp, 0
    *(bytes<0>*)<sym> = t537;

    // 0x141c272a8: sub ebp, esi
    *(bytes<0>*)<sym> = t538;

    // 0x141c272aa: add ebp, 0x29ceff9
    *(bytes<0>*)<sym> = t539;

    // 0x141c273cd: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed67 = t540;
    *(uint8_t*)0x7fff001fed66 = t541;
    *(uint8_t*)0x7fff001fed65 = t542;
    *(uint8_t*)0x7fff001fed64 = t543;
    *(uint8_t*)0x7fff001fed63 = t544;
    *(uint8_t*)0x7fff001fed62 = t545;
    *(uint8_t*)0x7fff001fed61 = t546;
    *(uint64_t*)0x7fff001fed60 = v6960;

    // 0x141c273d7: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v6960;

    // 0x141c273df: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v6986;

    // 0x141c273e3: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v6742;

    // 0x141c273e7: mov qword ptr [r8 + 0x48], rbp
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6828;

    // 0x141c273eb: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t561;
    *(uint8_t*)0x7fff001fef3e = t562;
    *(uint8_t*)0x7fff001fef3d = t563;
    *(uint8_t*)0x7fff001fef3c = t564;
    *(uint8_t*)0x7fff001fef3b = t565;
    *(uint8_t*)0x7fff001fef3a = t566;
    *(uint8_t*)0x7fff001fef39 = t567;
    *(uint64_t*)0x7fff001fef38 = v6886;

    // 0x141c273fa: movzx r11d, al
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x141c274d8: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c274e0: cmp rdx, 0x3d1234d3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c274ea: mov qword ptr [r8 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t570;
    *(uint8_t*)0x7fff001fef9e = t571;
    *(uint8_t*)0x7fff001fef9d = t572;
    *(uint8_t*)0x7fff001fef9c = t573;
    *(uint8_t*)0x7fff001fef9b = t574;
    *(uint8_t*)0x7fff001fef9a = t575;
    *(uint8_t*)0x7fff001fef99 = t576;
    *(uint64_t*)0x7fff001fef98 = v7161;

    // 0x141c27560: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t577;
    *(uint8_t*)0x7fff001fefb6 = t578;
    *(uint8_t*)0x7fff001fefb5 = t579;
    *(uint8_t*)0x7fff001fefb4 = t580;
    *(uint8_t*)0x7fff001fefb3 = t581;
    *(uint8_t*)0x7fff001fefb2 = t582;
    *(uint8_t*)0x7fff001fefb1 = t583;
    *(uint64_t*)0x7fff001fefb0 = v7540;

    // 0x141c275ba: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7629;

    // 0x141c275d6: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7658;

    // 0x14040e75a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x14040e75f;

    // 0x14040e767: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x14040e76b;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t584;
    *(uint8_t*)0x7fff001feff6 = t585;
    *(uint8_t*)0x7fff001feff5 = t586;
    *(uint8_t*)0x7fff001feff4 = t587;
    *(uint8_t*)0x7fff001feff3 = t588;
    *(uint8_t*)0x7fff001feff2 = t589;
    *(uint8_t*)0x7fff001feff1 = t590;
    *(uint64_t*)0x7fff001feff0 = v7895;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t591;
    *(uint8_t*)0x7fff001fefee = t592;
    *(uint8_t*)0x7fff001fefed = t593;
    *(uint8_t*)0x7fff001fefec = t594;
    *(uint8_t*)0x7fff001fefeb = t595;
    *(uint8_t*)0x7fff001fefea = t596;
    *(uint8_t*)0x7fff001fefe9 = t597;
    *(uint64_t*)0x7fff001fefe8 = v7903;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t598;
    *(uint8_t*)0x7fff001fefe6 = t599;
    *(uint8_t*)0x7fff001fefe5 = t600;
    *(uint8_t*)0x7fff001fefe4 = t601;
    *(uint8_t*)0x7fff001fefe3 = t602;
    *(uint8_t*)0x7fff001fefe2 = t603;
    *(uint8_t*)0x7fff001fefe1 = t604;
    *(uint64_t*)0x7fff001fefe0 = v7935;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t605;
    *(uint8_t*)0x7fff001fefde = t606;
    *(uint8_t*)0x7fff001fefdd = t607;
    *(uint8_t*)0x7fff001fefdc = t608;
    *(uint8_t*)0x7fff001fefdb = t609;
    *(uint8_t*)0x7fff001fefda = t610;
    *(uint8_t*)0x7fff001fefd9 = t611;
    *(uint64_t*)0x7fff001fefd8 = v7933;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff047 = t612;
    *(uint8_t*)0x7fff001ff046 = t613;
    *(uint8_t*)0x7fff001ff045 = t614;
    *(uint8_t*)0x7fff001ff044 = t615;
    *(uint8_t*)0x7fff001ff043 = t616;
    *(uint8_t*)0x7fff001ff042 = t617;
    *(uint8_t*)0x7fff001ff041 = t618;
    *(uint64_t*)0x7fff001ff040 = v7889;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xb9df70b599b72480: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t619;
    *(uint8_t*)0xb9df70b599b72480 = t619;

    // 0xb9df70b599b72482: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t620;
    *(uint8_t*)0xb9df70b599b72480 = t620;

    // 0xb9df70b599b72484: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t621;
    *(uint8_t*)0xb9df70b599b72480 = t621;

    // 0xb9df70b599b72486: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t622;
    *(uint8_t*)0xb9df70b599b72480 = t622;

    // 0xb9df70b599b72488: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t623;
    *(uint8_t*)0xb9df70b599b72480 = t623;

    // 0xb9df70b599b7248a: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t624;
    *(uint8_t*)0xb9df70b599b72480 = t624;

    // 0xb9df70b599b7248c: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t625;
    *(uint8_t*)0xb9df70b599b72480 = t625;

    // 0xb9df70b599b7248e: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t626;
    *(uint8_t*)0xb9df70b599b72480 = t626;

    // 0xb9df70b599b72490: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t627;
    *(uint8_t*)0xb9df70b599b72480 = t627;

    // 0xb9df70b599b72492: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t628;
    *(uint8_t*)0xb9df70b599b72480 = t628;

    // 0xb9df70b599b72494: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t629;
    *(uint8_t*)0xb9df70b599b72480 = t629;

    // 0xb9df70b599b72496: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t630;
    *(uint8_t*)0xb9df70b599b72480 = t630;

    // 0xb9df70b599b72498: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t631;
    *(uint8_t*)0xb9df70b599b72480 = t631;

    // 0xb9df70b599b7249a: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t632;
    *(uint8_t*)0xb9df70b599b72480 = t632;

    // 0xb9df70b599b7249c: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t633;
    *(uint8_t*)0xb9df70b599b72480 = t633;

    // 0xb9df70b599b7249e: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t634;
    *(uint8_t*)0xb9df70b599b72480 = t634;

    // 0xb9df70b599b724a0: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t635;
    *(uint8_t*)0xb9df70b599b72480 = t635;

    // 0xb9df70b599b724a2: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t636;
    *(uint8_t*)0xb9df70b599b72480 = t636;

    // 0xb9df70b599b724a4: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t637;
    *(uint8_t*)0xb9df70b599b72480 = t637;

    // 0xb9df70b599b724a6: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t638;
    *(uint8_t*)0xb9df70b599b72480 = t638;

    // 0xb9df70b599b724a8: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t639;
    *(uint8_t*)0xb9df70b599b72480 = t639;

    // 0xb9df70b599b724aa: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t640;
    *(uint8_t*)0xb9df70b599b72480 = t640;

    // 0xb9df70b599b724ac: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t641;
    *(uint8_t*)0xb9df70b599b72480 = t641;

    // 0xb9df70b599b724ae: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t642;
    *(uint8_t*)0xb9df70b599b72480 = t642;

    // 0xb9df70b599b724b0: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t643;
    *(uint8_t*)0xb9df70b599b72480 = t643;

    // 0xb9df70b599b724b2: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t644;
    *(uint8_t*)0xb9df70b599b72480 = t644;

    // 0xb9df70b599b724b4: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t645;
    *(uint8_t*)0xb9df70b599b72480 = t645;

    // 0xb9df70b599b724b6: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t646;
    *(uint8_t*)0xb9df70b599b72480 = t646;

    // 0xb9df70b599b724b8: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t647;
    *(uint8_t*)0xb9df70b599b72480 = t647;

    // 0xb9df70b599b724ba: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t648;
    *(uint8_t*)0xb9df70b599b72480 = t648;

    // 0xb9df70b599b724bc: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t649;
    *(uint8_t*)0xb9df70b599b72480 = t649;

    // 0xb9df70b599b724be: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t650;
    *(uint8_t*)0xb9df70b599b72480 = t650;

    // 0xb9df70b599b724c0: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t651;
    *(uint8_t*)0xb9df70b599b72480 = t651;

    // 0xb9df70b599b724c2: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t652;
    *(uint8_t*)0xb9df70b599b72480 = t652;

    // 0xb9df70b599b724c4: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t653;
    *(uint8_t*)0xb9df70b599b72480 = t653;

    // 0xb9df70b599b724c6: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t654;
    *(uint8_t*)0xb9df70b599b72480 = t654;

    // 0xb9df70b599b724c8: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t655;
    *(uint8_t*)0xb9df70b599b72480 = t655;

    // 0xb9df70b599b724ca: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t656;
    *(uint8_t*)0xb9df70b599b72480 = t656;

    // 0xb9df70b599b724cc: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t657;
    *(uint8_t*)0xb9df70b599b72480 = t657;

    // 0xb9df70b599b724ce: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t658;
    *(uint8_t*)0xb9df70b599b72480 = t658;

    // 0xb9df70b599b724d0: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t659;
    *(uint8_t*)0xb9df70b599b72480 = t659;

    // 0xb9df70b599b724d2: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t660;
    *(uint8_t*)0xb9df70b599b72480 = t660;

    // 0xb9df70b599b724d4: add byte ptr [rax], al
    *(uint8_t*)0xb9df70b599b72480 = t661;
    *(uint8_t*)0xb9df70b599b72480 = t661;
```
