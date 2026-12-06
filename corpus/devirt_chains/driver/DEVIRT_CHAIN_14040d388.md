# Devirtualized pseudocode — chain driver_14040d388

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040d388` |
| seed | `0x1e255989b2bb398` |
| insns_emulated | `4000` |
| expected_insns | `1729` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bbed8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1638 |
| raw mem_writes | 6035 |
| stmts after lifting | 3409 |
| constant-only writes before fold | 1611 |
| constant-only writes after fold  | 1611 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 973 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bbeda
```

## CSE common sub-expressions

```
    t1 = (v3256 ^ v2059)
    t2 = (v3558 >> 0xc)
    t3 = zext<?>(v3567)
    t4 = zext<?>(v3570)
    t5 = zext<?>(v3578)
    t6 = zext<?>(v3581)
    t7 = zext<?>(v3589)
    t8 = zext<?>(v3598)
    t9 = zext<?>(v3612)
   t10 = zext<?>(v3620)
   t11 = zext<?>(v3629)
   t12 = zext<?>(v3632)
   t13 = zext<?>(v3641)
   t14 = (v3649 >> 0x26)
   t15 = zext<?>(v3660)
   t16 = zext<?>(v3663)
   t17 = zext<?>(v3671)
   t18 = zext<?>(v3674)
   t19 = concat(0x0, ((v3695 == 0) ? 0x1 : 0x0))
   t20 = zext<?>(v3699)
   t21 = zext<?>(v3710)
   t22 = concat(0x0, (((~(v3728) & ~(v3732)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3736)
   t24 = zext<?>(v3755)
   t25 = concat(0x0, (((~(v3773) & ~(v3777)) == 1) ? 0x1 : 0x0))
   t26 = (v3556 >> 0x25)
   t27 = zext<?>(v3788)
   t28 = zext<?>(v3796)
   t29 = zext<?>(v3799)
   t30 = zext<?>(v3808)
   t31 = zext<?>(v3818)
   t32 = zext<?>(v3827)
   t33 = (v3828 << 0x1a)
   t34 = (v3642 | v3838)
   t35 = zext<?>(v3854)
   t36 = zext<?>(v3878)
   t37 = zext<?>(v3886)
   t38 = zext<?>(v3894)
   t39 = concat(0x0, ((v3916 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3920)
   t41 = zext<?>(v3928)
   t42 = zext<?>(v3939)
   t43 = concat(0x0, ((v3956 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3964)
   t45 = zext<?>(v3972)
   t46 = zext<?>(v3981)
   t47 = concat(0x0, ((v4002 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4006)
   t49 = concat(0x0, (((~(v4023) & ~(v4027)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4031)
   t51 = zext<?>(v4041)
   t52 = zext<?>(v4065)
   t53 = zext<?>(v4080)
   t54 = concat(0x0, ((v4087 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4091)
   t56 = concat(0x0, (((~(v4108) & ~(v4112)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4116)
   t58 = zext<?>(v4132)
   t59 = concat(extract<63:16>(v4135), (extract<15:0>(v4041) + zext<?>(v4126)))
   t60 = zext<?>(v4145)
   t61 = zext<?>(v4154)
   t62 = (v4155 << 0x34)
   t63 = (v3845 & v4170)
   t64 = (v4172 | v4163)
   t65 = (v4186 & v4179)
   t66 = (v4179 >> 0x28)
   t67 = (v4204 * v4202)
   t68 = extract<127:64>((zext<?>(v4204) * 0xf6d3c70000000000))
   t69 = (v4195 * 0x28cf)
   t70 = (v4221 * v4219)
   t71 = extract<127:64>((zext<?>(v4221) * 0x50845428cff6d3c7))
   t72 = (v4215 + v4213)
   t73 = (v4223 + v4211)
   t74 = ((v4224 + v4228) + zext<?>(v4238))
   t75 = zext<?>(v4417)
   t76 = zext<?>(v4420)
   t77 = (v4428 >> 0x1a)
   t78 = concat(0x0, ((v4446 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4454)
   t80 = zext<?>(v4465)
   t81 = (v4466 << 0x1a)
   t82 = (v4421 | v4470)
   t83 = zext<?>(v4484)
   t84 = (v4236 >> 0x34)
   t85 = zext<?>(v4499)
   t86 = zext<?>(v4507)
   t87 = concat(0x0, ((v4529 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4533)
   t89 = concat(0x0, ((v4550 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4562)
   t91 = zext<?>(v4570)
   t92 = zext<?>(v4579)
   t93 = (v4580 << 0x34)
   t94 = (v4477 & v4595)
   t95 = (v4597 | v4588)
   t96 = zext<?>(v4970)
   t97 = zext<?>(v4978)
   t98 = zext<?>(v5002)
   t99 = (v5035 >> 0x1f)
  t100 = zext<?>(v5055)
  t101 = zext<?>(v5058)
  t102 = concat(0x0, (((~(v5075) & ~(v5079)) == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, (((~(v5092) & ~(v5096)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5100)
  t105 = zext<?>(v5111)
  t106 = zext<?>(v5120)
  t107 = (v5121 << 0x1f)
  t108 = zext<?>(v5145)
  t109 = zext<?>(v5153)
  t110 = (v4359 >> 0x3e)
  t111 = concat(0x0, extract<7:0>(v5168))
  t112 = concat(0x0, (((~(v5186) & ~(v5190)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v5194)
  t114 = concat(extract<63:8>(v5195), ((v5208 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, ((((~(v5075) & ~(v5079)) == 1) ? 0x1 : 0x0) & ((v5208 == 1) ? 0x1 : 0x0)))
  t116 = concat(0x0, (((((~(v5075) & ~(v5079)) == 1) ? 0x1 : 0x0) & ((v5208 == 1) ? 0x1 : 0x0)) | (((~(v5186) & ~(v5190)) == 1) ? 0x1 : 0x0)))
  t117 = concat(extract<63:8>(v5195), (((~(v5228) & ~(v5232)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5236)
  t119 = zext<?>(v5245)
  t120 = concat(extract<63:8>(v5246), ((v5259 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (extract<7:0>(v5168) + (((((~(v5075) & ~(v5079)) == 1) ? 0x1 : 0x0) & ((v5208 == 1) ? 0x1 : 0x0)) | (((~(v5186) & ~(v5190)) == 1) ? 0x1 : 0x0))))
  t122 = concat(0x0, ((((~(v5092) & ~(v5096)) == 1) ? 0x1 : 0x0) & ((v5259 == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, (((((~(v5092) & ~(v5096)) == 1) ? 0x1 : 0x0) & ((v5259 == 1) ? 0x1 : 0x0)) | (((~(v5228) & ~(v5232)) == 1) ? 0x1 : 0x0)))
  t124 = concat(0x0, ((((((~(v5092) & ~(v5096)) == 1) ? 0x1 : 0x0) & ((v5259 == 1) ? 0x1 : 0x0)) | (((~(v5228) & ~(v5232)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5168)))
  t125 = concat(0x0, ((extract<7:0>(v5168) + (((((~(v5075) & ~(v5079)) == 1) ? 0x1 : 0x0) & ((v5208 == 1) ? 0x1 : 0x0)) | (((~(v5186) & ~(v5190)) == 1) ? 0x1 : 0x0))) - ((((((~(v5092) & ~(v5096)) == 1) ? 0x1 : 0x0) & ((v5259 == 1) ? 0x1 : 0x0)) | (((~(v5228) & ~(v5232)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5168))))
  t126 = zext<?>(v5310)
  t127 = (v5311 << 0x3e)
  t128 = (v5138 & v5320)
  t129 = (v5322 | v5313)
  t130 = (v5338 ^ v5336)
  t131 = (v5340 * v5336)
  t132 = (v5351 >> 0x3c)
  t133 = (v5360 >> 0x20)
  t134 = (v5362 >> (zext<64>(extract<7:0>(v5353)) & 0x3f))
  t135 = (v5369 ^ v5347)
  t136 = (v5376 * v5336)
  t137 = (v5389 ^ v5387)
  t138 = (v5391 * v5387)
  t139 = (v5402 >> 0x3c)
  t140 = (v5411 >> 0x20)
  t141 = (v5413 >> (zext<64>(extract<7:0>(v5404)) & 0x3f))
  t142 = (v5420 ^ v5398)
  t143 = (v5427 * v5387)
  t144 = (v5434 ^ v5383)
  t145 = (v5445 ^ v5438)
  t146 = (v5456 ^ v5454)
  t147 = (v5469 * v5454)
  t148 = (v5480 >> 0x3c)
  t149 = (v5489 >> 0x20)
  t150 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
  t151 = (v5498 ^ v5476)
  t152 = (v5505 * v5454)
  t153 = (v5512 ^ v5383)
  t154 = (v5534 ^ v5516)
  t155 = (v5536 | v5447)
  t156 = concat(0x0, ((v5555 == 1) ? 0x1 : 0x0))
  t157 = (v5561 ^ v5559)
  t158 = (v5563 * v5559)
  t159 = (v5574 >> 0x3c)
  t160 = (v5583 >> 0x20)
  t161 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
  t162 = (v5592 ^ v5570)
  t163 = (v5599 * v5559)
  t164 = (v5606 ^ v5383)
  t165 = concat(0x0, ((v5625 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v5631)
  t167 = (v4954 * v5639)
  t168 = (v5665 + v5673)
  t169 = zext<?>(v5714)
  t170 = zext<?>(v5717)
  t171 = zext<?>(v5725)
  t172 = zext<?>(v5728)
  t173 = (v5736 >> 0x1f)
  t174 = zext<?>(v5747)
  t175 = zext<?>(v5750)
  t176 = zext<?>(v5766)
  t177 = (v5767 << 0x1f)
  t178 = (v5729 | v5777)
  t179 = zext<?>(v5791)
  t180 = (v5799 >> 0x3e)
  t181 = concat(extract<63:8>(v5801), (extract<7:0>(v5801) + zext<?>(v5810)))
  t182 = zext<?>(v5825)
  t183 = (v5826 << 0x3e)
  t184 = (v5784 & v5320)
  t185 = (v5835 - v5700)
  t186 = (v5842 + v5828)
  t187 = (v5850 * v5639)
  t188 = (v5858 + v5704)
  t189 = (v5978 * v5992)
  t190 = (v6006 + v5994)
  t191 = (v6038 + v6048)
  t192 = (v6225 * v5992)
  t193 = (v6277 + v6285)
  t194 = (v6305 + v6313)
  t195 = (v6434 * v5992)
  t196 = (v6458 + v6446)
  t197 = (v6482 + v6490)
  t198 = (v7181 ^ v7177)
  t199 = (v7183 * v7177)
  t200 = (v7194 >> 0x3c)
  t201 = (v7203 >> 0x20)
  t202 = (v7205 >> (zext<64>(extract<7:0>(v7196)) & 0x3f))
  t203 = (v7221 ^ v7219)
  t204 = (v7225 * v7219)
  t205 = (v7236 >> 0x3c)
  t206 = (v7245 >> 0x20)
  t207 = (v7247 >> (zext<64>(extract<7:0>(v7238)) & 0x3f))
  t208 = (v7212 ^ v7190)
  t209 = (v7261 * v7177)
  t210 = (v7254 ^ v7232)
  t211 = (v7272 * v7219)
  t212 = (v7268 ^ v7279)
  t213 = (v7290 ^ v7283)
  t214 = (v7314 ^ v7312)
  t215 = (v7316 * v7312)
  t216 = (v7327 >> 0x3c)
  t217 = (v7336 >> 0x20)
  t218 = (v7338 >> (zext<64>(extract<7:0>(v7329)) & 0x3f))
  t219 = (v7345 ^ v7323)
  t220 = (v7352 * v7312)
  t221 = (v7359 ^ v7279)
  t222 = (v7370 ^ v7363)
  t223 = (v7394 ^ v7392)
  t224 = (v7396 * v7392)
  t225 = (v7407 >> 0x3c)
  t226 = (v7416 >> 0x20)
  t227 = (v7418 >> (zext<64>(extract<7:0>(v7409)) & 0x3f))
  t228 = (v7425 ^ v7403)
  t229 = (v7432 * v7392)
  t230 = (v7439 ^ v7279)
  t231 = (v7450 ^ v7443)
  t232 = (v7510 | v7299)
  t233 = (v7512 | v7459)
  t234 = concat(0x0, ((v7531 == 1) ? 0x1 : 0x0))
  t235 = (v7537 ^ v7535)
  t236 = (v7539 * v7535)
  t237 = (v7550 >> 0x3c)
  t238 = (v7559 >> 0x20)
  t239 = (v7561 >> (zext<64>(extract<7:0>(v7552)) & 0x3f))
  t240 = (v7568 ^ v7546)
  t241 = (v7575 * v7535)
  t242 = (v7582 ^ v7279)
  t243 = (v7604 - v7169)
  t244 = (v7606 - v7506)
  t245 = (v7622 + v7614)
  t246 = (v7634 ^ v7632)
  t247 = (v7636 * v7632)
  t248 = (v7647 >> 0x3c)
  t249 = (v7656 >> 0x20)
  t250 = (v7658 >> (zext<64>(extract<7:0>(v7649)) & 0x3f))
  t251 = (v7665 ^ v7643)
  t252 = (v7672 * v7632)
  t253 = (v7679 ^ v5383)
  t254 = zext<?>(v7690)
  t255 = (v7624 * v7691)
  t256 = (v7724 + v7709)
  t257 = (v7734 - v7726)
  t258 = (v7683 - v7726)
  t259 = (v7761 - v7757)
  t260 = (v7817 + v7769)
  t261 = zext<?>(v7891)
  t262 = (v7819 * v7892)
  t263 = (v8202 - v7709)
  t264 = (v8210 - v7757)
  t265 = (v8218 - v7910)
  t266 = (v8234 + v8226)
  t267 = (v7726 + v4266)
  t268 = (v8244 + v7757)
  t269 = (v8252 + v7910)
  t270 = (v8268 + v8260)
  t271 = (v8329 * v8331)
  t272 = (v8369 - v8365)
  t273 = (v8353 - v8365)
  t274 = (v8393 - v8389)
  t275 = (v8401 * v8409)
  t276 = (v8377 - v8389)
  t277 = (v8415 - v8411)
  t278 = -(v8365)
  t279 = (v8465 - v8411)
  t280 = (v8489 - v8389)
  t281 = (v8481 + v8389)
  t282 = (v8505 + v8411)
  t283 = (v8497 - v8525)
  t284 = (v8423 - v8525)
  t285 = (v8513 + v8525)
  t286 = (v8529 * v8553)
  t287 = (v8537 - v8555)
  t288 = (v8545 + v8555)
  t289 = (v8600 - v8602)
  t290 = (v8619 | v8409)
  t291 = (v8640 * v8604)
  t292 = (v8646 - v8602)
  t293 = (v8656 - v8642)
  t294 = (v8604 - v8642)
  t295 = (v8642 + v8602)
  t296 = (v8660 * v8553)
  t297 = (v8676 + v8684)
  t298 = (v8668 - v8684)
  t299 = (v8729 | v8633)
  t300 = (v8658 * v8736)
  t301 = (v8754 + v8602)
  t302 = (v8857 * v8758)
  t303 = zext<?>(v9081)
  t304 = zext<?>(v9091)
  t305 = (v9108 * v8633)
  t306 = zext<?>(v9131)
  t307 = zext<?>(v9136)
  t308 = zext<?>(v9144)
  t309 = (v9159 >> 0x1f)
  t310 = zext<?>(v9168)
  t311 = zext<?>(v9171)
  t312 = zext<?>(v9188)
  t313 = zext<?>(v9191)
  t314 = concat(0x0, (((~(v9225) & ~(v9229)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v9268)
  t316 = (v9269 << 0x1f)
  t317 = zext<?>(v9295)
  t318 = zext<?>(v9303)
  t319 = (v9079 >> 0x3e)
  t320 = concat(0x0, extract<7:0>(v9318))
  t321 = concat(extract<63:8>(v9172), 0x0)
  t322 = concat(extract<63:8>(v9304), (((~(v9377) & ~(v9381)) == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v9385)
  t324 = zext<?>(v9394)
  t325 = concat(extract<63:8>(v9395), ((v9408 == 1) ? 0x1 : 0x0))
  t326 = concat(0x0, ((((~(v9225) & ~(v9229)) == 1) ? 0x1 : 0x0) & ((v9408 == 1) ? 0x1 : 0x0)))
  t327 = concat(0x0, (((((~(v9225) & ~(v9229)) == 1) ? 0x1 : 0x0) & ((v9408 == 1) ? 0x1 : 0x0)) | (((~(v9377) & ~(v9381)) == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, ((((((~(v9225) & ~(v9229)) == 1) ? 0x1 : 0x0) & ((v9408 == 1) ? 0x1 : 0x0)) | (((~(v9377) & ~(v9381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9318)))
  t329 = concat(0x0, (extract<7:0>(v9318) - ((((((~(v9225) & ~(v9229)) == 1) ? 0x1 : 0x0) & ((v9408 == 1) ? 0x1 : 0x0)) | (((~(v9377) & ~(v9381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9318))))
  t330 = zext<?>(v9461)
  t331 = (v9462 << 0x3e)
  t332 = (v9286 & v9471)
  t333 = (v9473 | v9464)
  t334 = (v9489 - v9127)
  t335 = (v9507 - v9127)
  t336 = (v9499 * v9517)
  t337 = (v9497 + v9519)
  t338 = (v9509 - v9519)
  t339 = (v9896 | v9878)
  t340 = (v9939 - v9932)
  t341 = (v9949 + v9941)
  t342 = (v9951 * v8736)
  t343 = (v9965 + v9959)
  t344 = (v10001 - v9994)
  t345 = (v10003 + v10011)
  t346 = (v10023 * v10013)
  t347 = (v9994 + v10025)
  t348 = (v9480 - v10029)
  t349 = (v10037 + v10011)
  t350 = (v10013 - v10025)
  t351 = (v10045 * v9517)
  t352 = (v10053 - v10061)
  t353 = (v10061 + v10029)
  t354 = (v10081 + v10073)
  t355 = (v10116 & v10118)
  t356 = (v10127 << 0x1a)
  t357 = (v10120 | v10129)
  t358 = (v10136 & v10143)
  t359 = (v10152 << 0x34)
  t360 = (v10145 | v10154)
  t361 = (v10170 - v10161)
  t362 = (v10180 * v10172)
  t363 = -(v10161)
  t364 = (v10161 + v10182)
  t365 = (v10188 - v10182)
  t366 = (v10172 - v10182)
  t367 = (v10204 * v9517)
  t368 = (v10196 + v10220)
  t369 = (v10212 - v10220)
  t370 = -(v10265)
  t371 = concat(extract<63:8>(v10021), 0x0)
  t372 = (v10324 | v7372)
  t373 = (v10326 | v7292)
  t374 = concat(0xb2bfc02e6a509d, ((v10338 == 0) ? 0x1 : 0x0))
  t375 = (v10371 * v10267)
  t376 = (v10378 + v10265)
  t377 = (v10443 * v10168)
  t378 = (v10482 << 0x4)
  t379 = (v10491 & v10484)
  t380 = (v10519 + v10511)
  t381 = (v10534 + v10526)
  t382 = (v10451 >> 0x25)
  t383 = (v10511 + v10401)
  t384 = (v10604 & v10571)
  t385 = (v10536 & v10571)
  t386 = concat(0x0, ((v10669 == 1) ? 0x1 : 0x0))
  t387 = (v10526 + v10401)
  t388 = (v10677 & v10571)
  t389 = zext<?>(v10699)
  t390 = zext<?>(v10716)
  t391 = zext<?>(v10741)
  t392 = zext<?>(v10750)
  t393 = (v10751 << 0x29)
  t394 = (v10651 + v10768)
  t395 = (v10776 + v10759)
  t396 = (v10478 - v10792)
  t397 = (v10796 + v10804)
  t398 = (v10806 * v7691)
  t399 = (v11129 - v10792)
  t400 = (v11137 - v10814)
  t401 = (v10792 + v10461)
  t402 = (v11157 + v10814)
  t403 = (v11173 + v11165)
  t404 = (v11175 + v11153)
  t405 = (v11258 + v7586)
  t406 = zext<?>(v11509)
  t407 = zext<?>(v11512)
  t408 = zext<?>(v11521)
  t409 = zext<?>(v11532)
  t410 = (v11266 >> 0x20)
  t411 = zext<?>(v11544)
  t412 = zext<?>(v11553)
  t413 = zext<?>(v11562)
  t414 = (v11575 * v11530)
  t415 = (v11567 - v11583)
  t416 = (v11587 + v11595)
  t417 = (v11587 - v11599)
  t418 = (v11622 + v11614)
  t419 = (v11624 * v7892)
  t420 = (v11614 - v11632)
  t421 = (v11636 + v11595)
  t422 = zext<?>(v11672)
  t423 = zext<?>(v11703)
  t424 = zext<?>(v11712)
  t425 = zext<?>(v11812)
  t426 = zext<?>(v11821)
  t427 = zext<?>(v11830)
  t428 = zext<?>(v11843)
  t429 = zext<?>(v11863)
  t430 = zext<?>(v11872)
  t431 = (v11933 + v11583)
  t432 = (v11941 + v11599)
  t433 = (v11949 + v11632)
  t434 = (v11973 + v11965)
  t435 = (v11975 + v8310)
  t436 = (v12159 * v12157)
  t437 = (v12165 >> 0x20)
  t438 = (v12174 >> 0x3c)
  t439 = (v12167 >> (zext<64>(extract<7:0>(v12176)) & 0x3f))
  t440 = (v12183 ^ v12161)
  t441 = (v12192 * v12157)
  t442 = (v12199 ^ v12153)
  t443 = (v12155 << 0x30)
  t444 = (v12210 | v12049)
  t445 = (v12224 * v12203)
  t446 = -(v12226)
  t447 = (v12242 * v12203)
  t448 = (v12248 ^ v12153)
  t449 = (v12250 ^ v12244)
  t450 = (v12264 * v12203)
  t451 = (v12270 - v12266)
  t452 = extract<63:56>(v2048)
  t453 = extract<55:48>(v2048)
  t454 = extract<47:40>(v2048)
  t455 = extract<39:32>(v2048)
  t456 = extract<31:24>(v2048)
  t457 = extract<23:16>(v2048)
  t458 = extract<15:8>(v2048)
  t459 = extract<63:56>(v2050)
  t460 = extract<55:48>(v2050)
  t461 = extract<47:40>(v2050)
  t462 = extract<39:32>(v2050)
  t463 = extract<31:24>(v2050)
  t464 = extract<23:16>(v2050)
  t465 = extract<15:8>(v2050)
  t466 = extract<63:56>(v2054)
  t467 = extract<55:48>(v2054)
  t468 = extract<47:40>(v2054)
  t469 = extract<39:32>(v2054)
  t470 = extract<31:24>(v2054)
  t471 = extract<23:16>(v2054)
  t472 = extract<15:8>(v2054)
  t473 = extract<63:56>(v2058)
  t474 = extract<55:48>(v2058)
  t475 = extract<47:40>(v2058)
  t476 = extract<39:32>(v2058)
  t477 = extract<31:24>(v2058)
  t478 = extract<23:16>(v2058)
  t479 = extract<15:8>(v2058)
  t480 = extract<63:56>(v2056)
  t481 = extract<55:48>(v2056)
  t482 = extract<47:40>(v2056)
  t483 = extract<39:32>(v2056)
  t484 = extract<31:24>(v2056)
  t485 = extract<23:16>(v2056)
  t486 = extract<15:8>(v2056)
  t487 = extract<63:56>(v2051)
  t488 = extract<55:48>(v2051)
  t489 = extract<47:40>(v2051)
  t490 = extract<39:32>(v2051)
  t491 = extract<31:24>(v2051)
  t492 = extract<23:16>(v2051)
  t493 = extract<15:8>(v2051)
  t494 = extract<63:56>(v2053)
  t495 = extract<55:48>(v2053)
  t496 = extract<47:40>(v2053)
  t497 = extract<39:32>(v2053)
  t498 = extract<31:24>(v2053)
  t499 = extract<23:16>(v2053)
  t500 = extract<15:8>(v2053)
  t501 = extract<63:56>(v2055)
  t502 = extract<55:48>(v2055)
  t503 = extract<47:40>(v2055)
  t504 = extract<39:32>(v2055)
  t505 = extract<31:24>(v2055)
  t506 = extract<23:16>(v2055)
  t507 = extract<15:8>(v2055)
  t508 = extract<63:56>(v2057)
  t509 = extract<55:48>(v2057)
  t510 = extract<47:40>(v2057)
  t511 = extract<39:32>(v2057)
  t512 = extract<31:24>(v2057)
  t513 = extract<23:16>(v2057)
  t514 = extract<15:8>(v2057)
  t515 = extract<63:56>(v2403)
  t516 = extract<55:48>(v2403)
  t517 = extract<47:40>(v2403)
  t518 = extract<39:32>(v2403)
  t519 = extract<31:24>(v2403)
  t520 = extract<23:16>(v2403)
  t521 = extract<15:8>(v2403)
  t522 = extract<63:56>(v2059)
  t523 = extract<55:48>(v2059)
  t524 = extract<47:40>(v2059)
  t525 = extract<39:32>(v2059)
  t526 = extract<31:24>(v2059)
  t527 = extract<23:16>(v2059)
  t528 = extract<15:8>(v2059)
  t529 = extract<63:56>(v2049)
  t530 = extract<55:48>(v2049)
  t531 = extract<47:40>(v2049)
  t532 = extract<39:32>(v2049)
  t533 = extract<31:24>(v2049)
  t534 = extract<23:16>(v2049)
  t535 = extract<15:8>(v2049)
  t536 = extract<63:56>(v3314)
  t537 = extract<55:48>(v3314)
  t538 = extract<47:40>(v3314)
  t539 = extract<39:32>(v3314)
  t540 = extract<31:24>(v3314)
  t541 = extract<23:16>(v3314)
  t542 = extract<15:8>(v3314)
  t543 = extract<31:0>(v3560)
  t544 = (v3567 & 0x3ffffff)
  t545 = (v3578 & 0xce03a9)
  t546 = (v3581 + v3581)
  t547 = extract<31:0>((0x2ce03a9 + v3560))
  t548 = extract<63:56>(v3560)
  t549 = extract<55:48>(v3560)
  t550 = extract<47:40>(v3560)
  t551 = extract<39:32>(v3560)
  t552 = extract<31:24>(v3560)
  t553 = extract<23:16>(v3560)
  t554 = extract<15:8>(v3560)
  t555 = (v3598 & 0x3ffffff)
  t556 = -(v3589)
  t557 = extract<31:0>((v3560 + v3621))
  t558 = (v3629 + 0x2ce03a9)
  t559 = (v3632 & 0x3ffffff)
  t560 = extract<31:0>(v3651)
  t561 = (v3660 | 0x3ff)
  t562 = extract<31:0>((0xffffffffffffffff + v3560))
  t563 = (v3671 & 0x3ffffff)
  t564 = (v3674 - 0x3ffffff)
  t565 = (extract<31:0>(v3651) + extract<31:0>(v3697))
  t566 = (v3699 - v3663)
  t567 = (v3570 - v3674)
  t568 = (v3710 - extract<31:0>(v3734))
  t569 = (v3612 - v3570)
  t570 = ((v3736 + 0x1d0813) + zext<?>(v3747))
  t571 = (v3641 - v3612)
  t572 = (extract<31:0>(v3781) & 0x1)
  t573 = extract<31:0>((v3789 + (v3737 * 0x2)))
  t574 = (v3796 + 0x7fe)
  t575 = (v3799 & 0x3a0829)
  t576 = (v3755 - extract<31:0>(v3779))
  t577 = (v3818 - v3808)
  t578 = (v3736 + 0x3ff)
  t579 = extract<63:56>(v3855)
  t580 = extract<55:48>(v3855)
  t581 = extract<47:40>(v3855)
  t582 = extract<39:32>(v3855)
  t583 = extract<31:24>(v3854)
  t584 = extract<23:16>(v3854)
  t585 = extract<15:8>(v3854)
  t586 = (v3854 & 0x3ffffff)
  t587 = (v3755 & 0x3ffffff)
  t588 = (v3827 & 0x3ffffff)
  t589 = (v3699 & 0x3ffffff)
  t590 = (extract<31:0>(v3918) & extract<31:0>(v3697))
  t591 = (v3699 + 0x3ff)
  t592 = (v3928 & 0x3ffffff)
  t593 = (v3939 - 0x3ff)
  t594 = (extract<31:0>(v3962) | v3920)
  t595 = (v3663 + extract<31:0>(v3734))
  t596 = -(v3972)
  t597 = (v3981 & 0x3fffc01)
  t598 = (extract<31:0>(v4004) & extract<31:0>(v3734))
  t599 = (v3878 - v3939)
  t600 = (extract<31:0>(v4029) | v4006)
  t601 = (v3964 - v4031)
  t602 = extract<63:56>(v4042)
  t603 = extract<55:48>(v4042)
  t604 = extract<47:40>(v4042)
  t605 = extract<39:32>(v4042)
  t606 = extract<31:24>(v4041)
  t607 = extract<23:16>(v4041)
  t608 = extract<15:8>(v4041)
  t609 = (v4041 & 0x48)
  t610 = (v3808 + extract<31:0>(v3779))
  t611 = (extract<31:0>(v4089) & extract<31:0>(v3779))
  t612 = (v3894 - v3886)
  t613 = (extract<31:0>(v4114) | v4091)
  t614 = (v3886 - v3878)
  t615 = extract<31:0>((v4117 + (v4066 * 0x2)))
  t616 = (extract<31:0>(v4137) - v4132)
  t617 = (v4145 + 0x48)
  t618 = extract<63:56>(v4279)
  t619 = extract<55:48>(v4279)
  t620 = extract<47:40>(v4279)
  t621 = extract<39:32>(v4279)
  t622 = extract<31:24>(v4279)
  t623 = extract<23:16>(v4279)
  t624 = extract<15:8>(v4279)
  t625 = extract<63:56>(v4292)
  t626 = extract<55:48>(v4292)
  t627 = extract<47:40>(v4292)
  t628 = extract<39:32>(v4292)
  t629 = extract<31:24>(v4292)
  t630 = extract<23:16>(v4292)
  t631 = extract<15:8>(v4292)
  t632 = extract<63:56>(v4318)
  t633 = extract<55:48>(v4318)
  t634 = extract<47:40>(v4318)
  t635 = extract<39:32>(v4318)
  t636 = extract<31:24>(v4318)
  t637 = extract<23:16>(v4318)
  t638 = extract<15:8>(v4318)
  t639 = extract<63:56>(v4346)
  t640 = extract<55:48>(v4346)
  t641 = extract<47:40>(v4346)
  t642 = extract<39:32>(v4346)
  t643 = extract<31:24>(v4346)
  t644 = extract<23:16>(v4346)
  t645 = extract<15:8>(v4346)
  t646 = extract<63:56>(v4361)
  t647 = extract<55:48>(v4361)
  t648 = extract<47:40>(v4361)
  t649 = extract<39:32>(v4361)
  t650 = extract<31:24>(v4361)
  t651 = extract<23:16>(v4361)
  t652 = extract<15:8>(v4361)
  t653 = extract<63:56>(v4376)
  t654 = extract<55:48>(v4376)
  t655 = extract<47:40>(v4376)
  t656 = extract<39:32>(v4376)
  t657 = extract<31:24>(v4376)
  t658 = extract<23:16>(v4376)
  t659 = extract<15:8>(v4376)
  t660 = extract<63:56>(v4389)
  t661 = extract<55:48>(v4389)
  t662 = extract<47:40>(v4389)
  t663 = extract<39:32>(v4389)
  t664 = extract<31:24>(v4389)
  t665 = extract<23:16>(v4389)
  t666 = extract<15:8>(v4389)
  t667 = extract<63:56>(v4374)
  t668 = extract<55:48>(v4374)
  t669 = extract<47:40>(v4374)
  t670 = extract<39:32>(v4374)
  t671 = extract<31:24>(v4374)
  t672 = extract<23:16>(v4374)
  t673 = extract<15:8>(v4374)
  t674 = extract<31:0>((v4236 + v4415))
  t675 = (v4417 & 0x3ffffff)
  t676 = (v4420 - 0x2f6b087)
  t677 = (extract<31:0>(v4430) + extract<31:0>(v4452))
  t678 = extract<31:0>((v4455 + v4463))
  t679 = (extract<31:0>(v4244) << 0xc)
  t680 = (extract<31:0>(v4492) | v4484)
  t681 = (v4465 & 0x3ffffff)
  t682 = (v4454 & 0x3ffffff)
  t683 = (extract<31:0>(v4531) & extract<31:0>(v4452))
  t684 = (v4507 - 0x6f42cf)
  t685 = (extract<31:0>(v4560) | v4533)
  t686 = (v4499 + v4562)
  t687 = (v4570 + 0x736)
  t688 = extract<63:56>(v4604)
  t689 = extract<55:48>(v4604)
  t690 = extract<47:40>(v4604)
  t691 = extract<39:32>(v4604)
  t692 = extract<31:24>(v4604)
  t693 = extract<23:16>(v4604)
  t694 = extract<15:8>(v4604)
  t695 = extract<31:0>(v4359)
  t696 = (v4978 & 0x7fffffff)
  t697 = extract<63:56>(v4359)
  t698 = extract<55:48>(v4359)
  t699 = extract<47:40>(v4359)
  t700 = extract<39:32>(v4359)
  t701 = extract<31:24>(v4359)
  t702 = extract<23:16>(v4359)
  t703 = extract<15:8>(v4359)
  t704 = extract<31:0>(v5048)
  t705 = -(v5002)
  t706 = (v5055 + extract<31:0>(v5081))
  t707 = (v5100 - v5058)
  t708 = (v5111 - extract<31:0>(v5098))
  t709 = (v5100 & 0x7fffffff)
  t710 = (v5120 & 0x7fffffff)
  t711 = -(v5145)
  t712 = (extract<31:0>(v5048) + extract<31:0>(v5081))
  t713 = (v5194 & 0x7fffffff)
  t714 = (v5153 - v5145)
  t715 = (v5058 + extract<31:0>(v5098))
  t716 = -(v5236)
  t717 = (v5245 & 0x7fffffff)
  t718 = ((extract<7:0>(v5168) + (((((~(v5075) & ~(v5079)) == 1) ? 0x1 : 0x0) & ((v5208 == 1) ? 0x1 : 0x0)) | (((~(v5186) & ~(v5190)) == 1) ? 0x1 : 0x0))) - ((((((~(v5092) & ~(v5096)) == 1) ? 0x1 : 0x0) & ((v5259 == 1) ? 0x1 : 0x0)) | (((~(v5228) & ~(v5232)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5168)))
  t719 = zext<?>(v5309)
  t720 = extract<63:56>(v5329)
  t721 = extract<55:48>(v5329)
  t722 = extract<47:40>(v5329)
  t723 = extract<39:32>(v5329)
  t724 = extract<31:24>(v5329)
  t725 = extract<23:16>(v5329)
  t726 = extract<15:8>(v5329)
  t727 = extract<63:56>(v5383)
  t728 = extract<55:48>(v5383)
  t729 = extract<47:40>(v5383)
  t730 = extract<39:32>(v5383)
  t731 = extract<31:24>(v5383)
  t732 = extract<23:16>(v5383)
  t733 = extract<15:8>(v5383)
  t734 = (v5610 - v5617)
  t735 = (extract<31:0>(v5629) & extract<31:0>(v5557))
  t736 = extract<63:56>(v5639)
  t737 = extract<55:48>(v5639)
  t738 = extract<47:40>(v5639)
  t739 = extract<39:32>(v5639)
  t740 = extract<31:24>(v5631)
  t741 = extract<23:16>(v5631)
  t742 = extract<15:8>(v5631)
  t743 = extract<31:0>(v5712)
  t744 = (v5714 & 0x7fffffff)
  t745 = extract<31:0>((0x10 + v5712))
  t746 = (v5725 & 0x7fffffff)
  t747 = extract<31:0>(v5740)
  t748 = (v5747 & 0x7fffffff)
  t749 = (v5728 - v5717)
  t750 = (extract<31:0>(v5740) + zext<?>(v5760))
  t751 = (v5766 & 0x7fffffff)
  t752 = (v5791 - v5750)
  t753 = (extract<7:0>(v5801) + zext<?>(v5810))
  t754 = zext<?>(v5824)
  t755 = extract<63:56>(v6317)
  t756 = extract<55:48>(v6317)
  t757 = extract<47:40>(v6317)
  t758 = extract<39:32>(v6317)
  t759 = extract<31:24>(v6317)
  t760 = extract<23:16>(v6317)
  t761 = extract<15:8>(v6317)
  t762 = extract<63:56>(v6494)
  t763 = extract<55:48>(v6494)
  t764 = extract<47:40>(v6494)
  t765 = extract<39:32>(v6494)
  t766 = extract<31:24>(v6494)
  t767 = extract<23:16>(v6494)
  t768 = extract<15:8>(v6494)
  t769 = extract<63:56>(v7292)
  t770 = extract<55:48>(v7292)
  t771 = extract<47:40>(v7292)
  t772 = extract<39:32>(v7292)
  t773 = extract<31:24>(v7292)
  t774 = extract<23:16>(v7292)
  t775 = extract<15:8>(v7292)
  t776 = extract<63:56>(v7372)
  t777 = extract<55:48>(v7372)
  t778 = extract<47:40>(v7372)
  t779 = extract<39:32>(v7372)
  t780 = extract<31:24>(v7372)
  t781 = extract<23:16>(v7372)
  t782 = extract<15:8>(v7372)
  t783 = extract<63:56>(v7452)
  t784 = extract<55:48>(v7452)
  t785 = extract<47:40>(v7452)
  t786 = extract<39:32>(v7452)
  t787 = extract<31:24>(v7452)
  t788 = extract<23:16>(v7452)
  t789 = extract<15:8>(v7452)
  t790 = extract<63:56>(v7586)
  t791 = extract<55:48>(v7586)
  t792 = extract<47:40>(v7586)
  t793 = extract<39:32>(v7586)
  t794 = extract<31:24>(v7586)
  t795 = extract<23:16>(v7586)
  t796 = extract<15:8>(v7586)
  t797 = (extract<31:0>(v7533) & 0x1)
  t798 = extract<63:56>(v7691)
  t799 = extract<55:48>(v7691)
  t800 = extract<47:40>(v7691)
  t801 = extract<39:32>(v7691)
  t802 = extract<31:24>(v7690)
  t803 = extract<23:16>(v7690)
  t804 = extract<15:8>(v7690)
  t805 = (v5631 & 0x1)
  t806 = extract<63:56>(v7892)
  t807 = extract<55:48>(v7892)
  t808 = extract<47:40>(v7892)
  t809 = extract<39:32>(v7892)
  t810 = extract<31:24>(v7891)
  t811 = extract<23:16>(v7891)
  t812 = extract<15:8>(v7891)
  t813 = extract<63:56>(v8310)
  t814 = extract<55:48>(v8310)
  t815 = extract<47:40>(v8310)
  t816 = extract<39:32>(v8310)
  t817 = extract<31:24>(v8310)
  t818 = extract<23:16>(v8310)
  t819 = extract<15:8>(v8310)
  t820 = extract<63:56>(v8581)
  t821 = extract<55:48>(v8581)
  t822 = extract<47:40>(v8581)
  t823 = extract<39:32>(v8581)
  t824 = extract<31:24>(v8581)
  t825 = extract<23:16>(v8581)
  t826 = extract<15:8>(v8581)
  t827 = extract<63:56>(v8708)
  t828 = extract<55:48>(v8708)
  t829 = extract<47:40>(v8708)
  t830 = extract<39:32>(v8708)
  t831 = extract<31:24>(v8708)
  t832 = extract<23:16>(v8708)
  t833 = extract<15:8>(v8708)
  t834 = extract<63:56>(v8633)
  t835 = extract<55:48>(v8633)
  t836 = extract<47:40>(v8633)
  t837 = extract<39:32>(v8633)
  t838 = extract<31:24>(v8633)
  t839 = extract<23:16>(v8633)
  t840 = extract<15:8>(v8633)
  t841 = extract<63:56>(v8736)
  t842 = extract<55:48>(v8736)
  t843 = extract<47:40>(v8736)
  t844 = extract<39:32>(v8736)
  t845 = extract<31:24>(v8736)
  t846 = extract<23:16>(v8736)
  t847 = extract<15:8>(v8736)
  t848 = extract<63:56>(v8771)
  t849 = extract<55:48>(v8771)
  t850 = extract<47:40>(v8771)
  t851 = extract<39:32>(v8771)
  t852 = extract<31:24>(v8771)
  t853 = extract<23:16>(v8771)
  t854 = extract<15:8>(v8771)
  t855 = extract<63:56>(v8869)
  t856 = extract<55:48>(v8869)
  t857 = extract<47:40>(v8869)
  t858 = extract<39:32>(v8869)
  t859 = extract<31:24>(v8869)
  t860 = extract<23:16>(v8869)
  t861 = extract<15:8>(v8869)
  t862 = extract<31:0>(v9079)
  t863 = extract<63:56>(v9108)
  t864 = extract<55:48>(v9108)
  t865 = extract<47:40>(v9108)
  t866 = extract<39:32>(v9108)
  t867 = extract<31:24>(v9108)
  t868 = extract<23:16>(v9108)
  t869 = extract<15:8>(v9108)
  t870 = (v9131 & 0x7fffffff)
  t871 = (v9091 & 0x7fffffff)
  t872 = extract<31:0>(v9161)
  t873 = (v9168 & 0x7fffffff)
  t874 = -(v9144)
  t875 = -(extract<31:0>(v9231))
  t876 = (v9188 & 0x7fffffff)
  t877 = (v9268 & 0x7fffffff)
  t878 = (v9303 - v9295)
  t879 = (v9191 + extract<31:0>(v9231))
  t880 = -(v9385)
  t881 = (v9394 & 0x7fffffff)
  t882 = (extract<7:0>(v9318) - ((((((~(v9225) & ~(v9229)) == 1) ? 0x1 : 0x0) & ((v9408 == 1) ? 0x1 : 0x0)) | (((~(v9377) & ~(v9381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9318)))
  t883 = zext<?>(v9460)
  t884 = extract<63:56>(v9587)
  t885 = extract<55:48>(v9587)
  t886 = extract<47:40>(v9587)
  t887 = extract<39:32>(v9587)
  t888 = extract<31:24>(v9587)
  t889 = extract<23:16>(v9587)
  t890 = extract<15:8>(v9587)
  t891 = extract<63:56>(v9973)
  t892 = extract<55:48>(v9973)
  t893 = extract<47:40>(v9973)
  t894 = extract<39:32>(v9973)
  t895 = extract<31:24>(v9973)
  t896 = extract<23:16>(v9973)
  t897 = extract<15:8>(v9973)
  t898 = extract<63:56>(v10097)
  t899 = extract<55:48>(v10097)
  t900 = extract<47:40>(v10097)
  t901 = extract<39:32>(v10097)
  t902 = extract<31:24>(v10097)
  t903 = extract<23:16>(v10097)
  t904 = extract<15:8>(v10097)
  t905 = extract<63:56>(v10382)
  t906 = extract<55:48>(v10382)
  t907 = extract<47:40>(v10382)
  t908 = extract<39:32>(v10382)
  t909 = extract<31:24>(v10382)
  t910 = extract<23:16>(v10382)
  t911 = extract<15:8>(v10382)
  t912 = extract<63:56>(v10493)
  t913 = extract<55:48>(v10493)
  t914 = extract<47:40>(v10493)
  t915 = extract<39:32>(v10493)
  t916 = extract<31:24>(v10493)
  t917 = extract<23:16>(v10493)
  t918 = extract<15:8>(v10493)
  t919 = (v10651 - v10658)
  t920 = extract<31:0>(v10597)
  t921 = (v10612 - v10493)
  t922 = (v10699 + zext<?>(v10710))
  t923 = (v10685 - v10612)
  t924 = ((v10716 + extract<31:0>(v10675)) + zext<?>(v10735))
  t925 = (v10741 + 0x1a2947)
  t926 = extract<63:56>(v10929)
  t927 = extract<55:48>(v10929)
  t928 = extract<47:40>(v10929)
  t929 = extract<39:32>(v10929)
  t930 = extract<31:24>(v10929)
  t931 = extract<23:16>(v10929)
  t932 = extract<15:8>(v10929)
  t933 = extract<63:56>(v10942)
  t934 = extract<55:48>(v10942)
  t935 = extract<47:40>(v10942)
  t936 = extract<39:32>(v10942)
  t937 = extract<31:24>(v10942)
  t938 = extract<23:16>(v10942)
  t939 = extract<15:8>(v10942)
  t940 = extract<63:56>(v10955)
  t941 = extract<55:48>(v10955)
  t942 = extract<47:40>(v10955)
  t943 = extract<39:32>(v10955)
  t944 = extract<31:24>(v10955)
  t945 = extract<23:16>(v10955)
  t946 = extract<15:8>(v10955)
  t947 = extract<63:56>(v10968)
  t948 = extract<55:48>(v10968)
  t949 = extract<47:40>(v10968)
  t950 = extract<39:32>(v10968)
  t951 = extract<31:24>(v10968)
  t952 = extract<23:16>(v10968)
  t953 = extract<15:8>(v10968)
  t954 = extract<63:56>(v10981)
  t955 = extract<55:48>(v10981)
  t956 = extract<47:40>(v10981)
  t957 = extract<39:32>(v10981)
  t958 = extract<31:24>(v10981)
  t959 = extract<23:16>(v10981)
  t960 = extract<15:8>(v10981)
  t961 = extract<63:56>(v10994)
  t962 = extract<55:48>(v10994)
  t963 = extract<47:40>(v10994)
  t964 = extract<39:32>(v10994)
  t965 = extract<31:24>(v10994)
  t966 = extract<23:16>(v10994)
  t967 = extract<15:8>(v10994)
  t968 = extract<63:56>(v11020)
  t969 = extract<55:48>(v11020)
  t970 = extract<47:40>(v11020)
  t971 = extract<39:32>(v11020)
  t972 = extract<31:24>(v11020)
  t973 = extract<23:16>(v11020)
  t974 = extract<15:8>(v11020)
  t975 = extract<63:56>(v11033)
  t976 = extract<55:48>(v11033)
  t977 = extract<47:40>(v11033)
  t978 = extract<39:32>(v11033)
  t979 = extract<31:24>(v11033)
  t980 = extract<23:16>(v11033)
  t981 = extract<15:8>(v11033)
  t982 = extract<63:56>(v10244)
  t983 = extract<55:48>(v10244)
  t984 = extract<47:40>(v10244)
  t985 = extract<39:32>(v10244)
  t986 = extract<31:24>(v10244)
  t987 = extract<23:16>(v10244)
  t988 = extract<15:8>(v10244)
  t989 = extract<63:56>(v11057)
  t990 = extract<55:48>(v11057)
  t991 = extract<47:40>(v11057)
  t992 = extract<39:32>(v11057)
  t993 = extract<31:24>(v11057)
  t994 = extract<23:16>(v11057)
  t995 = extract<15:8>(v11057)
  t996 = extract<63:56>(v11183)
  t997 = extract<55:48>(v11183)
  t998 = extract<47:40>(v11183)
  t999 = extract<39:32>(v11183)
  t1000 = extract<31:24>(v11183)
  t1001 = extract<23:16>(v11183)
  t1002 = extract<15:8>(v11183)
  t1003 = extract<31:0>(v11266)
  t1004 = (v11509 - 0x1057774d)
  t1005 = (v11512 - 0x2fe6fbbc)
  t1006 = (v11521 * v7690)
  t1007 = (extract<31:0>(v11537) - 0xdddff428)
  t1008 = (v11544 - 0x22200bd9)
  t1009 = (v11553 * v7690)
  t1010 = extract<63:56>(v11599)
  t1011 = extract<55:48>(v11599)
  t1012 = extract<47:40>(v11599)
  t1013 = extract<39:32>(v11599)
  t1014 = extract<31:24>(v11599)
  t1015 = extract<23:16>(v11599)
  t1016 = extract<15:8>(v11599)
  t1017 = (0x4041adc9 - v11562)
  t1018 = (0xa235976f - v11562)
  t1019 = (v11703 - v11672)
  t1020 = (0x403e7309 + v11532)
  t1021 = (0xbd994d06 - v11532)
  t1022 = (v11821 + 0x2283ff9)
  t1023 = (v11830 + v11812)
  t1024 = extract<31:24>(v11843)
  t1025 = extract<23:16>(v11843)
  t1026 = extract<15:8>(v11843)
  t1027 = (0x1 + v11562)
  t1028 = (v11863 + v11672)
  t1029 = extract<31:24>(v11872)
  t1030 = extract<23:16>(v11872)
  t1031 = extract<15:8>(v11872)
  t1032 = extract<7:0>(v11872)
  t1033 = extract<63:56>(v12031)
  t1034 = extract<55:48>(v12031)
  t1035 = extract<47:40>(v12031)
  t1036 = extract<39:32>(v12031)
  t1037 = extract<31:24>(v12031)
  t1038 = extract<23:16>(v12031)
  t1039 = extract<15:8>(v12031)
  t1040 = extract<63:56>(v12039)
  t1041 = extract<55:48>(v12039)
  t1042 = extract<47:40>(v12039)
  t1043 = extract<39:32>(v12039)
  t1044 = extract<31:24>(v12039)
  t1045 = extract<23:16>(v12039)
  t1046 = extract<15:8>(v12039)
  t1047 = extract<63:56>(v12071)
  t1048 = extract<55:48>(v12071)
  t1049 = extract<47:40>(v12071)
  t1050 = extract<39:32>(v12071)
  t1051 = extract<31:24>(v12071)
  t1052 = extract<23:16>(v12071)
  t1053 = extract<15:8>(v12071)
  t1054 = extract<63:56>(v12069)
  t1055 = extract<55:48>(v12069)
  t1056 = extract<47:40>(v12069)
  t1057 = extract<39:32>(v12069)
  t1058 = extract<31:24>(v12069)
  t1059 = extract<23:16>(v12069)
  t1060 = extract<15:8>(v12069)
  t1061 = extract<7:0>(v12217)
  t1062 = (0x2 * extract<7:0>(v12217))
  t1063 = (0x3 * extract<7:0>(v12217))
  t1064 = (0x4 * extract<7:0>(v12217))
  t1065 = (0x5 * extract<7:0>(v12217))
  t1066 = (0x6 * extract<7:0>(v12217))
  t1067 = (0x7 * extract<7:0>(v12217))
  t1068 = (0x8 * extract<7:0>(v12217))
  t1069 = (0x9 * extract<7:0>(v12217))
  t1070 = (0xa * extract<7:0>(v12217))
  t1071 = (0xb * extract<7:0>(v12217))
  t1072 = (0xc * extract<7:0>(v12217))
  t1073 = (0xd * extract<7:0>(v12217))
  t1074 = (0xe * extract<7:0>(v12217))
  t1075 = (0xf * extract<7:0>(v12217))
  t1076 = (0x10 * extract<7:0>(v12217))
  t1077 = (0x11 * extract<7:0>(v12217))
  t1078 = (0x12 * extract<7:0>(v12217))
  t1079 = (0x13 * extract<7:0>(v12217))
  t1080 = (0x14 * extract<7:0>(v12217))
  t1081 = (0x15 * extract<7:0>(v12217))
  t1082 = (0x16 * extract<7:0>(v12217))
  t1083 = (0x17 * extract<7:0>(v12217))
  t1084 = (0x18 * extract<7:0>(v12217))
  t1085 = (0x19 * extract<7:0>(v12217))
  t1086 = (0x1a * extract<7:0>(v12217))
  t1087 = (0x1b * extract<7:0>(v12217))
  t1088 = (0x1c * extract<7:0>(v12217))
  t1089 = (0x1d * extract<7:0>(v12217))
  t1090 = (0x1e * extract<7:0>(v12217))
  t1091 = (0x1f * extract<7:0>(v12217))
  t1092 = (0x20 * extract<7:0>(v12217))
  t1093 = (0x21 * extract<7:0>(v12217))
  t1094 = (0x22 * extract<7:0>(v12217))
  t1095 = (0x23 * extract<7:0>(v12217))
  t1096 = (0x24 * extract<7:0>(v12217))
  t1097 = (0x25 * extract<7:0>(v12217))
  t1098 = (0x26 * extract<7:0>(v12217))
  t1099 = (0x27 * extract<7:0>(v12217))
  t1100 = (0x28 * extract<7:0>(v12217))
  t1101 = (0x29 * extract<7:0>(v12217))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a7205: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e225b7: mov rbp, rsp
    rbp = v2770;

    // 0x140e225c1: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140e225d0: mov rcx, rax
    rcx = v2794;

    // 0x140e225d3: mov r11, rax
    r11 = v2794;

    // 0x140e225d6: sub rcx, r9
    rcx = v2796;

    // 0x140e225d9: mov r14, rcx
    r14 = v2800;

    // 0x140e225e6: mov rdx, r9
    rdx = v2792;

    // 0x140e225e9: xor rdx, rax
    rdx = v2810;

    // 0x140e225f0: mov rcx, rdx
    rcx = v2821;

    // 0x140e225f7: mov rsi, rdx
    rsi = v2821;

    // 0x140e22604: mov r8, rsi
    r8 = v2850;

    // 0x140e22611: mov rsi, r9
    rsi = v2792;

    // 0x140e22614: xor rsi, rdx
    rsi = v2859;

    // 0x140e2261b: mov rcx, rsi
    rcx = v2870;

    // 0x140e22622: mov rdi, rsi
    rdi = v2870;

    // 0x140e22665: mov rdx, r9
    rdx = v2792;

    // 0x140e22668: xor rdx, rax
    rdx = v2959;

    // 0x140e2266f: mov rcx, rdx
    rcx = v2970;

    // 0x140e22676: mov rsi, rdx
    rsi = v2970;

    // 0x140e2268a: mov r10, r8
    r10 = v2899;

    // 0x140e226bc: mov rdx, r9
    rdx = v2792;

    // 0x140e226bf: xor rdx, rax
    rdx = v3068;

    // 0x140e226c6: mov rcx, rdx
    rcx = v3079;

    // 0x140e226cd: mov rsi, rdx
    rsi = v3079;

    // 0x140e226fb: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140e22714: imul r14, r8
    r14 = v2808;

    // 0x140e22768: mov rsi, rax
    rsi = v3264;

    // 0x140e2276b: mov rdi, rax
    rdi = v3264;

    // 0x140e2276e: sub rsi, r9
    rsi = v3266;

    // 0x140e22774: imul rsi, rcx
    rsi = v3278;

    // 0x140e2277c: mov rsi, rcx
    rsi = v3243;

    // 0x140e22786: xor rdx, qword ptr [r12 + 0x158]
    rdx = t1;

    // 0x140e2279f: mov rcx, r9
    rcx = v2792;

    // 0x140e227b9: mov rdx, rcx
    rdx = v3391;

    // 0x140e227c0: or r15, rdx
    r15 = v3336;

    // 0x140e227c3: mov rdx, r9
    rdx = v2792;

    // 0x140e227ca: mov r9, rdx
    r9 = v3417;

    // 0x140e227f2: or r15, rdx
    r15 = v3477;

    // 0x140e227f8: imul r11, r8
    r11 = v3491;

    // 0x140e2280d: imul rdi, rsi
    rdi = v3533;

    // 0x140e22815: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x140e2281a: mov rcx, rbx
    rcx = v3556;

    // 0x140e2281d: shr rcx, 0xc
    rcx = t2;

    // 0x140e22821: mov esi, ecx
    rsi = t3;

    // 0x140e22823: and esi, r14d
    rsi = t4;

    // 0x140e22826: mov eax, ecx
    rax = t5;

    // 0x140e22828: and eax, 0xce03a9
    rax = t6;

    // 0x140e2282d: add eax, eax
    rax = t7;

    // 0x140e2282f: lea r11d, [rcx + 0x2ce03a9]
    r11 = t8;

    // 0x140e2283d: and r11d, r14d
    r11 = t9;

    // 0x140e22840: neg eax
    rax = t10;

    // 0x140e22842: lea r8d, [rcx + rax]
    r8 = t11;

    // 0x140e22846: add r8d, 0x2ce03a9
    r8 = t12;

    // 0x140e2284d: and r8d, r14d
    r8 = t13;

    // 0x140e22850: mov rax, rbx
    rax = v3556;

    // 0x140e22853: shr rax, 0x26
    rax = t14;

    // 0x140e2285c: mov edx, eax
    rdx = t15;

    // 0x140e2285e: or edx, edi
    rdx = t16;

    // 0x140e22860: lea edi, [rcx - 1]
    rdi = t17;

    // 0x140e22863: and edi, r14d
    rdi = t18;

    // 0x140e2286c: setne r10b
    r10 = t19;

    // 0x140e22870: add eax, r10d
    rax = t20;

    // 0x140e22873: mov ecx, eax
    rcx = t20;

    // 0x140e22875: sub ecx, edx
    rcx = t21;

    // 0x140e2287c: seta r9b
    r9 = t22;

    // 0x140e22880: sub ecx, r9d
    rcx = t23;

    // 0x140e22886: mov edi, ecx
    rdi = t23;

    // 0x140e22888: adc edi, 0x1d0813
    rdi = t24;

    // 0x140e22894: seta r14b
    r14 = t25;

    // 0x140e22898: shr rbx, 0x25
    rbx = t26;

    // 0x140e2289c: and ebx, 1
    rbx = t27;

    // 0x140e2289f: lea esi, [rbx + rcx*2]
    rsi = t28;

    // 0x140e228a2: add esi, 0x7fe
    rsi = t29;

    // 0x140e228a8: and esi, 0x3a0829
    rsi = t30;

    // 0x140e228ae: mov ebx, edi
    rbx = t24;

    // 0x140e228b0: sub edi, r14d
    rdi = t31;

    // 0x140e228b3: sub edi, esi
    rdi = t32;

    // 0x140e228b5: mov r11d, edi
    r11 = t32;

    // 0x140e228b8: shl rdi, 0x1a
    rdi = t33;

    // 0x140e228bc: or r8, rdi
    r8 = t34;

    // 0x140e228c5: add ecx, r12d
    rcx = t35;

    // 0x140e228cf: mov edi, ecx
    rdi = t35;

    // 0x140e228d6: and edi, ecx
    rdi = t36;

    // 0x140e228d8: and ebx, ecx
    rbx = t37;

    // 0x140e228da: and r11d, ecx
    r11 = t38;

    // 0x140e228ea: sete cl
    rcx = t39;

    // 0x140e228ed: and ecx, r10d
    rcx = t40;

    // 0x140e228f0: add eax, r12d
    rax = t41;

    // 0x140e228f9: and eax, r13d
    rax = t42;

    // 0x140e22902: setb r10b
    r10 = t43;

    // 0x140e22906: or r10d, ecx
    r10 = t44;

    // 0x140e22909: add edx, r9d
    rdx = t45;

    // 0x140e2290c: neg edx
    rdx = t46;

    // 0x140e22916: sete cl
    rcx = t47;

    // 0x140e22919: and ecx, r9d
    rcx = t48;

    // 0x140e22920: seta dl
    rdx = t49;

    // 0x140e22923: or edx, ecx
    rdx = t50;

    // 0x140e22925: mov rcx, r10
    rcx = v3965;

    // 0x140e22928: sub ecx, edx
    rcx = t51;

    // 0x140e2292a: mov eax, ecx
    rax = t51;

    // 0x140e2292c: mov r9, rcx
    r9 = v4042;

    // 0x140e22936: and eax, 0x48
    rax = t52;

    // 0x140e2293b: add esi, r14d
    rsi = t53;

    // 0x140e2293e: sete cl
    rcx = t54;

    // 0x140e22941: and ecx, r14d
    rcx = t55;

    // 0x140e22949: seta dl
    rdx = t56;

    // 0x140e2294c: or edx, ecx
    rdx = t57;

    // 0x140e22950: lea eax, [rdx + rax*2]
    rax = t58;

    // 0x140e22953: mov ecx, r9d
    rcx = t51;

    // 0x140e22956: adc cx, 0
    rcx = t59;

    // 0x140e2295a: sub ecx, eax
    rcx = t60;

    // 0x140e2295c: add ecx, 0x48
    rcx = t61;

    // 0x140e2295f: shl rcx, 0x34
    rcx = t62;

    // 0x140e2296d: and r8, rax
    r8 = t63;

    // 0x140e22970: or r8, rcx
    r8 = t64;

    // 0x140e2297d: and rsi, r8
    rsi = t65;

    // 0x140e22980: shr r8, 0x28
    r8 = t66;

    // 0x140e2298e: mov rax, r8
    rax = v4195;

    // 0x140e22991: mul rcx
    rax = t67;
    rdx = t68;

    // 0x140e22994: mov rdi, rax
    rdi = v4206;

    // 0x140e22997: mov rcx, rdx
    rcx = v4207;

    // 0x140e2299a: imul r8, r8, 0x28cf
    r8 = t69;

    // 0x140e229ab: mov rax, rsi
    rax = v4188;

    // 0x140e229ae: mul rdx
    rax = t70;
    rdx = t71;

    // 0x140e229b1: add r8, rcx
    r8 = t72;

    // 0x140e229b4: add rax, rdi
    rax = t73;

    // 0x140e229b7: adc rdx, r8
    rdx = t74;

    // 0x140e229ba: mov r11, qword ptr [rbp - 0x20]
    r11 = v2792;

    // 0x140e229be: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3175;

    // 0x140e229c2: add rcx, r11
    rcx = v4254;

    // 0x140e229c5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x140e229cc: mov rsi, qword ptr [rdi]
    rsi = v2710;

    // 0x140e229d6: mov rsi, qword ptr [rdi + 8]
    rsi = v2048;

    // 0x140e229e1: mov rsi, qword ptr [rdi + 0x30]
    rsi = v2050;

    // 0x140e229f7: mov rsi, qword ptr [rdi + 0x88]
    rsi = v2058;

    // 0x140e22a02: mov r14, qword ptr [rdi + 0xa8]
    r14 = v2315;

    // 0x140e22a0d: mov r10, qword ptr [rdi + 0xc0]
    r10 = v2390;

    // 0x140e22a14: mov rsi, qword ptr [rdi + 0xe8]
    rsi = v2051;

    // 0x140e22a1f: mov r12, qword ptr [rdi + 0xf8]
    r12 = v2053;

    // 0x140e22a26: mov rsi, qword ptr [rdi + 0x100]
    rsi = v2055;

    // 0x140e22a31: mov rsi, qword ptr [rdi + 0x120]
    rsi = v2057;

    // 0x140e22a38: mov r8, qword ptr [rdi + 0x150]
    r8 = v2403;

    // 0x140e22a46: mov rdi, qword ptr [rdi + 0x170]
    rdi = v2049;

    // 0x140e22a54: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3286;

    // 0x140e22a62: lea ecx, [rax + r8]
    rcx = t75;

    // 0x140e22a66: and ecx, r13d
    rcx = t76;

    // 0x140e22a69: mov rdi, rax
    rdi = v4236;

    // 0x140e22a6c: shr rdi, 0x1a
    rdi = t77;

    // 0x140e22a75: setb sil
    rsi = t78;

    // 0x140e22a79: add edi, esi
    rdi = t79;

    // 0x140e22a81: lea r9d, [rdi + r8]
    r9 = t80;

    // 0x140e22a85: mov ebx, r9d
    rbx = t80;

    // 0x140e22a88: shl r9, 0x1a
    r9 = t81;

    // 0x140e22a8c: or rcx, r9
    rcx = t82;

    // 0x140e22a8f: shl edx, 0xc
    rdx = t83;

    // 0x140e22a92: shr rax, 0x34
    rax = t84;

    // 0x140e22a96: or eax, edx
    rax = t85;

    // 0x140e22a98: and ebx, r13d
    rbx = t86;

    // 0x140e22aa9: sete dl
    rdx = t87;

    // 0x140e22aac: and edx, esi
    rdx = t88;

    // 0x140e22ab3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3499;

    // 0x140e22abb: setb sil
    rsi = t89;

    // 0x140e22abf: or esi, edx
    rsi = t90;

    // 0x140e22ac1: add eax, esi
    rax = t91;

    // 0x140e22ac3: add eax, 0x736
    rax = t92;

    // 0x140e22ac8: shl rax, 0x34
    rax = t93;

    // 0x140e22ad6: and rcx, rsi
    rcx = t94;

    // 0x140e22ad9: or rcx, rax
    rcx = t95;

    // 0x140e22adc: mov rax, qword ptr [rbp - 0x38]
    rax = v3541;

    // 0x140e22af3: mov rdi, qword ptr [rbp - 8]
    rdi = v3356;

    // 0x140e22af9: mov rdx, rdi
    rdx = v4652;

    // 0x140e22b00: or rax, rdx
    rax = v4626;

    // 0x140e22b1a: or rax, rdx
    rax = v4714;

    // 0x140e22b24: mov rcx, r9
    rcx = v4728;

    // 0x140e22b2a: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4732;

    // 0x140e22b33: mov rdx, r8
    rdx = v4744;

    // 0x140e22b3f: imul rdx, qword ptr [rbp - 0x90]
    rdx = v4764;

    // 0x140e22b51: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3155;

    // 0x140e22b89: mov r11, rcx
    r11 = v4847;

    // 0x140e22b9d: mov rcx, r14
    rcx = v4331;

    // 0x140e22ba0: mov rsi, r8
    rsi = v4744;

    // 0x140e22bc7: mov rcx, r9
    rcx = v4728;

    // 0x140e22bca: mov rax, r10
    rax = v4344;

    // 0x140e22be4: imul rdx, r11
    rdx = v4893;

    // 0x140e22bee: or edx, r12d
    rdx = t96;

    // 0x140e22bf1: lea esi, [rcx + r12]
    rsi = t97;

    // 0x140e22bf5: mov r14d, esi
    r14 = t97;

    // 0x140e22c06: and r14d, r8d
    r14 = t98;

    // 0x140e22c0c: mov rdx, rcx
    rdx = v4966;

    // 0x140e22c19: mov r10, r12
    r10 = v4359;

    // 0x140e22c23: shr r10, 0x1f
    r10 = t99;

    // 0x140e22c27: lea r15d, [rdx + r10]
    r15 = t100;

    // 0x140e22c2b: or edx, r10d
    rdx = t101;

    // 0x140e22c33: seta bl
    rbx = t102;

    // 0x140e22c3c: seta r9b
    r9 = t103;

    // 0x140e22c40: add r15d, ebx
    r15 = t104;

    // 0x140e22c43: mov r14d, r15d
    r14 = t104;

    // 0x140e22c46: sub r15d, edx
    r15 = t105;

    // 0x140e22c49: sub r15d, r9d
    r15 = t106;

    // 0x140e22c4c: mov r13d, r15d
    r13 = t106;

    // 0x140e22c4f: shl r15, 0x1f
    r15 = t107;

    // 0x140e22c53: or rsi, r15
    rsi = v5131;

    // 0x140e22c56: and r14d, r8d
    r14 = t108;

    // 0x140e22c59: and r13d, r8d
    r13 = t109;

    // 0x140e22c60: shr r12, 0x3e
    r12 = t110;

    // 0x140e22c67: or r15b, r12b
    r15 = t111;

    // 0x140e22c6d: seta r11b
    r11 = t112;

    // 0x140e22c71: add r10d, ebx
    r10 = t113;

    // 0x140e22c7b: sete r10b
    r10 = t114;

    // 0x140e22c7f: and bl, r10b
    rbx = t115;

    // 0x140e22c82: or bl, r11b
    rbx = t116;

    // 0x140e22c88: seta r10b
    r10 = t117;

    // 0x140e22c8c: add edx, r9d
    rdx = t118;

    // 0x140e22c8f: neg edx
    rdx = t119;

    // 0x140e22c97: sete dl
    rdx = t120;

    // 0x140e22c9a: add cl, r12b
    rcx = t111;

    // 0x140e22c9d: add cl, bl
    rcx = t121;

    // 0x140e22c9f: and r9b, dl
    r9 = t122;

    // 0x140e22ca2: or r9b, r10b
    r9 = t123;

    // 0x140e22ca5: add r9b, r15b
    r9 = t124;

    // 0x140e22ca8: sub cl, r9b
    rcx = t125;

    // 0x140e22cab: movzx ecx, cl
    rcx = t126;

    // 0x140e22cae: shl rcx, 0x3e
    rcx = t127;

    // 0x140e22cbc: and rsi, r14
    rsi = t128;

    // 0x140e22cbf: or rsi, rcx
    rsi = t129;

    // 0x140e22ccc: mov r10, rsi
    r10 = v5329;

    // 0x140e22ccf: xor r10, r9
    r10 = t130;

    // 0x140e22cd2: imul r10, r9
    r10 = t131;

    // 0x140e22cd6: mov rcx, r10
    rcx = v5347;

    // 0x140e22cd9: shr rcx, 0x3c
    rcx = t132;

    // 0x140e22cdd: mov rdx, r10
    rdx = v5347;

    // 0x140e22ce0: shr rdx, 0x20
    rdx = t133;

    // 0x140e22ce4: shr rdx, cl
    rdx = t134;

    // 0x140e22ce7: xor rdx, r10
    rdx = t135;

    // 0x140e22cea: imul rdx, r9
    rdx = t136;

    // 0x140e22cf8: mov r10, rsi
    r10 = v5329;

    // 0x140e22cfb: xor r10, r9
    r10 = t137;

    // 0x140e22cfe: imul r10, r9
    r10 = t138;

    // 0x140e22d02: mov rcx, r10
    rcx = v5398;

    // 0x140e22d05: shr rcx, 0x3c
    rcx = t139;

    // 0x140e22d09: mov r11, r10
    r11 = v5398;

    // 0x140e22d0c: shr r11, 0x20
    r11 = t140;

    // 0x140e22d10: shr r11, cl
    r11 = t141;

    // 0x140e22d13: xor r11, r10
    r11 = t142;

    // 0x140e22d16: imul r11, r9
    r11 = t143;

    // 0x140e22d1a: xor r11, rdx
    r11 = t144;

    // 0x140e22d27: xor r9, r11
    r9 = t145;

    // 0x140e22d34: mov r11, rsi
    r11 = v5329;

    // 0x140e22d3b: xor r11, r10
    r11 = t146;

    // 0x140e22d3e: imul r11, r10
    r11 = t147;

    // 0x140e22d42: mov rcx, r11
    rcx = v5476;

    // 0x140e22d45: shr rcx, 0x3c
    rcx = t148;

    // 0x140e22d49: mov rbx, r11
    rbx = v5476;

    // 0x140e22d4c: shr rbx, 0x20
    rbx = t149;

    // 0x140e22d50: shr rbx, cl
    rbx = t150;

    // 0x140e22d53: xor rbx, r11
    rbx = t151;

    // 0x140e22d56: imul rbx, r10
    rbx = t152;

    // 0x140e22d5a: xor rbx, rdx
    rbx = t153;

    // 0x140e22d6b: xor rcx, rbx
    rcx = t154;

    // 0x140e22d70: or rcx, r9
    rcx = t155;

    // 0x140e22d73: sete bl
    rbx = t156;

    // 0x140e22d80: mov r10, rsi
    r10 = v5329;

    // 0x140e22d83: xor r10, r9
    r10 = t157;

    // 0x140e22d86: imul r10, r9
    r10 = t158;

    // 0x140e22d8a: mov rcx, r10
    rcx = v5570;

    // 0x140e22d8d: shr rcx, 0x3c
    rcx = t159;

    // 0x140e22d91: mov r11, r10
    r11 = v5570;

    // 0x140e22d94: shr r11, 0x20
    r11 = t160;

    // 0x140e22d98: shr r11, cl
    r11 = t161;

    // 0x140e22d9b: xor r11, r10
    r11 = t162;

    // 0x140e22d9e: imul r11, r9
    r11 = t163;

    // 0x140e22da2: xor r11, rdx
    r11 = t164;

    // 0x140e22db7: sete cl
    rcx = t165;

    // 0x140e22dba: and ecx, ebx
    rcx = t166;

    // 0x140e22dbc: mov rdx, rcx
    rdx = v5632;

    // 0x140e22dbf: mov r15, rax
    r15 = v4923;

    // 0x140e22dc2: mov rcx, rax
    rcx = v4923;

    // 0x140e22ddd: imul rdi, rdx
    rdi = t167;

    // 0x140e22de5: add rax, rdi
    rax = t168;

    // 0x140e22de8: imul rax, qword ptr [rbp - 0x60]
    rax = v5688;

    // 0x140e22df4: mov rcx, r11
    rcx = v5700;

    // 0x140e22dfa: mov r10, qword ptr [rbp - 0x40]
    r10 = v4318;

    // 0x140e22dfe: mov ebx, r10d
    rbx = t169;

    // 0x140e22e01: and ebx, r8d
    rbx = t170;

    // 0x140e22e04: lea edi, [r10 + 0x10]
    rdi = t171;

    // 0x140e22e08: and edi, r8d
    rdi = t172;

    // 0x140e22e0b: mov r9, r10
    r9 = v5712;

    // 0x140e22e0e: mov rsi, r10
    rsi = v5712;

    // 0x140e22e11: shr r9, 0x1f
    r9 = t173;

    // 0x140e22e15: mov r10d, r9d
    r10 = t174;

    // 0x140e22e18: and r10d, r8d
    r10 = t175;

    // 0x140e22e1d: adc r9d, 0
    r9 = t176;

    // 0x140e22e21: mov ebx, r9d
    rbx = t176;

    // 0x140e22e24: shl r9, 0x1f
    r9 = t177;

    // 0x140e22e28: or rdi, r9
    rdi = t178;

    // 0x140e22e2b: and ebx, r8d
    rbx = t179;

    // 0x140e22e2e: mov r9, rsi
    r9 = v5738;

    // 0x140e22e31: shr r9, 0x3e
    r9 = t180;

    // 0x140e22e38: adc r9b, 0
    r9 = t181;

    // 0x140e22e3c: movzx r9d, r9b
    r9 = t182;

    // 0x140e22e40: shl r9, 0x3e
    r9 = t183;

    // 0x140e22e44: and rdi, r14
    rdi = t184;

    // 0x140e22e47: sub rdi, r11
    rdi = t185;

    // 0x140e22e4a: add rdi, r9
    rdi = t186;

    // 0x140e22e4d: imul rdi, rdx
    rdi = t187;

    // 0x140e22e51: add rdi, rcx
    rdi = t188;

    // 0x140e22e5e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3155;

    // 0x140e22e65: mov r8, qword ptr [rbp - 0x30]
    r8 = v4925;

    // 0x140e22e69: mov r10, r8
    r10 = v5881;

    // 0x140e22e7c: mov r12, qword ptr [rbp - 0x28]
    r12 = v3168;

    // 0x140e22e80: mov r11, r12
    r11 = v5903;

    // 0x140e22e83: imul r11, r10
    r11 = v5895;

    // 0x140e22e8b: mov rcx, r15
    rcx = v5641;

    // 0x140e22e91: mov rbx, r13
    rbx = v5915;

    // 0x140e22ec4: mov r15, qword ptr [rbp - 0x90]
    r15 = v3243;

    // 0x140e22ecb: imul rbx, r15
    rbx = v5941;

    // 0x140e22ecf: mov rsi, qword ptr [rbp - 8]
    rsi = v5639;

    // 0x140e22ed3: imul r14, rsi
    r14 = t189;

    // 0x140e22edd: add r10, r14
    r10 = t190;

    // 0x140e22ee9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4847;

    // 0x140e22eed: imul r10, rbx
    r10 = v6014;

    // 0x140e22ef1: add r9, r10
    r9 = t191;

    // 0x140e22f03: imul rdi, rbx
    rdi = v5862;

    // 0x140e22f44: imul rax, r12
    rax = v6126;

    // 0x140e22f5b: mov r14, rax
    r14 = v6138;

    // 0x140e22f78: mov rax, rcx
    rax = v5913;

    // 0x140e22f7b: mov r9, rcx
    r9 = v5913;

    // 0x140e22f7e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4331;

    // 0x140e22fa5: mov r9, rcx
    r9 = v6188;

    // 0x140e22fae: mov r11, rax
    r11 = v6184;

    // 0x140e22fb4: mov rax, r15
    rax = v5986;

    // 0x140e22fb7: imul rdi, r15
    rdi = v6167;

    // 0x140e22fcb: imul r10, rsi
    r10 = t192;

    // 0x140e22fcf: add r8, r10
    r8 = t193;

    // 0x140e22fd8: imul r8, rbx
    r8 = v6289;

    // 0x140e22fdc: add r14, r8
    r14 = t194;

    // 0x140e23010: mov r15, r12
    r15 = v5903;

    // 0x140e23013: imul r15, r10
    r15 = v6373;

    // 0x140e23024: mov r14, r9
    r14 = v6405;

    // 0x140e23044: imul r14, rax
    r14 = v6413;

    // 0x140e23048: imul r9, rsi
    r9 = t195;

    // 0x140e23052: add r10, r9
    r10 = t196;

    // 0x140e2305b: imul r10, rbx
    r10 = v6466;

    // 0x140e2305f: add r15, r10
    r15 = t197;

    // 0x140e230aa: imul r9, rbx
    r9 = v6541;

    // 0x140e230c5: mov rsi, rdx
    rsi = v5872;

    // 0x140e230e0: mov r13, rbx
    r13 = v6046;

    // 0x140e230e6: imul rcx, rdi
    rcx = v6622;

    // 0x140e23101: mov r15, qword ptr [rbp - 0x100]
    r15 = v6094;

    // 0x140e23108: mov r9, r15
    r9 = v6676;

    // 0x140e2310b: xor r9, rdi
    r9 = v6674;

    // 0x140e23112: mov rcx, r9
    rcx = v6687;

    // 0x140e23119: mov r8, r9
    r8 = v6687;

    // 0x140e23120: shr r8, cl
    r8 = v6702;

    // 0x140e2312d: mov r11, r15
    r11 = v6676;

    // 0x140e23130: xor r11, r10
    r11 = v6716;

    // 0x140e23137: mov rcx, r11
    rcx = v6727;

    // 0x140e2313e: mov rax, r11
    rax = v6727;

    // 0x140e23160: mov r10, r15
    r10 = v6676;

    // 0x140e23163: xor r10, r9
    r10 = v6778;

    // 0x140e2316a: mov rcx, r10
    rcx = v6789;

    // 0x140e23171: mov rdi, r10
    rdi = v6789;

    // 0x140e2318f: mov r10, r15
    r10 = v6676;

    // 0x140e23192: xor r10, r9
    r10 = v6836;

    // 0x140e23199: mov rcx, r10
    rcx = v6847;

    // 0x140e231a0: mov r11, r10
    r11 = v6847;

    // 0x140e231fe: mov r10, r15
    r10 = v6676;

    // 0x140e23201: xor r10, r9
    r10 = v6967;

    // 0x140e23208: mov rcx, r10
    rcx = v6978;

    // 0x140e2320f: mov r11, r10
    r11 = v6978;

    // 0x140e23246: mov r9, qword ptr [rbp - 0x20]
    r9 = v2792;

    // 0x140e2324a: xor r9, r8
    r9 = v7054;

    // 0x140e23251: mov rcx, r9
    rcx = v7065;

    // 0x140e23258: mov r10, r9
    r10 = v7065;

    // 0x140e2327e: mov rcx, r10
    rcx = v7123;

    // 0x140e23281: sub rcx, rdi
    rcx = v7145;

    // 0x140e23291: imul rbx, r12
    rbx = v7157;

    // 0x140e23295: add rbx, rdi
    rbx = v7165;

    // 0x140e232a2: mov rax, qword ptr [rbp - 0x40]
    rax = v4318;

    // 0x140e232a6: mov r10, rax
    r10 = v7179;

    // 0x140e232a9: xor r10, r9
    r10 = t198;

    // 0x140e232ac: imul r10, r9
    r10 = t199;

    // 0x140e232b0: mov rcx, r10
    rcx = v7190;

    // 0x140e232b3: shr rcx, 0x3c
    rcx = t200;

    // 0x140e232b7: mov rdi, r10
    rdi = v7190;

    // 0x140e232ba: shr rdi, 0x20
    rdi = t201;

    // 0x140e232be: shr rdi, cl
    rdi = t202;

    // 0x140e232cb: mov r14, rax
    r14 = v7179;

    // 0x140e232ce: mov rdx, rax
    rdx = v7179;

    // 0x140e232d1: xor r14, r11
    r14 = t203;

    // 0x140e232d4: imul r14, r11
    r14 = t204;

    // 0x140e232d8: mov rcx, r14
    rcx = v7232;

    // 0x140e232db: shr rcx, 0x3c
    rcx = t205;

    // 0x140e232df: mov r8, r14
    r8 = v7232;

    // 0x140e232e2: shr r8, 0x20
    r8 = t206;

    // 0x140e232e6: shr r8, cl
    r8 = t207;

    // 0x140e232e9: xor rdi, r10
    rdi = t208;

    // 0x140e232ec: imul rdi, r9
    rdi = t209;

    // 0x140e232f0: xor r8, r14
    r8 = t210;

    // 0x140e232f3: imul r8, r11
    r8 = t211;

    // 0x140e232f7: xor rdi, r8
    rdi = t212;

    // 0x140e23304: xor rax, rdi
    rax = t213;

    // 0x140e23307: mov r11, rax
    r11 = v7292;

    // 0x140e2331b: mov r9, rdx
    r9 = v7223;

    // 0x140e2331e: xor r9, rdi
    r9 = t214;

    // 0x140e23321: imul r9, rdi
    r9 = t215;

    // 0x140e23325: mov rcx, r9
    rcx = v7323;

    // 0x140e23328: shr rcx, 0x3c
    rcx = t216;

    // 0x140e2332c: mov r10, r9
    r10 = v7323;

    // 0x140e2332f: shr r10, 0x20
    r10 = t217;

    // 0x140e23333: shr r10, cl
    r10 = t218;

    // 0x140e23336: xor r10, r9
    r10 = t219;

    // 0x140e23339: imul r10, rdi
    r10 = t220;

    // 0x140e2333d: xor r10, r8
    r10 = t221;

    // 0x140e2334a: xor rax, r10
    rax = t222;

    // 0x140e2334d: mov r14, rax
    r14 = v7372;

    // 0x140e23361: mov r9, rdx
    r9 = v7223;

    // 0x140e23364: xor r9, rdi
    r9 = t223;

    // 0x140e23367: imul r9, rdi
    r9 = t224;

    // 0x140e2336b: mov rcx, r9
    rcx = v7403;

    // 0x140e2336e: shr rcx, 0x3c
    rcx = t225;

    // 0x140e23372: mov r10, r9
    r10 = v7403;

    // 0x140e23375: shr r10, 0x20
    r10 = t226;

    // 0x140e23379: shr r10, cl
    r10 = t227;

    // 0x140e2337c: xor r10, r9
    r10 = t228;

    // 0x140e2337f: imul r10, rdi
    r10 = t229;

    // 0x140e23383: xor r10, r8
    r10 = t230;

    // 0x140e23390: xor rax, r10
    rax = t231;

    // 0x140e23393: mov rdi, rax
    rdi = v7452;

    // 0x140e2339d: mov r12, qword ptr [rbp - 0x90]
    r12 = v3243;

    // 0x140e233be: imul r10, rax
    r10 = v7485;

    // 0x140e233c2: mov rcx, r14
    rcx = v7379;

    // 0x140e233c5: or rcx, r11
    rcx = t232;

    // 0x140e233ca: or rcx, rdi
    rcx = t233;

    // 0x140e233cd: sete al
    rax = t234;

    // 0x140e233da: mov r9, rdx
    r9 = v7223;

    // 0x140e233dd: xor r9, rdi
    r9 = t235;

    // 0x140e233e0: imul r9, rdi
    r9 = t236;

    // 0x140e233e4: mov rcx, r9
    rcx = v7546;

    // 0x140e233e7: shr rcx, 0x3c
    rcx = t237;

    // 0x140e233eb: mov r11, r9
    r11 = v7546;

    // 0x140e233ee: shr r11, 0x20
    r11 = t238;

    // 0x140e233f2: shr r11, cl
    r11 = t239;

    // 0x140e233f5: xor r11, r9
    r11 = t240;

    // 0x140e233f8: imul r11, rdi
    r11 = t241;

    // 0x140e233fc: xor r11, r8
    r11 = t242;

    // 0x140e23406: mov rcx, r11
    rcx = v7586;

    // 0x140e23409: sub rcx, rbx
    rcx = t243;

    // 0x140e2340c: sub rcx, r10
    rcx = t244;

    // 0x140e23419: add r11, rcx
    r11 = t245;

    // 0x140e23426: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5329;

    // 0x140e2342a: xor rdx, r8
    rdx = t246;

    // 0x140e2342d: imul rdx, r8
    rdx = t247;

    // 0x140e23431: mov rcx, rdx
    rcx = v7643;

    // 0x140e23434: shr rcx, 0x3c
    rcx = t248;

    // 0x140e23438: mov rdi, rdx
    rdi = v7643;

    // 0x140e2343b: shr rdi, 0x20
    rdi = t249;

    // 0x140e2343f: shr rdi, cl
    rdi = t250;

    // 0x140e23442: xor rdi, rdx
    rdi = t251;

    // 0x140e23445: imul rdi, r8
    rdi = t252;

    // 0x140e23449: xor rdi, qword ptr [rbp - 0x38]
    rdi = t253;

    // 0x140e2344d: and eax, r12d
    rax = t254;

    // 0x140e23454: imul r11, rax
    r11 = t255;

    // 0x140e23458: mov rax, r13
    rax = v6639;

    // 0x140e23464: add rdx, r11
    rdx = t256;

    // 0x140e23471: sub rsi, rdx
    rsi = t257;

    // 0x140e2347b: imul rsi, rcx
    rsi = v7736;

    // 0x140e2347f: sub rdi, rdx
    rdi = t258;

    // 0x140e23482: sub rdi, rsi
    rdi = t259;

    // 0x140e2348f: mov r14, r15
    r14 = v6676;

    // 0x140e23492: xor r14, r9
    r14 = v7777;

    // 0x140e23499: mov rcx, r14
    rcx = v7788;

    // 0x140e234a0: mov r8, r14
    r8 = v7788;

    // 0x140e234b4: add r12, rdi
    r12 = t260;

    // 0x140e234c8: mov r14, r15
    r14 = v6676;

    // 0x140e234cb: xor r14, rdi
    r14 = v7838;

    // 0x140e234d2: mov rcx, r14
    rcx = v7849;

    // 0x140e234d9: mov r9, r14
    r9 = v7849;

    // 0x140e234ea: mov rcx, qword ptr [rbp - 8]
    rcx = v5639;

    // 0x140e234ee: and ecx, eax
    rcx = t261;

    // 0x140e234f4: imul r12, rcx
    r12 = t262;

    // 0x140e23518: mov r14, r15
    r14 = v6676;

    // 0x140e2351b: xor r14, r8
    r14 = v7940;

    // 0x140e23522: mov rcx, r14
    rcx = v7951;

    // 0x140e23529: mov r13, r14
    r13 = v7951;

    // 0x140e2355d: mov rax, r15
    rax = v6676;

    // 0x140e23560: xor rax, r14
    rax = v8024;

    // 0x140e23567: mov rcx, rax
    rcx = v8035;

    // 0x140e2356e: mov r13, rax
    r13 = v8035;

    // 0x140e2359c: mov r14, rax
    r14 = v8103;

    // 0x140e235ad: mov rdi, r15
    rdi = v6676;

    // 0x140e235b0: xor rdi, rax
    rdi = v8123;

    // 0x140e235b7: mov rcx, rdi
    rcx = v8134;

    // 0x140e235be: mov r8, rdi
    r8 = v8134;

    // 0x140e235d9: mov rax, r8
    rax = v8174;

    // 0x140e235e2: sub rax, r11
    rax = t263;

    // 0x140e235e5: sub rax, rsi
    rax = t264;

    // 0x140e235e8: sub rax, r12
    rax = t265;

    // 0x140e235f5: add rdi, rax
    rdi = t266;

    // 0x140e235f8: add rdx, qword ptr [rbp - 0xf8]
    rdx = t267;

    // 0x140e235ff: add rdx, rsi
    rdx = t268;

    // 0x140e23602: add rdx, r12
    rdx = t269;

    // 0x140e2360f: add rax, rdx
    rax = t270;

    // 0x140e23616: mov r10, qword ptr [rbp - 0x58]
    r10 = v3155;

    // 0x140e23623: mov r11, r15
    r11 = v6676;

    // 0x140e23629: add rax, rdi
    rax = v8270;

    // 0x140e2363a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4279;

    // 0x140e23641: imul r8, rdx
    r8 = t271;

    // 0x140e23645: sub rdx, r11
    rdx = v8331;

    // 0x140e23648: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7094;

    // 0x140e23654: sub r8, rbx
    r8 = v8333;

    // 0x140e23657: mov rsi, r8
    rsi = v8353;

    // 0x140e2365a: mov r12, qword ptr [rbp - 0x28]
    r12 = v3168;

    // 0x140e2365e: imul rsi, r12
    rsi = v8361;

    // 0x140e23662: sub rdx, rdi
    rdx = v8337;

    // 0x140e23665: sub rdx, rsi
    rdx = t272;

    // 0x140e23668: mov r9, rdx
    r9 = v8377;

    // 0x140e2366b: mov r13, qword ptr [rbp - 0x50]
    r13 = v7493;

    // 0x140e2366f: imul r9, r13
    r9 = v8385;

    // 0x140e23673: sub r8, rsi
    r8 = t273;

    // 0x140e23676: sub r8, r9
    r8 = t274;

    // 0x140e23679: mov r14, qword ptr [rbp - 0x18]
    r14 = v7691;

    // 0x140e2367d: imul r8, r14
    r8 = t275;

    // 0x140e23681: sub rdx, r9
    rdx = t276;

    // 0x140e23684: sub rdx, r8
    rdx = t277;

    // 0x140e23690: mov r10, r15
    r10 = v6676;

    // 0x140e23696: sub r10, rbx
    r10 = v8450;

    // 0x140e23699: sub r10, rsi
    r10 = t278;

    // 0x140e2369c: add rsi, r11
    rsi = v8365;

    // 0x140e2369f: add rsi, rdi
    rsi = v8473;

    // 0x140e236a2: sub r10, r8
    r10 = t279;

    // 0x140e236a5: sub r10, r9
    r10 = t280;

    // 0x140e236a8: add rsi, r9
    rsi = t281;

    // 0x140e236ab: add rsi, r8
    rsi = t282;

    // 0x140e236ae: mov rax, rdx
    rax = v8423;

    // 0x140e236b1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7744;

    // 0x140e236b5: imul rax, rcx
    rax = v8521;

    // 0x140e236b9: sub r10, rax
    r10 = t283;

    // 0x140e236bc: sub rdx, rax
    rdx = t284;

    // 0x140e236bf: add rsi, rax
    rsi = t285;

    // 0x140e236c2: mov r9, qword ptr [rbp - 8]
    r9 = v7892;

    // 0x140e236c6: imul r10, r9
    r10 = t286;

    // 0x140e236ca: sub rdx, r10
    rdx = t287;

    // 0x140e236cd: add rsi, r10
    rsi = t288;

    // 0x140e236d0: mov r10, qword ptr [rbp - 0x30]
    r10 = v8103;

    // 0x140e236d8: add rsi, rdx
    rsi = v8567;

    // 0x140e236e2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4292;

    // 0x140e236e9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3314;

    // 0x140e236ed: sub rdx, rdi
    rdx = t289;

    // 0x140e236f0: or r13, rcx
    r13 = v8387;

    // 0x140e236f6: or r13, r14
    r13 = t290;

    // 0x140e236f9: or r13, qword ptr [rbp - 0x48]
    r13 = v8626;

    // 0x140e236fd: mov rax, r13
    rax = v8633;

    // 0x140e23700: imul rax, rdx
    rax = t291;

    // 0x140e23704: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4305;

    // 0x140e2370b: sub rsi, rdi
    rsi = t292;

    // 0x140e2370e: mov rcx, rsi
    rcx = v8648;

    // 0x140e23711: mov r8, rsi
    r8 = v8648;

    // 0x140e23714: sub rcx, rax
    rcx = t293;

    // 0x140e23717: sub rdx, rax
    rdx = t294;

    // 0x140e2371a: add rax, rdi
    rax = t295;

    // 0x140e2371d: imul rcx, r9
    rcx = t296;

    // 0x140e23721: add rax, rcx
    rax = t297;

    // 0x140e23724: sub rdx, rcx
    rdx = t298;

    // 0x140e2372b: add rdx, rax
    rdx = v8688;

    // 0x140e23735: mov rax, r10
    rax = v8575;

    // 0x140e23738: or rax, r9
    rax = v8553;

    // 0x140e2373b: or rax, r13
    rax = t299;

    // 0x140e23745: imul r8, rax
    r8 = t300;

    // 0x140e23749: mov r9, rax
    r9 = v8736;

    // 0x140e23753: add r8, rdi
    r8 = t301;

    // 0x140e2375d: mov rsi, r15
    rsi = v6676;

    // 0x140e2377d: mov rcx, r15
    rcx = v6676;

    // 0x140e23783: or rcx, rax
    rcx = v8828;

    // 0x140e23786: mov rax, qword ptr [rbp - 0x20]
    rax = v2792;

    // 0x140e2378a: mov r8, qword ptr [rbp - 0x40]
    r8 = v4318;

    // 0x140e2378e: sub r8, rax
    r8 = v8855;

    // 0x140e23791: imul r8, r9
    r8 = t302;

    // 0x140e23795: add r8, rax
    r8 = v8865;

    // 0x140e237fd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6317;

    // 0x140e23823: or rcx, rdi
    rcx = v9056;

    // 0x140e23826: mov r12, qword ptr [rbp - 0x80]
    r12 = v4361;

    // 0x140e2382a: mov eax, r12d
    rax = t303;

    // 0x140e2382d: or eax, r15d
    rax = t303;

    // 0x140e23830: lea r10d, [r15 + r12]
    r10 = t304;

    // 0x140e23834: mov rbx, r15
    rbx = v6676;

    // 0x140e23837: mov r8d, r10d
    r8 = t304;

    // 0x140e2383d: mov r9, qword ptr [rbp - 0x10]
    r9 = v4346;

    // 0x140e23841: sub r9, rcx
    r9 = v9106;

    // 0x140e23848: imul r9, r13
    r9 = t305;

    // 0x140e2384c: mov eax, r12d
    rax = t306;

    // 0x140e23854: and eax, esi
    rax = t307;

    // 0x140e23856: and r8d, esi
    r8 = t308;

    // 0x140e2385c: mov rdx, r12
    rdx = v9079;

    // 0x140e2385f: shr rdx, 0x1f
    rdx = t309;

    // 0x140e23863: mov r15d, edx
    r15 = t310;

    // 0x140e23866: and r15d, esi
    r15 = t311;

    // 0x140e23869: mov rdi, rbx
    rdi = v9094;

    // 0x140e23870: lea r11d, [rdi + rdx]
    r11 = t312;

    // 0x140e23874: or edx, edi
    rdx = t313;

    // 0x140e23885: seta r14b
    r14 = t314;

    // 0x140e23893: mov r8, qword ptr [rbp - 0x128]
    r8 = v6494;

    // 0x140e2389a: mov r13, qword ptr [rbp - 0x118]
    r13 = v6582;

    // 0x140e238a5: add r11d, esi
    r11 = t312;

    // 0x140e238a8: mov r8d, r11d
    r8 = t312;

    // 0x140e238ae: sub r11d, r14d
    r11 = t315;

    // 0x140e238b1: mov eax, r11d
    rax = t315;

    // 0x140e238b4: shl r11, 0x1f
    r11 = t316;

    // 0x140e238b8: or r10, r11
    r10 = v9279;

    // 0x140e238c1: and r8d, r11d
    r8 = t317;

    // 0x140e238c4: and eax, r11d
    rax = t318;

    // 0x140e238cb: shr r12, 0x3e
    r12 = t319;

    // 0x140e238d2: or r11b, r12b
    r11 = t320;

    // 0x140e238d8: seta r15b
    r15 = t321;

    // 0x140e238f1: seta al
    rax = t322;

    // 0x140e238f4: add edx, r14d
    rdx = t323;

    // 0x140e238f7: neg edx
    rdx = t324;

    // 0x140e238ff: sete dl
    rdx = t325;

    // 0x140e23902: mov rdi, rbx
    rdi = v9311;

    // 0x140e23905: add dil, r12b
    rdi = t320;

    // 0x140e23908: add dil, sil
    rdi = t320;

    // 0x140e2390b: and r14b, dl
    r14 = t326;

    // 0x140e2390e: or r14b, al
    r14 = t327;

    // 0x140e23911: add r14b, r11b
    r14 = t328;

    // 0x140e23914: sub dil, r14b
    rdi = t329;

    // 0x140e23917: movzx eax, dil
    rax = t330;

    // 0x140e2391b: shl rax, 0x3e
    rax = t331;

    // 0x140e23929: and r10, rdx
    r10 = t332;

    // 0x140e2392c: or r10, rax
    r10 = t333;

    // 0x140e2392f: mov rdx, r10
    rdx = v9480;

    // 0x140e23932: sub rdx, rcx
    rdx = v9487;

    // 0x140e23935: lea rax, [r9 + rcx]
    rax = v9127;

    // 0x140e23939: sub rdx, r9
    rdx = t334;

    // 0x140e2393c: mov r12, qword ptr [rbp - 0x10]
    r12 = v9108;

    // 0x140e23940: sub r12, r9
    r12 = t335;

    // 0x140e23943: mov r8, qword ptr [rbp - 8]
    r8 = v7892;

    // 0x140e23947: imul rdx, r8
    rdx = t336;

    // 0x140e2394b: add rax, rdx
    rax = t337;

    // 0x140e2394e: sub r12, rdx
    r12 = t338;

    // 0x140e2395b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2792;

    // 0x140e2395f: mov rdi, rbx
    rdi = v9541;

    // 0x140e23962: xor rdi, rsi
    rdi = v9539;

    // 0x140e23969: mov rcx, rdi
    rcx = v9552;

    // 0x140e23970: mov rdx, rdi
    rdx = v9552;

    // 0x140e2397a: mov r11, qword ptr [rbp - 0x30]
    r11 = v8103;

    // 0x140e23982: add r12, rax
    r12 = v9523;

    // 0x140e2399a: mov rsi, rbx
    rsi = v9541;

    // 0x140e2399d: xor rsi, rax
    rsi = v9617;

    // 0x140e239a4: mov rcx, rsi
    rcx = v9628;

    // 0x140e239ab: mov rdi, rsi
    rdi = v9628;

    // 0x140e239cc: mov rcx, rax
    rcx = v9677;

    // 0x140e239cf: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4780;

    // 0x140e239f9: mov rcx, rsi
    rcx = v9686;

    // 0x140e239fc: add rcx, rdi
    rcx = v9716;

    // 0x140e239ff: mov r9, rdi
    r9 = v9706;

    // 0x140e23a05: mov rsi, rcx
    rsi = v9718;

    // 0x140e23a15: mov rdi, rbx
    rdi = v9541;

    // 0x140e23a18: mov rax, rbx
    rax = v9541;

    // 0x140e23a25: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9740;

    // 0x140e23a3a: mov rsi, rax
    rsi = v9786;

    // 0x140e23a45: sub rdi, rsi
    rdi = v9800;

    // 0x140e23a4b: add r9, qword ptr [rbp - 0xb0]
    r9 = v4800;

    // 0x140e23a55: sub rax, rsi
    rax = v9786;

    // 0x140e23a58: add r9, rsi
    r9 = v9796;

    // 0x140e23a60: sub rax, rdi
    rax = v9840;

    // 0x140e23a63: add r9, rdi
    r9 = v9856;

    // 0x140e23a66: mov rdx, r11
    rdx = v9581;

    // 0x140e23a69: or rdx, qword ptr [rbp - 0x38]
    rdx = v7744;

    // 0x140e23a71: mov r13, r8
    r13 = v9517;

    // 0x140e23a74: or r13, rdx
    r13 = t339;

    // 0x140e23a7b: add r9, rax
    r9 = v9905;

    // 0x140e23a8f: mov r9, qword ptr [rbp - 0x58]
    r9 = v3155;

    // 0x140e23a96: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4359;

    // 0x140e23a9d: sub rdi, rax
    rdi = t340;

    // 0x140e23aaa: add rdx, rdi
    rdx = t341;

    // 0x140e23aad: imul rdx, qword ptr [rbp - 0x110]
    rdx = t342;

    // 0x140e23ac2: add rdi, rdx
    rdi = t343;

    // 0x140e23ad9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4361;

    // 0x140e23add: sub rdi, rax
    rdi = t344;

    // 0x140e23aea: add rdi, rdx
    rdi = t345;

    // 0x140e23aed: mov rbx, qword ptr [rbp - 0x108]
    rbx = v8633;

    // 0x140e23af4: mov rsi, rbx
    rsi = v10021;

    // 0x140e23af7: imul rsi, rdi
    rsi = t346;

    // 0x140e23afb: add rax, rsi
    rax = t347;

    // 0x140e23afe: sub r10, rax
    r10 = t348;

    // 0x140e23b01: add r10, rdx
    r10 = t349;

    // 0x140e23b04: sub rdi, rsi
    rdi = t350;

    // 0x140e23b07: imul r10, r8
    r10 = t351;

    // 0x140e23b0b: sub rdi, r10
    rdi = t352;

    // 0x140e23b0e: add r10, rax
    r10 = t353;

    // 0x140e23b1b: add rax, r10
    rax = t354;

    // 0x140e23b1e: mov rsi, r11
    rsi = v9581;

    // 0x140e23b25: add rax, rdi
    rax = v10083;

    // 0x140e23b2c: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3560;

    // 0x140e23b38: and rax, rcx
    rax = t355;

    // 0x140e23b3b: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3855;

    // 0x140e23b42: shl rdx, 0x1a
    rdx = t356;

    // 0x140e23b46: or rax, rdx
    rax = t357;

    // 0x140e23b53: and rax, rdx
    rax = t358;

    // 0x140e23b56: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4042;

    // 0x140e23b5d: shl rdx, 0x34
    rdx = t359;

    // 0x140e23b61: or rax, rdx
    rax = t360;

    // 0x140e23b64: mov r10, qword ptr [rbp - 0x198]
    r10 = v4376;

    // 0x140e23b6b: mov r11, r10
    r11 = v10168;

    // 0x140e23b6e: sub r11, rax
    r11 = t361;

    // 0x140e23b71: mov rdi, rbx
    rdi = v10021;

    // 0x140e23b74: imul rdi, r11
    rdi = t362;

    // 0x140e23b78: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6079;

    // 0x140e23b7f: sub rdx, rax
    rdx = t363;

    // 0x140e23b82: add rax, rdi
    rax = t364;

    // 0x140e23b85: sub rdx, rdi
    rdx = t365;

    // 0x140e23b88: sub r11, rdi
    r11 = t366;

    // 0x140e23b8b: imul rdx, r8
    rdx = t367;

    // 0x140e23b8f: add rax, rdx
    rax = t368;

    // 0x140e23b92: sub r11, rdx
    r11 = t369;

    // 0x140e23b99: add r11, rax
    r11 = v10224;

    // 0x140e23b9c: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3137;

    // 0x140e23ba3: or rsi, qword ptr [rbp - 0xc0]
    rsi = v2930;

    // 0x140e23baa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9027;

    // 0x140e23bae: mov rax, rcx
    rax = v10261;

    // 0x140e23bb1: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v4389;

    // 0x140e23bb8: sub rax, r15
    rax = t370;

    // 0x140e23bbe: mov r12, r9
    r12 = v9930;

    // 0x140e23bcd: or rsi, qword ptr [rbp - 0xb8]
    rsi = v3039;

    // 0x140e23bd4: setne bl
    rbx = t371;

    // 0x140e23bd7: and bl, dl
    rbx = t371;

    // 0x140e23bdb: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7034;

    // 0x140e23bec: mov rsi, qword ptr [rbp - 0x130]
    rsi = v7452;

    // 0x140e23bf3: or rsi, qword ptr [rbp - 0x138]
    rsi = t372;

    // 0x140e23bfa: or rsi, qword ptr [rbp - 0x140]
    rsi = t373;

    // 0x140e23c0b: mov rdi, qword ptr [rbp - 0x168]
    rdi = v6655;

    // 0x140e23c17: setne dil
    rdi = t374;

    // 0x140e23c1b: or dil, r9b
    rdi = t374;

    // 0x140e23c27: or rsi, r13
    rsi = v9898;

    // 0x140e23c2a: imul rsi, rax
    rsi = t375;

    // 0x140e23c2e: add rsi, r15
    rsi = t376;

    // 0x140e23c42: mov rax, rcx
    rax = v10261;

    // 0x140e23c48: add rax, rax
    rax = v10405;

    // 0x140e23c4b: mov rsi, rcx
    rsi = v10261;

    // 0x140e23c4e: mov rdi, rcx
    rdi = v10261;

    // 0x140e23c51: sub rsi, rax
    rsi = v10420;

    // 0x140e23c6e: imul rax, r10
    rax = t377;

    // 0x140e23c7c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3168;

    // 0x140e23c80: mov rdx, rcx
    rdx = v10457;

    // 0x140e23c83: imul rdx, r9
    rdx = v10455;

    // 0x140e23c98: imul r12, rcx
    r12 = v10476;

    // 0x140e23c9c: mov r15, rax
    r15 = v10451;

    // 0x140e23c9f: shl r15, 4
    r15 = t378;

    // 0x140e23cad: and rcx, r15
    rcx = t379;

    // 0x140e23cb7: add r15, rsi
    r15 = v10484;

    // 0x140e23cbe: add r8, r15
    r8 = t380;

    // 0x140e23ccb: add r13, r8
    r13 = t381;

    // 0x140e23cce: mov rcx, rdi
    rcx = v10422;

    // 0x140e23cd1: mov r9, rdi
    r9 = v10422;

    // 0x140e23ce2: lea rdx, [rcx + r14]
    rdx = v10401;

    // 0x140e23cfb: shr rax, 0x25
    rax = t382;

    // 0x140e23cff: add r15, r14
    r15 = t383;

    // 0x140e23d02: and r15, r10
    r15 = t384;

    // 0x140e23d05: add rsi, r14
    rsi = v10401;

    // 0x140e23d13: and r13, r10
    r13 = t385;

    // 0x140e23d25: setb sil
    rsi = t386;

    // 0x140e23d29: add r8, r14
    r8 = t387;

    // 0x140e23d2c: and r8, r10
    r8 = t388;

    // 0x140e23d31: add eax, r9d
    rax = t389;

    // 0x140e23d3b: adc eax, ebx
    rax = t390;

    // 0x140e23d3d: sub eax, ecx
    rax = t390;

    // 0x140e23d42: adc eax, esi
    rax = t391;

    // 0x140e23d44: add eax, 0x1a2947
    rax = t392;

    // 0x140e23d49: shl rax, 0x29
    rax = t393;

    // 0x140e23d5a: add r13, rcx
    r13 = t394;

    // 0x140e23d5d: add r13, rax
    r13 = t395;

    // 0x140e23d60: imul r13, qword ptr [rbp - 0x50]
    r13 = v10784;

    // 0x140e23d65: sub r12, r13
    r12 = t396;

    // 0x140e23d72: add r12, rax
    r12 = t397;

    // 0x140e23d75: imul r12, qword ptr [rbp - 0x18]
    r12 = t398;

    // 0x140e23d7a: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6062;

    // 0x140e23d8a: mov r8, qword ptr [rbp - 0x70]
    r8 = v9027;

    // 0x140e23d99: mov rsi, r8
    rsi = v10831;

    // 0x140e23d9c: mov r9, r8
    r9 = v10831;

    // 0x140e23da6: mov r8, rdx
    r8 = v10855;

    // 0x140e23dbc: or rax, rdi
    rax = v10898;

    // 0x140e23dc6: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x140e23dcd: mov r8, qword ptr [rbp - 0x78]
    r8 = v8310;

    // 0x140e23dd4: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8581;

    // 0x140e23ddf: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8708;

    // 0x140e23dea: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8771;

    // 0x140e23df5: mov r8, qword ptr [rbp - 0x40]
    r8 = v8869;

    // 0x140e23e00: mov r8, qword ptr [rbp - 0x10]
    r8 = v9587;

    // 0x140e23e0b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9909;

    // 0x140e23e19: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9973;

    // 0x140e23e27: mov r8, qword ptr [rbp - 0x80]
    r8 = v10097;

    // 0x140e23e39: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10382;

    // 0x140e23e69: add rax, rcx
    rax = v10768;

    // 0x140e23e73: add rax, rcx
    rax = v11112;

    // 0x140e23e76: sub rax, r13
    rax = t399;

    // 0x140e23e79: sub rax, r12
    rax = t400;

    // 0x140e23e7c: imul rax, qword ptr [rbp - 0x20]
    rax = v11145;

    // 0x140e23e81: add r13, qword ptr [rbp - 0x88]
    r13 = t401;

    // 0x140e23e88: add r13, r12
    r13 = t402;

    // 0x140e23e95: add rcx, r13
    rcx = t403;

    // 0x140e23e98: add rcx, rax
    rcx = t404;

    // 0x140e23eac: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4266;

    // 0x140e23ef0: add r11, qword ptr [rbp - 0x160]
    r11 = t405;

    // 0x140e23ef7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3155;

    // 0x140e23f02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3243;

    // 0x140e23f2f: mov rax, qword ptr [rbp - 0xf0]
    rax = v6251;

    // 0x140e23f96: lea rax, [r9 + r15]
    rax = v11455;

    // 0x140e23f9a: imul rax, qword ptr [rbp - 0x28]
    rax = v11457;

    // 0x140e23fb3: imul rax, qword ptr [rbp - 0x50]
    rax = v11484;

    // 0x140e23fb8: mov rdx, rax
    rdx = v11492;

    // 0x140e23fbf: mov edi, r11d
    rdi = t406;

    // 0x140e23fc2: sub edi, r14d
    rdi = t407;

    // 0x140e23fc5: sub edi, esi
    rdi = t408;

    // 0x140e23fc7: mov rax, qword ptr [rbp - 0x18]
    rax = v7691;

    // 0x140e23fcb: imul edi, eax
    rdi = t409;

    // 0x140e23fce: shr r11, 0x20
    r11 = t410;

    // 0x140e23fd2: sub r11d, r10d
    r11 = t411;

    // 0x140e23fd5: sub r11d, r12d
    r11 = t412;

    // 0x140e23fd8: imul r11d, eax
    r11 = t413;

    // 0x140e23fe2: imul r15, rax
    r15 = t414;

    // 0x140e23fe6: sub r9, r15
    r9 = t415;

    // 0x140e23ff3: lea rdx, [r9 + rax]
    rdx = t416;

    // 0x140e23ff7: imul rdx, qword ptr [rbp - 0x38]
    rdx = v11597;

    // 0x140e24000: sub r9, rdx
    r9 = t417;

    // 0x140e2400d: add r13, r9
    r13 = t418;

    // 0x140e24010: imul r13, qword ptr [rbp - 8]
    r13 = t419;

    // 0x140e24015: sub r9, r13
    r9 = t420;

    // 0x140e24018: add r9, rax
    r9 = t421;

    // 0x140e2401b: mov rdx, rcx
    rdx = v11423;

    // 0x140e24026: sub esi, r11d
    rsi = t422;

    // 0x140e24029: imul esi, r8d
    rsi = t422;

    // 0x140e24035: sub ecx, r11d
    rcx = t423;

    // 0x140e24038: sub ecx, esi
    rcx = t424;

    // 0x140e2403a: mov rax, qword ptr [rbp - 0x30]
    rax = v8103;

    // 0x140e2405b: mov rax, qword ptr [rbp - 0x58]
    rax = v3155;

    // 0x140e24067: mov r8, qword ptr [rbp - 0x20]
    r8 = v11381;

    // 0x140e24071: add r14d, edi
    r14 = t425;

    // 0x140e24074: sub eax, edi
    rax = t426;

    // 0x140e24076: add eax, 0x2283ff9
    rax = t427;

    // 0x140e2407b: imul eax, edx
    rax = t427;

    // 0x140e2407e: add eax, r14d
    rax = t428;

    // 0x140e24081: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x140e24092: add edx, r11d
    rdx = t429;

    // 0x140e24095: add edx, esi
    rdx = t430;

    // 0x140e24097: add ecx, edx
    rcx = t430;

    // 0x140e240b7: add rax, qword ptr [rbp - 0xf0]
    rax = v6251;

    // 0x140e240c6: add rax, r15
    rax = t431;

    // 0x140e240c9: add rax, qword ptr [rbp - 0x40]
    rax = t432;

    // 0x140e240cd: add rax, r13
    rax = t433;

    // 0x140e240d0: add rax, r9
    rax = v11957;

    // 0x140e240dd: add rcx, rax
    rcx = t434;

    // 0x140e240e0: add rcx, qword ptr [rbp - 0x78]
    rcx = t435;

    // 0x140e240e4: mov r12, rdi
    r12 = v11852;

    // 0x140e240ee: pop rbp
    rbp = v2057;

    // 0x1403a7583: mov rsp, r12
    rsp = v11991;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10942;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10955;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10968;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10981;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10994;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11007;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11020;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11033;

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
    rbx = v10244;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11057;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12025;

    // 0x14014ff7b: mov rax, rcx
    rax = v12019;

    // 0x14014ff88: mov r10, rsi
    r10 = v12153;

    // 0x14014ff8b: imul r10, r8
    r10 = t436;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12161;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t437;

    // 0x14014ff96: mov rcx, r10
    rcx = v12161;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t438;

    // 0x14014ff9d: shr rbx, cl
    rbx = t439;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12075;

    // 0x14014ffa3: xor rbx, r10
    rbx = t440;

    // 0x14014ffa6: imul rbx, r8
    rbx = t441;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t442;

    // 0x14014ffad: shl rax, 0x30
    rax = t443;

    // 0x14014ffb1: or rax, r9
    rax = t444;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t445;

    // 0x14014ffc9: neg rcx
    rcx = t446;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t447;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t448;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t449;

    // 0x14014fff8: imul rdx, rbx
    rdx = t450;

    // 0x140150003: sub r9, rdx
    r9 = t451;

    // 0x140150006: mov rdx, rax
    rdx = v12217;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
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
    *(uint8_t*)0x7fff001fee77 = t459;
    *(uint8_t*)0x7fff001fee76 = t460;
    *(uint8_t*)0x7fff001fee75 = t461;
    *(uint8_t*)0x7fff001fee74 = t462;
    *(uint8_t*)0x7fff001fee73 = t463;
    *(uint8_t*)0x7fff001fee72 = t464;
    *(uint8_t*)0x7fff001fee71 = t465;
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
    *(uint8_t*)0x7fff001fee97 = t466;
    *(uint8_t*)0x7fff001fee96 = t467;
    *(uint8_t*)0x7fff001fee95 = t468;
    *(uint8_t*)0x7fff001fee94 = t469;
    *(uint8_t*)0x7fff001fee93 = t470;
    *(uint8_t*)0x7fff001fee92 = t471;
    *(uint8_t*)0x7fff001fee91 = t472;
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
    *(uint8_t*)0x7fff001feecf = t473;
    *(uint8_t*)0x7fff001feece = t474;
    *(uint8_t*)0x7fff001feecd = t475;
    *(uint8_t*)0x7fff001feecc = t476;
    *(uint8_t*)0x7fff001feecb = t477;
    *(uint8_t*)0x7fff001feeca = t478;
    *(uint8_t*)0x7fff001feec9 = t479;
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
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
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
    *(uint8_t*)0x7fff001fef2f = t487;
    *(uint8_t*)0x7fff001fef2e = t488;
    *(uint8_t*)0x7fff001fef2d = t489;
    *(uint8_t*)0x7fff001fef2c = t490;
    *(uint8_t*)0x7fff001fef2b = t491;
    *(uint8_t*)0x7fff001fef2a = t492;
    *(uint8_t*)0x7fff001fef29 = t493;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t494;
    *(uint8_t*)0x7fff001fef3e = t495;
    *(uint8_t*)0x7fff001fef3d = t496;
    *(uint8_t*)0x7fff001fef3c = t497;
    *(uint8_t*)0x7fff001fef3b = t498;
    *(uint8_t*)0x7fff001fef3a = t499;
    *(uint8_t*)0x7fff001fef39 = t500;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t501;
    *(uint8_t*)0x7fff001fef46 = t502;
    *(uint8_t*)0x7fff001fef45 = t503;
    *(uint8_t*)0x7fff001fef44 = t504;
    *(uint8_t*)0x7fff001fef43 = t505;
    *(uint8_t*)0x7fff001fef42 = t506;
    *(uint8_t*)0x7fff001fef41 = t507;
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
    *(uint8_t*)0x7fff001fef67 = t508;
    *(uint8_t*)0x7fff001fef66 = t509;
    *(uint8_t*)0x7fff001fef65 = t510;
    *(uint8_t*)0x7fff001fef64 = t511;
    *(uint8_t*)0x7fff001fef63 = t512;
    *(uint8_t*)0x7fff001fef62 = t513;
    *(uint8_t*)0x7fff001fef61 = t514;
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
    *(uint8_t*)0x7fff001fef97 = t515;
    *(uint8_t*)0x7fff001fef96 = t516;
    *(uint8_t*)0x7fff001fef95 = t517;
    *(uint8_t*)0x7fff001fef94 = t518;
    *(uint8_t*)0x7fff001fef93 = t519;
    *(uint8_t*)0x7fff001fef92 = t520;
    *(uint8_t*)0x7fff001fef91 = t521;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t522;
    *(uint8_t*)0x7fff001fef9e = t523;
    *(uint8_t*)0x7fff001fef9d = t524;
    *(uint8_t*)0x7fff001fef9c = t525;
    *(uint8_t*)0x7fff001fef9b = t526;
    *(uint8_t*)0x7fff001fef9a = t527;
    *(uint8_t*)0x7fff001fef99 = t528;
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
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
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

    // 0x14040d39f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a7216: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a7227: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e225b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t508;
    *(uint8_t*)0x7fff001fee36 = t509;
    *(uint8_t*)0x7fff001fee35 = t510;
    *(uint8_t*)0x7fff001fee34 = t511;
    *(uint8_t*)0x7fff001fee33 = t512;
    *(uint8_t*)0x7fff001fee32 = t513;
    *(uint8_t*)0x7fff001fee31 = t514;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e22649: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2930;

    // 0x140e22655: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x140e2268d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2899;

    // 0x140e226a0: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3039;

    // 0x140e226ac: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x140e226f4: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3137;

    // 0x140e2270b: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x140e22718: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3175;

    // 0x140e2271c: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3168;

    // 0x140e2272a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9472295604b2d88b;

    // 0x140e22740: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9472295604b2d88c;

    // 0x140e22743: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xf9;
    *(uint8_t*)0x7fff001fedde = 0xf0;
    *(uint8_t*)0x7fff001feddd = 0xd4;
    *(uint8_t*)0x7fff001feddc = 0x82;
    *(uint8_t*)0x7fff001feddb = 0xca;
    *(uint8_t*)0x7fff001fedda = 0xda;
    *(uint8_t*)0x7fff001fedd9 = 0x94;
    *(uint64_t*)0x7fff001fedd8 = v3155;

    // 0x140e22778: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3286;

    // 0x140e2277f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3243;

    // 0x140e2278e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t536;
    *(uint8_t*)0x7fff001fedc6 = t537;
    *(uint8_t*)0x7fff001fedc5 = t538;
    *(uint8_t*)0x7fff001fedc4 = t539;
    *(uint8_t*)0x7fff001fedc3 = t540;
    *(uint8_t*)0x7fff001fedc2 = t541;
    *(uint8_t*)0x7fff001fedc1 = t542;
    *(uint64_t*)0x7fff001fedc0 = v3314;

    // 0x140e227a2: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x140e227aa: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3356;

    // 0x140e227b0: cmp r15d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e227cd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3417;

    // 0x140e227d3: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e227fc: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3499;

    // 0x140e22800: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140e22811: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3541;

    // 0x140e22821: mov esi, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x140e22823: and esi, r14d
    *(bytes<0>*)<sym> = t544;

    // 0x140e22826: mov eax, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x140e22828: and eax, 0xce03a9
    *(bytes<0>*)<sym> = t545;

    // 0x140e2282d: add eax, eax
    *(bytes<0>*)<sym> = t546;

    // 0x140e2282f: lea r11d, [rcx + 0x2ce03a9]
    *(bytes<0>*)<sym> = t547;

    // 0x140e22836: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t548;
    *(uint8_t*)0x7fff001fec7e = t549;
    *(uint8_t*)0x7fff001fec7d = t550;
    *(uint8_t*)0x7fff001fec7c = t551;
    *(uint8_t*)0x7fff001fec7b = t552;
    *(uint8_t*)0x7fff001fec7a = t553;
    *(uint8_t*)0x7fff001fec79 = t554;
    *(uint64_t*)0x7fff001fec78 = v3560;

    // 0x140e2283d: and r11d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x140e22840: neg eax
    *(bytes<0>*)<sym> = t556;

    // 0x140e22842: lea r8d, [rcx + rax]
    *(bytes<0>*)<sym> = t557;

    // 0x140e22846: add r8d, 0x2ce03a9
    *(bytes<0>*)<sym> = t558;

    // 0x140e2284d: and r8d, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x140e2285c: mov edx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x140e2285e: or edx, edi
    *(bytes<0>*)<sym> = t561;

    // 0x140e22860: lea edi, [rcx - 1]
    *(bytes<0>*)<sym> = t562;

    // 0x140e22863: and edi, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x140e22869: cmp edi, r14d
    *(bytes<0>*)<sym> = t564;

    // 0x140e22870: add eax, r10d
    *(bytes<0>*)<sym> = t565;

    // 0x140e22875: sub ecx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140e2287a: cmp esi, edi
    *(bytes<0>*)<sym> = t567;

    // 0x140e22880: sub ecx, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x140e22883: cmp r11d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x140e22888: adc edi, 0x1d0813
    *(bytes<0>*)<sym> = t570;

    // 0x140e22891: cmp r8d, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x140e2289c: and ebx, 1
    *(bytes<0>*)<sym> = t572;

    // 0x140e2289f: lea esi, [rbx + rcx*2]
    *(bytes<0>*)<sym> = t573;

    // 0x140e228a2: add esi, 0x7fe
    *(bytes<0>*)<sym> = t574;

    // 0x140e228a8: and esi, 0x3a0829
    *(bytes<0>*)<sym> = t575;

    // 0x140e228b0: sub edi, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x140e228b3: sub edi, esi
    *(bytes<0>*)<sym> = t577;

    // 0x140e228c5: add ecx, r12d
    *(bytes<0>*)<sym> = t578;

    // 0x140e228c8: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t579;
    *(uint8_t*)0x7fff001fec86 = t580;
    *(uint8_t*)0x7fff001fec85 = t581;
    *(uint8_t*)0x7fff001fec84 = t582;
    *(uint8_t*)0x7fff001fec83 = t583;
    *(uint8_t*)0x7fff001fec82 = t584;
    *(uint8_t*)0x7fff001fec81 = t585;
    *(uint64_t*)0x7fff001fec80 = v3855;

    // 0x140e228d6: and edi, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x140e228d8: and ebx, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x140e228da: and r11d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x140e228e5: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t589;

    // 0x140e228ed: and ecx, r10d
    *(bytes<0>*)<sym> = t590;

    // 0x140e228f0: add eax, r12d
    *(bytes<0>*)<sym> = t591;

    // 0x140e228f9: and eax, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x140e228ff: cmp eax, r12d
    *(bytes<0>*)<sym> = t593;

    // 0x140e22906: or r10d, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x140e22909: add edx, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x140e2290c: neg edx
    *(bytes<0>*)<sym> = t596;

    // 0x140e22910: test edx, 0x3fffc01
    *(bytes<0>*)<sym> = t597;

    // 0x140e22919: and ecx, r9d
    *(bytes<0>*)<sym> = t598;

    // 0x140e2291e: cmp edi, eax
    *(bytes<0>*)<sym> = t599;

    // 0x140e22923: or edx, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x140e22928: sub ecx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x140e2292f: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t602;
    *(uint8_t*)0x7fff001fec8e = t603;
    *(uint8_t*)0x7fff001fec8d = t604;
    *(uint8_t*)0x7fff001fec8c = t605;
    *(uint8_t*)0x7fff001fec8b = t606;
    *(uint8_t*)0x7fff001fec8a = t607;
    *(uint8_t*)0x7fff001fec89 = t608;
    *(uint64_t*)0x7fff001fec88 = v4042;

    // 0x140e22936: and eax, 0x48
    *(bytes<0>*)<sym> = t609;

    // 0x140e2293b: add esi, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x140e22941: and ecx, r14d
    *(bytes<0>*)<sym> = t611;

    // 0x140e22946: cmp r11d, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x140e2294c: or edx, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x140e2294e: cmp ebx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x140e22950: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t615;

    // 0x140e2295a: sub ecx, eax
    *(bytes<0>*)<sym> = t616;

    // 0x140e2295c: add ecx, 0x48
    *(bytes<0>*)<sym> = t617;

    // 0x140e229cf: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xce;
    *(uint8_t*)0x7fff001fed3e = 0xc;
    *(uint8_t*)0x7fff001fed3d = 0x3f;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xab;
    *(uint8_t*)0x7fff001fed3a = 0x7e;
    *(uint8_t*)0x7fff001fed39 = 0xde;
    *(uint64_t*)0x7fff001fed38 = v4266;

    // 0x140e229da: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t618;
    *(uint8_t*)0x7fff001fed96 = t619;
    *(uint8_t*)0x7fff001fed95 = t620;
    *(uint8_t*)0x7fff001fed94 = t621;
    *(uint8_t*)0x7fff001fed93 = t622;
    *(uint8_t*)0x7fff001fed92 = t623;
    *(uint8_t*)0x7fff001fed91 = t624;
    *(uint64_t*)0x7fff001fed90 = v4279;

    // 0x140e229e5: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t625;
    *(uint8_t*)0x7fff001fed6e = t626;
    *(uint8_t*)0x7fff001fed6d = t627;
    *(uint8_t*)0x7fff001fed6c = t628;
    *(uint8_t*)0x7fff001fed6b = t629;
    *(uint8_t*)0x7fff001fed6a = t630;
    *(uint8_t*)0x7fff001fed69 = t631;
    *(uint64_t*)0x7fff001fed68 = v4292;

    // 0x140e229f0: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4305;

    // 0x140e229fe: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t632;
    *(uint8_t*)0x7fff001fedf6 = t633;
    *(uint8_t*)0x7fff001fedf5 = t634;
    *(uint8_t*)0x7fff001fedf4 = t635;
    *(uint8_t*)0x7fff001fedf3 = t636;
    *(uint8_t*)0x7fff001fedf2 = t637;
    *(uint8_t*)0x7fff001fedf1 = t638;
    *(uint64_t*)0x7fff001fedf0 = v4318;

    // 0x140e22a09: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4331;

    // 0x140e22a1b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t639;
    *(uint8_t*)0x7fff001fee26 = t640;
    *(uint8_t*)0x7fff001fee25 = t641;
    *(uint8_t*)0x7fff001fee24 = t642;
    *(uint8_t*)0x7fff001fee23 = t643;
    *(uint8_t*)0x7fff001fee22 = t644;
    *(uint8_t*)0x7fff001fee21 = t645;
    *(uint64_t*)0x7fff001fee20 = v4346;

    // 0x140e22a2d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t646;
    *(uint8_t*)0x7fff001fedb6 = t647;
    *(uint8_t*)0x7fff001fedb5 = t648;
    *(uint8_t*)0x7fff001fedb4 = t649;
    *(uint8_t*)0x7fff001fedb3 = t650;
    *(uint8_t*)0x7fff001fedb2 = t651;
    *(uint8_t*)0x7fff001fedb1 = t652;
    *(uint64_t*)0x7fff001fedb0 = v4361;

    // 0x140e22a3f: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t653;
    *(uint8_t*)0x7fff001fec9e = t654;
    *(uint8_t*)0x7fff001fec9d = t655;
    *(uint8_t*)0x7fff001fec9c = t656;
    *(uint8_t*)0x7fff001fec9b = t657;
    *(uint8_t*)0x7fff001fec9a = t658;
    *(uint8_t*)0x7fff001fec99 = t659;
    *(uint64_t*)0x7fff001fec98 = v4376;

    // 0x140e22a4d: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t660;
    *(uint8_t*)0x7fff001fec96 = t661;
    *(uint8_t*)0x7fff001fec95 = t662;
    *(uint8_t*)0x7fff001fec94 = t663;
    *(uint8_t*)0x7fff001fec93 = t664;
    *(uint8_t*)0x7fff001fec92 = t665;
    *(uint8_t*)0x7fff001fec91 = t666;
    *(uint64_t*)0x7fff001fec90 = v4389;

    // 0x140e22a58: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001fedcf = t667;
    *(uint8_t*)0x7fff001fedce = t668;
    *(uint8_t*)0x7fff001fedcd = t669;
    *(uint8_t*)0x7fff001fedcc = t670;
    *(uint8_t*)0x7fff001fedcb = t671;
    *(uint8_t*)0x7fff001fedca = t672;
    *(uint8_t*)0x7fff001fedc9 = t673;
    *(uint64_t*)0x7fff001fedc8 = v4374;

    // 0x140e22a62: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t674;

    // 0x140e22a66: and ecx, r13d
    *(bytes<0>*)<sym> = t675;

    // 0x140e22a72: cmp ecx, r8d
    *(bytes<0>*)<sym> = t676;

    // 0x140e22a79: add edi, esi
    *(bytes<0>*)<sym> = t677;

    // 0x140e22a81: lea r9d, [rdi + r8]
    *(bytes<0>*)<sym> = t678;

    // 0x140e22a8f: shl edx, 0xc
    *(bytes<0>*)<sym> = t679;

    // 0x140e22a96: or eax, edx
    *(bytes<0>*)<sym> = t680;

    // 0x140e22a98: and ebx, r13d
    *(bytes<0>*)<sym> = t681;

    // 0x140e22aa3: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t682;

    // 0x140e22aac: and edx, esi
    *(bytes<0>*)<sym> = t683;

    // 0x140e22ab0: cmp ebx, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x140e22abf: or esi, edx
    *(bytes<0>*)<sym> = t685;

    // 0x140e22ac1: add eax, esi
    *(bytes<0>*)<sym> = t686;

    // 0x140e22ac3: add eax, 0x736
    *(bytes<0>*)<sym> = t687;

    // 0x140e22ae0: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001fedcf = t688;
    *(uint8_t*)0x7fff001fedce = t689;
    *(uint8_t*)0x7fff001fedcd = t690;
    *(uint8_t*)0x7fff001fedcc = t691;
    *(uint8_t*)0x7fff001fedcb = t692;
    *(uint8_t*)0x7fff001fedca = t693;
    *(uint8_t*)0x7fff001fedc9 = t694;
    *(uint64_t*)0x7fff001fedc8 = v4604;

    // 0x140e22aed: cmp eax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e22b05: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e22b58: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4780;

    // 0x140e22b6c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4800;

    // 0x140e22b73: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fedcf = 0x89;
    *(uint8_t*)0x7fff001fedce = 0xd9;
    *(uint8_t*)0x7fff001fedcd = 0x52;
    *(uint8_t*)0x7fff001fedcc = 0x6e;
    *(uint8_t*)0x7fff001fedcb = 0x8c;
    *(uint8_t*)0x7fff001fedca = 0x48;
    *(uint8_t*)0x7fff001fedc9 = 0xde;
    *(uint64_t*)0x7fff001fedc8 = v4800;

    // 0x140e22b83: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x484b57fc582adeac;

    // 0x140e22b8c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4847;

    // 0x140e22bc3: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4903;

    // 0x140e22bd0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4925;

    // 0x140e22bee: or edx, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x140e22bf1: lea esi, [rcx + r12]
    *(bytes<0>*)<sym> = t695;

    // 0x140e22c06: and r14d, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x140e22c1c: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = t697;
    *(uint8_t*)0x7fff001feca6 = t698;
    *(uint8_t*)0x7fff001feca5 = t699;
    *(uint8_t*)0x7fff001feca4 = t700;
    *(uint8_t*)0x7fff001feca3 = t701;
    *(uint8_t*)0x7fff001feca2 = t702;
    *(uint8_t*)0x7fff001feca1 = t703;
    *(uint64_t*)0x7fff001feca0 = v4359;

    // 0x140e22c27: lea r15d, [rdx + r10]
    *(bytes<0>*)<sym> = t704;

    // 0x140e22c2b: or edx, r10d
    *(bytes<0>*)<sym> = t704;

    // 0x140e22c30: cmp r9d, r14d
    *(bytes<0>*)<sym> = t705;

    // 0x140e22c39: cmp esi, r14d
    *(bytes<0>*)<sym> = t705;

    // 0x140e22c40: add r15d, ebx
    *(bytes<0>*)<sym> = t706;

    // 0x140e22c46: sub r15d, edx
    *(bytes<0>*)<sym> = t707;

    // 0x140e22c49: sub r15d, r9d
    *(bytes<0>*)<sym> = t708;

    // 0x140e22c56: and r14d, r8d
    *(bytes<0>*)<sym> = t709;

    // 0x140e22c59: and r13d, r8d
    *(bytes<0>*)<sym> = t710;

    // 0x140e22c6a: cmp r11d, r14d
    *(bytes<0>*)<sym> = t711;

    // 0x140e22c71: add r10d, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x140e22c74: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t713;

    // 0x140e22c85: cmp r13d, r14d
    *(bytes<0>*)<sym> = t714;

    // 0x140e22c8c: add edx, r9d
    *(bytes<0>*)<sym> = t715;

    // 0x140e22c8f: neg edx
    *(bytes<0>*)<sym> = t716;

    // 0x140e22c91: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t717;

    // 0x140e22cab: movzx ecx, cl
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x140e22d37: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t720;
    *(uint8_t*)0x7fff001fee1e = t721;
    *(uint8_t*)0x7fff001fee1d = t722;
    *(uint8_t*)0x7fff001fee1c = t723;
    *(uint8_t*)0x7fff001fee1b = t724;
    *(uint8_t*)0x7fff001fee1a = t725;
    *(uint8_t*)0x7fff001fee19 = t726;
    *(uint64_t*)0x7fff001fee18 = v5329;

    // 0x140e22d5d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t727;
    *(uint8_t*)0x7fff001fedfe = t728;
    *(uint8_t*)0x7fff001fedfd = t729;
    *(uint8_t*)0x7fff001fedfc = t730;
    *(uint8_t*)0x7fff001fedfb = t731;
    *(uint8_t*)0x7fff001fedfa = t732;
    *(uint8_t*)0x7fff001fedf9 = t733;
    *(uint64_t*)0x7fff001fedf8 = v5383;

    // 0x140e22daf: cmp r11, rcx
    *(bytes<0>*)<sym> = t734;

    // 0x140e22dba: and ecx, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x140e22de1: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t736;
    *(uint8_t*)0x7fff001fee2e = t737;
    *(uint8_t*)0x7fff001fee2d = t738;
    *(uint8_t*)0x7fff001fee2c = t739;
    *(uint8_t*)0x7fff001fee2b = t740;
    *(uint8_t*)0x7fff001fee2a = t741;
    *(uint8_t*)0x7fff001fee29 = t742;
    *(uint64_t*)0x7fff001fee28 = v5639;

    // 0x140e22dfe: mov ebx, r10d
    *(bytes<0>*)<sym> = t743;

    // 0x140e22e01: and ebx, r8d
    *(bytes<0>*)<sym> = t744;

    // 0x140e22e04: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t745;

    // 0x140e22e08: and edi, r8d
    *(bytes<0>*)<sym> = t746;

    // 0x140e22e15: mov r10d, r9d
    *(bytes<0>*)<sym> = t747;

    // 0x140e22e18: and r10d, r8d
    *(bytes<0>*)<sym> = t748;

    // 0x140e22e1b: cmp edi, ebx
    *(bytes<0>*)<sym> = t749;

    // 0x140e22e1d: adc r9d, 0
    *(bytes<0>*)<sym> = t750;

    // 0x140e22e2b: and ebx, r8d
    *(bytes<0>*)<sym> = t751;

    // 0x140e22e35: cmp ebx, r10d
    *(bytes<0>*)<sym> = t752;

    // 0x140e22e3c: movzx r9d, r9b
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x140e22efc: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6062;

    // 0x140e22f0b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6079;

    // 0x140e22f20: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6094;

    // 0x140e22fdf: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t755;
    *(uint8_t*)0x7fff001fed16 = t756;
    *(uint8_t*)0x7fff001fed15 = t757;
    *(uint8_t*)0x7fff001fed14 = t758;
    *(uint8_t*)0x7fff001fed13 = t759;
    *(uint8_t*)0x7fff001fed12 = t760;
    *(uint8_t*)0x7fff001fed11 = t761;
    *(uint64_t*)0x7fff001fed10 = v6317;

    // 0x140e23062: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t762;
    *(uint8_t*)0x7fff001fed0e = t763;
    *(uint8_t*)0x7fff001fed0d = t764;
    *(uint8_t*)0x7fff001fed0c = t765;
    *(uint8_t*)0x7fff001fed0b = t766;
    *(uint8_t*)0x7fff001fed0a = t767;
    *(uint8_t*)0x7fff001fed09 = t768;
    *(uint64_t*)0x7fff001fed08 = v6494;

    // 0x140e23093: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v6251;

    // 0x140e230b1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v6582;

    // 0x140e230f0: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb2;
    *(uint8_t*)0x7fff001fecce = 0xbf;
    *(uint8_t*)0x7fff001feccd = 0xc0;
    *(uint8_t*)0x7fff001feccc = 0x2e;
    *(uint8_t*)0x7fff001feccb = 0x6a;
    *(uint8_t*)0x7fff001fecca = 0x50;
    *(uint8_t*)0x7fff001fecc9 = 0x9d;
    *(uint64_t*)0x7fff001fecc8 = v6655;

    // 0x140e231d1: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xf0;
    *(uint8_t*)0x7fff001fecb6 = 0x75;
    *(uint8_t*)0x7fff001fecb5 = 0xaa;
    *(uint8_t*)0x7fff001fecb4 = 0x89;
    *(uint8_t*)0x7fff001fecb3 = 0x29;
    *(uint8_t*)0x7fff001fecb2 = 0xb0;
    *(uint8_t*)0x7fff001fecb1 = 0xdb;
    *(uint64_t*)0x7fff001fecb0 = v6912;

    // 0x140e231ea: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x33;
    *(uint8_t*)0x7fff001fecde = 0xb7;
    *(uint8_t*)0x7fff001fecdd = 0xbb;
    *(uint8_t*)0x7fff001fecdc = 0x7c;
    *(uint8_t*)0x7fff001fecdb = 0xfb;
    *(uint8_t*)0x7fff001fecda = 0xfe;
    *(uint8_t*)0x7fff001fecd9 = 0x7f;
    *(uint64_t*)0x7fff001fecd8 = v6947;

    // 0x140e23232: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x3d;
    *(uint8_t*)0x7fff001fecee = 0xc4;
    *(uint8_t*)0x7fff001feced = 0x13;
    *(uint8_t*)0x7fff001fecec = 0x9a;
    *(uint8_t*)0x7fff001feceb = 0x5e;
    *(uint8_t*)0x7fff001fecea = 0x23;
    *(uint8_t*)0x7fff001fece9 = 0x37;
    *(uint64_t*)0x7fff001fece8 = v7034;

    // 0x140e23264: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7094;

    // 0x140e23273: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0xe2;
    *(uint8_t*)0x7fff001fecc6 = 0x1c;
    *(uint8_t*)0x7fff001fecc5 = 0x8b;
    *(uint8_t*)0x7fff001fecc4 = 0x28;
    *(uint8_t*)0x7fff001fecc3 = 0x2f;
    *(uint8_t*)0x7fff001fecc2 = 0xbc;
    *(uint8_t*)0x7fff001fecc1 = 0x4a;
    *(uint64_t*)0x7fff001fecc0 = v7123;

    // 0x140e2330a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t769;
    *(uint8_t*)0x7fff001fecf6 = t770;
    *(uint8_t*)0x7fff001fecf5 = t771;
    *(uint8_t*)0x7fff001fecf4 = t772;
    *(uint8_t*)0x7fff001fecf3 = t773;
    *(uint8_t*)0x7fff001fecf2 = t774;
    *(uint8_t*)0x7fff001fecf1 = t775;
    *(uint64_t*)0x7fff001fecf0 = v7292;

    // 0x140e23350: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t776;
    *(uint8_t*)0x7fff001fecfe = t777;
    *(uint8_t*)0x7fff001fecfd = t778;
    *(uint8_t*)0x7fff001fecfc = t779;
    *(uint8_t*)0x7fff001fecfb = t780;
    *(uint8_t*)0x7fff001fecfa = t781;
    *(uint8_t*)0x7fff001fecf9 = t782;
    *(uint64_t*)0x7fff001fecf8 = v7372;

    // 0x140e23396: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t783;
    *(uint8_t*)0x7fff001fed06 = t784;
    *(uint8_t*)0x7fff001fed05 = t785;
    *(uint8_t*)0x7fff001fed04 = t786;
    *(uint8_t*)0x7fff001fed03 = t787;
    *(uint8_t*)0x7fff001fed02 = t788;
    *(uint8_t*)0x7fff001fed01 = t789;
    *(uint64_t*)0x7fff001fed00 = v7452;

    // 0x140e233ba: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7493;

    // 0x140e233ff: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t790;
    *(uint8_t*)0x7fff001fecd6 = t791;
    *(uint8_t*)0x7fff001fecd5 = t792;
    *(uint8_t*)0x7fff001fecd4 = t793;
    *(uint8_t*)0x7fff001fecd3 = t794;
    *(uint8_t*)0x7fff001fecd2 = t795;
    *(uint8_t*)0x7fff001fecd1 = t796;
    *(uint64_t*)0x7fff001fecd0 = v7586;

    // 0x140e2344d: and eax, r12d
    *(bytes<0>*)<sym> = t797;

    // 0x140e23450: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t798;
    *(uint8_t*)0x7fff001fee1e = t799;
    *(uint8_t*)0x7fff001fee1d = t800;
    *(uint8_t*)0x7fff001fee1c = t801;
    *(uint8_t*)0x7fff001fee1b = t802;
    *(uint8_t*)0x7fff001fee1a = t803;
    *(uint8_t*)0x7fff001fee19 = t804;
    *(uint64_t*)0x7fff001fee18 = v7691;

    // 0x140e23477: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7744;

    // 0x140e234ee: and ecx, eax
    *(bytes<0>*)<sym> = t805;

    // 0x140e234f0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t806;
    *(uint8_t*)0x7fff001fee2e = t807;
    *(uint8_t*)0x7fff001fee2d = t808;
    *(uint8_t*)0x7fff001fee2c = t809;
    *(uint8_t*)0x7fff001fee2b = t810;
    *(uint8_t*)0x7fff001fee2a = t811;
    *(uint8_t*)0x7fff001fee29 = t812;
    *(uint64_t*)0x7fff001fee28 = v7892;

    // 0x140e23507: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd5a7568683f20223;

    // 0x140e2354c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x45df0de4a094d810;

    // 0x140e2358c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x17f59626055b3e8;

    // 0x140e2359f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8103;

    // 0x140e235d2: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x2;
    *(uint8_t*)0x7fff001fece6 = 0x25;
    *(uint8_t*)0x7fff001fece5 = 0xa8;
    *(uint8_t*)0x7fff001fece4 = 0xed;
    *(uint8_t*)0x7fff001fece3 = 0xed;
    *(uint8_t*)0x7fff001fece2 = 0x4d;
    *(uint8_t*)0x7fff001fece1 = 0x3e;
    *(uint64_t*)0x7fff001fece0 = v8174;

    // 0x140e2362c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t813;
    *(uint8_t*)0x7fff001fedbe = t814;
    *(uint8_t*)0x7fff001fedbd = t815;
    *(uint8_t*)0x7fff001fedbc = t816;
    *(uint8_t*)0x7fff001fedbb = t817;
    *(uint8_t*)0x7fff001fedba = t818;
    *(uint8_t*)0x7fff001fedb9 = t819;
    *(uint64_t*)0x7fff001fedb8 = v8310;

    // 0x140e236db: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t820;
    *(uint8_t*)0x7fff001fed96 = t821;
    *(uint8_t*)0x7fff001fed95 = t822;
    *(uint8_t*)0x7fff001fed94 = t823;
    *(uint8_t*)0x7fff001fed93 = t824;
    *(uint8_t*)0x7fff001fed92 = t825;
    *(uint8_t*)0x7fff001fed91 = t826;
    *(uint64_t*)0x7fff001fed90 = v8581;

    // 0x140e2372e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t827;
    *(uint8_t*)0x7fff001fed6e = t828;
    *(uint8_t*)0x7fff001fed6d = t829;
    *(uint8_t*)0x7fff001fed6c = t830;
    *(uint8_t*)0x7fff001fed6b = t831;
    *(uint8_t*)0x7fff001fed6a = t832;
    *(uint8_t*)0x7fff001fed69 = t833;
    *(uint64_t*)0x7fff001fed68 = v8708;

    // 0x140e2373e: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t834;
    *(uint8_t*)0x7fff001fed2e = t835;
    *(uint8_t*)0x7fff001fed2d = t836;
    *(uint8_t*)0x7fff001fed2c = t837;
    *(uint8_t*)0x7fff001fed2b = t838;
    *(uint8_t*)0x7fff001fed2a = t839;
    *(uint8_t*)0x7fff001fed29 = t840;
    *(uint64_t*)0x7fff001fed28 = v8633;

    // 0x140e2374c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t841;
    *(uint8_t*)0x7fff001fed26 = t842;
    *(uint8_t*)0x7fff001fed25 = t843;
    *(uint8_t*)0x7fff001fed24 = t844;
    *(uint8_t*)0x7fff001fed23 = t845;
    *(uint8_t*)0x7fff001fed22 = t846;
    *(uint8_t*)0x7fff001fed21 = t847;
    *(uint64_t*)0x7fff001fed20 = v8736;

    // 0x140e23756: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t848;
    *(uint8_t*)0x7fff001fed66 = t849;
    *(uint8_t*)0x7fff001fed65 = t850;
    *(uint8_t*)0x7fff001fed64 = t851;
    *(uint8_t*)0x7fff001fed63 = t852;
    *(uint8_t*)0x7fff001fed62 = t853;
    *(uint8_t*)0x7fff001fed61 = t854;
    *(uint64_t*)0x7fff001fed60 = v8771;

    // 0x140e23798: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t855;
    *(uint8_t*)0x7fff001fedf6 = t856;
    *(uint8_t*)0x7fff001fedf5 = t857;
    *(uint8_t*)0x7fff001fedf4 = t858;
    *(uint8_t*)0x7fff001fedf3 = t859;
    *(uint8_t*)0x7fff001fedf2 = t860;
    *(uint8_t*)0x7fff001fedf1 = t861;
    *(uint64_t*)0x7fff001fedf0 = v8869;

    // 0x140e237c1: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x140e237d9: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x140e237e8: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x140e237f0: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x140e23808: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9027;

    // 0x140e2382a: mov eax, r12d
    *(bytes<0>*)<sym> = t862;

    // 0x140e23830: lea r10d, [r15 + r12]
    *(bytes<0>*)<sym> = t862;

    // 0x140e23844: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t863;
    *(uint8_t*)0x7fff001fee26 = t864;
    *(uint8_t*)0x7fff001fee25 = t865;
    *(uint8_t*)0x7fff001fee24 = t866;
    *(uint8_t*)0x7fff001fee23 = t867;
    *(uint8_t*)0x7fff001fee22 = t868;
    *(uint8_t*)0x7fff001fee21 = t869;
    *(uint64_t*)0x7fff001fee20 = v9108;

    // 0x140e2384c: mov eax, r12d
    *(bytes<0>*)<sym> = t862;

    // 0x140e23854: and eax, esi
    *(bytes<0>*)<sym> = t870;

    // 0x140e23856: and r8d, esi
    *(bytes<0>*)<sym> = t871;

    // 0x140e23863: mov r15d, edx
    *(bytes<0>*)<sym> = t872;

    // 0x140e23866: and r15d, esi
    *(bytes<0>*)<sym> = t873;

    // 0x140e23870: lea r11d, [rdi + rdx]
    *(bytes<0>*)<sym> = t872;

    // 0x140e23874: or edx, edi
    *(bytes<0>*)<sym> = t872;

    // 0x140e23878: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e23882: cmp r10d, r8d
    *(bytes<0>*)<sym> = t874;

    // 0x140e238a1: mov qword ptr [rax + r8], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9237;

    // 0x140e238ae: sub r11d, r14d
    *(bytes<0>*)<sym> = t875;

    // 0x140e238c1: and r8d, r11d
    *(bytes<0>*)<sym> = t876;

    // 0x140e238c4: and eax, r11d
    *(bytes<0>*)<sym> = t877;

    // 0x140e238d5: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e238de: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e238ee: cmp eax, r8d
    *(bytes<0>*)<sym> = t878;

    // 0x140e238f4: add edx, r14d
    *(bytes<0>*)<sym> = t879;

    // 0x140e238f7: neg edx
    *(bytes<0>*)<sym> = t880;

    // 0x140e238f9: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t881;

    // 0x140e23917: movzx eax, dil
    *(bytes<0>*)<sym> = t882;
    *(bytes<0>*)<sym> = t883;

    // 0x140e23985: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t884;
    *(uint8_t*)0x7fff001fee26 = t885;
    *(uint8_t*)0x7fff001fee25 = t886;
    *(uint8_t*)0x7fff001fee24 = t887;
    *(uint8_t*)0x7fff001fee23 = t888;
    *(uint8_t*)0x7fff001fee22 = t889;
    *(uint8_t*)0x7fff001fee21 = t890;
    *(uint64_t*)0x7fff001fee20 = v9587;

    // 0x140e23a6d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9878;

    // 0x140e23a7e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9909;

    // 0x140e23ac5: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t891;
    *(uint8_t*)0x7fff001fed8e = t892;
    *(uint8_t*)0x7fff001fed8d = t893;
    *(uint8_t*)0x7fff001fed8c = t894;
    *(uint8_t*)0x7fff001fed8b = t895;
    *(uint8_t*)0x7fff001fed8a = t896;
    *(uint8_t*)0x7fff001fed89 = t897;
    *(uint64_t*)0x7fff001fed88 = v9973;

    // 0x140e23b28: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t898;
    *(uint8_t*)0x7fff001fedb6 = t899;
    *(uint8_t*)0x7fff001fedb5 = t900;
    *(uint8_t*)0x7fff001fedb4 = t901;
    *(uint8_t*)0x7fff001fedb3 = t902;
    *(uint8_t*)0x7fff001fedb2 = t903;
    *(uint8_t*)0x7fff001fedb1 = t904;
    *(uint64_t*)0x7fff001fedb0 = v10097;

    // 0x140e23c31: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t905;
    *(uint8_t*)0x7fff001fed7e = t906;
    *(uint8_t*)0x7fff001fed7d = t907;
    *(uint8_t*)0x7fff001fed7c = t908;
    *(uint8_t*)0x7fff001fed7b = t909;
    *(uint8_t*)0x7fff001fed7a = t910;
    *(uint8_t*)0x7fff001fed79 = t911;
    *(uint64_t*)0x7fff001fed78 = v10382;

    // 0x140e23c87: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xd9;
    *(uint8_t*)0x7fff001fedae = 0xb7;
    *(uint8_t*)0x7fff001fedad = 0xce;
    *(uint8_t*)0x7fff001fedac = 0x61;
    *(uint8_t*)0x7fff001fedab = 0x9c;
    *(uint8_t*)0x7fff001fedaa = 0xae;
    *(uint8_t*)0x7fff001feda9 = 0xe5;
    *(uint64_t*)0x7fff001feda8 = v10461;

    // 0x140e23cb0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t912;
    *(uint8_t*)0x7fff001fed76 = t913;
    *(uint8_t*)0x7fff001fed75 = t914;
    *(uint8_t*)0x7fff001fed74 = t915;
    *(uint8_t*)0x7fff001fed73 = t916;
    *(uint8_t*)0x7fff001fed72 = t917;
    *(uint8_t*)0x7fff001fed71 = t918;
    *(uint64_t*)0x7fff001fed70 = v10493;

    // 0x140e23cf5: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e23d0d: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e23d22: cmp r13, rdx
    *(bytes<0>*)<sym> = t919;

    // 0x140e23d31: add eax, r9d
    *(bytes<0>*)<sym> = t920;

    // 0x140e23d34: cmp r15, qword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t921;

    // 0x140e23d3b: adc eax, ebx
    *(bytes<0>*)<sym> = t922;

    // 0x140e23d3f: cmp r8, r15
    *(bytes<0>*)<sym> = t923;

    // 0x140e23d42: adc eax, esi
    *(bytes<0>*)<sym> = t924;

    // 0x140e23d44: add eax, 0x1a2947
    *(bytes<0>*)<sym> = t925;

    // 0x140e23dab: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e23dc3: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e23dd1: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t926;
    *(uint8_t*)0x7fff001fee46 = t927;
    *(uint8_t*)0x7fff001fee45 = t928;
    *(uint8_t*)0x7fff001fee44 = t929;
    *(uint8_t*)0x7fff001fee43 = t930;
    *(uint8_t*)0x7fff001fee42 = t931;
    *(uint8_t*)0x7fff001fee41 = t932;
    *(uint64_t*)0x7fff001fee40 = v10929;

    // 0x140e23ddb: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t933;
    *(uint8_t*)0x7fff001fee4e = t934;
    *(uint8_t*)0x7fff001fee4d = t935;
    *(uint8_t*)0x7fff001fee4c = t936;
    *(uint8_t*)0x7fff001fee4b = t937;
    *(uint8_t*)0x7fff001fee4a = t938;
    *(uint8_t*)0x7fff001fee49 = t939;
    *(uint64_t*)0x7fff001fee48 = v10942;

    // 0x140e23de6: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t940;
    *(uint8_t*)0x7fff001fee76 = t941;
    *(uint8_t*)0x7fff001fee75 = t942;
    *(uint8_t*)0x7fff001fee74 = t943;
    *(uint8_t*)0x7fff001fee73 = t944;
    *(uint8_t*)0x7fff001fee72 = t945;
    *(uint8_t*)0x7fff001fee71 = t946;
    *(uint64_t*)0x7fff001fee70 = v10955;

    // 0x140e23df1: mov qword ptr [rdi + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t947;
    *(uint8_t*)0x7fff001fee8e = t948;
    *(uint8_t*)0x7fff001fee8d = t949;
    *(uint8_t*)0x7fff001fee8c = t950;
    *(uint8_t*)0x7fff001fee8b = t951;
    *(uint8_t*)0x7fff001fee8a = t952;
    *(uint8_t*)0x7fff001fee89 = t953;
    *(uint64_t*)0x7fff001fee88 = v10968;

    // 0x140e23df9: mov qword ptr [rdi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t954;
    *(uint8_t*)0x7fff001feece = t955;
    *(uint8_t*)0x7fff001feecd = t956;
    *(uint8_t*)0x7fff001feecc = t957;
    *(uint8_t*)0x7fff001feecb = t958;
    *(uint8_t*)0x7fff001feeca = t959;
    *(uint8_t*)0x7fff001feec9 = t960;
    *(uint64_t*)0x7fff001feec8 = v10981;

    // 0x140e23e04: mov qword ptr [rdi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t961;
    *(uint8_t*)0x7fff001fef2e = t962;
    *(uint8_t*)0x7fff001fef2d = t963;
    *(uint8_t*)0x7fff001fef2c = t964;
    *(uint8_t*)0x7fff001fef2b = t965;
    *(uint8_t*)0x7fff001fef2a = t966;
    *(uint8_t*)0x7fff001fef29 = t967;
    *(uint64_t*)0x7fff001fef28 = v10994;

    // 0x140e23e12: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11007;

    // 0x140e23e20: mov qword ptr [rdi + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t968;
    *(uint8_t*)0x7fff001fef3e = t969;
    *(uint8_t*)0x7fff001fef3d = t970;
    *(uint8_t*)0x7fff001fef3c = t971;
    *(uint8_t*)0x7fff001fef3b = t972;
    *(uint8_t*)0x7fff001fef3a = t973;
    *(uint8_t*)0x7fff001fef39 = t974;
    *(uint64_t*)0x7fff001fef38 = v11020;

    // 0x140e23e2b: mov qword ptr [rdi + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t975;
    *(uint8_t*)0x7fff001fef46 = t976;
    *(uint8_t*)0x7fff001fef45 = t977;
    *(uint8_t*)0x7fff001fef44 = t978;
    *(uint8_t*)0x7fff001fef43 = t979;
    *(uint8_t*)0x7fff001fef42 = t980;
    *(uint8_t*)0x7fff001fef41 = t981;
    *(uint64_t*)0x7fff001fef40 = v11033;

    // 0x140e23e32: mov qword ptr [rdi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t982;
    *(uint8_t*)0x7fff001fef96 = t983;
    *(uint8_t*)0x7fff001fef95 = t984;
    *(uint8_t*)0x7fff001fef94 = t985;
    *(uint8_t*)0x7fff001fef93 = t986;
    *(uint8_t*)0x7fff001fef92 = t987;
    *(uint8_t*)0x7fff001fef91 = t988;
    *(uint64_t*)0x7fff001fef90 = v10244;

    // 0x140e23e40: mov qword ptr [rdi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t989;
    *(uint8_t*)0x7fff001fefb6 = t990;
    *(uint8_t*)0x7fff001fefb5 = t991;
    *(uint8_t*)0x7fff001fefb4 = t992;
    *(uint8_t*)0x7fff001fefb3 = t993;
    *(uint8_t*)0x7fff001fefb2 = t994;
    *(uint8_t*)0x7fff001fefb1 = t995;
    *(uint64_t*)0x7fff001fefb0 = v11057;

    // 0x140e23e4a: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e23e9b: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t996;
    *(uint8_t*)0x7fff001fefde = t997;
    *(uint8_t*)0x7fff001fefdd = t998;
    *(uint8_t*)0x7fff001fefdc = t999;
    *(uint8_t*)0x7fff001fefdb = t1000;
    *(uint8_t*)0x7fff001fefda = t1001;
    *(uint8_t*)0x7fff001fefd9 = t1002;
    *(uint64_t*)0x7fff001fefd8 = v11183;

    // 0x140e23f50: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x2f;
    *(uint8_t*)0x7fff001fee12 = 0xe6;
    *(uint8_t*)0x7fff001fee11 = 0xfb;
    *(uint64_t*)0x7fff001fee10 = v11381;

    // 0x140e23f9f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xa1;
    *(uint8_t*)0x7fff001fee0e = 0x10;
    *(uint8_t*)0x7fff001fee0d = 0xdc;
    *(uint8_t*)0x7fff001fee0c = 0x42;
    *(uint8_t*)0x7fff001fee0b = 0xe0;
    *(uint8_t*)0x7fff001fee0a = 0xdf;
    *(uint8_t*)0x7fff001fee09 = 0xd9;
    *(uint64_t*)0x7fff001fee08 = v11459;

    // 0x140e23fbb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x48;
    *(uint8_t*)0x7fff001fee26 = 0x87;
    *(uint8_t*)0x7fff001fee25 = 0x17;
    *(uint8_t*)0x7fff001fee24 = 0x6d;
    *(uint8_t*)0x7fff001fee23 = 0x12;
    *(uint8_t*)0x7fff001fee22 = 0xde;
    *(uint8_t*)0x7fff001fee21 = 0x8a;
    *(uint64_t*)0x7fff001fee20 = v11492;

    // 0x140e23fbf: mov edi, r11d
    *(bytes<0>*)<sym> = t1003;

    // 0x140e23fc2: sub edi, r14d
    *(bytes<0>*)<sym> = t1004;

    // 0x140e23fc5: sub edi, esi
    *(bytes<0>*)<sym> = t1005;

    // 0x140e23fcb: imul edi, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x140e23fd2: sub r11d, r10d
    *(bytes<0>*)<sym> = t1007;

    // 0x140e23fd5: sub r11d, r12d
    *(bytes<0>*)<sym> = t1008;

    // 0x140e23fd8: imul r11d, eax
    *(bytes<0>*)<sym> = t1009;

    // 0x140e23ffc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t1010;
    *(uint8_t*)0x7fff001fedf6 = t1011;
    *(uint8_t*)0x7fff001fedf5 = t1012;
    *(uint8_t*)0x7fff001fedf4 = t1013;
    *(uint8_t*)0x7fff001fedf3 = t1014;
    *(uint8_t*)0x7fff001fedf2 = t1015;
    *(uint8_t*)0x7fff001fedf1 = t1016;
    *(uint64_t*)0x7fff001fedf0 = v11599;

    // 0x140e24026: sub esi, r11d
    *(bytes<0>*)<sym> = t1017;

    // 0x140e24035: sub ecx, r11d
    *(bytes<0>*)<sym> = t1018;

    // 0x140e24038: sub ecx, esi
    *(bytes<0>*)<sym> = t1019;

    // 0x140e24045: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11727;

    // 0x140e24071: add r14d, edi
    *(bytes<0>*)<sym> = t1020;

    // 0x140e24074: sub eax, edi
    *(bytes<0>*)<sym> = t1021;

    // 0x140e24076: add eax, 0x2283ff9
    *(bytes<0>*)<sym> = t1022;

    // 0x140e2407e: add eax, r14d
    *(bytes<0>*)<sym> = t1023;

    // 0x140e24088: mov dword ptr [rdi + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t1024;
    *(uint8_t*)0x7fff001fefe2 = t1025;
    *(uint8_t*)0x7fff001fefe1 = t1026;
    *(uint32_t*)0x7fff001fefe0 = v11843;

    // 0x140e24092: add edx, r11d
    *(bytes<0>*)<sym> = t1027;

    // 0x140e24095: add edx, esi
    *(bytes<0>*)<sym> = t1028;

    // 0x140e24099: mov dword ptr [rdi + 0x1a4], ecx
    *(uint8_t*)0x7fff001fefe7 = t1029;
    *(uint8_t*)0x7fff001fefe6 = t1030;
    *(uint8_t*)0x7fff001fefe5 = t1031;
    *(uint8_t*)0x7fff001fefe4 = t1032;
    *(uint32_t*)0x7fff001fefe4 = v11872;

    // 0x140e240a2: mov dword ptr [rdi + 0x1a8], ebx
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1403a7586: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1403a758b;

    // 0x1403a7593: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7597;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1033;
    *(uint8_t*)0x7fff001feff6 = t1034;
    *(uint8_t*)0x7fff001feff5 = t1035;
    *(uint8_t*)0x7fff001feff4 = t1036;
    *(uint8_t*)0x7fff001feff3 = t1037;
    *(uint8_t*)0x7fff001feff2 = t1038;
    *(uint8_t*)0x7fff001feff1 = t1039;
    *(uint64_t*)0x7fff001feff0 = v12031;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1040;
    *(uint8_t*)0x7fff001fefee = t1041;
    *(uint8_t*)0x7fff001fefed = t1042;
    *(uint8_t*)0x7fff001fefec = t1043;
    *(uint8_t*)0x7fff001fefeb = t1044;
    *(uint8_t*)0x7fff001fefea = t1045;
    *(uint8_t*)0x7fff001fefe9 = t1046;
    *(uint64_t*)0x7fff001fefe8 = v12039;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1047;
    *(uint8_t*)0x7fff001fefe6 = t1048;
    *(uint8_t*)0x7fff001fefe5 = t1049;
    *(uint8_t*)0x7fff001fefe4 = t1050;
    *(uint8_t*)0x7fff001fefe3 = t1051;
    *(uint8_t*)0x7fff001fefe2 = t1052;
    *(uint8_t*)0x7fff001fefe1 = t1053;
    *(uint64_t*)0x7fff001fefe0 = v12071;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1054;
    *(uint8_t*)0x7fff001fefde = t1055;
    *(uint8_t*)0x7fff001fefdd = t1056;
    *(uint8_t*)0x7fff001fefdc = t1057;
    *(uint8_t*)0x7fff001fefdb = t1058;
    *(uint8_t*)0x7fff001fefda = t1059;
    *(uint8_t*)0x7fff001fefd9 = t1060;
    *(uint64_t*)0x7fff001fefd8 = v12069;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;
```
