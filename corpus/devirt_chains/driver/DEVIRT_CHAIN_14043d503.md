# Devirtualized pseudocode — chain driver_14043d503

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043d503` |
| seed | `0xc02b327b51481670` |
| insns_emulated | `3235` |
| expected_insns | `982` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 963 |
| raw mem_writes | 5480 |
| stmts after lifting | 2219 |
| constant-only writes before fold | 966 |
| constant-only writes after fold  | 966 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 440 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.89 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256e8
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2990)
    t2 = concat(v1119, v1117, v1115, v1113, v1111, v1109, v1107, v1105)
    t3 = zext<?>(v3185)
    t4 = (v3166 >> 0x20)
    t5 = zext<?>(v3195)
    t6 = (v3188 * v3196)
    t7 = (v3198 << 0x20)
    t8 = (v3209 >> 0x20)
    t9 = (v3211 * v3186)
   t10 = (v3218 << 0x20)
   t11 = (v3186 * v3196)
   t12 = (v3222 + v3229)
   t13 = (v3233 + v3202)
   t14 = zext<?>(v3249)
   t15 = zext<?>(v3254)
   t16 = zext<?>(v3262)
   t17 = zext<?>(v3265)
   t18 = zext<?>(v3273)
   t19 = zext<?>(v3276)
   t20 = zext<?>(v3285)
   t21 = (v3295 >> 0x1e)
   t22 = (v3304 >> 0x1e)
   t23 = zext<?>(v3326)
   t24 = zext<?>(v3329)
   t25 = concat(0x0, (((~(v3346) & ~(v3350)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3354)
   t27 = zext<?>(v3363)
   t28 = zext<?>(v3374)
   t29 = concat(0x0, ((v3391 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3399)
   t31 = (v3408 << 0x1e)
   t32 = (v3286 | v3410)
   t33 = (v2846 >> 0x3c)
   t34 = (v3306 >> 0x3c)
   t35 = concat(extract<63:8>(v3431), (extract<7:0>(v3431) + extract<7:0>(v3424)))
   t36 = concat(extract<63:8>(v3424), (((~(v3448) & ~(v3452)) == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v3355), ((v3461 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((((~(v3346) & ~(v3350)) == 1) ? 0x1 : 0x0) & ((v3461 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((~(v3346) & ~(v3350)) == 1) ? 0x1 : 0x0) & ((v3461 == 1) ? 0x1 : 0x0)) | (((~(v3448) & ~(v3452)) == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v3424), ((v3484 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, (((v3391 == 1) ? 0x1 : 0x0) & ((v3484 == 1) ? 0x1 : 0x0)))
   t42 = concat(0x0, ((((v3391 == 1) ? 0x1 : 0x0) & ((v3484 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3431) + extract<7:0>(v3424))))
   t43 = concat(0x0, (((((v3391 == 1) ? 0x1 : 0x0) & ((v3484 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3431) + extract<7:0>(v3424))) + (((((~(v3346) & ~(v3350)) == 1) ? 0x1 : 0x0) & ((v3461 == 1) ? 0x1 : 0x0)) | (((~(v3448) & ~(v3452)) == 1) ? 0x1 : 0x0))))
   t44 = zext<?>(v3512)
   t45 = (v3513 << 0x3c)
   t46 = (v3417 & v3522)
   t47 = (v3524 - v3531)
   t48 = (v3533 + v3515)
   t49 = (v4259 ^ v4255)
   t50 = (v4261 * v4255)
   t51 = (v4272 >> 0x3c)
   t52 = (v4281 >> 0x20)
   t53 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t54 = (v4299 ^ v4297)
   t55 = (v4303 * v4297)
   t56 = (v4314 >> 0x3c)
   t57 = (v4323 >> 0x20)
   t58 = (v4325 >> (zext<64>(extract<7:0>(v4316)) & 0x3f))
   t59 = (v4290 ^ v4268)
   t60 = (v4339 * v4255)
   t61 = (v4332 ^ v4310)
   t62 = (v4350 * v4297)
   t63 = (v4346 ^ v4357)
   t64 = (v4368 + v4361)
   t65 = (v4380 ^ v4378)
   t66 = (v4382 * v4378)
   t67 = (v4393 >> 0x3c)
   t68 = (v4402 >> 0x20)
   t69 = (v4404 >> (zext<64>(extract<7:0>(v4395)) & 0x3f))
   t70 = (v4411 ^ v4389)
   t71 = (v4418 * v4378)
   t72 = (v4425 ^ v4357)
   t73 = (v4436 ^ v4429)
   t74 = (v4447 ^ v4445)
   t75 = (v4449 * v4445)
   t76 = (v4460 >> 0x3c)
   t77 = (v4469 >> 0x20)
   t78 = (v4471 >> (zext<64>(extract<7:0>(v4462)) & 0x3f))
   t79 = (v4478 ^ v4456)
   t80 = (v4485 * v4445)
   t81 = (v4492 ^ v4357)
   t82 = (v4503 ^ v4496)
   t83 = (v4505 | v4438)
   t84 = concat(0x0, ((v4524 == 1) ? 0x1 : 0x0))
   t85 = (v4530 ^ v4528)
   t86 = (v4532 * v4528)
   t87 = (v4543 >> 0x3c)
   t88 = (v4552 >> 0x20)
   t89 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
   t90 = (v4561 ^ v4539)
   t91 = (v4568 * v4528)
   t92 = (v4575 ^ v4357)
   t93 = concat(0x0, ((v4601 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4605)
   t95 = (v4615 ^ v4613)
   t96 = (v4617 * v4613)
   t97 = (v4628 >> 0x3c)
   t98 = (v4637 >> 0x20)
   t99 = (v4639 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
  t100 = (v4606 * v4370)
  t101 = (v4646 ^ v4624)
  t102 = (v4657 * v4613)
  t103 = (v4670 ^ v4668)
  t104 = (v4672 * v4668)
  t105 = (v4683 >> 0x3c)
  t106 = (v4692 >> 0x20)
  t107 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
  t108 = (v4701 ^ v4679)
  t109 = (v4708 * v4668)
  t110 = (v4715 ^ v4664)
  t111 = (v4726 ^ v4719)
  t112 = (v4737 ^ v4735)
  t113 = (v4739 * v4735)
  t114 = (v4750 >> 0x3c)
  t115 = (v4759 >> 0x20)
  t116 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
  t117 = (v4768 ^ v4746)
  t118 = (v4775 * v4735)
  t119 = (v4782 ^ v4664)
  t120 = (v4793 ^ v4786)
  t121 = (v4837 - v4653)
  t122 = (v4839 + 0x8bab3)
  t123 = (v4802 | v4728)
  t124 = concat(extract<63:8>(v4728), ((v4864 == 1) ? 0x1 : 0x0))
  t125 = (v4881 ^ v4879)
  t126 = (v4883 * v4879)
  t127 = (v4894 >> 0x3c)
  t128 = (v4903 >> 0x20)
  t129 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
  t130 = (v4912 ^ v4890)
  t131 = (v4919 * v4879)
  t132 = concat(0x0, (0x1 & ((v4864 == 1) ? 0x1 : 0x0)))
  t133 = (v4926 ^ v4664)
  t134 = (v4944 ^ v4937)
  t135 = concat(0x0, ((v4958 == 1) ? 0x1 : 0x0))
  t136 = (v3017 ^ v4975)
  t137 = (v4977 * v4975)
  t138 = (v4988 >> 0x3c)
  t139 = (v4997 >> 0x20)
  t140 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
  t141 = zext<?>(v5014)
  t142 = zext<?>(v5017)
  t143 = (v5006 ^ v4984)
  t144 = (v5036 * v4975)
  t145 = (v5043 ^ v4664)
  t146 = (v5065 + v4653)
  t147 = (v4653 + v4855)
  t148 = (v5094 - v5086)
  t149 = (v5104 * v3019)
  t150 = (v5112 ^ v5110)
  t151 = (v5116 * v5110)
  t152 = (v5127 >> 0x3c)
  t153 = (v5136 >> 0x20)
  t154 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
  t155 = (v5152 + v5096)
  t156 = (v5145 ^ v5123)
  t157 = (v5162 * v5110)
  t158 = (v5175 ^ v5173)
  t159 = (v5177 * v5173)
  t160 = (v5188 >> 0x3c)
  t161 = (v5197 >> 0x20)
  t162 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
  t163 = (v5206 ^ v5184)
  t164 = (v5213 * v5173)
  t165 = (v5220 ^ v5169)
  t166 = (v5231 ^ v5224)
  t167 = (v5242 ^ v5240)
  t168 = (v5244 * v5240)
  t169 = (v5255 >> 0x3c)
  t170 = (v5264 >> 0x20)
  t171 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
  t172 = (v5273 ^ v5251)
  t173 = (v5280 * v5240)
  t174 = (v5287 ^ v5169)
  t175 = (v5298 ^ v5291)
  t176 = (v5307 * v5018)
  t177 = (v5086 + v5309)
  t178 = (v5343 - v5335)
  t179 = (v5300 | v5233)
  t180 = concat(extract<63:8>(v5233), ((v5375 == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v5233), (((v5375 == 1) ? 0x1 : 0x0) & 0x1))
  t182 = (v5401 ^ v5386)
  t183 = (v5403 * v5386)
  t184 = (v5414 >> 0x3c)
  t185 = (v5423 >> 0x20)
  t186 = (v5425 >> (zext<64>(extract<7:0>(v5416)) & 0x3f))
  t187 = (v5432 ^ v5410)
  t188 = (v5439 * v5386)
  t189 = (v5446 ^ v5169)
  t190 = concat(0x0, ((v5472 == 1) ? 0x1 : 0x0))
  t191 = (v5480 ^ v5478)
  t192 = (v5482 * v5478)
  t193 = (v5493 >> 0x3c)
  t194 = (v5502 >> 0x20)
  t195 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
  t196 = zext<?>(v5519)
  t197 = zext<?>(v5522)
  t198 = (v5511 ^ v5489)
  t199 = (v5543 * v5478)
  t200 = (v5550 ^ v5169)
  t201 = (v5572 - v5335)
  t202 = (v5574 - v5366)
  t203 = (v5632 + v5582)
  t204 = (v5634 * v5530)
  t205 = (v5366 + v5642)
  t206 = (v5646 + v5335)
  t207 = (v5667 - v5659)
  t208 = (v6003 - v5335)
  t209 = (v6010 - v5366)
  t210 = (v6018 - v5642)
  t211 = (v6026 - v5846)
  t212 = (v6042 + v6034)
  t213 = (v4855 + v5067)
  t214 = (v6052 + v5309)
  t215 = (v6060 + v5646)
  t216 = (v6068 + v5846)
  t217 = (v6084 + v6076)
  t218 = (v6150 - v6152)
  t219 = (v6154 + v6143)
  t220 = (v6170 + v6162)
  t221 = (v6180 | v4819)
  t222 = (v6182 * v6172)
  t223 = (v6189 + v6152)
  t224 = (v6201 | v5353)
  t225 = -(v6193)
  t226 = (v6212 * v6203)
  t227 = (v6193 + v6220)
  t228 = (v6252 - v6220)
  t229 = (v6283 + v6260)
  t230 = zext<?>(v6319)
  t231 = zext<?>(v6322)
  t232 = zext<?>(v6330)
  t233 = zext<?>(v6341)
  t234 = zext<?>(v6346)
  t235 = zext<?>(v6354)
  t236 = zext<?>(v6363)
  t237 = zext<?>(v6366)
  t238 = zext<?>(v6375)
  t239 = (v6385 >> 0x1e)
  t240 = (v6394 >> 0x1d)
  t241 = zext<?>(v6403)
  t242 = concat(0x0, ((v6420 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, (((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v6445)
  t245 = zext<?>(v6456)
  t246 = zext<?>(v6461)
  t247 = zext<?>(v6470)
  t248 = (v6471 << 0x1e)
  t249 = (v6376 | v6481)
  t250 = zext<?>(v6495)
  t251 = zext<?>(v6503)
  t252 = (v6511 >> 0x3c)
  t253 = (v6317 >> 0x3b)
  t254 = concat(extract<63:8>(v6520), (extract<7:0>(v6520) & 0x8))
  t255 = concat(0x8ea1b, ((v6536 == 1) ? 0x1 : 0x0))
  t256 = concat(extract<63:8>(v6446), ((v6549 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, (((v6420 == 1) ? 0x1 : 0x0) & ((v6549 == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, ((((v6420 == 1) ? 0x1 : 0x0) & ((v6549 == 1) ? 0x1 : 0x0)) | ((v6536 == 1) ? 0x1 : 0x0)))
  t259 = concat(extract<63:8>(v6496), (((~(v6569) & ~(v6573)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v6577)
  t261 = zext<?>(v6586)
  t262 = concat(0x8ea1b, ((v6600 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, ((((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0) & ((v6600 == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, (((((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0) & ((v6600 == 1) ? 0x1 : 0x0)) | (((~(v6569) & ~(v6573)) == 1) ? 0x1 : 0x0)))
  t265 = concat(0x0, ((((((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0) & ((v6600 == 1) ? 0x1 : 0x0)) | (((~(v6569) & ~(v6573)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6520) & 0x8)))
  t266 = concat(0x0, (((((v6420 == 1) ? 0x1 : 0x0) & ((v6549 == 1) ? 0x1 : 0x0)) | ((v6536 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6513)))
  t267 = concat(0x0, ((((((v6420 == 1) ? 0x1 : 0x0) & ((v6549 == 1) ? 0x1 : 0x0)) | ((v6536 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6513)) - ((((((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0) & ((v6600 == 1) ? 0x1 : 0x0)) | (((~(v6569) & ~(v6573)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6520) & 0x8))))
  t268 = concat(0x0, (((((((v6420 == 1) ? 0x1 : 0x0) & ((v6549 == 1) ? 0x1 : 0x0)) | ((v6536 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6513)) - ((((((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0) & ((v6600 == 1) ? 0x1 : 0x0)) | (((~(v6569) & ~(v6573)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6520) & 0x8))) + 0xc))
  t269 = zext<?>(v6650)
  t270 = (v6651 << 0x3c)
  t271 = (v6488 & v6660)
  t272 = (v6662 - v6669)
  t273 = (v6671 + v6653)
  t274 = (v6679 * v6224)
  t275 = (v6702 - v6669)
  t276 = (v6704 - v6698)
  t277 = (v6720 + v6698)
  t278 = (v6724 + v6669)
  t279 = (v6753 - v6760)
  t280 = (v6770 + v6762)
  t281 = (v6772 * v6224)
  t282 = (v6780 + v6760)
  t283 = zext<?>(v6798)
  t284 = zext<?>(v6806)
  t285 = zext<?>(v6819)
  t286 = zext<?>(v6824)
  t287 = zext<?>(v6832)
  t288 = (v6847 >> 0x1e)
  t289 = zext<?>(v6856)
  t290 = zext<?>(v6859)
  t291 = zext<?>(v6876)
  t292 = zext<?>(v6879)
  t293 = concat(0x0, (((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v6948)
  t295 = zext<?>(v6964)
  t296 = zext<?>(v6973)
  t297 = (v6965 << 0x1e)
  t298 = (v6796 >> 0x3c)
  t299 = concat(0x0, extract<7:0>(v7002))
  t300 = concat(extract<63:8>(v6860), 0x1)
  t301 = concat(extract<63:8>(v6949), (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7069)
  t303 = zext<?>(v7078)
  t304 = concat(0x2db71d55fc3a96, ((v7092 == 1) ? 0x1 : 0x0))
  t305 = concat(0x0, ((((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0) & ((v7092 == 1) ? 0x1 : 0x0)))
  t306 = concat(0x0, (((((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0) & ((v7092 == 1) ? 0x1 : 0x0)) | (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0)))
  t307 = concat(0x0, ((((((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0) & ((v7092 == 1) ? 0x1 : 0x0)) | (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7002)))
  t308 = concat(0x0, (extract<7:0>(v7002) - ((((((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0) & ((v7092 == 1) ? 0x1 : 0x0)) | (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7002))))
  t309 = (v6988 & v7142)
  t310 = zext<?>(v7152)
  t311 = (v7153 << 0x3c)
  t312 = (v7144 - v6784)
  t313 = (v7162 + v7155)
  t314 = (v7180 + v6784)
  t315 = concat(extract<63:8>(v7155), 0xc6)
  t316 = (v7214 | v4859)
  t317 = concat(extract<63:8>(v7251), ((v7221 == 0) ? 0x1 : 0x0))
  t318 = concat(0x0, (0xc6 & ((v7221 == 0) ? 0x1 : 0x0)))
  t319 = zext<?>(v7292)
  t320 = (v7293 | v7295)
  t321 = (v7308 * v7297)
  t322 = (v7320 - v7306)
  t323 = (v7322 - v7316)
  t324 = (v7338 + v7316)
  t325 = (v7342 + v7306)
  t326 = -(v7369)
  t327 = (v7381 + v7369)
  t328 = (v7406 - v7404)
  t329 = (v7418 * v7408)
  t330 = (v7425 + v7404)
  t331 = (v7437 - v7429)
  t332 = (v7439 * v7295)
  t333 = -(v7429)
  t334 = (v7429 + v7447)
  t335 = (v7453 - v7447)
  t336 = (v7477 + v7461)
  t337 = (v7521 + v5047)
  t338 = (v7511 + v5554)
  t339 = (v7529 * v7416)
  t340 = (v7537 - v7545)
  t341 = (v7559 + v7557)
  t342 = (v7545 + v7502)
  t343 = (v7577 + v7569)
  t344 = (v7561 * v7587)
  t345 = (v7579 + v7589)
  t346 = (v7616 + v5067)
  t347 = (v7659 * v7416)
  t348 = (v7653 - v7667)
  t349 = (v7679 + v7671)
  t350 = (v7671 - v7689)
  t351 = (v7701 + v7693)
  t352 = (v7703 * v7587)
  t353 = (v7693 - v7711)
  t354 = (v7723 + v7715)
  t355 = (v7715 - v7733)
  t356 = (v7747 + v7745)
  t357 = (v7761 + v7667)
  t358 = (v7769 + v7689)
  t359 = (v7777 + v7711)
  t360 = (v7785 + v7733)
  t361 = (v7809 + v7801)
  t362 = (v7811 + v7225)
  t363 = (v7993 * v7991)
  t364 = (v7999 >> 0x20)
  t365 = (v8008 >> 0x3c)
  t366 = (v8001 >> (zext<64>(extract<7:0>(v8010)) & 0x3f))
  t367 = (v8017 ^ v7995)
  t368 = (v8026 * v7991)
  t369 = (v8033 ^ v7987)
  t370 = (v7989 << 0x30)
  t371 = (v8044 | v7883)
  t372 = (v8058 * v8037)
  t373 = -(v8060)
  t374 = (v8076 * v8037)
  t375 = (v8082 ^ v7987)
  t376 = (v8084 ^ v8078)
  t377 = (v8098 * v8037)
  t378 = (v8104 - v8100)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2050)
  t387 = extract<55:48>(v2050)
  t388 = extract<47:40>(v2050)
  t389 = extract<39:32>(v2050)
  t390 = extract<31:24>(v2050)
  t391 = extract<23:16>(v2050)
  t392 = extract<15:8>(v2050)
  t393 = extract<63:56>(v2054)
  t394 = extract<55:48>(v2054)
  t395 = extract<47:40>(v2054)
  t396 = extract<39:32>(v2054)
  t397 = extract<31:24>(v2054)
  t398 = extract<23:16>(v2054)
  t399 = extract<15:8>(v2054)
  t400 = extract<63:56>(v2058)
  t401 = extract<55:48>(v2058)
  t402 = extract<47:40>(v2058)
  t403 = extract<39:32>(v2058)
  t404 = extract<31:24>(v2058)
  t405 = extract<23:16>(v2058)
  t406 = extract<15:8>(v2058)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2051)
  t415 = extract<55:48>(v2051)
  t416 = extract<47:40>(v2051)
  t417 = extract<39:32>(v2051)
  t418 = extract<31:24>(v2051)
  t419 = extract<23:16>(v2051)
  t420 = extract<15:8>(v2051)
  t421 = extract<63:56>(v2053)
  t422 = extract<55:48>(v2053)
  t423 = extract<47:40>(v2053)
  t424 = extract<39:32>(v2053)
  t425 = extract<31:24>(v2053)
  t426 = extract<23:16>(v2053)
  t427 = extract<15:8>(v2053)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<63:56>(v2403)
  t443 = extract<55:48>(v2403)
  t444 = extract<47:40>(v2403)
  t445 = extract<39:32>(v2403)
  t446 = extract<31:24>(v2403)
  t447 = extract<23:16>(v2403)
  t448 = extract<15:8>(v2403)
  t449 = extract<63:56>(v2059)
  t450 = extract<55:48>(v2059)
  t451 = extract<47:40>(v2059)
  t452 = extract<39:32>(v2059)
  t453 = extract<31:24>(v2059)
  t454 = extract<23:16>(v2059)
  t455 = extract<15:8>(v2059)
  t456 = extract<63:56>(v2049)
  t457 = extract<55:48>(v2049)
  t458 = extract<47:40>(v2049)
  t459 = extract<39:32>(v2049)
  t460 = extract<31:24>(v2049)
  t461 = extract<23:16>(v2049)
  t462 = extract<15:8>(v2049)
  t463 = extract<63:56>(v2805)
  t464 = extract<55:48>(v2805)
  t465 = extract<47:40>(v2805)
  t466 = extract<39:32>(v2805)
  t467 = extract<31:24>(v2805)
  t468 = extract<23:16>(v2805)
  t469 = extract<15:8>(v2805)
  t470 = extract<63:56>(v2818)
  t471 = extract<55:48>(v2818)
  t472 = extract<47:40>(v2818)
  t473 = extract<39:32>(v2818)
  t474 = extract<31:24>(v2818)
  t475 = extract<23:16>(v2818)
  t476 = extract<15:8>(v2818)
  t477 = extract<63:56>(v2833)
  t478 = extract<55:48>(v2833)
  t479 = extract<47:40>(v2833)
  t480 = extract<39:32>(v2833)
  t481 = extract<31:24>(v2833)
  t482 = extract<23:16>(v2833)
  t483 = extract<15:8>(v2833)
  t484 = extract<63:56>(v2938)
  t485 = extract<55:48>(v2938)
  t486 = extract<47:40>(v2938)
  t487 = extract<39:32>(v2938)
  t488 = extract<31:24>(v2938)
  t489 = extract<23:16>(v2938)
  t490 = extract<15:8>(v2938)
  t491 = extract<63:56>(v2964)
  t492 = extract<55:48>(v2964)
  t493 = extract<47:40>(v2964)
  t494 = extract<39:32>(v2964)
  t495 = extract<31:24>(v2964)
  t496 = extract<23:16>(v2964)
  t497 = extract<15:8>(v2964)
  t498 = extract<63:56>(v2977)
  t499 = extract<55:48>(v2977)
  t500 = extract<47:40>(v2977)
  t501 = extract<39:32>(v2977)
  t502 = extract<31:24>(v2977)
  t503 = extract<23:16>(v2977)
  t504 = extract<15:8>(v2977)
  t505 = extract<31:0>(v2057)
  t506 = extract<63:56>(v2991)
  t507 = extract<55:48>(v2991)
  t508 = extract<47:40>(v2991)
  t509 = extract<39:32>(v2991)
  t510 = extract<63:56>(v3004)
  t511 = extract<55:48>(v3004)
  t512 = extract<47:40>(v3004)
  t513 = extract<39:32>(v3004)
  t514 = extract<31:24>(v3004)
  t515 = extract<23:16>(v3004)
  t516 = extract<15:8>(v3004)
  t517 = extract<63:56>(v3019)
  t518 = extract<55:48>(v3019)
  t519 = extract<47:40>(v3019)
  t520 = extract<39:32>(v3019)
  t521 = extract<31:24>(v3019)
  t522 = extract<23:16>(v3019)
  t523 = extract<15:8>(v3019)
  t524 = extract<31:0>(v3166)
  t525 = extract<31:0>(v3017)
  t526 = extract<31:0>(v3241)
  t527 = (v3249 & 0x3fffffff)
  t528 = extract<31:0>((v2846 + v3241))
  t529 = (v3262 & 0x3fffffff)
  t530 = extract<31:0>((v3241 + v2846))
  t531 = (v3273 + 0x8)
  t532 = (v3276 & 0x3fffffff)
  t533 = extract<63:56>(v3241)
  t534 = extract<55:48>(v3241)
  t535 = extract<47:40>(v3241)
  t536 = extract<39:32>(v3241)
  t537 = extract<31:24>(v3241)
  t538 = extract<23:16>(v3241)
  t539 = extract<15:8>(v3241)
  t540 = extract<31:0>(v3319)
  t541 = (v3326 & 0x3fffffff)
  t542 = (v3254 - v3265)
  t543 = (extract<31:0>(v3297) + extract<31:0>(v3352))
  t544 = (extract<31:0>(v3319) + v3354)
  t545 = (v3363 & 0x3fffffff)
  t546 = (v3285 - 0x8)
  t547 = (v3363 + extract<31:0>(v3397))
  t548 = (v3329 - v3374)
  t549 = (v3354 & 0x3fffffff)
  t550 = (v3399 & 0x3fffffff)
  t551 = (((((v3391 == 1) ? 0x1 : 0x0) & ((v3484 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3431) + extract<7:0>(v3424))) + (((((~(v3346) & ~(v3350)) == 1) ? 0x1 : 0x0) & ((v3461 == 1) ? 0x1 : 0x0)) | (((~(v3448) & ~(v3452)) == 1) ? 0x1 : 0x0)))
  t552 = zext<?>(v3511)
  t553 = (v4579 - v4586)
  t554 = (extract<31:0>(v4603) & extract<31:0>(v4526))
  t555 = extract<63:56>(v4859)
  t556 = extract<55:48>(v4859)
  t557 = extract<47:40>(v4859)
  t558 = extract<39:32>(v4859)
  t559 = extract<31:24>(v4859)
  t560 = extract<23:16>(v4859)
  t561 = extract<15:8>(v4859)
  t562 = extract<63:56>(v4953)
  t563 = extract<55:48>(v4953)
  t564 = extract<47:40>(v4953)
  t565 = extract<39:32>(v4953)
  t566 = extract<31:24>(v4953)
  t567 = extract<23:16>(v4953)
  t568 = extract<15:8>(v4953)
  t569 = (0x1 & ((v4864 == 1) ? 0x1 : 0x0))
  t570 = zext<?>(v5013)
  t571 = (extract<31:0>(v4973) & v5014)
  t572 = extract<63:56>(v5018)
  t573 = extract<55:48>(v5018)
  t574 = extract<47:40>(v5018)
  t575 = extract<39:32>(v5018)
  t576 = extract<31:24>(v5017)
  t577 = extract<23:16>(v5017)
  t578 = extract<15:8>(v5017)
  t579 = extract<63:56>(v5047)
  t580 = extract<55:48>(v5047)
  t581 = extract<47:40>(v5047)
  t582 = extract<39:32>(v5047)
  t583 = extract<31:24>(v5047)
  t584 = extract<23:16>(v5047)
  t585 = extract<15:8>(v5047)
  t586 = extract<63:56>(v5067)
  t587 = extract<55:48>(v5067)
  t588 = extract<47:40>(v5067)
  t589 = extract<39:32>(v5067)
  t590 = extract<31:24>(v5067)
  t591 = extract<23:16>(v5067)
  t592 = extract<15:8>(v5067)
  t593 = extract<63:56>(v5309)
  t594 = extract<55:48>(v5309)
  t595 = extract<47:40>(v5309)
  t596 = extract<39:32>(v5309)
  t597 = extract<31:24>(v5309)
  t598 = extract<23:16>(v5309)
  t599 = extract<15:8>(v5309)
  t600 = extract<63:56>(v5114)
  t601 = extract<55:48>(v5114)
  t602 = extract<47:40>(v5114)
  t603 = extract<39:32>(v5114)
  t604 = extract<31:24>(v5114)
  t605 = extract<23:16>(v5114)
  t606 = extract<15:8>(v5114)
  t607 = (v5450 - v5457)
  t608 = (((v5375 == 1) ? 0x1 : 0x0) & 0x1)
  t609 = zext<?>(v5518)
  t610 = (extract<31:0>(v5476) & v5519)
  t611 = extract<63:56>(v5523)
  t612 = extract<55:48>(v5523)
  t613 = extract<47:40>(v5523)
  t614 = extract<39:32>(v5523)
  t615 = extract<31:24>(v5522)
  t616 = extract<23:16>(v5522)
  t617 = extract<15:8>(v5522)
  t618 = extract<63:56>(v5554)
  t619 = extract<55:48>(v5554)
  t620 = extract<47:40>(v5554)
  t621 = extract<39:32>(v5554)
  t622 = extract<31:24>(v5554)
  t623 = extract<23:16>(v5554)
  t624 = extract<15:8>(v5554)
  t625 = extract<63:56>(v5646)
  t626 = extract<55:48>(v5646)
  t627 = extract<47:40>(v5646)
  t628 = extract<39:32>(v5646)
  t629 = extract<31:24>(v5646)
  t630 = extract<23:16>(v5646)
  t631 = extract<15:8>(v5646)
  t632 = extract<63:56>(v6111)
  t633 = extract<55:48>(v6111)
  t634 = extract<47:40>(v6111)
  t635 = extract<39:32>(v6111)
  t636 = extract<31:24>(v6111)
  t637 = extract<23:16>(v6111)
  t638 = extract<15:8>(v6111)
  t639 = extract<63:56>(v6298)
  t640 = extract<55:48>(v6298)
  t641 = extract<47:40>(v6298)
  t642 = extract<39:32>(v6298)
  t643 = extract<31:24>(v6298)
  t644 = extract<23:16>(v6298)
  t645 = extract<15:8>(v6298)
  t646 = extract<31:0>(v6317)
  t647 = (v6319 & 0x168d9d19)
  t648 = (v6322 + v6322)
  t649 = extract<31:0>((v6317 + v6339))
  t650 = (v6341 & 0x3fffffff)
  t651 = -(v6330)
  t652 = extract<31:0>((v6317 + v6355))
  t653 = (v6363 + 0x368d9d19)
  t654 = (v6366 & 0x3fffffff)
  t655 = (extract<31:0>(v6396) & 0x11d43797)
  t656 = (v6346 - 0x368d9d19)
  t657 = (v6375 - v6346)
  t658 = (extract<31:0>(v6387) + extract<31:0>(v6426))
  t659 = extract<31:0>((v6446 + v6454))
  t660 = (v6456 - v6403)
  t661 = (v6461 - extract<31:0>(v6443))
  t662 = (v6456 & 0x3fffffff)
  t663 = (v6470 & 0x3fffffff)
  t664 = (v6495 - 0x8ea1bcb)
  t665 = (v6445 & 0x3fffffff)
  t666 = (v6503 - v6495)
  t667 = (v6403 + extract<31:0>(v6443))
  t668 = -(v6577)
  t669 = (v6586 & 0x3fffffff)
  t670 = (((((((v6420 == 1) ? 0x1 : 0x0) & ((v6549 == 1) ? 0x1 : 0x0)) | ((v6536 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6513)) - ((((((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0) & ((v6600 == 1) ? 0x1 : 0x0)) | (((~(v6569) & ~(v6573)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6520) & 0x8))) + 0xc)
  t671 = zext<?>(v6649)
  t672 = extract<63:56>(v6224)
  t673 = extract<55:48>(v6224)
  t674 = extract<47:40>(v6224)
  t675 = extract<39:32>(v6224)
  t676 = extract<31:24>(v6224)
  t677 = extract<23:16>(v6224)
  t678 = extract<15:8>(v6224)
  t679 = extract<63:56>(v6732)
  t680 = extract<55:48>(v6732)
  t681 = extract<47:40>(v6732)
  t682 = extract<39:32>(v6732)
  t683 = extract<31:24>(v6732)
  t684 = extract<23:16>(v6732)
  t685 = extract<15:8>(v6732)
  t686 = extract<31:0>(v6796)
  t687 = (v6819 & 0x3fffffff)
  t688 = (v6806 & 0x3fffffff)
  t689 = extract<31:0>(v6849)
  t690 = (v6856 & 0x3fffffff)
  t691 = -(v6832)
  t692 = (v6876 & 0x3fffffff)
  t693 = -(extract<31:0>(v6919))
  t694 = (0x3fffffff & v6964)
  t695 = (v6973 - v6948)
  t696 = (v6879 + extract<31:0>(v6919))
  t697 = -(v7069)
  t698 = (v7078 & 0x3fffffff)
  t699 = (extract<7:0>(v7002) - ((((((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0) & ((v7092 == 1) ? 0x1 : 0x0)) | (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7002)))
  t700 = zext<?>(v7151)
  t701 = extract<63:56>(v7225)
  t702 = extract<55:48>(v7225)
  t703 = extract<47:40>(v7225)
  t704 = extract<39:32>(v7225)
  t705 = extract<31:24>(v7225)
  t706 = extract<23:16>(v7225)
  t707 = extract<15:8>(v7225)
  t708 = extract<63:56>(v7238)
  t709 = extract<55:48>(v7238)
  t710 = extract<47:40>(v7238)
  t711 = extract<39:32>(v7238)
  t712 = extract<31:24>(v7238)
  t713 = extract<23:16>(v7238)
  t714 = extract<15:8>(v7238)
  t715 = extract<63:56>(v7251)
  t716 = extract<55:48>(v7251)
  t717 = extract<47:40>(v7251)
  t718 = extract<39:32>(v7251)
  t719 = extract<31:24>(v7251)
  t720 = extract<23:16>(v7251)
  t721 = extract<15:8>(v7251)
  t722 = extract<63:56>(v7184)
  t723 = extract<55:48>(v7184)
  t724 = extract<47:40>(v7184)
  t725 = extract<39:32>(v7184)
  t726 = extract<31:24>(v7184)
  t727 = extract<23:16>(v7184)
  t728 = extract<15:8>(v7184)
  t729 = (0xc6 & ((v7221 == 0) ? 0x1 : 0x0))
  t730 = zext<?>(v7291)
  t731 = extract<63:56>(v7350)
  t732 = extract<55:48>(v7350)
  t733 = extract<47:40>(v7350)
  t734 = extract<39:32>(v7350)
  t735 = extract<31:24>(v7350)
  t736 = extract<23:16>(v7350)
  t737 = extract<15:8>(v7350)
  t738 = extract<63:56>(v7385)
  t739 = extract<55:48>(v7385)
  t740 = extract<47:40>(v7385)
  t741 = extract<39:32>(v7385)
  t742 = extract<31:24>(v7385)
  t743 = extract<23:16>(v7385)
  t744 = extract<15:8>(v7385)
  t745 = extract<63:56>(v7481)
  t746 = extract<55:48>(v7481)
  t747 = extract<47:40>(v7481)
  t748 = extract<39:32>(v7481)
  t749 = extract<31:24>(v7481)
  t750 = extract<23:16>(v7481)
  t751 = extract<15:8>(v7481)
  t752 = extract<63:56>(v7593)
  t753 = extract<55:48>(v7593)
  t754 = extract<47:40>(v7593)
  t755 = extract<39:32>(v7593)
  t756 = extract<31:24>(v7593)
  t757 = extract<23:16>(v7593)
  t758 = extract<15:8>(v7593)
  t759 = extract<63:56>(v7624)
  t760 = extract<55:48>(v7624)
  t761 = extract<47:40>(v7624)
  t762 = extract<39:32>(v7624)
  t763 = extract<31:24>(v7624)
  t764 = extract<23:16>(v7624)
  t765 = extract<15:8>(v7624)
  t766 = extract<63:56>(v7865)
  t767 = extract<55:48>(v7865)
  t768 = extract<47:40>(v7865)
  t769 = extract<39:32>(v7865)
  t770 = extract<31:24>(v7865)
  t771 = extract<23:16>(v7865)
  t772 = extract<15:8>(v7865)
  t773 = extract<63:56>(v7873)
  t774 = extract<55:48>(v7873)
  t775 = extract<47:40>(v7873)
  t776 = extract<39:32>(v7873)
  t777 = extract<31:24>(v7873)
  t778 = extract<23:16>(v7873)
  t779 = extract<15:8>(v7873)
  t780 = extract<63:56>(v7905)
  t781 = extract<55:48>(v7905)
  t782 = extract<47:40>(v7905)
  t783 = extract<39:32>(v7905)
  t784 = extract<31:24>(v7905)
  t785 = extract<23:16>(v7905)
  t786 = extract<15:8>(v7905)
  t787 = extract<63:56>(v7903)
  t788 = extract<55:48>(v7903)
  t789 = extract<47:40>(v7903)
  t790 = extract<39:32>(v7903)
  t791 = extract<31:24>(v7903)
  t792 = extract<23:16>(v7903)
  t793 = extract<15:8>(v7903)
  t794 = extract<7:0>(v8051)
  t795 = (0x2 * extract<7:0>(v8051))
  t796 = (0x3 * extract<7:0>(v8051))
  t797 = (0x4 * extract<7:0>(v8051))
  t798 = (0x5 * extract<7:0>(v8051))
  t799 = (0x6 * extract<7:0>(v8051))
  t800 = (0x7 * extract<7:0>(v8051))
  t801 = (0x8 * extract<7:0>(v8051))
  t802 = (0x9 * extract<7:0>(v8051))
  t803 = (0xa * extract<7:0>(v8051))
  t804 = (0xb * extract<7:0>(v8051))
  t805 = (0xc * extract<7:0>(v8051))
  t806 = (0xd * extract<7:0>(v8051))
  t807 = (0xe * extract<7:0>(v8051))
  t808 = (0xf * extract<7:0>(v8051))
  t809 = (0x10 * extract<7:0>(v8051))
  t810 = (0x11 * extract<7:0>(v8051))
  t811 = (0x12 * extract<7:0>(v8051))
  t812 = (0x13 * extract<7:0>(v8051))
  t813 = (0x14 * extract<7:0>(v8051))
  t814 = (0x15 * extract<7:0>(v8051))
  t815 = (0x16 * extract<7:0>(v8051))
  t816 = (0x17 * extract<7:0>(v8051))
  t817 = (0x18 * extract<7:0>(v8051))
  t818 = (0x19 * extract<7:0>(v8051))
  t819 = (0x1a * extract<7:0>(v8051))
  t820 = (0x1b * extract<7:0>(v8051))
  t821 = (0x1c * extract<7:0>(v8051))
  t822 = (0x1d * extract<7:0>(v8051))
  t823 = (0x1e * extract<7:0>(v8051))
  t824 = (0x1f * extract<7:0>(v8051))
  t825 = (0x20 * extract<7:0>(v8051))
  t826 = (0x21 * extract<7:0>(v8051))
  t827 = (0x22 * extract<7:0>(v8051))
  t828 = (0x23 * extract<7:0>(v8051))
  t829 = (0x24 * extract<7:0>(v8051))
  t830 = (0x25 * extract<7:0>(v8051))
  t831 = (0x26 * extract<7:0>(v8051))
  t832 = (0x27 * extract<7:0>(v8051))
  t833 = (0x28 * extract<7:0>(v8051))
  t834 = (0x29 * extract<7:0>(v8051))
  t835 = (0x2a * extract<7:0>(v8051))
  t836 = (0x2b * extract<7:0>(v8051))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411a89aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e81729: mov rbp, rsp
    rbp = v2770;

    // 0x140e81733: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e8173e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e81747: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e81755: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140e81761: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e81769: mov r8, r12
    r8 = v2673;

    // 0x140e81773: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140e8178f: mov r9, qword ptr [r8 + 0xa8]
    r9 = v2315;

    // 0x140e817bd: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x140e817c8: imul rdi, r15
    rdi = v2913;

    // 0x140e817cc: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x140e817da: mov r10, qword ptr [r8 + 0xf0]
    r10 = v2406;

    // 0x140e817e5: mov rsi, qword ptr [r8 + 0xf8]
    rsi = v2053;

    // 0x140e817f3: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x140e81801: mov esi, dword ptr [r8 + 0x120]
    rsi = t1;

    // 0x140e8180f: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x140e8181a: mov r13, qword ptr [r8 + 0x158]
    r13 = v2059;

    // 0x140e81821: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x140e8183d: mov rdi, rcx
    rdi = v2831;

    // 0x140e8184e: mov r8, rdi
    r8 = v3073;

    // 0x140e81882: add rsi, rcx
    rsi = v3146;

    // 0x140e81885: imul rsi, r15
    rsi = v3154;

    // 0x140e81889: mov rsi, qword ptr [rsi + r11]
    rsi = t2;

    // 0x140e81896: mov edi, esi
    rdi = t3;

    // 0x140e81898: shr rsi, cl
    rsi = t4;

    // 0x140e8189b: mov r8d, r13d
    r8 = t5;

    // 0x140e8189e: imul rsi, r8
    rsi = t6;

    // 0x140e818a2: shl rsi, cl
    rsi = t7;

    // 0x140e818a5: mov r10, r13
    r10 = v3017;

    // 0x140e818a8: shr r10, cl
    r10 = t8;

    // 0x140e818ab: imul r10, rdi
    r10 = t9;

    // 0x140e818af: shl r10, cl
    r10 = t10;

    // 0x140e818b2: imul rdi, r8
    rdi = t11;

    // 0x140e818b6: add r10, rdi
    r10 = t12;

    // 0x140e818b9: add r10, rsi
    r10 = t13;

    // 0x140e818bc: mov ebx, r10d
    rbx = t14;

    // 0x140e818c4: and ebx, eax
    rbx = t15;

    // 0x140e818c6: lea r11d, [rdx + r10]
    r11 = t16;

    // 0x140e818ca: and r11d, eax
    r11 = t17;

    // 0x140e818cd: lea ecx, [r10 + rdx]
    rcx = t18;

    // 0x140e818d1: add ecx, 8
    rcx = t19;

    // 0x140e818d4: and ecx, eax
    rcx = t20;

    // 0x140e818dc: mov r8, rdx
    r8 = v2846;

    // 0x140e818df: shr r8, 0x1e
    r8 = t21;

    // 0x140e818e3: mov rdi, r10
    rdi = v3241;

    // 0x140e818e6: mov rax, r10
    rax = v3241;

    // 0x140e818f0: shr rdi, 0x1e
    rdi = t22;

    // 0x140e818f4: mov r10d, edi
    r10 = t23;

    // 0x140e818f7: and r10d, r14d
    r10 = t24;

    // 0x140e818ff: seta sil
    rsi = t25;

    // 0x140e81903: add r8d, esi
    r8 = t26;

    // 0x140e81906: add edi, r8d
    rdi = t27;

    // 0x140e81909: mov r11d, edi
    r11 = t27;

    // 0x140e8190c: and r11d, r14d
    r11 = t28;

    // 0x140e81914: setb bl
    rbx = t29;

    // 0x140e81917: add edi, ebx
    rdi = t30;

    // 0x140e81919: mov r14, rdi
    r14 = v3400;

    // 0x140e8191c: shl r14, 0x1e
    r14 = t31;

    // 0x140e81920: or rcx, r14
    rcx = t32;

    // 0x140e81923: shr rdx, 0x3c
    rdx = t33;

    // 0x140e81927: shr rax, 0x3c
    rax = t34;

    // 0x140e8192b: add al, dl
    rax = t35;

    // 0x140e81930: seta dl
    rdx = t36;

    // 0x140e8193a: sete r8b
    r8 = t37;

    // 0x140e8193e: and sil, r8b
    rsi = t38;

    // 0x140e81941: or sil, dl
    rsi = t39;

    // 0x140e8194a: sete dl
    rdx = t40;

    // 0x140e8194d: and bl, dl
    rbx = t41;

    // 0x140e8194f: add bl, al
    rbx = t42;

    // 0x140e81951: add bl, sil
    rbx = t43;

    // 0x140e81954: movzx edx, bl
    rdx = t44;

    // 0x140e81957: shl rdx, 0x3c
    rdx = t45;

    // 0x140e81965: and rcx, rax
    rcx = t46;

    // 0x140e8196f: sub rcx, rax
    rcx = t47;

    // 0x140e81972: add rcx, rdx
    rcx = t48;

    // 0x140e81975: mov r11, qword ptr [rbp - 0x38]
    r11 = v2921;

    // 0x140e81979: mov rsi, r11
    rsi = v3549;

    // 0x140e819b9: imul rcx, r15
    rcx = v3541;

    // 0x140e819bd: imul rdx, r15
    rdx = v3580;

    // 0x140e819c1: imul rsi, r15
    rsi = v3607;

    // 0x140e819c5: mov rbx, r15
    rbx = v2880;

    // 0x140e81a0a: mov r15, rax
    r15 = v3531;

    // 0x140e81a2e: imul r10, r8
    r10 = v3681;

    // 0x140e81a79: imul rdx, r14
    rdx = v3788;

    // 0x140e81a9b: mov r9, rax
    r9 = v3857;

    // 0x140e81a9e: mov r15, qword ptr [rbp - 0x40]
    r15 = v2951;

    // 0x140e81aa2: mov rsi, r15
    rsi = v3867;

    // 0x140e81ab3: mov rax, rsi
    rax = v3871;

    // 0x140e81ab9: mov rcx, rax
    rcx = v3882;

    // 0x140e81aed: imul r9, rbx
    r9 = v3865;

    // 0x140e81af8: add rax, rcx
    rax = v3887;

    // 0x140e81b07: add rcx, rax
    rcx = v3984;

    // 0x140e81b17: add rsi, rsi
    rsi = v3996;

    // 0x140e81b1a: mov rdi, rcx
    rdi = v3986;

    // 0x140e81b1d: sub rcx, rsi
    rcx = v3986;

    // 0x140e81b23: mov r9, rax
    r9 = v3968;

    // 0x140e81b37: mov rsi, rax
    rsi = v3968;

    // 0x140e81b81: mov rax, r11
    rax = v3549;

    // 0x140e81ba1: imul rcx, r14
    rcx = v4177;

    // 0x140e81bb5: imul rsi, rbx
    rsi = v4216;

    // 0x140e81bd0: mov rax, qword ptr [rbp - 0x68]
    rax = v2818;

    // 0x140e81bd4: mov rdi, rax
    rdi = v4257;

    // 0x140e81bd7: xor rdi, rdx
    rdi = t49;

    // 0x140e81bda: imul rdi, rdx
    rdi = t50;

    // 0x140e81bde: mov rcx, rdi
    rcx = v4268;

    // 0x140e81be1: shr rcx, 0x3c
    rcx = t51;

    // 0x140e81be5: mov rsi, rdi
    rsi = v4268;

    // 0x140e81be8: shr rsi, 0x20
    rsi = t52;

    // 0x140e81bec: shr rsi, cl
    rsi = t53;

    // 0x140e81bf9: mov r11, rax
    r11 = v4257;

    // 0x140e81bfc: mov r9, rax
    r9 = v4257;

    // 0x140e81bff: xor r11, r10
    r11 = t54;

    // 0x140e81c02: imul r11, r10
    r11 = t55;

    // 0x140e81c06: mov rcx, r11
    rcx = v4310;

    // 0x140e81c09: shr rcx, 0x3c
    rcx = t56;

    // 0x140e81c0d: mov rax, r11
    rax = v4310;

    // 0x140e81c10: shr rax, 0x20
    rax = t57;

    // 0x140e81c14: shr rax, cl
    rax = t58;

    // 0x140e81c17: xor rsi, rdi
    rsi = t59;

    // 0x140e81c1a: imul rsi, rdx
    rsi = t60;

    // 0x140e81c1e: xor rax, r11
    rax = t61;

    // 0x140e81c21: imul rax, r10
    rax = t62;

    // 0x140e81c25: xor rsi, rax
    rsi = t63;

    // 0x140e81c32: add rdx, rsi
    rdx = t64;

    // 0x140e81c3f: mov rdi, r9
    rdi = v4301;

    // 0x140e81c42: xor rdi, rsi
    rdi = t65;

    // 0x140e81c45: imul rdi, rsi
    rdi = t66;

    // 0x140e81c49: mov rcx, rdi
    rcx = v4389;

    // 0x140e81c4c: shr rcx, 0x3c
    rcx = t67;

    // 0x140e81c50: mov r10, rdi
    r10 = v4389;

    // 0x140e81c53: shr r10, 0x20
    r10 = t68;

    // 0x140e81c57: shr r10, cl
    r10 = t69;

    // 0x140e81c5a: xor r10, rdi
    r10 = t70;

    // 0x140e81c5d: imul r10, rsi
    r10 = t71;

    // 0x140e81c61: xor r10, rax
    r10 = t72;

    // 0x140e81c6e: xor rdi, r10
    rdi = t73;

    // 0x140e81c7b: mov r10, r9
    r10 = v4301;

    // 0x140e81c7e: xor r10, rsi
    r10 = t74;

    // 0x140e81c81: imul r10, rsi
    r10 = t75;

    // 0x140e81c85: mov rcx, r10
    rcx = v4456;

    // 0x140e81c88: shr rcx, 0x3c
    rcx = t76;

    // 0x140e81c8c: mov r11, r10
    r11 = v4456;

    // 0x140e81c8f: shr r11, 0x20
    r11 = t77;

    // 0x140e81c93: shr r11, cl
    r11 = t78;

    // 0x140e81c96: xor r11, r10
    r11 = t79;

    // 0x140e81c99: imul r11, rsi
    r11 = t80;

    // 0x140e81c9d: xor r11, rax
    r11 = t81;

    // 0x140e81caa: xor rcx, r11
    rcx = t82;

    // 0x140e81caf: or rcx, rdi
    rcx = t83;

    // 0x140e81cb2: sete sil
    rsi = t84;

    // 0x140e81cc0: mov r10, r9
    r10 = v4301;

    // 0x140e81cc3: xor r10, rdi
    r10 = t85;

    // 0x140e81cc6: imul r10, rdi
    r10 = t86;

    // 0x140e81cca: mov rcx, r10
    rcx = v4539;

    // 0x140e81ccd: shr rcx, 0x3c
    rcx = t87;

    // 0x140e81cd1: mov r11, r10
    r11 = v4539;

    // 0x140e81cd4: shr r11, 0x20
    r11 = t88;

    // 0x140e81cd8: shr r11, cl
    r11 = t89;

    // 0x140e81cdb: xor r11, r10
    r11 = t90;

    // 0x140e81cde: imul r11, rdi
    r11 = t91;

    // 0x140e81ce2: xor r11, rax
    r11 = t92;

    // 0x140e81cf5: sete r15b
    r15 = t93;

    // 0x140e81cf9: and r15d, esi
    r15 = t94;

    // 0x140e81d06: mov rdi, r13
    rdi = v3017;

    // 0x140e81d09: xor rdi, rsi
    rdi = t95;

    // 0x140e81d0c: imul rdi, rsi
    rdi = t96;

    // 0x140e81d10: mov rcx, rdi
    rcx = v4624;

    // 0x140e81d13: shr rcx, 0x3c
    rcx = t97;

    // 0x140e81d17: mov rax, rdi
    rax = v4624;

    // 0x140e81d1a: shr rax, 0x20
    rax = t98;

    // 0x140e81d1e: shr rax, cl
    rax = t99;

    // 0x140e81d21: imul r15, rdx
    r15 = t100;

    // 0x140e81d25: xor rax, rdi
    rax = t101;

    // 0x140e81d28: imul rax, rsi
    rax = t102;

    // 0x140e81d36: mov rsi, r13
    rsi = v3017;

    // 0x140e81d39: xor rsi, rdx
    rsi = t103;

    // 0x140e81d3c: imul rsi, rdx
    rsi = t104;

    // 0x140e81d40: mov rcx, rsi
    rcx = v4679;

    // 0x140e81d43: shr rcx, 0x3c
    rcx = t105;

    // 0x140e81d47: mov rdi, rsi
    rdi = v4679;

    // 0x140e81d4a: shr rdi, 0x20
    rdi = t106;

    // 0x140e81d4e: shr rdi, cl
    rdi = t107;

    // 0x140e81d51: xor rdi, rsi
    rdi = t108;

    // 0x140e81d54: imul rdi, rdx
    rdi = t109;

    // 0x140e81d58: xor rdi, rax
    rdi = t110;

    // 0x140e81d65: xor rdx, rdi
    rdx = t111;

    // 0x140e81d72: mov rdi, r13
    rdi = v3017;

    // 0x140e81d75: xor rdi, rsi
    rdi = t112;

    // 0x140e81d78: imul rdi, rsi
    rdi = t113;

    // 0x140e81d7c: mov rcx, rdi
    rcx = v4746;

    // 0x140e81d7f: shr rcx, 0x3c
    rcx = t114;

    // 0x140e81d83: mov r10, rdi
    r10 = v4746;

    // 0x140e81d86: shr r10, 0x20
    r10 = t115;

    // 0x140e81d8a: shr r10, cl
    r10 = t116;

    // 0x140e81d8d: xor r10, rdi
    r10 = t117;

    // 0x140e81d90: imul r10, rsi
    r10 = t118;

    // 0x140e81d94: xor r10, rax
    r10 = t119;

    // 0x140e81da1: xor rcx, r10
    rcx = t120;

    // 0x140e81da4: mov r10, rcx
    r10 = v4795;

    // 0x140e81dc4: sub r9, r15
    r9 = t121;

    // 0x140e81dc7: add r9, 0x8bab3
    r9 = t122;

    // 0x140e81dce: imul r9, rsi
    r9 = v4847;

    // 0x140e81dd2: or r10, rdx
    r10 = t123;

    // 0x140e81ddc: sete dl
    rdx = t124;

    // 0x140e81de9: mov r10, r13
    r10 = v3017;

    // 0x140e81dec: xor r10, rsi
    r10 = t125;

    // 0x140e81def: imul r10, rsi
    r10 = t126;

    // 0x140e81df3: mov rcx, r10
    rcx = v4890;

    // 0x140e81df6: shr rcx, 0x3c
    rcx = t127;

    // 0x140e81dfa: mov r11, r10
    r11 = v4890;

    // 0x140e81dfd: shr r11, 0x20
    r11 = t128;

    // 0x140e81e01: shr r11, cl
    r11 = t129;

    // 0x140e81e04: xor r11, r10
    r11 = t130;

    // 0x140e81e07: imul r11, rsi
    r11 = t131;

    // 0x140e81e0b: and r8b, dl
    r8 = t132;

    // 0x140e81e0e: xor r11, rax
    r11 = t133;

    // 0x140e81e1d: xor rdx, r11
    rdx = t134;

    // 0x140e81e27: sete cl
    rcx = t135;

    // 0x140e81e2a: mov rdi, rcx
    rdi = v4971;

    // 0x140e81e37: xor r13, rdx
    r13 = t136;

    // 0x140e81e3a: imul r13, rdx
    r13 = t137;

    // 0x140e81e3e: mov rcx, r13
    rcx = v4984;

    // 0x140e81e41: shr rcx, 0x3c
    rcx = t138;

    // 0x140e81e45: mov rsi, r13
    rsi = v4984;

    // 0x140e81e48: shr rsi, 0x20
    rsi = t139;

    // 0x140e81e4c: shr rsi, cl
    rsi = t140;

    // 0x140e81e4f: movzx ecx, r8b
    rcx = t141;

    // 0x140e81e53: and edi, ecx
    rdi = t142;

    // 0x140e81e59: xor rsi, r13
    rsi = t143;

    // 0x140e81e5c: imul rsi, rdx
    rsi = t144;

    // 0x140e81e60: xor rsi, rax
    rsi = t145;

    // 0x140e81e6a: mov rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x140e81e71: add rax, r15
    rax = t146;

    // 0x140e81e78: add r15, r9
    r15 = t147;

    // 0x140e81e7b: mov rdx, rsi
    rdx = v5047;

    // 0x140e81e7e: sub rdx, r15
    rdx = t148;

    // 0x140e81e8b: imul rax, qword ptr [rbp - 0x88]
    rax = t149;

    // 0x140e81e9d: mov r8, rax
    r8 = v5106;

    // 0x140e81ea0: mov r11, rax
    r11 = v5106;

    // 0x140e81ea3: xor r8, rsi
    r8 = t150;

    // 0x140e81ea6: imul r8, rsi
    r8 = t151;

    // 0x140e81eaa: mov rcx, r8
    rcx = v5123;

    // 0x140e81ead: shr rcx, 0x3c
    rcx = t152;

    // 0x140e81eb1: mov rax, r8
    rax = v5123;

    // 0x140e81eb4: shr rax, 0x20
    rax = t153;

    // 0x140e81eb8: shr rax, cl
    rax = t154;

    // 0x140e81ec5: add rbx, rdx
    rbx = t155;

    // 0x140e81ec8: xor rax, r8
    rax = t156;

    // 0x140e81ecb: imul rax, rsi
    rax = t157;

    // 0x140e81ed9: mov rsi, r11
    rsi = v5114;

    // 0x140e81edc: xor rsi, rdx
    rsi = t158;

    // 0x140e81edf: imul rsi, rdx
    rsi = t159;

    // 0x140e81ee3: mov rcx, rsi
    rcx = v5184;

    // 0x140e81ee6: shr rcx, 0x3c
    rcx = t160;

    // 0x140e81eea: mov r8, rsi
    r8 = v5184;

    // 0x140e81eed: shr r8, 0x20
    r8 = t161;

    // 0x140e81ef1: shr r8, cl
    r8 = t162;

    // 0x140e81ef4: xor r8, rsi
    r8 = t163;

    // 0x140e81ef7: imul r8, rdx
    r8 = t164;

    // 0x140e81efb: xor r8, rax
    r8 = t165;

    // 0x140e81f08: xor rdx, r8
    rdx = t166;

    // 0x140e81f15: mov r8, r11
    r8 = v5114;

    // 0x140e81f18: xor r8, rsi
    r8 = t167;

    // 0x140e81f1b: imul r8, rsi
    r8 = t168;

    // 0x140e81f1f: mov rcx, r8
    rcx = v5251;

    // 0x140e81f22: shr rcx, 0x3c
    rcx = t169;

    // 0x140e81f26: mov r10, r8
    r10 = v5251;

    // 0x140e81f29: shr r10, 0x20
    r10 = t170;

    // 0x140e81f2d: shr r10, cl
    r10 = t171;

    // 0x140e81f30: xor r10, r8
    r10 = t172;

    // 0x140e81f33: imul r10, rsi
    r10 = t173;

    // 0x140e81f37: xor r10, rax
    r10 = t174;

    // 0x140e81f44: xor rcx, r10
    rcx = t175;

    // 0x140e81f47: mov rsi, rbx
    rsi = v5154;

    // 0x140e81f4a: imul rsi, rdi
    rsi = t176;

    // 0x140e81f55: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3759;

    // 0x140e81f5c: add r15, rsi
    r15 = t177;

    // 0x140e81f69: sub r8, r15
    r8 = t178;

    // 0x140e81f73: imul r8, rsi
    r8 = v5345;

    // 0x140e81f77: or rcx, rdx
    rcx = t179;

    // 0x140e81f7a: sete dl
    rdx = t180;

    // 0x140e81f7d: and dl, dil
    rdx = t181;

    // 0x140e81f8a: mov rdi, r11
    rdi = v5114;

    // 0x140e81f94: mov r10, r11
    r10 = v5114;

    // 0x140e81f97: xor r10, rsi
    r10 = t182;

    // 0x140e81f9a: imul r10, rsi
    r10 = t183;

    // 0x140e81f9e: mov rcx, r10
    rcx = v5410;

    // 0x140e81fa1: shr rcx, 0x3c
    rcx = t184;

    // 0x140e81fa5: mov r11, r10
    r11 = v5410;

    // 0x140e81fa8: shr r11, 0x20
    r11 = t185;

    // 0x140e81fac: shr r11, cl
    r11 = t186;

    // 0x140e81faf: xor r11, r10
    r11 = t187;

    // 0x140e81fb2: imul r11, rsi
    r11 = t188;

    // 0x140e81fb6: xor r11, rax
    r11 = t189;

    // 0x140e81fc8: sete sil
    rsi = t190;

    // 0x140e81fcc: mov r11, rsi
    r11 = v5474;

    // 0x140e81fd9: mov r10, rdi
    r10 = v5388;

    // 0x140e81fdc: xor r10, rsi
    r10 = t191;

    // 0x140e81fdf: imul r10, rsi
    r10 = t192;

    // 0x140e81fe3: mov rcx, r10
    rcx = v5489;

    // 0x140e81fe6: shr rcx, 0x3c
    rcx = t193;

    // 0x140e81fea: mov rbx, r10
    rbx = v5489;

    // 0x140e81fed: shr rbx, 0x20
    rbx = t194;

    // 0x140e81ff1: shr rbx, cl
    rbx = t195;

    // 0x140e81ff4: movzx ecx, dl
    rcx = t196;

    // 0x140e81ff7: and r11d, ecx
    r11 = t197;

    // 0x140e81ffa: mov rdi, r11
    rdi = v5523;

    // 0x140e82001: xor rbx, r10
    rbx = t198;

    // 0x140e82004: imul rbx, rsi
    rbx = t199;

    // 0x140e82008: xor rbx, rax
    rbx = t200;

    // 0x140e82012: mov rdx, rbx
    rdx = v5554;

    // 0x140e82015: sub rdx, r15
    rdx = t201;

    // 0x140e82018: sub rdx, r8
    rdx = t202;

    // 0x140e82025: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3704;

    // 0x140e8202c: mov r11, r14
    r11 = v5592;

    // 0x140e8202f: xor r11, r10
    r11 = v5590;

    // 0x140e82036: mov rcx, r11
    rcx = v5603;

    // 0x140e8203d: mov rax, r11
    rax = v5603;

    // 0x140e82051: add r13, rdx
    r13 = t203;

    // 0x140e82054: imul r13, rdi
    r13 = t204;

    // 0x140e82058: lea rcx, [r8 + r13]
    rcx = t205;

    // 0x140e82060: add rcx, r15
    rcx = t206;

    // 0x140e8206d: sub rdi, rcx
    rdi = t207;

    // 0x140e82081: mov r11, r14
    r11 = v5592;

    // 0x140e82084: xor r11, r10
    r11 = v5688;

    // 0x140e8208b: mov rcx, r11
    rcx = v5699;

    // 0x140e82092: mov rdx, r11
    rdx = v5699;

    // 0x140e820b0: mov r11, r14
    r11 = v5592;

    // 0x140e820b3: xor r11, r10
    r11 = v5746;

    // 0x140e820ba: mov rcx, r11
    rcx = v5757;

    // 0x140e820c1: mov rbx, r11
    rbx = v5757;

    // 0x140e820f2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3627;

    // 0x140e82101: imul rdi, r10
    rdi = v5669;

    // 0x140e82115: mov r11, r14
    r11 = v5592;

    // 0x140e82118: xor r11, r10
    r11 = v5859;

    // 0x140e8211f: mov rcx, r11
    rcx = v5870;

    // 0x140e82126: mov rbx, r11
    rbx = v5870;

    // 0x140e8212d: shr rbx, cl
    rbx = v5885;

    // 0x140e8215a: mov r11, r14
    r11 = v5592;

    // 0x140e8215d: xor r11, r10
    r11 = v5943;

    // 0x140e82164: mov rcx, r11
    rcx = v5954;

    // 0x140e8216b: mov rbx, r11
    rbx = v5954;

    // 0x140e82184: sub rbx, r15
    rbx = t208;

    // 0x140e82187: sub rbx, r8
    rbx = t209;

    // 0x140e8218a: sub rbx, r13
    rbx = t210;

    // 0x140e8218d: sub rbx, rdi
    rbx = t211;

    // 0x140e8219a: add rax, rbx
    rax = t212;

    // 0x140e8219d: add r9, qword ptr [rbp - 0x78]
    r9 = t213;

    // 0x140e821a1: add r9, qword ptr [rbp - 0x20]
    r9 = t214;

    // 0x140e821a5: add r9, qword ptr [rbp - 0x18]
    r9 = t215;

    // 0x140e821a9: add r9, rdi
    r9 = t216;

    // 0x140e821b6: add rcx, r9
    rcx = t217;

    // 0x140e821bd: mov r11, rsi
    r11 = v5985;

    // 0x140e821c4: add rcx, rax
    rcx = v6086;

    // 0x140e821dc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2921;

    // 0x140e821e0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x140e821e4: sub rcx, rsi
    rcx = t218;

    // 0x140e821e7: add rcx, rax
    rcx = t219;

    // 0x140e821f4: add rdx, rcx
    rdx = t220;

    // 0x140e821f7: mov rax, qword ptr [rbp - 0x60]
    rax = v5018;

    // 0x140e821fb: or rax, qword ptr [rbp - 0x80]
    rax = t221;

    // 0x140e821ff: imul rax, rdx
    rax = t222;

    // 0x140e82203: add rax, rsi
    rax = t223;

    // 0x140e82206: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5523;

    // 0x140e8220a: or rcx, qword ptr [rbp - 0x70]
    rcx = t224;

    // 0x140e82211: sub rdx, rax
    rdx = t225;

    // 0x140e82214: imul rdx, rcx
    rdx = t226;

    // 0x140e82218: mov r15, rcx
    r15 = v6203;

    // 0x140e82224: mov rsi, r14
    rsi = v5592;

    // 0x140e8222a: sub rsi, rax
    rsi = t225;

    // 0x140e8222d: add rax, rdx
    rax = t227;

    // 0x140e82230: sub rsi, rdx
    rsi = t228;

    // 0x140e82233: or r11, qword ptr [rbp - 0x58]
    r11 = v5833;

    // 0x140e82237: imul rsi, r11
    rsi = v6268;

    // 0x140e82242: add rsi, rax
    rsi = t229;

    // 0x140e82249: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2833;

    // 0x140e82250: mov eax, r10d
    rax = t230;

    // 0x140e82253: and eax, 0x168d9d19
    rax = t231;

    // 0x140e82258: add eax, eax
    rax = t232;

    // 0x140e8225f: lea edx, [r10 + rcx]
    rdx = t233;

    // 0x140e82268: and edx, edi
    rdx = t234;

    // 0x140e8226a: neg eax
    rax = t235;

    // 0x140e8226c: lea esi, [r10 + rax]
    rsi = t236;

    // 0x140e82270: add esi, 0x368d9d19
    rsi = t237;

    // 0x140e82276: and esi, edi
    rsi = t238;

    // 0x140e8227d: mov r9, r10
    r9 = v6317;

    // 0x140e82280: shr r9, 0x1e
    r9 = t239;

    // 0x140e82284: mov r12, r10
    r12 = v6317;

    // 0x140e82287: shr r12, 0x1d
    r12 = t240;

    // 0x140e8228b: and r12d, 0x11d43797
    r12 = t241;

    // 0x140e82296: setb dil
    rdi = t242;

    // 0x140e8229f: seta r8b
    r8 = t243;

    // 0x140e822a3: add r9d, edi
    r9 = t244;

    // 0x140e822ab: lea ecx, [r9 + rdx]
    rcx = t245;

    // 0x140e822af: mov eax, ecx
    rax = t245;

    // 0x140e822b1: sub ecx, r12d
    rcx = t246;

    // 0x140e822b4: sub ecx, r8d
    rcx = t247;

    // 0x140e822b7: mov r13d, ecx
    r13 = t247;

    // 0x140e822ba: shl rcx, 0x1e
    rcx = t248;

    // 0x140e822be: or rsi, rcx
    rsi = t249;

    // 0x140e822c1: and eax, ebx
    rax = t250;

    // 0x140e822c3: and r13d, ebx
    r13 = t251;

    // 0x140e822c6: mov rcx, r10
    rcx = v6317;

    // 0x140e822c9: shr rcx, 0x3c
    rcx = t252;

    // 0x140e822cd: shr r10, 0x3b
    r10 = t253;

    // 0x140e822d1: and r10b, 8
    r10 = t254;

    // 0x140e822d7: setb dl
    rdx = t255;

    // 0x140e822e1: sete r9b
    r9 = t256;

    // 0x140e822e5: and dil, r9b
    rdi = t257;

    // 0x140e822e8: or dil, dl
    rdi = t258;

    // 0x140e822ee: seta al
    rax = t259;

    // 0x140e822f1: add r12d, r8d
    r12 = t260;

    // 0x140e822f4: neg r12d
    r12 = t261;

    // 0x140e822fe: sete dl
    rdx = t262;

    // 0x140e82301: and r8b, dl
    r8 = t263;

    // 0x140e82304: or r8b, al
    r8 = t264;

    // 0x140e82307: or r8b, r10b
    r8 = t265;

    // 0x140e8230a: add dil, cl
    rdi = t266;

    // 0x140e8230d: sub dil, r8b
    rdi = t267;

    // 0x140e82310: add dil, 0xc
    rdi = t268;

    // 0x140e82314: movzx eax, dil
    rax = t269;

    // 0x140e82318: shl rax, 0x3c
    rax = t270;

    // 0x140e82326: and rsi, rcx
    rsi = t271;

    // 0x140e82329: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x140e8232d: sub rsi, rdx
    rsi = t272;

    // 0x140e82330: add rsi, rax
    rsi = t273;

    // 0x140e82337: imul rsi, r15
    rsi = t274;

    // 0x140e8233b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3004;

    // 0x140e8233f: sub rcx, rdx
    rcx = t275;

    // 0x140e82342: sub rcx, rsi
    rcx = t276;

    // 0x140e82345: imul rcx, r11
    rcx = v6712;

    // 0x140e82349: add rcx, rsi
    rcx = t277;

    // 0x140e8234c: add rcx, rdx
    rcx = t278;

    // 0x140e82361: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2938;

    // 0x140e82368: sub rax, rcx
    rax = t279;

    // 0x140e82375: add r10, rax
    r10 = t280;

    // 0x140e82378: imul r10, r15
    r10 = t281;

    // 0x140e8237c: add r10, rcx
    r10 = t282;

    // 0x140e8237f: mov r11, r14
    r11 = v5592;

    // 0x140e82385: mov r14, qword ptr [rbp - 0x120]
    r14 = v2977;

    // 0x140e8238c: or eax, r14d
    rax = t283;

    // 0x140e8238f: lea edi, [r11 + r14]
    rdi = t284;

    // 0x140e82393: mov edx, edi
    rdx = t284;

    // 0x140e82397: mov eax, r14d
    rax = t285;

    // 0x140e8239f: and eax, esi
    rax = t286;

    // 0x140e823a1: and edx, esi
    rdx = t287;

    // 0x140e823a5: mov r8, r14
    r8 = v6796;

    // 0x140e823a8: shr r8, 0x1e
    r8 = t288;

    // 0x140e823ac: mov ebx, r8d
    rbx = t289;

    // 0x140e823af: and ebx, esi
    rbx = t290;

    // 0x140e823b1: mov r9, r11
    r9 = v6792;

    // 0x140e823b8: lea ecx, [r9 + r8]
    rcx = t291;

    // 0x140e823bc: or r8d, r9d
    r8 = t292;

    // 0x140e823cd: seta r13b
    r13 = t293;

    // 0x140e823d1: mov rax, qword ptr [rbp - 0xf0]
    rax = v3828;

    // 0x140e823d8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3953;

    // 0x140e823df: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4236;

    // 0x140e823ea: add ecx, r12d
    rcx = t291;

    // 0x140e823ed: mov eax, ecx
    rax = t291;

    // 0x140e823ef: and eax, esi
    rax = t294;

    // 0x140e823f4: sub ecx, r13d
    rcx = t295;

    // 0x140e823f7: and esi, ecx
    rsi = t296;

    // 0x140e823f9: shl rcx, 0x1e
    rcx = t297;

    // 0x140e823fd: or rdi, rcx
    rdi = v6981;

    // 0x140e82404: shr r14, 0x3c
    r14 = t298;

    // 0x140e8240b: or cl, r14b
    rcx = t299;

    // 0x140e8241d: sete bl
    rbx = t300;

    // 0x140e82428: seta al
    rax = t301;

    // 0x140e8242b: add r8d, r13d
    r8 = t302;

    // 0x140e8242e: neg r8d
    r8 = t303;

    // 0x140e82438: sete dl
    rdx = t304;

    // 0x140e8243b: add r11b, r14b
    r11 = t299;

    // 0x140e8243e: add r11b, r12b
    r11 = t299;

    // 0x140e82441: and r13b, dl
    r13 = t305;

    // 0x140e82444: or r13b, al
    r13 = t306;

    // 0x140e82447: add r13b, cl
    r13 = t307;

    // 0x140e8244a: sub r11b, r13b
    r11 = t308;

    // 0x140e82457: and rdi, rax
    rdi = t309;

    // 0x140e8245a: movzx eax, r11b
    rax = t310;

    // 0x140e8245e: shl rax, 0x3c
    rax = t311;

    // 0x140e82462: sub rdi, r10
    rdi = t312;

    // 0x140e82465: add rdi, rax
    rdi = t313;

    // 0x140e82468: mov r8, qword ptr [rbp - 0x98]
    r8 = v6276;

    // 0x140e8246f: imul rdi, r8
    rdi = v7170;

    // 0x140e82473: add rdi, r10
    rdi = t314;

    // 0x140e82479: mov al, byte ptr [rbp - 1]
    rax = t315;

    // 0x140e8247c: or al, dl
    rax = t315;

    // 0x140e82486: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4953;

    // 0x140e8248d: or rcx, qword ptr [rbp - 0xc0]
    rcx = t316;

    // 0x140e82494: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x140e8249b: mov r11, qword ptr [rbp - 0x20]
    r11 = v6111;

    // 0x140e824a3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6298;

    // 0x140e824ac: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6732;

    // 0x140e824bd: setne cl
    rcx = t317;

    // 0x140e824c0: or cl, dl
    rcx = t317;

    // 0x140e824c2: and al, cl
    rax = t318;

    // 0x140e824c4: movzx eax, al
    rax = t319;

    // 0x140e824c7: mov r9, qword ptr [rbp - 0x18]
    r9 = v6224;

    // 0x140e824cb: or rax, r9
    rax = t320;

    // 0x140e824ce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2951;

    // 0x140e824d2: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4130;

    // 0x140e824dc: imul rcx, rax
    rcx = t321;

    // 0x140e824e0: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3241;

    // 0x140e824e7: sub rdx, rdi
    rdx = t322;

    // 0x140e824ea: sub rdx, rcx
    rdx = t323;

    // 0x140e824ed: imul rdx, r8
    rdx = v7330;

    // 0x140e824f1: add rdx, rcx
    rdx = t324;

    // 0x140e824f4: add rdx, rdi
    rdx = t325;

    // 0x140e824ff: mov rax, qword ptr [rbp - 0x128]
    rax = v2964;

    // 0x140e82506: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3691;

    // 0x140e8250d: sub rcx, rax
    rcx = t326;

    // 0x140e82510: imul rcx, r8
    rcx = v7373;

    // 0x140e82514: add rcx, rax
    rcx = t327;

    // 0x140e8251f: mov rax, qword ptr [rbp - 0x130]
    rax = v2991;

    // 0x140e82526: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3019;

    // 0x140e8252d: sub rcx, rax
    rcx = t328;

    // 0x140e82530: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5018;

    // 0x140e82534: or rsi, rdi
    rsi = v7416;

    // 0x140e82537: imul rsi, rcx
    rsi = t329;

    // 0x140e8253b: add rsi, rax
    rsi = t330;

    // 0x140e8253e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5114;

    // 0x140e82545: sub rcx, rsi
    rcx = t331;

    // 0x140e82548: imul rcx, r9
    rcx = t332;

    // 0x140e8254c: mov rax, qword ptr [rbp - 0x108]
    rax = v3717;

    // 0x140e82553: sub rax, rsi
    rax = t333;

    // 0x140e82556: add rsi, rcx
    rsi = t334;

    // 0x140e82559: sub rax, rcx
    rax = t335;

    // 0x140e8255c: imul rax, r8
    rax = v7469;

    // 0x140e82560: add rax, rsi
    rax = t336;

    // 0x140e82579: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2792;

    // 0x140e82590: add rcx, qword ptr [rbp - 0xc8]
    rcx = t337;

    // 0x140e82597: add rdx, qword ptr [rbp - 0xb0]
    rdx = t338;

    // 0x140e8259e: imul rcx, rdi
    rcx = t339;

    // 0x140e825a2: sub rdx, rcx
    rdx = t340;

    // 0x140e825a5: mov rsi, rdx
    rsi = v7549;

    // 0x140e825b2: add rdx, rsi
    rdx = t341;

    // 0x140e825b5: add rcx, rax
    rcx = t342;

    // 0x140e825c2: add rax, rcx
    rax = t343;

    // 0x140e825c5: mov r10, qword ptr [rbp - 0x10]
    r10 = v5523;

    // 0x140e825c9: imul rdx, r10
    rdx = t344;

    // 0x140e825cd: add rax, rdx
    rax = t345;

    // 0x140e825e2: mov r9, qword ptr [rbp - 0x38]
    r9 = v2921;

    // 0x140e825e9: add rax, qword ptr [rbp - 0x78]
    rax = t346;

    // 0x140e825ff: mov r8, qword ptr [rbp - 0x80]
    r8 = v4819;

    // 0x140e82603: imul rax, r8
    rax = v7643;

    // 0x140e82611: imul r8, rcx
    r8 = v7651;

    // 0x140e82622: imul rcx, rdi
    rcx = t347;

    // 0x140e82626: sub r8, rcx
    r8 = t348;

    // 0x140e82633: add rdx, r8
    rdx = t349;

    // 0x140e82636: imul rdx, qword ptr [rbp - 0x70]
    rdx = v7681;

    // 0x140e8263b: sub r8, rdx
    r8 = t350;

    // 0x140e82648: add rsi, r8
    rsi = t351;

    // 0x140e8264b: imul rsi, r10
    rsi = t352;

    // 0x140e8264f: sub r8, rsi
    r8 = t353;

    // 0x140e8265c: add rdi, r8
    rdi = t354;

    // 0x140e8265f: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7725;

    // 0x140e82664: sub r8, rdi
    r8 = t355;

    // 0x140e82667: mov r10, r8
    r10 = v7737;

    // 0x140e82674: add r8, r10
    r8 = t356;

    // 0x140e8267f: add rax, rcx
    rax = t357;

    // 0x140e82682: add rax, rdx
    rax = t358;

    // 0x140e82685: add rax, rsi
    rax = t359;

    // 0x140e82688: add rax, rdi
    rax = t360;

    // 0x140e8268b: add rax, r8
    rax = v7793;

    // 0x140e82698: add rcx, rax
    rcx = t361;

    // 0x140e8269b: add rcx, r11
    rcx = t362;

    // 0x140e826a5: pop rbp
    rbp = v2057;

    // 0x14042e9f0: mov rsp, r12
    rsp = v7223;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7238;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7251;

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
    r9 = v7184;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7350;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7385;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7481;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7859;

    // 0x14014ff7b: mov rax, rcx
    rax = v7853;

    // 0x14014ff88: mov r10, rsi
    r10 = v7987;

    // 0x14014ff8b: imul r10, r8
    r10 = t363;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7995;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t364;

    // 0x14014ff96: mov rcx, r10
    rcx = v7995;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t365;

    // 0x14014ff9d: shr rbx, cl
    rbx = t366;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7909;

    // 0x14014ffa3: xor rbx, r10
    rbx = t367;

    // 0x14014ffa6: imul rbx, r8
    rbx = t368;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t369;

    // 0x14014ffad: shl rax, 0x30
    rax = t370;

    // 0x14014ffb1: or rax, r9
    rax = t371;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t372;

    // 0x14014ffc9: neg rcx
    rcx = t373;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t374;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t375;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t376;

    // 0x14014fff8: imul rdx, rbx
    rdx = t377;

    // 0x140150003: sub r9, rdx
    r9 = t378;

    // 0x140150006: mov rdx, rax
    rdx = v8051;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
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
    *(uint8_t*)0x7fff001fee77 = t386;
    *(uint8_t*)0x7fff001fee76 = t387;
    *(uint8_t*)0x7fff001fee75 = t388;
    *(uint8_t*)0x7fff001fee74 = t389;
    *(uint8_t*)0x7fff001fee73 = t390;
    *(uint8_t*)0x7fff001fee72 = t391;
    *(uint8_t*)0x7fff001fee71 = t392;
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
    *(uint8_t*)0x7fff001fee97 = t393;
    *(uint8_t*)0x7fff001fee96 = t394;
    *(uint8_t*)0x7fff001fee95 = t395;
    *(uint8_t*)0x7fff001fee94 = t396;
    *(uint8_t*)0x7fff001fee93 = t397;
    *(uint8_t*)0x7fff001fee92 = t398;
    *(uint8_t*)0x7fff001fee91 = t399;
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
    *(uint8_t*)0x7fff001feecf = t400;
    *(uint8_t*)0x7fff001feece = t401;
    *(uint8_t*)0x7fff001feecd = t402;
    *(uint8_t*)0x7fff001feecc = t403;
    *(uint8_t*)0x7fff001feecb = t404;
    *(uint8_t*)0x7fff001feeca = t405;
    *(uint8_t*)0x7fff001feec9 = t406;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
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
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t421;
    *(uint8_t*)0x7fff001fef3e = t422;
    *(uint8_t*)0x7fff001fef3d = t423;
    *(uint8_t*)0x7fff001fef3c = t424;
    *(uint8_t*)0x7fff001fef3b = t425;
    *(uint8_t*)0x7fff001fef3a = t426;
    *(uint8_t*)0x7fff001fef39 = t427;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t428;
    *(uint8_t*)0x7fff001fef46 = t429;
    *(uint8_t*)0x7fff001fef45 = t430;
    *(uint8_t*)0x7fff001fef44 = t431;
    *(uint8_t*)0x7fff001fef43 = t432;
    *(uint8_t*)0x7fff001fef42 = t433;
    *(uint8_t*)0x7fff001fef41 = t434;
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
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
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
    *(uint8_t*)0x7fff001fef97 = t442;
    *(uint8_t*)0x7fff001fef96 = t443;
    *(uint8_t*)0x7fff001fef95 = t444;
    *(uint8_t*)0x7fff001fef94 = t445;
    *(uint8_t*)0x7fff001fef93 = t446;
    *(uint8_t*)0x7fff001fef92 = t447;
    *(uint8_t*)0x7fff001fef91 = t448;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t449;
    *(uint8_t*)0x7fff001fef9e = t450;
    *(uint8_t*)0x7fff001fef9d = t451;
    *(uint8_t*)0x7fff001fef9c = t452;
    *(uint8_t*)0x7fff001fef9b = t453;
    *(uint8_t*)0x7fff001fef9a = t454;
    *(uint8_t*)0x7fff001fef99 = t455;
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
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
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

    // 0x14043d51a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411a89bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411a89cc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e81728: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e81737: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc5;
    *(uint8_t*)0x7fff001feda6 = 0x7f;
    *(uint8_t*)0x7fff001feda5 = 0xd4;
    *(uint8_t*)0x7fff001feda4 = 0x6d;
    *(uint8_t*)0x7fff001feda3 = 0x32;
    *(uint8_t*)0x7fff001feda2 = 0x44;
    *(uint8_t*)0x7fff001feda1 = 0x70;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140e81743: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t463;
    *(uint8_t*)0x7fff001fee06 = t464;
    *(uint8_t*)0x7fff001fee05 = t465;
    *(uint8_t*)0x7fff001fee04 = t466;
    *(uint8_t*)0x7fff001fee03 = t467;
    *(uint8_t*)0x7fff001fee02 = t468;
    *(uint8_t*)0x7fff001fee01 = t469;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140e8174c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x140e8175a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t477;
    *(uint8_t*)0x7fff001fed3e = t478;
    *(uint8_t*)0x7fff001fed3d = t479;
    *(uint8_t*)0x7fff001fed3c = t480;
    *(uint8_t*)0x7fff001fed3b = t481;
    *(uint8_t*)0x7fff001fed3a = t482;
    *(uint8_t*)0x7fff001fed39 = t483;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x140e8176c: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140e81788: cmp r12, rax
    *(bytes<0>*)<sym> = 0x37092755bb7ba38c;

    // 0x140e817c4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v2921;

    // 0x140e817d3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t484;
    *(uint8_t*)0x7fff001fed26 = t485;
    *(uint8_t*)0x7fff001fed25 = t486;
    *(uint8_t*)0x7fff001fed24 = t487;
    *(uint8_t*)0x7fff001fed23 = t488;
    *(uint8_t*)0x7fff001fed22 = t489;
    *(uint8_t*)0x7fff001fed21 = t490;
    *(uint64_t*)0x7fff001fed20 = v2938;

    // 0x140e817e1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2951;

    // 0x140e817ec: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t491;
    *(uint8_t*)0x7fff001fed0e = t492;
    *(uint8_t*)0x7fff001fed0d = t493;
    *(uint8_t*)0x7fff001fed0c = t494;
    *(uint8_t*)0x7fff001fed0b = t495;
    *(uint8_t*)0x7fff001fed0a = t496;
    *(uint8_t*)0x7fff001fed09 = t497;
    *(uint64_t*)0x7fff001fed08 = v2964;

    // 0x140e817fa: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t498;
    *(uint8_t*)0x7fff001fed16 = t499;
    *(uint8_t*)0x7fff001fed15 = t500;
    *(uint8_t*)0x7fff001fed14 = t501;
    *(uint8_t*)0x7fff001fed13 = t502;
    *(uint8_t*)0x7fff001fed12 = t503;
    *(uint8_t*)0x7fff001fed11 = t504;
    *(uint64_t*)0x7fff001fed10 = v2977;

    // 0x140e81801: mov esi, dword ptr [r8 + 0x120]
    *(bytes<0>*)<sym> = t505;

    // 0x140e81808: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t506;
    *(uint8_t*)0x7fff001fed06 = t507;
    *(uint8_t*)0x7fff001fed05 = t508;
    *(uint8_t*)0x7fff001fed04 = t509;
    *(uint8_t*)0x7fff001fed03 = t439;
    *(uint8_t*)0x7fff001fed02 = t440;
    *(uint8_t*)0x7fff001fed01 = t441;
    *(uint64_t*)0x7fff001fed00 = v2991;

    // 0x140e81816: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t510;
    *(uint8_t*)0x7fff001fedee = t511;
    *(uint8_t*)0x7fff001feded = t512;
    *(uint8_t*)0x7fff001fedec = t513;
    *(uint8_t*)0x7fff001fedeb = t514;
    *(uint8_t*)0x7fff001fedea = t515;
    *(uint8_t*)0x7fff001fede9 = t516;
    *(uint64_t*)0x7fff001fede8 = v3004;

    // 0x140e81828: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t517;
    *(uint8_t*)0x7fff001fedae = t518;
    *(uint8_t*)0x7fff001fedad = t519;
    *(uint8_t*)0x7fff001fedac = t520;
    *(uint8_t*)0x7fff001fedab = t521;
    *(uint8_t*)0x7fff001fedaa = t522;
    *(uint8_t*)0x7fff001feda9 = t523;
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x140e8182f: mov byte ptr [rdi + r11], r10b
    *(uint8_t*)0x7fff001ff03b = 0x0;

    // 0x140e81846: cmp esi, 0x28
    *(bytes<0>*)<sym> = 0x400;

    // 0x140e8185c: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x140e81896: mov edi, esi
    *(bytes<0>*)<sym> = t524;

    // 0x140e8189b: mov r8d, r13d
    *(bytes<0>*)<sym> = t525;

    // 0x140e818bc: mov ebx, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x140e818c4: and ebx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140e818c6: lea r11d, [rdx + r10]
    *(bytes<0>*)<sym> = t528;

    // 0x140e818ca: and r11d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x140e818cd: lea ecx, [r10 + rdx]
    *(bytes<0>*)<sym> = t530;

    // 0x140e818d1: add ecx, 8
    *(bytes<0>*)<sym> = t531;

    // 0x140e818d4: and ecx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x140e818e9: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t533;
    *(uint8_t*)0x7fff001fed1e = t534;
    *(uint8_t*)0x7fff001fed1d = t535;
    *(uint8_t*)0x7fff001fed1c = t536;
    *(uint8_t*)0x7fff001fed1b = t537;
    *(uint8_t*)0x7fff001fed1a = t538;
    *(uint8_t*)0x7fff001fed19 = t539;
    *(uint64_t*)0x7fff001fed18 = v3241;

    // 0x140e818f4: mov r10d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x140e818f7: and r10d, r14d
    *(bytes<0>*)<sym> = t541;

    // 0x140e818fc: cmp ebx, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x140e81903: add r8d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x140e81906: add edi, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x140e8190c: and r11d, r14d
    *(bytes<0>*)<sym> = t545;

    // 0x140e81911: cmp ecx, 8
    *(bytes<0>*)<sym> = t546;

    // 0x140e81917: add edi, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x140e8192d: cmp r10d, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x140e81933: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t549;

    // 0x140e81944: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t550;

    // 0x140e81954: movzx edx, bl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x140e819d2: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xd2ee41c10cf7a9b7;

    // 0x140e819d5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e819e6: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xd2ee41c10cf7a9b8;

    // 0x140e81a11: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3691;

    // 0x140e81a1c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3704;

    // 0x140e81a27: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3717;

    // 0x140e81a42: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x451ca35e6f763258;

    // 0x140e81a7d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3759;

    // 0x140e81a84: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0xd2;
    *(uint8_t*)0x7fff001fed46 = 0x49;
    *(uint8_t*)0x7fff001fed45 = 0x62;
    *(uint8_t*)0x7fff001fed44 = 0xa9;
    *(uint8_t*)0x7fff001fed43 = 0x3;
    *(uint8_t*)0x7fff001fed42 = 0xe5;
    *(uint8_t*)0x7fff001fed41 = 0x59;
    *(uint64_t*)0x7fff001fed40 = v3828;

    // 0x140e81ae9: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3627;

    // 0x140e81af1: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x2d;
    *(uint8_t*)0x7fff001fed56 = 0xb7;
    *(uint8_t*)0x7fff001fed55 = 0x1d;
    *(uint8_t*)0x7fff001fed54 = 0x55;
    *(uint8_t*)0x7fff001fed53 = 0xfc;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x96;
    *(uint64_t*)0x7fff001fed50 = v3953;

    // 0x140e81b49: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4055;

    // 0x140e81b53: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e81b87: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x95;
    *(uint8_t*)0x7fff001fed4e = 0x37;
    *(uint8_t*)0x7fff001fed4d = 0x66;
    *(uint8_t*)0x7fff001fed4c = 0x91;
    *(uint8_t*)0x7fff001fed4b = 0xa7;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0xd9;
    *(uint64_t*)0x7fff001fed48 = v4130;

    // 0x140e81bbf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4236;

    // 0x140e81cf2: cmp r11, rax
    *(bytes<0>*)<sym> = t553;

    // 0x140e81cf9: and r15d, esi
    *(bytes<0>*)<sym> = t554;

    // 0x140e81dad: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xc6;

    // 0x140e81db6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4819;

    // 0x140e81dd5: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t555;
    *(uint8_t*)0x7fff001fed76 = t556;
    *(uint8_t*)0x7fff001fed75 = t557;
    *(uint8_t*)0x7fff001fed74 = t558;
    *(uint8_t*)0x7fff001fed73 = t559;
    *(uint8_t*)0x7fff001fed72 = t560;
    *(uint8_t*)0x7fff001fed71 = t561;
    *(uint64_t*)0x7fff001fed70 = v4859;

    // 0x140e81e20: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t562;
    *(uint8_t*)0x7fff001fed7e = t563;
    *(uint8_t*)0x7fff001fed7d = t564;
    *(uint8_t*)0x7fff001fed7c = t565;
    *(uint8_t*)0x7fff001fed7b = t566;
    *(uint8_t*)0x7fff001fed7a = t567;
    *(uint8_t*)0x7fff001fed79 = t568;
    *(uint64_t*)0x7fff001fed78 = v4953;

    // 0x140e81e4f: movzx ecx, r8b
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x140e81e53: and edi, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x140e81e55: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t572;
    *(uint8_t*)0x7fff001fedd6 = t573;
    *(uint8_t*)0x7fff001fedd5 = t574;
    *(uint8_t*)0x7fff001fedd4 = t575;
    *(uint8_t*)0x7fff001fedd3 = t576;
    *(uint8_t*)0x7fff001fedd2 = t577;
    *(uint8_t*)0x7fff001fedd1 = t578;
    *(uint64_t*)0x7fff001fedd0 = v5018;

    // 0x140e81e63: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t579;
    *(uint8_t*)0x7fff001fed6e = t580;
    *(uint8_t*)0x7fff001fed6d = t581;
    *(uint8_t*)0x7fff001fed6c = t582;
    *(uint8_t*)0x7fff001fed6b = t583;
    *(uint8_t*)0x7fff001fed6a = t584;
    *(uint8_t*)0x7fff001fed69 = t585;
    *(uint64_t*)0x7fff001fed68 = v5047;

    // 0x140e81e74: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t586;
    *(uint8_t*)0x7fff001fedbe = t587;
    *(uint8_t*)0x7fff001fedbd = t588;
    *(uint8_t*)0x7fff001fedbc = t589;
    *(uint8_t*)0x7fff001fedbb = t590;
    *(uint8_t*)0x7fff001fedba = t591;
    *(uint8_t*)0x7fff001fedb9 = t592;
    *(uint64_t*)0x7fff001fedb8 = v5067;

    // 0x140e81f4e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t593;
    *(uint8_t*)0x7fff001fee16 = t594;
    *(uint8_t*)0x7fff001fee15 = t595;
    *(uint8_t*)0x7fff001fee14 = t596;
    *(uint8_t*)0x7fff001fee13 = t597;
    *(uint8_t*)0x7fff001fee12 = t598;
    *(uint8_t*)0x7fff001fee11 = t599;
    *(uint64_t*)0x7fff001fee10 = v5309;

    // 0x140e81f6f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5353;

    // 0x140e81f8d: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t600;
    *(uint8_t*)0x7fff001fed8e = t601;
    *(uint8_t*)0x7fff001fed8d = t602;
    *(uint8_t*)0x7fff001fed8c = t603;
    *(uint8_t*)0x7fff001fed8b = t604;
    *(uint8_t*)0x7fff001fed8a = t605;
    *(uint8_t*)0x7fff001fed89 = t606;
    *(uint64_t*)0x7fff001fed88 = v5114;

    // 0x140e81fc5: cmp r11, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x140e81ff4: movzx ecx, dl
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x140e81ff7: and r11d, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x140e81ffd: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v5523;

    // 0x140e8200b: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t618;
    *(uint8_t*)0x7fff001fed86 = t619;
    *(uint8_t*)0x7fff001fed85 = t620;
    *(uint8_t*)0x7fff001fed84 = t621;
    *(uint8_t*)0x7fff001fed83 = t622;
    *(uint8_t*)0x7fff001fed82 = t623;
    *(uint8_t*)0x7fff001fed81 = t624;
    *(uint64_t*)0x7fff001fed80 = v5554;

    // 0x140e8205c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t625;
    *(uint8_t*)0x7fff001fee1e = t626;
    *(uint8_t*)0x7fff001fee1d = t627;
    *(uint8_t*)0x7fff001fee1c = t628;
    *(uint8_t*)0x7fff001fee1b = t629;
    *(uint8_t*)0x7fff001fee1a = t630;
    *(uint8_t*)0x7fff001fee19 = t631;
    *(uint64_t*)0x7fff001fee18 = v5646;

    // 0x140e820fd: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5833;

    // 0x140e82149: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6928cf8b7a751630;

    // 0x140e821c0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5985;

    // 0x140e821c7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t632;
    *(uint8_t*)0x7fff001fee16 = t633;
    *(uint8_t*)0x7fff001fee15 = t634;
    *(uint8_t*)0x7fff001fee14 = t635;
    *(uint8_t*)0x7fff001fee13 = t636;
    *(uint8_t*)0x7fff001fee12 = t637;
    *(uint8_t*)0x7fff001fee11 = t638;
    *(uint64_t*)0x7fff001fee10 = v6111;

    // 0x140e821d5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0xfc;
    *(uint8_t*)0x7fff001fede6 = 0xc5;
    *(uint8_t*)0x7fff001fede5 = 0xa1;
    *(uint8_t*)0x7fff001fede4 = 0xa4;
    *(uint8_t*)0x7fff001fede3 = 0xab;
    *(uint8_t*)0x7fff001fede2 = 0xbe;
    *(uint8_t*)0x7fff001fede1 = 0xae;
    *(uint64_t*)0x7fff001fede0 = v2861;

    // 0x140e8223b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6276;

    // 0x140e82245: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t639;
    *(uint8_t*)0x7fff001fee06 = t640;
    *(uint8_t*)0x7fff001fee05 = t641;
    *(uint8_t*)0x7fff001fee04 = t642;
    *(uint8_t*)0x7fff001fee03 = t643;
    *(uint8_t*)0x7fff001fee02 = t644;
    *(uint8_t*)0x7fff001fee01 = t645;
    *(uint64_t*)0x7fff001fee00 = v6298;

    // 0x140e82250: mov eax, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x140e82253: and eax, 0x168d9d19
    *(bytes<0>*)<sym> = t647;

    // 0x140e82258: add eax, eax
    *(bytes<0>*)<sym> = t648;

    // 0x140e8225f: lea edx, [r10 + rcx]
    *(bytes<0>*)<sym> = t649;

    // 0x140e82268: and edx, edi
    *(bytes<0>*)<sym> = t650;

    // 0x140e8226a: neg eax
    *(bytes<0>*)<sym> = t651;

    // 0x140e8226c: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t652;

    // 0x140e82270: add esi, 0x368d9d19
    *(bytes<0>*)<sym> = t653;

    // 0x140e82276: and esi, edi
    *(bytes<0>*)<sym> = t654;

    // 0x140e8228b: and r12d, 0x11d43797
    *(bytes<0>*)<sym> = t655;

    // 0x140e82294: cmp edx, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x140e8229d: cmp esi, edx
    *(bytes<0>*)<sym> = t657;

    // 0x140e822a3: add r9d, edi
    *(bytes<0>*)<sym> = t658;

    // 0x140e822ab: lea ecx, [r9 + rdx]
    *(bytes<0>*)<sym> = t659;

    // 0x140e822b1: sub ecx, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x140e822b4: sub ecx, r8d
    *(bytes<0>*)<sym> = t661;

    // 0x140e822c1: and eax, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x140e822c3: and r13d, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x140e822d5: cmp eax, edx
    *(bytes<0>*)<sym> = t664;

    // 0x140e822da: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t665;

    // 0x140e822eb: cmp r13d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x140e822f1: add r12d, r8d
    *(bytes<0>*)<sym> = t667;

    // 0x140e822f4: neg r12d
    *(bytes<0>*)<sym> = t668;

    // 0x140e822f7: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t669;

    // 0x140e82314: movzx eax, dil
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x140e82333: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t672;
    *(uint8_t*)0x7fff001fee1e = t673;
    *(uint8_t*)0x7fff001fee1d = t674;
    *(uint8_t*)0x7fff001fee1c = t675;
    *(uint8_t*)0x7fff001fee1b = t676;
    *(uint8_t*)0x7fff001fee1a = t677;
    *(uint8_t*)0x7fff001fee19 = t678;
    *(uint64_t*)0x7fff001fee18 = v6224;

    // 0x140e8234f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t679;
    *(uint8_t*)0x7fff001fedee = t680;
    *(uint8_t*)0x7fff001feded = t681;
    *(uint8_t*)0x7fff001fedec = t682;
    *(uint8_t*)0x7fff001fedeb = t683;
    *(uint8_t*)0x7fff001fedea = t684;
    *(uint8_t*)0x7fff001fede9 = t685;
    *(uint64_t*)0x7fff001fede8 = v6732;

    // 0x140e8238c: or eax, r14d
    *(bytes<0>*)<sym> = t686;

    // 0x140e8238f: lea edi, [r11 + r14]
    *(bytes<0>*)<sym> = t686;

    // 0x140e82397: mov eax, r14d
    *(bytes<0>*)<sym> = t686;

    // 0x140e8239f: and eax, esi
    *(bytes<0>*)<sym> = t687;

    // 0x140e823a1: and edx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x140e823ac: mov ebx, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x140e823af: and ebx, esi
    *(bytes<0>*)<sym> = t690;

    // 0x140e823b8: lea ecx, [r9 + r8]
    *(bytes<0>*)<sym> = t689;

    // 0x140e823bc: or r8d, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x140e823c2: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e823cb: cmp edi, edx
    *(bytes<0>*)<sym> = t691;

    // 0x140e823e6: mov qword ptr [rdx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6925;

    // 0x140e823ef: and eax, esi
    *(bytes<0>*)<sym> = t692;

    // 0x140e823f4: sub ecx, r13d
    *(bytes<0>*)<sym> = t693;

    // 0x140e823f7: and esi, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x140e8240e: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e82416: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e82426: cmp esi, eax
    *(bytes<0>*)<sym> = t695;

    // 0x140e8242b: add r8d, r13d
    *(bytes<0>*)<sym> = t696;

    // 0x140e8242e: neg r8d
    *(bytes<0>*)<sym> = t697;

    // 0x140e82431: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t698;

    // 0x140e8245a: movzx eax, r11b
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x140e8249f: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t701;
    *(uint8_t*)0x7fff001fee46 = t702;
    *(uint8_t*)0x7fff001fee45 = t703;
    *(uint8_t*)0x7fff001fee44 = t704;
    *(uint8_t*)0x7fff001fee43 = t705;
    *(uint8_t*)0x7fff001fee42 = t706;
    *(uint8_t*)0x7fff001fee41 = t707;
    *(uint64_t*)0x7fff001fee40 = v7225;

    // 0x140e824a7: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t708;
    *(uint8_t*)0x7fff001fee4e = t709;
    *(uint8_t*)0x7fff001fee4d = t710;
    *(uint8_t*)0x7fff001fee4c = t711;
    *(uint8_t*)0x7fff001fee4b = t712;
    *(uint8_t*)0x7fff001fee4a = t713;
    *(uint8_t*)0x7fff001fee49 = t714;
    *(uint64_t*)0x7fff001fee48 = v7238;

    // 0x140e824b0: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t715;
    *(uint8_t*)0x7fff001fee76 = t716;
    *(uint8_t*)0x7fff001fee75 = t717;
    *(uint8_t*)0x7fff001fee74 = t718;
    *(uint8_t*)0x7fff001fee73 = t719;
    *(uint8_t*)0x7fff001fee72 = t720;
    *(uint8_t*)0x7fff001fee71 = t721;
    *(uint64_t*)0x7fff001fee70 = v7251;

    // 0x140e824b5: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t722;
    *(uint8_t*)0x7fff001fef2e = t723;
    *(uint8_t*)0x7fff001fef2d = t724;
    *(uint8_t*)0x7fff001fef2c = t725;
    *(uint8_t*)0x7fff001fef2b = t726;
    *(uint8_t*)0x7fff001fef2a = t727;
    *(uint8_t*)0x7fff001fef29 = t728;
    *(uint64_t*)0x7fff001fef28 = v7184;

    // 0x140e824c4: movzx eax, al
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x140e824f7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t731;
    *(uint8_t*)0x7fff001fef36 = t732;
    *(uint8_t*)0x7fff001fef35 = t733;
    *(uint8_t*)0x7fff001fef34 = t734;
    *(uint8_t*)0x7fff001fef33 = t735;
    *(uint8_t*)0x7fff001fef32 = t736;
    *(uint8_t*)0x7fff001fef31 = t737;
    *(uint64_t*)0x7fff001fef30 = v7350;

    // 0x140e82517: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t738;
    *(uint8_t*)0x7fff001fef3e = t739;
    *(uint8_t*)0x7fff001fef3d = t740;
    *(uint8_t*)0x7fff001fef3c = t741;
    *(uint8_t*)0x7fff001fef3b = t742;
    *(uint8_t*)0x7fff001fef3a = t743;
    *(uint8_t*)0x7fff001fef39 = t744;
    *(uint64_t*)0x7fff001fef38 = v7385;

    // 0x140e82563: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t745;
    *(uint8_t*)0x7fff001fefb6 = t746;
    *(uint8_t*)0x7fff001fefb5 = t747;
    *(uint8_t*)0x7fff001fefb4 = t748;
    *(uint8_t*)0x7fff001fefb3 = t749;
    *(uint8_t*)0x7fff001fefb2 = t750;
    *(uint8_t*)0x7fff001fefb1 = t751;
    *(uint64_t*)0x7fff001fefb0 = v7481;

    // 0x140e825d0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v7593;

    // 0x140e825ed: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t759;
    *(uint8_t*)0x7fff001fefe6 = t760;
    *(uint8_t*)0x7fff001fefe5 = t761;
    *(uint8_t*)0x7fff001fefe4 = t762;
    *(uint8_t*)0x7fff001fefe3 = t763;
    *(uint8_t*)0x7fff001fefe2 = t764;
    *(uint8_t*)0x7fff001fefe1 = t765;
    *(uint64_t*)0x7fff001fefe0 = v7624;

    // 0x14042e9f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14042e9f8;

    // 0x14042ea00: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x14042ea04;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t766;
    *(uint8_t*)0x7fff001feff6 = t767;
    *(uint8_t*)0x7fff001feff5 = t768;
    *(uint8_t*)0x7fff001feff4 = t769;
    *(uint8_t*)0x7fff001feff3 = t770;
    *(uint8_t*)0x7fff001feff2 = t771;
    *(uint8_t*)0x7fff001feff1 = t772;
    *(uint64_t*)0x7fff001feff0 = v7865;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t773;
    *(uint8_t*)0x7fff001fefee = t774;
    *(uint8_t*)0x7fff001fefed = t775;
    *(uint8_t*)0x7fff001fefec = t776;
    *(uint8_t*)0x7fff001fefeb = t777;
    *(uint8_t*)0x7fff001fefea = t778;
    *(uint8_t*)0x7fff001fefe9 = t779;
    *(uint64_t*)0x7fff001fefe8 = v7873;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t780;
    *(uint8_t*)0x7fff001fefe6 = t781;
    *(uint8_t*)0x7fff001fefe5 = t782;
    *(uint8_t*)0x7fff001fefe4 = t783;
    *(uint8_t*)0x7fff001fefe3 = t784;
    *(uint8_t*)0x7fff001fefe2 = t785;
    *(uint8_t*)0x7fff001fefe1 = t786;
    *(uint64_t*)0x7fff001fefe0 = v7905;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t787;
    *(uint8_t*)0x7fff001fefde = t788;
    *(uint8_t*)0x7fff001fefdd = t789;
    *(uint8_t*)0x7fff001fefdc = t790;
    *(uint8_t*)0x7fff001fefdb = t791;
    *(uint8_t*)0x7fff001fefda = t792;
    *(uint8_t*)0x7fff001fefd9 = t793;
    *(uint64_t*)0x7fff001fefd8 = v7903;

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
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;
```
