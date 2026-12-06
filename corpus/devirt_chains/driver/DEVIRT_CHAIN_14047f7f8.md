# Devirtualized pseudocode — chain driver_14047f7f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047f7f8` |
| seed | `0xa39789111873ad31` |
| insns_emulated | `3502` |
| expected_insns | `811` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf6088e6ccb0f6f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 799 |
| raw mem_writes | 6279 |
| stmts after lifting | 1958 |
| constant-only writes before fold | 983 |
| constant-only writes after fold  | 983 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 407 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x1da4ffe16812a112
   rcx = 0xb7056d8c4fd0c2ff
   rdx = 0xaf6088e6ccb0e2a0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xaf6088e6ccb0f6f6
```

## CSE common sub-expressions

```
    t1 = (v3529 ^ v3527)
    t2 = (v3531 * v3527)
    t3 = (v3542 >> 0x3c)
    t4 = (v3551 >> 0x20)
    t5 = (v3553 >> (zext<64>(extract<7:0>(v3544)) & 0x3f))
    t6 = (v3569 ^ v3567)
    t7 = (v3571 * v3567)
    t8 = (v3582 >> 0x3c)
    t9 = (v3591 >> 0x20)
   t10 = (v3593 >> (zext<64>(extract<7:0>(v3584)) & 0x3f))
   t11 = (v3560 ^ v3538)
   t12 = (v3607 * v3527)
   t13 = (v3600 ^ v3578)
   t14 = (v3618 * v3567)
   t15 = (v3614 ^ v3625)
   t16 = (v3636 ^ v3629)
   t17 = (v3647 ^ v3645)
   t18 = (v3649 * v3645)
   t19 = (v3660 >> 0x3c)
   t20 = (v3669 >> 0x20)
   t21 = (v3671 >> (zext<64>(extract<7:0>(v3662)) & 0x3f))
   t22 = (v3678 ^ v3656)
   t23 = (v3685 * v3645)
   t24 = (v3692 ^ v3625)
   t25 = (v3703 ^ v3696)
   t26 = (v3714 ^ v3712)
   t27 = (v3716 * v3712)
   t28 = (v3727 >> 0x3c)
   t29 = (v3736 >> 0x20)
   t30 = (v3738 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t31 = (v3705 | v3638)
   t32 = (v3745 ^ v3723)
   t33 = (v3759 * v3712)
   t34 = (v3766 ^ v3625)
   t35 = (v3777 ^ v3770)
   t36 = (v3779 | v3752)
   t37 = concat(0x0, ((v3829 == 1) ? 0x1 : 0x0))
   t38 = (v3857 ^ v3855)
   t39 = (v3870 * v3855)
   t40 = (v3881 >> 0x3c)
   t41 = (v3890 >> 0x20)
   t42 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t43 = (v3899 ^ v3877)
   t44 = (v3906 * v3855)
   t45 = (v3913 ^ v3625)
   t46 = (v3953 + v3945)
   t47 = (v4005 ^ v4003)
   t48 = (v4007 * v4003)
   t49 = (v4018 >> 0x3c)
   t50 = (v4027 >> 0x20)
   t51 = (v4029 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t52 = (v4036 ^ v4014)
   t53 = (v4052 ^ v4050)
   t54 = (v4054 * v4050)
   t55 = (v4065 >> 0x3c)
   t56 = (v4074 >> 0x20)
   t57 = (v4076 >> (zext<64>(extract<7:0>(v4067)) & 0x3f))
   t58 = (v4043 * v4003)
   t59 = (v4083 ^ v4061)
   t60 = (v4094 * v4050)
   t61 = (v4090 ^ v4101)
   t62 = (v4114 ^ v4112)
   t63 = (v4116 * v4112)
   t64 = (v4127 >> 0x3c)
   t65 = (v4136 >> 0x20)
   t66 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t67 = (v4152 ^ v4105)
   t68 = (v4145 ^ v4123)
   t69 = (v4174 * v4112)
   t70 = (v4181 ^ v4101)
   t71 = (v4192 ^ v4185)
   t72 = (v4261 | v4194)
   t73 = concat(extract<63:8>(v4194), ((v4268 == 1) ? 0x1 : 0x0))
   t74 = (v4274 ^ v4272)
   t75 = (v4276 * v4272)
   t76 = (v4287 >> 0x3c)
   t77 = (v4296 >> 0x20)
   t78 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t79 = (v4305 ^ v4283)
   t80 = (v4312 * v4272)
   t81 = concat(extract<63:8>(v4194), 0x0)
   t82 = (v4319 ^ v4101)
   t83 = (v4337 ^ v4330)
   t84 = concat(0x0, ((v4351 == 1) ? 0x1 : 0x0))
   t85 = (v4001 ^ v4368)
   t86 = (v4370 * v4368)
   t87 = (v4381 >> 0x3c)
   t88 = (v4390 >> 0x20)
   t89 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
   t90 = (v4399 ^ v4377)
   t91 = (v4428 * v4368)
   t92 = (v4435 ^ v4101)
   t93 = (v4484 * v3514)
   t94 = (v4492 ^ v4490)
   t95 = (v4494 * v4490)
   t96 = (v4505 >> 0x3c)
   t97 = (v4514 >> 0x20)
   t98 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t99 = (v4530 + v4465)
  t100 = (v4523 ^ v4501)
  t101 = (v4540 * v4490)
  t102 = (v4553 ^ v4551)
  t103 = (v4555 * v4551)
  t104 = (v4566 >> 0x3c)
  t105 = (v4575 >> 0x20)
  t106 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
  t107 = (v4584 ^ v4562)
  t108 = (v4591 * v4551)
  t109 = (v4598 ^ v4547)
  t110 = (v4611 ^ v4609)
  t111 = (v4624 * v4609)
  t112 = (v4635 >> 0x3c)
  t113 = (v4644 >> 0x20)
  t114 = (v4646 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
  t115 = (v4660 ^ v4602)
  t116 = (v4653 ^ v4631)
  t117 = (v4669 * v4609)
  t118 = (v4676 ^ v4547)
  t119 = (v4687 ^ v4680)
  t120 = (v4689 | v4662)
  t121 = (v4705 ^ v4703)
  t122 = (v4707 * v4703)
  t123 = (v4718 >> 0x3c)
  t124 = (v4727 >> 0x20)
  t125 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
  t126 = (v4736 ^ v4714)
  t127 = (v4743 * v4703)
  t128 = (v4750 ^ v4547)
  t129 = (v4761 ^ v4754)
  t130 = (v4763 | v4696)
  t131 = concat(0x0, ((v4834 == 1) ? 0x1 : 0x0))
  t132 = (v4954 ^ v4952)
  t133 = (v4956 * v4952)
  t134 = (v4967 >> 0x3c)
  t135 = (v4976 >> 0x20)
  t136 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
  t137 = (v4985 ^ v4963)
  t138 = (v5027 * v4952)
  t139 = (v5034 ^ v4547)
  t140 = (v5088 + v5080)
  t141 = zext<?>(v5157)
  t142 = zext<?>(v5160)
  t143 = zext<?>(v5168)
  t144 = zext<?>(v5177)
  t145 = zext<?>(v5182)
  t146 = (v5191 >> 0x1d)
  t147 = (v5200 >> 0x1d)
  t148 = zext<?>(v5209)
  t149 = (v5217 - v4853)
  t150 = zext<?>(v5271)
  t151 = zext<?>(v5274)
  t152 = zext<?>(v5282)
  t153 = zext<?>(v5290)
  t154 = (v5298 >> 0x1e)
  t155 = zext<?>(v5307)
  t156 = zext<?>(v5310)
  t157 = (v5318 >> 0x1e)
  t158 = zext<?>(v5327)
  t159 = concat(0x0, (((~(v5345) & ~(v5349)) == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5370)
  t162 = zext<?>(v5381)
  t163 = zext<?>(v5389)
  t164 = zext<?>(v5398)
  t165 = zext<?>(v5407)
  t166 = (v5399 << 0x1e)
  t167 = (v5291 | v5415)
  t168 = (v4866 >> 0x3b)
  t169 = (v4851 >> 0x3b)
  t170 = zext<?>(v5447)
  t171 = (v5429 >> 0x3c)
  t172 = (v5438 >> 0x3c)
  t173 = concat(extract<63:8>(v5311), (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v5479)
  t175 = concat(extract<63:8>(v5440), ((v5493 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, ((((~(v5345) & ~(v5349)) == 1) ? 0x1 : 0x0) & ((v5493 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, (((((~(v5345) & ~(v5349)) == 1) ? 0x1 : 0x0) & ((v5493 == 1) ? 0x1 : 0x0)) | (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0)))
  t178 = concat(extract<63:8>(v5408), (((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5521)
  t180 = zext<?>(v5530)
  t181 = concat(extract<63:8>(v5311), ((v5544 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, ((((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, (((((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)) | (((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, ((((((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)) | (((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5447)))
  t185 = concat(extract<63:8>(v5462), (extract<7:0>(v5462) + extract<7:0>(v5455)))
  t186 = concat(extract<63:8>(v5462), ((extract<7:0>(v5462) + extract<7:0>(v5455)) + (((((~(v5345) & ~(v5349)) == 1) ? 0x1 : 0x0) & ((v5493 == 1) ? 0x1 : 0x0)) | (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0))))
  t187 = concat(extract<63:8>(v5462), (((extract<7:0>(v5462) + extract<7:0>(v5455)) + (((((~(v5345) & ~(v5349)) == 1) ? 0x1 : 0x0) & ((v5493 == 1) ? 0x1 : 0x0)) | (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0))) - ((((((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)) | (((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5447))))
  t188 = (v5594 & v5422)
  t189 = zext<?>(v5604)
  t190 = (v5605 << 0x3c)
  t191 = (v5596 - v5614)
  t192 = (v5616 + v5607)
  t193 = (v5781 | v4154)
  t194 = (v5794 - v5796)
  t195 = (v5783 | v4194)
  t196 = concat(extract<63:8>(v5311), ((v5820 == 0) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v5311), (((v5820 == 0) ? 0x1 : 0x0) | 0x1))
  t198 = concat(extract<63:8>(v5311), ((((v5820 == 0) ? 0x1 : 0x0) | 0x1) & 0xcf))
  t199 = zext<?>(v5839)
  t200 = (v5842 * v5798)
  t201 = (v5849 + v5796)
  t202 = zext<?>(v5863)
  t203 = zext<?>(v5866)
  t204 = zext<?>(v5874)
  t205 = zext<?>(v5883)
  t206 = zext<?>(v5888)
  t207 = zext<?>(v5896)
  t208 = zext<?>(v5905)
  t209 = zext<?>(v5908)
  t210 = zext<?>(v5917)
  t211 = (v5925 >> 0x18)
  t212 = (v5934 >> 0x17)
  t213 = zext<?>(v5943)
  t214 = concat(0x0, ((v5960 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, (((~(v5977) & ~(v5981)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v5985)
  t217 = zext<?>(v5996)
  t218 = zext<?>(v6001)
  t219 = zext<?>(v6009)
  t220 = zext<?>(v6018)
  t221 = zext<?>(v6027)
  t222 = (v6019 << 0x18)
  t223 = (v5918 | v6035)
  t224 = (v6049 >> 0x30)
  t225 = (v5861 >> 0x2f)
  t226 = zext<?>(v6065)
  t227 = concat(0x0, ((v6085 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6089)
  t229 = concat(0x0, ((v6106 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6114)
  t231 = zext<?>(v6122)
  t232 = zext<?>(v6131)
  t233 = concat(0x0, ((v6152 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v6156)
  t235 = concat(0x0, (((~(v6173) & ~(v6177)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v6235)
  t237 = zext<?>(v6243)
  t238 = zext<?>(v6251)
  t239 = zext<?>(v6260)
  t240 = (v6269 & v6042)
  t241 = zext<?>(v6278)
  t242 = (v6279 << 0x30)
  t243 = (v6271 | v6287)
  t244 = (v6309 * v6311)
  t245 = -(v6294)
  t246 = (v6313 + v6323)
  t247 = (v6339 * v6311)
  t248 = (v6345 * v6311)
  t249 = (v6311 + v6323)
  t250 = (v6341 + v6323)
  t251 = (v6347 + v6323)
  t252 = (v6524 + v6532)
  t253 = (v6540 * v6532)
  t254 = (v6546 + v6524)
  t255 = (v6542 + v6524)
  t256 = (v6667 + v3917)
  t257 = (v6657 + v5038)
  t258 = (v6703 + v6695)
  t259 = (v7053 * v7051)
  t260 = (v7059 >> 0x20)
  t261 = (v7068 >> 0x3c)
  t262 = (v7061 >> (zext<64>(extract<7:0>(v7070)) & 0x3f))
  t263 = (v7077 ^ v7055)
  t264 = (v7084 * v7051)
  t265 = (v7091 ^ v6995)
  t266 = concat(extract<63:8>(v6989), 0x0)
  t267 = (v7106 * v7095)
  t268 = (v7112 ^ v6995)
  t269 = (v7114 ^ v7108)
  t270 = (v7128 * v7095)
  t271 = (v7134 - v7130)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v3514)
  t357 = extract<55:48>(v3514)
  t358 = extract<47:40>(v3514)
  t359 = extract<39:32>(v3514)
  t360 = extract<31:24>(v3514)
  t361 = extract<23:16>(v3514)
  t362 = extract<15:8>(v3514)
  t363 = extract<63:56>(v3917)
  t364 = extract<55:48>(v3917)
  t365 = extract<47:40>(v3917)
  t366 = extract<39:32>(v3917)
  t367 = extract<31:24>(v3917)
  t368 = extract<23:16>(v3917)
  t369 = extract<15:8>(v3917)
  t370 = extract<63:56>(v4154)
  t371 = extract<55:48>(v4154)
  t372 = extract<47:40>(v4154)
  t373 = extract<39:32>(v4154)
  t374 = extract<31:24>(v4154)
  t375 = extract<23:16>(v4154)
  t376 = extract<15:8>(v4154)
  t377 = extract<63:56>(v4194)
  t378 = extract<55:48>(v4194)
  t379 = extract<47:40>(v4194)
  t380 = extract<39:32>(v4194)
  t381 = extract<31:24>(v4194)
  t382 = extract<23:16>(v4194)
  t383 = extract<15:8>(v4194)
  t384 = extract<63:56>(v4346)
  t385 = extract<55:48>(v4346)
  t386 = extract<47:40>(v4346)
  t387 = extract<39:32>(v4346)
  t388 = extract<31:24>(v4346)
  t389 = extract<23:16>(v4346)
  t390 = extract<15:8>(v4346)
  t391 = extract<63:56>(v4486)
  t392 = extract<55:48>(v4486)
  t393 = extract<47:40>(v4486)
  t394 = extract<39:32>(v4486)
  t395 = extract<31:24>(v4486)
  t396 = extract<23:16>(v4486)
  t397 = extract<15:8>(v4486)
  t398 = extract<63:56>(v4853)
  t399 = extract<55:48>(v4853)
  t400 = extract<47:40>(v4853)
  t401 = extract<39:32>(v4853)
  t402 = extract<31:24>(v4853)
  t403 = extract<23:16>(v4853)
  t404 = extract<15:8>(v4853)
  t405 = extract<63:56>(v4868)
  t406 = extract<55:48>(v4868)
  t407 = extract<47:40>(v4868)
  t408 = extract<39:32>(v4868)
  t409 = extract<31:24>(v4868)
  t410 = extract<23:16>(v4868)
  t411 = extract<15:8>(v4868)
  t412 = extract<63:56>(v4881)
  t413 = extract<55:48>(v4881)
  t414 = extract<47:40>(v4881)
  t415 = extract<39:32>(v4881)
  t416 = extract<31:24>(v4881)
  t417 = extract<23:16>(v4881)
  t418 = extract<15:8>(v4881)
  t419 = extract<63:56>(v4894)
  t420 = extract<55:48>(v4894)
  t421 = extract<47:40>(v4894)
  t422 = extract<39:32>(v4894)
  t423 = extract<31:24>(v4894)
  t424 = extract<23:16>(v4894)
  t425 = extract<15:8>(v4894)
  t426 = extract<63:56>(v4924)
  t427 = extract<55:48>(v4924)
  t428 = extract<47:40>(v4924)
  t429 = extract<39:32>(v4924)
  t430 = extract<31:24>(v4924)
  t431 = extract<23:16>(v4924)
  t432 = extract<15:8>(v4924)
  t433 = extract<63:56>(v4937)
  t434 = extract<55:48>(v4937)
  t435 = extract<47:40>(v4937)
  t436 = extract<39:32>(v4937)
  t437 = extract<31:24>(v4937)
  t438 = extract<23:16>(v4937)
  t439 = extract<15:8>(v4937)
  t440 = extract<63:56>(v5038)
  t441 = extract<55:48>(v5038)
  t442 = extract<47:40>(v5038)
  t443 = extract<39:32>(v5038)
  t444 = extract<31:24>(v5038)
  t445 = extract<23:16>(v5038)
  t446 = extract<15:8>(v5038)
  t447 = extract<31:0>(v4866)
  t448 = (v5157 & extract<31:0>(v4851))
  t449 = (v5160 + v5160)
  t450 = extract<31:0>((v4866 + v4851))
  t451 = (v5177 - v5168)
  t452 = (extract<31:0>(v5193) & extract<31:0>(v5202))
  t453 = (v5271 & 0x3fffffff)
  t454 = (v5177 & 0x3fffffff)
  t455 = (v5182 & 0x3fffffff)
  t456 = extract<31:0>(v5300)
  t457 = (v5307 & 0x3fffffff)
  t458 = (extract<31:0>(v5300) + extract<31:0>(v5320))
  t459 = (v5274 - v5282)
  t460 = (v5290 - v5282)
  t461 = (v5327 + extract<31:0>(v5351))
  t462 = (v5370 & 0x3fffffff)
  t463 = (v5370 - v5209)
  t464 = (v5389 - extract<31:0>(v5368))
  t465 = (0x3fffffff & v5398)
  t466 = (extract<31:0>(v5431) & extract<31:0>(v5440))
  t467 = (v5310 - v5381)
  t468 = (extract<31:0>(v5320) + extract<31:0>(v5351))
  t469 = (v5479 & 0x3fffffff)
  t470 = (v5407 - v5381)
  t471 = (v5209 + extract<31:0>(v5368))
  t472 = -(v5521)
  t473 = (v5530 & 0x3fffffff)
  t474 = (((extract<7:0>(v5462) + extract<7:0>(v5455)) + (((((~(v5345) & ~(v5349)) == 1) ? 0x1 : 0x0) & ((v5493 == 1) ? 0x1 : 0x0)) | (((~(v5471) & ~(v5475)) == 1) ? 0x1 : 0x0))) - ((((((~(v5362) & ~(v5366)) == 1) ? 0x1 : 0x0) & ((v5544 == 1) ? 0x1 : 0x0)) | (((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5447)))
  t475 = zext<?>(v5603)
  t476 = ((((v5820 == 0) ? 0x1 : 0x0) | 0x1) & 0xcf)
  t477 = zext<?>(v5838)
  t478 = extract<31:0>(v5861)
  t479 = (v5863 & 0x75cdca)
  t480 = (v5866 + v5866)
  t481 = extract<31:0>((0xfffffffffff5cdca + v5861))
  t482 = (v5883 & 0xffffff)
  t483 = -(v5874)
  t484 = extract<31:0>((v5861 + v5897))
  t485 = (v5905 + 0xfff5cdca)
  t486 = (v5908 & 0xffffff)
  t487 = (extract<31:0>(v5936) & 0xff9c1a51)
  t488 = (v5888 - 0xf5cdca)
  t489 = (v5917 - v5888)
  t490 = (extract<31:0>(v5927) + extract<31:0>(v5966))
  t491 = extract<31:0>((v5986 + v5994))
  t492 = (v5996 & 0xffffff)
  t493 = (v5996 - v5943)
  t494 = (v6009 - extract<31:0>(v5983))
  t495 = (0xffffff & v6018)
  t496 = (extract<31:0>(v6058) & 0x1bf9e)
  t497 = (v5985 & 0xffffff)
  t498 = (extract<31:0>(v6087) & extract<31:0>(v5966))
  t499 = (v6001 - 0x4e0d28)
  t500 = (extract<31:0>(v6112) | v6089)
  t501 = (v5943 + extract<31:0>(v5983))
  t502 = -(v6122)
  t503 = (v6131 & 0xffffff)
  t504 = (extract<31:0>(v6154) & extract<31:0>(v5983))
  t505 = (v6027 - v6001)
  t506 = extract<63:56>(v5678)
  t507 = extract<55:48>(v5678)
  t508 = extract<47:40>(v5678)
  t509 = extract<39:32>(v5678)
  t510 = extract<31:24>(v5678)
  t511 = extract<23:16>(v5678)
  t512 = extract<15:8>(v5678)
  t513 = extract<63:56>(v5853)
  t514 = extract<55:48>(v5853)
  t515 = extract<47:40>(v5853)
  t516 = extract<39:32>(v5853)
  t517 = extract<31:24>(v5853)
  t518 = extract<23:16>(v5853)
  t519 = extract<15:8>(v5853)
  t520 = (extract<31:0>(v6233) | v6156)
  t521 = (v6235 | v6065)
  t522 = (v6114 + extract<31:0>(v6051))
  t523 = (v6251 - v6243)
  t524 = (v6260 + 0x5fcf)
  t525 = extract<63:56>(v6485)
  t526 = extract<55:48>(v6485)
  t527 = extract<47:40>(v6485)
  t528 = extract<39:32>(v6485)
  t529 = extract<31:24>(v6485)
  t530 = extract<23:16>(v6485)
  t531 = extract<15:8>(v6485)
  t532 = extract<63:56>(v6612)
  t533 = extract<55:48>(v6612)
  t534 = extract<47:40>(v6612)
  t535 = extract<39:32>(v6612)
  t536 = extract<31:24>(v6612)
  t537 = extract<23:16>(v6612)
  t538 = extract<15:8>(v6612)
  t539 = extract<63:56>(v6989)
  t540 = extract<55:48>(v6989)
  t541 = extract<47:40>(v6989)
  t542 = extract<39:32>(v6989)
  t543 = extract<31:24>(v6989)
  t544 = extract<23:16>(v6989)
  t545 = extract<15:8>(v6989)
  t546 = extract<7:0>(v7130)
  t547 = (0x2 * extract<7:0>(v7130))
  t548 = (0x3 * extract<7:0>(v7130))
  t549 = (0x4 * extract<7:0>(v7130))
  t550 = (0x5 * extract<7:0>(v7130))
  t551 = (0x6 * extract<7:0>(v7130))
  t552 = (0x7 * extract<7:0>(v7130))
  t553 = (0x8 * extract<7:0>(v7130))
  t554 = (0x9 * extract<7:0>(v7130))
  t555 = (0xa * extract<7:0>(v7130))
  t556 = (0xb * extract<7:0>(v7130))
  t557 = (0xc * extract<7:0>(v7130))
  t558 = (0xd * extract<7:0>(v7130))
  t559 = (0xe * extract<7:0>(v7130))
  t560 = (0xf * extract<7:0>(v7130))
  t561 = (0x10 * extract<7:0>(v7130))
  t562 = (0x11 * extract<7:0>(v7130))
  t563 = (0x12 * extract<7:0>(v7130))
  t564 = (0x13 * extract<7:0>(v7130))
  t565 = (0x14 * extract<7:0>(v7130))
  t566 = (0x15 * extract<7:0>(v7130))
  t567 = (0x16 * extract<7:0>(v7130))
  t568 = (0x17 * extract<7:0>(v7130))
  t569 = (0x18 * extract<7:0>(v7130))
  t570 = (0x19 * extract<7:0>(v7130))
  t571 = (0x1a * extract<7:0>(v7130))
  t572 = (0x1b * extract<7:0>(v7130))
  t573 = (0x1c * extract<7:0>(v7130))
  t574 = (0x1d * extract<7:0>(v7130))
  t575 = (0x1e * extract<7:0>(v7130))
  t576 = (0x1f * extract<7:0>(v7130))
  t577 = (0x20 * extract<7:0>(v7130))
  t578 = (0x21 * extract<7:0>(v7130))
  t579 = (0x22 * extract<7:0>(v7130))
  t580 = (0x23 * extract<7:0>(v7130))
  t581 = (0x24 * extract<7:0>(v7130))
  t582 = (0x25 * extract<7:0>(v7130))
  t583 = (0x26 * extract<7:0>(v7130))
  t584 = (0x27 * extract<7:0>(v7130))
  t585 = (0x28 * extract<7:0>(v7130))
  t586 = (0x29 * extract<7:0>(v7130))
  t587 = (0x2a * extract<7:0>(v7130))
  t588 = (0x2b * extract<7:0>(v7130))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427b64bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407d7fe8: mov rbp, rsp
    rbp = v2783;

    // 0x1407d7ff2: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1407d7ffa: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1407d8009: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1407d803a: mov rsi, rdx
    rsi = v2852;

    // 0x1407d8054: add r9, rdi
    r9 = v2884;

    // 0x1407d808f: mov r11, rdi
    r11 = v2959;

    // 0x1407d8092: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1407d80aa: sub rdx, rsi
    rdx = v2974;

    // 0x1407d80c5: add r10, rsi
    r10 = v3015;

    // 0x1407d80c8: add r10, rdi
    r10 = v3023;

    // 0x1407d810d: add rdx, rsi
    rdx = v3100;

    // 0x1407d811e: mov rdi, r9
    rdi = v2963;

    // 0x1407d8121: xor rdi, rdx
    rdi = v3127;

    // 0x1407d8128: mov rcx, rdi
    rcx = v3138;

    // 0x1407d812f: mov rsi, rdi
    rsi = v3138;

    // 0x1407d8136: mov r8, r9
    r8 = v2963;

    // 0x1407d8139: mov r11, r9
    r11 = v2963;

    // 0x1407d814c: xor r8, rdi
    r8 = v3178;

    // 0x1407d8153: mov rcx, r8
    rcx = v3187;

    // 0x1407d815a: mov r9, r8
    r9 = v3187;

    // 0x1407d816b: mov r10, r9
    r10 = v3220;

    // 0x1407d816e: mov rdx, r11
    rdx = v3162;

    // 0x1407d817f: xor rdx, rdi
    rdx = v3235;

    // 0x1407d8186: mov rcx, rdx
    rcx = v3244;

    // 0x1407d818d: mov r9, rdx
    r9 = v3244;

    // 0x1407d81ae: mov rdx, r11
    rdx = v3162;

    // 0x1407d81c2: xor rdx, rdi
    rdx = v3313;

    // 0x1407d81c9: mov rcx, rdx
    rcx = v3322;

    // 0x1407d81d0: mov r9, rdx
    r9 = v3322;

    // 0x1407d8211: mov r8, r11
    r8 = v3162;

    // 0x1407d821e: xor r8, r9
    r8 = v3424;

    // 0x1407d8225: mov rcx, r8
    rcx = v3433;

    // 0x1407d822c: mov r10, r8
    r10 = v3433;

    // 0x1407d8257: mov r14, rcx
    r14 = v3494;

    // 0x1407d825e: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1407d8274: mov r9, r13
    r9 = v3514;

    // 0x1407d8277: xor r9, rdi
    r9 = t1;

    // 0x1407d827a: imul r9, rdi
    r9 = t2;

    // 0x1407d827e: mov rcx, r9
    rcx = v3538;

    // 0x1407d8281: shr rcx, 0x3c
    rcx = t3;

    // 0x1407d8285: mov r8, r9
    r8 = v3538;

    // 0x1407d8288: shr r8, 0x20
    r8 = t4;

    // 0x1407d828c: shr r8, cl
    r8 = t5;

    // 0x1407d8299: mov r11, r13
    r11 = v3514;

    // 0x1407d829c: xor r11, r10
    r11 = t6;

    // 0x1407d829f: imul r11, r10
    r11 = t7;

    // 0x1407d82a3: mov rcx, r11
    rcx = v3578;

    // 0x1407d82a6: shr rcx, 0x3c
    rcx = t8;

    // 0x1407d82aa: mov rsi, r11
    rsi = v3578;

    // 0x1407d82ad: shr rsi, 0x20
    rsi = t9;

    // 0x1407d82b1: shr rsi, cl
    rsi = t10;

    // 0x1407d82b4: xor r8, r9
    r8 = t11;

    // 0x1407d82b7: imul r8, rdi
    r8 = t12;

    // 0x1407d82bb: xor rsi, r11
    rsi = t13;

    // 0x1407d82be: imul rsi, r10
    rsi = t14;

    // 0x1407d82c2: xor r8, rsi
    r8 = t15;

    // 0x1407d82cf: xor rdi, r8
    rdi = t16;

    // 0x1407d82dc: mov r9, r13
    r9 = v3514;

    // 0x1407d82df: xor r9, r8
    r9 = t17;

    // 0x1407d82e2: imul r9, r8
    r9 = t18;

    // 0x1407d82e6: mov rcx, r9
    rcx = v3656;

    // 0x1407d82e9: shr rcx, 0x3c
    rcx = t19;

    // 0x1407d82ed: mov r10, r9
    r10 = v3656;

    // 0x1407d82f0: shr r10, 0x20
    r10 = t20;

    // 0x1407d82f4: shr r10, cl
    r10 = t21;

    // 0x1407d82f7: xor r10, r9
    r10 = t22;

    // 0x1407d82fa: imul r10, r8
    r10 = t23;

    // 0x1407d82fe: xor r10, rsi
    r10 = t24;

    // 0x1407d830b: xor r8, r10
    r8 = t25;

    // 0x1407d8318: mov r10, r13
    r10 = v3514;

    // 0x1407d831b: xor r10, r9
    r10 = t26;

    // 0x1407d831e: imul r10, r9
    r10 = t27;

    // 0x1407d8322: mov rcx, r10
    rcx = v3723;

    // 0x1407d8325: shr rcx, 0x3c
    rcx = t28;

    // 0x1407d8329: mov r11, r10
    r11 = v3723;

    // 0x1407d832c: shr r11, 0x20
    r11 = t29;

    // 0x1407d8330: shr r11, cl
    r11 = t30;

    // 0x1407d8333: or r8, rdi
    r8 = t31;

    // 0x1407d8336: xor r11, r10
    r11 = t32;

    // 0x1407d8339: imul r11, r9
    r11 = t33;

    // 0x1407d833d: xor r11, rsi
    r11 = t34;

    // 0x1407d834a: xor rcx, r11
    rcx = t35;

    // 0x1407d8365: sub rdi, rdx
    rdi = v3810;

    // 0x1407d836c: or rcx, r8
    rcx = t36;

    // 0x1407d8374: sete cl
    rcx = t37;

    // 0x1407d8379: mov r9, rcx
    r9 = v3835;

    // 0x1407d838a: mov r8, r13
    r8 = v3514;

    // 0x1407d8391: xor r8, rax
    r8 = t38;

    // 0x1407d8394: imul r8, rax
    r8 = t39;

    // 0x1407d8398: mov rcx, r8
    rcx = v3877;

    // 0x1407d839b: shr rcx, 0x3c
    rcx = t40;

    // 0x1407d839f: mov r10, r8
    r10 = v3877;

    // 0x1407d83a2: shr r10, 0x20
    r10 = t41;

    // 0x1407d83a6: shr r10, cl
    r10 = t42;

    // 0x1407d83a9: xor r10, r8
    r10 = t43;

    // 0x1407d83ac: imul r10, rax
    r10 = t44;

    // 0x1407d83b0: xor r10, rsi
    r10 = t45;

    // 0x1407d83ba: add rdi, rdx
    rdi = v3786;

    // 0x1407d83bd: mov rax, r10
    rax = v3917;

    // 0x1407d83c0: sub rax, rdi
    rax = v3943;

    // 0x1407d83cd: add rbx, rax
    rbx = t46;

    // 0x1407d83f5: add rbx, rdi
    rbx = v3935;

    // 0x1407d83f8: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1407d840a: mov rsi, rax
    rsi = v4001;

    // 0x1407d840d: xor rsi, r8
    rsi = t47;

    // 0x1407d8410: imul rsi, r8
    rsi = t48;

    // 0x1407d8414: mov rcx, rsi
    rcx = v4014;

    // 0x1407d8417: shr rcx, 0x3c
    rcx = t49;

    // 0x1407d841b: mov rdi, rsi
    rdi = v4014;

    // 0x1407d841e: shr rdi, 0x20
    rdi = t50;

    // 0x1407d8422: shr rdi, cl
    rdi = t51;

    // 0x1407d8425: xor rdi, rsi
    rdi = t52;

    // 0x1407d8432: mov r10, rax
    r10 = v4001;

    // 0x1407d8435: xor r10, r9
    r10 = t53;

    // 0x1407d8438: imul r10, r9
    r10 = t54;

    // 0x1407d843c: mov rcx, r10
    rcx = v4061;

    // 0x1407d843f: shr rcx, 0x3c
    rcx = t55;

    // 0x1407d8443: mov rsi, r10
    rsi = v4061;

    // 0x1407d8446: shr rsi, 0x20
    rsi = t56;

    // 0x1407d844a: shr rsi, cl
    rsi = t57;

    // 0x1407d844d: imul rdi, r8
    rdi = t58;

    // 0x1407d8451: xor rsi, r10
    rsi = t59;

    // 0x1407d8454: imul rsi, r9
    rsi = t60;

    // 0x1407d8458: xor rdi, rsi
    rdi = t61;

    // 0x1407d8465: mov r9, rax
    r9 = v4001;

    // 0x1407d8468: xor r9, r8
    r9 = t62;

    // 0x1407d846b: imul r9, r8
    r9 = t63;

    // 0x1407d846f: mov rcx, r9
    rcx = v4123;

    // 0x1407d8472: shr rcx, 0x3c
    rcx = t64;

    // 0x1407d8476: mov r10, r9
    r10 = v4123;

    // 0x1407d8479: shr r10, 0x20
    r10 = t65;

    // 0x1407d847d: shr r10, cl
    r10 = t66;

    // 0x1407d848a: xor rcx, rdi
    rcx = t67;

    // 0x1407d848d: mov rdi, rcx
    rdi = v4154;

    // 0x1407d8497: xor r10, r9
    r10 = t68;

    // 0x1407d849a: imul r10, r8
    r10 = t69;

    // 0x1407d849e: xor r10, rsi
    r10 = t70;

    // 0x1407d84ab: xor r8, r10
    r8 = t71;

    // 0x1407d84cb: sub r9, rbx
    r9 = v4232;

    // 0x1407d84d9: mov r14, r9
    r14 = v4255;

    // 0x1407d84dc: mov rcx, rdi
    rcx = v4161;

    // 0x1407d84df: or rcx, r8
    rcx = t72;

    // 0x1407d84e2: sete r8b
    r8 = t73;

    // 0x1407d84f0: mov r9, rax
    r9 = v4001;

    // 0x1407d84f3: xor r9, rdi
    r9 = t74;

    // 0x1407d84f6: imul r9, rdi
    r9 = t75;

    // 0x1407d84fa: mov rcx, r9
    rcx = v4283;

    // 0x1407d84fd: shr rcx, 0x3c
    rcx = t76;

    // 0x1407d8501: mov r11, r9
    r11 = v4283;

    // 0x1407d8504: shr r11, 0x20
    r11 = t77;

    // 0x1407d8508: shr r11, cl
    r11 = t78;

    // 0x1407d850b: xor r11, r9
    r11 = t79;

    // 0x1407d850e: imul r11, rdi
    r11 = t80;

    // 0x1407d8512: and r8b, dl
    r8 = t81;

    // 0x1407d8515: xor r11, rsi
    r11 = t82;

    // 0x1407d8524: xor rcx, r11
    rcx = t83;

    // 0x1407d852e: sete dl
    rdx = t84;

    // 0x1407d8531: mov r9, rdx
    r9 = v4364;

    // 0x1407d853e: xor rax, rdx
    rax = t85;

    // 0x1407d8541: imul rax, rdx
    rax = t86;

    // 0x1407d8545: mov rcx, rax
    rcx = v4377;

    // 0x1407d8548: shr rcx, 0x3c
    rcx = t87;

    // 0x1407d854c: mov rdi, rax
    rdi = v4377;

    // 0x1407d854f: shr rdi, 0x20
    rdi = t88;

    // 0x1407d8553: shr rdi, cl
    rdi = t89;

    // 0x1407d855d: mov r11, r9
    r11 = v4408;

    // 0x1407d8567: xor rdi, rax
    rdi = t90;

    // 0x1407d856a: imul rdi, rdx
    rdi = t91;

    // 0x1407d856e: xor rdi, rsi
    rdi = t92;

    // 0x1407d8571: sub rdi, rbx
    rdi = v4439;

    // 0x1407d857b: sub rdi, r14
    rdi = v4446;

    // 0x1407d858c: imul rax, r13
    rax = t93;

    // 0x1407d859a: mov r8, rax
    r8 = v4486;

    // 0x1407d859d: xor r8, rsi
    r8 = t94;

    // 0x1407d85a0: imul r8, rsi
    r8 = t95;

    // 0x1407d85a4: mov rcx, r8
    rcx = v4501;

    // 0x1407d85a7: shr rcx, 0x3c
    rcx = t96;

    // 0x1407d85ab: mov rdx, r8
    rdx = v4501;

    // 0x1407d85ae: shr rdx, 0x20
    rdx = t97;

    // 0x1407d85b2: shr rdx, cl
    rdx = t98;

    // 0x1407d85bf: add r12, rdi
    r12 = t99;

    // 0x1407d85c2: xor rdx, r8
    rdx = t100;

    // 0x1407d85c5: imul rdx, rsi
    rdx = t101;

    // 0x1407d85d3: mov r8, rax
    r8 = v4486;

    // 0x1407d85d6: xor r8, rdi
    r8 = t102;

    // 0x1407d85d9: imul r8, rdi
    r8 = t103;

    // 0x1407d85dd: mov rcx, r8
    rcx = v4562;

    // 0x1407d85e0: shr rcx, 0x3c
    rcx = t104;

    // 0x1407d85e4: mov rsi, r8
    rsi = v4562;

    // 0x1407d85e7: shr rsi, 0x20
    rsi = t105;

    // 0x1407d85eb: shr rsi, cl
    rsi = t106;

    // 0x1407d85ee: xor rsi, r8
    rsi = t107;

    // 0x1407d85f1: imul rsi, rdi
    rsi = t108;

    // 0x1407d85f5: xor rsi, rdx
    rsi = t109;

    // 0x1407d8602: mov r8, rax
    r8 = v4486;

    // 0x1407d8609: xor r8, rdi
    r8 = t110;

    // 0x1407d860c: imul r8, rdi
    r8 = t111;

    // 0x1407d8610: mov rcx, r8
    rcx = v4631;

    // 0x1407d8613: shr rcx, 0x3c
    rcx = t112;

    // 0x1407d8617: mov r9, r8
    r9 = v4631;

    // 0x1407d861a: shr r9, 0x20
    r9 = t113;

    // 0x1407d861e: shr r9, cl
    r9 = t114;

    // 0x1407d862b: xor rcx, rsi
    rcx = t115;

    // 0x1407d862e: xor r9, r8
    r9 = t116;

    // 0x1407d8631: imul r9, rdi
    r9 = t117;

    // 0x1407d8635: xor r9, rdx
    r9 = t118;

    // 0x1407d8642: xor rdi, r9
    rdi = t119;

    // 0x1407d8645: or rdi, rcx
    rdi = t120;

    // 0x1407d8652: mov r8, rax
    r8 = v4486;

    // 0x1407d8655: xor r8, rsi
    r8 = t121;

    // 0x1407d8658: imul r8, rsi
    r8 = t122;

    // 0x1407d865c: mov rcx, r8
    rcx = v4714;

    // 0x1407d865f: shr rcx, 0x3c
    rcx = t123;

    // 0x1407d8663: mov r9, r8
    r9 = v4714;

    // 0x1407d8666: shr r9, 0x20
    r9 = t124;

    // 0x1407d866a: shr r9, cl
    r9 = t125;

    // 0x1407d866d: xor r9, r8
    r9 = t126;

    // 0x1407d8670: imul r9, rsi
    r9 = t127;

    // 0x1407d8674: xor r9, rdx
    r9 = t128;

    // 0x1407d8681: xor rcx, r9
    rcx = t129;

    // 0x1407d8688: mov r13, qword ptr [rbp - 0x28]
    r13 = v2961;

    // 0x1407d8696: add r10, rbx
    r10 = v3993;

    // 0x1407d86a3: sub rsi, r10
    rsi = v4795;

    // 0x1407d86b5: or rcx, rdi
    rcx = t130;

    // 0x1407d86b8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x1407d86bc: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1407d86c3: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x1407d86c7: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x1407d86cf: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x1407d86d6: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x1407d86e4: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1407d86f2: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1407d8700: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x1407d8718: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2892;

    // 0x1407d871c: mov rax, qword ptr [rbp - 0x60]
    rax = v3514;

    // 0x1407d8724: mov rax, qword ptr [rcx + rdi]
    rax = v4924;

    // 0x1407d872f: sete r14b
    r14 = t131;

    // 0x1407d873d: mov r8, qword ptr [rbp - 0x58]
    r8 = v4486;

    // 0x1407d8741: xor r8, rdi
    r8 = t132;

    // 0x1407d8744: imul r8, rdi
    r8 = t133;

    // 0x1407d8748: mov rcx, r8
    rcx = v4963;

    // 0x1407d874b: shr rcx, 0x3c
    rcx = t134;

    // 0x1407d874f: mov rax, r8
    rax = v4963;

    // 0x1407d8752: shr rax, 0x20
    rax = t135;

    // 0x1407d8756: shr rax, cl
    rax = t136;

    // 0x1407d8763: mov r9, qword ptr [rbp - 0x18]
    r9 = v3031;

    // 0x1407d8767: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3108;

    // 0x1407d8776: xor rax, r8
    rax = t137;

    // 0x1407d8779: imul rax, rdi
    rax = t138;

    // 0x1407d877d: xor rax, rdx
    rax = t139;

    // 0x1407d8784: sub rax, qword ptr [rbp - 0x88]
    rax = v5038;

    // 0x1407d878b: sub rax, qword ptr [rbp - 0x20]
    rax = v5056;

    // 0x1407d878f: sub rax, r12
    rax = v5064;

    // 0x1407d8792: sub rax, rsi
    rax = v5072;

    // 0x1407d879f: add rcx, rax
    rcx = t140;

    // 0x1407d87a2: add r10, qword ptr [rbp - 0x68]
    r10 = v4838;

    // 0x1407d87a6: add r10, rsi
    r10 = v5098;

    // 0x1407d87ad: add r10, rcx
    r10 = v5106;

    // 0x1407d87b4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4242;

    // 0x1407d87b8: or rcx, qword ptr [rbp - 0x90]
    rcx = v4408;

    // 0x1407d87c3: mov eax, r11d
    rax = t141;

    // 0x1407d87c6: and eax, r15d
    rax = t142;

    // 0x1407d87c9: add eax, eax
    rax = t143;

    // 0x1407d87cb: lea r8d, [r11 + r15]
    r8 = t144;

    // 0x1407d87cf: mov esi, r8d
    rsi = t144;

    // 0x1407d87d2: sub r8d, eax
    r8 = t145;

    // 0x1407d87d5: mov r10, r11
    r10 = v4866;

    // 0x1407d87d8: shr r10, 0x1d
    r10 = t146;

    // 0x1407d87dc: mov rax, r15
    rax = v4851;

    // 0x1407d87df: shr rax, 0x1d
    rax = t147;

    // 0x1407d87e3: and r10d, eax
    r10 = t148;

    // 0x1407d87e6: mov r12, r15
    r12 = v4851;

    // 0x1407d87e9: sub r12, qword ptr [rbp - 0x38]
    r12 = t149;

    // 0x1407d87ed: mov r14, qword ptr [rbp - 0x78]
    r14 = v3835;

    // 0x1407d87f1: or r14, qword ptr [rbp - 0x80]
    r14 = v3792;

    // 0x1407d87f9: or r14, rcx
    r14 = v5139;

    // 0x1407d8809: mov eax, r11d
    rax = t150;

    // 0x1407d880c: and eax, edx
    rax = t151;

    // 0x1407d880e: and esi, edx
    rsi = t152;

    // 0x1407d8810: and r8d, edx
    r8 = t153;

    // 0x1407d8813: mov r9, r11
    r9 = v4866;

    // 0x1407d8816: shr r9, 0x1e
    r9 = t154;

    // 0x1407d881a: mov ebx, r9d
    rbx = t155;

    // 0x1407d881d: and ebx, edx
    rbx = t156;

    // 0x1407d881f: mov r13, r15
    r13 = v4851;

    // 0x1407d8822: shr r13, 0x1e
    r13 = t157;

    // 0x1407d8826: add r9d, r13d
    r9 = t158;

    // 0x1407d882d: seta cl
    rcx = t159;

    // 0x1407d8835: seta al
    rax = t160;

    // 0x1407d8838: add r9d, ecx
    r9 = t161;

    // 0x1407d883b: mov edi, r9d
    rdi = t161;

    // 0x1407d883e: and edi, edx
    rdi = t162;

    // 0x1407d8840: sub r9d, r10d
    r9 = t163;

    // 0x1407d8843: sub r9d, eax
    r9 = t164;

    // 0x1407d8846: and edx, r9d
    rdx = t165;

    // 0x1407d8849: shl r9, 0x1e
    r9 = t166;

    // 0x1407d884d: or r8, r9
    r8 = t167;

    // 0x1407d8850: mov r9, r11
    r9 = v4866;

    // 0x1407d8853: shr r11, 0x3b
    r11 = t168;

    // 0x1407d8857: mov rsi, r15
    rsi = v4851;

    // 0x1407d885a: shr r15, 0x3b
    r15 = t169;

    // 0x1407d885e: and r11d, r15d
    r11 = t170;

    // 0x1407d8861: shr r9, 0x3c
    r9 = t171;

    // 0x1407d8865: shr rsi, 0x3c
    rsi = t172;

    // 0x1407d886b: seta bl
    rbx = t173;

    // 0x1407d886e: add r13d, ecx
    r13 = t174;

    // 0x1407d8878: sete r15b
    r15 = t175;

    // 0x1407d887c: and cl, r15b
    rcx = t176;

    // 0x1407d887f: or cl, bl
    rcx = t177;

    // 0x1407d8883: seta dl
    rdx = t178;

    // 0x1407d8886: add r10d, eax
    r10 = t179;

    // 0x1407d8889: neg r10d
    r10 = t180;

    // 0x1407d8893: sete bl
    rbx = t181;

    // 0x1407d8896: and al, bl
    rax = t182;

    // 0x1407d8898: or al, dl
    rax = t183;

    // 0x1407d889a: add al, r11b
    rax = t184;

    // 0x1407d889d: add sil, r9b
    rsi = t185;

    // 0x1407d88a0: add sil, cl
    rsi = t186;

    // 0x1407d88a3: sub sil, al
    rsi = t187;

    // 0x1407d88b0: and rax, r8
    rax = t188;

    // 0x1407d88b3: movzx ecx, sil
    rcx = t189;

    // 0x1407d88b7: shl rcx, 0x3c
    rcx = t190;

    // 0x1407d88bb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4853;

    // 0x1407d88bf: sub rax, rdx
    rax = t191;

    // 0x1407d88c2: add rax, rcx
    rax = t192;

    // 0x1407d88c5: sub rax, r14
    rax = v5624;

    // 0x1407d88c8: sub r12, r14
    r12 = v5219;

    // 0x1407d88cb: lea rcx, [r14 + rdx]
    rcx = v5614;

    // 0x1407d88cf: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4805;

    // 0x1407d88d7: add rcx, rax
    rcx = v5648;

    // 0x1407d88da: sub r12, rax
    r12 = v5640;

    // 0x1407d88dd: mov r8, qword ptr [rbp - 0x10]
    r8 = v5009;

    // 0x1407d88e5: add r12, rcx
    r12 = v5656;

    // 0x1407d88ee: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3494;

    // 0x1407d8912: add rax, rcx
    rax = v5686;

    // 0x1407d8915: sub rdx, rcx
    rdx = v5702;

    // 0x1407d8918: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3514;

    // 0x1407d891c: add rcx, rdx
    rcx = v5722;

    // 0x1407d891f: add rdx, qword ptr [rbp - 0x58]
    rdx = v4486;

    // 0x1407d8928: add rax, rcx
    rax = v5740;

    // 0x1407d892b: sub rdx, rcx
    rdx = v5732;

    // 0x1407d892e: mov rcx, r8
    rcx = v5672;

    // 0x1407d8931: or rcx, rdi
    rcx = v5650;

    // 0x1407d8938: add rdx, rax
    rdx = v5744;

    // 0x1407d893b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4346;

    // 0x1407d8942: or rdi, qword ptr [rbp - 0xc8]
    rdi = t193;

    // 0x1407d8949: mov rax, qword ptr [rbp - 0xa8]
    rax = v2820;

    // 0x1407d8952: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4868;

    // 0x1407d8959: mov r9, qword ptr [rbp - 0x98]
    r9 = v4907;

    // 0x1407d8960: sub r8, r9
    r8 = t194;

    // 0x1407d896a: or rdi, qword ptr [rbp - 0xd0]
    rdi = t195;

    // 0x1407d8971: setne bl
    rbx = t196;

    // 0x1407d8974: or bl, sil
    rbx = t197;

    // 0x1407d8977: and bl, al
    rbx = t198;

    // 0x1407d8979: movzx r10d, bl
    r10 = t199;

    // 0x1407d897d: or r10, rcx
    r10 = v5840;

    // 0x1407d8980: imul r10, r8
    r10 = t200;

    // 0x1407d8984: add r10, r9
    r10 = t201;

    // 0x1407d8987: mov rax, qword ptr [rbp - 0xb0]
    rax = v4937;

    // 0x1407d898e: mov ecx, eax
    rcx = t202;

    // 0x1407d8990: and ecx, 0x75cdca
    rcx = t203;

    // 0x1407d8996: add ecx, ecx
    rcx = t204;

    // 0x1407d8998: lea ebx, [rax - 0xa3236]
    rbx = t205;

    // 0x1407d89a3: and ebx, esi
    rbx = t206;

    // 0x1407d89a5: neg ecx
    rcx = t207;

    // 0x1407d89a7: lea r14d, [rax + rcx]
    r14 = t208;

    // 0x1407d89ab: add r14d, 0xfff5cdca
    r14 = t209;

    // 0x1407d89b2: and r14d, esi
    r14 = t210;

    // 0x1407d89b5: mov r9, rax
    r9 = v5861;

    // 0x1407d89b8: shr r9, 0x18
    r9 = t211;

    // 0x1407d89bc: mov rcx, rax
    rcx = v5861;

    // 0x1407d89bf: shr rcx, 0x17
    rcx = t212;

    // 0x1407d89c3: and ecx, 0xff9c1a51
    rcx = t213;

    // 0x1407d89d2: setb r11b
    r11 = t214;

    // 0x1407d89db: seta dil
    rdi = t215;

    // 0x1407d89df: add r9d, r11d
    r9 = t216;

    // 0x1407d89e8: lea r8d, [r9 + r13]
    r8 = t217;

    // 0x1407d89ec: mov ebx, r8d
    rbx = t217;

    // 0x1407d89ef: and ebx, esi
    rbx = t218;

    // 0x1407d89f1: sub r8d, ecx
    r8 = t219;

    // 0x1407d89f4: sub r8d, edi
    r8 = t220;

    // 0x1407d89f7: and esi, r8d
    rsi = t221;

    // 0x1407d89fa: shl r8, 0x18
    r8 = t222;

    // 0x1407d89fe: or r14, r8
    r14 = t223;

    // 0x1407d8a01: mov r8, rax
    r8 = v5861;

    // 0x1407d8a04: shr r8, 0x30
    r8 = t224;

    // 0x1407d8a08: shr rax, 0x2f
    rax = t225;

    // 0x1407d8a0c: and eax, 0x1bf9e
    rax = t226;

    // 0x1407d8a1b: sete r15b
    r15 = t227;

    // 0x1407d8a1f: and r15d, r11d
    r15 = t228;

    // 0x1407d8a28: setb r9b
    r9 = t229;

    // 0x1407d8a2c: or r9d, r15d
    r9 = t230;

    // 0x1407d8a2f: add ecx, edi
    rcx = t231;

    // 0x1407d8a31: neg ecx
    rcx = t232;

    // 0x1407d8a3c: sete r11b
    r11 = t233;

    // 0x1407d8a40: and r11d, edi
    r11 = t234;

    // 0x1407d8a51: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5118;

    // 0x1407d8a5d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2673;

    // 0x1407d8a76: mov r12, rbx
    r12 = v6185;

    // 0x1407d8a79: seta cl
    rcx = t235;

    // 0x1407d8a7c: or ecx, r11d
    rcx = t236;

    // 0x1407d8a7f: or ecx, eax
    rcx = t237;

    // 0x1407d8a81: add r9d, r8d
    r9 = t238;

    // 0x1407d8a84: sub r9d, ecx
    r9 = t239;

    // 0x1407d8a91: and rdx, r14
    rdx = t240;

    // 0x1407d8a94: add r9d, 0x5fcf
    r9 = t241;

    // 0x1407d8a9b: shl r9, 0x30
    r9 = t242;

    // 0x1407d8a9f: or rdx, r9
    rdx = t243;

    // 0x1407d8aa2: mov rsi, rdx
    rsi = v6294;

    // 0x1407d8aa5: mov r13, qword ptr [rbp - 0x70]
    r13 = v3494;

    // 0x1407d8ab7: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4881;

    // 0x1407d8abe: imul rcx, r11
    rcx = t244;

    // 0x1407d8ad0: sub r8, rdx
    r8 = t245;

    // 0x1407d8ad3: add rcx, r8
    rcx = t246;

    // 0x1407d8ae0: imul r9, r11
    r9 = t247;

    // 0x1407d8aee: imul r10, r11
    r10 = t248;

    // 0x1407d8af2: add r11, r8
    r11 = t249;

    // 0x1407d8af5: add r9, r8
    r9 = t250;

    // 0x1407d8af8: add r10, r8
    r10 = t251;

    // 0x1407d8b09: add r8, rdx
    r8 = v6294;

    // 0x1407d8b0c: mov r14, qword ptr [rbp - 0x28]
    r14 = v5229;

    // 0x1407d8b14: add r8, rcx
    r8 = v6381;

    // 0x1407d8b17: sub r11, rcx
    r11 = v6351;

    // 0x1407d8b1a: sub r9, rcx
    r9 = v6359;

    // 0x1407d8b1d: sub r10, rcx
    r10 = v6367;

    // 0x1407d8b20: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5139;

    // 0x1407d8b28: add r8, r11
    r8 = v6395;

    // 0x1407d8b2b: sub r9, r11
    r9 = v6411;

    // 0x1407d8b2e: sub r10, r11
    r10 = v6419;

    // 0x1407d8b31: mov r11, qword ptr [rbp - 0x48]
    r11 = v4805;

    // 0x1407d8b39: add r8, r9
    r8 = v6433;

    // 0x1407d8b3c: sub r10, r9
    r10 = v6449;

    // 0x1407d8b3f: mov rax, qword ptr [rbp - 0x10]
    rax = v5009;

    // 0x1407d8b47: add r10, r8
    r10 = v6463;

    // 0x1407d8b6e: add rcx, rdx
    rcx = v6294;

    // 0x1407d8b71: sub r8, rdx
    r8 = t245;

    // 0x1407d8b74: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4894;

    // 0x1407d8b7b: lea rdx, [r8 + r9]
    rdx = t252;

    // 0x1407d8b8e: imul rsi, r9
    rsi = t253;

    // 0x1407d8b92: mov r9, qword ptr [rbp - 0x38]
    r9 = v4853;

    // 0x1407d8b96: add r9, r8
    r9 = t254;

    // 0x1407d8b99: add rsi, r8
    rsi = t255;

    // 0x1407d8b9c: add rcx, rdx
    rcx = v6516;

    // 0x1407d8b9f: sub r9, rdx
    r9 = v6548;

    // 0x1407d8ba2: sub rsi, rdx
    rsi = v6556;

    // 0x1407d8ba9: add rcx, r9
    rcx = v6564;

    // 0x1407d8bac: sub rsi, r9
    rsi = v6580;

    // 0x1407d8bb3: add rsi, rcx
    rsi = v6592;

    // 0x1407d8bc8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4838;

    // 0x1407d8be1: sub rsi, rcx
    rsi = v6633;

    // 0x1407d8bf1: add r8, qword ptr [rbp - 0xe8]
    r8 = t256;

    // 0x1407d8bfd: add rsi, qword ptr [rbp - 0x30]
    rsi = t257;

    // 0x1407d8c01: sub rsi, r8
    rsi = v6687;

    // 0x1407d8c0e: add r9, rsi
    r9 = t258;

    // 0x1407d8c11: add r8, rcx
    r8 = v6643;

    // 0x1407d8c1e: add rcx, r8
    rcx = v6721;

    // 0x1407d8c25: add rcx, r9
    rcx = v6723;

    // 0x1407d8c5b: lea rsi, [rcx + rdx]
    rsi = v6783;

    // 0x1407d8c63: sub rcx, rsi
    rcx = v6779;

    // 0x1407d8c70: add r8, rcx
    r8 = v6799;

    // 0x1407d8c77: sub rcx, r8
    rcx = v6791;

    // 0x1407d8c84: add r9, rcx
    r9 = v6821;

    // 0x1407d8c8b: sub rcx, r9
    rcx = v6813;

    // 0x1407d8c8e: add rcx, rdx
    rcx = v6783;

    // 0x1407d8c95: add rdi, qword ptr [rbp - 0xf8]
    rdi = v2807;

    // 0x1407d8c9c: add rdi, rsi
    rdi = v6855;

    // 0x1407d8c9f: add rdi, r8
    rdi = v6863;

    // 0x1407d8ca2: add rdi, r9
    rdi = v6871;

    // 0x1407d8ca5: add rdi, rcx
    rdi = v6879;

    // 0x1407d8cbf: pop rbp
    rbp = v2057;

    // 0x14040b545: mov rsp, r12
    rsp = v6231;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5678;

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
    rsi = v5773;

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
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5853;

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
    rdi = v6485;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6612;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e5c2: mov rax, rcx
    rax = v6939;

    // 0x14010e5c5: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14010e5cf: mov r9, rdx
    r9 = v6995;

    // 0x14010e5d2: imul r9, r8
    r9 = t259;

    // 0x14010e5d6: mov r10, r9
    r10 = v7055;

    // 0x14010e5d9: shr r10, 0x20
    r10 = t260;

    // 0x14010e5dd: mov rcx, r9
    rcx = v7055;

    // 0x14010e5e0: shr rcx, 0x3c
    rcx = t261;

    // 0x14010e5e4: shr r10, cl
    r10 = t262;

    // 0x14010e5e7: xor r10, r9
    r10 = t263;

    // 0x14010e5ea: imul r10, r8
    r10 = t264;

    // 0x14010e5ee: xor r10, rdx
    r10 = t265;

    // 0x14010e5f1: mov bl, byte ptr [rax + 8]
    rbx = t266;

    // 0x14010e5f4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14010e607: imul rax, r10
    rax = t267;

    // 0x14010e615: xor rcx, rdx
    rcx = t268;

    // 0x14010e618: xor rcx, rax
    rcx = t269;

    // 0x14010e625: imul rax, r10
    rax = t270;

    // 0x14010e630: sub rdx, rax
    rdx = t271;

    // 0x14010e633: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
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
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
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

    // 0x14047f80f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427b64cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427b64da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427b64ef: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1407d7fe7: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407d8002: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2807;

    // 0x1407d802a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf2db27c9624f21ae;

    // 0x1407d8057: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x1407d8088: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xb6396c6f8365fa80;

    // 0x1407d80be: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2961;

    // 0x1407d80cb: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3031;

    // 0x1407d8110: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3108;

    // 0x1407d81b1: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3162;

    // 0x1407d81f4: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xb9;
    *(uint8_t*)0x7fff001fed46 = 0x42;
    *(uint8_t*)0x7fff001fed45 = 0x2e;
    *(uint8_t*)0x7fff001fed44 = 0x19;
    *(uint8_t*)0x7fff001fed43 = 0x63;
    *(uint8_t*)0x7fff001fed42 = 0xfe;
    *(uint8_t*)0x7fff001fed41 = 0x98;
    *(uint64_t*)0x7fff001fed40 = v3378;

    // 0x1407d824a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd23d46e3051b672d;

    // 0x1407d825a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3494;

    // 0x1407d8266: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1407d8357: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3792;

    // 0x1407d837c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3835;

    // 0x1407d838d: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t356;
    *(uint8_t*)0x7fff001fedd6 = t357;
    *(uint8_t*)0x7fff001fedd5 = t358;
    *(uint8_t*)0x7fff001fedd4 = t359;
    *(uint8_t*)0x7fff001fedd3 = t360;
    *(uint8_t*)0x7fff001fedd2 = t361;
    *(uint8_t*)0x7fff001fedd1 = t362;
    *(uint64_t*)0x7fff001fedd0 = v3514;

    // 0x1407d83b3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t363;
    *(uint8_t*)0x7fff001fed4e = t364;
    *(uint8_t*)0x7fff001fed4d = t365;
    *(uint8_t*)0x7fff001fed4c = t366;
    *(uint8_t*)0x7fff001fed4b = t367;
    *(uint8_t*)0x7fff001fed4a = t368;
    *(uint8_t*)0x7fff001fed49 = t369;
    *(uint64_t*)0x7fff001fed48 = v3917;

    // 0x1407d83de: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe84cc1e6ae74d11d;

    // 0x1407d83e1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1407d83ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe84cc1e6ae74d11e;

    // 0x1407d8490: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v4154;

    // 0x1407d84ae: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t377;
    *(uint8_t*)0x7fff001fed66 = t378;
    *(uint8_t*)0x7fff001fed65 = t379;
    *(uint8_t*)0x7fff001fed64 = t380;
    *(uint8_t*)0x7fff001fed63 = t381;
    *(uint8_t*)0x7fff001fed62 = t382;
    *(uint8_t*)0x7fff001fed61 = t383;
    *(uint64_t*)0x7fff001fed60 = v4194;

    // 0x1407d84b8: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0x73;
    *(uint8_t*)0x7fff001fed8d = 0xfd;
    *(uint8_t*)0x7fff001fed8c = 0xb9;
    *(uint8_t*)0x7fff001fed8b = 0x1;
    *(uint8_t*)0x7fff001fed8a = 0xb4;
    *(uint8_t*)0x7fff001fed89 = 0x72;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x1407d84d1: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4242;

    // 0x1407d8527: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t384;
    *(uint8_t*)0x7fff001fed76 = t385;
    *(uint8_t*)0x7fff001fed75 = t386;
    *(uint8_t*)0x7fff001fed74 = t387;
    *(uint8_t*)0x7fff001fed73 = t388;
    *(uint8_t*)0x7fff001fed72 = t389;
    *(uint8_t*)0x7fff001fed71 = t390;
    *(uint64_t*)0x7fff001fed70 = v4346;

    // 0x1407d8560: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4408;

    // 0x1407d8574: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3993;

    // 0x1407d857e: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4259;

    // 0x1407d8605: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t391;
    *(uint8_t*)0x7fff001fedde = t392;
    *(uint8_t*)0x7fff001feddd = t393;
    *(uint8_t*)0x7fff001feddc = t394;
    *(uint8_t*)0x7fff001feddb = t395;
    *(uint8_t*)0x7fff001fedda = t396;
    *(uint8_t*)0x7fff001fedd9 = t397;
    *(uint64_t*)0x7fff001fedd8 = v4486;

    // 0x1407d86aa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4805;

    // 0x1407d86bf: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xd;
    *(uint8_t*)0x7fff001fedce = 0x42;
    *(uint8_t*)0x7fff001fedcd = 0x30;
    *(uint8_t*)0x7fff001fedcc = 0x9;
    *(uint8_t*)0x7fff001fedcb = 0xa1;
    *(uint8_t*)0x7fff001fedca = 0x2c;
    *(uint8_t*)0x7fff001fedc9 = 0x15;
    *(uint64_t*)0x7fff001fedc8 = v4838;

    // 0x1407d86cb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t398;
    *(uint8_t*)0x7fff001fedfe = t399;
    *(uint8_t*)0x7fff001fedfd = t400;
    *(uint8_t*)0x7fff001fedfc = t401;
    *(uint8_t*)0x7fff001fedfb = t402;
    *(uint8_t*)0x7fff001fedfa = t403;
    *(uint8_t*)0x7fff001fedf9 = t404;
    *(uint64_t*)0x7fff001fedf8 = v4853;

    // 0x1407d86dd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t405;
    *(uint8_t*)0x7fff001fed96 = t406;
    *(uint8_t*)0x7fff001fed95 = t407;
    *(uint8_t*)0x7fff001fed94 = t408;
    *(uint8_t*)0x7fff001fed93 = t409;
    *(uint8_t*)0x7fff001fed92 = t410;
    *(uint8_t*)0x7fff001fed91 = t411;
    *(uint64_t*)0x7fff001fed90 = v4868;

    // 0x1407d86eb: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t412;
    *(uint8_t*)0x7fff001fed7e = t413;
    *(uint8_t*)0x7fff001fed7d = t414;
    *(uint8_t*)0x7fff001fed7c = t415;
    *(uint8_t*)0x7fff001fed7b = t416;
    *(uint8_t*)0x7fff001fed7a = t417;
    *(uint8_t*)0x7fff001fed79 = t418;
    *(uint64_t*)0x7fff001fed78 = v4881;

    // 0x1407d86f9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t419;
    *(uint8_t*)0x7fff001fed5e = t420;
    *(uint8_t*)0x7fff001fed5d = t421;
    *(uint8_t*)0x7fff001fed5c = t422;
    *(uint8_t*)0x7fff001fed5b = t423;
    *(uint8_t*)0x7fff001fed5a = t424;
    *(uint8_t*)0x7fff001fed59 = t425;
    *(uint64_t*)0x7fff001fed58 = v4894;

    // 0x1407d8707: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xa5;
    *(uint8_t*)0x7fff001fed9e = 0x16;
    *(uint8_t*)0x7fff001fed9d = 0x30;
    *(uint8_t*)0x7fff001fed9c = 0x82;
    *(uint8_t*)0x7fff001fed9b = 0x75;
    *(uint8_t*)0x7fff001fed9a = 0x84;
    *(uint8_t*)0x7fff001fed99 = 0xb1;
    *(uint64_t*)0x7fff001fed98 = v4907;

    // 0x1407d8720: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff03f = t426;
    *(uint8_t*)0x7fff001ff03e = t427;
    *(uint8_t*)0x7fff001ff03d = t428;
    *(uint8_t*)0x7fff001ff03c = t429;
    *(uint8_t*)0x7fff001ff03b = t430;
    *(uint8_t*)0x7fff001ff03a = t431;
    *(uint8_t*)0x7fff001ff039 = t432;
    *(uint64_t*)0x7fff001ff038 = v4924;

    // 0x1407d8728: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t433;
    *(uint8_t*)0x7fff001fed86 = t434;
    *(uint8_t*)0x7fff001fed85 = t435;
    *(uint8_t*)0x7fff001fed84 = t436;
    *(uint8_t*)0x7fff001fed83 = t437;
    *(uint8_t*)0x7fff001fed82 = t438;
    *(uint8_t*)0x7fff001fed81 = t439;
    *(uint64_t*)0x7fff001fed80 = v4937;

    // 0x1407d876b: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v4996;

    // 0x1407d8772: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5009;

    // 0x1407d8780: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t440;
    *(uint8_t*)0x7fff001fee06 = t441;
    *(uint8_t*)0x7fff001fee05 = t442;
    *(uint8_t*)0x7fff001fee04 = t443;
    *(uint8_t*)0x7fff001fee03 = t444;
    *(uint8_t*)0x7fff001fee02 = t445;
    *(uint8_t*)0x7fff001fee01 = t446;
    *(uint64_t*)0x7fff001fee00 = v5038;

    // 0x1407d87b0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0xd;
    *(uint8_t*)0x7fff001fee16 = 0x42;
    *(uint8_t*)0x7fff001fee15 = 0x30;
    *(uint8_t*)0x7fff001fee14 = 0x9;
    *(uint8_t*)0x7fff001fee13 = 0xa1;
    *(uint8_t*)0x7fff001fee12 = 0x2c;
    *(uint8_t*)0x7fff001fee11 = 0x15;
    *(uint64_t*)0x7fff001fee10 = v5118;

    // 0x1407d87bf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5139;

    // 0x1407d87c3: mov eax, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x1407d87c6: and eax, r15d
    *(bytes<0>*)<sym> = t448;

    // 0x1407d87c9: add eax, eax
    *(bytes<0>*)<sym> = t449;

    // 0x1407d87cb: lea r8d, [r11 + r15]
    *(bytes<0>*)<sym> = t450;

    // 0x1407d87d2: sub r8d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x1407d87e3: and r10d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1407d87f5: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5229;

    // 0x1407d87fc: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5247;

    // 0x1407d8809: mov eax, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x1407d880c: and eax, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1407d880e: and esi, edx
    *(bytes<0>*)<sym> = t454;

    // 0x1407d8810: and r8d, edx
    *(bytes<0>*)<sym> = t455;

    // 0x1407d881a: mov ebx, r9d
    *(bytes<0>*)<sym> = t456;

    // 0x1407d881d: and ebx, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1407d8826: add r9d, r13d
    *(bytes<0>*)<sym> = t458;

    // 0x1407d882b: cmp eax, esi
    *(bytes<0>*)<sym> = t459;

    // 0x1407d8832: cmp r8d, esi
    *(bytes<0>*)<sym> = t460;

    // 0x1407d8838: add r9d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x1407d883e: and edi, edx
    *(bytes<0>*)<sym> = t462;

    // 0x1407d8840: sub r9d, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x1407d8843: sub r9d, eax
    *(bytes<0>*)<sym> = t464;

    // 0x1407d8846: and edx, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x1407d885e: and r11d, r15d
    *(bytes<0>*)<sym> = t466;

    // 0x1407d8869: cmp ebx, edi
    *(bytes<0>*)<sym> = t467;

    // 0x1407d886e: add r13d, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1407d8871: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t469;

    // 0x1407d8881: cmp edx, edi
    *(bytes<0>*)<sym> = t470;

    // 0x1407d8886: add r10d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x1407d8889: neg r10d
    *(bytes<0>*)<sym> = t472;

    // 0x1407d888c: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t473;

    // 0x1407d88b3: movzx ecx, sil
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1407d8979: movzx r10d, bl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x1407d898e: mov ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1407d8990: and ecx, 0x75cdca
    *(bytes<0>*)<sym> = t479;

    // 0x1407d8996: add ecx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x1407d8998: lea ebx, [rax - 0xa3236]
    *(bytes<0>*)<sym> = t481;

    // 0x1407d89a3: and ebx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x1407d89a5: neg ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1407d89a7: lea r14d, [rax + rcx]
    *(bytes<0>*)<sym> = t484;

    // 0x1407d89ab: add r14d, 0xfff5cdca
    *(bytes<0>*)<sym> = t485;

    // 0x1407d89b2: and r14d, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1407d89c3: and ecx, 0xff9c1a51
    *(bytes<0>*)<sym> = t487;

    // 0x1407d89cc: cmp ebx, 0xf5cdca
    *(bytes<0>*)<sym> = t488;

    // 0x1407d89d8: cmp r14d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x1407d89df: add r9d, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x1407d89e8: lea r8d, [r9 + r13]
    *(bytes<0>*)<sym> = t491;

    // 0x1407d89ef: and ebx, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1407d89f1: sub r8d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x1407d89f4: sub r8d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x1407d89f7: and esi, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x1407d8a0c: and eax, 0x1bf9e
    *(bytes<0>*)<sym> = t496;

    // 0x1407d8a14: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t497;

    // 0x1407d8a1f: and r15d, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x1407d8a25: cmp ebx, r13d
    *(bytes<0>*)<sym> = t499;

    // 0x1407d8a2c: or r9d, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x1407d8a2f: add ecx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1407d8a31: neg ecx
    *(bytes<0>*)<sym> = t502;

    // 0x1407d8a36: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t503;

    // 0x1407d8a40: and r11d, edi
    *(bytes<0>*)<sym> = t504;

    // 0x1407d8a45: cmp esi, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x1407d8a61: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = 0xbb;
    *(uint8_t*)0x7fff001fee46 = 0x41;
    *(uint8_t*)0x7fff001fee45 = 0x67;
    *(uint8_t*)0x7fff001fee44 = 0xd5;
    *(uint8_t*)0x7fff001fee43 = 0x78;
    *(uint8_t*)0x7fff001fee42 = 0x89;
    *(uint8_t*)0x7fff001fee41 = 0x2b;
    *(uint64_t*)0x7fff001fee40 = v6183;

    // 0x1407d8a64: mov qword ptr [rbx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t506;
    *(uint8_t*)0x7fff001fee4e = t507;
    *(uint8_t*)0x7fff001fee4d = t508;
    *(uint8_t*)0x7fff001fee4c = t509;
    *(uint8_t*)0x7fff001fee4b = t510;
    *(uint8_t*)0x7fff001fee4a = t511;
    *(uint8_t*)0x7fff001fee49 = t512;
    *(uint64_t*)0x7fff001fee48 = v5678;

    // 0x1407d8a68: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5773;

    // 0x1407d8a6f: mov qword ptr [rbx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t513;
    *(uint8_t*)0x7fff001fef46 = t514;
    *(uint8_t*)0x7fff001fef45 = t515;
    *(uint8_t*)0x7fff001fef44 = t516;
    *(uint8_t*)0x7fff001fef43 = t517;
    *(uint8_t*)0x7fff001fef42 = t518;
    *(uint8_t*)0x7fff001fef41 = t519;
    *(uint64_t*)0x7fff001fef40 = v5853;

    // 0x1407d8a7c: or ecx, r11d
    *(bytes<0>*)<sym> = t520;

    // 0x1407d8a7f: or ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1407d8a81: add r9d, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x1407d8a84: sub r9d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1407d8a94: add r9d, 0x5fcf
    *(bytes<0>*)<sym> = t524;

    // 0x1407d8b4a: mov qword ptr [r12 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t525;
    *(uint8_t*)0x7fff001fef9e = t526;
    *(uint8_t*)0x7fff001fef9d = t527;
    *(uint8_t*)0x7fff001fef9c = t528;
    *(uint8_t*)0x7fff001fef9b = t529;
    *(uint8_t*)0x7fff001fef9a = t530;
    *(uint8_t*)0x7fff001fef99 = t531;
    *(uint64_t*)0x7fff001fef98 = v6485;

    // 0x1407d8bb6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t532;
    *(uint8_t*)0x7fff001fefb6 = t533;
    *(uint8_t*)0x7fff001fefb5 = t534;
    *(uint8_t*)0x7fff001fefb4 = t535;
    *(uint8_t*)0x7fff001fefb3 = t536;
    *(uint8_t*)0x7fff001fefb2 = t537;
    *(uint8_t*)0x7fff001fefb1 = t538;
    *(uint64_t*)0x7fff001fefb0 = v6612;

    // 0x1407d8c28: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x18;
    *(uint8_t*)0x7fff001fefde = 0x78;
    *(uint8_t*)0x7fff001fefdd = 0x37;
    *(uint8_t*)0x7fff001fefdc = 0xa6;
    *(uint8_t*)0x7fff001fefdb = 0x34;
    *(uint8_t*)0x7fff001fefda = 0xf0;
    *(uint8_t*)0x7fff001fefd9 = 0xef;
    *(uint64_t*)0x7fff001fefd8 = v6735;

    // 0x1407d8c37: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x50;
    *(uint8_t*)0x7fff001fefe6 = 0x76;
    *(uint8_t*)0x7fff001fefe5 = 0x1d;
    *(uint8_t*)0x7fff001fefe4 = 0x54;
    *(uint8_t*)0x7fff001fefe3 = 0xaf;
    *(uint8_t*)0x7fff001fefe2 = 0xb3;
    *(uint8_t*)0x7fff001fefe1 = 0x4f;
    *(uint64_t*)0x7fff001fefe0 = v6754;

    // 0x14040b548: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x14040b54d;

    // 0x14040b555: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x14040b559;

    // 0x14010e5bc: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v6959;

    // 0x14010e5bd: push rbx
    *(uint8_t*)0x7fff001fefef = t539;
    *(uint8_t*)0x7fff001fefee = t540;
    *(uint8_t*)0x7fff001fefed = t541;
    *(uint8_t*)0x7fff001fefec = t542;
    *(uint8_t*)0x7fff001fefeb = t543;
    *(uint8_t*)0x7fff001fefea = t544;
    *(uint8_t*)0x7fff001fefe9 = t545;
    *(uint64_t*)0x7fff001fefe8 = v6989;

    // 0x14010e633: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x10;
    *(uint8_t*)0x7fff001fefb9 = 0xe6;
    *(uint64_t*)0x7fff001fefb8 = 0x14010e635;

    // 0xaf6088e6ccb0e2a0: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t546;
    *(uint8_t*)0x1da4ffe16812a112 = t546;

    // 0xaf6088e6ccb0e2a2: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t547;
    *(uint8_t*)0x1da4ffe16812a112 = t547;

    // 0xaf6088e6ccb0e2a4: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t548;
    *(uint8_t*)0x1da4ffe16812a112 = t548;

    // 0xaf6088e6ccb0e2a6: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t549;
    *(uint8_t*)0x1da4ffe16812a112 = t549;

    // 0xaf6088e6ccb0e2a8: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t550;
    *(uint8_t*)0x1da4ffe16812a112 = t550;

    // 0xaf6088e6ccb0e2aa: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t551;
    *(uint8_t*)0x1da4ffe16812a112 = t551;

    // 0xaf6088e6ccb0e2ac: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t552;
    *(uint8_t*)0x1da4ffe16812a112 = t552;

    // 0xaf6088e6ccb0e2ae: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t553;
    *(uint8_t*)0x1da4ffe16812a112 = t553;

    // 0xaf6088e6ccb0e2b0: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t554;
    *(uint8_t*)0x1da4ffe16812a112 = t554;

    // 0xaf6088e6ccb0e2b2: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t555;
    *(uint8_t*)0x1da4ffe16812a112 = t555;

    // 0xaf6088e6ccb0e2b4: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t556;
    *(uint8_t*)0x1da4ffe16812a112 = t556;

    // 0xaf6088e6ccb0e2b6: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t557;
    *(uint8_t*)0x1da4ffe16812a112 = t557;

    // 0xaf6088e6ccb0e2b8: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t558;
    *(uint8_t*)0x1da4ffe16812a112 = t558;

    // 0xaf6088e6ccb0e2ba: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t559;
    *(uint8_t*)0x1da4ffe16812a112 = t559;

    // 0xaf6088e6ccb0e2bc: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t560;
    *(uint8_t*)0x1da4ffe16812a112 = t560;

    // 0xaf6088e6ccb0e2be: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t561;
    *(uint8_t*)0x1da4ffe16812a112 = t561;

    // 0xaf6088e6ccb0e2c0: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t562;
    *(uint8_t*)0x1da4ffe16812a112 = t562;

    // 0xaf6088e6ccb0e2c2: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t563;
    *(uint8_t*)0x1da4ffe16812a112 = t563;

    // 0xaf6088e6ccb0e2c4: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t564;
    *(uint8_t*)0x1da4ffe16812a112 = t564;

    // 0xaf6088e6ccb0e2c6: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t565;
    *(uint8_t*)0x1da4ffe16812a112 = t565;

    // 0xaf6088e6ccb0e2c8: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t566;
    *(uint8_t*)0x1da4ffe16812a112 = t566;

    // 0xaf6088e6ccb0e2ca: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t567;
    *(uint8_t*)0x1da4ffe16812a112 = t567;

    // 0xaf6088e6ccb0e2cc: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t568;
    *(uint8_t*)0x1da4ffe16812a112 = t568;

    // 0xaf6088e6ccb0e2ce: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t569;
    *(uint8_t*)0x1da4ffe16812a112 = t569;

    // 0xaf6088e6ccb0e2d0: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t570;
    *(uint8_t*)0x1da4ffe16812a112 = t570;

    // 0xaf6088e6ccb0e2d2: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t571;
    *(uint8_t*)0x1da4ffe16812a112 = t571;

    // 0xaf6088e6ccb0e2d4: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t572;
    *(uint8_t*)0x1da4ffe16812a112 = t572;

    // 0xaf6088e6ccb0e2d6: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t573;
    *(uint8_t*)0x1da4ffe16812a112 = t573;

    // 0xaf6088e6ccb0e2d8: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t574;
    *(uint8_t*)0x1da4ffe16812a112 = t574;

    // 0xaf6088e6ccb0e2da: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t575;
    *(uint8_t*)0x1da4ffe16812a112 = t575;

    // 0xaf6088e6ccb0e2dc: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t576;
    *(uint8_t*)0x1da4ffe16812a112 = t576;

    // 0xaf6088e6ccb0e2de: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t577;
    *(uint8_t*)0x1da4ffe16812a112 = t577;

    // 0xaf6088e6ccb0e2e0: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t578;
    *(uint8_t*)0x1da4ffe16812a112 = t578;

    // 0xaf6088e6ccb0e2e2: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t579;
    *(uint8_t*)0x1da4ffe16812a112 = t579;

    // 0xaf6088e6ccb0e2e4: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t580;
    *(uint8_t*)0x1da4ffe16812a112 = t580;

    // 0xaf6088e6ccb0e2e6: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t581;
    *(uint8_t*)0x1da4ffe16812a112 = t581;

    // 0xaf6088e6ccb0e2e8: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t582;
    *(uint8_t*)0x1da4ffe16812a112 = t582;

    // 0xaf6088e6ccb0e2ea: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t583;
    *(uint8_t*)0x1da4ffe16812a112 = t583;

    // 0xaf6088e6ccb0e2ec: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t584;
    *(uint8_t*)0x1da4ffe16812a112 = t584;

    // 0xaf6088e6ccb0e2ee: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t585;
    *(uint8_t*)0x1da4ffe16812a112 = t585;

    // 0xaf6088e6ccb0e2f0: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t586;
    *(uint8_t*)0x1da4ffe16812a112 = t586;

    // 0xaf6088e6ccb0e2f2: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t587;
    *(uint8_t*)0x1da4ffe16812a112 = t587;

    // 0xaf6088e6ccb0e2f4: add byte ptr [rax], al
    *(uint8_t*)0x1da4ffe16812a112 = t588;
    *(uint8_t*)0x1da4ffe16812a112 = t588;
```
