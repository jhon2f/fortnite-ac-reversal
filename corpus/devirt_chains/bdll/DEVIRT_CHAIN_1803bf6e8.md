# Devirtualized pseudocode — chain bdll_1803bf6e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf6e8` |
| seed | `0x26bd3232ae7346f6` |
| insns_emulated | `3807` |
| expected_insns | `1095` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d302f593a2b392d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1061 |
| raw mem_writes | 6578 |
| stmts after lifting | 2511 |
| constant-only writes before fold | 1103 |
| constant-only writes after fold  | 1103 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 585 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d302f593a2b392f
```

## CSE common sub-expressions

```
    t1 = (v3036 * v3019)
    t2 = (v3285 * v3283)
    t3 = (v3287 + v2055)
    t4 = (v3587 + v3283)
    t5 = (v3589 + v3580)
    t6 = (v3676 + v3283)
    t7 = (v3678 + v3669)
    t8 = (v3838 + v3283)
    t9 = (v3840 + v3831)
   t10 = (v3925 + v3283)
   t11 = (v3927 + v3918)
   t12 = (v3956 - v3477)
   t13 = (v4047 ^ v4045)
   t14 = (v4049 * v4045)
   t15 = (v4060 >> 0x3c)
   t16 = (v4069 >> 0x20)
   t17 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t18 = (v4078 ^ v4056)
   t19 = (v4085 * v4045)
   t20 = (v4098 ^ v4096)
   t21 = (v4100 * v4096)
   t22 = (v4111 >> 0x3c)
   t23 = (v4120 >> 0x20)
   t24 = (v4122 >> (zext<64>(extract<7:0>(v4113)) & 0x3f))
   t25 = (v4129 ^ v4107)
   t26 = (v4136 * v4096)
   t27 = (v4156 - v3283)
   t28 = (v4177 + v4158)
   t29 = (v4179 - v4149)
   t30 = (v4143 ^ v4092)
   t31 = (v4202 ^ v4195)
   t32 = concat(0x0, ((v4209 == 1) ? 0x1 : 0x0))
   t33 = (v4230 ^ v4228)
   t34 = (v4232 * v4228)
   t35 = (v4243 >> 0x3c)
   t36 = (v4252 >> 0x20)
   t37 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t38 = (v4261 ^ v4239)
   t39 = (v4268 * v4228)
   t40 = (v4275 ^ v4092)
   t41 = (v4286 ^ v4279)
   t42 = concat(extract<63:8>(v4288), ((v4293 == 1) ? 0x1 : 0x0))
   t43 = (v4314 ^ v4312)
   t44 = (v4316 * v4312)
   t45 = (v4327 >> 0x3c)
   t46 = (v4336 >> 0x20)
   t47 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t48 = (v4345 ^ v4323)
   t49 = (v4352 * v4312)
   t50 = zext<?>(v4363)
   t51 = concat(extract<63:8>(v4364), (((v4293 == 1) ? 0x1 : 0x0) & ((v4209 == 1) ? 0x1 : 0x0)))
   t52 = (v4359 ^ v4092)
   t53 = (v4380 ^ v4373)
   t54 = concat(0x0, ((v4387 == 1) ? 0x1 : 0x0))
   t55 = (v4158 + v4411)
   t56 = zext<?>(v4422)
   t57 = zext<?>(v4425)
   t58 = (v4187 * v4426)
   t59 = (v4413 - v4149)
   t60 = (v4437 - v4433)
   t61 = (v4149 + v3283)
   t62 = (v4457 + v4433)
   t63 = (v4465 + v4453)
   t64 = (v4545 ^ v4541)
   t65 = (v4547 * v4541)
   t66 = (v4558 >> 0x3c)
   t67 = (v4567 >> 0x20)
   t68 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
   t69 = (v4576 ^ v4554)
   t70 = (v4605 * v4541)
   t71 = (v4618 ^ v4616)
   t72 = (v4622 * v4616)
   t73 = (v4633 >> 0x3c)
   t74 = (v4642 >> 0x20)
   t75 = (v4644 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t76 = (v4651 ^ v4629)
   t77 = (v4658 * v4616)
   t78 = (v4612 ^ v4665)
   t79 = (v4750 ^ v4743)
   t80 = concat(extract<63:8>(v4543), ((v4757 == 1) ? 0x1 : 0x0))
   t81 = (v4620 ^ v4776)
   t82 = (v4780 * v4776)
   t83 = (v4791 >> 0x3c)
   t84 = (v4800 >> 0x20)
   t85 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t86 = (v4809 ^ v4787)
   t87 = (v4816 * v4776)
   t88 = (v4823 ^ v4665)
   t89 = (v4834 ^ v4827)
   t90 = concat(extract<63:8>(v4473), ((v4841 == 1) ? 0x1 : 0x0))
   t91 = (v4862 ^ v4860)
   t92 = (v4864 * v4860)
   t93 = (v4875 >> 0x3c)
   t94 = (v4884 >> 0x20)
   t95 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t96 = (v4893 ^ v4871)
   t97 = (v4900 * v4860)
   t98 = (v4907 ^ v4665)
   t99 = zext<?>(v4918)
  t100 = concat(extract<63:8>(v4919), (((v4841 == 1) ? 0x1 : 0x0) & ((v4757 == 1) ? 0x1 : 0x0)))
  t101 = (v4928 ^ v4911)
  t102 = concat(extract<63:8>(v4930), ((v4935 == 1) ? 0x1 : 0x0))
  t103 = concat(extract<63:8>(v4919), ((((v4841 == 1) ? 0x1 : 0x0) & ((v4757 == 1) ? 0x1 : 0x0)) & ((v4935 == 1) ? 0x1 : 0x0)))
  t104 = zext<?>(v4962)
  t105 = zext<?>(v4965)
  t106 = (v4043 ^ v4975)
  t107 = (v4977 * v4975)
  t108 = (v4988 >> 0x3c)
  t109 = (v4997 >> 0x20)
  t110 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
  t111 = (v5006 ^ v4984)
  t112 = (v5013 * v4975)
  t113 = (v5020 ^ v4092)
  t114 = (v5050 - v5042)
  t115 = (v5060 + v5052)
  t116 = zext<?>(v5070)
  t117 = (v5093 ^ v5089)
  t118 = (v5095 * v5089)
  t119 = (v5106 >> 0x3c)
  t120 = (v5115 >> 0x20)
  t121 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
  t122 = (v5062 * v5071)
  t123 = (v5131 + v5042)
  t124 = (v5124 ^ v5102)
  t125 = (v5143 * v5089)
  t126 = (v5156 ^ v5154)
  t127 = (v5160 * v5154)
  t128 = (v5171 >> 0x3c)
  t129 = (v5180 >> 0x20)
  t130 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
  t131 = (v5189 ^ v5167)
  t132 = (v5196 * v5154)
  t133 = (v5220 - v5135)
  t134 = (v5150 ^ v5203)
  t135 = (v5256 ^ v5249)
  t136 = concat(extract<63:8>(v5091), ((v5263 == 1) ? 0x1 : 0x0))
  t137 = (v5284 ^ v5282)
  t138 = (v5288 * v5282)
  t139 = (v5299 >> 0x3c)
  t140 = (v5308 >> 0x20)
  t141 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t142 = (v5317 ^ v5295)
  t143 = (v5324 * v5282)
  t144 = (v5331 ^ v5203)
  t145 = (v5342 ^ v5335)
  t146 = concat(extract<63:8>(v5158), ((v5349 == 1) ? 0x1 : 0x0))
  t147 = (v5370 ^ v5368)
  t148 = (v5374 * v5368)
  t149 = (v5385 >> 0x3c)
  t150 = (v5394 >> 0x20)
  t151 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t152 = (v5403 ^ v5381)
  t153 = (v5410 * v5368)
  t154 = (v5417 ^ v5203)
  t155 = (v5428 ^ v5421)
  t156 = concat(extract<63:8>(v5286), ((v5435 == 1) ? 0x1 : 0x0))
  t157 = (v5456 ^ v5454)
  t158 = (v5458 * v5454)
  t159 = (v5469 >> 0x3c)
  t160 = (v5478 >> 0x20)
  t161 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
  t162 = (v5487 ^ v5465)
  t163 = (v5494 * v5454)
  t164 = (v5501 ^ v5203)
  t165 = (v5505 - v5135)
  t166 = (v5512 - v5247)
  t167 = (v5541 + v5533)
  t168 = zext<?>(v5551)
  t169 = concat(extract<63:8>(v5552), (((v5349 == 1) ? 0x1 : 0x0) & ((v5263 == 1) ? 0x1 : 0x0)))
  t170 = concat(extract<63:8>(v5552), ((((v5349 == 1) ? 0x1 : 0x0) & ((v5263 == 1) ? 0x1 : 0x0)) & ((v5435 == 1) ? 0x1 : 0x0)))
  t171 = zext<?>(v5569)
  t172 = zext<?>(v5572)
  t173 = (v5543 * v5573)
  t174 = (v5520 + v5591)
  t175 = (v5736 + v5135)
  t176 = (v5746 - v5738)
  t177 = concat(extract<63:8>(v5520), 0x0)
  t178 = zext<?>(v5953)
  t179 = (v5958 ^ v5956)
  t180 = (v5960 * v5956)
  t181 = (v5971 >> 0x3c)
  t182 = (v5980 >> 0x20)
  t183 = (v5982 >> (zext<64>(extract<7:0>(v5973)) & 0x3f))
  t184 = (v5998 ^ v5996)
  t185 = (v6000 * v5996)
  t186 = (v6011 >> 0x3c)
  t187 = (v6020 >> 0x20)
  t188 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
  t189 = (v5989 ^ v5967)
  t190 = (v6036 * v5956)
  t191 = (v6029 ^ v6007)
  t192 = (v6047 * v5996)
  t193 = (v6054 ^ v6043)
  t194 = (v6065 ^ v6058)
  t195 = (v6076 ^ v6074)
  t196 = (v6078 * v6074)
  t197 = (v6089 >> 0x3c)
  t198 = (v6098 >> 0x20)
  t199 = (v6100 >> (zext<64>(extract<7:0>(v6091)) & 0x3f))
  t200 = (v6107 ^ v6085)
  t201 = (v6114 * v6074)
  t202 = (v6121 ^ v6043)
  t203 = (v6132 ^ v6125)
  t204 = (v6143 ^ v6141)
  t205 = (v6145 * v6141)
  t206 = (v6156 >> 0x3c)
  t207 = (v6165 >> 0x20)
  t208 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
  t209 = (v6134 | v6067)
  t210 = (v6174 ^ v6152)
  t211 = (v6188 * v6141)
  t212 = (v6195 ^ v6043)
  t213 = (v6206 ^ v6199)
  t214 = (v6208 | v6181)
  t215 = concat(extract<63:8>(v6067), ((v6227 == 1) ? 0x1 : 0x0))
  t216 = (v5954 ^ v6235)
  t217 = (v6237 * v6235)
  t218 = (v6248 >> 0x3c)
  t219 = (v6257 >> 0x20)
  t220 = (v6259 >> (zext<64>(extract<7:0>(v6250)) & 0x3f))
  t221 = (v6266 ^ v6244)
  t222 = (v6273 * v6235)
  t223 = (v6280 ^ v6043)
  t224 = (v6302 - v5135)
  t225 = (v6304 - v5247)
  t226 = (v6312 - v5591)
  t227 = (v6336 + v6328)
  t228 = (v5738 + v3373)
  t229 = (v6362 + v6354)
  t230 = concat(0x340c78, ((v6227 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v6380)
  t232 = (v6435 | v5573)
  t233 = (v6449 | v6458)
  t234 = (v6467 * v6460)
  t235 = (v6473 + v6469)
  t236 = (v6475 * v3399)
  t237 = (v6487 | v5258)
  t238 = (v6496 - v6498)
  t239 = (v6489 | v5430)
  t240 = concat(extract<63:8>(v6528), ((v6533 == 0) ? 0x1 : 0x0))
  t241 = concat(extract<63:8>(v6528), 0x0)
  t242 = (v6618 - v6611)
  t243 = (v6628 + v6620)
  t244 = (v6647 * v6630)
  t245 = (v6660 + v6667)
  t246 = (v6669 - v6611)
  t247 = (v6682 - v6654)
  t248 = (v6698 + v6690)
  t249 = (v6710 | v5230)
  t250 = (v6700 * v6712)
  t251 = (v6630 - v6654)
  t252 = (v6732 - v6719)
  t253 = (v6654 + v6611)
  t254 = (v6752 + v6719)
  t255 = (v6768 + v6760)
  t256 = (v6786 | v4752)
  t257 = (v6788 | v4836)
  t258 = concat(0x0, ((v6807 == 0) ? 0x1 : 0x0))
  t259 = (v6811 | v4204)
  t260 = (v6813 | v4288)
  t261 = zext<?>(v6838)
  t262 = concat(0x0, ((v6832 == 0) ? 0x1 : 0x0))
  t263 = zext<?>(v6891)
  t264 = (v6899 | v6708)
  t265 = (v6928 | v6892)
  t266 = (v6942 * v6935)
  t267 = (v6948 + v6944)
  t268 = (v6973 + v3291)
  t269 = (v6983 * v6667)
  t270 = (v6989 + v6985)
  t271 = (v6999 * v3019)
  t272 = (v7005 * v6460)
  t273 = (v7001 * v6460)
  t274 = (v7015 * v6460)
  t275 = (v6975 * v7023)
  t276 = (v6991 + v7030)
  t277 = (v7053 + v7007)
  t278 = (v7055 * v3451)
  t279 = (v7011 + v3038)
  t280 = (v7097 - v6667)
  t281 = (v7099 + v7109)
  t282 = (v7111 - v6660)
  t283 = (v7125 * v7109)
  t284 = (v7127 + v7099)
  t285 = (v7131 - v6660)
  t286 = (v7163 + v7155)
  t287 = (v7204 * v7023)
  t288 = (v7218 + v7212)
  t289 = (v7245 + v7017)
  t290 = (v7247 * v3477)
  t291 = concat(0xdc3ac32329ba21, ((v5349 == 1) ? 0x1 : 0x0))
  t292 = concat(0xdc3ac32329ba21, (((v5349 == 1) ? 0x1 : 0x0) & ((v5435 == 1) ? 0x1 : 0x0)))
  t293 = concat(0xdc3ac32329ba21, ((((v5349 == 1) ? 0x1 : 0x0) & ((v5435 == 1) ? 0x1 : 0x0)) & ((v5263 == 1) ? 0x1 : 0x0)))
  t294 = zext<?>(v7347)
  t295 = zext<?>(v7352)
  t296 = zext<?>(v7428)
  t297 = concat(0x0, ((v4757 == 1) ? 0x1 : 0x0))
  t298 = concat(0x0, (((v4757 == 1) ? 0x1 : 0x0) & ((v4935 == 1) ? 0x1 : 0x0)))
  t299 = concat(0x0, ((((v4757 == 1) ? 0x1 : 0x0) & ((v4935 == 1) ? 0x1 : 0x0)) & ((v4841 == 1) ? 0x1 : 0x0)))
  t300 = zext<?>(v7452)
  t301 = zext<?>(v7455)
  t302 = concat(extract<63:8>(v7456), (((v4387 == 1) ? 0x1 : 0x0) & ((v4209 == 1) ? 0x1 : 0x0)))
  t303 = concat(extract<63:8>(v7456), ((((v4387 == 1) ? 0x1 : 0x0) & ((v4209 == 1) ? 0x1 : 0x0)) & ((v4293 == 1) ? 0x1 : 0x0)))
  t304 = concat(extract<63:8>(v7456), (((((v4387 == 1) ? 0x1 : 0x0) & ((v4209 == 1) ? 0x1 : 0x0)) & ((v4293 == 1) ? 0x1 : 0x0)) | ((((v4757 == 1) ? 0x1 : 0x0) & ((v4935 == 1) ? 0x1 : 0x0)) & ((v4841 == 1) ? 0x1 : 0x0))))
  t305 = zext<?>(v7480)
  t306 = zext<?>(v7483)
  t307 = concat(extract<63:8>(v7456), 0x0)
  t308 = concat(extract<63:8>(v7456), ((v6227 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v7515)
  t310 = zext<?>(v7532)
  t311 = (v7540 * v7305)
  t312 = extract<127:64>((zext<?>(v7540) * 0x618f6289150552ae))
  t313 = (v7542 + v7274)
  t314 = ((v7551 + v7291) + zext<?>(v7561))
  t315 = (v7575 + v7559)
  t316 = ((v7585 + v7567) + zext<?>(v7579))
  t317 = (v7617 * v7107)
  t318 = (v7634 * v7107)
  t319 = (v7640 * v6839)
  t320 = (v7660 + v7636)
  t321 = (v7692 + v7656)
  t322 = (v7700 + v7642)
  t323 = (v7724 | v7785)
  t324 = (v7810 - v7718)
  t325 = (v7818 * v7803)
  t326 = (v7830 + v7718)
  t327 = (v7846 + v7838)
  t328 = (v7848 + v7826)
  t329 = (v7924 - v7916)
  t330 = (v7934 + v7926)
  t331 = (v7936 * v7785)
  t332 = (v7950 - v7944)
  t333 = (v7972 - v7916)
  t334 = (v7974 - v7944)
  t335 = (v8000 + v7998)
  t336 = (v8010 + v7944)
  t337 = (v8034 + v8026)
  t338 = (v8079 * v7785)
  t339 = (v8069 - v8087)
  t340 = (v8099 + v8091)
  t341 = (v8091 - v8109)
  t342 = (v8121 + v8113)
  t343 = (v8123 * v5573)
  t344 = (v8113 - v8131)
  t345 = (v8143 + v8135)
  t346 = (v8165 + v8157)
  t347 = (v8179 + v8087)
  t348 = (v8187 + v8109)
  t349 = (v8195 + v8131)
  t350 = (v8227 + v8219)
  t351 = (v8229 + v6394)
  t352 = zext<?>(v8323)
  t353 = (v8424 * v8422)
  t354 = (v8430 >> 0x20)
  t355 = (v8439 >> 0x3c)
  t356 = (v8432 >> (zext<64>(extract<7:0>(v8441)) & 0x3f))
  t357 = (v8448 ^ v8426)
  t358 = (v8457 * v8422)
  t359 = (v8464 ^ v8420)
  t360 = (v8475 * v8468)
  t361 = -(v8477)
  t362 = (v8493 * v8468)
  t363 = -(v8495)
  t364 = (v8511 * v8468)
  t365 = -(v8513)
  t366 = (v8529 * v8468)
  t367 = (v8535 ^ v8420)
  t368 = (v8537 ^ v8531)
  t369 = (v8551 * v8468)
  t370 = (v8557 - v8553)
  t371 = extract<63:56>(v2059)
  t372 = extract<55:48>(v2059)
  t373 = extract<47:40>(v2059)
  t374 = extract<39:32>(v2059)
  t375 = extract<31:24>(v2059)
  t376 = extract<23:16>(v2059)
  t377 = extract<15:8>(v2059)
  t378 = extract<63:56>(v2050)
  t379 = extract<55:48>(v2050)
  t380 = extract<47:40>(v2050)
  t381 = extract<39:32>(v2050)
  t382 = extract<31:24>(v2050)
  t383 = extract<23:16>(v2050)
  t384 = extract<15:8>(v2050)
  t385 = extract<63:56>(v2056)
  t386 = extract<55:48>(v2056)
  t387 = extract<47:40>(v2056)
  t388 = extract<39:32>(v2056)
  t389 = extract<31:24>(v2056)
  t390 = extract<23:16>(v2056)
  t391 = extract<15:8>(v2056)
  t392 = extract<63:56>(v2048)
  t393 = extract<55:48>(v2048)
  t394 = extract<47:40>(v2048)
  t395 = extract<39:32>(v2048)
  t396 = extract<31:24>(v2048)
  t397 = extract<23:16>(v2048)
  t398 = extract<15:8>(v2048)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v2055)
  t407 = extract<55:48>(v2055)
  t408 = extract<47:40>(v2055)
  t409 = extract<39:32>(v2055)
  t410 = extract<31:24>(v2055)
  t411 = extract<23:16>(v2055)
  t412 = extract<15:8>(v2055)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2051)
  t421 = extract<55:48>(v2051)
  t422 = extract<47:40>(v2051)
  t423 = extract<39:32>(v2051)
  t424 = extract<31:24>(v2051)
  t425 = extract<23:16>(v2051)
  t426 = extract<15:8>(v2051)
  t427 = extract<63:56>(v2247)
  t428 = extract<55:48>(v2247)
  t429 = extract<47:40>(v2247)
  t430 = extract<39:32>(v2247)
  t431 = extract<31:24>(v2247)
  t432 = extract<23:16>(v2247)
  t433 = extract<15:8>(v2247)
  t434 = extract<63:56>(v2058)
  t435 = extract<55:48>(v2058)
  t436 = extract<47:40>(v2058)
  t437 = extract<39:32>(v2058)
  t438 = extract<31:24>(v2058)
  t439 = extract<23:16>(v2058)
  t440 = extract<15:8>(v2058)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2057)
  t449 = extract<55:48>(v2057)
  t450 = extract<47:40>(v2057)
  t451 = extract<39:32>(v2057)
  t452 = extract<31:24>(v2057)
  t453 = extract<23:16>(v2057)
  t454 = extract<15:8>(v2057)
  t455 = extract<63:56>(v3019)
  t456 = extract<55:48>(v3019)
  t457 = extract<47:40>(v3019)
  t458 = extract<39:32>(v3019)
  t459 = extract<31:24>(v3019)
  t460 = extract<23:16>(v3019)
  t461 = extract<15:8>(v3019)
  t462 = extract<63:56>(v3038)
  t463 = extract<55:48>(v3038)
  t464 = extract<47:40>(v3038)
  t465 = extract<39:32>(v3038)
  t466 = extract<31:24>(v3038)
  t467 = extract<23:16>(v3038)
  t468 = extract<15:8>(v3038)
  t469 = extract<63:56>(v3291)
  t470 = extract<55:48>(v3291)
  t471 = extract<47:40>(v3291)
  t472 = extract<39:32>(v3291)
  t473 = extract<31:24>(v3291)
  t474 = extract<23:16>(v3291)
  t475 = extract<15:8>(v3291)
  t476 = extract<63:56>(v3386)
  t477 = extract<55:48>(v3386)
  t478 = extract<47:40>(v3386)
  t479 = extract<39:32>(v3386)
  t480 = extract<31:24>(v3386)
  t481 = extract<23:16>(v3386)
  t482 = extract<15:8>(v3386)
  t483 = extract<63:56>(v3399)
  t484 = extract<55:48>(v3399)
  t485 = extract<47:40>(v3399)
  t486 = extract<39:32>(v3399)
  t487 = extract<31:24>(v3399)
  t488 = extract<23:16>(v3399)
  t489 = extract<15:8>(v3399)
  t490 = extract<63:56>(v3412)
  t491 = extract<55:48>(v3412)
  t492 = extract<47:40>(v3412)
  t493 = extract<39:32>(v3412)
  t494 = extract<31:24>(v3412)
  t495 = extract<23:16>(v3412)
  t496 = extract<15:8>(v3412)
  t497 = extract<63:56>(v3425)
  t498 = extract<55:48>(v3425)
  t499 = extract<47:40>(v3425)
  t500 = extract<39:32>(v3425)
  t501 = extract<31:24>(v3425)
  t502 = extract<23:16>(v3425)
  t503 = extract<15:8>(v3425)
  t504 = extract<63:56>(v3451)
  t505 = extract<55:48>(v3451)
  t506 = extract<47:40>(v3451)
  t507 = extract<39:32>(v3451)
  t508 = extract<31:24>(v3451)
  t509 = extract<23:16>(v3451)
  t510 = extract<15:8>(v3451)
  t511 = extract<63:56>(v3464)
  t512 = extract<55:48>(v3464)
  t513 = extract<47:40>(v3464)
  t514 = extract<39:32>(v3464)
  t515 = extract<31:24>(v3464)
  t516 = extract<23:16>(v3464)
  t517 = extract<15:8>(v3464)
  t518 = extract<31:24>(v3042)
  t519 = extract<23:16>(v3042)
  t520 = extract<15:8>(v3042)
  t521 = extract<31:0>(v3042)
  t522 = extract<63:56>(v3597)
  t523 = extract<55:48>(v3597)
  t524 = extract<47:40>(v3597)
  t525 = extract<39:32>(v3597)
  t526 = extract<31:24>(v3597)
  t527 = extract<23:16>(v3597)
  t528 = extract<15:8>(v3597)
  t529 = extract<63:56>(v3686)
  t530 = extract<55:48>(v3686)
  t531 = extract<47:40>(v3686)
  t532 = extract<39:32>(v3686)
  t533 = extract<31:24>(v3686)
  t534 = extract<23:16>(v3686)
  t535 = extract<15:8>(v3686)
  t536 = extract<63:56>(v3848)
  t537 = extract<55:48>(v3848)
  t538 = extract<47:40>(v3848)
  t539 = extract<39:32>(v3848)
  t540 = extract<31:24>(v3848)
  t541 = extract<23:16>(v3848)
  t542 = extract<15:8>(v3848)
  t543 = extract<63:56>(v3935)
  t544 = extract<55:48>(v3935)
  t545 = extract<47:40>(v3935)
  t546 = extract<39:32>(v3935)
  t547 = extract<31:24>(v3935)
  t548 = extract<23:16>(v3935)
  t549 = extract<15:8>(v3935)
  t550 = extract<63:56>(v3477)
  t551 = extract<55:48>(v3477)
  t552 = extract<47:40>(v3477)
  t553 = extract<39:32>(v3477)
  t554 = extract<31:24>(v3477)
  t555 = extract<23:16>(v3477)
  t556 = extract<15:8>(v3477)
  t557 = extract<63:56>(v3283)
  t558 = extract<55:48>(v3283)
  t559 = extract<47:40>(v3283)
  t560 = extract<39:32>(v3283)
  t561 = extract<31:24>(v3283)
  t562 = extract<23:16>(v3283)
  t563 = extract<15:8>(v3283)
  t564 = extract<63:56>(v4204)
  t565 = extract<55:48>(v4204)
  t566 = extract<47:40>(v4204)
  t567 = extract<39:32>(v4204)
  t568 = extract<31:24>(v4204)
  t569 = extract<23:16>(v4204)
  t570 = extract<15:8>(v4204)
  t571 = ((v4209 == 1) ? 0x1 : 0x0)
  t572 = extract<63:56>(v4288)
  t573 = extract<55:48>(v4288)
  t574 = extract<47:40>(v4288)
  t575 = extract<39:32>(v4288)
  t576 = extract<31:24>(v4288)
  t577 = extract<23:16>(v4288)
  t578 = extract<15:8>(v4288)
  t579 = ((v4293 == 1) ? 0x1 : 0x0)
  t580 = extract<31:0>(v4306)
  t581 = extract<63:56>(v4382)
  t582 = extract<55:48>(v4382)
  t583 = extract<47:40>(v4382)
  t584 = extract<39:32>(v4382)
  t585 = extract<31:24>(v4382)
  t586 = extract<23:16>(v4382)
  t587 = extract<15:8>(v4382)
  t588 = ((v4387 == 1) ? 0x1 : 0x0)
  t589 = extract<31:0>(v4402)
  t590 = (((v4293 == 1) ? 0x1 : 0x0) & ((v4209 == 1) ? 0x1 : 0x0))
  t591 = zext<?>(v4421)
  t592 = (v4422 & extract<31:0>(v4402))
  t593 = extract<63:56>(v4473)
  t594 = extract<55:48>(v4473)
  t595 = extract<47:40>(v4473)
  t596 = extract<39:32>(v4473)
  t597 = extract<31:24>(v4473)
  t598 = extract<23:16>(v4473)
  t599 = extract<15:8>(v4473)
  t600 = extract<63:56>(v4752)
  t601 = extract<55:48>(v4752)
  t602 = extract<47:40>(v4752)
  t603 = extract<39:32>(v4752)
  t604 = extract<31:24>(v4752)
  t605 = extract<23:16>(v4752)
  t606 = extract<15:8>(v4752)
  t607 = ((v4757 == 1) ? 0x1 : 0x0)
  t608 = extract<63:56>(v4836)
  t609 = extract<55:48>(v4836)
  t610 = extract<47:40>(v4836)
  t611 = extract<39:32>(v4836)
  t612 = extract<31:24>(v4836)
  t613 = extract<23:16>(v4836)
  t614 = extract<15:8>(v4836)
  t615 = ((v4841 == 1) ? 0x1 : 0x0)
  t616 = extract<31:0>(v4854)
  t617 = extract<63:56>(v4930)
  t618 = extract<55:48>(v4930)
  t619 = extract<47:40>(v4930)
  t620 = extract<39:32>(v4930)
  t621 = extract<31:24>(v4930)
  t622 = extract<23:16>(v4930)
  t623 = extract<15:8>(v4930)
  t624 = ((v4935 == 1) ? 0x1 : 0x0)
  t625 = ((((v4841 == 1) ? 0x1 : 0x0) & ((v4757 == 1) ? 0x1 : 0x0)) & ((v4935 == 1) ? 0x1 : 0x0))
  t626 = zext<?>(v4961)
  t627 = (v4962 | v4425)
  t628 = extract<63:56>(v5024)
  t629 = extract<55:48>(v5024)
  t630 = extract<47:40>(v5024)
  t631 = extract<39:32>(v5024)
  t632 = extract<31:24>(v5024)
  t633 = extract<23:16>(v5024)
  t634 = extract<15:8>(v5024)
  t635 = (v4965 & 0x1)
  t636 = extract<63:56>(v5071)
  t637 = extract<55:48>(v5071)
  t638 = extract<47:40>(v5071)
  t639 = extract<39:32>(v5071)
  t640 = extract<31:24>(v5070)
  t641 = extract<23:16>(v5070)
  t642 = extract<15:8>(v5070)
  t643 = extract<63:56>(v5258)
  t644 = extract<55:48>(v5258)
  t645 = extract<47:40>(v5258)
  t646 = extract<39:32>(v5258)
  t647 = extract<31:24>(v5258)
  t648 = extract<23:16>(v5258)
  t649 = extract<15:8>(v5258)
  t650 = extract<63:56>(v5344)
  t651 = extract<55:48>(v5344)
  t652 = extract<47:40>(v5344)
  t653 = extract<39:32>(v5344)
  t654 = extract<31:24>(v5344)
  t655 = extract<23:16>(v5344)
  t656 = extract<15:8>(v5344)
  t657 = ((v5349 == 1) ? 0x1 : 0x0)
  t658 = extract<63:56>(v5430)
  t659 = extract<55:48>(v5430)
  t660 = extract<47:40>(v5430)
  t661 = extract<39:32>(v5430)
  t662 = extract<31:24>(v5430)
  t663 = extract<23:16>(v5430)
  t664 = extract<15:8>(v5430)
  t665 = ((v5435 == 1) ? 0x1 : 0x0)
  t666 = extract<63:56>(v5247)
  t667 = extract<55:48>(v5247)
  t668 = extract<47:40>(v5247)
  t669 = extract<39:32>(v5247)
  t670 = extract<31:24>(v5247)
  t671 = extract<23:16>(v5247)
  t672 = extract<15:8>(v5247)
  t673 = extract<31:0>(v5362)
  t674 = ((((v5349 == 1) ? 0x1 : 0x0) & ((v5263 == 1) ? 0x1 : 0x0)) & ((v5435 == 1) ? 0x1 : 0x0))
  t675 = zext<?>(v5568)
  t676 = (v5569 & 0x1)
  t677 = extract<63:56>(v5573)
  t678 = extract<55:48>(v5573)
  t679 = extract<47:40>(v5573)
  t680 = extract<39:32>(v5573)
  t681 = extract<31:24>(v5572)
  t682 = extract<23:16>(v5572)
  t683 = extract<15:8>(v5572)
  t684 = zext<?>(v3474)
  t685 = ((v6227 == 1) ? 0x1 : 0x0)
  t686 = extract<63:56>(v6284)
  t687 = extract<55:48>(v6284)
  t688 = extract<47:40>(v6284)
  t689 = extract<39:32>(v6284)
  t690 = extract<31:24>(v6284)
  t691 = extract<23:16>(v6284)
  t692 = extract<15:8>(v6284)
  t693 = zext<?>(v6379)
  t694 = extract<63:56>(v6394)
  t695 = extract<55:48>(v6394)
  t696 = extract<47:40>(v6394)
  t697 = extract<39:32>(v6394)
  t698 = extract<31:24>(v6394)
  t699 = extract<23:16>(v6394)
  t700 = extract<15:8>(v6394)
  t701 = extract<63:56>(v6669)
  t702 = extract<55:48>(v6669)
  t703 = extract<47:40>(v6669)
  t704 = extract<39:32>(v6669)
  t705 = extract<31:24>(v6669)
  t706 = extract<23:16>(v6669)
  t707 = extract<15:8>(v6669)
  t708 = extract<31:0>(v3935)
  t709 = extract<63:56>(v6843)
  t710 = extract<55:48>(v6843)
  t711 = extract<47:40>(v6843)
  t712 = extract<39:32>(v6843)
  t713 = extract<31:24>(v6843)
  t714 = extract<23:16>(v6843)
  t715 = extract<15:8>(v6843)
  t716 = extract<63:56>(v6483)
  t717 = extract<55:48>(v6483)
  t718 = extract<47:40>(v6483)
  t719 = extract<39:32>(v6483)
  t720 = extract<31:24>(v6483)
  t721 = extract<23:16>(v6483)
  t722 = extract<15:8>(v6483)
  t723 = extract<63:56>(v6599)
  t724 = extract<55:48>(v6599)
  t725 = extract<47:40>(v6599)
  t726 = extract<39:32>(v6599)
  t727 = extract<31:24>(v6599)
  t728 = extract<23:16>(v6599)
  t729 = extract<15:8>(v6599)
  t730 = extract<63:56>(v6778)
  t731 = extract<55:48>(v6778)
  t732 = extract<47:40>(v6778)
  t733 = extract<39:32>(v6778)
  t734 = extract<31:24>(v6778)
  t735 = extract<23:16>(v6778)
  t736 = extract<15:8>(v6778)
  t737 = (extract<31:0>(v6809) & extract<31:0>(v6889))
  t738 = extract<63:56>(v6901)
  t739 = extract<55:48>(v6901)
  t740 = extract<47:40>(v6901)
  t741 = extract<39:32>(v6901)
  t742 = extract<31:24>(v6901)
  t743 = extract<23:16>(v6901)
  t744 = extract<15:8>(v6901)
  t745 = extract<63:56>(v7034)
  t746 = extract<55:48>(v7034)
  t747 = extract<47:40>(v7034)
  t748 = extract<39:32>(v7034)
  t749 = extract<31:24>(v7034)
  t750 = extract<23:16>(v7034)
  t751 = extract<15:8>(v7034)
  t752 = extract<63:56>(v7063)
  t753 = extract<55:48>(v7063)
  t754 = extract<47:40>(v7063)
  t755 = extract<39:32>(v7063)
  t756 = extract<31:24>(v7063)
  t757 = extract<23:16>(v7063)
  t758 = extract<15:8>(v7063)
  t759 = extract<63:56>(v7078)
  t760 = extract<55:48>(v7078)
  t761 = extract<47:40>(v7078)
  t762 = extract<39:32>(v7078)
  t763 = extract<31:24>(v7078)
  t764 = extract<23:16>(v7078)
  t765 = extract<15:8>(v7078)
  t766 = extract<63:56>(v7177)
  t767 = extract<55:48>(v7177)
  t768 = extract<47:40>(v7177)
  t769 = extract<39:32>(v7177)
  t770 = extract<31:24>(v7177)
  t771 = extract<23:16>(v7177)
  t772 = extract<15:8>(v7177)
  t773 = extract<63:56>(v7226)
  t774 = extract<55:48>(v7226)
  t775 = extract<47:40>(v7226)
  t776 = extract<39:32>(v7226)
  t777 = extract<31:24>(v7226)
  t778 = extract<23:16>(v7226)
  t779 = extract<15:8>(v7226)
  t780 = extract<63:56>(v7255)
  t781 = extract<55:48>(v7255)
  t782 = extract<47:40>(v7255)
  t783 = extract<39:32>(v7255)
  t784 = extract<31:24>(v7255)
  t785 = extract<23:16>(v7255)
  t786 = extract<15:8>(v7255)
  t787 = ((((v5349 == 1) ? 0x1 : 0x0) & ((v5435 == 1) ? 0x1 : 0x0)) & ((v5263 == 1) ? 0x1 : 0x0))
  t788 = zext<?>(v7346)
  t789 = (v7347 & 0x1)
  t790 = (v7352 | 0x1)
  t791 = extract<31:0>(v7445)
  t792 = (((((v4387 == 1) ? 0x1 : 0x0) & ((v4209 == 1) ? 0x1 : 0x0)) & ((v4293 == 1) ? 0x1 : 0x0)) | ((((v4757 == 1) ? 0x1 : 0x0) & ((v4935 == 1) ? 0x1 : 0x0)) & ((v4841 == 1) ? 0x1 : 0x0)))
  t793 = zext<?>(v7479)
  t794 = (v7480 & 0x1)
  t795 = zext<?>(v7514)
  t796 = (v7428 | v7483)
  t797 = extract<63:56>(v7577)
  t798 = extract<55:48>(v7577)
  t799 = extract<47:40>(v7577)
  t800 = extract<39:32>(v7577)
  t801 = extract<31:24>(v7577)
  t802 = extract<23:16>(v7577)
  t803 = extract<15:8>(v7577)
  t804 = extract<63:56>(v7587)
  t805 = extract<55:48>(v7587)
  t806 = extract<47:40>(v7587)
  t807 = extract<39:32>(v7587)
  t808 = extract<31:24>(v7587)
  t809 = extract<23:16>(v7587)
  t810 = extract<15:8>(v7587)
  t811 = extract<63:56>(v7619)
  t812 = extract<55:48>(v7619)
  t813 = extract<47:40>(v7619)
  t814 = extract<39:32>(v7619)
  t815 = extract<31:24>(v7619)
  t816 = extract<23:16>(v7619)
  t817 = extract<15:8>(v7619)
  t818 = extract<63:56>(v7856)
  t819 = extract<55:48>(v7856)
  t820 = extract<47:40>(v7856)
  t821 = extract<39:32>(v7856)
  t822 = extract<31:24>(v7856)
  t823 = extract<23:16>(v7856)
  t824 = extract<15:8>(v7856)
  t825 = extract<63:56>(v8050)
  t826 = extract<55:48>(v8050)
  t827 = extract<47:40>(v8050)
  t828 = extract<39:32>(v8050)
  t829 = extract<31:24>(v8050)
  t830 = extract<23:16>(v8050)
  t831 = extract<15:8>(v8050)
  t832 = concat(v7607, v7608, v7609, v7610, v7611, v7612, v7613, v7614, v7596, v7597, v7598, v7599, v7600, v7601, v7602, v7603)
  t833 = extract<63:56>(v8295)
  t834 = extract<55:48>(v8295)
  t835 = extract<47:40>(v8295)
  t836 = extract<39:32>(v8295)
  t837 = extract<31:24>(v8295)
  t838 = extract<23:16>(v8295)
  t839 = extract<15:8>(v8295)
  t840 = extract<63:56>(v8299)
  t841 = extract<55:48>(v8299)
  t842 = extract<47:40>(v8299)
  t843 = extract<39:32>(v8299)
  t844 = extract<31:24>(v8299)
  t845 = extract<23:16>(v8299)
  t846 = extract<15:8>(v8299)
  t847 = extract<63:56>(v8315)
  t848 = extract<55:48>(v8315)
  t849 = extract<47:40>(v8315)
  t850 = extract<39:32>(v8315)
  t851 = extract<31:24>(v8315)
  t852 = extract<23:16>(v8315)
  t853 = extract<15:8>(v8315)
  t854 = extract<63:56>(v8273)
  t855 = extract<55:48>(v8273)
  t856 = extract<47:40>(v8273)
  t857 = extract<39:32>(v8273)
  t858 = extract<31:24>(v8273)
  t859 = extract<23:16>(v8273)
  t860 = extract<15:8>(v8273)
  t861 = extract<63:56>(v8307)
  t862 = extract<55:48>(v8307)
  t863 = extract<47:40>(v8307)
  t864 = extract<39:32>(v8307)
  t865 = extract<31:24>(v8307)
  t866 = extract<23:16>(v8307)
  t867 = extract<15:8>(v8307)
  t868 = extract<7:0>(v8553)
  t869 = (0x2 * extract<7:0>(v8553))
  t870 = (0x3 * extract<7:0>(v8553))
  t871 = (0x4 * extract<7:0>(v8553))
  t872 = (0x5 * extract<7:0>(v8553))
  t873 = (0x6 * extract<7:0>(v8553))
  t874 = (0x7 * extract<7:0>(v8553))
  t875 = (0x8 * extract<7:0>(v8553))
  t876 = (0x9 * extract<7:0>(v8553))
  t877 = (0xa * extract<7:0>(v8553))
  t878 = (0xb * extract<7:0>(v8553))
  t879 = (0xc * extract<7:0>(v8553))
  t880 = (0xd * extract<7:0>(v8553))
  t881 = (0xe * extract<7:0>(v8553))
  t882 = (0xf * extract<7:0>(v8553))
  t883 = (0x10 * extract<7:0>(v8553))
  t884 = (0x11 * extract<7:0>(v8553))
  t885 = (0x12 * extract<7:0>(v8553))
  t886 = (0x13 * extract<7:0>(v8553))
  t887 = (0x14 * extract<7:0>(v8553))
  t888 = (0x15 * extract<7:0>(v8553))
  t889 = (0x16 * extract<7:0>(v8553))
  t890 = (0x17 * extract<7:0>(v8553))
  t891 = (0x18 * extract<7:0>(v8553))
  t892 = (0x19 * extract<7:0>(v8553))
  t893 = (0x1a * extract<7:0>(v8553))
  t894 = (0x1b * extract<7:0>(v8553))
  t895 = (0x1c * extract<7:0>(v8553))
  t896 = (0x1d * extract<7:0>(v8553))
  t897 = (0x1e * extract<7:0>(v8553))
  t898 = (0x1f * extract<7:0>(v8553))
  t899 = (0x20 * extract<7:0>(v8553))
  t900 = (0x21 * extract<7:0>(v8553))
  t901 = (0x22 * extract<7:0>(v8553))
  t902 = (0x23 * extract<7:0>(v8553))
  t903 = (0x24 * extract<7:0>(v8553))
  t904 = (0x25 * extract<7:0>(v8553))
  t905 = (0x26 * extract<7:0>(v8553))
  t906 = (0x27 * extract<7:0>(v8553))
  t907 = (0x28 * extract<7:0>(v8553))
  t908 = (0x29 * extract<7:0>(v8553))
  t909 = (0x2a * extract<7:0>(v8553))
  t910 = (0x2b * extract<7:0>(v8553))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18161dc88: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18081fb41: mov rbp, rsp
    rbp = v2770;

    // 0x18081fb4b: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18081fb53: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18081fb5b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18081fb9b: mov rsi, rcx
    rsi = v2854;

    // 0x18081fbac: mov rax, rdi
    rax = v2871;

    // 0x18081fbbf: imul rcx, rsi
    rcx = v2891;

    // 0x18081fbd3: mov rax, r10
    rax = v2794;

    // 0x18081fbd6: mov r9, r10
    r9 = v2794;

    // 0x18081fbd9: xor r9, r8
    r9 = v2919;

    // 0x18081fbe0: mov rcx, r9
    rcx = v2932;

    // 0x18081fbe7: mov rbx, r9
    rbx = v2932;

    // 0x18081fbfb: mov r11, rax
    r11 = v2921;

    // 0x18081fbfe: xor r11, r10
    r11 = v2961;

    // 0x18081fc05: mov rcx, r11
    rcx = v2972;

    // 0x18081fc0c: mov r14, r11
    r14 = v2972;

    // 0x18081fc20: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18081fc3d: imul rcx, rsi
    rcx = t1;

    // 0x18081fc41: mov rsi, rcx
    rsi = v3038;

    // 0x18081fc77: mov r9, rax
    r9 = v2921;

    // 0x18081fc7a: xor r9, r8
    r9 = v3090;

    // 0x18081fc81: mov rcx, r9
    rcx = v3112;

    // 0x18081fc88: mov r10, r9
    r10 = v3112;

    // 0x18081fcbb: xor rax, r8
    rax = v3175;

    // 0x18081fcc2: mov rcx, rax
    rcx = v3184;

    // 0x18081fcc9: mov r10, rax
    r10 = v3184;

    // 0x18081fd04: mov r8, rcx
    r8 = v3263;

    // 0x18081fd0e: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x18081fd20: imul r10, r9
    r10 = t2;

    // 0x18081fd24: add r10, qword ptr [r12 + 0xa0]
    r10 = t3;

    // 0x18081fd3d: mov r14, r15
    r14 = v2792;

    // 0x18081fd68: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18081fd74: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18081fd7f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18081fd88: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18081fd94: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18081fd9d: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x18081fdbb: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18081fdca: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18081fdd9: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x18081fe28: mov rdx, rdi
    rdx = v2871;

    // 0x18081fe3b: mov r15, qword ptr [rbp - 0x28]
    r15 = v2854;

    // 0x18081fe3f: imul r8, r15
    r8 = v3548;

    // 0x18081fe60: add r8, r9
    r8 = t4;

    // 0x18081fe63: add r8, rdx
    r8 = t5;

    // 0x18081fe81: mov rdx, rdi
    rdx = v2871;

    // 0x18081fe94: imul r8, r15
    r8 = v3639;

    // 0x18081feb5: add r8, r9
    r8 = t6;

    // 0x18081feb8: add r8, rdx
    r8 = t7;

    // 0x18081fed6: mov rdx, rdi
    rdx = v2871;

    // 0x18081fee9: imul r8, r15
    r8 = v3728;

    // 0x18081ff0e: mov rdx, rdi
    rdx = v2871;

    // 0x18081ff21: imul r8, r15
    r8 = v3790;

    // 0x18081ff49: add r8, r9
    r8 = t8;

    // 0x18081ff4c: add r8, rdx
    r8 = t9;

    // 0x18081ff7a: imul rdx, r15
    rdx = v3888;

    // 0x18081ff9b: add rdi, r9
    rdi = t10;

    // 0x18081ff9e: add rdi, rdx
    rdi = t11;

    // 0x18081ffbd: sub rcx, r10
    rcx = t12;

    // 0x18081ffe7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2824;

    // 0x18081fff8: imul rcx, rdx
    rcx = v3969;

    // 0x18081fffc: mov rdi, qword ptr [rcx + r10]
    rdi = v3935;

    // 0x18082000a: mov r10, rdi
    r10 = v4043;

    // 0x18082000d: xor r10, rdx
    r10 = t13;

    // 0x180820010: imul r10, rdx
    r10 = t14;

    // 0x180820014: mov rcx, r10
    rcx = v4056;

    // 0x180820017: shr rcx, 0x3c
    rcx = t15;

    // 0x18082001b: mov r8, r10
    r8 = v4056;

    // 0x18082001e: shr r8, 0x20
    r8 = t16;

    // 0x180820022: shr r8, cl
    r8 = t17;

    // 0x180820025: xor r8, r10
    r8 = t18;

    // 0x180820028: imul r8, rdx
    r8 = t19;

    // 0x180820036: mov r10, rdi
    r10 = v4043;

    // 0x180820039: xor r10, rdx
    r10 = t20;

    // 0x18082003c: imul r10, rdx
    r10 = t21;

    // 0x180820040: mov rcx, r10
    rcx = v4107;

    // 0x180820043: shr rcx, 0x3c
    rcx = t22;

    // 0x180820047: mov r14, r10
    r14 = v4107;

    // 0x18082004a: shr r14, 0x20
    r14 = t23;

    // 0x18082004e: shr r14, cl
    r14 = t24;

    // 0x180820051: xor r14, r10
    r14 = t25;

    // 0x180820054: imul r14, rdx
    r14 = t26;

    // 0x18082006f: sub r10, r9
    r10 = t27;

    // 0x180820080: add r11, r10
    r11 = t28;

    // 0x180820083: sub r11, r12
    r11 = t29;

    // 0x180820086: xor r14, r8
    r14 = t30;

    // 0x180820093: xor rax, r14
    rax = t31;

    // 0x18082009d: sete sil
    rsi = t32;

    // 0x1808200af: mov r14, rdi
    r14 = v4043;

    // 0x1808200b2: xor r14, rdx
    r14 = t33;

    // 0x1808200b5: imul r14, rdx
    r14 = t34;

    // 0x1808200b9: mov rcx, r14
    rcx = v4239;

    // 0x1808200bc: shr rcx, 0x3c
    rcx = t35;

    // 0x1808200c0: mov r15, r14
    r15 = v4239;

    // 0x1808200c3: shr r15, 0x20
    r15 = t36;

    // 0x1808200c7: shr r15, cl
    r15 = t37;

    // 0x1808200ca: xor r15, r14
    r15 = t38;

    // 0x1808200cd: imul r15, rdx
    r15 = t39;

    // 0x1808200d1: xor r15, r8
    r15 = t40;

    // 0x1808200de: xor rax, r15
    rax = t41;

    // 0x1808200e8: sete al
    rax = t42;

    // 0x1808200f8: mov r14, rdi
    r14 = v4043;

    // 0x1808200fb: xor r14, rdx
    r14 = t43;

    // 0x1808200fe: imul r14, rdx
    r14 = t44;

    // 0x180820102: mov rcx, r14
    rcx = v4323;

    // 0x180820105: shr rcx, 0x3c
    rcx = t45;

    // 0x180820109: mov r15, r14
    r15 = v4323;

    // 0x18082010c: shr r15, 0x20
    r15 = t46;

    // 0x180820110: shr r15, cl
    r15 = t47;

    // 0x180820113: xor r15, r14
    r15 = t48;

    // 0x180820116: imul r15, rdx
    r15 = t49;

    // 0x18082011a: mov ecx, eax
    rcx = t50;

    // 0x18082011c: and cl, sil
    rcx = t51;

    // 0x18082011f: xor r15, r8
    r15 = t52;

    // 0x18082012c: xor rax, r15
    rax = t53;

    // 0x18082013b: sete al
    rax = t54;

    // 0x180820148: add r10, rdx
    r10 = t55;

    // 0x18082014b: movzx edx, cl
    rdx = t56;

    // 0x18082014e: and edx, eax
    rdx = t57;

    // 0x180820150: imul r11, rdx
    r11 = t58;

    // 0x180820154: sub r10, r12
    r10 = t59;

    // 0x180820157: sub r10, r11
    r10 = t60;

    // 0x18082015a: imul r10, qword ptr [rbp - 0x20]
    r10 = v4445;

    // 0x18082015f: add r12, r9
    r12 = t61;

    // 0x180820162: add r12, r11
    r12 = t62;

    // 0x180820165: add r12, r10
    r12 = t63;

    // 0x180820179: mov r9, qword ptr [rbp - 0x60]
    r9 = v2921;

    // 0x18082017d: xor r9, rsi
    r9 = v4492;

    // 0x180820184: mov rcx, r9
    rcx = v4503;

    // 0x18082018b: mov r10, r9
    r10 = v4503;

    // 0x180820198: mov r14, r10
    r14 = v4532;

    // 0x1808201a5: mov r15, qword ptr [rbp - 0x38]
    r15 = v3386;

    // 0x1808201a9: mov r11, r15
    r11 = v4543;

    // 0x1808201ac: xor r11, r9
    r11 = t64;

    // 0x1808201af: imul r11, r9
    r11 = t65;

    // 0x1808201b3: mov rcx, r11
    rcx = v4554;

    // 0x1808201b6: shr rcx, 0x3c
    rcx = t66;

    // 0x1808201ba: mov r10, r11
    r10 = v4554;

    // 0x1808201bd: shr r10, 0x20
    r10 = t67;

    // 0x1808201c1: shr r10, cl
    r10 = t68;

    // 0x1808201d2: xor r10, r11
    r10 = t69;

    // 0x1808201d5: imul r10, r9
    r10 = t70;

    // 0x1808201e3: mov rsi, r15
    rsi = v4543;

    // 0x1808201e6: mov r11, r15
    r11 = v4543;

    // 0x1808201e9: xor rsi, rax
    rsi = t71;

    // 0x1808201ec: imul rsi, rax
    rsi = t72;

    // 0x1808201f0: mov rcx, rsi
    rcx = v4629;

    // 0x1808201f3: shr rcx, 0x3c
    rcx = t73;

    // 0x1808201f7: mov r9, rsi
    r9 = v4629;

    // 0x1808201fa: shr r9, 0x20
    r9 = t74;

    // 0x1808201fe: shr r9, cl
    r9 = t75;

    // 0x180820201: xor r9, rsi
    r9 = t76;

    // 0x180820204: imul r9, rax
    r9 = t77;

    // 0x18082022c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2854;

    // 0x180820243: sub rax, rsi
    rax = v4729;

    // 0x180820246: imul rax, rcx
    rax = v4731;

    // 0x18082024a: xor r10, r9
    r10 = t78;

    // 0x180820257: xor rcx, r10
    rcx = t79;

    // 0x180820261: sete r15b
    r15 = t80;

    // 0x180820273: mov r13, r11
    r13 = v4620;

    // 0x180820276: xor r11, r10
    r11 = t81;

    // 0x180820279: imul r11, r10
    r11 = t82;

    // 0x18082027d: mov rcx, r11
    rcx = v4787;

    // 0x180820280: shr rcx, 0x3c
    rcx = t83;

    // 0x180820284: mov r14, r11
    r14 = v4787;

    // 0x180820287: shr r14, 0x20
    r14 = t84;

    // 0x18082028b: shr r14, cl
    r14 = t85;

    // 0x18082028e: xor r14, r11
    r14 = t86;

    // 0x180820291: imul r14, r10
    r14 = t87;

    // 0x180820295: xor r14, r9
    r14 = t88;

    // 0x1808202a2: xor rcx, r14
    rcx = t89;

    // 0x1808202ac: sete r12b
    r12 = t90;

    // 0x1808202be: mov r11, r13
    r11 = v4778;

    // 0x1808202c1: xor r11, r10
    r11 = t91;

    // 0x1808202c4: imul r11, r10
    r11 = t92;

    // 0x1808202c8: mov rcx, r11
    rcx = v4871;

    // 0x1808202cb: shr rcx, 0x3c
    rcx = t93;

    // 0x1808202cf: mov r14, r11
    r14 = v4871;

    // 0x1808202d2: shr r14, 0x20
    r14 = t94;

    // 0x1808202d6: shr r14, cl
    r14 = t95;

    // 0x1808202d9: xor r14, r11
    r14 = t96;

    // 0x1808202dc: imul r14, r10
    r14 = t97;

    // 0x1808202e0: xor r14, r9
    r14 = t98;

    // 0x1808202e3: mov ecx, r12d
    rcx = t99;

    // 0x1808202e6: and cl, r15b
    rcx = t100;

    // 0x1808202f3: xor r9, r14
    r9 = t101;

    // 0x1808202fd: sete r9b
    r9 = t102;

    // 0x180820305: and cl, r9b
    rcx = t103;

    // 0x180820308: movzx ecx, cl
    rcx = t104;

    // 0x18082030b: or ecx, edx
    rcx = t105;

    // 0x18082030d: mov r10, rcx
    r10 = v4966;

    // 0x18082031a: xor rdi, rdx
    rdi = t106;

    // 0x18082031d: imul rdi, rdx
    rdi = t107;

    // 0x180820321: mov rcx, rdi
    rcx = v4984;

    // 0x180820324: shr rcx, 0x3c
    rcx = t108;

    // 0x180820328: mov r9, rdi
    r9 = v4984;

    // 0x18082032b: shr r9, 0x20
    r9 = t109;

    // 0x18082032f: shr r9, cl
    r9 = t110;

    // 0x180820332: xor r9, rdi
    r9 = t111;

    // 0x180820335: imul r9, rdx
    r9 = t112;

    // 0x180820339: xor r9, r8
    r9 = t113;

    // 0x180820343: add rax, rsi
    rax = v4739;

    // 0x180820346: mov rcx, r9
    rcx = v5024;

    // 0x180820349: sub rcx, rax
    rcx = t114;

    // 0x180820356: add r14, rcx
    r14 = t115;

    // 0x180820359: and r10d, ebx
    r10 = t116;

    // 0x18082036a: mov r8, qword ptr [rbp - 0x88]
    r8 = v3451;

    // 0x180820371: mov rdi, r8
    rdi = v5091;

    // 0x180820374: xor rdi, rsi
    rdi = t117;

    // 0x180820377: imul rdi, rsi
    rdi = t118;

    // 0x18082037b: mov rcx, rdi
    rcx = v5102;

    // 0x18082037e: shr rcx, 0x3c
    rcx = t119;

    // 0x180820382: mov rdx, rdi
    rdx = v5102;

    // 0x180820385: shr rdx, 0x20
    rdx = t120;

    // 0x180820389: shr rdx, cl
    rdx = t121;

    // 0x18082038c: imul r14, r10
    r14 = t122;

    // 0x180820390: add r14, rax
    r14 = t123;

    // 0x180820393: xor rdx, rdi
    rdx = t124;

    // 0x180820396: imul rdx, rsi
    rdx = t125;

    // 0x1808203a4: mov rdi, r8
    rdi = v5091;

    // 0x1808203a7: mov r9, r8
    r9 = v5091;

    // 0x1808203aa: xor rdi, rsi
    rdi = t126;

    // 0x1808203ad: imul rdi, rsi
    rdi = t127;

    // 0x1808203b1: mov rcx, rdi
    rcx = v5167;

    // 0x1808203b4: shr rcx, 0x3c
    rcx = t128;

    // 0x1808203b8: mov rax, rdi
    rax = v5167;

    // 0x1808203bb: shr rax, 0x20
    rax = t129;

    // 0x1808203bf: shr rax, cl
    rax = t130;

    // 0x1808203c2: xor rax, rdi
    rax = t131;

    // 0x1808203c5: imul rax, rsi
    rax = t132;

    // 0x1808203c9: mov r11, qword ptr [rbp - 0x48]
    r11 = v2796;

    // 0x1808203df: sub rsi, r14
    rsi = t133;

    // 0x1808203e9: imul rsi, rcx
    rsi = v5222;

    // 0x1808203ed: mov r12, rsi
    r12 = v5243;

    // 0x1808203f0: xor rdx, rax
    rdx = t134;

    // 0x1808203fd: xor rcx, rdx
    rcx = t135;

    // 0x180820407: sete r8b
    r8 = t136;

    // 0x180820419: mov rsi, r9
    rsi = v5158;

    // 0x18082041c: mov r10, r9
    r10 = v5158;

    // 0x18082041f: xor rsi, rdx
    rsi = t137;

    // 0x180820422: imul rsi, rdx
    rsi = t138;

    // 0x180820426: mov rcx, rsi
    rcx = v5295;

    // 0x180820429: shr rcx, 0x3c
    rcx = t139;

    // 0x18082042d: mov rdi, rsi
    rdi = v5295;

    // 0x180820430: shr rdi, 0x20
    rdi = t140;

    // 0x180820434: shr rdi, cl
    rdi = t141;

    // 0x180820437: xor rdi, rsi
    rdi = t142;

    // 0x18082043a: imul rdi, rdx
    rdi = t143;

    // 0x18082043e: xor rdi, rax
    rdi = t144;

    // 0x18082044b: xor rcx, rdi
    rcx = t145;

    // 0x180820455: sete r9b
    r9 = t146;

    // 0x180820467: mov rsi, r10
    rsi = v5286;

    // 0x18082046a: mov r15, r10
    r15 = v5286;

    // 0x18082046d: xor rsi, rdx
    rsi = t147;

    // 0x180820470: imul rsi, rdx
    rsi = t148;

    // 0x180820474: mov rcx, rsi
    rcx = v5381;

    // 0x180820477: shr rcx, 0x3c
    rcx = t149;

    // 0x18082047b: mov rdi, rsi
    rdi = v5381;

    // 0x18082047e: shr rdi, 0x20
    rdi = t150;

    // 0x180820482: shr rdi, cl
    rdi = t151;

    // 0x180820485: xor rdi, rsi
    rdi = t152;

    // 0x180820488: imul rdi, rdx
    rdi = t153;

    // 0x18082048c: xor rdi, rax
    rdi = t154;

    // 0x180820499: xor rcx, rdi
    rcx = t155;

    // 0x1808204a3: sete r10b
    r10 = t156;

    // 0x1808204b5: mov rsi, r15
    rsi = v5372;

    // 0x1808204b8: xor rsi, rdx
    rsi = t157;

    // 0x1808204bb: imul rsi, rdx
    rsi = t158;

    // 0x1808204bf: mov rcx, rsi
    rcx = v5465;

    // 0x1808204c2: shr rcx, 0x3c
    rcx = t159;

    // 0x1808204c6: mov rdi, rsi
    rdi = v5465;

    // 0x1808204c9: shr rdi, 0x20
    rdi = t160;

    // 0x1808204cd: shr rdi, cl
    rdi = t161;

    // 0x1808204d0: xor rdi, rsi
    rdi = t162;

    // 0x1808204d3: imul rdi, rdx
    rdi = t163;

    // 0x1808204d7: xor rdi, rax
    rdi = t164;

    // 0x1808204da: sub rdi, r14
    rdi = t165;

    // 0x1808204dd: mov r15, r12
    r15 = v5247;

    // 0x1808204e4: sub rdi, r12
    rdi = t166;

    // 0x1808204f1: add r12, rdi
    r12 = t167;

    // 0x1808204f4: mov eax, r9d
    rax = t168;

    // 0x1808204f7: and al, r8b
    rax = t169;

    // 0x1808204fa: and al, r10b
    rax = t170;

    // 0x1808204fd: movzx eax, al
    rax = t171;

    // 0x180820500: and eax, ebx
    rax = t172;

    // 0x180820506: imul r12, rax
    r12 = t173;

    // 0x18082052c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2921;

    // 0x180820530: mov rsi, rbx
    rsi = v5625;

    // 0x180820533: xor rsi, rdx
    rsi = v5623;

    // 0x18082053a: mov rcx, rsi
    rcx = v5636;

    // 0x180820541: mov rax, rsi
    rax = v5636;

    // 0x180820555: mov r8, rbx
    r8 = v5625;

    // 0x180820558: xor r8, rdi
    r8 = v5665;

    // 0x18082055f: mov rcx, r8
    rcx = v5676;

    // 0x180820566: mov r9, r8
    r9 = v5676;

    // 0x180820584: lea r10, [r15 + r12]
    r10 = t174;

    // 0x180820588: add r10, r14
    r10 = t175;

    // 0x180820595: sub r11, r10
    r11 = t176;

    // 0x1808205c5: mov rdi, rbx
    rdi = v5625;

    // 0x1808205c8: xor rdi, rdx
    rdi = v5796;

    // 0x1808205cf: mov rcx, rdi
    rcx = v5807;

    // 0x1808205d6: mov r9, rdi
    r9 = v5807;

    // 0x180820609: mov rdi, rbx
    rdi = v5625;

    // 0x18082060c: xor rdi, rdx
    rdi = v5870;

    // 0x180820613: mov rcx, rdi
    rcx = v5881;

    // 0x18082061a: mov r9, rdi
    r9 = v5881;

    // 0x180820641: sete r15b
    r15 = t177;

    // 0x180820649: movzx edx, byte ptr [rbp - 0xb0]
    rdx = t178;

    // 0x18082065a: mov r13, rdx
    r13 = v5954;

    // 0x18082065d: xor r13, r8
    r13 = t179;

    // 0x180820660: imul r13, r8
    r13 = t180;

    // 0x180820664: mov rcx, r13
    rcx = v5967;

    // 0x180820667: shr rcx, 0x3c
    rcx = t181;

    // 0x18082066b: mov rax, r13
    rax = v5967;

    // 0x18082066e: shr rax, 0x20
    rax = t182;

    // 0x180820672: shr rax, cl
    rax = t183;

    // 0x18082067f: mov r9, rdx
    r9 = v5954;

    // 0x180820682: xor r9, rsi
    r9 = t184;

    // 0x180820685: imul r9, rsi
    r9 = t185;

    // 0x180820689: mov rcx, r9
    rcx = v6007;

    // 0x18082068c: shr rcx, 0x3c
    rcx = t186;

    // 0x180820690: mov rdi, r9
    rdi = v6007;

    // 0x180820693: shr rdi, 0x20
    rdi = t187;

    // 0x180820697: shr rdi, cl
    rdi = t188;

    // 0x18082069a: xor rax, r13
    rax = t189;

    // 0x18082069d: imul rax, r8
    rax = t190;

    // 0x1808206a1: xor rdi, r9
    rdi = t191;

    // 0x1808206a4: imul rdi, rsi
    rdi = t192;

    // 0x1808206a8: xor rdi, rax
    rdi = t193;

    // 0x1808206b5: xor r8, rdi
    r8 = t194;

    // 0x1808206c2: mov rdi, rdx
    rdi = v5954;

    // 0x1808206c5: xor rdi, rsi
    rdi = t195;

    // 0x1808206c8: imul rdi, rsi
    rdi = t196;

    // 0x1808206cc: mov rcx, rdi
    rcx = v6085;

    // 0x1808206cf: shr rcx, 0x3c
    rcx = t197;

    // 0x1808206d3: mov r9, rdi
    r9 = v6085;

    // 0x1808206d6: shr r9, 0x20
    r9 = t198;

    // 0x1808206da: shr r9, cl
    r9 = t199;

    // 0x1808206dd: xor r9, rdi
    r9 = t200;

    // 0x1808206e0: imul r9, rsi
    r9 = t201;

    // 0x1808206e4: xor r9, rax
    r9 = t202;

    // 0x1808206f1: xor r13, r9
    r13 = t203;

    // 0x1808206fe: mov rdi, rdx
    rdi = v5954;

    // 0x180820701: xor rdi, rsi
    rdi = t204;

    // 0x180820704: imul rdi, rsi
    rdi = t205;

    // 0x180820708: mov rcx, rdi
    rcx = v6152;

    // 0x18082070b: shr rcx, 0x3c
    rcx = t206;

    // 0x18082070f: mov r9, rdi
    r9 = v6152;

    // 0x180820712: shr r9, 0x20
    r9 = t207;

    // 0x180820716: shr r9, cl
    r9 = t208;

    // 0x180820719: or r13, r8
    r13 = t209;

    // 0x18082071c: xor r9, rdi
    r9 = t210;

    // 0x18082071f: imul r9, rsi
    r9 = t211;

    // 0x180820723: xor r9, rax
    r9 = t212;

    // 0x180820730: xor rcx, r9
    rcx = t213;

    // 0x180820736: or rcx, r13
    rcx = t214;

    // 0x180820739: sete r8b
    r8 = t215;

    // 0x18082074b: xor rdx, rsi
    rdx = t216;

    // 0x18082074e: imul rdx, rsi
    rdx = t217;

    // 0x180820752: mov rcx, rdx
    rcx = v6244;

    // 0x180820755: shr rcx, 0x3c
    rcx = t218;

    // 0x180820759: mov rdi, rdx
    rdi = v6244;

    // 0x18082075c: shr rdi, 0x20
    rdi = t219;

    // 0x180820760: shr rdi, cl
    rdi = t220;

    // 0x180820763: xor rdi, rdx
    rdi = t221;

    // 0x180820766: imul rdi, rsi
    rdi = t222;

    // 0x18082076a: xor rdi, rax
    rdi = t223;

    // 0x180820774: mov rax, rdi
    rax = v6284;

    // 0x180820777: sub rax, r14
    rax = t224;

    // 0x18082077a: sub rax, qword ptr [rbp - 0x18]
    rax = t225;

    // 0x18082077e: sub rax, r12
    rax = t226;

    // 0x180820781: sub rax, r11
    rax = v6320;

    // 0x18082078e: add rcx, rax
    rcx = t227;

    // 0x180820791: add r10, qword ptr [rbp - 0xb8]
    r10 = t228;

    // 0x180820798: add r10, r11
    r10 = v6346;

    // 0x1808207a5: add rax, r10
    rax = t229;

    // 0x1808207a8: or bl, r8b
    rbx = t230;

    // 0x1808207ab: movzx edx, bl
    rdx = t231;

    // 0x1808207b5: add rax, rcx
    rax = v6364;

    // 0x1808207bf: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5756;

    // 0x1808207c3: mov rsi, rdi
    rsi = v6413;

    // 0x1808207c6: or rsi, qword ptr [rbp - 0x20]
    rsi = v5230;

    // 0x1808207d5: or rsi, qword ptr [rbp - 0x58]
    rsi = t232;

    // 0x1808207d9: or rsi, rdx
    rsi = v6442;

    // 0x1808207dc: mov r9, rdx
    r9 = v6383;

    // 0x1808207df: mov r10, qword ptr [rbp - 0x78]
    r10 = v5071;

    // 0x1808207e3: or rsi, r10
    rsi = t233;

    // 0x1808207f0: imul rax, rsi
    rax = t234;

    // 0x1808207fe: add r11, rax
    r11 = t235;

    // 0x180820801: imul r11, qword ptr [rbp - 0x138]
    r11 = t236;

    // 0x180820809: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5344;

    // 0x180820810: or rcx, qword ptr [rbp - 0xd8]
    rcx = t237;

    // 0x180820817: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3412;

    // 0x18082081b: mov r15, qword ptr [rbp - 0x38]
    r15 = v3386;

    // 0x18082081f: sub rdx, r15
    rdx = t238;

    // 0x180820832: or rcx, qword ptr [rbp - 0xc8]
    rcx = t239;

    // 0x180820839: setne cl
    rcx = t240;

    // 0x18082083c: or cl, bl
    rcx = t240;

    // 0x18082083e: and cl, al
    rcx = t241;

    // 0x18082084b: mov r14, r9
    r14 = v6456;

    // 0x18082084e: mov r13, r9
    r13 = v6456;

    // 0x180820855: or r14, rax
    r14 = v6560;

    // 0x18082085c: add r14, r15
    r14 = v6498;

    // 0x180820869: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2796;

    // 0x180820870: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3425;

    // 0x180820877: sub rdx, rax
    rdx = t242;

    // 0x180820884: add rcx, rdx
    rcx = t243;

    // 0x180820887: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2824;

    // 0x18082088e: or r8, r9
    r8 = v6638;

    // 0x180820891: or r8, r10
    r8 = v6458;

    // 0x180820894: imul r8, rcx
    r8 = t244;

    // 0x1808208a5: mov r12, qword ptr [rbp - 0x100]
    r12 = v3283;

    // 0x1808208ac: lea rbx, [r10 + r12]
    rbx = t245;

    // 0x1808208b4: sub rbx, rax
    rbx = t246;

    // 0x1808208b7: sub rbx, r8
    rbx = t247;

    // 0x1808208c4: add r15, rbx
    r15 = t248;

    // 0x1808208c7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5573;

    // 0x1808208cb: mov rbx, rdx
    rbx = v6708;

    // 0x1808208ce: or rbx, qword ptr [rbp - 0x20]
    rbx = t249;

    // 0x1808208d2: imul r15, rbx
    r15 = t250;

    // 0x1808208d6: mov rbx, r13
    rbx = v6575;

    // 0x1808208d9: or rbx, rdi
    rbx = v6413;

    // 0x1808208dc: sub rcx, r8
    rcx = t251;

    // 0x1808208df: sub rcx, r15
    rcx = t252;

    // 0x1808208e6: add r8, rax
    r8 = t253;

    // 0x1808208e9: add r8, r15
    r8 = t254;

    // 0x1808208f6: add rbx, r8
    rbx = t255;

    // 0x1808208f9: add rbx, rcx
    rbx = v6770;

    // 0x1808208fc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4930;

    // 0x180820903: or rcx, qword ptr [rbp - 0xf8]
    rcx = t256;

    // 0x18082090c: or rcx, qword ptr [rbp - 0xf0]
    rcx = t257;

    // 0x180820913: setne al
    rax = t258;

    // 0x180820916: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4382;

    // 0x18082091d: or rdi, qword ptr [rbp - 0x120]
    rdi = t259;

    // 0x180820926: or rdi, qword ptr [rbp - 0x118]
    rdi = t260;

    // 0x180820937: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4473;

    // 0x18082093e: mov r8d, dword ptr [r8 + rdi]
    r8 = t261;

    // 0x180820942: mov r13, qword ptr [rbp - 0x128]
    r13 = v2673;

    // 0x180820949: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6394;

    // 0x180820963: setne cl
    rcx = t262;

    // 0x180820966: and eax, ecx
    rax = t263;

    // 0x180820968: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6417;

    // 0x18082096c: or rcx, rdx
    rcx = t264;

    // 0x180820973: or rcx, r9
    rcx = v6901;

    // 0x180820976: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6456;

    // 0x18082097a: or rcx, rdx
    rcx = v6919;

    // 0x18082097d: or rcx, rax
    rcx = t265;

    // 0x18082098a: imul rax, rcx
    rax = t266;

    // 0x180820998: add rcx, rax
    rcx = t267;

    // 0x1808209b4: add r11, qword ptr [rbp - 0x168]
    r11 = t268;

    // 0x1808209c5: imul rax, r12
    rax = t269;

    // 0x1808209d3: add r14, rax
    r14 = t270;

    // 0x1808209e0: imul r15, qword ptr [rbp - 0x178]
    r15 = t271;

    // 0x1808209f2: imul rcx, rsi
    rcx = t272;

    // 0x1808209f6: imul r15, rsi
    r15 = t273;

    // 0x180820a04: imul rax, rsi
    rax = t274;

    // 0x180820a08: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3263;

    // 0x180820a0f: or rsi, r9
    rsi = v6460;

    // 0x180820a12: imul r11, rsi
    r11 = t275;

    // 0x180820a16: add r14, r11
    r14 = t276;

    // 0x180820a2a: add r11, rcx
    r11 = t277;

    // 0x180820a2d: imul r11, qword ptr [rbp - 0x88]
    r11 = t278;

    // 0x180820a3c: add r15, qword ptr [rbp - 0x170]
    r15 = t279;

    // 0x180820a54: sub rcx, r12
    rcx = t280;

    // 0x180820a57: mov r15, r12
    r15 = v6667;

    // 0x180820a5a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3464;

    // 0x180820a61: lea r11, [rcx + r14]
    r11 = t281;

    // 0x180820a65: sub r11, r10
    r11 = t282;

    // 0x180820a77: imul rbx, r14
    rbx = t283;

    // 0x180820a7b: add rbx, rcx
    rbx = t284;

    // 0x180820a7e: sub rbx, r10
    rbx = t285;

    // 0x180820a81: sub rbx, r11
    rbx = v7139;

    // 0x180820a84: add r11, qword ptr [rbp - 0x38]
    r11 = v6669;

    // 0x180820a92: add rcx, r11
    rcx = t286;

    // 0x180820a99: add rcx, rbx
    rcx = v7165;

    // 0x180820ac6: imul rdx, rsi
    rdx = t287;

    // 0x180820ad7: add rsi, rdx
    rsi = t288;

    // 0x180820aeb: add rcx, rax
    rcx = t289;

    // 0x180820aee: imul rcx, qword ptr [rbp - 0x150]
    rcx = t290;

    // 0x180820b07: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2796;

    // 0x180820b0e: mov rax, qword ptr [rbp - 0x188]
    rax = v3492;

    // 0x180820b22: mov r14, qword ptr [rbp - 0x190]
    r14 = v3479;

    // 0x180820b3c: mov al, byte ptr [rbp - 7]
    rax = t291;

    // 0x180820b3f: and al, byte ptr [rbp - 6]
    rax = t292;

    // 0x180820b42: and al, byte ptr [rbp - 8]
    rax = t293;

    // 0x180820b4a: movzx eax, al
    rax = t294;

    // 0x180820b50: and eax, esi
    rax = t295;

    // 0x180820b54: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2854;

    // 0x180820b5c: mov rsi, rbx
    rsi = v7272;

    // 0x180820b78: or eax, ebx
    rax = t296;

    // 0x180820b7a: mov cl, byte ptr [rbp - 0xb]
    rcx = t297;

    // 0x180820b7d: and cl, byte ptr [rbp - 9]
    rcx = t298;

    // 0x180820b80: and cl, byte ptr [rbp - 0xc]
    rcx = t299;

    // 0x180820b83: mov ebx, ecx
    rbx = t300;

    // 0x180820b85: mov ecx, dword ptr [rbp - 0x64]
    rcx = t301;

    // 0x180820b88: and cl, byte ptr [rbp - 0xd]
    rcx = t302;

    // 0x180820b8b: and cl, byte ptr [rbp - 0xe]
    rcx = t303;

    // 0x180820b8e: or cl, bl
    rcx = t304;

    // 0x180820b90: movzx esi, cl
    rsi = t305;

    // 0x180820b93: and esi, edx
    rsi = t306;

    // 0x180820b95: mov cl, byte ptr [rbp - 3]
    rcx = t307;

    // 0x180820b98: and cl, byte ptr [rbp - 2]
    rcx = t307;

    // 0x180820b9b: and cl, byte ptr [rbp - 4]
    rcx = t307;

    // 0x180820b9e: or cl, byte ptr [rbp - 1]
    rcx = t308;

    // 0x180820ba1: movzx ecx, cl
    rcx = t309;

    // 0x180820ba7: or ecx, eax
    rcx = t296;

    // 0x180820ba9: or ecx, esi
    rcx = t310;

    // 0x180820bab: mov rax, rcx
    rax = v7533;

    // 0x180820bae: mul rdi
    rax = t311;
    rdx = t312;

    // 0x180820bb5: add rdx, r14
    rdx = v7543;

    // 0x180820bb8: add rax, r10
    rax = t313;

    // 0x180820bbb: adc rdx, r11
    rdx = t314;

    // 0x180820bc8: add rcx, rax
    rcx = t315;

    // 0x180820bd5: adc rax, rdx
    rax = t316;

    // 0x180820bf0: imul rax, r15
    rax = t317;

    // 0x180820c02: imul rax, r15
    rax = t318;

    // 0x180820c10: imul rdx, r8
    rdx = t319;

    // 0x180820c2f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2921;

    // 0x180820c33: add rcx, r11
    rcx = v7656;

    // 0x180820c36: add rcx, rax
    rcx = t320;

    // 0x180820c39: mov rsi, r9
    rsi = v7021;

    // 0x180820c52: sub rax, rsi
    rax = v7636;

    // 0x180820c55: add rax, r11
    rax = t321;

    // 0x180820c58: add rax, rdx
    rax = t322;

    // 0x180820c5b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4711;

    // 0x180820c62: imul rax, rbx
    rax = v7708;

    // 0x180820c66: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6901;

    // 0x180820c6a: or rdi, qword ptr [rbp - 0x50]
    rdi = v7722;

    // 0x180820c78: sub r11, r10
    r11 = v7731;

    // 0x180820c7b: imul r11, rbx
    r11 = v7733;

    // 0x180820c89: add rdx, r8
    rdx = v7745;

    // 0x180820c8c: imul rdx, rbx
    rdx = v7747;

    // 0x180820c90: mov r9, qword ptr [rbp - 0x198]
    r9 = v3505;

    // 0x180820cb7: add r14, r15
    r14 = v7773;

    // 0x180820cba: mov r12, qword ptr [rbp - 0x78]
    r12 = v5071;

    // 0x180820cc2: sub r15, r14
    r15 = v7773;

    // 0x180820cc9: or rdi, r12
    rdi = t323;

    // 0x180820ccc: sub rcx, rsi
    rcx = v7668;

    // 0x180820ccf: sub rcx, rax
    rcx = t324;

    // 0x180820cd2: imul rcx, rdi
    rcx = t325;

    // 0x180820cd6: add rsi, qword ptr [rbp - 0x28]
    rsi = v7619;

    // 0x180820cda: add rsi, rax
    rsi = t326;

    // 0x180820ce7: add rax, rsi
    rax = t327;

    // 0x180820cea: add rax, rcx
    rax = t328;

    // 0x180820d02: add rax, r9
    rax = v7759;

    // 0x180820d05: add rax, r14
    rax = v7787;

    // 0x180820d08: add r15, rax
    r15 = v7889;

    // 0x180820d12: add r11, r10
    r11 = v7741;

    // 0x180820d15: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5024;

    // 0x180820d1c: sub rcx, r11
    rcx = t329;

    // 0x180820d29: add rax, rcx
    rax = t330;

    // 0x180820d2c: imul rax, r12
    rax = t331;

    // 0x180820d3d: sub rsi, rax
    rsi = t332;

    // 0x180820d40: mov r10, qword ptr [rbp - 0x80]
    r10 = v5756;

    // 0x180820d48: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6284;

    // 0x180820d4f: sub rcx, r11
    rcx = t333;

    // 0x180820d52: sub rcx, rax
    rcx = t334;

    // 0x180820d55: sub rcx, rsi
    rcx = v7982;

    // 0x180820d58: mov rdi, rcx
    rdi = v7990;

    // 0x180820d65: add rcx, rdi
    rcx = t335;

    // 0x180820d6f: add r11, rax
    r11 = t336;

    // 0x180820d72: add r11, rsi
    r11 = v8018;

    // 0x180820d7f: add rax, r11
    rax = t337;

    // 0x180820d82: mov r9, qword ptr [rbp - 0x50]
    r9 = v6456;

    // 0x180820d8a: add rax, rcx
    rax = v8036;

    // 0x180820da4: imul rax, r12
    rax = t338;

    // 0x180820da8: sub r8, rax
    r8 = t339;

    // 0x180820db5: add rcx, r8
    rcx = t340;

    // 0x180820db8: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8101;

    // 0x180820dbd: sub r8, rcx
    r8 = t341;

    // 0x180820dca: add rsi, r8
    rsi = t342;

    // 0x180820dcd: imul rsi, qword ptr [rbp - 0x58]
    rsi = t343;

    // 0x180820dd2: sub r8, rsi
    r8 = t344;

    // 0x180820ddf: add rdi, r8
    rdi = t345;

    // 0x180820de6: sub r8, rdi
    r8 = v8135;

    // 0x180820df3: add r10, r8
    r10 = t346;

    // 0x180820e01: add rdx, rax
    rdx = t347;

    // 0x180820e04: add rdx, rcx
    rdx = t348;

    // 0x180820e07: add rdx, rsi
    rdx = t349;

    // 0x180820e0a: add rdx, rdi
    rdx = v8203;

    // 0x180820e0d: add rdx, r10
    rdx = v8211;

    // 0x180820e1a: add rax, rdx
    rax = t350;

    // 0x180820e1d: add rax, qword ptr [rbp - 0x90]
    rax = t351;

    // 0x180820e24: mov r12, r13
    r12 = v6841;

    // 0x180820e2e: pop rbp
    rbp = v2057;

    // 0x1803ca02a: mov rsp, r12
    rsp = v8245;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6483;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6599;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6778;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6958;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7034;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7063;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7078;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7177;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7226;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7255;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t352;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7856;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7897;

    // 0x1801987f6: mov rdi, rcx
    rdi = v8287;

    // 0x180198803: mov r8, rcx
    r8 = v8287;

    // 0x180198806: imul r8, rax
    r8 = t353;

    // 0x18019880a: mov r14, r8
    r14 = v8426;

    // 0x18019880d: shr r14, 0x20
    r14 = t354;

    // 0x180198811: mov rcx, r8
    rcx = v8426;

    // 0x180198814: shr rcx, 0x3c
    rcx = t355;

    // 0x180198818: shr r14, cl
    r14 = t356;

    // 0x18019881b: mov rsi, rdx
    rsi = v8289;

    // 0x18019881e: xor r14, r8
    r14 = t357;

    // 0x180198821: imul r14, rax
    r14 = t358;

    // 0x180198825: xor r14, rdi
    r14 = t359;

    // 0x180198832: imul rax, r14
    rax = t360;

    // 0x18019883d: neg rax
    rax = t361;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t362;

    // 0x180198859: neg rax
    rax = t363;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t364;

    // 0x180198875: neg rax
    rax = t365;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t366;

    // 0x180198894: xor r8, rdi
    r8 = t367;

    // 0x180198897: xor r8, rax
    r8 = t368;

    // 0x1801988a4: imul rax, r14
    rax = t369;

    // 0x1801988af: sub r9, rax
    r9 = t370;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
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
    *(uint8_t*)0x7fff001fee7f = t378;
    *(uint8_t*)0x7fff001fee7e = t379;
    *(uint8_t*)0x7fff001fee7d = t380;
    *(uint8_t*)0x7fff001fee7c = t381;
    *(uint8_t*)0x7fff001fee7b = t382;
    *(uint8_t*)0x7fff001fee7a = t383;
    *(uint8_t*)0x7fff001fee79 = t384;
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
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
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
    *(uint8_t*)0x7fff001feebf = t392;
    *(uint8_t*)0x7fff001feebe = t393;
    *(uint8_t*)0x7fff001feebd = t394;
    *(uint8_t*)0x7fff001feebc = t395;
    *(uint8_t*)0x7fff001feebb = t396;
    *(uint8_t*)0x7fff001feeba = t397;
    *(uint8_t*)0x7fff001feeb9 = t398;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t399;
    *(uint8_t*)0x7fff001feec6 = t400;
    *(uint8_t*)0x7fff001feec5 = t401;
    *(uint8_t*)0x7fff001feec4 = t402;
    *(uint8_t*)0x7fff001feec3 = t403;
    *(uint8_t*)0x7fff001feec2 = t404;
    *(uint8_t*)0x7fff001feec1 = t405;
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
    *(uint8_t*)0x7fff001feee7 = t406;
    *(uint8_t*)0x7fff001feee6 = t407;
    *(uint8_t*)0x7fff001feee5 = t408;
    *(uint8_t*)0x7fff001feee4 = t409;
    *(uint8_t*)0x7fff001feee3 = t410;
    *(uint8_t*)0x7fff001feee2 = t411;
    *(uint8_t*)0x7fff001feee1 = t412;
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
    *(uint8_t*)0x7fff001feeff = t413;
    *(uint8_t*)0x7fff001feefe = t414;
    *(uint8_t*)0x7fff001feefd = t415;
    *(uint8_t*)0x7fff001feefc = t416;
    *(uint8_t*)0x7fff001feefb = t417;
    *(uint8_t*)0x7fff001feefa = t418;
    *(uint8_t*)0x7fff001feef9 = t419;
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
    *(uint8_t*)0x7fff001fef0f = t420;
    *(uint8_t*)0x7fff001fef0e = t421;
    *(uint8_t*)0x7fff001fef0d = t422;
    *(uint8_t*)0x7fff001fef0c = t423;
    *(uint8_t*)0x7fff001fef0b = t424;
    *(uint8_t*)0x7fff001fef0a = t425;
    *(uint8_t*)0x7fff001fef09 = t426;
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
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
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
    *(uint8_t*)0x7fff001fef7f = t441;
    *(uint8_t*)0x7fff001fef7e = t442;
    *(uint8_t*)0x7fff001fef7d = t443;
    *(uint8_t*)0x7fff001fef7c = t444;
    *(uint8_t*)0x7fff001fef7b = t445;
    *(uint8_t*)0x7fff001fef7a = t446;
    *(uint8_t*)0x7fff001fef79 = t447;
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
    *(uint8_t*)0x7fff001fefbf = t448;
    *(uint8_t*)0x7fff001fefbe = t449;
    *(uint8_t*)0x7fff001fefbd = t450;
    *(uint8_t*)0x7fff001fefbc = t451;
    *(uint8_t*)0x7fff001fefbb = t452;
    *(uint8_t*)0x7fff001fefba = t453;
    *(uint8_t*)0x7fff001fefb9 = t454;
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

    // 0x1803bf6ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18161dc99: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18161dcaa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18081fb40: push rbp
    *(uint8_t*)0x7fff001fee37 = t448;
    *(uint8_t*)0x7fff001fee36 = t449;
    *(uint8_t*)0x7fff001fee35 = t450;
    *(uint8_t*)0x7fff001fee34 = t451;
    *(uint8_t*)0x7fff001fee33 = t452;
    *(uint8_t*)0x7fff001fee32 = t453;
    *(uint8_t*)0x7fff001fee31 = t454;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18081fb7c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x78efe08263d6193f;

    // 0x18081fb82: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2824;

    // 0x18081fb95: cmp r13, rax
    *(bytes<0>*)<sym> = 0x78efe08263d61940;

    // 0x18081fb9e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2854;

    // 0x18081fc28: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t455;
    *(uint8_t*)0x7fff001fecbe = t456;
    *(uint8_t*)0x7fff001fecbd = t457;
    *(uint8_t*)0x7fff001fecbc = t458;
    *(uint8_t*)0x7fff001fecbb = t459;
    *(uint8_t*)0x7fff001fecba = t460;
    *(uint8_t*)0x7fff001fecb9 = t461;
    *(uint64_t*)0x7fff001fecb8 = v3019;

    // 0x18081fc44: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t462;
    *(uint8_t*)0x7fff001fecc6 = t463;
    *(uint8_t*)0x7fff001fecc5 = t464;
    *(uint8_t*)0x7fff001fecc4 = t465;
    *(uint8_t*)0x7fff001fecc3 = t466;
    *(uint8_t*)0x7fff001fecc2 = t467;
    *(uint8_t*)0x7fff001fecc1 = t468;
    *(uint64_t*)0x7fff001fecc0 = v3038;

    // 0x18081fc5b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5e5ca6d71c53d3df;

    // 0x18081fc65: mov dword ptr [rbp - 0x6c], r8d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x18081fc73: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2921;

    // 0x18081fca6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe1a90a10101e6f0e;

    // 0x18081fcad: mov byte ptr [rbp - 0xf], r14b
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x18081fced: cmp r10, r8
    *(bytes<0>*)<sym> = 0x63399fc7c80acdc4;

    // 0x18081fcfa: mov dword ptr [rbp - 0x68], r8d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18081fd07: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3263;

    // 0x18081fd2c: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t469;
    *(uint8_t*)0x7fff001fecce = t470;
    *(uint8_t*)0x7fff001feccd = t471;
    *(uint8_t*)0x7fff001feccc = t472;
    *(uint8_t*)0x7fff001feccb = t473;
    *(uint8_t*)0x7fff001fecca = t474;
    *(uint8_t*)0x7fff001fecc9 = t475;
    *(uint64_t*)0x7fff001fecc8 = v3291;

    // 0x18081fd44: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x18081fd53: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x79;
    *(uint8_t*)0x7fff001fecb6 = 0x1a;
    *(uint8_t*)0x7fff001fecb5 = 0x2b;
    *(uint8_t*)0x7fff001fecb4 = 0x2f;
    *(uint8_t*)0x7fff001fecb3 = 0xf;
    *(uint8_t*)0x7fff001fecb2 = 0x24;
    *(uint8_t*)0x7fff001fecb1 = 0x14;
    *(uint64_t*)0x7fff001fecb0 = v3329;

    // 0x18081fd6d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3354;

    // 0x18081fd78: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xd6;
    *(uint8_t*)0x7fff001fed7e = 0x27;
    *(uint8_t*)0x7fff001fed7d = 0xb7;
    *(uint8_t*)0x7fff001fed7c = 0xfc;
    *(uint8_t*)0x7fff001fed7b = 0x17;
    *(uint8_t*)0x7fff001fed7a = 0x21;
    *(uint8_t*)0x7fff001fed79 = 0x5e;
    *(uint64_t*)0x7fff001fed78 = v3373;

    // 0x18081fd84: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t476;
    *(uint8_t*)0x7fff001fedfe = t477;
    *(uint8_t*)0x7fff001fedfd = t478;
    *(uint8_t*)0x7fff001fedfc = t479;
    *(uint8_t*)0x7fff001fedfb = t480;
    *(uint8_t*)0x7fff001fedfa = t481;
    *(uint8_t*)0x7fff001fedf9 = t482;
    *(uint64_t*)0x7fff001fedf8 = v3386;

    // 0x18081fd8d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t483;
    *(uint8_t*)0x7fff001fecfe = t484;
    *(uint8_t*)0x7fff001fecfd = t485;
    *(uint8_t*)0x7fff001fecfc = t486;
    *(uint8_t*)0x7fff001fecfb = t487;
    *(uint8_t*)0x7fff001fecfa = t488;
    *(uint8_t*)0x7fff001fecf9 = t489;
    *(uint64_t*)0x7fff001fecf8 = v3399;

    // 0x18081fd99: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v3412;

    // 0x18081fda5: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t497;
    *(uint8_t*)0x7fff001fed06 = t498;
    *(uint8_t*)0x7fff001fed05 = t499;
    *(uint8_t*)0x7fff001fed04 = t500;
    *(uint8_t*)0x7fff001fed03 = t501;
    *(uint8_t*)0x7fff001fed02 = t502;
    *(uint8_t*)0x7fff001fed01 = t503;
    *(uint64_t*)0x7fff001fed00 = v3425;

    // 0x18081fdb4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3438;

    // 0x18081fdc3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t504;
    *(uint8_t*)0x7fff001fedae = t505;
    *(uint8_t*)0x7fff001fedad = t506;
    *(uint8_t*)0x7fff001fedac = t507;
    *(uint8_t*)0x7fff001fedab = t508;
    *(uint8_t*)0x7fff001fedaa = t509;
    *(uint8_t*)0x7fff001feda9 = t510;
    *(uint64_t*)0x7fff001feda8 = v3451;

    // 0x18081fdd2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t511;
    *(uint8_t*)0x7fff001fed86 = t512;
    *(uint8_t*)0x7fff001fed85 = t513;
    *(uint8_t*)0x7fff001fed84 = t514;
    *(uint8_t*)0x7fff001fed83 = t515;
    *(uint8_t*)0x7fff001fed82 = t516;
    *(uint8_t*)0x7fff001fed81 = t517;
    *(uint64_t*)0x7fff001fed80 = v3464;

    // 0x18081fde9: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3479;

    // 0x18081fdf8: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3492;

    // 0x18081fe07: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3505;

    // 0x18081fe18: mov dword ptr [rcx + rdx], esi
    *(uint8_t*)0x7fff001fed73 = t518;
    *(uint8_t*)0x7fff001fed72 = t519;
    *(uint8_t*)0x7fff001fed71 = t520;
    *(uint32_t*)0x7fff001fed70 = t521;

    // 0x18081fe70: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed77 = t522;
    *(uint8_t*)0x7fff001fed76 = t523;
    *(uint8_t*)0x7fff001fed75 = t524;
    *(uint8_t*)0x7fff001fed74 = t525;
    *(uint8_t*)0x7fff001fed73 = t526;
    *(uint8_t*)0x7fff001fed72 = t527;
    *(uint8_t*)0x7fff001fed71 = t528;
    *(uint64_t*)0x7fff001fed70 = v3597;

    // 0x18081fec5: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed77 = t529;
    *(uint8_t*)0x7fff001fed76 = t530;
    *(uint8_t*)0x7fff001fed75 = t531;
    *(uint8_t*)0x7fff001fed74 = t532;
    *(uint8_t*)0x7fff001fed73 = t533;
    *(uint8_t*)0x7fff001fed72 = t534;
    *(uint8_t*)0x7fff001fed71 = t535;
    *(uint64_t*)0x7fff001fed70 = v3686;

    // 0x18081fefd: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fed77 = t497;
    *(uint8_t*)0x7fff001fed76 = t498;
    *(uint8_t*)0x7fff001fed75 = t499;
    *(uint8_t*)0x7fff001fed74 = t500;
    *(uint8_t*)0x7fff001fed73 = t501;
    *(uint8_t*)0x7fff001fed72 = t502;
    *(uint8_t*)0x7fff001fed71 = t503;
    *(uint64_t*)0x7fff001fed70 = v3425;

    // 0x18081ff28: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v3312;

    // 0x18081ff59: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed77 = t536;
    *(uint8_t*)0x7fff001fed76 = t537;
    *(uint8_t*)0x7fff001fed75 = t538;
    *(uint8_t*)0x7fff001fed74 = t539;
    *(uint8_t*)0x7fff001fed73 = t540;
    *(uint8_t*)0x7fff001fed72 = t541;
    *(uint8_t*)0x7fff001fed71 = t542;
    *(uint64_t*)0x7fff001fed70 = v3848;

    // 0x18081ffab: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fed77 = t543;
    *(uint8_t*)0x7fff001fed76 = t544;
    *(uint8_t*)0x7fff001fed75 = t545;
    *(uint8_t*)0x7fff001fed74 = t546;
    *(uint8_t*)0x7fff001fed73 = t547;
    *(uint8_t*)0x7fff001fed72 = t548;
    *(uint8_t*)0x7fff001fed71 = t549;
    *(uint64_t*)0x7fff001fed70 = v3935;

    // 0x18081ffb6: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t550;
    *(uint8_t*)0x7fff001fece6 = t551;
    *(uint8_t*)0x7fff001fece5 = t552;
    *(uint8_t*)0x7fff001fece4 = t553;
    *(uint8_t*)0x7fff001fece3 = t554;
    *(uint8_t*)0x7fff001fece2 = t555;
    *(uint8_t*)0x7fff001fece1 = t556;
    *(uint64_t*)0x7fff001fece0 = v3477;

    // 0x18081ffca: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1e3de8a0a2d441ed;

    // 0x18081ffcd: setb byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x18081ffdd: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1e3de8a0a2d441ee;

    // 0x18081ffe4: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = 0x1;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x18081fff4: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4026;

    // 0x180820072: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t557;
    *(uint8_t*)0x7fff001fed36 = t558;
    *(uint8_t*)0x7fff001fed35 = t559;
    *(uint8_t*)0x7fff001fed34 = t560;
    *(uint8_t*)0x7fff001fed33 = t561;
    *(uint8_t*)0x7fff001fed32 = t562;
    *(uint8_t*)0x7fff001fed31 = t563;
    *(uint64_t*)0x7fff001fed30 = v3283;

    // 0x180820096: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t564;
    *(uint8_t*)0x7fff001fed16 = t565;
    *(uint8_t*)0x7fff001fed15 = t566;
    *(uint8_t*)0x7fff001fed14 = t567;
    *(uint8_t*)0x7fff001fed13 = t568;
    *(uint8_t*)0x7fff001fed12 = t569;
    *(uint8_t*)0x7fff001fed11 = t570;
    *(uint64_t*)0x7fff001fed10 = v4204;

    // 0x1808200a1: mov byte ptr [rbp - 0xd], sil
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee23 = t571;

    // 0x1808200e1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t572;
    *(uint8_t*)0x7fff001fed1e = t573;
    *(uint8_t*)0x7fff001fed1d = t574;
    *(uint8_t*)0x7fff001fed1c = t575;
    *(uint8_t*)0x7fff001fed1b = t576;
    *(uint8_t*)0x7fff001fed1a = t577;
    *(uint8_t*)0x7fff001fed19 = t578;
    *(uint64_t*)0x7fff001fed18 = v4288;

    // 0x1808200eb: mov byte ptr [rbp - 0xe], al
    *(uint8_t*)0x7fff001fee22 = t579;
    *(uint8_t*)0x7fff001fee22 = t579;

    // 0x18082011a: mov ecx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x18082012f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t581;
    *(uint8_t*)0x7fff001fed26 = t582;
    *(uint8_t*)0x7fff001fed25 = t583;
    *(uint8_t*)0x7fff001fed24 = t584;
    *(uint8_t*)0x7fff001fed23 = t585;
    *(uint8_t*)0x7fff001fed22 = t586;
    *(uint8_t*)0x7fff001fed21 = t587;
    *(uint64_t*)0x7fff001fed20 = v4382;

    // 0x18082013e: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t588;
    *(uint32_t*)0x7fff001fedcc = t589;

    // 0x18082014b: movzx edx, cl
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x18082014e: and edx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x180820168: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t593;
    *(uint8_t*)0x7fff001fed2e = t594;
    *(uint8_t*)0x7fff001fed2d = t595;
    *(uint8_t*)0x7fff001fed2c = t596;
    *(uint8_t*)0x7fff001fed2b = t597;
    *(uint8_t*)0x7fff001fed2a = t598;
    *(uint8_t*)0x7fff001fed29 = t599;
    *(uint64_t*)0x7fff001fed28 = v4473;

    // 0x1808201cb: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x34;
    *(uint8_t*)0x7fff001fecf6 = 0x14;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x68;
    *(uint8_t*)0x7fff001fecf3 = 0xc1;
    *(uint8_t*)0x7fff001fecf2 = 0x60;
    *(uint8_t*)0x7fff001fecf1 = 0xa;
    *(uint64_t*)0x7fff001fecf0 = v4587;

    // 0x18082021d: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xbe;
    *(uint8_t*)0x7fff001fedee = 0xf7;
    *(uint8_t*)0x7fff001feded = 0xfd;
    *(uint8_t*)0x7fff001fedec = 0x14;
    *(uint8_t*)0x7fff001fedeb = 0xce;
    *(uint8_t*)0x7fff001fedea = 0x24;
    *(uint8_t*)0x7fff001fede9 = 0x56;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x180820226: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180820232: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4711;

    // 0x18082025a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t600;
    *(uint8_t*)0x7fff001fed3e = t601;
    *(uint8_t*)0x7fff001fed3d = t602;
    *(uint8_t*)0x7fff001fed3c = t603;
    *(uint8_t*)0x7fff001fed3b = t604;
    *(uint8_t*)0x7fff001fed3a = t605;
    *(uint8_t*)0x7fff001fed39 = t606;
    *(uint64_t*)0x7fff001fed38 = v4752;

    // 0x180820265: mov byte ptr [rbp - 0xb], r15b
    *(uint8_t*)0x7fff001fee25 = t607;
    *(uint8_t*)0x7fff001fee25 = t607;

    // 0x1808202a5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t608;
    *(uint8_t*)0x7fff001fed46 = t609;
    *(uint8_t*)0x7fff001fed45 = t610;
    *(uint8_t*)0x7fff001fed44 = t611;
    *(uint8_t*)0x7fff001fed43 = t612;
    *(uint8_t*)0x7fff001fed42 = t613;
    *(uint8_t*)0x7fff001fed41 = t614;
    *(uint64_t*)0x7fff001fed40 = v4836;

    // 0x1808202b0: mov byte ptr [rbp - 0xc], r12b
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee24 = t615;

    // 0x1808202e3: mov ecx, r12d
    *(bytes<0>*)<sym> = t616;

    // 0x1808202f6: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t617;
    *(uint8_t*)0x7fff001fed56 = t618;
    *(uint8_t*)0x7fff001fed55 = t619;
    *(uint8_t*)0x7fff001fed54 = t620;
    *(uint8_t*)0x7fff001fed53 = t621;
    *(uint8_t*)0x7fff001fed52 = t622;
    *(uint8_t*)0x7fff001fed51 = t623;
    *(uint64_t*)0x7fff001fed50 = v4930;

    // 0x180820301: mov byte ptr [rbp - 9], r9b
    *(uint8_t*)0x7fff001fee27 = t624;
    *(uint8_t*)0x7fff001fee27 = t624;

    // 0x180820308: movzx ecx, cl
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x18082030b: or ecx, edx
    *(bytes<0>*)<sym> = t627;

    // 0x18082033c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t628;
    *(uint8_t*)0x7fff001fecee = t629;
    *(uint8_t*)0x7fff001feced = t630;
    *(uint8_t*)0x7fff001fecec = t631;
    *(uint8_t*)0x7fff001feceb = t632;
    *(uint8_t*)0x7fff001fecea = t633;
    *(uint8_t*)0x7fff001fece9 = t634;
    *(uint64_t*)0x7fff001fece8 = v5024;

    // 0x180820359: and r10d, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x18082035c: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t636;
    *(uint8_t*)0x7fff001fedbe = t637;
    *(uint8_t*)0x7fff001fedbd = t638;
    *(uint8_t*)0x7fff001fedbc = t639;
    *(uint8_t*)0x7fff001fedbb = t640;
    *(uint8_t*)0x7fff001fedba = t641;
    *(uint8_t*)0x7fff001fedb9 = t642;
    *(uint64_t*)0x7fff001fedb8 = v5071;

    // 0x1808203e5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5230;

    // 0x180820400: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t643;
    *(uint8_t*)0x7fff001fed5e = t644;
    *(uint8_t*)0x7fff001fed5d = t645;
    *(uint8_t*)0x7fff001fed5c = t646;
    *(uint8_t*)0x7fff001fed5b = t647;
    *(uint8_t*)0x7fff001fed5a = t648;
    *(uint8_t*)0x7fff001fed59 = t649;
    *(uint64_t*)0x7fff001fed58 = v5258;

    // 0x18082044e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t650;
    *(uint8_t*)0x7fff001fed66 = t651;
    *(uint8_t*)0x7fff001fed65 = t652;
    *(uint8_t*)0x7fff001fed64 = t653;
    *(uint8_t*)0x7fff001fed63 = t654;
    *(uint8_t*)0x7fff001fed62 = t655;
    *(uint8_t*)0x7fff001fed61 = t656;
    *(uint64_t*)0x7fff001fed60 = v5344;

    // 0x180820459: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = t657;
    *(uint8_t*)0x7fff001fee29 = t657;

    // 0x18082049c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t658;
    *(uint8_t*)0x7fff001fed6e = t659;
    *(uint8_t*)0x7fff001fed6d = t660;
    *(uint8_t*)0x7fff001fed6c = t661;
    *(uint8_t*)0x7fff001fed6b = t662;
    *(uint8_t*)0x7fff001fed6a = t663;
    *(uint8_t*)0x7fff001fed69 = t664;
    *(uint64_t*)0x7fff001fed68 = v5430;

    // 0x1808204a7: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = t665;
    *(uint8_t*)0x7fff001fee2a = t665;

    // 0x1808204e0: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t666;
    *(uint8_t*)0x7fff001fee1e = t667;
    *(uint8_t*)0x7fff001fee1d = t668;
    *(uint8_t*)0x7fff001fee1c = t669;
    *(uint8_t*)0x7fff001fee1b = t670;
    *(uint8_t*)0x7fff001fee1a = t671;
    *(uint8_t*)0x7fff001fee19 = t672;
    *(uint64_t*)0x7fff001fee18 = v5247;

    // 0x1808204f4: mov eax, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x1808204fd: movzx eax, al
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x180820500: and eax, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x180820502: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t677;
    *(uint8_t*)0x7fff001fedde = t678;
    *(uint8_t*)0x7fff001feddd = t679;
    *(uint8_t*)0x7fff001feddc = t680;
    *(uint8_t*)0x7fff001feddb = t681;
    *(uint8_t*)0x7fff001fedda = t682;
    *(uint8_t*)0x7fff001fedd9 = t683;
    *(uint64_t*)0x7fff001fedd8 = v5573;

    // 0x180820516: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd0e47d8ec80853c2;

    // 0x18082051f: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x18082059b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5756;

    // 0x1808205b0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2c9b5883f2a4e892;

    // 0x1808205b7: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1808205f4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x206dc22abb646a16;

    // 0x1808205fb: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18082063e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xeaef9d917c7bc0e6;

    // 0x180820645: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180820649: movzx edx, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t684;

    // 0x18082073d: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t685;
    *(uint8_t*)0x7fff001fee2f = t685;

    // 0x18082076d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t686;
    *(uint8_t*)0x7fff001fed4e = t687;
    *(uint8_t*)0x7fff001fed4d = t688;
    *(uint8_t*)0x7fff001fed4c = t689;
    *(uint8_t*)0x7fff001fed4b = t690;
    *(uint8_t*)0x7fff001fed4a = t691;
    *(uint8_t*)0x7fff001fed49 = t692;
    *(uint64_t*)0x7fff001fed48 = v6284;

    // 0x1808207ab: movzx edx, bl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t693;

    // 0x1808207b8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t694;
    *(uint8_t*)0x7fff001feda6 = t695;
    *(uint8_t*)0x7fff001feda5 = t696;
    *(uint8_t*)0x7fff001feda4 = t697;
    *(uint8_t*)0x7fff001feda3 = t698;
    *(uint8_t*)0x7fff001feda2 = t699;
    *(uint8_t*)0x7fff001feda1 = t700;
    *(uint64_t*)0x7fff001feda0 = v6394;

    // 0x1808207ca: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6417;

    // 0x180820847: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6560;

    // 0x180820851: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6456;

    // 0x1808208b0: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t701;
    *(uint8_t*)0x7fff001fedfe = t702;
    *(uint8_t*)0x7fff001fedfd = t703;
    *(uint8_t*)0x7fff001fedfc = t704;
    *(uint8_t*)0x7fff001fedfb = t705;
    *(uint8_t*)0x7fff001fedfa = t706;
    *(uint8_t*)0x7fff001fedf9 = t707;
    *(uint64_t*)0x7fff001fedf8 = v6669;

    // 0x18082093e: mov r8d, dword ptr [r8 + rdi]
    *(bytes<0>*)<sym> = t708;

    // 0x180820950: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v6843;

    // 0x180820954: mov qword ptr [r13 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t716;
    *(uint8_t*)0x7fff001fee7e = t717;
    *(uint8_t*)0x7fff001fee7d = t718;
    *(uint8_t*)0x7fff001fee7c = t719;
    *(uint8_t*)0x7fff001fee7b = t720;
    *(uint8_t*)0x7fff001fee7a = t721;
    *(uint8_t*)0x7fff001fee79 = t722;
    *(uint64_t*)0x7fff001fee78 = v6483;

    // 0x180820958: mov qword ptr [r13 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t723;
    *(uint8_t*)0x7fff001feebe = t724;
    *(uint8_t*)0x7fff001feebd = t725;
    *(uint8_t*)0x7fff001feebc = t726;
    *(uint8_t*)0x7fff001feebb = t727;
    *(uint8_t*)0x7fff001feeba = t728;
    *(uint8_t*)0x7fff001feeb9 = t729;
    *(uint64_t*)0x7fff001feeb8 = v6599;

    // 0x18082095c: mov qword ptr [r13 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t730;
    *(uint8_t*)0x7fff001feec6 = t731;
    *(uint8_t*)0x7fff001feec5 = t732;
    *(uint8_t*)0x7fff001feec4 = t733;
    *(uint8_t*)0x7fff001feec3 = t734;
    *(uint8_t*)0x7fff001feec2 = t735;
    *(uint8_t*)0x7fff001feec1 = t736;
    *(uint64_t*)0x7fff001feec0 = v6778;

    // 0x180820966: and eax, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x18082096f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t738;
    *(uint8_t*)0x7fff001fee1e = t739;
    *(uint8_t*)0x7fff001fee1d = t740;
    *(uint8_t*)0x7fff001fee1c = t741;
    *(uint8_t*)0x7fff001fee1b = t742;
    *(uint8_t*)0x7fff001fee1a = t743;
    *(uint8_t*)0x7fff001fee19 = t744;
    *(uint64_t*)0x7fff001fee18 = v6901;

    // 0x1808209a3: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6958;

    // 0x180820a19: mov qword ptr [r13 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t745;
    *(uint8_t*)0x7fff001feee6 = t746;
    *(uint8_t*)0x7fff001feee5 = t747;
    *(uint8_t*)0x7fff001feee4 = t748;
    *(uint8_t*)0x7fff001feee3 = t749;
    *(uint8_t*)0x7fff001feee2 = t750;
    *(uint8_t*)0x7fff001feee1 = t751;
    *(uint64_t*)0x7fff001feee0 = v7034;

    // 0x180820a35: mov qword ptr [r13 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t752;
    *(uint8_t*)0x7fff001feefe = t753;
    *(uint8_t*)0x7fff001feefd = t754;
    *(uint8_t*)0x7fff001feefc = t755;
    *(uint8_t*)0x7fff001feefb = t756;
    *(uint8_t*)0x7fff001feefa = t757;
    *(uint8_t*)0x7fff001feef9 = t758;
    *(uint64_t*)0x7fff001feef8 = v7063;

    // 0x180820a43: mov qword ptr [r13 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t759;
    *(uint8_t*)0x7fff001fef0e = t760;
    *(uint8_t*)0x7fff001fef0d = t761;
    *(uint8_t*)0x7fff001fef0c = t762;
    *(uint8_t*)0x7fff001fef0b = t763;
    *(uint8_t*)0x7fff001fef0a = t764;
    *(uint8_t*)0x7fff001fef09 = t765;
    *(uint64_t*)0x7fff001fef08 = v7078;

    // 0x180820a9c: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t766;
    *(uint8_t*)0x7fff001fef36 = t767;
    *(uint8_t*)0x7fff001fef35 = t768;
    *(uint8_t*)0x7fff001fef34 = t769;
    *(uint8_t*)0x7fff001fef33 = t770;
    *(uint8_t*)0x7fff001fef32 = t771;
    *(uint8_t*)0x7fff001fef31 = t772;
    *(uint64_t*)0x7fff001fef30 = v7177;

    // 0x180820ada: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t773;
    *(uint8_t*)0x7fff001fef3e = t774;
    *(uint8_t*)0x7fff001fef3d = t775;
    *(uint8_t*)0x7fff001fef3c = t776;
    *(uint8_t*)0x7fff001fef3b = t777;
    *(uint8_t*)0x7fff001fef3a = t778;
    *(uint8_t*)0x7fff001fef39 = t779;
    *(uint64_t*)0x7fff001fef38 = v7226;

    // 0x180820af6: mov qword ptr [r13 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t780;
    *(uint8_t*)0x7fff001fef7e = t781;
    *(uint8_t*)0x7fff001fef7d = t782;
    *(uint8_t*)0x7fff001fef7c = t783;
    *(uint8_t*)0x7fff001fef7b = t784;
    *(uint8_t*)0x7fff001fef7a = t785;
    *(uint8_t*)0x7fff001fef79 = t786;
    *(uint64_t*)0x7fff001fef78 = v7255;

    // 0x180820b4a: movzx eax, al
    *(bytes<0>*)<sym> = t787;
    *(bytes<0>*)<sym> = t788;

    // 0x180820b50: and eax, esi
    *(bytes<0>*)<sym> = t789;

    // 0x180820b78: or eax, ebx
    *(bytes<0>*)<sym> = t790;

    // 0x180820b83: mov ebx, ecx
    *(bytes<0>*)<sym> = t791;

    // 0x180820b85: mov ecx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t589;

    // 0x180820b90: movzx esi, cl
    *(bytes<0>*)<sym> = t792;
    *(bytes<0>*)<sym> = t793;

    // 0x180820b93: and esi, edx
    *(bytes<0>*)<sym> = t794;

    // 0x180820ba1: movzx ecx, cl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t795;

    // 0x180820ba9: or ecx, esi
    *(bytes<0>*)<sym> = t796;

    // 0x180820bd8: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t797;
    *(uint8_t*)0x7fff001fef96 = t798;
    *(uint8_t*)0x7fff001fef95 = t799;
    *(uint8_t*)0x7fff001fef94 = t800;
    *(uint8_t*)0x7fff001fef93 = t801;
    *(uint8_t*)0x7fff001fef92 = t802;
    *(uint8_t*)0x7fff001fef91 = t803;
    *(uint64_t*)0x7fff001fef90 = v7577;

    // 0x180820bdf: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t804;
    *(uint8_t*)0x7fff001fef9e = t805;
    *(uint8_t*)0x7fff001fef9d = t806;
    *(uint8_t*)0x7fff001fef9c = t807;
    *(uint8_t*)0x7fff001fef9b = t808;
    *(uint8_t*)0x7fff001fef9a = t809;
    *(uint8_t*)0x7fff001fef99 = t810;
    *(uint64_t*)0x7fff001fef98 = v7587;

    // 0x180820bf4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t811;
    *(uint8_t*)0x7fff001fee0e = t812;
    *(uint8_t*)0x7fff001fee0d = t813;
    *(uint8_t*)0x7fff001fee0c = t814;
    *(uint8_t*)0x7fff001fee0b = t815;
    *(uint8_t*)0x7fff001fee0a = t816;
    *(uint8_t*)0x7fff001fee09 = t817;
    *(uint64_t*)0x7fff001fee08 = v7619;

    // 0x180820ced: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t818;
    *(uint8_t*)0x7fff001fefb6 = t819;
    *(uint8_t*)0x7fff001fefb5 = t820;
    *(uint8_t*)0x7fff001fefb4 = t821;
    *(uint8_t*)0x7fff001fefb3 = t822;
    *(uint8_t*)0x7fff001fefb2 = t823;
    *(uint8_t*)0x7fff001fefb1 = t824;
    *(uint64_t*)0x7fff001fefb0 = v7856;

    // 0x180820d0b: mov qword ptr [r13 + 0x190], r15
    *(uint64_t*)0x7fff001fefd0 = v7897;

    // 0x180820d8d: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t825;
    *(uint8_t*)0x7fff001fefde = t826;
    *(uint8_t*)0x7fff001fefdd = t827;
    *(uint8_t*)0x7fff001fefdc = t828;
    *(uint8_t*)0x7fff001fefdb = t829;
    *(uint8_t*)0x7fff001fefda = t830;
    *(uint8_t*)0x7fff001fefd9 = t831;
    *(uint64_t*)0x7fff001fefd8 = v8050;

    // 0x1803ca02d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ca032;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t832;

    // 0x1803ca03a: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ca03f;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t833;
    *(uint8_t*)0x7fff001feff6 = t834;
    *(uint8_t*)0x7fff001feff5 = t835;
    *(uint8_t*)0x7fff001feff4 = t836;
    *(uint8_t*)0x7fff001feff3 = t837;
    *(uint8_t*)0x7fff001feff2 = t838;
    *(uint8_t*)0x7fff001feff1 = t839;
    *(uint64_t*)0x7fff001feff0 = v8295;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t840;
    *(uint8_t*)0x7fff001fefee = t841;
    *(uint8_t*)0x7fff001fefed = t842;
    *(uint8_t*)0x7fff001fefec = t843;
    *(uint8_t*)0x7fff001fefeb = t844;
    *(uint8_t*)0x7fff001fefea = t845;
    *(uint8_t*)0x7fff001fefe9 = t846;
    *(uint64_t*)0x7fff001fefe8 = v8299;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t847;
    *(uint8_t*)0x7fff001fefe6 = t848;
    *(uint8_t*)0x7fff001fefe5 = t849;
    *(uint8_t*)0x7fff001fefe4 = t850;
    *(uint8_t*)0x7fff001fefe3 = t851;
    *(uint8_t*)0x7fff001fefe2 = t852;
    *(uint8_t*)0x7fff001fefe1 = t853;
    *(uint64_t*)0x7fff001fefe0 = v8315;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t854;
    *(uint8_t*)0x7fff001fefde = t855;
    *(uint8_t*)0x7fff001fefdd = t856;
    *(uint8_t*)0x7fff001fefdc = t857;
    *(uint8_t*)0x7fff001fefdb = t858;
    *(uint8_t*)0x7fff001fefda = t859;
    *(uint8_t*)0x7fff001fefd9 = t860;
    *(uint64_t*)0x7fff001fefd8 = v8273;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t861;
    *(uint8_t*)0x7fff001fefd6 = t862;
    *(uint8_t*)0x7fff001fefd5 = t863;
    *(uint8_t*)0x7fff001fefd4 = t864;
    *(uint8_t*)0x7fff001fefd3 = t865;
    *(uint8_t*)0x7fff001fefd2 = t866;
    *(uint8_t*)0x7fff001fefd1 = t867;
    *(uint64_t*)0x7fff001fefd0 = v8307;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x8d302f593a2b24d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x8d302f593a2b24d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x8d302f593a2b24d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x8d302f593a2b24d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x8d302f593a2b24d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x8d302f593a2b24db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x8d302f593a2b24dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x8d302f593a2b24df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x8d302f593a2b24e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x8d302f593a2b24e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x8d302f593a2b24e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x8d302f593a2b24e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x8d302f593a2b24e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x8d302f593a2b24eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x8d302f593a2b24ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x8d302f593a2b24ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x8d302f593a2b24f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x8d302f593a2b24f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x8d302f593a2b24f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x8d302f593a2b24f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x8d302f593a2b24f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x8d302f593a2b24fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x8d302f593a2b24fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x8d302f593a2b24ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x8d302f593a2b2501: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x8d302f593a2b2503: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x8d302f593a2b2505: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x8d302f593a2b2507: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x8d302f593a2b2509: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x8d302f593a2b250b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x8d302f593a2b250d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x8d302f593a2b250f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x8d302f593a2b2511: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x8d302f593a2b2513: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x8d302f593a2b2515: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x8d302f593a2b2517: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x8d302f593a2b2519: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x8d302f593a2b251b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x8d302f593a2b251d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x8d302f593a2b251f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x8d302f593a2b2521: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x8d302f593a2b2523: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x8d302f593a2b2525: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;
```
