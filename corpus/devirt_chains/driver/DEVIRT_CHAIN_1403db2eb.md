# Devirtualized pseudocode — chain driver_1403db2eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403db2eb` |
| seed | `0x4ad08ef459a010f4` |
| insns_emulated | `3631` |
| expected_insns | `1004` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x386421f55158bcdb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 972 |
| raw mem_writes | 6301 |
| stmts after lifting | 2289 |
| constant-only writes before fold | 1064 |
| constant-only writes after fold  | 1064 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 518 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x386421f55158a90f
   rcx = 0xcf3ca0f8bd4c2f4e
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x386421f55158bcdd
```

## CSE common sub-expressions

```
    t1 = (v2990 - v2889)
    t2 = (v3544 ^ v3542)
    t3 = (v3546 * v3542)
    t4 = (v3557 >> 0x3c)
    t5 = (v3583 >> 0x24)
    t6 = zext<?>(v3594)
    t7 = (v3587 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
    t8 = (v3597 ^ v3553)
    t9 = (v3640 * v3542)
   t10 = (v3653 ^ v3651)
   t11 = (v3655 * v3651)
   t12 = (v3666 >> 0x3c)
   t13 = (v3675 >> 0x24)
   t14 = zext<?>(v3686)
   t15 = (v3679 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t16 = (v3689 ^ v3662)
   t17 = (v3696 * v3651)
   t18 = (v3703 ^ v3647)
   t19 = (v3714 + v3707)
   t20 = (v3726 ^ v3724)
   t21 = (v3730 * v3724)
   t22 = (v3741 >> 0x3c)
   t23 = (v3750 >> 0x24)
   t24 = zext<?>(v3761)
   t25 = (v3754 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t26 = (v3764 ^ v3737)
   t27 = (v3771 * v3724)
   t28 = (v3778 ^ v3647)
   t29 = (v3789 ^ v3782)
   t30 = (v3800 ^ v3798)
   t31 = (v3815 * v3798)
   t32 = (v3826 >> 0x3c)
   t33 = (v3835 >> 0x24)
   t34 = zext<?>(v3846)
   t35 = (v3839 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
   t36 = (v3849 ^ v3822)
   t37 = (v3856 * v3798)
   t38 = (v3863 ^ v3647)
   t39 = (v3874 ^ v3867)
   t40 = (v3876 | v3791)
   t41 = concat(0x0, ((v3910 == 1) ? 0x1 : 0x0))
   t42 = (v3916 ^ v3914)
   t43 = (v3918 * v3914)
   t44 = (v3929 >> 0x3c)
   t45 = (v3938 >> 0x24)
   t46 = zext<?>(v3949)
   t47 = (v3942 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
   t48 = (v3952 ^ v3925)
   t49 = (v3959 * v3914)
   t50 = (v3966 ^ v3647)
   t51 = concat(0x0, ((v3992 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3996)
   t53 = (v3997 * v3716)
   t54 = (v4045 ^ v4041)
   t55 = (v4047 * v4041)
   t56 = (v4058 >> 0x3c)
   t57 = (v4084 >> 0x32)
   t58 = zext<?>(v4095)
   t59 = (v4088 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t60 = (v4098 ^ v4054)
   t61 = (v4105 * v4041)
   t62 = (v4118 ^ v4116)
   t63 = (v4122 * v4116)
   t64 = (v4133 >> 0x3c)
   t65 = (v4142 >> 0x32)
   t66 = zext<?>(v4153)
   t67 = (v4146 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t68 = (v4156 ^ v4129)
   t69 = (v4163 * v4116)
   t70 = (v4170 ^ v4112)
   t71 = (v4181 ^ v4174)
   t72 = (v4205 ^ v4203)
   t73 = (v4207 * v4203)
   t74 = (v4218 >> 0x3c)
   t75 = (v4227 >> 0x32)
   t76 = zext<?>(v4238)
   t77 = (v4231 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t78 = (v4241 ^ v4214)
   t79 = (v4248 * v4203)
   t80 = (v4255 ^ v4112)
   t81 = (v4266 ^ v4259)
   t82 = (v4323 - v4004)
   t83 = (v4325 + 0xb73b)
   t84 = (v4345 | v4275)
   t85 = concat(extract<63:8>(v4214), ((v4352 == 1) ? 0x1 : 0x0))
   t86 = (v4358 ^ v4356)
   t87 = (v4360 * v4356)
   t88 = (v4371 >> 0x3c)
   t89 = (v4380 >> 0x32)
   t90 = zext<?>(v4391)
   t91 = (v4384 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t92 = (v4394 ^ v4367)
   t93 = (v4401 * v4356)
   t94 = concat(0x0, (0x1 & ((v4352 == 1) ? 0x1 : 0x0)))
   t95 = (v4408 ^ v4112)
   t96 = (v4426 ^ v4419)
   t97 = concat(0x0, ((v4433 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4451)
   t99 = zext<?>(v4454)
  t100 = (v4477 ^ v4475)
  t101 = (v4479 * v4475)
  t102 = (v4490 >> 0x3c)
  t103 = (v4499 >> 0x32)
  t104 = zext<?>(v4510)
  t105 = (v4503 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
  t106 = (v4513 ^ v4486)
  t107 = (v4520 * v4475)
  t108 = (v4527 ^ v4112)
  t109 = (v4549 + v4004)
  t110 = (v4004 + v4341)
  t111 = (v4578 - v4570)
  t112 = (v4590 ^ v4588)
  t113 = (v4592 * v4588)
  t114 = (v4603 >> 0x3c)
  t115 = (v4640 >> 0x20)
  t116 = zext<?>(v4651)
  t117 = (v4644 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
  t118 = (v4661 + v4580)
  t119 = (v4654 ^ v4599)
  t120 = (v4671 * v4588)
  t121 = (v4684 ^ v4682)
  t122 = (v4686 * v4682)
  t123 = (v4697 >> 0x3c)
  t124 = (v4706 >> 0x20)
  t125 = zext<?>(v4717)
  t126 = (v4710 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
  t127 = (v4720 ^ v4693)
  t128 = (v4727 * v4682)
  t129 = (v4734 ^ v4678)
  t130 = (v4745 ^ v4738)
  t131 = (v4769 ^ v4767)
  t132 = (v4771 * v4767)
  t133 = (v4782 >> 0x3c)
  t134 = (v4791 >> 0x20)
  t135 = zext<?>(v4802)
  t136 = (v4795 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
  t137 = (v4805 ^ v4778)
  t138 = (v4812 * v4767)
  t139 = (v4819 ^ v4678)
  t140 = (v4830 ^ v4823)
  t141 = (v4663 * v4462)
  t142 = (v4570 + v4852)
  t143 = (v4886 - v4878)
  t144 = (v4915 | v4839)
  t145 = concat(extract<63:8>(v4778), ((v4922 == 1) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v4778), (((v4922 == 1) ? 0x1 : 0x0) & 0x1))
  t147 = (v4935 ^ v4933)
  t148 = (v4937 * v4933)
  t149 = (v4948 >> 0x3c)
  t150 = (v4957 >> 0x20)
  t151 = zext<?>(v4968)
  t152 = (v4961 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
  t153 = (v4971 ^ v4944)
  t154 = (v4978 * v4933)
  t155 = (v4985 ^ v4678)
  t156 = (v4996 ^ v4989)
  t157 = concat(0x0, ((v5003 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v5021)
  t159 = zext<?>(v5024)
  t160 = (v5047 ^ v5045)
  t161 = (v5049 * v5045)
  t162 = (v5060 >> 0x3c)
  t163 = (v5069 >> 0x20)
  t164 = zext<?>(v5080)
  t165 = (v5073 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
  t166 = (v5083 ^ v5056)
  t167 = (v5090 * v5045)
  t168 = (v5097 ^ v4678)
  t169 = (v5101 - v4878)
  t170 = (v5108 - v4913)
  t171 = (v5135 + v5127)
  t172 = (v5149 ^ v5145)
  t173 = (v5151 * v5145)
  t174 = (v5162 >> 0x3c)
  t175 = (v5190 >> 0x3a)
  t176 = zext<?>(v5201)
  t177 = (v5194 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
  t178 = (v5137 * v5032)
  t179 = (v4913 + v5211)
  t180 = (v5215 + v4878)
  t181 = (v5236 - v5228)
  t182 = (v5248 ^ v5246)
  t183 = (v5250 * v5246)
  t184 = (v5261 >> 0x3c)
  t185 = (v5270 >> 0x3a)
  t186 = zext<?>(v5281)
  t187 = (v5274 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
  t188 = (v5204 ^ v5158)
  t189 = (v5291 * v5298)
  t190 = (v5284 ^ v5257)
  t191 = (v5304 * v5246)
  t192 = (v5311 ^ v5300)
  t193 = (v5326 ^ v5322)
  t194 = (v5328 * v5322)
  t195 = (v5339 >> 0x3c)
  t196 = (v5348 >> 0x3a)
  t197 = zext<?>(v5359)
  t198 = (v5352 >> (zext<64>(extract<7:0>(v5341)) & 0x3f))
  t199 = (v5369 ^ v5315)
  t200 = (v5362 ^ v5335)
  t201 = (v5378 * v5322)
  t202 = (v5385 ^ v5300)
  t203 = (v5396 ^ v5389)
  t204 = (v5398 | v5371)
  t205 = concat(extract<63:8>(v5389), ((v5438 == 1) ? 0x1 : 0x0))
  t206 = (v5444 ^ v5442)
  t207 = (v5448 * v5442)
  t208 = (v5459 >> 0x3c)
  t209 = (v5468 >> 0x3a)
  t210 = zext<?>(v5479)
  t211 = (v5472 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
  t212 = concat(extract<63:8>(v5389), 0x0)
  t213 = (v5482 ^ v5455)
  t214 = (v5496 * v5442)
  t215 = (v5503 ^ v5300)
  t216 = concat(0x0, ((v5529 == 1) ? 0x1 : 0x0))
  t217 = (v5446 ^ v5535)
  t218 = (v5537 * v5535)
  t219 = (v5548 >> 0x3c)
  t220 = (v5557 >> 0x3a)
  t221 = zext<?>(v5568)
  t222 = (v5561 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
  t223 = (v5571 ^ v5544)
  t224 = (v5598 * v5535)
  t225 = (v5605 ^ v5300)
  t226 = (v5609 - v4878)
  t227 = (v5616 - v4913)
  t228 = (v5624 - v5211)
  t229 = (v5648 + v5640)
  t230 = (v4341 + v4551)
  t231 = (v5658 + v4852)
  t232 = (v5666 + v5215)
  t233 = (v5690 + v5682)
  t234 = (v5723 | v4896)
  t235 = zext<?>(v5747)
  t236 = zext<?>(v5750)
  t237 = zext<?>(v5760)
  t238 = zext<?>(v5763)
  t239 = zext<?>(v5771)
  t240 = zext<?>(v5780)
  t241 = zext<?>(v5789)
  t242 = zext<?>(v5797)
  t243 = zext<?>(v5806)
  t244 = zext<?>(v5809)
  t245 = zext<?>(v5818)
  t246 = (v5826 >> 0x15)
  t247 = zext<?>(v5835)
  t248 = zext<?>(v5838)
  t249 = (v5846 >> 0x14)
  t250 = zext<?>(v5855)
  t251 = concat(0x0, (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v5888)
  t253 = zext<?>(v5899)
  t254 = zext<?>(v5908)
  t255 = (v5909 << 0x15)
  t256 = (v5819 | v5919)
  t257 = zext<?>(v5933)
  t258 = (v5941 >> 0x2a)
  t259 = zext<?>(v5950)
  t260 = zext<?>(v5953)
  t261 = (v5961 >> 0x29)
  t262 = zext<?>(v5970)
  t263 = zext<?>(v5978)
  t264 = zext<?>(v5986)
  t265 = zext<?>(v5994)
  t266 = concat(0x0, ((v6015 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6019)
  t268 = zext<?>(v6022)
  t269 = concat(0x0, (((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v6047)
  t271 = zext<?>(v6063)
  t272 = zext<?>(v6074)
  t273 = zext<?>(v6083)
  t274 = (v6084 << 0x2a)
  t275 = (v5926 & v6101)
  t276 = (v6103 | v6094)
  t277 = zext<?>(v6117)
  t278 = (v5745 >> 0x3f)
  t279 = zext<?>(v6132)
  t280 = concat(extract<63:8>(v6094), (((~(v6142) & ~(v6146)) == 1) ? 0x1 : 0x0))
  t281 = concat(extract<63:8>(v6094), ((((~(v6142) & ~(v6146)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6125)))
  t282 = concat(extract<63:8>(v6118), (((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (((v6015 == 1) ? 0x1 : 0x0) & (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0)))
  t284 = concat(0x0, ((((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0) | (((v6015 == 1) ? 0x1 : 0x0) & (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0))))
  t285 = zext<?>(v6181)
  t286 = zext<?>(v6189)
  t287 = concat(0x0, ((v6203 == 1) ? 0x1 : 0x0))
  t288 = concat(0x0, (((v6203 == 1) ? 0x1 : 0x0) & ((((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0) | (((v6015 == 1) ? 0x1 : 0x0) & (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0)))))
  t289 = concat(0x0, ((((v6203 == 1) ? 0x1 : 0x0) & ((((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0) | (((v6015 == 1) ? 0x1 : 0x0) & (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0)))) | (((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0)))
  t290 = concat(0x0, (((((v6203 == 1) ? 0x1 : 0x0) & ((((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0) | (((v6015 == 1) ? 0x1 : 0x0) & (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0)))) | (((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6142) & ~(v6146)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6125))))
  t291 = zext<?>(v6229)
  t292 = (v6230 << 0x3f)
  t293 = ((extract<0:0>((v6110 >> 0x3f)) == 0) ? v6110 : (v6110 & (v6110 - 0x8000000000000000)))
  t294 = (v6240 - v6242)
  t295 = (v6244 + v6232)
  t296 = (v6252 * v5725)
  t297 = (v6264 - v6242)
  t298 = (v6260 + v6242)
  t299 = (v6266 - v6260)
  t300 = (v7049 - v7051)
  t301 = (v7061 * v7069)
  t302 = (v7077 - v7051)
  t303 = (v7079 - v7071)
  t304 = (v7101 + v7051)
  t305 = (v7134 - v7126)
  t306 = (v7144 + v7136)
  t307 = (v7154 | v4747)
  t308 = (v7156 | v4832)
  t309 = concat(0x0, ((v7181 == 0) ? 0x1 : 0x0))
  t310 = concat(0x0, (((v7181 == 0) ? 0x1 : 0x0) & 0xea))
  t311 = zext<?>(v7200)
  t312 = (v7205 * v7146)
  t313 = (v7226 - v7228)
  t314 = (v7278 | v4268)
  t315 = (v7212 + v7218)
  t316 = (v7297 * v7299)
  t317 = (v7280 | v4183)
  t318 = concat(extract<63:8>(v7109), ((v7319 == 0) ? 0x1 : 0x0))
  t319 = concat(extract<63:8>(v7109), (((v7319 == 0) ? 0x1 : 0x0) & 0xea))
  t320 = zext<?>(v7410)
  t321 = (v7411 | v7069)
  t322 = (v7413 * v7299)
  t323 = (v7426 * v7420)
  t324 = (v7428 + v7301)
  t325 = (v7299 * v7424)
  t326 = (v7420 * v7295)
  t327 = (v7440 + v7448)
  t328 = (v7450 + v7444)
  t329 = (v7218 - v7489)
  t330 = (v7491 * v7069)
  t331 = (v7448 - v7489)
  t332 = (v7489 + v7499)
  t333 = (v7503 - v7499)
  t334 = (v7597 + v4531)
  t335 = (v7605 * v7631)
  t336 = (v7623 + v7633)
  t337 = (v7660 + v4551)
  t338 = (v7631 | v7579)
  t339 = (v7694 * v7687)
  t340 = (v7687 * v7700)
  t341 = (v7706 + v7702)
  t342 = (v7702 - v7716)
  t343 = (v7720 + v7728)
  t344 = (v7730 * v5025)
  t345 = (v7720 - v7732)
  t346 = (v7744 + v7736)
  t347 = (v7758 + v7728)
  t348 = (v7696 + v7658)
  t349 = (v7778 + v7716)
  t350 = (v7786 + v7732)
  t351 = (v7818 + v7810)
  t352 = (v7820 + v5704)
  t353 = (v8004 * v8002)
  t354 = (v8010 >> 0x20)
  t355 = (v8019 >> 0x3c)
  t356 = (v8012 >> (zext<64>(extract<7:0>(v8021)) & 0x3f))
  t357 = (v8028 ^ v8006)
  t358 = (v8035 * v8002)
  t359 = (v8042 ^ v7998)
  t360 = (v8066 * v8046)
  t361 = (v8072 ^ v7998)
  t362 = (v8074 ^ v8068)
  t363 = (v8046 * v8000)
  t364 = (v8092 - v8088)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v2816)
  t450 = extract<55:48>(v2816)
  t451 = extract<47:40>(v2816)
  t452 = extract<39:32>(v2816)
  t453 = extract<31:24>(v2816)
  t454 = extract<23:16>(v2816)
  t455 = extract<15:8>(v2816)
  t456 = extract<63:56>(v2829)
  t457 = extract<55:48>(v2829)
  t458 = extract<47:40>(v2829)
  t459 = extract<39:32>(v2829)
  t460 = extract<31:24>(v2829)
  t461 = extract<23:16>(v2829)
  t462 = extract<15:8>(v2829)
  t463 = extract<63:56>(v2844)
  t464 = extract<55:48>(v2844)
  t465 = extract<47:40>(v2844)
  t466 = extract<39:32>(v2844)
  t467 = extract<31:24>(v2844)
  t468 = extract<23:16>(v2844)
  t469 = extract<15:8>(v2844)
  t470 = extract<63:56>(v2932)
  t471 = extract<55:48>(v2932)
  t472 = extract<47:40>(v2932)
  t473 = extract<39:32>(v2932)
  t474 = extract<31:24>(v2932)
  t475 = extract<23:16>(v2932)
  t476 = extract<15:8>(v2932)
  t477 = extract<63:56>(v2977)
  t478 = extract<55:48>(v2977)
  t479 = extract<47:40>(v2977)
  t480 = extract<39:32>(v2977)
  t481 = extract<31:24>(v2977)
  t482 = extract<23:16>(v2977)
  t483 = extract<15:8>(v2977)
  t484 = extract<63:56>(v2992)
  t485 = extract<55:48>(v2992)
  t486 = extract<47:40>(v2992)
  t487 = extract<39:32>(v2992)
  t488 = extract<31:24>(v2992)
  t489 = extract<23:16>(v2992)
  t490 = extract<15:8>(v2992)
  t491 = extract<63:56>(v3005)
  t492 = extract<55:48>(v3005)
  t493 = extract<47:40>(v3005)
  t494 = extract<39:32>(v3005)
  t495 = extract<31:24>(v3005)
  t496 = extract<23:16>(v3005)
  t497 = extract<15:8>(v3005)
  t498 = extract<31:0>(v3559)
  t499 = extract<31:0>(v3668)
  t500 = extract<31:0>(v3743)
  t501 = extract<63:56>(v3728)
  t502 = extract<55:48>(v3728)
  t503 = extract<47:40>(v3728)
  t504 = extract<39:32>(v3728)
  t505 = extract<31:24>(v3728)
  t506 = extract<23:16>(v3728)
  t507 = extract<15:8>(v3728)
  t508 = extract<31:0>(v3828)
  t509 = extract<31:0>(v3931)
  t510 = (v3970 - v3977)
  t511 = (extract<31:0>(v3994) & extract<31:0>(v3912))
  t512 = extract<31:0>(v4060)
  t513 = extract<31:0>(v4135)
  t514 = extract<63:56>(v4183)
  t515 = extract<55:48>(v4183)
  t516 = extract<47:40>(v4183)
  t517 = extract<39:32>(v4183)
  t518 = extract<31:24>(v4183)
  t519 = extract<23:16>(v4183)
  t520 = extract<15:8>(v4183)
  t521 = extract<31:0>(v4220)
  t522 = extract<63:56>(v4268)
  t523 = extract<55:48>(v4268)
  t524 = extract<47:40>(v4268)
  t525 = extract<39:32>(v4268)
  t526 = extract<31:24>(v4268)
  t527 = extract<23:16>(v4268)
  t528 = extract<15:8>(v4268)
  t529 = extract<31:0>(v4373)
  t530 = extract<63:56>(v4428)
  t531 = extract<55:48>(v4428)
  t532 = extract<47:40>(v4428)
  t533 = extract<39:32>(v4428)
  t534 = extract<31:24>(v4428)
  t535 = extract<23:16>(v4428)
  t536 = extract<15:8>(v4428)
  t537 = (0x1 & ((v4352 == 1) ? 0x1 : 0x0))
  t538 = zext<?>(v4450)
  t539 = (extract<31:0>(v4448) & v4451)
  t540 = extract<63:56>(v4455)
  t541 = extract<55:48>(v4455)
  t542 = extract<47:40>(v4455)
  t543 = extract<39:32>(v4455)
  t544 = extract<31:24>(v4454)
  t545 = extract<23:16>(v4454)
  t546 = extract<15:8>(v4454)
  t547 = extract<31:0>(v4492)
  t548 = extract<63:56>(v4531)
  t549 = extract<55:48>(v4531)
  t550 = extract<47:40>(v4531)
  t551 = extract<39:32>(v4531)
  t552 = extract<31:24>(v4531)
  t553 = extract<23:16>(v4531)
  t554 = extract<15:8>(v4531)
  t555 = extract<63:56>(v4551)
  t556 = extract<55:48>(v4551)
  t557 = extract<47:40>(v4551)
  t558 = extract<39:32>(v4551)
  t559 = extract<31:24>(v4551)
  t560 = extract<23:16>(v4551)
  t561 = extract<15:8>(v4551)
  t562 = extract<31:0>(v4605)
  t563 = extract<31:0>(v4699)
  t564 = extract<63:56>(v4747)
  t565 = extract<55:48>(v4747)
  t566 = extract<47:40>(v4747)
  t567 = extract<39:32>(v4747)
  t568 = extract<31:24>(v4747)
  t569 = extract<23:16>(v4747)
  t570 = extract<15:8>(v4747)
  t571 = extract<31:0>(v4784)
  t572 = extract<63:56>(v4832)
  t573 = extract<55:48>(v4832)
  t574 = extract<47:40>(v4832)
  t575 = extract<39:32>(v4832)
  t576 = extract<31:24>(v4832)
  t577 = extract<23:16>(v4832)
  t578 = extract<15:8>(v4832)
  t579 = extract<63:56>(v4852)
  t580 = extract<55:48>(v4852)
  t581 = extract<47:40>(v4852)
  t582 = extract<39:32>(v4852)
  t583 = extract<31:24>(v4852)
  t584 = extract<23:16>(v4852)
  t585 = extract<15:8>(v4852)
  t586 = extract<31:0>(v4950)
  t587 = extract<63:56>(v4998)
  t588 = extract<55:48>(v4998)
  t589 = extract<47:40>(v4998)
  t590 = extract<39:32>(v4998)
  t591 = extract<31:24>(v4998)
  t592 = extract<23:16>(v4998)
  t593 = extract<15:8>(v4998)
  t594 = (((v4922 == 1) ? 0x1 : 0x0) & 0x1)
  t595 = zext<?>(v5020)
  t596 = (extract<31:0>(v5018) & v5021)
  t597 = extract<63:56>(v5025)
  t598 = extract<55:48>(v5025)
  t599 = extract<47:40>(v5025)
  t600 = extract<39:32>(v5025)
  t601 = extract<31:24>(v5024)
  t602 = extract<23:16>(v5024)
  t603 = extract<15:8>(v5024)
  t604 = extract<31:0>(v5062)
  t605 = extract<63:56>(v4913)
  t606 = extract<55:48>(v4913)
  t607 = extract<47:40>(v4913)
  t608 = extract<39:32>(v4913)
  t609 = extract<31:24>(v4913)
  t610 = extract<23:16>(v4913)
  t611 = extract<15:8>(v4913)
  t612 = extract<31:0>(v5164)
  t613 = extract<63:56>(v5215)
  t614 = extract<55:48>(v5215)
  t615 = extract<47:40>(v5215)
  t616 = extract<39:32>(v5215)
  t617 = extract<31:24>(v5215)
  t618 = extract<23:16>(v5215)
  t619 = extract<15:8>(v5215)
  t620 = extract<31:0>(v5263)
  t621 = extract<31:0>(v5341)
  t622 = extract<31:0>(v5461)
  t623 = (v5507 - v5514)
  t624 = extract<31:0>(v5550)
  t625 = extract<63:56>(v5704)
  t626 = extract<55:48>(v5704)
  t627 = extract<47:40>(v5704)
  t628 = extract<39:32>(v5704)
  t629 = extract<31:24>(v5704)
  t630 = extract<23:16>(v5704)
  t631 = extract<15:8>(v5704)
  t632 = extract<63:56>(v5725)
  t633 = extract<55:48>(v5725)
  t634 = extract<47:40>(v5725)
  t635 = extract<39:32>(v5725)
  t636 = extract<31:24>(v5725)
  t637 = extract<23:16>(v5725)
  t638 = extract<15:8>(v5725)
  t639 = extract<31:0>(v5745)
  t640 = (v5747 & 0x1fffff)
  t641 = (v5760 & 0x40986)
  t642 = (v5763 + v5763)
  t643 = (0x40986 + extract<31:0>(v5745))
  t644 = (v5780 & 0x1fffff)
  t645 = -(v5771)
  t646 = extract<31:0>((v5745 + v5798))
  t647 = (v5806 + 0x40986)
  t648 = (v5809 & 0x1fffff)
  t649 = extract<31:0>(v5828)
  t650 = (v5835 & 0x1fffff)
  t651 = (extract<31:0>(v5848) & 0x11f876)
  t652 = (v5818 - v5789)
  t653 = (v5789 - v5750)
  t654 = ((extract<31:0>(v5828) + 0x8fc3b) + zext<?>(v5882))
  t655 = (v5888 - v5855)
  t656 = (v5899 - extract<31:0>(v5878))
  t657 = (v5908 & 0x1fffff)
  t658 = extract<31:0>(v5943)
  t659 = (v5950 & 0x1fffff)
  t660 = (extract<31:0>(v5963) & 0x1d3dc0)
  t661 = (v5888 & 0x1fffff)
  t662 = (v5855 | extract<31:0>(v5878))
  t663 = -(v5986)
  t664 = (v5994 & 0x1fffff)
  t665 = extract<31:0>(v6017)
  t666 = (v6019 & extract<31:0>(v5878))
  t667 = (v5933 - v5978)
  t668 = (v6022 | extract<31:0>(v6045))
  t669 = (v5978 - v5838)
  t670 = ((extract<31:0>(v5943) + 0xe9ee0) + zext<?>(v6057))
  t671 = (v6063 - v5970)
  t672 = (v6074 - v6047)
  t673 = (v6083 & 0x1fffff)
  t674 = (v6063 & 0x1fffff)
  t675 = (v5953 - v6132)
  t676 = (v6117 - v6132)
  t677 = (v6047 | v5970)
  t678 = -(v6181)
  t679 = (v6189 & 0x1fffff)
  t680 = (((((v6203 == 1) ? 0x1 : 0x0) & ((((~(v6039) & ~(v6043)) == 1) ? 0x1 : 0x0) | (((v6015 == 1) ? 0x1 : 0x0) & (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0)))) | (((~(v6159) & ~(v6163)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6142) & ~(v6146)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6125)))
  t681 = zext<?>(v6228)
  t682 = extract<63:56>(v6308)
  t683 = extract<55:48>(v6308)
  t684 = extract<47:40>(v6308)
  t685 = extract<39:32>(v6308)
  t686 = extract<31:24>(v6308)
  t687 = extract<23:16>(v6308)
  t688 = extract<15:8>(v6308)
  t689 = (((v7181 == 0) ? 0x1 : 0x0) & 0xea)
  t690 = zext<?>(v7199)
  t691 = extract<63:56>(v7323)
  t692 = extract<55:48>(v7323)
  t693 = extract<47:40>(v7323)
  t694 = extract<39:32>(v7323)
  t695 = extract<31:24>(v7323)
  t696 = extract<23:16>(v7323)
  t697 = extract<15:8>(v7323)
  t698 = extract<63:56>(v7336)
  t699 = extract<55:48>(v7336)
  t700 = extract<47:40>(v7336)
  t701 = extract<39:32>(v7336)
  t702 = extract<31:24>(v7336)
  t703 = extract<23:16>(v7336)
  t704 = extract<15:8>(v7336)
  t705 = extract<63:56>(v7109)
  t706 = extract<55:48>(v7109)
  t707 = extract<47:40>(v7109)
  t708 = extract<39:32>(v7109)
  t709 = extract<31:24>(v7109)
  t710 = extract<23:16>(v7109)
  t711 = extract<15:8>(v7109)
  t712 = extract<63:56>(v7287)
  t713 = extract<55:48>(v7287)
  t714 = extract<47:40>(v7287)
  t715 = extract<39:32>(v7287)
  t716 = extract<31:24>(v7287)
  t717 = extract<23:16>(v7287)
  t718 = extract<15:8>(v7287)
  t719 = extract<63:56>(v7242)
  t720 = extract<55:48>(v7242)
  t721 = extract<47:40>(v7242)
  t722 = extract<39:32>(v7242)
  t723 = extract<31:24>(v7242)
  t724 = extract<23:16>(v7242)
  t725 = extract<15:8>(v7242)
  t726 = (((v7319 == 0) ? 0x1 : 0x0) & 0xea)
  t727 = zext<?>(v7409)
  t728 = extract<63:56>(v7470)
  t729 = extract<55:48>(v7470)
  t730 = extract<47:40>(v7470)
  t731 = extract<39:32>(v7470)
  t732 = extract<31:24>(v7470)
  t733 = extract<23:16>(v7470)
  t734 = extract<15:8>(v7470)
  t735 = extract<63:56>(v7531)
  t736 = extract<55:48>(v7531)
  t737 = extract<47:40>(v7531)
  t738 = extract<39:32>(v7531)
  t739 = extract<31:24>(v7531)
  t740 = extract<23:16>(v7531)
  t741 = extract<15:8>(v7531)
  t742 = extract<63:56>(v7637)
  t743 = extract<55:48>(v7637)
  t744 = extract<47:40>(v7637)
  t745 = extract<39:32>(v7637)
  t746 = extract<31:24>(v7637)
  t747 = extract<23:16>(v7637)
  t748 = extract<15:8>(v7637)
  t749 = extract<63:56>(v7668)
  t750 = extract<55:48>(v7668)
  t751 = extract<47:40>(v7668)
  t752 = extract<39:32>(v7668)
  t753 = extract<31:24>(v7668)
  t754 = extract<23:16>(v7668)
  t755 = extract<15:8>(v7668)
  t756 = extract<63:56>(v7874)
  t757 = extract<55:48>(v7874)
  t758 = extract<47:40>(v7874)
  t759 = extract<39:32>(v7874)
  t760 = extract<31:24>(v7874)
  t761 = extract<23:16>(v7874)
  t762 = extract<15:8>(v7874)
  t763 = extract<63:56>(v7882)
  t764 = extract<55:48>(v7882)
  t765 = extract<47:40>(v7882)
  t766 = extract<39:32>(v7882)
  t767 = extract<31:24>(v7882)
  t768 = extract<23:16>(v7882)
  t769 = extract<15:8>(v7882)
  t770 = extract<63:56>(v7914)
  t771 = extract<55:48>(v7914)
  t772 = extract<47:40>(v7914)
  t773 = extract<39:32>(v7914)
  t774 = extract<31:24>(v7914)
  t775 = extract<23:16>(v7914)
  t776 = extract<15:8>(v7914)
  t777 = extract<63:56>(v7912)
  t778 = extract<55:48>(v7912)
  t779 = extract<47:40>(v7912)
  t780 = extract<39:32>(v7912)
  t781 = extract<31:24>(v7912)
  t782 = extract<23:16>(v7912)
  t783 = extract<15:8>(v7912)
  t784 = extract<63:56>(v7868)
  t785 = extract<55:48>(v7868)
  t786 = extract<47:40>(v7868)
  t787 = extract<39:32>(v7868)
  t788 = extract<31:24>(v7868)
  t789 = extract<23:16>(v7868)
  t790 = extract<15:8>(v7868)
  t791 = extract<7:0>(v8094)
  t792 = (0x2 * extract<7:0>(v8094))
  t793 = (0x3 * extract<7:0>(v8094))
  t794 = (0x4 * extract<7:0>(v8094))
  t795 = (0x5 * extract<7:0>(v8094))
  t796 = (0x6 * extract<7:0>(v8094))
  t797 = (0x7 * extract<7:0>(v8094))
  t798 = (0x8 * extract<7:0>(v8094))
  t799 = (0x9 * extract<7:0>(v8094))
  t800 = (0xa * extract<7:0>(v8094))
  t801 = (0xb * extract<7:0>(v8094))
  t802 = (0xc * extract<7:0>(v8094))
  t803 = (0xd * extract<7:0>(v8094))
  t804 = (0xe * extract<7:0>(v8094))
  t805 = (0xf * extract<7:0>(v8094))
  t806 = (0x10 * extract<7:0>(v8094))
  t807 = (0x11 * extract<7:0>(v8094))
  t808 = (0x12 * extract<7:0>(v8094))
  t809 = (0x13 * extract<7:0>(v8094))
  t810 = (0x14 * extract<7:0>(v8094))
  t811 = (0x15 * extract<7:0>(v8094))
  t812 = (0x16 * extract<7:0>(v8094))
  t813 = (0x17 * extract<7:0>(v8094))
  t814 = (0x18 * extract<7:0>(v8094))
  t815 = (0x19 * extract<7:0>(v8094))
  t816 = (0x1a * extract<7:0>(v8094))
  t817 = (0x1b * extract<7:0>(v8094))
  t818 = (0x1c * extract<7:0>(v8094))
  t819 = (0x1d * extract<7:0>(v8094))
  t820 = (0x1e * extract<7:0>(v8094))
  t821 = (0x1f * extract<7:0>(v8094))
  t822 = (0x20 * extract<7:0>(v8094))
  t823 = (0x21 * extract<7:0>(v8094))
  t824 = (0x22 * extract<7:0>(v8094))
  t825 = (0x23 * extract<7:0>(v8094))
  t826 = (0x24 * extract<7:0>(v8094))
  t827 = (0x25 * extract<7:0>(v8094))
  t828 = (0x26 * extract<7:0>(v8094))
  t829 = (0x27 * extract<7:0>(v8094))
  t830 = (0x28 * extract<7:0>(v8094))
  t831 = (0x29 * extract<7:0>(v8094))
  t832 = (0x2a * extract<7:0>(v8094))
  t833 = (0x2b * extract<7:0>(v8094))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425b39ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d777e4: mov rbp, rsp
    rbp = v2770;

    // 0x141d777f5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d777fd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d77806: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d77817: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141d77823: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141d7782b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141d7785b: mov rax, rsi
    rax = v2857;

    // 0x141d7785e: mov r9, rsi
    r9 = v2857;

    // 0x141d7787b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141d7788b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d7789a: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x141d778a2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d778ae: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141d778ba: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141d778c2: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141d778ce: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141d77a06: sub rcx, r11
    rcx = t1;

    // 0x141d77a0d: mov r15, r14
    r15 = v2878;

    // 0x141d77a34: mov r8, rsi
    r8 = v3391;

    // 0x141d77a6c: imul rsi, r8
    rsi = v3425;

    // 0x141d77a8a: mov r14, rcx
    r14 = v3485;

    // 0x141d77aba: mov r11, rax
    r11 = v3532;

    // 0x141d77ac7: mov r9, r10
    r9 = v2962;

    // 0x141d77aca: xor r9, r8
    r9 = t2;

    // 0x141d77acd: imul r9, r8
    r9 = t3;

    // 0x141d77ad1: mov rdx, r9
    rdx = v3553;

    // 0x141d77ad4: shr rdx, 0x3c
    rdx = t4;

    // 0x141d77ade: mov rsi, r9
    rsi = v3553;

    // 0x141d77ae3: shr rsi, cl
    rsi = t5;

    // 0x141d77ae6: mov ecx, edx
    rcx = t6;

    // 0x141d77ae8: shr rsi, cl
    rsi = t7;

    // 0x141d77aef: mov r13, r15
    r13 = v3358;

    // 0x141d77af6: add r11, rdi
    r11 = v3540;

    // 0x141d77b00: xor rsi, r9
    rsi = t8;

    // 0x141d77b03: imul rsi, r8
    rsi = t9;

    // 0x141d77b11: mov r8, r10
    r8 = v2962;

    // 0x141d77b14: xor r8, rdi
    r8 = t10;

    // 0x141d77b17: imul r8, rdi
    r8 = t11;

    // 0x141d77b1b: mov rdx, r8
    rdx = v3662;

    // 0x141d77b1e: shr rdx, 0x3c
    rdx = t12;

    // 0x141d77b22: mov r9, r8
    r9 = v3662;

    // 0x141d77b27: shr r9, cl
    r9 = t13;

    // 0x141d77b2a: mov ecx, edx
    rcx = t14;

    // 0x141d77b2c: shr r9, cl
    r9 = t15;

    // 0x141d77b2f: xor r9, r8
    r9 = t16;

    // 0x141d77b32: imul r9, rdi
    r9 = t17;

    // 0x141d77b36: xor r9, rsi
    r9 = t18;

    // 0x141d77b43: add rdi, r9
    rdi = t19;

    // 0x141d77b50: mov r9, r10
    r9 = v2962;

    // 0x141d77b53: mov r11, r10
    r11 = v2962;

    // 0x141d77b56: xor r9, r8
    r9 = t20;

    // 0x141d77b59: imul r9, r8
    r9 = t21;

    // 0x141d77b5d: mov rdx, r9
    rdx = v3737;

    // 0x141d77b60: shr rdx, 0x3c
    rdx = t22;

    // 0x141d77b64: mov r10, r9
    r10 = v3737;

    // 0x141d77b69: shr r10, cl
    r10 = t23;

    // 0x141d77b6c: mov ecx, edx
    rcx = t24;

    // 0x141d77b6e: shr r10, cl
    r10 = t25;

    // 0x141d77b71: xor r10, r9
    r10 = t26;

    // 0x141d77b74: imul r10, r8
    r10 = t27;

    // 0x141d77b78: xor r10, rsi
    r10 = t28;

    // 0x141d77b85: xor r9, r10
    r9 = t29;

    // 0x141d77b92: mov r10, r11
    r10 = v3728;

    // 0x141d77b95: mov r15, r11
    r15 = v3728;

    // 0x141d77b9f: xor r10, r8
    r10 = t30;

    // 0x141d77ba2: imul r10, r8
    r10 = t31;

    // 0x141d77ba6: mov rdx, r10
    rdx = v3822;

    // 0x141d77ba9: shr rdx, 0x3c
    rdx = t32;

    // 0x141d77bad: mov r11, r10
    r11 = v3822;

    // 0x141d77bb2: shr r11, cl
    r11 = t33;

    // 0x141d77bb5: mov ecx, edx
    rcx = t34;

    // 0x141d77bb7: shr r11, cl
    r11 = t35;

    // 0x141d77bba: xor r11, r10
    r11 = t36;

    // 0x141d77bbd: imul r11, r8
    r11 = t37;

    // 0x141d77bc1: xor r11, rsi
    r11 = t38;

    // 0x141d77bce: xor rcx, r11
    rcx = t39;

    // 0x141d77bdf: or rcx, r9
    rcx = t40;

    // 0x141d77be2: sete r8b
    r8 = t41;

    // 0x141d77bf0: mov r10, r15
    r10 = v3802;

    // 0x141d77bf3: xor r10, r9
    r10 = t42;

    // 0x141d77bf6: imul r10, r9
    r10 = t43;

    // 0x141d77bfa: mov rdx, r10
    rdx = v3925;

    // 0x141d77bfd: shr rdx, 0x3c
    rdx = t44;

    // 0x141d77c01: mov r11, r10
    r11 = v3925;

    // 0x141d77c06: shr r11, cl
    r11 = t45;

    // 0x141d77c09: mov ecx, edx
    rcx = t46;

    // 0x141d77c0b: shr r11, cl
    r11 = t47;

    // 0x141d77c0e: xor r11, r10
    r11 = t48;

    // 0x141d77c11: imul r11, r9
    r11 = t49;

    // 0x141d77c15: xor r11, rsi
    r11 = t50;

    // 0x141d77c28: sete r13b
    r13 = t51;

    // 0x141d77c2c: and r13d, r8d
    r13 = t52;

    // 0x141d77c2f: imul r13, rdi
    r13 = t53;

    // 0x141d77c61: mov r9, qword ptr [rbp - 0x10]
    r9 = v2932;

    // 0x141d77c65: mov r8, r9
    r8 = v4043;

    // 0x141d77c68: xor r8, rsi
    r8 = t54;

    // 0x141d77c6b: imul r8, rsi
    r8 = t55;

    // 0x141d77c6f: mov rdx, r8
    rdx = v4054;

    // 0x141d77c72: shr rdx, 0x3c
    rdx = t56;

    // 0x141d77c7c: mov r10, r8
    r10 = v4054;

    // 0x141d77c81: shr r10, cl
    r10 = t57;

    // 0x141d77c84: mov ecx, edx
    rcx = t58;

    // 0x141d77c86: shr r10, cl
    r10 = t59;

    // 0x141d77c89: xor r10, r8
    r10 = t60;

    // 0x141d77c8c: imul r10, rsi
    r10 = t61;

    // 0x141d77c9a: mov r8, r9
    r8 = v4043;

    // 0x141d77c9d: mov r14, r9
    r14 = v4043;

    // 0x141d77ca0: xor r8, rsi
    r8 = t62;

    // 0x141d77ca3: imul r8, rsi
    r8 = t63;

    // 0x141d77ca7: mov rdx, r8
    rdx = v4129;

    // 0x141d77caa: shr rdx, 0x3c
    rdx = t64;

    // 0x141d77cae: mov r9, r8
    r9 = v4129;

    // 0x141d77cb3: shr r9, cl
    r9 = t65;

    // 0x141d77cb6: mov ecx, edx
    rcx = t66;

    // 0x141d77cb8: shr r9, cl
    r9 = t67;

    // 0x141d77cbb: xor r9, r8
    r9 = t68;

    // 0x141d77cbe: imul r9, rsi
    r9 = t69;

    // 0x141d77cc2: xor r9, r10
    r9 = t70;

    // 0x141d77ccf: xor rcx, r9
    rcx = t71;

    // 0x141d77cd2: mov r11, rcx
    r11 = v4183;

    // 0x141d77ce6: mov r8, r14
    r8 = v4120;

    // 0x141d77ce9: xor r8, rsi
    r8 = t72;

    // 0x141d77cec: imul r8, rsi
    r8 = t73;

    // 0x141d77cf0: mov rdx, r8
    rdx = v4214;

    // 0x141d77cf3: shr rdx, 0x3c
    rdx = t74;

    // 0x141d77cf7: mov r9, r8
    r9 = v4214;

    // 0x141d77cfc: shr r9, cl
    r9 = t75;

    // 0x141d77cff: mov ecx, edx
    rcx = t76;

    // 0x141d77d01: shr r9, cl
    r9 = t77;

    // 0x141d77d04: xor r9, r8
    r9 = t78;

    // 0x141d77d07: imul r9, rsi
    r9 = t79;

    // 0x141d77d0b: xor r9, r10
    r9 = t80;

    // 0x141d77d18: xor rcx, r9
    rcx = t81;

    // 0x141d77d1b: mov rdx, rcx
    rdx = v4268;

    // 0x141d77d2f: mov rsi, rbx
    rsi = v2859;

    // 0x141d77d45: sub rbx, r13
    rbx = t82;

    // 0x141d77d48: add rbx, 0xb73b
    rbx = t83;

    // 0x141d77d4f: imul rbx, rcx
    rbx = v4333;

    // 0x141d77d53: mov rcx, r11
    rcx = v4190;

    // 0x141d77d56: or rcx, rdx
    rcx = t84;

    // 0x141d77d59: sete r8b
    r8 = t85;

    // 0x141d77d67: mov r11, r14
    r11 = v4120;

    // 0x141d77d6a: xor r11, r9
    r11 = t86;

    // 0x141d77d6d: imul r11, r9
    r11 = t87;

    // 0x141d77d71: mov rdx, r11
    rdx = v4367;

    // 0x141d77d74: shr rdx, 0x3c
    rdx = t88;

    // 0x141d77d78: mov r15, r11
    r15 = v4367;

    // 0x141d77d7d: shr r15, cl
    r15 = t89;

    // 0x141d77d80: mov ecx, edx
    rcx = t90;

    // 0x141d77d82: shr r15, cl
    r15 = t91;

    // 0x141d77d85: xor r15, r11
    r15 = t92;

    // 0x141d77d88: imul r15, r9
    r15 = t93;

    // 0x141d77d8c: and dil, r8b
    rdi = t94;

    // 0x141d77d8f: xor r15, r10
    r15 = t95;

    // 0x141d77d9c: xor rcx, r15
    rcx = t96;

    // 0x141d77dab: sete dl
    rdx = t97;

    // 0x141d77dae: movzx ecx, dil
    rcx = t98;

    // 0x141d77db2: and edx, ecx
    rdx = t99;

    // 0x141d77db4: mov r11, rdx
    r11 = v4455;

    // 0x141d77dc8: mov r8, r14
    r8 = v4120;

    // 0x141d77dcb: xor r8, rdi
    r8 = t100;

    // 0x141d77dce: imul r8, rdi
    r8 = t101;

    // 0x141d77dd2: mov rdx, r8
    rdx = v4486;

    // 0x141d77dd5: shr rdx, 0x3c
    rdx = t102;

    // 0x141d77dd9: mov r9, r8
    r9 = v4486;

    // 0x141d77dde: shr r9, cl
    r9 = t103;

    // 0x141d77de1: mov ecx, edx
    rcx = t104;

    // 0x141d77de3: shr r9, cl
    r9 = t105;

    // 0x141d77de6: xor r9, r8
    r9 = t106;

    // 0x141d77de9: imul r9, rdi
    r9 = t107;

    // 0x141d77ded: xor r9, r10
    r9 = t108;

    // 0x141d77df7: mov rax, qword ptr [rbp - 0x70]
    rax = v2803;

    // 0x141d77dfb: add rax, r13
    rax = t109;

    // 0x141d77e02: add r13, rbx
    r13 = t110;

    // 0x141d77e05: mov rdi, r9
    rdi = v4531;

    // 0x141d77e08: sub rdi, r13
    rdi = t111;

    // 0x141d77e15: mov r9, r14
    r9 = v4120;

    // 0x141d77e18: xor r9, r8
    r9 = t112;

    // 0x141d77e1b: imul r9, r8
    r9 = t113;

    // 0x141d77e1f: mov rdx, r9
    rdx = v4599;

    // 0x141d77e22: shr rdx, 0x3c
    rdx = t114;

    // 0x141d77e30: mov r10, r9
    r10 = v4599;

    // 0x141d77e35: shr r10, cl
    r10 = t115;

    // 0x141d77e38: mov ecx, edx
    rcx = t116;

    // 0x141d77e3a: shr r10, cl
    r10 = t117;

    // 0x141d77e47: add r12, rdi
    r12 = t118;

    // 0x141d77e4a: xor r10, r9
    r10 = t119;

    // 0x141d77e4d: imul r10, r8
    r10 = t120;

    // 0x141d77e5b: mov r8, r14
    r8 = v4120;

    // 0x141d77e5e: xor r8, rdi
    r8 = t121;

    // 0x141d77e61: imul r8, rdi
    r8 = t122;

    // 0x141d77e65: mov rdx, r8
    rdx = v4693;

    // 0x141d77e68: shr rdx, 0x3c
    rdx = t123;

    // 0x141d77e6c: mov r9, r8
    r9 = v4693;

    // 0x141d77e71: shr r9, cl
    r9 = t124;

    // 0x141d77e74: mov ecx, edx
    rcx = t125;

    // 0x141d77e76: shr r9, cl
    r9 = t126;

    // 0x141d77e79: xor r9, r8
    r9 = t127;

    // 0x141d77e7c: imul r9, rdi
    r9 = t128;

    // 0x141d77e80: xor r9, r10
    r9 = t129;

    // 0x141d77e8d: xor rcx, r9
    rcx = t130;

    // 0x141d77e90: mov r15, rcx
    r15 = v4747;

    // 0x141d77ea4: mov r8, r14
    r8 = v4120;

    // 0x141d77ea7: xor r8, rdi
    r8 = t131;

    // 0x141d77eaa: imul r8, rdi
    r8 = t132;

    // 0x141d77eae: mov rdx, r8
    rdx = v4778;

    // 0x141d77eb1: shr rdx, 0x3c
    rdx = t133;

    // 0x141d77eb5: mov r9, r8
    r9 = v4778;

    // 0x141d77eba: shr r9, cl
    r9 = t134;

    // 0x141d77ebd: mov ecx, edx
    rcx = t135;

    // 0x141d77ebf: shr r9, cl
    r9 = t136;

    // 0x141d77ec2: xor r9, r8
    r9 = t137;

    // 0x141d77ec5: imul r9, rdi
    r9 = t138;

    // 0x141d77ec9: xor r9, r10
    r9 = t139;

    // 0x141d77ed6: xor rcx, r9
    rcx = t140;

    // 0x141d77ed9: mov rdx, rcx
    rdx = v4832;

    // 0x141d77ee3: imul r12, r11
    r12 = t141;

    // 0x141d77eed: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3391;

    // 0x141d77ef4: add r13, r12
    r13 = t142;

    // 0x141d77f01: sub rdi, r13
    rdi = t143;

    // 0x141d77f0b: imul rdi, rcx
    rdi = v4888;

    // 0x141d77f0f: mov r12, rdi
    r12 = v4909;

    // 0x141d77f12: mov rcx, r15
    rcx = v4754;

    // 0x141d77f15: or rcx, rdx
    rcx = t144;

    // 0x141d77f18: sete r8b
    r8 = t145;

    // 0x141d77f1c: and r8b, sil
    r8 = t146;

    // 0x141d77f29: mov r11, r14
    r11 = v4120;

    // 0x141d77f2c: xor r11, r9
    r11 = t147;

    // 0x141d77f2f: imul r11, r9
    r11 = t148;

    // 0x141d77f33: mov rdx, r11
    rdx = v4944;

    // 0x141d77f36: shr rdx, 0x3c
    rdx = t149;

    // 0x141d77f3a: mov r15, r11
    r15 = v4944;

    // 0x141d77f3f: shr r15, cl
    r15 = t150;

    // 0x141d77f42: mov ecx, edx
    rcx = t151;

    // 0x141d77f44: shr r15, cl
    r15 = t152;

    // 0x141d77f47: xor r15, r11
    r15 = t153;

    // 0x141d77f4a: imul r15, r9
    r15 = t154;

    // 0x141d77f4e: xor r15, r10
    r15 = t155;

    // 0x141d77f5b: xor rcx, r15
    rcx = t156;

    // 0x141d77f6a: sete dl
    rdx = t157;

    // 0x141d77f6d: movzx ecx, r8b
    rcx = t158;

    // 0x141d77f71: and edx, ecx
    rdx = t159;

    // 0x141d77f73: mov rdi, rdx
    rdi = v5025;

    // 0x141d77f84: mov r9, r14
    r9 = v4120;

    // 0x141d77f87: xor r9, r8
    r9 = t160;

    // 0x141d77f8a: imul r9, r8
    r9 = t161;

    // 0x141d77f8e: mov rdx, r9
    rdx = v5056;

    // 0x141d77f91: shr rdx, 0x3c
    rdx = t162;

    // 0x141d77f95: mov r11, r9
    r11 = v5056;

    // 0x141d77f9a: shr r11, cl
    r11 = t163;

    // 0x141d77f9d: mov ecx, edx
    rcx = t164;

    // 0x141d77f9f: shr r11, cl
    r11 = t165;

    // 0x141d77fa2: xor r11, r9
    r11 = t166;

    // 0x141d77fa5: imul r11, r8
    r11 = t167;

    // 0x141d77fa9: xor r11, r10
    r11 = t168;

    // 0x141d77fac: sub r11, r13
    r11 = t169;

    // 0x141d77fb6: sub r11, r12
    r11 = t170;

    // 0x141d77fc3: add r14, r11
    r14 = t171;

    // 0x141d77fd0: mov r8, qword ptr [rbp - 0x58]
    r8 = v2992;

    // 0x141d77fd4: mov r9, r8
    r9 = v5147;

    // 0x141d77fd7: xor r9, rax
    r9 = t172;

    // 0x141d77fda: imul r9, rax
    r9 = t173;

    // 0x141d77fde: mov rdx, r9
    rdx = v5158;

    // 0x141d77fe1: shr rdx, 0x3c
    rdx = t174;

    // 0x141d77fe5: mov r10, qword ptr [rbp - 0x38]
    r10 = v4303;

    // 0x141d77ff0: mov r11, r9
    r11 = v5158;

    // 0x141d77ff5: shr r11, cl
    r11 = t175;

    // 0x141d77ff8: mov ecx, edx
    rcx = t176;

    // 0x141d77ffa: shr r11, cl
    r11 = t177;

    // 0x141d77ffd: imul r14, rdi
    r14 = t178;

    // 0x141d78001: lea rcx, [r12 + r14]
    rcx = t179;

    // 0x141d7800c: add rcx, r13
    rcx = t180;

    // 0x141d78019: sub r15, rcx
    r15 = t181;

    // 0x141d78026: mov rdx, r8
    rdx = v5147;

    // 0x141d78029: xor rdx, rdi
    rdx = t182;

    // 0x141d7802c: imul rdx, rdi
    rdx = t183;

    // 0x141d78030: mov rsi, rdx
    rsi = v5257;

    // 0x141d78033: shr rsi, 0x3c
    rsi = t184;

    // 0x141d78037: mov r12, rdx
    r12 = v5257;

    // 0x141d7803c: shr r12, cl
    r12 = t185;

    // 0x141d7803f: mov ecx, esi
    rcx = t186;

    // 0x141d78041: shr r12, cl
    r12 = t187;

    // 0x141d78044: xor r11, r9
    r11 = t188;

    // 0x141d78051: imul r11, rcx
    r11 = t189;

    // 0x141d78055: xor r12, rdx
    r12 = t190;

    // 0x141d78058: imul r12, rdi
    r12 = t191;

    // 0x141d7805c: xor r12, r11
    r12 = t192;

    // 0x141d78069: mov r9, r8
    r9 = v5147;

    // 0x141d7806c: mov rdi, r8
    rdi = v5147;

    // 0x141d7806f: xor rdi, rsi
    rdi = t193;

    // 0x141d78072: imul rdi, rsi
    rdi = t194;

    // 0x141d78076: mov rdx, rdi
    rdx = v5335;

    // 0x141d78079: shr rdx, 0x3c
    rdx = t195;

    // 0x141d7807d: mov r8, rdi
    r8 = v5335;

    // 0x141d78082: shr r8, cl
    r8 = t196;

    // 0x141d78085: mov ecx, edx
    rcx = t197;

    // 0x141d78087: shr r8, cl
    r8 = t198;

    // 0x141d78094: xor rcx, r12
    rcx = t199;

    // 0x141d78097: xor r8, rdi
    r8 = t200;

    // 0x141d7809a: imul r8, rsi
    r8 = t201;

    // 0x141d7809e: xor r8, r11
    r8 = t202;

    // 0x141d780ab: xor rdx, r8
    rdx = t203;

    // 0x141d780ae: mov r12, qword ptr [rbp - 0x18]
    r12 = v3358;

    // 0x141d780c4: or rdx, rcx
    rdx = t204;

    // 0x141d780c7: sete r8b
    r8 = t205;

    // 0x141d780d5: mov rdi, r9
    rdi = v5324;

    // 0x141d780d8: mov r10, r9
    r10 = v5324;

    // 0x141d780db: xor rdi, rsi
    rdi = t206;

    // 0x141d780de: imul rdi, rsi
    rdi = t207;

    // 0x141d780e2: mov rdx, rdi
    rdx = v5455;

    // 0x141d780e5: shr rdx, 0x3c
    rdx = t208;

    // 0x141d780e9: mov r9, rdi
    r9 = v5455;

    // 0x141d780ee: shr r9, cl
    r9 = t209;

    // 0x141d780f1: mov ecx, edx
    rcx = t210;

    // 0x141d780f3: shr r9, cl
    r9 = t211;

    // 0x141d780f6: and r8b, r12b
    r8 = t212;

    // 0x141d780f9: xor r9, rdi
    r9 = t213;

    // 0x141d780fc: imul r9, rsi
    r9 = t214;

    // 0x141d78100: xor r9, r11
    r9 = t215;

    // 0x141d78112: sete dl
    rdx = t216;

    // 0x141d78115: mov r12, rdx
    r12 = v5531;

    // 0x141d78122: xor r10, rsi
    r10 = t217;

    // 0x141d78125: imul r10, rsi
    r10 = t218;

    // 0x141d78129: mov rdx, r10
    rdx = v5544;

    // 0x141d7812c: shr rdx, 0x3c
    rdx = t219;

    // 0x141d78130: mov r9, r10
    r9 = v5544;

    // 0x141d78135: shr r9, cl
    r9 = t220;

    // 0x141d78138: mov ecx, edx
    rcx = t221;

    // 0x141d7813a: shr r9, cl
    r9 = t222;

    // 0x141d78148: xor r9, r10
    r9 = t223;

    // 0x141d7814b: imul r9, rsi
    r9 = t224;

    // 0x141d7814f: xor r9, r11
    r9 = t225;

    // 0x141d78152: sub r9, r13
    r9 = t226;

    // 0x141d78155: sub r9, qword ptr [rbp - 0x88]
    r9 = t227;

    // 0x141d7815c: sub r9, r14
    r9 = t228;

    // 0x141d7815f: sub r9, r15
    r9 = v5632;

    // 0x141d7816c: add rax, r9
    rax = t229;

    // 0x141d7816f: add rbx, qword ptr [rbp - 0x78]
    rbx = t230;

    // 0x141d78173: add rbx, qword ptr [rbp - 0x28]
    rbx = t231;

    // 0x141d78177: add rbx, qword ptr [rbp - 0x90]
    rbx = t232;

    // 0x141d7817e: add rbx, r15
    rbx = v5674;

    // 0x141d7818b: add rcx, rbx
    rcx = t233;

    // 0x141d78192: add rcx, rax
    rcx = v5692;

    // 0x141d78199: mov r13, qword ptr [rbp - 0x20]
    r13 = v5025;

    // 0x141d7819d: or r13, qword ptr [rbp - 0x68]
    r13 = t234;

    // 0x141d781aa: mov r14, qword ptr [rbp - 0x10]
    r14 = v2932;

    // 0x141d781ae: mov ecx, r14d
    rcx = t235;

    // 0x141d781b1: and ecx, esi
    rcx = t236;

    // 0x141d781b9: mov eax, r14d
    rax = t237;

    // 0x141d781bc: and eax, r8d
    rax = t238;

    // 0x141d781bf: add eax, eax
    rax = t239;

    // 0x141d781c1: add r8d, r14d
    r8 = t240;

    // 0x141d781c4: and r8d, esi
    r8 = t241;

    // 0x141d781c7: neg eax
    rax = t242;

    // 0x141d781c9: lea edx, [r14 + rax]
    rdx = t243;

    // 0x141d781cd: add edx, 0x40986
    rdx = t244;

    // 0x141d781d3: and edx, esi
    rdx = t245;

    // 0x141d781d5: mov rdi, r14
    rdi = v5745;

    // 0x141d781d8: shr rdi, 0x15
    rdi = t246;

    // 0x141d781dc: mov ebx, edi
    rbx = t247;

    // 0x141d781de: and ebx, esi
    rbx = t248;

    // 0x141d781e0: mov r10, r14
    r10 = v5745;

    // 0x141d781e3: shr r10, 0x14
    r10 = t249;

    // 0x141d781e7: and r10d, 0x11f876
    r10 = t250;

    // 0x141d781f3: seta al
    rax = t251;

    // 0x141d781f9: adc edi, 0x8fc3b
    rdi = t252;

    // 0x141d781ff: mov ecx, edi
    rcx = t252;

    // 0x141d78201: sub ecx, r10d
    rcx = t253;

    // 0x141d78204: sub ecx, eax
    rcx = t254;

    // 0x141d78206: mov r12d, ecx
    r12 = t254;

    // 0x141d78209: shl rcx, 0x15
    rcx = t255;

    // 0x141d7820d: or rdx, rcx
    rdx = t256;

    // 0x141d78210: and r12d, esi
    r12 = t257;

    // 0x141d78213: mov r8, r14
    r8 = v5745;

    // 0x141d78216: shr r8, 0x2a
    r8 = t258;

    // 0x141d7821a: mov r9d, r8d
    r9 = t259;

    // 0x141d7821d: and r9d, esi
    r9 = t260;

    // 0x141d78220: mov rcx, r14
    rcx = v5745;

    // 0x141d78223: shr rcx, 0x29
    rcx = t261;

    // 0x141d78227: and ecx, 0x1d3dc0
    rcx = t262;

    // 0x141d7822d: and edi, esi
    rdi = t263;

    // 0x141d7822f: or r10d, eax
    r10 = t264;

    // 0x141d78232: neg r10d
    r10 = t265;

    // 0x141d7823f: sete r11b
    r11 = t266;

    // 0x141d78243: mov r15d, r11d
    r15 = t267;

    // 0x141d78246: and r15d, eax
    r15 = t268;

    // 0x141d7824f: seta r10b
    r10 = t269;

    // 0x141d78253: or r15d, r10d
    r15 = t270;

    // 0x141d78258: adc r8d, 0xe9ee0
    r8 = t271;

    // 0x141d7825f: mov edi, r8d
    rdi = t271;

    // 0x141d78262: sub edi, ecx
    rdi = t272;

    // 0x141d78264: sub edi, r15d
    rdi = t273;

    // 0x141d78267: mov ebx, edi
    rbx = t273;

    // 0x141d78269: shl rdi, 0x2a
    rdi = t274;

    // 0x141d78277: and rdx, r12
    rdx = t275;

    // 0x141d7827a: or rdx, rdi
    rdx = t276;

    // 0x141d7827d: and ebx, esi
    rbx = t277;

    // 0x141d7827f: shr r14, 0x3f
    r14 = t278;

    // 0x141d78283: and r8d, esi
    r8 = t279;

    // 0x141d78289: seta dil
    rdi = t280;

    // 0x141d7828d: xor dil, r14b
    rdi = t281;

    // 0x141d78293: seta bl
    rbx = t282;

    // 0x141d78296: and r11b, al
    r11 = t283;

    // 0x141d78299: or r10b, r11b
    r10 = t284;

    // 0x141d7829c: or r15d, ecx
    r15 = t285;

    // 0x141d7829f: neg r15d
    r15 = t286;

    // 0x141d782a9: sete al
    rax = t287;

    // 0x141d782ac: and al, r10b
    rax = t288;

    // 0x141d782af: or al, bl
    rax = t289;

    // 0x141d782b1: xor al, dil
    rax = t290;

    // 0x141d782b4: movzx eax, al
    rax = t291;

    // 0x141d782b7: shl rax, 0x3f
    rax = t292;

    // 0x141d782bb: btr rdx, 0x3f
    rdx = t293;

    // 0x141d782c0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2816;

    // 0x141d782c4: sub rdx, rdi
    rdx = t294;

    // 0x141d782c7: add rdx, rax
    rdx = t295;

    // 0x141d782ca: imul rdx, r13
    rdx = t296;

    // 0x141d782ce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2977;

    // 0x141d782d2: sub rcx, rdi
    rcx = t297;

    // 0x141d782d5: lea rax, [rdx + rdi]
    rax = t298;

    // 0x141d782d9: sub rcx, rdx
    rcx = t299;

    // 0x141d782dc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5580;

    // 0x141d782e0: or rdx, qword ptr [rbp - 0x60]
    rdx = v5416;

    // 0x141d782ec: add rcx, rax
    rcx = v6274;

    // 0x141d782f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2964;

    // 0x141d782fc: mov rdx, rcx
    rdx = v6329;

    // 0x141d78310: mov r8, r15
    r8 = v6354;

    // 0x141d78322: add r8, rax
    r8 = v6367;

    // 0x141d7832c: mov r14, rdi
    r14 = v6390;

    // 0x141d78333: add r14, r8
    r14 = v6382;

    // 0x141d7836f: mov r13, rbx
    r13 = v6420;

    // 0x141d783c0: mov rax, qword ptr [rbp - 0x48]
    rax = v2964;

    // 0x141d783df: mov rcx, rbx
    rcx = v6420;

    // 0x141d78479: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3456;

    // 0x141d78480: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3621;

    // 0x141d78487: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3883;

    // 0x141d784b6: btr r10, 0x3f
    r10 = v6906;

    // 0x141d784bb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2829;

    // 0x141d784c2: sub r10, rdx
    r10 = t300;

    // 0x141d784c5: add r10, rax
    r10 = v7053;

    // 0x141d784c8: mov r13, qword ptr [rbp - 0x28]
    r13 = v5725;

    // 0x141d784cc: imul r10, r13
    r10 = t301;

    // 0x141d784d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v3257;

    // 0x141d784d4: mov rcx, r11
    rcx = v7075;

    // 0x141d784d7: sub rcx, rdx
    rcx = t302;

    // 0x141d784da: sub rcx, r10
    rcx = t303;

    // 0x141d784dd: mov r9, qword ptr [rbp - 0x10]
    r9 = v6286;

    // 0x141d784e5: add rcx, r10
    rcx = v7071;

    // 0x141d784e8: add rcx, rdx
    rcx = t304;

    // 0x141d78500: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2844;

    // 0x141d78507: sub rdx, rsi
    rdx = t305;

    // 0x141d78514: add rax, rdx
    rax = t306;

    // 0x141d78517: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4998;

    // 0x141d7851e: or r8, qword ptr [rbp - 0xa8]
    r8 = t307;

    // 0x141d78532: or r8, qword ptr [rbp - 0xb0]
    r8 = t308;

    // 0x141d78539: setne bl
    rbx = t309;

    // 0x141d7853c: or bl, dil
    rbx = t309;

    // 0x141d7853f: and bl, dl
    rbx = t310;

    // 0x141d78541: movzx edx, bl
    rdx = t311;

    // 0x141d78544: mov r8, r9
    r8 = v7095;

    // 0x141d78547: or rdx, r9
    rdx = v7201;

    // 0x141d7854a: imul rdx, rax
    rdx = t312;

    // 0x141d7855b: mov rsi, r11
    rsi = v7075;

    // 0x141d7855e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3728;

    // 0x141d78565: sub rsi, rdi
    rsi = t313;

    // 0x141d7856c: add rsi, rdi
    rsi = v7228;

    // 0x141d7856f: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3075;

    // 0x141d78576: mov r9, qword ptr [rbp - 0x48]
    r9 = v2964;

    // 0x141d7857a: sub rdi, r9
    rdi = v7250;

    // 0x141d78581: mov r11, r8
    r11 = v7203;

    // 0x141d78584: add rdi, r9
    rdi = v7252;

    // 0x141d78587: mov r10, rdi
    r10 = v7268;

    // 0x141d7858a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4428;

    // 0x141d78591: or r15, qword ptr [rbp - 0xc8]
    r15 = t314;

    // 0x141d78598: add rdx, rax
    rdx = t315;

    // 0x141d785a9: mov r9, qword ptr [rbp - 0x58]
    r9 = v2992;

    // 0x141d785ad: imul r8, r9
    r8 = t316;

    // 0x141d785b7: or r15, qword ptr [rbp - 0xd0]
    r15 = t317;

    // 0x141d785be: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x141d785c5: mov r15, qword ptr [rbp - 0x18]
    r15 = v5704;

    // 0x141d785cd: mov r15, qword ptr [rbp - 0x40]
    r15 = v6308;

    // 0x141d785f0: setne cl
    rcx = t318;

    // 0x141d785f3: or cl, bl
    rcx = t318;

    // 0x141d785f5: and cl, r14b
    rcx = t319;

    // 0x141d785f8: movzx ecx, cl
    rcx = t320;

    // 0x141d785fb: or rcx, r13
    rcx = t321;

    // 0x141d785fe: imul rcx, r9
    rcx = t322;

    // 0x141d78610: imul rsi, rcx
    rsi = t323;

    // 0x141d78614: add rsi, r8
    rsi = t324;

    // 0x141d78617: imul r9, rdx
    r9 = t325;

    // 0x141d7861b: imul rcx, rdi
    rcx = t326;

    // 0x141d7861f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3257;

    // 0x141d78623: add r9, rdx
    r9 = t327;

    // 0x141d78626: add r9, rcx
    r9 = t328;

    // 0x141d7862d: add r9, rsi
    r9 = v7432;

    // 0x141d78638: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3005;

    // 0x141d7863f: sub rax, rcx
    rax = t329;

    // 0x141d78642: imul rax, r13
    rax = t330;

    // 0x141d78646: sub rdx, rcx
    rdx = t331;

    // 0x141d78649: add rcx, rax
    rcx = t332;

    // 0x141d7864c: sub rdx, rax
    rdx = t333;

    // 0x141d78653: add rdx, rcx
    rdx = v7511;

    // 0x141d7866c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2803;

    // 0x141d78680: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4305;

    // 0x141d78687: imul rcx, rdi
    rcx = v7571;

    // 0x141d7868e: mov rsi, rdx
    rsi = v7585;

    // 0x141d7869e: add rdx, qword ptr [rbp - 0xd8]
    rdx = t334;

    // 0x141d786b5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4455;

    // 0x141d786bc: imul rdx, r9
    rdx = t335;

    // 0x141d786c0: add rax, rdx
    rax = t336;

    // 0x141d786d5: mov r8, qword ptr [rbp - 0x110]
    r8 = v2949;

    // 0x141d786df: add rax, qword ptr [rbp - 0x78]
    rax = t337;

    // 0x141d786eb: or r9, rdi
    r9 = t338;

    // 0x141d786f8: imul rax, r9
    rax = t339;

    // 0x141d78706: imul r9, rcx
    r9 = t340;

    // 0x141d78714: add rcx, r9
    rcx = t341;

    // 0x141d78717: imul rcx, qword ptr [rbp - 0x68]
    rcx = v7708;

    // 0x141d7871c: sub r9, rcx
    r9 = t342;

    // 0x141d78729: lea rsi, [r9 + rdx]
    rsi = t343;

    // 0x141d7872d: imul rsi, qword ptr [rbp - 0x20]
    rsi = t344;

    // 0x141d78732: sub r9, rsi
    r9 = t345;

    // 0x141d7873f: add rdi, r9
    rdi = t346;

    // 0x141d78747: sub r9, rdi
    r9 = v7736;

    // 0x141d7874a: add r9, rdx
    r9 = t347;

    // 0x141d78752: add rax, r8
    rax = t348;

    // 0x141d78755: add rax, rcx
    rax = t349;

    // 0x141d78758: add rax, rsi
    rax = t350;

    // 0x141d7875b: add rax, rdi
    rax = v7794;

    // 0x141d7875e: add rax, r9
    rax = v7802;

    // 0x141d7876b: add rcx, rax
    rcx = t351;

    // 0x141d7876e: add rcx, qword ptr [rbp - 0x18]
    rcx = t352;

    // 0x141d78779: pop rbp
    rbp = v2057;

    // 0x14049891a: mov rsp, r12
    rsp = v7321;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7336;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7109;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7287;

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
    r9 = v7242;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7276;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rdi = v7470;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7531;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7918;

    // 0x14001603c: mov rax, rcx
    rax = v7862;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7862;

    // 0x140016056: imul r10, r9
    r10 = t353;

    // 0x14001605a: mov rbx, r10
    rbx = v8006;

    // 0x14001605d: shr rbx, 0x20
    rbx = t354;

    // 0x140016061: mov rcx, r10
    rcx = v8006;

    // 0x140016064: shr rcx, 0x3c
    rcx = t355;

    // 0x140016068: shr rbx, cl
    rbx = t356;

    // 0x14001606b: xor rbx, r10
    rbx = t357;

    // 0x14001606e: imul rbx, r9
    rbx = t358;

    // 0x140016072: xor rbx, rax
    rbx = t359;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t360;

    // 0x140016099: xor rdi, rax
    rdi = t361;

    // 0x14001609c: xor rdi, rcx
    rdi = t362;

    // 0x14001609f: imul rbx, rdx
    rbx = t363;

    // 0x1400160aa: sub rax, rbx
    rax = t364;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8081;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x1403db302: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425b39fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425b3a0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d777e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d777ee: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141d777f9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x6e;
    *(uint8_t*)0x7fff001fedc6 = 0xbe;
    *(uint8_t*)0x7fff001fedc5 = 0x71;
    *(uint8_t*)0x7fff001fedc4 = 0x21;
    *(uint8_t*)0x7fff001fedc3 = 0x9a;
    *(uint8_t*)0x7fff001fedc2 = 0xe6;
    *(uint8_t*)0x7fff001fedc1 = 0x49;
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x141d77802: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t449;
    *(uint8_t*)0x7fff001fee06 = t450;
    *(uint8_t*)0x7fff001fee05 = t451;
    *(uint8_t*)0x7fff001fee04 = t452;
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint64_t*)0x7fff001fee00 = v2816;

    // 0x141d7780b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t456;
    *(uint8_t*)0x7fff001fed16 = t457;
    *(uint8_t*)0x7fff001fed15 = t458;
    *(uint8_t*)0x7fff001fed14 = t459;
    *(uint8_t*)0x7fff001fed13 = t460;
    *(uint8_t*)0x7fff001fed12 = t461;
    *(uint8_t*)0x7fff001fed11 = t462;
    *(uint64_t*)0x7fff001fed10 = v2829;

    // 0x141d7781c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t463;
    *(uint8_t*)0x7fff001fed0e = t464;
    *(uint8_t*)0x7fff001fed0d = t465;
    *(uint8_t*)0x7fff001fed0c = t466;
    *(uint8_t*)0x7fff001fed0b = t467;
    *(uint8_t*)0x7fff001fed0a = t468;
    *(uint8_t*)0x7fff001fed09 = t469;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x141d77840: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc6d2c3197e884e50;

    // 0x141d77861: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2857;

    // 0x141d77883: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x141d77893: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2949;

    // 0x141d778aa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2964;

    // 0x141d778b6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t477;
    *(uint8_t*)0x7fff001fedf6 = t478;
    *(uint8_t*)0x7fff001fedf5 = t479;
    *(uint8_t*)0x7fff001fedf4 = t480;
    *(uint8_t*)0x7fff001fedf3 = t481;
    *(uint8_t*)0x7fff001fedf2 = t482;
    *(uint8_t*)0x7fff001fedf1 = t483;
    *(uint64_t*)0x7fff001fedf0 = v2977;

    // 0x141d778ca: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t484;
    *(uint8_t*)0x7fff001fedde = t485;
    *(uint8_t*)0x7fff001feddd = t486;
    *(uint8_t*)0x7fff001feddc = t487;
    *(uint8_t*)0x7fff001feddb = t488;
    *(uint8_t*)0x7fff001fedda = t489;
    *(uint8_t*)0x7fff001fedd9 = t490;
    *(uint64_t*)0x7fff001fedd8 = v2992;

    // 0x141d778d6: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t491;
    *(uint8_t*)0x7fff001fed06 = t492;
    *(uint8_t*)0x7fff001fed05 = t493;
    *(uint8_t*)0x7fff001fed04 = t494;
    *(uint8_t*)0x7fff001fed03 = t495;
    *(uint8_t*)0x7fff001fed02 = t496;
    *(uint8_t*)0x7fff001fed01 = t497;
    *(uint64_t*)0x7fff001fed00 = v3005;

    // 0x141d778dd: mov qword ptr [rsi + r11], rdx
    *(uint64_t*)0x7fff001fecf8 = v2842;

    // 0x141d7791b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xa1;
    *(uint8_t*)0x7fff001fed1e = 0xc4;
    *(uint8_t*)0x7fff001fed1d = 0xbc;
    *(uint8_t*)0x7fff001fed1c = 0xf7;
    *(uint8_t*)0x7fff001fed1b = 0xd2;
    *(uint8_t*)0x7fff001fed1a = 0x25;
    *(uint8_t*)0x7fff001fed19 = 0x97;
    *(uint64_t*)0x7fff001fed18 = v3075;

    // 0x141d77926: mov qword ptr [rsi + r11], r8
    *(uint64_t*)0x7fff001fecf8 = v3075;

    // 0x141d779c7: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xa1;
    *(uint8_t*)0x7fff001fedb6 = 0x3b;
    *(uint8_t*)0x7fff001fedb5 = 0xc3;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x32;
    *(uint8_t*)0x7fff001fedb2 = 0x9;
    *(uint8_t*)0x7fff001fedb1 = 0x52;
    *(uint64_t*)0x7fff001fedb0 = v3257;

    // 0x141d779cf: mov qword ptr [rsi + r11], r8
    *(uint8_t*)0x7fff001fecff = 0xa1;
    *(uint8_t*)0x7fff001fecfe = 0x3b;
    *(uint8_t*)0x7fff001fecfd = 0xc3;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint64_t*)0x7fff001fecf8 = v3257;

    // 0x141d77a02: mov dword ptr [rsi + r11], edx
    *(uint8_t*)0x7fff001fecfb = 0x12;
    *(uint8_t*)0x7fff001fecfa = 0x3e;
    *(uint8_t*)0x7fff001fecf9 = 0x6b;
    *(uint32_t*)0x7fff001fecf8 = 0x123e6b26;

    // 0x141d77a1a: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x313cfd25ec76efd1;

    // 0x141d77a1d: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d77a2d: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x313cfd25ec76efd2;

    // 0x141d77a37: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3391;

    // 0x141d77a73: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3456;

    // 0x141d77ae6: mov ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x141d77af2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3358;

    // 0x141d77af9: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0x60;
    *(uint64_t*)0x7fff001fed38 = v3621;

    // 0x141d77b2a: mov ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x141d77b6c: mov ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x141d77b98: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t501;
    *(uint8_t*)0x7fff001fed46 = t502;
    *(uint8_t*)0x7fff001fed45 = t503;
    *(uint8_t*)0x7fff001fed44 = t504;
    *(uint8_t*)0x7fff001fed43 = t505;
    *(uint8_t*)0x7fff001fed42 = t506;
    *(uint8_t*)0x7fff001fed41 = t507;
    *(uint64_t*)0x7fff001fed40 = v3728;

    // 0x141d77bb5: mov ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141d77bd5: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3883;

    // 0x141d77c09: mov ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x141d77c25: cmp r11, rax
    *(bytes<0>*)<sym> = t510;

    // 0x141d77c2c: and r13d, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x141d77c3d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x74e747c40d8dd7a7;

    // 0x141d77c40: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141d77c50: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x74e747c40d8dd7a8;

    // 0x141d77c84: mov ecx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x141d77cb6: mov ecx, edx
    *(bytes<0>*)<sym> = t513;

    // 0x141d77cd5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t514;
    *(uint8_t*)0x7fff001fed66 = t515;
    *(uint8_t*)0x7fff001fed65 = t516;
    *(uint8_t*)0x7fff001fed64 = t517;
    *(uint8_t*)0x7fff001fed63 = t518;
    *(uint8_t*)0x7fff001fed62 = t519;
    *(uint8_t*)0x7fff001fed61 = t520;
    *(uint64_t*)0x7fff001fed60 = v4183;

    // 0x141d77cff: mov ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x141d77d1e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t522;
    *(uint8_t*)0x7fff001fed6e = t523;
    *(uint8_t*)0x7fff001fed6d = t524;
    *(uint8_t*)0x7fff001fed6c = t525;
    *(uint8_t*)0x7fff001fed6b = t526;
    *(uint8_t*)0x7fff001fed6a = t527;
    *(uint8_t*)0x7fff001fed69 = t528;
    *(uint64_t*)0x7fff001fed68 = v4268;

    // 0x141d77d2a: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xea;

    // 0x141d77d34: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4305;

    // 0x141d77d80: mov ecx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x141d77d9f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t530;
    *(uint8_t*)0x7fff001fed76 = t531;
    *(uint8_t*)0x7fff001fed75 = t532;
    *(uint8_t*)0x7fff001fed74 = t533;
    *(uint8_t*)0x7fff001fed73 = t534;
    *(uint8_t*)0x7fff001fed72 = t535;
    *(uint8_t*)0x7fff001fed71 = t536;
    *(uint64_t*)0x7fff001fed70 = v4428;

    // 0x141d77dae: movzx ecx, dil
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x141d77db2: and edx, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x141d77db7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t540;
    *(uint8_t*)0x7fff001fed7e = t541;
    *(uint8_t*)0x7fff001fed7d = t542;
    *(uint8_t*)0x7fff001fed7c = t543;
    *(uint8_t*)0x7fff001fed7b = t544;
    *(uint8_t*)0x7fff001fed7a = t545;
    *(uint8_t*)0x7fff001fed79 = t546;
    *(uint64_t*)0x7fff001fed78 = v4455;

    // 0x141d77de1: mov ecx, edx
    *(bytes<0>*)<sym> = t547;

    // 0x141d77df0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t548;
    *(uint8_t*)0x7fff001fed5e = t549;
    *(uint8_t*)0x7fff001fed5d = t550;
    *(uint8_t*)0x7fff001fed5c = t551;
    *(uint8_t*)0x7fff001fed5b = t552;
    *(uint8_t*)0x7fff001fed5a = t553;
    *(uint8_t*)0x7fff001fed59 = t554;
    *(uint64_t*)0x7fff001fed58 = v4531;

    // 0x141d77dfe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t555;
    *(uint8_t*)0x7fff001fedbe = t556;
    *(uint8_t*)0x7fff001fedbd = t557;
    *(uint8_t*)0x7fff001fedbc = t558;
    *(uint8_t*)0x7fff001fedbb = t559;
    *(uint8_t*)0x7fff001fedba = t560;
    *(uint8_t*)0x7fff001fedb9 = t561;
    *(uint64_t*)0x7fff001fedb8 = v4551;

    // 0x141d77e26: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x9f;
    *(uint8_t*)0x7fff001fedfe = 0xd3;
    *(uint8_t*)0x7fff001fedfd = 0xd8;
    *(uint8_t*)0x7fff001fedfc = 0xda;
    *(uint8_t*)0x7fff001fedfb = 0xfd;
    *(uint8_t*)0x7fff001fedfa = 0xc8;
    *(uint8_t*)0x7fff001fedf9 = 0xe3;
    *(uint64_t*)0x7fff001fedf8 = v4303;

    // 0x141d77e38: mov ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x141d77e74: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x141d77e93: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t564;
    *(uint8_t*)0x7fff001fed8e = t565;
    *(uint8_t*)0x7fff001fed8d = t566;
    *(uint8_t*)0x7fff001fed8c = t567;
    *(uint8_t*)0x7fff001fed8b = t568;
    *(uint8_t*)0x7fff001fed8a = t569;
    *(uint8_t*)0x7fff001fed89 = t570;
    *(uint64_t*)0x7fff001fed88 = v4747;

    // 0x141d77ebd: mov ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x141d77edc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t572;
    *(uint8_t*)0x7fff001fed86 = t573;
    *(uint8_t*)0x7fff001fed85 = t574;
    *(uint8_t*)0x7fff001fed84 = t575;
    *(uint8_t*)0x7fff001fed83 = t576;
    *(uint8_t*)0x7fff001fed82 = t577;
    *(uint8_t*)0x7fff001fed81 = t578;
    *(uint64_t*)0x7fff001fed80 = v4832;

    // 0x141d77ee7: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t579;
    *(uint8_t*)0x7fff001fee0e = t580;
    *(uint8_t*)0x7fff001fee0d = t581;
    *(uint8_t*)0x7fff001fee0c = t582;
    *(uint8_t*)0x7fff001fee0b = t583;
    *(uint8_t*)0x7fff001fee0a = t584;
    *(uint8_t*)0x7fff001fee09 = t585;
    *(uint64_t*)0x7fff001fee08 = v4852;

    // 0x141d77f07: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4896;

    // 0x141d77f42: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x141d77f5e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t587;
    *(uint8_t*)0x7fff001fed96 = t588;
    *(uint8_t*)0x7fff001fed95 = t589;
    *(uint8_t*)0x7fff001fed94 = t590;
    *(uint8_t*)0x7fff001fed93 = t591;
    *(uint8_t*)0x7fff001fed92 = t592;
    *(uint8_t*)0x7fff001fed91 = t593;
    *(uint64_t*)0x7fff001fed90 = v4998;

    // 0x141d77f6d: movzx ecx, r8b
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x141d77f71: and edx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x141d77f76: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v5025;

    // 0x141d77f9d: mov ecx, edx
    *(bytes<0>*)<sym> = t604;

    // 0x141d77faf: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t605;
    *(uint8_t*)0x7fff001fedae = t606;
    *(uint8_t*)0x7fff001fedad = t607;
    *(uint8_t*)0x7fff001fedac = t608;
    *(uint8_t*)0x7fff001fedab = t609;
    *(uint8_t*)0x7fff001fedaa = t610;
    *(uint8_t*)0x7fff001feda9 = t611;
    *(uint64_t*)0x7fff001feda8 = v4913;

    // 0x141d77ff8: mov ecx, edx
    *(bytes<0>*)<sym> = t612;

    // 0x141d78005: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t613;
    *(uint8_t*)0x7fff001feda6 = t614;
    *(uint8_t*)0x7fff001feda5 = t615;
    *(uint8_t*)0x7fff001feda4 = t616;
    *(uint8_t*)0x7fff001feda3 = t617;
    *(uint8_t*)0x7fff001feda2 = t618;
    *(uint8_t*)0x7fff001feda1 = t619;
    *(uint64_t*)0x7fff001feda0 = v5215;

    // 0x141d7803f: mov ecx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x141d78085: mov ecx, edx
    *(bytes<0>*)<sym> = t621;

    // 0x141d780bc: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5416;

    // 0x141d780f1: mov ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x141d7810f: cmp r9, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x141d78138: mov ecx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x141d78144: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5580;

    // 0x141d78195: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t625;
    *(uint8_t*)0x7fff001fee1e = t626;
    *(uint8_t*)0x7fff001fee1d = t627;
    *(uint8_t*)0x7fff001fee1c = t628;
    *(uint8_t*)0x7fff001fee1b = t629;
    *(uint8_t*)0x7fff001fee1a = t630;
    *(uint8_t*)0x7fff001fee19 = t631;
    *(uint64_t*)0x7fff001fee18 = v5704;

    // 0x141d781a1: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t632;
    *(uint8_t*)0x7fff001fee0e = t633;
    *(uint8_t*)0x7fff001fee0d = t634;
    *(uint8_t*)0x7fff001fee0c = t635;
    *(uint8_t*)0x7fff001fee0b = t636;
    *(uint8_t*)0x7fff001fee0a = t637;
    *(uint8_t*)0x7fff001fee09 = t638;
    *(uint64_t*)0x7fff001fee08 = v5725;

    // 0x141d781ae: mov ecx, r14d
    *(bytes<0>*)<sym> = t639;

    // 0x141d781b1: and ecx, esi
    *(bytes<0>*)<sym> = t640;

    // 0x141d781b9: mov eax, r14d
    *(bytes<0>*)<sym> = t639;

    // 0x141d781bc: and eax, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x141d781bf: add eax, eax
    *(bytes<0>*)<sym> = t642;

    // 0x141d781c1: add r8d, r14d
    *(bytes<0>*)<sym> = t643;

    // 0x141d781c4: and r8d, esi
    *(bytes<0>*)<sym> = t644;

    // 0x141d781c7: neg eax
    *(bytes<0>*)<sym> = t645;

    // 0x141d781c9: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t646;

    // 0x141d781cd: add edx, 0x40986
    *(bytes<0>*)<sym> = t647;

    // 0x141d781d3: and edx, esi
    *(bytes<0>*)<sym> = t648;

    // 0x141d781dc: mov ebx, edi
    *(bytes<0>*)<sym> = t649;

    // 0x141d781de: and ebx, esi
    *(bytes<0>*)<sym> = t650;

    // 0x141d781e7: and r10d, 0x11f876
    *(bytes<0>*)<sym> = t651;

    // 0x141d781f0: cmp edx, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x141d781f6: cmp r8d, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x141d781f9: adc edi, 0x8fc3b
    *(bytes<0>*)<sym> = t654;

    // 0x141d78201: sub ecx, r10d
    *(bytes<0>*)<sym> = t655;

    // 0x141d78204: sub ecx, eax
    *(bytes<0>*)<sym> = t656;

    // 0x141d78210: and r12d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x141d7821a: mov r9d, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x141d7821d: and r9d, esi
    *(bytes<0>*)<sym> = t659;

    // 0x141d78227: and ecx, 0x1d3dc0
    *(bytes<0>*)<sym> = t660;

    // 0x141d7822d: and edi, esi
    *(bytes<0>*)<sym> = t661;

    // 0x141d7822f: or r10d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x141d78232: neg r10d
    *(bytes<0>*)<sym> = t663;

    // 0x141d78238: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t664;

    // 0x141d78243: mov r15d, r11d
    *(bytes<0>*)<sym> = t665;

    // 0x141d78246: and r15d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x141d7824c: cmp r12d, edi
    *(bytes<0>*)<sym> = t667;

    // 0x141d78253: or r15d, r10d
    *(bytes<0>*)<sym> = t668;

    // 0x141d78256: cmp edi, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x141d78258: adc r8d, 0xe9ee0
    *(bytes<0>*)<sym> = t670;

    // 0x141d78262: sub edi, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x141d78264: sub edi, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x141d7827d: and ebx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x141d78283: and r8d, esi
    *(bytes<0>*)<sym> = t674;

    // 0x141d78286: cmp r9d, r8d
    *(bytes<0>*)<sym> = t675;

    // 0x141d78290: cmp ebx, r8d
    *(bytes<0>*)<sym> = t676;

    // 0x141d7829c: or r15d, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x141d7829f: neg r15d
    *(bytes<0>*)<sym> = t678;

    // 0x141d782a2: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t679;

    // 0x141d782b4: movzx eax, al
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x141d782e4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6286;

    // 0x141d782ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t682;
    *(uint8_t*)0x7fff001fedf6 = t683;
    *(uint8_t*)0x7fff001fedf5 = t684;
    *(uint8_t*)0x7fff001fedf4 = t685;
    *(uint8_t*)0x7fff001fedf3 = t686;
    *(uint8_t*)0x7fff001fedf2 = t687;
    *(uint8_t*)0x7fff001fedf1 = t688;
    *(uint64_t*)0x7fff001fedf0 = v6308;

    // 0x141d7831e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6367;

    // 0x141d7838a: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d78391: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfe44c;

    // 0x141d783e8: cmp qword ptr [rbp - 0x30], r8
    *(bytes<0>*)<sym> = v6367;

    // 0x141d783ef: cmp rbx, r8
    *(bytes<0>*)<sym> = v6420;

    // 0x141d78400: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x5af97;

    // 0x141d78423: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d78436: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7846b: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xffe3a7af;

    // 0x141d78473: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7848e: mov qword ptr [r9 + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6965;

    // 0x141d7849e: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d78541: movzx edx, bl
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x141d785c9: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t691;
    *(uint8_t*)0x7fff001fee46 = t692;
    *(uint8_t*)0x7fff001fee45 = t693;
    *(uint8_t*)0x7fff001fee44 = t694;
    *(uint8_t*)0x7fff001fee43 = t695;
    *(uint8_t*)0x7fff001fee42 = t696;
    *(uint8_t*)0x7fff001fee41 = t697;
    *(uint64_t*)0x7fff001fee40 = v7323;

    // 0x141d785d1: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t698;
    *(uint8_t*)0x7fff001fee4e = t699;
    *(uint8_t*)0x7fff001fee4d = t700;
    *(uint8_t*)0x7fff001fee4c = t701;
    *(uint8_t*)0x7fff001fee4b = t702;
    *(uint8_t*)0x7fff001fee4a = t703;
    *(uint8_t*)0x7fff001fee49 = t704;
    *(uint64_t*)0x7fff001fee48 = v7336;

    // 0x141d785d6: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t705;
    *(uint8_t*)0x7fff001fee76 = t706;
    *(uint8_t*)0x7fff001fee75 = t707;
    *(uint8_t*)0x7fff001fee74 = t708;
    *(uint8_t*)0x7fff001fee73 = t709;
    *(uint8_t*)0x7fff001fee72 = t710;
    *(uint8_t*)0x7fff001fee71 = t711;
    *(uint64_t*)0x7fff001fee70 = v7109;

    // 0x141d785db: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t712;
    *(uint8_t*)0x7fff001fee96 = t713;
    *(uint8_t*)0x7fff001fee95 = t714;
    *(uint8_t*)0x7fff001fee94 = t715;
    *(uint8_t*)0x7fff001fee93 = t716;
    *(uint8_t*)0x7fff001fee92 = t717;
    *(uint8_t*)0x7fff001fee91 = t718;
    *(uint64_t*)0x7fff001fee90 = v7287;

    // 0x141d785e0: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t719;
    *(uint8_t*)0x7fff001fef2e = t720;
    *(uint8_t*)0x7fff001fef2d = t721;
    *(uint8_t*)0x7fff001fef2c = t722;
    *(uint8_t*)0x7fff001fef2b = t723;
    *(uint8_t*)0x7fff001fef2a = t724;
    *(uint8_t*)0x7fff001fef29 = t725;
    *(uint64_t*)0x7fff001fef28 = v7242;

    // 0x141d785e8: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7276;

    // 0x141d785f8: movzx ecx, cl
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x141d78630: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t728;
    *(uint8_t*)0x7fff001fef9e = t729;
    *(uint8_t*)0x7fff001fef9d = t730;
    *(uint8_t*)0x7fff001fef9c = t731;
    *(uint8_t*)0x7fff001fef9b = t732;
    *(uint8_t*)0x7fff001fef9a = t733;
    *(uint8_t*)0x7fff001fef99 = t734;
    *(uint64_t*)0x7fff001fef98 = v7470;

    // 0x141d78656: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t735;
    *(uint8_t*)0x7fff001fefb6 = t736;
    *(uint8_t*)0x7fff001fefb5 = t737;
    *(uint8_t*)0x7fff001fefb4 = t738;
    *(uint8_t*)0x7fff001fefb3 = t739;
    *(uint8_t*)0x7fff001fefb2 = t740;
    *(uint8_t*)0x7fff001fefb1 = t741;
    *(uint64_t*)0x7fff001fefb0 = v7531;

    // 0x141d786c3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t742;
    *(uint8_t*)0x7fff001fefde = t743;
    *(uint8_t*)0x7fff001fefdd = t744;
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint64_t*)0x7fff001fefd8 = v7637;

    // 0x141d786e3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t749;
    *(uint8_t*)0x7fff001fefe6 = t750;
    *(uint8_t*)0x7fff001fefe5 = t751;
    *(uint8_t*)0x7fff001fefe4 = t752;
    *(uint8_t*)0x7fff001fefe3 = t753;
    *(uint8_t*)0x7fff001fefe2 = t754;
    *(uint8_t*)0x7fff001fefe1 = t755;
    *(uint64_t*)0x7fff001fefe0 = v7668;

    // 0x14049891d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x140498922;

    // 0x14049892a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x14049892e;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t756;
    *(uint8_t*)0x7fff001feff6 = t757;
    *(uint8_t*)0x7fff001feff5 = t758;
    *(uint8_t*)0x7fff001feff4 = t759;
    *(uint8_t*)0x7fff001feff3 = t760;
    *(uint8_t*)0x7fff001feff2 = t761;
    *(uint8_t*)0x7fff001feff1 = t762;
    *(uint64_t*)0x7fff001feff0 = v7874;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t763;
    *(uint8_t*)0x7fff001fefee = t764;
    *(uint8_t*)0x7fff001fefed = t765;
    *(uint8_t*)0x7fff001fefec = t766;
    *(uint8_t*)0x7fff001fefeb = t767;
    *(uint8_t*)0x7fff001fefea = t768;
    *(uint8_t*)0x7fff001fefe9 = t769;
    *(uint64_t*)0x7fff001fefe8 = v7882;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t770;
    *(uint8_t*)0x7fff001fefe6 = t771;
    *(uint8_t*)0x7fff001fefe5 = t772;
    *(uint8_t*)0x7fff001fefe4 = t773;
    *(uint8_t*)0x7fff001fefe3 = t774;
    *(uint8_t*)0x7fff001fefe2 = t775;
    *(uint8_t*)0x7fff001fefe1 = t776;
    *(uint64_t*)0x7fff001fefe0 = v7914;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t777;
    *(uint8_t*)0x7fff001fefde = t778;
    *(uint8_t*)0x7fff001fefdd = t779;
    *(uint8_t*)0x7fff001fefdc = t780;
    *(uint8_t*)0x7fff001fefdb = t781;
    *(uint8_t*)0x7fff001fefda = t782;
    *(uint8_t*)0x7fff001fefd9 = t783;
    *(uint64_t*)0x7fff001fefd8 = v7912;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff06f = t784;
    *(uint8_t*)0x7fff001ff06e = t785;
    *(uint8_t*)0x7fff001ff06d = t786;
    *(uint8_t*)0x7fff001ff06c = t787;
    *(uint8_t*)0x7fff001ff06b = t788;
    *(uint8_t*)0x7fff001ff06a = t789;
    *(uint8_t*)0x7fff001ff069 = t790;
    *(uint64_t*)0x7fff001ff068 = v7868;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x386421f55158a90f: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t791;
    *(uint8_t*)0x386421f55158a90f = t791;

    // 0x386421f55158a911: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t792;
    *(uint8_t*)0x386421f55158a90f = t792;

    // 0x386421f55158a913: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t793;
    *(uint8_t*)0x386421f55158a90f = t793;

    // 0x386421f55158a915: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t794;
    *(uint8_t*)0x386421f55158a90f = t794;

    // 0x386421f55158a917: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t795;
    *(uint8_t*)0x386421f55158a90f = t795;

    // 0x386421f55158a919: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t796;
    *(uint8_t*)0x386421f55158a90f = t796;

    // 0x386421f55158a91b: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t797;
    *(uint8_t*)0x386421f55158a90f = t797;

    // 0x386421f55158a91d: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t798;
    *(uint8_t*)0x386421f55158a90f = t798;

    // 0x386421f55158a91f: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t799;
    *(uint8_t*)0x386421f55158a90f = t799;

    // 0x386421f55158a921: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t800;
    *(uint8_t*)0x386421f55158a90f = t800;

    // 0x386421f55158a923: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t801;
    *(uint8_t*)0x386421f55158a90f = t801;

    // 0x386421f55158a925: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t802;
    *(uint8_t*)0x386421f55158a90f = t802;

    // 0x386421f55158a927: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t803;
    *(uint8_t*)0x386421f55158a90f = t803;

    // 0x386421f55158a929: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t804;
    *(uint8_t*)0x386421f55158a90f = t804;

    // 0x386421f55158a92b: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t805;
    *(uint8_t*)0x386421f55158a90f = t805;

    // 0x386421f55158a92d: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t806;
    *(uint8_t*)0x386421f55158a90f = t806;

    // 0x386421f55158a92f: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t807;
    *(uint8_t*)0x386421f55158a90f = t807;

    // 0x386421f55158a931: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t808;
    *(uint8_t*)0x386421f55158a90f = t808;

    // 0x386421f55158a933: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t809;
    *(uint8_t*)0x386421f55158a90f = t809;

    // 0x386421f55158a935: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t810;
    *(uint8_t*)0x386421f55158a90f = t810;

    // 0x386421f55158a937: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t811;
    *(uint8_t*)0x386421f55158a90f = t811;

    // 0x386421f55158a939: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t812;
    *(uint8_t*)0x386421f55158a90f = t812;

    // 0x386421f55158a93b: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t813;
    *(uint8_t*)0x386421f55158a90f = t813;

    // 0x386421f55158a93d: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t814;
    *(uint8_t*)0x386421f55158a90f = t814;

    // 0x386421f55158a93f: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t815;
    *(uint8_t*)0x386421f55158a90f = t815;

    // 0x386421f55158a941: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t816;
    *(uint8_t*)0x386421f55158a90f = t816;

    // 0x386421f55158a943: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t817;
    *(uint8_t*)0x386421f55158a90f = t817;

    // 0x386421f55158a945: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t818;
    *(uint8_t*)0x386421f55158a90f = t818;

    // 0x386421f55158a947: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t819;
    *(uint8_t*)0x386421f55158a90f = t819;

    // 0x386421f55158a949: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t820;
    *(uint8_t*)0x386421f55158a90f = t820;

    // 0x386421f55158a94b: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t821;
    *(uint8_t*)0x386421f55158a90f = t821;

    // 0x386421f55158a94d: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t822;
    *(uint8_t*)0x386421f55158a90f = t822;

    // 0x386421f55158a94f: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t823;
    *(uint8_t*)0x386421f55158a90f = t823;

    // 0x386421f55158a951: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t824;
    *(uint8_t*)0x386421f55158a90f = t824;

    // 0x386421f55158a953: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t825;
    *(uint8_t*)0x386421f55158a90f = t825;

    // 0x386421f55158a955: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t826;
    *(uint8_t*)0x386421f55158a90f = t826;

    // 0x386421f55158a957: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t827;
    *(uint8_t*)0x386421f55158a90f = t827;

    // 0x386421f55158a959: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t828;
    *(uint8_t*)0x386421f55158a90f = t828;

    // 0x386421f55158a95b: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t829;
    *(uint8_t*)0x386421f55158a90f = t829;

    // 0x386421f55158a95d: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t830;
    *(uint8_t*)0x386421f55158a90f = t830;

    // 0x386421f55158a95f: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t831;
    *(uint8_t*)0x386421f55158a90f = t831;

    // 0x386421f55158a961: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t832;
    *(uint8_t*)0x386421f55158a90f = t832;

    // 0x386421f55158a963: add byte ptr [rax], al
    *(uint8_t*)0x386421f55158a90f = t833;
    *(uint8_t*)0x386421f55158a90f = t833;
```
