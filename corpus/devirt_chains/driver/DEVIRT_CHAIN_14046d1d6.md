# Devirtualized pseudocode — chain driver_14046d1d6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046d1d6` |
| seed | `0x80584f5bb27a38e5` |
| insns_emulated | `4000` |
| expected_insns | `5471` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14181efda` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3721 |
| raw mem_writes | 2101 |
| stmts after lifting | 5822 |
| constant-only writes before fold | 3966 |
| constant-only writes after fold  | 3966 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 2718 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3
   rdx = 0x62fa6c098d818e4b
   r12 = 0x9cef2309f6d49b4b
   r13 = 0xffffffffffffffff
   rsp = 0x7fff001fea60
   rip = 0x14181efde
```

## CSE common sub-expressions

```
    t1 = (v3163 ^ v3161)
    t2 = (v3167 * v3161)
    t3 = (v3178 >> 0x3c)
    t4 = (v3187 >> 0x20)
    t5 = (v3189 >> (zext<64>(extract<7:0>(v3180)) & 0x3f))
    t6 = (v3196 ^ v3174)
    t7 = (v3228 * v3161)
    t8 = (v3165 ^ v3239)
    t9 = (v3243 * v3239)
   t10 = (v3254 >> 0x3c)
   t11 = (v3263 >> 0x20)
   t12 = (v3265 >> (zext<64>(extract<7:0>(v3256)) & 0x3f))
   t13 = (v3281 ^ v3279)
   t14 = (v3285 * v3279)
   t15 = (v3296 >> 0x3c)
   t16 = (v3305 >> 0x20)
   t17 = (v3307 >> (zext<64>(extract<7:0>(v3298)) & 0x3f))
   t18 = (v3272 ^ v3250)
   t19 = (v3321 * v3239)
   t20 = (v3314 ^ v3292)
   t21 = (v3332 * v3279)
   t22 = (v3345 ^ v3343)
   t23 = (v3360 * v3343)
   t24 = (v3371 >> 0x3c)
   t25 = (v3380 >> 0x20)
   t26 = (v3382 >> (zext<64>(extract<7:0>(v3373)) & 0x3f))
   t27 = (v3389 ^ v3367)
   t28 = (v3396 * v3343)
   t29 = (v3328 ^ v3235)
   t30 = (v3339 ^ v3235)
   t31 = (v3403 ^ v3235)
   t32 = concat(0x0, ((v3450 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v3450 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3489 == 0) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v3489 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v3532 == 0) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3532 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3560)
   t39 = concat(extract<63:8>(v3561), (((v3489 == 1) ? 0x1 : 0x0) & ((v3532 == 1) ? 0x1 : 0x0)))
   t40 = zext<?>(v3571)
   t41 = zext<?>(v3574)
   t42 = (v3582 * v3575)
   t43 = (v3584 + v2390)
   t44 = (v3935 & v3933)
   t45 = (0x4 + v3765)
   t46 = (v3944 & v3933)
   t47 = (v3765 >> 0x23)
   t48 = zext<?>(v3968)
   t49 = (v3969 << 0x23)
   t50 = (v3946 - v2910)
   t51 = (v3984 + v3977)
   t52 = (v4055 ^ v4053)
   t53 = (v4057 * v4053)
   t54 = (v4068 >> 0x3c)
   t55 = (v4077 >> 0x20)
   t56 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
   t57 = (v4086 ^ v4064)
   t58 = (v4095 * v4053)
   t59 = (v4102 ^ v3235)
   t60 = (v4124 + v4106)
   t61 = (v4126 * v3588)
   t62 = (v4158 - v4134)
   t63 = (v4210 - v4172)
   t64 = (v4202 * v3767)
   t65 = (v4246 >> 0x23)
   t66 = (v4266 & v4268)
   t67 = concat(0x0, (((~(v4286) & ~(v4290)) == 1) ? 0x1 : 0x0))
   t68 = (v4294 - 0x1)
   t69 = (v4302 & v4268)
   t70 = zext<?>(v4324)
   t71 = zext<?>(v4327)
   t72 = (v4347 + v3767)
   t73 = (v4349 + v4338)
   t74 = (v4325 << 0x23)
   t75 = (v4378 | v4270)
   t76 = zext<?>(v4392)
   t77 = zext<?>(v4400)
   t78 = zext<?>(v4408)
   t79 = (v4365 >> 0x3f)
   t80 = zext<?>(v4423)
   t81 = concat(extract<63:8>(v4424), (extract<7:0>(v4416) & extract<7:0>(v4408)))
   t82 = (v4435 ^ v4433)
   t83 = (v4437 * v4433)
   t84 = (v4448 >> 0x3c)
   t85 = (v4457 >> 0x20)
   t86 = (v4459 >> (zext<64>(extract<7:0>(v4450)) & 0x3f))
   t87 = concat(extract<63:8>(v4424), ((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408)))
   t88 = (v4466 ^ v4444)
   t89 = (v4480 * v4433)
   t90 = (v4493 ^ v4491)
   t91 = (v4495 * v4491)
   t92 = (v4506 >> 0x3c)
   t93 = (v4515 >> 0x20)
   t94 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t95 = (v4524 ^ v4502)
   t96 = (v4531 * v4491)
   t97 = (v4538 ^ v4487)
   t98 = (v4549 ^ v4542)
   t99 = (v4560 ^ v4558)
  t100 = (v4562 * v4558)
  t101 = (v4573 >> 0x3c)
  t102 = (v4582 >> 0x20)
  t103 = (v4584 >> (zext<64>(extract<7:0>(v4575)) & 0x3f))
  t104 = (v4591 ^ v4569)
  t105 = (v4598 * v4558)
  t106 = (v4605 ^ v4487)
  t107 = (v4616 ^ v4609)
  t108 = (v4385 ^ v4625)
  t109 = (v4627 * v4625)
  t110 = (v4638 >> 0x3c)
  t111 = (v4647 >> 0x20)
  t112 = (v4649 >> (zext<64>(extract<7:0>(v4640)) & 0x3f))
  t113 = (v4618 | v4551)
  t114 = (v4656 ^ v4634)
  t115 = (v4670 * v4625)
  t116 = (v4677 ^ v4487)
  t117 = (v4688 ^ v4681)
  t118 = (v4690 | v4663)
  t119 = concat(extract<63:8>(v4487), ((v4702 == 0) ? 0x1 : 0x0))
  t120 = (v4710 ^ v4706)
  t121 = (v4712 * v4706)
  t122 = (v4723 >> 0x3c)
  t123 = (v4732 >> 0x20)
  t124 = (v4734 >> (zext<64>(extract<7:0>(v4725)) & 0x3f))
  t125 = (v4750 ^ v4748)
  t126 = (v4754 * v4748)
  t127 = (v4765 >> 0x3c)
  t128 = (v4774 >> 0x20)
  t129 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
  t130 = (v4741 ^ v4719)
  t131 = (v4790 * v4706)
  t132 = (v4783 ^ v4761)
  t133 = (v4801 * v4748)
  t134 = concat(extract<63:8>(v4424), ~(((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408))))
  t135 = concat(extract<63:8>(v4487), (((v4702 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408)))))
  t136 = concat(extract<63:8>(v4416), (extract<7:0>(v4416) & (((v4702 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408))))))
  t137 = concat(extract<63:8>(v4416), ((extract<7:0>(v4416) & (((v4702 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408))))) ^ (((v4702 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408))))))
  t138 = zext<?>(v4836)
  t139 = (v4808 ^ v4797)
  t140 = (v4877 ^ v4870)
  t141 = concat(extract<63:8>(v4424), ((v4884 == 1) ? 0x1 : 0x0))
  t142 = (v4905 ^ v4903)
  t143 = (v4907 * v4903)
  t144 = (v4918 >> 0x3c)
  t145 = (v4927 >> 0x20)
  t146 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
  t147 = (v4936 ^ v4914)
  t148 = (v4943 * v4903)
  t149 = (v4950 ^ v4797)
  t150 = (v4961 ^ v4954)
  t151 = concat(extract<63:8>(v4719), ((v4968 == 1) ? 0x1 : 0x0))
  t152 = (v4989 ^ v4987)
  t153 = (v4991 * v4987)
  t154 = (v5002 >> 0x3c)
  t155 = (v5011 >> 0x20)
  t156 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
  t157 = (v5020 ^ v4998)
  t158 = (v5027 * v4987)
  t159 = (v5034 ^ v4797)
  t160 = (v5045 ^ v5038)
  t161 = concat(extract<63:8>(v4870), ((v5052 == 1) ? 0x1 : 0x0))
  t162 = (v5073 ^ v5071)
  t163 = (v5075 * v5071)
  t164 = (v5086 >> 0x3c)
  t165 = (v5095 >> 0x20)
  t166 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t167 = (v5104 ^ v5082)
  t168 = (v5111 * v5071)
  t169 = (v5118 ^ v4797)
  t170 = (v5122 - v5129)
  t171 = (v5160 ^ v5158)
  t172 = (v5162 * v5158)
  t173 = (v5173 >> 0x3c)
  t174 = (v5182 >> 0x20)
  t175 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
  t176 = (v5198 + v5150)
  t177 = (v5191 ^ v5169)
  t178 = (v5208 * v5158)
  t179 = (v5221 ^ v5219)
  t180 = (v5223 * v5219)
  t181 = (v5234 >> 0x3c)
  t182 = (v5243 >> 0x20)
  t183 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
  t184 = (v5252 ^ v5230)
  t185 = (v5259 * v5219)
  t186 = zext<?>(v5270)
  t187 = concat(extract<63:8>(v5271), (((v4968 == 1) ? 0x1 : 0x0) & ((v4884 == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v5271), ((((v4968 == 1) ? 0x1 : 0x0) & ((v4884 == 1) ? 0x1 : 0x0)) & ((v5052 == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v5288)
  t190 = (v5358 - v5337)
  t191 = (v5266 ^ v5215)
  t192 = (v5403 ^ v5396)
  t193 = (v5429 ^ v5427)
  t194 = (v5431 * v5427)
  t195 = (v5442 >> 0x3c)
  t196 = (v5451 >> 0x20)
  t197 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
  t198 = (v5460 ^ v5438)
  t199 = (v5467 * v5427)
  t200 = (v5474 ^ v5215)
  t201 = (v5485 ^ v5478)
  t202 = (v5511 ^ v5509)
  t203 = (v5513 * v5509)
  t204 = (v5524 >> 0x3c)
  t205 = (v5533 >> 0x20)
  t206 = (v5535 >> (zext<64>(extract<7:0>(v5526)) & 0x3f))
  t207 = (v5542 ^ v5520)
  t208 = (v5549 * v5509)
  t209 = (v5556 ^ v5215)
  t210 = (v5567 ^ v5560)
  t211 = concat(0x0, ((v5574 == 1) ? 0x1 : 0x0))
  t212 = (v3685 ^ v5593)
  t213 = (v5595 * v5593)
  t214 = (v5606 >> 0x3c)
  t215 = (v5615 >> 0x20)
  t216 = (v5617 >> (zext<64>(extract<7:0>(v5608)) & 0x3f))
  t217 = (v5624 ^ v5602)
  t218 = (v5631 * v5593)
  t219 = (v5638 ^ v5215)
  t220 = (v5642 - v5356)
  t221 = (v6014 + v5966)
  t222 = concat(0x2592d76545ddaa, ((v5492 == 1) ? 0x1 : 0x0))
  t223 = concat(0x2592d76545ddaa, (((v5492 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)))
  t224 = concat(0x2592d76545ddaa, ((((v5492 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) & ((v5574 == 1) ? 0x1 : 0x0)))
  t225 = zext<?>(v6107)
  t226 = (v11288 - v4172)
  t227 = (v11350 + v11342)
  t228 = (v11360 + v3633)
  t229 = (v11352 + v11258)
  t230 = (v11428 * v11430)
  t231 = (v11436 * v11432)
  t232 = (v11442 * v11432)
  t233 = (v11448 - v11430)
  t234 = (v11444 + v11450)
  t235 = (v11438 + v11430)
  t236 = (v11574 * v11548)
  t237 = (v11608 * v11560)
  t238 = concat(extract<63:8>(v11757), (v4835 ^ 0x1))
  t239 = zext<?>(v11767)
  t240 = (v11774 | v11768)
  t241 = (v11810 * v11749)
  t242 = (v11817 + v11739)
  t243 = (v11840 | v3534)
  t244 = (v11849 | v11842)
  t245 = (v11890 * v11872)
  t246 = (v11896 + v11892)
  t247 = (v11898 * v2792)
  t248 = concat(0x0, ((v5492 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((v5492 == 1) ? 0x1 : 0x0) & ((v5574 == 1) ? 0x1 : 0x0)))
  t250 = concat(0x0, ((((v5492 == 1) ? 0x1 : 0x0) & ((v5574 == 1) ? 0x1 : 0x0)) & ((v5410 == 1) ? 0x1 : 0x0)))
  t251 = zext<?>(v12032)
  t252 = concat(0x0, ((v5052 == 1) ? 0x1 : 0x0))
  t253 = concat(0x0, (((v5052 == 1) ? 0x1 : 0x0) & ((v4968 == 1) ? 0x1 : 0x0)))
  t254 = concat(0x0, ((((v5052 == 1) ? 0x1 : 0x0) & ((v4968 == 1) ? 0x1 : 0x0)) & ((v4884 == 1) ? 0x1 : 0x0)))
  t255 = zext<?>(v12051)
  t256 = zext<?>(v12066)
  t257 = zext<?>(v12114)
  t258 = concat(extract<63:8>(v11768), (v11766 | 0x1))
  t259 = zext<?>(v12149)
  t260 = (v12195 * v12175)
  t261 = (v12175 * v12201)
  t262 = extract<127:64>((zext<?>(v12175) * 0xd5c2d7e55c0e4c26))
  t263 = (v12204 + v12197)
  t264 = (v12203 + v12216)
  t265 = ((v12226 + v12208) + zext<?>(v12220))
  t266 = (v12291 | v5405)
  t267 = (v12293 | v5569)
  t268 = concat(0x0, ((v12327 == 0) ? 0x1 : 0x0))
  t269 = zext<?>(v12331)
  t270 = (v12339 | v4963)
  t271 = (v12341 | v4879)
  t272 = concat(0x0, ((v12353 == 0) ? 0x1 : 0x0))
  t273 = concat(0x0, (((v12353 == 0) ? 0x1 : 0x0) | 0x1))
  t274 = zext<?>(v12399)
  t275 = (v12520 * v11426)
  t276 = (v12510 + v12524)
  t277 = -(v12528)
  t278 = (v12522 - v12564)
  t279 = (v18063 - v18067)
  t280 = (v18128 & 0xffffffffffffff00)
  t281 = (v18137 | v18130)
  t282 = (v18146 * v18139)
  t283 = (v18148 - v18152)
  t284 = (v18168 * v18166)
  t285 = (v18166 + v18174)
  t286 = (v18182 + 0x1)
  t287 = (v18106 - v18211)
  t288 = (v18255 + v18247)
  t289 = (v18288 * v11872)
  t290 = (v18294 + v18290)
  t291 = (v18296 * v3283)
  t292 = zext<?>(v18319)
  t293 = concat(extract<63:8>(v18320), (((v3450 == 1) ? 0x1 : 0x0) & ((v3489 == 1) ? 0x1 : 0x0)))
  t294 = zext<?>(v18330)
  t295 = zext<?>(v18335)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v3283)
  t381 = extract<55:48>(v3283)
  t382 = extract<47:40>(v3283)
  t383 = extract<39:32>(v3283)
  t384 = extract<31:24>(v3283)
  t385 = extract<23:16>(v3283)
  t386 = extract<15:8>(v3283)
  t387 = (v3421 - v3428)
  t388 = ((v3450 == 1) ? 0x1 : 0x0)
  t389 = extract<31:0>(v3465)
  t390 = (v3414 - v3474)
  t391 = ((v3489 == 1) ? 0x1 : 0x0)
  t392 = (v3407 - v3510)
  t393 = extract<31:0>(v3504)
  t394 = (((v3489 == 1) ? 0x1 : 0x0) & ((v3532 == 1) ? 0x1 : 0x0))
  t395 = zext<?>(v3570)
  t396 = (v3571 & extract<31:0>(v3465))
  t397 = extract<63:56>(v3575)
  t398 = extract<55:48>(v3575)
  t399 = extract<47:40>(v3575)
  t400 = extract<39:32>(v3575)
  t401 = extract<31:24>(v3574)
  t402 = extract<23:16>(v3574)
  t403 = extract<15:8>(v3574)
  t404 = extract<63:56>(v3614)
  t405 = extract<55:48>(v3614)
  t406 = extract<47:40>(v3614)
  t407 = extract<39:32>(v3614)
  t408 = extract<31:24>(v3614)
  t409 = extract<23:16>(v3614)
  t410 = extract<15:8>(v3614)
  t411 = extract<63:56>(v3646)
  t412 = extract<55:48>(v3646)
  t413 = extract<47:40>(v3646)
  t414 = extract<39:32>(v3646)
  t415 = extract<31:24>(v3646)
  t416 = extract<23:16>(v3646)
  t417 = extract<15:8>(v3646)
  t418 = extract<63:56>(v3659)
  t419 = extract<55:48>(v3659)
  t420 = extract<47:40>(v3659)
  t421 = extract<39:32>(v3659)
  t422 = extract<31:24>(v3659)
  t423 = extract<23:16>(v3659)
  t424 = extract<15:8>(v3659)
  t425 = (v3946 - v3937)
  t426 = (extract<31:0>(v3953) + zext<?>(v3962))
  t427 = extract<63:56>(v4106)
  t428 = extract<55:48>(v4106)
  t429 = extract<47:40>(v4106)
  t430 = extract<39:32>(v4106)
  t431 = extract<31:24>(v4106)
  t432 = extract<23:16>(v4106)
  t433 = extract<15:8>(v4106)
  t434 = extract<63:56>(v4172)
  t435 = extract<55:48>(v4172)
  t436 = extract<47:40>(v4172)
  t437 = extract<39:32>(v4172)
  t438 = extract<31:24>(v4172)
  t439 = extract<23:16>(v4172)
  t440 = extract<15:8>(v4172)
  t441 = extract<63:56>(v4212)
  t442 = extract<55:48>(v4212)
  t443 = extract<47:40>(v4212)
  t444 = extract<39:32>(v4212)
  t445 = extract<31:24>(v4212)
  t446 = extract<23:16>(v4212)
  t447 = extract<15:8>(v4212)
  t448 = extract<63:56>(v3767)
  t449 = extract<55:48>(v3767)
  t450 = extract<47:40>(v3767)
  t451 = extract<39:32>(v3767)
  t452 = extract<31:24>(v3767)
  t453 = extract<23:16>(v3767)
  t454 = extract<15:8>(v3767)
  t455 = -(v4270)
  t456 = (v4309 - v4270)
  t457 = extract<31:0>((v4292 + v4248))
  t458 = ((extract<31:0>(v4292) + extract<31:0>(v4248)) + zext<?>(v4318))
  t459 = extract<63:56>(v4357)
  t460 = extract<55:48>(v4357)
  t461 = extract<47:40>(v4357)
  t462 = extract<39:32>(v4357)
  t463 = extract<31:24>(v4357)
  t464 = extract<23:16>(v4357)
  t465 = extract<15:8>(v4357)
  t466 = (v4327 - 0x1)
  t467 = (v4392 >> 0x1c)
  t468 = (v4400 & 0x1)
  t469 = extract<31:0>(v4416)
  t470 = ((extract<7:0>(v4416) & (((v4702 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408))))) ^ (((v4702 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4416) & extract<7:0>(v4408)) ^ extract<7:0>(v4408)))))
  t471 = zext<?>(v4835)
  t472 = extract<31:24>(v4836)
  t473 = extract<23:16>(v4836)
  t474 = extract<15:8>(v4836)
  t475 = extract<63:56>(v4879)
  t476 = extract<55:48>(v4879)
  t477 = extract<47:40>(v4879)
  t478 = extract<39:32>(v4879)
  t479 = extract<31:24>(v4879)
  t480 = extract<23:16>(v4879)
  t481 = extract<15:8>(v4879)
  t482 = ((v4884 == 1) ? 0x1 : 0x0)
  t483 = extract<63:56>(v4963)
  t484 = extract<55:48>(v4963)
  t485 = extract<47:40>(v4963)
  t486 = extract<39:32>(v4963)
  t487 = extract<31:24>(v4963)
  t488 = extract<23:16>(v4963)
  t489 = extract<15:8>(v4963)
  t490 = ((v4968 == 1) ? 0x1 : 0x0)
  t491 = extract<63:56>(v5047)
  t492 = extract<55:48>(v5047)
  t493 = extract<47:40>(v5047)
  t494 = extract<39:32>(v5047)
  t495 = extract<31:24>(v5047)
  t496 = extract<23:16>(v5047)
  t497 = extract<15:8>(v5047)
  t498 = ((v5052 == 1) ? 0x1 : 0x0)
  t499 = extract<31:0>(v4981)
  t500 = ((((v4968 == 1) ? 0x1 : 0x0) & ((v4884 == 1) ? 0x1 : 0x0)) & ((v5052 == 1) ? 0x1 : 0x0))
  t501 = zext<?>(v5287)
  t502 = extract<63:56>(v5337)
  t503 = extract<55:48>(v5337)
  t504 = extract<47:40>(v5337)
  t505 = extract<39:32>(v5337)
  t506 = extract<31:24>(v5337)
  t507 = extract<23:16>(v5337)
  t508 = extract<15:8>(v5337)
  t509 = extract<63:56>(v5405)
  t510 = extract<55:48>(v5405)
  t511 = extract<47:40>(v5405)
  t512 = extract<39:32>(v5405)
  t513 = extract<31:24>(v5405)
  t514 = extract<23:16>(v5405)
  t515 = extract<15:8>(v5405)
  t516 = extract<63:56>(v5487)
  t517 = extract<55:48>(v5487)
  t518 = extract<47:40>(v5487)
  t519 = extract<39:32>(v5487)
  t520 = extract<31:24>(v5487)
  t521 = extract<23:16>(v5487)
  t522 = extract<15:8>(v5487)
  t523 = extract<63:56>(v5569)
  t524 = extract<55:48>(v5569)
  t525 = extract<47:40>(v5569)
  t526 = extract<39:32>(v5569)
  t527 = extract<31:24>(v5569)
  t528 = extract<23:16>(v5569)
  t529 = extract<15:8>(v5569)
  t530 = ((v5574 == 1) ? 0x1 : 0x0)
  t531 = ((((v5492 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) & ((v5574 == 1) ? 0x1 : 0x0))
  t532 = zext<?>(v6106)
  t533 = extract<63:56>(v11407)
  t534 = extract<55:48>(v11407)
  t535 = extract<47:40>(v11407)
  t536 = extract<39:32>(v11407)
  t537 = extract<31:24>(v11407)
  t538 = extract<23:16>(v11407)
  t539 = extract<15:8>(v11407)
  t540 = extract<63:56>(v11527)
  t541 = extract<55:48>(v11527)
  t542 = extract<47:40>(v11527)
  t543 = extract<39:32>(v11527)
  t544 = extract<31:24>(v11527)
  t545 = extract<23:16>(v11527)
  t546 = extract<15:8>(v11527)
  t547 = extract<63:56>(v11655)
  t548 = extract<55:48>(v11655)
  t549 = extract<47:40>(v11655)
  t550 = extract<39:32>(v11655)
  t551 = extract<31:24>(v11655)
  t552 = extract<23:16>(v11655)
  t553 = extract<15:8>(v11655)
  t554 = (v4835 ^ 0x1)
  t555 = zext<?>(v11766)
  t556 = extract<63:56>(v11821)
  t557 = extract<55:48>(v11821)
  t558 = extract<47:40>(v11821)
  t559 = extract<39:32>(v11821)
  t560 = extract<31:24>(v11821)
  t561 = extract<23:16>(v11821)
  t562 = extract<15:8>(v11821)
  t563 = extract<63:56>(v11872)
  t564 = extract<55:48>(v11872)
  t565 = extract<47:40>(v11872)
  t566 = extract<39:32>(v11872)
  t567 = extract<31:24>(v11872)
  t568 = extract<23:16>(v11872)
  t569 = extract<15:8>(v11872)
  t570 = extract<63:56>(v11906)
  t571 = extract<55:48>(v11906)
  t572 = extract<47:40>(v11906)
  t573 = extract<39:32>(v11906)
  t574 = extract<31:24>(v11906)
  t575 = extract<23:16>(v11906)
  t576 = extract<15:8>(v11906)
  t577 = extract<31:0>(v12025)
  t578 = extract<31:0>(v12044)
  t579 = ((((v5492 == 1) ? 0x1 : 0x0) & ((v5574 == 1) ? 0x1 : 0x0)) & ((v5410 == 1) ? 0x1 : 0x0))
  t580 = zext<?>(v12065)
  t581 = ((((v5052 == 1) ? 0x1 : 0x0) & ((v4968 == 1) ? 0x1 : 0x0)) & ((v4884 == 1) ? 0x1 : 0x0))
  t582 = zext<?>(v12113)
  t583 = (v11766 | 0x1)
  t584 = zext<?>(v12148)
  t585 = (extract<31:0>(v12329) | 0x1)
  t586 = (((v12353 == 0) ? 0x1 : 0x0) | 0x1)
  t587 = zext<?>(v12398)
  t588 = extract<63:56>(v12700)
  t589 = extract<55:48>(v12700)
  t590 = extract<47:40>(v12700)
  t591 = extract<39:32>(v12700)
  t592 = extract<31:24>(v12700)
  t593 = extract<23:16>(v12700)
  t594 = extract<15:8>(v12700)
  t595 = extract<63:56>(v18083)
  t596 = extract<55:48>(v18083)
  t597 = extract<47:40>(v18083)
  t598 = extract<39:32>(v18083)
  t599 = extract<31:24>(v18083)
  t600 = extract<23:16>(v18083)
  t601 = extract<15:8>(v18083)
  t602 = extract<63:56>(v18269)
  t603 = extract<55:48>(v18269)
  t604 = extract<47:40>(v18269)
  t605 = extract<39:32>(v18269)
  t606 = extract<31:24>(v18269)
  t607 = extract<23:16>(v18269)
  t608 = extract<15:8>(v18269)
  t609 = extract<63:56>(v18304)
  t610 = extract<55:48>(v18304)
  t611 = extract<47:40>(v18304)
  t612 = extract<39:32>(v18304)
  t613 = extract<31:24>(v18304)
  t614 = extract<23:16>(v18304)
  t615 = extract<15:8>(v18304)
  t616 = (((v3450 == 1) ? 0x1 : 0x0) & ((v3489 == 1) ? 0x1 : 0x0))
  t617 = zext<?>(v18329)
  t618 = (extract<31:0>(v18333) & v18330)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cad553: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14181b057: mov rbp, rsp
    rbp = v2770;

    // 0x14181b05a: sub rsp, 0x3d0
    rsp = 0x7fff001fea60;

    // 0x14181b061: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14181b069: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14181b0af: mov rdx, rsi
    rdx = v2863;

    // 0x14181b0b9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14181b0d9: mov rcx, r8
    rcx = v2910;

    // 0x14181b0f0: add r9, rax
    r9 = v2891;

    // 0x14181b0fd: mov rcx, rsi
    rcx = v2878;

    // 0x14181b111: mov rax, rsi
    rax = v2955;

    // 0x14181b117: mov rdi, rax
    rdi = v2966;

    // 0x14181b12c: mov rax, rcx
    rax = v2948;

    // 0x14181b132: mov r14, rdx
    r14 = v2990;

    // 0x14181b135: add rax, rdi
    rax = v2971;

    // 0x14181b145: lea rsi, [rax + rdi]
    rsi = v3004;

    // 0x14181b14c: add rdi, rdi
    rdi = v3016;

    // 0x14181b14f: mov rcx, rsi
    rcx = v3014;

    // 0x14181b152: sub rsi, rdi
    rsi = v3014;

    // 0x14181b155: mov rdi, rax
    rdi = v2996;

    // 0x14181b16d: mov r10, rax
    r10 = v2996;

    // 0x14181b197: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14181b1b0: mov rdi, rcx
    rdi = v3151;

    // 0x14181b1b3: mov r10, rcx
    r10 = v3151;

    // 0x14181b1b6: xor rdi, rax
    rdi = t1;

    // 0x14181b1b9: imul rdi, rax
    rdi = t2;

    // 0x14181b1bd: mov rcx, rdi
    rcx = v3174;

    // 0x14181b1c0: shr rcx, 0x3c
    rcx = t3;

    // 0x14181b1c4: mov rdx, rdi
    rdx = v3174;

    // 0x14181b1c7: shr rdx, 0x20
    rdx = t4;

    // 0x14181b1cb: shr rdx, cl
    rdx = t5;

    // 0x14181b1dc: xor rdx, rdi
    rdx = t6;

    // 0x14181b1df: imul rdx, rax
    rdx = t7;

    // 0x14181b1ed: mov rsi, r10
    rsi = v3165;

    // 0x14181b1f0: xor r10, rdi
    r10 = t8;

    // 0x14181b1f3: imul r10, rdi
    r10 = t9;

    // 0x14181b1f7: mov rcx, r10
    rcx = v3250;

    // 0x14181b1fa: shr rcx, 0x3c
    rcx = t10;

    // 0x14181b1fe: mov rax, r10
    rax = v3250;

    // 0x14181b201: shr rax, 0x20
    rax = t11;

    // 0x14181b205: shr rax, cl
    rax = t12;

    // 0x14181b212: mov rbx, rsi
    rbx = v3241;

    // 0x14181b215: mov r13, rsi
    r13 = v3241;

    // 0x14181b218: xor rbx, r11
    rbx = t13;

    // 0x14181b21b: imul rbx, r11
    rbx = t14;

    // 0x14181b21f: mov rcx, rbx
    rcx = v3292;

    // 0x14181b222: shr rcx, 0x3c
    rcx = t15;

    // 0x14181b226: mov rsi, rbx
    rsi = v3292;

    // 0x14181b229: shr rsi, 0x20
    rsi = t16;

    // 0x14181b22d: shr rsi, cl
    rsi = t17;

    // 0x14181b230: xor rax, r10
    rax = t18;

    // 0x14181b233: imul rax, rdi
    rax = t19;

    // 0x14181b237: xor rsi, rbx
    rsi = t20;

    // 0x14181b23a: imul rsi, r11
    rsi = t21;

    // 0x14181b248: mov r10, r13
    r10 = v3283;

    // 0x14181b24b: mov rbx, r13
    rbx = v3283;

    // 0x14181b255: xor r10, rdi
    r10 = t22;

    // 0x14181b258: imul r10, rdi
    r10 = t23;

    // 0x14181b25c: mov rcx, r10
    rcx = v3367;

    // 0x14181b25f: shr rcx, 0x3c
    rcx = t24;

    // 0x14181b263: mov r11, r10
    r11 = v3367;

    // 0x14181b266: shr r11, 0x20
    r11 = t25;

    // 0x14181b26a: shr r11, cl
    r11 = t26;

    // 0x14181b26d: xor r11, r10
    r11 = t27;

    // 0x14181b270: imul r11, rdi
    r11 = t28;

    // 0x14181b274: xor rax, rdx
    rax = t29;

    // 0x14181b277: xor rsi, rdx
    rsi = t30;

    // 0x14181b27a: xor r11, rdx
    r11 = t31;

    // 0x14181b28f: setne r10b
    r10 = t32;

    // 0x14181b29a: sete dil
    rdi = t33;

    // 0x14181b2b4: setne r10b
    r10 = t34;

    // 0x14181b2bf: sete r10b
    r10 = t35;

    // 0x14181b2d9: setne r11b
    r11 = t36;

    // 0x14181b2e4: sete sil
    rsi = t37;

    // 0x14181b2ef: mov eax, r10d
    rax = t38;

    // 0x14181b2f2: and al, sil
    rax = t39;

    // 0x14181b2f5: movzx ecx, al
    rcx = t40;

    // 0x14181b2f8: and ecx, edi
    rcx = t41;

    // 0x14181b304: imul rax, rcx
    rax = t42;

    // 0x14181b308: mov r10, rcx
    r10 = v3575;

    // 0x14181b312: mov rdi, r12
    rdi = v2673;

    // 0x14181b31c: add rax, qword ptr [r12 + 0xc0]
    rax = t43;

    // 0x14181b32b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14181b336: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14181b342: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14181b35a: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x14181b3a7: mov rcx, qword ptr [rdi + 0xf8]
    rcx = v2053;

    // 0x14181b3ae: mov r13, qword ptr [rdi + 0x100]
    r13 = v2055;

    // 0x14181b407: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x14181b465: mov rdi, rcx
    rdi = v3765;

    // 0x14181b468: and rdi, r11
    rdi = t44;

    // 0x14181b46b: lea r9, [rcx + 4]
    r9 = t45;

    // 0x14181b46f: and r9, r11
    r9 = t46;

    // 0x14181b472: shr rcx, 0x23
    rcx = t47;

    // 0x14181b479: adc ecx, 0
    rcx = t48;

    // 0x14181b47c: shl rcx, 0x23
    rcx = t49;

    // 0x14181b480: sub r9, r8
    r9 = t50;

    // 0x14181b483: add r9, rcx
    r9 = t51;

    // 0x14181b496: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2863;

    // 0x14181b4a1: add r8, r9
    r8 = v2910;

    // 0x14181b4a4: sub rcx, r9
    rcx = v4009;

    // 0x14181b4c2: mov r9, rbx
    r9 = v3347;

    // 0x14181b4c5: xor r9, rdi
    r9 = t52;

    // 0x14181b4c8: imul r9, rdi
    r9 = t53;

    // 0x14181b4cc: mov rcx, r9
    rcx = v4064;

    // 0x14181b4cf: shr rcx, 0x3c
    rcx = t54;

    // 0x14181b4d3: mov r11, r9
    r11 = v4064;

    // 0x14181b4d6: shr r11, 0x20
    r11 = t55;

    // 0x14181b4da: shr r11, cl
    r11 = t56;

    // 0x14181b4e1: xor r11, r9
    r11 = t57;

    // 0x14181b4e4: imul r11, rdi
    r11 = t58;

    // 0x14181b4e8: xor r11, rdx
    r11 = t59;

    // 0x14181b4fc: add rcx, r11
    rcx = t60;

    // 0x14181b4ff: imul rcx, r10
    rcx = t61;

    // 0x14181b51a: sub rdi, rcx
    rdi = t62;

    // 0x14181b521: add rdi, rcx
    rdi = v4134;

    // 0x14181b54f: sub rax, rdi
    rax = t63;

    // 0x14181b55a: imul rdx, r13
    rdx = t64;

    // 0x14181b55e: mov rdi, rdx
    rdi = v4242;

    // 0x14181b561: shr rdi, 0x23
    rdi = t65;

    // 0x14181b569: lea rcx, [rdx + rsi]
    rcx = v4242;

    // 0x14181b577: and rcx, r10
    rcx = t66;

    // 0x14181b580: seta r8b
    r8 = t67;

    // 0x14181b584: add rdx, rsi
    rdx = v4242;

    // 0x14181b587: dec rdx
    rdx = t68;

    // 0x14181b58a: and rdx, r10
    rdx = t69;

    // 0x14181b590: lea esi, [r8 + rdi]
    rsi = t70;

    // 0x14181b594: adc r8d, edi
    r8 = t71;

    // 0x14181b5a4: mov rax, r14
    rax = v3843;

    // 0x14181b5b1: add rdi, r13
    rdi = t72;

    // 0x14181b5b4: add rdi, rdx
    rdi = t73;

    // 0x14181b5b7: mov rdx, rdi
    rdx = v4357;

    // 0x14181b5c1: shl rsi, 0x23
    rsi = t74;

    // 0x14181b5c5: or rsi, rcx
    rsi = t75;

    // 0x14181b5c8: dec r8d
    r8 = t76;

    // 0x14181b5cb: shr r8d, 0x1c
    r8 = t77;

    // 0x14181b5cf: and r8d, 1
    r8 = t78;

    // 0x14181b5d3: shr rdx, 0x3f
    rdx = t79;

    // 0x14181b5d7: mov ebx, edx
    rbx = t80;

    // 0x14181b5d9: and bl, r8b
    rbx = t81;

    // 0x14181b5e6: mov r10, rsi
    r10 = v4385;

    // 0x14181b5e9: xor r10, r9
    r10 = t82;

    // 0x14181b5ec: imul r10, r9
    r10 = t83;

    // 0x14181b5f0: mov rcx, r10
    rcx = v4444;

    // 0x14181b5f3: shr rcx, 0x3c
    rcx = t84;

    // 0x14181b5f7: mov rdi, r10
    rdi = v4444;

    // 0x14181b5fa: shr rdi, 0x20
    rdi = t85;

    // 0x14181b5fe: shr rdi, cl
    rdi = t86;

    // 0x14181b601: xor bl, r8b
    rbx = t87;

    // 0x14181b604: xor rdi, r10
    rdi = t88;

    // 0x14181b607: imul rdi, r9
    rdi = t89;

    // 0x14181b615: mov r9, rsi
    r9 = v4385;

    // 0x14181b618: xor r9, r8
    r9 = t90;

    // 0x14181b61b: imul r9, r8
    r9 = t91;

    // 0x14181b61f: mov rcx, r9
    rcx = v4502;

    // 0x14181b622: shr rcx, 0x3c
    rcx = t92;

    // 0x14181b626: mov r10, r9
    r10 = v4502;

    // 0x14181b629: shr r10, 0x20
    r10 = t93;

    // 0x14181b62d: shr r10, cl
    r10 = t94;

    // 0x14181b630: xor r10, r9
    r10 = t95;

    // 0x14181b633: imul r10, r8
    r10 = t96;

    // 0x14181b637: xor r10, rdi
    r10 = t97;

    // 0x14181b644: xor r8, r10
    r8 = t98;

    // 0x14181b651: mov r10, rsi
    r10 = v4385;

    // 0x14181b654: xor r10, r9
    r10 = t99;

    // 0x14181b657: imul r10, r9
    r10 = t100;

    // 0x14181b65b: mov rcx, r10
    rcx = v4569;

    // 0x14181b65e: shr rcx, 0x3c
    rcx = t101;

    // 0x14181b662: mov r11, r10
    r11 = v4569;

    // 0x14181b665: shr r11, 0x20
    r11 = t102;

    // 0x14181b669: shr r11, cl
    r11 = t103;

    // 0x14181b66c: xor r11, r10
    r11 = t104;

    // 0x14181b66f: imul r11, r9
    r11 = t105;

    // 0x14181b673: xor r11, rdi
    r11 = t106;

    // 0x14181b680: xor r9, r11
    r9 = t107;

    // 0x14181b68d: xor rsi, r10
    rsi = t108;

    // 0x14181b690: imul rsi, r10
    rsi = t109;

    // 0x14181b694: mov rcx, rsi
    rcx = v4634;

    // 0x14181b697: shr rcx, 0x3c
    rcx = t110;

    // 0x14181b69b: mov r11, rsi
    r11 = v4634;

    // 0x14181b69e: shr r11, 0x20
    r11 = t111;

    // 0x14181b6a2: shr r11, cl
    r11 = t112;

    // 0x14181b6a5: or r9, r8
    r9 = t113;

    // 0x14181b6a8: xor r11, rsi
    r11 = t114;

    // 0x14181b6ab: imul r11, r10
    r11 = t115;

    // 0x14181b6af: xor r11, rdi
    r11 = t116;

    // 0x14181b6bc: xor rcx, r11
    rcx = t117;

    // 0x14181b6bf: or rcx, r9
    rcx = t118;

    // 0x14181b6c2: setne dil
    rdi = t119;

    // 0x14181b6d0: mov r14, qword ptr [rbp - 0x150]
    r14 = v3659;

    // 0x14181b6d7: mov r9, r14
    r9 = v4708;

    // 0x14181b6da: xor r9, r8
    r9 = t120;

    // 0x14181b6dd: imul r9, r8
    r9 = t121;

    // 0x14181b6e1: mov rcx, r9
    rcx = v4719;

    // 0x14181b6e4: shr rcx, 0x3c
    rcx = t122;

    // 0x14181b6e8: mov rsi, r9
    rsi = v4719;

    // 0x14181b6eb: shr rsi, 0x20
    rsi = t123;

    // 0x14181b6ef: shr rsi, cl
    rsi = t124;

    // 0x14181b6fc: mov r11, r14
    r11 = v4708;

    // 0x14181b6ff: mov r13, r14
    r13 = v4708;

    // 0x14181b702: xor r11, r10
    r11 = t125;

    // 0x14181b705: imul r11, r10
    r11 = t126;

    // 0x14181b709: mov rcx, r11
    rcx = v4761;

    // 0x14181b70c: shr rcx, 0x3c
    rcx = t127;

    // 0x14181b710: mov r14, r11
    r14 = v4761;

    // 0x14181b713: shr r14, 0x20
    r14 = t128;

    // 0x14181b717: shr r14, cl
    r14 = t129;

    // 0x14181b71a: xor rsi, r9
    rsi = t130;

    // 0x14181b71d: imul rsi, r8
    rsi = t131;

    // 0x14181b721: xor r14, r11
    r14 = t132;

    // 0x14181b724: imul r14, r10
    r14 = t133;

    // 0x14181b728: not bl
    rbx = t134;

    // 0x14181b72a: and dil, bl
    rdi = t135;

    // 0x14181b72d: and dl, dil
    rdx = t136;

    // 0x14181b730: xor dl, dil
    rdx = t137;

    // 0x14181b733: movzx ecx, dl
    rcx = t138;

    // 0x14181b746: mov r10, qword ptr [rbp - 0x18]
    r10 = v4212;

    // 0x14181b74e: xor r14, rsi
    r14 = t139;

    // 0x14181b75b: xor rcx, r14
    rcx = t140;

    // 0x14181b765: sete bl
    rbx = t141;

    // 0x14181b775: mov rdx, r13
    rdx = v4752;

    // 0x14181b778: xor rdx, r8
    rdx = t142;

    // 0x14181b77b: imul rdx, r8
    rdx = t143;

    // 0x14181b77f: mov rcx, rdx
    rcx = v4914;

    // 0x14181b782: shr rcx, 0x3c
    rcx = t144;

    // 0x14181b786: mov rdi, rdx
    rdi = v4914;

    // 0x14181b789: shr rdi, 0x20
    rdi = t145;

    // 0x14181b78d: shr rdi, cl
    rdi = t146;

    // 0x14181b790: xor rdi, rdx
    rdi = t147;

    // 0x14181b793: imul rdi, r8
    rdi = t148;

    // 0x14181b797: xor rdi, rsi
    rdi = t149;

    // 0x14181b7a4: xor rcx, rdi
    rcx = t150;

    // 0x14181b7ae: sete r9b
    r9 = t151;

    // 0x14181b7c0: mov rdi, r13
    rdi = v4752;

    // 0x14181b7c3: xor rdi, rdx
    rdi = t152;

    // 0x14181b7c6: imul rdi, rdx
    rdi = t153;

    // 0x14181b7ca: mov rcx, rdi
    rcx = v4998;

    // 0x14181b7cd: shr rcx, 0x3c
    rcx = t154;

    // 0x14181b7d1: mov r8, rdi
    r8 = v4998;

    // 0x14181b7d4: shr r8, 0x20
    r8 = t155;

    // 0x14181b7d8: shr r8, cl
    r8 = t156;

    // 0x14181b7db: xor r8, rdi
    r8 = t157;

    // 0x14181b7de: imul r8, rdx
    r8 = t158;

    // 0x14181b7e2: xor r8, rsi
    r8 = t159;

    // 0x14181b7ef: xor rcx, r8
    rcx = t160;

    // 0x14181b7f9: sete r14b
    r14 = t161;

    // 0x14181b80b: mov r8, r13
    r8 = v4752;

    // 0x14181b80e: xor r8, rdx
    r8 = t162;

    // 0x14181b811: imul r8, rdx
    r8 = t163;

    // 0x14181b815: mov rcx, r8
    rcx = v5082;

    // 0x14181b818: shr rcx, 0x3c
    rcx = t164;

    // 0x14181b81c: mov rdi, r8
    rdi = v5082;

    // 0x14181b81f: shr rdi, 0x20
    rdi = t165;

    // 0x14181b823: shr rdi, cl
    rdi = t166;

    // 0x14181b826: xor rdi, r8
    rdi = t167;

    // 0x14181b829: imul rdi, rdx
    rdi = t168;

    // 0x14181b82d: xor rdi, rsi
    rdi = t169;

    // 0x14181b830: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4172;

    // 0x14181b837: sub rdi, r11
    rdi = t170;

    // 0x14181b83e: sub rdi, r10
    rdi = v5131;

    // 0x14181b84b: mov r8, r12
    r8 = v3685;

    // 0x14181b84e: xor r8, rsi
    r8 = t171;

    // 0x14181b851: imul r8, rsi
    r8 = t172;

    // 0x14181b855: mov rcx, r8
    rcx = v5169;

    // 0x14181b858: shr rcx, 0x3c
    rcx = t173;

    // 0x14181b85c: mov rdx, r8
    rdx = v5169;

    // 0x14181b85f: shr rdx, 0x20
    rdx = t174;

    // 0x14181b863: shr rdx, cl
    rdx = t175;

    // 0x14181b870: add r13, rdi
    r13 = t176;

    // 0x14181b873: xor rdx, r8
    rdx = t177;

    // 0x14181b876: imul rdx, rsi
    rdx = t178;

    // 0x14181b884: mov rdi, r12
    rdi = v3685;

    // 0x14181b887: xor rdi, rsi
    rdi = t179;

    // 0x14181b88a: imul rdi, rsi
    rdi = t180;

    // 0x14181b88e: mov rcx, rdi
    rcx = v5230;

    // 0x14181b891: shr rcx, 0x3c
    rcx = t181;

    // 0x14181b895: mov r8, rdi
    r8 = v5230;

    // 0x14181b898: shr r8, 0x20
    r8 = t182;

    // 0x14181b89c: shr r8, cl
    r8 = t183;

    // 0x14181b89f: xor r8, rdi
    r8 = t184;

    // 0x14181b8a2: imul r8, rsi
    r8 = t185;

    // 0x14181b8a6: mov ecx, r9d
    rcx = t186;

    // 0x14181b8a9: and cl, bl
    rcx = t187;

    // 0x14181b8ab: and cl, r14b
    rcx = t188;

    // 0x14181b8ae: movzx ecx, cl
    rcx = t189;

    // 0x14181b8bb: mov r14, r13
    r14 = v5200;

    // 0x14181b8d5: add rdi, r11
    rdi = v5129;

    // 0x14181b8df: mov rbx, r11
    rbx = v5129;

    // 0x14181b8ec: sub r11, rdi
    r11 = t190;

    // 0x14181b904: xor r8, rdx
    r8 = t191;

    // 0x14181b911: xor rcx, r8
    rcx = t192;

    // 0x14181b92c: mov rdi, r12
    rdi = v3685;

    // 0x14181b92f: xor rdi, rsi
    rdi = t193;

    // 0x14181b932: imul rdi, rsi
    rdi = t194;

    // 0x14181b936: mov rcx, rdi
    rcx = v5438;

    // 0x14181b939: shr rcx, 0x3c
    rcx = t195;

    // 0x14181b93d: mov r8, rdi
    r8 = v5438;

    // 0x14181b940: shr r8, 0x20
    r8 = t196;

    // 0x14181b944: shr r8, cl
    r8 = t197;

    // 0x14181b947: xor r8, rdi
    r8 = t198;

    // 0x14181b94a: imul r8, rsi
    r8 = t199;

    // 0x14181b94e: xor r8, rdx
    r8 = t200;

    // 0x14181b95b: xor rcx, r8
    rcx = t201;

    // 0x14181b976: mov rdi, r12
    rdi = v3685;

    // 0x14181b979: xor rdi, rsi
    rdi = t202;

    // 0x14181b97c: imul rdi, rsi
    rdi = t203;

    // 0x14181b980: mov rcx, rdi
    rcx = v5520;

    // 0x14181b983: shr rcx, 0x3c
    rcx = t204;

    // 0x14181b987: mov r8, rdi
    r8 = v5520;

    // 0x14181b98a: shr r8, 0x20
    r8 = t205;

    // 0x14181b98e: shr r8, cl
    r8 = t206;

    // 0x14181b991: xor r8, rdi
    r8 = t207;

    // 0x14181b994: imul r8, rsi
    r8 = t208;

    // 0x14181b998: xor r8, rdx
    r8 = t209;

    // 0x14181b9a5: xor rcx, r8
    rcx = t210;

    // 0x14181b9af: sete r15b
    r15 = t211;

    // 0x14181b9c1: xor r12, rdi
    r12 = t212;

    // 0x14181b9c4: imul r12, rdi
    r12 = t213;

    // 0x14181b9c8: mov rcx, r12
    rcx = v5602;

    // 0x14181b9cb: shr rcx, 0x3c
    rcx = t214;

    // 0x14181b9cf: mov rsi, r12
    rsi = v5602;

    // 0x14181b9d2: shr rsi, 0x20
    rsi = t215;

    // 0x14181b9d6: shr rsi, cl
    rsi = t216;

    // 0x14181b9d9: xor rsi, r12
    rsi = t217;

    // 0x14181b9dc: imul rsi, rdi
    rsi = t218;

    // 0x14181b9e0: xor rsi, rdx
    rsi = t219;

    // 0x14181b9e3: mov r13, qword ptr [rbp - 0x98]
    r13 = v3726;

    // 0x14181b9ea: mov rax, r13
    rax = v5649;

    // 0x14181b9fb: mov rcx, r13
    rcx = v5649;

    // 0x14181ba18: mov rcx, r13
    rcx = v5649;

    // 0x14181ba2b: mov rax, r13
    rax = v5649;

    // 0x14181ba45: mov rax, r13
    rax = v5649;

    // 0x14181ba57: or rcx, rax
    rcx = v5818;

    // 0x14181ba67: mov r10, r13
    r10 = v5649;

    // 0x14181ba6a: mov r9, r13
    r9 = v5649;

    // 0x14181ba71: or r10, rcx
    r10 = v5834;

    // 0x14181ba74: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3713;

    // 0x14181ba78: mov rax, rdx
    rax = v5859;

    // 0x14181ba97: or r10, rax
    r10 = v5881;

    // 0x14181ba9a: mov r13, r10
    r13 = v5897;

    // 0x14181ba9d: mov rax, r9
    rax = v5843;

    // 0x14181baa5: mov r12, rdx
    r12 = v5859;

    // 0x14181baa8: mov r10, rax
    r10 = v5908;

    // 0x14181babc: or r13, rax
    r13 = v5919;

    // 0x14181babf: sub rsi, rbx
    rsi = t220;

    // 0x14181bac2: sub rsi, qword ptr [rbp - 0x18]
    rsi = v5942;

    // 0x14181bac6: sub rsi, r14
    rsi = v5950;

    // 0x14181bac9: sub rsi, r11
    rsi = v5958;

    // 0x14181bad6: mov rdx, r13
    rdx = v5935;

    // 0x14181bad9: xor rdx, rax
    rdx = v5974;

    // 0x14181bae0: mov rcx, rdx
    rcx = v5985;

    // 0x14181bae7: mov r11, rdx
    r11 = v5985;

    // 0x14181bafb: add rcx, rsi
    rcx = t221;

    // 0x14181bafe: mov rbx, rcx
    rbx = v6016;

    // 0x14181bb08: mov r14, r11
    r14 = v6033;

    // 0x14181bb15: mov rdx, r13
    rdx = v5935;

    // 0x14181bb18: xor rdx, rax
    rdx = v6039;

    // 0x14181bb1f: mov rcx, rdx
    rcx = v6050;

    // 0x14181bb26: mov rsi, rdx
    rsi = v6050;

    // 0x14181bb37: mov al, byte ptr [rbp - 0xe0]
    rax = t222;

    // 0x14181bb3d: and al, byte ptr [rbp - 0xe8]
    rax = t223;

    // 0x14181bb43: and al, r15b
    rax = t224;

    // 0x14181bb46: movzx eax, al
    rax = t225;

    // 0x14181bb49: mov r11, qword ptr [rbp - 0x90]
    r11 = v3879;

    // 0x14181bb65: mov rax, r12
    rax = v5915;

    // 0x14181bbaf: mov rdx, r13
    rdx = v5935;

    // 0x14181bbb2: xor rdx, rax
    rdx = v6218;

    // 0x14181bbb9: mov rcx, rdx
    rcx = v6240;

    // 0x14181bbc0: mov rsi, rdx
    rsi = v6240;

    // 0x14181bbf5: mov rdx, r13
    rdx = v5935;

    // 0x14181bbf8: xor rdx, rax
    rdx = v6310;

    // 0x14181bbff: mov rcx, rdx
    rcx = v6321;

    // 0x14181bc06: mov rsi, rdx
    rsi = v6321;

    // 0x14181bc3a: mov rax, r9
    rax = v5843;

    // 0x14181bc48: mov r15, r12
    r15 = v5915;

    // 0x14181bc6a: mov rax, r9
    rax = v5843;

    // 0x14181bc83: mov rcx, r9
    rcx = v5843;

    // 0x14181bca5: mov r10, qword ptr [rbp - 0x38]
    r10 = v3700;

    // 0x14181bcaf: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x14181bcc6: mov r14, rcx
    r14 = v6603;

    // 0x14181bcd5: or r15, rcx
    r15 = v6626;

    // 0x14181bcd8: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x14181bce6: mov rcx, r12
    rcx = v5915;

    // 0x14181bd42: or r15, rax
    r15 = v6780;

    // 0x14181bd45: mov rsi, r10
    rsi = v6565;

    // 0x14181bd4c: mov rax, r14
    rax = v6607;

    // 0x14181bd4f: mov r12, r14
    r12 = v6607;

    // 0x14181bd5f: mov rsi, rdx
    rsi = v6833;

    // 0x14181bd70: or r15, rsi
    r15 = v6848;

    // 0x14181bd76: mov rcx, r11
    rcx = v6678;

    // 0x14181bd88: mov r8, r10
    r8 = v6565;

    // 0x14181bd8f: mov rcx, r11
    rcx = v6678;

    // 0x14181bde2: or r15, rax
    r15 = v7031;

    // 0x14181bde5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3687;

    // 0x14181bdec: mov rcx, rdx
    rcx = v7054;

    // 0x14181bdf3: mov rax, r11
    rax = v6678;

    // 0x14181be03: mov rcx, r9
    rcx = v7084;

    // 0x14181be1e: or r15, rcx
    r15 = v7099;

    // 0x14181be29: mov rcx, rdx
    rcx = v7054;

    // 0x14181be30: mov r14, r11
    r14 = v6678;

    // 0x14181be65: or r15, rax
    r15 = v7218;

    // 0x14181be68: mov r9, r10
    r9 = v6565;

    // 0x14181be6b: mov r8, r10
    r8 = v6565;

    // 0x14181be72: mov rax, r12
    rax = v6814;

    // 0x14181be83: mov r8, rdx
    r8 = v7271;

    // 0x14181be9e: or r15, r8
    r15 = v7286;

    // 0x14181bea4: mov r8, r11
    r8 = v6678;

    // 0x14181beb6: mov r8, r9
    r8 = v7241;

    // 0x14181beb9: mov rdi, r9
    rdi = v7241;

    // 0x14181bec0: mov r9, r11
    r9 = v6678;

    // 0x14181bece: mov r14, r12
    r14 = v6814;

    // 0x14181bed1: mov r10, r12
    r10 = v6814;

    // 0x14181bf0d: or r15, rax
    r15 = v7453;

    // 0x14181bf1a: mov r14, r15
    r14 = v7469;

    // 0x14181bf1d: xor r14, r8
    r14 = v7476;

    // 0x14181bf24: mov rcx, r14
    rcx = v7487;

    // 0x14181bf2b: mov rax, r14
    rax = v7487;

    // 0x14181bf42: mov r12, r15
    r12 = v7469;

    // 0x14181bf45: xor r12, r14
    r12 = v7523;

    // 0x14181bf4c: mov rcx, r12
    rcx = v7534;

    // 0x14181bf53: mov rdx, r12
    rdx = v7534;

    // 0x14181bf6b: mov r9, rdx
    r9 = v7574;

    // 0x14181bf90: mov r8, r15
    r8 = v7469;

    // 0x14181bf93: xor r8, rax
    r8 = v7613;

    // 0x14181bf9a: mov rcx, r8
    rcx = v7624;

    // 0x14181bfa1: mov r14, r8
    r14 = v7624;

    // 0x14181bfe3: mov r8, r15
    r8 = v7469;

    // 0x14181bfe6: xor r8, rax
    r8 = v7717;

    // 0x14181bfed: mov rcx, r8
    rcx = v7728;

    // 0x14181bff4: mov r14, r8
    r14 = v7728;

    // 0x14181c02d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3713;

    // 0x14181c03b: mov r9, qword ptr [rbp - 0x40]
    r9 = v4093;

    // 0x14181c0a6: mov r13, r10
    r13 = v7384;

    // 0x14181c0e3: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3687;

    // 0x14181c1ae: mov rcx, rdi
    rcx = v8433;

    // 0x14181c1b1: mov r8, rdi
    r8 = v8433;

    // 0x14181c1bf: or r9, rcx
    r9 = v8450;

    // 0x14181c1c9: mov rcx, rdx
    rcx = v8100;

    // 0x14181c1d0: mov rdi, r11
    rdi = v6678;

    // 0x14181c20a: or r9, rax
    r9 = v8566;

    // 0x14181c20d: mov rcx, rdx
    rcx = v8100;

    // 0x14181c219: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6878;

    // 0x14181c23f: or r9, rcx
    r9 = v8627;

    // 0x14181c276: or r9, rax
    r9 = v8713;

    // 0x14181c279: mov r8, qword ptr [rbp - 0x38]
    r8 = v3700;

    // 0x14181c294: mov rcx, rsi
    rcx = v8777;

    // 0x14181c297: mov rdi, rsi
    rdi = v8777;

    // 0x14181c2b2: or r9, rcx
    r9 = v8794;

    // 0x14181c2bc: mov rcx, r8
    rcx = v8736;

    // 0x14181c2c3: mov rsi, r13
    rsi = v8012;

    // 0x14181c2f9: or r9, rax
    r9 = v8913;

    // 0x14181c2fc: mov r8, qword ptr [rbp - 0x20]
    r8 = v3713;

    // 0x14181c30b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4093;

    // 0x14181c333: or r9, rsi
    r9 = v8979;

    // 0x14181c36c: or r9, rax
    r9 = v9068;

    // 0x14181c379: mov rdi, r9
    rdi = v9084;

    // 0x14181c37c: xor rdi, rsi
    rdi = v9091;

    // 0x14181c383: mov rcx, rdi
    rcx = v9102;

    // 0x14181c38a: mov rax, rdi
    rax = v9102;

    // 0x14181c39e: mov r12, r9
    r12 = v9084;

    // 0x14181c3a1: xor r12, r14
    r12 = v9131;

    // 0x14181c3a8: mov rcx, r12
    rcx = v9142;

    // 0x14181c3af: mov r13, r12
    r13 = v9142;

    // 0x14181c3fe: mov r14, rdx
    r14 = v8100;

    // 0x14181c4f3: mov rcx, r14
    rcx = v9279;

    // 0x14181c4ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v6678;

    // 0x14181c503: mov rcx, r11
    rcx = v9697;

    // 0x14181c533: mov rdx, r11
    rdx = v9697;

    // 0x14181c556: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3700;

    // 0x14181c55f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8012;

    // 0x14181c56e: mov rcx, r8
    rcx = v9861;

    // 0x14181c575: or r12, rcx
    r12 = v9865;

    // 0x14181c5b7: or r12, rax
    r12 = v9984;

    // 0x14181c5ba: mov rcx, rdi
    rcx = v9831;

    // 0x14181c5c1: mov rax, rsi
    rax = v9842;

    // 0x14181c5cd: mov rcx, rdx
    rcx = v10024;

    // 0x14181c5d0: mov r8, rdx
    r8 = v10024;

    // 0x14181c5eb: or r12, rcx
    r12 = v10041;

    // 0x14181c5f0: mov rcx, r14
    rcx = v9279;

    // 0x14181c5fa: mov rdx, rsi
    rdx = v9842;

    // 0x14181c630: or r12, rax
    r12 = v10166;

    // 0x14181c633: mov rcx, rdi
    rcx = v9831;

    // 0x14181c641: mov rcx, rsi
    rcx = v9842;

    // 0x14181c667: or r12, rdx
    r12 = v10221;

    // 0x14181c674: mov rdx, rsi
    rdx = v9842;

    // 0x14181c69b: or r12, rax
    r12 = v10319;

    // 0x14181c6a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7318;

    // 0x14181c6ba: mov rdx, rcx
    rdx = v10348;

    // 0x14181c6bd: mov rcx, rdi
    rcx = v10356;

    // 0x14181c6d1: or r12, rcx
    r12 = v10373;

    // 0x14181c706: or r12, rax
    r12 = v10468;

    // 0x14181c713: mov r10, r12
    r10 = v10475;

    // 0x14181c716: xor r10, rdi
    r10 = v10482;

    // 0x14181c71d: mov rcx, r10
    rcx = v10493;

    // 0x14181c724: mov rdx, r10
    rdx = v10493;

    // 0x14181c738: mov r14, r12
    r14 = v10475;

    // 0x14181c73b: xor r14, r11
    r14 = v10522;

    // 0x14181c742: mov rcx, r14
    rcx = v10533;

    // 0x14181c749: mov rax, r14
    rax = v10533;

    // 0x14181c787: mov rdi, r12
    rdi = v10475;

    // 0x14181c78a: xor rdi, rdx
    rdi = v10617;

    // 0x14181c791: mov rcx, rdi
    rcx = v10628;

    // 0x14181c798: mov r10, rdi
    r10 = v10628;

    // 0x14181c7d4: mov rdi, r12
    rdi = v10475;

    // 0x14181c7d7: xor rdi, rdx
    rdi = v10712;

    // 0x14181c7de: mov rcx, rdi
    rcx = v10723;

    // 0x14181c7e5: mov r10, rdi
    r10 = v10723;

    // 0x14181c80e: mov rsi, rdx
    rsi = v10794;

    // 0x14181c81f: mov rdi, r9
    rdi = v9084;

    // 0x14181c822: xor rdi, rdx
    rdi = v10809;

    // 0x14181c829: mov rcx, rdi
    rcx = v10820;

    // 0x14181c830: mov r10, rdi
    r10 = v10820;

    // 0x14181c872: mov rdi, r9
    rdi = v9084;

    // 0x14181c875: xor rdi, rdx
    rdi = v10909;

    // 0x14181c87c: mov rcx, rdi
    rcx = v10920;

    // 0x14181c883: mov r10, rdi
    r10 = v10920;

    // 0x14181c8bc: mov r10, qword ptr [rbp - 0x88]
    r10 = v5935;

    // 0x14181c8c3: xor r10, rcx
    r10 = v11000;

    // 0x14181c8d1: mov rcx, r10
    rcx = v11011;

    // 0x14181c8e9: xor r15, rsi
    r15 = v11049;

    // 0x14181c8f0: mov rcx, r15
    rcx = v11058;

    // 0x14181c8f7: mov rdi, r15
    rdi = v11058;

    // 0x14181c8fe: shr rdi, cl
    rdi = v11073;

    // 0x14181c90b: xor r12, rbx
    r12 = v11087;

    // 0x14181c912: mov rcx, r12
    rcx = v11096;

    // 0x14181c919: mov rdx, r12
    rdx = v11096;

    // 0x14181c92d: xor r9, r11
    r9 = v11125;

    // 0x14181c934: mov rcx, r9
    rcx = v11134;

    // 0x14181c93b: mov r8, r9
    r8 = v11134;

    // 0x14181c94f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2794;

    // 0x14181c9b4: sub r10, qword ptr [rbp - 0xa0]
    r10 = t226;

    // 0x14181c9bb: sub r10, qword ptr [rbp - 0x18]
    r10 = v11306;

    // 0x14181c9bf: sub r10, qword ptr [rbp - 0x298]
    r10 = v11314;

    // 0x14181c9c6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5381;

    // 0x14181c9cd: sub r10, rdx
    r10 = v11322;

    // 0x14181c9d0: mov rsi, qword ptr [rbp - 0x288]
    rsi = v6130;

    // 0x14181c9d7: sub r10, rsi
    r10 = v11332;

    // 0x14181c9e4: add rcx, r10
    rcx = t227;

    // 0x14181c9e7: mov rax, qword ptr [rbp - 0xc8]
    rax = v5337;

    // 0x14181c9ee: add rax, qword ptr [rbp - 0x248]
    rax = t228;

    // 0x14181c9f5: add rax, rdx
    rax = v11362;

    // 0x14181c9f8: add rax, rsi
    rax = v11370;

    // 0x14181ca05: add rcx, r8
    rcx = t229;

    // 0x14181ca0c: add rax, rcx
    rax = v11378;

    // 0x14181ca16: mov r13, qword ptr [rbp - 0x210]
    r13 = v3575;

    // 0x14181ca1d: mov rax, r13
    rax = v11426;

    // 0x14181ca20: mov r14, qword ptr [rbp - 0x58]
    r14 = v3767;

    // 0x14181ca24: imul rax, r14
    rax = t230;

    // 0x14181ca32: imul rdx, rax
    rdx = t231;

    // 0x14181ca40: imul rsi, rax
    rsi = t232;

    // 0x14181ca44: mov rax, qword ptr [rbp - 0x188]
    rax = v3646;

    // 0x14181ca4b: sub rax, r14
    rax = t233;

    // 0x14181ca4e: add rsi, rax
    rsi = t234;

    // 0x14181ca51: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4140;

    // 0x14181ca58: mov rcx, rdi
    rcx = v11466;

    // 0x14181ca5b: mov r10, qword ptr [rbp - 0x218]
    r10 = v5368;

    // 0x14181ca62: or rcx, r10
    rcx = v11470;

    // 0x14181ca65: mov rax, qword ptr [rbp - 0x240]
    rax = v5291;

    // 0x14181ca6c: or rax, qword ptr [rbp - 0x238]
    rax = v6112;

    // 0x14181ca73: or rcx, rax
    rcx = v11481;

    // 0x14181ca76: mov rbx, rax
    rbx = v11481;

    // 0x14181ca79: mov rax, rcx
    rax = v11488;

    // 0x14181ca7c: mov r8, qword ptr [rbp - 0x198]
    r8 = v4846;

    // 0x14181ca83: or rax, r8
    rax = v11499;

    // 0x14181ca86: or rax, r11
    rax = v11388;

    // 0x14181ca8d: add rdx, r14
    rdx = t235;

    // 0x14181ca90: add rax, rdx
    rax = v11519;

    // 0x14181ca9a: mov rax, rdi
    rax = v11466;

    // 0x14181ca9d: mov r15, qword ptr [rbp - 0x150]
    r15 = v3659;

    // 0x14181cac4: add rax, r15
    rax = v11548;

    // 0x14181cad1: imul rdi, r15
    rdi = t236;

    // 0x14181cad5: add rdi, rdx
    rdi = v11576;

    // 0x14181cadc: add rax, rdi
    rax = v11566;

    // 0x14181cadf: sub rdx, rdi
    rdx = v11556;

    // 0x14181cae2: mov rdi, r15
    rdi = v11548;

    // 0x14181cae5: imul rdi, rsi
    rdi = t237;

    // 0x14181cae9: mov r14, rbx
    r14 = v11495;

    // 0x14181caec: or r14, r10
    r14 = v11470;

    // 0x14181caef: add rdi, rdx
    rdi = v11610;

    // 0x14181caf6: add rax, rdx
    rax = v11592;

    // 0x14181caf9: sub rdi, rdx
    rdi = v11623;

    // 0x14181cb00: add rdi, rax
    rdi = v11635;

    // 0x14181cb0a: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3672;

    // 0x14181cb11: mov rax, rdi
    rax = v11674;

    // 0x14181cb2b: mov rsi, rdi
    rsi = v11674;

    // 0x14181cb2e: mov r10, rdi
    r10 = v11674;

    // 0x14181cb61: mov eax, dword ptr [rbp - 0x1d0]
    rax = t138;

    // 0x14181cb67: xor al, 1
    rax = t238;

    // 0x14181cb69: movzx eax, al
    rax = t239;

    // 0x14181cb6c: mov r10, qword ptr [rbp - 0x168]
    r10 = v2833;

    // 0x14181cb73: mov rsi, r10
    rsi = v11770;

    // 0x14181cb76: or rsi, r14
    rsi = v11772;

    // 0x14181cb80: or rsi, rax
    rsi = t240;

    // 0x14181cb8a: or rsi, r11
    rsi = v11792;

    // 0x14181cb8d: imul rsi, rdi
    rsi = t241;

    // 0x14181cb91: add rsi, rdx
    rsi = t242;

    // 0x14181cb9b: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3491;

    // 0x14181cba2: or rsi, qword ptr [rbp - 0x300]
    rsi = t243;

    // 0x14181cba9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3452;

    // 0x14181cbb0: or rdx, rsi
    rdx = t244;

    // 0x14181cbb3: or rdx, rcx
    rdx = v11851;

    // 0x14181cbb6: or rdx, r8
    rdx = v11858;

    // 0x14181cbb9: or rdx, r11
    rdx = v11865;

    // 0x14181cbcd: imul rcx, rdx
    rcx = t245;

    // 0x14181cbdb: add rdx, rcx
    rdx = t246;

    // 0x14181cbde: imul rdx, qword ptr [rbp - 0x2f0]
    rdx = t247;

    // 0x14181cc30: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10794;

    // 0x14181cc39: mov rdx, rcx
    rdx = v12007;

    // 0x14181cc3c: mov cl, byte ptr [rbp - 0xe0]
    rcx = t248;

    // 0x14181cc42: and cl, byte ptr [rbp - 2]
    rcx = t249;

    // 0x14181cc45: and cl, byte ptr [rbp - 0xe8]
    rcx = t250;

    // 0x14181cc4b: mov esi, ecx
    rsi = t251;

    // 0x14181cc4d: mov cl, byte ptr [rbp - 3]
    rcx = t252;

    // 0x14181cc50: and cl, byte ptr [rbp - 4]
    rcx = t253;

    // 0x14181cc53: and cl, byte ptr [rbp - 5]
    rcx = t254;

    // 0x14181cc56: mov ebx, ecx
    rbx = t255;

    // 0x14181cc58: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x14181cc63: movzx ecx, sil
    rcx = t256;

    // 0x14181cc67: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3879;

    // 0x14181cc70: mov rsi, rcx
    rsi = v12071;

    // 0x14181cc7f: mov rdi, rcx
    rdi = v12093;

    // 0x14181cc89: movzx ecx, bl
    rcx = t257;

    // 0x14181cc8c: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2863;

    // 0x14181cc96: mov rbx, rcx
    rbx = v12119;

    // 0x14181cc9d: mov r11, r10
    r11 = v11770;

    // 0x14181cca0: or al, r11b
    rax = t258;

    // 0x14181cca3: movzx ecx, al
    rcx = t259;

    // 0x14181cca6: mov rax, rdi
    rax = v12100;

    // 0x14181cca9: or rax, rsi
    rax = v12078;

    // 0x14181ccac: or rax, rbx
    rax = v12126;

    // 0x14181ccaf: or rax, rcx
    rax = v12150;

    // 0x14181ccb2: or rax, rdx
    rax = v12168;

    // 0x14181ccb5: mov r10, rdx
    r10 = v12014;

    // 0x14181ccc6: imul rsi, rax
    rsi = t260;

    // 0x14181ccd4: mul rdx
    rax = t261;
    rdx = t262;

    // 0x14181ccd7: add rdx, rsi
    rdx = t263;

    // 0x14181cce4: add rax, rsi
    rax = t264;

    // 0x14181ccf1: adc rsi, rdx
    rsi = t265;

    // 0x14181ccf4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3713;

    // 0x14181ccfc: mov rdi, rax
    rdi = v12218;

    // 0x14181cd11: add rdx, rdi
    rdx = v12244;

    // 0x14181cd14: add rdx, rsi
    rdx = v12238;

    // 0x14181cd1e: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v5487;

    // 0x14181cd25: or rdi, qword ptr [rbp - 0x2c0]
    rdi = t266;

    // 0x14181cd3e: or rdi, qword ptr [rbp - 0x2b0]
    rdi = t267;

    // 0x14181cd45: setne dl
    rdx = t268;

    // 0x14181cd48: or edx, esi
    rdx = t269;

    // 0x14181cd4a: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v5047;

    // 0x14181cd51: or rsi, qword ptr [rbp - 0x2d0]
    rsi = t270;

    // 0x14181cd58: or rsi, qword ptr [rbp - 0x2e0]
    rsi = t271;

    // 0x14181cd5f: setne bl
    rbx = t272;

    // 0x14181cd62: or bl, r11b
    rbx = t273;

    // 0x14181cd73: movzx edi, bl
    rdi = t274;

    // 0x14181cd7d: mov r10, qword ptr [rbp - 0x320]
    r10 = v3739;

    // 0x14181cd84: mov rax, r10
    rax = v12423;

    // 0x14181cda6: mov r9, qword ptr [rbp - 0x328]
    r9 = v3752;

    // 0x14181cdb5: add rsi, rdx
    rsi = v12440;

    // 0x14181cdb8: add rsi, rcx
    rsi = v12433;

    // 0x14181cdbb: add rax, r10
    rax = v12423;

    // 0x14181cdcf: mov rax, qword ptr [rbp - 0xb0]
    rax = v2878;

    // 0x14181cdd6: mov r9, qword ptr [rbp - 0x170]
    r9 = v3210;

    // 0x14181cde0: mov rcx, rax
    rcx = v12512;

    // 0x14181cde3: mov r10, rax
    r10 = v12512;

    // 0x14181cde6: imul rcx, r13
    rcx = t275;

    // 0x14181cdea: add r9, rcx
    r9 = t276;

    // 0x14181cdf7: mov rax, qword ptr [rbp - 0x40]
    rax = v4093;

    // 0x14181cdff: sub rax, r9
    rax = t277;

    // 0x14181ce0a: add r9, rax
    r9 = v12528;

    // 0x14181ce0d: add rax, rcx
    rax = v12524;

    // 0x14181ce10: sub r10, rax
    r10 = t278;

    // 0x14181ce29: mov rcx, qword ptr [rbp - 0x278]
    rcx = v7976;

    // 0x14181ce41: mov rdx, r8
    rdx = v11499;

    // 0x14181ce44: or rdx, r14
    rdx = v11616;

    // 0x14181ce58: mov r8, rcx
    r8 = v12647;

    // 0x14181ce5b: mov r14, rcx
    r14 = v12647;

    // 0x14181ce5e: xor r8, rdi
    r8 = v12654;

    // 0x14181ce65: mov rcx, r8
    rcx = v12667;

    // 0x14181ce6c: mov rsi, r8
    rsi = v12667;

    // 0x14181ce7a: add r10, r9
    r10 = v12556;

    // 0x14181ce95: mov r8, r14
    r8 = v12658;

    // 0x14181ce98: xor r8, rdi
    r8 = v12730;

    // 0x14181ce9f: mov rcx, r8
    rcx = v12741;

    // 0x14181cea6: mov rdx, r8
    rdx = v12741;

    // 0x14181cec4: mov r9, r14
    r9 = v12658;

    // 0x14181cec7: xor r9, r8
    r9 = v12788;

    // 0x14181cece: mov rcx, r9
    rcx = v12799;

    // 0x14181ced5: mov rdi, r9
    rdi = v12799;

    // 0x14181cf00: xor r14, rax
    r14 = v12855;

    // 0x14181cf07: mov rcx, r14
    rcx = v12864;

    // 0x14181cf0e: mov rsi, r14
    rsi = v12864;

    // 0x14181cf25: or rcx, r10
    rcx = v12830;

    // 0x14181cf3f: or rdx, rcx
    rdx = v12902;

    // 0x14181cf46: mov rax, qword ptr [rbp - 0x2a8]
    rax = v6767;

    // 0x14181cf60: mov rcx, qword ptr [rbp - 0x260]
    rcx = v9413;

    // 0x14181cf7e: mov r8, rcx
    r8 = v12999;

    // 0x14181cf81: mov rax, rcx
    rax = v12999;

    // 0x14181cf84: xor r8, rdi
    r8 = v13006;

    // 0x14181cf8b: mov rcx, r8
    rcx = v13019;

    // 0x14181cf92: mov rdx, r8
    rdx = v13019;

    // 0x14181cf99: shr rdx, cl
    rdx = v13034;

    // 0x14181cfad: mov r9, rax
    r9 = v13010;

    // 0x14181cfb0: xor r9, rdi
    r9 = v13059;

    // 0x14181cfb7: mov rcx, r9
    rcx = v13070;

    // 0x14181cfbe: mov r8, r9
    r8 = v13070;

    // 0x14181cfdc: mov r10, rax
    r10 = v13010;

    // 0x14181cfdf: xor r10, r9
    r10 = v13117;

    // 0x14181cfe6: mov rcx, r10
    rcx = v13128;

    // 0x14181cfed: mov rdi, r10
    rdi = v13128;

    // 0x14181d018: xor rax, r8
    rax = v13184;

    // 0x14181d01f: mov rcx, rax
    rcx = v13193;

    // 0x14181d026: mov r9, rax
    r9 = v13193;

    // 0x14181d03d: or rcx, r11
    rcx = v13159;

    // 0x14181d057: or rdx, rcx
    rdx = v13231;

    // 0x14181d05d: mov rax, qword ptr [rbp - 0x250]
    rax = v9971;

    // 0x14181d06d: mov rdi, qword ptr [rbp - 0x270]
    rdi = v8966;

    // 0x14181d083: mov rax, qword ptr [rbp - 0x120]
    rax = v9055;

    // 0x14181d0ab: mov r10, rdi
    r10 = v13349;

    // 0x14181d0ae: mov rax, rdi
    rax = v13349;

    // 0x14181d0b1: xor r10, r9
    r10 = v13356;

    // 0x14181d0b8: mov rcx, r10
    rcx = v13369;

    // 0x14181d0bf: mov rdi, r10
    rdi = v13369;

    // 0x14181d0d6: mov r14, rax
    r14 = v13360;

    // 0x14181d0d9: xor r14, r11
    r14 = v13405;

    // 0x14181d0e0: mov rcx, r14
    rcx = v13416;

    // 0x14181d0e7: mov r10, r14
    r10 = v13416;

    // 0x14181d109: mov r11, rax
    r11 = v13360;

    // 0x14181d10c: xor r11, r9
    r11 = v13467;

    // 0x14181d113: mov rcx, r11
    rcx = v13478;

    // 0x14181d11a: mov r14, r11
    r14 = v13478;

    // 0x14181d148: or r9, rcx
    r9 = v13509;

    // 0x14181d155: xor rax, r10
    rax = v13550;

    // 0x14181d15c: mov rcx, rax
    rcx = v13559;

    // 0x14181d163: mov r11, rax
    r11 = v13559;

    // 0x14181d189: or rcx, r9
    rcx = v13543;

    // 0x14181d190: mov rdi, qword ptr [rbp - 0x290]
    rdi = v8777;

    // 0x14181d1a0: mov rax, qword ptr [rbp - 0xf8]
    rax = v8900;

    // 0x14181d1c3: mov r10, rdi
    r10 = v13683;

    // 0x14181d1c6: mov rax, rdi
    rax = v13683;

    // 0x14181d1c9: xor r10, r9
    r10 = v13690;

    // 0x14181d1d0: mov rcx, r10
    rcx = v13703;

    // 0x14181d1d7: mov rdi, r10
    rdi = v13703;

    // 0x14181d1ee: mov r14, rax
    r14 = v13694;

    // 0x14181d1f1: xor r14, r11
    r14 = v13739;

    // 0x14181d1f8: mov rcx, r14
    rcx = v13750;

    // 0x14181d1ff: mov r10, r14
    r10 = v13750;

    // 0x14181d221: mov r11, rax
    r11 = v13694;

    // 0x14181d224: xor r11, r9
    r11 = v13801;

    // 0x14181d22b: mov rcx, r11
    rcx = v13812;

    // 0x14181d232: mov r14, r11
    r14 = v13812;

    // 0x14181d260: or r9, rcx
    r9 = v13843;

    // 0x14181d26d: xor rax, r10
    rax = v13884;

    // 0x14181d274: mov rcx, rax
    rcx = v13893;

    // 0x14181d27b: mov r11, rax
    r11 = v13893;

    // 0x14181d2a3: or rcx, r9
    rcx = v13877;

    // 0x14181d2a9: mov rcx, qword ptr [rbp - 0x268]
    rcx = v10208;

    // 0x14181d2b8: mov rbx, qword ptr [rbp - 0x2f8]
    rbx = v6147;

    // 0x14181d2c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10306;

    // 0x14181d2dc: mov r10, rbx
    r10 = v14022;

    // 0x14181d2df: xor r10, r9
    r10 = v14029;

    // 0x14181d2e6: mov rcx, r10
    rcx = v14040;

    // 0x14181d2ed: mov rdi, r10
    rdi = v14040;

    // 0x14181d2f4: shr rdi, cl
    rdi = v14055;

    // 0x14181d308: mov r11, rbx
    r11 = v14022;

    // 0x14181d30b: xor r11, r9
    r11 = v14080;

    // 0x14181d312: mov rcx, r11
    rcx = v14091;

    // 0x14181d319: mov r10, r11
    r10 = v14091;

    // 0x14181d337: mov r14, rbx
    r14 = v14022;

    // 0x14181d33a: xor r14, r11
    r14 = v14138;

    // 0x14181d341: mov rcx, r14
    rcx = v14149;

    // 0x14181d348: mov r9, r14
    r9 = v14149;

    // 0x14181d373: xor rbx, r10
    rbx = v14205;

    // 0x14181d37a: mov rcx, rbx
    rcx = v14214;

    // 0x14181d381: mov r11, rbx
    r11 = v14214;

    // 0x14181d398: or rcx, r15
    rcx = v14180;

    // 0x14181d3b8: or rdi, rcx
    rdi = v14252;

    // 0x14181d3bf: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v7271;

    // 0x14181d3c9: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5863;

    // 0x14181d3da: mov rax, qword ptr [rbp - 0x100]
    rax = v7440;

    // 0x14181d402: mov r11, rdi
    r11 = v14365;

    // 0x14181d405: xor r11, r9
    r11 = v14372;

    // 0x14181d40c: mov rcx, r11
    rcx = v14383;

    // 0x14181d413: mov r10, r11
    r10 = v14383;

    // 0x14181d42e: mov r14, rdi
    r14 = v14365;

    // 0x14181d431: xor r14, r11
    r14 = v14423;

    // 0x14181d438: mov rcx, r14
    rcx = v14434;

    // 0x14181d43f: mov r9, r14
    r9 = v14434;

    // 0x14181d45d: mov r15, rdi
    r15 = v14365;

    // 0x14181d460: xor r15, r14
    r15 = v14481;

    // 0x14181d467: mov rcx, r15
    rcx = v14492;

    // 0x14181d46e: mov r11, r15
    r11 = v14492;

    // 0x14181d499: xor rdi, rax
    rdi = v14548;

    // 0x14181d4a0: mov rcx, rdi
    rcx = v14557;

    // 0x14181d4a7: mov r10, rdi
    r10 = v14557;

    // 0x14181d4be: or rcx, r12
    rcx = v14523;

    // 0x14181d4df: or rdi, rcx
    rdi = v14595;

    // 0x14181d4e5: mov rax, qword ptr [rbp - 0x308]
    rax = v6833;

    // 0x14181d4ef: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6429;

    // 0x14181d4fb: mov rax, qword ptr [rbp - 0x108]
    rax = v7018;

    // 0x14181d518: mov r14, rdi
    r14 = v14702;

    // 0x14181d51b: xor r14, r11
    r14 = v14709;

    // 0x14181d522: mov rcx, r14
    rcx = v14720;

    // 0x14181d529: mov r10, r14
    r10 = v14720;

    // 0x14181d53d: mov r12, rdi
    r12 = v14702;

    // 0x14181d540: xor r12, r15
    r12 = v14749;

    // 0x14181d547: mov rcx, r12
    rcx = v14760;

    // 0x14181d54e: mov r9, r12
    r9 = v14760;

    // 0x14181d580: mov r14, rdi
    r14 = v14702;

    // 0x14181d583: xor r14, r10
    r14 = v14827;

    // 0x14181d58a: mov rcx, r14
    rcx = v14838;

    // 0x14181d591: mov r15, r14
    r15 = v14838;

    // 0x14181d5b2: or r10, r11
    r10 = v14820;

    // 0x14181d5bf: xor rdi, r11
    rdi = v14901;

    // 0x14181d5c6: mov rcx, rdi
    rcx = v14910;

    // 0x14181d5cd: mov r14, rdi
    r14 = v14910;

    // 0x14181d5f4: or rcx, r10
    rcx = v14894;

    // 0x14181d5fb: mov rax, qword ptr [rbp - 0x2a0]
    rax = v10024;

    // 0x14181d605: mov rdi, qword ptr [rbp - 0x330]
    rdi = v6660;

    // 0x14181d60e: mov rax, qword ptr [rbp - 0x68]
    rax = v10153;

    // 0x14181d628: mov r10, rdi
    r10 = v15032;

    // 0x14181d62b: mov rax, rdi
    rax = v15032;

    // 0x14181d62e: xor r10, r9
    r10 = v15039;

    // 0x14181d635: mov rcx, r10
    rcx = v15052;

    // 0x14181d63c: mov rdi, r10
    rdi = v15052;

    // 0x14181d657: mov r11, rax
    r11 = v15043;

    // 0x14181d65a: xor r11, r9
    r11 = v15092;

    // 0x14181d661: mov rcx, r11
    rcx = v15103;

    // 0x14181d668: mov r10, r11
    r10 = v15103;

    // 0x14181d686: mov r14, rax
    r14 = v15043;

    // 0x14181d689: xor r14, r11
    r14 = v15150;

    // 0x14181d690: mov rcx, r14
    rcx = v15161;

    // 0x14181d697: mov r9, r14
    r9 = v15161;

    // 0x14181d6c2: xor rax, r10
    rax = v15217;

    // 0x14181d6c9: mov rcx, rax
    rcx = v15226;

    // 0x14181d6d0: mov r11, rax
    r11 = v15226;

    // 0x14181d6e7: or rcx, r15
    rcx = v15192;

    // 0x14181d705: or rdi, rcx
    rdi = v15264;

    // 0x14181d713: mov rax, qword ptr [rbp - 0x98]
    rax = v3726;

    // 0x14181d73a: mov r14, rax
    r14 = v15362;

    // 0x14181d73d: xor r14, r11
    r14 = v15369;

    // 0x14181d744: mov rcx, r14
    rcx = v15380;

    // 0x14181d74b: mov r10, r14
    r10 = v15380;

    // 0x14181d766: mov r14, rax
    r14 = v15362;

    // 0x14181d769: xor r14, r11
    r14 = v15420;

    // 0x14181d770: mov rcx, r14
    rcx = v15431;

    // 0x14181d777: mov r13, r14
    r13 = v15431;

    // 0x14181d795: mov r14, rax
    r14 = v15362;

    // 0x14181d798: xor r14, r11
    r14 = v15478;

    // 0x14181d79f: mov rcx, r14
    rcx = v15489;

    // 0x14181d7a6: mov r15, r14
    r15 = v15489;

    // 0x14181d7c7: xor rax, r13
    rax = v15527;

    // 0x14181d7ce: mov rcx, rax
    rcx = v15536;

    // 0x14181d7d5: mov r9, rax
    r9 = v15536;

    // 0x14181d7f6: or rcx, r12
    rcx = v15520;

    // 0x14181d81d: or rax, rcx
    rax = v15592;

    // 0x14181d82d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5723;

    // 0x14181d860: mov r11, rsi
    r11 = v15722;

    // 0x14181d863: xor r11, rax
    r11 = v15729;

    // 0x14181d86a: mov rcx, r11
    rcx = v15740;

    // 0x14181d871: mov r10, r11
    r10 = v15740;

    // 0x14181d878: shr r10, cl
    r10 = v15755;

    // 0x14181d893: mov r9, rsi
    r9 = v15722;

    // 0x14181d896: xor r9, rax
    r9 = v15789;

    // 0x14181d89d: mov rcx, r9
    rcx = v15800;

    // 0x14181d8a4: mov rdi, r9
    rdi = v15800;

    // 0x14181d8cf: mov r10, rsi
    r10 = v15722;

    // 0x14181d8d2: xor r10, rax
    r10 = v15856;

    // 0x14181d8d9: mov rcx, r10
    rcx = v15867;

    // 0x14181d8e0: mov r11, r10
    r11 = v15867;

    // 0x14181d90b: xor rsi, rax
    rsi = v15923;

    // 0x14181d912: mov rcx, rsi
    rcx = v15932;

    // 0x14181d919: mov r11, rsi
    r11 = v15932;

    // 0x14181d923: or r10, r9
    r10 = v15849;

    // 0x14181d93f: or rax, r10
    rax = v15961;

    // 0x14181d946: mov rcx, qword ptr [rbp - 0x310]
    rcx = v8284;

    // 0x14181d976: mov r9, rcx
    r9 = v16053;

    // 0x14181d979: mov r14, rcx
    r14 = v16053;

    // 0x14181d97c: xor r9, r13
    r9 = v16060;

    // 0x14181d983: mov rcx, r9
    rcx = v16073;

    // 0x14181d98a: mov rsi, r9
    rsi = v16073;

    // 0x14181d991: shr rsi, cl
    rsi = v16088;

    // 0x14181d99e: mov r10, r14
    r10 = v16064;

    // 0x14181d9a1: xor r10, rax
    r10 = v16102;

    // 0x14181d9a8: mov rcx, r10
    rcx = v16113;

    // 0x14181d9af: mov r11, r10
    r11 = v16113;

    // 0x14181d9e1: mov r10, r14
    r10 = v16064;

    // 0x14181d9e4: xor r10, r9
    r10 = v16180;

    // 0x14181d9eb: mov rcx, r10
    rcx = v16191;

    // 0x14181d9f2: mov r11, r10
    r11 = v16191;

    // 0x14181da13: or r9, rax
    r9 = v16173;

    // 0x14181da20: xor r14, rax
    r14 = v16254;

    // 0x14181da27: mov rcx, r14
    rcx = v16263;

    // 0x14181da2e: mov r10, r14
    r10 = v16263;

    // 0x14181da54: or rax, r9
    rax = v16247;

    // 0x14181da60: mov rax, qword ptr [rbp - 0x318]
    rax = v8433;

    // 0x14181da6a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5757;

    // 0x14181da7c: mov rax, qword ptr [rbp - 0x70]
    rax = v8553;

    // 0x14181da94: mov r11, rdi
    r11 = v16406;

    // 0x14181da97: xor r11, r10
    r11 = v16413;

    // 0x14181da9e: mov rcx, r11
    rcx = v16424;

    // 0x14181daa5: mov r9, r11
    r9 = v16424;

    // 0x14181dab9: mov r14, rdi
    r14 = v16406;

    // 0x14181dabc: xor r14, rax
    r14 = v16453;

    // 0x14181dac3: mov rcx, r14
    rcx = v16464;

    // 0x14181daca: mov r15, r14
    r15 = v16464;

    // 0x14181dafc: mov r11, rdi
    r11 = v16406;

    // 0x14181daff: xor r11, r10
    r11 = v16531;

    // 0x14181db06: mov rcx, r11
    rcx = v16542;

    // 0x14181db0d: mov r14, r11
    r14 = v16542;

    // 0x14181db2e: or r10, rax
    r10 = v16524;

    // 0x14181db3b: xor rdi, rax
    rdi = v16605;

    // 0x14181db42: mov rcx, rdi
    rcx = v16614;

    // 0x14181db49: mov r11, rdi
    r11 = v16614;

    // 0x14181db6d: or rax, r10
    rax = v16598;

    // 0x14181db74: mov r14, qword ptr [rbp - 0x348]
    r14 = v7084;

    // 0x14181db86: mov rax, qword ptr [rbp - 0x118]
    rax = v7205;

    // 0x14181dba7: mov r10, r14
    r10 = v16733;

    // 0x14181dbaa: xor r10, rax
    r10 = v16740;

    // 0x14181dbb1: mov rcx, r10
    rcx = v16751;

    // 0x14181dbb8: mov rdi, r10
    rdi = v16751;

    // 0x14181dbd6: mov rsi, r14
    rsi = v16733;

    // 0x14181dbd9: xor rsi, rax
    rsi = v16798;

    // 0x14181dbe0: mov rcx, rsi
    rcx = v16809;

    // 0x14181dbe7: mov r10, rsi
    r10 = v16809;

    // 0x14181dc12: mov r10, r14
    r10 = v16733;

    // 0x14181dc15: xor r10, rax
    r10 = v16865;

    // 0x14181dc1c: mov rcx, r10
    rcx = v16876;

    // 0x14181dc23: mov r11, r10
    r11 = v16876;

    // 0x14181dc4e: xor r14, rax
    r14 = v16932;

    // 0x14181dc55: mov rcx, r14
    rcx = v16941;

    // 0x14181dc5c: mov r11, r14
    r11 = v16941;

    // 0x14181dc66: or r10, rsi
    r10 = v16858;

    // 0x14181dc82: or rax, r10
    rax = v16970;

    // 0x14181dc8f: mov rax, qword ptr [rbp - 0x2e8]
    rax = v10356;

    // 0x14181dc99: mov rsi, qword ptr [rbp - 0x220]
    rsi = v6479;

    // 0x14181dca5: mov rax, qword ptr [rbp - 0x30]
    rax = v10446;

    // 0x14181dcbd: mov r11, rsi
    r11 = v17082;

    // 0x14181dcc0: xor r11, r10
    r11 = v17089;

    // 0x14181dcc7: mov rcx, r11
    rcx = v17100;

    // 0x14181dcce: mov r9, r11
    r9 = v17100;

    // 0x14181dce2: mov r14, rsi
    r14 = v17082;

    // 0x14181dce5: xor r14, rax
    r14 = v17129;

    // 0x14181dcec: mov rcx, r14
    rcx = v17140;

    // 0x14181dcf3: mov r15, r14
    r15 = v17140;

    // 0x14181dd25: mov r11, rsi
    r11 = v17082;

    // 0x14181dd28: xor r11, r10
    r11 = v17207;

    // 0x14181dd2f: mov rcx, r11
    rcx = v17218;

    // 0x14181dd36: mov r14, r11
    r14 = v17218;

    // 0x14181dd57: or r10, rax
    r10 = v17200;

    // 0x14181dd64: xor rsi, rax
    rsi = v17281;

    // 0x14181dd6b: mov rcx, rsi
    rcx = v17290;

    // 0x14181dd72: mov r11, rsi
    r11 = v17290;

    // 0x14181dd95: or rax, r10
    rax = v17274;

    // 0x14181dda1: mov rax, qword ptr [rbp - 0x340]
    rax = v8614;

    // 0x14181ddab: mov rdi, qword ptr [rbp - 0x228]
    rdi = v5800;

    // 0x14181ddb7: mov rax, qword ptr [rbp - 0x80]
    rax = v8700;

    // 0x14181ddcf: mov rax, rdi
    rax = v17424;

    // 0x14181ddd2: xor rax, r10
    rax = v17431;

    // 0x14181ddd9: mov rcx, rax
    rcx = v17442;

    // 0x14181dde0: mov r9, rax
    r9 = v17442;

    // 0x14181ddf7: mov r14, rdi
    r14 = v17424;

    // 0x14181ddfa: xor r14, rax
    r14 = v17478;

    // 0x14181de01: mov rcx, r14
    rcx = v17489;

    // 0x14181de08: mov r11, r14
    r11 = v17489;

    // 0x14181de2a: mov r10, rdi
    r10 = v17424;

    // 0x14181de2d: xor r10, rax
    r10 = v17540;

    // 0x14181de34: mov rcx, r10
    rcx = v17551;

    // 0x14181de3b: mov r14, r10
    r14 = v17551;

    // 0x14181de69: or r10, rcx
    r10 = v17582;

    // 0x14181de76: xor rdi, r11
    rdi = v17623;

    // 0x14181de7d: mov rcx, rdi
    rcx = v17632;

    // 0x14181de84: mov rax, rdi
    rax = v17632;

    // 0x14181dea7: or rcx, r10
    rcx = v17616;

    // 0x14181deb3: mov r15, qword ptr [rbp - 0x338]
    r15 = v9710;

    // 0x14181dede: mov r10, r15
    r10 = v17758;

    // 0x14181dee1: xor r10, r9
    r10 = v17765;

    // 0x14181dee8: mov rcx, r10
    rcx = v17776;

    // 0x14181deef: mov rsi, r10
    rsi = v17776;

    // 0x14181df03: mov r11, r15
    r11 = v17758;

    // 0x14181df06: xor r11, rax
    r11 = v17805;

    // 0x14181df0d: mov rcx, r11
    rcx = v17816;

    // 0x14181df14: mov r14, r11
    r14 = v17816;

    // 0x14181df46: mov r10, r15
    r10 = v17758;

    // 0x14181df49: xor r10, r9
    r10 = v17883;

    // 0x14181df50: mov rcx, r10
    rcx = v17894;

    // 0x14181df57: mov r11, r10
    r11 = v17894;

    // 0x14181df78: or r9, rax
    r9 = v17876;

    // 0x14181df85: xor r15, rax
    r15 = v17957;

    // 0x14181df8c: mov rcx, r15
    rcx = v17966;

    // 0x14181df93: mov r10, r15
    r10 = v17966;

    // 0x14181dfb4: or rax, r9
    rax = v17950;

    // 0x14181dfd6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12700;

    // 0x14181dfdd: sub rax, rcx
    rax = t279;

    // 0x14181dfe0: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v11388;

    // 0x14181dfeb: add rax, rcx
    rax = v18067;

    // 0x14181dfff: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2794;

    // 0x14181e00c: mov rdx, qword ptr [rbp - 0x358]
    rdx = v4357;

    // 0x14181e013: and rdx, 0xffffffffffffff00
    rdx = t280;

    // 0x14181e01d: or rcx, rdx
    rcx = t281;

    // 0x14181e02a: imul rdx, rcx
    rdx = t282;

    // 0x14181e02e: mov r9, qword ptr [rbp - 0x58]
    r9 = v3767;

    // 0x14181e032: sub rdx, r9
    rdx = t283;

    // 0x14181e047: mov rsi, r9
    rsi = v18152;

    // 0x14181e04a: imul rsi, rcx
    rsi = t284;

    // 0x14181e04e: sub rsi, rdx
    rsi = v18170;

    // 0x14181e051: add rcx, rsi
    rcx = t285;

    // 0x14181e054: inc rcx
    rcx = t286;

    // 0x14181e057: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4846;

    // 0x14181e062: add rcx, rdx
    rcx = v18162;

    // 0x14181e065: add r9, rcx
    r9 = v18152;

    // 0x14181e073: sub rax, r9
    rax = t287;

    // 0x14181e076: add r9, rcx
    r9 = v18211;

    // 0x14181e079: sub rax, rcx
    rax = v18231;

    // 0x14181e086: add rcx, rax
    rcx = t288;

    // 0x14181e08d: add rcx, r9
    rcx = v18239;

    // 0x14181e09e: imul rax, qword ptr [rbp - 0xa8]
    rax = t289;

    // 0x14181e0b0: add rcx, rax
    rcx = t290;

    // 0x14181e0b3: imul rcx, qword ptr [rbp - 0x360]
    rcx = t291;

    // 0x14181e0c2: mov eax, dword ptr [rbp - 0x1f0]
    rax = t292;

    // 0x14181e0c8: and al, byte ptr [rbp - 0xd]
    rax = t293;

    // 0x14181e0cb: movzx eax, al
    rax = t294;

    // 0x14181e0ce: mov r14, qword ptr [rbp - 0x378]
    r14 = v3547;

    // 0x14181e0d5: and r14d, eax
    r14 = t295;

    // 0x14181e0d8: mov rdi, r14
    rdi = v18336;

    // 0x14181e0db: mov r12, qword ptr [rbp - 0x368]
    r12 = v3769;

    // 0x14181e0f0: mov rax, r14
    rax = v18347;

    // 0x14181e0f6: mov r9, rax
    r9 = v18355;

    // 0x14181e107: add rdx, rax
    rdx = v18364;

    // 0x14181e10a: mov rbx, qword ptr [rbp - 0x370]
    rbx = v3782;

    // 0x14181e119: add r11, rdx
    r11 = v18368;

    // 0x14181e11c: add r9, r12
    r9 = v18345;

    // 0x14181e11f: mov r13, r9
    r13 = v18394;

    // 0x14181e13d: mov rax, r12
    rax = v18345;

    // 0x14181e143: mov rcx, rax
    rcx = v18422;

    // 0x14181e146: add rdx, r10
    rdx = v18414;

    // 0x14181e14d: add r9, rdx
    r9 = v18429;

    // 0x14181e168: mov rax, r14
    rax = v18347;

    // 0x14181e16e: mov r14, rax
    r14 = v18459;

    // 0x14181e171: add rdx, r10
    rdx = v18451;

    // 0x14181e178: add rdi, rdx
    rdi = v18466;

    // 0x14181e17b: add rcx, rax
    rcx = v18459;

    // 0x14181e181: mov rax, qword ptr [rbp - 0x20]
    rax = v12364;

    // 0x14181e18d: add r13, rcx
    r13 = v18508;

    // 0x14181e1ab: mov rax, r12
    rax = v18345;

    // 0x14181e1b1: add rdx, r15
    rdx = v18530;

    // 0x14181e1b8: add r10, rdx
    r10 = v18543;

    // 0x14181e1bb: sub r14, rcx
    r14 = v18464;

    // 0x14181e1be: sbb rdi, r9
    rdi = v18478;

    // 0x14181e1c1: add rax, r14
    rax = v18563;

    // 0x14181e1c7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12119;

    // 0x14181e1cb: or rcx, rsi
    rcx = v18197;

    // 0x14181e1da: add r13, rax
    r13 = v18619;

    // 0x14181e1e1: adc r11, r10
    r11 = 0x0;

    // 0x14181e1e4: add rax, r12
    rax = v18345;

    // 0x14181e1ea: sub r14, rax
    r14 = v18563;

    // 0x14181e1ed: sbb rdi, r10
    rdi = v18571;

    // 0x14181e20c: mov r9, rax
    r9 = v18699;

    // 0x14181e20f: xor r9, rdx
    r9 = v18701;

    // 0x14181e216: mov rcx, r9
    rcx = v18712;

    // 0x14181e21d: mov r10, r9
    r10 = v18712;

    // 0x14181e238: mov r15, rax
    r15 = v18699;

    // 0x14181e23b: xor r15, r9
    r15 = v18752;

    // 0x14181e242: mov rcx, r15
    rcx = v18763;

    // 0x14181e249: mov rdx, r15
    rdx = v18763;

    // 0x14181e274: mov r15, rax
    r15 = v18699;

    // 0x14181e277: xor r15, r10
    r15 = v18819;

    // 0x14181e27e: mov rcx, r15
    rcx = v18830;

    // 0x14181e285: mov r12, r15
    r12 = v18830;

    // 0x14181e2b0: xor rax, r15
    rax = v18886;

    // 0x14181e2b7: mov rcx, rax
    rcx = v18895;

    // 0x14181e2be: mov r12, rax
    r12 = v18895;

    // 0x14181e2c8: or r10, r9
    r10 = v18812;

    // 0x14181e2e2: or rax, r10
    rax = v18924;

    // 0x14181e2f2: mov rsi, qword ptr [rbp - 0x170]
    rsi = v12962;

    // 0x14181e2f9: mov r15, rsi
    r15 = v18969;

    // 0x14181e2fc: xor r15, r10
    r15 = v18967;

    // 0x14181e303: mov rcx, r15
    rcx = v18980;

    // 0x14181e30a: mov r9, r15
    r9 = v18980;

    // 0x14181e31e: mov r13, rsi
    r13 = v18969;

    // 0x14181e321: xor r13, r12
    r13 = v19009;

    // 0x14181e328: mov rcx, r13
    rcx = v19020;

    // 0x14181e32f: mov rdx, r13
    rdx = v19020;

    // 0x14181e361: mov r15, rsi
    r15 = v18969;

    // 0x14181e364: xor r15, r9
    r15 = v19087;

    // 0x14181e36b: mov rcx, r15
    rcx = v19098;

    // 0x14181e372: mov r12, r15
    r12 = v19098;

    // 0x14181e379: shr r12, cl
    r12 = v19113;

    // 0x14181e393: or r9, r10
    r9 = v19080;

    // 0x14181e3a0: xor rsi, r10
    rsi = v19161;

    // 0x14181e3a7: mov rcx, rsi
    rcx = v19170;

    // 0x14181e3ae: mov r15, rsi
    r15 = v19170;

    // 0x14181e3d3: or rcx, r9
    rcx = v19154;

    // 0x14181e3eb: mov rsi, qword ptr [rbp - 0x168]
    rsi = v13300;

    // 0x14181e3f2: mov r9, rsi
    r9 = v19269;

    // 0x14181e3f5: xor r9, rdx
    r9 = v19267;

    // 0x14181e3fc: mov rcx, r9
    rcx = v19280;

    // 0x14181e403: mov rax, r9
    rax = v19280;

    // 0x14181e417: mov r15, rsi
    r15 = v19269;

    // 0x14181e41a: xor r15, r10
    r15 = v19309;

    // 0x14181e421: mov rcx, r15
    rcx = v19320;

    // 0x14181e428: mov r12, r15
    r12 = v19320;

    // 0x14181e45a: mov r10, rsi
    r10 = v19269;

    // 0x14181e45d: xor r10, r9
    r10 = v19387;

    // 0x14181e464: mov rcx, r10
    rcx = v19398;

    // 0x14181e46b: mov r15, r10
    r15 = v19398;

    // 0x14181e48c: or r9, rdx
    r9 = v19380;

    // 0x14181e499: xor rsi, rdx
    rsi = v19461;

    // 0x14181e4a0: mov rcx, rsi
    rcx = v19470;

    // 0x14181e4a7: mov r10, rsi
    r10 = v19470;

    // 0x14181e4ca: or rax, r9
    rax = v19454;

    // 0x14181e4d0: mov rax, qword ptr [rbp - 0xf8]
    rax = v8900;

    // 0x14181e4f1: mov r10, rax
    r10 = v19568;

    // 0x14181e4f4: xor r10, r8
    r10 = v19570;

    // 0x14181e4fb: mov rcx, r10
    rcx = v19581;

    // 0x14181e502: mov r9, r10
    r9 = v19581;

    // 0x14181e518: mov r8, rax
    r8 = v19568;

    // 0x14181e525: xor r8, rsi
    r8 = v19638;

    // 0x14181e52c: mov rcx, r8
    rcx = v19647;

    // 0x14181e533: mov rdx, r8
    rdx = v19647;

    // 0x14181e55e: mov r10, rax
    r10 = v19568;

    // 0x14181e561: xor r10, r9
    r10 = v19703;

    // 0x14181e568: mov rcx, r10
    rcx = v19714;

    // 0x14181e56f: mov r15, r10
    r15 = v19714;

    // 0x14181e59a: xor rax, r10
    rax = v19770;

    // 0x14181e5a1: mov rcx, rax
    rcx = v19779;

    // 0x14181e5a8: mov r15, rax
    r15 = v19779;

    // 0x14181e5b2: or r9, r8
    r9 = v19696;

    // 0x14181e5ce: or rax, r9
    rax = v19808;

    // 0x14181e5e0: mov rax, qword ptr [rbp - 0x60]
    rax = v10306;

    // 0x14181e5f7: mov r9, rax
    r9 = v19899;

    // 0x14181e5fa: xor r9, r8
    r9 = v19901;

    // 0x14181e601: mov rcx, r9
    rcx = v19912;

    // 0x14181e608: mov rdx, r9
    rdx = v19912;

    // 0x14181e61f: mov r15, rax
    r15 = v19899;

    // 0x14181e622: xor r15, r10
    r15 = v19948;

    // 0x14181e629: mov rcx, r15
    rcx = v19959;

    // 0x14181e630: mov r9, r15
    r9 = v19959;

    // 0x14181e652: mov r10, rax
    r10 = v19899;

    // 0x14181e655: xor r10, r8
    r10 = v20010;

    // 0x14181e65c: mov rcx, r10
    rcx = v20021;

    // 0x14181e663: mov r15, r10
    r15 = v20021;

    // 0x14181e691: or r8, rcx
    r8 = v20052;

    // 0x14181e69e: xor rax, r9
    rax = v20093;

    // 0x14181e6a5: mov rcx, rax
    rcx = v20102;

    // 0x14181e6ac: mov r10, rax
    r10 = v20102;

    // 0x14181e6cf: or rcx, r8
    rcx = v20086;

    // 0x14181e6d5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7440;

    // 0x14181e6f5: mov r10, rdx
    r10 = v20206;

    // 0x14181e6f8: xor r10, r9
    r10 = v20208;

    // 0x14181e6ff: mov rcx, r10
    rcx = v20219;

    // 0x14181e706: mov r8, r10
    r8 = v20219;

    // 0x14181e724: mov r9, rdx
    r9 = v20206;

    // 0x14181e727: xor r9, rax
    r9 = v20266;

    // 0x14181e72e: mov rcx, r9
    rcx = v20277;

    // 0x14181e735: mov r10, r9
    r10 = v20277;

    // 0x14181e760: mov r10, rdx
    r10 = v20206;

    // 0x14181e763: xor r10, rax
    r10 = v20333;

    // 0x14181e76a: mov rcx, r10
    rcx = v20344;

    // 0x14181e771: mov r15, r10
    r15 = v20344;

    // 0x14181e79c: xor rdx, rsi
    rdx = v20400;

    // 0x14181e7a3: mov rcx, rdx
    rcx = v20409;

    // 0x14181e7aa: mov r15, rdx
    r15 = v20409;

    // 0x14181e7b4: or r10, r9
    r10 = v20326;

    // 0x14181e7d0: or rcx, r10
    rcx = v20438;

    // 0x14181e7e6: and rbx, rcx
    rbx = v20503;

    // 0x14181e7ec: mov rax, rbx
    rax = v20512;

    // 0x14181e7f3: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7018;

    // 0x14181e80d: mov r10, rdx
    r10 = v20549;

    // 0x14181e810: xor r10, r9
    r10 = v20551;

    // 0x14181e817: mov rcx, r10
    rcx = v20562;

    // 0x14181e81e: mov r8, r10
    r8 = v20562;

    // 0x14181e832: mov r12, rdx
    r12 = v20549;

    // 0x14181e835: xor r12, r15
    r12 = v20591;

    // 0x14181e83c: mov rcx, r12
    rcx = v20602;

    // 0x14181e843: mov r13, r12
    r13 = v20602;

    // 0x14181e875: mov r15, rdx
    r15 = v20549;

    // 0x14181e878: xor r15, r9
    r15 = v20669;

    // 0x14181e87f: mov rcx, r15
    rcx = v20680;

    // 0x14181e886: mov r12, r15
    r12 = v20680;

    // 0x14181e88d: shr r12, cl
    r12 = v20695;

    // 0x14181e8a7: or r9, r10
    r9 = v20662;

    // 0x14181e8b4: xor rdx, r10
    rdx = v20743;

    // 0x14181e8bb: mov rcx, rdx
    rcx = v20752;

    // 0x14181e8c2: mov r15, rdx
    r15 = v20752;

    // 0x14181e8e5: or rcx, r9
    rcx = v20736;

    // 0x14181e8f3: mov r10, rax
    r10 = v20519;

    // 0x14181e900: and r10, rcx
    r10 = v20843;

    // 0x14181e906: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10153;

    // 0x14181e913: mov r15, rdx
    r15 = v20876;

    // 0x14181e920: xor r15, rax
    r15 = v20880;

    // 0x14181e927: mov rcx, r15
    rcx = v20889;

    // 0x14181e92e: mov r8, r15
    r8 = v20889;

    // 0x14181e942: mov r13, rdx
    r13 = v20876;

    // 0x14181e945: xor r13, r12
    r13 = v20918;

    // 0x14181e94c: mov rcx, r13
    rcx = v20929;

    // 0x14181e953: mov r9, r13
    r9 = v20929;

    // 0x14181e96e: mov r15, rdx
    r15 = v20876;

    // 0x14181e971: xor r15, rsi
    r15 = v20400;

    // 0x14181e978: mov rcx, r15
    rcx = v20996;

    // 0x14181e97f: mov r12, r15
    r12 = v20996;

    // 0x14181e9ad: or rax, rcx
    rax = v21027;

    // 0x14181e9ba: xor rdx, r9
    rdx = v21068;

    // 0x14181e9c1: mov rcx, rdx
    rcx = v21077;

    // 0x14181e9c8: mov r15, rdx
    r15 = v21077;

    // 0x14181e9f1: or rcx, rax
    rcx = v21061;

    // 0x14181ea14: and r10, rax
    r10 = v21180;

    // 0x14181ea21: mov r12, qword ptr [rbp - 0x350]
    r12 = v9463;

    // 0x14181ea28: mov r9, r12
    r9 = v21191;

    // 0x14181ea2b: xor r9, r8
    r9 = v21189;

    // 0x14181ea32: mov rcx, r9
    rcx = v21202;

    // 0x14181ea39: mov rax, r9
    rax = v21202;

    // 0x14181ea43: or r10, rdx
    r10 = 0xffffffffffffffff;

    // 0x14181ea57: mov r8, r12
    r8 = v21191;

    // 0x14181ea5a: xor r8, rdx
    r8 = v21249;

    // 0x14181ea61: mov rcx, r8
    rcx = v21260;

    // 0x14181ea68: mov r9, r8
    r9 = v21260;

    // 0x14181ea93: mov r9, r12
    r9 = v21191;

    // 0x14181ea96: xor r9, r8
    r9 = v21316;

    // 0x14181ea9d: mov rcx, r9
    rcx = v21327;

    // 0x14181eaa4: mov r15, r9
    r15 = v21327;

    // 0x14181eacf: mov r15, r12
    r15 = v21191;

    // 0x14181ead2: xor r15, r9
    r15 = v21383;

    // 0x14181ead9: mov rcx, r15
    rcx = v21394;

    // 0x14181eadc: mov r12, r15
    r12 = v21394;

    // 0x14181eaea: or r8, rdx
    r8 = v21309;

    // 0x14181eb06: or rax, r8
    rax = v21423;

    // 0x14181eb27: mov r9, rax
    r9 = v21499;

    // 0x14181eb2a: xor r9, r8
    r9 = v21501;

    // 0x14181eb31: mov rcx, r9
    rcx = v21512;

    // 0x14181eb38: mov rdx, r9
    rdx = v21512;

    // 0x14181eb4c: mov r12, rax
    r12 = v21499;

    // 0x14181eb4f: xor r12, r15
    r12 = v21541;

    // 0x14181eb56: mov rcx, r12
    rcx = v21552;

    // 0x14181eb5d: mov r13, r12
    r13 = v21552;

    // 0x14181eb8f: mov r15, rax
    r15 = v21499;

    // 0x14181eb92: xor r15, r8
    r15 = v21619;

    // 0x14181eb99: mov rcx, r15
    rcx = v21630;

    // 0x14181eba0: mov r12, r15
    r12 = v21630;

    // 0x14181ebc1: or r8, r9
    r8 = v21612;

    // 0x14181ebce: xor rax, r9
    rax = v21693;

    // 0x14181ebd5: mov rcx, rax
    rcx = v21702;

    // 0x14181ebdc: mov r15, rax
    r15 = v21702;

    // 0x14181ec05: or rax, r8
    rax = v21686;

    // 0x14181ec38: mov r15, rax
    r15 = v21827;

    // 0x14181ec3b: xor r15, r9
    r15 = v21829;

    // 0x14181ec42: mov rcx, r15
    rcx = v21840;

    // 0x14181ec49: mov rdx, r15
    rdx = v21840;

    // 0x14181ec61: mov r8, rax
    r8 = v21827;

    // 0x14181ec6e: xor r8, rsi
    r8 = v21896;

    // 0x14181ec75: mov rcx, r8
    rcx = v21905;

    // 0x14181ec7c: mov r9, r8
    r9 = v21905;

    // 0x14181ec83: shr r9, cl
    r9 = v21920;

    // 0x14181eca7: mov r15, rax
    r15 = v21827;

    // 0x14181ecaa: xor r15, r9
    r15 = v21961;

    // 0x14181ecb1: mov rcx, r15
    rcx = v21972;

    // 0x14181ecb8: mov r12, r15
    r12 = v21972;

    // 0x14181ece3: xor rax, r15
    rax = v22028;

    // 0x14181ecea: mov rcx, rax
    rcx = v22037;

    // 0x14181ecf1: mov r12, rax
    r12 = v22037;

    // 0x14181ecfb: or r9, r8
    r9 = v21954;

    // 0x14181ed17: or rax, r9
    rax = v22066;

    // 0x14181ed24: mov rax, qword ptr [rbp - 0x70]
    rax = v8553;

    // 0x14181ed4a: mov r15, rax
    r15 = v22170;

    // 0x14181ed4d: xor r15, r8
    r15 = v22172;

    // 0x14181ed54: mov rcx, r15
    rcx = v22183;

    // 0x14181ed5b: mov r9, r15
    r9 = v22183;

    // 0x14181ed79: mov r15, rax
    r15 = v22170;

    // 0x14181ed7c: xor r15, r8
    r15 = v22230;

    // 0x14181ed83: mov rcx, r15
    rcx = v22241;

    // 0x14181ed8a: mov rdx, r15
    rdx = v22241;

    // 0x14181edb5: mov r15, rax
    r15 = v22170;

    // 0x14181edb8: xor r15, r9
    r15 = v22297;

    // 0x14181edbf: mov rcx, r15
    rcx = v22308;

    // 0x14181edc6: mov r12, r15
    r12 = v22308;

    // 0x14181edf1: xor rax, r15
    rax = v22364;

    // 0x14181edf8: mov rcx, rax
    rcx = v22373;

    // 0x14181edff: mov r12, rax
    r12 = v22373;

    // 0x14181ee09: or r9, r8
    r9 = v22290;

    // 0x14181ee25: or rax, r9
    rax = v22402;

    // 0x14181ee2f: mov rax, qword ptr [rbp - 0x118]
    rax = v7205;

    // 0x14181ee58: mov r15, rax
    r15 = v22506;

    // 0x14181ee5b: xor r15, r9
    r15 = v22508;

    // 0x14181ee62: mov rcx, r15
    rcx = v22519;

    // 0x14181ee69: mov r8, r15
    r8 = v22519;

    // 0x14181ee87: mov r15, rax
    r15 = v22506;

    // 0x14181ee8a: xor r15, r9
    r15 = v22566;

    // 0x14181ee91: mov rcx, r15
    rcx = v22577;

    // 0x14181ee98: mov rdx, r15
    rdx = v22577;

    // 0x14181eec3: mov r15, rax
    r15 = v22506;

    // 0x14181eec6: xor r15, r8
    r15 = v22633;

    // 0x14181eecd: mov rcx, r15
    rcx = v22644;

    // 0x14181eed4: mov r12, r15
    r12 = v22644;

    // 0x14181eeff: xor rax, r15
    rax = v22700;

    // 0x14181ef06: mov rcx, rax
    rcx = v22709;

    // 0x14181ef0d: mov r12, rax
    r12 = v22709;

    // 0x14181ef17: or r8, r9
    r8 = v22626;

    // 0x14181ef33: or rax, r8
    rax = v22738;

    // 0x14181ef39: mov ebx, ecx
    rbx = 0x1;

    // 0x14181ef41: or r13, rcx
    r13 = 0xffffffffffffffff;

    // 0x14181ef44: mov rax, qword ptr [rbp - 0x30]
    rax = v10446;

    // 0x14181ef51: movzx esi, al
    rsi = 0x0;

    // 0x14181ef5e: mov r9, rsi
    r9 = v22829;

    // 0x14181ef61: xor r9, r8
    r9 = v22831;

    // 0x14181ef68: mov rcx, r9
    rcx = v22842;

    // 0x14181ef6f: mov rdx, r9
    rdx = v22842;

    // 0x14181ef83: mov rax, rsi
    rax = v22829;

    // 0x14181ef86: xor rax, r15
    rax = v22871;

    // 0x14181ef8d: mov rcx, rax
    rcx = v22882;

    // 0x14181ef94: mov r12, rax
    r12 = v22882;

    // 0x14181efa1: imul rdx, r8
    rdx = 0x62fa6c098d818e4b;

    // 0x14181efac: xor r12, rdx
    r12 = 0x9cef2309f6d49b4b;

    // 0x14181efb9: xor rax, r12
    rax = 0x0;

    // 0x14181efbc: movabs r8, 0x54cd36531b11a969
    r8 = 0x54cd36531b11a969;

    // 0x14181efc6: mov r9, rsi
    r9 = v22829;

    // 0x14181efc9: xor r9, r8
    r9 = v22949;

    // 0x14181efcc: imul r9, r8
    r9 = 0x3df2e10a160dcd11;

    // 0x14181efd0: mov rcx, r9
    rcx = v22960;

    // 0x14181efd3: shr rcx, 0x3c
    rcx = 0x3;

    // 0x14181efd7: mov r15, r9
    r15 = v22960;

    // 0x14181efda: shr r15, 0x20
    r15 = 0x3df2e10a;

    // 0x14046d1de: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14046d1e3;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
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
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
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
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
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
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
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

    // 0x14046d1ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cad564: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x28;
    *(uint8_t*)0x7fff001fee46 = 0xa0;
    *(uint8_t*)0x7fff001fee45 = 0x29;
    *(uint8_t*)0x7fff001fee44 = 0xa9;
    *(uint8_t*)0x7fff001fee43 = 0x6d;
    *(uint8_t*)0x7fff001fee42 = 0xad;
    *(uint8_t*)0x7fff001fee41 = 0x6f;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cad575: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x4a;
    *(uint8_t*)0x7fff001fefde = 0x13;
    *(uint8_t*)0x7fff001fefdd = 0x5f;
    *(uint8_t*)0x7fff001fefdc = 0x65;
    *(uint8_t*)0x7fff001fefdb = 0x1c;
    *(uint8_t*)0x7fff001fefda = 0x74;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14181b056: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14181b071: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14181b08e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbadd668c58b97ecb;

    // 0x14181b095: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v2833;

    // 0x14181b0a8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbadd668c58b97ecc;

    // 0x14181b0b2: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2863;

    // 0x14181b0c1: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2878;

    // 0x14181b0cb: mov qword ptr [rbp - 0x2f0], r15
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x7f;
    *(uint8_t*)0x7fff001feb44 = 0xff;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x1f;
    *(uint8_t*)0x7fff001feb41 = 0xf0;
    *(uint64_t*)0x7fff001feb40 = v2792;

    // 0x14181b184: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181b18d: cmp rcx, r10
    *(bytes<0>*)<sym> = v3075;

    // 0x14181b1d5: mov qword ptr [rbp - 0x170], r14
    *(uint64_t*)0x7fff001fecc0 = v3210;

    // 0x14181b24e: mov qword ptr [rbp - 0x360], r13
    *(uint8_t*)0x7fff001fead7 = t380;
    *(uint8_t*)0x7fff001fead6 = t381;
    *(uint8_t*)0x7fff001fead5 = t382;
    *(uint8_t*)0x7fff001fead4 = t383;
    *(uint8_t*)0x7fff001fead3 = t384;
    *(uint8_t*)0x7fff001fead2 = t385;
    *(uint8_t*)0x7fff001fead1 = t386;
    *(uint64_t*)0x7fff001fead0 = v3283;

    // 0x14181b28c: cmp r11, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x14181b293: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3452;

    // 0x14181b29e: mov dword ptr [rbp - 0x1f0], edi
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = t388;
    *(uint32_t*)0x7fff001fec40 = t389;

    // 0x14181b2b1: cmp rsi, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x14181b2b8: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v3491;

    // 0x14181b2c3: mov byte ptr [rbp - 0xd], r10b
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee23 = t391;

    // 0x14181b2d6: cmp rax, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x14181b2dd: mov qword ptr [rbp - 0x300], r11
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v3534;

    // 0x14181b2e8: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v3547;

    // 0x14181b2ef: mov eax, r10d
    *(bytes<0>*)<sym> = t393;

    // 0x14181b2f5: movzx ecx, al
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x14181b2f8: and ecx, edi
    *(bytes<0>*)<sym> = t396;

    // 0x14181b30b: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t397;
    *(uint8_t*)0x7fff001fec26 = t398;
    *(uint8_t*)0x7fff001fec25 = t399;
    *(uint8_t*)0x7fff001fec24 = t400;
    *(uint8_t*)0x7fff001fec23 = t401;
    *(uint8_t*)0x7fff001fec22 = t402;
    *(uint8_t*)0x7fff001fec21 = t403;
    *(uint64_t*)0x7fff001fec20 = v3575;

    // 0x14181b315: mov qword ptr [rbp - 0x3b0], r12
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x7f;
    *(uint8_t*)0x7fff001fea84 = 0xff;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x1f;
    *(uint8_t*)0x7fff001fea81 = 0xee;
    *(uint64_t*)0x7fff001fea80 = v2673;

    // 0x14181b324: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = t404;
    *(uint8_t*)0x7fff001fea76 = t405;
    *(uint8_t*)0x7fff001fea75 = t406;
    *(uint8_t*)0x7fff001fea74 = t407;
    *(uint8_t*)0x7fff001fea73 = t408;
    *(uint8_t*)0x7fff001fea72 = t409;
    *(uint8_t*)0x7fff001fea71 = t410;
    *(uint64_t*)0x7fff001fea70 = v3614;

    // 0x14181b32f: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x28;
    *(uint8_t*)0x7fff001febee = 0xa0;
    *(uint8_t*)0x7fff001febed = 0x29;
    *(uint8_t*)0x7fff001febec = 0xa9;
    *(uint8_t*)0x7fff001febeb = 0x6d;
    *(uint8_t*)0x7fff001febea = 0xad;
    *(uint8_t*)0x7fff001febe9 = 0x6f;
    *(uint64_t*)0x7fff001febe8 = v3633;

    // 0x14181b33b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t411;
    *(uint8_t*)0x7fff001fecae = t412;
    *(uint8_t*)0x7fff001fecad = t413;
    *(uint8_t*)0x7fff001fecac = t414;
    *(uint8_t*)0x7fff001fecab = t415;
    *(uint8_t*)0x7fff001fecaa = t416;
    *(uint8_t*)0x7fff001feca9 = t417;
    *(uint64_t*)0x7fff001feca8 = v3646;

    // 0x14181b347: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t418;
    *(uint8_t*)0x7fff001fece6 = t419;
    *(uint8_t*)0x7fff001fece5 = t420;
    *(uint8_t*)0x7fff001fece4 = t421;
    *(uint8_t*)0x7fff001fece3 = t422;
    *(uint8_t*)0x7fff001fece2 = t423;
    *(uint8_t*)0x7fff001fece1 = t424;
    *(uint64_t*)0x7fff001fece0 = v3659;

    // 0x14181b353: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3672;

    // 0x14181b363: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3687;

    // 0x14181b36e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3700;

    // 0x14181b379: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3713;

    // 0x14181b384: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3726;

    // 0x14181b392: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3739;

    // 0x14181b3a0: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3752;

    // 0x14181b3bc: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3769;

    // 0x14181b3ca: mov qword ptr [rbp - 0x370], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v3782;

    // 0x14181b3d8: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v3795;

    // 0x14181b3e6: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v3808;

    // 0x14181b3f7: mov qword ptr [rsi + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v3210;

    // 0x14181b40b: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8d9896927b011945;

    // 0x14181b412: mov dword ptr [rbp - 0x1d8], edi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x1;
    *(uint32_t*)0x7fff001fec58 = 0x1;

    // 0x14181b424: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8d9896927b011946;

    // 0x14181b44e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3879;

    // 0x14181b476: cmp r9, rdi
    *(bytes<0>*)<sym> = t425;

    // 0x14181b479: adc ecx, 0
    *(bytes<0>*)<sym> = t426;

    // 0x14181b4eb: mov qword ptr [rbp - 0x3b8], r11
    *(uint8_t*)0x7fff001fea7f = t427;
    *(uint8_t*)0x7fff001fea7e = t428;
    *(uint8_t*)0x7fff001fea7d = t429;
    *(uint8_t*)0x7fff001fea7c = t430;
    *(uint8_t*)0x7fff001fea7b = t431;
    *(uint8_t*)0x7fff001fea7a = t432;
    *(uint8_t*)0x7fff001fea79 = t433;
    *(uint64_t*)0x7fff001fea78 = v4106;

    // 0x14181b509: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4140;

    // 0x14181b524: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t434;
    *(uint8_t*)0x7fff001fed96 = t435;
    *(uint8_t*)0x7fff001fed95 = t436;
    *(uint8_t*)0x7fff001fed94 = t437;
    *(uint8_t*)0x7fff001fed93 = t438;
    *(uint8_t*)0x7fff001fed92 = t439;
    *(uint8_t*)0x7fff001fed91 = t440;
    *(uint64_t*)0x7fff001fed90 = v4172;

    // 0x14181b552: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t441;
    *(uint8_t*)0x7fff001fee1e = t442;
    *(uint8_t*)0x7fff001fee1d = t443;
    *(uint8_t*)0x7fff001fee1c = t444;
    *(uint8_t*)0x7fff001fee1b = t445;
    *(uint8_t*)0x7fff001fee1a = t446;
    *(uint8_t*)0x7fff001fee19 = t447;
    *(uint64_t*)0x7fff001fee18 = v4212;

    // 0x14181b556: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t448;
    *(uint8_t*)0x7fff001fedde = t449;
    *(uint8_t*)0x7fff001feddd = t450;
    *(uint8_t*)0x7fff001feddc = t451;
    *(uint8_t*)0x7fff001feddb = t452;
    *(uint8_t*)0x7fff001fedda = t453;
    *(uint8_t*)0x7fff001fedd9 = t454;
    *(uint64_t*)0x7fff001fedd8 = v3767;

    // 0x14181b565: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4093;

    // 0x14181b57d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t455;

    // 0x14181b58d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x14181b590: lea esi, [r8 + rdi]
    *(bytes<0>*)<sym> = t457;

    // 0x14181b594: adc r8d, edi
    *(bytes<0>*)<sym> = t458;

    // 0x14181b5ba: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = t459;
    *(uint8_t*)0x7fff001feade = t460;
    *(uint8_t*)0x7fff001feadd = t461;
    *(uint8_t*)0x7fff001feadc = t462;
    *(uint8_t*)0x7fff001feadb = t463;
    *(uint8_t*)0x7fff001feada = t464;
    *(uint8_t*)0x7fff001fead9 = t465;
    *(uint64_t*)0x7fff001fead8 = v4357;

    // 0x14181b5c8: dec r8d
    *(bytes<0>*)<sym> = t466;

    // 0x14181b5cb: shr r8d, 0x1c
    *(bytes<0>*)<sym> = t467;

    // 0x14181b5cf: and r8d, 1
    *(bytes<0>*)<sym> = t468;

    // 0x14181b5d7: mov ebx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x14181b733: movzx ecx, dl
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x14181b736: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = t472;
    *(uint8_t*)0x7fff001fec62 = t473;
    *(uint8_t*)0x7fff001fec61 = t474;
    *(uint8_t*)0x7fff001fec60 = v4835;
    *(uint32_t*)0x7fff001fec60 = v4836;

    // 0x14181b73f: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4846;

    // 0x14181b75e: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t475;
    *(uint8_t*)0x7fff001feb56 = t476;
    *(uint8_t*)0x7fff001feb55 = t477;
    *(uint8_t*)0x7fff001feb54 = t478;
    *(uint8_t*)0x7fff001feb53 = t479;
    *(uint8_t*)0x7fff001feb52 = t480;
    *(uint8_t*)0x7fff001feb51 = t481;
    *(uint64_t*)0x7fff001feb50 = v4879;

    // 0x14181b768: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t482;
    *(uint8_t*)0x7fff001fee2b = t482;

    // 0x14181b7a7: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = t483;
    *(uint8_t*)0x7fff001feb66 = t484;
    *(uint8_t*)0x7fff001feb65 = t485;
    *(uint8_t*)0x7fff001feb64 = t486;
    *(uint8_t*)0x7fff001feb63 = t487;
    *(uint8_t*)0x7fff001feb62 = t488;
    *(uint8_t*)0x7fff001feb61 = t489;
    *(uint64_t*)0x7fff001feb60 = v4963;

    // 0x14181b7b2: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t490;
    *(uint8_t*)0x7fff001fee2c = t490;

    // 0x14181b7f2: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = t491;
    *(uint8_t*)0x7fff001feb6e = t492;
    *(uint8_t*)0x7fff001feb6d = t493;
    *(uint8_t*)0x7fff001feb6c = t494;
    *(uint8_t*)0x7fff001feb6b = t495;
    *(uint8_t*)0x7fff001feb6a = t496;
    *(uint8_t*)0x7fff001feb69 = t497;
    *(uint64_t*)0x7fff001feb68 = v5047;

    // 0x14181b7fd: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t498;
    *(uint8_t*)0x7fff001fee2d = t498;

    // 0x14181b83a: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4866;

    // 0x14181b8a6: mov ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x14181b8ae: movzx ecx, cl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x14181b8b4: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v5291;

    // 0x14181b8ce: mov qword ptr [rbp - 0x298], r14
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v5311;

    // 0x14181b8d8: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t502;
    *(uint8_t*)0x7fff001fed6e = t503;
    *(uint8_t*)0x7fff001fed6d = t504;
    *(uint8_t*)0x7fff001fed6c = t505;
    *(uint8_t*)0x7fff001fed6b = t506;
    *(uint8_t*)0x7fff001fed6a = t507;
    *(uint8_t*)0x7fff001fed69 = t508;
    *(uint64_t*)0x7fff001fed68 = v5337;

    // 0x14181b8f2: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v5368;

    // 0x14181b8fd: mov qword ptr [rbp - 0x160], r11
    *(uint64_t*)0x7fff001fecd0 = v5381;

    // 0x14181b914: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t509;
    *(uint8_t*)0x7fff001feb76 = t510;
    *(uint8_t*)0x7fff001feb75 = t511;
    *(uint8_t*)0x7fff001feb74 = t512;
    *(uint8_t*)0x7fff001feb73 = t513;
    *(uint8_t*)0x7fff001feb72 = t514;
    *(uint8_t*)0x7fff001feb71 = t515;
    *(uint64_t*)0x7fff001feb70 = v5405;

    // 0x14181b95e: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t516;
    *(uint8_t*)0x7fff001feb7e = t517;
    *(uint8_t*)0x7fff001feb7d = t518;
    *(uint8_t*)0x7fff001feb7c = t519;
    *(uint8_t*)0x7fff001feb7b = t520;
    *(uint8_t*)0x7fff001feb7a = t521;
    *(uint8_t*)0x7fff001feb79 = t522;
    *(uint64_t*)0x7fff001feb78 = v5487;

    // 0x14181b9a8: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = t523;
    *(uint8_t*)0x7fff001feb86 = t524;
    *(uint8_t*)0x7fff001feb85 = t525;
    *(uint8_t*)0x7fff001feb84 = t526;
    *(uint8_t*)0x7fff001feb83 = t527;
    *(uint8_t*)0x7fff001feb82 = t528;
    *(uint8_t*)0x7fff001feb81 = t529;
    *(uint64_t*)0x7fff001feb80 = v5569;

    // 0x14181b9b3: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2e = t530;

    // 0x14181b9f1: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v5653;

    // 0x14181ba02: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v5680;

    // 0x14181ba10: mov dword ptr [rbp - 0x1dc], ecx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x14181ba1f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5723;

    // 0x14181ba32: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5757;

    // 0x14181ba4c: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v5800;

    // 0x14181ba7f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5863;

    // 0x14181bb46: movzx eax, al
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x14181bb53: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6112;

    // 0x14181bb5e: mov qword ptr [rbp - 0x288], rbx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6130;

    // 0x14181bb6c: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v6147;

    // 0x14181bb7b: mov qword ptr [rbp - 0x380], r10
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v6167;

    // 0x14181bb91: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181bb98: mov dword ptr [rbp - 0x1c4], edi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint32_t*)0x7fff001fec6c = 0x1;

    // 0x14181bba8: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v5935;

    // 0x14181bbd4: mov qword ptr [rbp - 0x280], r14
    *(uint8_t*)0x7fff001febb7 = 0x1e;
    *(uint8_t*)0x7fff001febb6 = 0x99;
    *(uint8_t*)0x7fff001febb5 = 0x21;
    *(uint8_t*)0x7fff001febb4 = 0xe7;
    *(uint8_t*)0x7fff001febb3 = 0x16;
    *(uint8_t*)0x7fff001febb2 = 0x91;
    *(uint8_t*)0x7fff001febb1 = 0x3f;
    *(uint64_t*)0x7fff001febb0 = v6037;

    // 0x14181bbe5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181bc1a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14181bc2c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181bc34: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x1;
    *(uint32_t*)0x7fff001fec70 = 0x1;

    // 0x14181bc41: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v6409;

    // 0x14181bc4f: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6429;

    // 0x14181bc61: mov dword ptr [rbp - 0x1e0], eax
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x14181bc71: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v6479;

    // 0x14181bc8b: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v6515;

    // 0x14181bced: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v6660;

    // 0x14181bcff: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14181bd0a: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x14181bd16: mov dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14181bd22: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181bd2a: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v6767;

    // 0x14181bd62: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v6833;

    // 0x14181bd7d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6878;

    // 0x14181bd96: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v6922;

    // 0x14181bdb4: mov byte ptr [rbp - 0xb], r9b
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x14181bdb8: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181bdbf: cmp cl, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181bdca: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7018;

    // 0x14181be06: mov qword ptr [rbp - 0x348], r9
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v7084;

    // 0x14181be3b: mov byte ptr [rbp - 0xe], r9b
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x14181be3f: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181be45: cmp bl, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181be4d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7205;

    // 0x14181be86: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v7271;

    // 0x14181beab: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v7318;

    // 0x14181bec7: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7364;

    // 0x14181bedf: mov byte ptr [rbp - 9], r9b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14181bee3: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181beea: cmp bl, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181bef5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7440;

    // 0x14181bf7a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181bf80: mov dword ptr [rbp - 0x1b8], edx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x1;
    *(uint32_t*)0x7fff001fec78 = 0x1;

    // 0x14181bfb8: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v7585;

    // 0x14181bfcb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181bfd3: mov dword ptr [rbp - 0x1b4], ecx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint32_t*)0x7fff001fec7c = 0x1;

    // 0x14181c012: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c01d: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x1;
    *(uint32_t*)0x7fff001fec80 = 0x1;

    // 0x14181c05c: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c061: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c08a: mov dword ptr [rbp - 0x1e8], edx
    *(uint8_t*)0x7fff001fec4b = 0x96;
    *(uint8_t*)0x7fff001fec4a = 0x8a;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x968a0000;

    // 0x14181c093: mov qword ptr [rbp - 0x278], rbx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v7976;

    // 0x14181c0b0: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c0b9: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8044;

    // 0x14181c0c3: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x14181c0ce: mov dword ptr [rbp - 0x1bc], edx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14181c0f9: mov dword ptr [rbp - 0x1d4], ecx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x14181c11d: mov byte ptr [rbp - 0xa], cl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x14181c120: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c125: cmp sil, dil
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c155: mov qword ptr [rbp - 0x310], rdi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v8284;

    // 0x14181c171: mov dword ptr [rbp - 0x1ec], ebx
    *(uint8_t*)0x7fff001fec47 = 0x96;
    *(uint8_t*)0x7fff001fec46 = 0x8a;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x968a0000;

    // 0x14181c180: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c188: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14181c1b4: mov qword ptr [rbp - 0x318], rdi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v8433;

    // 0x14181c1db: mov byte ptr [rbp - 0xc], r8b
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x14181c1df: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c1ec: cmp sil, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c1f5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8553;

    // 0x14181c227: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8614;

    // 0x14181c24b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8659;

    // 0x14181c255: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c261: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8700;

    // 0x14181c283: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v8012;

    // 0x14181c29a: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8777;

    // 0x14181c2ce: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14181c2d2: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c2d8: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c2e1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8900;

    // 0x14181c31b: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8966;

    // 0x14181c33d: mov dword ptr [rbp - 0x200], edi
    *(uint8_t*)0x7fff001fec33 = 0x96;
    *(uint8_t*)0x7fff001fec32 = 0x8a;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x968a0000;

    // 0x14181c34b: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c354: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9055;

    // 0x14181c3d6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c3dd: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x14181c3e9: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v6678;

    // 0x14181c3f0: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14181c408: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c413: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c41a: mov dword ptr [rbp - 0x1cc], edi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x14181c44e: mov dword ptr [rbp - 0x1fc], esi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x14181c458: mov qword ptr [rbp - 0x260], r12
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9413;

    // 0x14181c467: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c470: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v9463;

    // 0x14181c47a: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14181c48b: mov dword ptr [rbp - 0x1ac], ecx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x14181c4ca: mov dword ptr [rbp - 0x1a8], esi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x14181c4d0: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c4d6: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c4e7: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x14181c511: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v9710;

    // 0x14181c52d: mov dword ptr [rbp - 0x1f4], edi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x14181c53d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c54d: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14181c58a: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v9912;

    // 0x14181c591: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c597: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c5ac: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9971;

    // 0x14181c5d3: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v10024;

    // 0x14181c60a: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c60f: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x14181c628: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10153;

    // 0x14181c64f: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v10208;

    // 0x14181c671: mov dword ptr [rbp - 0x50], edi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14181c67e: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c693: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10306;

    // 0x14181c6b3: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v10356;

    // 0x14181c6dc: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10405;

    // 0x14181c6e6: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c6f1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10446;

    // 0x14181c770: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c777: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x14181c7bf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c7c7: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x14181c808: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c811: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10794;

    // 0x14181c85a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c862: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x1;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x14181c8a6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14181c8ac: mov dword ptr [rbp - 0x19c], edx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint32_t*)0x7fff001fec94 = 0x1;

    // 0x14181c8ca: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v11011;

    // 0x14181c986: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x41;
    *(uint8_t*)0x7fff001feca6 = 0xf2;
    *(uint8_t*)0x7fff001feca5 = 0x86;
    *(uint8_t*)0x7fff001feca4 = 0x87;
    *(uint8_t*)0x7fff001feca3 = 0x65;
    *(uint8_t*)0x7fff001feca2 = 0xb0;
    *(uint8_t*)0x7fff001feca1 = 0x70;
    *(uint64_t*)0x7fff001feca0 = v11258;

    // 0x14181c9ad: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x81;
    *(uint8_t*)0x7fff001fed5d = 0xea;
    *(uint8_t*)0x7fff001fed5c = 0xf7;
    *(uint8_t*)0x7fff001fed5b = 0xea;
    *(uint8_t*)0x7fff001fed5a = 0x9e;
    *(uint8_t*)0x7fff001fed59 = 0xbf;
    *(uint64_t*)0x7fff001fed58 = v11288;

    // 0x14181ca0f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t533;
    *(uint8_t*)0x7fff001fed6e = t534;
    *(uint8_t*)0x7fff001fed6d = t535;
    *(uint8_t*)0x7fff001fed6c = t536;
    *(uint8_t*)0x7fff001fed6b = t537;
    *(uint8_t*)0x7fff001fed6a = t538;
    *(uint8_t*)0x7fff001fed69 = t539;
    *(uint64_t*)0x7fff001fed68 = v11407;

    // 0x14181ca93: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t540;
    *(uint8_t*)0x7fff001fecae = t541;
    *(uint8_t*)0x7fff001fecad = t542;
    *(uint8_t*)0x7fff001fecac = t543;
    *(uint8_t*)0x7fff001fecab = t544;
    *(uint8_t*)0x7fff001fecaa = t545;
    *(uint8_t*)0x7fff001feca9 = t546;
    *(uint64_t*)0x7fff001feca8 = v11527;

    // 0x14181cb03: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t547;
    *(uint8_t*)0x7fff001fece6 = t548;
    *(uint8_t*)0x7fff001fece5 = t549;
    *(uint8_t*)0x7fff001fece4 = t550;
    *(uint8_t*)0x7fff001fece3 = t551;
    *(uint8_t*)0x7fff001fece2 = t552;
    *(uint8_t*)0x7fff001fece1 = t553;
    *(uint64_t*)0x7fff001fece0 = v11655;

    // 0x14181cb35: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x80;

    // 0x14181cb69: movzx eax, al
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x14181cb79: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11616;

    // 0x14181cb83: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11388;

    // 0x14181cb94: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t556;
    *(uint8_t*)0x7fff001fecb6 = t557;
    *(uint8_t*)0x7fff001fecb5 = t558;
    *(uint8_t*)0x7fff001fecb4 = t559;
    *(uint8_t*)0x7fff001fecb3 = t560;
    *(uint8_t*)0x7fff001fecb2 = t561;
    *(uint8_t*)0x7fff001fecb1 = t562;
    *(uint64_t*)0x7fff001fecb0 = v11821;

    // 0x14181cbbc: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t563;
    *(uint8_t*)0x7fff001fed8e = t564;
    *(uint8_t*)0x7fff001fed8d = t565;
    *(uint8_t*)0x7fff001fed8c = t566;
    *(uint8_t*)0x7fff001fed8b = t567;
    *(uint8_t*)0x7fff001fed8a = t568;
    *(uint8_t*)0x7fff001fed89 = t569;
    *(uint64_t*)0x7fff001fed88 = v11872;

    // 0x14181cbe6: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t570;
    *(uint8_t*)0x7fff001fecbe = t571;
    *(uint8_t*)0x7fff001fecbd = t572;
    *(uint8_t*)0x7fff001fecbc = t573;
    *(uint8_t*)0x7fff001fecbb = t574;
    *(uint8_t*)0x7fff001fecba = t575;
    *(uint8_t*)0x7fff001fecb9 = t576;
    *(uint64_t*)0x7fff001fecb8 = v11906;

    // 0x14181cc4b: mov esi, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x14181cc56: mov ebx, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x14181cc63: movzx ecx, sil
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x14181cc73: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12071;

    // 0x14181cc82: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12093;

    // 0x14181cc89: movzx ecx, bl
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x14181cc99: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12119;

    // 0x14181cca3: movzx ecx, al
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x14181ccb8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12014;

    // 0x14181cd0a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12248;

    // 0x14181cd17: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12272;

    // 0x14181cd48: or edx, esi
    *(bytes<0>*)<sym> = t585;

    // 0x14181cd68: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12364;

    // 0x14181cd73: movzx edi, bl
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x14181cdbe: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12470;

    // 0x14181cdc8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12489;

    // 0x14181ce25: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12597;

    // 0x14181ce7d: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t588;
    *(uint8_t*)0x7fff001fed86 = t589;
    *(uint8_t*)0x7fff001fed85 = t590;
    *(uint8_t*)0x7fff001fed84 = t591;
    *(uint8_t*)0x7fff001fed83 = t592;
    *(uint8_t*)0x7fff001fed82 = t593;
    *(uint8_t*)0x7fff001fed81 = t594;
    *(uint64_t*)0x7fff001fed80 = v12700;

    // 0x14181cf59: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12962;

    // 0x14181d07a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13300;

    // 0x14181dfee: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t595;
    *(uint8_t*)0x7fff001fed86 = t596;
    *(uint8_t*)0x7fff001fed85 = t597;
    *(uint8_t*)0x7fff001fed84 = t598;
    *(uint8_t*)0x7fff001fed83 = t599;
    *(uint8_t*)0x7fff001fed82 = t600;
    *(uint8_t*)0x7fff001fed81 = t601;
    *(uint64_t*)0x7fff001fed80 = v18083;

    // 0x14181e090: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t602;
    *(uint8_t*)0x7fff001fedee = t603;
    *(uint8_t*)0x7fff001feded = t604;
    *(uint8_t*)0x7fff001fedec = t605;
    *(uint8_t*)0x7fff001fedeb = t606;
    *(uint8_t*)0x7fff001fedea = t607;
    *(uint8_t*)0x7fff001fede9 = t608;
    *(uint64_t*)0x7fff001fede8 = v18269;

    // 0x14181e0bb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t609;
    *(uint8_t*)0x7fff001fed8e = t610;
    *(uint8_t*)0x7fff001fed8d = t611;
    *(uint8_t*)0x7fff001fed8c = t612;
    *(uint8_t*)0x7fff001fed8b = t613;
    *(uint8_t*)0x7fff001fed8a = t614;
    *(uint8_t*)0x7fff001fed89 = t615;
    *(uint64_t*)0x7fff001fed88 = v18304;

    // 0x14181e0c2: mov eax, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t389;

    // 0x14181e0cb: movzx eax, al
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x14181e0d5: and r14d, eax
    *(bytes<0>*)<sym> = t618;

    // 0x14181e1ce: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18597;

    // 0x14181e1dd: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18623;

    // 0x14181e7ef: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v20512;

    // 0x14181e9fc: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x14181eb0e: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14181ec0e: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x14181ed1d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22114;

    // 0x14181ee2b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22450;
```
