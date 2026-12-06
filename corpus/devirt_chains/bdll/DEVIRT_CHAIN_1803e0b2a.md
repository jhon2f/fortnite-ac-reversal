# Devirtualized pseudocode — chain bdll_1803e0b2a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0b2a` |
| seed | `0x6fa08dc6afada4bb` |
| insns_emulated | `4000` |
| expected_insns | `1599` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b2014` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1512 |
| raw mem_writes | 6454 |
| stmts after lifting | 3456 |
| constant-only writes before fold | 1504 |
| constant-only writes after fold  | 1504 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 748 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2016
```

## CSE common sub-expressions

```
    t1 = (v2902 - v2870)
    t2 = (v2917 - v2876)
    t3 = (v2933 + v2925)
    t4 = (v2876 + v2904)
    t5 = zext<?>(v3850)
    t6 = zext<?>(v3853)
    t7 = zext<?>(v3863)
    t8 = zext<?>(v3866)
    t9 = zext<?>(v3874)
   t10 = zext<?>(v3877)
   t11 = zext<?>(v3893)
   t12 = zext<?>(v3896)
   t13 = (v3840 * v3043)
   t14 = zext<?>(v3909)
   t15 = zext<?>(v3912)
   t16 = (v3920 >> 0x1a)
   t17 = zext<?>(v3929)
   t18 = zext<?>(v3932)
   t19 = (v3940 >> 0x1a)
   t20 = concat(0x0, (((~(v3958) & ~(v3962)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3966)
   t22 = zext<?>(v3975)
   t23 = (v3976 << 0x1a)
   t24 = (v3913 | v3980)
   t25 = zext<?>(v3994)
   t26 = (v3861 >> 0x34)
   t27 = (v3905 >> 0x34)
   t28 = zext<?>(v4027)
   t29 = concat(0x0, (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v4065 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4069)
   t32 = zext<?>(v4077)
   t33 = zext<?>(v4085)
   t34 = (v4086 << 0x34)
   t35 = (v3987 & v4101)
   t36 = (v4103 | v4094)
   t37 = (v4119 ^ v4117)
   t38 = (v4121 * v4117)
   t39 = (v4132 >> 0x3c)
   t40 = (v4141 >> 0x20)
   t41 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t42 = (v4170 ^ v4157)
   t43 = (v4172 * v4157)
   t44 = (v4183 >> 0x3c)
   t45 = (v4192 >> 0x20)
   t46 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t47 = (v4150 ^ v4128)
   t48 = (v4208 * v4117)
   t49 = (v4201 ^ v4179)
   t50 = (v4219 * v4157)
   t51 = (v4215 ^ v4226)
   t52 = (v4237 ^ v4230)
   t53 = concat(0x3ffff, ((v4244 == 1) ? 0x1 : 0x0))
   t54 = (v4265 ^ v4263)
   t55 = (v4267 * v4263)
   t56 = (v4278 >> 0x3c)
   t57 = (v4287 >> 0x20)
   t58 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t59 = (v4296 ^ v4274)
   t60 = (v4303 * v4263)
   t61 = (v4310 ^ v4226)
   t62 = (v4321 ^ v4314)
   t63 = concat(0x0, ((v4335 == 1) ? 0x1 : 0x0))
   t64 = (v4110 ^ v4361)
   t65 = (v4363 * v4361)
   t66 = (v4374 >> 0x3c)
   t67 = (v4383 >> 0x20)
   t68 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t69 = (v4392 ^ v4370)
   t70 = (v4399 * v4361)
   t71 = (v4406 ^ v4226)
   t72 = zext<?>(v4417)
   t73 = concat(extract<63:8>(v4418), (((v4335 == 1) ? 0x1 : 0x0) & ((v4244 == 1) ? 0x1 : 0x0)))
   t74 = (v4427 ^ v4410)
   t75 = concat(0x0, ((v4441 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4457)
   t77 = zext<?>(v4460)
   t78 = (v4481 >> 0x1a)
   t79 = zext<?>(v4490)
   t80 = zext<?>(v4495)
   t81 = zext<?>(v4507)
   t82 = zext<?>(v4521)
   t83 = concat(0x0, (((~(v4540) & ~(v4544)) == 1) ? 0x1 : 0x0))
   t84 = concat(0x0, ((v4560 == 0) ? 0x1 : 0x0))
   t85 = zext<?>(v4564)
   t86 = zext<?>(v4573)
   t87 = zext<?>(v4576)
   t88 = zext<?>(v4585)
   t89 = zext<?>(v4594)
   t90 = zext<?>(v4616)
   t91 = (v4624 << 0x1a)
   t92 = (v4633 >> 0x34)
   t93 = concat(0x0, (((~(v4651) & ~(v4655)) == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, ((v4671 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4675)
   t96 = zext<?>(v4683)
   t97 = concat(0x0, ((v4710 == 0) ? 0x1 : 0x0))
   t98 = concat(0x0, ((v4710 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4716)
  t100 = zext<?>(v4724)
  t101 = zext<?>(v4732)
  t102 = zext<?>(v4741)
  t103 = zext<?>(v4750)
  t104 = (v4522 + v4626)
  t105 = (v4751 << 0x34)
  t106 = (v4759 & v4768)
  t107 = (v4770 | v4761)
  t108 = (v4784 & v4777)
  t109 = (v4777 >> 0x27)
  t110 = (v4802 * v4800)
  t111 = extract<127:64>((zext<?>(v4802) * 0x71c71c8000000000))
  t112 = (v4793 * 0x71c)
  t113 = (v4811 + v4805)
  t114 = (v4823 << 0xe)
  t115 = (v4825 - v4786)
  t116 = (v4842 * v4840)
  t117 = extract<127:64>((zext<?>(v4842) * 0x8e38e38e38e38e39))
  t118 = (v4845 + v4832)
  t119 = (v4844 + v4809)
  t120 = ((v4849 + v4815) + zext<?>(v4859))
  t121 = (v4875 ^ v4873)
  t122 = (v4877 * v4873)
  t123 = (v4888 >> 0x3c)
  t124 = (v4897 >> 0x20)
  t125 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
  t126 = (v4906 ^ v4884)
  t127 = (v4913 * v4873)
  t128 = (v4926 ^ v4924)
  t129 = (v4928 * v4924)
  t130 = (v4939 >> 0x3c)
  t131 = (v4948 >> 0x20)
  t132 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t133 = (v4957 ^ v4935)
  t134 = (v4964 * v4924)
  t135 = (v4971 ^ v4920)
  t136 = (v4984 ^ v4982)
  t137 = (v4986 * v4982)
  t138 = (v4997 >> 0x3c)
  t139 = (v5006 >> 0x20)
  t140 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
  t141 = (v5022 ^ v4975)
  t142 = (v5015 ^ v4993)
  t143 = (v5031 * v4982)
  t144 = (v5038 ^ v4920)
  t145 = (v5049 ^ v5042)
  t146 = (v5051 | v5024)
  t147 = (v5067 ^ v5065)
  t148 = (v5069 * v5065)
  t149 = (v5080 >> 0x3c)
  t150 = (v5089 >> 0x20)
  t151 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
  t152 = (v5098 ^ v5076)
  t153 = (v5105 * v5065)
  t154 = (v5112 ^ v4920)
  t155 = (v5123 ^ v5116)
  t156 = (v5125 | v5058)
  t157 = concat(extract<63:8>(v5132), ((v5137 == 0) ? 0x1 : 0x0))
  t158 = (v5141 >> 0x34)
  t159 = (v5150 >> 0x1a)
  t160 = zext<?>(v5159)
  t161 = zext<?>(v5162)
  t162 = concat(0x0, ((v5183 == 0) ? 0x1 : 0x0))
  t163 = zext<?>(v5187)
  t164 = zext<?>(v5198)
  t165 = concat(0x0, ((v5226 == 0) ? 0x1 : 0x0))
  t166 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v5232)
  t168 = zext<?>(v5240)
  t169 = zext<?>(v5250)
  t170 = zext<?>(v5259)
  t171 = concat(0x0, ((v5278 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5286)
  t173 = zext<?>(v5289)
  t174 = concat(0x0, ((v5310 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5314)
  t176 = zext<?>(v5322)
  t177 = zext<?>(v5331)
  t178 = (v4857 >> 0x3f)
  t179 = zext<?>(v5347)
  t180 = zext<?>(v5350)
  t181 = zext<?>(v5358)
  t182 = concat(extract<63:8>(v5366), (extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)))
  t183 = concat(extract<63:8>(v5366), ((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)))
  t184 = zext<?>(v5386)
  t185 = zext<?>(v5394)
  t186 = (v5395 - v5406)
  t187 = (v5421 + v5413)
  t188 = concat(0x0, (((v4441 == 1) ? 0x1 : 0x0) & ((v4244 == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v5439)
  t190 = zext<?>(v5444)
  t191 = concat(extract<63:8>(v5366), (((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)) ^ 0x1))
  t192 = concat(extract<63:8>(v5366), ((((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)) ^ 0x1) & ((v5137 == 0) ? 0x1 : 0x0)))
  t193 = concat(extract<63:8>(v5348), (extract<7:0>((v5340 + (v4865 * 0x2))) & ((((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)) ^ 0x1) & ((v5137 == 0) ? 0x1 : 0x0))))
  t194 = concat(extract<63:8>(v5348), ((extract<7:0>((v5340 + (v4865 * 0x2))) & ((((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)) ^ 0x1) & ((v5137 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)) ^ 0x1) & ((v5137 == 0) ? 0x1 : 0x0))))
  t195 = zext<?>(v5481)
  t196 = (v5445 | v5482)
  t197 = (v5484 * v5423)
  t198 = (v5504 + v5406)
  t199 = (v5527 + v5508)
  t200 = (v5539 ^ v5537)
  t201 = (v5543 * v5537)
  t202 = (v5554 >> 0x3c)
  t203 = (v5563 >> 0x20)
  t204 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
  t205 = (v5581 ^ v5579)
  t206 = (v5583 * v5579)
  t207 = (v5594 >> 0x3c)
  t208 = (v5603 >> 0x20)
  t209 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
  t210 = (v5572 ^ v5550)
  t211 = (v5619 * v5537)
  t212 = (v5612 ^ v5590)
  t213 = (v5630 * v5579)
  t214 = zext<?>(v5641)
  t215 = zext<?>(v5651)
  t216 = (v5637 ^ v5626)
  t217 = concat(0x0, ((v5678 == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v5590), ((v5678 == 0) ? 0x1 : 0x0))
  t219 = (v5708 ^ v5695)
  t220 = (v5710 * v5695)
  t221 = (v5721 >> 0x3c)
  t222 = (v5730 >> 0x20)
  t223 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t224 = (v5739 ^ v5717)
  t225 = (v5746 * v5695)
  t226 = (v5753 ^ v5626)
  t227 = (v5764 ^ v5757)
  t228 = concat(extract<63:8>(v5656), ((v5771 == 0) ? 0x1 : 0x0))
  t229 = (v5792 ^ v5790)
  t230 = (v5794 * v5790)
  t231 = (v5805 >> 0x3c)
  t232 = (v5814 >> 0x20)
  t233 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
  t234 = (v5823 ^ v5801)
  t235 = (v5830 * v5790)
  t236 = (v5837 ^ v5626)
  t237 = zext<?>(v5848)
  t238 = concat(extract<63:8>(v5849), (((v5771 == 0) ? 0x1 : 0x0) | ((v5678 == 0) ? 0x1 : 0x0)))
  t239 = (v5858 ^ v5841)
  t240 = concat(0x51add72e245523, ((v5865 == 0) ? 0x1 : 0x0))
  t241 = zext<?>(v5886)
  t242 = zext<?>(v5894)
  t243 = concat(extract<63:8>(v5849), ((((v5771 == 0) ? 0x1 : 0x0) | ((v5678 == 0) ? 0x1 : 0x0)) | ((v5865 == 0) ? 0x1 : 0x0)))
  t244 = zext<?>(v5910)
  t245 = zext<?>(v5921)
  t246 = zext<?>(v5929)
  t247 = zext<?>(v5945)
  t248 = concat(0x0, ((v5951 == 0) ? 0x1 : 0x0))
  t249 = zext<?>(v5957)
  t250 = zext<?>(v5976)
  t251 = zext<?>(v5985)
  t252 = zext<?>(v6008)
  t253 = concat(0x0, ((v6015 == 0) ? 0x1 : 0x0))
  t254 = concat(0x0, ((v6015 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v6021)
  t256 = zext<?>(v6029)
  t257 = zext<?>(v6045)
  t258 = concat(extract<63:16>(v6030), (extract<15:0>(v6029) - zext<?>(v6039)))
  t259 = zext<?>(v6056)
  t260 = zext<?>(v6067)
  t261 = zext<?>(v6075)
  t262 = concat(extract<63:8>(v6090), (extract<7:0>(v6075) ^ 0x1))
  t263 = zext<?>(v6100)
  t264 = zext<?>(v6104)
  t265 = zext<?>(v6114)
  t266 = zext<?>(v6122)
  t267 = zext<?>(v6127)
  t268 = zext<?>(v6130)
  t269 = zext<?>(v6156)
  t270 = zext<?>(v6164)
  t271 = zext<?>(v6186)
  t272 = zext<?>(v6195)
  t273 = zext<?>(v6214)
  t274 = zext<?>(v6222)
  t275 = zext<?>(v6225)
  t276 = zext<?>(v6233)
  t277 = zext<?>(v6249)
  t278 = concat(0x0, ((v6255 == 0) ? 0x1 : 0x0))
  t279 = zext<?>(v6259)
  t280 = concat(0x0, (((~(v6276) & ~(v6280)) == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, (extract<15:0>(v6257) + zext<?>(v6286)))
  t282 = concat(0x0, (extract<15:0>(v6282) + zext<?>(v6302)))
  t283 = zext<?>(v6316)
  t284 = zext<?>(v6325)
  t285 = zext<?>(v6333)
  t286 = (v6413 * v2870)
  t287 = (v6421 ^ v6419)
  t288 = (v6423 * v6419)
  t289 = (v6434 >> 0x3c)
  t290 = (v6443 >> 0x20)
  t291 = (v6445 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
  t292 = (v6452 ^ v6430)
  t293 = (v6468 ^ v6466)
  t294 = (v6470 * v6466)
  t295 = (v6481 >> 0x3c)
  t296 = (v6490 >> 0x20)
  t297 = (v6492 >> (zext<64>(extract<7:0>(v6483)) & 0x3f))
  t298 = (v6459 * v6419)
  t299 = (v6499 ^ v6477)
  t300 = (v6510 * v6466)
  t301 = (v6517 ^ v6506)
  t302 = (v6530 ^ v6528)
  t303 = (v6532 * v6528)
  t304 = (v6543 >> 0x3c)
  t305 = (v6552 >> 0x20)
  t306 = (v6554 >> (zext<64>(extract<7:0>(v6545)) & 0x3f))
  t307 = (v6568 ^ v6521)
  t308 = (v6561 ^ v6539)
  t309 = (v6577 * v6528)
  t310 = (v6584 ^ v6506)
  t311 = (v6595 ^ v6588)
  t312 = (v6597 | v6570)
  t313 = (v6415 ^ v6611)
  t314 = (v6613 * v6611)
  t315 = (v6624 >> 0x3c)
  t316 = (v6633 >> 0x20)
  t317 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t318 = (v6642 ^ v6620)
  t319 = (v6649 * v6611)
  t320 = (v6656 ^ v6506)
  t321 = (v6667 ^ v6660)
  t322 = (v6669 | v6604)
  t323 = concat(0x0, ((v6681 == 0) ? 0x1 : 0x0))
  t324 = (v6745 * v2857)
  t325 = (v6751 >> 0x18)
  t326 = zext<?>(v6760)
  t327 = zext<?>(v6769)
  t328 = concat(0x0, ((v6786 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v6794)
  t330 = zext<?>(v6806)
  t331 = concat(0x0, ((v6812 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v6816)
  t333 = zext<?>(v6824)
  t334 = zext<?>(v6851)
  t335 = concat(0x0, (((~(v6868) & ~(v6872)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v6876)
  t337 = zext<?>(v6879)
  t338 = zext<?>(v6889)
  t339 = zext<?>(v6898)
  t340 = concat(extract<63:8>(v6770), (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v6916)
  t342 = concat(extract<63:8>(v6917), ((((~(v6868) & ~(v6872)) == 1) ? 0x1 : 0x0) | (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0)))
  t343 = zext<?>(v6930)
  t344 = zext<?>(v6946)
  t345 = concat(0x0, ((v6952 == 0) ? 0x1 : 0x0))
  t346 = zext<?>(v6956)
  t347 = zext<?>(v6965)
  t348 = zext<?>(v6988)
  t349 = concat(0x0, ((v6994 == 0) ? 0x1 : 0x0))
  t350 = concat(0x0, ((v6994 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v7000)
  t352 = zext<?>(v7008)
  t353 = zext<?>(v7016)
  t354 = zext<?>(v7026)
  t355 = zext<?>(v7035)
  t356 = concat(0x0, (((~(v7047) & ~(v7051)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v7055)
  t358 = concat(0x0, (((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v7091)
  t360 = zext<?>(v7100)
  t361 = zext<?>(v7103)
  t362 = zext<?>(v7112)
  t363 = zext<?>(v7121)
  t364 = zext<?>(v7132)
  t365 = concat(0x0, (((~(v7149) & ~(v7153)) == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v7157)
  t367 = zext<?>(v7177)
  t368 = zext<?>(v7185)
  t369 = concat(0x0, ((v7200 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v7204)
  t371 = zext<?>(v7212)
  t372 = concat(0x0, (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0))
  t373 = concat(0x0, ((((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0) | (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0)))
  t374 = zext<?>(v7238)
  t375 = zext<?>(v7242)
  t376 = zext<?>(v7245)
  t377 = zext<?>(v7265)
  t378 = zext<?>(v7268)
  t379 = zext<?>(v7277)
  t380 = (v7288 >> 0x30)
  t381 = zext<?>(v7297)
  t382 = (v7122 << 0x18)
  t383 = (v7036 | v7319)
  t384 = (v7333 & v7326)
  t385 = (v7278 << 0x30)
  t386 = (v7335 | v7344)
  t387 = zext<?>(v7360)
  t388 = zext<?>(v7368)
  t389 = (v7376 >> 0x3f)
  t390 = zext<?>(v7385)
  t391 = zext<?>(v7393)
  t392 = concat(extract<63:8>(v7378), (extract<7:0>(v7378) ^ extract<7:0>(v7393)))
  t393 = concat(extract<63:8>(v7408), (extract<7:0>(v7393) ^ extract<7:0>(v7368)))
  t394 = concat(extract<63:8>(v7408), ((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))))
  t395 = (v7426 ^ v7424)
  t396 = (v7428 * v7424)
  t397 = (v7439 >> 0x3c)
  t398 = (v7448 >> 0x20)
  t399 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
  t400 = concat(extract<63:8>(v7408), (((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368)))
  t401 = (v7457 ^ v7435)
  t402 = (v7471 * v7424)
  t403 = (v7484 ^ v7482)
  t404 = (v7486 * v7482)
  t405 = (v7497 >> 0x3c)
  t406 = (v7506 >> 0x20)
  t407 = (v7508 >> (zext<64>(extract<7:0>(v7499)) & 0x3f))
  t408 = (v7515 ^ v7493)
  t409 = (v7522 * v7482)
  t410 = (v7478 ^ v7529)
  t411 = (v7540 ^ v7533)
  t412 = (v7551 ^ v7549)
  t413 = (v7553 * v7549)
  t414 = (v7564 >> 0x3c)
  t415 = (v7573 >> 0x20)
  t416 = (v7575 >> (zext<64>(extract<7:0>(v7566)) & 0x3f))
  t417 = (v7582 ^ v7560)
  t418 = (v7589 * v7549)
  t419 = (v7596 ^ v7529)
  t420 = (v7607 ^ v7600)
  t421 = (v7351 ^ v7616)
  t422 = (v7618 * v7616)
  t423 = (v7629 >> 0x3c)
  t424 = (v7638 >> 0x20)
  t425 = (v7640 >> (zext<64>(extract<7:0>(v7631)) & 0x3f))
  t426 = (v7609 | v7542)
  t427 = (v7647 ^ v7625)
  t428 = (v7661 * v7616)
  t429 = (v7668 ^ v7529)
  t430 = (v7679 ^ v7672)
  t431 = (v7681 | v7654)
  t432 = concat(extract<63:8>(v7408), ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368))))
  t433 = concat(extract<63:8>(v7688), ((v7693 == 0) ? 0x1 : 0x0))
  t434 = concat(extract<63:8>(v7688), (((v7693 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368)))))
  t435 = concat(extract<63:8>(v7394), (extract<7:0>(v7393) ^ (((v7693 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368))))))
  t436 = concat(extract<63:8>(v7394), ((extract<7:0>(v7393) ^ (((v7693 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368))))) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))))
  t437 = concat(extract<63:8>(v7394), (((extract<7:0>(v7393) ^ (((v7693 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368))))) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ (((v7693 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368))))))
  t438 = zext<?>(v7728)
  t439 = concat(extract<63:8>(v7408), 0x0)
  t440 = (v7801 ^ v7797)
  t441 = (v7803 * v7797)
  t442 = (v7814 >> 0x3c)
  t443 = (v7823 >> 0x20)
  t444 = (v7825 >> (zext<64>(extract<7:0>(v7816)) & 0x3f))
  t445 = (v7832 ^ v7810)
  t446 = (v7849 * v7797)
  t447 = (v7862 ^ v7860)
  t448 = (v7864 * v7860)
  t449 = (v7875 >> 0x3c)
  t450 = (v7884 >> 0x20)
  t451 = (v7886 >> (zext<64>(extract<7:0>(v7877)) & 0x3f))
  t452 = (v7893 ^ v7871)
  t453 = (v7900 * v7860)
  t454 = (v7907 ^ v7856)
  t455 = (v7920 ^ v7918)
  t456 = (v7924 * v7918)
  t457 = (v7935 >> 0x3c)
  t458 = (v7944 >> 0x20)
  t459 = (v7946 >> (zext<64>(extract<7:0>(v7937)) & 0x3f))
  t460 = (v7960 ^ v7911)
  t461 = (v7953 ^ v7931)
  t462 = (v7969 * v7918)
  t463 = (v7976 ^ v7856)
  t464 = (v7987 ^ v7980)
  t465 = (v7989 | v7962)
  t466 = concat(extract<63:8>(v8011), ((v8016 == 1) ? 0x1 : 0x0))
  t467 = (v8024 ^ v8020)
  t468 = (v8026 * v8020)
  t469 = (v8037 >> 0x3c)
  t470 = (v8046 >> 0x20)
  t471 = (v8048 >> (zext<64>(extract<7:0>(v8039)) & 0x3f))
  t472 = (v8055 ^ v8033)
  t473 = (v8062 * v8020)
  t474 = concat(extract<63:8>(v8011), 0x0)
  t475 = (v8069 ^ v7856)
  t476 = concat(0x0, ((v8102 == 1) ? 0x1 : 0x0))
  t477 = (v8117 ^ v8115)
  t478 = (v8119 * v8115)
  t479 = (v8130 >> 0x3c)
  t480 = (v8139 >> 0x20)
  t481 = (v8141 >> (zext<64>(extract<7:0>(v8132)) & 0x3f))
  t482 = (v8148 ^ v8126)
  t483 = (v8155 * v8115)
  t484 = (v8162 ^ v7856)
  t485 = (v8219 + v8211)
  t486 = zext<?>(v8310)
  t487 = zext<?>(v8320)
  t488 = concat(0x0, (((~(v8339) & ~(v8343)) == 1) ? 0x1 : 0x0))
  t489 = concat(0x0, (((~(v8358) & ~(v8362)) == 1) ? 0x1 : 0x0))
  t490 = zext<?>(v8366)
  t491 = zext<?>(v8369)
  t492 = (v8378 << 0x1a)
  t493 = (v8321 | v8380)
  t494 = (v8394 | v4330)
  t495 = (v8396 | v4239)
  t496 = concat(0x0, ((v8415 == 0) ? 0x1 : 0x0))
  t497 = concat(extract<63:8>(v8419), ~(v5480))
  t498 = zext<?>(v8424)
  t499 = zext<?>(v8427)
  t500 = (v8442 | v5766)
  t501 = concat(0x0, ((v8449 == 1) ? 0x1 : 0x0))
  t502 = zext<?>(v8453)
  t503 = zext<?>(v8456)
  t504 = zext<?>(v8464)
  t505 = zext<?>(v8472)
  t506 = zext<?>(v8482)
  t507 = zext<?>(v8487)
  t508 = concat(0x0, ((v8507 == 1) ? 0x1 : 0x0))
  t509 = zext<?>(v8515)
  t510 = zext<?>(v8524)
  t511 = zext<?>(v8532)
  t512 = concat(0x0, (((~(v8550) & ~(v8554)) == 1) ? 0x1 : 0x0))
  t513 = zext<?>(v8565)
  t514 = zext<?>(v8568)
  t515 = concat(0x0, ((v8575 == 1) ? 0x1 : 0x0))
  t516 = zext<?>(v8579)
  t517 = zext<?>(v8587)
  t518 = concat(extract<63:16>(v8588), (extract<15:0>(v8587) - zext<?>(v8597)))
  t519 = (v8611 & v8613)
  t520 = zext<?>(v8622)
  t521 = (v8623 << 0x34)
  t522 = (v8615 | v8631)
  t523 = (v8645 * v8638)
  t524 = (v8647 - v8651)
  t525 = (v8638 - v8651)
  t526 = (v8827 + v8166)
  t527 = (v8892 + v8884)
  t528 = (v8985 * v8987)
  t529 = (v8989 - v8993)
  t530 = (v9027 * v5508)
  t531 = (v9041 + v9033)
  t532 = (v9051 << 0x18)
  t533 = (v9060 | v9053)
  t534 = zext<?>(v9071)
  t535 = (v9080 & v9062)
  t536 = (v9072 << 0x30)
  t537 = (v9082 | v9089)
  t538 = (v9103 * v9096)
  t539 = (v9120 * v9096)
  t540 = (v9370 - v9017)
  t541 = (v9414 * v8987)
  t542 = (v9416 - v9017)
  t543 = (v9989 - v9982)
  t544 = (v9999 + v9991)
  t545 = concat(extract<63:8>(v9991), ((v5865 == 0) ? 0x1 : 0x0))
  t546 = concat(extract<63:8>(v9991), (((v5865 == 0) ? 0x1 : 0x0) | ((v5771 == 0) ? 0x1 : 0x0)))
  t547 = concat(extract<63:8>(v9991), ((((v5865 == 0) ? 0x1 : 0x0) | ((v5771 == 0) ? 0x1 : 0x0)) | ((v5678 == 0) ? 0x1 : 0x0)))
  t548 = zext<?>(v10026)
  t549 = zext<?>(v10029)
  t550 = (v10030 * v10001)
  t551 = (v10037 + v9982)
  t552 = (v10043 * v10041)
  t553 = (v10045 - v10049)
  t554 = (v10059 + v10051)
  t555 = (v10069 - v10071)
  t556 = (v9533 - v10071)
  t557 = (v9982 - v10049)
  t558 = (v10150 + v10037)
  t559 = (v10174 + v10166)
  t560 = (v10211 * v10148)
  t561 = (v10256 - v10254)
  t562 = (v10281 * v10254)
  t563 = (v10383 - v10385)
  t564 = (v10452 - v10454)
  t565 = (v10617 - v10619)
  t566 = (v10609 - v10707)
  t567 = (v10851 & 0xffffffffffffff00)
  t568 = (v10849 - v10860)
  t569 = (v11472 * v11470)
  t570 = (v11478 >> 0x20)
  t571 = (v11487 >> 0x3c)
  t572 = (v11480 >> (zext<64>(extract<7:0>(v11489)) & 0x3f))
  t573 = (v11496 ^ v11474)
  t574 = (v11505 * v11470)
  t575 = (v11512 ^ v11468)
  t576 = (v11523 * v11516)
  t577 = -(v11525)
  t578 = (v11541 * v11516)
  t579 = -(v11543)
  t580 = (v11559 * v11516)
  t581 = -(v11561)
  t582 = (v11577 * v11516)
  t583 = (v11583 ^ v11468)
  t584 = (v11585 ^ v11579)
  t585 = (v11599 * v11516)
  t586 = (v11605 - v11601)
  t587 = extract<63:56>(v2059)
  t588 = extract<55:48>(v2059)
  t589 = extract<47:40>(v2059)
  t590 = extract<39:32>(v2059)
  t591 = extract<31:24>(v2059)
  t592 = extract<23:16>(v2059)
  t593 = extract<15:8>(v2059)
  t594 = extract<63:56>(v2050)
  t595 = extract<55:48>(v2050)
  t596 = extract<47:40>(v2050)
  t597 = extract<39:32>(v2050)
  t598 = extract<31:24>(v2050)
  t599 = extract<23:16>(v2050)
  t600 = extract<15:8>(v2050)
  t601 = extract<63:56>(v2056)
  t602 = extract<55:48>(v2056)
  t603 = extract<47:40>(v2056)
  t604 = extract<39:32>(v2056)
  t605 = extract<31:24>(v2056)
  t606 = extract<23:16>(v2056)
  t607 = extract<15:8>(v2056)
  t608 = extract<63:56>(v2048)
  t609 = extract<55:48>(v2048)
  t610 = extract<47:40>(v2048)
  t611 = extract<39:32>(v2048)
  t612 = extract<31:24>(v2048)
  t613 = extract<23:16>(v2048)
  t614 = extract<15:8>(v2048)
  t615 = extract<63:56>(v2049)
  t616 = extract<55:48>(v2049)
  t617 = extract<47:40>(v2049)
  t618 = extract<39:32>(v2049)
  t619 = extract<31:24>(v2049)
  t620 = extract<23:16>(v2049)
  t621 = extract<15:8>(v2049)
  t622 = extract<63:56>(v2055)
  t623 = extract<55:48>(v2055)
  t624 = extract<47:40>(v2055)
  t625 = extract<39:32>(v2055)
  t626 = extract<31:24>(v2055)
  t627 = extract<23:16>(v2055)
  t628 = extract<15:8>(v2055)
  t629 = extract<63:56>(v2054)
  t630 = extract<55:48>(v2054)
  t631 = extract<47:40>(v2054)
  t632 = extract<39:32>(v2054)
  t633 = extract<31:24>(v2054)
  t634 = extract<23:16>(v2054)
  t635 = extract<15:8>(v2054)
  t636 = extract<63:56>(v2051)
  t637 = extract<55:48>(v2051)
  t638 = extract<47:40>(v2051)
  t639 = extract<39:32>(v2051)
  t640 = extract<31:24>(v2051)
  t641 = extract<23:16>(v2051)
  t642 = extract<15:8>(v2051)
  t643 = extract<63:56>(v2247)
  t644 = extract<55:48>(v2247)
  t645 = extract<47:40>(v2247)
  t646 = extract<39:32>(v2247)
  t647 = extract<31:24>(v2247)
  t648 = extract<23:16>(v2247)
  t649 = extract<15:8>(v2247)
  t650 = extract<63:56>(v2058)
  t651 = extract<55:48>(v2058)
  t652 = extract<47:40>(v2058)
  t653 = extract<39:32>(v2058)
  t654 = extract<31:24>(v2058)
  t655 = extract<23:16>(v2058)
  t656 = extract<15:8>(v2058)
  t657 = extract<63:56>(v2053)
  t658 = extract<55:48>(v2053)
  t659 = extract<47:40>(v2053)
  t660 = extract<39:32>(v2053)
  t661 = extract<31:24>(v2053)
  t662 = extract<23:16>(v2053)
  t663 = extract<15:8>(v2053)
  t664 = extract<63:56>(v2057)
  t665 = extract<55:48>(v2057)
  t666 = extract<47:40>(v2057)
  t667 = extract<39:32>(v2057)
  t668 = extract<31:24>(v2057)
  t669 = extract<23:16>(v2057)
  t670 = extract<15:8>(v2057)
  t671 = extract<63:56>(v2805)
  t672 = extract<55:48>(v2805)
  t673 = extract<47:40>(v2805)
  t674 = extract<39:32>(v2805)
  t675 = extract<31:24>(v2805)
  t676 = extract<23:16>(v2805)
  t677 = extract<15:8>(v2805)
  t678 = extract<63:56>(v2818)
  t679 = extract<55:48>(v2818)
  t680 = extract<47:40>(v2818)
  t681 = extract<39:32>(v2818)
  t682 = extract<31:24>(v2818)
  t683 = extract<23:16>(v2818)
  t684 = extract<15:8>(v2818)
  t685 = extract<63:56>(v2844)
  t686 = extract<55:48>(v2844)
  t687 = extract<47:40>(v2844)
  t688 = extract<39:32>(v2844)
  t689 = extract<31:24>(v2844)
  t690 = extract<23:16>(v2844)
  t691 = extract<15:8>(v2844)
  t692 = extract<63:56>(v2857)
  t693 = extract<55:48>(v2857)
  t694 = extract<47:40>(v2857)
  t695 = extract<39:32>(v2857)
  t696 = extract<31:24>(v2857)
  t697 = extract<23:16>(v2857)
  t698 = extract<15:8>(v2857)
  t699 = extract<63:56>(v2870)
  t700 = extract<55:48>(v2870)
  t701 = extract<47:40>(v2870)
  t702 = extract<39:32>(v2870)
  t703 = extract<31:24>(v2870)
  t704 = extract<23:16>(v2870)
  t705 = extract<15:8>(v2870)
  t706 = extract<63:56>(v2989)
  t707 = extract<55:48>(v2989)
  t708 = extract<47:40>(v2989)
  t709 = extract<39:32>(v2989)
  t710 = extract<31:24>(v2989)
  t711 = extract<23:16>(v2989)
  t712 = extract<15:8>(v2989)
  t713 = extract<63:56>(v3002)
  t714 = extract<55:48>(v3002)
  t715 = extract<47:40>(v3002)
  t716 = extract<39:32>(v3002)
  t717 = extract<31:24>(v3002)
  t718 = extract<23:16>(v3002)
  t719 = extract<15:8>(v3002)
  t720 = extract<63:56>(v3028)
  t721 = extract<55:48>(v3028)
  t722 = extract<47:40>(v3028)
  t723 = extract<39:32>(v3028)
  t724 = extract<31:24>(v3028)
  t725 = extract<23:16>(v3028)
  t726 = extract<15:8>(v3028)
  t727 = extract<31:0>(v3043)
  t728 = (v3850 & 0x3ffffff)
  t729 = extract<31:0>(v3861)
  t730 = (v3863 & 0x3ffffff)
  t731 = -(v3874)
  t732 = extract<31:24>(v3877)
  t733 = extract<23:16>(v3877)
  t734 = extract<15:8>(v3877)
  t735 = (v3893 - extract<31:0>(v3861))
  t736 = extract<31:0>((v3905 + v3861))
  t737 = (v3909 & 0x3ffffff)
  t738 = extract<31:0>(v3922)
  t739 = (v3929 & 0x3ffffff)
  t740 = (v3866 - v3912)
  t741 = (extract<31:0>(v3942) + extract<31:0>(v3964))
  t742 = extract<31:0>((v3967 + v3922))
  t743 = (v3975 & 0x3ffffff)
  t744 = extract<63:56>(v4002)
  t745 = extract<55:48>(v4002)
  t746 = extract<47:40>(v4002)
  t747 = extract<39:32>(v4002)
  t748 = extract<31:24>(v4002)
  t749 = extract<23:16>(v4002)
  t750 = extract<15:8>(v4002)
  t751 = (extract<31:0>(v4020) + extract<31:0>(v4002))
  t752 = (v3932 - v3994)
  t753 = (v3966 & 0x3ffffff)
  t754 = (extract<31:0>(v4067) & extract<31:0>(v3964))
  t755 = (v4069 | extract<31:0>(v4051))
  t756 = (v4077 + v4027)
  t757 = extract<63:56>(v4239)
  t758 = extract<55:48>(v4239)
  t759 = extract<47:40>(v4239)
  t760 = extract<39:32>(v4239)
  t761 = extract<31:24>(v4239)
  t762 = extract<23:16>(v4239)
  t763 = extract<15:8>(v4239)
  t764 = extract<63:56>(v4330)
  t765 = extract<55:48>(v4330)
  t766 = extract<47:40>(v4330)
  t767 = extract<39:32>(v4330)
  t768 = extract<31:24>(v4330)
  t769 = extract<23:16>(v4330)
  t770 = extract<15:8>(v4330)
  t771 = extract<31:0>(v4348)
  t772 = extract<63:56>(v4436)
  t773 = extract<55:48>(v4436)
  t774 = extract<47:40>(v4436)
  t775 = extract<39:32>(v4436)
  t776 = extract<31:24>(v4436)
  t777 = extract<23:16>(v4436)
  t778 = extract<15:8>(v4436)
  t779 = (((v4335 == 1) ? 0x1 : 0x0) & ((v4244 == 1) ? 0x1 : 0x0))
  t780 = zext<?>(v4456)
  t781 = (v4457 & extract<31:0>(v4454))
  t782 = extract<63:56>(v3043)
  t783 = extract<55:48>(v3043)
  t784 = extract<47:40>(v3043)
  t785 = extract<39:32>(v3043)
  t786 = extract<31:24>(v3043)
  t787 = extract<23:16>(v3043)
  t788 = extract<15:8>(v3043)
  t789 = extract<31:0>(v4483)
  t790 = (v4490 & 0x3ffffff)
  t791 = extract<31:0>((v3897 + v4503))
  t792 = extract<63:56>(v4508)
  t793 = extract<55:48>(v4508)
  t794 = extract<47:40>(v4508)
  t795 = extract<39:32>(v4508)
  t796 = extract<31:24>((v3897 + v4503))
  t797 = extract<23:16>((v3897 + v4503))
  t798 = extract<15:8>((v3897 + v4503))
  t799 = (v3896 & 0x3ffffff)
  t800 = (v3853 - v4521)
  t801 = (v3877 & 0x3ffffff)
  t802 = (extract<31:0>(v3922) + extract<31:0>(v4562))
  t803 = extract<31:0>(v4546)
  t804 = (v4573 - v4564)
  t805 = -(v4564)
  t806 = (extract<31:0>(v4483) + v4576)
  t807 = extract<63:56>(v4595)
  t808 = extract<55:48>(v4595)
  t809 = extract<47:40>(v4595)
  t810 = extract<39:32>(v4595)
  t811 = extract<31:24>(v4594)
  t812 = extract<23:16>(v4594)
  t813 = extract<15:8>(v4594)
  t814 = (v4594 & 0x3ffffff)
  t815 = (v4495 - v4616)
  t816 = (v4576 & 0x3ffffff)
  t817 = (extract<31:0>(v4673) & extract<31:0>(v4546))
  t818 = (v4675 | extract<31:0>(v4657))
  t819 = (v4585 & 0x3ffffff)
  t820 = (extract<31:0>(v4714) & extract<31:0>(v4562))
  t821 = (v4716 | extract<31:0>(v4712))
  t822 = (v4724 + extract<31:0>(v4002))
  t823 = (extract<31:0>(v4635) - v4732)
  t824 = (v4741 + v4683)
  t825 = extract<31:0>(v4857)
  t826 = -(v5159)
  t827 = (v5162 & 0x3ffffff)
  t828 = (extract<31:0>(v5152) + extract<31:0>(v5185))
  t829 = -(v5187)
  t830 = (v5198 & 0x3ffffff)
  t831 = (extract<31:0>(v5230) & extract<31:0>(v5185))
  t832 = (v5232 | extract<31:0>(v5228))
  t833 = (0x101 - extract<31:0>(v4857))
  t834 = (v5250 & 0x3ffffff)
  t835 = (v5259 - 0x101)
  t836 = extract<31:0>(v5284)
  t837 = (v5286 - v5187)
  t838 = (v5289 & 0x3ffffff)
  t839 = (extract<31:0>(v5312) & extract<31:0>(v5284))
  t840 = (v5240 + extract<31:0>(v5143))
  t841 = (v5314 - v5322)
  t842 = extract<31:0>((v5340 + (v4865 * 0x2)))
  t843 = (v5331 >> 0xb)
  t844 = (v5350 & 0x1)
  t845 = (v4594 << 0x1a)
  t846 = (v5386 | v4521)
  t847 = (((v4441 == 1) ? 0x1 : 0x0) & ((v4244 == 1) ? 0x1 : 0x0))
  t848 = zext<?>(v5438)
  t849 = (extract<31:0>(v5442) & v5439)
  t850 = ((extract<7:0>((v5340 + (v4865 * 0x2))) & ((((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)) ^ 0x1) & ((v5137 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>((v5340 + (v4865 * 0x2))) & extract<7:0>(v5358)) ^ extract<7:0>(v5358)) ^ 0x1) & ((v5137 == 0) ? 0x1 : 0x0)))
  t851 = zext<?>(v5480)
  t852 = extract<63:56>(v5482)
  t853 = extract<55:48>(v5482)
  t854 = extract<47:40>(v5482)
  t855 = extract<39:32>(v5482)
  t856 = extract<31:24>(v5481)
  t857 = extract<23:16>(v5481)
  t858 = extract<15:8>(v5481)
  t859 = extract<63:56>(v5508)
  t860 = extract<55:48>(v5508)
  t861 = extract<47:40>(v5508)
  t862 = extract<39:32>(v5508)
  t863 = extract<31:24>(v5508)
  t864 = extract<23:16>(v5508)
  t865 = extract<15:8>(v5508)
  t866 = (v4460 | v5481)
  t867 = (v4507 * v5641)
  t868 = (v5656 - v5663)
  t869 = extract<31:0>(v5680)
  t870 = ((v5678 == 0) ? 0x1 : 0x0)
  t871 = extract<63:56>(v5541)
  t872 = extract<55:48>(v5541)
  t873 = extract<47:40>(v5541)
  t874 = extract<39:32>(v5541)
  t875 = extract<31:24>(v5541)
  t876 = extract<23:16>(v5541)
  t877 = extract<15:8>(v5541)
  t878 = extract<63:56>(v5766)
  t879 = extract<55:48>(v5766)
  t880 = extract<47:40>(v5766)
  t881 = extract<39:32>(v5766)
  t882 = extract<31:24>(v5766)
  t883 = extract<23:16>(v5766)
  t884 = extract<15:8>(v5766)
  t885 = ((v5771 == 0) ? 0x1 : 0x0)
  t886 = extract<31:0>(v5784)
  t887 = extract<63:56>(v5860)
  t888 = extract<55:48>(v5860)
  t889 = extract<47:40>(v5860)
  t890 = extract<39:32>(v5860)
  t891 = extract<31:24>(v5860)
  t892 = extract<23:16>(v5860)
  t893 = extract<15:8>(v5860)
  t894 = ((v5865 == 0) ? 0x1 : 0x0)
  t895 = (v4594 & 0x3f)
  t896 = (v5886 * v5641)
  t897 = (0x76dc - v5651)
  t898 = (v5910 & 0x3ffffff)
  t899 = (0x3fff700 - v5651)
  t900 = (v5929 & 0x3ffffff)
  t901 = (v5894 + extract<31:0>(v5955))
  t902 = (v5921 - v5945)
  t903 = (v5957 - zext<?>(v5968))
  t904 = -(v5976)
  t905 = -(v5957)
  t906 = (extract<31:0>(v6019) & extract<31:0>(v5955))
  t907 = (v6021 | extract<31:0>(v6017))
  t908 = (v5985 - v6008)
  t909 = extract<31:0>((0x3ff8924 + v5652))
  t910 = -(extract<31:0>(v6048))
  t911 = (v6056 & 0xffff)
  t912 = (v6067 >> 0xf)
  t913 = extract<31:24>(v6075)
  t914 = extract<23:16>(v6075)
  t915 = extract<15:8>(v6075)
  t916 = ((((v5771 == 0) ? 0x1 : 0x0) | ((v5678 == 0) ? 0x1 : 0x0)) | ((v5865 == 0) ? 0x1 : 0x0))
  t917 = zext<?>(v6099)
  t918 = (extract<7:0>(v6075) ^ 0x1)
  t919 = zext<?>(v6103)
  t920 = extract<31:24>(v6104)
  t921 = extract<23:16>(v6104)
  t922 = extract<15:8>(v6104)
  t923 = (v6100 & v6104)
  t924 = (v6114 * v6045)
  t925 = extract<31:0>((0x803f + v6123))
  t926 = (v6122 + 0x17fff)
  t927 = extract<63:56>(v6131)
  t928 = extract<55:48>(v6131)
  t929 = extract<47:40>(v6131)
  t930 = extract<39:32>(v6131)
  t931 = extract<31:24>(v6130)
  t932 = extract<23:16>(v6130)
  t933 = extract<15:8>(v6130)
  t934 = (v6127 | 0xffc0)
  t935 = (v6130 - v6156)
  t936 = extract<63:56>(v6165)
  t937 = extract<55:48>(v6165)
  t938 = extract<47:40>(v6165)
  t939 = extract<39:32>(v6165)
  t940 = extract<31:24>(v6164)
  t941 = extract<23:16>(v6164)
  t942 = extract<15:8>(v6164)
  t943 = (v6156 - v6127)
  t944 = (v6127 & 0x3ffffff)
  t945 = extract<31:24>(v6195)
  t946 = extract<23:16>(v6195)
  t947 = extract<15:8>(v6195)
  t948 = (v6130 & 0x3ffff)
  t949 = extract<31:0>((0x30241 + v6187))
  t950 = (v6222 & 0x3ffff)
  t951 = (v6186 + 0x30040)
  t952 = (v6233 & 0x3ffff)
  t953 = (0x3ffff & v6164)
  t954 = (v6259 - v6214)
  t955 = (v6214 - 0xffc0)
  t956 = (v6225 - v6249)
  t957 = (extract<31:0>(v6308) - extract<31:0>(v6292))
  t958 = (v6316 & 0xffff)
  t959 = (v6325 >> 0xd)
  t960 = extract<31:0>((0x3f + v6747))
  t961 = (v6760 & 0xffffff)
  t962 = (v6769 - 0x3f)
  t963 = extract<31:0>((v6792 + v6753))
  t964 = (v6794 & 0xffffff)
  t965 = (extract<31:0>(v6814) & extract<31:0>(v6792))
  t966 = extract<31:0>((0xffffffffffffffff + v6763))
  t967 = extract<63:56>(v6825)
  t968 = extract<55:48>(v6825)
  t969 = extract<47:40>(v6825)
  t970 = extract<39:32>(v6825)
  t971 = extract<31:24>((0xffffffffffffffff + v6763))
  t972 = extract<23:16>((0xffffffffffffffff + v6763))
  t973 = extract<15:8>((0xffffffffffffffff + v6763))
  t974 = extract<63:56>(v6763)
  t975 = extract<55:48>(v6763)
  t976 = extract<47:40>(v6763)
  t977 = extract<39:32>(v6763)
  t978 = extract<31:24>(v6763)
  t979 = extract<23:16>(v6763)
  t980 = extract<15:8>(v6763)
  t981 = (v6824 & 0xffffff)
  t982 = (v6769 - v6851)
  t983 = extract<31:0>((v6874 + v6795))
  t984 = (v6876 - 0x1)
  t985 = (v6794 + extract<31:0>(v6874))
  t986 = (v6879 & 0xffffff)
  t987 = (v6806 - v6898)
  t988 = extract<31:0>(v6874)
  t989 = -(extract<31:0>(v6763))
  t990 = (v6930 & 0xffffff)
  t991 = (extract<31:0>(v6753) + extract<31:0>(v6954))
  t992 = -(v6956)
  t993 = (v6965 & 0xffffff)
  t994 = (extract<31:0>(v6998) & extract<31:0>(v6954))
  t995 = (v7000 | extract<31:0>(v6996))
  t996 = (v6760 | 0xffffffc0)
  t997 = (v6824 - v7016)
  t998 = ~(v7016)
  t999 = (v6946 - v7035)
  t1000 = (v7026 & 0xffffff)
  t1001 = extract<63:56>(v7056)
  t1002 = extract<55:48>(v7056)
  t1003 = extract<47:40>(v7056)
  t1004 = extract<39:32>(v7056)
  t1005 = extract<31:24>(v7055)
  t1006 = extract<23:16>(v7055)
  t1007 = extract<15:8>(v7055)
  t1008 = (v7055 - v6851)
  t1009 = (extract<31:0>(v6792) + extract<31:0>(v6874))
  t1010 = extract<31:0>(v7053)
  t1011 = (v7100 - extract<31:0>(v7089))
  t1012 = (v7091 + v7103)
  t1013 = (v7112 - extract<31:0>(v6954))
  t1014 = (v7121 & 0xffffff)
  t1015 = (v6988 - v7132)
  t1016 = (v6889 - extract<31:0>(v7089))
  t1017 = extract<63:56>(v7158)
  t1018 = extract<55:48>(v7158)
  t1019 = extract<47:40>(v7158)
  t1020 = extract<39:32>(v7158)
  t1021 = extract<31:24>(v7157)
  t1022 = extract<23:16>(v7157)
  t1023 = extract<15:8>(v7157)
  t1024 = (0xffffff & v7157)
  t1025 = extract<31:0>((v7053 + v7158))
  t1026 = (v7185 & 0xffffff)
  t1027 = (extract<31:0>(v7202) & extract<31:0>(v7053))
  t1028 = (v7204 | extract<31:0>(v7155))
  t1029 = (v7177 - v6898)
  t1030 = ((((~(v7083) & ~(v7087)) == 1) ? 0x1 : 0x0) | (((~(v7222) & ~(v7226)) == 1) ? 0x1 : 0x0))
  t1031 = zext<?>(v7237)
  t1032 = ((((~(v6868) & ~(v6872)) == 1) ? 0x1 : 0x0) | (((~(v6908) & ~(v6912)) == 1) ? 0x1 : 0x0))
  t1033 = zext<?>(v7241)
  t1034 = (v7242 - v7238)
  t1035 = extract<63:56>(v7246)
  t1036 = extract<55:48>(v7246)
  t1037 = extract<47:40>(v7246)
  t1038 = extract<39:32>(v7246)
  t1039 = extract<31:24>(v7245)
  t1040 = extract<23:16>(v7245)
  t1041 = extract<15:8>(v7245)
  t1042 = extract<31:0>((v7246 + v6817))
  t1043 = (v7265 - v7008)
  t1044 = (v7268 + v7212)
  t1045 = (extract<31:0>(v7290) + v6816)
  t1046 = extract<63:56>(v7298)
  t1047 = extract<55:48>(v7298)
  t1048 = extract<47:40>(v7298)
  t1049 = extract<39:32>(v7298)
  t1050 = extract<31:24>(v7297)
  t1051 = extract<23:16>(v7297)
  t1052 = extract<15:8>(v7297)
  t1053 = (v7277 & 0xffff)
  t1054 = (v7360 >> 0xf)
  t1055 = (0xffff & v7297)
  t1056 = (v7385 >> 0xf)
  t1057 = (((extract<7:0>(v7393) ^ (((v7693 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368))))) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ (((v7693 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7393) ^ extract<7:0>(v7368)) & (extract<7:0>(v7378) ^ extract<7:0>(v7393))) ^ extract<7:0>(v7368)))))
  t1058 = zext<?>(v7727)
  t1059 = (v8080 - v8087)
  t1060 = (v6130 & 0x3ffffff)
  t1061 = (v6164 & 0x3ffffff)
  t1062 = (v6195 - v8310)
  t1063 = (v8320 - v8310)
  t1064 = extract<31:0>(v8347)
  t1065 = (v8366 - extract<31:0>(v8364))
  t1066 = ~(v5480)
  t1067 = zext<?>(v8423)
  t1068 = (v8424 & extract<31:0>(v8417))
  t1069 = (v8453 & extract<31:0>(v8451))
  t1070 = (v8427 | v6075)
  t1071 = (v8464 | v8456)
  t1072 = (v8472 * v4594)
  t1073 = (v4594 - v8482)
  t1074 = (v6195 - 0x63)
  t1075 = (extract<31:0>(v8513) + v8487)
  t1076 = (v8515 & 0x3f)
  t1077 = (extract<31:0>(v8347) + v8524)
  t1078 = (v8369 - v8532)
  t1079 = extract<31:0>(v8364)
  t1080 = (v8565 + v8524)
  t1081 = (extract<31:0>(v8577) & extract<31:0>(v8364))
  t1082 = (v8579 | extract<31:0>(v8556))
  t1083 = (v8532 - v8524)
  t1084 = -(extract<31:0>(v8603))
  t1085 = (v7297 + v7245)
  t1086 = extract<63:56>(v9105)
  t1087 = extract<55:48>(v9105)
  t1088 = extract<47:40>(v9105)
  t1089 = extract<39:32>(v9105)
  t1090 = extract<31:24>(v9105)
  t1091 = extract<23:16>(v9105)
  t1092 = extract<15:8>(v9105)
  t1093 = extract<63:56>(v9122)
  t1094 = extract<55:48>(v9122)
  t1095 = extract<47:40>(v9122)
  t1096 = extract<39:32>(v9122)
  t1097 = extract<31:24>(v9122)
  t1098 = extract<23:16>(v9122)
  t1099 = extract<15:8>(v9122)
  t1100 = ((((v5865 == 0) ? 0x1 : 0x0) | ((v5771 == 0) ? 0x1 : 0x0)) | ((v5678 == 0) ? 0x1 : 0x0))
  t1101 = zext<?>(v10025)
  t1102 = (v10026 & v6104)
  t1103 = extract<63:56>(v10099)
  t1104 = extract<55:48>(v10099)
  t1105 = extract<47:40>(v10099)
  t1106 = extract<39:32>(v10099)
  t1107 = extract<31:24>(v10099)
  t1108 = extract<23:16>(v10099)
  t1109 = extract<15:8>(v10099)
  t1110 = extract<63:56>(v10217)
  t1111 = extract<55:48>(v10217)
  t1112 = extract<47:40>(v10217)
  t1113 = extract<39:32>(v10217)
  t1114 = extract<31:24>(v10217)
  t1115 = extract<23:16>(v10217)
  t1116 = extract<15:8>(v10217)
  t1117 = extract<63:56>(v10347)
  t1118 = extract<55:48>(v10347)
  t1119 = extract<47:40>(v10347)
  t1120 = extract<39:32>(v10347)
  t1121 = extract<31:24>(v10347)
  t1122 = extract<23:16>(v10347)
  t1123 = extract<15:8>(v10347)
  t1124 = extract<63:56>(v10433)
  t1125 = extract<55:48>(v10433)
  t1126 = extract<47:40>(v10433)
  t1127 = extract<39:32>(v10433)
  t1128 = extract<31:24>(v10433)
  t1129 = extract<23:16>(v10433)
  t1130 = extract<15:8>(v10433)
  t1131 = extract<63:56>(v10633)
  t1132 = extract<55:48>(v10633)
  t1133 = extract<47:40>(v10633)
  t1134 = extract<39:32>(v10633)
  t1135 = extract<31:24>(v10633)
  t1136 = extract<23:16>(v10633)
  t1137 = extract<15:8>(v10633)
  t1138 = extract<63:56>(v10688)
  t1139 = extract<55:48>(v10688)
  t1140 = extract<47:40>(v10688)
  t1141 = extract<39:32>(v10688)
  t1142 = extract<31:24>(v10688)
  t1143 = extract<23:16>(v10688)
  t1144 = extract<15:8>(v10688)
  t1145 = extract<63:56>(v10759)
  t1146 = extract<55:48>(v10759)
  t1147 = extract<47:40>(v10759)
  t1148 = extract<39:32>(v10759)
  t1149 = extract<31:24>(v10759)
  t1150 = extract<23:16>(v10759)
  t1151 = extract<15:8>(v10759)
  t1152 = extract<63:56>(v10889)
  t1153 = extract<55:48>(v10889)
  t1154 = extract<47:40>(v10889)
  t1155 = extract<39:32>(v10889)
  t1156 = extract<31:24>(v10889)
  t1157 = extract<23:16>(v10889)
  t1158 = extract<15:8>(v10889)
  t1159 = extract<63:56>(v11344)
  t1160 = extract<55:48>(v11344)
  t1161 = extract<47:40>(v11344)
  t1162 = extract<39:32>(v11344)
  t1163 = extract<31:24>(v11344)
  t1164 = extract<23:16>(v11344)
  t1165 = extract<15:8>(v11344)
  t1166 = extract<63:56>(v11348)
  t1167 = extract<55:48>(v11348)
  t1168 = extract<47:40>(v11348)
  t1169 = extract<39:32>(v11348)
  t1170 = extract<31:24>(v11348)
  t1171 = extract<23:16>(v11348)
  t1172 = extract<15:8>(v11348)
  t1173 = extract<63:56>(v11364)
  t1174 = extract<55:48>(v11364)
  t1175 = extract<47:40>(v11364)
  t1176 = extract<39:32>(v11364)
  t1177 = extract<31:24>(v11364)
  t1178 = extract<23:16>(v11364)
  t1179 = extract<15:8>(v11364)
  t1180 = extract<63:56>(v11322)
  t1181 = extract<55:48>(v11322)
  t1182 = extract<47:40>(v11322)
  t1183 = extract<39:32>(v11322)
  t1184 = extract<31:24>(v11322)
  t1185 = extract<23:16>(v11322)
  t1186 = extract<15:8>(v11322)
  t1187 = extract<63:56>(v11356)
  t1188 = extract<55:48>(v11356)
  t1189 = extract<47:40>(v11356)
  t1190 = extract<39:32>(v11356)
  t1191 = extract<31:24>(v11356)
  t1192 = extract<23:16>(v11356)
  t1193 = extract<15:8>(v11356)
  t1194 = extract<7:0>(v11601)
  t1195 = (0x2 * extract<7:0>(v11601))
  t1196 = (0x3 * extract<7:0>(v11601))
  t1197 = (0x4 * extract<7:0>(v11601))
  t1198 = (0x5 * extract<7:0>(v11601))
  t1199 = (0x6 * extract<7:0>(v11601))
  t1200 = (0x7 * extract<7:0>(v11601))
  t1201 = (0x8 * extract<7:0>(v11601))
  t1202 = (0x9 * extract<7:0>(v11601))
  t1203 = (0xa * extract<7:0>(v11601))
  t1204 = (0xb * extract<7:0>(v11601))
  t1205 = (0xc * extract<7:0>(v11601))
  t1206 = (0xd * extract<7:0>(v11601))
  t1207 = (0xe * extract<7:0>(v11601))
  t1208 = (0xf * extract<7:0>(v11601))
  t1209 = (0x10 * extract<7:0>(v11601))
  t1210 = (0x11 * extract<7:0>(v11601))
  t1211 = (0x12 * extract<7:0>(v11601))
  t1212 = (0x13 * extract<7:0>(v11601))
  t1213 = (0x14 * extract<7:0>(v11601))
  t1214 = (0x15 * extract<7:0>(v11601))
  t1215 = (0x16 * extract<7:0>(v11601))
  t1216 = (0x17 * extract<7:0>(v11601))
  t1217 = (0x18 * extract<7:0>(v11601))
  t1218 = (0x19 * extract<7:0>(v11601))
  t1219 = (0x1a * extract<7:0>(v11601))
  t1220 = (0x1b * extract<7:0>(v11601))
  t1221 = (0x1c * extract<7:0>(v11601))
  t1222 = (0x1d * extract<7:0>(v11601))
  t1223 = (0x1e * extract<7:0>(v11601))
  t1224 = (0x1f * extract<7:0>(v11601))
  t1225 = (0x20 * extract<7:0>(v11601))
  t1226 = (0x21 * extract<7:0>(v11601))
  t1227 = (0x22 * extract<7:0>(v11601))
  t1228 = (0x23 * extract<7:0>(v11601))
  t1229 = (0x24 * extract<7:0>(v11601))
  t1230 = (0x25 * extract<7:0>(v11601))
  t1231 = (0x26 * extract<7:0>(v11601))
  t1232 = (0x27 * extract<7:0>(v11601))
  t1233 = (0x28 * extract<7:0>(v11601))
  t1234 = (0x29 * extract<7:0>(v11601))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18001f67f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804743a2: mov rbp, rsp
    rbp = v2770;

    // 0x1804743ac: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804743b7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1804743c0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1804743cc: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1804743d5: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1804743e1: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1804743f0: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1804743f8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180474424: mov rax, rsi
    rax = v2870;

    // 0x18047442e: sub rdx, rsi
    rdx = t1;

    // 0x180474431: sub rdx, rcx
    rdx = t2;

    // 0x18047443e: add rsi, rdx
    rsi = t3;

    // 0x180474454: mov r15, rdi
    r15 = v2900;

    // 0x18047445b: add rcx, rax
    rcx = t4;

    // 0x18047445e: add rcx, rsi
    rcx = v2973;

    // 0x180474461: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180474470: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18047448e: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18047449d: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x1804744a5: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1804744d4: mov rdi, rcx
    rdi = v3060;

    // 0x1804744d7: mov r11, rcx
    r11 = v3060;

    // 0x1804744da: xor rdi, rsi
    rdi = v3062;

    // 0x1804744e1: mov rcx, rdi
    rcx = v3075;

    // 0x1804744e8: mov rdx, rdi
    rdx = v3075;

    // 0x1804744fc: mov r9, r11
    r9 = v3066;

    // 0x1804744ff: xor r9, r8
    r9 = v3104;

    // 0x180474506: mov rcx, r9
    rcx = v3115;

    // 0x18047450d: mov r10, r9
    r10 = v3115;

    // 0x18047452f: mov r8, r11
    r8 = v3066;

    // 0x180474532: xor r8, rdi
    r8 = v3166;

    // 0x180474539: mov rcx, r8
    rcx = v3177;

    // 0x180474540: mov rsi, r8
    rsi = v3177;

    // 0x18047455e: mov r8, r11
    r8 = v3066;

    // 0x180474568: xor r8, rdi
    r8 = v3224;

    // 0x18047456f: mov rcx, r8
    rcx = v3246;

    // 0x180474576: mov r9, r8
    r9 = v3246;

    // 0x1804745ce: mov r9, r11
    r9 = v3066;

    // 0x1804745d1: xor r9, r8
    r9 = v3355;

    // 0x1804745d8: mov rcx, r9
    rcx = v3366;

    // 0x1804745df: mov r10, r9
    r10 = v3366;

    // 0x18047462d: sub rdx, rsi
    rdx = v3480;

    // 0x180474634: add rdx, rsi
    rdx = v3445;

    // 0x180474637: mov r11, rdx
    r11 = v3494;

    // 0x180474648: mov rdx, rbx
    rdx = v3041;

    // 0x18047464b: xor rdx, rdi
    rdx = v3515;

    // 0x180474652: mov rcx, rdx
    rcx = v3526;

    // 0x180474659: mov rsi, rdx
    rsi = v3526;

    // 0x180474660: shr rsi, cl
    rsi = v3541;

    // 0x180474670: mov r9, rbx
    r9 = v3041;

    // 0x180474673: xor r9, r8
    r9 = v3562;

    // 0x18047467a: mov rcx, r9
    rcx = v3573;

    // 0x180474681: mov rdx, r9
    rdx = v3573;

    // 0x1804746a3: mov r8, rbx
    r8 = v3041;

    // 0x1804746ad: xor r8, rdi
    r8 = v3624;

    // 0x1804746b4: mov rcx, r8
    rcx = v3646;

    // 0x1804746bb: mov r9, r8
    r9 = v3646;

    // 0x1804746c2: shr r9, cl
    r9 = v3661;

    // 0x1804746f6: mov r8, rbx
    r8 = v3041;

    // 0x1804746f9: xor r8, rdi
    r8 = v3718;

    // 0x180474700: mov rcx, r8
    rcx = v3729;

    // 0x180474707: mov r9, r8
    r9 = v3729;

    // 0x180474732: sub rdx, r11
    rdx = v3785;

    // 0x180474763: mov r13d, eax
    r13 = t5;

    // 0x180474766: and r13d, edx
    r13 = t6;

    // 0x180474769: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x18047476d: mov r14d, esi
    r14 = t7;

    // 0x180474770: and r14d, edx
    r14 = t8;

    // 0x180474773: mov edi, esi
    rdi = t9;

    // 0x180474775: neg edi
    rdi = t10;

    // 0x18047477a: mov edi, eax
    rdi = t11;

    // 0x18047477c: sub edi, esi
    rdi = t12;

    // 0x18047477e: imul rcx, rax
    rcx = t13;

    // 0x180474782: lea r9d, [rcx + rsi]
    r9 = t14;

    // 0x180474786: and r9d, edx
    r9 = t15;

    // 0x180474789: mov r8, rsi
    r8 = v3861;

    // 0x18047478c: shr r8, 0x1a
    r8 = t16;

    // 0x180474790: mov r11d, r8d
    r11 = t17;

    // 0x180474793: and r11d, edx
    r11 = t18;

    // 0x180474796: mov r10, rcx
    r10 = v3905;

    // 0x180474799: shr r10, 0x1a
    r10 = t19;

    // 0x1804747a2: seta bl
    rbx = t20;

    // 0x1804747a5: add r10d, ebx
    r10 = t21;

    // 0x1804747a8: lea r14d, [r10 + r8]
    r14 = t22;

    // 0x1804747ac: mov r15d, r14d
    r15 = t22;

    // 0x1804747af: shl r14, 0x1a
    r14 = t23;

    // 0x1804747b3: or r9, r14
    r9 = t24;

    // 0x1804747b6: and r15d, edx
    r15 = t25;

    // 0x1804747b9: shr rsi, 0x34
    rsi = t26;

    // 0x1804747c1: shr rcx, 0x34
    rcx = t27;

    // 0x1804747c5: add ecx, esi
    rcx = t28;

    // 0x1804747cd: seta r14b
    r14 = t29;

    // 0x1804747db: sete r11b
    r11 = t30;

    // 0x1804747df: and r11d, ebx
    r11 = t31;

    // 0x1804747e2: or r11d, r14d
    r11 = t32;

    // 0x1804747e5: add r11d, ecx
    r11 = t33;

    // 0x1804747e8: shl r11, 0x34
    r11 = t34;

    // 0x1804747f6: and r9, rcx
    r9 = t35;

    // 0x1804747f9: or r9, r11
    r9 = t36;

    // 0x180474806: mov r14, r9
    r14 = v4110;

    // 0x180474809: xor r14, rbx
    r14 = t37;

    // 0x18047480c: imul r14, rbx
    r14 = t38;

    // 0x180474810: mov rcx, r14
    rcx = v4128;

    // 0x180474813: shr rcx, 0x3c
    rcx = t39;

    // 0x180474817: mov r10, r14
    r10 = v4128;

    // 0x18047481a: shr r10, 0x20
    r10 = t40;

    // 0x18047481e: shr r10, cl
    r10 = t41;

    // 0x180474832: mov r12, r9
    r12 = v4110;

    // 0x180474835: xor r12, r15
    r12 = t42;

    // 0x180474838: imul r12, r15
    r12 = t43;

    // 0x18047483c: mov rcx, r12
    rcx = v4179;

    // 0x18047483f: shr rcx, 0x3c
    rcx = t44;

    // 0x180474843: mov r11, r12
    r11 = v4179;

    // 0x180474846: shr r11, 0x20
    r11 = t45;

    // 0x18047484a: shr r11, cl
    r11 = t46;

    // 0x18047484d: xor r10, r14
    r10 = t47;

    // 0x180474850: imul r10, rbx
    r10 = t48;

    // 0x180474854: xor r11, r12
    r11 = t49;

    // 0x180474857: imul r11, r15
    r11 = t50;

    // 0x18047485b: xor r10, r11
    r10 = t51;

    // 0x180474868: xor rcx, r10
    rcx = t52;

    // 0x180474872: sete dl
    rdx = t53;

    // 0x180474882: mov r14, r9
    r14 = v4110;

    // 0x180474885: xor r14, rbx
    r14 = t54;

    // 0x180474888: imul r14, rbx
    r14 = t55;

    // 0x18047488c: mov rcx, r14
    rcx = v4274;

    // 0x18047488f: shr rcx, 0x3c
    rcx = t56;

    // 0x180474893: mov r15, r14
    r15 = v4274;

    // 0x180474896: shr r15, 0x20
    r15 = t57;

    // 0x18047489a: shr r15, cl
    r15 = t58;

    // 0x18047489d: xor r15, r14
    r15 = t59;

    // 0x1804748a0: imul r15, rbx
    r15 = t60;

    // 0x1804748a4: xor r15, r11
    r15 = t61;

    // 0x1804748b3: xor rcx, r15
    rcx = t62;

    // 0x1804748bd: sete sil
    rsi = t63;

    // 0x1804748cf: xor r9, rbx
    r9 = t64;

    // 0x1804748d2: imul r9, rbx
    r9 = t65;

    // 0x1804748d6: mov rcx, r9
    rcx = v4370;

    // 0x1804748d9: shr rcx, 0x3c
    rcx = t66;

    // 0x1804748dd: mov r14, r9
    r14 = v4370;

    // 0x1804748e0: shr r14, 0x20
    r14 = t67;

    // 0x1804748e4: shr r14, cl
    r14 = t68;

    // 0x1804748e7: xor r14, r9
    r14 = t69;

    // 0x1804748ea: imul r14, rbx
    r14 = t70;

    // 0x1804748ee: xor r14, r11
    r14 = t71;

    // 0x1804748f1: mov ecx, esi
    rcx = t72;

    // 0x1804748f3: and cl, dl
    rcx = t73;

    // 0x180474902: xor rdx, r14
    rdx = t74;

    // 0x18047490c: sete r10b
    r10 = t75;

    // 0x180474910: movzx r11d, cl
    r11 = t76;

    // 0x180474914: and r11d, r10d
    r11 = t77;

    // 0x180474917: mov rcx, rax
    rcx = v3043;

    // 0x180474921: mov rsi, rax
    rsi = v3043;

    // 0x180474924: shr rsi, 0x1a
    rsi = t78;

    // 0x180474928: mov r12d, esi
    r12 = t79;

    // 0x180474930: and r12d, eax
    r12 = t80;

    // 0x180474939: mov r9, rdi
    r9 = v3897;

    // 0x18047493c: lea edx, [rdi + r15]
    rdx = t81;

    // 0x180474944: and r9d, eax
    r9 = t82;

    // 0x180474952: seta r14b
    r14 = t83;

    // 0x18047495f: setne dl
    rdx = t84;

    // 0x180474962: add r8d, edx
    r8 = t85;

    // 0x180474965: mov r13d, r14d
    r13 = t86;

    // 0x180474968: sub r13d, r8d
    r13 = t87;

    // 0x18047496b: neg r8d
    r8 = t88;

    // 0x18047496e: add esi, r13d
    rsi = t89;

    // 0x180474975: mov eax, esi
    rax = t89;

    // 0x180474977: and eax, ebx
    rax = t90;

    // 0x180474979: mov rdi, rsi
    rdi = v4595;

    // 0x18047497c: shl rdi, 0x1a
    rdi = t91;

    // 0x180474980: mov rsi, rcx
    rsi = v4468;

    // 0x180474983: shr rsi, 0x34
    rsi = t92;

    // 0x18047498c: seta cl
    rcx = t93;

    // 0x180474998: sete al
    rax = t94;

    // 0x18047499b: and eax, r14d
    rax = t95;

    // 0x18047499e: or eax, ecx
    rax = t96;

    // 0x1804749ac: setne cl
    rcx = t97;

    // 0x1804749af: sete r14b
    r14 = t98;

    // 0x1804749b3: and r14d, edx
    r14 = t99;

    // 0x1804749b6: or r14d, ecx
    r14 = t100;

    // 0x1804749b9: add r14d, dword ptr [rbp - 0x18]
    r14 = t101;

    // 0x1804749bd: sub esi, r14d
    rsi = t102;

    // 0x1804749c0: add esi, eax
    rsi = t103;

    // 0x1804749c2: lea rcx, [r9 + rdi]
    rcx = t104;

    // 0x1804749c6: shl rsi, 0x34
    rsi = t105;

    // 0x1804749d4: and rcx, rax
    rcx = t106;

    // 0x1804749d7: or rcx, rsi
    rcx = t107;

    // 0x1804749e4: and rsi, rcx
    rsi = t108;

    // 0x1804749e7: shr rcx, 0x27
    rcx = t109;

    // 0x1804749f5: mov rax, rcx
    rax = v4793;

    // 0x1804749f8: mul rdx
    rax = t110;
    rdx = t111;

    // 0x1804749fb: mov rdi, rax
    rdi = v4804;

    // 0x1804749fe: imul rcx, rcx, 0x71c
    rcx = t112;

    // 0x180474a05: add rcx, rdx
    rcx = t113;

    // 0x180474a08: mov r8, rsi
    r8 = v4786;

    // 0x180474a0b: shl r8, 0xe
    r8 = t114;

    // 0x180474a0f: sub r8, rsi
    r8 = t115;

    // 0x180474a1c: mov rax, rsi
    rax = v4786;

    // 0x180474a1f: mul rdx
    rax = t116;
    rdx = t117;

    // 0x180474a22: add rdx, r8
    rdx = t118;

    // 0x180474a25: add rax, rdi
    rax = t119;

    // 0x180474a28: adc rdx, rcx
    rdx = t120;

    // 0x180474a35: mov r8, rax
    r8 = v4857;

    // 0x180474a38: xor r8, rdi
    r8 = t121;

    // 0x180474a3b: imul r8, rdi
    r8 = t122;

    // 0x180474a3f: mov rcx, r8
    rcx = v4884;

    // 0x180474a42: shr rcx, 0x3c
    rcx = t123;

    // 0x180474a46: mov rsi, r8
    rsi = v4884;

    // 0x180474a49: shr rsi, 0x20
    rsi = t124;

    // 0x180474a4d: shr rsi, cl
    rsi = t125;

    // 0x180474a50: xor rsi, r8
    rsi = t126;

    // 0x180474a53: imul rsi, rdi
    rsi = t127;

    // 0x180474a61: mov r14, rax
    r14 = v4857;

    // 0x180474a64: xor r14, r8
    r14 = t128;

    // 0x180474a67: imul r14, r8
    r14 = t129;

    // 0x180474a6b: mov rcx, r14
    rcx = v4935;

    // 0x180474a6e: shr rcx, 0x3c
    rcx = t130;

    // 0x180474a72: mov rdi, r14
    rdi = v4935;

    // 0x180474a75: shr rdi, 0x20
    rdi = t131;

    // 0x180474a79: shr rdi, cl
    rdi = t132;

    // 0x180474a7c: xor rdi, r14
    rdi = t133;

    // 0x180474a7f: imul rdi, r8
    rdi = t134;

    // 0x180474a83: xor rdi, rsi
    rdi = t135;

    // 0x180474a90: mov r14, rax
    r14 = v4857;

    // 0x180474a93: xor r14, r8
    r14 = t136;

    // 0x180474a96: imul r14, r8
    r14 = t137;

    // 0x180474a9a: mov rcx, r14
    rcx = v4993;

    // 0x180474a9d: shr rcx, 0x3c
    rcx = t138;

    // 0x180474aa1: mov r12, r14
    r12 = v4993;

    // 0x180474aa4: shr r12, 0x20
    r12 = t139;

    // 0x180474aa8: shr r12, cl
    r12 = t140;

    // 0x180474ab5: xor rcx, rdi
    rcx = t141;

    // 0x180474ab8: xor r12, r14
    r12 = t142;

    // 0x180474abb: imul r12, r8
    r12 = t143;

    // 0x180474abf: xor r12, rsi
    r12 = t144;

    // 0x180474acc: xor rdi, r12
    rdi = t145;

    // 0x180474acf: or rdi, rcx
    rdi = t146;

    // 0x180474adc: mov r14, rax
    r14 = v4857;

    // 0x180474adf: xor r14, r8
    r14 = t147;

    // 0x180474ae2: imul r14, r8
    r14 = t148;

    // 0x180474ae6: mov rcx, r14
    rcx = v5076;

    // 0x180474ae9: shr rcx, 0x3c
    rcx = t149;

    // 0x180474aed: mov r12, r14
    r12 = v5076;

    // 0x180474af0: shr r12, 0x20
    r12 = t150;

    // 0x180474af4: shr r12, cl
    r12 = t151;

    // 0x180474af7: xor r12, r14
    r12 = t152;

    // 0x180474afa: imul r12, r8
    r12 = t153;

    // 0x180474afe: xor r12, rsi
    r12 = t154;

    // 0x180474b0b: xor rcx, r12
    rcx = t155;

    // 0x180474b0e: or rcx, rdi
    rcx = t156;

    // 0x180474b11: setne cl
    rcx = t157;

    // 0x180474b14: mov rsi, rax
    rsi = v4857;

    // 0x180474b17: shr rsi, 0x34
    rsi = t158;

    // 0x180474b1b: mov rdi, rax
    rdi = v4857;

    // 0x180474b1e: shr rdi, 0x1a
    rdi = t159;

    // 0x180474b22: mov r8d, eax
    r8 = t160;

    // 0x180474b25: neg r8d
    r8 = t161;

    // 0x180474b32: setne r12b
    r12 = t162;

    // 0x180474b36: add edi, r12d
    rdi = t163;

    // 0x180474b39: mov r8d, edi
    r8 = t163;

    // 0x180474b3c: neg r8d
    r8 = t164;

    // 0x180474b4c: setne r13b
    r13 = t165;

    // 0x180474b50: sete r14b
    r14 = t166;

    // 0x180474b54: and r14d, r12d
    r14 = t167;

    // 0x180474b57: or r14d, r13d
    r14 = t168;

    // 0x180474b60: sub r8d, eax
    r8 = t169;

    // 0x180474b63: and r8d, ebx
    r8 = t170;

    // 0x180474b72: setb r13b
    r13 = t171;

    // 0x180474b76: mov r8d, r13d
    r8 = t172;

    // 0x180474b79: sub r8d, edi
    r8 = t173;

    // 0x180474b85: sete dil
    rdi = t174;

    // 0x180474b89: and edi, r13d
    rdi = t175;

    // 0x180474b8c: add r14d, esi
    r14 = t176;

    // 0x180474b8f: sub edi, r14d
    rdi = t177;

    // 0x180474b92: shr rax, 0x3f
    rax = t178;

    // 0x180474b96: lea eax, [rax + rdx*2]
    rax = t179;

    // 0x180474b99: shr edi, 0xb
    rdi = t180;

    // 0x180474b9c: and edi, 1
    rdi = t181;

    // 0x180474b9f: mov edx, eax
    rdx = t179;

    // 0x180474ba1: and dl, dil
    rdx = t182;

    // 0x180474ba4: xor dl, dil
    rdx = t183;

    // 0x180474ba7: mov r14, qword ptr [rbp - 0x60]
    r14 = v4595;

    // 0x180474bab: mov esi, r14d
    rsi = t89;

    // 0x180474bae: shl esi, 0x1a
    rsi = t184;

    // 0x180474bb1: or esi, r9d
    rsi = t185;

    // 0x180474bbe: mov r12, qword ptr [rbp - 0x80]
    r12 = v2872;

    // 0x180474bc5: sub rsi, rdi
    rsi = t186;

    // 0x180474bd2: add r8, rsi
    r8 = t187;

    // 0x180474bd5: and r10b, byte ptr [rbp - 0x70]
    r10 = t188;

    // 0x180474bd9: movzx esi, r10b
    rsi = t189;

    // 0x180474bdd: mov r10, qword ptr [rbp - 0x58]
    r10 = v4348;

    // 0x180474be1: and r10d, esi
    r10 = t190;

    // 0x180474be4: xor dl, 1
    rdx = t191;

    // 0x180474be7: and dl, cl
    rdx = t192;

    // 0x180474be9: and al, dl
    rax = t193;

    // 0x180474beb: xor al, dl
    rax = t194;

    // 0x180474bed: movzx eax, al
    rax = t195;

    // 0x180474bf0: or r10, rax
    r10 = t196;

    // 0x180474bf3: mov r13, rax
    r13 = v5482;

    // 0x180474bfd: imul r10, r8
    r10 = t197;

    // 0x180474c01: add r10, rdi
    r10 = t198;

    // 0x180474c12: add rax, r10
    rax = t199;

    // 0x180474c1f: mov rsi, rax
    rsi = v5529;

    // 0x180474c22: mov rbx, rax
    rbx = v5529;

    // 0x180474c25: xor rsi, rdx
    rsi = t200;

    // 0x180474c28: imul rsi, rdx
    rsi = t201;

    // 0x180474c2c: mov rcx, rsi
    rcx = v5550;

    // 0x180474c2f: shr rcx, 0x3c
    rcx = t202;

    // 0x180474c33: mov rax, rsi
    rax = v5550;

    // 0x180474c36: shr rax, 0x20
    rax = t203;

    // 0x180474c3a: shr rax, cl
    rax = t204;

    // 0x180474c47: mov r8, rbx
    r8 = v5541;

    // 0x180474c4a: xor r8, rdi
    r8 = t205;

    // 0x180474c4d: imul r8, rdi
    r8 = t206;

    // 0x180474c51: mov rcx, r8
    rcx = v5590;

    // 0x180474c54: shr rcx, 0x3c
    rcx = t207;

    // 0x180474c58: mov r10, r8
    r10 = v5590;

    // 0x180474c5b: shr r10, 0x20
    r10 = t208;

    // 0x180474c5f: shr r10, cl
    r10 = t209;

    // 0x180474c62: xor rax, rsi
    rax = t210;

    // 0x180474c65: imul rax, rdx
    rax = t211;

    // 0x180474c69: xor r10, r8
    r10 = t212;

    // 0x180474c6c: imul r10, rdi
    r10 = t213;

    // 0x180474c70: or r11d, r13d
    r11 = t214;

    // 0x180474c73: mov r9, qword ptr [rbp - 0x68]
    r9 = v4508;

    // 0x180474c77: imul r9d, r11d
    r9 = t215;

    // 0x180474c7b: xor r10, rax
    r10 = t216;

    // 0x180474c8d: sete dl
    rdx = t217;

    // 0x180474c96: setne r8b
    r8 = t218;

    // 0x180474cac: mov rsi, rbx
    rsi = v5541;

    // 0x180474caf: xor rsi, rdx
    rsi = t219;

    // 0x180474cb2: imul rsi, rdx
    rsi = t220;

    // 0x180474cb6: mov rcx, rsi
    rcx = v5717;

    // 0x180474cb9: shr rcx, 0x3c
    rcx = t221;

    // 0x180474cbd: mov rdi, rsi
    rdi = v5717;

    // 0x180474cc0: shr rdi, 0x20
    rdi = t222;

    // 0x180474cc4: shr rdi, cl
    rdi = t223;

    // 0x180474cc7: xor rdi, rsi
    rdi = t224;

    // 0x180474cca: imul rdi, rdx
    rdi = t225;

    // 0x180474cce: xor rdi, rax
    rdi = t226;

    // 0x180474cdb: xor rcx, rdi
    rcx = t227;

    // 0x180474ce5: setne r10b
    r10 = t228;

    // 0x180474cf7: mov rsi, rbx
    rsi = v5541;

    // 0x180474cfa: xor rsi, rdx
    rsi = t229;

    // 0x180474cfd: imul rsi, rdx
    rsi = t230;

    // 0x180474d01: mov rcx, rsi
    rcx = v5801;

    // 0x180474d04: shr rcx, 0x3c
    rcx = t231;

    // 0x180474d08: mov rdi, rsi
    rdi = v5801;

    // 0x180474d0b: shr rdi, 0x20
    rdi = t232;

    // 0x180474d0f: shr rdi, cl
    rdi = t233;

    // 0x180474d12: xor rdi, rsi
    rdi = t234;

    // 0x180474d15: imul rdi, rdx
    rdi = t235;

    // 0x180474d19: xor rdi, rax
    rdi = t236;

    // 0x180474d1c: mov eax, r10d
    rax = t237;

    // 0x180474d1f: or al, r8b
    rax = t238;

    // 0x180474d2c: xor rcx, rdi
    rcx = t239;

    // 0x180474d36: setne dl
    rdx = t240;

    // 0x180474d3c: mov ecx, r14d
    rcx = t89;

    // 0x180474d3f: and ecx, 0x3f
    rcx = t241;

    // 0x180474d42: imul ecx, r11d
    rcx = t242;

    // 0x180474d46: or al, dl
    rax = t243;

    // 0x180474d4d: mov rsi, r9
    rsi = v5652;

    // 0x180474d50: sub edx, esi
    rdx = t244;

    // 0x180474d57: and edx, edi
    rdx = t245;

    // 0x180474d59: sub r15d, esi
    r15 = t246;

    // 0x180474d5e: and r15d, edi
    r15 = t247;

    // 0x180474d67: setne sil
    rsi = t248;

    // 0x180474d6b: add ecx, esi
    rcx = t249;

    // 0x180474d70: mov edx, ecx
    rdx = t249;

    // 0x180474d72: sbb edx, 0
    rdx = t250;

    // 0x180474d75: neg edx
    rdx = t251;

    // 0x180474d7b: neg ecx
    rcx = t252;

    // 0x180474d7d: setne dil
    rdi = t253;

    // 0x180474d81: sete bl
    rbx = t254;

    // 0x180474d84: and ebx, esi
    rbx = t255;

    // 0x180474d86: or ebx, edi
    rbx = t256;

    // 0x180474d8a: lea ecx, [r9 + 0x3ff8924]
    rcx = t257;

    // 0x180474d91: sbb bx, 0
    rbx = t258;

    // 0x180474d95: neg ebx
    rbx = t259;

    // 0x180474d9d: and ebx, r10d
    rbx = t260;

    // 0x180474da0: shr ebx, 0xf
    rbx = t261;

    // 0x180474da9: mov edx, ebx
    rdx = t261;

    // 0x180474dab: xor dl, 1
    rdx = t262;

    // 0x180474dae: movzx esi, al
    rsi = t263;

    // 0x180474db1: movzx eax, dl
    rax = t264;

    // 0x180474dba: and esi, eax
    rsi = t265;

    // 0x180474dbc: imul esi, ecx
    rsi = t266;

    // 0x180474dbf: lea ecx, [rsi + 0x803f]
    rcx = t267;

    // 0x180474dc5: add esi, 0x17fff
    rsi = t268;

    // 0x180474dcb: mov rdi, rsi
    rdi = v6131;

    // 0x180474dda: mov eax, ecx
    rax = t267;

    // 0x180474ddc: or eax, edx
    rax = t269;

    // 0x180474dde: sub esi, eax
    rsi = t270;

    // 0x180474de0: mov r9, rsi
    r9 = v6165;

    // 0x180474de7: sub eax, ecx
    rax = t271;

    // 0x180474de9: and ecx, r8d
    rcx = t272;

    // 0x180474df7: mov esi, edi
    rsi = t268;

    // 0x180474df9: and esi, ecx
    rsi = t273;

    // 0x180474dfb: lea edi, [rax + 0x30241]
    rdi = t274;

    // 0x180474e01: and edi, ecx
    rdi = t275;

    // 0x180474e03: add eax, 0x30040
    rax = t276;

    // 0x180474e0a: and eax, ecx
    rax = t277;

    // 0x180474e0c: setne bl
    rbx = t278;

    // 0x180474e0f: and ecx, r9d
    rcx = t279;

    // 0x180474e17: seta r8b
    r8 = t280;

    // 0x180474e1d: adc bx, 0
    rbx = t281;

    // 0x180474e23: adc r8w, 0
    r8 = t282;

    // 0x180474e28: sub r8d, ebx
    r8 = t283;

    // 0x180474e2b: and r8d, r10d
    r8 = t284;

    // 0x180474e2e: shr r8d, 0xd
    r8 = t285;

    // 0x180474e32: or r8d, dword ptr [rbp - 0x10]
    r8 = t285;

    // 0x180474e3e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3787;

    // 0x180474e6f: imul rdx, qword ptr [rbp - 0x90]
    rdx = t286;

    // 0x180474e81: mov rsi, rdx
    rsi = v6415;

    // 0x180474e84: xor rsi, rax
    rsi = t287;

    // 0x180474e87: imul rsi, rax
    rsi = t288;

    // 0x180474e8b: mov rcx, rsi
    rcx = v6430;

    // 0x180474e8e: shr rcx, 0x3c
    rcx = t289;

    // 0x180474e92: mov r8, rsi
    r8 = v6430;

    // 0x180474e95: shr r8, 0x20
    r8 = t290;

    // 0x180474e99: shr r8, cl
    r8 = t291;

    // 0x180474e9c: xor r8, rsi
    r8 = t292;

    // 0x180474ea9: mov r9, rdx
    r9 = v6415;

    // 0x180474eac: xor r9, rdi
    r9 = t293;

    // 0x180474eaf: imul r9, rdi
    r9 = t294;

    // 0x180474eb3: mov rcx, r9
    rcx = v6477;

    // 0x180474eb6: shr rcx, 0x3c
    rcx = t295;

    // 0x180474eba: mov rsi, r9
    rsi = v6477;

    // 0x180474ebd: shr rsi, 0x20
    rsi = t296;

    // 0x180474ec1: shr rsi, cl
    rsi = t297;

    // 0x180474ec4: imul r8, rax
    r8 = t298;

    // 0x180474ec8: xor rsi, r9
    rsi = t299;

    // 0x180474ecb: imul rsi, rdi
    rsi = t300;

    // 0x180474ecf: xor rsi, r8
    rsi = t301;

    // 0x180474edc: mov rdi, rdx
    rdi = v6415;

    // 0x180474edf: xor rdi, rax
    rdi = t302;

    // 0x180474ee2: imul rdi, rax
    rdi = t303;

    // 0x180474ee6: mov rcx, rdi
    rcx = v6539;

    // 0x180474ee9: shr rcx, 0x3c
    rcx = t304;

    // 0x180474eed: mov r9, rdi
    r9 = v6539;

    // 0x180474ef0: shr r9, 0x20
    r9 = t305;

    // 0x180474ef4: shr r9, cl
    r9 = t306;

    // 0x180474f01: xor rcx, rsi
    rcx = t307;

    // 0x180474f04: xor r9, rdi
    r9 = t308;

    // 0x180474f07: imul r9, rax
    r9 = t309;

    // 0x180474f0b: xor r9, r8
    r9 = t310;

    // 0x180474f18: xor rax, r9
    rax = t311;

    // 0x180474f1b: or rax, rcx
    rax = t312;

    // 0x180474f28: xor rdx, rsi
    rdx = t313;

    // 0x180474f2b: imul rdx, rsi
    rdx = t314;

    // 0x180474f2f: mov rcx, rdx
    rcx = v6620;

    // 0x180474f32: shr rcx, 0x3c
    rcx = t315;

    // 0x180474f36: mov rdi, rdx
    rdi = v6620;

    // 0x180474f39: shr rdi, 0x20
    rdi = t316;

    // 0x180474f3d: shr rdi, cl
    rdi = t317;

    // 0x180474f40: xor rdi, rdx
    rdi = t318;

    // 0x180474f43: imul rdi, rsi
    rdi = t319;

    // 0x180474f47: xor rdi, r8
    rdi = t320;

    // 0x180474f54: xor rcx, rdi
    rcx = t321;

    // 0x180474f57: or rcx, rax
    rcx = t322;

    // 0x180474f5f: setne cl
    rcx = t323;

    // 0x180474f6b: mov rax, qword ptr [rbp - 0x48]
    rax = v3494;

    // 0x180474f84: sub rax, rdx
    rax = v6720;

    // 0x180474f9c: imul rax, qword ptr [rbp - 0x130]
    rax = t324;

    // 0x180474fa4: mov r10, rax
    r10 = v6747;

    // 0x180474fa7: shr r10, 0x18
    r10 = t325;

    // 0x180474fab: lea r14d, [rax + 0x3f]
    r14 = t326;

    // 0x180474faf: mov rsi, rax
    rsi = v6747;

    // 0x180474fb7: mov eax, r14d
    rax = t326;

    // 0x180474fba: and eax, ebx
    rax = t327;

    // 0x180474fc2: setb r8b
    r8 = t328;

    // 0x180474fc6: lea ecx, [r8 + r10]
    rcx = t329;

    // 0x180474fcd: mov edx, ecx
    rdx = t329;

    // 0x180474fcf: and edx, ebx
    rdx = t330;

    // 0x180474fd1: sete r12b
    r12 = t331;

    // 0x180474fd5: and r12d, r8d
    r12 = t332;

    // 0x180474fd8: lea edi, [rsi - 1]
    rdi = t333;

    // 0x180474fe3: mov r9d, edi
    r9 = t333;

    // 0x180474fe6: and r9d, ebx
    r9 = t334;

    // 0x180474fee: seta dil
    rdi = t335;

    // 0x180474ff2: lea r15d, [rdi + rcx]
    r15 = t336;

    // 0x180474ff6: dec r15d
    r15 = t337;

    // 0x180474ff9: mov r13d, ecx
    r13 = t329;

    // 0x180474ffc: add r13d, edi
    r13 = t338;

    // 0x180474fff: and r15d, ebx
    r15 = t339;

    // 0x180475005: seta al
    rax = t340;

    // 0x180475008: mov ecx, edi
    rcx = t341;

    // 0x18047500a: or cl, al
    rcx = t342;

    // 0x18047500f: neg esi
    rsi = t343;

    // 0x180475013: and esi, ebx
    rsi = t344;

    // 0x180475015: setne dl
    rdx = t345;

    // 0x180475018: add r10d, edx
    r10 = t346;

    // 0x18047501b: neg r10d
    r10 = t347;

    // 0x180475023: and r10d, ebx
    r10 = t348;

    // 0x180475026: setne cl
    rcx = t349;

    // 0x180475029: sete r11b
    r11 = t350;

    // 0x18047502d: and r11d, edx
    r11 = t351;

    // 0x180475030: or r11d, ecx
    r11 = t352;

    // 0x180475033: or r14d, 0xffffffc0
    r14 = t353;

    // 0x180475037: mov rax, qword ptr [rbp - 0x10]
    rax = v6825;

    // 0x18047503b: sub eax, r14d
    rax = t354;

    // 0x18047503e: not r14d
    r14 = t355;

    // 0x180475046: seta cl
    rcx = t356;

    // 0x180475049: and eax, ebx
    rax = t357;

    // 0x180475054: seta sil
    rsi = t358;

    // 0x180475058: add r8d, edi
    r8 = t359;

    // 0x18047505b: mov edi, ecx
    rdi = t360;

    // 0x18047505d: sub edi, esi
    rdi = t361;

    // 0x18047505f: add r8d, edi
    r8 = t362;

    // 0x180475062: sub r8d, edx
    r8 = t363;

    // 0x180475065: mov edx, r8d
    rdx = t363;

    // 0x180475068: and edx, ebx
    rdx = t364;

    // 0x18047506f: seta dil
    rdi = t365;

    // 0x180475073: sub r13d, esi
    r13 = t366;

    // 0x18047507d: and ebx, r13d
    rbx = t367;

    // 0x180475080: lea edx, [rcx + r13]
    rdx = t368;

    // 0x18047508d: sete r9b
    r9 = t369;

    // 0x180475091: and r9d, ecx
    r9 = t370;

    // 0x180475094: or r9d, edi
    r9 = t371;

    // 0x18047509a: seta cl
    rcx = t372;

    // 0x18047509d: or sil, cl
    rsi = t373;

    // 0x1804750a0: movzx eax, sil
    rax = t374;

    // 0x1804750a4: movzx ecx, byte ptr [rbp - 0x30]
    rcx = t375;

    // 0x1804750a8: sub ecx, eax
    rcx = t376;

    // 0x1804750b1: lea eax, [rcx + r12]
    rax = t377;

    // 0x1804750b5: sub eax, r11d
    rax = t378;

    // 0x1804750b8: add eax, r9d
    rax = t379;

    // 0x1804750bb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6763;

    // 0x1804750bf: mov rdx, rcx
    rdx = v7286;

    // 0x1804750c2: shr rdx, 0x30
    rdx = t380;

    // 0x1804750c6: add edx, r12d
    rdx = t381;

    // 0x1804750c9: mov rsi, rdx
    rsi = v7298;

    // 0x1804750d3: shl r8, 0x18
    r8 = t382;

    // 0x1804750d7: or r14, r8
    r14 = t383;

    // 0x1804750e4: and r9, r14
    r9 = t384;

    // 0x1804750e7: mov edx, eax
    rdx = t379;

    // 0x1804750e9: shl rax, 0x30
    rax = t385;

    // 0x1804750ed: or r9, rax
    r9 = t386;

    // 0x1804750f6: and edx, r11d
    rdx = t387;

    // 0x1804750f9: shr edx, 0xf
    rdx = t388;

    // 0x1804750fc: mov r8, rcx
    r8 = v7286;

    // 0x1804750ff: shr r8, 0x3f
    r8 = t389;

    // 0x180475103: and r11d, esi
    r11 = t390;

    // 0x180475106: shr r11d, 0xf
    r11 = t391;

    // 0x18047510a: xor r8b, r11b
    r8 = t392;

    // 0x18047510d: mov ebx, r11d
    rbx = t391;

    // 0x180475110: xor bl, dl
    rbx = t393;

    // 0x180475112: and bl, r8b
    rbx = t394;

    // 0x18047511f: mov rdi, r9
    rdi = v7351;

    // 0x180475122: xor rdi, rax
    rdi = t395;

    // 0x180475125: imul rdi, rax
    rdi = t396;

    // 0x180475129: mov rcx, rdi
    rcx = v7435;

    // 0x18047512c: shr rcx, 0x3c
    rcx = t397;

    // 0x180475130: mov rsi, rdi
    rsi = v7435;

    // 0x180475133: shr rsi, 0x20
    rsi = t398;

    // 0x180475137: shr rsi, cl
    rsi = t399;

    // 0x18047513a: xor bl, dl
    rbx = t400;

    // 0x18047513c: xor rsi, rdi
    rsi = t401;

    // 0x18047513f: imul rsi, rax
    rsi = t402;

    // 0x18047514d: mov rdi, r9
    rdi = v7351;

    // 0x180475150: xor rdi, rdx
    rdi = t403;

    // 0x180475153: imul rdi, rdx
    rdi = t404;

    // 0x180475157: mov rcx, rdi
    rcx = v7493;

    // 0x18047515a: shr rcx, 0x3c
    rcx = t405;

    // 0x18047515e: mov rax, rdi
    rax = v7493;

    // 0x180475161: shr rax, 0x20
    rax = t406;

    // 0x180475165: shr rax, cl
    rax = t407;

    // 0x180475168: xor rax, rdi
    rax = t408;

    // 0x18047516b: imul rax, rdx
    rax = t409;

    // 0x18047516f: xor rsi, rax
    rsi = t410;

    // 0x18047517c: xor rdx, rsi
    rdx = t411;

    // 0x180475189: mov rdi, r9
    rdi = v7351;

    // 0x18047518c: xor rdi, rsi
    rdi = t412;

    // 0x18047518f: imul rdi, rsi
    rdi = t413;

    // 0x180475193: mov rcx, rdi
    rcx = v7560;

    // 0x180475196: shr rcx, 0x3c
    rcx = t414;

    // 0x18047519a: mov r10, rdi
    r10 = v7560;

    // 0x18047519d: shr r10, 0x20
    r10 = t415;

    // 0x1804751a1: shr r10, cl
    r10 = t416;

    // 0x1804751a4: xor r10, rdi
    r10 = t417;

    // 0x1804751a7: imul r10, rsi
    r10 = t418;

    // 0x1804751ab: xor r10, rax
    r10 = t419;

    // 0x1804751b8: xor rsi, r10
    rsi = t420;

    // 0x1804751c5: xor r9, rdi
    r9 = t421;

    // 0x1804751c8: imul r9, rdi
    r9 = t422;

    // 0x1804751cc: mov rcx, r9
    rcx = v7625;

    // 0x1804751cf: shr rcx, 0x3c
    rcx = t423;

    // 0x1804751d3: mov r10, r9
    r10 = v7625;

    // 0x1804751d6: shr r10, 0x20
    r10 = t424;

    // 0x1804751da: shr r10, cl
    r10 = t425;

    // 0x1804751dd: or rsi, rdx
    rsi = t426;

    // 0x1804751e0: xor r10, r9
    r10 = t427;

    // 0x1804751e3: imul r10, rdi
    r10 = t428;

    // 0x1804751e7: xor r10, rax
    r10 = t429;

    // 0x1804751f4: xor rax, r10
    rax = t430;

    // 0x1804751f7: or rax, rsi
    rax = t431;

    // 0x1804751fa: not bl
    rbx = t432;

    // 0x1804751fc: setne al
    rax = t433;

    // 0x1804751ff: and al, bl
    rax = t434;

    // 0x180475201: xor r11b, al
    r11 = t435;

    // 0x180475204: and r11b, r8b
    r11 = t436;

    // 0x180475207: xor r11b, al
    r11 = t437;

    // 0x18047520a: movzx eax, r11b
    rax = t438;

    // 0x180475215: mov r12, qword ptr [rbp - 0x98]
    r12 = v6730;

    // 0x18047521c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6707;

    // 0x180475223: add rsi, r12
    rsi = v7749;

    // 0x180475230: sub rdi, rsi
    rdi = v7761;

    // 0x180475241: mov r14, qword ptr [rbp - 0x80]
    r14 = v2872;

    // 0x180475248: seta bl
    rbx = t439;

    // 0x18047524b: add rsi, rdi
    rsi = v7771;

    // 0x180475258: mov r8, qword ptr [rbp - 0x90]
    r8 = v2870;

    // 0x18047525f: mov rdx, r8
    rdx = v7799;

    // 0x180475262: xor rdx, rax
    rdx = t440;

    // 0x180475265: imul rdx, rax
    rdx = t441;

    // 0x180475269: mov rcx, rdx
    rcx = v7810;

    // 0x18047526c: shr rcx, 0x3c
    rcx = t442;

    // 0x180475270: mov r10, rdx
    r10 = v7810;

    // 0x180475273: shr r10, 0x20
    r10 = t443;

    // 0x180475277: shr r10, cl
    r10 = t444;

    // 0x180475284: sub r9, rsi
    r9 = v7839;

    // 0x180475287: xor r10, rdx
    r10 = t445;

    // 0x18047528a: imul r10, rax
    r10 = t446;

    // 0x180475298: mov rsi, r8
    rsi = v7799;

    // 0x18047529b: xor rsi, rdx
    rsi = t447;

    // 0x18047529e: imul rsi, rdx
    rsi = t448;

    // 0x1804752a2: mov rcx, rsi
    rcx = v7871;

    // 0x1804752a5: shr rcx, 0x3c
    rcx = t449;

    // 0x1804752a9: mov rax, rsi
    rax = v7871;

    // 0x1804752ac: shr rax, 0x20
    rax = t450;

    // 0x1804752b0: shr rax, cl
    rax = t451;

    // 0x1804752b3: xor rax, rsi
    rax = t452;

    // 0x1804752b6: imul rax, rdx
    rax = t453;

    // 0x1804752ba: xor rax, r10
    rax = t454;

    // 0x1804752c7: mov rsi, r8
    rsi = v7799;

    // 0x1804752ca: mov r11, r8
    r11 = v7799;

    // 0x1804752cd: xor rsi, rdx
    rsi = t455;

    // 0x1804752d0: imul rsi, rdx
    rsi = t456;

    // 0x1804752d4: mov rcx, rsi
    rcx = v7931;

    // 0x1804752d7: shr rcx, 0x3c
    rcx = t457;

    // 0x1804752db: mov r8, rsi
    r8 = v7931;

    // 0x1804752de: shr r8, 0x20
    r8 = t458;

    // 0x1804752e2: shr r8, cl
    r8 = t459;

    // 0x1804752ef: xor rcx, rax
    rcx = t460;

    // 0x1804752f2: xor r8, rsi
    r8 = t461;

    // 0x1804752f5: imul r8, rdx
    r8 = t462;

    // 0x1804752f9: xor r8, r10
    r8 = t463;

    // 0x180475306: xor rax, r8
    rax = t464;

    // 0x180475316: or rax, rcx
    rax = t465;

    // 0x180475319: sete al
    rax = t466;

    // 0x180475326: mov r14, r11
    r14 = v7922;

    // 0x180475329: mov rsi, r11
    rsi = v7922;

    // 0x18047532c: xor rsi, rdx
    rsi = t467;

    // 0x18047532f: imul rsi, rdx
    rsi = t468;

    // 0x180475333: mov rcx, rsi
    rcx = v8033;

    // 0x180475336: shr rcx, 0x3c
    rcx = t469;

    // 0x18047533a: mov r11, rsi
    r11 = v8033;

    // 0x18047533d: shr r11, 0x20
    r11 = t470;

    // 0x180475341: shr r11, cl
    r11 = t471;

    // 0x180475344: xor r11, rsi
    r11 = t472;

    // 0x180475347: imul r11, rdx
    r11 = t473;

    // 0x18047534b: and al, bl
    rax = t474;

    // 0x18047534d: xor r11, r10
    r11 = t475;

    // 0x180475360: sete r13b
    r13 = t476;

    // 0x180475374: mov rsi, r14
    rsi = v8022;

    // 0x180475377: xor rsi, rax
    rsi = t477;

    // 0x18047537a: imul rsi, rax
    rsi = t478;

    // 0x18047537e: mov rcx, rsi
    rcx = v8126;

    // 0x180475381: shr rcx, 0x3c
    rcx = t479;

    // 0x180475385: mov rdx, rsi
    rdx = v8126;

    // 0x180475388: shr rdx, 0x20
    rdx = t480;

    // 0x18047538c: shr rdx, cl
    rdx = t481;

    // 0x18047538f: xor rdx, rsi
    rdx = t482;

    // 0x180475392: imul rdx, rax
    rdx = t483;

    // 0x180475396: xor rdx, r10
    rdx = t484;

    // 0x180475399: mov rax, rdx
    rax = v8166;

    // 0x18047539c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3494;

    // 0x1804753a0: sub rax, rsi
    rax = v8173;

    // 0x1804753a3: mov r11, qword ptr [rbp - 0x20]
    r11 = v6368;

    // 0x1804753a7: sub rax, r11
    rax = v8177;

    // 0x1804753aa: sub rax, r12
    rax = v8187;

    // 0x1804753ad: sub rax, rdi
    rax = v8195;

    // 0x1804753b0: sub rax, r9
    rax = v8203;

    // 0x1804753bd: add rcx, rax
    rcx = t485;

    // 0x1804753c0: mov r10, qword ptr [rbp - 0x110]
    r10 = v2792;

    // 0x1804753c7: mov rax, rsi
    rax = v8175;

    // 0x1804753ca: add rax, r10
    rax = v8229;

    // 0x1804753cd: add rax, r11
    rax = v8233;

    // 0x1804753d0: add rax, r12
    rax = v8241;

    // 0x1804753d3: add rax, rdi
    rax = v8249;

    // 0x1804753d6: add rax, r9
    rax = v8257;

    // 0x1804753ea: add rsi, rcx
    rsi = v8275;

    // 0x1804753f6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6131;

    // 0x1804753fd: and ecx, eax
    rcx = t486;

    // 0x1804753ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v6165;

    // 0x180475403: and r11d, eax
    r11 = t487;

    // 0x180475408: mov r14d, dword ptr [rbp - 0xb8]
    r14 = t272;

    // 0x180475412: mov rsi, rcx
    rsi = v8311;

    // 0x180475415: seta al
    rax = t488;

    // 0x18047541d: seta cl
    rcx = t489;

    // 0x180475420: mov esi, eax
    rsi = t490;

    // 0x180475422: sub esi, ecx
    rsi = t491;

    // 0x180475424: mov rdi, rsi
    rdi = v8370;

    // 0x180475427: shl rdi, 0x1a
    rdi = t492;

    // 0x18047542b: or r11, rdi
    r11 = t493;

    // 0x18047542e: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4436;

    // 0x180475435: or r9, qword ptr [rbp - 0x100]
    r9 = t494;

    // 0x18047543e: or r9, qword ptr [rbp - 0x108]
    r9 = t495;

    // 0x180475445: setne dil
    rdi = t496;

    // 0x180475449: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5482;

    // 0x180475450: not r9b
    r9 = t497;

    // 0x180475453: movzx ebx, r9b
    rbx = t498;

    // 0x180475457: and ebx, edi
    rbx = t499;

    // 0x18047545b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5860;

    // 0x180475462: or r9, qword ptr [rbp - 0xd0]
    r9 = t500;

    // 0x180475469: sete dil
    rdi = t501;

    // 0x18047546d: mov r9d, dword ptr [rbp - 0xe0]
    r9 = t502;

    // 0x180475474: and r9d, edi
    r9 = t503;

    // 0x180475477: or ebx, dword ptr [rbp - 0xc0]
    rbx = t504;

    // 0x18047547d: or ebx, r9d
    rbx = t505;

    // 0x180475480: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4595;

    // 0x180475484: imul ebx, edi
    rbx = t506;

    // 0x180475487: sub edi, ebx
    rdi = t507;

    // 0x180475489: mov r9, rdi
    r9 = v8488;

    // 0x180475492: setb dil
    rdi = t508;

    // 0x180475496: add edi, r9d
    rdi = t509;

    // 0x180475499: and edi, 0x3f
    rdi = t510;

    // 0x18047549c: add eax, edi
    rax = t511;

    // 0x1804754a2: seta bl
    rbx = t512;

    // 0x1804754a7: mov r9d, ecx
    r9 = t513;

    // 0x1804754aa: add r9d, edi
    r9 = t514;

    // 0x1804754ad: sete sil
    rsi = t515;

    // 0x1804754b1: and esi, ecx
    rsi = t516;

    // 0x1804754b3: or esi, ebx
    rsi = t517;

    // 0x1804754b7: sbb si, 0
    rsi = t518;

    // 0x1804754bb: mov rdi, r11
    rdi = v8387;

    // 0x1804754c8: and rdi, rax
    rdi = t519;

    // 0x1804754cb: neg esi
    rsi = t520;

    // 0x1804754cd: shl rsi, 0x34
    rsi = t521;

    // 0x1804754d1: or rdi, rsi
    rdi = t522;

    // 0x1804754de: imul rax, rdi
    rax = t523;

    // 0x1804754e2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2818;

    // 0x1804754e9: sub rax, rcx
    rax = t524;

    // 0x1804754f1: sub rdi, rcx
    rdi = t525;

    // 0x1804754f4: sub rdi, rax
    rdi = v8665;

    // 0x1804754f7: mov r9, qword ptr [rbp - 0x50]
    r9 = v6348;

    // 0x1804754ff: add rdi, rax
    rdi = v8661;

    // 0x180475506: mov rdi, r10
    rdi = v8229;

    // 0x180475509: mov r10, qword ptr [rbp - 0x128]
    r10 = v3311;

    // 0x180475513: mov rax, qword ptr [rbp - 0x40]
    rax = v2831;

    // 0x180475548: sub rdi, rsi
    rdi = v8706;

    // 0x180475558: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v6687;

    // 0x180475563: add rax, rsi
    rax = v8734;

    // 0x180475577: sub rsi, rax
    rsi = v8802;

    // 0x180475586: sub rcx, rax
    rcx = v8720;

    // 0x180475589: mov rax, rcx
    rax = v8827;

    // 0x18047558c: sub rax, rsi
    rax = v8835;

    // 0x180475592: add rcx, rdx
    rcx = t526;

    // 0x1804755a0: sub rcx, rsi
    rcx = v8853;

    // 0x1804755a3: sub rcx, rax
    rcx = v8876;

    // 0x1804755b0: add rax, rcx
    rax = t527;

    // 0x1804755b3: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3462;

    // 0x1804755b7: mov rcx, rbx
    rcx = v8902;

    // 0x1804755ba: or rcx, r15
    rcx = v8005;

    // 0x1804755bd: or rcx, r13
    rcx = v8108;

    // 0x1804755cf: or r13, r15
    r13 = v8005;

    // 0x1804755e3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2872;

    // 0x180475601: mov r9, qword ptr [rbp - 0x130]
    r9 = v2857;

    // 0x180475608: imul rax, r9
    rax = t528;

    // 0x18047560c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3015;

    // 0x180475613: sub rax, rdi
    rax = t529;

    // 0x18047561a: mov rdx, r15
    rdx = v8977;

    // 0x180475620: lea r14, [rax + rdi]
    r14 = v8993;

    // 0x180475624: sub rdx, rax
    rdx = v9009;

    // 0x180475631: imul rax, qword ptr [rbp - 0x58]
    rax = t530;

    // 0x180475636: sub rax, qword ptr [rbp - 0x88]
    rax = v9029;

    // 0x180475647: add rsi, rax
    rsi = t531;

    // 0x18047564a: mov rax, qword ptr [rbp - 0xe8]
    rax = v7158;

    // 0x180475651: shl rax, 0x18
    rax = t532;

    // 0x180475655: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7056;

    // 0x180475659: or rdi, rax
    rdi = t533;

    // 0x18047565c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7298;

    // 0x180475663: add r8d, dword ptr [rbp - 0xf0]
    r8 = t534;

    // 0x180475674: and rax, rdi
    rax = t535;

    // 0x180475677: shl r8, 0x30
    r8 = t536;

    // 0x18047567b: or rax, r8
    rax = t537;

    // 0x180475688: imul rdi, rax
    rdi = t538;

    // 0x18047569a: imul rdi, rax
    rdi = t539;

    // 0x1804756ac: mov rdi, r10
    rdi = v8710;

    // 0x1804756b6: mov r13, rax
    r13 = v9149;

    // 0x1804756d0: mov r8, qword ptr [rbp - 0x118]
    r8 = v3427;

    // 0x1804756db: mov r10, rcx
    r10 = v9168;

    // 0x1804756de: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x1804756e2: add r10, rcx
    r10 = v9174;

    // 0x1804756ec: mov r10, rcx
    r10 = v9174;

    // 0x1804756ef: mov rcx, rdi
    rcx = v9139;

    // 0x180475706: sub rax, r13
    rax = v9218;

    // 0x180475716: mov r11, qword ptr [rbp - 0x50]
    r11 = v6348;

    // 0x180475725: add rcx, r13
    rcx = v9197;

    // 0x18047572f: lea rax, [rcx + r10]
    rax = v9272;

    // 0x180475740: mov rcx, r12
    rcx = v8777;

    // 0x18047574e: add rax, r10
    rax = v9291;

    // 0x18047577b: mov rax, qword ptr [rbp - 0x18]
    rax = v6763;

    // 0x180475786: sub rax, r14
    rax = t540;

    // 0x180475789: sub rax, rdx
    rax = v9383;

    // 0x18047579e: imul r10, r9
    r10 = t541;

    // 0x1804757a2: sub r10, r14
    r10 = t542;

    // 0x1804757a5: sub r10, rdx
    r10 = v9420;

    // 0x1804757a8: sub r10, rax
    r10 = v9428;

    // 0x1804757ab: mov r8, qword ptr [rbp - 0x30]
    r8 = v7731;

    // 0x1804757b3: mov rdi, rcx
    rdi = v9303;

    // 0x1804757b6: mov rdx, rcx
    rdx = v9303;

    // 0x1804757b9: mov rax, qword ptr [rbp - 0x158]
    rax = v2943;

    // 0x1804757e7: add rcx, r13
    rcx = v9479;

    // 0x1804757f5: mov rcx, rbx
    rcx = v8902;

    // 0x1804757f8: mov rdi, rbx
    rdi = v8902;

    // 0x1804757fb: mov rax, qword ptr [rbp - 0x150]
    rax = v3041;

    // 0x18047581b: mov r14, r15
    r14 = v8977;

    // 0x180475822: sub r15, rax
    r15 = v8977;

    // 0x180475825: add r15, rbx
    r15 = v9546;

    // 0x18047583a: sub rbx, r15
    rbx = v9529;

    // 0x18047583d: add rdi, rbx
    rdi = v9572;

    // 0x180475859: sub rbx, rdi
    rbx = v9572;

    // 0x18047585c: add r9, rbx
    r9 = v9609;

    // 0x180475875: mov r9, rcx
    r9 = v9506;

    // 0x180475878: mov rax, qword ptr [rbp - 0x88]
    rax = v3045;

    // 0x18047587f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5541;

    // 0x180475883: sub rcx, rax
    rcx = v9659;

    // 0x180475886: add rax, rsi
    rax = v9640;

    // 0x180475889: sub rcx, rsi
    rcx = v9661;

    // 0x18047588c: mov rdi, r11
    rdi = v9255;

    // 0x180475897: mov r11, qword ptr [rbp - 0x48]
    r11 = v9105;

    // 0x1804758a2: sub r11, rax
    r11 = v9702;

    // 0x1804758a5: sub r11, rcx
    r11 = v9715;

    // 0x1804758b0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9122;

    // 0x1804758b4: sub rsi, rax
    rsi = v9746;

    // 0x1804758b7: sub rsi, rcx
    rsi = v9748;

    // 0x1804758ba: sub rsi, r11
    rsi = v9756;

    // 0x1804758c5: mov rax, qword ptr [rbp - 0x10]
    rax = v9330;

    // 0x180475905: add rax, r12
    rax = v9838;

    // 0x180475913: sub r12, rax
    r12 = v9351;

    // 0x180475920: add rax, r12
    rax = v9871;

    // 0x18047592e: sub r12, rax
    r12 = v9863;

    // 0x18047593b: add rax, r12
    rax = v9904;

    // 0x180475949: sub r12, rax
    r12 = v9896;

    // 0x18047595d: add rax, r12
    rax = v9948;

    // 0x18047596b: or r8, rdx
    r8 = v9452;

    // 0x18047597c: mov rax, qword ptr [rbp - 0x58]
    rax = v5508;

    // 0x180475980: sub rax, rdi
    rax = t543;

    // 0x18047598d: add rdx, rax
    rdx = t544;

    // 0x180475990: mov al, byte ptr [rbp - 1]
    rax = t545;

    // 0x180475993: or al, byte ptr [rbp - 2]
    rax = t546;

    // 0x180475996: or al, byte ptr [rbp - 3]
    rax = t547;

    // 0x180475999: movzx r9d, al
    r9 = t548;

    // 0x18047599d: and r9d, dword ptr [rbp - 0x13c]
    r9 = t549;

    // 0x1804759a4: imul r9, rdx
    r9 = t550;

    // 0x1804759a8: lea rax, [r9 + rdi]
    rax = t551;

    // 0x1804759b6: imul rdx, rax
    rdx = t552;

    // 0x1804759ba: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v3002;

    // 0x1804759c1: sub rdx, r11
    rdx = t553;

    // 0x1804759ce: add rcx, rdx
    rcx = t554;

    // 0x1804759d1: mov rax, qword ptr [rbp - 0x138]
    rax = v2844;

    // 0x1804759d8: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3028;

    // 0x1804759df: sub rax, rsi
    rax = t555;

    // 0x1804759e2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3462;

    // 0x1804759ee: sub r14, rsi
    r14 = t556;

    // 0x1804759f1: add rsi, rdx
    rsi = v10071;

    // 0x1804759f8: sub r14, rdx
    r14 = v10091;

    // 0x1804759fb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6348;

    // 0x180475a03: add rdx, r14
    rdx = v10128;

    // 0x180475a06: sub rax, rdx
    rax = v10073;

    // 0x180475a09: mov rdx, r11
    rdx = v10049;

    // 0x180475a0c: sub rdi, r11
    rdi = t557;

    // 0x180475a0f: add rdi, r9
    rdi = t558;

    // 0x180475a12: sub rdi, rcx
    rdi = v10158;

    // 0x180475a1f: add r9, rdi
    r9 = t559;

    // 0x180475a22: mov r11, qword ptr [rbp - 0x148]
    r11 = v2818;

    // 0x180475a29: mov r12, qword ptr [rbp - 0x68]
    r12 = v8687;

    // 0x180475a2d: add r11, r12
    r11 = v10184;

    // 0x180475a45: imul rdi, rdx
    rdi = t560;

    // 0x180475a49: lea rax, [rcx + rdx]
    rax = v10148;

    // 0x180475a55: add rcx, r9
    rcx = v10230;

    // 0x180475a58: sub rdi, rcx
    rdi = v10213;

    // 0x180475a5f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2870;

    // 0x180475a66: mov rax, qword ptr [rbp - 0x40]
    rax = v8977;

    // 0x180475a6a: sub rax, rdx
    rax = t561;

    // 0x180475a7f: imul rsi, rdx
    rsi = t562;

    // 0x180475a83: sub rsi, rax
    rsi = v10283;

    // 0x180475a92: mov rax, qword ptr [rbp - 0xd0]
    rax = v8946;

    // 0x180475a99: or r8, rax
    r8 = v10326;

    // 0x180475aa3: add r12, r11
    r12 = v10188;

    // 0x180475aa6: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v2673;

    // 0x180475aad: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8287;

    // 0x180475ab8: mov r8, qword ptr [rbp - 0x130]
    r8 = v2857;

    // 0x180475abf: mov rdx, r8
    rdx = v10381;

    // 0x180475ac2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10099;

    // 0x180475ac6: sub rdx, rsi
    rdx = t563;

    // 0x180475ac9: mov r12, qword ptr [rbp - 0x138]
    r12 = v10196;

    // 0x180475ad0: sub rdx, r12
    rdx = v10387;

    // 0x180475ad3: sub rdx, r14
    rdx = v10397;

    // 0x180475ad6: add r14, rsi
    r14 = v10385;

    // 0x180475ad9: add r14, r12
    r14 = v10413;

    // 0x180475ae0: add r14, rdx
    r14 = v10421;

    // 0x180475ae7: mov rsi, r8
    rsi = v10381;

    // 0x180475aea: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9017;

    // 0x180475af1: sub rsi, rdx
    rsi = t564;

    // 0x180475af4: mov r8, qword ptr [rbp - 0x160]
    r8 = v9355;

    // 0x180475afb: add rdx, r8
    rdx = v10454;

    // 0x180475afe: sub rsi, r8
    rsi = v10456;

    // 0x180475b01: mov r8, qword ptr [rbp - 0x18]
    r8 = v9399;

    // 0x180475b05: add rdx, r8
    rdx = v10466;

    // 0x180475b08: sub rsi, r8
    rsi = v10474;

    // 0x180475b0b: add rdx, r10
    rdx = v10484;

    // 0x180475b0e: sub rsi, r10
    rsi = v10492;

    // 0x180475b11: mov r8, rax
    r8 = v10326;

    // 0x180475b18: add rsi, rdx
    rsi = v10500;

    // 0x180475b34: add rdx, qword ptr [rbp - 0x158]
    rdx = v2943;

    // 0x180475b3b: mov rax, qword ptr [rbp - 0x170]
    rax = v9491;

    // 0x180475b42: add rdx, rax
    rdx = v10555;

    // 0x180475b45: sub r13, rax
    r13 = v9479;

    // 0x180475b4c: add r13, rdx
    r13 = v10557;

    // 0x180475b60: mov r10, qword ptr [rbp - 0x80]
    r10 = v2872;

    // 0x180475b74: mov rdx, rsi
    rdx = v10609;

    // 0x180475b77: mov rax, qword ptr [rbp - 0x1d0]
    rax = v2989;

    // 0x180475b7e: sub rdx, rax
    rdx = t565;

    // 0x180475b85: add rdx, rax
    rdx = v10619;

    // 0x180475b8f: add r9, qword ptr [rbp - 0x58]
    r9 = v10217;

    // 0x180475b93: add rcx, rdi
    rcx = v10250;

    // 0x180475b96: add r9, rdi
    r9 = v10652;

    // 0x180475ba0: add r9, rcx
    r9 = v10668;

    // 0x180475baa: mov rax, qword ptr [rbp - 0x90]
    rax = v2870;

    // 0x180475bb1: sub rsi, rax
    rsi = t566;

    // 0x180475bb4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10266;

    // 0x180475bb8: add rax, rcx
    rax = v10707;

    // 0x180475bbb: sub rsi, rcx
    rsi = v10709;

    // 0x180475bbe: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10295;

    // 0x180475bc2: add rax, rcx
    rax = v10719;

    // 0x180475bc5: sub rsi, rcx
    rsi = v10727;

    // 0x180475bcc: mov rdx, r8
    rdx = v10516;

    // 0x180475bcf: add rsi, rax
    rsi = v10737;

    // 0x180475beb: add rax, qword ptr [rbp - 0x150]
    rax = v3041;

    // 0x180475bf2: add r15, rax
    r15 = v10784;

    // 0x180475bf5: add r15, qword ptr [rbp - 0x188]
    r15 = v9588;

    // 0x180475bfc: mov rax, qword ptr [rbp - 0x180]
    rax = v9625;

    // 0x180475c03: sub rbx, rax
    rbx = v9609;

    // 0x180475c06: add r15, rax
    r15 = v10808;

    // 0x180475c0d: add r15, rbx
    r15 = v10826;

    // 0x180475c17: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3043;

    // 0x180475c1e: mov rax, rcx
    rax = v10849;

    // 0x180475c21: and rax, 0xffffffffffffff00
    rax = t567;

    // 0x180475c27: add rax, qword ptr [rbp - 0x1b8]
    rax = v10853;

    // 0x180475c2e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9973;

    // 0x180475c32: or rsi, qword ptr [rbp - 0x50]
    rsi = v6348;

    // 0x180475c36: sub rcx, rax
    rcx = t568;

    // 0x180475c3d: add rsi, rax
    rsi = v10860;

    // 0x180475c47: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9687;

    // 0x180475c4b: mov rax, qword ptr [rbp - 0x190]
    rax = v9669;

    // 0x180475c52: add rax, rcx
    rax = v10908;

    // 0x180475c55: add rcx, qword ptr [rbp - 0x198]
    rcx = v9640;

    // 0x180475c5c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9731;

    // 0x180475c60: add rax, rsi
    rax = v10928;

    // 0x180475c63: add rcx, rsi
    rcx = v10928;

    // 0x180475c66: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9772;

    // 0x180475c6a: add rax, rsi
    rax = v10946;

    // 0x180475c6d: add rcx, rsi
    rcx = v10946;

    // 0x180475c77: add rcx, rax
    rcx = v10948;

    // 0x180475c95: sub rax, qword ptr [rbp - 0xd8]
    rax = v11004;

    // 0x180475c9c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9305;

    // 0x180475ca3: sub rax, rsi
    rax = v11012;

    // 0x180475ca6: mov r8, qword ptr [rbp - 0x10]
    r8 = v9789;

    // 0x180475caa: sub rax, r8
    rax = v11022;

    // 0x180475cad: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9257;

    // 0x180475cb4: sub rax, rdi
    rax = v11032;

    // 0x180475cc4: add rsi, qword ptr [rbp - 0x128]
    rsi = v9272;

    // 0x180475ccb: add rsi, rdi
    rsi = v11060;

    // 0x180475cce: add rsi, r8
    rsi = v11068;

    // 0x180475ce2: add rax, rcx
    rax = v11086;

    // 0x180475ce5: mov r12, r11
    r12 = v10355;

    // 0x180475cef: mov rax, qword ptr [rbp - 0xf8]
    rax = v8812;

    // 0x180475cf6: add rax, qword ptr [rbp - 0x110]
    rax = v8783;

    // 0x180475cfd: add rax, qword ptr [rbp - 0x100]
    rax = v8861;

    // 0x180475d04: mov rcx, rax
    rcx = v11129;

    // 0x180475d11: add rax, rcx
    rax = v11139;

    // 0x180475d14: add rax, qword ptr [rbp - 0xe0]
    rax = v11141;

    // 0x180475d2c: add rax, qword ptr [rbp - 0xb8]
    rax = v11168;

    // 0x180475d3a: mov rax, qword ptr [rbp - 0x108]
    rax = v8740;

    // 0x180475d41: add rax, qword ptr [rbp - 0xc0]
    rax = v11189;

    // 0x180475d4f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9958;

    // 0x180475d56: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9929;

    // 0x180475d5d: sub rcx, rsi
    rcx = v11212;

    // 0x180475d6a: add rax, rcx
    rax = v11222;

    // 0x180475d71: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9176;

    // 0x180475d78: add rcx, qword ptr [rbp - 0x88]
    rcx = v11236;

    // 0x180475d7f: add rcx, qword ptr [rbp - 0x118]
    rcx = v11238;

    // 0x180475d86: add rcx, qword ptr [rbp - 0xb0]
    rcx = v11246;

    // 0x180475d8d: add rcx, rsi
    rcx = v11254;

    // 0x180475d90: add rcx, rax
    rcx = v11262;

    // 0x180475dab: pop rbp
    rbp = v2057;

    // 0x1803b15f3: mov rsp, r12
    rsp = v11106;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10347;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10433;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10522;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10577;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10633;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10688;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10759;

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
    rax = v10830;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10889;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10976;

    // 0x180198963: mov rdi, rcx
    rdi = v11336;

    // 0x180198970: mov r8, rcx
    r8 = v11336;

    // 0x180198973: imul r8, rax
    r8 = t569;

    // 0x180198977: mov r14, r8
    r14 = v11474;

    // 0x18019897a: shr r14, 0x20
    r14 = t570;

    // 0x18019897e: mov rcx, r8
    rcx = v11474;

    // 0x180198981: shr rcx, 0x3c
    rcx = t571;

    // 0x180198985: shr r14, cl
    r14 = t572;

    // 0x180198988: mov rsi, rdx
    rsi = v11338;

    // 0x18019898b: xor r14, r8
    r14 = t573;

    // 0x18019898e: imul r14, rax
    r14 = t574;

    // 0x180198992: xor r14, rdi
    r14 = t575;

    // 0x18019899f: imul rax, r14
    rax = t576;

    // 0x1801989aa: neg rax
    rax = t577;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t578;

    // 0x1801989c6: neg rax
    rax = t579;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t580;

    // 0x1801989e2: neg rax
    rax = t581;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t582;

    // 0x180198a01: xor r8, rdi
    r8 = t583;

    // 0x180198a04: xor r8, rax
    r8 = t584;

    // 0x180198a11: imul rax, r14
    rax = t585;

    // 0x180198a1c: sub r9, rax
    r9 = t586;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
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
    *(uint8_t*)0x7fff001fee7f = t594;
    *(uint8_t*)0x7fff001fee7e = t595;
    *(uint8_t*)0x7fff001fee7d = t596;
    *(uint8_t*)0x7fff001fee7c = t597;
    *(uint8_t*)0x7fff001fee7b = t598;
    *(uint8_t*)0x7fff001fee7a = t599;
    *(uint8_t*)0x7fff001fee79 = t600;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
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
    *(uint8_t*)0x7fff001feebf = t608;
    *(uint8_t*)0x7fff001feebe = t609;
    *(uint8_t*)0x7fff001feebd = t610;
    *(uint8_t*)0x7fff001feebc = t611;
    *(uint8_t*)0x7fff001feebb = t612;
    *(uint8_t*)0x7fff001feeba = t613;
    *(uint8_t*)0x7fff001feeb9 = t614;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t615;
    *(uint8_t*)0x7fff001feec6 = t616;
    *(uint8_t*)0x7fff001feec5 = t617;
    *(uint8_t*)0x7fff001feec4 = t618;
    *(uint8_t*)0x7fff001feec3 = t619;
    *(uint8_t*)0x7fff001feec2 = t620;
    *(uint8_t*)0x7fff001feec1 = t621;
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
    *(uint8_t*)0x7fff001feee7 = t622;
    *(uint8_t*)0x7fff001feee6 = t623;
    *(uint8_t*)0x7fff001feee5 = t624;
    *(uint8_t*)0x7fff001feee4 = t625;
    *(uint8_t*)0x7fff001feee3 = t626;
    *(uint8_t*)0x7fff001feee2 = t627;
    *(uint8_t*)0x7fff001feee1 = t628;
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
    *(uint8_t*)0x7fff001feeff = t629;
    *(uint8_t*)0x7fff001feefe = t630;
    *(uint8_t*)0x7fff001feefd = t631;
    *(uint8_t*)0x7fff001feefc = t632;
    *(uint8_t*)0x7fff001feefb = t633;
    *(uint8_t*)0x7fff001feefa = t634;
    *(uint8_t*)0x7fff001feef9 = t635;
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
    *(uint8_t*)0x7fff001fef0f = t636;
    *(uint8_t*)0x7fff001fef0e = t637;
    *(uint8_t*)0x7fff001fef0d = t638;
    *(uint8_t*)0x7fff001fef0c = t639;
    *(uint8_t*)0x7fff001fef0b = t640;
    *(uint8_t*)0x7fff001fef0a = t641;
    *(uint8_t*)0x7fff001fef09 = t642;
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
    *(uint8_t*)0x7fff001fef37 = t643;
    *(uint8_t*)0x7fff001fef36 = t644;
    *(uint8_t*)0x7fff001fef35 = t645;
    *(uint8_t*)0x7fff001fef34 = t646;
    *(uint8_t*)0x7fff001fef33 = t647;
    *(uint8_t*)0x7fff001fef32 = t648;
    *(uint8_t*)0x7fff001fef31 = t649;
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
    *(uint8_t*)0x7fff001fef67 = t650;
    *(uint8_t*)0x7fff001fef66 = t651;
    *(uint8_t*)0x7fff001fef65 = t652;
    *(uint8_t*)0x7fff001fef64 = t653;
    *(uint8_t*)0x7fff001fef63 = t654;
    *(uint8_t*)0x7fff001fef62 = t655;
    *(uint8_t*)0x7fff001fef61 = t656;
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
    *(uint8_t*)0x7fff001fef7f = t657;
    *(uint8_t*)0x7fff001fef7e = t658;
    *(uint8_t*)0x7fff001fef7d = t659;
    *(uint8_t*)0x7fff001fef7c = t660;
    *(uint8_t*)0x7fff001fef7b = t661;
    *(uint8_t*)0x7fff001fef7a = t662;
    *(uint8_t*)0x7fff001fef79 = t663;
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
    *(uint8_t*)0x7fff001fefbf = t664;
    *(uint8_t*)0x7fff001fefbe = t665;
    *(uint8_t*)0x7fff001fefbd = t666;
    *(uint8_t*)0x7fff001fefbc = t667;
    *(uint8_t*)0x7fff001fefbb = t668;
    *(uint8_t*)0x7fff001fefba = t669;
    *(uint8_t*)0x7fff001fefb9 = t670;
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

    // 0x1803e0b41: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18001f690: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18001f6a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804743a1: push rbp
    *(uint8_t*)0x7fff001fee37 = t664;
    *(uint8_t*)0x7fff001fee36 = t665;
    *(uint8_t*)0x7fff001fee35 = t666;
    *(uint8_t*)0x7fff001fee34 = t667;
    *(uint8_t*)0x7fff001fee33 = t668;
    *(uint8_t*)0x7fff001fee32 = t669;
    *(uint8_t*)0x7fff001fee31 = t670;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804743b0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1804743bc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t671;
    *(uint8_t*)0x7fff001fee1e = t672;
    *(uint8_t*)0x7fff001fee1d = t673;
    *(uint8_t*)0x7fff001fee1c = t674;
    *(uint8_t*)0x7fff001fee1b = t675;
    *(uint8_t*)0x7fff001fee1a = t676;
    *(uint8_t*)0x7fff001fee19 = t677;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1804743c5: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t678;
    *(uint8_t*)0x7fff001fecee = t679;
    *(uint8_t*)0x7fff001feced = t680;
    *(uint8_t*)0x7fff001fecec = t681;
    *(uint8_t*)0x7fff001feceb = t682;
    *(uint8_t*)0x7fff001fecea = t683;
    *(uint8_t*)0x7fff001fece9 = t684;
    *(uint64_t*)0x7fff001fece8 = v2818;

    // 0x1804743d1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1804743da: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t685;
    *(uint8_t*)0x7fff001fecfe = t686;
    *(uint8_t*)0x7fff001fecfd = t687;
    *(uint8_t*)0x7fff001fecfc = t688;
    *(uint8_t*)0x7fff001fecfb = t689;
    *(uint8_t*)0x7fff001fecfa = t690;
    *(uint8_t*)0x7fff001fecf9 = t691;
    *(uint64_t*)0x7fff001fecf8 = v2844;

    // 0x1804743e9: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t692;
    *(uint8_t*)0x7fff001fed06 = t693;
    *(uint8_t*)0x7fff001fed05 = t694;
    *(uint8_t*)0x7fff001fed04 = t695;
    *(uint8_t*)0x7fff001fed03 = t696;
    *(uint8_t*)0x7fff001fed02 = t697;
    *(uint8_t*)0x7fff001fed01 = t698;
    *(uint64_t*)0x7fff001fed00 = v2857;

    // 0x180474419: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf9d1301d684c54b4;

    // 0x180474427: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t699;
    *(uint8_t*)0x7fff001feda6 = t700;
    *(uint8_t*)0x7fff001feda5 = t701;
    *(uint8_t*)0x7fff001feda4 = t702;
    *(uint8_t*)0x7fff001feda3 = t703;
    *(uint8_t*)0x7fff001feda2 = t704;
    *(uint8_t*)0x7fff001feda1 = t705;
    *(uint64_t*)0x7fff001feda0 = v2870;

    // 0x180474449: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2943;

    // 0x180474457: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2900;

    // 0x180474469: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t706;
    *(uint8_t*)0x7fff001fec66 = t707;
    *(uint8_t*)0x7fff001fec65 = t708;
    *(uint8_t*)0x7fff001fec64 = t709;
    *(uint8_t*)0x7fff001fec63 = t710;
    *(uint8_t*)0x7fff001fec62 = t711;
    *(uint8_t*)0x7fff001fec61 = t712;
    *(uint64_t*)0x7fff001fec60 = v2989;

    // 0x180474478: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t713;
    *(uint8_t*)0x7fff001fec76 = t714;
    *(uint8_t*)0x7fff001fec75 = t715;
    *(uint8_t*)0x7fff001fec74 = t716;
    *(uint8_t*)0x7fff001fec73 = t717;
    *(uint8_t*)0x7fff001fec72 = t718;
    *(uint8_t*)0x7fff001fec71 = t719;
    *(uint64_t*)0x7fff001fec70 = v3002;

    // 0x180474487: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3015;

    // 0x180474496: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t720;
    *(uint8_t*)0x7fff001fec6e = t721;
    *(uint8_t*)0x7fff001fec6d = t722;
    *(uint8_t*)0x7fff001fec6c = t723;
    *(uint8_t*)0x7fff001fec6b = t724;
    *(uint8_t*)0x7fff001fec6a = t725;
    *(uint8_t*)0x7fff001fec69 = t726;
    *(uint64_t*)0x7fff001fec68 = v3028;

    // 0x1804744b5: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3045;

    // 0x180474561: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3066;

    // 0x1804745a7: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v3311;

    // 0x1804745fd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x41f0c2df5350152b;

    // 0x18047460a: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3427;

    // 0x180474615: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x37;
    *(uint8_t*)0x7fff001fedb6 = 0xbb;
    *(uint8_t*)0x7fff001fedb5 = 0xe;
    *(uint8_t*)0x7fff001fedb4 = 0xe9;
    *(uint8_t*)0x7fff001fedb3 = 0x57;
    *(uint8_t*)0x7fff001fedb2 = 0x1d;
    *(uint8_t*)0x7fff001fedb1 = 0x3a;
    *(uint64_t*)0x7fff001fedb0 = v2872;

    // 0x18047461f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3462;

    // 0x18047463a: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3494;

    // 0x1804746a6: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3041;

    // 0x180474735: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3787;

    // 0x180474741: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180474763: mov r13d, eax
    *(bytes<0>*)<sym> = t727;

    // 0x180474766: and r13d, edx
    *(bytes<0>*)<sym> = t728;

    // 0x18047476d: mov r14d, esi
    *(bytes<0>*)<sym> = t729;

    // 0x180474770: and r14d, edx
    *(bytes<0>*)<sym> = t730;

    // 0x180474773: mov edi, esi
    *(bytes<0>*)<sym> = t729;

    // 0x180474775: neg edi
    *(bytes<0>*)<sym> = t731;

    // 0x180474777: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedfb = t732;
    *(uint8_t*)0x7fff001fedfa = t733;
    *(uint8_t*)0x7fff001fedf9 = t734;
    *(uint32_t*)0x7fff001fedf8 = v3877;

    // 0x18047477a: mov edi, eax
    *(bytes<0>*)<sym> = t727;

    // 0x18047477c: sub edi, esi
    *(bytes<0>*)<sym> = t735;

    // 0x180474782: lea r9d, [rcx + rsi]
    *(bytes<0>*)<sym> = t736;

    // 0x180474786: and r9d, edx
    *(bytes<0>*)<sym> = t737;

    // 0x180474790: mov r11d, r8d
    *(bytes<0>*)<sym> = t738;

    // 0x180474793: and r11d, edx
    *(bytes<0>*)<sym> = t739;

    // 0x18047479f: cmp r14d, r9d
    *(bytes<0>*)<sym> = t740;

    // 0x1804747a5: add r10d, ebx
    *(bytes<0>*)<sym> = t741;

    // 0x1804747a8: lea r14d, [r10 + r8]
    *(bytes<0>*)<sym> = t742;

    // 0x1804747b6: and r15d, edx
    *(bytes<0>*)<sym> = t743;

    // 0x1804747bd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t744;
    *(uint8_t*)0x7fff001fee1e = t745;
    *(uint8_t*)0x7fff001fee1d = t746;
    *(uint8_t*)0x7fff001fee1c = t747;
    *(uint8_t*)0x7fff001fee1b = t748;
    *(uint8_t*)0x7fff001fee1a = t749;
    *(uint8_t*)0x7fff001fee19 = t750;
    *(uint64_t*)0x7fff001fee18 = v4002;

    // 0x1804747c5: add ecx, esi
    *(bytes<0>*)<sym> = t751;

    // 0x1804747ca: cmp r11d, r15d
    *(bytes<0>*)<sym> = t752;

    // 0x1804747d4: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t753;

    // 0x1804747df: and r11d, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x1804747e2: or r11d, r14d
    *(bytes<0>*)<sym> = t755;

    // 0x1804747e5: add r11d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x18047482b: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x18047486b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t757;
    *(uint8_t*)0x7fff001fed2e = t758;
    *(uint8_t*)0x7fff001fed2d = t759;
    *(uint8_t*)0x7fff001fed2c = t760;
    *(uint8_t*)0x7fff001fed2b = t761;
    *(uint8_t*)0x7fff001fed2a = t762;
    *(uint8_t*)0x7fff001fed29 = t763;
    *(uint64_t*)0x7fff001fed28 = v4239;

    // 0x1804748b6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t764;
    *(uint8_t*)0x7fff001fed36 = t765;
    *(uint8_t*)0x7fff001fed35 = t766;
    *(uint8_t*)0x7fff001fed34 = t767;
    *(uint8_t*)0x7fff001fed33 = t768;
    *(uint8_t*)0x7fff001fed32 = t769;
    *(uint8_t*)0x7fff001fed31 = t770;
    *(uint64_t*)0x7fff001fed30 = v4330;

    // 0x1804748c1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4348;

    // 0x1804748f1: mov ecx, esi
    *(bytes<0>*)<sym> = t771;

    // 0x180474905: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t772;
    *(uint8_t*)0x7fff001fed3e = t773;
    *(uint8_t*)0x7fff001fed3d = t774;
    *(uint8_t*)0x7fff001fed3c = t775;
    *(uint8_t*)0x7fff001fed3b = t776;
    *(uint8_t*)0x7fff001fed3a = t777;
    *(uint8_t*)0x7fff001fed39 = t778;
    *(uint64_t*)0x7fff001fed38 = v4436;

    // 0x180474910: movzx r11d, cl
    *(bytes<0>*)<sym> = t779;
    *(bytes<0>*)<sym> = t780;

    // 0x180474914: and r11d, r10d
    *(bytes<0>*)<sym> = t781;

    // 0x18047491a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t782;
    *(uint8_t*)0x7fff001fec8e = t783;
    *(uint8_t*)0x7fff001fec8d = t784;
    *(uint8_t*)0x7fff001fec8c = t785;
    *(uint8_t*)0x7fff001fec8b = t786;
    *(uint8_t*)0x7fff001fec8a = t787;
    *(uint8_t*)0x7fff001fec89 = t788;
    *(uint64_t*)0x7fff001fec88 = v3043;

    // 0x180474928: mov r12d, esi
    *(bytes<0>*)<sym> = t789;

    // 0x180474930: and r12d, eax
    *(bytes<0>*)<sym> = t790;

    // 0x18047493c: lea edx, [rdi + r15]
    *(bytes<0>*)<sym> = t791;

    // 0x180474940: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t792;
    *(uint8_t*)0x7fff001fedce = t793;
    *(uint8_t*)0x7fff001fedcd = t794;
    *(uint8_t*)0x7fff001fedcc = t795;
    *(uint8_t*)0x7fff001fedcb = t796;
    *(uint8_t*)0x7fff001fedca = t797;
    *(uint8_t*)0x7fff001fedc9 = t798;
    *(uint64_t*)0x7fff001fedc8 = v4508;

    // 0x180474944: and r9d, eax
    *(bytes<0>*)<sym> = t799;

    // 0x18047494f: cmp r13d, r9d
    *(bytes<0>*)<sym> = t800;

    // 0x180474958: test dword ptr [rbp - 0x38], 0x3ffffff
    *(bytes<0>*)<sym> = t801;

    // 0x180474962: add r8d, edx
    *(bytes<0>*)<sym> = t802;

    // 0x180474965: mov r13d, r14d
    *(bytes<0>*)<sym> = t803;

    // 0x180474968: sub r13d, r8d
    *(bytes<0>*)<sym> = t804;

    // 0x18047496b: neg r8d
    *(bytes<0>*)<sym> = t805;

    // 0x18047496e: add esi, r13d
    *(bytes<0>*)<sym> = t806;

    // 0x180474971: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t807;
    *(uint8_t*)0x7fff001fedd6 = t808;
    *(uint8_t*)0x7fff001fedd5 = t809;
    *(uint8_t*)0x7fff001fedd4 = t810;
    *(uint8_t*)0x7fff001fedd3 = t811;
    *(uint8_t*)0x7fff001fedd2 = t812;
    *(uint8_t*)0x7fff001fedd1 = t813;
    *(uint64_t*)0x7fff001fedd0 = v4595;

    // 0x180474977: and eax, ebx
    *(bytes<0>*)<sym> = t814;

    // 0x180474989: cmp r12d, eax
    *(bytes<0>*)<sym> = t815;

    // 0x180474991: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = t816;

    // 0x18047499b: and eax, r14d
    *(bytes<0>*)<sym> = t817;

    // 0x18047499e: or eax, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x1804749a5: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t819;

    // 0x1804749b3: and r14d, edx
    *(bytes<0>*)<sym> = t820;

    // 0x1804749b6: or r14d, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x1804749b9: add r14d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t822;

    // 0x1804749bd: sub esi, r14d
    *(bytes<0>*)<sym> = t823;

    // 0x1804749c0: add esi, eax
    *(bytes<0>*)<sym> = t824;

    // 0x180474b22: mov r8d, eax
    *(bytes<0>*)<sym> = t825;

    // 0x180474b25: neg r8d
    *(bytes<0>*)<sym> = t826;

    // 0x180474b2b: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t827;

    // 0x180474b36: add edi, r12d
    *(bytes<0>*)<sym> = t828;

    // 0x180474b3c: neg r8d
    *(bytes<0>*)<sym> = t829;

    // 0x180474b45: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t830;

    // 0x180474b54: and r14d, r12d
    *(bytes<0>*)<sym> = t831;

    // 0x180474b57: or r14d, r13d
    *(bytes<0>*)<sym> = t832;

    // 0x180474b60: sub r8d, eax
    *(bytes<0>*)<sym> = t833;

    // 0x180474b63: and r8d, ebx
    *(bytes<0>*)<sym> = t834;

    // 0x180474b6f: cmp r8d, r12d
    *(bytes<0>*)<sym> = t835;

    // 0x180474b76: mov r8d, r13d
    *(bytes<0>*)<sym> = t836;

    // 0x180474b79: sub r8d, edi
    *(bytes<0>*)<sym> = t837;

    // 0x180474b7e: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t838;

    // 0x180474b89: and edi, r13d
    *(bytes<0>*)<sym> = t839;

    // 0x180474b8c: add r14d, esi
    *(bytes<0>*)<sym> = t840;

    // 0x180474b8f: sub edi, r14d
    *(bytes<0>*)<sym> = t841;

    // 0x180474b96: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t842;

    // 0x180474b99: shr edi, 0xb
    *(bytes<0>*)<sym> = t843;

    // 0x180474b9c: and edi, 1
    *(bytes<0>*)<sym> = t844;

    // 0x180474bae: shl esi, 0x1a
    *(bytes<0>*)<sym> = t845;

    // 0x180474bb1: or esi, r9d
    *(bytes<0>*)<sym> = t846;

    // 0x180474bd9: movzx esi, r10b
    *(bytes<0>*)<sym> = t847;
    *(bytes<0>*)<sym> = t848;

    // 0x180474be1: and r10d, esi
    *(bytes<0>*)<sym> = t849;

    // 0x180474bed: movzx eax, al
    *(bytes<0>*)<sym> = t850;
    *(bytes<0>*)<sym> = t851;

    // 0x180474bf6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t852;
    *(uint8_t*)0x7fff001fed5e = t853;
    *(uint8_t*)0x7fff001fed5d = t854;
    *(uint8_t*)0x7fff001fed5c = t855;
    *(uint8_t*)0x7fff001fed5b = t856;
    *(uint8_t*)0x7fff001fed5a = t857;
    *(uint8_t*)0x7fff001fed59 = t858;
    *(uint64_t*)0x7fff001fed58 = v5482;

    // 0x180474c04: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t859;
    *(uint8_t*)0x7fff001fedde = t860;
    *(uint8_t*)0x7fff001feddd = t861;
    *(uint8_t*)0x7fff001feddc = t862;
    *(uint8_t*)0x7fff001feddb = t863;
    *(uint8_t*)0x7fff001fedda = t864;
    *(uint8_t*)0x7fff001fedd9 = t865;
    *(uint64_t*)0x7fff001fedd8 = v5508;

    // 0x180474c70: or r11d, r13d
    *(bytes<0>*)<sym> = t866;

    // 0x180474c77: imul r9d, r11d
    *(bytes<0>*)<sym> = t867;

    // 0x180474c8a: cmp r10, rcx
    *(bytes<0>*)<sym> = t868;

    // 0x180474c90: mov dword ptr [rbp - 0xe0], edx
    *(uint32_t*)0x7fff001fed50 = t869;

    // 0x180474c9a: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t870;
    *(uint8_t*)0x7fff001fee2d = t870;

    // 0x180474ca8: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t871;
    *(uint8_t*)0x7fff001fedc6 = t872;
    *(uint8_t*)0x7fff001fedc5 = t873;
    *(uint8_t*)0x7fff001fedc4 = t874;
    *(uint8_t*)0x7fff001fedc3 = t875;
    *(uint8_t*)0x7fff001fedc2 = t876;
    *(uint8_t*)0x7fff001fedc1 = t877;
    *(uint64_t*)0x7fff001fedc0 = v5541;

    // 0x180474cde: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t878;
    *(uint8_t*)0x7fff001fed66 = t879;
    *(uint8_t*)0x7fff001fed65 = t880;
    *(uint8_t*)0x7fff001fed64 = t881;
    *(uint8_t*)0x7fff001fed63 = t882;
    *(uint8_t*)0x7fff001fed62 = t883;
    *(uint8_t*)0x7fff001fed61 = t884;
    *(uint64_t*)0x7fff001fed60 = v5766;

    // 0x180474ce9: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t885;
    *(uint8_t*)0x7fff001fee2e = t885;

    // 0x180474d1c: mov eax, r10d
    *(bytes<0>*)<sym> = t886;

    // 0x180474d2f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t887;
    *(uint8_t*)0x7fff001fed6e = t888;
    *(uint8_t*)0x7fff001fed6d = t889;
    *(uint8_t*)0x7fff001fed6c = t890;
    *(uint8_t*)0x7fff001fed6b = t891;
    *(uint8_t*)0x7fff001fed6a = t892;
    *(uint8_t*)0x7fff001fed69 = t893;
    *(uint64_t*)0x7fff001fed68 = v5860;

    // 0x180474d39: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t894;
    *(uint8_t*)0x7fff001fee2f = t894;

    // 0x180474d3f: and ecx, 0x3f
    *(bytes<0>*)<sym> = t895;

    // 0x180474d42: imul ecx, r11d
    *(bytes<0>*)<sym> = t896;

    // 0x180474d50: sub edx, esi
    *(bytes<0>*)<sym> = t897;

    // 0x180474d57: and edx, edi
    *(bytes<0>*)<sym> = t898;

    // 0x180474d59: sub r15d, esi
    *(bytes<0>*)<sym> = t899;

    // 0x180474d5e: and r15d, edi
    *(bytes<0>*)<sym> = t900;

    // 0x180474d6b: add ecx, esi
    *(bytes<0>*)<sym> = t901;

    // 0x180474d6d: cmp edx, r15d
    *(bytes<0>*)<sym> = t902;

    // 0x180474d72: sbb edx, 0
    *(bytes<0>*)<sym> = t903;

    // 0x180474d75: neg edx
    *(bytes<0>*)<sym> = t904;

    // 0x180474d7b: neg ecx
    *(bytes<0>*)<sym> = t905;

    // 0x180474d84: and ebx, esi
    *(bytes<0>*)<sym> = t906;

    // 0x180474d86: or ebx, edi
    *(bytes<0>*)<sym> = t907;

    // 0x180474d88: cmp edx, ecx
    *(bytes<0>*)<sym> = t908;

    // 0x180474d8a: lea ecx, [r9 + 0x3ff8924]
    *(bytes<0>*)<sym> = t909;

    // 0x180474d95: neg ebx
    *(bytes<0>*)<sym> = t910;

    // 0x180474d9d: and ebx, r10d
    *(bytes<0>*)<sym> = t911;

    // 0x180474da0: shr ebx, 0xf
    *(bytes<0>*)<sym> = t912;

    // 0x180474da3: mov dword ptr [rbp - 0xc0], ebx
    *(uint8_t*)0x7fff001fed73 = t913;
    *(uint8_t*)0x7fff001fed72 = t914;
    *(uint8_t*)0x7fff001fed71 = t915;
    *(uint32_t*)0x7fff001fed70 = v6075;

    // 0x180474dae: movzx esi, al
    *(bytes<0>*)<sym> = t916;
    *(bytes<0>*)<sym> = t917;

    // 0x180474db1: movzx eax, dl
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x180474db4: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = t920;
    *(uint8_t*)0x7fff001fecf6 = t921;
    *(uint8_t*)0x7fff001fecf5 = t922;
    *(uint8_t*)0x7fff001fecf4 = v6103;
    *(uint32_t*)0x7fff001fecf4 = v6104;

    // 0x180474dba: and esi, eax
    *(bytes<0>*)<sym> = t923;

    // 0x180474dbc: imul esi, ecx
    *(bytes<0>*)<sym> = t924;

    // 0x180474dbf: lea ecx, [rsi + 0x803f]
    *(bytes<0>*)<sym> = t925;

    // 0x180474dc5: add esi, 0x17fff
    *(bytes<0>*)<sym> = t926;

    // 0x180474dce: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t927;
    *(uint8_t*)0x7fff001fed86 = t928;
    *(uint8_t*)0x7fff001fed85 = t929;
    *(uint8_t*)0x7fff001fed84 = t930;
    *(uint8_t*)0x7fff001fed83 = t931;
    *(uint8_t*)0x7fff001fed82 = t932;
    *(uint8_t*)0x7fff001fed81 = t933;
    *(uint64_t*)0x7fff001fed80 = v6131;

    // 0x180474ddc: or eax, edx
    *(bytes<0>*)<sym> = t934;

    // 0x180474dde: sub esi, eax
    *(bytes<0>*)<sym> = t935;

    // 0x180474de3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t936;
    *(uint8_t*)0x7fff001fedce = t937;
    *(uint8_t*)0x7fff001fedcd = t938;
    *(uint8_t*)0x7fff001fedcc = t939;
    *(uint8_t*)0x7fff001fedcb = t940;
    *(uint8_t*)0x7fff001fedca = t941;
    *(uint8_t*)0x7fff001fedc9 = t942;
    *(uint64_t*)0x7fff001fedc8 = v6165;

    // 0x180474de7: sub eax, ecx
    *(bytes<0>*)<sym> = t943;

    // 0x180474de9: and ecx, r8d
    *(bytes<0>*)<sym> = t944;

    // 0x180474dec: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = t945;
    *(uint8_t*)0x7fff001fed7a = t946;
    *(uint8_t*)0x7fff001fed79 = t947;
    *(uint32_t*)0x7fff001fed78 = v6195;

    // 0x180474df9: and esi, ecx
    *(bytes<0>*)<sym> = t948;

    // 0x180474dfb: lea edi, [rax + 0x30241]
    *(bytes<0>*)<sym> = t949;

    // 0x180474e01: and edi, ecx
    *(bytes<0>*)<sym> = t950;

    // 0x180474e03: add eax, 0x30040
    *(bytes<0>*)<sym> = t951;

    // 0x180474e0a: and eax, ecx
    *(bytes<0>*)<sym> = t952;

    // 0x180474e0f: and ecx, r9d
    *(bytes<0>*)<sym> = t953;

    // 0x180474e15: cmp ecx, esi
    *(bytes<0>*)<sym> = t954;

    // 0x180474e1b: cmp esi, edx
    *(bytes<0>*)<sym> = t955;

    // 0x180474e21: cmp edi, eax
    *(bytes<0>*)<sym> = t956;

    // 0x180474e28: sub r8d, ebx
    *(bytes<0>*)<sym> = t957;

    // 0x180474e2b: and r8d, r10d
    *(bytes<0>*)<sym> = t958;

    // 0x180474e2e: shr r8d, 0xd
    *(bytes<0>*)<sym> = t959;

    // 0x180474e3a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6348;

    // 0x180474e46: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6368;

    // 0x180474e56: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd2f951b9ce4040b6;

    // 0x180474e5e: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180474f64: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6687;

    // 0x180474f73: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6707;

    // 0x180474f8b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6730;

    // 0x180474fab: lea r14d, [rax + 0x3f]
    *(bytes<0>*)<sym> = t960;

    // 0x180474fba: and eax, ebx
    *(bytes<0>*)<sym> = t961;

    // 0x180474fbf: cmp eax, 0x3f
    *(bytes<0>*)<sym> = t962;

    // 0x180474fc6: lea ecx, [r8 + r10]
    *(bytes<0>*)<sym> = t963;

    // 0x180474fcf: and edx, ebx
    *(bytes<0>*)<sym> = t964;

    // 0x180474fd5: and r12d, r8d
    *(bytes<0>*)<sym> = t965;

    // 0x180474fd8: lea edi, [rsi - 1]
    *(bytes<0>*)<sym> = t966;

    // 0x180474fdb: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t967;
    *(uint8_t*)0x7fff001fee26 = t968;
    *(uint8_t*)0x7fff001fee25 = t969;
    *(uint8_t*)0x7fff001fee24 = t970;
    *(uint8_t*)0x7fff001fee23 = t971;
    *(uint8_t*)0x7fff001fee22 = t972;
    *(uint8_t*)0x7fff001fee21 = t973;
    *(uint64_t*)0x7fff001fee20 = v6825;

    // 0x180474fdf: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t974;
    *(uint8_t*)0x7fff001fee1e = t975;
    *(uint8_t*)0x7fff001fee1d = t976;
    *(uint8_t*)0x7fff001fee1c = t977;
    *(uint8_t*)0x7fff001fee1b = t978;
    *(uint8_t*)0x7fff001fee1a = t979;
    *(uint8_t*)0x7fff001fee19 = t980;
    *(uint64_t*)0x7fff001fee18 = v6763;

    // 0x180474fe6: and r9d, ebx
    *(bytes<0>*)<sym> = t981;

    // 0x180474feb: cmp eax, r9d
    *(bytes<0>*)<sym> = t982;

    // 0x180474ff2: lea r15d, [rdi + rcx]
    *(bytes<0>*)<sym> = t983;

    // 0x180474ff6: dec r15d
    *(bytes<0>*)<sym> = t984;

    // 0x180474ffc: add r13d, edi
    *(bytes<0>*)<sym> = t985;

    // 0x180474fff: and r15d, ebx
    *(bytes<0>*)<sym> = t986;

    // 0x180475002: cmp edx, r15d
    *(bytes<0>*)<sym> = t987;

    // 0x180475008: mov ecx, edi
    *(bytes<0>*)<sym> = t988;

    // 0x18047500f: neg esi
    *(bytes<0>*)<sym> = t989;

    // 0x180475013: and esi, ebx
    *(bytes<0>*)<sym> = t990;

    // 0x180475018: add r10d, edx
    *(bytes<0>*)<sym> = t991;

    // 0x18047501b: neg r10d
    *(bytes<0>*)<sym> = t992;

    // 0x180475023: and r10d, ebx
    *(bytes<0>*)<sym> = t993;

    // 0x18047502d: and r11d, edx
    *(bytes<0>*)<sym> = t994;

    // 0x180475030: or r11d, ecx
    *(bytes<0>*)<sym> = t995;

    // 0x180475033: or r14d, 0xffffffc0
    *(bytes<0>*)<sym> = t996;

    // 0x18047503b: sub eax, r14d
    *(bytes<0>*)<sym> = t997;

    // 0x18047503e: not r14d
    *(bytes<0>*)<sym> = t998;

    // 0x180475043: cmp esi, r14d
    *(bytes<0>*)<sym> = t999;

    // 0x180475049: and eax, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x18047504b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1001;
    *(uint8_t*)0x7fff001fee26 = t1002;
    *(uint8_t*)0x7fff001fee25 = t1003;
    *(uint8_t*)0x7fff001fee24 = t1004;
    *(uint8_t*)0x7fff001fee23 = t1005;
    *(uint8_t*)0x7fff001fee22 = t1006;
    *(uint8_t*)0x7fff001fee21 = t1007;
    *(uint64_t*)0x7fff001fee20 = v7056;

    // 0x180475051: cmp eax, r9d
    *(bytes<0>*)<sym> = t1008;

    // 0x180475058: add r8d, edi
    *(bytes<0>*)<sym> = t1009;

    // 0x18047505b: mov edi, ecx
    *(bytes<0>*)<sym> = t1010;

    // 0x18047505d: sub edi, esi
    *(bytes<0>*)<sym> = t1011;

    // 0x18047505f: add r8d, edi
    *(bytes<0>*)<sym> = t1012;

    // 0x180475062: sub r8d, edx
    *(bytes<0>*)<sym> = t1013;

    // 0x180475068: and edx, ebx
    *(bytes<0>*)<sym> = t1014;

    // 0x18047506c: cmp r10d, edx
    *(bytes<0>*)<sym> = t1015;

    // 0x180475073: sub r13d, esi
    *(bytes<0>*)<sym> = t1016;

    // 0x180475076: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t1017;
    *(uint8_t*)0x7fff001fed4e = t1018;
    *(uint8_t*)0x7fff001fed4d = t1019;
    *(uint8_t*)0x7fff001fed4c = t1020;
    *(uint8_t*)0x7fff001fed4b = t1021;
    *(uint8_t*)0x7fff001fed4a = t1022;
    *(uint8_t*)0x7fff001fed49 = t1023;
    *(uint64_t*)0x7fff001fed48 = v7158;

    // 0x18047507d: and ebx, r13d
    *(bytes<0>*)<sym> = t1024;

    // 0x180475080: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t1025;

    // 0x180475087: test edx, 0xffffff
    *(bytes<0>*)<sym> = t1026;

    // 0x180475091: and r9d, ecx
    *(bytes<0>*)<sym> = t1027;

    // 0x180475094: or r9d, edi
    *(bytes<0>*)<sym> = t1028;

    // 0x180475097: cmp ebx, r15d
    *(bytes<0>*)<sym> = t1029;

    // 0x1804750a0: movzx eax, sil
    *(bytes<0>*)<sym> = t1030;
    *(bytes<0>*)<sym> = t1031;

    // 0x1804750a4: movzx ecx, byte ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1032;
    *(bytes<0>*)<sym> = t1033;

    // 0x1804750a8: sub ecx, eax
    *(bytes<0>*)<sym> = t1034;

    // 0x1804750aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1035;
    *(uint8_t*)0x7fff001fed46 = t1036;
    *(uint8_t*)0x7fff001fed45 = t1037;
    *(uint8_t*)0x7fff001fed44 = t1038;
    *(uint8_t*)0x7fff001fed43 = t1039;
    *(uint8_t*)0x7fff001fed42 = t1040;
    *(uint8_t*)0x7fff001fed41 = t1041;
    *(uint64_t*)0x7fff001fed40 = v7246;

    // 0x1804750b1: lea eax, [rcx + r12]
    *(bytes<0>*)<sym> = t1042;

    // 0x1804750b5: sub eax, r11d
    *(bytes<0>*)<sym> = t1043;

    // 0x1804750b8: add eax, r9d
    *(bytes<0>*)<sym> = t1044;

    // 0x1804750c6: add edx, r12d
    *(bytes<0>*)<sym> = t1045;

    // 0x1804750cc: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t1046;
    *(uint8_t*)0x7fff001fed8e = t1047;
    *(uint8_t*)0x7fff001fed8d = t1048;
    *(uint8_t*)0x7fff001fed8c = t1049;
    *(uint8_t*)0x7fff001fed8b = t1050;
    *(uint8_t*)0x7fff001fed8a = t1051;
    *(uint8_t*)0x7fff001fed89 = t1052;
    *(uint64_t*)0x7fff001fed88 = v7298;

    // 0x1804750f6: and edx, r11d
    *(bytes<0>*)<sym> = t1053;

    // 0x1804750f9: shr edx, 0xf
    *(bytes<0>*)<sym> = t1054;

    // 0x180475103: and r11d, esi
    *(bytes<0>*)<sym> = t1055;

    // 0x180475106: shr r11d, 0xf
    *(bytes<0>*)<sym> = t1056;

    // 0x18047520a: movzx eax, r11b
    *(bytes<0>*)<sym> = t1057;
    *(bytes<0>*)<sym> = t1058;

    // 0x180475211: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7731;

    // 0x180475245: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6684774a71c88ec4;

    // 0x18047535d: cmp r11, rcx
    *(bytes<0>*)<sym> = t1059;

    // 0x1804753ed: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x45;
    *(uint8_t*)0x7fff001fedfe = 0x84;
    *(uint8_t*)0x7fff001fedfd = 0xd8;
    *(uint8_t*)0x7fff001fedfc = 0x53;
    *(uint8_t*)0x7fff001fedfb = 0xa7;
    *(uint8_t*)0x7fff001fedfa = 0x48;
    *(uint8_t*)0x7fff001fedf9 = 0x2c;
    *(uint64_t*)0x7fff001fedf8 = v8287;

    // 0x1804753fd: and ecx, eax
    *(bytes<0>*)<sym> = t1060;

    // 0x180475403: and r11d, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x18047540f: cmp r14d, ecx
    *(bytes<0>*)<sym> = t1062;

    // 0x18047541a: cmp r11d, esi
    *(bytes<0>*)<sym> = t1063;

    // 0x180475420: mov esi, eax
    *(bytes<0>*)<sym> = t1064;

    // 0x180475422: sub esi, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x180475453: movzx ebx, r9b
    *(bytes<0>*)<sym> = t1066;
    *(bytes<0>*)<sym> = t1067;

    // 0x180475457: and ebx, edi
    *(bytes<0>*)<sym> = t1068;

    // 0x18047546d: mov r9d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t869;

    // 0x180475474: and r9d, edi
    *(bytes<0>*)<sym> = t1069;

    // 0x180475477: or ebx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t1070;

    // 0x18047547d: or ebx, r9d
    *(bytes<0>*)<sym> = t1071;

    // 0x180475484: imul ebx, edi
    *(bytes<0>*)<sym> = t1072;

    // 0x180475487: sub edi, ebx
    *(bytes<0>*)<sym> = t1073;

    // 0x18047548e: cmp r14d, 0x63
    *(bytes<0>*)<sym> = t1074;

    // 0x180475496: add edi, r9d
    *(bytes<0>*)<sym> = t1075;

    // 0x180475499: and edi, 0x3f
    *(bytes<0>*)<sym> = t1076;

    // 0x18047549c: add eax, edi
    *(bytes<0>*)<sym> = t1077;

    // 0x1804754a0: cmp esi, eax
    *(bytes<0>*)<sym> = t1078;

    // 0x1804754a7: mov r9d, ecx
    *(bytes<0>*)<sym> = t1079;

    // 0x1804754aa: add r9d, edi
    *(bytes<0>*)<sym> = t1080;

    // 0x1804754b1: and esi, ecx
    *(bytes<0>*)<sym> = t1081;

    // 0x1804754b3: or esi, ebx
    *(bytes<0>*)<sym> = t1082;

    // 0x1804754b5: cmp eax, edi
    *(bytes<0>*)<sym> = t1083;

    // 0x1804754cb: neg esi
    *(bytes<0>*)<sym> = t1084;

    // 0x180475502: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8687;

    // 0x180475541: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x4e;
    *(uint8_t*)0x7fff001fed2e = 0x84;
    *(uint8_t*)0x7fff001fed2d = 0x1d;
    *(uint8_t*)0x7fff001fed2c = 0x4f;
    *(uint8_t*)0x7fff001fed2b = 0xa2;
    *(uint8_t*)0x7fff001fed2a = 0xbe;
    *(uint8_t*)0x7fff001fed29 = 0x33;
    *(uint64_t*)0x7fff001fed28 = v8740;

    // 0x180475566: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8783;

    // 0x18047557f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8812;

    // 0x180475599: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8861;

    // 0x1804755c0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8913;

    // 0x1804755c8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8931;

    // 0x1804755d2: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8946;

    // 0x180475663: add r8d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t1085;

    // 0x18047568c: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t1086;
    *(uint8_t*)0x7fff001fedee = t1087;
    *(uint8_t*)0x7fff001feded = t1088;
    *(uint8_t*)0x7fff001fedec = t1089;
    *(uint8_t*)0x7fff001fedeb = t1090;
    *(uint8_t*)0x7fff001fedea = t1091;
    *(uint8_t*)0x7fff001fede9 = t1092;
    *(uint64_t*)0x7fff001fede8 = v9105;

    // 0x18047569e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t1093;
    *(uint8_t*)0x7fff001fee16 = t1094;
    *(uint8_t*)0x7fff001fee15 = t1095;
    *(uint8_t*)0x7fff001fee14 = t1096;
    *(uint8_t*)0x7fff001fee13 = t1097;
    *(uint8_t*)0x7fff001fee12 = t1098;
    *(uint8_t*)0x7fff001fee11 = t1099;
    *(uint64_t*)0x7fff001fee10 = v9122;

    // 0x1804756e5: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v9176;

    // 0x1804756f5: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x38;
    *(uint8_t*)0x7fff001fed46 = 0x32;
    *(uint8_t*)0x7fff001fed45 = 0x3d;
    *(uint8_t*)0x7fff001fed44 = 0xc7;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xa9;
    *(uint8_t*)0x7fff001fed41 = 0x99;
    *(uint64_t*)0x7fff001fed40 = v9199;

    // 0x1804756ff: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9153;

    // 0x18047571e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9257;

    // 0x180475728: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc7;
    *(uint8_t*)0x7fff001fed0e = 0xcd;
    *(uint8_t*)0x7fff001fed0d = 0xc2;
    *(uint8_t*)0x7fff001fed0c = 0x3a;
    *(uint8_t*)0x7fff001fed0b = 0x49;
    *(uint8_t*)0x7fff001fed0a = 0x56;
    *(uint8_t*)0x7fff001fed09 = 0x1c;
    *(uint64_t*)0x7fff001fed08 = v9272;

    // 0x180475747: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9305;

    // 0x18047575e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v9330;

    // 0x180475774: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9355;

    // 0x18047577f: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v9017;

    // 0x180475790: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9399;

    // 0x1804757c4: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9456;

    // 0x1804757ee: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9491;

    // 0x180475806: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9512;

    // 0x18047581e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8977;

    // 0x180475844: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9588;

    // 0x180475863: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9625;

    // 0x18047586e: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9640;

    // 0x180475893: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9687;

    // 0x18047589b: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9669;

    // 0x1804758ac: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9731;

    // 0x1804758c1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9772;

    // 0x1804758cd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9789;

    // 0x1804758df: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9806;

    // 0x1804758f4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9823;

    // 0x18047590c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9848;

    // 0x180475927: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9881;

    // 0x180475942: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9914;

    // 0x18047594c: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9929;

    // 0x180475964: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9958;

    // 0x180475999: movzx r9d, al
    *(bytes<0>*)<sym> = t1100;
    *(bytes<0>*)<sym> = t1101;

    // 0x18047599d: and r9d, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = t1102;

    // 0x1804759f4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t1103;
    *(uint8_t*)0x7fff001fee06 = t1104;
    *(uint8_t*)0x7fff001fee05 = t1105;
    *(uint8_t*)0x7fff001fee04 = t1106;
    *(uint8_t*)0x7fff001fee03 = t1107;
    *(uint8_t*)0x7fff001fee02 = t1108;
    *(uint8_t*)0x7fff001fee01 = t1109;
    *(uint64_t*)0x7fff001fee00 = v10099;

    // 0x180475a34: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10196;

    // 0x180475a4d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1110;
    *(uint8_t*)0x7fff001fedde = t1111;
    *(uint8_t*)0x7fff001feddd = t1112;
    *(uint8_t*)0x7fff001feddc = t1113;
    *(uint8_t*)0x7fff001feddb = t1114;
    *(uint8_t*)0x7fff001fedda = t1115;
    *(uint8_t*)0x7fff001fedd9 = t1116;
    *(uint64_t*)0x7fff001fedd8 = v10217;

    // 0x180475a71: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10266;

    // 0x180475a8a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10295;

    // 0x180475a8e: or qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9973;

    // 0x180475ab1: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0x45;
    *(uint8_t*)0x7fff001fee46 = 0x84;
    *(uint8_t*)0x7fff001fee45 = 0xd8;
    *(uint8_t*)0x7fff001fee44 = 0x53;
    *(uint8_t*)0x7fff001fee43 = 0xa7;
    *(uint8_t*)0x7fff001fee42 = 0x48;
    *(uint8_t*)0x7fff001fee41 = 0x2c;
    *(uint64_t*)0x7fff001fee40 = v10357;

    // 0x180475ab4: mov qword ptr [r11 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t1117;
    *(uint8_t*)0x7fff001fee7e = t1118;
    *(uint8_t*)0x7fff001fee7d = t1119;
    *(uint8_t*)0x7fff001fee7c = t1120;
    *(uint8_t*)0x7fff001fee7b = t1121;
    *(uint8_t*)0x7fff001fee7a = t1122;
    *(uint8_t*)0x7fff001fee79 = t1123;
    *(uint64_t*)0x7fff001fee78 = v10347;

    // 0x180475ae3: mov qword ptr [r11 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t1124;
    *(uint8_t*)0x7fff001feebe = t1125;
    *(uint8_t*)0x7fff001feebd = t1126;
    *(uint8_t*)0x7fff001feebc = t1127;
    *(uint8_t*)0x7fff001feebb = t1128;
    *(uint8_t*)0x7fff001feeba = t1129;
    *(uint8_t*)0x7fff001feeb9 = t1130;
    *(uint64_t*)0x7fff001feeb8 = v10433;

    // 0x180475b1b: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint64_t*)0x7fff001feec0 = v10522;

    // 0x180475b4f: mov qword ptr [r11 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10577;

    // 0x180475b88: mov qword ptr [r11 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t1131;
    *(uint8_t*)0x7fff001feee6 = t1132;
    *(uint8_t*)0x7fff001feee5 = t1133;
    *(uint8_t*)0x7fff001feee4 = t1134;
    *(uint8_t*)0x7fff001feee3 = t1135;
    *(uint8_t*)0x7fff001feee2 = t1136;
    *(uint8_t*)0x7fff001feee1 = t1137;
    *(uint64_t*)0x7fff001feee0 = v10633;

    // 0x180475ba3: mov qword ptr [r11 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t1138;
    *(uint8_t*)0x7fff001fef0e = t1139;
    *(uint8_t*)0x7fff001fef0d = t1140;
    *(uint8_t*)0x7fff001fef0c = t1141;
    *(uint8_t*)0x7fff001fef0b = t1142;
    *(uint8_t*)0x7fff001fef0a = t1143;
    *(uint8_t*)0x7fff001fef09 = t1144;
    *(uint64_t*)0x7fff001fef08 = v10688;

    // 0x180475bd2: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1145;
    *(uint8_t*)0x7fff001fef36 = t1146;
    *(uint8_t*)0x7fff001fef35 = t1147;
    *(uint8_t*)0x7fff001fef34 = t1148;
    *(uint8_t*)0x7fff001fef33 = t1149;
    *(uint8_t*)0x7fff001fef32 = t1150;
    *(uint8_t*)0x7fff001fef31 = t1151;
    *(uint64_t*)0x7fff001fef30 = v10759;

    // 0x180475c10: mov qword ptr [r11 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10830;

    // 0x180475c40: mov qword ptr [r11 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t1152;
    *(uint8_t*)0x7fff001fefbe = t1153;
    *(uint8_t*)0x7fff001fefbd = t1154;
    *(uint8_t*)0x7fff001fefbc = t1155;
    *(uint8_t*)0x7fff001fefbb = t1156;
    *(uint8_t*)0x7fff001fefba = t1157;
    *(uint8_t*)0x7fff001fefb9 = t1158;
    *(uint64_t*)0x7fff001fefb8 = v10889;

    // 0x180475c7a: mov qword ptr [r11 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v10976;

    // 0x180475ce8: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11098;

    // 0x180475d1b: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11149;

    // 0x180475d33: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v11170;

    // 0x180475d48: mov qword ptr [r11 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v11191;

    // 0x1803b15f6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1803b15fb;

    // 0x1803b1603: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1803b1608;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t1159;
    *(uint8_t*)0x7fff001feff6 = t1160;
    *(uint8_t*)0x7fff001feff5 = t1161;
    *(uint8_t*)0x7fff001feff4 = t1162;
    *(uint8_t*)0x7fff001feff3 = t1163;
    *(uint8_t*)0x7fff001feff2 = t1164;
    *(uint8_t*)0x7fff001feff1 = t1165;
    *(uint64_t*)0x7fff001feff0 = v11344;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t1166;
    *(uint8_t*)0x7fff001fefee = t1167;
    *(uint8_t*)0x7fff001fefed = t1168;
    *(uint8_t*)0x7fff001fefec = t1169;
    *(uint8_t*)0x7fff001fefeb = t1170;
    *(uint8_t*)0x7fff001fefea = t1171;
    *(uint8_t*)0x7fff001fefe9 = t1172;
    *(uint64_t*)0x7fff001fefe8 = v11348;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1173;
    *(uint8_t*)0x7fff001fefe6 = t1174;
    *(uint8_t*)0x7fff001fefe5 = t1175;
    *(uint8_t*)0x7fff001fefe4 = t1176;
    *(uint8_t*)0x7fff001fefe3 = t1177;
    *(uint8_t*)0x7fff001fefe2 = t1178;
    *(uint8_t*)0x7fff001fefe1 = t1179;
    *(uint64_t*)0x7fff001fefe0 = v11364;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t1180;
    *(uint8_t*)0x7fff001fefde = t1181;
    *(uint8_t*)0x7fff001fefdd = t1182;
    *(uint8_t*)0x7fff001fefdc = t1183;
    *(uint8_t*)0x7fff001fefdb = t1184;
    *(uint8_t*)0x7fff001fefda = t1185;
    *(uint8_t*)0x7fff001fefd9 = t1186;
    *(uint64_t*)0x7fff001fefd8 = v11322;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1187;
    *(uint8_t*)0x7fff001fefd6 = t1188;
    *(uint8_t*)0x7fff001fefd5 = t1189;
    *(uint8_t*)0x7fff001fefd4 = t1190;
    *(uint8_t*)0x7fff001fefd3 = t1191;
    *(uint8_t*)0x7fff001fefd2 = t1192;
    *(uint8_t*)0x7fff001fefd1 = t1193;
    *(uint64_t*)0x7fff001fefd0 = v11356;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1194;
    *(uint8_t*)0x0 = t1194;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1195;
    *(uint8_t*)0x0 = t1195;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1196;
    *(uint8_t*)0x0 = t1196;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1197;
    *(uint8_t*)0x0 = t1197;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1198;
    *(uint8_t*)0x0 = t1198;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1199;
    *(uint8_t*)0x0 = t1199;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1200;
    *(uint8_t*)0x0 = t1200;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1201;
    *(uint8_t*)0x0 = t1201;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1202;
    *(uint8_t*)0x0 = t1202;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1203;
    *(uint8_t*)0x0 = t1203;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1204;
    *(uint8_t*)0x0 = t1204;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1205;
    *(uint8_t*)0x0 = t1205;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1206;
    *(uint8_t*)0x0 = t1206;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1207;
    *(uint8_t*)0x0 = t1207;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1208;
    *(uint8_t*)0x0 = t1208;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1209;
    *(uint8_t*)0x0 = t1209;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1210;
    *(uint8_t*)0x0 = t1210;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1211;
    *(uint8_t*)0x0 = t1211;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1212;
    *(uint8_t*)0x0 = t1212;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1213;
    *(uint8_t*)0x0 = t1213;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1214;
    *(uint8_t*)0x0 = t1214;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1215;
    *(uint8_t*)0x0 = t1215;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1216;
    *(uint8_t*)0x0 = t1216;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1217;
    *(uint8_t*)0x0 = t1217;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1218;
    *(uint8_t*)0x0 = t1218;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1219;
    *(uint8_t*)0x0 = t1219;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1220;
    *(uint8_t*)0x0 = t1220;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1221;
    *(uint8_t*)0x0 = t1221;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1222;
    *(uint8_t*)0x0 = t1222;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1223;
    *(uint8_t*)0x0 = t1223;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1224;
    *(uint8_t*)0x0 = t1224;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1225;
    *(uint8_t*)0x0 = t1225;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1226;
    *(uint8_t*)0x0 = t1226;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1227;
    *(uint8_t*)0x0 = t1227;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1228;
    *(uint8_t*)0x0 = t1228;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1229;
    *(uint8_t*)0x0 = t1229;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1230;
    *(uint8_t*)0x0 = t1230;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1231;
    *(uint8_t*)0x0 = t1231;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1232;
    *(uint8_t*)0x0 = t1232;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1233;
    *(uint8_t*)0x0 = t1233;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1234;
    *(uint8_t*)0x0 = t1234;
```
