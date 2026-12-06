# Devirtualized pseudocode — chain bdll_1804049c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804049c5` |
| seed | `0x60c8da234a4d6d82` |
| insns_emulated | `1195` |
| expected_insns | `1101` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1065 |
| raw mem_writes | 1294 |
| stmts after lifting | 2359 |
| constant-only writes before fold | 1049 |
| constant-only writes after fold  | 1049 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 533 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2844 - v3974)
    t2 = (v3976 + v3954)
    t3 = (v3992 - v3974)
    t4 = (v3984 - v4004)
    t5 = (v4016 + v4008)
    t6 = (v3994 - v4004)
    t7 = (v4004 + v3974)
    t8 = (v4044 ^ v4040)
    t9 = (v4046 * v4040)
   t10 = (v4057 >> 0x3c)
   t11 = (v4066 >> 0x20)
   t12 = (v4068 >> (zext<64>(extract<7:0>(v4059)) & 0x3f))
   t13 = (v4034 + v4036)
   t14 = (v4026 - v4036)
   t15 = (v4075 ^ v4053)
   t16 = (v4109 * v4040)
   t17 = (v4122 ^ v4120)
   t18 = (v4124 * v4120)
   t19 = (v4135 >> 0x3c)
   t20 = (v4144 >> 0x20)
   t21 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t22 = (v4153 ^ v4131)
   t23 = (v4160 * v4120)
   t24 = (v4116 ^ v4167)
   t25 = (v4191 ^ v4178)
   t26 = (v4193 * v4178)
   t27 = (v4204 >> 0x3c)
   t28 = (v4213 >> 0x20)
   t29 = (v4215 >> (zext<64>(extract<7:0>(v4206)) & 0x3f))
   t30 = (v4229 + v4171)
   t31 = (v4222 ^ v4200)
   t32 = (v4239 * v4178)
   t33 = (v4246 ^ v4167)
   t34 = (v4259 ^ v4257)
   t35 = (v4261 * v4257)
   t36 = (v4272 >> 0x3c)
   t37 = (v4281 >> 0x20)
   t38 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t39 = (v4297 ^ v4250)
   t40 = (v4290 ^ v4268)
   t41 = (v4306 * v4257)
   t42 = (v4313 ^ v4167)
   t43 = (v4324 ^ v4317)
   t44 = (v4326 | v4299)
   t45 = concat(0x0, ((v4360 == 1) ? 0x1 : 0x0))
   t46 = (v4366 ^ v4364)
   t47 = (v4368 * v4364)
   t48 = (v4379 >> 0x3c)
   t49 = (v4388 >> 0x20)
   t50 = (v4390 >> (zext<64>(extract<7:0>(v4381)) & 0x3f))
   t51 = (v4397 ^ v4375)
   t52 = (v4404 * v4364)
   t53 = (v4411 ^ v4167)
   t54 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4436)
   t56 = (v4459 ^ v4455)
   t57 = (v4461 * v4455)
   t58 = (v4472 >> 0x3c)
   t59 = (v4481 >> 0x20)
   t60 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
   t61 = (v4490 ^ v4468)
   t62 = (v4506 ^ v4504)
   t63 = (v4508 * v4504)
   t64 = (v4519 >> 0x3c)
   t65 = (v4528 >> 0x20)
   t66 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t67 = (v4537 ^ v4515)
   t68 = (v4544 * v4504)
   t69 = (v4497 * v4455)
   t70 = (v4551 ^ v4555)
   t71 = (v4568 ^ v4566)
   t72 = (v4572 * v4566)
   t73 = (v4583 >> 0x3c)
   t74 = (v4592 >> 0x20)
   t75 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
   t76 = (v4608 ^ v4559)
   t77 = (v4601 ^ v4579)
   t78 = (v4617 * v4566)
   t79 = (v4624 ^ v4555)
   t80 = (v4635 ^ v4628)
   t81 = (v4231 * v4437)
   t82 = (v4670 - v4644)
   t83 = (v4637 | v4610)
   t84 = concat(extract<63:8>(v4684), ((v4689 == 1) ? 0x1 : 0x0))
   t85 = (v4695 ^ v4693)
   t86 = (v4699 * v4693)
   t87 = (v4710 >> 0x3c)
   t88 = (v4719 >> 0x20)
   t89 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
   t90 = (v4728 ^ v4706)
   t91 = (v4769 * v4693)
   t92 = concat(0x0, (0x1 & ((v4689 == 1) ? 0x1 : 0x0)))
   t93 = (v4776 ^ v4555)
   t94 = concat(0x0, ((v4804 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4811)
   t96 = zext<?>(v4814)
   t97 = (v4837 ^ v4835)
   t98 = (v4839 * v4835)
   t99 = (v4850 >> 0x3c)
  t100 = (v4859 >> 0x20)
  t101 = (v4861 >> (zext<64>(extract<7:0>(v4852)) & 0x3f))
  t102 = (v4868 ^ v4846)
  t103 = (v4875 * v4835)
  t104 = (v4882 ^ v4555)
  t105 = (v4680 + v4644)
  t106 = (v4886 - v4893)
  t107 = (v4909 + v4901)
  t108 = (v4911 * v4822)
  t109 = (v4927 ^ v4923)
  t110 = (v4929 * v4923)
  t111 = (v4940 >> 0x3c)
  t112 = (v4949 >> 0x20)
  t113 = (v4951 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
  t114 = (v4919 + v4893)
  t115 = (v4958 ^ v4936)
  t116 = (v4973 * v4923)
  t117 = (v4986 ^ v4984)
  t118 = (v4988 * v4984)
  t119 = (v4999 >> 0x3c)
  t120 = (v5008 >> 0x20)
  t121 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t122 = (v5017 ^ v4995)
  t123 = (v5024 * v4984)
  t124 = (v5031 ^ v4980)
  t125 = (v5042 ^ v5035)
  t126 = (v5053 ^ v5051)
  t127 = (v5055 * v5051)
  t128 = (v5066 >> 0x3c)
  t129 = (v5075 >> 0x20)
  t130 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
  t131 = (v5084 ^ v5062)
  t132 = (v5091 * v5051)
  t133 = (v5098 ^ v4980)
  t134 = (v5111 ^ v5109)
  t135 = (v5113 * v5109)
  t136 = (v5124 >> 0x3c)
  t137 = (v5133 >> 0x20)
  t138 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
  t139 = (v5149 ^ v5102)
  t140 = (v5151 | v5044)
  t141 = (v5142 ^ v5120)
  t142 = (v5165 * v5109)
  t143 = (v5172 ^ v4980)
  t144 = (v5183 ^ v5176)
  t145 = (v5203 - v4965)
  t146 = (v5185 | v5158)
  t147 = concat(0x0, ((v5242 == 1) ? 0x1 : 0x0))
  t148 = (v5250 ^ v5248)
  t149 = (v5252 * v5248)
  t150 = (v5263 >> 0x3c)
  t151 = (v5272 >> 0x20)
  t152 = (v5274 >> (zext<64>(extract<7:0>(v5265)) & 0x3f))
  t153 = zext<?>(v5288)
  t154 = (v5281 ^ v5259)
  t155 = (v5309 * v5248)
  t156 = (v5316 ^ v4980)
  t157 = (v5338 - v4965)
  t158 = (v5340 - v5226)
  t159 = (v5358 ^ v5356)
  t160 = (v5360 * v5356)
  t161 = (v5371 >> 0x3c)
  t162 = (v5380 >> 0x20)
  t163 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
  t164 = (v5396 + v5348)
  t165 = (v5389 ^ v5367)
  t166 = (v5406 * v5356)
  t167 = (v5419 ^ v5417)
  t168 = (v5421 * v5417)
  t169 = (v5432 >> 0x3c)
  t170 = (v5441 >> 0x20)
  t171 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t172 = (v5450 ^ v5428)
  t173 = (v5457 * v5417)
  t174 = (v5413 ^ v5464)
  t175 = (v5475 ^ v5468)
  t176 = (v5486 ^ v5484)
  t177 = (v5488 * v5484)
  t178 = (v5499 >> 0x3c)
  t179 = (v5508 >> 0x20)
  t180 = (v5510 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
  t181 = (v5517 ^ v5495)
  t182 = (v5524 * v5484)
  t183 = (v5531 ^ v5464)
  t184 = (v5544 ^ v5542)
  t185 = (v5546 * v5542)
  t186 = (v5557 >> 0x3c)
  t187 = (v5566 >> 0x20)
  t188 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t189 = (v5582 ^ v5535)
  t190 = (v5584 | v5477)
  t191 = (v5575 ^ v5553)
  t192 = (v5598 * v5542)
  t193 = (v5605 ^ v5464)
  t194 = (v5616 ^ v5609)
  t195 = (v5398 * v5296)
  t196 = (v5226 + v5625)
  t197 = (v5640 + v4965)
  t198 = (v5650 - v5642)
  t199 = (v5618 | v5591)
  t200 = concat(0x0, ((v5689 == 1) ? 0x1 : 0x0))
  t201 = (v5695 ^ v5697)
  t202 = (v5699 * v5697)
  t203 = (v5710 >> 0x3c)
  t204 = (v5719 >> 0x20)
  t205 = (v5721 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
  t206 = (v5728 ^ v5706)
  t207 = (v5759 * v5766)
  t208 = (v5768 ^ v5464)
  t209 = (v5790 - v4965)
  t210 = (v5792 - v5226)
  t211 = (v5800 - v5625)
  t212 = (v5824 + v5816)
  t213 = (v5642 + v2792)
  t214 = (v5850 + v5842)
  t215 = (v4925 - v5894)
  t216 = (v5904 | v4652)
  t217 = (v5906 | v5924)
  t218 = (v5926 | v5213)
  t219 = (v5944 | v5962)
  t220 = (v5964 * v5896)
  t221 = -(v5894)
  t222 = (v5995 - v5971)
  t223 = (v5971 + v5894)
  t224 = zext<?>(v6046)
  t225 = zext<?>(v6049)
  t226 = zext<?>(v6057)
  t227 = zext<?>(v6066)
  t228 = zext<?>(v6071)
  t229 = zext<?>(v6079)
  t230 = zext<?>(v6088)
  t231 = zext<?>(v6097)
  t232 = zext<?>(v6106)
  t233 = (v6114 >> 0x1e)
  t234 = (v6123 >> 0x1d)
  t235 = zext<?>(v6134)
  t236 = concat(0x0, ((v6151 == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v6176)
  t239 = zext<?>(v6187)
  t240 = zext<?>(v6192)
  t241 = zext<?>(v6201)
  t242 = (v6202 << 0x1e)
  t243 = (v6107 | v6212)
  t244 = zext<?>(v6226)
  t245 = zext<?>(v6234)
  t246 = (v6242 >> 0x3c)
  t247 = (v6125 >> 0x3b)
  t248 = concat(extract<63:8>(v6177), ((v6263 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((v6151 == 1) ? 0x1 : 0x0) & ((v6263 == 1) ? 0x1 : 0x0)))
  t250 = concat(extract<63:8>(v6177), ((v6276 == 1) ? 0x1 : 0x0))
  t251 = concat(extract<63:8>(v6177), (((v6276 == 1) ? 0x1 : 0x0) | (((v6151 == 1) ? 0x1 : 0x0) & ((v6263 == 1) ? 0x1 : 0x0))))
  t252 = zext<?>(v6291)
  t253 = zext<?>(v6299)
  t254 = concat(extract<63:8>(v6300), ((v6313 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, ((((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0)))
  t256 = concat(extract<63:8>(v6383), (((~(v6326) & ~(v6330)) == 1) ? 0x1 : 0x0))
  t257 = concat(extract<63:8>(v6383), ((((~(v6326) & ~(v6330)) == 1) ? 0x1 : 0x0) | ((((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0))))
  t258 = concat(extract<63:8>(v6383), (((((~(v6326) & ~(v6330)) == 1) ? 0x1 : 0x0) | ((((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6251)))
  t259 = concat(extract<63:8>(v6177), ((((v6276 == 1) ? 0x1 : 0x0) | (((v6151 == 1) ? 0x1 : 0x0) & ((v6263 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6244)))
  t260 = concat(extract<63:8>(v6177), (((((v6276 == 1) ? 0x1 : 0x0) | (((v6151 == 1) ? 0x1 : 0x0) & ((v6263 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6244)) - (((((~(v6326) & ~(v6330)) == 1) ? 0x1 : 0x0) | ((((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6251))))
  t261 = concat(extract<63:8>(v6177), ((((((v6276 == 1) ? 0x1 : 0x0) | (((v6151 == 1) ? 0x1 : 0x0) & ((v6263 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6244)) - (((((~(v6326) & ~(v6330)) == 1) ? 0x1 : 0x0) | ((((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6251))) + 0x7))
  t262 = zext<?>(v6431)
  t263 = (v6432 << 0x3c)
  t264 = (v6219 & v6441)
  t265 = (v6443 | v6434)
  t266 = (v6457 - v6450)
  t267 = (v6467 * v5924)
  t268 = (v6450 + v6469)
  t269 = (v6483 - v6473)
  t270 = (v6498 + v6490)
  t271 = (v6500 * v5906)
  t272 = -(v6473)
  t273 = (v6473 + v6508)
  t274 = (v6514 - v6508)
  t275 = (v6508 + v6469)
  t276 = (v6459 - v6538)
  t277 = (v6522 + v6554)
  t278 = (v6546 - v6554)
  t279 = (v6566 * v6576)
  t280 = (v6594 + v6558)
  t281 = (v7069 - v7062)
  t282 = (v7079 * v4437)
  t283 = (v7062 + v7081)
  t284 = zext<?>(v7097)
  t285 = zext<?>(v7100)
  t286 = zext<?>(v7108)
  t287 = zext<?>(v7111)
  t288 = zext<?>(v7119)
  t289 = zext<?>(v7128)
  t290 = zext<?>(v7131)
  t291 = zext<?>(v7139)
  t292 = zext<?>(v7148)
  t293 = zext<?>(v7151)
  t294 = zext<?>(v7160)
  t295 = (v7168 >> 0x18)
  t296 = zext<?>(v7177)
  t297 = zext<?>(v7180)
  t298 = (v7188 >> 0x17)
  t299 = zext<?>(v7197)
  t300 = concat(0x0, (((~(v7214) & ~(v7218)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v7230)
  t302 = zext<?>(v7241)
  t303 = zext<?>(v7250)
  t304 = (v7251 << 0x18)
  t305 = (v7161 | v7261)
  t306 = zext<?>(v7275)
  t307 = zext<?>(v7283)
  t308 = (v7291 >> 0x30)
  t309 = (v7300 >> 0x2f)
  t310 = zext<?>(v7309)
  t311 = concat(0x0, (((~(v7326) & ~(v7330)) == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v7341)
  t313 = concat(0x0, ((v7348 == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v7352)
  t315 = zext<?>(v7360)
  t316 = zext<?>(v7368)
  t317 = concat(extract<63:16>(v7293), (extract<15:0>(v7293) + zext<?>(v7378)))
  t318 = zext<?>(v7431)
  t319 = (v7440 & v7268)
  t320 = zext<?>(v7449)
  t321 = (v7450 << 0x30)
  t322 = (v7442 - v7085)
  t323 = (v7465 + v7458)
  t324 = (v7473 * v7481)
  t325 = (v7081 + v7483)
  t326 = (v7071 - v7487)
  t327 = -(v7085)
  t328 = (v7513 - v7085)
  t329 = (v7085 + v7483)
  t330 = (v7505 - v7483)
  t331 = (v7515 - v7483)
  t332 = (v7523 + v7545)
  t333 = (v7495 - v7545)
  t334 = (v7533 - v7545)
  t335 = (v7573 * v7575)
  t336 = (v7549 + v7577)
  t337 = (v7565 - v7577)
  t338 = (v7557 - v7577)
  t339 = (v7683 - v7679)
  t340 = (v7693 * v4437)
  t341 = (v7679 + v7695)
  t342 = (v7709 - v7699)
  t343 = (v7724 + v7716)
  t344 = (v7726 * v7481)
  t345 = (v7699 + v7734)
  t346 = (v7734 + v7695)
  t347 = (v7685 - v7746)
  t348 = -(v7738)
  t349 = (v7778 - v7738)
  t350 = (v7738 + v7772)
  t351 = (v7754 - v7772)
  t352 = (v7780 - v7772)
  t353 = (v7796 * v7575)
  t354 = (v7788 + v7812)
  t355 = (v7804 - v7812)
  t356 = (v7864 - v7857)
  t357 = (v7874 + v7866)
  t358 = (v7894 | v7896)
  t359 = (v7876 * v7898)
  t360 = (v7886 + v7905)
  t361 = (v7928 - v7930)
  t362 = (v7932 * v7898)
  t363 = (v7940 + v7930)
  t364 = (v7996 - v7998)
  t365 = (v8000 * v7898)
  t366 = (v8008 + v7998)
  t367 = (v8022 - v7989)
  t368 = (v8024 * v7898)
  t369 = (v8032 + v7989)
  t370 = (v8066 - v7681)
  t371 = (v8076 * v8068)
  t372 = (v7681 + v8078)
  t373 = (v8068 - v8078)
  t374 = -(v8082)
  t375 = (v8082 + v8108)
  t376 = (v8090 - v8108)
  t377 = (v8120 * v7896)
  t378 = (v8128 + v8112)
  t379 = (v8151 - v7967)
  t380 = (v8161 + v8153)
  t381 = (v8163 * v7898)
  t382 = (v8173 + v8181)
  t383 = (v8214 * v7898)
  t384 = (v8222 + v3545)
  t385 = (v8247 - v8245)
  t386 = (v8257 + v8249)
  t387 = (v8245 + v2792)
  t388 = (v8277 + v8275)
  t389 = (v8314 * v8322)
  t390 = (v8328 + v8324)
  t391 = (v8324 - v8338)
  t392 = (v8350 + v8342)
  t393 = (v8352 * v4815)
  t394 = (v8342 - v8360)
  t395 = (v8372 + v8364)
  t396 = (v8364 - v8382)
  t397 = (v8394 + v8386)
  t398 = (v8396 * v7575)
  t399 = (v8322 * v8408)
  t400 = (v8386 - v8404)
  t401 = (v8408 + v8414)
  t402 = (v8444 + v8442)
  t403 = (v8410 + v2831)
  t404 = (v8458 + v8338)
  t405 = (v8466 + v8360)
  t406 = (v8474 + v8382)
  t407 = (v8482 + v8404)
  t408 = (v8514 + v8506)
  t409 = (v8516 + v5875)
  t410 = (v8680 * v8678)
  t411 = (v8686 >> 0x20)
  t412 = (v8695 >> 0x3c)
  t413 = (v8688 >> (zext<64>(extract<7:0>(v8697)) & 0x3f))
  t414 = (v8704 ^ v8682)
  t415 = (v8711 * v8678)
  t416 = (v8718 ^ v8566)
  t417 = (v8729 * v8722)
  t418 = (v8735 ^ v8731)
  t419 = (v8744 * v8722)
  t420 = (v8750 ^ v8746)
  t421 = (v8759 * v8722)
  t422 = (v8765 ^ v8761)
  t423 = (v8784 * v8676)
  t424 = extract<127:64>((zext<?>(v8784) * zext<?>(v8676)))
  t425 = extract<63:0>(bvudiv(concat(v8787, v8786), zext<?>(v8674)))
  t426 = extract<63:0>(bvurem(concat(v8787, v8786), zext<?>(v8674)))
  t427 = extract<63:56>(v2059)
  t428 = extract<55:48>(v2059)
  t429 = extract<47:40>(v2059)
  t430 = extract<39:32>(v2059)
  t431 = extract<31:24>(v2059)
  t432 = extract<23:16>(v2059)
  t433 = extract<15:8>(v2059)
  t434 = extract<63:56>(v2050)
  t435 = extract<55:48>(v2050)
  t436 = extract<47:40>(v2050)
  t437 = extract<39:32>(v2050)
  t438 = extract<31:24>(v2050)
  t439 = extract<23:16>(v2050)
  t440 = extract<15:8>(v2050)
  t441 = extract<63:56>(v2056)
  t442 = extract<55:48>(v2056)
  t443 = extract<47:40>(v2056)
  t444 = extract<39:32>(v2056)
  t445 = extract<31:24>(v2056)
  t446 = extract<23:16>(v2056)
  t447 = extract<15:8>(v2056)
  t448 = extract<63:56>(v2048)
  t449 = extract<55:48>(v2048)
  t450 = extract<47:40>(v2048)
  t451 = extract<39:32>(v2048)
  t452 = extract<31:24>(v2048)
  t453 = extract<23:16>(v2048)
  t454 = extract<15:8>(v2048)
  t455 = extract<63:56>(v2049)
  t456 = extract<55:48>(v2049)
  t457 = extract<47:40>(v2049)
  t458 = extract<39:32>(v2049)
  t459 = extract<31:24>(v2049)
  t460 = extract<23:16>(v2049)
  t461 = extract<15:8>(v2049)
  t462 = extract<63:56>(v2055)
  t463 = extract<55:48>(v2055)
  t464 = extract<47:40>(v2055)
  t465 = extract<39:32>(v2055)
  t466 = extract<31:24>(v2055)
  t467 = extract<23:16>(v2055)
  t468 = extract<15:8>(v2055)
  t469 = extract<63:56>(v2054)
  t470 = extract<55:48>(v2054)
  t471 = extract<47:40>(v2054)
  t472 = extract<39:32>(v2054)
  t473 = extract<31:24>(v2054)
  t474 = extract<23:16>(v2054)
  t475 = extract<15:8>(v2054)
  t476 = extract<63:56>(v2051)
  t477 = extract<55:48>(v2051)
  t478 = extract<47:40>(v2051)
  t479 = extract<39:32>(v2051)
  t480 = extract<31:24>(v2051)
  t481 = extract<23:16>(v2051)
  t482 = extract<15:8>(v2051)
  t483 = extract<63:56>(v2247)
  t484 = extract<55:48>(v2247)
  t485 = extract<47:40>(v2247)
  t486 = extract<39:32>(v2247)
  t487 = extract<31:24>(v2247)
  t488 = extract<23:16>(v2247)
  t489 = extract<15:8>(v2247)
  t490 = extract<63:56>(v2058)
  t491 = extract<55:48>(v2058)
  t492 = extract<47:40>(v2058)
  t493 = extract<39:32>(v2058)
  t494 = extract<31:24>(v2058)
  t495 = extract<23:16>(v2058)
  t496 = extract<15:8>(v2058)
  t497 = extract<63:56>(v2053)
  t498 = extract<55:48>(v2053)
  t499 = extract<47:40>(v2053)
  t500 = extract<39:32>(v2053)
  t501 = extract<31:24>(v2053)
  t502 = extract<23:16>(v2053)
  t503 = extract<15:8>(v2053)
  t504 = extract<63:56>(v2057)
  t505 = extract<55:48>(v2057)
  t506 = extract<47:40>(v2057)
  t507 = extract<39:32>(v2057)
  t508 = extract<31:24>(v2057)
  t509 = extract<23:16>(v2057)
  t510 = extract<15:8>(v2057)
  t511 = extract<63:56>(v2805)
  t512 = extract<55:48>(v2805)
  t513 = extract<47:40>(v2805)
  t514 = extract<39:32>(v2805)
  t515 = extract<31:24>(v2805)
  t516 = extract<23:16>(v2805)
  t517 = extract<15:8>(v2805)
  t518 = extract<63:56>(v2818)
  t519 = extract<55:48>(v2818)
  t520 = extract<47:40>(v2818)
  t521 = extract<39:32>(v2818)
  t522 = extract<31:24>(v2818)
  t523 = extract<23:16>(v2818)
  t524 = extract<15:8>(v2818)
  t525 = extract<63:56>(v2908)
  t526 = extract<55:48>(v2908)
  t527 = extract<47:40>(v2908)
  t528 = extract<39:32>(v2908)
  t529 = extract<31:24>(v2908)
  t530 = extract<23:16>(v2908)
  t531 = extract<15:8>(v2908)
  t532 = extract<63:56>(v2941)
  t533 = extract<55:48>(v2941)
  t534 = extract<47:40>(v2941)
  t535 = extract<39:32>(v2941)
  t536 = extract<31:24>(v2941)
  t537 = extract<23:16>(v2941)
  t538 = extract<15:8>(v2941)
  t539 = extract<63:56>(v2954)
  t540 = extract<55:48>(v2954)
  t541 = extract<47:40>(v2954)
  t542 = extract<39:32>(v2954)
  t543 = extract<31:24>(v2954)
  t544 = extract<23:16>(v2954)
  t545 = extract<15:8>(v2954)
  t546 = extract<63:56>(v2967)
  t547 = extract<55:48>(v2967)
  t548 = extract<47:40>(v2967)
  t549 = extract<39:32>(v2967)
  t550 = extract<31:24>(v2967)
  t551 = extract<23:16>(v2967)
  t552 = extract<15:8>(v2967)
  t553 = extract<63:56>(v2980)
  t554 = extract<55:48>(v2980)
  t555 = extract<47:40>(v2980)
  t556 = extract<39:32>(v2980)
  t557 = extract<31:24>(v2980)
  t558 = extract<23:16>(v2980)
  t559 = extract<15:8>(v2980)
  t560 = extract<63:56>(v2993)
  t561 = extract<55:48>(v2993)
  t562 = extract<47:40>(v2993)
  t563 = extract<39:32>(v2993)
  t564 = extract<31:24>(v2993)
  t565 = extract<23:16>(v2993)
  t566 = extract<15:8>(v2993)
  t567 = extract<63:56>(v3008)
  t568 = extract<55:48>(v3008)
  t569 = extract<47:40>(v3008)
  t570 = extract<39:32>(v3008)
  t571 = extract<31:24>(v3008)
  t572 = extract<23:16>(v3008)
  t573 = extract<15:8>(v3008)
  t574 = extract<63:56>(v3021)
  t575 = extract<55:48>(v3021)
  t576 = extract<47:40>(v3021)
  t577 = extract<39:32>(v3021)
  t578 = extract<31:24>(v3021)
  t579 = extract<23:16>(v3021)
  t580 = extract<15:8>(v3021)
  t581 = extract<63:56>(v3047)
  t582 = extract<55:48>(v3047)
  t583 = extract<47:40>(v3047)
  t584 = extract<39:32>(v3047)
  t585 = extract<31:24>(v3047)
  t586 = extract<23:16>(v3047)
  t587 = extract<15:8>(v3047)
  t588 = extract<63:56>(v3758)
  t589 = extract<55:48>(v3758)
  t590 = extract<47:40>(v3758)
  t591 = extract<39:32>(v3758)
  t592 = extract<31:24>(v3758)
  t593 = extract<23:16>(v3758)
  t594 = extract<15:8>(v3758)
  t595 = extract<63:56>(v4082)
  t596 = extract<55:48>(v4082)
  t597 = extract<47:40>(v4082)
  t598 = extract<39:32>(v4082)
  t599 = extract<31:24>(v4082)
  t600 = extract<23:16>(v4082)
  t601 = extract<15:8>(v4082)
  t602 = (v4415 - v4422)
  t603 = (extract<31:0>(v4434) & extract<31:0>(v4362))
  t604 = extract<63:56>(v4437)
  t605 = extract<55:48>(v4437)
  t606 = extract<47:40>(v4437)
  t607 = extract<39:32>(v4437)
  t608 = extract<31:24>(v4436)
  t609 = extract<23:16>(v4436)
  t610 = extract<15:8>(v4436)
  t611 = extract<63:56>(v4737)
  t612 = extract<55:48>(v4737)
  t613 = extract<47:40>(v4737)
  t614 = extract<39:32>(v4737)
  t615 = extract<31:24>(v4737)
  t616 = extract<23:16>(v4737)
  t617 = extract<15:8>(v4737)
  t618 = (v4789 - v4796)
  t619 = (0x1 & ((v4689 == 1) ? 0x1 : 0x0))
  t620 = zext<?>(v4810)
  t621 = (extract<31:0>(v4808) & v4811)
  t622 = extract<63:56>(v4815)
  t623 = extract<55:48>(v4815)
  t624 = extract<47:40>(v4815)
  t625 = extract<39:32>(v4815)
  t626 = extract<31:24>(v4814)
  t627 = extract<23:16>(v4814)
  t628 = extract<15:8>(v4814)
  t629 = (extract<31:0>(v5246) & 0x1)
  t630 = extract<63:56>(v5289)
  t631 = extract<55:48>(v5289)
  t632 = extract<47:40>(v5289)
  t633 = extract<39:32>(v5289)
  t634 = extract<31:24>(v5288)
  t635 = extract<23:16>(v5288)
  t636 = extract<15:8>(v5288)
  t637 = extract<63:56>(v5320)
  t638 = extract<55:48>(v5320)
  t639 = extract<47:40>(v5320)
  t640 = extract<39:32>(v5320)
  t641 = extract<31:24>(v5320)
  t642 = extract<23:16>(v5320)
  t643 = extract<15:8>(v5320)
  t644 = extract<63:56>(v5772)
  t645 = extract<55:48>(v5772)
  t646 = extract<47:40>(v5772)
  t647 = extract<39:32>(v5772)
  t648 = extract<31:24>(v5772)
  t649 = extract<23:16>(v5772)
  t650 = extract<15:8>(v5772)
  t651 = extract<63:56>(v5875)
  t652 = extract<55:48>(v5875)
  t653 = extract<47:40>(v5875)
  t654 = extract<39:32>(v5875)
  t655 = extract<31:24>(v5875)
  t656 = extract<23:16>(v5875)
  t657 = extract<15:8>(v5875)
  t658 = extract<63:56>(v5906)
  t659 = extract<55:48>(v5906)
  t660 = extract<47:40>(v5906)
  t661 = extract<39:32>(v5906)
  t662 = extract<31:24>(v5906)
  t663 = extract<23:16>(v5906)
  t664 = extract<15:8>(v5906)
  t665 = extract<63:56>(v5926)
  t666 = extract<55:48>(v5926)
  t667 = extract<47:40>(v5926)
  t668 = extract<39:32>(v5926)
  t669 = extract<31:24>(v5926)
  t670 = extract<23:16>(v5926)
  t671 = extract<15:8>(v5926)
  t672 = extract<63:56>(v5944)
  t673 = extract<55:48>(v5944)
  t674 = extract<47:40>(v5944)
  t675 = extract<39:32>(v5944)
  t676 = extract<31:24>(v5944)
  t677 = extract<23:16>(v5944)
  t678 = extract<15:8>(v5944)
  t679 = extract<63:56>(v6023)
  t680 = extract<55:48>(v6023)
  t681 = extract<47:40>(v6023)
  t682 = extract<39:32>(v6023)
  t683 = extract<31:24>(v6023)
  t684 = extract<23:16>(v6023)
  t685 = extract<15:8>(v6023)
  t686 = extract<31:0>(v6044)
  t687 = (v6046 & 0x9b157f0)
  t688 = (v6049 + v6049)
  t689 = extract<31:0>((v6044 + v6042))
  t690 = (v6066 & 0x3fffffff)
  t691 = -(v6057)
  t692 = (v6079 + extract<31:0>(v6044))
  t693 = (v6088 + 0x9b157f0)
  t694 = (v6097 & 0x3fffffff)
  t695 = (extract<31:0>(v6127) & 0x3113e16a)
  t696 = (v6071 - 0x9b157f0)
  t697 = (v6106 - v6071)
  t698 = (extract<31:0>(v6116) + extract<31:0>(v6157))
  t699 = extract<31:0>((v6177 + v6185))
  t700 = (v6187 - v6134)
  t701 = (v6192 - extract<31:0>(v6174))
  t702 = (v6187 & 0x3fffffff)
  t703 = (v6201 & 0x3fffffff)
  t704 = (v6176 & 0x3fffffff)
  t705 = (v6226 - 0x3889f0b5)
  t706 = (v6134 | extract<31:0>(v6174))
  t707 = -(v6291)
  t708 = (v6299 & 0x3fffffff)
  t709 = (v6234 - v6226)
  t710 = ((((((v6276 == 1) ? 0x1 : 0x0) | (((v6151 == 1) ? 0x1 : 0x0) & ((v6263 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6244)) - (((((~(v6326) & ~(v6330)) == 1) ? 0x1 : 0x0) | ((((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0) & ((v6313 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6251))) + 0x7)
  t711 = zext<?>(v6430)
  t712 = extract<63:56>(v6576)
  t713 = extract<55:48>(v6576)
  t714 = extract<47:40>(v6576)
  t715 = extract<39:32>(v6576)
  t716 = extract<31:0>(v7095)
  t717 = (v7097 & 0xffffff)
  t718 = (v7108 & 0x356f27)
  t719 = (v7111 + v7111)
  t720 = extract<31:0>((0xffffffffffb56f27 + v7095))
  t721 = (v7128 & 0xffffff)
  t722 = -(v7119)
  t723 = extract<31:0>((v7095 + v7140))
  t724 = (v7148 + 0xffb56f27)
  t725 = (v7151 & 0xffffff)
  t726 = extract<31:0>(v7170)
  t727 = (v7177 & 0xffffff)
  t728 = (extract<31:0>(v7190) & 0x1db62b)
  t729 = (v7160 - v7131)
  t730 = (v7131 - v7100)
  t731 = ((extract<31:0>(v7170) + 0xedb15) + zext<?>(v7224))
  t732 = (v7230 - v7197)
  t733 = (v7241 - extract<31:0>(v7220))
  t734 = (v7250 & 0xffffff)
  t735 = (v7230 & 0xffffff)
  t736 = (extract<31:0>(v7302) & 0x1a5b2)
  t737 = (v7275 - v7283)
  t738 = (v7197 + extract<31:0>(v7220))
  t739 = (extract<31:0>(v7350) & extract<31:0>(v7220))
  t740 = (v7352 | extract<31:0>(v7332))
  t741 = (v7360 | v7309)
  t742 = (v7283 - v7180)
  t743 = extract<63:56>(v7386)
  t744 = extract<55:48>(v7386)
  t745 = extract<47:40>(v7386)
  t746 = extract<39:32>(v7386)
  t747 = extract<31:24>(v7386)
  t748 = extract<23:16>(v7386)
  t749 = extract<15:8>(v7386)
  t750 = extract<63:56>(v7399)
  t751 = extract<55:48>(v7399)
  t752 = extract<47:40>(v7399)
  t753 = extract<39:32>(v7399)
  t754 = extract<31:24>(v7399)
  t755 = extract<23:16>(v7399)
  t756 = extract<15:8>(v7399)
  t757 = extract<63:56>(v6598)
  t758 = extract<55:48>(v6598)
  t759 = extract<47:40>(v6598)
  t760 = extract<39:32>(v6598)
  t761 = extract<31:24>(v6598)
  t762 = extract<23:16>(v6598)
  t763 = extract<15:8>(v6598)
  t764 = (extract<31:0>(v7423) - v7368)
  t765 = (v7431 + 0x52d9)
  t766 = extract<63:56>(v7631)
  t767 = extract<55:48>(v7631)
  t768 = extract<47:40>(v7631)
  t769 = extract<39:32>(v7631)
  t770 = extract<31:24>(v7631)
  t771 = extract<23:16>(v7631)
  t772 = extract<15:8>(v7631)
  t773 = extract<63:56>(v7836)
  t774 = extract<55:48>(v7836)
  t775 = extract<47:40>(v7836)
  t776 = extract<39:32>(v7836)
  t777 = extract<31:24>(v7836)
  t778 = extract<23:16>(v7836)
  t779 = extract<15:8>(v7836)
  t780 = extract<63:56>(v7909)
  t781 = extract<55:48>(v7909)
  t782 = extract<47:40>(v7909)
  t783 = extract<39:32>(v7909)
  t784 = extract<31:24>(v7909)
  t785 = extract<23:16>(v7909)
  t786 = extract<15:8>(v7909)
  t787 = extract<63:56>(v7944)
  t788 = extract<55:48>(v7944)
  t789 = extract<47:40>(v7944)
  t790 = extract<39:32>(v7944)
  t791 = extract<31:24>(v7944)
  t792 = extract<23:16>(v7944)
  t793 = extract<15:8>(v7944)
  t794 = extract<63:56>(v8036)
  t795 = extract<55:48>(v8036)
  t796 = extract<47:40>(v8036)
  t797 = extract<39:32>(v8036)
  t798 = extract<31:24>(v8036)
  t799 = extract<23:16>(v8036)
  t800 = extract<15:8>(v8036)
  t801 = extract<63:56>(v8020)
  t802 = extract<55:48>(v8020)
  t803 = extract<47:40>(v8020)
  t804 = extract<39:32>(v8020)
  t805 = extract<31:24>(v8020)
  t806 = extract<23:16>(v8020)
  t807 = extract<15:8>(v8020)
  t808 = extract<63:56>(v8132)
  t809 = extract<55:48>(v8132)
  t810 = extract<47:40>(v8132)
  t811 = extract<39:32>(v8132)
  t812 = extract<31:24>(v8132)
  t813 = extract<23:16>(v8132)
  t814 = extract<15:8>(v8132)
  t815 = extract<63:56>(v8185)
  t816 = extract<55:48>(v8185)
  t817 = extract<47:40>(v8185)
  t818 = extract<39:32>(v8185)
  t819 = extract<31:24>(v8185)
  t820 = extract<23:16>(v8185)
  t821 = extract<15:8>(v8185)
  t822 = extract<63:56>(v8226)
  t823 = extract<55:48>(v8226)
  t824 = extract<47:40>(v8226)
  t825 = extract<39:32>(v8226)
  t826 = extract<31:24>(v8226)
  t827 = extract<23:16>(v8226)
  t828 = extract<15:8>(v8226)
  t829 = extract<63:56>(v8293)
  t830 = extract<55:48>(v8293)
  t831 = extract<47:40>(v8293)
  t832 = extract<39:32>(v8293)
  t833 = extract<31:24>(v8293)
  t834 = extract<23:16>(v8293)
  t835 = extract<15:8>(v8293)
  t836 = extract<63:56>(v8602)
  t837 = extract<55:48>(v8602)
  t838 = extract<47:40>(v8602)
  t839 = extract<39:32>(v8602)
  t840 = extract<31:24>(v8602)
  t841 = extract<23:16>(v8602)
  t842 = extract<15:8>(v8602)
  t843 = extract<63:56>(v8560)
  t844 = extract<55:48>(v8560)
  t845 = extract<47:40>(v8560)
  t846 = extract<39:32>(v8560)
  t847 = extract<31:24>(v8560)
  t848 = extract<23:16>(v8560)
  t849 = extract<15:8>(v8560)
  t850 = extract<63:56>(v8594)
  t851 = extract<55:48>(v8594)
  t852 = extract<47:40>(v8594)
  t853 = extract<39:32>(v8594)
  t854 = extract<31:24>(v8594)
  t855 = extract<23:16>(v8594)
  t856 = extract<15:8>(v8594)
  t857 = (v8752 & v8737)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813433c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180de7cce: mov rbp, rsp
    rbp = v2770;

    // 0x180de7cd8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180de7ce3: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180de7cec: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180de7cf5: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180de7d01: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180de7d09: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180de7d30: mov rdx, rax
    rdx = v2874;

    // 0x180de7d3d: mov rcx, r13
    rcx = v2880;

    // 0x180de7d50: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180de7d5c: imul rsi, rdx
    rsi = v2900;

    // 0x180de7d66: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180de7d72: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x180de7d81: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x180de7d90: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180de7d9f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180de7db6: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180de7dc5: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180de7dd4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180de7de3: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180de7e0a: mov r8, r13
    r8 = v2880;

    // 0x180de7e1d: imul r9, rdx
    r9 = v3094;

    // 0x180de7e42: mov r8, r13
    r8 = v2880;

    // 0x180de7e55: imul r9, rdx
    r9 = v3156;

    // 0x180de7e7a: mov r8, r13
    r8 = v2880;

    // 0x180de7e8d: imul r9, rdx
    r9 = v3218;

    // 0x180de7eb2: mov rdi, r13
    rdi = v2880;

    // 0x180de7ec5: imul r8, rdx
    r8 = v3280;

    // 0x180de7eea: mov rdi, r13
    rdi = v2880;

    // 0x180de7efd: imul r8, rdx
    r8 = v3342;

    // 0x180de7f22: mov rsi, r13
    rsi = v2880;

    // 0x180de7f35: imul r8, rdx
    r8 = v3404;

    // 0x180de7f39: mov rsi, rdx
    rsi = v2876;

    // 0x180de7f4f: mov r8, r13
    r8 = v2880;

    // 0x180de7f62: imul r9, rdx
    r9 = v3455;

    // 0x180de7fde: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2831;

    // 0x180de7fe8: mov r10, r9
    r10 = v3607;

    // 0x180de7ffb: imul rbx, rdx
    rbx = v3627;

    // 0x180de8016: mov rbx, r9
    rbx = v3607;

    // 0x180de802c: imul r13, rdx
    r13 = v3695;

    // 0x180de8062: mov rcx, qword ptr [rbp - 8]
    rcx = v3047;

    // 0x180de808a: add rax, r10
    rax = v3807;

    // 0x180de809e: mov rdi, r9
    rdi = v3607;

    // 0x180de80b8: add rax, r10
    rax = v3867;

    // 0x180de80e3: add rax, rdi
    rax = v3925;

    // 0x180de80f7: mov r13, r15
    r13 = v2846;

    // 0x180de80fe: mov rax, qword ptr [rbp - 0x68]
    rax = v2818;

    // 0x180de8102: sub r11, rax
    r11 = t1;

    // 0x180de8105: add r11, rcx
    r11 = t2;

    // 0x180de810f: sub r8, rax
    r8 = t3;

    // 0x180de8112: mov rcx, rsi
    rcx = v3416;

    // 0x180de8115: imul rcx, r8
    rcx = v3994;

    // 0x180de8119: sub r11, rcx
    r11 = t4;

    // 0x180de8126: add rdi, r11
    rdi = t5;

    // 0x180de8129: sub r8, rcx
    r8 = t6;

    // 0x180de812c: lea r11, [rcx + rax]
    r11 = t7;

    // 0x180de8130: imul rdi, rbx
    rdi = v4018;

    // 0x180de813e: mov rax, qword ptr [rbp - 0x58]
    rax = v2941;

    // 0x180de8142: mov r14, rax
    r14 = v4042;

    // 0x180de8145: xor r14, r10
    r14 = t8;

    // 0x180de8148: imul r14, r10
    r14 = t9;

    // 0x180de814c: mov rcx, r14
    rcx = v4053;

    // 0x180de814f: shr rcx, 0x3c
    rcx = t10;

    // 0x180de8153: mov r9, r14
    r9 = v4053;

    // 0x180de8156: shr r9, 0x20
    r9 = t11;

    // 0x180de815a: shr r9, cl
    r9 = t12;

    // 0x180de815d: add r11, rdi
    r11 = t13;

    // 0x180de8167: sub r8, rdi
    r8 = t14;

    // 0x180de816a: xor r9, r14
    r9 = t15;

    // 0x180de816d: imul r9, r10
    r9 = t16;

    // 0x180de817b: mov r14, rax
    r14 = v4042;

    // 0x180de817e: xor r14, r10
    r14 = t17;

    // 0x180de8181: imul r14, r10
    r14 = t18;

    // 0x180de8185: mov rcx, r14
    rcx = v4131;

    // 0x180de8188: shr rcx, 0x3c
    rcx = t19;

    // 0x180de818c: mov rdi, r14
    rdi = v4131;

    // 0x180de818f: shr rdi, 0x20
    rdi = t20;

    // 0x180de8193: shr rdi, cl
    rdi = t21;

    // 0x180de8196: xor rdi, r14
    rdi = t22;

    // 0x180de8199: imul rdi, r10
    rdi = t23;

    // 0x180de819d: xor r9, rdi
    r9 = t24;

    // 0x180de81b1: mov r12, rax
    r12 = v4042;

    // 0x180de81b4: xor r12, r15
    r12 = t25;

    // 0x180de81b7: imul r12, r15
    r12 = t26;

    // 0x180de81bb: mov rcx, r12
    rcx = v4200;

    // 0x180de81be: shr rcx, 0x3c
    rcx = t27;

    // 0x180de81c2: mov r14, r12
    r14 = v4200;

    // 0x180de81c5: shr r14, 0x20
    r14 = t28;

    // 0x180de81c9: shr r14, cl
    r14 = t29;

    // 0x180de81d6: add r10, r9
    r10 = t30;

    // 0x180de81d9: xor r14, r12
    r14 = t31;

    // 0x180de81dc: imul r14, r15
    r14 = t32;

    // 0x180de81e0: xor r14, rdi
    r14 = t33;

    // 0x180de81ed: mov r15, rax
    r15 = v4042;

    // 0x180de81f0: xor r15, r9
    r15 = t34;

    // 0x180de81f3: imul r15, r9
    r15 = t35;

    // 0x180de81f7: mov rcx, r15
    rcx = v4268;

    // 0x180de81fa: shr rcx, 0x3c
    rcx = t36;

    // 0x180de81fe: mov r12, r15
    r12 = v4268;

    // 0x180de8201: shr r12, 0x20
    r12 = t37;

    // 0x180de8205: shr r12, cl
    r12 = t38;

    // 0x180de8212: xor rcx, r14
    rcx = t39;

    // 0x180de8215: xor r12, r15
    r12 = t40;

    // 0x180de8218: imul r12, r9
    r12 = t41;

    // 0x180de821c: xor r12, rdi
    r12 = t42;

    // 0x180de8229: xor r14, r12
    r14 = t43;

    // 0x180de823a: or r14, rcx
    r14 = t44;

    // 0x180de823d: sete r9b
    r9 = t45;

    // 0x180de824b: mov r15, rax
    r15 = v4042;

    // 0x180de824e: xor r15, r14
    r15 = t46;

    // 0x180de8251: imul r15, r14
    r15 = t47;

    // 0x180de8255: mov rcx, r15
    rcx = v4375;

    // 0x180de8258: shr rcx, 0x3c
    rcx = t48;

    // 0x180de825c: mov r12, r15
    r12 = v4375;

    // 0x180de825f: shr r12, 0x20
    r12 = t49;

    // 0x180de8263: shr r12, cl
    r12 = t50;

    // 0x180de8266: xor r12, r15
    r12 = t51;

    // 0x180de8269: imul r12, r14
    r12 = t52;

    // 0x180de826d: xor r12, rdi
    r12 = t53;

    // 0x180de8282: sete al
    rax = t54;

    // 0x180de8285: and eax, r9d
    rax = t55;

    // 0x180de8296: mov r12, qword ptr [rbp - 0x90]
    r12 = v3021;

    // 0x180de829d: mov rdi, r12
    rdi = v4457;

    // 0x180de82a0: xor rdi, rdx
    rdi = t56;

    // 0x180de82a3: imul rdi, rdx
    rdi = t57;

    // 0x180de82a7: mov rcx, rdi
    rcx = v4468;

    // 0x180de82aa: shr rcx, 0x3c
    rcx = t58;

    // 0x180de82ae: mov r9, rdi
    r9 = v4468;

    // 0x180de82b1: shr r9, 0x20
    r9 = t59;

    // 0x180de82b5: shr r9, cl
    r9 = t60;

    // 0x180de82b8: xor r9, rdi
    r9 = t61;

    // 0x180de82c5: mov r15, r12
    r15 = v4457;

    // 0x180de82c8: xor r15, r14
    r15 = t62;

    // 0x180de82cb: imul r15, r14
    r15 = t63;

    // 0x180de82cf: mov rcx, r15
    rcx = v4515;

    // 0x180de82d2: shr rcx, 0x3c
    rcx = t64;

    // 0x180de82d6: mov rdi, r15
    rdi = v4515;

    // 0x180de82d9: shr rdi, 0x20
    rdi = t65;

    // 0x180de82dd: shr rdi, cl
    rdi = t66;

    // 0x180de82e0: xor rdi, r15
    rdi = t67;

    // 0x180de82e3: imul rdi, r14
    rdi = t68;

    // 0x180de82e7: imul r9, rdx
    r9 = t69;

    // 0x180de82eb: xor rdi, r9
    rdi = t70;

    // 0x180de82f8: mov r15, r12
    r15 = v4457;

    // 0x180de82fb: mov r8, r12
    r8 = v4457;

    // 0x180de82fe: xor r15, r14
    r15 = t71;

    // 0x180de8301: imul r15, r14
    r15 = t72;

    // 0x180de8305: mov rcx, r15
    rcx = v4579;

    // 0x180de8308: shr rcx, 0x3c
    rcx = t73;

    // 0x180de830c: mov r12, r15
    r12 = v4579;

    // 0x180de830f: shr r12, 0x20
    r12 = t74;

    // 0x180de8313: shr r12, cl
    r12 = t75;

    // 0x180de8320: xor rcx, rdi
    rcx = t76;

    // 0x180de8323: xor r12, r15
    r12 = t77;

    // 0x180de8326: imul r12, r14
    r12 = t78;

    // 0x180de832a: xor r12, r9
    r12 = t79;

    // 0x180de8337: xor r14, r12
    r14 = t80;

    // 0x180de833a: imul r10, rax
    r10 = t81;

    // 0x180de8341: mov rdx, rsi
    rdx = v3416;

    // 0x180de8357: sub rdi, r10
    rdi = t82;

    // 0x180de835a: imul rdi, rax
    rdi = v4672;

    // 0x180de835e: or r14, rcx
    r14 = t83;

    // 0x180de8361: sete r14b
    r14 = t84;

    // 0x180de836f: mov r12, r8
    r12 = v4570;

    // 0x180de8372: mov r11, r8
    r11 = v4570;

    // 0x180de8375: xor r12, r15
    r12 = t85;

    // 0x180de8378: imul r12, r15
    r12 = t86;

    // 0x180de837c: mov rcx, r12
    rcx = v4706;

    // 0x180de837f: shr rcx, 0x3c
    rcx = t87;

    // 0x180de8383: mov r13, r12
    r13 = v4706;

    // 0x180de8386: shr r13, 0x20
    r13 = t88;

    // 0x180de838a: shr r13, cl
    r13 = t89;

    // 0x180de8397: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2993;

    // 0x180de839e: mov rax, qword ptr [rbp - 0x30]
    rax = v3475;

    // 0x180de83a6: mov rax, qword ptr [rbp - 0x70]
    rax = v3545;

    // 0x180de83aa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3575;

    // 0x180de83ae: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3703;

    // 0x180de83b6: xor r13, r12
    r13 = t90;

    // 0x180de83b9: imul r13, r15
    r13 = t91;

    // 0x180de83bd: mov rax, rdx
    rax = v4650;

    // 0x180de83c0: and al, r14b
    rax = t92;

    // 0x180de83c3: xor r13, r9
    r13 = t93;

    // 0x180de83d8: sete cl
    rcx = t94;

    // 0x180de83db: movzx eax, al
    rax = t95;

    // 0x180de83de: and ecx, eax
    rcx = t96;

    // 0x180de83e0: mov r8, rcx
    r8 = v4815;

    // 0x180de83f1: mov rdx, r11
    rdx = v4697;

    // 0x180de83f4: xor rdx, rax
    rdx = t97;

    // 0x180de83f7: imul rdx, rax
    rdx = t98;

    // 0x180de83fb: mov rcx, rdx
    rcx = v4846;

    // 0x180de83fe: shr rcx, 0x3c
    rcx = t99;

    // 0x180de8402: mov rsi, rdx
    rsi = v4846;

    // 0x180de8405: shr rsi, 0x20
    rsi = t100;

    // 0x180de8409: shr rsi, cl
    rsi = t101;

    // 0x180de840c: xor rsi, rdx
    rsi = t102;

    // 0x180de840f: imul rsi, rax
    rsi = t103;

    // 0x180de8413: xor rsi, r9
    rsi = t104;

    // 0x180de8416: add rdi, r10
    rdi = t105;

    // 0x180de8419: sub rsi, rdi
    rsi = t106;

    // 0x180de8426: add r13, rsi
    r13 = t107;

    // 0x180de8429: imul r13, r8
    r13 = t108;

    // 0x180de8437: mov r12, qword ptr [rbp - 0x20]
    r12 = v2805;

    // 0x180de843b: mov r8, r12
    r8 = v4925;

    // 0x180de843e: xor r8, rax
    r8 = t109;

    // 0x180de8441: imul r8, rax
    r8 = t110;

    // 0x180de8445: mov rcx, r8
    rcx = v4936;

    // 0x180de8448: shr rcx, 0x3c
    rcx = t111;

    // 0x180de844c: mov rsi, r8
    rsi = v4936;

    // 0x180de844f: shr rsi, 0x20
    rsi = t112;

    // 0x180de8453: shr rsi, cl
    rsi = t113;

    // 0x180de8456: add r13, rdi
    r13 = t114;

    // 0x180de8459: xor rsi, r8
    rsi = t115;

    // 0x180de845c: imul rsi, rax
    rsi = t116;

    // 0x180de846a: mov rdi, r12
    rdi = v4925;

    // 0x180de846d: xor rdi, rax
    rdi = t117;

    // 0x180de8470: imul rdi, rax
    rdi = t118;

    // 0x180de8474: mov rcx, rdi
    rcx = v4995;

    // 0x180de8477: shr rcx, 0x3c
    rcx = t119;

    // 0x180de847b: mov r8, rdi
    r8 = v4995;

    // 0x180de847e: shr r8, 0x20
    r8 = t120;

    // 0x180de8482: shr r8, cl
    r8 = t121;

    // 0x180de8485: xor r8, rdi
    r8 = t122;

    // 0x180de8488: imul r8, rax
    r8 = t123;

    // 0x180de848c: xor r8, rsi
    r8 = t124;

    // 0x180de8499: xor rax, r8
    rax = t125;

    // 0x180de84a6: mov r9, r12
    r9 = v4925;

    // 0x180de84a9: xor r9, r8
    r9 = t126;

    // 0x180de84ac: imul r9, r8
    r9 = t127;

    // 0x180de84b0: mov rcx, r9
    rcx = v5062;

    // 0x180de84b3: shr rcx, 0x3c
    rcx = t128;

    // 0x180de84b7: mov rdi, r9
    rdi = v5062;

    // 0x180de84ba: shr rdi, 0x20
    rdi = t129;

    // 0x180de84be: shr rdi, cl
    rdi = t130;

    // 0x180de84c1: xor rdi, r9
    rdi = t131;

    // 0x180de84c4: imul rdi, r8
    rdi = t132;

    // 0x180de84c8: xor rdi, rsi
    rdi = t133;

    // 0x180de84d5: mov r9, r12
    r9 = v4925;

    // 0x180de84d8: xor r9, r8
    r9 = t134;

    // 0x180de84db: imul r9, r8
    r9 = t135;

    // 0x180de84df: mov rcx, r9
    rcx = v5120;

    // 0x180de84e2: shr rcx, 0x3c
    rcx = t136;

    // 0x180de84e6: mov r10, r9
    r10 = v5120;

    // 0x180de84e9: shr r10, 0x20
    r10 = t137;

    // 0x180de84ed: shr r10, cl
    r10 = t138;

    // 0x180de84fa: xor rcx, rdi
    rcx = t139;

    // 0x180de84fd: or rcx, rax
    rcx = t140;

    // 0x180de8500: xor r10, r9
    r10 = t141;

    // 0x180de8503: imul r10, r8
    r10 = t142;

    // 0x180de8507: xor r10, rsi
    r10 = t143;

    // 0x180de8514: xor rdi, r10
    rdi = t144;

    // 0x180de851a: mov rax, qword ptr [rbp - 0x60]
    rax = v2846;

    // 0x180de852b: sub rdx, r13
    rdx = t145;

    // 0x180de8536: imul rdx, r8
    rdx = v5205;

    // 0x180de853d: or rdi, rcx
    rdi = t146;

    // 0x180de8540: sete r8b
    r8 = t147;

    // 0x180de8544: mov r9, r8
    r9 = v5244;

    // 0x180de8551: mov r8, r12
    r8 = v4925;

    // 0x180de8554: xor r8, rdi
    r8 = t148;

    // 0x180de8557: imul r8, rdi
    r8 = t149;

    // 0x180de855b: mov rcx, r8
    rcx = v5259;

    // 0x180de855e: shr rcx, 0x3c
    rcx = t150;

    // 0x180de8562: mov r10, r8
    r10 = v5259;

    // 0x180de8565: shr r10, 0x20
    r10 = t151;

    // 0x180de8569: shr r10, cl
    r10 = t152;

    // 0x180de856c: and r9d, ebx
    r9 = t153;

    // 0x180de856f: mov r11, r9
    r11 = v5289;

    // 0x180de8576: xor r10, r8
    r10 = t154;

    // 0x180de8579: imul r10, rdi
    r10 = t155;

    // 0x180de857d: xor r10, rsi
    r10 = t156;

    // 0x180de8587: mov rsi, r10
    rsi = v5320;

    // 0x180de858a: sub rsi, r13
    rsi = t157;

    // 0x180de858d: sub rsi, rdx
    rsi = t158;

    // 0x180de859a: mov r10, r12
    r10 = v4925;

    // 0x180de859d: xor r10, r9
    r10 = t159;

    // 0x180de85a0: imul r10, r9
    r10 = t160;

    // 0x180de85a4: mov rcx, r10
    rcx = v5367;

    // 0x180de85a7: shr rcx, 0x3c
    rcx = t161;

    // 0x180de85ab: mov rdi, r10
    rdi = v5367;

    // 0x180de85ae: shr rdi, 0x20
    rdi = t162;

    // 0x180de85b2: shr rdi, cl
    rdi = t163;

    // 0x180de85bf: add r8, rsi
    r8 = t164;

    // 0x180de85c2: xor rdi, r10
    rdi = t165;

    // 0x180de85c5: imul rdi, r9
    rdi = t166;

    // 0x180de85d3: mov r9, r12
    r9 = v4925;

    // 0x180de85d6: xor r9, rsi
    r9 = t167;

    // 0x180de85d9: imul r9, rsi
    r9 = t168;

    // 0x180de85dd: mov rcx, r9
    rcx = v5428;

    // 0x180de85e0: shr rcx, 0x3c
    rcx = t169;

    // 0x180de85e4: mov rbx, r9
    rbx = v5428;

    // 0x180de85e7: shr rbx, 0x20
    rbx = t170;

    // 0x180de85eb: shr rbx, cl
    rbx = t171;

    // 0x180de85ee: xor rbx, r9
    rbx = t172;

    // 0x180de85f1: imul rbx, rsi
    rbx = t173;

    // 0x180de85f5: xor rdi, rbx
    rdi = t174;

    // 0x180de8602: xor rsi, rdi
    rsi = t175;

    // 0x180de860f: mov r10, r12
    r10 = v4925;

    // 0x180de8612: xor r10, r9
    r10 = t176;

    // 0x180de8615: imul r10, r9
    r10 = t177;

    // 0x180de8619: mov rcx, r10
    rcx = v5495;

    // 0x180de861c: shr rcx, 0x3c
    rcx = t178;

    // 0x180de8620: mov rdi, r10
    rdi = v5495;

    // 0x180de8623: shr rdi, 0x20
    rdi = t179;

    // 0x180de8627: shr rdi, cl
    rdi = t180;

    // 0x180de862a: xor rdi, r10
    rdi = t181;

    // 0x180de862d: imul rdi, r9
    rdi = t182;

    // 0x180de8631: xor rdi, rbx
    rdi = t183;

    // 0x180de863e: mov r10, r12
    r10 = v4925;

    // 0x180de8641: xor r10, r9
    r10 = t184;

    // 0x180de8644: imul r10, r9
    r10 = t185;

    // 0x180de8648: mov rcx, r10
    rcx = v5553;

    // 0x180de864b: shr rcx, 0x3c
    rcx = t186;

    // 0x180de864f: mov r14, r10
    r14 = v5553;

    // 0x180de8652: shr r14, 0x20
    r14 = t187;

    // 0x180de8656: shr r14, cl
    r14 = t188;

    // 0x180de8663: xor rcx, rdi
    rcx = t189;

    // 0x180de8666: or rcx, rsi
    rcx = t190;

    // 0x180de8669: xor r14, r10
    r14 = t191;

    // 0x180de866c: imul r14, r9
    r14 = t192;

    // 0x180de8670: xor r14, rbx
    r14 = t193;

    // 0x180de867d: xor r9, r14
    r9 = t194;

    // 0x180de8680: imul r8, r11
    r8 = t195;

    // 0x180de8687: mov rax, qword ptr [rbp - 0x28]
    rax = v3735;

    // 0x180de868e: lea rsi, [rdx + r8]
    rsi = t196;

    // 0x180de8692: add rsi, r13
    rsi = t197;

    // 0x180de869f: sub rdi, rsi
    rdi = t198;

    // 0x180de86b1: or r9, rcx
    r9 = t199;

    // 0x180de86b4: sete r10b
    r10 = t200;

    // 0x180de86b8: mov r11, r10
    r11 = v5691;

    // 0x180de86bb: mov r9, r12
    r9 = v4925;

    // 0x180de86c8: xor r9, rcx
    r9 = t201;

    // 0x180de86cb: imul r9, rcx
    r9 = t202;

    // 0x180de86cf: mov rcx, r9
    rcx = v5706;

    // 0x180de86d2: shr rcx, 0x3c
    rcx = t203;

    // 0x180de86d6: mov r14, r9
    r14 = v5706;

    // 0x180de86d9: shr r14, 0x20
    r14 = t204;

    // 0x180de86dd: shr r14, cl
    r14 = t205;

    // 0x180de86ea: mov r10, qword ptr [rbp - 0x70]
    r10 = v3545;

    // 0x180de86ee: mov r15, qword ptr [rbp - 0x38]
    r15 = v3647;

    // 0x180de86f9: xor r14, r9
    r14 = t206;

    // 0x180de8706: imul r14, rax
    r14 = t207;

    // 0x180de870a: xor r14, rbx
    r14 = t208;

    // 0x180de8714: mov rcx, r14
    rcx = v5772;

    // 0x180de8717: sub rcx, r13
    rcx = t209;

    // 0x180de871a: sub rcx, rdx
    rcx = t210;

    // 0x180de871d: sub rcx, r8
    rcx = t211;

    // 0x180de8720: sub rcx, rdi
    rcx = v5808;

    // 0x180de872d: add rax, rcx
    rax = t212;

    // 0x180de8730: add rsi, qword ptr [rbp - 0xc0]
    rsi = t213;

    // 0x180de8737: add rsi, rdi
    rsi = v5834;

    // 0x180de8744: add rcx, rsi
    rcx = t214;

    // 0x180de874f: add rcx, rax
    rcx = v5852;

    // 0x180de8756: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2908;

    // 0x180de875d: sub r12, rcx
    r12 = t215;

    // 0x180de8760: mov rax, qword ptr [rbp - 0x30]
    rax = v4815;

    // 0x180de8764: or rax, qword ptr [rbp - 0x98]
    rax = t216;

    // 0x180de876f: mov r14, qword ptr [rbp - 8]
    r14 = v4437;

    // 0x180de8773: or rax, r14
    rax = t217;

    // 0x180de877d: or rax, qword ptr [rbp - 0x10]
    rax = t218;

    // 0x180de8788: mov r13, qword ptr [rbp - 0x78]
    r13 = v5289;

    // 0x180de878c: or rax, r13
    rax = t219;

    // 0x180de878f: imul rax, r12
    rax = t220;

    // 0x180de8793: or r11, qword ptr [rbp - 0x18]
    r11 = v5660;

    // 0x180de87a1: sub rdx, rcx
    rdx = t221;

    // 0x180de87a4: sub rdx, rax
    rdx = t222;

    // 0x180de87a7: add rax, rcx
    rax = t223;

    // 0x180de87ae: add rdx, rax
    rdx = v6011;

    // 0x180de87bd: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2941;

    // 0x180de87c1: mov ecx, esi
    rcx = t224;

    // 0x180de87c3: and ecx, eax
    rcx = t225;

    // 0x180de87c5: add ecx, ecx
    rcx = t226;

    // 0x180de87c7: lea ebx, [rsi + rax]
    rbx = t227;

    // 0x180de87d0: and ebx, r12d
    rbx = t228;

    // 0x180de87d3: neg ecx
    rcx = t229;

    // 0x180de87d5: add ecx, esi
    rcx = t230;

    // 0x180de87d7: add ecx, 0x9b157f0
    rcx = t231;

    // 0x180de87dd: and ecx, r12d
    rcx = t232;

    // 0x180de87e0: mov rdi, rsi
    rdi = v6044;

    // 0x180de87e3: shr rdi, 0x1e
    rdi = t233;

    // 0x180de87e7: mov rdx, rsi
    rdx = v6044;

    // 0x180de87ea: mov r11, rsi
    r11 = v6044;

    // 0x180de87ed: shr rdx, 0x1d
    rdx = t234;

    // 0x180de87f1: and edx, 0x3113e16a
    rdx = t235;

    // 0x180de87fb: setb sil
    rsi = t236;

    // 0x180de8803: seta al
    rax = t237;

    // 0x180de8806: add edi, esi
    rdi = t238;

    // 0x180de880e: lea r8d, [rdi + r10]
    r8 = t239;

    // 0x180de8812: mov ebx, r8d
    rbx = t239;

    // 0x180de8815: sub r8d, edx
    r8 = t240;

    // 0x180de8818: sub r8d, eax
    r8 = t241;

    // 0x180de881b: mov r9d, r8d
    r9 = t241;

    // 0x180de881e: shl r8, 0x1e
    r8 = t242;

    // 0x180de8822: or rcx, r8
    rcx = t243;

    // 0x180de8825: and ebx, r12d
    rbx = t244;

    // 0x180de8828: and r9d, r12d
    r9 = t245;

    // 0x180de882b: mov r8, r11
    r8 = v6125;

    // 0x180de882e: shr r8, 0x3c
    r8 = t246;

    // 0x180de8832: shr r11, 0x3b
    r11 = t247;

    // 0x180de883c: sete dil
    rdi = t248;

    // 0x180de8840: and sil, dil
    rsi = t249;

    // 0x180de8846: setb dil
    rdi = t250;

    // 0x180de884a: or dil, sil
    rdi = t251;

    // 0x180de884d: or edx, eax
    rdx = t252;

    // 0x180de884f: neg edx
    rdx = t253;

    // 0x180de8857: sete dl
    rdx = t254;

    // 0x180de885a: and al, dl
    rax = t255;

    // 0x180de8869: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3815;

    // 0x180de8882: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3875;

    // 0x180de8898: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3933;

    // 0x180de88a4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4082;

    // 0x180de88ab: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4333;

    // 0x180de88b6: seta dl
    rdx = t256;

    // 0x180de88b9: or dl, al
    rdx = t257;

    // 0x180de88bb: add dl, r11b
    rdx = t258;

    // 0x180de88be: add dil, r8b
    rdi = t259;

    // 0x180de88c1: sub dil, dl
    rdi = t260;

    // 0x180de88c4: add dil, 7
    rdi = t261;

    // 0x180de88c8: movzx eax, dil
    rax = t262;

    // 0x180de88cc: shl rax, 0x3c
    rax = t263;

    // 0x180de88da: and rcx, rdx
    rcx = t264;

    // 0x180de88dd: or rcx, rax
    rcx = t265;

    // 0x180de88e0: mov r15, qword ptr [rbp - 0x68]
    r15 = v2818;

    // 0x180de88e4: sub r15, rcx
    r15 = t266;

    // 0x180de88e7: mov rax, r15
    rax = v6459;

    // 0x180de88ea: imul rax, r14
    rax = t267;

    // 0x180de88ee: add rcx, rax
    rcx = t268;

    // 0x180de88ff: sub rdx, rcx
    rdx = t269;

    // 0x180de890c: add rsi, rdx
    rsi = t270;

    // 0x180de890f: imul rsi, qword ptr [rbp - 0x20]
    rsi = t271;

    // 0x180de8914: mov rdx, r10
    rdx = v6387;

    // 0x180de8917: sub rdx, rcx
    rdx = t272;

    // 0x180de891a: add rcx, rsi
    rcx = t273;

    // 0x180de891d: sub rdx, rsi
    rdx = t274;

    // 0x180de8920: add rsi, rax
    rsi = t275;

    // 0x180de8923: sub r15, rsi
    r15 = t276;

    // 0x180de8926: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6530;

    // 0x180de892b: add rcx, rdx
    rcx = t277;

    // 0x180de892e: sub r15, rdx
    r15 = t278;

    // 0x180de8931: mov rax, qword ptr [rbp - 0x80]
    rax = v5975;

    // 0x180de8935: or rax, r13
    rax = v5962;

    // 0x180de893c: imul r15, rax
    r15 = t279;

    // 0x180de8940: add r15, rcx
    r15 = t280;

    // 0x180de8965: mov r8, r10
    r8 = v6387;

    // 0x180de896c: mov rdx, r10
    rdx = v6387;

    // 0x180de89ce: mov r11, r10
    r11 = v6387;

    // 0x180de8a61: mov r13, qword ptr [rbp - 0x88]
    r13 = v2908;

    // 0x180de8a68: sub r13, r14
    r13 = t281;

    // 0x180de8a6b: mov rax, r13
    rax = v7071;

    // 0x180de8a6e: imul rax, qword ptr [rbp - 8]
    rax = t282;

    // 0x180de8a73: add r14, rax
    r14 = t283;

    // 0x180de8a7b: mov r12, qword ptr [rbp - 0x118]
    r12 = v3008;

    // 0x180de8a82: mov ebx, r12d
    rbx = t284;

    // 0x180de8a85: and ebx, edi
    rbx = t285;

    // 0x180de8a87: mov ecx, r12d
    rcx = t286;

    // 0x180de8a8a: and ecx, 0x356f27
    rcx = t287;

    // 0x180de8a90: add ecx, ecx
    rcx = t288;

    // 0x180de8a92: lea r9d, [r12 - 0x4a90d9]
    r9 = t289;

    // 0x180de8a9a: and r9d, edi
    r9 = t290;

    // 0x180de8a9d: neg ecx
    rcx = t291;

    // 0x180de8a9f: lea edx, [r12 + rcx]
    rdx = t292;

    // 0x180de8aa3: add edx, 0xffb56f27
    rdx = t293;

    // 0x180de8aa9: and edx, edi
    rdx = t294;

    // 0x180de8aab: mov rcx, r12
    rcx = v7095;

    // 0x180de8aae: shr rcx, 0x18
    rcx = t295;

    // 0x180de8ab2: mov esi, ecx
    rsi = t296;

    // 0x180de8ab4: and esi, edi
    rsi = t297;

    // 0x180de8ab6: mov r8, r12
    r8 = v7095;

    // 0x180de8ab9: shr r8, 0x17
    r8 = t298;

    // 0x180de8abd: and r8d, 0x1db62b
    r8 = t299;

    // 0x180de8aca: seta r10b
    r10 = t300;

    // 0x180de8ad1: adc ecx, 0xedb15
    rcx = t301;

    // 0x180de8ad7: mov r9d, ecx
    r9 = t301;

    // 0x180de8ada: sub r9d, r8d
    r9 = t302;

    // 0x180de8add: sub r9d, r10d
    r9 = t303;

    // 0x180de8ae0: mov ebx, r9d
    rbx = t303;

    // 0x180de8ae3: shl r9, 0x18
    r9 = t304;

    // 0x180de8ae7: or rdx, r9
    rdx = t305;

    // 0x180de8aea: and ebx, edi
    rbx = t306;

    // 0x180de8aec: and ecx, edi
    rcx = t307;

    // 0x180de8aee: mov rdi, r12
    rdi = v7095;

    // 0x180de8af1: shr rdi, 0x30
    rdi = t308;

    // 0x180de8af5: mov r9, r12
    r9 = v7095;

    // 0x180de8af8: shr r9, 0x2f
    r9 = t309;

    // 0x180de8afc: and r9d, 0x1a5b2
    r9 = t310;

    // 0x180de8b08: seta r11b
    r11 = t311;

    // 0x180de8b0e: add r8d, r10d
    r8 = t312;

    // 0x180de8b11: sete bl
    rbx = t313;

    // 0x180de8b14: and ebx, r10d
    rbx = t314;

    // 0x180de8b17: or ebx, r11d
    rbx = t315;

    // 0x180de8b1a: or ebx, r9d
    rbx = t316;

    // 0x180de8b1f: mov r10, qword ptr [rbp - 0x110]
    r10 = v2673;

    // 0x180de8b26: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5875;

    // 0x180de8b2d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6023;

    // 0x180de8b3c: adc di, 0
    rdi = t317;

    // 0x180de8b40: sub edi, ebx
    rdi = t318;

    // 0x180de8b4c: and rcx, rdx
    rcx = t319;

    // 0x180de8b4f: add edi, 0x52d9
    rdi = t320;

    // 0x180de8b55: shl rdi, 0x30
    rdi = t321;

    // 0x180de8b59: sub rcx, r14
    rcx = t322;

    // 0x180de8b5c: add rcx, rdi
    rcx = t323;

    // 0x180de8b5f: mov r9, qword ptr [rbp - 0x20]
    r9 = v5906;

    // 0x180de8b63: imul rcx, r9
    rcx = t324;

    // 0x180de8b67: add rax, rcx
    rax = t325;

    // 0x180de8b6a: sub r13, rax
    r13 = t326;

    // 0x180de8b6d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6336;

    // 0x180de8b74: sub rsi, r14
    rsi = t327;

    // 0x180de8b77: mov rax, r12
    rax = v7095;

    // 0x180de8b7a: sub rax, r14
    rax = t328;

    // 0x180de8b7d: lea rdx, [r14 + rcx]
    rdx = t329;

    // 0x180de8b81: sub rsi, rcx
    rsi = t330;

    // 0x180de8b84: sub rax, rcx
    rax = t331;

    // 0x180de8b87: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5213;

    // 0x180de8b8b: mov rcx, rsi
    rcx = v7525;

    // 0x180de8b8e: imul rcx, rbx
    rcx = v7543;

    // 0x180de8b92: add rdx, rcx
    rdx = t332;

    // 0x180de8b95: sub r13, rcx
    r13 = t333;

    // 0x180de8b98: sub rax, rcx
    rax = t334;

    // 0x180de8b9b: mov rcx, r13
    rcx = v7557;

    // 0x180de8b9e: mov r14, qword ptr [rbp - 0x78]
    r14 = v5289;

    // 0x180de8ba2: imul rcx, r14
    rcx = t335;

    // 0x180de8ba6: add rdx, rcx
    rdx = t336;

    // 0x180de8ba9: sub rax, rcx
    rax = t337;

    // 0x180de8bac: sub r13, rcx
    r13 = t338;

    // 0x180de8bb4: add rdx, rax
    rdx = v7581;

    // 0x180de8bb7: mov rcx, r13
    rcx = v7597;

    // 0x180de8bba: sub rcx, rax
    rcx = v7617;

    // 0x180de8bc2: add rcx, rdx
    rcx = v7609;

    // 0x180de8bd3: mov r11, qword ptr [rbp - 0x60]
    r11 = v2846;

    // 0x180de8bf1: mov r15, qword ptr [rbp - 0x58]
    r15 = v2941;

    // 0x180de8bf5: mov rcx, r15
    rcx = v7681;

    // 0x180de8bf8: sub rcx, rdx
    rcx = t339;

    // 0x180de8bfb: mov rsi, rcx
    rsi = v7685;

    // 0x180de8bfe: imul rsi, qword ptr [rbp - 8]
    rsi = t340;

    // 0x180de8c03: add rdx, rsi
    rdx = t341;

    // 0x180de8c13: sub rdi, rdx
    rdi = t342;

    // 0x180de8c20: add r8, rdi
    r8 = t343;

    // 0x180de8c23: imul r8, r9
    r8 = t344;

    // 0x180de8c27: add rdx, r8
    rdx = t345;

    // 0x180de8c2a: add r8, rsi
    r8 = t346;

    // 0x180de8c2d: sub rcx, r8
    rcx = t347;

    // 0x180de8c30: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6370;

    // 0x180de8c34: sub rdi, rdx
    rdi = t348;

    // 0x180de8c37: imul rdi, rbx
    rdi = v7764;

    // 0x180de8c3b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3021;

    // 0x180de8c42: mov rsi, r8
    rsi = v7776;

    // 0x180de8c45: sub rsi, rdx
    rsi = t349;

    // 0x180de8c48: add rdx, rdi
    rdx = t350;

    // 0x180de8c4b: sub rcx, rdi
    rcx = t351;

    // 0x180de8c4e: sub rsi, rdi
    rsi = t352;

    // 0x180de8c51: imul rcx, r14
    rcx = t353;

    // 0x180de8c55: add rdx, rcx
    rdx = t354;

    // 0x180de8c58: sub rsi, rcx
    rsi = t355;

    // 0x180de8c60: add rsi, rdx
    rsi = v7816;

    // 0x180de8c77: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2954;

    // 0x180de8c7e: sub rsi, rcx
    rsi = t356;

    // 0x180de8c8b: add rdx, rsi
    rdx = t357;

    // 0x180de8c9b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5944;

    // 0x180de8ca2: mov r9, qword ptr [rbp - 0x40]
    r9 = v6576;

    // 0x180de8ca6: or r13, r9
    r13 = t358;

    // 0x180de8ca9: imul rdx, r13
    rdx = t359;

    // 0x180de8cad: add rsi, rdx
    rsi = t360;

    // 0x180de8cb7: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2967;

    // 0x180de8cbe: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x180de8cc2: sub rcx, rdx
    rcx = t361;

    // 0x180de8cc5: imul rcx, r13
    rcx = t362;

    // 0x180de8cc9: add rcx, rdx
    rcx = t363;

    // 0x180de8cdd: mov rcx, r11
    rcx = v7652;

    // 0x180de8cec: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2993;

    // 0x180de8cf3: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2980;

    // 0x180de8cfa: sub rcx, rdi
    rcx = t364;

    // 0x180de8cfd: imul rcx, r13
    rcx = t365;

    // 0x180de8d01: add rcx, rdi
    rcx = t366;

    // 0x180de8d04: mov rsi, rcx
    rsi = v8012;

    // 0x180de8d07: mov rcx, rdi
    rcx = v7998;

    // 0x180de8d0a: sub rcx, rax
    rcx = t367;

    // 0x180de8d0d: imul rcx, r13
    rcx = t368;

    // 0x180de8d11: add rcx, rax
    rcx = t369;

    // 0x180de8d22: mov rcx, r12
    rcx = v7095;

    // 0x180de8d25: sub rcx, r15
    rcx = t370;

    // 0x180de8d28: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5926;

    // 0x180de8d2f: imul rsi, rcx
    rsi = t371;

    // 0x180de8d33: add r15, rsi
    r15 = t372;

    // 0x180de8d36: sub rcx, rsi
    rcx = t373;

    // 0x180de8d39: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6353;

    // 0x180de8d3d: sub rsi, r15
    rsi = t374;

    // 0x180de8d40: imul rsi, rbx
    rsi = v8100;

    // 0x180de8d44: add r15, rsi
    r15 = t375;

    // 0x180de8d47: sub rcx, rsi
    rcx = t376;

    // 0x180de8d4a: imul rcx, r9
    rcx = t377;

    // 0x180de8d4e: add rcx, r15
    rcx = t378;

    // 0x180de8d58: mov rcx, r8
    rcx = v7776;

    // 0x180de8d5b: sub rcx, rdx
    rcx = t379;

    // 0x180de8d68: add rax, rcx
    rax = t380;

    // 0x180de8d78: imul rax, r13
    rax = t381;

    // 0x180de8d7c: add rcx, rax
    rcx = t382;

    // 0x180de8d86: mov rax, qword ptr [rbp - 0x120]
    rax = v3505;

    // 0x180de8d94: add rax, qword ptr [rbp - 0xb8]
    rax = v8206;

    // 0x180de8d9b: imul rax, r13
    rax = t383;

    // 0x180de8d9f: add rax, qword ptr [rbp - 0x70]
    rax = t384;

    // 0x180de8daa: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5320;

    // 0x180de8db1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5772;

    // 0x180de8db8: sub rdx, rcx
    rdx = t385;

    // 0x180de8dc5: add rax, rdx
    rax = t386;

    // 0x180de8dc8: add rcx, qword ptr [rbp - 0xc0]
    rcx = t387;

    // 0x180de8dcf: mov rdx, rcx
    rdx = v8267;

    // 0x180de8ddc: add rcx, rdx
    rcx = t388;

    // 0x180de8ddf: mov r15, qword ptr [rbp - 0x28]
    r15 = v5752;

    // 0x180de8de7: add rcx, rax
    rcx = v8279;

    // 0x180de8e02: mov rsi, qword ptr [rbp - 8]
    rsi = v4437;

    // 0x180de8e06: imul r9, rsi
    r9 = t389;

    // 0x180de8e14: add rax, r9
    rax = t390;

    // 0x180de8e17: imul rax, qword ptr [rbp - 0x98]
    rax = v8330;

    // 0x180de8e1f: sub r9, rax
    r9 = t391;

    // 0x180de8e2c: add rcx, r9
    rcx = t392;

    // 0x180de8e2f: imul rcx, qword ptr [rbp - 0x30]
    rcx = t393;

    // 0x180de8e34: sub r9, rcx
    r9 = t394;

    // 0x180de8e41: add rdx, r9
    rdx = t395;

    // 0x180de8e44: imul rdx, rbx
    rdx = v8374;

    // 0x180de8e48: sub r9, rdx
    r9 = t396;

    // 0x180de8e55: add rdi, r9
    rdi = t397;

    // 0x180de8e58: imul rdi, r14
    rdi = t398;

    // 0x180de8e66: imul rsi, r8
    rsi = t399;

    // 0x180de8e6a: sub r9, rdi
    r9 = t400;

    // 0x180de8e6d: add r8, r9
    r8 = t401;

    // 0x180de8e75: sub r9, r8
    r9 = v8414;

    // 0x180de8e78: mov r11, r9
    r11 = v8434;

    // 0x180de8e85: add r9, r11
    r9 = t402;

    // 0x180de8e8c: add rsi, qword ptr [rbp - 0xa8]
    rsi = t403;

    // 0x180de8e93: add rsi, rax
    rsi = t404;

    // 0x180de8e96: add rsi, rcx
    rsi = t405;

    // 0x180de8e99: add rsi, rdx
    rsi = t406;

    // 0x180de8e9c: add rsi, rdi
    rsi = t407;

    // 0x180de8e9f: add rsi, r8
    rsi = v8490;

    // 0x180de8ea2: add rsi, r9
    rsi = v8498;

    // 0x180de8eaf: add rax, rsi
    rax = t408;

    // 0x180de8eb2: add rax, qword ptr [rbp - 0x38]
    rax = t409;

    // 0x180de8eb6: mov r12, r10
    r12 = v7384;

    // 0x180de8ec0: pop rbp
    rbp = v2057;

    // 0x1803a5910: mov rsp, r12
    rsp = v8532;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7399;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6598;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7631;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7836;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7909;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7944;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8036;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8020;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8132;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8185;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8226;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v8576;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8574;

    // 0x18000fb89: mov rdx, r8
    rdx = v8566;

    // 0x18000fb8c: imul rdx, rax
    rdx = t410;

    // 0x18000fb90: mov r10, rdx
    r10 = v8682;

    // 0x18000fb93: shr r10, 0x20
    r10 = t411;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8682;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t412;

    // 0x18000fb9e: shr r10, cl
    r10 = t413;

    // 0x18000fba1: xor r10, rdx
    r10 = t414;

    // 0x18000fba4: imul r10, rax
    r10 = t415;

    // 0x18000fba8: xor r10, r8
    r10 = t416;

    // 0x18000fbb5: imul rax, r10
    rax = t417;

    // 0x18000fbc3: xor rcx, rax
    rcx = t418;

    // 0x18000fbd0: imul rax, r10
    rax = t419;

    // 0x18000fbde: xor r8, rax
    r8 = t420;

    // 0x18000fbeb: imul rax, r10
    rax = t421;

    // 0x18000fbf9: xor rsi, rax
    rsi = t422;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8737;

    // 0x18000fc04: mov rax, r10
    rax = v8774;

    // 0x18000fc07: mul r9
    rax = t423;
    rdx = t424;

    // 0x18000fc0a: div r11
    rax = t425;
    rdx = t426;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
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
    *(uint8_t*)0x7fff001fee7f = t434;
    *(uint8_t*)0x7fff001fee7e = t435;
    *(uint8_t*)0x7fff001fee7d = t436;
    *(uint8_t*)0x7fff001fee7c = t437;
    *(uint8_t*)0x7fff001fee7b = t438;
    *(uint8_t*)0x7fff001fee7a = t439;
    *(uint8_t*)0x7fff001fee79 = t440;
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
    *(uint8_t*)0x7fff001fee27 = t441;
    *(uint8_t*)0x7fff001fee26 = t442;
    *(uint8_t*)0x7fff001fee25 = t443;
    *(uint8_t*)0x7fff001fee24 = t444;
    *(uint8_t*)0x7fff001fee23 = t445;
    *(uint8_t*)0x7fff001fee22 = t446;
    *(uint8_t*)0x7fff001fee21 = t447;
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
    *(uint8_t*)0x7fff001feebf = t448;
    *(uint8_t*)0x7fff001feebe = t449;
    *(uint8_t*)0x7fff001feebd = t450;
    *(uint8_t*)0x7fff001feebc = t451;
    *(uint8_t*)0x7fff001feebb = t452;
    *(uint8_t*)0x7fff001feeba = t453;
    *(uint8_t*)0x7fff001feeb9 = t454;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t455;
    *(uint8_t*)0x7fff001feec6 = t456;
    *(uint8_t*)0x7fff001feec5 = t457;
    *(uint8_t*)0x7fff001feec4 = t458;
    *(uint8_t*)0x7fff001feec3 = t459;
    *(uint8_t*)0x7fff001feec2 = t460;
    *(uint8_t*)0x7fff001feec1 = t461;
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
    *(uint8_t*)0x7fff001feee7 = t462;
    *(uint8_t*)0x7fff001feee6 = t463;
    *(uint8_t*)0x7fff001feee5 = t464;
    *(uint8_t*)0x7fff001feee4 = t465;
    *(uint8_t*)0x7fff001feee3 = t466;
    *(uint8_t*)0x7fff001feee2 = t467;
    *(uint8_t*)0x7fff001feee1 = t468;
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
    *(uint8_t*)0x7fff001feeff = t469;
    *(uint8_t*)0x7fff001feefe = t470;
    *(uint8_t*)0x7fff001feefd = t471;
    *(uint8_t*)0x7fff001feefc = t472;
    *(uint8_t*)0x7fff001feefb = t473;
    *(uint8_t*)0x7fff001feefa = t474;
    *(uint8_t*)0x7fff001feef9 = t475;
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
    *(uint8_t*)0x7fff001fef0f = t476;
    *(uint8_t*)0x7fff001fef0e = t477;
    *(uint8_t*)0x7fff001fef0d = t478;
    *(uint8_t*)0x7fff001fef0c = t479;
    *(uint8_t*)0x7fff001fef0b = t480;
    *(uint8_t*)0x7fff001fef0a = t481;
    *(uint8_t*)0x7fff001fef09 = t482;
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
    *(uint8_t*)0x7fff001fef37 = t483;
    *(uint8_t*)0x7fff001fef36 = t484;
    *(uint8_t*)0x7fff001fef35 = t485;
    *(uint8_t*)0x7fff001fef34 = t486;
    *(uint8_t*)0x7fff001fef33 = t487;
    *(uint8_t*)0x7fff001fef32 = t488;
    *(uint8_t*)0x7fff001fef31 = t489;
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
    *(uint8_t*)0x7fff001fef67 = t490;
    *(uint8_t*)0x7fff001fef66 = t491;
    *(uint8_t*)0x7fff001fef65 = t492;
    *(uint8_t*)0x7fff001fef64 = t493;
    *(uint8_t*)0x7fff001fef63 = t494;
    *(uint8_t*)0x7fff001fef62 = t495;
    *(uint8_t*)0x7fff001fef61 = t496;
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
    *(uint8_t*)0x7fff001fef7f = t497;
    *(uint8_t*)0x7fff001fef7e = t498;
    *(uint8_t*)0x7fff001fef7d = t499;
    *(uint8_t*)0x7fff001fef7c = t500;
    *(uint8_t*)0x7fff001fef7b = t501;
    *(uint8_t*)0x7fff001fef7a = t502;
    *(uint8_t*)0x7fff001fef79 = t503;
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
    *(uint8_t*)0x7fff001fefbf = t504;
    *(uint8_t*)0x7fff001fefbe = t505;
    *(uint8_t*)0x7fff001fefbd = t506;
    *(uint8_t*)0x7fff001fefbc = t507;
    *(uint8_t*)0x7fff001fefbb = t508;
    *(uint8_t*)0x7fff001fefba = t509;
    *(uint8_t*)0x7fff001fefb9 = t510;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1804049dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813433d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813433e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180de7ccd: push rbp
    *(uint8_t*)0x7fff001fee37 = t504;
    *(uint8_t*)0x7fff001fee36 = t505;
    *(uint8_t*)0x7fff001fee35 = t506;
    *(uint8_t*)0x7fff001fee34 = t507;
    *(uint8_t*)0x7fff001fee33 = t508;
    *(uint8_t*)0x7fff001fee32 = t509;
    *(uint8_t*)0x7fff001fee31 = t510;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180de7cdc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xbb;
    *(uint8_t*)0x7fff001fed76 = 0x34;
    *(uint8_t*)0x7fff001fed75 = 0x5;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xd8;
    *(uint8_t*)0x7fff001fed72 = 0x72;
    *(uint8_t*)0x7fff001fed71 = 0xbb;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180de7ce8: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t511;
    *(uint8_t*)0x7fff001fee16 = t512;
    *(uint8_t*)0x7fff001fee15 = t513;
    *(uint8_t*)0x7fff001fee14 = t514;
    *(uint8_t*)0x7fff001fee13 = t515;
    *(uint8_t*)0x7fff001fee12 = t516;
    *(uint8_t*)0x7fff001fee11 = t517;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x180de7cf1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t518;
    *(uint8_t*)0x7fff001fedce = t519;
    *(uint8_t*)0x7fff001fedcd = t520;
    *(uint8_t*)0x7fff001fedcc = t521;
    *(uint8_t*)0x7fff001fedcb = t522;
    *(uint8_t*)0x7fff001fedca = t523;
    *(uint8_t*)0x7fff001fedc9 = t524;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x180de7cfa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x180de7d2a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x80adf823c0f5aa70;

    // 0x180de7d55: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v2908;

    // 0x180de7d6e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t532;
    *(uint8_t*)0x7fff001fedde = t533;
    *(uint8_t*)0x7fff001feddd = t534;
    *(uint8_t*)0x7fff001feddc = t535;
    *(uint8_t*)0x7fff001feddb = t536;
    *(uint8_t*)0x7fff001fedda = t537;
    *(uint8_t*)0x7fff001fedd9 = t538;
    *(uint64_t*)0x7fff001fedd8 = v2941;

    // 0x180de7d7a: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t539;
    *(uint8_t*)0x7fff001fed0e = t540;
    *(uint8_t*)0x7fff001fed0d = t541;
    *(uint8_t*)0x7fff001fed0c = t542;
    *(uint8_t*)0x7fff001fed0b = t543;
    *(uint8_t*)0x7fff001fed0a = t544;
    *(uint8_t*)0x7fff001fed09 = t545;
    *(uint64_t*)0x7fff001fed08 = v2954;

    // 0x180de7d89: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t546;
    *(uint8_t*)0x7fff001fed06 = t547;
    *(uint8_t*)0x7fff001fed05 = t548;
    *(uint8_t*)0x7fff001fed04 = t549;
    *(uint8_t*)0x7fff001fed03 = t550;
    *(uint8_t*)0x7fff001fed02 = t551;
    *(uint8_t*)0x7fff001fed01 = t552;
    *(uint64_t*)0x7fff001fed00 = v2967;

    // 0x180de7d98: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t553;
    *(uint8_t*)0x7fff001fecfe = t554;
    *(uint8_t*)0x7fff001fecfd = t555;
    *(uint8_t*)0x7fff001fecfc = t556;
    *(uint8_t*)0x7fff001fecfb = t557;
    *(uint8_t*)0x7fff001fecfa = t558;
    *(uint8_t*)0x7fff001fecf9 = t559;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x180de7da7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t560;
    *(uint8_t*)0x7fff001fed86 = t561;
    *(uint8_t*)0x7fff001fed85 = t562;
    *(uint8_t*)0x7fff001fed84 = t563;
    *(uint8_t*)0x7fff001fed83 = t564;
    *(uint8_t*)0x7fff001fed82 = t565;
    *(uint8_t*)0x7fff001fed81 = t566;
    *(uint64_t*)0x7fff001fed80 = v2993;

    // 0x180de7dbe: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t567;
    *(uint8_t*)0x7fff001fed1e = t568;
    *(uint8_t*)0x7fff001fed1d = t569;
    *(uint8_t*)0x7fff001fed1c = t570;
    *(uint8_t*)0x7fff001fed1b = t571;
    *(uint8_t*)0x7fff001fed1a = t572;
    *(uint8_t*)0x7fff001fed19 = t573;
    *(uint64_t*)0x7fff001fed18 = v3008;

    // 0x180de7dcd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t574;
    *(uint8_t*)0x7fff001feda6 = t575;
    *(uint8_t*)0x7fff001feda5 = t576;
    *(uint8_t*)0x7fff001feda4 = t577;
    *(uint8_t*)0x7fff001feda3 = t578;
    *(uint8_t*)0x7fff001feda2 = t579;
    *(uint8_t*)0x7fff001feda1 = t580;
    *(uint64_t*)0x7fff001feda0 = v3021;

    // 0x180de7ddc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3034;

    // 0x180de7deb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t581;
    *(uint8_t*)0x7fff001fee2e = t582;
    *(uint8_t*)0x7fff001fee2d = t583;
    *(uint8_t*)0x7fff001fee2c = t584;
    *(uint8_t*)0x7fff001fee2b = t585;
    *(uint8_t*)0x7fff001fee2a = t586;
    *(uint8_t*)0x7fff001fee29 = t587;
    *(uint64_t*)0x7fff001fee28 = v3047;

    // 0x180de7df9: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fed6f = t539;
    *(uint8_t*)0x7fff001fed6e = t540;
    *(uint8_t*)0x7fff001fed6d = t541;
    *(uint8_t*)0x7fff001fed6c = t542;
    *(uint8_t*)0x7fff001fed6b = t543;
    *(uint8_t*)0x7fff001fed6a = t544;
    *(uint8_t*)0x7fff001fed69 = t545;
    *(uint64_t*)0x7fff001fed68 = v2954;

    // 0x180de7e31: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fed6f = t546;
    *(uint8_t*)0x7fff001fed6e = t547;
    *(uint8_t*)0x7fff001fed6d = t548;
    *(uint8_t*)0x7fff001fed6c = t549;
    *(uint8_t*)0x7fff001fed6b = t550;
    *(uint8_t*)0x7fff001fed6a = t551;
    *(uint8_t*)0x7fff001fed69 = t552;
    *(uint64_t*)0x7fff001fed68 = v2967;

    // 0x180de7e69: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fed6f = t574;
    *(uint8_t*)0x7fff001fed6e = t575;
    *(uint8_t*)0x7fff001fed6d = t576;
    *(uint8_t*)0x7fff001fed6c = t577;
    *(uint8_t*)0x7fff001fed6b = t578;
    *(uint8_t*)0x7fff001fed6a = t579;
    *(uint8_t*)0x7fff001fed69 = t580;
    *(uint64_t*)0x7fff001fed68 = v3021;

    // 0x180de7ea1: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fed68 = v3006;

    // 0x180de7ed9: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7fff001fed6f = t567;
    *(uint8_t*)0x7fff001fed6e = t568;
    *(uint8_t*)0x7fff001fed6d = t569;
    *(uint8_t*)0x7fff001fed6c = t570;
    *(uint8_t*)0x7fff001fed6b = t571;
    *(uint8_t*)0x7fff001fed6a = t572;
    *(uint8_t*)0x7fff001fed69 = t573;
    *(uint64_t*)0x7fff001fed68 = v3008;

    // 0x180de7f11: mov qword ptr [rdi + rsi], r14
    *(uint8_t*)0x7fff001fed6f = t511;
    *(uint8_t*)0x7fff001fed6e = t512;
    *(uint8_t*)0x7fff001fed6d = t513;
    *(uint8_t*)0x7fff001fed6c = t514;
    *(uint8_t*)0x7fff001fed6b = t515;
    *(uint8_t*)0x7fff001fed6a = t516;
    *(uint8_t*)0x7fff001fed69 = t517;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x180de7f6c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3475;

    // 0x180de7f8a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x98;
    *(uint8_t*)0x7fff001fed16 = 0xce;
    *(uint8_t*)0x7fff001fed15 = 0x67;
    *(uint8_t*)0x7fff001fed14 = 0x52;
    *(uint8_t*)0x7fff001fed13 = 0xc7;
    *(uint8_t*)0x7fff001fed12 = 0x45;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v3505;

    // 0x180de7f9e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x180de7fa8: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x67;
    *(uint8_t*)0x7fff001fedc6 = 0x32;
    *(uint8_t*)0x7fff001fedc5 = 0x18;
    *(uint8_t*)0x7fff001fedc4 = 0xac;
    *(uint8_t*)0x7fff001fedc3 = 0x38;
    *(uint8_t*)0x7fff001fedc2 = 0xda;
    *(uint8_t*)0x7fff001fedc1 = 0x45;
    *(uint64_t*)0x7fff001fedc0 = v3545;

    // 0x180de7fc6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3575;

    // 0x180de8005: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3647;

    // 0x180de8030: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3703;

    // 0x180de8040: cmp r15, rbx
    *(bytes<0>*)<sym> = 0xf303f6108b304ea0;

    // 0x180de8052: cmp r15, r14
    *(bytes<0>*)<sym> = 0x63e05c406888d288;

    // 0x180de8066: mov qword ptr [r14 + rdi], rcx
    *(uint8_t*)0x7fff001fed6f = t588;
    *(uint8_t*)0x7fff001fed6e = t589;
    *(uint8_t*)0x7fff001fed6d = t590;
    *(uint8_t*)0x7fff001fed6c = t591;
    *(uint8_t*)0x7fff001fed6b = t592;
    *(uint8_t*)0x7fff001fed6a = t593;
    *(uint8_t*)0x7fff001fed69 = t594;
    *(uint64_t*)0x7fff001fed68 = v3758;

    // 0x180de8074: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x63e05c406888d287;

    // 0x180de807c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3735;

    // 0x180de808d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3815;

    // 0x180de80bb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3875;

    // 0x180de80e6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3933;

    // 0x180de80fa: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xaa;
    *(uint8_t*)0x7fff001fedd6 = 0xd6;
    *(uint8_t*)0x7fff001fedd5 = 0xe3;
    *(uint8_t*)0x7fff001fedd4 = 0xdf;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0x99;
    *(uint8_t*)0x7fff001fedd1 = 0x5a;
    *(uint64_t*)0x7fff001fedd0 = v2846;

    // 0x180de8160: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t595;
    *(uint8_t*)0x7fff001fed3e = t596;
    *(uint8_t*)0x7fff001fed3d = t597;
    *(uint8_t*)0x7fff001fed3c = t598;
    *(uint8_t*)0x7fff001fed3b = t599;
    *(uint8_t*)0x7fff001fed3a = t600;
    *(uint8_t*)0x7fff001fed39 = t601;
    *(uint64_t*)0x7fff001fed38 = v4082;

    // 0x180de81aa: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x180de8230: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4333;

    // 0x180de827a: cmp r12, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x180de8285: and eax, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x180de8288: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t604;
    *(uint8_t*)0x7fff001fee2e = t605;
    *(uint8_t*)0x7fff001fee2d = t606;
    *(uint8_t*)0x7fff001fee2c = t607;
    *(uint8_t*)0x7fff001fee2b = t608;
    *(uint8_t*)0x7fff001fee2a = t609;
    *(uint8_t*)0x7fff001fee29 = t610;
    *(uint64_t*)0x7fff001fee28 = v4437;

    // 0x180de8346: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4652;

    // 0x180de83a2: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed6f = t611;
    *(uint8_t*)0x7fff001fed6e = t612;
    *(uint8_t*)0x7fff001fed6d = t613;
    *(uint8_t*)0x7fff001fed6c = t614;
    *(uint8_t*)0x7fff001fed6b = t615;
    *(uint8_t*)0x7fff001fed6a = t616;
    *(uint8_t*)0x7fff001fed69 = t617;
    *(uint64_t*)0x7fff001fed68 = v4737;

    // 0x180de83b2: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fed68 = v4754;

    // 0x180de83d0: cmp r13, rcx
    *(bytes<0>*)<sym> = t618;

    // 0x180de83db: movzx eax, al
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x180de83de: and ecx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x180de83e3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v4815;

    // 0x180de8532: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5213;

    // 0x180de856c: and r9d, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x180de8572: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t630;
    *(uint8_t*)0x7fff001fedbe = t631;
    *(uint8_t*)0x7fff001fedbd = t632;
    *(uint8_t*)0x7fff001fedbc = t633;
    *(uint8_t*)0x7fff001fedbb = t634;
    *(uint8_t*)0x7fff001fedba = t635;
    *(uint8_t*)0x7fff001fedb9 = t636;
    *(uint64_t*)0x7fff001fedb8 = v5289;

    // 0x180de8580: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t637;
    *(uint8_t*)0x7fff001fed2e = t638;
    *(uint8_t*)0x7fff001fed2d = t639;
    *(uint8_t*)0x7fff001fed2c = t640;
    *(uint8_t*)0x7fff001fed2b = t641;
    *(uint8_t*)0x7fff001fed2a = t642;
    *(uint8_t*)0x7fff001fed29 = t643;
    *(uint64_t*)0x7fff001fed28 = v5320;

    // 0x180de86a6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5660;

    // 0x180de86f2: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fed6f = 0x67;
    *(uint8_t*)0x7fff001fed6e = 0x32;
    *(uint8_t*)0x7fff001fed6d = 0x18;
    *(uint8_t*)0x7fff001fed6c = 0xac;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0xda;
    *(uint8_t*)0x7fff001fed69 = 0x45;
    *(uint64_t*)0x7fff001fed68 = v5737;

    // 0x180de870d: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t644;
    *(uint8_t*)0x7fff001fed36 = t645;
    *(uint8_t*)0x7fff001fed35 = t646;
    *(uint8_t*)0x7fff001fed34 = t647;
    *(uint8_t*)0x7fff001fed33 = t648;
    *(uint8_t*)0x7fff001fed32 = t649;
    *(uint8_t*)0x7fff001fed31 = t650;
    *(uint64_t*)0x7fff001fed30 = v5772;

    // 0x180de8747: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5752;

    // 0x180de8752: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t651;
    *(uint8_t*)0x7fff001fedfe = t652;
    *(uint8_t*)0x7fff001fedfd = t653;
    *(uint8_t*)0x7fff001fedfc = t654;
    *(uint8_t*)0x7fff001fedfb = t655;
    *(uint8_t*)0x7fff001fedfa = t656;
    *(uint8_t*)0x7fff001fedf9 = t657;
    *(uint64_t*)0x7fff001fedf8 = v5875;

    // 0x180de876b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t658;
    *(uint8_t*)0x7fff001fee16 = t659;
    *(uint8_t*)0x7fff001fee15 = t660;
    *(uint8_t*)0x7fff001fee14 = t661;
    *(uint8_t*)0x7fff001fee13 = t662;
    *(uint8_t*)0x7fff001fee12 = t663;
    *(uint8_t*)0x7fff001fee11 = t664;
    *(uint64_t*)0x7fff001fee10 = v5906;

    // 0x180de8776: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t665;
    *(uint8_t*)0x7fff001fed46 = t666;
    *(uint8_t*)0x7fff001fed45 = t667;
    *(uint8_t*)0x7fff001fed44 = t668;
    *(uint8_t*)0x7fff001fed43 = t669;
    *(uint8_t*)0x7fff001fed42 = t670;
    *(uint8_t*)0x7fff001fed41 = t671;
    *(uint64_t*)0x7fff001fed40 = v5926;

    // 0x180de8781: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t672;
    *(uint8_t*)0x7fff001fed56 = t673;
    *(uint8_t*)0x7fff001fed55 = t674;
    *(uint8_t*)0x7fff001fed54 = t675;
    *(uint8_t*)0x7fff001fed53 = t676;
    *(uint8_t*)0x7fff001fed52 = t677;
    *(uint8_t*)0x7fff001fed51 = t678;
    *(uint64_t*)0x7fff001fed50 = v5944;

    // 0x180de8797: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5975;

    // 0x180de87b1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t679;
    *(uint8_t*)0x7fff001fed5e = t680;
    *(uint8_t*)0x7fff001fed5d = t681;
    *(uint8_t*)0x7fff001fed5c = t682;
    *(uint8_t*)0x7fff001fed5b = t683;
    *(uint8_t*)0x7fff001fed5a = t684;
    *(uint8_t*)0x7fff001fed59 = t685;
    *(uint64_t*)0x7fff001fed58 = v6023;

    // 0x180de87c1: mov ecx, esi
    *(bytes<0>*)<sym> = t686;

    // 0x180de87c3: and ecx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x180de87c5: add ecx, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x180de87c7: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t689;

    // 0x180de87d0: and ebx, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x180de87d3: neg ecx
    *(bytes<0>*)<sym> = t691;

    // 0x180de87d5: add ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x180de87d7: add ecx, 0x9b157f0
    *(bytes<0>*)<sym> = t693;

    // 0x180de87dd: and ecx, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x180de87f1: and edx, 0x3113e16a
    *(bytes<0>*)<sym> = t695;

    // 0x180de87f9: cmp ebx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x180de8801: cmp ecx, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x180de8806: add edi, esi
    *(bytes<0>*)<sym> = t698;

    // 0x180de880e: lea r8d, [rdi + r10]
    *(bytes<0>*)<sym> = t699;

    // 0x180de8815: sub r8d, edx
    *(bytes<0>*)<sym> = t700;

    // 0x180de8818: sub r8d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x180de8825: and ebx, r12d
    *(bytes<0>*)<sym> = t702;

    // 0x180de8828: and r9d, r12d
    *(bytes<0>*)<sym> = t703;

    // 0x180de8836: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t704;

    // 0x180de8843: cmp ebx, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x180de884d: or edx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x180de884f: neg edx
    *(bytes<0>*)<sym> = t707;

    // 0x180de8851: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t708;

    // 0x180de885c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x180de8871: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6336;

    // 0x180de888a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6353;

    // 0x180de88a0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6370;

    // 0x180de88c8: movzx eax, dil
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x180de8938: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t712;
    *(uint8_t*)0x7fff001fedf6 = t713;
    *(uint8_t*)0x7fff001fedf5 = t714;
    *(uint8_t*)0x7fff001fedf4 = t715;
    *(uint8_t*)0x7fff001fedf3 = t634;
    *(uint8_t*)0x7fff001fedf2 = t635;
    *(uint8_t*)0x7fff001fedf1 = t636;
    *(uint64_t*)0x7fff001fedf0 = v6576;

    // 0x180de8983: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de8994: cmp r14d, 0x3ba68be2
    *(bytes<0>*)<sym> = 0xdcf24942;

    // 0x180de89a7: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de89dd: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de89fb: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de8a04: cmp edi, 0x11a3af20
    *(bytes<0>*)<sym> = 0xee5c50e1;

    // 0x180de8a11: cmp ebx, 0x22edebaa
    *(bytes<0>*)<sym> = 0xee5c50e1;

    // 0x180de8a21: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de8a36: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180de8a82: mov ebx, r12d
    *(bytes<0>*)<sym> = t716;

    // 0x180de8a85: and ebx, edi
    *(bytes<0>*)<sym> = t717;

    // 0x180de8a87: mov ecx, r12d
    *(bytes<0>*)<sym> = t716;

    // 0x180de8a8a: and ecx, 0x356f27
    *(bytes<0>*)<sym> = t718;

    // 0x180de8a90: add ecx, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x180de8a92: lea r9d, [r12 - 0x4a90d9]
    *(bytes<0>*)<sym> = t720;

    // 0x180de8a9a: and r9d, edi
    *(bytes<0>*)<sym> = t721;

    // 0x180de8a9d: neg ecx
    *(bytes<0>*)<sym> = t722;

    // 0x180de8a9f: lea edx, [r12 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x180de8aa3: add edx, 0xffb56f27
    *(bytes<0>*)<sym> = t724;

    // 0x180de8aa9: and edx, edi
    *(bytes<0>*)<sym> = t725;

    // 0x180de8ab2: mov esi, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x180de8ab4: and esi, edi
    *(bytes<0>*)<sym> = t727;

    // 0x180de8abd: and r8d, 0x1db62b
    *(bytes<0>*)<sym> = t728;

    // 0x180de8ac7: cmp edx, r9d
    *(bytes<0>*)<sym> = t729;

    // 0x180de8ace: cmp r9d, ebx
    *(bytes<0>*)<sym> = t730;

    // 0x180de8ad1: adc ecx, 0xedb15
    *(bytes<0>*)<sym> = t731;

    // 0x180de8ada: sub r9d, r8d
    *(bytes<0>*)<sym> = t732;

    // 0x180de8add: sub r9d, r10d
    *(bytes<0>*)<sym> = t733;

    // 0x180de8aea: and ebx, edi
    *(bytes<0>*)<sym> = t734;

    // 0x180de8aec: and ecx, edi
    *(bytes<0>*)<sym> = t735;

    // 0x180de8afc: and r9d, 0x1a5b2
    *(bytes<0>*)<sym> = t736;

    // 0x180de8b06: cmp ebx, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x180de8b0e: add r8d, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x180de8b14: and ebx, r10d
    *(bytes<0>*)<sym> = t739;

    // 0x180de8b17: or ebx, r11d
    *(bytes<0>*)<sym> = t740;

    // 0x180de8b1a: or ebx, r9d
    *(bytes<0>*)<sym> = t741;

    // 0x180de8b1d: cmp ecx, esi
    *(bytes<0>*)<sym> = t742;

    // 0x180de8b2a: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t743;
    *(uint8_t*)0x7fff001fee46 = t744;
    *(uint8_t*)0x7fff001fee45 = t745;
    *(uint8_t*)0x7fff001fee44 = t746;
    *(uint8_t*)0x7fff001fee43 = t747;
    *(uint8_t*)0x7fff001fee42 = t748;
    *(uint8_t*)0x7fff001fee41 = t749;
    *(uint64_t*)0x7fff001fee40 = v7386;

    // 0x180de8b34: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t750;
    *(uint8_t*)0x7fff001fee4e = t751;
    *(uint8_t*)0x7fff001fee4d = t752;
    *(uint8_t*)0x7fff001fee4c = t753;
    *(uint8_t*)0x7fff001fee4b = t754;
    *(uint8_t*)0x7fff001fee4a = t755;
    *(uint8_t*)0x7fff001fee49 = t756;
    *(uint64_t*)0x7fff001fee48 = v7399;

    // 0x180de8b38: mov qword ptr [r10 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t757;
    *(uint8_t*)0x7fff001fee7e = t758;
    *(uint8_t*)0x7fff001fee7d = t759;
    *(uint8_t*)0x7fff001fee7c = t760;
    *(uint8_t*)0x7fff001fee7b = t761;
    *(uint8_t*)0x7fff001fee7a = t762;
    *(uint8_t*)0x7fff001fee79 = t763;
    *(uint64_t*)0x7fff001fee78 = v6598;

    // 0x180de8b40: sub edi, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x180de8b4f: add edi, 0x52d9
    *(bytes<0>*)<sym> = t765;

    // 0x180de8bc5: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t766;
    *(uint8_t*)0x7fff001feebe = t767;
    *(uint8_t*)0x7fff001feebd = t768;
    *(uint8_t*)0x7fff001feebc = t769;
    *(uint8_t*)0x7fff001feebb = t770;
    *(uint8_t*)0x7fff001feeba = t771;
    *(uint8_t*)0x7fff001feeb9 = t772;
    *(uint64_t*)0x7fff001feeb8 = v7631;

    // 0x180de8c63: mov qword ptr [r10 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t773;
    *(uint8_t*)0x7fff001feec6 = t774;
    *(uint8_t*)0x7fff001feec5 = t775;
    *(uint8_t*)0x7fff001feec4 = t776;
    *(uint8_t*)0x7fff001feec3 = t777;
    *(uint8_t*)0x7fff001feec2 = t778;
    *(uint8_t*)0x7fff001feec1 = t779;
    *(uint64_t*)0x7fff001feec0 = v7836;

    // 0x180de8cb0: mov qword ptr [r10 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t780;
    *(uint8_t*)0x7fff001feee6 = t781;
    *(uint8_t*)0x7fff001feee5 = t782;
    *(uint8_t*)0x7fff001feee4 = t783;
    *(uint8_t*)0x7fff001feee3 = t784;
    *(uint8_t*)0x7fff001feee2 = t785;
    *(uint8_t*)0x7fff001feee1 = t786;
    *(uint64_t*)0x7fff001feee0 = v7909;

    // 0x180de8ccc: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t787;
    *(uint8_t*)0x7fff001feefe = t788;
    *(uint8_t*)0x7fff001feefd = t789;
    *(uint8_t*)0x7fff001feefc = t790;
    *(uint8_t*)0x7fff001feefb = t791;
    *(uint8_t*)0x7fff001feefa = t792;
    *(uint8_t*)0x7fff001feef9 = t793;
    *(uint64_t*)0x7fff001feef8 = v7944;

    // 0x180de8d14: mov qword ptr [r10 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t794;
    *(uint8_t*)0x7fff001fef0e = t795;
    *(uint8_t*)0x7fff001fef0d = t796;
    *(uint8_t*)0x7fff001fef0c = t797;
    *(uint8_t*)0x7fff001fef0b = t798;
    *(uint8_t*)0x7fff001fef0a = t799;
    *(uint8_t*)0x7fff001fef09 = t800;
    *(uint64_t*)0x7fff001fef08 = v8036;

    // 0x180de8d1b: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t801;
    *(uint8_t*)0x7fff001fef36 = t802;
    *(uint8_t*)0x7fff001fef35 = t803;
    *(uint8_t*)0x7fff001fef34 = t804;
    *(uint8_t*)0x7fff001fef33 = t805;
    *(uint8_t*)0x7fff001fef32 = t806;
    *(uint8_t*)0x7fff001fef31 = t807;
    *(uint64_t*)0x7fff001fef30 = v8020;

    // 0x180de8d51: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t808;
    *(uint8_t*)0x7fff001fef66 = t809;
    *(uint8_t*)0x7fff001fef65 = t810;
    *(uint8_t*)0x7fff001fef64 = t811;
    *(uint8_t*)0x7fff001fef63 = t812;
    *(uint8_t*)0x7fff001fef62 = t813;
    *(uint8_t*)0x7fff001fef61 = t814;
    *(uint64_t*)0x7fff001fef60 = v8132;

    // 0x180de8d7f: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t815;
    *(uint8_t*)0x7fff001fef7e = t816;
    *(uint8_t*)0x7fff001fef7d = t817;
    *(uint8_t*)0x7fff001fef7c = t818;
    *(uint8_t*)0x7fff001fef7b = t819;
    *(uint8_t*)0x7fff001fef7a = t820;
    *(uint8_t*)0x7fff001fef79 = t821;
    *(uint64_t*)0x7fff001fef78 = v8185;

    // 0x180de8da3: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t822;
    *(uint8_t*)0x7fff001fefb6 = t823;
    *(uint8_t*)0x7fff001fefb5 = t824;
    *(uint8_t*)0x7fff001fefb4 = t825;
    *(uint8_t*)0x7fff001fefb3 = t826;
    *(uint8_t*)0x7fff001fefb2 = t827;
    *(uint8_t*)0x7fff001fefb1 = t828;
    *(uint64_t*)0x7fff001fefb0 = v8226;

    // 0x180de8dea: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t829;
    *(uint8_t*)0x7fff001fefde = t830;
    *(uint8_t*)0x7fff001fefdd = t831;
    *(uint8_t*)0x7fff001fefdc = t832;
    *(uint8_t*)0x7fff001fefdb = t833;
    *(uint8_t*)0x7fff001fefda = t834;
    *(uint8_t*)0x7fff001fefd9 = t835;
    *(uint64_t*)0x7fff001fefd8 = v8293;

    // 0x1803a5913: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1803a5918;

    // 0x1803a5920: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1803a5925;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t836;
    *(uint8_t*)0x7fff001feff6 = t837;
    *(uint8_t*)0x7fff001feff5 = t838;
    *(uint8_t*)0x7fff001feff4 = t839;
    *(uint8_t*)0x7fff001feff3 = t840;
    *(uint8_t*)0x7fff001feff2 = t841;
    *(uint8_t*)0x7fff001feff1 = t842;
    *(uint64_t*)0x7fff001feff0 = v8602;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t843;
    *(uint8_t*)0x7fff001fefee = t844;
    *(uint8_t*)0x7fff001fefed = t845;
    *(uint8_t*)0x7fff001fefec = t846;
    *(uint8_t*)0x7fff001fefeb = t847;
    *(uint8_t*)0x7fff001fefea = t848;
    *(uint8_t*)0x7fff001fefe9 = t849;
    *(uint64_t*)0x7fff001fefe8 = v8560;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t850;
    *(uint8_t*)0x7fff001fefe6 = t851;
    *(uint8_t*)0x7fff001fefe5 = t852;
    *(uint8_t*)0x7fff001fefe4 = t853;
    *(uint8_t*)0x7fff001fefe3 = t854;
    *(uint8_t*)0x7fff001fefe2 = t855;
    *(uint8_t*)0x7fff001fefe1 = t856;
    *(uint64_t*)0x7fff001fefe0 = v8594;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t857;
```
