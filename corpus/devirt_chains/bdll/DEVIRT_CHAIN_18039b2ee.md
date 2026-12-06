# Devirtualized pseudocode — chain bdll_18039b2ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039b2ee` |
| seed | `0xff3df24bc46fbc0e` |
| insns_emulated | `3245` |
| expected_insns | `806` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf6247a9f4e8a0582` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 797 |
| raw mem_writes | 5852 |
| stmts after lifting | 2049 |
| constant-only writes before fold | 1094 |
| constant-only writes after fold  | 1094 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 510 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xf2a1bfdf6a9ff5d9
   rcx = 0xc8dee1bd78ed7eae
   rdx = 0x28
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xf6247a9f4e8a0584
```

## CSE common sub-expressions

```
    t1 = (v3554 ^ v3552)
    t2 = (v3556 * v3552)
    t3 = (v3567 >> 0x3c)
    t4 = (v3576 >> 0x20)
    t5 = (v3578 >> (zext<64>(extract<7:0>(v3569)) & 0x3f))
    t6 = (v3585 ^ v3563)
    t7 = (v3592 * v3552)
    t8 = (v3605 ^ v3603)
    t9 = (v3607 * v3603)
   t10 = (v3618 >> 0x3c)
   t11 = (v3627 >> 0x20)
   t12 = (v3629 >> (zext<64>(extract<7:0>(v3620)) & 0x3f))
   t13 = (v3636 ^ v3614)
   t14 = (v3643 * v3603)
   t15 = (v3650 ^ v3599)
   t16 = (v3661 ^ v3654)
   t17 = (v3683 ^ v3670)
   t18 = (v3685 * v3670)
   t19 = (v3696 >> 0x3c)
   t20 = (v3705 >> 0x20)
   t21 = (v3707 >> (zext<64>(extract<7:0>(v3698)) & 0x3f))
   t22 = (v3714 ^ v3692)
   t23 = (v3721 * v3670)
   t24 = (v3728 ^ v3599)
   t25 = (v3741 ^ v3739)
   t26 = (v3743 * v3739)
   t27 = (v3754 >> 0x3c)
   t28 = (v3763 >> 0x20)
   t29 = (v3765 >> (zext<64>(extract<7:0>(v3756)) & 0x3f))
   t30 = (v3779 ^ v3732)
   t31 = (v3781 | v3663)
   t32 = (v3772 ^ v3750)
   t33 = (v3795 * v3739)
   t34 = (v3802 ^ v3599)
   t35 = (v3813 ^ v3806)
   t36 = (v3815 | v3788)
   t37 = concat(0x0, ((v3868 == 1) ? 0x1 : 0x0))
   t38 = (v3880 ^ v3878)
   t39 = (v3882 * v3878)
   t40 = (v3893 >> 0x3c)
   t41 = (v3902 >> 0x20)
   t42 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t43 = (v3911 ^ v3889)
   t44 = (v3936 * v3878)
   t45 = (v3943 ^ v3599)
   t46 = (v3983 + v3975)
   t47 = (v4029 ^ v4027)
   t48 = (v4031 * v4027)
   t49 = (v4042 >> 0x3c)
   t50 = (v4051 >> 0x20)
   t51 = (v4053 >> (zext<64>(extract<7:0>(v4044)) & 0x3f))
   t52 = (v4060 ^ v4038)
   t53 = (v4075 * v4027)
   t54 = (v4088 ^ v4086)
   t55 = (v4090 * v4086)
   t56 = (v4101 >> 0x3c)
   t57 = (v4110 >> 0x20)
   t58 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t59 = (v4119 ^ v4097)
   t60 = (v4126 * v4086)
   t61 = (v4082 ^ v4133)
   t62 = (v4144 ^ v4137)
   t63 = (v4155 ^ v4153)
   t64 = (v4157 * v4153)
   t65 = (v4168 >> 0x3c)
   t66 = (v4177 >> 0x20)
   t67 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t68 = (v4186 ^ v4164)
   t69 = (v4193 * v4153)
   t70 = (v4200 ^ v4133)
   t71 = (v4213 ^ v4211)
   t72 = (v4215 * v4211)
   t73 = (v4226 >> 0x3c)
   t74 = (v4235 >> 0x20)
   t75 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t76 = (v4251 ^ v4204)
   t77 = (v4253 | v4146)
   t78 = (v4244 ^ v4222)
   t79 = (v4267 * v4211)
   t80 = (v4274 ^ v4133)
   t81 = (v4285 ^ v4278)
   t82 = (v4287 | v4260)
   t83 = concat(0x0, ((v4342 == 1) ? 0x1 : 0x0))
   t84 = (v4348 ^ v4346)
   t85 = (v4350 * v4346)
   t86 = (v4361 >> 0x3c)
   t87 = (v4370 >> 0x20)
   t88 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t89 = (v4379 ^ v4357)
   t90 = (v4406 * v4346)
   t91 = (v4413 ^ v4133)
   t92 = (v4459 ^ v4457)
   t93 = (v4461 * v4457)
   t94 = (v4472 >> 0x3c)
   t95 = (v4481 >> 0x20)
   t96 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
   t97 = (v4497 + v4445)
   t98 = (v4490 ^ v4468)
   t99 = (v4507 * v4457)
  t100 = (v4520 ^ v4518)
  t101 = (v4522 * v4518)
  t102 = (v4533 >> 0x3c)
  t103 = (v4542 >> 0x20)
  t104 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
  t105 = (v4551 ^ v4529)
  t106 = (v4558 * v4518)
  t107 = (v4565 ^ v4514)
  t108 = (v4578 ^ v4576)
  t109 = (v4580 * v4576)
  t110 = (v4591 >> 0x3c)
  t111 = (v4600 >> 0x20)
  t112 = (v4602 >> (zext<64>(extract<7:0>(v4593)) & 0x3f))
  t113 = (v4616 ^ v4569)
  t114 = (v4609 ^ v4587)
  t115 = (v4625 * v4576)
  t116 = (v4632 ^ v4514)
  t117 = (v4455 ^ v4643)
  t118 = (v4645 * v4643)
  t119 = (v4656 >> 0x3c)
  t120 = (v4665 >> 0x20)
  t121 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
  t122 = (v4681 ^ v4636)
  t123 = (v4683 | v4618)
  t124 = (v4674 ^ v4652)
  t125 = (v4697 * v4643)
  t126 = (v4704 ^ v4514)
  t127 = (v4715 ^ v4708)
  t128 = (v4717 | v4690)
  t129 = concat(0x0, ((v4797 == 0) ? 0x1 : 0x0))
  t130 = (v4854 - v4824)
  t131 = (v4856 + v4864)
  t132 = zext<?>(v5224)
  t133 = zext<?>(v5227)
  t134 = zext<?>(v5235)
  t135 = zext<?>(v5244)
  t136 = zext<?>(v5249)
  t137 = zext<?>(v5257)
  t138 = zext<?>(v5266)
  t139 = zext<?>(v5269)
  t140 = zext<?>(v5278)
  t141 = (v5286 >> 0x1f)
  t142 = (v5295 >> 0x1e)
  t143 = zext<?>(v5304)
  t144 = concat(0x0, ((v5321 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5346)
  t147 = zext<?>(v5357)
  t148 = zext<?>(v5362)
  t149 = zext<?>(v5370)
  t150 = zext<?>(v5379)
  t151 = zext<?>(v5390)
  t152 = (v5380 << 0x1f)
  t153 = (v5398 | v5279)
  t154 = (v5412 >> 0x3e)
  t155 = (v3550 >> 0x3d)
  t156 = concat(0x7fffff, ((v5430 == 1) ? 0x1 : 0x0))
  t157 = concat(0x442d51, ((v5443 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v5321 == 1) ? 0x1 : 0x0) & ((v5443 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, ((((v5321 == 1) ? 0x1 : 0x0) & ((v5443 == 1) ? 0x1 : 0x0)) | ((v5430 == 1) ? 0x1 : 0x0)))
  t160 = concat(0x7fffff, (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5471)
  t162 = concat(0x442d51, ((v5477 == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, ((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, ((((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5421)))
  t166 = concat(0x0, (((((v5321 == 1) ? 0x1 : 0x0) & ((v5443 == 1) ? 0x1 : 0x0)) | ((v5430 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5414)))
  t167 = concat(0x0, ((((((v5321 == 1) ? 0x1 : 0x0) & ((v5443 == 1) ? 0x1 : 0x0)) | ((v5430 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5414)) - ((((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5421))))
  t168 = (v5519 & v5405)
  t169 = concat(0x0, (((((((v5321 == 1) ? 0x1 : 0x0) & ((v5443 == 1) ? 0x1 : 0x0)) | ((v5430 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5414)) - ((((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5421))) + 0x1))
  t170 = zext<?>(v5536)
  t171 = (v5537 << 0x3e)
  t172 = (v5521 | v5539)
  t173 = (v5555 + v3947)
  t174 = (v5774 - v5546)
  t175 = (v5805 - v5546)
  t176 = (v5862 - v5832)
  t177 = -(v5984)
  t178 = zext<?>(v6006)
  t179 = (v6007 ^ v5955)
  t180 = (v6075 - v6077)
  t181 = -(v6077)
  t182 = -(v6253)
  t183 = (v6290 - v5796)
  t184 = (v6300 + v6292)
  t185 = concat(0x37f5081558a6b3, ((v3868 == 0) ? 0x1 : 0x0))
  t186 = concat(0x37f5081558a6b3, (((v3868 == 0) ? 0x1 : 0x0) | 0x1))
  t187 = concat(0x37f5081558a6b3, ((((v3868 == 0) ? 0x1 : 0x0) | 0x1) & 0xd9))
  t188 = zext<?>(v6367)
  t189 = (v6302 * v6370)
  t190 = (v6377 + v5805)
  t191 = (v6476 * v6370)
  t192 = (v6490 + v6484)
  t193 = (v6624 + v4417)
  t194 = (v6646 + v6644)
  t195 = (v7041 * v7039)
  t196 = (v7047 >> 0x20)
  t197 = (v7056 >> 0x3c)
  t198 = (v7049 >> (zext<64>(extract<7:0>(v7058)) & 0x3f))
  t199 = (v7065 ^ v7043)
  t200 = (v7072 * v7039)
  t201 = (v7079 ^ v6857)
  t202 = (0x28 + v7037)
  t203 = (v7092 * v7083)
  t204 = (v7098 ^ v6857)
  t205 = (v7100 ^ v7094)
  t206 = (v7114 * v7083)
  t207 = (v7120 - v7116)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2247)
  t265 = extract<55:48>(v2247)
  t266 = extract<47:40>(v2247)
  t267 = extract<39:32>(v2247)
  t268 = extract<31:24>(v2247)
  t269 = extract<23:16>(v2247)
  t270 = extract<15:8>(v2247)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = ((v3868 == 0) ? 0x1 : 0x0)
  t293 = extract<63:56>(v3947)
  t294 = extract<55:48>(v3947)
  t295 = extract<47:40>(v3947)
  t296 = extract<39:32>(v3947)
  t297 = extract<31:24>(v3947)
  t298 = extract<23:16>(v3947)
  t299 = extract<15:8>(v3947)
  t300 = extract<63:56>(v4417)
  t301 = extract<55:48>(v4417)
  t302 = extract<47:40>(v4417)
  t303 = extract<39:32>(v4417)
  t304 = extract<31:24>(v4417)
  t305 = extract<23:16>(v4417)
  t306 = extract<15:8>(v4417)
  t307 = extract<63:56>(v4866)
  t308 = extract<55:48>(v4866)
  t309 = extract<47:40>(v4866)
  t310 = extract<39:32>(v4866)
  t311 = extract<31:24>(v4866)
  t312 = extract<23:16>(v4866)
  t313 = extract<15:8>(v4866)
  t314 = extract<63:56>(v4926)
  t315 = extract<55:48>(v4926)
  t316 = extract<47:40>(v4926)
  t317 = extract<39:32>(v4926)
  t318 = extract<31:24>(v4926)
  t319 = extract<23:16>(v4926)
  t320 = extract<15:8>(v4926)
  t321 = extract<63:56>(v4939)
  t322 = extract<55:48>(v4939)
  t323 = extract<47:40>(v4939)
  t324 = extract<39:32>(v4939)
  t325 = extract<31:24>(v4939)
  t326 = extract<23:16>(v4939)
  t327 = extract<15:8>(v4939)
  t328 = extract<63:56>(v4952)
  t329 = extract<55:48>(v4952)
  t330 = extract<47:40>(v4952)
  t331 = extract<39:32>(v4952)
  t332 = extract<31:24>(v4952)
  t333 = extract<23:16>(v4952)
  t334 = extract<15:8>(v4952)
  t335 = extract<63:56>(v4965)
  t336 = extract<55:48>(v4965)
  t337 = extract<47:40>(v4965)
  t338 = extract<39:32>(v4965)
  t339 = extract<31:24>(v4965)
  t340 = extract<23:16>(v4965)
  t341 = extract<15:8>(v4965)
  t342 = extract<63:56>(v4978)
  t343 = extract<55:48>(v4978)
  t344 = extract<47:40>(v4978)
  t345 = extract<39:32>(v4978)
  t346 = extract<31:24>(v4978)
  t347 = extract<23:16>(v4978)
  t348 = extract<15:8>(v4978)
  t349 = extract<63:56>(v4991)
  t350 = extract<55:48>(v4991)
  t351 = extract<47:40>(v4991)
  t352 = extract<39:32>(v4991)
  t353 = extract<31:24>(v4991)
  t354 = extract<23:16>(v4991)
  t355 = extract<15:8>(v4991)
  t356 = extract<63:56>(v5004)
  t357 = extract<55:48>(v5004)
  t358 = extract<47:40>(v5004)
  t359 = extract<39:32>(v5004)
  t360 = extract<31:24>(v5004)
  t361 = extract<23:16>(v5004)
  t362 = extract<15:8>(v5004)
  t363 = extract<31:0>(v3550)
  t364 = (v5224 & 0x24f9d27f)
  t365 = (v5227 + v5227)
  t366 = extract<31:0>((v3550 + v5222))
  t367 = (v5244 & 0x7fffffff)
  t368 = -(v5235)
  t369 = extract<31:0>((v3550 + v5258))
  t370 = (v5266 + 0x24f9d27f)
  t371 = (v5269 & 0x7fffffff)
  t372 = (extract<31:0>(v5297) & 0x85aa2d2)
  t373 = (v5249 - 0x24f9d27f)
  t374 = (v5278 - v5249)
  t375 = (extract<31:0>(v5288) + extract<31:0>(v5327))
  t376 = extract<31:0>((v5347 + v5355))
  t377 = (v5357 & 0x7fffffff)
  t378 = (v5357 - v5304)
  t379 = (v5370 - extract<31:0>(v5344))
  t380 = (v5379 & 0x7fffffff)
  t381 = (v5362 - 0x442d5169)
  t382 = (v5346 & 0x7fffffff)
  t383 = (v5390 - v5362)
  t384 = (v5304 | extract<31:0>(v5344))
  t385 = (((((((v5321 == 1) ? 0x1 : 0x0) & ((v5443 == 1) ? 0x1 : 0x0)) | ((v5430 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5414)) - ((((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5477 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5421))) + 0x1)
  t386 = zext<?>(v5535)
  t387 = extract<63:56>(v5916)
  t388 = extract<55:48>(v5916)
  t389 = extract<47:40>(v5916)
  t390 = extract<39:32>(v5916)
  t391 = extract<31:24>(v5916)
  t392 = extract<23:16>(v5916)
  t393 = extract<15:8>(v5916)
  t394 = (extract<31:0>(v5984) * 0x623c4ad7)
  t395 = extract<63:56>(v6123)
  t396 = extract<55:48>(v6123)
  t397 = extract<47:40>(v6123)
  t398 = extract<39:32>(v6123)
  t399 = extract<31:24>(v6123)
  t400 = extract<23:16>(v6123)
  t401 = extract<15:8>(v6123)
  t402 = extract<63:56>(v6271)
  t403 = extract<55:48>(v6271)
  t404 = extract<47:40>(v6271)
  t405 = extract<39:32>(v6271)
  t406 = extract<31:24>(v6271)
  t407 = extract<23:16>(v6271)
  t408 = extract<15:8>(v6271)
  t409 = ((((v3868 == 0) ? 0x1 : 0x0) | 0x1) & 0xd9)
  t410 = zext<?>(v6366)
  t411 = extract<63:56>(v6381)
  t412 = extract<55:48>(v6381)
  t413 = extract<47:40>(v6381)
  t414 = extract<39:32>(v6381)
  t415 = extract<31:24>(v6381)
  t416 = extract<23:16>(v6381)
  t417 = extract<15:8>(v6381)
  t418 = extract<63:56>(v5998)
  t419 = extract<55:48>(v5998)
  t420 = extract<47:40>(v5998)
  t421 = extract<39:32>(v5998)
  t422 = extract<31:24>(v5998)
  t423 = extract<23:16>(v5998)
  t424 = extract<15:8>(v5998)
  t425 = extract<63:56>(v6498)
  t426 = extract<55:48>(v6498)
  t427 = extract<47:40>(v6498)
  t428 = extract<39:32>(v6498)
  t429 = extract<31:24>(v6498)
  t430 = extract<23:16>(v6498)
  t431 = extract<15:8>(v6498)
  t432 = extract<63:56>(v6873)
  t433 = extract<55:48>(v6873)
  t434 = extract<47:40>(v6873)
  t435 = extract<39:32>(v6873)
  t436 = extract<31:24>(v6873)
  t437 = extract<23:16>(v6873)
  t438 = extract<15:8>(v6873)
  t439 = extract<63:56>(v6877)
  t440 = extract<55:48>(v6877)
  t441 = extract<47:40>(v6877)
  t442 = extract<39:32>(v6877)
  t443 = extract<31:24>(v6877)
  t444 = extract<23:16>(v6877)
  t445 = extract<15:8>(v6877)
  t446 = extract<63:56>(v6897)
  t447 = extract<55:48>(v6897)
  t448 = extract<47:40>(v6897)
  t449 = extract<39:32>(v6897)
  t450 = extract<31:24>(v6897)
  t451 = extract<23:16>(v6897)
  t452 = extract<15:8>(v6897)
  t453 = extract<63:56>(v6893)
  t454 = extract<55:48>(v6893)
  t455 = extract<47:40>(v6893)
  t456 = extract<39:32>(v6893)
  t457 = extract<31:24>(v6893)
  t458 = extract<23:16>(v6893)
  t459 = extract<15:8>(v6893)
  t460 = extract<63:56>(v6851)
  t461 = extract<55:48>(v6851)
  t462 = extract<47:40>(v6851)
  t463 = extract<39:32>(v6851)
  t464 = extract<31:24>(v6851)
  t465 = extract<23:16>(v6851)
  t466 = extract<15:8>(v6851)
  t467 = extract<63:56>(v6907)
  t468 = extract<55:48>(v6907)
  t469 = extract<47:40>(v6907)
  t470 = extract<39:32>(v6907)
  t471 = extract<31:24>(v6907)
  t472 = extract<23:16>(v6907)
  t473 = extract<15:8>(v6907)
  t474 = extract<63:56>(v6885)
  t475 = extract<55:48>(v6885)
  t476 = extract<47:40>(v6885)
  t477 = extract<39:32>(v6885)
  t478 = extract<31:24>(v6885)
  t479 = extract<23:16>(v6885)
  t480 = extract<15:8>(v6885)
  t481 = extract<7:0>(v7116)
  t482 = (0x2 * extract<7:0>(v7116))
  t483 = (0x3 * extract<7:0>(v7116))
  t484 = (0x4 * extract<7:0>(v7116))
  t485 = (0x5 * extract<7:0>(v7116))
  t486 = (0x6 * extract<7:0>(v7116))
  t487 = (0x7 * extract<7:0>(v7116))
  t488 = (0x8 * extract<7:0>(v7116))
  t489 = (0x9 * extract<7:0>(v7116))
  t490 = (0xa * extract<7:0>(v7116))
  t491 = (0xb * extract<7:0>(v7116))
  t492 = (0xc * extract<7:0>(v7116))
  t493 = (0xd * extract<7:0>(v7116))
  t494 = (0xe * extract<7:0>(v7116))
  t495 = (0xf * extract<7:0>(v7116))
  t496 = (0x10 * extract<7:0>(v7116))
  t497 = (0x11 * extract<7:0>(v7116))
  t498 = (0x12 * extract<7:0>(v7116))
  t499 = (0x13 * extract<7:0>(v7116))
  t500 = (0x14 * extract<7:0>(v7116))
  t501 = (0x15 * extract<7:0>(v7116))
  t502 = (0x16 * extract<7:0>(v7116))
  t503 = (0x17 * extract<7:0>(v7116))
  t504 = (0x18 * extract<7:0>(v7116))
  t505 = (0x19 * extract<7:0>(v7116))
  t506 = (0x1a * extract<7:0>(v7116))
  t507 = (0x1b * extract<7:0>(v7116))
  t508 = (0x1c * extract<7:0>(v7116))
  t509 = (0x1d * extract<7:0>(v7116))
  t510 = (0x1e * extract<7:0>(v7116))
  t511 = (0x1f * extract<7:0>(v7116))
  t512 = (0x20 * extract<7:0>(v7116))
  t513 = (0x21 * extract<7:0>(v7116))
  t514 = (0x22 * extract<7:0>(v7116))
  t515 = (0x23 * extract<7:0>(v7116))
  t516 = (0x24 * extract<7:0>(v7116))
  t517 = (0x25 * extract<7:0>(v7116))
  t518 = (0x26 * extract<7:0>(v7116))
  t519 = (0x27 * extract<7:0>(v7116))
  t520 = (0x28 * extract<7:0>(v7116))
  t521 = (0x29 * extract<7:0>(v7116))
  t522 = (0x2a * extract<7:0>(v7116))
  t523 = (0x2b * extract<7:0>(v7116))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ccf57b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18087e277: mov rbp, rsp
    rbp = v2770;

    // 0x18087e281: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18087e286: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18087e2a0: mov rbx, rcx
    rbx = v2813;

    // 0x18087e2a3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18087e2bd: mov rax, rcx
    rax = v2832;

    // 0x18087e2c6: mov r11, rdx
    r11 = v2844;

    // 0x18087e2d3: mov rdx, r9
    rdx = v2792;

    // 0x18087e2df: mov rsi, r9
    rsi = v2792;

    // 0x18087e2fe: add r10, r8
    r10 = v2909;

    // 0x18087e305: add r10, rax
    r10 = v2836;

    // 0x18087e32f: add r15, r8
    r15 = v2997;

    // 0x18087e344: add r15, rax
    r15 = v2836;

    // 0x18087e34f: mov r10, rbx
    r10 = v2815;

    // 0x18087e36b: add r8, rsi
    r8 = v3089;

    // 0x18087e372: add r8, rax
    r8 = v2836;

    // 0x18087e375: mov r9, r8
    r9 = v3118;

    // 0x18087e382: mov rdi, rdx
    rdi = v3097;

    // 0x18087e38c: mov rcx, rdi
    rcx = v3139;

    // 0x18087e393: mov r8, rdi
    r8 = v3139;

    // 0x18087e3a7: mov rbx, rdx
    rbx = v3097;

    // 0x18087e3b1: mov rcx, rbx
    rcx = v3179;

    // 0x18087e3b8: mov rsi, rbx
    rsi = v3179;

    // 0x18087e3da: mov r11, rdx
    r11 = v3097;

    // 0x18087e3e4: mov rcx, r11
    rcx = v3241;

    // 0x18087e3eb: mov rax, r11
    rax = v3241;

    // 0x18087e409: mov r11, rdx
    r11 = v3097;

    // 0x18087e413: mov rcx, r11
    rcx = v3299;

    // 0x18087e41a: mov rbx, r11
    rbx = v3299;

    // 0x18087e47e: mov rcx, rdx
    rcx = v3432;

    // 0x18087e485: mov rbx, rdx
    rbx = v3432;

    // 0x18087e4db: mov rsi, r14
    rsi = v2794;

    // 0x18087e4e1: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18087e4f0: mov rbx, r15
    rbx = v3550;

    // 0x18087e4f3: xor rbx, r11
    rbx = t1;

    // 0x18087e4f6: imul rbx, r11
    rbx = t2;

    // 0x18087e4fa: mov rcx, rbx
    rcx = v3563;

    // 0x18087e4fd: shr rcx, 0x3c
    rcx = t3;

    // 0x18087e501: mov rdi, rbx
    rdi = v3563;

    // 0x18087e504: shr rdi, 0x20
    rdi = t4;

    // 0x18087e508: shr rdi, cl
    rdi = t5;

    // 0x18087e50b: xor rdi, rbx
    rdi = t6;

    // 0x18087e50e: imul rdi, r11
    rdi = t7;

    // 0x18087e51c: mov rbx, r15
    rbx = v3550;

    // 0x18087e51f: xor rbx, r11
    rbx = t8;

    // 0x18087e522: imul rbx, r11
    rbx = t9;

    // 0x18087e526: mov rcx, rbx
    rcx = v3614;

    // 0x18087e529: shr rcx, 0x3c
    rcx = t10;

    // 0x18087e52d: mov r14, rbx
    r14 = v3614;

    // 0x18087e530: shr r14, 0x20
    r14 = t11;

    // 0x18087e534: shr r14, cl
    r14 = t12;

    // 0x18087e537: xor r14, rbx
    r14 = t13;

    // 0x18087e53a: imul r14, r11
    r14 = t14;

    // 0x18087e53e: xor r14, rdi
    r14 = t15;

    // 0x18087e54b: xor r11, r14
    r11 = t16;

    // 0x18087e55c: mov r12, r15
    r12 = v3550;

    // 0x18087e55f: xor r12, r14
    r12 = t17;

    // 0x18087e562: imul r12, r14
    r12 = t18;

    // 0x18087e566: mov rcx, r12
    rcx = v3692;

    // 0x18087e569: shr rcx, 0x3c
    rcx = t19;

    // 0x18087e56d: mov rbx, r12
    rbx = v3692;

    // 0x18087e570: shr rbx, 0x20
    rbx = t20;

    // 0x18087e574: shr rbx, cl
    rbx = t21;

    // 0x18087e577: xor rbx, r12
    rbx = t22;

    // 0x18087e57a: imul rbx, r14
    rbx = t23;

    // 0x18087e57e: xor rbx, rdi
    rbx = t24;

    // 0x18087e58b: mov r12, r15
    r12 = v3550;

    // 0x18087e58e: xor r12, r14
    r12 = t25;

    // 0x18087e591: imul r12, r14
    r12 = t26;

    // 0x18087e595: mov rcx, r12
    rcx = v3750;

    // 0x18087e598: shr rcx, 0x3c
    rcx = t27;

    // 0x18087e59c: mov r13, r12
    r13 = v3750;

    // 0x18087e59f: shr r13, 0x20
    r13 = t28;

    // 0x18087e5a3: shr r13, cl
    r13 = t29;

    // 0x18087e5b0: xor rcx, rbx
    rcx = t30;

    // 0x18087e5b3: or rcx, r11
    rcx = t31;

    // 0x18087e5b6: xor r13, r12
    r13 = t32;

    // 0x18087e5b9: imul r13, r14
    r13 = t33;

    // 0x18087e5bd: xor r13, rdi
    r13 = t34;

    // 0x18087e5ca: xor rbx, r13
    rbx = t35;

    // 0x18087e5cd: mov r10, rsi
    r10 = v3546;

    // 0x18087e5e0: sub r11, rax
    r11 = v3842;

    // 0x18087e5e9: or rbx, rcx
    rbx = t36;

    // 0x18087e5ec: sete sil
    rsi = t37;

    // 0x18087e5f0: mov r8, rsi
    r8 = v3870;

    // 0x18087e601: mov r14, r15
    r14 = v3550;

    // 0x18087e604: xor r14, rbx
    r14 = t38;

    // 0x18087e607: imul r14, rbx
    r14 = t39;

    // 0x18087e60b: mov rcx, r14
    rcx = v3889;

    // 0x18087e60e: shr rcx, 0x3c
    rcx = t40;

    // 0x18087e612: mov rsi, r14
    rsi = v3889;

    // 0x18087e615: shr rsi, 0x20
    rsi = t41;

    // 0x18087e619: shr rsi, cl
    rsi = t42;

    // 0x18087e623: xor rsi, r14
    rsi = t43;

    // 0x18087e626: imul rsi, rbx
    rsi = t44;

    // 0x18087e62a: xor rsi, rdi
    rsi = t45;

    // 0x18087e631: add r11, rax
    r11 = v3511;

    // 0x18087e634: mov rcx, rsi
    rcx = v3947;

    // 0x18087e637: sub rcx, r11
    rcx = v3973;

    // 0x18087e644: add r9, rcx
    r9 = t46;

    // 0x18087e66b: mov rdi, r15
    rdi = v3550;

    // 0x18087e66e: xor rdi, rdx
    rdi = t47;

    // 0x18087e671: imul rdi, rdx
    rdi = t48;

    // 0x18087e675: mov rcx, rdi
    rcx = v4038;

    // 0x18087e678: shr rcx, 0x3c
    rcx = t49;

    // 0x18087e67c: mov rbx, rdi
    rbx = v4038;

    // 0x18087e67f: shr rbx, 0x20
    rbx = t50;

    // 0x18087e683: shr rbx, cl
    rbx = t51;

    // 0x18087e686: add r9, r11
    r9 = v3965;

    // 0x18087e689: xor rbx, rdi
    rbx = t52;

    // 0x18087e68c: imul rbx, rdx
    rbx = t53;

    // 0x18087e69a: mov r11, r15
    r11 = v3550;

    // 0x18087e69d: xor r11, rdi
    r11 = t54;

    // 0x18087e6a0: imul r11, rdi
    r11 = t55;

    // 0x18087e6a4: mov rcx, r11
    rcx = v4097;

    // 0x18087e6a7: shr rcx, 0x3c
    rcx = t56;

    // 0x18087e6ab: mov rdx, r11
    rdx = v4097;

    // 0x18087e6ae: shr rdx, 0x20
    rdx = t57;

    // 0x18087e6b2: shr rdx, cl
    rdx = t58;

    // 0x18087e6b5: xor rdx, r11
    rdx = t59;

    // 0x18087e6b8: imul rdx, rdi
    rdx = t60;

    // 0x18087e6bc: xor rbx, rdx
    rbx = t61;

    // 0x18087e6c9: xor rdi, rbx
    rdi = t62;

    // 0x18087e6d6: mov r14, r15
    r14 = v3550;

    // 0x18087e6d9: xor r14, rbx
    r14 = t63;

    // 0x18087e6dc: imul r14, rbx
    r14 = t64;

    // 0x18087e6e0: mov rcx, r14
    rcx = v4164;

    // 0x18087e6e3: shr rcx, 0x3c
    rcx = t65;

    // 0x18087e6e7: mov r11, r14
    r11 = v4164;

    // 0x18087e6ea: shr r11, 0x20
    r11 = t66;

    // 0x18087e6ee: shr r11, cl
    r11 = t67;

    // 0x18087e6f1: xor r11, r14
    r11 = t68;

    // 0x18087e6f4: imul r11, rbx
    r11 = t69;

    // 0x18087e6f8: xor r11, rdx
    r11 = t70;

    // 0x18087e705: mov r14, r15
    r14 = v3550;

    // 0x18087e708: xor r14, rbx
    r14 = t71;

    // 0x18087e70b: imul r14, rbx
    r14 = t72;

    // 0x18087e70f: mov rcx, r14
    rcx = v4222;

    // 0x18087e712: shr rcx, 0x3c
    rcx = t73;

    // 0x18087e716: mov r12, r14
    r12 = v4222;

    // 0x18087e719: shr r12, 0x20
    r12 = t74;

    // 0x18087e71d: shr r12, cl
    r12 = t75;

    // 0x18087e72a: xor rcx, r11
    rcx = t76;

    // 0x18087e72d: or rcx, rdi
    rcx = t77;

    // 0x18087e730: xor r12, r14
    r12 = t78;

    // 0x18087e733: imul r12, rbx
    r12 = t79;

    // 0x18087e737: xor r12, rdx
    r12 = t80;

    // 0x18087e744: xor r11, r12
    r11 = t81;

    // 0x18087e756: sub r10, r9
    r10 = v4303;

    // 0x18087e766: or r11, rcx
    r11 = t82;

    // 0x18087e769: sete bl
    rbx = t83;

    // 0x18087e776: mov r14, r15
    r14 = v3550;

    // 0x18087e779: xor r14, r11
    r14 = t84;

    // 0x18087e77c: imul r14, r11
    r14 = t85;

    // 0x18087e780: mov rcx, r14
    rcx = v4357;

    // 0x18087e783: shr rcx, 0x3c
    rcx = t86;

    // 0x18087e787: mov rdi, r14
    rdi = v4357;

    // 0x18087e78a: shr rdi, 0x20
    rdi = t87;

    // 0x18087e78e: shr rdi, cl
    rdi = t88;

    // 0x18087e793: mov rsi, rax
    rsi = v4386;

    // 0x18087e79a: xor rdi, r14
    rdi = t89;

    // 0x18087e79d: imul rdi, r11
    rdi = t90;

    // 0x18087e7a1: xor rdi, rdx
    rdi = t91;

    // 0x18087e7ab: mov r14, rdi
    r14 = v4417;

    // 0x18087e7ae: sub r14, r9
    r14 = v4435;

    // 0x18087e7b1: sub r14, r10
    r14 = v4437;

    // 0x18087e7b4: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x18087e7b8: mov rax, qword ptr [rax + 0xb8]
    rax = v2054;

    // 0x18087e7c9: mov r13, rax
    r13 = v4455;

    // 0x18087e7cc: xor r13, r12
    r13 = t92;

    // 0x18087e7cf: imul r13, r12
    r13 = t93;

    // 0x18087e7d3: mov rcx, r13
    rcx = v4468;

    // 0x18087e7d6: shr rcx, 0x3c
    rcx = t94;

    // 0x18087e7da: mov rbx, r13
    rbx = v4468;

    // 0x18087e7dd: shr rbx, 0x20
    rbx = t95;

    // 0x18087e7e1: shr rbx, cl
    rbx = t96;

    // 0x18087e7ee: add r8, r14
    r8 = t97;

    // 0x18087e7f1: xor rbx, r13
    rbx = t98;

    // 0x18087e7f4: imul rbx, r12
    rbx = t99;

    // 0x18087e802: mov r12, rax
    r12 = v4455;

    // 0x18087e805: xor r12, r14
    r12 = t100;

    // 0x18087e808: imul r12, r14
    r12 = t101;

    // 0x18087e80c: mov rcx, r12
    rcx = v4529;

    // 0x18087e80f: shr rcx, 0x3c
    rcx = t102;

    // 0x18087e813: mov r13, r12
    r13 = v4529;

    // 0x18087e816: shr r13, 0x20
    r13 = t103;

    // 0x18087e81a: shr r13, cl
    r13 = t104;

    // 0x18087e81d: xor r13, r12
    r13 = t105;

    // 0x18087e820: imul r13, r14
    r13 = t106;

    // 0x18087e824: xor r13, rbx
    r13 = t107;

    // 0x18087e831: mov r11, rax
    r11 = v4455;

    // 0x18087e834: xor r11, r12
    r11 = t108;

    // 0x18087e837: imul r11, r12
    r11 = t109;

    // 0x18087e83b: mov rcx, r11
    rcx = v4587;

    // 0x18087e83e: shr rcx, 0x3c
    rcx = t110;

    // 0x18087e842: mov r14, r11
    r14 = v4587;

    // 0x18087e845: shr r14, 0x20
    r14 = t111;

    // 0x18087e849: shr r14, cl
    r14 = t112;

    // 0x18087e856: xor rdx, r13
    rdx = t113;

    // 0x18087e859: xor r14, r11
    r14 = t114;

    // 0x18087e85c: imul r14, r12
    r14 = t115;

    // 0x18087e860: xor r14, rbx
    r14 = t116;

    // 0x18087e86d: xor rax, r11
    rax = t117;

    // 0x18087e870: imul rax, r11
    rax = t118;

    // 0x18087e874: mov rcx, rax
    rcx = v4652;

    // 0x18087e877: shr rcx, 0x3c
    rcx = t119;

    // 0x18087e87b: mov r12, rax
    r12 = v4652;

    // 0x18087e87e: shr r12, 0x20
    r12 = t120;

    // 0x18087e882: shr r12, cl
    r12 = t121;

    // 0x18087e88f: xor r13, r14
    r13 = t122;

    // 0x18087e892: or r13, rdx
    r13 = t123;

    // 0x18087e895: xor r12, rax
    r12 = t124;

    // 0x18087e898: imul r12, r11
    r12 = t125;

    // 0x18087e89c: xor r12, rbx
    r12 = t126;

    // 0x18087e8a9: xor rdx, r12
    rdx = t127;

    // 0x18087e8ac: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2851;

    // 0x18087e8b0: mov rax, qword ptr [rbp - 0x38]
    rax = v2815;

    // 0x18087e8ba: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3822;

    // 0x18087e8c4: add r12, r8
    r12 = v4735;

    // 0x18087e8d1: sub rsi, r12
    rsi = v4758;

    // 0x18087e8e1: or rdx, r13
    rdx = t128;

    // 0x18087e8e4: setne dil
    rdi = t129;

    // 0x18087e8f2: mov rax, rcx
    rax = v4739;

    // 0x18087e919: mov rax, rcx
    rax = v4824;

    // 0x18087e91f: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x18087e923: mov rdx, qword ptr [r11 + 0x80]
    rdx = v2049;

    // 0x18087e92a: sub rdx, rcx
    rdx = t130;

    // 0x18087e937: add rdx, rcx
    rdx = t131;

    // 0x18087e941: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3493;

    // 0x18087e948: mov rcx, r13
    rcx = v4885;

    // 0x18087e956: mov rdx, rax
    rdx = v4844;

    // 0x18087e959: sub rdx, rcx
    rdx = v4904;

    // 0x18087e95f: mov rdx, r11
    rdx = v4852;

    // 0x18087e962: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x18087e965: mov r11, qword ptr [r11 + 0x38]
    r11 = v2050;

    // 0x18087e970: mov r11, qword ptr [rdx + 0x78]
    r11 = v2048;

    // 0x18087e97b: mov r11, qword ptr [rdx + 0xa0]
    r11 = v2055;

    // 0x18087e989: mov r11, qword ptr [rdx + 0xc8]
    r11 = v2051;

    // 0x18087e997: mov r11, qword ptr [rdx + 0xf0]
    r11 = v2247;

    // 0x18087e9a5: mov r11, qword ptr [rdx + 0x120]
    r11 = v2058;

    // 0x18087e9b3: mov r11, qword ptr [rdx + 0x178]
    r11 = v2057;

    // 0x18087e9d3: mov r11, qword ptr [rbp - 0x20]
    r11 = v2937;

    // 0x18087e9e2: mov r11, qword ptr [rbp - 0x10]
    r11 = v3045;

    // 0x18087e9fd: sub rax, r14
    rax = v4844;

    // 0x18087ea00: mov r11, qword ptr [rbp - 0x30]
    r11 = v3364;

    // 0x18087ea04: add rax, qword ptr [r11 + rdx]
    rax = v5077;

    // 0x18087ea15: add r12, rsi
    r12 = v4781;

    // 0x18087ea22: sub rax, r12
    rax = v5134;

    // 0x18087ea25: add r9, rcx
    r9 = v4924;

    // 0x18087ea28: mov r14, rcx
    r14 = v4924;

    // 0x18087ea32: add r9, r10
    r9 = v5144;

    // 0x18087ea35: add r9, r8
    r9 = v5165;

    // 0x18087ea38: add r9, rsi
    r9 = v5173;

    // 0x18087ea4c: add rcx, rax
    rcx = v5191;

    // 0x18087ea58: mov eax, r15d
    rax = t132;

    // 0x18087ea5b: and eax, ecx
    rax = t133;

    // 0x18087ea5d: add eax, eax
    rax = t134;

    // 0x18087ea5f: lea edx, [r15 + rcx]
    rdx = t135;

    // 0x18087ea68: and edx, ebx
    rdx = t136;

    // 0x18087ea6a: neg eax
    rax = t137;

    // 0x18087ea6c: lea r9d, [r15 + rax]
    r9 = t138;

    // 0x18087ea70: add r9d, 0x24f9d27f
    r9 = t139;

    // 0x18087ea77: and r9d, ebx
    r9 = t140;

    // 0x18087ea7a: mov r8, r15
    r8 = v3550;

    // 0x18087ea7d: shr r8, 0x1f
    r8 = t141;

    // 0x18087ea81: mov rdi, r15
    rdi = v3550;

    // 0x18087ea84: shr rdi, 0x1e
    rdi = t142;

    // 0x18087ea88: and edi, 0x85aa2d2
    rdi = t143;

    // 0x18087ea92: setb al
    rax = t144;

    // 0x18087ea9a: seta cl
    rcx = t145;

    // 0x18087ea9d: add r8d, eax
    r8 = t146;

    // 0x18087eaa5: lea edx, [r8 + rsi]
    rdx = t147;

    // 0x18087eaa9: mov r10d, edx
    r10 = t147;

    // 0x18087eaac: and r10d, ebx
    r10 = t148;

    // 0x18087eaaf: sub edx, edi
    rdx = t149;

    // 0x18087eab1: sub edx, ecx
    rdx = t150;

    // 0x18087eab3: mov r11d, edx
    r11 = t150;

    // 0x18087eab6: and r11d, ebx
    r11 = t151;

    // 0x18087eab9: shl rdx, 0x1f
    rdx = t152;

    // 0x18087eabd: or rdx, r9
    rdx = t153;

    // 0x18087eac0: mov r9, r15
    r9 = v3550;

    // 0x18087eac3: shr r9, 0x3e
    r9 = t154;

    // 0x18087eac7: shr r15, 0x3d
    r15 = t155;

    // 0x18087eace: setb bl
    rbx = t156;

    // 0x18087ead8: sete sil
    rsi = t157;

    // 0x18087eadc: and al, sil
    rax = t158;

    // 0x18087eadf: or al, bl
    rax = t159;

    // 0x18087eae4: seta bl
    rbx = t160;

    // 0x18087eae7: or edi, ecx
    rdi = t161;

    // 0x18087eae9: sete sil
    rsi = t162;

    // 0x18087eaed: and cl, sil
    rcx = t163;

    // 0x18087eaf0: or cl, bl
    rcx = t164;

    // 0x18087eaf2: add cl, r15b
    rcx = t165;

    // 0x18087eaf5: add al, r9b
    rax = t166;

    // 0x18087eaf8: sub al, cl
    rax = t167;

    // 0x18087eb04: and r12, rdx
    r12 = t168;

    // 0x18087eb07: inc al
    rax = t169;

    // 0x18087eb09: movzx eax, al
    rax = t170;

    // 0x18087eb0c: shl rax, 0x3e
    rax = t171;

    // 0x18087eb10: or r12, rax
    r12 = t172;

    // 0x18087eb20: add rax, qword ptr [rbp - 0x48]
    rax = t173;

    // 0x18087eb24: mov rdx, rax
    rdx = v5563;

    // 0x18087eb27: mov rax, qword ptr [rbp - 0x70]
    rax = v4386;

    // 0x18087eb2b: mov rcx, rax
    rcx = v5573;

    // 0x18087eb2e: mov r10, qword ptr [rbp - 0x40]
    r10 = v4313;

    // 0x18087eb32: or rcx, r10
    rcx = v5577;

    // 0x18087eb43: mov r11, r13
    r11 = v4885;

    // 0x18087eb4a: mov r14, qword ptr [rbp - 0x58]
    r14 = v2792;

    // 0x18087eb4e: add r15, r14
    r15 = v5605;

    // 0x18087eb69: mov r14, r10
    r14 = v5577;

    // 0x18087eb77: or r14, qword ptr [rbp - 0x28]
    r14 = v4768;

    // 0x18087eb7b: or r14, rax
    r14 = v5573;

    // 0x18087eb7e: mov rbx, r14
    rbx = v5668;

    // 0x18087eb81: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3918;

    // 0x18087eb85: or rbx, rsi
    rbx = v5677;

    // 0x18087ebab: add rcx, r10
    rcx = v5707;

    // 0x18087ebae: mov rax, qword ptr [rbp - 0x18]
    rax = v3824;

    // 0x18087ebba: sub r10, rcx
    r10 = v5703;

    // 0x18087ebc7: add rcx, r10
    rcx = v5742;

    // 0x18087ebd2: or rsi, rax
    rsi = v5717;

    // 0x18087ebd5: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4926;

    // 0x18087ebdc: sub r13, r12
    r13 = t174;

    // 0x18087ebdf: mov rax, r13
    rax = v5776;

    // 0x18087ebe6: mov rdi, r11
    rdi = v5599;

    // 0x18087ebf3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3822;

    // 0x18087ec0b: sub rcx, r12
    rcx = t175;

    // 0x18087ec0e: lea r8, [rax + r12]
    r8 = v5546;

    // 0x18087ec12: sub rcx, rax
    rcx = v5824;

    // 0x18087ec19: add rax, rcx
    rax = v5842;

    // 0x18087ec1c: sub r13, rax
    r13 = v5776;

    // 0x18087ec1f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4978;

    // 0x18087ec26: sub r11, r8
    r11 = t176;

    // 0x18087ec29: lea rax, [r8 + rcx]
    rax = v5832;

    // 0x18087ec2d: sub r11, rcx
    r11 = v5864;

    // 0x18087ec34: add rax, r13
    rax = v5872;

    // 0x18087ec37: sub r11, r13
    r11 = v5874;

    // 0x18087ec3a: mov r13, qword ptr [rbp - 0x10]
    r13 = v5108;

    // 0x18087ec42: add r11, rax
    r11 = v5886;

    // 0x18087ec45: mov rcx, r11
    rcx = v5908;

    // 0x18087ec48: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x18087ec4c: mov rax, qword ptr [rbp - 0x20]
    rax = v5203;

    // 0x18087ec82: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2817;

    // 0x18087ec89: mov rax, qword ptr [rbp - 0xb8]
    rax = v5004;

    // 0x18087ec90: sub r12, rax
    r12 = t177;

    // 0x18087ec97: add r12, rax
    r12 = v5984;

    // 0x18087ec9a: imul eax, r8d
    rax = t178;

    // 0x18087ec9e: xor rax, rcx
    rax = t179;

    // 0x18087eca1: mov r8, rdi
    r8 = v5790;

    // 0x18087ecac: sub rax, rdx
    rax = v6011;

    // 0x18087ecbd: add rax, rcx
    rax = v6035;

    // 0x18087ecc4: or rsi, r14
    rsi = v5668;

    // 0x18087ecc7: or rsi, r8
    rsi = v6018;

    // 0x18087ecca: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4939;

    // 0x18087ecd1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4991;

    // 0x18087ecd8: sub rdx, r8
    rdx = t180;

    // 0x18087ecdf: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5034;

    // 0x18087ece6: sub rdi, r8
    rdi = t181;

    // 0x18087ece9: add r8, rsi
    r8 = v6077;

    // 0x18087ecec: sub rdi, rsi
    rdi = v6093;

    // 0x18087ecef: mov rdx, r13
    rdx = v5902;

    // 0x18087ecf6: add rdi, r8
    rdi = v6101;

    // 0x18087ecfd: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4866;

    // 0x18087ed04: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5062;

    // 0x18087ed0b: sub rsi, rdi
    rsi = v6142;

    // 0x18087ed0e: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4889;

    // 0x18087ed15: sub rsi, r13
    rsi = v6146;

    // 0x18087ed1c: mov r8, qword ptr [rbp - 0x30]
    r8 = v5087;

    // 0x18087ed20: sub r8, r13
    r8 = v6168;

    // 0x18087ed23: sub r8, rsi
    r8 = v6170;

    // 0x18087ed33: add r13, qword ptr [rbp - 0x110]
    r13 = v4824;

    // 0x18087ed3a: add r13, rdi
    r13 = v6196;

    // 0x18087ed3d: add r13, rsi
    r13 = v6204;

    // 0x18087ed51: add rsi, r8
    rsi = v6230;

    // 0x18087ed5b: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4952;

    // 0x18087ed62: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5049;

    // 0x18087ed69: sub r8, rsi
    r8 = t182;

    // 0x18087ed70: mov rdi, rdx
    rdi = v6117;

    // 0x18087ed73: add r8, rsi
    r8 = v6253;

    // 0x18087ed7d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4965;

    // 0x18087ed84: sub rdx, r9
    rdx = t183;

    // 0x18087ed91: add r8, rdx
    r8 = t184;

    // 0x18087ed9e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3822;

    // 0x18087edbb: mov r13b, byte ptr [rbp - 1]
    r13 = t185;

    // 0x18087edbf: or r13b, dl
    r13 = t186;

    // 0x18087edc2: and r13b, bl
    r13 = t187;

    // 0x18087edc5: or r14, rdi
    r14 = v6269;

    // 0x18087edc8: movzx ebx, r13b
    rbx = t188;

    // 0x18087edcc: or rbx, r14
    rbx = v6368;

    // 0x18087edcf: imul r8, rbx
    r8 = t189;

    // 0x18087edd3: add r8, qword ptr [rbp - 0x18]
    r8 = t190;

    // 0x18087eded: add r8, qword ptr [rbp - 0x80]
    r8 = v2817;

    // 0x18087edf1: add r8, rax
    r8 = v6057;

    // 0x18087edf4: sub rcx, rax
    rcx = v6045;

    // 0x18087edfb: add rcx, r8
    rcx = v6414;

    // 0x18087ee0c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5017;

    // 0x18087ee20: imul rax, rbx
    rax = t191;

    // 0x18087ee31: add rcx, rax
    rcx = t192;

    // 0x18087ee3b: mov r8, qword ptr [rbp - 0x88]
    r8 = v5686;

    // 0x18087ee42: sub rsi, r8
    rsi = v6323;

    // 0x18087ee52: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5579;

    // 0x18087ee5a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3379;

    // 0x18087ee5e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4924;

    // 0x18087ee68: sub rcx, r8
    rcx = v6545;

    // 0x18087ee6b: sub rcx, rax
    rcx = v6555;

    // 0x18087ee7b: add rax, r8
    rax = v6517;

    // 0x18087ee88: add rcx, rax
    rcx = v6589;

    // 0x18087ee8b: mov r8, qword ptr [rbp - 0x28]
    r8 = v4768;

    // 0x18087ee93: add rcx, rsi
    rcx = v6591;

    // 0x18087ee9d: mov rax, qword ptr [rbp - 0x98]
    rax = v5615;

    // 0x18087eea4: add rax, qword ptr [rbp - 0x118]
    rax = t193;

    // 0x18087eeab: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5646;

    // 0x18087eeb2: sub rax, rsi
    rax = v6626;

    // 0x18087eeb5: mov rcx, rax
    rcx = v6636;

    // 0x18087eec2: add rax, rcx
    rax = t194;

    // 0x18087eeca: add rdx, rsi
    rdx = v6547;

    // 0x18087eeda: add rcx, rax
    rcx = v6670;

    // 0x18087eee4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5752;

    // 0x18087eee8: sub r10, rdx
    r10 = v5734;

    // 0x18087eef5: add rax, r10
    rax = v6707;

    // 0x18087eefc: sub r10, rax
    r10 = v6699;

    // 0x18087ef09: add rcx, r10
    rcx = v6729;

    // 0x18087ef10: sub r10, rcx
    r10 = v6721;

    // 0x18087ef1d: add rsi, r10
    rsi = v6751;

    // 0x18087ef25: add r15, qword ptr [rbp - 0x58]
    r15 = v5607;

    // 0x18087ef29: add r15, rdx
    r15 = v6765;

    // 0x18087ef2c: add r15, rax
    r15 = v6773;

    // 0x18087ef2f: add r15, rcx
    r15 = v6781;

    // 0x18087ef32: add r15, rsi
    r15 = v6789;

    // 0x18087ef46: mov r12, r11
    r12 = v5918;

    // 0x18087ef50: pop rbp
    rbp = v2057;

    // 0x1803daeed: mov rsp, r12
    rsp = v6823;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5916;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6123;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6234;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6271;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6381;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v6434;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5998;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6498;

    // 0x180043fc2: mov rsi, r8
    rsi = v6857;

    // 0x180043fc5: mov ebp, edx
    rbp = 0x0;

    // 0x180043fc7: mov rbx, rcx
    rbx = v6865;

    // 0x180043fd4: mov rdx, r8
    rdx = v6857;

    // 0x180043fd7: imul rdx, rax
    rdx = t195;

    // 0x180043fdb: mov r15, rdx
    r15 = v7043;

    // 0x180043fde: shr r15, 0x20
    r15 = t196;

    // 0x180043fe2: mov rcx, rdx
    rcx = v7043;

    // 0x180043fe5: shr rcx, 0x3c
    rcx = t197;

    // 0x180043fe9: shr r15, cl
    r15 = t198;

    // 0x180043fec: xor r15, rdx
    r15 = t199;

    // 0x180043fef: imul r15, rax
    r15 = t200;

    // 0x180043ff3: xor r15, r8
    r15 = t201;

    // 0x180043ff6: lea rdi, [rbx + 0x28]
    rdi = t202;

    // 0x180044004: imul rax, r15
    rax = t203;

    // 0x180044012: xor rcx, r8
    rcx = t204;

    // 0x180044015: xor rcx, rax
    rcx = t205;

    // 0x180044022: imul rax, r15
    rax = t206;

    // 0x18004402d: sub r8, rax
    r8 = t207;

    // 0x180044030: mov rdx, rdi
    rdx = v7090;

    // 0x180044033: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee7f = t215;
    *(uint8_t*)0x7fff001fee7e = t216;
    *(uint8_t*)0x7fff001fee7d = t217;
    *(uint8_t*)0x7fff001fee7c = t218;
    *(uint8_t*)0x7fff001fee7b = t219;
    *(uint8_t*)0x7fff001fee7a = t220;
    *(uint8_t*)0x7fff001fee79 = t221;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001feebf = t229;
    *(uint8_t*)0x7fff001feebe = t230;
    *(uint8_t*)0x7fff001feebd = t231;
    *(uint8_t*)0x7fff001feebc = t232;
    *(uint8_t*)0x7fff001feebb = t233;
    *(uint8_t*)0x7fff001feeba = t234;
    *(uint8_t*)0x7fff001feeb9 = t235;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t236;
    *(uint8_t*)0x7fff001feec6 = t237;
    *(uint8_t*)0x7fff001feec5 = t238;
    *(uint8_t*)0x7fff001feec4 = t239;
    *(uint8_t*)0x7fff001feec3 = t240;
    *(uint8_t*)0x7fff001feec2 = t241;
    *(uint8_t*)0x7fff001feec1 = t242;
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
    *(uint8_t*)0x7fff001feee7 = t243;
    *(uint8_t*)0x7fff001feee6 = t244;
    *(uint8_t*)0x7fff001feee5 = t245;
    *(uint8_t*)0x7fff001feee4 = t246;
    *(uint8_t*)0x7fff001feee3 = t247;
    *(uint8_t*)0x7fff001feee2 = t248;
    *(uint8_t*)0x7fff001feee1 = t249;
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
    *(uint8_t*)0x7fff001feeff = t250;
    *(uint8_t*)0x7fff001feefe = t251;
    *(uint8_t*)0x7fff001feefd = t252;
    *(uint8_t*)0x7fff001feefc = t253;
    *(uint8_t*)0x7fff001feefb = t254;
    *(uint8_t*)0x7fff001feefa = t255;
    *(uint8_t*)0x7fff001feef9 = t256;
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
    *(uint8_t*)0x7fff001fef0f = t257;
    *(uint8_t*)0x7fff001fef0e = t258;
    *(uint8_t*)0x7fff001fef0d = t259;
    *(uint8_t*)0x7fff001fef0c = t260;
    *(uint8_t*)0x7fff001fef0b = t261;
    *(uint8_t*)0x7fff001fef0a = t262;
    *(uint8_t*)0x7fff001fef09 = t263;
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
    *(uint8_t*)0x7fff001fef37 = t264;
    *(uint8_t*)0x7fff001fef36 = t265;
    *(uint8_t*)0x7fff001fef35 = t266;
    *(uint8_t*)0x7fff001fef34 = t267;
    *(uint8_t*)0x7fff001fef33 = t268;
    *(uint8_t*)0x7fff001fef32 = t269;
    *(uint8_t*)0x7fff001fef31 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef7f = t278;
    *(uint8_t*)0x7fff001fef7e = t279;
    *(uint8_t*)0x7fff001fef7d = t280;
    *(uint8_t*)0x7fff001fef7c = t281;
    *(uint8_t*)0x7fff001fef7b = t282;
    *(uint8_t*)0x7fff001fef7a = t283;
    *(uint8_t*)0x7fff001fef79 = t284;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t285;
    *(uint8_t*)0x7fff001fefbe = t286;
    *(uint8_t*)0x7fff001fefbd = t287;
    *(uint8_t*)0x7fff001fefbc = t288;
    *(uint8_t*)0x7fff001fefbb = t289;
    *(uint8_t*)0x7fff001fefba = t290;
    *(uint8_t*)0x7fff001fefb9 = t291;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039b305: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ccf58c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ccf59d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18087e276: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18087e29a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xaece0380edb9255e;

    // 0x18087e2ab: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2817;

    // 0x18087e2ed: cmp r10, r8
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x18087e30c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x18087e317: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18087e31e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x335727;

    // 0x18087e33c: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x18087e34b: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3045;

    // 0x18087e352: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2815;

    // 0x18087e356: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x3458ef;

    // 0x18087e44c: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3364;

    // 0x18087e453: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x12;
    *(uint8_t*)0x7fff001fedbe = 0x62;
    *(uint8_t*)0x7fff001fedbd = 0xee;
    *(uint8_t*)0x7fff001fedbc = 0x9a;
    *(uint8_t*)0x7fff001fedbb = 0xc9;
    *(uint8_t*)0x7fff001fedba = 0xe9;
    *(uint8_t*)0x7fff001fedb9 = 0x99;
    *(uint64_t*)0x7fff001fedb8 = v3379;

    // 0x18087e4a3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xee4878b15ab1fd6;

    // 0x18087e4b0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3493;

    // 0x18087e4c5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe4dc4f2368e3bf97;

    // 0x18087e4c8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18087e4d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe4dc4f2368e3bf98;

    // 0x18087e558: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x18087e5d2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3824;

    // 0x18087e5f3: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t292;
    *(uint8_t*)0x7fff001fee2f = t292;

    // 0x18087e61f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3918;

    // 0x18087e62d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t293;
    *(uint8_t*)0x7fff001fedee = t294;
    *(uint8_t*)0x7fff001feded = t295;
    *(uint8_t*)0x7fff001fedec = t296;
    *(uint8_t*)0x7fff001fedeb = t297;
    *(uint8_t*)0x7fff001fedea = t298;
    *(uint8_t*)0x7fff001fede9 = t299;
    *(uint64_t*)0x7fff001fede8 = v3947;

    // 0x18087e657: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcbc6f35aac0d8902;

    // 0x18087e65a: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x7b;
    *(uint8_t*)0x7fff001fedce = 0xe9;
    *(uint8_t*)0x7fff001fedcd = 0xad;
    *(uint8_t*)0x7fff001fedcc = 0x47;
    *(uint8_t*)0x7fff001fedcb = 0xe1;
    *(uint8_t*)0x7fff001fedca = 0xc1;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v3822;

    // 0x18087e75c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4313;

    // 0x18087e796: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4386;

    // 0x18087e7a4: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t300;
    *(uint8_t*)0x7fff001fed1e = t301;
    *(uint8_t*)0x7fff001fed1d = t302;
    *(uint8_t*)0x7fff001fed1c = t303;
    *(uint8_t*)0x7fff001fed1b = t304;
    *(uint8_t*)0x7fff001fed1a = t305;
    *(uint8_t*)0x7fff001fed19 = t306;
    *(uint64_t*)0x7fff001fed18 = v4417;

    // 0x18087e8d7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4768;

    // 0x18087e912: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x37;
    *(uint8_t*)0x7fff001fed26 = 0xf5;
    *(uint8_t*)0x7fff001fed25 = 0x8;
    *(uint8_t*)0x7fff001fed24 = 0x15;
    *(uint8_t*)0x7fff001fed23 = 0x58;
    *(uint8_t*)0x7fff001fed22 = 0xa6;
    *(uint8_t*)0x7fff001fed21 = 0xb3;
    *(uint64_t*)0x7fff001fed20 = v4824;

    // 0x18087e93a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t307;
    *(uint8_t*)0x7fff001fed3e = t308;
    *(uint8_t*)0x7fff001fed3d = t309;
    *(uint8_t*)0x7fff001fed3c = t310;
    *(uint8_t*)0x7fff001fed3b = t311;
    *(uint8_t*)0x7fff001fed3a = t312;
    *(uint8_t*)0x7fff001fed39 = t313;
    *(uint64_t*)0x7fff001fed38 = v4866;

    // 0x18087e94f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4889;

    // 0x18087e969: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t314;
    *(uint8_t*)0x7fff001fed8e = t315;
    *(uint8_t*)0x7fff001fed8d = t316;
    *(uint8_t*)0x7fff001fed8c = t317;
    *(uint8_t*)0x7fff001fed8b = t318;
    *(uint8_t*)0x7fff001fed8a = t319;
    *(uint8_t*)0x7fff001fed89 = t320;
    *(uint64_t*)0x7fff001fed88 = v4926;

    // 0x18087e974: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t321;
    *(uint8_t*)0x7fff001fed56 = t322;
    *(uint8_t*)0x7fff001fed55 = t323;
    *(uint8_t*)0x7fff001fed54 = t324;
    *(uint8_t*)0x7fff001fed53 = t325;
    *(uint8_t*)0x7fff001fed52 = t326;
    *(uint8_t*)0x7fff001fed51 = t327;
    *(uint64_t*)0x7fff001fed50 = v4939;

    // 0x18087e982: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t328;
    *(uint8_t*)0x7fff001fed36 = t329;
    *(uint8_t*)0x7fff001fed35 = t330;
    *(uint8_t*)0x7fff001fed34 = t331;
    *(uint8_t*)0x7fff001fed33 = t332;
    *(uint8_t*)0x7fff001fed32 = t333;
    *(uint8_t*)0x7fff001fed31 = t334;
    *(uint64_t*)0x7fff001fed30 = v4952;

    // 0x18087e990: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t335;
    *(uint8_t*)0x7fff001fed2e = t336;
    *(uint8_t*)0x7fff001fed2d = t337;
    *(uint8_t*)0x7fff001fed2c = t338;
    *(uint8_t*)0x7fff001fed2b = t339;
    *(uint8_t*)0x7fff001fed2a = t340;
    *(uint8_t*)0x7fff001fed29 = t341;
    *(uint64_t*)0x7fff001fed28 = v4965;

    // 0x18087e99e: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t342;
    *(uint8_t*)0x7fff001fed86 = t343;
    *(uint8_t*)0x7fff001fed85 = t344;
    *(uint8_t*)0x7fff001fed84 = t345;
    *(uint8_t*)0x7fff001fed83 = t346;
    *(uint8_t*)0x7fff001fed82 = t347;
    *(uint8_t*)0x7fff001fed81 = t348;
    *(uint64_t*)0x7fff001fed80 = v4978;

    // 0x18087e9ac: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t349;
    *(uint8_t*)0x7fff001fed5e = t350;
    *(uint8_t*)0x7fff001fed5d = t351;
    *(uint8_t*)0x7fff001fed5c = t352;
    *(uint8_t*)0x7fff001fed5b = t353;
    *(uint8_t*)0x7fff001fed5a = t354;
    *(uint8_t*)0x7fff001fed59 = t355;
    *(uint64_t*)0x7fff001fed58 = v4991;

    // 0x18087e9ba: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t356;
    *(uint8_t*)0x7fff001fed7e = t357;
    *(uint8_t*)0x7fff001fed7d = t358;
    *(uint8_t*)0x7fff001fed7c = t359;
    *(uint8_t*)0x7fff001fed7b = t360;
    *(uint8_t*)0x7fff001fed7a = t361;
    *(uint8_t*)0x7fff001fed79 = t362;
    *(uint64_t*)0x7fff001fed78 = v5004;

    // 0x18087e9c8: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5017;

    // 0x18087e9db: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5034;

    // 0x18087e9ea: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5049;

    // 0x18087e9f6: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5062;

    // 0x18087ea08: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xc8;
    *(uint8_t*)0x7fff001fee06 = 0xa;
    *(uint8_t*)0x7fff001fee05 = 0xf7;
    *(uint8_t*)0x7fff001fee04 = 0xea;
    *(uint8_t*)0x7fff001fee03 = 0xa7;
    *(uint8_t*)0x7fff001fee02 = 0x59;
    *(uint8_t*)0x7fff001fee01 = 0x4c;
    *(uint64_t*)0x7fff001fee00 = v5087;

    // 0x18087ea11: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5108;

    // 0x18087ea2b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x13;
    *(uint8_t*)0x7fff001fed96 = 0xaa;
    *(uint8_t*)0x7fff001fed95 = 0x1d;
    *(uint8_t*)0x7fff001fed94 = 0xf7;
    *(uint8_t*)0x7fff001fed93 = 0x56;
    *(uint8_t*)0x7fff001fed92 = 0x76;
    *(uint8_t*)0x7fff001fed91 = 0xa8;
    *(uint64_t*)0x7fff001fed90 = v4924;

    // 0x18087ea4f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x45;
    *(uint8_t*)0x7fff001fee16 = 0x32;
    *(uint8_t*)0x7fff001fee15 = 0x41;
    *(uint8_t*)0x7fff001fee14 = 0xcf;
    *(uint8_t*)0x7fff001fee13 = 0xfc;
    *(uint8_t*)0x7fff001fee12 = 0xf8;
    *(uint8_t*)0x7fff001fee11 = 0xb4;
    *(uint64_t*)0x7fff001fee10 = v5203;

    // 0x18087ea58: mov eax, r15d
    *(bytes<0>*)<sym> = t363;

    // 0x18087ea5b: and eax, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x18087ea5d: add eax, eax
    *(bytes<0>*)<sym> = t365;

    // 0x18087ea5f: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t366;

    // 0x18087ea68: and edx, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x18087ea6a: neg eax
    *(bytes<0>*)<sym> = t368;

    // 0x18087ea6c: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t369;

    // 0x18087ea70: add r9d, 0x24f9d27f
    *(bytes<0>*)<sym> = t370;

    // 0x18087ea77: and r9d, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x18087ea88: and edi, 0x85aa2d2
    *(bytes<0>*)<sym> = t372;

    // 0x18087ea90: cmp edx, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x18087ea97: cmp r9d, edx
    *(bytes<0>*)<sym> = t374;

    // 0x18087ea9d: add r8d, eax
    *(bytes<0>*)<sym> = t375;

    // 0x18087eaa5: lea edx, [r8 + rsi]
    *(bytes<0>*)<sym> = t376;

    // 0x18087eaac: and r10d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x18087eaaf: sub edx, edi
    *(bytes<0>*)<sym> = t378;

    // 0x18087eab1: sub edx, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x18087eab6: and r11d, ebx
    *(bytes<0>*)<sym> = t380;

    // 0x18087eacb: cmp r10d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x18087ead1: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t382;

    // 0x18087eae1: cmp r11d, r10d
    *(bytes<0>*)<sym> = t383;

    // 0x18087eae7: or edi, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x18087eb09: movzx eax, al
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x18087eb35: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5579;

    // 0x18087eb55: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xed;
    *(uint8_t*)0x7fff001fed9e = 0x9d;
    *(uint8_t*)0x7fff001fed9d = 0x11;
    *(uint8_t*)0x7fff001fed9c = 0x66;
    *(uint8_t*)0x7fff001fed9b = 0xb6;
    *(uint8_t*)0x7fff001fed9a = 0x16;
    *(uint8_t*)0x7fff001fed99 = 0x1c;
    *(uint64_t*)0x7fff001fed98 = v5615;

    // 0x18087eb70: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5646;

    // 0x18087eb8c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5686;

    // 0x18087ebb6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5719;

    // 0x18087ebce: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5752;

    // 0x18087ec07: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xc0;
    *(uint8_t*)0x7fff001fee1e = 0xf7;
    *(uint8_t*)0x7fff001fee1d = 0x68;
    *(uint8_t*)0x7fff001fee1c = 0x80;
    *(uint8_t*)0x7fff001fee1b = 0x78;
    *(uint8_t*)0x7fff001fee1a = 0x35;
    *(uint8_t*)0x7fff001fee19 = 0x5;
    *(uint64_t*)0x7fff001fee18 = v5805;

    // 0x18087ec50: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = 0x45;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0x41;
    *(uint8_t*)0x7fff001fee44 = 0xcf;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0xf8;
    *(uint8_t*)0x7fff001fee41 = 0xb4;
    *(uint64_t*)0x7fff001fee40 = v5920;

    // 0x18087ec53: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t387;
    *(uint8_t*)0x7fff001fee7e = t388;
    *(uint8_t*)0x7fff001fee7d = t389;
    *(uint8_t*)0x7fff001fee7c = t390;
    *(uint8_t*)0x7fff001fee7b = t391;
    *(uint8_t*)0x7fff001fee7a = t392;
    *(uint8_t*)0x7fff001fee79 = t393;
    *(uint64_t*)0x7fff001fee78 = v5916;

    // 0x18087ec9a: imul eax, r8d
    *(bytes<0>*)<sym> = t394;

    // 0x18087eca8: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6020;

    // 0x18087ecf9: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t395;
    *(uint8_t*)0x7fff001feebe = t396;
    *(uint8_t*)0x7fff001feebd = t397;
    *(uint8_t*)0x7fff001feebc = t398;
    *(uint8_t*)0x7fff001feebb = t399;
    *(uint8_t*)0x7fff001feeba = t400;
    *(uint8_t*)0x7fff001feeb9 = t401;
    *(uint64_t*)0x7fff001feeb8 = v6123;

    // 0x18087ed54: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6234;

    // 0x18087ed76: mov qword ptr [r11 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t402;
    *(uint8_t*)0x7fff001feee6 = t403;
    *(uint8_t*)0x7fff001feee5 = t404;
    *(uint8_t*)0x7fff001feee4 = t405;
    *(uint8_t*)0x7fff001feee3 = t406;
    *(uint8_t*)0x7fff001feee2 = t407;
    *(uint8_t*)0x7fff001feee1 = t408;
    *(uint64_t*)0x7fff001feee0 = v6271;

    // 0x18087edc8: movzx ebx, r13b
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x18087edd7: mov qword ptr [r11 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t411;
    *(uint8_t*)0x7fff001fef0e = t412;
    *(uint8_t*)0x7fff001fef0d = t413;
    *(uint8_t*)0x7fff001fef0c = t414;
    *(uint8_t*)0x7fff001fef0b = t415;
    *(uint8_t*)0x7fff001fef0a = t416;
    *(uint8_t*)0x7fff001fef09 = t417;
    *(uint64_t*)0x7fff001fef08 = v6381;

    // 0x18087edfe: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6434;

    // 0x18087ee05: mov qword ptr [r11 + 0x178], r12
    *(uint8_t*)0x7fff001fefbf = t418;
    *(uint8_t*)0x7fff001fefbe = t419;
    *(uint8_t*)0x7fff001fefbd = t420;
    *(uint8_t*)0x7fff001fefbc = t421;
    *(uint8_t*)0x7fff001fefbb = t422;
    *(uint8_t*)0x7fff001fefba = t423;
    *(uint8_t*)0x7fff001fefb9 = t424;
    *(uint64_t*)0x7fff001fefb8 = v5998;

    // 0x18087ee34: mov qword ptr [r11 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t425;
    *(uint8_t*)0x7fff001fefd6 = t426;
    *(uint8_t*)0x7fff001fefd5 = t427;
    *(uint8_t*)0x7fff001fefd4 = t428;
    *(uint8_t*)0x7fff001fefd3 = t429;
    *(uint8_t*)0x7fff001fefd2 = t430;
    *(uint8_t*)0x7fff001fefd1 = t431;
    *(uint64_t*)0x7fff001fefd0 = v6498;

    // 0x18087ee96: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6605;

    // 0x18087eedd: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6678;

    // 0x1803daef0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x1803daef5;

    // 0x1803daefd: call 0x180043fb2
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1803daf02;

    // 0x180043fb2: push r15
    *(uint8_t*)0x7fff001feff7 = t432;
    *(uint8_t*)0x7fff001feff6 = t433;
    *(uint8_t*)0x7fff001feff5 = t434;
    *(uint8_t*)0x7fff001feff4 = t435;
    *(uint8_t*)0x7fff001feff3 = t436;
    *(uint8_t*)0x7fff001feff2 = t437;
    *(uint8_t*)0x7fff001feff1 = t438;
    *(uint64_t*)0x7fff001feff0 = v6873;

    // 0x180043fb4: push r14
    *(uint8_t*)0x7fff001fefef = t439;
    *(uint8_t*)0x7fff001fefee = t440;
    *(uint8_t*)0x7fff001fefed = t441;
    *(uint8_t*)0x7fff001fefec = t442;
    *(uint8_t*)0x7fff001fefeb = t443;
    *(uint8_t*)0x7fff001fefea = t444;
    *(uint8_t*)0x7fff001fefe9 = t445;
    *(uint64_t*)0x7fff001fefe8 = v6877;

    // 0x180043fb6: push r13
    *(uint8_t*)0x7fff001fefe7 = t446;
    *(uint8_t*)0x7fff001fefe6 = t447;
    *(uint8_t*)0x7fff001fefe5 = t448;
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v6897;

    // 0x180043fb8: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6887;

    // 0x180043fba: push rsi
    *(uint8_t*)0x7fff001fefd7 = t453;
    *(uint8_t*)0x7fff001fefd6 = t454;
    *(uint8_t*)0x7fff001fefd5 = t455;
    *(uint8_t*)0x7fff001fefd4 = t456;
    *(uint8_t*)0x7fff001fefd3 = t457;
    *(uint8_t*)0x7fff001fefd2 = t458;
    *(uint8_t*)0x7fff001fefd1 = t459;
    *(uint64_t*)0x7fff001fefd0 = v6893;

    // 0x180043fbb: push rdi
    *(uint8_t*)0x7fff001fefcf = t460;
    *(uint8_t*)0x7fff001fefce = t461;
    *(uint8_t*)0x7fff001fefcd = t462;
    *(uint8_t*)0x7fff001fefcc = t463;
    *(uint8_t*)0x7fff001fefcb = t464;
    *(uint8_t*)0x7fff001fefca = t465;
    *(uint8_t*)0x7fff001fefc9 = t466;
    *(uint64_t*)0x7fff001fefc8 = v6851;

    // 0x180043fbc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t467;
    *(uint8_t*)0x7fff001fefc6 = t468;
    *(uint8_t*)0x7fff001fefc5 = t469;
    *(uint8_t*)0x7fff001fefc4 = t470;
    *(uint8_t*)0x7fff001fefc3 = t471;
    *(uint8_t*)0x7fff001fefc2 = t472;
    *(uint8_t*)0x7fff001fefc1 = t473;
    *(uint64_t*)0x7fff001fefc0 = v6907;

    // 0x180043fbd: push rbx
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
    *(uint64_t*)0x7fff001fefb8 = v6885;

    // 0x180044033: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0x40;
    *(uint64_t*)0x7fff001fef88 = 0x180044036;

    // 0xf6247a9f4e89f336: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t481;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t481;

    // 0xf6247a9f4e89f338: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t482;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t482;

    // 0xf6247a9f4e89f33a: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t483;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t483;

    // 0xf6247a9f4e89f33c: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t484;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t484;

    // 0xf6247a9f4e89f33e: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t485;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t485;

    // 0xf6247a9f4e89f340: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t486;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t486;

    // 0xf6247a9f4e89f342: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t487;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t487;

    // 0xf6247a9f4e89f344: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t488;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t488;

    // 0xf6247a9f4e89f346: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t489;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t489;

    // 0xf6247a9f4e89f348: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t490;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t490;

    // 0xf6247a9f4e89f34a: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t491;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t491;

    // 0xf6247a9f4e89f34c: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t492;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t492;

    // 0xf6247a9f4e89f34e: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t493;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t493;

    // 0xf6247a9f4e89f350: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t494;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t494;

    // 0xf6247a9f4e89f352: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t495;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t495;

    // 0xf6247a9f4e89f354: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t496;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t496;

    // 0xf6247a9f4e89f356: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t497;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t497;

    // 0xf6247a9f4e89f358: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t498;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t498;

    // 0xf6247a9f4e89f35a: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t499;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t499;

    // 0xf6247a9f4e89f35c: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t500;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t500;

    // 0xf6247a9f4e89f35e: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t501;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t501;

    // 0xf6247a9f4e89f360: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t502;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t502;

    // 0xf6247a9f4e89f362: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t503;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t503;

    // 0xf6247a9f4e89f364: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t504;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t504;

    // 0xf6247a9f4e89f366: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t505;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t505;

    // 0xf6247a9f4e89f368: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t506;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t506;

    // 0xf6247a9f4e89f36a: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t507;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t507;

    // 0xf6247a9f4e89f36c: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t508;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t508;

    // 0xf6247a9f4e89f36e: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t509;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t509;

    // 0xf6247a9f4e89f370: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t510;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t510;

    // 0xf6247a9f4e89f372: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t511;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t511;

    // 0xf6247a9f4e89f374: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t512;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t512;

    // 0xf6247a9f4e89f376: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t513;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t513;

    // 0xf6247a9f4e89f378: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t514;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t514;

    // 0xf6247a9f4e89f37a: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t515;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t515;

    // 0xf6247a9f4e89f37c: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t516;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t516;

    // 0xf6247a9f4e89f37e: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t517;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t517;

    // 0xf6247a9f4e89f380: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t518;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t518;

    // 0xf6247a9f4e89f382: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t519;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t519;

    // 0xf6247a9f4e89f384: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t520;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t520;

    // 0xf6247a9f4e89f386: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t521;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t521;

    // 0xf6247a9f4e89f388: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t522;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t522;

    // 0xf6247a9f4e89f38a: add byte ptr [rax], al
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t523;
    *(uint8_t*)0xf2a1bfdf6a9ff5d9 = t523;
```
