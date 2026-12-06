# Devirtualized pseudocode — chain bdll_1803dff61

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dff61` |
| seed | `0x9957f7d854486c74` |
| insns_emulated | `4000` |
| expected_insns | `1290` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681afd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1250 |
| raw mem_writes | 6772 |
| stmts after lifting | 2948 |
| constant-only writes before fold | 1173 |
| constant-only writes after fold  | 1173 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 649 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681aff
```

## CSE common sub-expressions

```
    t1 = (v3168 * v3155)
    t2 = (v3185 + v3170)
    t3 = (v3706 * v3708)
    t4 = (v3716 & v3714)
    t5 = (v3659 + v3710)
    t6 = (v3751 & v3714)
    t7 = (v3766 >> 0x24)
    t8 = (v3775 >> 0x24)
    t9 = zext<?>(v3803)
   t10 = (v3804 << 0x24)
   t11 = (v3827 | v3759)
   t12 = (v3674 - v3834)
   t13 = (v4203 * v3708)
   t14 = (v4209 >> 0x33)
   t15 = (v4218 >> 0x20)
   t16 = zext<?>(v4242)
   t17 = zext<?>(v4247)
   t18 = concat(extract<63:16>(v4211), (extract<15:0>(v4211) + zext<?>(v4257)))
   t19 = zext<?>(v4271)
   t20 = zext<?>(v4279)
   t21 = zext<?>(v4287)
   t22 = (v4220 >> 0x3f)
   t23 = zext<?>(v4302)
   t24 = concat(extract<63:8>(v4303), (extract<7:0>(v4295) ^ extract<7:0>(v4287)))
   t25 = concat(extract<63:8>(v4303), ((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)))
   t26 = (v4321 ^ v4319)
   t27 = (v4323 * v4319)
   t28 = (v4334 >> 0x3c)
   t29 = (v4343 >> 0x20)
   t30 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t31 = concat(extract<63:8>(v4303), (((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287)))
   t32 = (v4352 ^ v4330)
   t33 = (v4366 * v4319)
   t34 = (v4381 ^ v4377)
   t35 = (v4383 * v4377)
   t36 = (v4394 >> 0x3c)
   t37 = (v4403 >> 0x20)
   t38 = (v4405 >> (zext<64>(extract<7:0>(v4396)) & 0x3f))
   t39 = (v4412 ^ v4390)
   t40 = (v4419 * v4377)
   t41 = (v4373 ^ v4426)
   t42 = (v4437 ^ v4430)
   t43 = (v4448 ^ v4446)
   t44 = (v4461 * v4446)
   t45 = (v4472 >> 0x3c)
   t46 = (v4481 >> 0x20)
   t47 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
   t48 = (v4490 ^ v4468)
   t49 = (v4497 * v4446)
   t50 = (v4504 ^ v4426)
   t51 = (v4517 ^ v4515)
   t52 = (v4519 * v4515)
   t53 = (v4530 >> 0x3c)
   t54 = (v4539 >> 0x20)
   t55 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t56 = (v4555 ^ v4508)
   t57 = (v4557 | v4439)
   t58 = (v4548 ^ v4526)
   t59 = (v4571 * v4515)
   t60 = (v4578 ^ v4426)
   t61 = (v4589 ^ v4582)
   t62 = (v4591 | v4564)
   t63 = concat(extract<63:8>(v4303), ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287))))
   t64 = concat(0xa36e8ed99338a3, ((v4603 == 0) ? 0x1 : 0x0))
   t65 = concat(0xa36e8ed99338a3, (((v4603 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287)))))
   t66 = zext<?>(v4616)
   t67 = concat(extract<63:8>(v4617), (extract<7:0>(v4295) ^ (((v4603 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287))))))
   t68 = concat(extract<63:8>(v4617), ((extract<7:0>(v4295) ^ (((v4603 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287))))) & extract<7:0>(v4295)))
   t69 = concat(extract<63:8>(v4617), (((extract<7:0>(v4295) ^ (((v4603 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287))))) & extract<7:0>(v4295)) ^ (((v4603 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287))))))
   t70 = zext<?>(v4834)
   t71 = zext<?>(v4837)
   t72 = (v4195 * v4838)
   t73 = (v4895 - v4893)
   t74 = (v5070 - v4893)
   t75 = (v5077 - v4905)
   t76 = (v5093 + v5085)
   t77 = -(v5118)
   t78 = (v5120 & v5128)
   t79 = -(v3710)
   t80 = zext<?>(v5162)
   t81 = zext<?>(v5171)
   t82 = (v5139 & v5128)
   t83 = zext<?>(v5195)
   t84 = (v5196 << 0x24)
   t85 = (v5204 | v5180)
   t86 = (v5220 ^ v5218)
   t87 = (v5222 * v5218)
   t88 = (v5233 >> 0x3c)
   t89 = (v5242 >> 0x20)
   t90 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t91 = (v5251 ^ v5229)
   t92 = (v5258 * v5218)
   t93 = (v5271 ^ v5269)
   t94 = (v5273 * v5269)
   t95 = (v5284 >> 0x3c)
   t96 = (v5293 >> 0x20)
   t97 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
   t98 = (v5302 ^ v5280)
   t99 = (v5309 * v5269)
  t100 = (v5265 ^ v5316)
  t101 = (v5329 ^ v5327)
  t102 = (v5331 * v5327)
  t103 = (v5342 >> 0x3c)
  t104 = (v5351 >> 0x20)
  t105 = (v5353 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
  t106 = (v5367 ^ v5320)
  t107 = (v5360 ^ v5338)
  t108 = (v5376 * v5327)
  t109 = (v5383 ^ v5316)
  t110 = (v5394 ^ v5387)
  t111 = (v5396 | v5369)
  t112 = concat(extract<63:8>(v5403), ((v5408 == 1) ? 0x1 : 0x0))
  t113 = (v5414 ^ v5412)
  t114 = (v5427 * v5412)
  t115 = (v5438 >> 0x3c)
  t116 = (v5447 >> 0x20)
  t117 = (v5449 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
  t118 = concat(extract<63:8>(v5403), (((v5408 == 1) ? 0x1 : 0x0) & 0x1))
  t119 = (v5456 ^ v5434)
  t120 = (v5470 * v5412)
  t121 = (v5477 ^ v5316)
  t122 = concat(0x0, ((v5496 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5509)
  t124 = zext<?>(v5512)
  t125 = (v5535 ^ v5533)
  t126 = (v5537 * v5533)
  t127 = (v5548 >> 0x3c)
  t128 = (v5557 >> 0x20)
  t129 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
  t130 = (v5566 ^ v5544)
  t131 = (v5573 * v5533)
  t132 = (v5580 ^ v5316)
  t133 = (v5602 - v4893)
  t134 = (v5617 - v4905)
  t135 = (v5641 + v5633)
  t136 = (v5643 * v5520)
  t137 = (v5604 + v5655)
  t138 = (v5657 + v5651)
  t139 = (v5707 - v5659)
  t140 = (v6056 - v4893)
  t141 = (v6063 - v4905)
  t142 = (v6079 - v5651)
  t143 = (v6087 - v5877)
  t144 = (v6103 + v6095)
  t145 = (v6136 + v6117)
  t146 = (v6138 + v5655)
  t147 = (v6146 + v5651)
  t148 = (v6154 + v5877)
  t149 = (v6162 + v6185)
  t150 = (v6214 - v6216)
  t151 = (v6244 + v6216)
  t152 = zext<?>(v6269)
  t153 = zext<?>(v6274)
  t154 = zext<?>(v6282)
  t155 = zext<?>(v6285)
  t156 = zext<?>(v6294)
  t157 = zext<?>(v6299)
  t158 = zext<?>(v6308)
  t159 = zext<?>(v6313)
  t160 = zext<?>(v6321)
  t161 = zext<?>(v6331)
  t162 = zext<?>(v6342)
  t163 = zext<?>(v6345)
  t164 = zext<?>(v6353)
  t165 = zext<?>(v6356)
  t166 = zext<?>(v6364)
  t167 = zext<?>(v6372)
  t168 = zext<?>(v6380)
  t169 = zext<?>(v6388)
  t170 = zext<?>(v6396)
  t171 = (v6404 >> 0x1d)
  t172 = zext<?>(v6413)
  t173 = zext<?>(v6416)
  t174 = (v6433 >> 0x1d)
  t175 = zext<?>(v6442)
  t176 = zext<?>(v6445)
  t177 = concat(0x0, (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6481)
  t179 = zext<?>(v6492)
  t180 = zext<?>(v6507)
  t181 = concat(0x0, (((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6533)
  t183 = zext<?>(v6542)
  t184 = concat(0x0, (((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6584)
  t187 = zext<?>(v6597)
  t188 = zext<?>(v6612)
  t189 = zext<?>(v6626)
  t190 = zext<?>(v6631)
  t191 = zext<?>(v6646)
  t192 = concat(0x0, (((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6671)
  t194 = zext<?>(v6680)
  t195 = (v6681 << 0x1d)
  t196 = (v6397 | v6691)
  t197 = zext<?>(v6705)
  t198 = (v6720 >> 0x3a)
  t199 = (v6729 >> 0x3a)
  t200 = zext<?>(v6738)
  t201 = concat(extract<63:8>(v6739), (extract<7:0>(v6722) | extract<7:0>(v6731)))
  t202 = concat(extract<63:8>(v6272), (((~(v6752) & ~(v6756)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6762)
  t204 = concat(extract<63:8>(v6763), ((v6776 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0) & ((v6776 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, (((((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0) & ((v6776 == 1) ? 0x1 : 0x0)) | (((~(v6752) & ~(v6756)) == 1) ? 0x1 : 0x0)))
  t207 = concat(extract<63:8>(v6748), (((~(v6796) & ~(v6800)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6804)
  t209 = zext<?>(v6813)
  t210 = concat(extract<63:8>(v6814), ((v6827 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, ((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6827 == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, (((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6827 == 1) ? 0x1 : 0x0)) | (((~(v6796) & ~(v6800)) == 1) ? 0x1 : 0x0)))
  t213 = concat(extract<63:8>(v6748), ((v6850 == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, ((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6850 == 1) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v6748), (((~(v6865) & ~(v6869)) == 1) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v6748), ((((~(v6865) & ~(v6869)) == 1) ? 0x1 : 0x0) | ((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6850 == 1) ? 0x1 : 0x0))))
  t217 = concat(extract<63:8>(v6543), (((~(v6882) & ~(v6886)) == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v6672), ((v6895 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0) & ((v6895 == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, (((((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0) & ((v6895 == 1) ? 0x1 : 0x0)) | (((~(v6882) & ~(v6886)) == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, ((((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6827 == 1) ? 0x1 : 0x0)) | (((~(v6796) & ~(v6800)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6722) | extract<7:0>(v6731))))
  t222 = concat(0x0, (((((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6827 == 1) ? 0x1 : 0x0)) | (((~(v6796) & ~(v6800)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6722) | extract<7:0>(v6731))) + (((((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0) & ((v6895 == 1) ? 0x1 : 0x0)) | (((~(v6882) & ~(v6886)) == 1) ? 0x1 : 0x0))))
  t223 = concat(extract<63:8>(v6722), (extract<7:0>(v6722) + extract<7:0>(v6731)))
  t224 = concat(extract<63:8>(v6722), ((extract<7:0>(v6722) + extract<7:0>(v6731)) + (((((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0) & ((v6776 == 1) ? 0x1 : 0x0)) | (((~(v6752) & ~(v6756)) == 1) ? 0x1 : 0x0))))
  t225 = concat(extract<63:8>(v6722), (((extract<7:0>(v6722) + extract<7:0>(v6731)) + (((((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0) & ((v6776 == 1) ? 0x1 : 0x0)) | (((~(v6752) & ~(v6756)) == 1) ? 0x1 : 0x0))) + ((((~(v6865) & ~(v6869)) == 1) ? 0x1 : 0x0) | ((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6850 == 1) ? 0x1 : 0x0)))))
  t226 = concat(extract<63:8>(v6722), ((((extract<7:0>(v6722) + extract<7:0>(v6731)) + (((((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0) & ((v6776 == 1) ? 0x1 : 0x0)) | (((~(v6752) & ~(v6756)) == 1) ? 0x1 : 0x0))) + ((((~(v6865) & ~(v6869)) == 1) ? 0x1 : 0x0) | ((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6850 == 1) ? 0x1 : 0x0)))) - (((((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6827 == 1) ? 0x1 : 0x0)) | (((~(v6796) & ~(v6800)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6722) | extract<7:0>(v6731))) + (((((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0) & ((v6895 == 1) ? 0x1 : 0x0)) | (((~(v6882) & ~(v6886)) == 1) ? 0x1 : 0x0)))))
  t227 = zext<?>(v6962)
  t228 = (v6963 << 0x3a)
  t229 = (v6698 & v6972)
  t230 = (v6974 | v6965)
  t231 = zext<?>(v6990)
  t232 = zext<?>(v7002)
  t233 = zext<?>(v7012)
  t234 = zext<?>(v7020)
  t235 = zext<?>(v7030)
  t236 = zext<?>(v7038)
  t237 = zext<?>(v7046)
  t238 = zext<?>(v7056)
  t239 = zext<?>(v7066)
  t240 = zext<?>(v7074)
  t241 = zext<?>(v7082)
  t242 = zext<?>(v7092)
  t243 = (v7102 >> 0x3d)
  t244 = concat(0x0, ((v7123 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v7127)
  t246 = concat(extract<63:8>(v7128), (0x2 * extract<7:0>(v7127)))
  t247 = concat(extract<63:8>(v7093), (extract<7:0>(v7092) | (0x2 * extract<7:0>(v7127))))
  t248 = zext<?>(v7152)
  t249 = zext<?>(v7155)
  t250 = zext<?>(v7163)
  t251 = zext<?>(v7179)
  t252 = zext<?>(v7190)
  t253 = zext<?>(v7198)
  t254 = zext<?>(v7208)
  t255 = (v7209 << 0x1d)
  t256 = zext<?>(v7225)
  t257 = zext<?>(v7230)
  t258 = (v7231 | v7218)
  t259 = zext<?>(v7245)
  t260 = zext<?>(v7253)
  t261 = concat(extract<63:8>(v7180), (extract<7:0>(v7179) >> 0x2))
  t262 = concat(extract<63:8>(v7180), ((extract<7:0>(v7179) >> 0x2) + zext<?>(v7270)))
  t263 = zext<?>(v7285)
  t264 = (v7286 << 0x3a)
  t265 = (v7238 & v6972)
  t266 = (v7295 - v6981)
  t267 = (v7302 + v7288)
  t268 = (v7318 + v6981)
  t269 = (v7345 | v4838)
  t270 = (v7347 | v7336)
  t271 = (v7361 - v7322)
  t272 = (v7363 * v7354)
  t273 = -(v7322)
  t274 = (v7377 - v7371)
  t275 = (v7371 + v7322)
  t276 = (v7393 + v7403)
  t277 = (v7426 + 0x1)
  t278 = (v7428 & v7435)
  t279 = zext<?>(v7454)
  t280 = (v7455 << 0x24)
  t281 = (v7463 | v7437)
  t282 = (v7477 * v7470)
  t283 = (v7479 + v3170)
  t284 = (v7491 * v3155)
  t285 = (v7493 - v7497)
  t286 = (v7501 * v7336)
  t287 = (v7513 - v7497)
  t288 = (v7497 + v7228)
  t289 = (v7523 + v7509)
  t290 = (v7515 - v7509)
  t291 = (v7547 + v7531)
  t292 = (v7574 ^ v7570)
  t293 = (v7576 * v7570)
  t294 = (v7587 >> 0x3c)
  t295 = (v7596 >> 0x20)
  t296 = (v7598 >> (zext<64>(extract<7:0>(v7589)) & 0x3f))
  t297 = (v7605 ^ v7583)
  t298 = (v7612 * v7570)
  t299 = (v7625 ^ v7623)
  t300 = (v7627 * v7623)
  t301 = (v7638 >> 0x3c)
  t302 = (v7634 >> 0x20)
  t303 = (v7649 >> (zext<64>(extract<7:0>(v7642)) & 0x3f))
  t304 = (v7656 ^ v7640)
  t305 = (v7663 * v7623)
  t306 = zext<?>(v7674)
  t307 = zext<?>(v7677)
  t308 = (v7670 ^ v7619)
  t309 = (v7692 ^ v7685)
  t310 = (v7701 + v7694)
  t311 = (v7711 & v7713)
  t312 = (v7726 >> 0x12)
  t313 = (v7728 & v7713)
  t314 = zext<?>(v7777)
  t315 = zext<?>(v7785)
  t316 = zext<?>(v7792)
  t317 = zext<?>(v7802)
  t318 = zext<?>(v7811)
  t319 = concat(extract<63:8>(v7773), (extract<7:0>(v7677) ^ 0x8b))
  t320 = concat(extract<63:8>(v7773), ((extract<7:0>(v7677) ^ 0x8b) + 0xec))
  t321 = zext<?>(v7834)
  t322 = concat(extract<63:8>(v7835), (((extract<7:0>(v7677) ^ 0x8b) + 0xec) & 0x1f))
  t323 = concat(extract<63:8>(v7775), (extract<7:0>(v7677) ^ 0xc0))
  t324 = concat(extract<63:8>(v7775), ((extract<7:0>(v7677) ^ 0xc0) + 0xcd))
  t325 = zext<?>(v7859)
  t326 = concat(extract<63:8>(v7860), (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) & 0x1f))
  t327 = zext<?>(v7869)
  t328 = concat(0x0, (extract<15:0>(v7869) + zext<?>(v7888)))
  t329 = zext<?>(v7902)
  t330 = zext<?>(v7905)
  t331 = zext<?>(v7913)
  t332 = concat(extract<63:8>(v7914), (extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)))
  t333 = zext<?>(v7929)
  t334 = zext<?>(v7932)
  t335 = concat(extract<63:8>(v7914), ((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) | ((extract<7:0>(v7677) ^ 0xc0) + 0xcd)))
  t336 = concat(extract<63:8>(v7933), (extract<7:0>((v7921 + v7851)) - ((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) | ((extract<7:0>(v7677) ^ 0xc0) + 0xcd))))
  t337 = concat(extract<63:8>(v7930), ((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) & 0x1f))
  t338 = concat(extract<63:8>(v7942), (extract<7:0>((v7921 + v7851)) & 0x1f))
  t339 = concat(extract<63:8>(v7773), (((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5))
  t340 = concat(extract<63:8>(v7775), (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5))
  t341 = concat(extract<63:8>(v7773), ((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)))
  t342 = zext<?>(v7996)
  t343 = concat(extract<63:8>(v7997), (((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) | (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)))
  t344 = concat(extract<63:8>(v7773), ((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) + (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8008)))
  t345 = concat(extract<63:8>(v7933), ((extract<7:0>((v7921 + v7851)) - ((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) | ((extract<7:0>(v7677) ^ 0xc0) + 0xcd))) & 0x1f))
  t346 = concat(extract<63:8>(v7773), (((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) + (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8008)) - ((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) | (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8031))))
  t347 = concat(extract<63:8>(v7773), ((((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) + (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8008)) - ((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) | (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8031))) << 0x5))
  t348 = concat(extract<63:8>(v7773), (((((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) + (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8008)) - ((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) | (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8031))) << 0x5) | ((extract<7:0>((v7921 + v7851)) - ((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) | ((extract<7:0>(v7677) ^ 0xc0) + 0xcd))) & 0x1f)))
  t349 = zext<?>(v8059)
  t350 = zext<?>(v8067)
  t351 = zext<?>(v8088)
  t352 = (v8096 * v8089)
  t353 = (v8124 * v7330)
  t354 = -(v8136)
  t355 = (v8160 + v8144)
  t356 = (v8172 - v8174)
  t357 = (v8184 + v8174)
  t358 = -(v8211)
  t359 = (v8221 + v8211)
  t360 = (v8268 - v8262)
  t361 = (v7354 | v5875)
  t362 = (v8276 * v8299)
  t363 = (v8317 + v8284)
  t364 = zext<?>(v8331)
  t365 = (v8341 >> 0x2d)
  t366 = zext<?>(v8350)
  t367 = zext<?>(v8353)
  t368 = zext<?>(v8361)
  t369 = zext<?>(v8371)
  t370 = zext<?>(v8380)
  t371 = zext<?>(v8383)
  t372 = zext<?>(v8392)
  t373 = zext<?>(v8401)
  t374 = (v8339 >> 0x3c)
  t375 = zext<?>(v8416)
  t376 = zext<?>(v8424)
  t377 = zext<?>(v8432)
  t378 = zext<?>(v8437)
  t379 = zext<?>(v8445)
  t380 = zext<?>(v8453)
  t381 = (v8461 >> 0x1d)
  t382 = zext<?>(v8472)
  t383 = zext<?>(v8475)
  t384 = concat(0x0, (((~(v8492) & ~(v8496)) == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v8500)
  t386 = zext<?>(v8511)
  t387 = concat(0x0, (((~(v8528) & ~(v8532)) == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v8536)
  t389 = zext<?>(v8544)
  t390 = zext<?>(v8552)
  t391 = zext<?>(v8555)
  t392 = zext<?>(v8571)
  t393 = zext<?>(v8580)
  t394 = (v8572 << 0x1d)
  t395 = (v8454 | v8588)
  t396 = (v8463 >> 0x3a)
  t397 = concat(extract<63:8>(v8446), (((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0))
  t398 = zext<?>(v8629)
  t399 = concat(extract<63:8>(v8619), ((v8636 == 1) ? 0x1 : 0x0))
  t400 = concat(0x0, ((((~(v8492) & ~(v8496)) == 1) ? 0x1 : 0x0) & ((v8636 == 1) ? 0x1 : 0x0)))
  t401 = concat(0x0, (((((~(v8492) & ~(v8496)) == 1) ? 0x1 : 0x0) & ((v8636 == 1) ? 0x1 : 0x0)) | (((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0)))
  t402 = concat(0x0, (((((((~(v8492) & ~(v8496)) == 1) ? 0x1 : 0x0) & ((v8636 == 1) ? 0x1 : 0x0)) | (((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8602)) + zext<?>(v8656)))
  t403 = (v8595 & v8772)
  t404 = zext<?>(v8782)
  t405 = (v8783 << 0x3a)
  t406 = (v8794 + v8785)
  t407 = (v8814 - v8810)
  t408 = (v8816 * v8299)
  t409 = (v8824 + v8830)
  t410 = -(v8857)
  t411 = (v8871 + v8857)
  t412 = (v8924 * v8926)
  t413 = (v8926 + v8922)
  t414 = (v8928 + v8922)
  t415 = (v8991 * v9007)
  t416 = (v8983 + v9009)
  t417 = (v8999 - v9009)
  t418 = (v9029 + v9013)
  t419 = (v9052 * v9054)
  t420 = (v9060 + v9056)
  t421 = (v9062 + 0x55afe)
  t422 = (v9056 - v9078)
  t423 = (v9090 + v9082)
  t424 = (v9220 * v9054)
  t425 = (v9234 - v9228)
  t426 = (v9250 + v9242)
  t427 = (v9264 + v9228)
  t428 = (v9272 + v9260)
  t429 = (v9288 - v9280)
  t430 = (v9298 + v9280)
  t431 = (v9290 * v9007)
  t432 = (v9300 + v9308)
  t433 = (v9365 * v9007)
  t434 = (v9385 + v9393)
  t435 = (v9335 + v5584)
  t436 = (v9448 * v9054)
  t437 = (v9462 + v9454)
  t438 = (v9464 * v9007)
  t439 = (v9454 - v9472)
  t440 = (v9484 + v9476)
  t441 = (v9476 - v9494)
  t442 = (v9506 + v9498)
  t443 = (v9450 + v9343)
  t444 = (v9520 + v9078)
  t445 = (v9536 + v9472)
  t446 = (v9544 + v9494)
  t447 = (v9560 + v8662)
  t448 = (v9576 + v9568)
  t449 = (v9806 * v9804)
  t450 = (v9812 >> 0x20)
  t451 = (v9821 >> 0x3c)
  t452 = (v9814 >> (zext<64>(extract<7:0>(v9823)) & 0x3f))
  t453 = (v9808 ^ v9830)
  t454 = (v9868 * v9804)
  t455 = (v9875 ^ v9642)
  t456 = (v9930 * v9879)
  t457 = (v9936 ^ v9932)
  t458 = zext<?>(v9958)
  t459 = (v9968 * v9879)
  t460 = (v9974 ^ v9970)
  t461 = (((~(v10023) & ~(v10027)) == 1) ? v9976 : v10019)
  t462 = (v10031 * v9879)
  t463 = (v10037 ^ v9642)
  t464 = (v10050 ^ v10033)
  t465 = (v10064 * v9879)
  t466 = (v10070 - v10066)
  t467 = extract<63:56>(v2059)
  t468 = extract<55:48>(v2059)
  t469 = extract<47:40>(v2059)
  t470 = extract<39:32>(v2059)
  t471 = extract<31:24>(v2059)
  t472 = extract<23:16>(v2059)
  t473 = extract<15:8>(v2059)
  t474 = extract<63:56>(v2050)
  t475 = extract<55:48>(v2050)
  t476 = extract<47:40>(v2050)
  t477 = extract<39:32>(v2050)
  t478 = extract<31:24>(v2050)
  t479 = extract<23:16>(v2050)
  t480 = extract<15:8>(v2050)
  t481 = extract<63:56>(v2056)
  t482 = extract<55:48>(v2056)
  t483 = extract<47:40>(v2056)
  t484 = extract<39:32>(v2056)
  t485 = extract<31:24>(v2056)
  t486 = extract<23:16>(v2056)
  t487 = extract<15:8>(v2056)
  t488 = extract<63:56>(v2048)
  t489 = extract<55:48>(v2048)
  t490 = extract<47:40>(v2048)
  t491 = extract<39:32>(v2048)
  t492 = extract<31:24>(v2048)
  t493 = extract<23:16>(v2048)
  t494 = extract<15:8>(v2048)
  t495 = extract<63:56>(v2049)
  t496 = extract<55:48>(v2049)
  t497 = extract<47:40>(v2049)
  t498 = extract<39:32>(v2049)
  t499 = extract<31:24>(v2049)
  t500 = extract<23:16>(v2049)
  t501 = extract<15:8>(v2049)
  t502 = extract<63:56>(v2055)
  t503 = extract<55:48>(v2055)
  t504 = extract<47:40>(v2055)
  t505 = extract<39:32>(v2055)
  t506 = extract<31:24>(v2055)
  t507 = extract<23:16>(v2055)
  t508 = extract<15:8>(v2055)
  t509 = extract<63:56>(v2054)
  t510 = extract<55:48>(v2054)
  t511 = extract<47:40>(v2054)
  t512 = extract<39:32>(v2054)
  t513 = extract<31:24>(v2054)
  t514 = extract<23:16>(v2054)
  t515 = extract<15:8>(v2054)
  t516 = extract<63:56>(v2051)
  t517 = extract<55:48>(v2051)
  t518 = extract<47:40>(v2051)
  t519 = extract<39:32>(v2051)
  t520 = extract<31:24>(v2051)
  t521 = extract<23:16>(v2051)
  t522 = extract<15:8>(v2051)
  t523 = extract<63:56>(v2247)
  t524 = extract<55:48>(v2247)
  t525 = extract<47:40>(v2247)
  t526 = extract<39:32>(v2247)
  t527 = extract<31:24>(v2247)
  t528 = extract<23:16>(v2247)
  t529 = extract<15:8>(v2247)
  t530 = extract<63:56>(v2058)
  t531 = extract<55:48>(v2058)
  t532 = extract<47:40>(v2058)
  t533 = extract<39:32>(v2058)
  t534 = extract<31:24>(v2058)
  t535 = extract<23:16>(v2058)
  t536 = extract<15:8>(v2058)
  t537 = extract<63:56>(v2053)
  t538 = extract<55:48>(v2053)
  t539 = extract<47:40>(v2053)
  t540 = extract<39:32>(v2053)
  t541 = extract<31:24>(v2053)
  t542 = extract<23:16>(v2053)
  t543 = extract<15:8>(v2053)
  t544 = extract<63:56>(v2057)
  t545 = extract<55:48>(v2057)
  t546 = extract<47:40>(v2057)
  t547 = extract<39:32>(v2057)
  t548 = extract<31:24>(v2057)
  t549 = extract<23:16>(v2057)
  t550 = extract<15:8>(v2057)
  t551 = extract<63:56>(v3155)
  t552 = extract<55:48>(v3155)
  t553 = extract<47:40>(v3155)
  t554 = extract<39:32>(v3155)
  t555 = extract<31:24>(v3155)
  t556 = extract<23:16>(v3155)
  t557 = extract<15:8>(v3155)
  t558 = extract<63:56>(v3170)
  t559 = extract<55:48>(v3170)
  t560 = extract<47:40>(v3170)
  t561 = extract<39:32>(v3170)
  t562 = extract<31:24>(v3170)
  t563 = extract<23:16>(v3170)
  t564 = extract<15:8>(v3170)
  t565 = extract<63:56>(v3187)
  t566 = extract<55:48>(v3187)
  t567 = extract<47:40>(v3187)
  t568 = extract<39:32>(v3187)
  t569 = extract<31:24>(v3187)
  t570 = extract<23:16>(v3187)
  t571 = extract<15:8>(v3187)
  t572 = extract<63:56>(v3555)
  t573 = extract<55:48>(v3555)
  t574 = extract<47:40>(v3555)
  t575 = extract<39:32>(v3555)
  t576 = extract<31:24>(v3555)
  t577 = extract<23:16>(v3555)
  t578 = extract<15:8>(v3555)
  t579 = extract<63:56>(v3568)
  t580 = extract<55:48>(v3568)
  t581 = extract<47:40>(v3568)
  t582 = extract<39:32>(v3568)
  t583 = extract<31:24>(v3568)
  t584 = extract<23:16>(v3568)
  t585 = extract<15:8>(v3568)
  t586 = extract<63:56>(v3594)
  t587 = extract<55:48>(v3594)
  t588 = extract<47:40>(v3594)
  t589 = extract<39:32>(v3594)
  t590 = extract<31:24>(v3594)
  t591 = extract<23:16>(v3594)
  t592 = extract<15:8>(v3594)
  t593 = extract<63:56>(v3620)
  t594 = extract<55:48>(v3620)
  t595 = extract<47:40>(v3620)
  t596 = extract<39:32>(v3620)
  t597 = extract<31:24>(v3620)
  t598 = extract<23:16>(v3620)
  t599 = extract<15:8>(v3620)
  t600 = extract<63:56>(v3633)
  t601 = extract<55:48>(v3633)
  t602 = extract<47:40>(v3633)
  t603 = extract<39:32>(v3633)
  t604 = extract<31:24>(v3633)
  t605 = extract<23:16>(v3633)
  t606 = extract<15:8>(v3633)
  t607 = extract<63:56>(v3646)
  t608 = extract<55:48>(v3646)
  t609 = extract<47:40>(v3646)
  t610 = extract<39:32>(v3646)
  t611 = extract<31:24>(v3646)
  t612 = extract<23:16>(v3646)
  t613 = extract<15:8>(v3646)
  t614 = extract<63:56>(v3718)
  t615 = extract<55:48>(v3718)
  t616 = extract<47:40>(v3718)
  t617 = extract<39:32>(v3718)
  t618 = extract<31:24>(v3718)
  t619 = extract<23:16>(v3718)
  t620 = extract<15:8>(v3718)
  t621 = extract<63:56>(v3659)
  t622 = extract<55:48>(v3659)
  t623 = extract<47:40>(v3659)
  t624 = extract<39:32>(v3659)
  t625 = extract<31:24>(v3659)
  t626 = extract<23:16>(v3659)
  t627 = extract<15:8>(v3659)
  t628 = extract<63:56>(v3777)
  t629 = extract<55:48>(v3777)
  t630 = extract<47:40>(v3777)
  t631 = extract<39:32>(v3777)
  t632 = extract<31:24>(v3777)
  t633 = extract<23:16>(v3777)
  t634 = extract<15:8>(v3777)
  t635 = (v3759 - v3725)
  t636 = ((extract<31:0>(v3768) + extract<31:0>(v3777)) + zext<?>(v3797))
  t637 = extract<63:56>(v3834)
  t638 = extract<55:48>(v3834)
  t639 = extract<47:40>(v3834)
  t640 = extract<39:32>(v3834)
  t641 = extract<31:24>(v3834)
  t642 = extract<23:16>(v3834)
  t643 = extract<15:8>(v3834)
  t644 = extract<63:56>(v3869)
  t645 = extract<55:48>(v3869)
  t646 = extract<47:40>(v3869)
  t647 = extract<39:32>(v3869)
  t648 = extract<31:24>(v3869)
  t649 = extract<23:16>(v3869)
  t650 = extract<15:8>(v3869)
  t651 = extract<63:56>(v4205)
  t652 = extract<55:48>(v4205)
  t653 = extract<47:40>(v4205)
  t654 = extract<39:32>(v4205)
  t655 = extract<31:24>(v4205)
  t656 = extract<23:16>(v4205)
  t657 = extract<15:8>(v4205)
  t658 = extract<31:0>((v4233 + v4240))
  t659 = (v4242 & 0x7ffff)
  t660 = (v4247 - 0x7fff9)
  t661 = (extract<31:0>(v4263) - 0x1)
  t662 = (v4271 >> 0xc)
  t663 = (v4279 & 0x1)
  t664 = extract<31:0>(v4295)
  t665 = extract<63:56>(v4379)
  t666 = extract<55:48>(v4379)
  t667 = extract<47:40>(v4379)
  t668 = extract<39:32>(v4379)
  t669 = extract<31:24>(v4379)
  t670 = extract<23:16>(v4379)
  t671 = extract<15:8>(v4379)
  t672 = (((extract<7:0>(v4295) ^ (((v4603 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287))))) & extract<7:0>(v4295)) ^ (((v4603 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4295) ^ extract<7:0>(v4287)) & extract<7:0>(v4295)) ^ extract<7:0>(v4287)))))
  t673 = zext<?>(v4833)
  t674 = (v4834 & 0x1)
  t675 = extract<63:56>(v4838)
  t676 = extract<55:48>(v4838)
  t677 = extract<47:40>(v4838)
  t678 = extract<39:32>(v4838)
  t679 = extract<31:24>(v4837)
  t680 = extract<23:16>(v4837)
  t681 = extract<15:8>(v4837)
  t682 = extract<63:56>(v4856)
  t683 = extract<55:48>(v4856)
  t684 = extract<47:40>(v4856)
  t685 = extract<39:32>(v4856)
  t686 = extract<31:24>(v4856)
  t687 = extract<23:16>(v4856)
  t688 = extract<15:8>(v4856)
  t689 = extract<63:56>(v3710)
  t690 = extract<55:48>(v3710)
  t691 = extract<47:40>(v3710)
  t692 = extract<39:32>(v3710)
  t693 = extract<31:24>(v3710)
  t694 = extract<23:16>(v3710)
  t695 = extract<15:8>(v3710)
  t696 = (v5130 - 0x1)
  t697 = (0xffffffff + zext<?>(v5156))
  t698 = (v5162 - extract<31:0>(v3777))
  t699 = (v5180 - v5130)
  t700 = (v5171 + zext<?>(v5189))
  t701 = extract<63:56>(v5211)
  t702 = extract<55:48>(v5211)
  t703 = extract<47:40>(v5211)
  t704 = extract<39:32>(v5211)
  t705 = extract<31:24>(v5211)
  t706 = extract<23:16>(v5211)
  t707 = extract<15:8>(v5211)
  t708 = (v5481 - v5488)
  t709 = (((v5408 == 1) ? 0x1 : 0x0) & 0x1)
  t710 = zext<?>(v5508)
  t711 = (extract<31:0>(v5506) & v5509)
  t712 = extract<63:56>(v5513)
  t713 = extract<55:48>(v5513)
  t714 = extract<47:40>(v5513)
  t715 = extract<39:32>(v5513)
  t716 = extract<31:24>(v5512)
  t717 = extract<23:16>(v5512)
  t718 = extract<15:8>(v5512)
  t719 = extract<63:56>(v5584)
  t720 = extract<55:48>(v5584)
  t721 = extract<47:40>(v5584)
  t722 = extract<39:32>(v5584)
  t723 = extract<31:24>(v5584)
  t724 = extract<23:16>(v5584)
  t725 = extract<15:8>(v5584)
  t726 = extract<63:56>(v4893)
  t727 = extract<55:48>(v4893)
  t728 = extract<47:40>(v4893)
  t729 = extract<39:32>(v4893)
  t730 = extract<31:24>(v4893)
  t731 = extract<23:16>(v4893)
  t732 = extract<15:8>(v4893)
  t733 = extract<63:56>(v6195)
  t734 = extract<55:48>(v6195)
  t735 = extract<47:40>(v6195)
  t736 = extract<39:32>(v6195)
  t737 = extract<31:24>(v6195)
  t738 = extract<23:16>(v6195)
  t739 = extract<15:8>(v6195)
  t740 = extract<63:56>(v6248)
  t741 = extract<55:48>(v6248)
  t742 = extract<47:40>(v6248)
  t743 = extract<39:32>(v6248)
  t744 = extract<31:24>(v6248)
  t745 = extract<23:16>(v6248)
  t746 = extract<15:8>(v6248)
  t747 = extract<31:0>(v6267)
  t748 = (v6269 | extract<31:0>(v6272))
  t749 = extract<31:0>((v6267 + (v6272 * 0x2)))
  t750 = (v6282 - v6274)
  t751 = extract<31:0>((v6267 + v6272))
  t752 = (v6294 - v6274)
  t753 = extract<31:0>((0x1 + v6272))
  t754 = (v6299 & v6308)
  t755 = (v6285 + 0x1)
  t756 = (v6321 - v6313)
  t757 = (v6342 & 0x1fffffff)
  t758 = extract<31:0>(v6272)
  t759 = (v6353 & 0x1fffffff)
  t760 = (v6294 & 0x1fffffff)
  t761 = (v6299 & 0x1fffffff)
  t762 = (v6308 & 0x1fffffff)
  t763 = (v6321 & 0x1fffffff)
  t764 = (v6331 & 0x1fffffff)
  t765 = extract<31:0>(v6406)
  t766 = (v6413 & 0x1fffffff)
  t767 = extract<31:24>(v6416)
  t768 = extract<23:16>(v6416)
  t769 = extract<15:8>(v6416)
  t770 = extract<7:0>(v6416)
  t771 = extract<31:0>((v6406 + v6435))
  t772 = (extract<31:0>(v6406) | extract<31:0>(v6435))
  t773 = extract<63:56>(v6435)
  t774 = extract<55:48>(v6435)
  t775 = extract<47:40>(v6435)
  t776 = extract<39:32>(v6435)
  t777 = extract<31:24>(v6435)
  t778 = extract<23:16>(v6435)
  t779 = extract<15:8>(v6435)
  t780 = (v6345 - v6364)
  t781 = (v6442 + extract<31:0>(v6479))
  t782 = (v6481 & 0x1fffffff)
  t783 = extract<31:24>(v6492)
  t784 = extract<23:16>(v6492)
  t785 = extract<15:8>(v6492)
  t786 = extract<7:0>(v6492)
  t787 = (v6481 - v6445)
  t788 = (v6356 - v6380)
  t789 = (extract<31:0>(v6531) + extract<31:0>(v6435))
  t790 = (v6533 & 0x7)
  t791 = (v6380 - v6388)
  t792 = (v6372 - v6364)
  t793 = (v6507 - extract<31:0>(v6582))
  t794 = (v6584 & 0x1fffffff)
  t795 = extract<31:24>(v6597)
  t796 = extract<23:16>(v6597)
  t797 = extract<15:8>(v6597)
  t798 = extract<7:0>(v6597)
  t799 = extract<31:0>((v6585 + v6565))
  t800 = extract<63:56>(v6613)
  t801 = extract<55:48>(v6613)
  t802 = extract<47:40>(v6613)
  t803 = extract<39:32>(v6613)
  t804 = extract<31:24>((v6585 + v6565))
  t805 = extract<23:16>((v6585 + v6565))
  t806 = extract<15:8>((v6585 + v6565))
  t807 = extract<31:0>((v6613 + v6543))
  t808 = (v6626 & 0x1fffffff)
  t809 = extract<31:24>(v6631)
  t810 = extract<23:16>(v6631)
  t811 = extract<15:8>(v6631)
  t812 = extract<7:0>(v6631)
  t813 = (v6584 & v6542)
  t814 = (v6396 - v6388)
  t815 = (v6646 + extract<31:0>(v6669))
  t816 = (v6626 - v6671)
  t817 = (v6680 & 0x1fffffff)
  t818 = extract<31:24>(v6705)
  t819 = extract<23:16>(v6705)
  t820 = extract<15:8>(v6705)
  t821 = extract<7:0>(v6705)
  t822 = extract<31:0>(v6722)
  t823 = (v6416 - v6492)
  t824 = (extract<31:0>(v6760) + extract<31:0>(v6479))
  t825 = (v6762 & 0x1fffffff)
  t826 = (v6597 - v6492)
  t827 = (v6445 + extract<31:0>(v6582))
  t828 = -(v6804)
  t829 = (v6813 & 0x1fffffff)
  t830 = (extract<31:0>((v6585 + v6565)) & 0x1fffffff)
  t831 = (v6542 - v6631)
  t832 = (v6705 - v6631)
  t833 = ((((extract<7:0>(v6722) + extract<7:0>(v6731)) + (((((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0) & ((v6776 == 1) ? 0x1 : 0x0)) | (((~(v6752) & ~(v6756)) == 1) ? 0x1 : 0x0))) + ((((~(v6865) & ~(v6869)) == 1) ? 0x1 : 0x0) | ((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6850 == 1) ? 0x1 : 0x0)))) - (((((((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0) & ((v6827 == 1) ? 0x1 : 0x0)) | (((~(v6796) & ~(v6800)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6722) | extract<7:0>(v6731))) + (((((~(v6663) & ~(v6667)) == 1) ? 0x1 : 0x0) & ((v6895 == 1) ? 0x1 : 0x0)) | (((~(v6882) & ~(v6886)) == 1) ? 0x1 : 0x0))))
  t834 = zext<?>(v6961)
  t835 = (extract<31:0>(v6988) + 0x1)
  t836 = (v6990 & 0x1fffffff)
  t837 = (v6990 & 0x3fff)
  t838 = (v7012 << 0x4)
  t839 = (v6990 << 0x4)
  t840 = (v7030 & 0xffc0000)
  t841 = (v7038 | v7020)
  t842 = (extract<31:0>(v7054) & 0x7)
  t843 = (v7046 >> 0x1)
  t844 = (v6990 >> 0x18)
  t845 = (v7074 & 0xf)
  t846 = (v7002 >> 0x1c)
  t847 = (extract<31:0>(v7125) + extract<31:0>(v7104))
  t848 = (extract<7:0>(v7092) | (0x2 * extract<7:0>(v7127)))
  t849 = zext<?>(v7151)
  t850 = (v7152 & 0xf)
  t851 = (v7155 << 0x4)
  t852 = (v7046 - v7020)
  t853 = ((v7163 + v7082) + zext<?>(v7173))
  t854 = (v7179 << 0x1b)
  t855 = (v7190 | v7066)
  t856 = (v7198 | v7056)
  t857 = extract<31:0>(v7100)
  t858 = (v7225 & 0x1fffffff)
  t859 = (v7198 & 0x1ffffff8)
  t860 = (v7208 & 0x1fffffff)
  t861 = (v7253 - v7245)
  t862 = ((extract<7:0>(v7179) >> 0x2) + zext<?>(v7270))
  t863 = zext<?>(v7284)
  t864 = extract<63:56>(v7407)
  t865 = extract<55:48>(v7407)
  t866 = extract<47:40>(v7407)
  t867 = extract<39:32>(v7407)
  t868 = extract<31:24>(v7407)
  t869 = extract<23:16>(v7407)
  t870 = extract<15:8>(v7407)
  t871 = (v7437 - v3718)
  t872 = (extract<31:0>(v7452) + zext<?>(v7446))
  t873 = extract<63:56>(v7551)
  t874 = extract<55:48>(v7551)
  t875 = extract<47:40>(v7551)
  t876 = extract<39:32>(v7551)
  t877 = extract<31:24>(v7551)
  t878 = extract<23:16>(v7551)
  t879 = extract<15:8>(v7551)
  t880 = extract<31:0>(v7619)
  t881 = (v7674 ^ extract<31:0>(v7670))
  t882 = (v7677 ^ 0xf15d8a95)
  t883 = extract<31:0>((0x5c183308 + v7778))
  t884 = (v7785 & 0x7ffff)
  t885 = (v7777 + 0x5c183308)
  t886 = (v7802 & 0x7ffff)
  t887 = extract<31:0>(v7826)
  t888 = extract<31:0>(v7851)
  t889 = (v7785 >> 0x13)
  t890 = (v7811 - v7792)
  t891 = extract<31:0>(v7894)
  t892 = (v7902 >> 0x9)
  t893 = (v7905 & 0xf)
  t894 = extract<31:0>(v7921)
  t895 = extract<31:0>((v7921 + v7851))
  t896 = (((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) & 0x1f) - (((extract<7:0>(v7677) ^ 0x8b) + 0xec) & 0x1f))
  t897 = extract<31:0>(v7988)
  t898 = ((extract<7:0>((v7921 + v7851)) & 0x1f) - (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) & 0x1f))
  t899 = ((extract<7:0>((v7921 + v7851)) & 0x1f) - ((extract<7:0>((v7921 + v7851)) - ((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) | ((extract<7:0>(v7677) ^ 0xc0) + 0xcd))) & 0x1f))
  t900 = (extract<31:0>(v7894) << 0x13)
  t901 = (v8059 | v7811)
  t902 = extract<63:56>(v8068)
  t903 = extract<55:48>(v8068)
  t904 = extract<47:40>(v8068)
  t905 = extract<39:32>(v8068)
  t906 = extract<31:24>(v8067)
  t907 = extract<23:16>(v8067)
  t908 = extract<15:8>(v8067)
  t909 = (v8067 >> (zext<32>((((((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) + (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8008)) - ((((((extract<7:0>(v7677) ^ 0x8b) + 0xec) >> 0x5) + zext<?>(v7982)) | (((extract<7:0>(v7677) ^ 0xc0) + 0xcd) >> 0x5)) + zext<?>(v8031))) << 0x5) | ((extract<7:0>((v7921 + v7851)) - ((extract<7:0>(v7913) + ((extract<7:0>(v7677) ^ 0x8b) + 0xec)) | ((extract<7:0>(v7677) ^ 0xc0) + 0xcd))) & 0x1f))) & 0x1f))
  t910 = extract<63:56>(v8188)
  t911 = extract<55:48>(v8188)
  t912 = extract<47:40>(v8188)
  t913 = extract<39:32>(v8188)
  t914 = extract<31:24>(v8188)
  t915 = extract<23:16>(v8188)
  t916 = extract<15:8>(v8188)
  t917 = extract<63:56>(v8299)
  t918 = extract<55:48>(v8299)
  t919 = extract<47:40>(v8299)
  t920 = extract<39:32>(v8299)
  t921 = extract<31:24>(v8299)
  t922 = extract<23:16>(v8299)
  t923 = extract<15:8>(v8299)
  t924 = (extract<31:0>(v8329) << 0xf)
  t925 = extract<31:0>(v8343)
  t926 = (extract<31:0>(v8343) << 0x1c)
  t927 = (v8331 & 0xfff8000)
  t928 = (v8361 + extract<31:0>(v8369))
  t929 = extract<31:0>((v8372 + v8354))
  t930 = (v8353 + v8371)
  t931 = (v8383 + 0x10)
  t932 = (v8350 & 0x7fff)
  t933 = (extract<31:0>(v8409) << 0xf)
  t934 = (v8401 | v8416)
  t935 = extract<31:0>(v8369)
  t936 = (v8432 & 0x1fffffff)
  t937 = (v8380 & 0x1fffffff)
  t938 = (v8392 & 0x1fffffff)
  t939 = extract<31:0>(v8465)
  t940 = (v8472 & 0x1fffffff)
  t941 = (v8437 - v8445)
  t942 = (extract<31:0>(v8465) + extract<31:0>(v8498))
  t943 = (v8424 >> 0x1)
  t944 = (v8416 - v8424)
  t945 = (extract<31:0>(v8534) << 0x1b)
  t946 = (v8536 | v8511)
  t947 = extract<31:0>((v8501 + v8545))
  t948 = (v8552 & 0x1fffffff)
  t949 = (v8453 - v8445)
  t950 = ((v8500 + v8544) + zext<?>(v8565))
  t951 = (0x1fffffff & v8571)
  t952 = (v8475 - v8555)
  t953 = (v8544 + extract<31:0>(v8498))
  t954 = (v8580 - v8555)
  t955 = extract<63:56>(v8662)
  t956 = extract<55:48>(v8662)
  t957 = extract<47:40>(v8662)
  t958 = extract<39:32>(v8662)
  t959 = extract<31:24>(v8662)
  t960 = extract<23:16>(v8662)
  t961 = extract<15:8>(v8662)
  t962 = extract<63:56>(v8677)
  t963 = extract<55:48>(v8677)
  t964 = extract<47:40>(v8677)
  t965 = extract<39:32>(v8677)
  t966 = extract<31:24>(v8677)
  t967 = extract<23:16>(v8677)
  t968 = extract<15:8>(v8677)
  t969 = extract<63:56>(v8690)
  t970 = extract<55:48>(v8690)
  t971 = extract<47:40>(v8690)
  t972 = extract<39:32>(v8690)
  t973 = extract<31:24>(v8690)
  t974 = extract<23:16>(v8690)
  t975 = extract<15:8>(v8690)
  t976 = extract<63:56>(v8703)
  t977 = extract<55:48>(v8703)
  t978 = extract<47:40>(v8703)
  t979 = extract<39:32>(v8703)
  t980 = extract<31:24>(v8703)
  t981 = extract<23:16>(v8703)
  t982 = extract<15:8>(v8703)
  t983 = extract<63:56>(v8164)
  t984 = extract<55:48>(v8164)
  t985 = extract<47:40>(v8164)
  t986 = extract<39:32>(v8164)
  t987 = extract<31:24>(v8164)
  t988 = extract<23:16>(v8164)
  t989 = extract<15:8>(v8164)
  t990 = extract<63:56>(v8727)
  t991 = extract<55:48>(v8727)
  t992 = extract<47:40>(v8727)
  t993 = extract<39:32>(v8727)
  t994 = extract<31:24>(v8727)
  t995 = extract<23:16>(v8727)
  t996 = extract<15:8>(v8727)
  t997 = extract<63:56>(v8225)
  t998 = extract<55:48>(v8225)
  t999 = extract<47:40>(v8225)
  t1000 = extract<39:32>(v8225)
  t1001 = extract<31:24>(v8225)
  t1002 = extract<23:16>(v8225)
  t1003 = extract<15:8>(v8225)
  t1004 = extract<63:56>(v8321)
  t1005 = extract<55:48>(v8321)
  t1006 = extract<47:40>(v8321)
  t1007 = extract<39:32>(v8321)
  t1008 = extract<31:24>(v8321)
  t1009 = extract<23:16>(v8321)
  t1010 = extract<15:8>(v8321)
  t1011 = (((((((~(v8492) & ~(v8496)) == 1) ? 0x1 : 0x0) & ((v8636 == 1) ? 0x1 : 0x0)) | (((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8602)) + zext<?>(v8656))
  t1012 = zext<?>(v8781)
  t1013 = extract<63:56>(v8838)
  t1014 = extract<55:48>(v8838)
  t1015 = extract<47:40>(v8838)
  t1016 = extract<39:32>(v8838)
  t1017 = extract<31:24>(v8838)
  t1018 = extract<23:16>(v8838)
  t1019 = extract<15:8>(v8838)
  t1020 = extract<63:56>(v8875)
  t1021 = extract<55:48>(v8875)
  t1022 = extract<47:40>(v8875)
  t1023 = extract<39:32>(v8875)
  t1024 = extract<31:24>(v8875)
  t1025 = extract<23:16>(v8875)
  t1026 = extract<15:8>(v8875)
  t1027 = extract<63:56>(v9033)
  t1028 = extract<55:48>(v9033)
  t1029 = extract<47:40>(v9033)
  t1030 = extract<39:32>(v9033)
  t1031 = extract<31:24>(v9033)
  t1032 = extract<23:16>(v9033)
  t1033 = extract<15:8>(v9033)
  t1034 = extract<63:56>(v9312)
  t1035 = extract<55:48>(v9312)
  t1036 = extract<47:40>(v9312)
  t1037 = extract<39:32>(v9312)
  t1038 = extract<31:24>(v9312)
  t1039 = extract<23:16>(v9312)
  t1040 = extract<15:8>(v9312)
  t1041 = extract<63:56>(v9397)
  t1042 = extract<55:48>(v9397)
  t1043 = extract<47:40>(v9397)
  t1044 = extract<39:32>(v9397)
  t1045 = extract<31:24>(v9397)
  t1046 = extract<23:16>(v9397)
  t1047 = extract<15:8>(v9397)
  t1048 = extract<63:56>(v9429)
  t1049 = extract<55:48>(v9429)
  t1050 = extract<47:40>(v9429)
  t1051 = extract<39:32>(v9429)
  t1052 = extract<31:24>(v9429)
  t1053 = extract<23:16>(v9429)
  t1054 = extract<15:8>(v9429)
  t1055 = extract<63:56>(v9636)
  t1056 = extract<55:48>(v9636)
  t1057 = extract<47:40>(v9636)
  t1058 = extract<39:32>(v9636)
  t1059 = extract<31:24>(v9636)
  t1060 = extract<23:16>(v9636)
  t1061 = extract<15:8>(v9636)
  t1062 = extract<63:56>(v9640)
  t1063 = extract<55:48>(v9640)
  t1064 = extract<47:40>(v9640)
  t1065 = extract<39:32>(v9640)
  t1066 = extract<31:24>(v9640)
  t1067 = extract<23:16>(v9640)
  t1068 = extract<15:8>(v9640)
  t1069 = extract<63:56>(v9660)
  t1070 = extract<55:48>(v9660)
  t1071 = extract<47:40>(v9660)
  t1072 = extract<39:32>(v9660)
  t1073 = extract<31:24>(v9660)
  t1074 = extract<23:16>(v9660)
  t1075 = extract<15:8>(v9660)
  t1076 = extract<63:56>(v9650)
  t1077 = extract<55:48>(v9650)
  t1078 = extract<47:40>(v9650)
  t1079 = extract<39:32>(v9650)
  t1080 = extract<31:24>(v9650)
  t1081 = extract<23:16>(v9650)
  t1082 = extract<15:8>(v9650)
  t1083 = extract<63:56>(v9656)
  t1084 = extract<55:48>(v9656)
  t1085 = extract<47:40>(v9656)
  t1086 = extract<39:32>(v9656)
  t1087 = extract<31:24>(v9656)
  t1088 = extract<23:16>(v9656)
  t1089 = extract<15:8>(v9656)
  t1090 = extract<63:56>(v9614)
  t1091 = extract<55:48>(v9614)
  t1092 = extract<47:40>(v9614)
  t1093 = extract<39:32>(v9614)
  t1094 = extract<31:24>(v9614)
  t1095 = extract<23:16>(v9614)
  t1096 = extract<15:8>(v9614)
  t1097 = extract<63:56>(v9670)
  t1098 = extract<55:48>(v9670)
  t1099 = extract<47:40>(v9670)
  t1100 = extract<39:32>(v9670)
  t1101 = extract<31:24>(v9670)
  t1102 = extract<23:16>(v9670)
  t1103 = extract<15:8>(v9670)
  t1104 = extract<63:56>(v9648)
  t1105 = extract<55:48>(v9648)
  t1106 = extract<47:40>(v9648)
  t1107 = extract<39:32>(v9648)
  t1108 = extract<31:24>(v9648)
  t1109 = extract<23:16>(v9648)
  t1110 = extract<15:8>(v9648)
  t1111 = extract<63:56>(v9796)
  t1112 = extract<55:48>(v9796)
  t1113 = extract<47:40>(v9796)
  t1114 = extract<39:32>(v9796)
  t1115 = extract<31:24>(v9796)
  t1116 = extract<23:16>(v9796)
  t1117 = extract<15:8>(v9796)
  t1118 = extract<63:56>(v9798)
  t1119 = extract<55:48>(v9798)
  t1120 = extract<47:40>(v9798)
  t1121 = extract<39:32>(v9798)
  t1122 = extract<31:24>(v9798)
  t1123 = extract<23:16>(v9798)
  t1124 = extract<15:8>(v9798)
  t1125 = extract<31:0>(v9938)
  t1126 = -(v9985)
  t1127 = extract<63:56>(v9642)
  t1128 = extract<55:48>(v9642)
  t1129 = extract<47:40>(v9642)
  t1130 = extract<39:32>(v9642)
  t1131 = extract<31:24>(v9642)
  t1132 = extract<23:16>(v9642)
  t1133 = extract<15:8>(v9642)
  t1134 = extract<7:0>(v10066)
  t1135 = (0x2 * extract<7:0>(v10066))
  t1136 = (0x3 * extract<7:0>(v10066))
  t1137 = (0x4 * extract<7:0>(v10066))
  t1138 = (0x5 * extract<7:0>(v10066))
  t1139 = (0x6 * extract<7:0>(v10066))
  t1140 = (0x7 * extract<7:0>(v10066))
  t1141 = (0x8 * extract<7:0>(v10066))
  t1142 = (0x9 * extract<7:0>(v10066))
  t1143 = (0xa * extract<7:0>(v10066))
  t1144 = (0xb * extract<7:0>(v10066))
  t1145 = (0xc * extract<7:0>(v10066))
  t1146 = (0xd * extract<7:0>(v10066))
  t1147 = (0xe * extract<7:0>(v10066))
  t1148 = (0xf * extract<7:0>(v10066))
  t1149 = (0x10 * extract<7:0>(v10066))
  t1150 = (0x11 * extract<7:0>(v10066))
  t1151 = (0x12 * extract<7:0>(v10066))
  t1152 = (0x13 * extract<7:0>(v10066))
  t1153 = (0x14 * extract<7:0>(v10066))
  t1154 = (0x15 * extract<7:0>(v10066))
  t1155 = (0x16 * extract<7:0>(v10066))
  t1156 = (0x17 * extract<7:0>(v10066))
  t1157 = (0x18 * extract<7:0>(v10066))
  t1158 = (0x19 * extract<7:0>(v10066))
  t1159 = (0x1a * extract<7:0>(v10066))
  t1160 = (0x1b * extract<7:0>(v10066))
  t1161 = (0x1c * extract<7:0>(v10066))
  t1162 = (0x1d * extract<7:0>(v10066))
  t1163 = (0x1e * extract<7:0>(v10066))
  t1164 = (0x1f * extract<7:0>(v10066))
  t1165 = (0x20 * extract<7:0>(v10066))
  t1166 = (0x21 * extract<7:0>(v10066))
  t1167 = (0x22 * extract<7:0>(v10066))
  t1168 = (0x23 * extract<7:0>(v10066))
  t1169 = (0x24 * extract<7:0>(v10066))
  t1170 = (0x25 * extract<7:0>(v10066))
  t1171 = (0x26 * extract<7:0>(v10066))
  t1172 = (0x27 * extract<7:0>(v10066))
  t1173 = (0x28 * extract<7:0>(v10066))
  t1174 = (0x29 * extract<7:0>(v10066))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18001f6bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811fa130: mov rbp, rsp
    rbp = v2770;

    // 0x1811fa13a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811fa146: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1811fa14e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1811fa168: mov rdx, rcx
    rdx = v2826;

    // 0x1811fa172: mov rax, rsi
    rax = v2792;

    // 0x1811fa1d7: mov r10, r8
    r10 = v2907;

    // 0x1811fa1da: xor r10, rdi
    r10 = v2911;

    // 0x1811fa1e1: mov rcx, r10
    rcx = v2922;

    // 0x1811fa1e8: mov r13, r10
    r13 = v2922;

    // 0x1811fa214: mov r10, r8
    r10 = v2907;

    // 0x1811fa217: xor r10, rdi
    r10 = v2983;

    // 0x1811fa21e: mov rcx, r10
    rcx = v2994;

    // 0x1811fa225: mov rsi, r10
    rsi = v2994;

    // 0x1811fa243: mov r10, r8
    r10 = v2907;

    // 0x1811fa246: xor r10, rdi
    r10 = v3041;

    // 0x1811fa24d: mov rcx, r10
    rcx = v3052;

    // 0x1811fa254: mov r11, r10
    r11 = v3052;

    // 0x1811fa282: mov rax, rdx
    rax = v2828;

    // 0x1811fa289: imul r15, rdx
    r15 = v2861;

    // 0x1811fa297: mov r10, rbx
    r10 = v2805;

    // 0x1811fa29a: mov r11, rbx
    r11 = v2805;

    // 0x1811fa2a8: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1811fa2be: imul rsi, rdx
    rsi = t1;

    // 0x1811fa2c9: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1811fa2d1: add rdx, rsi
    rdx = t2;

    // 0x1811fa2e0: add rsi, r10
    rsi = v3206;

    // 0x1811fa2ea: imul r9, rax
    r9 = v2888;

    // 0x1811fa2f9: add rax, r10
    rax = v3242;

    // 0x1811fa2fc: mov rdx, r10
    rdx = v3151;

    // 0x1811fa308: or rdi, rcx
    rdi = v3083;

    // 0x1811fa319: mov r10, r8
    r10 = v2907;

    // 0x1811fa31c: xor r10, rdi
    r10 = v3281;

    // 0x1811fa323: mov rcx, r10
    rcx = v3292;

    // 0x1811fa32a: mov rbx, r10
    rbx = v3292;

    // 0x1811fa331: shr rbx, cl
    rbx = v3307;

    // 0x1811fa359: imul rax, rcx
    rax = v3244;

    // 0x1811fa3aa: imul r9, rsi
    r9 = v3463;

    // 0x1811fa3be: mov rsi, rdx
    rsi = v3479;

    // 0x1811fa3c1: mov rdx, rax
    rdx = v3371;

    // 0x1811fa3c4: add rdx, r8
    rdx = v3489;

    // 0x1811fa3c7: mov r10, r8
    r10 = v2907;

    // 0x1811fa3df: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x1811fa3ea: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1811fa3f6: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1811fa3ff: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1811fa40b: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1811fa423: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1811fa432: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1811fa441: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1811fa450: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1811fa467: mov rax, rbx
    rax = v3461;

    // 0x1811fa475: mov r8, qword ptr [rbp - 8]
    r8 = v2828;

    // 0x1811fa479: imul rsi, r8
    rsi = v3487;

    // 0x1811fa48b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3155;

    // 0x1811fa48f: imul r12, rbx
    r12 = t3;

    // 0x1811fa49d: mov rdi, r12
    rdi = v3710;

    // 0x1811fa4a0: and rdi, rsi
    rdi = t4;

    // 0x1811fa4a3: mov r15, rdi
    r15 = v3718;

    // 0x1811fa4ad: mov rdi, rdx
    rdi = v3659;

    // 0x1811fa4b7: add rdx, r12
    rdx = t5;

    // 0x1811fa4ba: and rdx, rsi
    rdx = t6;

    // 0x1811fa4bd: mov r9, rdi
    r9 = v3738;

    // 0x1811fa4c0: shr r9, 0x24
    r9 = t7;

    // 0x1811fa4c4: mov rdi, r12
    rdi = v3710;

    // 0x1811fa4c7: shr rdi, 0x24
    rdi = t8;

    // 0x1811fa4d2: adc r9d, edi
    r9 = t9;

    // 0x1811fa4d5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2953;

    // 0x1811fa4d9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3227;

    // 0x1811fa4e1: shl r9, 0x24
    r9 = t10;

    // 0x1811fa4e5: or r9, rdx
    r9 = t11;

    // 0x1811fa4f2: sub rax, r9
    rax = t12;

    // 0x1811fa4f8: imul rax, rcx
    rax = v3859;

    // 0x1811fa516: mov rdi, rcx
    rdi = v3884;

    // 0x1811fa54b: add rdx, rcx
    rdx = v3943;

    // 0x1811fa54e: mov rdi, rdx
    rdi = v3953;

    // 0x1811fa5a6: xor r10, rdx
    r10 = v4087;

    // 0x1811fa5ad: mov rcx, r10
    rcx = v4096;

    // 0x1811fa5b4: mov r8, r10
    r8 = v4096;

    // 0x1811fa5dc: mov r13, qword ptr [rbp - 0x60]
    r13 = v3353;

    // 0x1811fa5e4: mov rax, r8
    rax = v4136;

    // 0x1811fa5e7: sub rax, rcx
    rax = v4170;

    // 0x1811fa5ea: mov r11, rcx
    r11 = v4166;

    // 0x1811fa60b: imul rcx, rbx
    rcx = t13;

    // 0x1811fa60f: mov rax, rcx
    rax = v4205;

    // 0x1811fa612: shr rax, 0x33
    rax = t14;

    // 0x1811fa616: mov rdi, rcx
    rdi = v4205;

    // 0x1811fa619: mov r10, rcx
    r10 = v4205;

    // 0x1811fa620: shr rdi, 0x20
    rdi = t15;

    // 0x1811fa629: lea edx, [rdi + rcx]
    rdx = t16;

    // 0x1811fa62c: mov rbx, rdi
    rbx = v4233;

    // 0x1811fa62f: and edx, r9d
    rdx = t17;

    // 0x1811fa634: adc ax, 0
    rax = t18;

    // 0x1811fa638: dec eax
    rax = t19;

    // 0x1811fa63a: shr eax, 0xc
    rax = t20;

    // 0x1811fa63d: and eax, 1
    rax = t21;

    // 0x1811fa640: shr r10, 0x3f
    r10 = t22;

    // 0x1811fa644: mov edx, r10d
    rdx = t23;

    // 0x1811fa647: xor dl, al
    rdx = t24;

    // 0x1811fa649: and dl, r10b
    rdx = t25;

    // 0x1811fa656: mov r8, rbx
    r8 = v4245;

    // 0x1811fa659: xor r8, rdi
    r8 = t26;

    // 0x1811fa65c: imul r8, rdi
    r8 = t27;

    // 0x1811fa660: mov rcx, r8
    rcx = v4330;

    // 0x1811fa663: shr rcx, 0x3c
    rcx = t28;

    // 0x1811fa667: mov r9, r8
    r9 = v4330;

    // 0x1811fa66a: shr r9, 0x20
    r9 = t29;

    // 0x1811fa66e: shr r9, cl
    r9 = t30;

    // 0x1811fa671: xor dl, al
    rdx = t31;

    // 0x1811fa673: xor r9, r8
    r9 = t32;

    // 0x1811fa676: imul r9, rdi
    r9 = t33;

    // 0x1811fa684: mov r15, rbx
    r15 = v4245;

    // 0x1811fa687: mov r8, rbx
    r8 = v4245;

    // 0x1811fa68a: xor r8, rax
    r8 = t34;

    // 0x1811fa68d: imul r8, rax
    r8 = t35;

    // 0x1811fa691: mov rcx, r8
    rcx = v4390;

    // 0x1811fa694: shr rcx, 0x3c
    rcx = t36;

    // 0x1811fa698: mov rdi, r8
    rdi = v4390;

    // 0x1811fa69b: shr rdi, 0x20
    rdi = t37;

    // 0x1811fa69f: shr rdi, cl
    rdi = t38;

    // 0x1811fa6a2: xor rdi, r8
    rdi = t39;

    // 0x1811fa6a5: imul rdi, rax
    rdi = t40;

    // 0x1811fa6a9: xor r9, rdi
    r9 = t41;

    // 0x1811fa6b6: xor r8, r9
    r8 = t42;

    // 0x1811fa6c3: mov r14, r15
    r14 = v4379;

    // 0x1811fa6cd: xor r14, rbx
    r14 = t43;

    // 0x1811fa6d0: imul r14, rbx
    r14 = t44;

    // 0x1811fa6d4: mov rcx, r14
    rcx = v4468;

    // 0x1811fa6d7: shr rcx, 0x3c
    rcx = t45;

    // 0x1811fa6db: mov r9, r14
    r9 = v4468;

    // 0x1811fa6de: shr r9, 0x20
    r9 = t46;

    // 0x1811fa6e2: shr r9, cl
    r9 = t47;

    // 0x1811fa6e5: xor r9, r14
    r9 = t48;

    // 0x1811fa6e8: imul r9, rbx
    r9 = t49;

    // 0x1811fa6ec: xor r9, rdi
    r9 = t50;

    // 0x1811fa6f9: mov r14, r15
    r14 = v4379;

    // 0x1811fa6fc: xor r14, rbx
    r14 = t51;

    // 0x1811fa6ff: imul r14, rbx
    r14 = t52;

    // 0x1811fa703: mov rcx, r14
    rcx = v4526;

    // 0x1811fa706: shr rcx, 0x3c
    rcx = t53;

    // 0x1811fa70a: mov r15, r14
    r15 = v4526;

    // 0x1811fa70d: shr r15, 0x20
    r15 = t54;

    // 0x1811fa711: shr r15, cl
    r15 = t55;

    // 0x1811fa71e: xor rcx, r9
    rcx = t56;

    // 0x1811fa721: or rcx, r8
    rcx = t57;

    // 0x1811fa724: xor r15, r14
    r15 = t58;

    // 0x1811fa727: imul r15, rbx
    r15 = t59;

    // 0x1811fa72b: xor r15, rdi
    r15 = t60;

    // 0x1811fa738: xor rdi, r15
    rdi = t61;

    // 0x1811fa73b: or rdi, rcx
    rdi = t62;

    // 0x1811fa73e: not dl
    rdx = t63;

    // 0x1811fa740: setne bl
    rbx = t64;

    // 0x1811fa743: and bl, dl
    rbx = t65;

    // 0x1811fa745: mov edx, r10d
    rdx = t66;

    // 0x1811fa748: xor dl, bl
    rdx = t67;

    // 0x1811fa76a: mov r9, r15
    r9 = v4630;

    // 0x1811fa76d: xor r9, r8
    r9 = v4634;

    // 0x1811fa774: mov rcx, r9
    rcx = v4645;

    // 0x1811fa77b: mov rdi, r9
    rdi = v4645;

    // 0x1811fa785: and dl, r10b
    rdx = t68;

    // 0x1811fa799: mov r9, r15
    r9 = v4630;

    // 0x1811fa79c: xor r9, r8
    r9 = v4692;

    // 0x1811fa7a3: mov rcx, r9
    rcx = v4703;

    // 0x1811fa7aa: mov r10, r9
    r10 = v4703;

    // 0x1811fa7d5: mov r10, r15
    r10 = v4630;

    // 0x1811fa7d8: xor r10, r9
    r10 = v4759;

    // 0x1811fa7df: mov rcx, r10
    rcx = v4770;

    // 0x1811fa7e6: mov r14, r10
    r14 = v4770;

    // 0x1811fa807: xor dl, bl
    rdx = t69;

    // 0x1811fa809: movzx edx, dl
    rdx = t70;

    // 0x1811fa80c: and edx, r13d
    rdx = t71;

    // 0x1811fa816: imul rsi, rdx
    rsi = t72;

    // 0x1811fa81e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x1811fa822: mov r9, qword ptr [rbp - 0x30]
    r9 = v3415;

    // 0x1811fa830: lea r13, [r11 + rsi]
    r13 = v4856;

    // 0x1811fa83e: sub r10, r13
    r10 = t73;

    // 0x1811fa841: imul r10, rdx
    r10 = v4897;

    // 0x1811fa84b: mov r8, r15
    r8 = v4630;

    // 0x1811fa84e: xor r8, rax
    r8 = v4377;

    // 0x1811fa855: mov rcx, r8
    rcx = v4927;

    // 0x1811fa85c: mov rbx, r8
    rbx = v4927;

    // 0x1811fa870: mov rsi, r9
    rsi = v4873;

    // 0x1811fa890: mov r9, rcx
    r9 = v4999;

    // 0x1811fa8a4: mov rdx, r15
    rdx = v4630;

    // 0x1811fa8a7: xor rdx, rax
    rdx = v5019;

    // 0x1811fa8ae: mov rcx, rdx
    rcx = v5030;

    // 0x1811fa8b5: mov r8, rdx
    r8 = v5030;

    // 0x1811fa8c9: sub r8, r13
    r8 = t74;

    // 0x1811fa8cc: sub r8, r10
    r8 = t75;

    // 0x1811fa8d9: add rdi, r8
    rdi = t76;

    // 0x1811fa8e7: mov rax, r12
    rax = v3710;

    // 0x1811fa8ea: neg rax
    rax = t77;

    // 0x1811fa8f7: and rax, r8
    rax = t78;

    // 0x1811fa8fa: mov rcx, r15
    rcx = v4630;

    // 0x1811fa8fd: sub rcx, r12
    rcx = t79;

    // 0x1811fa908: adc r15d, -1
    r15 = t80;

    // 0x1811fa90c: sub r15d, dword ptr [rbp - 0x50]
    r15 = t81;

    // 0x1811fa910: and rcx, r8
    rcx = t82;

    // 0x1811fa916: adc r15d, 0
    r15 = t83;

    // 0x1811fa91a: shl r15, 0x24
    r15 = t84;

    // 0x1811fa91e: or r15, rcx
    r15 = t85;

    // 0x1811fa92b: mov r8, r15
    r8 = v5211;

    // 0x1811fa92e: xor r8, rax
    r8 = t86;

    // 0x1811fa931: imul r8, rax
    r8 = t87;

    // 0x1811fa935: mov rcx, r8
    rcx = v5229;

    // 0x1811fa938: shr rcx, 0x3c
    rcx = t88;

    // 0x1811fa93c: mov rdx, r8
    rdx = v5229;

    // 0x1811fa93f: shr rdx, 0x20
    rdx = t89;

    // 0x1811fa943: shr rdx, cl
    rdx = t90;

    // 0x1811fa946: xor rdx, r8
    rdx = t91;

    // 0x1811fa949: imul rdx, rax
    rdx = t92;

    // 0x1811fa957: mov rbx, r15
    rbx = v5211;

    // 0x1811fa95a: xor rbx, r8
    rbx = t93;

    // 0x1811fa95d: imul rbx, r8
    rbx = t94;

    // 0x1811fa961: mov rcx, rbx
    rcx = v5280;

    // 0x1811fa964: shr rcx, 0x3c
    rcx = t95;

    // 0x1811fa968: mov rax, rbx
    rax = v5280;

    // 0x1811fa96b: shr rax, 0x20
    rax = t96;

    // 0x1811fa96f: shr rax, cl
    rax = t97;

    // 0x1811fa972: xor rax, rbx
    rax = t98;

    // 0x1811fa975: imul rax, r8
    rax = t99;

    // 0x1811fa979: xor rdx, rax
    rdx = t100;

    // 0x1811fa986: mov rbx, r15
    rbx = v5211;

    // 0x1811fa989: xor rbx, r8
    rbx = t101;

    // 0x1811fa98c: imul rbx, r8
    rbx = t102;

    // 0x1811fa990: mov rcx, rbx
    rcx = v5338;

    // 0x1811fa993: shr rcx, 0x3c
    rcx = t103;

    // 0x1811fa997: mov r14, rbx
    r14 = v5338;

    // 0x1811fa99a: shr r14, 0x20
    r14 = t104;

    // 0x1811fa99e: shr r14, cl
    r14 = t105;

    // 0x1811fa9ab: xor rcx, rdx
    rcx = t106;

    // 0x1811fa9ae: xor r14, rbx
    r14 = t107;

    // 0x1811fa9b1: imul r14, r8
    r14 = t108;

    // 0x1811fa9b5: xor r14, rax
    r14 = t109;

    // 0x1811fa9c2: xor rdx, r14
    rdx = t110;

    // 0x1811fa9c5: or rdx, rcx
    rdx = t111;

    // 0x1811fa9c8: sete dl
    rdx = t112;

    // 0x1811fa9d5: mov rbx, r15
    rbx = v5211;

    // 0x1811fa9df: xor rbx, r8
    rbx = t113;

    // 0x1811fa9e2: imul rbx, r8
    rbx = t114;

    // 0x1811fa9e6: mov rcx, rbx
    rcx = v5434;

    // 0x1811fa9e9: shr rcx, 0x3c
    rcx = t115;

    // 0x1811fa9ed: mov r14, rbx
    r14 = v5434;

    // 0x1811fa9f0: shr r14, 0x20
    r14 = t116;

    // 0x1811fa9f4: shr r14, cl
    r14 = t117;

    // 0x1811fa9f7: and dl, sil
    rdx = t118;

    // 0x1811fa9fa: xor r14, rbx
    r14 = t119;

    // 0x1811fa9fd: imul r14, r8
    r14 = t120;

    // 0x1811faa01: xor r14, rax
    r14 = t121;

    // 0x1811faa11: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3512;

    // 0x1811faa15: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3691;

    // 0x1811faa22: sete sil
    rsi = t122;

    // 0x1811faa26: movzx ecx, dl
    rcx = t123;

    // 0x1811faa29: and esi, ecx
    rsi = t124;

    // 0x1811faa2b: mov r11, rsi
    r11 = v5513;

    // 0x1811faa3c: mov rsi, r15
    rsi = v5211;

    // 0x1811faa3f: xor rsi, rdx
    rsi = t125;

    // 0x1811faa42: imul rsi, rdx
    rsi = t126;

    // 0x1811faa46: mov rcx, rsi
    rcx = v5544;

    // 0x1811faa49: shr rcx, 0x3c
    rcx = t127;

    // 0x1811faa4d: mov r8, rsi
    r8 = v5544;

    // 0x1811faa50: shr r8, 0x20
    r8 = t128;

    // 0x1811faa54: shr r8, cl
    r8 = t129;

    // 0x1811faa57: xor r8, rsi
    r8 = t130;

    // 0x1811faa5a: imul r8, rdx
    r8 = t131;

    // 0x1811faa5e: xor r8, rax
    r8 = t132;

    // 0x1811faa68: mov rax, r8
    rax = v5584;

    // 0x1811faa6b: mov rcx, r13
    rcx = v4893;

    // 0x1811faa72: sub rax, r13
    rax = t133;

    // 0x1811faa75: sub rax, r10
    rax = t134;

    // 0x1811faa78: sub rax, rdi
    rax = v5625;

    // 0x1811faa85: add r9, rax
    r9 = t135;

    // 0x1811faa88: imul r9, r11
    r9 = t136;

    // 0x1811faa8c: lea r13, [r10 + rdi]
    r13 = v4905;

    // 0x1811faa90: lea r11, [rcx + r13]
    r11 = t137;

    // 0x1811faa94: add r11, r9
    r11 = t138;

    // 0x1811faaa1: mov rsi, r14
    rsi = v5502;

    // 0x1811faaa4: xor r14, rbx
    r14 = v5667;

    // 0x1811faaab: mov rcx, r14
    rcx = v5678;

    // 0x1811faab2: mov rax, r14
    rax = v5678;

    // 0x1811faac6: sub r8, r11
    r8 = t139;

    // 0x1811faada: mov r14, rsi
    r14 = v5669;

    // 0x1811faadd: xor r14, rbx
    r14 = v5728;

    // 0x1811faae4: mov rcx, r14
    rcx = v5739;

    // 0x1811faaeb: mov r11, r14
    r11 = v5739;

    // 0x1811fab09: mov r14, rsi
    r14 = v5669;

    // 0x1811fab0c: xor r14, rbx
    r14 = v5786;

    // 0x1811fab13: mov rcx, r14
    rcx = v5797;

    // 0x1811fab1a: mov r15, r14
    r15 = v5797;

    // 0x1811fab48: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x1811fab4e: mov rdx, qword ptr [rbp - 8]
    rdx = v2828;

    // 0x1811fab57: imul r8, rbx
    r8 = v5709;

    // 0x1811fab5b: mov r12, rbx
    r12 = v5875;

    // 0x1811fab72: mov r14, rsi
    r14 = v5669;

    // 0x1811fab79: xor r14, r11
    r14 = v5903;

    // 0x1811fab80: mov rcx, r14
    rcx = v5925;

    // 0x1811fab87: mov r15, r14
    r15 = v5925;

    // 0x1811fabb9: xor rsi, r11
    rsi = v5998;

    // 0x1811fabc0: mov rcx, rsi
    rcx = v6007;

    // 0x1811fabc7: mov r15, rsi
    r15 = v6007;

    // 0x1811fabe0: sub r15, qword ptr [rbp - 0x28]
    r15 = t140;

    // 0x1811fabe4: sub r15, r10
    r15 = t141;

    // 0x1811fabe7: sub r15, rdi
    r15 = v6071;

    // 0x1811fabea: sub r15, r9
    r15 = t142;

    // 0x1811fabed: sub r15, r8
    r15 = t143;

    // 0x1811fabfa: add rax, r15
    rax = t144;

    // 0x1811fabfd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3542;

    // 0x1811fac04: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4166;

    // 0x1811fac0b: add rcx, rdi
    rcx = v6113;

    // 0x1811fac15: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4856;

    // 0x1811fac19: add rdi, rcx
    rdi = t145;

    // 0x1811fac1c: add rdi, r13
    rdi = t146;

    // 0x1811fac1f: add rdi, r9
    rdi = t147;

    // 0x1811fac22: add rdi, r8
    rdi = t148;

    // 0x1811fac37: add rdi, rcx
    rdi = t149;

    // 0x1811fac3a: add rdi, rax
    rdi = v6187;

    // 0x1811fac41: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3555;

    // 0x1811fac48: mov rax, qword ptr [rbp - 0x20]
    rax = v3568;

    // 0x1811fac4c: sub rcx, rax
    rcx = t150;

    // 0x1811fac4f: or rdx, r12
    rdx = v5881;

    // 0x1811fac56: imul rcx, rdx
    rcx = v6218;

    // 0x1811fac5a: add rcx, rax
    rcx = t151;

    // 0x1811fac64: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3620;

    // 0x1811fac6b: mov eax, r12d
    rax = t152;

    // 0x1811fac6e: mov r14, qword ptr [rbp - 0x70]
    r14 = v4205;

    // 0x1811fac72: or eax, r14d
    rax = t153;

    // 0x1811fac75: lea r11d, [r12 + r14*2]
    r11 = t154;

    // 0x1811fac79: sub r11d, eax
    r11 = t155;

    // 0x1811fac7c: lea edx, [r12 + r14]
    rdx = t156;

    // 0x1811fac80: mov ecx, edx
    rcx = t156;

    // 0x1811fac82: sub edx, eax
    rdx = t157;

    // 0x1811fac84: lea eax, [r14 + 1]
    rax = t158;

    // 0x1811fac88: mov ebx, edx
    rbx = t157;

    // 0x1811fac8a: and edx, eax
    rdx = t159;

    // 0x1811fac8c: inc r11d
    r11 = t160;

    // 0x1811fac8f: mov r13d, r11d
    r13 = t160;

    // 0x1811fac92: sub r11d, edx
    r11 = t161;

    // 0x1811fac9a: mov esi, r12d
    rsi = t162;

    // 0x1811fac9d: and esi, edx
    rsi = t163;

    // 0x1811fac9f: mov r9d, r14d
    r9 = t164;

    // 0x1811faca2: and r9d, edx
    r9 = t165;

    // 0x1811faca5: and ecx, edx
    rcx = t166;

    // 0x1811faca7: and ebx, edx
    rbx = t167;

    // 0x1811faca9: and eax, edx
    rax = t168;

    // 0x1811facab: and r13d, edx
    r13 = t169;

    // 0x1811facae: and r11d, edx
    r11 = t170;

    // 0x1811facb1: mov rdi, r12
    rdi = v6267;

    // 0x1811facb4: shr rdi, 0x1d
    rdi = t171;

    // 0x1811facb8: mov r10d, edi
    r10 = t172;

    // 0x1811facbb: and r10d, edx
    r10 = t173;

    // 0x1811faccb: mov r15, r14
    r15 = v6272;

    // 0x1811facce: shr r15, 0x1d
    r15 = t174;

    // 0x1811facd2: lea edx, [rdi + r15]
    rdx = t175;

    // 0x1811facd6: or edi, r15d
    rdi = t176;

    // 0x1811face2: seta r8b
    r8 = t177;

    // 0x1811face6: add edx, r8d
    rdx = t178;

    // 0x1811face9: mov esi, edx
    rsi = t178;

    // 0x1811faceb: and esi, r10d
    rsi = t179;

    // 0x1811facf4: sub edx, edi
    rdx = t180;

    // 0x1811facfb: seta sil
    rsi = t181;

    // 0x1811facff: add esi, r15d
    rsi = t182;

    // 0x1811fad02: and esi, 7
    rsi = t183;

    // 0x1811fad0b: seta r9b
    r9 = t184;

    // 0x1811fad13: seta al
    rax = t185;

    // 0x1811fad16: sub edx, eax
    rdx = t186;

    // 0x1811fad18: mov ecx, edx
    rcx = t186;

    // 0x1811fad1f: and ecx, ebx
    rcx = t187;

    // 0x1811fad24: lea ecx, [rdx + r9]
    rcx = t188;

    // 0x1811fad2f: lea r10d, [rcx + rsi]
    r10 = t189;

    // 0x1811fad33: mov ecx, r10d
    rcx = t189;

    // 0x1811fad36: and ecx, ebx
    rcx = t190;

    // 0x1811fad3e: and edx, esi
    rdx = t191;

    // 0x1811fad45: seta cl
    rcx = t192;

    // 0x1811fad48: add edx, ecx
    rdx = t193;

    // 0x1811fad4a: sub r10d, edx
    r10 = t194;

    // 0x1811fad4d: mov r15d, r10d
    r15 = t194;

    // 0x1811fad50: shl r10, 0x1d
    r10 = t195;

    // 0x1811fad54: or r11, r10
    r11 = t196;

    // 0x1811fad57: and r15d, ebx
    r15 = t197;

    // 0x1811fad5e: mov r13, r12
    r13 = v6267;

    // 0x1811fad61: shr r13, 0x3a
    r13 = t198;

    // 0x1811fad65: mov r10, r14
    r10 = v6272;

    // 0x1811fad68: shr r10, 0x3a
    r10 = t199;

    // 0x1811fad6c: mov r15d, r13d
    r15 = t200;

    // 0x1811fad6f: or r15b, r10b
    r15 = t201;

    // 0x1811fad72: mov ebx, dword ptr [rbp - 0x88]
    rbx = t179;

    // 0x1811fad7e: seta r14b
    r14 = t202;

    // 0x1811fad82: mov r12, qword ptr [rbp - 0x20]
    r12 = v6435;

    // 0x1811fad86: add r12d, r8d
    r12 = t203;

    // 0x1811fad90: sete r12b
    r12 = t204;

    // 0x1811fad94: and r8b, r12b
    r8 = t205;

    // 0x1811fad97: or r8b, r14b
    r8 = t206;

    // 0x1811fad9d: seta bl
    rbx = t207;

    // 0x1811fada0: add edi, eax
    rdi = t208;

    // 0x1811fada2: neg edi
    rdi = t209;

    // 0x1811fadaa: sete dil
    rdi = t210;

    // 0x1811fadae: and al, dil
    rax = t211;

    // 0x1811fadb1: or al, bl
    rax = t212;

    // 0x1811fadbd: sete bl
    rbx = t213;

    // 0x1811fadc0: and r9b, bl
    r9 = t214;

    // 0x1811fadc3: mov edi, dword ptr [rbp - 0x84]
    rdi = t190;

    // 0x1811fadcb: seta bl
    rbx = t215;

    // 0x1811fadce: or bl, r9b
    rbx = t216;

    // 0x1811fadd4: seta sil
    rsi = t217;

    // 0x1811fadda: sete dl
    rdx = t218;

    // 0x1811faddd: and cl, dl
    rcx = t219;

    // 0x1811faddf: or cl, sil
    rcx = t220;

    // 0x1811fade2: add al, r15b
    rax = t221;

    // 0x1811fade5: add al, cl
    rax = t222;

    // 0x1811fade7: add r13b, r10b
    r13 = t223;

    // 0x1811fadea: add r13b, r8b
    r13 = t224;

    // 0x1811faded: add r13b, bl
    r13 = t225;

    // 0x1811fadf0: sub r13b, al
    r13 = t226;

    // 0x1811fadf3: movzx eax, r13b
    rax = t227;

    // 0x1811fadf7: shl rax, 0x3a
    rax = t228;

    // 0x1811fae05: and r11, r10
    r11 = t229;

    // 0x1811fae08: or r11, rax
    r11 = t230;

    // 0x1811fae0b: mov rax, qword ptr [rbp - 0xb0]
    rax = v4379;

    // 0x1811fae12: inc eax
    rax = t231;

    // 0x1811fae14: mov edi, eax
    rdi = t231;

    // 0x1811fae1c: and edi, r15d
    rdi = t232;

    // 0x1811fae1f: mov ecx, eax
    rcx = t231;

    // 0x1811fae21: and ecx, 0x3fff
    rcx = t233;

    // 0x1811fae27: shl ecx, 4
    rcx = t234;

    // 0x1811fae2a: mov edx, eax
    rdx = t231;

    // 0x1811fae2c: shl edx, 4
    rdx = t235;

    // 0x1811fae2f: and edx, 0xffc0000
    rdx = t236;

    // 0x1811fae35: or edx, ecx
    rdx = t237;

    // 0x1811fae37: mov r14, qword ptr [rbp - 0x20]
    r14 = v6435;

    // 0x1811fae3b: and r14d, 7
    r14 = t238;

    // 0x1811fae3f: mov esi, edx
    rsi = t237;

    // 0x1811fae41: shr esi, 1
    rsi = t239;

    // 0x1811fae43: shr eax, 0x18
    rax = t240;

    // 0x1811fae46: and eax, 0xf
    rax = t241;

    // 0x1811fae49: mov ebx, edi
    rbx = t232;

    // 0x1811fae4b: shr ebx, 0x1c
    rbx = t242;

    // 0x1811fae4e: mov r12, qword ptr [rbp - 0x70]
    r12 = v4205;

    // 0x1811fae52: mov r8, r12
    r8 = v7100;

    // 0x1811fae55: shr r8, 0x3d
    r8 = t243;

    // 0x1811fae5e: sete r9b
    r9 = t244;

    // 0x1811fae62: add r9d, r8d
    r9 = t245;

    // 0x1811fae65: add r9b, r9b
    r9 = t246;

    // 0x1811fae68: or bl, r9b
    rbx = t247;

    // 0x1811fae6b: movzx edi, bl
    rdi = t248;

    // 0x1811fae6e: and edi, 0xf
    rdi = t249;

    // 0x1811fae71: shl edi, 4
    rdi = t250;

    // 0x1811fae76: adc edi, eax
    rdi = t251;

    // 0x1811fae78: mov ecx, edi
    rcx = t251;

    // 0x1811fae7a: shl ecx, 0x1b
    rcx = t252;

    // 0x1811fae7d: or ecx, esi
    rcx = t253;

    // 0x1811fae7f: mov edx, ecx
    rdx = t253;

    // 0x1811fae81: or ecx, r14d
    rcx = t254;

    // 0x1811fae84: mov esi, ecx
    rsi = t254;

    // 0x1811fae86: shl rcx, 0x1d
    rcx = t255;

    // 0x1811fae8a: mov eax, r12d
    rax = t256;

    // 0x1811fae8d: mov r9, r12
    r9 = v7100;

    // 0x1811fae90: and eax, 0x1fffffff
    rax = t257;

    // 0x1811fae95: or rax, rcx
    rax = t258;

    // 0x1811fae98: and edx, 0x1ffffff8
    rdx = t259;

    // 0x1811fae9e: and esi, r15d
    rsi = t260;

    // 0x1811faea1: shr dil, 2
    rdi = t261;

    // 0x1811faea7: adc dil, 0
    rdi = t262;

    // 0x1811faeab: movzx ecx, dil
    rcx = t263;

    // 0x1811faeaf: shl rcx, 0x3a
    rcx = t264;

    // 0x1811faeb3: and rax, r10
    rax = t265;

    // 0x1811faeb6: sub rax, r11
    rax = t266;

    // 0x1811faeb9: add rax, rcx
    rax = t267;

    // 0x1811faebc: imul rax, qword ptr [rbp - 0x60]
    rax = v7310;

    // 0x1811faec1: add rax, r11
    rax = t268;

    // 0x1811faec4: mov r12, qword ptr [rbp - 0x30]
    r12 = v5513;

    // 0x1811faec8: mov rcx, r12
    rcx = v7330;

    // 0x1811faecb: mov r13, qword ptr [rbp - 0x98]
    r13 = v4999;

    // 0x1811faed2: or rcx, r13
    rcx = v7332;

    // 0x1811faed5: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4875;

    // 0x1811faedc: mov r15, rdi
    r15 = v7343;

    // 0x1811faedf: or r15, qword ptr [rbp - 0xb8]
    r15 = t269;

    // 0x1811faee6: or r15, rcx
    r15 = t270;

    // 0x1811faee9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3594;

    // 0x1811faeed: sub rdx, rax
    rdx = t271;

    // 0x1811faef0: imul rdx, r15
    rdx = t272;

    // 0x1811faef4: mov r8, qword ptr [rbp - 0x118]
    r8 = v3676;

    // 0x1811faefb: sub r8, rax
    r8 = t273;

    // 0x1811faefe: sub r8, rdx
    r8 = t274;

    // 0x1811faf01: add rdx, rax
    rdx = t275;

    // 0x1811faf04: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6226;

    // 0x1811faf08: imul r8, rsi
    r8 = v7385;

    // 0x1811faf0c: add rdx, r8
    rdx = t276;

    // 0x1811faf13: mov rax, qword ptr [rbp - 0xf0]
    rax = v3710;

    // 0x1811faf1a: inc rax
    rax = t277;

    // 0x1811faf27: and rax, rdx
    rax = t278;

    // 0x1811faf31: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3777;

    // 0x1811faf35: adc edx, 0
    rdx = t279;

    // 0x1811faf38: shl rdx, 0x24
    rdx = t280;

    // 0x1811faf3c: or rdx, rax
    rdx = t281;

    // 0x1811faf49: imul rax, rdx
    rax = t282;

    // 0x1811faf4d: add rax, qword ptr [rbp - 0x140]
    rax = t283;

    // 0x1811faf5e: imul rdx, qword ptr [rbp - 0x48]
    rdx = t284;

    // 0x1811faf63: imul rax, rdi
    rax = v7483;

    // 0x1811faf67: sub rdx, rax
    rdx = t285;

    // 0x1811faf6a: imul rdx, rcx
    rdx = t286;

    // 0x1811faf6e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3187;

    // 0x1811faf72: sub rcx, rax
    rcx = t287;

    // 0x1811faf75: add rax, r9
    rax = t288;

    // 0x1811faf78: add rax, rdx
    rax = t289;

    // 0x1811faf7b: sub rcx, rdx
    rcx = t290;

    // 0x1811faf7e: imul rcx, rsi
    rcx = v7539;

    // 0x1811faf82: add rcx, rax
    rcx = t291;

    // 0x1811faf93: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5211;

    // 0x1811faf9a: mov rdi, r8
    rdi = v7572;

    // 0x1811faf9d: xor rdi, rax
    rdi = t292;

    // 0x1811fafa0: imul rdi, rax
    rdi = t293;

    // 0x1811fafa4: mov rcx, rdi
    rcx = v7583;

    // 0x1811fafa7: shr rcx, 0x3c
    rcx = t294;

    // 0x1811fafab: mov rdx, rdi
    rdx = v7583;

    // 0x1811fafae: shr rdx, 0x20
    rdx = t295;

    // 0x1811fafb2: shr rdx, cl
    rdx = t296;

    // 0x1811fafb5: xor rdx, rdi
    rdx = t297;

    // 0x1811fafb8: imul rdx, rax
    rdx = t298;

    // 0x1811fafc6: mov rdi, r8
    rdi = v7572;

    // 0x1811fafc9: xor rdi, rax
    rdi = t299;

    // 0x1811fafcc: imul rdi, rax
    rdi = t300;

    // 0x1811fafd0: mov rcx, rdi
    rcx = v7634;

    // 0x1811fafd3: mov r8, rdi
    r8 = v7634;

    // 0x1811fafd6: shr rcx, 0x3c
    rcx = t301;

    // 0x1811fafda: shr rdi, 0x20
    rdi = t302;

    // 0x1811fafde: shr rdi, cl
    rdi = t303;

    // 0x1811fafe1: xor rdi, r8
    rdi = t304;

    // 0x1811fafe4: imul rdi, rax
    rdi = t305;

    // 0x1811fafe8: mov eax, edx
    rax = t306;

    // 0x1811fafea: xor eax, edi
    rax = t307;

    // 0x1811fafec: xor rdi, rdx
    rdi = t308;

    // 0x1811faff9: xor rcx, rdi
    rcx = t309;

    // 0x1811fb006: add r8, rcx
    r8 = t310;

    // 0x1811fb009: mov rcx, r8
    rcx = v7703;

    // 0x1811fb011: and rcx, rdi
    rcx = t311;

    // 0x1811fb01c: mov rdx, r8
    rdx = v7703;

    // 0x1811fb01f: shr rdx, 0x12
    rdx = t312;

    // 0x1811fb023: and rdx, rdi
    rdx = t313;

    // 0x1811fb036: add r8, rdx
    r8 = v7742;

    // 0x1811fb03d: add r8, rcx
    r8 = v7722;

    // 0x1811fb040: mov ecx, eax
    rcx = t307;

    // 0x1811fb042: mov edi, eax
    rdi = t307;

    // 0x1811fb044: xor eax, 0xf15d8a95
    rax = t314;

    // 0x1811fb049: lea r10d, [rax + 0x5c183308]
    r10 = t315;

    // 0x1811fb050: mov r11d, r10d
    r11 = t315;

    // 0x1811fb058: and r10d, ebx
    r10 = t316;

    // 0x1811fb05b: lea edx, [r8 + rax]
    rdx = t314;

    // 0x1811fb05f: add edx, 0x5c183308
    rdx = t317;

    // 0x1811fb065: and edx, ebx
    rdx = t318;

    // 0x1811fb067: xor cl, 0x8b
    rcx = t319;

    // 0x1811fb06a: add cl, 0xec
    rcx = t320;

    // 0x1811fb06d: mov r9d, ecx
    r9 = t321;

    // 0x1811fb070: and r9b, 0x1f
    r9 = t322;

    // 0x1811fb074: xor dil, 0xc0
    rdi = t323;

    // 0x1811fb078: add dil, 0xcd
    rdi = t324;

    // 0x1811fb07c: mov ebx, edi
    rbx = t325;

    // 0x1811fb07e: and bl, 0x1f
    rbx = t326;

    // 0x1811fb081: shr r11d, 0x13
    r11 = t327;

    // 0x1811fb085: mov rax, r8
    rax = v7765;

    // 0x1811fb08f: adc ax, r11w
    rax = t328;

    // 0x1811fb093: mov r10d, eax
    r10 = t329;

    // 0x1811fb096: shr r10d, 9
    r10 = t330;

    // 0x1811fb09a: and r10d, 0xf
    r10 = t331;

    // 0x1811fb09e: add r10b, cl
    r10 = t332;

    // 0x1811fb0a1: mov r11d, r10d
    r11 = t333;

    // 0x1811fb0a4: lea r8d, [r10 + rdi]
    r8 = t334;

    // 0x1811fb0a8: or r10b, dil
    r10 = t335;

    // 0x1811fb0ab: mov r14d, r8d
    r14 = t334;

    // 0x1811fb0ae: sub r8b, r10b
    r8 = t336;

    // 0x1811fb0b1: and r11b, 0x1f
    r11 = t337;

    // 0x1811fb0b5: and r14b, 0x1f
    r14 = t338;

    // 0x1811fb0b9: shr cl, 5
    rcx = t339;

    // 0x1811fb0bc: shr dil, 5
    rdi = t340;

    // 0x1811fb0c3: adc cl, 0
    rcx = t341;

    // 0x1811fb0c6: mov r9d, ecx
    r9 = t342;

    // 0x1811fb0c9: or r9b, dil
    r9 = t343;

    // 0x1811fb0cf: adc cl, dil
    rcx = t344;

    // 0x1811fb0d2: and r8b, 0x1f
    r8 = t345;

    // 0x1811fb0d9: sbb cl, r9b
    rcx = t346;

    // 0x1811fb0dc: shl cl, 5
    rcx = t347;

    // 0x1811fb0df: or cl, r8b
    rcx = t348;

    // 0x1811fb0e2: shl eax, 0x13
    rax = t349;

    // 0x1811fb0e5: or eax, edx
    rax = t350;

    // 0x1811fb0eb: mov edx, eax
    rdx = t350;

    // 0x1811fb0ed: shr edx, cl
    rdx = t351;

    // 0x1811fb0f9: imul rcx, rdx
    rcx = t352;

    // 0x1811fb0fd: mov rax, qword ptr [rbp - 0x148]
    rax = v3607;

    // 0x1811fb104: sub rdx, rax
    rdx = v8089;

    // 0x1811fb10b: sub rcx, rax
    rcx = v8098;

    // 0x1811fb10e: sub rcx, rdx
    rcx = v8116;

    // 0x1811fb111: imul rcx, r12
    rcx = t353;

    // 0x1811fb115: add rcx, rdx
    rcx = v8132;

    // 0x1811fb118: add rax, rcx
    rax = v8136;

    // 0x1811fb11b: neg rcx
    rcx = t354;

    // 0x1811fb11e: imul rcx, rsi
    rcx = v8152;

    // 0x1811fb122: add rcx, rax
    rcx = t355;

    // 0x1811fb125: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2953;

    // 0x1811fb129: mov rax, qword ptr [rbp - 0xa8]
    rax = v3620;

    // 0x1811fb130: sub rdx, rax
    rdx = t356;

    // 0x1811fb133: imul rdx, rsi
    rdx = v8176;

    // 0x1811fb137: add rdx, rax
    rdx = t357;

    // 0x1811fb13e: mov r8, qword ptr [rbp - 0x38]
    r8 = v5669;

    // 0x1811fb142: mov rdx, r8
    rdx = v8207;

    // 0x1811fb145: mov rax, qword ptr [rbp - 0x150]
    rax = v3633;

    // 0x1811fb14c: sub rdx, rax
    rdx = t358;

    // 0x1811fb14f: imul rdx, rsi
    rdx = v8213;

    // 0x1811fb153: add rdx, rax
    rdx = t359;

    // 0x1811fb164: sub rdi, r8
    rdi = v8235;

    // 0x1811fb167: mov rax, r8
    rax = v8207;

    // 0x1811fb177: imul r8, qword ptr [rbp - 0x60]
    r8 = v8254;

    // 0x1811fb17c: mov r13, qword ptr [rbp - 0x158]
    r13 = v3646;

    // 0x1811fb183: sub r13, rax
    r13 = v8266;

    // 0x1811fb186: sub r13, r8
    r13 = t360;

    // 0x1811fb189: add r8, rax
    r8 = v8262;

    // 0x1811fb18c: or r15, qword ptr [rbp - 0x40]
    r15 = t361;

    // 0x1811fb190: or r15, qword ptr [rbp - 8]
    r15 = v8292;

    // 0x1811fb198: imul r13, r15
    r13 = t362;

    // 0x1811fb19c: add r13, r8
    r13 = t363;

    // 0x1811fb19f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4379;

    // 0x1811fb1a6: shl eax, 0xf
    rax = t364;

    // 0x1811fb1a9: mov r12, qword ptr [rbp - 0x70]
    r12 = v4205;

    // 0x1811fb1ad: mov rdi, r12
    rdi = v8339;

    // 0x1811fb1b0: shr rdi, 0x2d
    rdi = t365;

    // 0x1811fb1b4: mov r8d, edi
    r8 = t366;

    // 0x1811fb1b7: shl edi, 0x1c
    rdi = t367;

    // 0x1811fb1ba: and eax, 0xfff8000
    rax = t368;

    // 0x1811fb1bf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3555;

    // 0x1811fb1c6: add eax, r10d
    rax = t369;

    // 0x1811fb1c9: lea r9d, [rax + rdi]
    r9 = t370;

    // 0x1811fb1cd: add edi, eax
    rdi = t371;

    // 0x1811fb1cf: add edi, 0x10
    rdi = t372;

    // 0x1811fb1d2: and r8d, 0x7fff
    r8 = t373;

    // 0x1811fb1d9: shr r12, 0x3c
    r12 = t374;

    // 0x1811fb1dd: shl r12d, 0xf
    r12 = t375;

    // 0x1811fb1e1: or r8d, r12d
    r8 = t376;

    // 0x1811fb1e4: mov r14d, r10d
    r14 = t377;

    // 0x1811fb1ec: and r14d, eax
    r14 = t378;

    // 0x1811fb1ef: and r9d, eax
    r9 = t379;

    // 0x1811fb1f2: and edi, eax
    rdi = t380;

    // 0x1811fb1f4: mov r11, r10
    r11 = v8369;

    // 0x1811fb1f7: mov rsi, r10
    rsi = v8369;

    // 0x1811fb1fa: shr r11, 0x1d
    r11 = t381;

    // 0x1811fb1fe: mov r10d, r11d
    r10 = t382;

    // 0x1811fb201: and r10d, eax
    r10 = t383;

    // 0x1811fb209: seta bl
    rbx = t384;

    // 0x1811fb20c: add r11d, ebx
    r11 = t385;

    // 0x1811fb20f: mov r15d, r8d
    r15 = t376;

    // 0x1811fb212: shr r15d, 1
    r15 = t386;

    // 0x1811fb21b: seta r14b
    r14 = t387;

    // 0x1811fb21f: shl r14d, 0x1b
    r14 = t388;

    // 0x1811fb223: or r14d, r15d
    r14 = t389;

    // 0x1811fb226: lea r8d, [r11 + r14]
    r8 = t390;

    // 0x1811fb22a: and r8d, eax
    r8 = t391;

    // 0x1811fb230: adc r11d, r14d
    r11 = t392;

    // 0x1811fb233: and eax, r11d
    rax = t393;

    // 0x1811fb236: shl r11, 0x1d
    r11 = t394;

    // 0x1811fb23a: or rdi, r11
    rdi = t395;

    // 0x1811fb23d: shr rsi, 0x3a
    rsi = t396;

    // 0x1811fb244: seta r9b
    r9 = t397;

    // 0x1811fb248: mov r10, qword ptr [rbp - 0x170]
    r10 = v3834;

    // 0x1811fb24f: mov r11, qword ptr [rbp - 0x168]
    r11 = v3869;

    // 0x1811fb261: add r14d, ebx
    r14 = t398;

    // 0x1811fb264: sete r10b
    r10 = t399;

    // 0x1811fb268: and bl, r10b
    rbx = t400;

    // 0x1811fb26b: or bl, r9b
    rbx = t401;

    // 0x1811fb271: mov r15, qword ptr [rbp - 0x10]
    r15 = v6195;

    // 0x1811fb275: mov r8, qword ptr [rbp - 0x100]
    r8 = v2673;

    // 0x1811fb27f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6248;

    // 0x1811fb28a: mov rax, qword ptr [rbp - 0x18]
    rax = v7407;

    // 0x1811fb292: mov rax, qword ptr [rbp - 0x78]
    rax = v7551;

    // 0x1811fb2a4: mov rax, qword ptr [rbp - 0x68]
    rax = v8188;

    // 0x1811fb2bd: mov r13, r8
    r13 = v8664;

    // 0x1811fb2c0: adc bl, sil
    rbx = t402;

    // 0x1811fb2cd: and rdi, rax
    rdi = t403;

    // 0x1811fb2d0: movzx ecx, bl
    rcx = t404;

    // 0x1811fb2d3: shl rcx, 0x3a
    rcx = t405;

    // 0x1811fb2d7: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3151;

    // 0x1811fb2de: add rdi, rdx
    rdi = v8774;

    // 0x1811fb2e1: add rdi, rcx
    rdi = t406;

    // 0x1811fb2e4: imul rdi, qword ptr [rbp - 0x60]
    rdi = v8802;

    // 0x1811fb2e9: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3208;

    // 0x1811fb2f0: sub rcx, rdi
    rcx = t407;

    // 0x1811fb2f3: imul rcx, qword ptr [rbp - 0x48]
    rcx = t408;

    // 0x1811fb2f8: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2907;

    // 0x1811fb2ff: add rdi, rsi
    rdi = v8810;

    // 0x1811fb302: add rcx, rdi
    rcx = t409;

    // 0x1811fb30c: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3659;

    // 0x1811fb313: mov rax, qword ptr [rbp - 0x38]
    rax = v5669;

    // 0x1811fb317: sub rax, rcx
    rax = t410;

    // 0x1811fb31a: mov r10, qword ptr [rbp - 0x28]
    r10 = v6226;

    // 0x1811fb31e: imul rax, r10
    rax = v8861;

    // 0x1811fb322: add rax, rcx
    rax = t411;

    // 0x1811fb33e: add rcx, rdx
    rcx = v8896;

    // 0x1811fb341: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4875;

    // 0x1811fb348: imul rcx, r12
    rcx = v8900;

    // 0x1811fb34f: mov rdi, rdx
    rdi = v8914;

    // 0x1811fb35c: mov rax, qword ptr [rbp - 0x50]
    rax = v8068;

    // 0x1811fb360: imul rdx, rax
    rdx = t412;

    // 0x1811fb364: add rax, rdi
    rax = t413;

    // 0x1811fb367: add rdx, rdi
    rdx = t414;

    // 0x1811fb37f: add rsi, rcx
    rsi = v8910;

    // 0x1811fb385: mov r8, qword ptr [rbp - 0x98]
    r8 = v4999;

    // 0x1811fb390: add rsi, rax
    rsi = v8961;

    // 0x1811fb393: sub rdx, rax
    rdx = v8940;

    // 0x1811fb396: sub rdi, rax
    rdi = v8969;

    // 0x1811fb399: mov r14, qword ptr [rbp - 0x30]
    r14 = v5513;

    // 0x1811fb39d: imul rdx, r14
    rdx = t415;

    // 0x1811fb3a1: add rsi, rdx
    rsi = t416;

    // 0x1811fb3a4: sub rdi, rdx
    rdi = t417;

    // 0x1811fb3a7: imul rdi, r10
    rdi = v9021;

    // 0x1811fb3ab: add rdi, rsi
    rdi = t418;

    // 0x1811fb3bf: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4838;

    // 0x1811fb3c6: imul rcx, rbx
    rcx = t419;

    // 0x1811fb3d4: add rax, rcx
    rax = t420;

    // 0x1811fb3d7: add rax, 0x55afe
    rax = t421;

    // 0x1811fb3dd: imul rax, r12
    rax = v9070;

    // 0x1811fb3e1: sub rcx, rax
    rcx = t422;

    // 0x1811fb3ee: add rdx, rcx
    rdx = t423;

    // 0x1811fb3f1: mov rsi, r8
    rsi = v8977;

    // 0x1811fb3f8: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3661;

    // 0x1811fb411: add r9, r8
    r9 = v9106;

    // 0x1811fb430: add rdi, r8
    rdi = v9134;

    // 0x1811fb437: add r9, rdi
    r9 = v9146;

    // 0x1811fb43a: sub r8, rdi
    r8 = v9134;

    // 0x1811fb441: add r8, r9
    r8 = v9150;

    // 0x1811fb459: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3542;

    // 0x1811fb460: mov rdi, r10
    rdi = v9198;

    // 0x1811fb47a: imul r8, rbx
    r8 = t424;

    // 0x1811fb47e: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3581;

    // 0x1811fb488: sub rdi, r8
    rdi = t425;

    // 0x1811fb495: add r9, rdi
    r9 = t426;

    // 0x1811fb498: imul r9, r12
    r9 = v9252;

    // 0x1811fb49f: add rsi, r8
    rsi = t427;

    // 0x1811fb4a2: add rsi, r9
    rsi = t428;

    // 0x1811fb4af: sub rdi, rsi
    rdi = t429;

    // 0x1811fb4bc: add r8, rsi
    r8 = t430;

    // 0x1811fb4bf: imul rdi, r14
    rdi = t431;

    // 0x1811fb4c3: add r8, rdi
    r8 = t432;

    // 0x1811fb4d7: mov rdi, r10
    rdi = v9198;

    // 0x1811fb4dd: mov r10, r11
    r10 = v9232;

    // 0x1811fb4e3: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4166;

    // 0x1811fb4ea: add r8, rdi
    r8 = v9345;

    // 0x1811fb4fa: mov r11, qword ptr [rbp - 0x108]
    r11 = v6117;

    // 0x1811fb511: imul rdi, r14
    rdi = t433;

    // 0x1811fb515: add r8, rdi
    r8 = t434;

    // 0x1811fb530: add rsi, qword ptr [rbp - 0x128]
    rsi = t435;

    // 0x1811fb548: imul rsi, rbx
    rsi = t436;

    // 0x1811fb54c: sub rcx, rdx
    rcx = v9082;

    // 0x1811fb559: add rdi, rcx
    rdi = t437;

    // 0x1811fb55c: imul rdi, r14
    rdi = t438;

    // 0x1811fb560: sub rcx, rdi
    rcx = t439;

    // 0x1811fb56d: add r8, rcx
    r8 = t440;

    // 0x1811fb570: imul r8, qword ptr [rbp - 0x40]
    r8 = v9486;

    // 0x1811fb575: sub rcx, r8
    rcx = t441;

    // 0x1811fb582: add r9, rcx
    r9 = t442;

    // 0x1811fb58a: add rsi, r10
    rsi = t443;

    // 0x1811fb58d: add rsi, rax
    rsi = t444;

    // 0x1811fb590: add rsi, rdx
    rsi = v9528;

    // 0x1811fb593: add rsi, rdi
    rsi = t445;

    // 0x1811fb596: add rsi, r8
    rsi = t446;

    // 0x1811fb599: add rsi, r9
    rsi = v9552;

    // 0x1811fb59c: add rsi, r15
    rsi = t447;

    // 0x1811fb5a9: add rax, rsi
    rax = t448;

    // 0x1811fb5ac: mov r12, r13
    r12 = v8762;

    // 0x1811fb5b6: pop rbp
    rbp = v2057;

    // 0x180403c07: mov rsp, r12
    rsp = v9586;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8677;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8690;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8703;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8164;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8727;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8225;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8321;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8838;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8875;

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
    rax = v9033;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9170;

    // 0x180019c50: mov r15, r8
    r15 = v9620;

    // 0x180019c53: mov rbp, rdx
    rbp = v9630;

    // 0x180019c56: mov rsi, rcx
    rsi = v9628;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3812;

    // 0x180019c6b: mov rdi, r9
    rdi = v9642;

    // 0x180019c6e: imul rdi, rdx
    rdi = t449;

    // 0x180019c72: mov r8, rdi
    r8 = v9808;

    // 0x180019c75: shr r8, 0x20
    r8 = t450;

    // 0x180019c79: mov rcx, rdi
    rcx = v9808;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t451;

    // 0x180019c80: shr r8, cl
    r8 = t452;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9847;

    // 0x180019c97: sub rcx, r12
    rcx = v9849;

    // 0x180019ca3: xor rdi, r8
    rdi = t453;

    // 0x180019ca6: imul rdi, rdx
    rdi = t454;

    // 0x180019caa: xor rdi, r9
    rdi = t455;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9845;

    // 0x180019cb8: sub rcx, r13
    rcx = v9899;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v9802;

    // 0x180019cc4: sub rax, r13
    rax = v9847;

    // 0x180019cd1: imul rcx, rdi
    rcx = t456;

    // 0x180019cdf: xor r15, rcx
    r15 = t457;

    // 0x180019ce7: mov rbp, rax
    rbp = v9922;

    // 0x180019cea: mov ecx, r15d
    rcx = t458;

    // 0x180019cfa: imul rcx, rdi
    rcx = t459;

    // 0x180019d08: xor rdx, rcx
    rdx = t460;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9976;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9983;

    // 0x180019d11: add rbp, rax
    rbp = v9922;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9920;

    // 0x180019d23: cmova rbp, rdx
    rbp = t461;

    // 0x180019d31: imul rax, rdi
    rax = t462;

    // 0x180019d44: xor rcx, r9
    rcx = t463;

    // 0x180019d47: xor rcx, rax
    rcx = t464;

    // 0x180019d54: imul rax, rdi
    rax = t465;

    // 0x180019d5f: sub r8, rax
    r8 = t466;

    // 0x180019d62: mov rdx, rbp
    rdx = v10029;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t467;
    *(uint8_t*)0x7fff001fee4e = t468;
    *(uint8_t*)0x7fff001fee4d = t469;
    *(uint8_t*)0x7fff001fee4c = t470;
    *(uint8_t*)0x7fff001fee4b = t471;
    *(uint8_t*)0x7fff001fee4a = t472;
    *(uint8_t*)0x7fff001fee49 = t473;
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
    *(uint8_t*)0x7fff001fee7f = t474;
    *(uint8_t*)0x7fff001fee7e = t475;
    *(uint8_t*)0x7fff001fee7d = t476;
    *(uint8_t*)0x7fff001fee7c = t477;
    *(uint8_t*)0x7fff001fee7b = t478;
    *(uint8_t*)0x7fff001fee7a = t479;
    *(uint8_t*)0x7fff001fee79 = t480;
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
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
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
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t495;
    *(uint8_t*)0x7fff001feec6 = t496;
    *(uint8_t*)0x7fff001feec5 = t497;
    *(uint8_t*)0x7fff001feec4 = t498;
    *(uint8_t*)0x7fff001feec3 = t499;
    *(uint8_t*)0x7fff001feec2 = t500;
    *(uint8_t*)0x7fff001feec1 = t501;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t502;
    *(uint8_t*)0x7fff001feee6 = t503;
    *(uint8_t*)0x7fff001feee5 = t504;
    *(uint8_t*)0x7fff001feee4 = t505;
    *(uint8_t*)0x7fff001feee3 = t506;
    *(uint8_t*)0x7fff001feee2 = t507;
    *(uint8_t*)0x7fff001feee1 = t508;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t509;
    *(uint8_t*)0x7fff001feefe = t510;
    *(uint8_t*)0x7fff001feefd = t511;
    *(uint8_t*)0x7fff001feefc = t512;
    *(uint8_t*)0x7fff001feefb = t513;
    *(uint8_t*)0x7fff001feefa = t514;
    *(uint8_t*)0x7fff001feef9 = t515;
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
    *(uint8_t*)0x7fff001fef0f = t516;
    *(uint8_t*)0x7fff001fef0e = t517;
    *(uint8_t*)0x7fff001fef0d = t518;
    *(uint8_t*)0x7fff001fef0c = t519;
    *(uint8_t*)0x7fff001fef0b = t520;
    *(uint8_t*)0x7fff001fef0a = t521;
    *(uint8_t*)0x7fff001fef09 = t522;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef37 = t523;
    *(uint8_t*)0x7fff001fef36 = t524;
    *(uint8_t*)0x7fff001fef35 = t525;
    *(uint8_t*)0x7fff001fef34 = t526;
    *(uint8_t*)0x7fff001fef33 = t527;
    *(uint8_t*)0x7fff001fef32 = t528;
    *(uint8_t*)0x7fff001fef31 = t529;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t530;
    *(uint8_t*)0x7fff001fef66 = t531;
    *(uint8_t*)0x7fff001fef65 = t532;
    *(uint8_t*)0x7fff001fef64 = t533;
    *(uint8_t*)0x7fff001fef63 = t534;
    *(uint8_t*)0x7fff001fef62 = t535;
    *(uint8_t*)0x7fff001fef61 = t536;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t537;
    *(uint8_t*)0x7fff001fef7e = t538;
    *(uint8_t*)0x7fff001fef7d = t539;
    *(uint8_t*)0x7fff001fef7c = t540;
    *(uint8_t*)0x7fff001fef7b = t541;
    *(uint8_t*)0x7fff001fef7a = t542;
    *(uint8_t*)0x7fff001fef79 = t543;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t544;
    *(uint8_t*)0x7fff001fefbe = t545;
    *(uint8_t*)0x7fff001fefbd = t546;
    *(uint8_t*)0x7fff001fefbc = t547;
    *(uint8_t*)0x7fff001fefbb = t548;
    *(uint8_t*)0x7fff001fefba = t549;
    *(uint8_t*)0x7fff001fefb9 = t550;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dff78: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18001f6ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18001f6df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811fa12f: push rbp
    *(uint8_t*)0x7fff001fee37 = t544;
    *(uint8_t*)0x7fff001fee36 = t545;
    *(uint8_t*)0x7fff001fee35 = t546;
    *(uint8_t*)0x7fff001fee34 = t547;
    *(uint8_t*)0x7fff001fee33 = t548;
    *(uint8_t*)0x7fff001fee32 = t549;
    *(uint8_t*)0x7fff001fee31 = t550;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811fa142: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1811fa162: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3d175afcb6c7dfa;

    // 0x1811fa1ff: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2953;

    // 0x1811fa285: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2828;

    // 0x1811fa29d: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2805;

    // 0x1811fa2b0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t551;
    *(uint8_t*)0x7fff001fedee = t552;
    *(uint8_t*)0x7fff001feded = t553;
    *(uint8_t*)0x7fff001fedec = t554;
    *(uint8_t*)0x7fff001fedeb = t555;
    *(uint8_t*)0x7fff001fedea = t556;
    *(uint8_t*)0x7fff001fede9 = t557;
    *(uint64_t*)0x7fff001fede8 = v3155;

    // 0x1811fa2c2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t558;
    *(uint8_t*)0x7fff001fecf6 = t559;
    *(uint8_t*)0x7fff001fecf5 = t560;
    *(uint8_t*)0x7fff001fecf4 = t561;
    *(uint8_t*)0x7fff001fecf3 = t562;
    *(uint8_t*)0x7fff001fecf2 = t563;
    *(uint8_t*)0x7fff001fecf1 = t564;
    *(uint64_t*)0x7fff001fecf0 = v3170;

    // 0x1811fa2d4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t565;
    *(uint8_t*)0x7fff001fedbe = t566;
    *(uint8_t*)0x7fff001fedbd = t567;
    *(uint8_t*)0x7fff001fedbc = t568;
    *(uint8_t*)0x7fff001fedbb = t569;
    *(uint8_t*)0x7fff001fedba = t570;
    *(uint8_t*)0x7fff001fedb9 = t571;
    *(uint64_t*)0x7fff001fedb8 = v3187;

    // 0x1811fa2e3: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v3208;

    // 0x1811fa2ee: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3227;

    // 0x1811fa2ff: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3151;

    // 0x1811fa348: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811fa355: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3353;

    // 0x1811fa367: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c3382a11bb23c39;

    // 0x1811fa379: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4c3382a11bb23c3a;

    // 0x1811fa37c: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xee;
    *(uint8_t*)0x7fff001fedde = 0x58;
    *(uint8_t*)0x7fff001feddd = 0x93;
    *(uint8_t*)0x7fff001feddc = 0xed;
    *(uint8_t*)0x7fff001feddb = 0xbc;
    *(uint8_t*)0x7fff001fedda = 0x50;
    *(uint8_t*)0x7fff001fedd9 = 0x5;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1811fa384: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3415;

    // 0x1811fa3ca: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2907;

    // 0x1811fa3d4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3512;

    // 0x1811fa3d8: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1811fa3e3: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x60;
    *(uint8_t*)0x7fff001fed5e = 0x45;
    *(uint8_t*)0x7fff001fed5d = 0xf4;
    *(uint8_t*)0x7fff001fed5c = 0x86;
    *(uint8_t*)0x7fff001fed5b = 0x3d;
    *(uint8_t*)0x7fff001fed5a = 0x35;
    *(uint8_t*)0x7fff001fed59 = 0x2;
    *(uint64_t*)0x7fff001fed58 = v3542;

    // 0x1811fa3ef: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t572;
    *(uint8_t*)0x7fff001fed6e = t573;
    *(uint8_t*)0x7fff001fed6d = t574;
    *(uint8_t*)0x7fff001fed6c = t575;
    *(uint8_t*)0x7fff001fed6b = t576;
    *(uint8_t*)0x7fff001fed6a = t577;
    *(uint8_t*)0x7fff001fed69 = t578;
    *(uint64_t*)0x7fff001fed68 = v3555;

    // 0x1811fa3fb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t579;
    *(uint8_t*)0x7fff001fee16 = t580;
    *(uint8_t*)0x7fff001fee15 = t581;
    *(uint8_t*)0x7fff001fee14 = t582;
    *(uint8_t*)0x7fff001fee13 = t583;
    *(uint8_t*)0x7fff001fee12 = t584;
    *(uint8_t*)0x7fff001fee11 = t585;
    *(uint64_t*)0x7fff001fee10 = v3568;

    // 0x1811fa404: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v3581;

    // 0x1811fa410: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t586;
    *(uint8_t*)0x7fff001fee1e = t587;
    *(uint8_t*)0x7fff001fee1d = t588;
    *(uint8_t*)0x7fff001fee1c = t589;
    *(uint8_t*)0x7fff001fee1b = t590;
    *(uint8_t*)0x7fff001fee1a = t591;
    *(uint8_t*)0x7fff001fee19 = t592;
    *(uint64_t*)0x7fff001fee18 = v3594;

    // 0x1811fa41c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3607;

    // 0x1811fa42b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t593;
    *(uint8_t*)0x7fff001fed8e = t594;
    *(uint8_t*)0x7fff001fed8d = t595;
    *(uint8_t*)0x7fff001fed8c = t596;
    *(uint8_t*)0x7fff001fed8b = t597;
    *(uint8_t*)0x7fff001fed8a = t598;
    *(uint8_t*)0x7fff001fed89 = t599;
    *(uint64_t*)0x7fff001fed88 = v3620;

    // 0x1811fa43a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t600;
    *(uint8_t*)0x7fff001fece6 = t601;
    *(uint8_t*)0x7fff001fece5 = t602;
    *(uint8_t*)0x7fff001fece4 = t603;
    *(uint8_t*)0x7fff001fece3 = t604;
    *(uint8_t*)0x7fff001fece2 = t605;
    *(uint8_t*)0x7fff001fece1 = t606;
    *(uint64_t*)0x7fff001fece0 = v3633;

    // 0x1811fa449: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t607;
    *(uint8_t*)0x7fff001fecde = t608;
    *(uint8_t*)0x7fff001fecdd = t609;
    *(uint8_t*)0x7fff001fecdc = t610;
    *(uint8_t*)0x7fff001fecdb = t611;
    *(uint8_t*)0x7fff001fecda = t612;
    *(uint8_t*)0x7fff001fecd9 = t613;
    *(uint64_t*)0x7fff001fecd8 = v3646;

    // 0x1811fa460: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3661;

    // 0x1811fa46e: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3676;

    // 0x1811fa47d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3691;

    // 0x1811fa4a6: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t614;
    *(uint8_t*)0x7fff001fed26 = t615;
    *(uint8_t*)0x7fff001fed25 = t616;
    *(uint8_t*)0x7fff001fed24 = t617;
    *(uint8_t*)0x7fff001fed23 = t618;
    *(uint8_t*)0x7fff001fed22 = t619;
    *(uint8_t*)0x7fff001fed21 = t620;
    *(uint64_t*)0x7fff001fed20 = v3718;

    // 0x1811fa4b0: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t621;
    *(uint8_t*)0x7fff001fecb6 = t622;
    *(uint8_t*)0x7fff001fecb5 = t623;
    *(uint8_t*)0x7fff001fecb4 = t624;
    *(uint8_t*)0x7fff001fecb3 = t625;
    *(uint8_t*)0x7fff001fecb2 = t626;
    *(uint8_t*)0x7fff001fecb1 = t627;
    *(uint64_t*)0x7fff001fecb0 = v3659;

    // 0x1811fa4cb: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t628;
    *(uint8_t*)0x7fff001fede6 = t629;
    *(uint8_t*)0x7fff001fede5 = t630;
    *(uint8_t*)0x7fff001fede4 = t631;
    *(uint8_t*)0x7fff001fede3 = t632;
    *(uint8_t*)0x7fff001fede2 = t633;
    *(uint8_t*)0x7fff001fede1 = t634;
    *(uint64_t*)0x7fff001fede0 = v3777;

    // 0x1811fa4cf: cmp rdx, r15
    *(bytes<0>*)<sym> = t635;

    // 0x1811fa4d2: adc r9d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x1811fa4dd: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3812;

    // 0x1811fa4e8: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t637;
    *(uint8_t*)0x7fff001fecc6 = t638;
    *(uint8_t*)0x7fff001fecc5 = t639;
    *(uint8_t*)0x7fff001fecc4 = t640;
    *(uint8_t*)0x7fff001fecc3 = t641;
    *(uint8_t*)0x7fff001fecc2 = t642;
    *(uint8_t*)0x7fff001fecc1 = t643;
    *(uint64_t*)0x7fff001fecc0 = v3834;

    // 0x1811fa4fc: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t644;
    *(uint8_t*)0x7fff001fecce = t645;
    *(uint8_t*)0x7fff001feccd = t646;
    *(uint8_t*)0x7fff001feccc = t647;
    *(uint8_t*)0x7fff001feccb = t648;
    *(uint8_t*)0x7fff001fecca = t649;
    *(uint8_t*)0x7fff001fecc9 = t650;
    *(uint64_t*)0x7fff001fecc8 = v3869;

    // 0x1811fa50a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3884;

    // 0x1811fa51c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3903;

    // 0x1811fa528: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3923;

    // 0x1811fa56f: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x6e60f;

    // 0x1811fa582: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x68;
    *(uint8_t*)0x7fff001fecba = 0x1e;
    *(uint8_t*)0x7fff001fecb9 = 0xe6;
    *(uint64_t*)0x7fff001fecb8 = v4031;

    // 0x1811fa596: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0xd;
    *(uint8_t*)0x7fff001feda1 = 0x3;
    *(uint8_t*)0x7fff001feda0 = 0xdc;
    *(uint32_t*)0x7fff001feda0 = 0xd03dc;

    // 0x1811fa5c8: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0xc0;
    *(uint8_t*)0x7fff001fec9e = 0x3b;
    *(uint8_t*)0x7fff001fec9d = 0xcd;
    *(uint8_t*)0x7fff001fec9c = 0x6a;
    *(uint8_t*)0x7fff001fec9b = 0x84;
    *(uint8_t*)0x7fff001fec9a = 0xe2;
    *(uint8_t*)0x7fff001fec99 = 0xae;
    *(uint64_t*)0x7fff001fec98 = v4136;

    // 0x1811fa5ed: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4166;

    // 0x1811fa61c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t651;
    *(uint8_t*)0x7fff001fedc6 = t652;
    *(uint8_t*)0x7fff001fedc5 = t653;
    *(uint8_t*)0x7fff001fedc4 = t654;
    *(uint8_t*)0x7fff001fedc3 = t655;
    *(uint8_t*)0x7fff001fedc2 = t656;
    *(uint8_t*)0x7fff001fedc1 = t657;
    *(uint64_t*)0x7fff001fedc0 = v4205;

    // 0x1811fa629: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t658;

    // 0x1811fa62f: and edx, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x1811fa632: cmp edx, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x1811fa638: dec eax
    *(bytes<0>*)<sym> = t661;

    // 0x1811fa63a: shr eax, 0xc
    *(bytes<0>*)<sym> = t662;

    // 0x1811fa63d: and eax, 1
    *(bytes<0>*)<sym> = t663;

    // 0x1811fa644: mov edx, r10d
    *(bytes<0>*)<sym> = t664;

    // 0x1811fa6c6: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t665;
    *(uint8_t*)0x7fff001fed86 = t666;
    *(uint8_t*)0x7fff001fed85 = t667;
    *(uint8_t*)0x7fff001fed84 = t668;
    *(uint8_t*)0x7fff001fed83 = t669;
    *(uint8_t*)0x7fff001fed82 = t670;
    *(uint8_t*)0x7fff001fed81 = t671;
    *(uint64_t*)0x7fff001fed80 = v4379;

    // 0x1811fa745: mov edx, r10d
    *(bytes<0>*)<sym> = t664;

    // 0x1811fa809: movzx edx, dl
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x1811fa80c: and edx, r13d
    *(bytes<0>*)<sym> = t674;

    // 0x1811fa80f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t675;
    *(uint8_t*)0x7fff001fed7e = t676;
    *(uint8_t*)0x7fff001fed7d = t677;
    *(uint8_t*)0x7fff001fed7c = t678;
    *(uint8_t*)0x7fff001fed7b = t679;
    *(uint8_t*)0x7fff001fed7a = t680;
    *(uint8_t*)0x7fff001fed79 = t681;
    *(uint64_t*)0x7fff001fed78 = v4838;

    // 0x1811fa81a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t682;
    *(uint8_t*)0x7fff001fee26 = t683;
    *(uint8_t*)0x7fff001fee25 = t684;
    *(uint8_t*)0x7fff001fee24 = t685;
    *(uint8_t*)0x7fff001fee23 = t686;
    *(uint8_t*)0x7fff001fee22 = t687;
    *(uint8_t*)0x7fff001fee21 = t688;
    *(uint64_t*)0x7fff001fee20 = v4856;

    // 0x1811fa829: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4875;

    // 0x1811fa880: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x77b25f0932b1ebff;

    // 0x1811fa893: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4999;

    // 0x1811fa8e0: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t689;
    *(uint8_t*)0x7fff001fed46 = t690;
    *(uint8_t*)0x7fff001fed45 = t691;
    *(uint8_t*)0x7fff001fed44 = t692;
    *(uint8_t*)0x7fff001fed43 = t693;
    *(uint8_t*)0x7fff001fed42 = t694;
    *(uint8_t*)0x7fff001fed41 = t695;
    *(uint64_t*)0x7fff001fed40 = v3710;

    // 0x1811fa904: cmp rax, 1
    *(bytes<0>*)<sym> = t696;

    // 0x1811fa908: adc r15d, -1
    *(bytes<0>*)<sym> = t697;

    // 0x1811fa90c: sub r15d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t698;

    // 0x1811fa913: cmp rcx, rax
    *(bytes<0>*)<sym> = t699;

    // 0x1811fa916: adc r15d, 0
    *(bytes<0>*)<sym> = t700;

    // 0x1811fa9d8: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t701;
    *(uint8_t*)0x7fff001fed4e = t702;
    *(uint8_t*)0x7fff001fed4d = t703;
    *(uint8_t*)0x7fff001fed4c = t704;
    *(uint8_t*)0x7fff001fed4b = t705;
    *(uint8_t*)0x7fff001fed4a = t706;
    *(uint8_t*)0x7fff001fed49 = t707;
    *(uint64_t*)0x7fff001fed48 = v5211;

    // 0x1811faa0e: cmp r14, rcx
    *(bytes<0>*)<sym> = t708;

    // 0x1811faa26: movzx ecx, dl
    *(bytes<0>*)<sym> = t709;
    *(bytes<0>*)<sym> = t710;

    // 0x1811faa29: and esi, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x1811faa2e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t712;
    *(uint8_t*)0x7fff001fee06 = t713;
    *(uint8_t*)0x7fff001fee05 = t714;
    *(uint8_t*)0x7fff001fee04 = t715;
    *(uint8_t*)0x7fff001fee03 = t716;
    *(uint8_t*)0x7fff001fee02 = t717;
    *(uint8_t*)0x7fff001fee01 = t718;
    *(uint64_t*)0x7fff001fee00 = v5513;

    // 0x1811faa61: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t719;
    *(uint8_t*)0x7fff001fed0e = t720;
    *(uint8_t*)0x7fff001fed0d = t721;
    *(uint8_t*)0x7fff001fed0c = t722;
    *(uint8_t*)0x7fff001fed0b = t723;
    *(uint8_t*)0x7fff001fed0a = t724;
    *(uint8_t*)0x7fff001fed09 = t725;
    *(uint64_t*)0x7fff001fed08 = v5584;

    // 0x1811faa6e: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t726;
    *(uint8_t*)0x7fff001fee0e = t727;
    *(uint8_t*)0x7fff001fee0d = t728;
    *(uint8_t*)0x7fff001fee0c = t729;
    *(uint8_t*)0x7fff001fee0b = t730;
    *(uint8_t*)0x7fff001fee0a = t731;
    *(uint8_t*)0x7fff001fee09 = t732;
    *(uint64_t*)0x7fff001fee08 = v4893;

    // 0x1811fab5e: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5875;

    // 0x1811fab75: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5669;

    // 0x1811faba9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe05207d05d1e3bd2;

    // 0x1811fac0e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x60;
    *(uint8_t*)0x7fff001fed2e = 0x45;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x86;
    *(uint8_t*)0x7fff001fed2b = 0x3d;
    *(uint8_t*)0x7fff001fed2a = 0x35;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v6117;

    // 0x1811fac25: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6038;

    // 0x1811fac3d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t733;
    *(uint8_t*)0x7fff001fee26 = t734;
    *(uint8_t*)0x7fff001fee25 = t735;
    *(uint8_t*)0x7fff001fee24 = t736;
    *(uint8_t*)0x7fff001fee23 = t737;
    *(uint8_t*)0x7fff001fee22 = t738;
    *(uint8_t*)0x7fff001fee21 = t739;
    *(uint64_t*)0x7fff001fee20 = v6195;

    // 0x1811fac52: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6226;

    // 0x1811fac5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t740;
    *(uint8_t*)0x7fff001fed3e = t741;
    *(uint8_t*)0x7fff001fed3d = t742;
    *(uint8_t*)0x7fff001fed3c = t743;
    *(uint8_t*)0x7fff001fed3b = t744;
    *(uint8_t*)0x7fff001fed3a = t745;
    *(uint8_t*)0x7fff001fed39 = t746;
    *(uint64_t*)0x7fff001fed38 = v6248;

    // 0x1811fac6b: mov eax, r12d
    *(bytes<0>*)<sym> = t747;

    // 0x1811fac72: or eax, r14d
    *(bytes<0>*)<sym> = t748;

    // 0x1811fac75: lea r11d, [r12 + r14*2]
    *(bytes<0>*)<sym> = t749;

    // 0x1811fac79: sub r11d, eax
    *(bytes<0>*)<sym> = t750;

    // 0x1811fac7c: lea edx, [r12 + r14]
    *(bytes<0>*)<sym> = t751;

    // 0x1811fac82: sub edx, eax
    *(bytes<0>*)<sym> = t752;

    // 0x1811fac84: lea eax, [r14 + 1]
    *(bytes<0>*)<sym> = t753;

    // 0x1811fac8a: and edx, eax
    *(bytes<0>*)<sym> = t754;

    // 0x1811fac8c: inc r11d
    *(bytes<0>*)<sym> = t755;

    // 0x1811fac92: sub r11d, edx
    *(bytes<0>*)<sym> = t756;

    // 0x1811fac9a: mov esi, r12d
    *(bytes<0>*)<sym> = t747;

    // 0x1811fac9d: and esi, edx
    *(bytes<0>*)<sym> = t757;

    // 0x1811fac9f: mov r9d, r14d
    *(bytes<0>*)<sym> = t758;

    // 0x1811faca2: and r9d, edx
    *(bytes<0>*)<sym> = t759;

    // 0x1811faca5: and ecx, edx
    *(bytes<0>*)<sym> = t760;

    // 0x1811faca7: and ebx, edx
    *(bytes<0>*)<sym> = t761;

    // 0x1811faca9: and eax, edx
    *(bytes<0>*)<sym> = t762;

    // 0x1811facab: and r13d, edx
    *(bytes<0>*)<sym> = t763;

    // 0x1811facae: and r11d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x1811facb8: mov r10d, edi
    *(bytes<0>*)<sym> = t765;

    // 0x1811facbb: and r10d, edx
    *(bytes<0>*)<sym> = t766;

    // 0x1811facbe: mov dword ptr [rbp - 0x8c], r10d
    *(uint8_t*)0x7fff001feda7 = t767;
    *(uint8_t*)0x7fff001feda6 = t768;
    *(uint8_t*)0x7fff001feda5 = t769;
    *(uint8_t*)0x7fff001feda4 = t770;
    *(uint32_t*)0x7fff001feda4 = v6416;

    // 0x1811facd2: lea edx, [rdi + r15]
    *(bytes<0>*)<sym> = t771;

    // 0x1811facd6: or edi, r15d
    *(bytes<0>*)<sym> = t772;

    // 0x1811facd9: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t773;
    *(uint8_t*)0x7fff001fee16 = t774;
    *(uint8_t*)0x7fff001fee15 = t775;
    *(uint8_t*)0x7fff001fee14 = t776;
    *(uint8_t*)0x7fff001fee13 = t777;
    *(uint8_t*)0x7fff001fee12 = t778;
    *(uint8_t*)0x7fff001fee11 = t779;
    *(uint64_t*)0x7fff001fee10 = v6435;

    // 0x1811face0: cmp esi, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x1811face6: add edx, r8d
    *(bytes<0>*)<sym> = t781;

    // 0x1811faceb: and esi, r10d
    *(bytes<0>*)<sym> = t782;

    // 0x1811facee: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = t783;
    *(uint8_t*)0x7fff001fedaa = t784;
    *(uint8_t*)0x7fff001feda9 = t785;
    *(uint8_t*)0x7fff001feda8 = t786;
    *(uint32_t*)0x7fff001feda8 = v6492;

    // 0x1811facf4: sub edx, edi
    *(bytes<0>*)<sym> = t787;

    // 0x1811facf8: cmp r9d, eax
    *(bytes<0>*)<sym> = t788;

    // 0x1811facff: add esi, r15d
    *(bytes<0>*)<sym> = t789;

    // 0x1811fad02: and esi, 7
    *(bytes<0>*)<sym> = t790;

    // 0x1811fad08: cmp eax, r13d
    *(bytes<0>*)<sym> = t791;

    // 0x1811fad11: cmp ebx, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x1811fad16: sub edx, eax
    *(bytes<0>*)<sym> = t793;

    // 0x1811fad1f: and ecx, ebx
    *(bytes<0>*)<sym> = t794;

    // 0x1811fad21: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t795;
    *(uint8_t*)0x7fff001fedb2 = t796;
    *(uint8_t*)0x7fff001fedb1 = t797;
    *(uint8_t*)0x7fff001fedb0 = t798;
    *(uint32_t*)0x7fff001fedb0 = v6597;

    // 0x1811fad24: lea ecx, [rdx + r9]
    *(bytes<0>*)<sym> = t799;

    // 0x1811fad28: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t800;
    *(uint8_t*)0x7fff001fed56 = t801;
    *(uint8_t*)0x7fff001fed55 = t802;
    *(uint8_t*)0x7fff001fed54 = t803;
    *(uint8_t*)0x7fff001fed53 = t804;
    *(uint8_t*)0x7fff001fed52 = t805;
    *(uint8_t*)0x7fff001fed51 = t806;
    *(uint64_t*)0x7fff001fed50 = v6613;

    // 0x1811fad2f: lea r10d, [rcx + rsi]
    *(bytes<0>*)<sym> = t807;

    // 0x1811fad36: and ecx, ebx
    *(bytes<0>*)<sym> = t808;

    // 0x1811fad38: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = t809;
    *(uint8_t*)0x7fff001fedae = t810;
    *(uint8_t*)0x7fff001fedad = t811;
    *(uint8_t*)0x7fff001fedac = t812;
    *(uint32_t*)0x7fff001fedac = v6631;

    // 0x1811fad3e: and edx, esi
    *(bytes<0>*)<sym> = t813;

    // 0x1811fad42: cmp r11d, r13d
    *(bytes<0>*)<sym> = t814;

    // 0x1811fad48: add edx, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x1811fad4a: sub r10d, edx
    *(bytes<0>*)<sym> = t816;

    // 0x1811fad57: and r15d, ebx
    *(bytes<0>*)<sym> = t817;

    // 0x1811fad5a: mov dword ptr [rbp - 0x7c], r15d
    *(uint8_t*)0x7fff001fedb7 = t818;
    *(uint8_t*)0x7fff001fedb6 = t819;
    *(uint8_t*)0x7fff001fedb5 = t820;
    *(uint8_t*)0x7fff001fedb4 = t821;
    *(uint32_t*)0x7fff001fedb4 = v6705;

    // 0x1811fad6c: mov r15d, r13d
    *(bytes<0>*)<sym> = t822;

    // 0x1811fad78: cmp dword ptr [rbp - 0x8c], ebx
    *(bytes<0>*)<sym> = t823;

    // 0x1811fad86: add r12d, r8d
    *(bytes<0>*)<sym> = t824;

    // 0x1811fad89: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t825;

    // 0x1811fad9a: cmp dword ptr [rbp - 0x80], ebx
    *(bytes<0>*)<sym> = t826;

    // 0x1811fada0: add edi, eax
    *(bytes<0>*)<sym> = t827;

    // 0x1811fada2: neg edi
    *(bytes<0>*)<sym> = t828;

    // 0x1811fada4: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t829;

    // 0x1811fadb3: test dword ptr [rbp - 0xe0], 0x1fffffff
    *(bytes<0>*)<sym> = t830;

    // 0x1811fadc9: cmp esi, edi
    *(bytes<0>*)<sym> = t831;

    // 0x1811fadd1: cmp dword ptr [rbp - 0x7c], edi
    *(bytes<0>*)<sym> = t832;

    // 0x1811fadd8: test edx, edx
    *(bytes<0>*)<sym> = v6671;

    // 0x1811fadf3: movzx eax, r13b
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x1811fae12: inc eax
    *(bytes<0>*)<sym> = t835;

    // 0x1811fae1c: and edi, r15d
    *(bytes<0>*)<sym> = t836;

    // 0x1811fae21: and ecx, 0x3fff
    *(bytes<0>*)<sym> = t837;

    // 0x1811fae27: shl ecx, 4
    *(bytes<0>*)<sym> = t838;

    // 0x1811fae2c: shl edx, 4
    *(bytes<0>*)<sym> = t839;

    // 0x1811fae2f: and edx, 0xffc0000
    *(bytes<0>*)<sym> = t840;

    // 0x1811fae35: or edx, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x1811fae3b: and r14d, 7
    *(bytes<0>*)<sym> = t842;

    // 0x1811fae41: shr esi, 1
    *(bytes<0>*)<sym> = t843;

    // 0x1811fae43: shr eax, 0x18
    *(bytes<0>*)<sym> = t844;

    // 0x1811fae46: and eax, 0xf
    *(bytes<0>*)<sym> = t845;

    // 0x1811fae4b: shr ebx, 0x1c
    *(bytes<0>*)<sym> = t846;

    // 0x1811fae5c: test edi, edi
    *(bytes<0>*)<sym> = v7002;

    // 0x1811fae62: add r9d, r8d
    *(bytes<0>*)<sym> = t847;

    // 0x1811fae6b: movzx edi, bl
    *(bytes<0>*)<sym> = t848;
    *(bytes<0>*)<sym> = t849;

    // 0x1811fae6e: and edi, 0xf
    *(bytes<0>*)<sym> = t850;

    // 0x1811fae71: shl edi, 4
    *(bytes<0>*)<sym> = t851;

    // 0x1811fae74: cmp edx, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x1811fae76: adc edi, eax
    *(bytes<0>*)<sym> = t853;

    // 0x1811fae7a: shl ecx, 0x1b
    *(bytes<0>*)<sym> = t854;

    // 0x1811fae7d: or ecx, esi
    *(bytes<0>*)<sym> = t855;

    // 0x1811fae81: or ecx, r14d
    *(bytes<0>*)<sym> = t856;

    // 0x1811fae8a: mov eax, r12d
    *(bytes<0>*)<sym> = t857;

    // 0x1811fae90: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t858;

    // 0x1811fae98: and edx, 0x1ffffff8
    *(bytes<0>*)<sym> = t859;

    // 0x1811fae9e: and esi, r15d
    *(bytes<0>*)<sym> = t860;

    // 0x1811faea5: cmp esi, edx
    *(bytes<0>*)<sym> = t861;

    // 0x1811faeab: movzx ecx, dil
    *(bytes<0>*)<sym> = t862;
    *(bytes<0>*)<sym> = t863;

    // 0x1811faf0f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t864;
    *(uint8_t*)0x7fff001fee1e = t865;
    *(uint8_t*)0x7fff001fee1d = t866;
    *(uint8_t*)0x7fff001fee1c = t867;
    *(uint8_t*)0x7fff001fee1b = t868;
    *(uint8_t*)0x7fff001fee1a = t869;
    *(uint8_t*)0x7fff001fee19 = t870;
    *(uint64_t*)0x7fff001fee18 = v7407;

    // 0x1811faf2a: cmp rax, qword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t871;

    // 0x1811faf35: adc edx, 0
    *(bytes<0>*)<sym> = t872;

    // 0x1811faf85: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t873;
    *(uint8_t*)0x7fff001fedbe = t874;
    *(uint8_t*)0x7fff001fedbd = t875;
    *(uint8_t*)0x7fff001fedbc = t876;
    *(uint8_t*)0x7fff001fedbb = t877;
    *(uint8_t*)0x7fff001fedba = t878;
    *(uint8_t*)0x7fff001fedb9 = t879;
    *(uint64_t*)0x7fff001fedb8 = v7551;

    // 0x1811fafe8: mov eax, edx
    *(bytes<0>*)<sym> = t880;

    // 0x1811fafea: xor eax, edi
    *(bytes<0>*)<sym> = t881;

    // 0x1811fb044: xor eax, 0xf15d8a95
    *(bytes<0>*)<sym> = t882;

    // 0x1811fb049: lea r10d, [rax + 0x5c183308]
    *(bytes<0>*)<sym> = t883;

    // 0x1811fb058: and r10d, ebx
    *(bytes<0>*)<sym> = t884;

    // 0x1811fb05f: add edx, 0x5c183308
    *(bytes<0>*)<sym> = t885;

    // 0x1811fb065: and edx, ebx
    *(bytes<0>*)<sym> = t886;

    // 0x1811fb06d: mov r9d, ecx
    *(bytes<0>*)<sym> = t887;

    // 0x1811fb07c: mov ebx, edi
    *(bytes<0>*)<sym> = t888;

    // 0x1811fb081: shr r11d, 0x13
    *(bytes<0>*)<sym> = t889;

    // 0x1811fb08c: cmp edx, r10d
    *(bytes<0>*)<sym> = t890;

    // 0x1811fb093: mov r10d, eax
    *(bytes<0>*)<sym> = t891;

    // 0x1811fb096: shr r10d, 9
    *(bytes<0>*)<sym> = t892;

    // 0x1811fb09a: and r10d, 0xf
    *(bytes<0>*)<sym> = t893;

    // 0x1811fb0a1: mov r11d, r10d
    *(bytes<0>*)<sym> = t894;

    // 0x1811fb0a4: lea r8d, [r10 + rdi]
    *(bytes<0>*)<sym> = t895;

    // 0x1811fb0c0: cmp r11b, r9b
    *(bytes<0>*)<sym> = t896;

    // 0x1811fb0c6: mov r9d, ecx
    *(bytes<0>*)<sym> = t897;

    // 0x1811fb0cc: cmp r14b, bl
    *(bytes<0>*)<sym> = t898;

    // 0x1811fb0d6: cmp r14b, r8b
    *(bytes<0>*)<sym> = t899;

    // 0x1811fb0e2: shl eax, 0x13
    *(bytes<0>*)<sym> = t900;

    // 0x1811fb0e5: or eax, edx
    *(bytes<0>*)<sym> = t901;

    // 0x1811fb0e7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t902;
    *(uint8_t*)0x7fff001fede6 = t903;
    *(uint8_t*)0x7fff001fede5 = t904;
    *(uint8_t*)0x7fff001fede4 = t905;
    *(uint8_t*)0x7fff001fede3 = t906;
    *(uint8_t*)0x7fff001fede2 = t907;
    *(uint8_t*)0x7fff001fede1 = t908;
    *(uint64_t*)0x7fff001fede0 = v8068;

    // 0x1811fb0ed: shr edx, cl
    *(bytes<0>*)<sym> = t909;

    // 0x1811fb13a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t910;
    *(uint8_t*)0x7fff001fedce = t911;
    *(uint8_t*)0x7fff001fedcd = t912;
    *(uint8_t*)0x7fff001fedcc = t913;
    *(uint8_t*)0x7fff001fedcb = t914;
    *(uint8_t*)0x7fff001fedca = t915;
    *(uint8_t*)0x7fff001fedc9 = t916;
    *(uint64_t*)0x7fff001fedc8 = v8188;

    // 0x1811fb194: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t917;
    *(uint8_t*)0x7fff001fedee = t918;
    *(uint8_t*)0x7fff001feded = t919;
    *(uint8_t*)0x7fff001fedec = t920;
    *(uint8_t*)0x7fff001fedeb = t921;
    *(uint8_t*)0x7fff001fedea = t922;
    *(uint8_t*)0x7fff001fede9 = t923;
    *(uint64_t*)0x7fff001fede8 = v8299;

    // 0x1811fb1a6: shl eax, 0xf
    *(bytes<0>*)<sym> = t924;

    // 0x1811fb1b4: mov r8d, edi
    *(bytes<0>*)<sym> = t925;

    // 0x1811fb1b7: shl edi, 0x1c
    *(bytes<0>*)<sym> = t926;

    // 0x1811fb1ba: and eax, 0xfff8000
    *(bytes<0>*)<sym> = t927;

    // 0x1811fb1c6: add eax, r10d
    *(bytes<0>*)<sym> = t928;

    // 0x1811fb1c9: lea r9d, [rax + rdi]
    *(bytes<0>*)<sym> = t929;

    // 0x1811fb1cd: add edi, eax
    *(bytes<0>*)<sym> = t930;

    // 0x1811fb1cf: add edi, 0x10
    *(bytes<0>*)<sym> = t931;

    // 0x1811fb1d2: and r8d, 0x7fff
    *(bytes<0>*)<sym> = t932;

    // 0x1811fb1dd: shl r12d, 0xf
    *(bytes<0>*)<sym> = t933;

    // 0x1811fb1e1: or r8d, r12d
    *(bytes<0>*)<sym> = t934;

    // 0x1811fb1e4: mov r14d, r10d
    *(bytes<0>*)<sym> = t935;

    // 0x1811fb1ec: and r14d, eax
    *(bytes<0>*)<sym> = t936;

    // 0x1811fb1ef: and r9d, eax
    *(bytes<0>*)<sym> = t937;

    // 0x1811fb1f2: and edi, eax
    *(bytes<0>*)<sym> = t938;

    // 0x1811fb1fe: mov r10d, r11d
    *(bytes<0>*)<sym> = t939;

    // 0x1811fb201: and r10d, eax
    *(bytes<0>*)<sym> = t940;

    // 0x1811fb206: cmp r14d, r9d
    *(bytes<0>*)<sym> = t941;

    // 0x1811fb20c: add r11d, ebx
    *(bytes<0>*)<sym> = t942;

    // 0x1811fb212: shr r15d, 1
    *(bytes<0>*)<sym> = t943;

    // 0x1811fb218: cmp r12d, r8d
    *(bytes<0>*)<sym> = t944;

    // 0x1811fb21f: shl r14d, 0x1b
    *(bytes<0>*)<sym> = t945;

    // 0x1811fb223: or r14d, r15d
    *(bytes<0>*)<sym> = t946;

    // 0x1811fb226: lea r8d, [r11 + r14]
    *(bytes<0>*)<sym> = t947;

    // 0x1811fb22a: and r8d, eax
    *(bytes<0>*)<sym> = t948;

    // 0x1811fb22d: cmp edi, r9d
    *(bytes<0>*)<sym> = t949;

    // 0x1811fb230: adc r11d, r14d
    *(bytes<0>*)<sym> = t950;

    // 0x1811fb233: and eax, r11d
    *(bytes<0>*)<sym> = t951;

    // 0x1811fb241: cmp r10d, r8d
    *(bytes<0>*)<sym> = t952;

    // 0x1811fb25d: mov byte ptr [r11 + r10], r15b
    *(uint8_t*)0x7fff001fec80 = 0xdc;

    // 0x1811fb261: add r14d, ebx
    *(bytes<0>*)<sym> = t953;

    // 0x1811fb26e: cmp eax, r8d
    *(bytes<0>*)<sym> = t954;

    // 0x1811fb27c: mov qword ptr [r8], r15
    *(uint8_t*)0x7fff001fee47 = t955;
    *(uint8_t*)0x7fff001fee46 = t956;
    *(uint8_t*)0x7fff001fee45 = t957;
    *(uint8_t*)0x7fff001fee44 = t958;
    *(uint8_t*)0x7fff001fee43 = t959;
    *(uint8_t*)0x7fff001fee42 = t960;
    *(uint8_t*)0x7fff001fee41 = t961;
    *(uint64_t*)0x7fff001fee40 = v8662;

    // 0x1811fb286: mov qword ptr [r8 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t962;
    *(uint8_t*)0x7fff001fee7e = t963;
    *(uint8_t*)0x7fff001fee7d = t964;
    *(uint8_t*)0x7fff001fee7c = t965;
    *(uint8_t*)0x7fff001fee7b = t966;
    *(uint8_t*)0x7fff001fee7a = t967;
    *(uint8_t*)0x7fff001fee79 = t968;
    *(uint64_t*)0x7fff001fee78 = v8677;

    // 0x1811fb28e: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t969;
    *(uint8_t*)0x7fff001feebe = t970;
    *(uint8_t*)0x7fff001feebd = t971;
    *(uint8_t*)0x7fff001feebc = t972;
    *(uint8_t*)0x7fff001feebb = t973;
    *(uint8_t*)0x7fff001feeba = t974;
    *(uint8_t*)0x7fff001feeb9 = t975;
    *(uint64_t*)0x7fff001feeb8 = v8690;

    // 0x1811fb296: mov qword ptr [r8 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t976;
    *(uint8_t*)0x7fff001feec6 = t977;
    *(uint8_t*)0x7fff001feec5 = t978;
    *(uint8_t*)0x7fff001feec4 = t979;
    *(uint8_t*)0x7fff001feec3 = t980;
    *(uint8_t*)0x7fff001feec2 = t981;
    *(uint8_t*)0x7fff001feec1 = t982;
    *(uint64_t*)0x7fff001feec0 = v8703;

    // 0x1811fb29d: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t983;
    *(uint8_t*)0x7fff001feece = t984;
    *(uint8_t*)0x7fff001feecd = t985;
    *(uint8_t*)0x7fff001feecc = t986;
    *(uint8_t*)0x7fff001feecb = t987;
    *(uint8_t*)0x7fff001feeca = t988;
    *(uint8_t*)0x7fff001feec9 = t989;
    *(uint64_t*)0x7fff001feec8 = v8164;

    // 0x1811fb2a8: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t990;
    *(uint8_t*)0x7fff001feefe = t991;
    *(uint8_t*)0x7fff001feefd = t992;
    *(uint8_t*)0x7fff001feefc = t993;
    *(uint8_t*)0x7fff001feefb = t994;
    *(uint8_t*)0x7fff001feefa = t995;
    *(uint8_t*)0x7fff001feef9 = t996;
    *(uint64_t*)0x7fff001feef8 = v8727;

    // 0x1811fb2af: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t997;
    *(uint8_t*)0x7fff001fef0e = t998;
    *(uint8_t*)0x7fff001fef0d = t999;
    *(uint8_t*)0x7fff001fef0c = t1000;
    *(uint8_t*)0x7fff001fef0b = t1001;
    *(uint8_t*)0x7fff001fef0a = t1002;
    *(uint8_t*)0x7fff001fef09 = t1003;
    *(uint64_t*)0x7fff001fef08 = v8225;

    // 0x1811fb2b6: mov qword ptr [r8 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t1004;
    *(uint8_t*)0x7fff001fef36 = t1005;
    *(uint8_t*)0x7fff001fef35 = t1006;
    *(uint8_t*)0x7fff001fef34 = t1007;
    *(uint8_t*)0x7fff001fef33 = t1008;
    *(uint8_t*)0x7fff001fef32 = t1009;
    *(uint8_t*)0x7fff001fef31 = t1010;
    *(uint64_t*)0x7fff001fef30 = v8321;

    // 0x1811fb2d0: movzx ecx, bl
    *(bytes<0>*)<sym> = t1011;
    *(bytes<0>*)<sym> = t1012;

    // 0x1811fb305: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1013;
    *(uint8_t*)0x7fff001fef3e = t1014;
    *(uint8_t*)0x7fff001fef3d = t1015;
    *(uint8_t*)0x7fff001fef3c = t1016;
    *(uint8_t*)0x7fff001fef3b = t1017;
    *(uint8_t*)0x7fff001fef3a = t1018;
    *(uint8_t*)0x7fff001fef39 = t1019;
    *(uint64_t*)0x7fff001fef38 = v8838;

    // 0x1811fb325: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1020;
    *(uint8_t*)0x7fff001fef66 = t1021;
    *(uint8_t*)0x7fff001fef65 = t1022;
    *(uint8_t*)0x7fff001fef64 = t1023;
    *(uint8_t*)0x7fff001fef63 = t1024;
    *(uint8_t*)0x7fff001fef62 = t1025;
    *(uint8_t*)0x7fff001fef61 = t1026;
    *(uint64_t*)0x7fff001fef60 = v8875;

    // 0x1811fb3ae: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1027;
    *(uint8_t*)0x7fff001fefb6 = t1028;
    *(uint8_t*)0x7fff001fefb5 = t1029;
    *(uint8_t*)0x7fff001fefb4 = t1030;
    *(uint8_t*)0x7fff001fefb3 = t1031;
    *(uint8_t*)0x7fff001fefb2 = t1032;
    *(uint8_t*)0x7fff001fefb1 = t1033;
    *(uint64_t*)0x7fff001fefb0 = v9033;

    // 0x1811fb444: mov qword ptr [r13 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v9170;

    // 0x1811fb4c6: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t1034;
    *(uint8_t*)0x7fff001fefde = t1035;
    *(uint8_t*)0x7fff001fefdd = t1036;
    *(uint8_t*)0x7fff001fefdc = t1037;
    *(uint8_t*)0x7fff001fefdb = t1038;
    *(uint8_t*)0x7fff001fefda = t1039;
    *(uint8_t*)0x7fff001fefd9 = t1040;
    *(uint64_t*)0x7fff001fefd8 = v9312;

    // 0x1811fb518: mov qword ptr [r13 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t1041;
    *(uint8_t*)0x7fff001fefe6 = t1042;
    *(uint8_t*)0x7fff001fefe5 = t1043;
    *(uint8_t*)0x7fff001fefe4 = t1044;
    *(uint8_t*)0x7fff001fefe3 = t1045;
    *(uint8_t*)0x7fff001fefe2 = t1046;
    *(uint8_t*)0x7fff001fefe1 = t1047;
    *(uint64_t*)0x7fff001fefe0 = v9397;

    // 0x1811fb529: mov qword ptr [r13 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v9416;

    // 0x1811fb537: mov qword ptr [r13 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = t1048;
    *(uint8_t*)0x7fff001feff6 = t1049;
    *(uint8_t*)0x7fff001feff5 = t1050;
    *(uint8_t*)0x7fff001feff4 = t1051;
    *(uint8_t*)0x7fff001feff3 = t1052;
    *(uint8_t*)0x7fff001feff2 = t1053;
    *(uint8_t*)0x7fff001feff1 = t1054;
    *(uint64_t*)0x7fff001feff0 = v9429;

    // 0x180403c0a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x180403c0f;

    // 0x180403c17: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x180403c1c;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1055;
    *(uint8_t*)0x7fff001feff6 = t1056;
    *(uint8_t*)0x7fff001feff5 = t1057;
    *(uint8_t*)0x7fff001feff4 = t1058;
    *(uint8_t*)0x7fff001feff3 = t1059;
    *(uint8_t*)0x7fff001feff2 = t1060;
    *(uint8_t*)0x7fff001feff1 = t1061;
    *(uint64_t*)0x7fff001feff0 = v9636;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1062;
    *(uint8_t*)0x7fff001fefee = t1063;
    *(uint8_t*)0x7fff001fefed = t1064;
    *(uint8_t*)0x7fff001fefec = t1065;
    *(uint8_t*)0x7fff001fefeb = t1066;
    *(uint8_t*)0x7fff001fefea = t1067;
    *(uint8_t*)0x7fff001fefe9 = t1068;
    *(uint64_t*)0x7fff001fefe8 = v9640;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1069;
    *(uint8_t*)0x7fff001fefe6 = t1070;
    *(uint8_t*)0x7fff001fefe5 = t1071;
    *(uint8_t*)0x7fff001fefe4 = t1072;
    *(uint8_t*)0x7fff001fefe3 = t1073;
    *(uint8_t*)0x7fff001fefe2 = t1074;
    *(uint8_t*)0x7fff001fefe1 = t1075;
    *(uint64_t*)0x7fff001fefe0 = v9660;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t1076;
    *(uint8_t*)0x7fff001fefde = t1077;
    *(uint8_t*)0x7fff001fefdd = t1078;
    *(uint8_t*)0x7fff001fefdc = t1079;
    *(uint8_t*)0x7fff001fefdb = t1080;
    *(uint8_t*)0x7fff001fefda = t1081;
    *(uint8_t*)0x7fff001fefd9 = t1082;
    *(uint64_t*)0x7fff001fefd8 = v9650;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1083;
    *(uint8_t*)0x7fff001fefd6 = t1084;
    *(uint8_t*)0x7fff001fefd5 = t1085;
    *(uint8_t*)0x7fff001fefd4 = t1086;
    *(uint8_t*)0x7fff001fefd3 = t1087;
    *(uint8_t*)0x7fff001fefd2 = t1088;
    *(uint8_t*)0x7fff001fefd1 = t1089;
    *(uint64_t*)0x7fff001fefd0 = v9656;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1090;
    *(uint8_t*)0x7fff001fefce = t1091;
    *(uint8_t*)0x7fff001fefcd = t1092;
    *(uint8_t*)0x7fff001fefcc = t1093;
    *(uint8_t*)0x7fff001fefcb = t1094;
    *(uint8_t*)0x7fff001fefca = t1095;
    *(uint8_t*)0x7fff001fefc9 = t1096;
    *(uint64_t*)0x7fff001fefc8 = v9614;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1097;
    *(uint8_t*)0x7fff001fefc6 = t1098;
    *(uint8_t*)0x7fff001fefc5 = t1099;
    *(uint8_t*)0x7fff001fefc4 = t1100;
    *(uint8_t*)0x7fff001fefc3 = t1101;
    *(uint8_t*)0x7fff001fefc2 = t1102;
    *(uint8_t*)0x7fff001fefc1 = t1103;
    *(uint64_t*)0x7fff001fefc0 = v9670;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1104;
    *(uint8_t*)0x7fff001fefbe = t1105;
    *(uint8_t*)0x7fff001fefbd = t1106;
    *(uint8_t*)0x7fff001fefbc = t1107;
    *(uint8_t*)0x7fff001fefbb = t1108;
    *(uint8_t*)0x7fff001fefba = t1109;
    *(uint8_t*)0x7fff001fefb9 = t1110;
    *(uint64_t*)0x7fff001fefb8 = v9648;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9802;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v9802;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1111;
    *(uint8_t*)0x7fff001fefb6 = t1112;
    *(uint8_t*)0x7fff001fefb5 = t1113;
    *(uint8_t*)0x7fff001fefb4 = t1114;
    *(uint8_t*)0x7fff001fefb3 = t1115;
    *(uint8_t*)0x7fff001fefb2 = t1116;
    *(uint8_t*)0x7fff001fefb1 = t1117;
    *(uint64_t*)0x7fff001fefb0 = v9796;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9901;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1118;
    *(uint8_t*)0x7fff001fef86 = t1119;
    *(uint8_t*)0x7fff001fef85 = t1120;
    *(uint8_t*)0x7fff001fef84 = t1121;
    *(uint8_t*)0x7fff001fef83 = t1122;
    *(uint8_t*)0x7fff001fef82 = t1123;
    *(uint8_t*)0x7fff001fef81 = t1124;
    *(uint64_t*)0x7fff001fef80 = v9798;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1125;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9920;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1126;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1127;
    *(uint8_t*)0x7fff001fefa6 = t1128;
    *(uint8_t*)0x7fff001fefa5 = t1129;
    *(uint8_t*)0x7fff001fefa4 = t1130;
    *(uint8_t*)0x7fff001fefa3 = t1131;
    *(uint8_t*)0x7fff001fefa2 = t1132;
    *(uint8_t*)0x7fff001fefa1 = t1133;
    *(uint64_t*)0x7fff001fefa0 = v9642;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;
```
