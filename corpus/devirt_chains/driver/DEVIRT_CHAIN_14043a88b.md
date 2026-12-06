# Devirtualized pseudocode — chain driver_14043a88b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043a88b` |
| seed | `0xa71707adbf11ad65` |
| insns_emulated | `4000` |
| expected_insns | `3303` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x37f5e35d9a4d7a57` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1304 |
| raw mem_writes | 6455 |
| stmts after lifting | 2735 |
| constant-only writes before fold | 1348 |
| constant-only writes after fold  | 1348 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 800 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xc957f13401fad1f0
   rcx = 0x0
   rdx = 0x51c9018c56946669
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x37f5e35d9a4d7a59
```

## CSE common sub-expressions

```
    t1 = (v3508 - v3456)
    t2 = (v3510 + v3240)
    t3 = (v3531 - v3488)
    t4 = (v3510 + v3309)
    t5 = (v3556 - v3488)
    t6 = (v3564 - v3541)
    t7 = (v3488 + v3518)
    t8 = (v3580 + v3541)
    t9 = zext<?>(v4393)
   t10 = zext<?>(v4396)
   t11 = zext<?>(v4404)
   t12 = zext<?>(v4409)
   t13 = zext<?>(v4417)
   t14 = zext<?>(v4426)
   t15 = zext<?>(v4435)
   t16 = zext<?>(v4444)
   t17 = concat(0x0, ((v4461 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v4478) & ~(v4482)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4486)
   t20 = zext<?>(v4489)
   t21 = (v4498 << 0x1c)
   t22 = (v4500 | v4445)
   t23 = zext<?>(v4514)
   t24 = zext<?>(v4517)
   t25 = zext<?>(v4525)
   t26 = zext<?>(v4528)
   t27 = concat(0x7161df066c58e7, ((v4535 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v4461 == 1) ? 0x1 : 0x0) & ((v4535 == 1) ? 0x1 : 0x0)))
   t29 = concat(extract<63:8>(v4490), (((~(v4548) & ~(v4552)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4556)
   t31 = concat(extract<63:8>(v4557), ((v4563 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((((~(v4478) & ~(v4482)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, (((((~(v4478) & ~(v4482)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)) | (((~(v4548) & ~(v4552)) == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, ((((v4461 == 1) ? 0x1 : 0x0) & ((v4535 == 1) ? 0x1 : 0x0)) - (((((~(v4478) & ~(v4482)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)) | (((~(v4548) & ~(v4552)) == 1) ? 0x1 : 0x0))))
   t35 = zext<?>(v4590)
   t36 = (v4591 << 0x38)
   t37 = (v4507 & v4600)
   t38 = (v4602 | v4593)
   t39 = zext<?>(v4687)
   t40 = zext<?>(v4692)
   t41 = zext<?>(v4707)
   t42 = zext<?>(v4710)
   t43 = zext<?>(v4718)
   t44 = zext<?>(v4740)
   t45 = zext<?>(v4743)
   t46 = zext<?>(v4751)
   t47 = zext<?>(v4760)
   t48 = zext<?>(v4763)
   t49 = zext<?>(v4772)
   t50 = (v4780 >> 0x1c)
   t51 = zext<?>(v4789)
   t52 = zext<?>(v4803)
   t53 = (v4818 >> 0x1b)
   t54 = zext<?>(v4838)
   t55 = zext<?>(v4841)
   t56 = concat(0x0, ((v4858 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4883)
   t59 = zext<?>(v4888)
   t60 = zext<?>(v4893)
   t61 = zext<?>(v4902)
   t62 = (v4903 << 0x1c)
   t63 = (v4913 | v4773)
   t64 = zext<?>(v4929)
   t65 = zext<?>(v4937)
   t66 = (v4945 >> 0x38)
   t67 = (v4685 >> 0x37)
   t68 = zext<?>(v4983)
   t69 = concat(extract<63:8>(v4984), (extract<7:0>(v4965) & 0xaf))
   t70 = concat(extract<63:8>(v4884), ((v4998 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((v4858 == 1) ? 0x1 : 0x0) & ((v4998 == 1) ? 0x1 : 0x0)))
   t72 = concat(extract<63:8>(v4884), ((v5013 == 1) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v4884), (((v5013 == 1) ? 0x1 : 0x0) | (((v4858 == 1) ? 0x1 : 0x0) & ((v4998 == 1) ? 0x1 : 0x0))))
   t74 = concat(0xf1de5, (((~(v5030) & ~(v5034)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5051)
   t76 = zext<?>(v5060)
   t77 = concat(0xb4fc0e03abc911, ((v5074 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, ((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) & ((v5074 == 1) ? 0x1 : 0x0)))
   t79 = concat(0x0, (((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) & ((v5074 == 1) ? 0x1 : 0x0)) | (((~(v5030) & ~(v5034)) == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, ((((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) & ((v5074 == 1) ? 0x1 : 0x0)) | (((~(v5030) & ~(v5034)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4965) & 0xaf)))
   t81 = concat(extract<63:8>(v4884), ((((v5013 == 1) ? 0x1 : 0x0) | (((v4858 == 1) ? 0x1 : 0x0) & ((v4998 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4947)))
   t82 = concat(extract<63:8>(v4884), (((((v5013 == 1) ? 0x1 : 0x0) | (((v4858 == 1) ? 0x1 : 0x0) & ((v4998 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4947)) - ((((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) & ((v5074 == 1) ? 0x1 : 0x0)) | (((~(v5030) & ~(v5034)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4965) & 0xaf))))
   t83 = concat(extract<63:8>(v4884), ((((((v5013 == 1) ? 0x1 : 0x0) | (((v4858 == 1) ? 0x1 : 0x0) & ((v4998 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4947)) - ((((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) & ((v5074 == 1) ? 0x1 : 0x0)) | (((~(v5030) & ~(v5034)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4965) & 0xaf))) + 0x57))
   t84 = zext<?>(v5125)
   t85 = (v5126 << 0x38)
   t86 = (v4920 & v5135)
   t87 = (v5137 | v5128)
   t88 = (v6081 ^ v6077)
   t89 = (v6083 * v6077)
   t90 = (v6094 >> 0x3c)
   t91 = (v6103 >> 0x20)
   t92 = (v6105 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
   t93 = (v6112 ^ v6090)
   t94 = (v6130 ^ v6128)
   t95 = (v6132 * v6128)
   t96 = (v6143 >> 0x3c)
   t97 = (v6152 >> 0x20)
   t98 = (v6154 >> (zext<64>(extract<7:0>(v6145)) & 0x3f))
   t99 = (v6126 * v6077)
  t100 = (v6161 ^ v6139)
  t101 = (v6172 * v6128)
  t102 = (v6185 ^ v6183)
  t103 = (v6189 * v6183)
  t104 = (v6200 >> 0x3c)
  t105 = (v6209 >> 0x20)
  t106 = (v6211 >> (zext<64>(extract<7:0>(v6202)) & 0x3f))
  t107 = (v6218 ^ v6196)
  t108 = (v6225 * v6183)
  t109 = (v6232 ^ v6179)
  t110 = (v6243 ^ v6236)
  t111 = (v6254 ^ v6252)
  t112 = (v6256 * v6252)
  t113 = (v6267 >> 0x3c)
  t114 = (v6276 >> 0x20)
  t115 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t116 = (v6285 ^ v6263)
  t117 = (v6292 * v6252)
  t118 = (v6299 ^ v6179)
  t119 = (v6310 ^ v6303)
  t120 = (v6168 ^ v6179)
  t121 = (v6352 + v6334)
  t122 = (v6312 | v6245)
  t123 = concat(0x0, ((v6374 == 1) ? 0x1 : 0x0))
  t124 = (v6380 ^ v6378)
  t125 = (v6382 * v6378)
  t126 = (v6393 >> 0x3c)
  t127 = (v6402 >> 0x20)
  t128 = (v6404 >> (zext<64>(extract<7:0>(v6395)) & 0x3f))
  t129 = (v6411 ^ v6389)
  t130 = (v6418 * v6378)
  t131 = (v6425 ^ v6179)
  t132 = concat(0x0, ((v6444 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6450)
  t134 = (v6354 * v6458)
  t135 = (v6544 - v6540)
  t136 = (v6565 + v6546)
  t137 = (v6540 + v6635)
  t138 = (v6628 - v6639)
  t139 = (v6655 + v6647)
  t140 = (v6680 - v6639)
  t141 = (v6682 - v6665)
  t142 = (v6795 - v6639)
  t143 = (v6797 - v6665)
  t144 = (v6861 + v6813)
  t145 = (v7246 - v6639)
  t146 = (v7248 - v6665)
  t147 = (v7280 + v7272)
  t148 = (v7290 + v3352)
  t149 = (v7292 + v6635)
  t150 = (v7300 + v6665)
  t151 = (v7376 + v7384)
  t152 = (v7386 * v6451)
  t153 = (v7392 * v7384)
  t154 = (v7394 - v7364)
  t155 = (v7398 - v7388)
  t156 = (v7406 + v7372)
  t157 = zext<?>(v7430)
  t158 = zext<?>(v7433)
  t159 = zext<?>(v7441)
  t160 = zext<?>(v7450)
  t161 = zext<?>(v7455)
  t162 = zext<?>(v7463)
  t163 = zext<?>(v7472)
  t164 = zext<?>(v7475)
  t165 = zext<?>(v7484)
  t166 = zext<?>(v7494)
  t167 = concat(0x0, (((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7529)
  t169 = zext<?>(v7542)
  t170 = zext<?>(v7551)
  t171 = (v7552 << 0x1c)
  t172 = (v7485 | v7562)
  t173 = zext<?>(v7576)
  t174 = zext<?>(v7584)
  t175 = concat(extract<63:8>(v7592), (extract<7:0>(v7592) & 0x55))
  t176 = concat(extract<63:8>(v7577), (((~(v7603) & ~(v7607)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7611)
  t178 = zext<?>(v7620)
  t179 = concat(extract<63:8>(v7562), ((v7634 == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, ((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0)))
  t181 = concat(0x0, (((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0)) | (((~(v7603) & ~(v7607)) == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0)) | (((~(v7603) & ~(v7607)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7592) & 0x55)))
  t183 = concat(extract<63:8>(v7668), (extract<7:0>(v7668) + zext<?>(v7662)))
  t184 = concat(extract<63:8>(v7668), ((extract<7:0>(v7668) + zext<?>(v7662)) - ((((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0)) | (((~(v7603) & ~(v7607)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7592) & 0x55))))
  t185 = (v7569 & v7686)
  t186 = concat(extract<63:8>(v7668), (((extract<7:0>(v7668) + zext<?>(v7662)) - ((((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0)) | (((~(v7603) & ~(v7607)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7592) & 0x55))) + 0xaa))
  t187 = zext<?>(v7704)
  t188 = (v7705 << 0x38)
  t189 = (v7688 + v7707)
  t190 = (v7722 * v3365)
  t191 = (v7376 - v7388)
  t192 = (v7388 + v7364)
  t193 = (v7714 + v7728)
  t194 = (v7744 - v7424)
  t195 = (v7724 + v7728)
  t196 = (v7770 - v7424)
  t197 = (v7414 - v7424)
  t198 = (v7760 - v7424)
  t199 = (v7736 + v7424)
  t200 = (v7778 - v7812)
  t201 = (v7786 - v7812)
  t202 = (v7794 - v7812)
  t203 = (v7802 + v7812)
  t204 = (v7900 + v7892)
  t205 = (v7933 >> 0x11)
  t206 = (v7965 * v7967)
  t207 = (v7967 - v7935)
  t208 = (v7981 * v6451)
  t209 = (v7935 + v7983)
  t210 = (v7969 - v7987)
  t211 = (v7983 + v8007)
  t212 = (v7973 - v8011)
  t213 = (v7995 - v8007)
  t214 = (v8033 - v8029)
  t215 = (v8049 - v7987)
  t216 = (v8051 - v8029)
  t217 = (v8059 - v8007)
  t218 = (v8019 - v8081)
  t219 = (v8007 + v7987)
  t220 = (v8097 + v8029)
  t221 = (v8172 * v7428)
  t222 = concat(extract<63:8>(v8182), 0x0)
  t223 = (v8320 - v8318)
  t224 = (v8322 - v8311)
  t225 = (v8340 + v8338)
  t226 = (v8212 | v8392)
  t227 = (v8401 | v8003)
  t228 = (v8342 * v8408)
  t229 = (v8375 + v8415)
  t230 = -(v8442)
  t231 = (v8444 * v8408)
  t232 = (v8452 + v8442)
  t233 = (v8802 & 0xffffffffffffff00)
  t234 = (v8826 | v8804)
  t235 = (v8835 + v8843)
  t236 = (v8828 * v8648)
  t237 = (v8863 * v8800)
  t238 = (v8911 - v8937)
  t239 = (v8919 - v8937)
  t240 = (v8927 - v8937)
  t241 = (v9076 * v9078)
  t242 = (v9092 * v8392)
  t243 = (v9080 - v9098)
  t244 = (v9094 + v9116)
  t245 = (v9084 - v9120)
  t246 = (v9140 & v9136)
  t247 = (v9142 + v9142)
  t248 = (v9138 + v9136)
  t249 = (v9157 - v9149)
  t250 = (v9159 & v9169)
  t251 = (v9161 & v9169)
  t252 = (v9191 >> 0x28)
  t253 = (v9138 >> 0x27)
  t254 = zext<?>(v9207)
  t255 = concat(0x0, (((~(v9224) & ~(v9228)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v9232)
  t257 = (0x3994b + (v9248 + v9250))
  t258 = zext<?>(v9378)
  t259 = zext<?>(v9387)
  t260 = zext<?>(v9396)
  t261 = (v9397 << 0x28)
  t262 = (v9178 - v9098)
  t263 = (v9412 + v9405)
  t264 = (v9106 - v9116)
  t265 = (v9428 - v9187)
  t266 = (v9420 - v9187)
  t267 = (v9444 - v9116)
  t268 = (v9128 - v9187)
  t269 = (v9116 + v9098)
  t270 = (v9482 + v9187)
  t271 = (v9563 - v9561)
  t272 = (v9573 + v9565)
  t273 = (v9561 + v9585)
  t274 = (v9591 - v9589)
  t275 = (v9601 + v9593)
  t276 = (v9611 - v9589)
  t277 = (v9633 + v9625)
  t278 = (v9561 + v3352)
  t279 = (v9643 + v9585)
  t280 = (v9667 + v9659)
  t281 = (v9248 * v9700)
  t282 = (v9706 * v9700)
  t283 = (v9708 + v9712)
  t284 = (v9708 - v9716)
  t285 = (v9728 + v9720)
  t286 = (v9720 - v9738)
  t287 = (v9750 + v9742)
  t288 = (v9712 + v9764)
  t289 = (v9792 + v9784)
  t290 = (v9702 + v3430)
  t291 = (v9806 + v9716)
  t292 = (v9814 + v9738)
  t293 = (v9854 + v9846)
  t294 = (v9856 + v9252)
  t295 = (v10024 * v10022)
  t296 = (v10030 >> 0x20)
  t297 = (v10039 >> 0x3c)
  t298 = (v10032 >> (zext<64>(extract<7:0>(v10041)) & 0x3f))
  t299 = (v10048 ^ v10026)
  t300 = (v10055 * v10022)
  t301 = (v10062 ^ v10020)
  t302 = (v10073 * v10066)
  t303 = (v10079 ^ v10020)
  t304 = (v10081 ^ v10075)
  t305 = zext<?>(v10095)
  t306 = zext<?>(v10100)
  t307 = (v10108 * v10066)
  t308 = (v10114 - v10110)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2056)
  t338 = extract<55:48>(v2056)
  t339 = extract<47:40>(v2056)
  t340 = extract<39:32>(v2056)
  t341 = extract<31:24>(v2056)
  t342 = extract<23:16>(v2056)
  t343 = extract<15:8>(v2056)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2055)
  t359 = extract<55:48>(v2055)
  t360 = extract<47:40>(v2055)
  t361 = extract<39:32>(v2055)
  t362 = extract<31:24>(v2055)
  t363 = extract<23:16>(v2055)
  t364 = extract<15:8>(v2055)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v2403)
  t373 = extract<55:48>(v2403)
  t374 = extract<47:40>(v2403)
  t375 = extract<39:32>(v2403)
  t376 = extract<31:24>(v2403)
  t377 = extract<23:16>(v2403)
  t378 = extract<15:8>(v2403)
  t379 = extract<63:56>(v2059)
  t380 = extract<55:48>(v2059)
  t381 = extract<47:40>(v2059)
  t382 = extract<39:32>(v2059)
  t383 = extract<31:24>(v2059)
  t384 = extract<23:16>(v2059)
  t385 = extract<15:8>(v2059)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v3365)
  t394 = extract<55:48>(v3365)
  t395 = extract<47:40>(v3365)
  t396 = extract<39:32>(v3365)
  t397 = extract<31:24>(v3365)
  t398 = extract<23:16>(v3365)
  t399 = extract<15:8>(v3365)
  t400 = extract<63:56>(v3378)
  t401 = extract<55:48>(v3378)
  t402 = extract<47:40>(v3378)
  t403 = extract<39:32>(v3378)
  t404 = extract<31:24>(v3378)
  t405 = extract<23:16>(v3378)
  t406 = extract<15:8>(v3378)
  t407 = extract<63:56>(v3391)
  t408 = extract<55:48>(v3391)
  t409 = extract<47:40>(v3391)
  t410 = extract<39:32>(v3391)
  t411 = extract<31:24>(v3391)
  t412 = extract<23:16>(v3391)
  t413 = extract<15:8>(v3391)
  t414 = extract<63:56>(v3404)
  t415 = extract<55:48>(v3404)
  t416 = extract<47:40>(v3404)
  t417 = extract<39:32>(v3404)
  t418 = extract<31:24>(v3404)
  t419 = extract<23:16>(v3404)
  t420 = extract<15:8>(v3404)
  t421 = extract<63:56>(v3443)
  t422 = extract<55:48>(v3443)
  t423 = extract<47:40>(v3443)
  t424 = extract<39:32>(v3443)
  t425 = extract<31:24>(v3443)
  t426 = extract<23:16>(v3443)
  t427 = extract<15:8>(v3443)
  t428 = extract<63:56>(v3458)
  t429 = extract<55:48>(v3458)
  t430 = extract<47:40>(v3458)
  t431 = extract<39:32>(v3458)
  t432 = extract<31:24>(v3458)
  t433 = extract<23:16>(v3458)
  t434 = extract<15:8>(v3458)
  t435 = extract<63:56>(v3471)
  t436 = extract<55:48>(v3471)
  t437 = extract<47:40>(v3471)
  t438 = extract<39:32>(v3471)
  t439 = extract<31:24>(v3471)
  t440 = extract<23:16>(v3471)
  t441 = extract<15:8>(v3471)
  t442 = extract<63:56>(v3456)
  t443 = extract<55:48>(v3456)
  t444 = extract<47:40>(v3456)
  t445 = extract<39:32>(v3456)
  t446 = extract<31:24>(v3456)
  t447 = extract<23:16>(v3456)
  t448 = extract<15:8>(v3456)
  t449 = extract<31:0>(v4391)
  t450 = (v4393 | 0x1ffff)
  t451 = extract<31:0>((v4391 + v4389))
  t452 = (v4404 & 0xfffffff)
  t453 = -(v4396)
  t454 = (v4417 + extract<31:0>(v4391))
  t455 = (v4426 + 0x1ffff)
  t456 = (v4435 & 0xfffffff)
  t457 = (v4409 - 0x1ffff)
  t458 = (v4444 - v4409)
  t459 = extract<31:0>(v4467)
  t460 = (v4486 - extract<31:0>(v4484))
  t461 = (v4514 >> 0x1c)
  t462 = (v4525 + v4517)
  t463 = (v4489 - v4528)
  t464 = (v4517 + extract<31:0>(v4484))
  t465 = ((((v4461 == 1) ? 0x1 : 0x0) & ((v4535 == 1) ? 0x1 : 0x0)) - (((((~(v4478) & ~(v4482)) == 1) ? 0x1 : 0x0) & ((v4563 == 1) ? 0x1 : 0x0)) | (((~(v4548) & ~(v4552)) == 1) ? 0x1 : 0x0)))
  t466 = zext<?>(v4589)
  t467 = extract<31:0>(v4685)
  t468 = (v4687 & 0xfffffff)
  t469 = extract<31:24>(v4692)
  t470 = extract<23:16>(v4692)
  t471 = extract<15:8>(v4692)
  t472 = extract<7:0>(v4692)
  t473 = (v4707 & 0x2125ddd)
  t474 = (v4710 + v4710)
  t475 = extract<31:0>((v4685 + v4727))
  t476 = (v4740 & 0xfffffff)
  t477 = -(v4718)
  t478 = extract<31:0>((v4685 + v4752))
  t479 = (v4760 + 0xa125ddd)
  t480 = (v4763 & 0xfffffff)
  t481 = extract<31:0>(v4782)
  t482 = extract<63:56>(v4782)
  t483 = extract<55:48>(v4782)
  t484 = extract<47:40>(v4782)
  t485 = extract<39:32>(v4782)
  t486 = extract<31:24>(v4782)
  t487 = extract<23:16>(v4782)
  t488 = extract<15:8>(v4782)
  t489 = (v4789 & 0xfffffff)
  t490 = extract<31:24>(v4803)
  t491 = extract<23:16>(v4803)
  t492 = extract<15:8>(v4803)
  t493 = extract<7:0>(v4803)
  t494 = extract<63:56>(v4820)
  t495 = extract<55:48>(v4820)
  t496 = extract<47:40>(v4820)
  t497 = extract<39:32>(v4820)
  t498 = extract<31:24>(v4820)
  t499 = extract<23:16>(v4820)
  t500 = extract<15:8>(v4820)
  t501 = extract<31:0>(v4820)
  t502 = (v4838 & 0xe3bca65)
  t503 = (v4743 - 0xa125ddd)
  t504 = (v4772 - v4743)
  t505 = extract<31:0>((v4864 + v4782))
  t506 = extract<31:0>((v4884 + v4886))
  t507 = (v4888 - v4841)
  t508 = (v4893 - extract<31:0>(v4881))
  t509 = (v4888 & 0xfffffff)
  t510 = (v4902 & 0xfffffff)
  t511 = extract<63:56>(v4947)
  t512 = extract<55:48>(v4947)
  t513 = extract<47:40>(v4947)
  t514 = extract<39:32>(v4947)
  t515 = extract<31:24>(v4947)
  t516 = extract<23:16>(v4947)
  t517 = extract<15:8>(v4947)
  t518 = extract<63:56>(v4965)
  t519 = extract<55:48>(v4965)
  t520 = extract<47:40>(v4965)
  t521 = extract<39:32>(v4965)
  t522 = extract<31:24>(v4965)
  t523 = extract<23:16>(v4965)
  t524 = extract<15:8>(v4965)
  t525 = extract<31:0>(v4965)
  t526 = (v4883 & 0xfffffff)
  t527 = (v4929 - 0xf1de532)
  t528 = (v4937 - v4929)
  t529 = extract<63:56>(v4609)
  t530 = extract<55:48>(v4609)
  t531 = extract<47:40>(v4609)
  t532 = extract<39:32>(v4609)
  t533 = extract<31:24>(v4609)
  t534 = extract<23:16>(v4609)
  t535 = extract<15:8>(v4609)
  t536 = (v4841 + extract<31:0>(v4881))
  t537 = -(v5051)
  t538 = (v5060 & 0xfffffff)
  t539 = ((((((v5013 == 1) ? 0x1 : 0x0) | (((v4858 == 1) ? 0x1 : 0x0) & ((v4998 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4947)) - ((((((~(v4875) & ~(v4879)) == 1) ? 0x1 : 0x0) & ((v5074 == 1) ? 0x1 : 0x0)) | (((~(v5030) & ~(v5034)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4965) & 0xaf))) + 0x57)
  t540 = zext<?>(v5124)
  t541 = extract<63:56>(v5144)
  t542 = extract<55:48>(v5144)
  t543 = extract<47:40>(v5144)
  t544 = extract<39:32>(v5144)
  t545 = extract<31:24>(v5144)
  t546 = extract<23:16>(v5144)
  t547 = extract<15:8>(v5144)
  t548 = extract<63:56>(v5151)
  t549 = extract<55:48>(v5151)
  t550 = extract<47:40>(v5151)
  t551 = extract<39:32>(v5151)
  t552 = extract<31:24>(v5151)
  t553 = extract<23:16>(v5151)
  t554 = extract<15:8>(v5151)
  t555 = extract<63:56>(v6334)
  t556 = extract<55:48>(v6334)
  t557 = extract<47:40>(v6334)
  t558 = extract<39:32>(v6334)
  t559 = extract<31:24>(v6334)
  t560 = extract<23:16>(v6334)
  t561 = extract<15:8>(v6334)
  t562 = (v6429 - v6436)
  t563 = (extract<31:0>(v6448) & extract<31:0>(v6376))
  t564 = extract<63:56>(v6451)
  t565 = extract<55:48>(v6451)
  t566 = extract<47:40>(v6451)
  t567 = extract<39:32>(v6451)
  t568 = extract<31:24>(v6450)
  t569 = extract<23:16>(v6450)
  t570 = extract<15:8>(v6450)
  t571 = extract<63:56>(v6540)
  t572 = extract<55:48>(v6540)
  t573 = extract<47:40>(v6540)
  t574 = extract<39:32>(v6540)
  t575 = extract<31:24>(v6540)
  t576 = extract<23:16>(v6540)
  t577 = extract<15:8>(v6540)
  t578 = extract<63:56>(v6639)
  t579 = extract<55:48>(v6639)
  t580 = extract<47:40>(v6639)
  t581 = extract<39:32>(v6639)
  t582 = extract<31:24>(v6639)
  t583 = extract<23:16>(v6639)
  t584 = extract<15:8>(v6639)
  t585 = extract<63:56>(v7336)
  t586 = extract<55:48>(v7336)
  t587 = extract<47:40>(v7336)
  t588 = extract<39:32>(v7336)
  t589 = extract<31:24>(v7336)
  t590 = extract<23:16>(v7336)
  t591 = extract<15:8>(v7336)
  t592 = extract<31:0>(v7428)
  t593 = (v7430 & 0x45cb34a)
  t594 = (v7433 + v7433)
  t595 = extract<31:0>((0xc5cb34a + v7428))
  t596 = (v7450 & 0xfffffff)
  t597 = -(v7441)
  t598 = extract<31:0>((v7428 + v7464))
  t599 = (v7472 + 0xc5cb34a)
  t600 = (v7475 & 0xfffffff)
  t601 = (extract<31:0>(v7492) & 0xd9248f3)
  t602 = (v7484 - v7455)
  t603 = (v7455 - v4692)
  t604 = ((extract<31:0>(v7527) + 0xec92479) + zext<?>(v7521))
  t605 = (v7529 - v7494)
  t606 = (v7542 - extract<31:0>(v7517))
  t607 = (v7551 & 0xfffffff)
  t608 = (v7529 & 0xfffffff)
  t609 = (v7576 - v7584)
  t610 = (v7494 + extract<31:0>(v7517))
  t611 = -(v7611)
  t612 = (v7620 & 0xfffffff)
  t613 = (v7584 - v4803)
  t614 = (((extract<7:0>(v7668) + zext<?>(v7662)) - ((((((~(v7511) & ~(v7515)) == 1) ? 0x1 : 0x0) & ((v7634 == 1) ? 0x1 : 0x0)) | (((~(v7603) & ~(v7607)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7592) & 0x55))) + 0xaa)
  t615 = zext<?>(v7703)
  t616 = extract<63:56>(v7946)
  t617 = extract<55:48>(v7946)
  t618 = extract<47:40>(v7946)
  t619 = extract<39:32>(v7946)
  t620 = extract<31:24>(v7946)
  t621 = extract<23:16>(v7946)
  t622 = extract<15:8>(v7946)
  t623 = extract<63:56>(v8182)
  t624 = extract<55:48>(v8182)
  t625 = extract<47:40>(v8182)
  t626 = extract<39:32>(v8182)
  t627 = extract<31:24>(v8182)
  t628 = extract<23:16>(v8182)
  t629 = extract<15:8>(v8182)
  t630 = extract<63:56>(v8419)
  t631 = extract<55:48>(v8419)
  t632 = extract<47:40>(v8419)
  t633 = extract<39:32>(v8419)
  t634 = extract<31:24>(v8419)
  t635 = extract<23:16>(v8419)
  t636 = extract<15:8>(v8419)
  t637 = extract<63:56>(v8456)
  t638 = extract<55:48>(v8456)
  t639 = extract<47:40>(v8456)
  t640 = extract<39:32>(v8456)
  t641 = extract<31:24>(v8456)
  t642 = extract<23:16>(v8456)
  t643 = extract<15:8>(v8456)
  t644 = extract<63:56>(v9033)
  t645 = extract<55:48>(v9033)
  t646 = extract<47:40>(v9033)
  t647 = extract<39:32>(v9033)
  t648 = extract<31:24>(v9033)
  t649 = extract<23:16>(v9033)
  t650 = extract<15:8>(v9033)
  t651 = (extract<31:0>(v9200) & 0xee2c5e)
  t652 = (v9178 - v9171)
  t653 = (extract<31:0>(v9230) | v9207)
  t654 = (v9171 - v9136)
  t655 = extract<63:56>(v9252)
  t656 = extract<55:48>(v9252)
  t657 = extract<47:40>(v9252)
  t658 = extract<39:32>(v9252)
  t659 = extract<31:24>(v9252)
  t660 = extract<23:16>(v9252)
  t661 = extract<15:8>(v9252)
  t662 = extract<63:56>(v9278)
  t663 = extract<55:48>(v9278)
  t664 = extract<47:40>(v9278)
  t665 = extract<39:32>(v9278)
  t666 = extract<31:24>(v9278)
  t667 = extract<23:16>(v9278)
  t668 = extract<15:8>(v9278)
  t669 = extract<63:56>(v8155)
  t670 = extract<55:48>(v8155)
  t671 = extract<47:40>(v8155)
  t672 = extract<39:32>(v8155)
  t673 = extract<31:24>(v8155)
  t674 = extract<23:16>(v8155)
  t675 = extract<15:8>(v8155)
  t676 = extract<63:56>(v9302)
  t677 = extract<55:48>(v9302)
  t678 = extract<47:40>(v9302)
  t679 = extract<39:32>(v9302)
  t680 = extract<31:24>(v9302)
  t681 = extract<23:16>(v9302)
  t682 = extract<15:8>(v9302)
  t683 = extract<63:56>(v9328)
  t684 = extract<55:48>(v9328)
  t685 = extract<47:40>(v9328)
  t686 = extract<39:32>(v9328)
  t687 = extract<31:24>(v9328)
  t688 = extract<23:16>(v9328)
  t689 = extract<15:8>(v9328)
  t690 = extract<63:56>(v9341)
  t691 = extract<55:48>(v9341)
  t692 = extract<47:40>(v9341)
  t693 = extract<39:32>(v9341)
  t694 = extract<31:24>(v9341)
  t695 = extract<23:16>(v9341)
  t696 = extract<15:8>(v9341)
  t697 = extract<63:56>(v9354)
  t698 = extract<55:48>(v9354)
  t699 = extract<47:40>(v9354)
  t700 = extract<39:32>(v9354)
  t701 = extract<31:24>(v9354)
  t702 = extract<23:16>(v9354)
  t703 = extract<15:8>(v9354)
  t704 = extract<63:56>(v9025)
  t705 = extract<55:48>(v9025)
  t706 = extract<47:40>(v9025)
  t707 = extract<39:32>(v9025)
  t708 = extract<31:24>(v9025)
  t709 = extract<23:16>(v9025)
  t710 = extract<15:8>(v9025)
  t711 = (extract<31:0>(v9193) + zext<?>(v9242))
  t712 = (v9378 - v9232)
  t713 = (v9387 + 0xfff7162f)
  t714 = extract<63:56>(v9542)
  t715 = extract<55:48>(v9542)
  t716 = extract<47:40>(v9542)
  t717 = extract<39:32>(v9542)
  t718 = extract<31:24>(v9542)
  t719 = extract<23:16>(v9542)
  t720 = extract<15:8>(v9542)
  t721 = extract<63:56>(v9681)
  t722 = extract<55:48>(v9681)
  t723 = extract<47:40>(v9681)
  t724 = extract<39:32>(v9681)
  t725 = extract<31:24>(v9681)
  t726 = extract<23:16>(v9681)
  t727 = extract<15:8>(v9681)
  t728 = extract<63:56>(v9918)
  t729 = extract<55:48>(v9918)
  t730 = extract<47:40>(v9918)
  t731 = extract<39:32>(v9918)
  t732 = extract<31:24>(v9918)
  t733 = extract<23:16>(v9918)
  t734 = extract<15:8>(v9918)
  t735 = extract<63:56>(v9950)
  t736 = extract<55:48>(v9950)
  t737 = extract<47:40>(v9950)
  t738 = extract<39:32>(v9950)
  t739 = extract<31:24>(v9950)
  t740 = extract<23:16>(v9950)
  t741 = extract<15:8>(v9950)
  t742 = extract<63:56>(v9948)
  t743 = extract<55:48>(v9948)
  t744 = extract<47:40>(v9948)
  t745 = extract<39:32>(v9948)
  t746 = extract<31:24>(v9948)
  t747 = extract<23:16>(v9948)
  t748 = extract<15:8>(v9948)
  t749 = (extract<31:0>(v10066) * 0x1bc8fa45)
  t750 = (v10095 ^ 0x55648713)
  t751 = extract<7:0>(v10110)
  t752 = (0x2 * extract<7:0>(v10110))
  t753 = (0x3 * extract<7:0>(v10110))
  t754 = (0x4 * extract<7:0>(v10110))
  t755 = (0x5 * extract<7:0>(v10110))
  t756 = (0x6 * extract<7:0>(v10110))
  t757 = (0x7 * extract<7:0>(v10110))
  t758 = (0x8 * extract<7:0>(v10110))
  t759 = (0x9 * extract<7:0>(v10110))
  t760 = (0xa * extract<7:0>(v10110))
  t761 = (0xb * extract<7:0>(v10110))
  t762 = (0xc * extract<7:0>(v10110))
  t763 = (0xd * extract<7:0>(v10110))
  t764 = (0xe * extract<7:0>(v10110))
  t765 = (0xf * extract<7:0>(v10110))
  t766 = (0x10 * extract<7:0>(v10110))
  t767 = (0x11 * extract<7:0>(v10110))
  t768 = (0x12 * extract<7:0>(v10110))
  t769 = (0x13 * extract<7:0>(v10110))
  t770 = (0x14 * extract<7:0>(v10110))
  t771 = (0x15 * extract<7:0>(v10110))
  t772 = (0x16 * extract<7:0>(v10110))
  t773 = (0x17 * extract<7:0>(v10110))
  t774 = (0x18 * extract<7:0>(v10110))
  t775 = (0x19 * extract<7:0>(v10110))
  t776 = (0x1a * extract<7:0>(v10110))
  t777 = (0x1b * extract<7:0>(v10110))
  t778 = (0x1c * extract<7:0>(v10110))
  t779 = (0x1d * extract<7:0>(v10110))
  t780 = (0x1e * extract<7:0>(v10110))
  t781 = (0x1f * extract<7:0>(v10110))
  t782 = (0x20 * extract<7:0>(v10110))
  t783 = (0x21 * extract<7:0>(v10110))
  t784 = (0x22 * extract<7:0>(v10110))
  t785 = (0x23 * extract<7:0>(v10110))
  t786 = (0x24 * extract<7:0>(v10110))
  t787 = (0x25 * extract<7:0>(v10110))
  t788 = (0x26 * extract<7:0>(v10110))
  t789 = (0x27 * extract<7:0>(v10110))
  t790 = (0x28 * extract<7:0>(v10110))
  t791 = (0x29 * extract<7:0>(v10110))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ca984: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14124ef71: mov rbp, rsp
    rbp = v2770;

    // 0x14124ef7b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14124ef8d: mov rdx, rsi
    rdx = v2792;

    // 0x14124ef90: mov rdi, rsi
    rdi = v2792;

    // 0x14124efa5: mov rsi, rdx
    rsi = v2844;

    // 0x14124efac: or rax, rsi
    rax = v2798;

    // 0x14124efaf: mov rsi, rdi
    rsi = v2807;

    // 0x14124efb2: mov r9, rdi
    r9 = v2807;

    // 0x14124efe5: mov r8, r9
    r8 = v2870;

    // 0x14124efe8: xor r8, rdi
    r8 = v2921;

    // 0x14124efef: mov rcx, r8
    rcx = v2932;

    // 0x14124eff6: mov rdx, r8
    rdx = v2932;

    // 0x14124f000: or rax, rsi
    rax = v2914;

    // 0x14124f014: mov rdi, r9
    rdi = v2870;

    // 0x14124f017: mov r10, r9
    r10 = v2870;

    // 0x14124f01a: xor rdi, rsi
    rdi = v2979;

    // 0x14124f021: mov rcx, rdi
    rcx = v2992;

    // 0x14124f028: mov r8, rdi
    r8 = v2992;

    // 0x14124f03c: mov r9, r8
    r9 = v3028;

    // 0x14124f056: mov rsi, r10
    rsi = v2983;

    // 0x14124f05d: xor rsi, rdx
    rsi = v3050;

    // 0x14124f064: mov rcx, rsi
    rcx = v3072;

    // 0x14124f06b: mov r8, rsi
    r8 = v3072;

    // 0x14124f092: or rcx, rdi
    rcx = v3043;

    // 0x14124f0a3: mov rdi, r10
    rdi = v2983;

    // 0x14124f0a6: xor rdi, rdx
    rdi = v3155;

    // 0x14124f0ad: mov rcx, rdi
    rcx = v3166;

    // 0x14124f0b4: mov r8, rdi
    r8 = v3166;

    // 0x14124f0be: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14124f0f1: mov rcx, rsi
    rcx = v3236;

    // 0x14124f0f4: mov r9, rsi
    r9 = v3236;

    // 0x14124f0fa: imul rcx, r15
    rcx = v3242;

    // 0x14124f127: mov rdi, r10
    rdi = v3195;

    // 0x14124f135: mov rdx, r10
    rdx = v3305;

    // 0x14124f138: mov rbx, r10
    rbx = v3305;

    // 0x14124f148: mov r10, rsi
    r10 = v3303;

    // 0x14124f14f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14124f15a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14124f163: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14124f16f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14124f178: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14124f184: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14124f190: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14124f19f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14124f1ae: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14124f1b6: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14124f1c5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14124f1e5: mov r11, rdi
    r11 = v3301;

    // 0x14124f1f6: sub rdx, rsi
    rdx = t1;

    // 0x14124f1f9: mov rdi, rsi
    rdi = v3456;

    // 0x14124f203: lea rsi, [rdx + r9]
    rsi = t2;

    // 0x14124f207: sub rsi, rax
    rsi = t3;

    // 0x14124f20a: imul rsi, r15
    rsi = v3533;

    // 0x14124f212: add rdx, rbx
    rdx = t4;

    // 0x14124f215: sub rdx, rax
    rdx = t5;

    // 0x14124f218: sub rdx, rsi
    rdx = t6;

    // 0x14124f21b: add rax, rdi
    rax = t7;

    // 0x14124f21e: add rax, rsi
    rax = t8;

    // 0x14124f225: add rax, rdx
    rax = v3588;

    // 0x14124f271: mov r11, rcx
    r11 = v3484;

    // 0x14124f278: mov r8, rsi
    r8 = v3610;

    // 0x14124f2a1: or r14, rax
    r14 = v3767;

    // 0x14124f2f8: or r14, rax
    r14 = v3909;

    // 0x14124f305: mov rdx, r14
    rdx = v3925;

    // 0x14124f308: xor rdx, rax
    rdx = v3932;

    // 0x14124f30f: mov rcx, rdx
    rcx = v3943;

    // 0x14124f316: mov r8, rdx
    r8 = v3943;

    // 0x14124f331: mov rdx, r14
    rdx = v3925;

    // 0x14124f334: xor rdx, rax
    rdx = v3983;

    // 0x14124f33b: mov rcx, rdx
    rcx = v3994;

    // 0x14124f342: mov r9, rdx
    r9 = v3994;

    // 0x14124f356: mov r10, r8
    r10 = v3979;

    // 0x14124f370: mov r9, r14
    r9 = v3925;

    // 0x14124f377: xor r9, rdx
    r9 = v4052;

    // 0x14124f37e: mov rcx, r9
    rcx = v4074;

    // 0x14124f385: mov rax, r9
    rax = v4074;

    // 0x14124f3aa: mov r9, r14
    r9 = v3925;

    // 0x14124f3ad: xor r9, rdx
    r9 = v4132;

    // 0x14124f3b4: mov rcx, r9
    rcx = v4143;

    // 0x14124f3bb: mov r11, r9
    r11 = v4143;

    // 0x14124f3fc: or rcx, r8
    rcx = v4045;

    // 0x14124f40a: mov r14, rdx
    r14 = v4236;

    // 0x14124f414: or r14, r15
    r14 = v4276;

    // 0x14124f417: mov r10, qword ptr [rbp - 0x10]
    r10 = v3621;

    // 0x14124f41f: imul rax, r14
    rax = v4303;

    // 0x14124f42a: mov r15, qword ptr [rbp - 0x28]
    r15 = v3417;

    // 0x14124f448: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3303;

    // 0x14124f450: add r13, rdi
    r13 = v4367;

    // 0x14124f458: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3391;

    // 0x14124f45c: mov ecx, edx
    rcx = t9;

    // 0x14124f45e: or ecx, eax
    rcx = t10;

    // 0x14124f460: lea edi, [rdx + rax]
    rdi = t11;

    // 0x14124f468: and edi, ebx
    rdi = t12;

    // 0x14124f46a: neg ecx
    rcx = t13;

    // 0x14124f46c: add ecx, edx
    rcx = t14;

    // 0x14124f46e: add ecx, 0x1ffff
    rcx = t15;

    // 0x14124f474: and ecx, ebx
    rcx = t16;

    // 0x14124f47a: setb bl
    rbx = t17;

    // 0x14124f481: seta al
    rax = t18;

    // 0x14124f484: mov r8d, ebx
    r8 = t19;

    // 0x14124f487: sub r8d, eax
    r8 = t20;

    // 0x14124f48a: mov rdi, r8
    rdi = v4490;

    // 0x14124f48d: shl rdi, 0x1c
    rdi = t21;

    // 0x14124f491: or rdi, rcx
    rdi = t22;

    // 0x14124f494: mov ecx, edx
    rcx = t23;

    // 0x14124f496: shr ecx, 0x1c
    rcx = t24;

    // 0x14124f499: mov r9d, ebx
    r9 = t25;

    // 0x14124f49c: add r9d, ecx
    r9 = t26;

    // 0x14124f49f: sete r11b
    r11 = t27;

    // 0x14124f4a3: and bl, r11b
    rbx = t28;

    // 0x14124f4a9: seta r8b
    r8 = t29;

    // 0x14124f4ad: add ecx, eax
    rcx = t30;

    // 0x14124f4af: sete cl
    rcx = t31;

    // 0x14124f4b2: and al, cl
    rax = t32;

    // 0x14124f4b4: or al, r8b
    rax = t33;

    // 0x14124f4b7: sub bl, al
    rbx = t34;

    // 0x14124f4b9: movzx eax, bl
    rax = t35;

    // 0x14124f4bc: shl rax, 0x38
    rax = t36;

    // 0x14124f4ca: and rdi, rcx
    rdi = t37;

    // 0x14124f4cd: or rdi, rax
    rdi = t38;

    // 0x14124f4ef: imul rcx, r14
    rcx = v4635;

    // 0x14124f504: add r9, rax
    r9 = v4665;

    // 0x14124f507: mov r10, qword ptr [rbp - 0x80]
    r10 = v3404;

    // 0x14124f50b: mov eax, r10d
    rax = t39;

    // 0x14124f513: and eax, ebx
    rax = t40;

    // 0x14124f51b: mov eax, r10d
    rax = t41;

    // 0x14124f51e: and eax, 0x2125ddd
    rax = t42;

    // 0x14124f523: add eax, eax
    rax = t43;

    // 0x14124f531: lea r12d, [r10 + rcx]
    r12 = t44;

    // 0x14124f535: and r12d, ebx
    r12 = t45;

    // 0x14124f538: neg eax
    rax = t46;

    // 0x14124f53a: lea r15d, [r10 + rax]
    r15 = t47;

    // 0x14124f53e: add r15d, 0xa125ddd
    r15 = t48;

    // 0x14124f545: and r15d, ebx
    r15 = t49;

    // 0x14124f548: mov rsi, r10
    rsi = v4685;

    // 0x14124f54b: shr rsi, 0x1c
    rsi = t50;

    // 0x14124f54f: mov eax, esi
    rax = t51;

    // 0x14124f558: and eax, ebx
    rax = t52;

    // 0x14124f560: mov rax, r10
    rax = v4685;

    // 0x14124f563: shr rax, 0x1b
    rax = t53;

    // 0x14124f56e: mov r8d, eax
    r8 = t54;

    // 0x14124f571: and r8d, 0xe3bca65
    r8 = t55;

    // 0x14124f57e: setb r11b
    r11 = t56;

    // 0x14124f587: seta bl
    rbx = t57;

    // 0x14124f58a: lea ecx, [r11 + rsi]
    rcx = t58;

    // 0x14124f593: lea r14d, [rcx + rax]
    r14 = t59;

    // 0x14124f597: mov r12d, r14d
    r12 = t59;

    // 0x14124f59a: sub r14d, r8d
    r14 = t60;

    // 0x14124f59d: sub r14d, ebx
    r14 = t61;

    // 0x14124f5a0: mov edx, r14d
    rdx = t61;

    // 0x14124f5a3: shl r14, 0x1c
    r14 = t62;

    // 0x14124f5a7: or r14, r15
    r14 = t63;

    // 0x14124f5af: and r12d, eax
    r12 = t64;

    // 0x14124f5b2: and edx, eax
    rdx = t65;

    // 0x14124f5b4: mov rsi, r10
    rsi = v4685;

    // 0x14124f5b7: shr rsi, 0x38
    rsi = t66;

    // 0x14124f5c2: shr r10, 0x37
    r10 = t67;

    // 0x14124f5cd: mov r15d, r10d
    r15 = t68;

    // 0x14124f5d0: and r15b, 0xaf
    r15 = t69;

    // 0x14124f5da: sete cl
    rcx = t70;

    // 0x14124f5dd: and r11b, cl
    r11 = t71;

    // 0x14124f5e8: setb cl
    rcx = t72;

    // 0x14124f5eb: or cl, r11b
    rcx = t73;

    // 0x14124f5f1: seta al
    rax = t74;

    // 0x14124f602: add r8d, ebx
    r8 = t75;

    // 0x14124f605: neg r8d
    r8 = t76;

    // 0x14124f60f: sete dl
    rdx = t77;

    // 0x14124f612: and bl, dl
    rbx = t78;

    // 0x14124f614: or bl, al
    rbx = t79;

    // 0x14124f616: add bl, r15b
    rbx = t80;

    // 0x14124f619: add cl, sil
    rcx = t81;

    // 0x14124f61c: sub cl, bl
    rcx = t82;

    // 0x14124f61e: add cl, 0x57
    rcx = t83;

    // 0x14124f621: movzx eax, cl
    rax = t84;

    // 0x14124f624: shl rax, 0x38
    rax = t85;

    // 0x14124f632: and r14, r13
    r14 = t86;

    // 0x14124f635: or r14, rax
    r14 = t87;

    // 0x14124f638: mov r15, r14
    r15 = v5144;

    // 0x14124f64c: mov r11, qword ptr [rbp - 0x48]
    r11 = v3301;

    // 0x14124f660: mov r12, qword ptr [rbp - 0x10]
    r12 = v3621;

    // 0x14124f668: imul rcx, qword ptr [rbp - 0x98]
    rcx = v5187;

    // 0x14124f677: mov r10, qword ptr [rbp - 0x28]
    r10 = v3417;

    // 0x14124f686: add rdi, rax
    rdi = v5219;

    // 0x14124f68e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2983;

    // 0x14124f6be: mov r8, rax
    r8 = v5330;

    // 0x14124f6c5: or r8, rsi
    r8 = v5287;

    // 0x14124f6c8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2809;

    // 0x14124f6d3: mov r14, rsi
    r14 = v5356;

    // 0x14124f706: or r8, rax
    r8 = v5441;

    // 0x14124f709: mov r13, r10
    r13 = v5209;

    // 0x14124f733: mov r10, qword ptr [rbp - 0x70]
    r10 = v4223;

    // 0x14124f737: or r10, qword ptr [rbp - 0x40]
    r10 = v3229;

    // 0x14124f73b: or r10, qword ptr [rbp - 0x68]
    r10 = v5503;

    // 0x14124f73f: imul r10, rcx
    r10 = v5493;

    // 0x14124f750: mov rsi, r12
    rsi = v5185;

    // 0x14124f760: mov r12, qword ptr [rbp - 0x18]
    r12 = v2983;

    // 0x14124f764: mov rdx, r12
    rdx = v5542;

    // 0x14124f767: xor rdx, rax
    rdx = v5540;

    // 0x14124f76e: mov rcx, rdx
    rcx = v5553;

    // 0x14124f775: mov r15, rdx
    r15 = v5553;

    // 0x14124f79d: mov rsi, r12
    rsi = v5542;

    // 0x14124f7a0: mov rdx, r12
    rdx = v5542;

    // 0x14124f7a3: xor rsi, rax
    rsi = v5603;

    // 0x14124f7aa: mov rcx, rsi
    rcx = v5616;

    // 0x14124f7b1: mov r9, rsi
    r9 = v5616;

    // 0x14124f7cf: mov rsi, r12
    rsi = v5542;

    // 0x14124f7d2: xor rsi, rax
    rsi = v5663;

    // 0x14124f7d9: mov rcx, rsi
    rcx = v5674;

    // 0x14124f7e0: mov r12, rsi
    r12 = v5674;

    // 0x14124f7f7: mov r15, rcx
    r15 = v5705;

    // 0x14124f82b: or rcx, r15
    rcx = v5712;

    // 0x14124f83b: xor rdx, rsi
    rdx = v5798;

    // 0x14124f842: mov rcx, rdx
    rcx = v5807;

    // 0x14124f849: mov r12, rdx
    r12 = v5807;

    // 0x14124f890: imul r11, rcx
    r11 = v5584;

    // 0x14124f8b1: mov r15, qword ptr [rbp - 0x48]
    r15 = v3301;

    // 0x14124f8d5: mov r13, qword ptr [rbp - 0x40]
    r13 = v3229;

    // 0x14124f8d9: imul rsi, r13
    rsi = v5977;

    // 0x14124f914: mov r12, qword ptr [rbp - 0x20]
    r12 = v3303;

    // 0x14124f91c: add rcx, rdi
    rcx = v6044;

    // 0x14124f930: mov r11, qword ptr [rbp - 0x80]
    r11 = v3404;

    // 0x14124f934: mov rax, r11
    rax = v6079;

    // 0x14124f937: xor rax, rdi
    rax = t88;

    // 0x14124f93a: imul rax, rdi
    rax = t89;

    // 0x14124f93e: mov rcx, rax
    rcx = v6090;

    // 0x14124f941: shr rcx, 0x3c
    rcx = t90;

    // 0x14124f945: mov rsi, rax
    rsi = v6090;

    // 0x14124f948: shr rsi, 0x20
    rsi = t91;

    // 0x14124f94c: shr rsi, cl
    rsi = t92;

    // 0x14124f94f: xor rsi, rax
    rsi = t93;

    // 0x14124f952: mov rbx, rsi
    rbx = v6119;

    // 0x14124f95f: mov r10, r11
    r10 = v6079;

    // 0x14124f962: xor r10, rsi
    r10 = t94;

    // 0x14124f965: imul r10, rsi
    r10 = t95;

    // 0x14124f969: mov rcx, r10
    rcx = v6139;

    // 0x14124f96c: shr rcx, 0x3c
    rcx = t96;

    // 0x14124f970: mov rax, r10
    rax = v6139;

    // 0x14124f973: shr rax, 0x20
    rax = t97;

    // 0x14124f977: shr rax, cl
    rax = t98;

    // 0x14124f97a: imul rbx, rdi
    rbx = t99;

    // 0x14124f97e: xor rax, r10
    rax = t100;

    // 0x14124f981: imul rax, rsi
    rax = t101;

    // 0x14124f98f: mov rdi, r11
    rdi = v6079;

    // 0x14124f992: mov r14, r11
    r14 = v6079;

    // 0x14124f995: xor rdi, rsi
    rdi = t102;

    // 0x14124f998: imul rdi, rsi
    rdi = t103;

    // 0x14124f99c: mov rcx, rdi
    rcx = v6196;

    // 0x14124f99f: shr rcx, 0x3c
    rcx = t104;

    // 0x14124f9a3: mov r11, rdi
    r11 = v6196;

    // 0x14124f9a6: shr r11, 0x20
    r11 = t105;

    // 0x14124f9aa: shr r11, cl
    r11 = t106;

    // 0x14124f9ad: xor r11, rdi
    r11 = t107;

    // 0x14124f9b0: imul r11, rsi
    r11 = t108;

    // 0x14124f9b4: xor r11, rax
    r11 = t109;

    // 0x14124f9c1: xor r10, r11
    r10 = t110;

    // 0x14124f9ce: mov rdi, r14
    rdi = v6187;

    // 0x14124f9d1: xor rdi, rsi
    rdi = t111;

    // 0x14124f9d4: imul rdi, rsi
    rdi = t112;

    // 0x14124f9d8: mov rcx, rdi
    rcx = v6263;

    // 0x14124f9db: shr rcx, 0x3c
    rcx = t113;

    // 0x14124f9df: mov r11, rdi
    r11 = v6263;

    // 0x14124f9e2: shr r11, 0x20
    r11 = t114;

    // 0x14124f9e6: shr r11, cl
    r11 = t115;

    // 0x14124f9e9: xor r11, rdi
    r11 = t116;

    // 0x14124f9ec: imul r11, rsi
    r11 = t117;

    // 0x14124f9f0: xor r11, rax
    r11 = t118;

    // 0x14124f9fd: xor rcx, r11
    rcx = t119;

    // 0x14124fa0b: xor rbx, rax
    rbx = t120;

    // 0x14124fa1f: add r8, rbx
    r8 = t121;

    // 0x14124fa24: or rcx, r10
    rcx = t122;

    // 0x14124fa27: sete dil
    rdi = t123;

    // 0x14124fa35: mov r10, r14
    r10 = v6187;

    // 0x14124fa38: xor r10, rsi
    r10 = t124;

    // 0x14124fa3b: imul r10, rsi
    r10 = t125;

    // 0x14124fa3f: mov rcx, r10
    rcx = v6389;

    // 0x14124fa42: shr rcx, 0x3c
    rcx = t126;

    // 0x14124fa46: mov r11, r10
    r11 = v6389;

    // 0x14124fa49: shr r11, 0x20
    r11 = t127;

    // 0x14124fa4d: shr r11, cl
    r11 = t128;

    // 0x14124fa50: xor r11, r10
    r11 = t129;

    // 0x14124fa53: imul r11, rsi
    r11 = t130;

    // 0x14124fa57: xor r11, rax
    r11 = t131;

    // 0x14124fa6c: sete al
    rax = t132;

    // 0x14124fa6f: and eax, edi
    rax = t133;

    // 0x14124fa71: mov rdx, rax
    rdx = v6451;

    // 0x14124fa82: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3925;

    // 0x14124fa86: xor rsi, rax
    rsi = v6471;

    // 0x14124fa8d: mov rcx, rsi
    rcx = v6482;

    // 0x14124fa94: mov r10, rsi
    r10 = v6482;

    // 0x14124fab3: imul r8, rdx
    r8 = t134;

    // 0x14124fab7: mov rax, r10
    rax = v6522;

    // 0x14124faba: sub rax, r8
    rax = t135;

    // 0x14124facb: add r10, rax
    r10 = t136;

    // 0x14124fad8: mov r14, qword ptr [rbp - 0x18]
    r14 = v2983;

    // 0x14124fadc: mov rsi, r14
    rsi = v6577;

    // 0x14124fadf: xor rsi, rax
    rsi = v6575;

    // 0x14124fae6: mov rcx, rsi
    rcx = v6588;

    // 0x14124faed: mov rdi, rsi
    rdi = v6588;

    // 0x14124fb02: imul r10, qword ptr [rbp - 0x50]
    r10 = v6567;

    // 0x14124fb07: add r8, r10
    r8 = t137;

    // 0x14124fb0a: sub rdi, r8
    rdi = t138;

    // 0x14124fb17: add rbx, rdi
    rbx = t139;

    // 0x14124fb1a: imul rbx, r13
    rbx = v6657;

    // 0x14124fb2f: sub rsi, r8
    rsi = t140;

    // 0x14124fb32: sub rsi, rbx
    rsi = t141;

    // 0x14124fb3f: mov r11, r14
    r11 = v6577;

    // 0x14124fb42: mov rax, r14
    rax = v6577;

    // 0x14124fb45: xor r11, rdi
    r11 = v6698;

    // 0x14124fb4c: mov rcx, r11
    rcx = v6711;

    // 0x14124fb53: mov r14, r11
    r14 = v6711;

    // 0x14124fb7f: mov rdx, r14
    rdx = v6751;

    // 0x14124fb82: sub rdx, r8
    rdx = t142;

    // 0x14124fb85: sub rdx, rbx
    rdx = t143;

    // 0x14124fb88: sub rdx, rsi
    rdx = v6805;

    // 0x14124fb95: mov r15, rax
    r15 = v6702;

    // 0x14124fb98: xor r15, r14
    r15 = v6821;

    // 0x14124fb9f: mov rcx, r15
    rcx = v6832;

    // 0x14124fba6: mov r11, r15
    r11 = v6832;

    // 0x14124fbba: add rdi, rdx
    rdi = t144;

    // 0x14124fbce: mov r15, rax
    r15 = v6702;

    // 0x14124fbd1: xor r15, r14
    r15 = v6882;

    // 0x14124fbd8: mov rcx, r15
    rcx = v6893;

    // 0x14124fbdf: mov rdx, r15
    rdx = v6893;

    // 0x14124fbf0: mov rcx, qword ptr [rbp - 8]
    rcx = v5891;

    // 0x14124fc20: mov r14, rax
    r14 = v6702;

    // 0x14124fc23: xor r14, r11
    r14 = v6983;

    // 0x14124fc2a: mov rcx, r14
    rcx = v6994;

    // 0x14124fc31: mov r15, r14
    r15 = v6994;

    // 0x14124fc66: mov r15, rax
    r15 = v6702;

    // 0x14124fc69: mov r8, rax
    r8 = v6702;

    // 0x14124fc6c: xor r15, r14
    r15 = v7067;

    // 0x14124fc73: mov rcx, r15
    rcx = v7080;

    // 0x14124fc7a: mov r12, r15
    r12 = v7080;

    // 0x14124fc84: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5763;

    // 0x14124fc8b: mov rax, qword ptr [rbp - 0xc8]
    rax = v6058;

    // 0x14124fc92: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6319;

    // 0x14124fcc5: xor r8, r12
    r8 = v7163;

    // 0x14124fccc: mov rcx, r8
    rcx = v7172;

    // 0x14124fcd3: mov r15, r8
    r15 = v7172;

    // 0x14124fce3: mov r13, r14
    r13 = v7208;

    // 0x14124fcf7: mov rcx, r15
    rcx = v7228;

    // 0x14124fcfa: sub rcx, qword ptr [rbp - 0xb8]
    rcx = t145;

    // 0x14124fd01: sub rcx, rbx
    rcx = t146;

    // 0x14124fd04: sub rcx, rsi
    rcx = v7256;

    // 0x14124fd07: sub rcx, rdi
    rcx = v7264;

    // 0x14124fd14: add rdx, rcx
    rdx = t147;

    // 0x14124fd17: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6540;

    // 0x14124fd1b: add rcx, qword ptr [rbp - 0xa8]
    rcx = t148;

    // 0x14124fd22: add rcx, r10
    rcx = t149;

    // 0x14124fd25: add rcx, rbx
    rcx = t150;

    // 0x14124fd28: add rcx, rsi
    rcx = v7308;

    // 0x14124fd2b: add rcx, rdi
    rcx = v7316;

    // 0x14124fd32: add rcx, rdx
    rcx = v7324;

    // 0x14124fd55: mov rsi, rdx
    rsi = v7372;

    // 0x14124fd5b: mov rax, qword ptr [rbp - 0x60]
    rax = v3365;

    // 0x14124fd5f: lea rdi, [rsi + rax]
    rdi = t151;

    // 0x14124fd63: imul rdi, qword ptr [rbp - 0x10]
    rdi = t152;

    // 0x14124fd72: imul rcx, rax
    rcx = t153;

    // 0x14124fd76: sub rcx, r14
    rcx = t154;

    // 0x14124fd79: sub rcx, rdi
    rcx = t155;

    // 0x14124fd7c: add rcx, rdx
    rcx = t156;

    // 0x14124fd7f: mov r9, qword ptr [rbp - 0x50]
    r9 = v4276;

    // 0x14124fd83: imul r9, rcx
    r9 = v7414;

    // 0x14124fd87: mov r12, qword ptr [rbp - 0x80]
    r12 = v3404;

    // 0x14124fd8b: mov edx, r12d
    rdx = t157;

    // 0x14124fd8e: and edx, 0x45cb34a
    rdx = t158;

    // 0x14124fd94: add edx, edx
    rdx = t159;

    // 0x14124fd96: lea ebx, [r12 + 0xc5cb34a]
    rbx = t160;

    // 0x14124fda3: and ebx, eax
    rbx = t161;

    // 0x14124fda5: neg edx
    rdx = t162;

    // 0x14124fda7: lea r10d, [r12 + rdx]
    r10 = t163;

    // 0x14124fdab: add r10d, 0xc5cb34a
    r10 = t164;

    // 0x14124fdb2: and r10d, eax
    r10 = t165;

    // 0x14124fdb5: mov r11, qword ptr [rbp - 0x100]
    r11 = v4820;

    // 0x14124fdbc: and r11d, 0xd9248f3
    r11 = t166;

    // 0x14124fdc8: seta dl
    rdx = t167;

    // 0x14124fdd1: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4782;

    // 0x14124fdd8: adc ebx, 0xec92479
    rbx = t168;

    // 0x14124fdde: mov r8d, ebx
    r8 = t168;

    // 0x14124fde1: mov r15, rbx
    r15 = v7530;

    // 0x14124fde4: sub r8d, r11d
    r8 = t169;

    // 0x14124fde7: sub r8d, edx
    r8 = t170;

    // 0x14124fdea: mov ebx, r8d
    rbx = t170;

    // 0x14124fded: shl r8, 0x1c
    r8 = t171;

    // 0x14124fdf1: or r10, r8
    r10 = t172;

    // 0x14124fdf4: and ebx, eax
    rbx = t173;

    // 0x14124fdf6: and r15d, eax
    r15 = t174;

    // 0x14124fdf9: mov rax, qword ptr [rbp - 0xf0]
    rax = v4965;

    // 0x14124fe00: and al, 0x55
    rax = t175;

    // 0x14124fe05: seta bl
    rbx = t176;

    // 0x14124fe08: add r11d, edx
    r11 = t177;

    // 0x14124fe0b: neg r11d
    r11 = t178;

    // 0x14124fe15: sete r8b
    r8 = t179;

    // 0x14124fe19: and dl, r8b
    rdx = t180;

    // 0x14124fe1c: or dl, bl
    rdx = t181;

    // 0x14124fe1e: add dl, al
    rdx = t182;

    // 0x14124fe27: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4947;

    // 0x14124fe2e: adc r8b, 0
    r8 = t183;

    // 0x14124fe32: sub r8b, dl
    r8 = t184;

    // 0x14124fe3f: and r10, rax
    r10 = t185;

    // 0x14124fe42: add r8b, 0xaa
    r8 = t186;

    // 0x14124fe46: movzx edx, r8b
    rdx = t187;

    // 0x14124fe4a: shl rdx, 0x38
    rdx = t188;

    // 0x14124fe4e: add r10, rdx
    r10 = t189;

    // 0x14124fe5b: imul rdx, qword ptr [rbp - 0x60]
    rdx = t190;

    // 0x14124fe60: sub rsi, rdi
    rsi = t191;

    // 0x14124fe63: add rdi, r14
    rdi = t192;

    // 0x14124fe66: add r10, rsi
    r10 = t193;

    // 0x14124fe69: sub r10, r9
    r10 = t194;

    // 0x14124fe6c: add rdx, rsi
    rdx = t195;

    // 0x14124fe6f: mov rax, qword ptr [rbp - 0x18]
    rax = v2983;

    // 0x14124fe73: add rsi, rax
    rsi = v7728;

    // 0x14124fe76: sub rsi, r9
    rsi = t196;

    // 0x14124fe79: sub rcx, r9
    rcx = t197;

    // 0x14124fe7c: sub rdx, r9
    rdx = t198;

    // 0x14124fe7f: add rdi, r9
    rdi = t199;

    // 0x14124fe82: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3229;

    // 0x14124fe86: imul r10, rbx
    r10 = v7752;

    // 0x14124fe8a: sub rsi, r10
    rsi = t200;

    // 0x14124fe8d: sub rcx, r10
    rcx = t201;

    // 0x14124fe90: sub rdx, r10
    rdx = t202;

    // 0x14124fe93: add rdi, r10
    rdi = t203;

    // 0x14124fe96: mov r10, qword ptr [rbp - 0x30]
    r10 = v6778;

    // 0x14124fe9e: sub rcx, rsi
    rcx = v7824;

    // 0x14124fea1: sub rdx, rsi
    rdx = v7832;

    // 0x14124fea4: add rdi, rsi
    rdi = v7840;

    // 0x14124fea7: mov r11, qword ptr [rbp - 8]
    r11 = v6935;

    // 0x14124feaf: sub rdx, rcx
    rdx = v7862;

    // 0x14124feb2: add rdi, rcx
    rdi = v7870;

    // 0x14124febf: add rax, rdi
    rax = t204;

    // 0x14124fec2: mov rsi, rax
    rsi = v7902;

    // 0x14124fec5: mov r14, qword ptr [rbp - 0x48]
    r14 = v3301;

    // 0x14124fed2: mov r9, qword ptr [rbp - 0x58]
    r9 = v3391;

    // 0x14124fed6: mov rax, r9
    rax = v7931;

    // 0x14124fed9: shr rax, cl
    rax = t205;

    // 0x14124fee0: add rsi, rdx
    rsi = v7910;

    // 0x14124fef1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3378;

    // 0x14124fef8: imul rcx, rdx
    rcx = t206;

    // 0x14124fefc: sub rdx, rax
    rdx = t207;

    // 0x14124feff: mov rsi, rdx
    rsi = v7973;

    // 0x14124ff02: imul rsi, qword ptr [rbp - 0x10]
    rsi = t208;

    // 0x14124ff07: add rax, rsi
    rax = t209;

    // 0x14124ff0a: sub rcx, rax
    rcx = t210;

    // 0x14124ff0d: mov r8, qword ptr [rbp - 0x50]
    r8 = v4276;

    // 0x14124ff11: mov r15, r8
    r15 = v8003;

    // 0x14124ff14: imul r15, rcx
    r15 = v7995;

    // 0x14124ff18: add rsi, r15
    rsi = t211;

    // 0x14124ff1b: sub rdx, rsi
    rdx = t212;

    // 0x14124ff1e: mov rsi, rdx
    rsi = v8019;

    // 0x14124ff21: imul rsi, rbx
    rsi = v8027;

    // 0x14124ff25: sub rcx, r15
    rcx = t213;

    // 0x14124ff28: sub rcx, rsi
    rcx = t214;

    // 0x14124ff2b: mov rdi, r9
    rdi = v7931;

    // 0x14124ff2e: sub rdi, rax
    rdi = t215;

    // 0x14124ff31: sub rdi, rsi
    rdi = t216;

    // 0x14124ff34: sub rdi, r15
    rdi = t217;

    // 0x14124ff3b: mov r9, rdi
    r9 = v8075;

    // 0x14124ff3e: add rdi, rsi
    rdi = v8029;

    // 0x14124ff41: sub rdx, rdi
    rdx = t218;

    // 0x14124ff44: add r15, rax
    r15 = t219;

    // 0x14124ff47: add r15, rsi
    r15 = t220;

    // 0x14124ff4a: sub rcx, r9
    rcx = v8041;

    // 0x14124ff4d: add r15, r9
    r15 = v8105;

    // 0x14124ff54: mov r9, r11
    r9 = v7878;

    // 0x14124ff57: sub rdx, rcx
    rdx = v8089;

    // 0x14124ff5a: add r15, rcx
    r15 = v8121;

    // 0x14124ff61: add r15, rdx
    r15 = v8143;

    // 0x14124ff64: mov rax, qword ptr [rbp - 0xd0]
    rax = v5869;

    // 0x14124ff6b: or rax, qword ptr [rbp - 0xd8]
    rax = v5745;

    // 0x14124ff7c: imul rcx, r12
    rcx = t221;

    // 0x14124ff84: add rcx, r12
    rcx = v7428;

    // 0x14124ff8b: or rax, qword ptr [rbp - 0xe0]
    rax = v5705;

    // 0x14124ff92: setne cl
    rcx = t222;

    // 0x14124ff95: mov rax, rbx
    rax = v7810;

    // 0x14124ff98: or rax, r10
    rax = v8210;

    // 0x14124ff9b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4223;

    // 0x14124ffa4: mov r11, r14
    r11 = v7912;

    // 0x14124ffb4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3271;

    // 0x14124ffbb: or r14, rdx
    r14 = v8250;

    // 0x14124ffd6: imul rdx, rcx
    rdx = v8293;

    // 0x14124fff4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3417;

    // 0x14124fff8: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3443;

    // 0x14124ffff: sub rdx, rsi
    rdx = t223;

    // 0x141250002: sub rdx, rcx
    rdx = t224;

    // 0x141250005: mov rdi, rdx
    rdi = v8330;

    // 0x141250012: add rdx, rdi
    rdx = t225;

    // 0x141250015: imul rbx, rsi
    rbx = v8318;

    // 0x14125002d: mov rcx, r13
    rcx = v7215;

    // 0x141250030: or rcx, r9
    rcx = v8133;

    // 0x141250033: mov r12, qword ptr [rbp - 0x10]
    r12 = v6451;

    // 0x141250037: or rax, r12
    rax = t226;

    // 0x14125003a: or rax, rcx
    rax = v8394;

    // 0x14125003d: or rax, r8
    rax = t227;

    // 0x141250040: imul rdx, rax
    rdx = t228;

    // 0x141250044: add rsi, rdx
    rsi = t229;

    // 0x14125004b: mov r13, qword ptr [rbp - 0x18]
    r13 = v2983;

    // 0x14125004f: mov rsi, r13
    rsi = v8438;

    // 0x141250052: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5144;

    // 0x141250059: sub rsi, rdx
    rsi = t230;

    // 0x14125005c: imul rsi, rax
    rsi = t231;

    // 0x141250060: add rsi, rdx
    rsi = t232;

    // 0x141250067: or r14, rcx
    r14 = v8252;

    // 0x141250074: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3925;

    // 0x141250078: mov rsi, rdi
    rsi = v8484;

    // 0x14125007b: xor rsi, rdx
    rsi = v8482;

    // 0x141250082: mov rcx, rsi
    rcx = v8495;

    // 0x141250089: mov rax, rsi
    rax = v8495;

    // 0x141250093: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3456;

    // 0x14125009a: sub rcx, r13
    rcx = v8524;

    // 0x14125009d: imul r14, rcx
    r14 = v8526;

    // 0x1412500b2: mov rsi, rdi
    rsi = v8484;

    // 0x1412500b5: xor rsi, rdx
    rsi = v8549;

    // 0x1412500bc: mov rcx, rsi
    rcx = v8560;

    // 0x1412500bf: mov rdi, rsi
    rdi = v8560;

    // 0x1412500e4: mov rdx, rcx
    rdx = v8609;

    // 0x1412500e7: sub rdx, r13
    rdx = v8616;

    // 0x1412500fb: add rax, r13
    rax = v8438;

    // 0x14125010c: sub rcx, rax
    rcx = v8650;

    // 0x141250126: mov r9, r13
    r9 = v8438;

    // 0x141250129: xor r9, rdi
    r9 = v8672;

    // 0x141250130: mov rcx, r9
    rcx = v8683;

    // 0x141250137: mov rsi, r9
    rsi = v8683;

    // 0x14125014e: mov r10, r13
    r10 = v8438;

    // 0x141250151: xor r10, rsi
    r10 = v8719;

    // 0x141250158: mov rcx, r10
    rcx = v8730;

    // 0x14125015f: mov rbx, r10
    rbx = v8730;

    // 0x141250176: mov r10, r11
    r10 = v8235;

    // 0x141250182: mov r9, qword ptr [rbp - 0x140]
    r9 = v3458;

    // 0x141250189: mov rdi, r9
    rdi = v8800;

    // 0x14125018c: and rdi, 0xffffffffffffff00
    rdi = t233;

    // 0x14125019f: or rcx, rdi
    rcx = t234;

    // 0x1412501a2: sub rdi, rax
    rdi = v8804;

    // 0x1412501a8: add rdi, rsi
    rdi = t235;

    // 0x1412501ab: imul rcx, rdx
    rcx = t236;

    // 0x1412501af: mov r11, qword ptr [rbp - 0x50]
    r11 = v4276;

    // 0x1412501c1: mov rdx, r9
    rdx = v8800;

    // 0x1412501c4: imul rsi, r9
    rsi = t237;

    // 0x1412501c8: sub rdx, rax
    rdx = v8865;

    // 0x1412501cb: sub rcx, rax
    rcx = v8853;

    // 0x1412501ce: sub rsi, rax
    rsi = v8867;

    // 0x1412501d1: add rax, r8
    rax = v8859;

    // 0x1412501d4: sub rdx, r8
    rdx = v8871;

    // 0x1412501d7: sub rdi, r8
    rdi = v8845;

    // 0x1412501da: sub rcx, r8
    rcx = v8879;

    // 0x1412501dd: sub rsi, r8
    rsi = v8887;

    // 0x1412501e0: mov r8, qword ptr [rbp - 0x40]
    r8 = v3229;

    // 0x1412501e4: imul rdx, r8
    rdx = v8903;

    // 0x1412501e8: add rax, rdx
    rax = v8937;

    // 0x1412501eb: sub rdi, rdx
    rdi = t238;

    // 0x1412501ee: sub rcx, rdx
    rcx = t239;

    // 0x1412501f1: sub rsi, rdx
    rsi = t240;

    // 0x1412501f9: add rax, rdi
    rax = v8941;

    // 0x1412501fc: sub rcx, rdi
    rcx = v8957;

    // 0x1412501ff: sub rsi, rdi
    rsi = v8965;

    // 0x141250207: add rax, rcx
    rax = v8977;

    // 0x14125020a: sub rsi, rcx
    rsi = v8993;

    // 0x141250212: add rsi, rax
    rsi = v9005;

    // 0x141250215: add r14, r13
    r14 = v8534;

    // 0x14125021c: mov rcx, r10
    rcx = v8781;

    // 0x141250232: mov r9, qword ptr [rbp - 0x148]
    r9 = v3471;

    // 0x141250239: imul r10, r9
    r10 = t241;

    // 0x14125023d: sub r9, r13
    r9 = v9078;

    // 0x141250240: mov rax, r9
    rax = v9084;

    // 0x141250243: imul rax, r12
    rax = t242;

    // 0x141250247: add r13, rax
    r13 = v9094;

    // 0x14125024a: sub r10, r13
    r10 = t243;

    // 0x14125024d: mov rdx, r11
    rdx = v8857;

    // 0x141250250: imul rdx, r10
    rdx = v9106;

    // 0x141250254: add rax, rdx
    rax = t244;

    // 0x141250257: sub r9, rax
    r9 = t245;

    // 0x141250264: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3404;

    // 0x141250268: mov rax, rdi
    rax = v9138;

    // 0x14125026b: and rax, r12
    rax = t246;

    // 0x14125026e: add rax, rax
    rax = t247;

    // 0x141250271: lea rcx, [rdi + r12]
    rcx = t248;

    // 0x141250275: mov rbx, rcx
    rbx = v9157;

    // 0x141250278: sub rcx, rax
    rcx = t249;

    // 0x141250285: and rbx, rax
    rbx = t250;

    // 0x141250288: and rcx, rax
    rcx = t251;

    // 0x14125028b: mov r14, r9
    r14 = v9128;

    // 0x14125028e: imul r14, r8
    r14 = v9185;

    // 0x141250292: mov rax, rdi
    rax = v9138;

    // 0x141250295: shr rax, 0x28
    rax = t252;

    // 0x141250299: shr rdi, 0x27
    rdi = t253;

    // 0x14125029d: and edi, 0xee2c5e
    rdi = t254;

    // 0x1412502a9: seta r8b
    r8 = t255;

    // 0x1412502ad: or r8d, edi
    r8 = t256;

    // 0x1412502bd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7336;

    // 0x1412502c1: lea rdi, [r11 + rbx + 0x3994b]
    rdi = t257;

    // 0x1412502cd: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1412502d8: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7946;

    // 0x1412502e6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8182;

    // 0x1412502f2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8350;

    // 0x1412502fe: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8419;

    // 0x14125030a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8456;

    // 0x141250316: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9033;

    // 0x14125032a: adc eax, 0
    rax = t258;

    // 0x14125032d: sub eax, r8d
    rax = t259;

    // 0x141250330: add eax, 0xfff7162f
    rax = t260;

    // 0x141250335: shl rax, 0x28
    rax = t261;

    // 0x141250339: sub rcx, r13
    rcx = t262;

    // 0x14125033c: add rcx, rax
    rcx = t263;

    // 0x14125033f: sub r10, rdx
    r10 = t264;

    // 0x141250342: sub r10, r14
    r10 = t265;

    // 0x141250345: sub rcx, r14
    rcx = t266;

    // 0x141250348: sub rcx, rdx
    rcx = t267;

    // 0x14125034b: mov r15, qword ptr [rbp - 0x30]
    r15 = v6778;

    // 0x141250353: sub r9, r14
    r9 = t268;

    // 0x141250356: sub r9, rcx
    r9 = v9466;

    // 0x141250359: add rdx, r13
    rdx = t269;

    // 0x14125035c: add rdx, r14
    rdx = t270;

    // 0x14125035f: sub r10, rcx
    r10 = v9436;

    // 0x141250362: add rdx, rcx
    rdx = v9490;

    // 0x141250365: mov r14, qword ptr [rbp - 8]
    r14 = v6935;

    // 0x14125036d: sub r9, r10
    r9 = v9474;

    // 0x141250370: add rdx, r10
    rdx = v9506;

    // 0x141250373: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7215;

    // 0x14125037b: add rdx, r9
    rdx = v9528;

    // 0x141250386: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6334;

    // 0x14125038d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6522;

    // 0x141250394: sub rcx, rdi
    rcx = t271;

    // 0x1412503a1: add rax, rcx
    rax = t272;

    // 0x1412503a4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4276;

    // 0x1412503a8: imul rax, rsi
    rax = v9575;

    // 0x1412503ac: lea rcx, [rdi + rax]
    rcx = t273;

    // 0x1412503b0: mov r8, qword ptr [rbp - 0x108]
    r8 = v6751;

    // 0x1412503b7: sub r8, rcx
    r8 = t274;

    // 0x1412503c4: add rdx, r8
    rdx = t275;

    // 0x1412503c7: mov r9, qword ptr [rbp - 0x88]
    r9 = v7228;

    // 0x1412503ce: sub r9, rcx
    r9 = t276;

    // 0x1412503d5: sub r9, rdx
    r9 = v9613;

    // 0x1412503e2: add rcx, r9
    rcx = t277;

    // 0x1412503e5: add rdi, qword ptr [rbp - 0xa8]
    rdi = t278;

    // 0x1412503ec: add rdi, rax
    rdi = t279;

    // 0x1412503ef: add rdi, rdx
    rdi = v9651;

    // 0x1412503fc: add rax, rdi
    rax = t280;

    // 0x141250403: add rax, rcx
    rax = v9669;

    // 0x14125040e: mov rax, qword ptr [rbp - 0x10]
    rax = v6451;

    // 0x141250412: imul r11, rax
    r11 = t281;

    // 0x141250420: imul rdx, rax
    rdx = t282;

    // 0x14125042e: lea rcx, [rdx + rax]
    rcx = t283;

    // 0x141250432: imul rcx, rsi
    rcx = v9714;

    // 0x141250436: sub rdx, rcx
    rdx = t284;

    // 0x141250443: add rsi, rdx
    rsi = t285;

    // 0x141250446: imul rsi, qword ptr [rbp - 0x40]
    rsi = v9730;

    // 0x14125044b: sub rdx, rsi
    rdx = t286;

    // 0x141250458: add rdi, rdx
    rdi = t287;

    // 0x14125045f: sub rdx, rdi
    rdx = v9742;

    // 0x141250462: add rax, rdx
    rax = t288;

    // 0x141250469: sub rdx, rax
    rdx = v9764;

    // 0x141250476: add r8, rdx
    r8 = t289;

    // 0x14125047d: add r11, qword ptr [rbp - 0xb0]
    r11 = t290;

    // 0x141250484: add r11, rcx
    r11 = t291;

    // 0x141250487: add r11, rsi
    r11 = t292;

    // 0x14125048a: add r11, rdi
    r11 = v9822;

    // 0x14125048d: add r11, rax
    r11 = v9830;

    // 0x141250490: add r11, r8
    r11 = v9838;

    // 0x14125049d: add rax, r11
    rax = t293;

    // 0x1412504a0: add rax, qword ptr [rbp - 0x18]
    rax = t294;

    // 0x1412504ab: pop rbp
    rbp = v2057;

    // 0x1403da6cd: mov rsp, r12
    rsp = v9265;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9278;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8155;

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
    rsi = v9302;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9328;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9341;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9354;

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
    rbx = v9025;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9542;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140052f1b: mov rsi, rcx
    rsi = v9898;

    // 0x140052f28: mov rdx, rcx
    rdx = v9898;

    // 0x140052f2b: imul rdx, rax
    rdx = t295;

    // 0x140052f2f: mov rbx, rdx
    rbx = v10026;

    // 0x140052f32: shr rbx, 0x20
    rbx = t296;

    // 0x140052f36: mov rcx, rdx
    rcx = v10026;

    // 0x140052f39: shr rcx, 0x3c
    rcx = t297;

    // 0x140052f3d: shr rbx, cl
    rbx = t298;

    // 0x140052f40: xor rbx, rdx
    rbx = t299;

    // 0x140052f43: imul rbx, rax
    rbx = t300;

    // 0x140052f47: xor rbx, rsi
    rbx = t301;

    // 0x140052f54: imul rax, rbx
    rax = t302;

    // 0x140052f62: xor rdx, rsi
    rdx = t303;

    // 0x140052f65: xor rdx, rax
    rdx = t304;

    // 0x140052f68: imul r8d, ebx, 0x1bc8fa45
    r8 = t305;

    // 0x140052f6f: xor r8d, 0x55648713
    r8 = t306;

    // 0x140052f80: imul rax, rbx
    rax = t307;

    // 0x140052f8b: sub r9, rax
    r9 = t308;

    // 0x140052f8e: xor ecx, ecx
    rcx = 0x0;

    // 0x140052f90: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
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
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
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
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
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
    *(uint8_t*)0x7fff001feecf = t330;
    *(uint8_t*)0x7fff001feece = t331;
    *(uint8_t*)0x7fff001feecd = t332;
    *(uint8_t*)0x7fff001feecc = t333;
    *(uint8_t*)0x7fff001feecb = t334;
    *(uint8_t*)0x7fff001feeca = t335;
    *(uint8_t*)0x7fff001feec9 = t336;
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
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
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
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t351;
    *(uint8_t*)0x7fff001fef3e = t352;
    *(uint8_t*)0x7fff001fef3d = t353;
    *(uint8_t*)0x7fff001fef3c = t354;
    *(uint8_t*)0x7fff001fef3b = t355;
    *(uint8_t*)0x7fff001fef3a = t356;
    *(uint8_t*)0x7fff001fef39 = t357;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t358;
    *(uint8_t*)0x7fff001fef46 = t359;
    *(uint8_t*)0x7fff001fef45 = t360;
    *(uint8_t*)0x7fff001fef44 = t361;
    *(uint8_t*)0x7fff001fef43 = t362;
    *(uint8_t*)0x7fff001fef42 = t363;
    *(uint8_t*)0x7fff001fef41 = t364;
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
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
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
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t379;
    *(uint8_t*)0x7fff001fef9e = t380;
    *(uint8_t*)0x7fff001fef9d = t381;
    *(uint8_t*)0x7fff001fef9c = t382;
    *(uint8_t*)0x7fff001fef9b = t383;
    *(uint8_t*)0x7fff001fef9a = t384;
    *(uint8_t*)0x7fff001fef99 = t385;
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
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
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

    // 0x14043a8a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ca995: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ca9a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14124ef70: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14124ef97: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x14124ef9d: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124efb9: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f059: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2983;

    // 0x14124f07f: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3039;

    // 0x14124f0da: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f10a: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xb79e4325d3bd1719;

    // 0x14124f111: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3271;

    // 0x14124f124: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xb79e4325d3bd171a;

    // 0x14124f14b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3303;

    // 0x14124f153: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x5c;
    *(uint8_t*)0x7fff001fed8e = 0x13;
    *(uint8_t*)0x7fff001fed8d = 0x37;
    *(uint8_t*)0x7fff001fed8c = 0xdf;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0xc8;
    *(uint8_t*)0x7fff001fed89 = 0x3c;
    *(uint64_t*)0x7fff001fed88 = v3352;

    // 0x14124f15f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t393;
    *(uint8_t*)0x7fff001fedd6 = t394;
    *(uint8_t*)0x7fff001fedd5 = t395;
    *(uint8_t*)0x7fff001fedd4 = t396;
    *(uint8_t*)0x7fff001fedd3 = t397;
    *(uint8_t*)0x7fff001fedd2 = t398;
    *(uint8_t*)0x7fff001fedd1 = t399;
    *(uint64_t*)0x7fff001fedd0 = v3365;

    // 0x14124f168: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t400;
    *(uint8_t*)0x7fff001fed1e = t401;
    *(uint8_t*)0x7fff001fed1d = t402;
    *(uint8_t*)0x7fff001fed1c = t403;
    *(uint8_t*)0x7fff001fed1b = t404;
    *(uint8_t*)0x7fff001fed1a = t405;
    *(uint8_t*)0x7fff001fed19 = t406;
    *(uint64_t*)0x7fff001fed18 = v3378;

    // 0x14124f174: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t407;
    *(uint8_t*)0x7fff001fedde = t408;
    *(uint8_t*)0x7fff001feddd = t409;
    *(uint8_t*)0x7fff001feddc = t410;
    *(uint8_t*)0x7fff001feddb = t411;
    *(uint8_t*)0x7fff001fedda = t412;
    *(uint8_t*)0x7fff001fedd9 = t413;
    *(uint64_t*)0x7fff001fedd8 = v3391;

    // 0x14124f180: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v3404;

    // 0x14124f18c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3417;

    // 0x14124f198: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3430;

    // 0x14124f1a7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t421;
    *(uint8_t*)0x7fff001fed0e = t422;
    *(uint8_t*)0x7fff001fed0d = t423;
    *(uint8_t*)0x7fff001fed0c = t424;
    *(uint8_t*)0x7fff001fed0b = t425;
    *(uint8_t*)0x7fff001fed0a = t426;
    *(uint8_t*)0x7fff001fed09 = t427;
    *(uint64_t*)0x7fff001fed08 = v3443;

    // 0x14124f1be: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t428;
    *(uint8_t*)0x7fff001fecf6 = t429;
    *(uint8_t*)0x7fff001fecf5 = t430;
    *(uint8_t*)0x7fff001fecf4 = t431;
    *(uint8_t*)0x7fff001fecf3 = t432;
    *(uint8_t*)0x7fff001fecf2 = t433;
    *(uint8_t*)0x7fff001fecf1 = t434;
    *(uint64_t*)0x7fff001fecf0 = v3458;

    // 0x14124f1cd: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t435;
    *(uint8_t*)0x7fff001fecee = t436;
    *(uint8_t*)0x7fff001feced = t437;
    *(uint8_t*)0x7fff001fecec = t438;
    *(uint8_t*)0x7fff001feceb = t439;
    *(uint8_t*)0x7fff001fecea = t440;
    *(uint8_t*)0x7fff001fece9 = t441;
    *(uint64_t*)0x7fff001fece8 = v3471;

    // 0x14124f1e8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x7d;
    *(uint8_t*)0x7fff001fedee = 0x49;
    *(uint8_t*)0x7fff001feded = 0xd5;
    *(uint8_t*)0x7fff001fedec = 0xf;
    *(uint8_t*)0x7fff001fedeb = 0xaa;
    *(uint8_t*)0x7fff001fedea = 0x4d;
    *(uint8_t*)0x7fff001fede9 = 0x70;
    *(uint64_t*)0x7fff001fede8 = v3301;

    // 0x14124f1fc: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t442;
    *(uint8_t*)0x7fff001fecfe = t443;
    *(uint8_t*)0x7fff001fecfd = t444;
    *(uint8_t*)0x7fff001fecfc = t445;
    *(uint8_t*)0x7fff001fecfb = t446;
    *(uint8_t*)0x7fff001fecfa = t447;
    *(uint8_t*)0x7fff001fecf9 = t448;
    *(uint64_t*)0x7fff001fecf8 = v3456;

    // 0x14124f20e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3229;

    // 0x14124f246: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3621;

    // 0x14124f281: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f289: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f2af: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f2c5: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f2ce: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f373: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3925;

    // 0x14124f399: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4041;

    // 0x14124f3ea: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f3f1: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4223;

    // 0x14124f406: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4261;

    // 0x14124f410: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4276;

    // 0x14124f423: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4294;

    // 0x14124f438: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4324;

    // 0x14124f45c: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x14124f45e: or ecx, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14124f460: lea edi, [rdx + rax]
    *(bytes<0>*)<sym> = t451;

    // 0x14124f468: and edi, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x14124f46a: neg ecx
    *(bytes<0>*)<sym> = t453;

    // 0x14124f46c: add ecx, edx
    *(bytes<0>*)<sym> = t454;

    // 0x14124f46e: add ecx, 0x1ffff
    *(bytes<0>*)<sym> = t455;

    // 0x14124f474: and ecx, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x14124f478: cmp edi, eax
    *(bytes<0>*)<sym> = t457;

    // 0x14124f47f: cmp ecx, edi
    *(bytes<0>*)<sym> = t458;

    // 0x14124f484: mov r8d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x14124f487: sub r8d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x14124f494: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x14124f496: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t461;

    // 0x14124f499: mov r9d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x14124f49c: add r9d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x14124f4a6: cmp r8d, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x14124f4ad: add ecx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x14124f4b9: movzx eax, bl
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x14124f50b: mov eax, r10d
    *(bytes<0>*)<sym> = t467;

    // 0x14124f513: and eax, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x14124f515: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = t469;
    *(uint8_t*)0x7fff001fed96 = t470;
    *(uint8_t*)0x7fff001fed95 = t471;
    *(uint8_t*)0x7fff001fed94 = t472;
    *(uint32_t*)0x7fff001fed94 = v4692;

    // 0x14124f51b: mov eax, r10d
    *(bytes<0>*)<sym> = t467;

    // 0x14124f51e: and eax, 0x2125ddd
    *(bytes<0>*)<sym> = t473;

    // 0x14124f523: add eax, eax
    *(bytes<0>*)<sym> = t474;

    // 0x14124f52a: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14124f531: lea r12d, [r10 + rcx]
    *(bytes<0>*)<sym> = t475;

    // 0x14124f535: and r12d, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x14124f538: neg eax
    *(bytes<0>*)<sym> = t477;

    // 0x14124f53a: lea r15d, [r10 + rax]
    *(bytes<0>*)<sym> = t478;

    // 0x14124f53e: add r15d, 0xa125ddd
    *(bytes<0>*)<sym> = t479;

    // 0x14124f545: and r15d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x14124f54f: mov eax, esi
    *(bytes<0>*)<sym> = t481;

    // 0x14124f551: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t482;
    *(uint8_t*)0x7fff001fed3e = t483;
    *(uint8_t*)0x7fff001fed3d = t484;
    *(uint8_t*)0x7fff001fed3c = t485;
    *(uint8_t*)0x7fff001fed3b = t486;
    *(uint8_t*)0x7fff001fed3a = t487;
    *(uint8_t*)0x7fff001fed39 = t488;
    *(uint64_t*)0x7fff001fed38 = v4782;

    // 0x14124f558: and eax, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x14124f55a: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t490;
    *(uint8_t*)0x7fff001fed92 = t491;
    *(uint8_t*)0x7fff001fed91 = t492;
    *(uint8_t*)0x7fff001fed90 = t493;
    *(uint32_t*)0x7fff001fed90 = v4803;

    // 0x14124f567: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t494;
    *(uint8_t*)0x7fff001fed36 = t495;
    *(uint8_t*)0x7fff001fed35 = t496;
    *(uint8_t*)0x7fff001fed34 = t497;
    *(uint8_t*)0x7fff001fed33 = t498;
    *(uint8_t*)0x7fff001fed32 = t499;
    *(uint8_t*)0x7fff001fed31 = t500;
    *(uint64_t*)0x7fff001fed30 = v4820;

    // 0x14124f56e: mov r8d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x14124f571: and r8d, 0xe3bca65
    *(bytes<0>*)<sym> = t502;

    // 0x14124f57b: cmp r12d, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x14124f584: cmp r15d, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x14124f58a: lea ecx, [r11 + rsi]
    *(bytes<0>*)<sym> = t505;

    // 0x14124f593: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t506;

    // 0x14124f59a: sub r14d, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x14124f59d: sub r14d, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x14124f5af: and r12d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x14124f5b2: and edx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x14124f5bb: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t511;
    *(uint8_t*)0x7fff001fed4e = t512;
    *(uint8_t*)0x7fff001fed4d = t513;
    *(uint8_t*)0x7fff001fed4c = t514;
    *(uint8_t*)0x7fff001fed4b = t515;
    *(uint8_t*)0x7fff001fed4a = t516;
    *(uint8_t*)0x7fff001fed49 = t517;
    *(uint64_t*)0x7fff001fed48 = v4947;

    // 0x14124f5c6: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t518;
    *(uint8_t*)0x7fff001fed46 = t519;
    *(uint8_t*)0x7fff001fed45 = t520;
    *(uint8_t*)0x7fff001fed44 = t521;
    *(uint8_t*)0x7fff001fed43 = t522;
    *(uint8_t*)0x7fff001fed42 = t523;
    *(uint8_t*)0x7fff001fed41 = t524;
    *(uint64_t*)0x7fff001fed40 = v4965;

    // 0x14124f5cd: mov r15d, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x14124f5d4: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t526;

    // 0x14124f5e5: cmp r12d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x14124f5ee: cmp edx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x14124f5fe: mov qword ptr [rdx + r13], rdi
    *(uint8_t*)0x7fff001fece7 = t529;
    *(uint8_t*)0x7fff001fece6 = t530;
    *(uint8_t*)0x7fff001fece5 = t531;
    *(uint8_t*)0x7fff001fece4 = t532;
    *(uint8_t*)0x7fff001fece3 = t533;
    *(uint8_t*)0x7fff001fece2 = t534;
    *(uint8_t*)0x7fff001fece1 = t535;
    *(uint64_t*)0x7fff001fece0 = v4609;

    // 0x14124f602: add r8d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x14124f605: neg r8d
    *(bytes<0>*)<sym> = t537;

    // 0x14124f608: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t538;

    // 0x14124f621: movzx eax, cl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x14124f63b: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t541;
    *(uint8_t*)0x7fff001fed26 = t542;
    *(uint8_t*)0x7fff001fed25 = t543;
    *(uint8_t*)0x7fff001fed24 = t544;
    *(uint8_t*)0x7fff001fed23 = t545;
    *(uint8_t*)0x7fff001fed22 = t546;
    *(uint8_t*)0x7fff001fed21 = t547;
    *(uint64_t*)0x7fff001fed20 = v5144;

    // 0x14124f6ae: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f6b5: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x14124f6dd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14124f6ec: mov qword ptr [rdx + r9], r15
    *(uint8_t*)0x7fff001fece7 = t548;
    *(uint8_t*)0x7fff001fece6 = t549;
    *(uint8_t*)0x7fff001fece5 = t550;
    *(uint8_t*)0x7fff001fece4 = t551;
    *(uint8_t*)0x7fff001fece3 = t552;
    *(uint8_t*)0x7fff001fece2 = t553;
    *(uint8_t*)0x7fff001fece1 = t554;
    *(uint64_t*)0x7fff001fece0 = v5151;

    // 0x14124f7fa: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5705;

    // 0x14124f818: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5745;

    // 0x14124f822: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5763;

    // 0x14124f85d: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5455;

    // 0x14124f878: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5869;

    // 0x14124f889: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5891;

    // 0x14124f91f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x5;
    *(uint8_t*)0x7fff001fed69 = 0x2f;
    *(uint64_t*)0x7fff001fed68 = v6058;

    // 0x14124fa04: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6319;

    // 0x14124fa0e: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t555;
    *(uint8_t*)0x7fff001fed9e = t556;
    *(uint8_t*)0x7fff001fed9d = t557;
    *(uint8_t*)0x7fff001fed9c = t558;
    *(uint8_t*)0x7fff001fed9b = t559;
    *(uint8_t*)0x7fff001fed9a = t560;
    *(uint8_t*)0x7fff001fed99 = t561;
    *(uint64_t*)0x7fff001fed98 = v6334;

    // 0x14124fa64: cmp r11, rax
    *(bytes<0>*)<sym> = t562;

    // 0x14124fa6f: and eax, edi
    *(bytes<0>*)<sym> = t563;

    // 0x14124fa74: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t564;
    *(uint8_t*)0x7fff001fee26 = t565;
    *(uint8_t*)0x7fff001fee25 = t566;
    *(uint8_t*)0x7fff001fee24 = t567;
    *(uint8_t*)0x7fff001fee23 = t568;
    *(uint8_t*)0x7fff001fee22 = t569;
    *(uint8_t*)0x7fff001fee21 = t570;
    *(uint64_t*)0x7fff001fee20 = v6451;

    // 0x14124faac: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x6;
    *(uint8_t*)0x7fff001feda6 = 0xb;
    *(uint8_t*)0x7fff001feda5 = 0x97;
    *(uint8_t*)0x7fff001feda4 = 0xe1;
    *(uint8_t*)0x7fff001feda3 = 0xd9;
    *(uint8_t*)0x7fff001feda2 = 0xde;
    *(uint8_t*)0x7fff001feda1 = 0x1d;
    *(uint64_t*)0x7fff001feda0 = v6522;

    // 0x14124fabd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t571;
    *(uint8_t*)0x7fff001fedfe = t572;
    *(uint8_t*)0x7fff001fedfd = t573;
    *(uint8_t*)0x7fff001fedfc = t574;
    *(uint8_t*)0x7fff001fedfb = t575;
    *(uint8_t*)0x7fff001fedfa = t576;
    *(uint8_t*)0x7fff001fedf9 = t577;
    *(uint64_t*)0x7fff001fedf8 = v6540;

    // 0x14124fb1e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t578;
    *(uint8_t*)0x7fff001fed7e = t579;
    *(uint8_t*)0x7fff001fed7d = t580;
    *(uint8_t*)0x7fff001fed7c = t581;
    *(uint8_t*)0x7fff001fed7b = t582;
    *(uint8_t*)0x7fff001fed7a = t583;
    *(uint8_t*)0x7fff001fed79 = t584;
    *(uint64_t*)0x7fff001fed78 = v6639;

    // 0x14124fb67: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xe6;
    *(uint8_t*)0x7fff001fed2e = 0xa8;
    *(uint8_t*)0x7fff001fed2d = 0x33;
    *(uint8_t*)0x7fff001fed2c = 0x51;
    *(uint8_t*)0x7fff001fed2b = 0x44;
    *(uint8_t*)0x7fff001fed2a = 0xa4;
    *(uint8_t*)0x7fff001fed29 = 0x5a;
    *(uint64_t*)0x7fff001fed28 = v6751;

    // 0x14124fb77: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6778;

    // 0x14124fbf7: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6935;

    // 0x14124fc0f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1fd2fc684eb0613b;

    // 0x14124fc55: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xab8c141fa94082e6;

    // 0x14124fc99: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x2f;
    *(uint64_t*)0x7fff001ff008 = v7111;

    // 0x14124fcb4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe1560558a2802aaf;

    // 0x14124fcf0: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x53;
    *(uint8_t*)0x7fff001fedae = 0x5e;
    *(uint8_t*)0x7fff001fedad = 0x61;
    *(uint8_t*)0x7fff001fedac = 0x97;
    *(uint8_t*)0x7fff001fedab = 0xda;
    *(uint8_t*)0x7fff001fedaa = 0xe2;
    *(uint8_t*)0x7fff001feda9 = 0x83;
    *(uint64_t*)0x7fff001feda8 = v7228;

    // 0x14124fd35: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t585;
    *(uint8_t*)0x7fff001fedfe = t586;
    *(uint8_t*)0x7fff001fedfd = t587;
    *(uint8_t*)0x7fff001fedfc = t588;
    *(uint8_t*)0x7fff001fedfb = t589;
    *(uint8_t*)0x7fff001fedfa = t590;
    *(uint8_t*)0x7fff001fedf9 = t591;
    *(uint64_t*)0x7fff001fedf8 = v7336;

    // 0x14124fd8b: mov edx, r12d
    *(bytes<0>*)<sym> = t592;

    // 0x14124fd8e: and edx, 0x45cb34a
    *(bytes<0>*)<sym> = t593;

    // 0x14124fd94: add edx, edx
    *(bytes<0>*)<sym> = t594;

    // 0x14124fd96: lea ebx, [r12 + 0xc5cb34a]
    *(bytes<0>*)<sym> = t595;

    // 0x14124fda3: and ebx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x14124fda5: neg edx
    *(bytes<0>*)<sym> = t597;

    // 0x14124fda7: lea r10d, [r12 + rdx]
    *(bytes<0>*)<sym> = t598;

    // 0x14124fdab: add r10d, 0xc5cb34a
    *(bytes<0>*)<sym> = t599;

    // 0x14124fdb2: and r10d, eax
    *(bytes<0>*)<sym> = t600;

    // 0x14124fdbc: and r11d, 0xd9248f3
    *(bytes<0>*)<sym> = t601;

    // 0x14124fdc5: cmp r10d, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x14124fdcb: cmp ebx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t603;

    // 0x14124fdd8: adc ebx, 0xec92479
    *(bytes<0>*)<sym> = t604;

    // 0x14124fde4: sub r8d, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x14124fde7: sub r8d, edx
    *(bytes<0>*)<sym> = t606;

    // 0x14124fdf4: and ebx, eax
    *(bytes<0>*)<sym> = t607;

    // 0x14124fdf6: and r15d, eax
    *(bytes<0>*)<sym> = t608;

    // 0x14124fe02: cmp ebx, r15d
    *(bytes<0>*)<sym> = t609;

    // 0x14124fe08: add r11d, edx
    *(bytes<0>*)<sym> = t610;

    // 0x14124fe0b: neg r11d
    *(bytes<0>*)<sym> = t611;

    // 0x14124fe0e: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t612;

    // 0x14124fe20: cmp r15d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t613;

    // 0x14124fe46: movzx edx, r8b
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x14124fee3: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v7946;

    // 0x14124ff87: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t623;
    *(uint8_t*)0x7fff001fedde = t624;
    *(uint8_t*)0x7fff001feddd = t625;
    *(uint8_t*)0x7fff001feddc = t626;
    *(uint8_t*)0x7fff001feddb = t627;
    *(uint8_t*)0x7fff001fedda = t628;
    *(uint8_t*)0x7fff001fedd9 = t629;
    *(uint64_t*)0x7fff001fedd8 = v8182;

    // 0x14124ffc5: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7215;

    // 0x141250019: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v8350;

    // 0x141250047: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t630;
    *(uint8_t*)0x7fff001fee0e = t631;
    *(uint8_t*)0x7fff001fee0d = t632;
    *(uint8_t*)0x7fff001fee0c = t633;
    *(uint8_t*)0x7fff001fee0b = t634;
    *(uint8_t*)0x7fff001fee0a = t635;
    *(uint8_t*)0x7fff001fee09 = t636;
    *(uint64_t*)0x7fff001fee08 = v8419;

    // 0x141250063: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t637;
    *(uint8_t*)0x7fff001fedce = t638;
    *(uint8_t*)0x7fff001fedcd = t639;
    *(uint8_t*)0x7fff001fedcc = t640;
    *(uint8_t*)0x7fff001fedcb = t641;
    *(uint8_t*)0x7fff001fedca = t642;
    *(uint8_t*)0x7fff001fedc9 = t643;
    *(uint64_t*)0x7fff001fedc8 = v8456;

    // 0x141250218: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t644;
    *(uint8_t*)0x7fff001fedbe = t645;
    *(uint8_t*)0x7fff001fedbd = t646;
    *(uint8_t*)0x7fff001fedbc = t647;
    *(uint8_t*)0x7fff001fedbb = t648;
    *(uint8_t*)0x7fff001fedba = t649;
    *(uint8_t*)0x7fff001fedb9 = t650;
    *(uint64_t*)0x7fff001fedb8 = v9033;

    // 0x14125029d: and edi, 0xee2c5e
    *(bytes<0>*)<sym> = t651;

    // 0x1412502a6: cmp rcx, rbx
    *(bytes<0>*)<sym> = t652;

    // 0x1412502ad: or r8d, edi
    *(bytes<0>*)<sym> = t653;

    // 0x1412502b0: cmp rbx, r12
    *(bytes<0>*)<sym> = t654;

    // 0x1412502c9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t655;
    *(uint8_t*)0x7fff001fee1e = t656;
    *(uint8_t*)0x7fff001fee1d = t657;
    *(uint8_t*)0x7fff001fee1c = t658;
    *(uint8_t*)0x7fff001fee1b = t659;
    *(uint8_t*)0x7fff001fee1a = t660;
    *(uint8_t*)0x7fff001fee19 = t661;
    *(uint64_t*)0x7fff001fee18 = v9252;

    // 0x1412502d4: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t655;
    *(uint8_t*)0x7fff001fee46 = t656;
    *(uint8_t*)0x7fff001fee45 = t657;
    *(uint8_t*)0x7fff001fee44 = t658;
    *(uint8_t*)0x7fff001fee43 = t659;
    *(uint8_t*)0x7fff001fee42 = t660;
    *(uint8_t*)0x7fff001fee41 = t661;
    *(uint64_t*)0x7fff001fee40 = v9252;

    // 0x1412502dc: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t662;
    *(uint8_t*)0x7fff001fee4e = t663;
    *(uint8_t*)0x7fff001fee4d = t664;
    *(uint8_t*)0x7fff001fee4c = t665;
    *(uint8_t*)0x7fff001fee4b = t666;
    *(uint8_t*)0x7fff001fee4a = t667;
    *(uint8_t*)0x7fff001fee49 = t668;
    *(uint64_t*)0x7fff001fee48 = v9278;

    // 0x1412502e1: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t669;
    *(uint8_t*)0x7fff001fee76 = t670;
    *(uint8_t*)0x7fff001fee75 = t671;
    *(uint8_t*)0x7fff001fee74 = t672;
    *(uint8_t*)0x7fff001fee73 = t673;
    *(uint8_t*)0x7fff001fee72 = t674;
    *(uint8_t*)0x7fff001fee71 = t675;
    *(uint64_t*)0x7fff001fee70 = v8155;

    // 0x1412502ea: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t676;
    *(uint8_t*)0x7fff001feece = t677;
    *(uint8_t*)0x7fff001feecd = t678;
    *(uint8_t*)0x7fff001feecc = t679;
    *(uint8_t*)0x7fff001feecb = t680;
    *(uint8_t*)0x7fff001feeca = t681;
    *(uint8_t*)0x7fff001feec9 = t682;
    *(uint64_t*)0x7fff001feec8 = v9302;

    // 0x1412502f6: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9315;

    // 0x141250302: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t683;
    *(uint8_t*)0x7fff001fef2e = t684;
    *(uint8_t*)0x7fff001fef2d = t685;
    *(uint8_t*)0x7fff001fef2c = t686;
    *(uint8_t*)0x7fff001fef2b = t687;
    *(uint8_t*)0x7fff001fef2a = t688;
    *(uint8_t*)0x7fff001fef29 = t689;
    *(uint64_t*)0x7fff001fef28 = v9328;

    // 0x14125030e: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t690;
    *(uint8_t*)0x7fff001fef36 = t691;
    *(uint8_t*)0x7fff001fef35 = t692;
    *(uint8_t*)0x7fff001fef34 = t693;
    *(uint8_t*)0x7fff001fef33 = t694;
    *(uint8_t*)0x7fff001fef32 = t695;
    *(uint8_t*)0x7fff001fef31 = t696;
    *(uint64_t*)0x7fff001fef30 = v9341;

    // 0x14125031a: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t697;
    *(uint8_t*)0x7fff001fef46 = t698;
    *(uint8_t*)0x7fff001fef45 = t699;
    *(uint8_t*)0x7fff001fef44 = t700;
    *(uint8_t*)0x7fff001fef43 = t701;
    *(uint8_t*)0x7fff001fef42 = t702;
    *(uint8_t*)0x7fff001fef41 = t703;
    *(uint64_t*)0x7fff001fef40 = v9354;

    // 0x141250322: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t704;
    *(uint8_t*)0x7fff001fef96 = t705;
    *(uint8_t*)0x7fff001fef95 = t706;
    *(uint8_t*)0x7fff001fef94 = t707;
    *(uint8_t*)0x7fff001fef93 = t708;
    *(uint8_t*)0x7fff001fef92 = t709;
    *(uint8_t*)0x7fff001fef91 = t710;
    *(uint64_t*)0x7fff001fef90 = v9025;

    // 0x14125032a: adc eax, 0
    *(bytes<0>*)<sym> = t711;

    // 0x14125032d: sub eax, r8d
    *(bytes<0>*)<sym> = t712;

    // 0x141250330: add eax, 0xfff7162f
    *(bytes<0>*)<sym> = t713;

    // 0x14125037e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v9542;

    // 0x141250406: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t721;
    *(uint8_t*)0x7fff001fefde = t722;
    *(uint8_t*)0x7fff001fefdd = t723;
    *(uint8_t*)0x7fff001fefdc = t724;
    *(uint8_t*)0x7fff001fefdb = t725;
    *(uint8_t*)0x7fff001fefda = t726;
    *(uint8_t*)0x7fff001fefd9 = t727;
    *(uint64_t*)0x7fff001fefd8 = v9681;

    // 0x1403da6d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403da6d5;

    // 0x1403da6dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403da6e1;

    // 0x140052f14: push rsi
    *(uint8_t*)0x7fff001feff7 = t728;
    *(uint8_t*)0x7fff001feff6 = t729;
    *(uint8_t*)0x7fff001feff5 = t730;
    *(uint8_t*)0x7fff001feff4 = t731;
    *(uint8_t*)0x7fff001feff3 = t732;
    *(uint8_t*)0x7fff001feff2 = t733;
    *(uint8_t*)0x7fff001feff1 = t734;
    *(uint64_t*)0x7fff001feff0 = v9918;

    // 0x140052f15: push rdi
    *(uint8_t*)0x7fff001fefef = t735;
    *(uint8_t*)0x7fff001fefee = t736;
    *(uint8_t*)0x7fff001fefed = t737;
    *(uint8_t*)0x7fff001fefec = t738;
    *(uint8_t*)0x7fff001fefeb = t739;
    *(uint8_t*)0x7fff001fefea = t740;
    *(uint8_t*)0x7fff001fefe9 = t741;
    *(uint64_t*)0x7fff001fefe8 = v9950;

    // 0x140052f16: push rbx
    *(uint8_t*)0x7fff001fefe7 = t742;
    *(uint8_t*)0x7fff001fefe6 = t743;
    *(uint8_t*)0x7fff001fefe5 = t744;
    *(uint8_t*)0x7fff001fefe4 = t745;
    *(uint8_t*)0x7fff001fefe3 = t746;
    *(uint8_t*)0x7fff001fefe2 = t747;
    *(uint8_t*)0x7fff001fefe1 = t748;
    *(uint64_t*)0x7fff001fefe0 = v9948;

    // 0x140052f68: imul r8d, ebx, 0x1bc8fa45
    *(bytes<0>*)<sym> = t749;

    // 0x140052f6f: xor r8d, 0x55648713
    *(bytes<0>*)<sym> = t750;

    // 0x140052f90: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x5;
    *(uint8_t*)0x7fff001fefb9 = 0x2f;
    *(uint64_t*)0x7fff001fefb8 = 0x140052f93;

    // 0x37f5e35d9a4d6667: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t751;
    *(uint8_t*)0xc957f13401fad1f0 = t751;

    // 0x37f5e35d9a4d6669: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t752;
    *(uint8_t*)0xc957f13401fad1f0 = t752;

    // 0x37f5e35d9a4d666b: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t753;
    *(uint8_t*)0xc957f13401fad1f0 = t753;

    // 0x37f5e35d9a4d666d: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t754;
    *(uint8_t*)0xc957f13401fad1f0 = t754;

    // 0x37f5e35d9a4d666f: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t755;
    *(uint8_t*)0xc957f13401fad1f0 = t755;

    // 0x37f5e35d9a4d6671: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t756;
    *(uint8_t*)0xc957f13401fad1f0 = t756;

    // 0x37f5e35d9a4d6673: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t757;
    *(uint8_t*)0xc957f13401fad1f0 = t757;

    // 0x37f5e35d9a4d6675: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t758;
    *(uint8_t*)0xc957f13401fad1f0 = t758;

    // 0x37f5e35d9a4d6677: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t759;
    *(uint8_t*)0xc957f13401fad1f0 = t759;

    // 0x37f5e35d9a4d6679: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t760;
    *(uint8_t*)0xc957f13401fad1f0 = t760;

    // 0x37f5e35d9a4d667b: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t761;
    *(uint8_t*)0xc957f13401fad1f0 = t761;

    // 0x37f5e35d9a4d667d: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t762;
    *(uint8_t*)0xc957f13401fad1f0 = t762;

    // 0x37f5e35d9a4d667f: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t763;
    *(uint8_t*)0xc957f13401fad1f0 = t763;

    // 0x37f5e35d9a4d6681: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t764;
    *(uint8_t*)0xc957f13401fad1f0 = t764;

    // 0x37f5e35d9a4d6683: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t765;
    *(uint8_t*)0xc957f13401fad1f0 = t765;

    // 0x37f5e35d9a4d6685: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t766;
    *(uint8_t*)0xc957f13401fad1f0 = t766;

    // 0x37f5e35d9a4d6687: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t767;
    *(uint8_t*)0xc957f13401fad1f0 = t767;

    // 0x37f5e35d9a4d6689: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t768;
    *(uint8_t*)0xc957f13401fad1f0 = t768;

    // 0x37f5e35d9a4d668b: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t769;
    *(uint8_t*)0xc957f13401fad1f0 = t769;

    // 0x37f5e35d9a4d668d: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t770;
    *(uint8_t*)0xc957f13401fad1f0 = t770;

    // 0x37f5e35d9a4d668f: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t771;
    *(uint8_t*)0xc957f13401fad1f0 = t771;

    // 0x37f5e35d9a4d6691: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t772;
    *(uint8_t*)0xc957f13401fad1f0 = t772;

    // 0x37f5e35d9a4d6693: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t773;
    *(uint8_t*)0xc957f13401fad1f0 = t773;

    // 0x37f5e35d9a4d6695: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t774;
    *(uint8_t*)0xc957f13401fad1f0 = t774;

    // 0x37f5e35d9a4d6697: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t775;
    *(uint8_t*)0xc957f13401fad1f0 = t775;

    // 0x37f5e35d9a4d6699: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t776;
    *(uint8_t*)0xc957f13401fad1f0 = t776;

    // 0x37f5e35d9a4d669b: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t777;
    *(uint8_t*)0xc957f13401fad1f0 = t777;

    // 0x37f5e35d9a4d669d: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t778;
    *(uint8_t*)0xc957f13401fad1f0 = t778;

    // 0x37f5e35d9a4d669f: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t779;
    *(uint8_t*)0xc957f13401fad1f0 = t779;

    // 0x37f5e35d9a4d66a1: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t780;
    *(uint8_t*)0xc957f13401fad1f0 = t780;

    // 0x37f5e35d9a4d66a3: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t781;
    *(uint8_t*)0xc957f13401fad1f0 = t781;

    // 0x37f5e35d9a4d66a5: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t782;
    *(uint8_t*)0xc957f13401fad1f0 = t782;

    // 0x37f5e35d9a4d66a7: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t783;
    *(uint8_t*)0xc957f13401fad1f0 = t783;

    // 0x37f5e35d9a4d66a9: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t784;
    *(uint8_t*)0xc957f13401fad1f0 = t784;

    // 0x37f5e35d9a4d66ab: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t785;
    *(uint8_t*)0xc957f13401fad1f0 = t785;

    // 0x37f5e35d9a4d66ad: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t786;
    *(uint8_t*)0xc957f13401fad1f0 = t786;

    // 0x37f5e35d9a4d66af: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t787;
    *(uint8_t*)0xc957f13401fad1f0 = t787;

    // 0x37f5e35d9a4d66b1: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t788;
    *(uint8_t*)0xc957f13401fad1f0 = t788;

    // 0x37f5e35d9a4d66b3: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t789;
    *(uint8_t*)0xc957f13401fad1f0 = t789;

    // 0x37f5e35d9a4d66b5: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t790;
    *(uint8_t*)0xc957f13401fad1f0 = t790;

    // 0x37f5e35d9a4d66b7: add byte ptr [rax], al
    *(uint8_t*)0xc957f13401fad1f0 = t791;
    *(uint8_t*)0xc957f13401fad1f0 = t791;
```
