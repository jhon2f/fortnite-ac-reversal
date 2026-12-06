# Devirtualized pseudocode — chain driver_1403b1c4b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b1c4b` |
| seed | `0xe7eecd7d3f4ce95` |
| insns_emulated | `3341` |
| expected_insns | `900` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b4315f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 871 |
| raw mem_writes | 5765 |
| stmts after lifting | 1962 |
| constant-only writes before fold | 897 |
| constant-only writes after fold  | 897 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 427 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.89 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0x150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b43161
```

## CSE common sub-expressions

```
    t1 = (v2869 - v2865)
    t2 = (v2879 - v2837)
    t3 = (v2889 + v2881)
    t4 = (v2837 + v2865)
    t5 = (v2916 + v2912)
    t6 = (v2986 - v2945)
    t7 = (v2996 - v2979)
    t8 = (v3006 + v2998)
    t9 = (v2979 + v2945)
   t10 = (v3020 + v3016)
   t11 = (v2871 - v3062)
   t12 = (v3077 + v3069)
   t13 = (v3062 + v2865)
   t14 = (v3091 + v3087)
   t15 = (v3120 - v3113)
   t16 = (v3130 + v3122)
   t17 = (v3113 + v2945)
   t18 = (v3144 + v3140)
   t19 = (v3178 - v3171)
   t20 = (v3188 + v3180)
   t21 = (v3171 + v2945)
   t22 = (v3202 + v3198)
   t23 = (v3240 - v3233)
   t24 = (v3250 + v3242)
   t25 = (v3233 + v2945)
   t26 = (v3264 + v3260)
   t27 = (v3297 - v2818)
   t28 = (v3361 - v2818)
   t29 = (v3363 + v3343)
   t30 = (v2818 + v3307)
   t31 = (v3371 - v3307)
   t32 = (v3395 + v3387)
   t33 = (v2988 - v3426)
   t34 = (v3441 + v3433)
   t35 = (v3426 + v2945)
   t36 = (v3466 + v3462)
   t37 = (v4037 ^ v4033)
   t38 = (v4039 * v4033)
   t39 = (v4050 >> 0x3c)
   t40 = (v4059 >> 0x20)
   t41 = (v4061 >> (zext<64>(extract<7:0>(v4052)) & 0x3f))
   t42 = (v4068 ^ v4046)
   t43 = (v4084 ^ v4082)
   t44 = (v4086 * v4082)
   t45 = (v4097 >> 0x3c)
   t46 = (v4106 >> 0x20)
   t47 = (v4108 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
   t48 = (v4075 * v4033)
   t49 = (v4115 ^ v4093)
   t50 = (v4126 * v4082)
   t51 = (v4133 ^ v4122)
   t52 = (v4146 ^ v4144)
   t53 = (v4148 * v4144)
   t54 = (v4159 >> 0x3c)
   t55 = (v4168 >> 0x20)
   t56 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
   t57 = (v4184 + v4137)
   t58 = (v4177 ^ v4155)
   t59 = (v4194 * v4144)
   t60 = (v4201 ^ v4122)
   t61 = (v4212 ^ v4205)
   t62 = (v4223 ^ v4221)
   t63 = (v4225 * v4221)
   t64 = (v4236 >> 0x3c)
   t65 = (v4245 >> 0x20)
   t66 = (v4247 >> (zext<64>(extract<7:0>(v4238)) & 0x3f))
   t67 = (v4254 ^ v4232)
   t68 = (v4261 * v4221)
   t69 = (v4268 ^ v4122)
   t70 = (v4279 ^ v4272)
   t71 = (v4281 | v4214)
   t72 = concat(0x0, ((v4300 == 1) ? 0x1 : 0x0))
   t73 = (v4306 ^ v4304)
   t74 = (v4308 * v4304)
   t75 = (v4319 >> 0x3c)
   t76 = (v4328 >> 0x20)
   t77 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t78 = (v4337 ^ v4315)
   t79 = (v4357 * v4304)
   t80 = (v4364 ^ v4122)
   t81 = concat(0x0, ((v4383 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4389)
   t83 = (v4186 * v4390)
   t84 = (v4423 - v4408)
   t85 = (v4446 + v4408)
   t86 = (v4717 - v4490)
   t87 = (v4783 + v4785)
   t88 = (v4787 + v4776)
   t89 = (v4035 >> 0x3f)
   t90 = (v4795 >> 0x3f)
   t91 = zext<?>(v4819)
   t92 = zext<?>(v4822)
   t93 = (v4747 * v4785)
   t94 = (v4830 + v4803)
   t95 = (v4766 + v4834)
   t96 = (v4842 >> 0x3f)
   t97 = zext<?>(v4857)
   t98 = concat(extract<63:8>(v4858), (extract<7:0>(v4805) ^ extract<7:0>(v4850)))
   t99 = concat(extract<63:8>(v4858), ((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)))
  t100 = (v4876 ^ v4874)
  t101 = (v4878 * v4874)
  t102 = (v4889 >> 0x3c)
  t103 = (v4909 >> 0x20)
  t104 = (v4911 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
  t105 = concat(extract<63:8>(v4858), (((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850)))
  t106 = (v4918 ^ v4885)
  t107 = (v4932 * v4874)
  t108 = (v4945 ^ v4943)
  t109 = (v4947 * v4943)
  t110 = (v4958 >> 0x3c)
  t111 = (v4967 >> 0x20)
  t112 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
  t113 = (v4976 ^ v4954)
  t114 = (v4983 * v4943)
  t115 = (v4939 ^ v4990)
  t116 = (v5001 ^ v4994)
  t117 = (v5012 ^ v5010)
  t118 = (v5014 * v5010)
  t119 = (v5025 >> 0x3c)
  t120 = (v5034 >> 0x20)
  t121 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
  t122 = (v5043 ^ v5021)
  t123 = (v5050 * v5010)
  t124 = (v5057 ^ v4990)
  t125 = (v5068 ^ v5061)
  t126 = (v4834 ^ v5077)
  t127 = (v5079 * v5077)
  t128 = (v5090 >> 0x3c)
  t129 = (v5099 >> 0x20)
  t130 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
  t131 = (v5070 | v5003)
  t132 = (v5108 ^ v5086)
  t133 = (v5122 * v5077)
  t134 = (v5129 ^ v4990)
  t135 = (v5140 ^ v5133)
  t136 = (v5142 | v5115)
  t137 = concat(extract<63:8>(v4858), ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850))))
  t138 = concat(extract<63:8>(v5115), ((v5154 == 0) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v5115), (((v5154 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850)))))
  t140 = concat(extract<63:8>(v4805), (extract<7:0>(v4805) ^ (((v5154 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850))))))
  t141 = concat(extract<63:8>(v4805), ((extract<7:0>(v4805) ^ (((v5154 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850))))) & extract<7:0>(v4822)))
  t142 = concat(extract<63:8>(v4805), (((extract<7:0>(v4805) ^ (((v5154 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850))))) & extract<7:0>(v4822)) ^ (((v5154 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850))))))
  t143 = zext<?>(v5196)
  t144 = zext<?>(v5199)
  t145 = (v5222 * v4785)
  t146 = (v5235 ^ v5233)
  t147 = (v5237 * v5233)
  t148 = (v5248 >> 0x3c)
  t149 = (v5257 >> 0x20)
  t150 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
  t151 = (v5266 ^ v5244)
  t152 = (v5282 ^ v5280)
  t153 = (v5284 * v5280)
  t154 = (v5295 >> 0x3c)
  t155 = (v5304 >> 0x20)
  t156 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
  t157 = (v5273 * v5233)
  t158 = (v5313 ^ v5291)
  t159 = (v5324 * v5280)
  t160 = (v5331 ^ v5320)
  t161 = (v5344 ^ v5342)
  t162 = (v5346 * v5342)
  t163 = (v5357 >> 0x3c)
  t164 = (v5366 >> 0x20)
  t165 = (v5368 >> (zext<64>(extract<7:0>(v5359)) & 0x3f))
  t166 = (v5382 ^ v5335)
  t167 = (v5375 ^ v5353)
  t168 = (v5391 * v5342)
  t169 = (v5398 ^ v5320)
  t170 = (v5409 ^ v5402)
  t171 = (v4719 * v5207)
  t172 = (v4490 + v5418)
  t173 = (v5437 - v5435)
  t174 = -(v5435)
  t175 = (v5411 | v5384)
  t176 = concat(0xdc235c, ((v5477 == 1) ? 0x1 : 0x0))
  t177 = concat(0xdc235c, (((v5477 == 1) ? 0x1 : 0x0) & 0x1))
  t178 = (v5490 ^ v5488)
  t179 = (v5492 * v5488)
  t180 = (v5503 >> 0x3c)
  t181 = (v5512 >> 0x20)
  t182 = (v5514 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
  t183 = (v5521 ^ v5499)
  t184 = (v5528 * v5488)
  t185 = (v5535 ^ v5320)
  t186 = concat(0x0, ((v5554 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v5561)
  t188 = zext<?>(v5564)
  t189 = (v5229 ^ v5585)
  t190 = (v5587 * v5585)
  t191 = (v5598 >> 0x3c)
  t192 = (v5607 >> 0x20)
  t193 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
  t194 = (v5616 ^ v5594)
  t195 = (v5623 * v5585)
  t196 = (v5630 ^ v5320)
  t197 = (v5634 - v4490)
  t198 = (v5641 - v5418)
  t199 = (v5649 - v5468)
  t200 = (v5665 + v5657)
  t201 = (v5667 * v5572)
  t202 = (v5468 + v5675)
  t203 = (v5447 - v5679)
  t204 = (v5700 + v5692)
  t205 = (v5714 ^ v5710)
  t206 = (v5716 * v5710)
  t207 = (v5727 >> 0x3c)
  t208 = (v5736 >> 0x20)
  t209 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
  t210 = (v5754 ^ v5752)
  t211 = (v5756 * v5752)
  t212 = (v5767 >> 0x3c)
  t213 = (v5776 >> 0x20)
  t214 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
  t215 = (v5745 ^ v5723)
  t216 = (v5792 * v5710)
  t217 = (v5785 ^ v5763)
  t218 = (v5803 * v5752)
  t219 = (v5799 ^ v5810)
  t220 = (v5821 ^ v5814)
  t221 = (v5832 ^ v5830)
  t222 = (v5834 * v5830)
  t223 = (v5845 >> 0x3c)
  t224 = (v5854 >> 0x20)
  t225 = (v5856 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
  t226 = (v5863 ^ v5841)
  t227 = (v5870 * v5830)
  t228 = (v5877 ^ v5810)
  t229 = (v5888 ^ v5881)
  t230 = (v5890 | v5823)
  t231 = concat(0x0, ((v5930 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((v5930 == 1) ? 0x1 : 0x0) & 0x1))
  t233 = (v5943 ^ v5941)
  t234 = (v5945 * v5941)
  t235 = (v5956 >> 0x3c)
  t236 = (v5965 >> 0x20)
  t237 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
  t238 = (v5974 ^ v5952)
  t239 = (v5981 * v5941)
  t240 = (v5988 ^ v5810)
  t241 = concat(0x0, ((v6007 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v6014)
  t243 = zext<?>(v6017)
  t244 = (v6027 ^ v6025)
  t245 = (v6029 * v6025)
  t246 = (v6040 >> 0x3c)
  t247 = (v6049 >> 0x20)
  t248 = (v6051 >> (zext<64>(extract<7:0>(v6042)) & 0x3f))
  t249 = (v6058 ^ v6036)
  t250 = (v6065 * v6025)
  t251 = (v6072 ^ v5810)
  t252 = (v6094 - v4490)
  t253 = (v6096 - v5418)
  t254 = (v6104 - v5468)
  t255 = (v6112 - v5675)
  t256 = (v6120 - v5921)
  t257 = (v6136 + v6128)
  t258 = (v4490 + v6146)
  t259 = (v6148 + v5418)
  t260 = (v6156 + v5679)
  t261 = (v6164 + v5921)
  t262 = (v6180 + v6172)
  t263 = (v6138 * v6018)
  t264 = (v6182 + v6190)
  t265 = (v6224 * v6226)
  t266 = (v6232 + v6228)
  t267 = (v6248 * v6226)
  t268 = (v6250 - v6244)
  t269 = (v6262 + v6254)
  t270 = (v6282 * v5712)
  t271 = (v6272 * v6288)
  t272 = (v6305 * v6278)
  t273 = (v6284 + v6307)
  t274 = (v6322 * v6288)
  t275 = (v6347 * v6288)
  t276 = (v6370 * v4390)
  t277 = (v6376 + v6372)
  t278 = (v6372 - v6386)
  t279 = (v6409 + v6401)
  t280 = (v6411 * v6288)
  t281 = (v6288 | v6276)
  t282 = (v6018 | v5908)
  t283 = (v6450 | v6452)
  t284 = (v6454 | v6461)
  t285 = (v6401 - v6423)
  t286 = (v6478 + v6470)
  t287 = (v6470 - v6488)
  t288 = (v6511 + v6503)
  t289 = (v6513 * v6461)
  t290 = (v6461 | v6452)
  t291 = (v6543 * v6278)
  t292 = (v6549 - v5712)
  t293 = (v6545 + v5712)
  t294 = (v6436 * v6551)
  t295 = (v5712 + v6589)
  t296 = (v6603 - v6593)
  t297 = (v6618 + v6610)
  t298 = (v6620 * v6536)
  t299 = (v6589 + v6628)
  t300 = (v6551 - v6632)
  t301 = -(v6593)
  t302 = (v6656 - v6628)
  t303 = (v6628 + v6593)
  t304 = (v6640 - v6682)
  t305 = (v6672 + v6682)
  t306 = (v6686 * v6702)
  t307 = (v6694 + v6704)
  t308 = (v6764 * v6443)
  t309 = (v6244 + v6803)
  t310 = (v6803 * v6807)
  t311 = (v6244 + v6813)
  t312 = (v6813 + v6805)
  t313 = (v6809 - v6815)
  t314 = (v6831 * v6536)
  t315 = (v6815 + v6839)
  t316 = (v6823 + v6839)
  t317 = -(v6843)
  t318 = (v6859 * v6443)
  t319 = (v6851 + v6867)
  t320 = (v6559 + v6890)
  t321 = (v6900 - v6890)
  t322 = (v6902 * v6463)
  t323 = (v6910 + v6892)
  t324 = (v6937 - v6944)
  t325 = (v6954 + v6946)
  t326 = (v6956 * v6536)
  t327 = (v6977 - v6944)
  t328 = (v6979 + v6970)
  t329 = (v6964 + v6944)
  t330 = (v6987 - v6964)
  t331 = (v7005 + v6997)
  t332 = (v7007 * v6443)
  t333 = (v7015 + v6995)
  t334 = (v7042 + v7040)
  t335 = (v7044 - v7052)
  t336 = (v7064 + v7062)
  t337 = (v7074 + v7052)
  t338 = (v7066 * v6702)
  t339 = (v7076 + v7084)
  t340 = (v7141 * v4390)
  t341 = (v6503 - v7147)
  t342 = (v7157 + v7149)
  t343 = (v7149 - v7167)
  t344 = (v7179 + v7171)
  t345 = (v7181 * v6702)
  t346 = (v7143 + v2899)
  t347 = (v7193 + v6386)
  t348 = (v7201 + v6419)
  t349 = (v7209 + v6488)
  t350 = (v7217 + v7147)
  t351 = (v7225 + v7167)
  t352 = (v7233 + v7189)
  t353 = (v7249 + v7241)
  t354 = (v7251 + v6718)
  t355 = extract<63:56>(v2048)
  t356 = extract<55:48>(v2048)
  t357 = extract<47:40>(v2048)
  t358 = extract<39:32>(v2048)
  t359 = extract<31:24>(v2048)
  t360 = extract<23:16>(v2048)
  t361 = extract<15:8>(v2048)
  t362 = extract<63:56>(v2050)
  t363 = extract<55:48>(v2050)
  t364 = extract<47:40>(v2050)
  t365 = extract<39:32>(v2050)
  t366 = extract<31:24>(v2050)
  t367 = extract<23:16>(v2050)
  t368 = extract<15:8>(v2050)
  t369 = extract<63:56>(v2054)
  t370 = extract<55:48>(v2054)
  t371 = extract<47:40>(v2054)
  t372 = extract<39:32>(v2054)
  t373 = extract<31:24>(v2054)
  t374 = extract<23:16>(v2054)
  t375 = extract<15:8>(v2054)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2051)
  t391 = extract<55:48>(v2051)
  t392 = extract<47:40>(v2051)
  t393 = extract<39:32>(v2051)
  t394 = extract<31:24>(v2051)
  t395 = extract<23:16>(v2051)
  t396 = extract<15:8>(v2051)
  t397 = extract<63:56>(v2053)
  t398 = extract<55:48>(v2053)
  t399 = extract<47:40>(v2053)
  t400 = extract<39:32>(v2053)
  t401 = extract<31:24>(v2053)
  t402 = extract<23:16>(v2053)
  t403 = extract<15:8>(v2053)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2057)
  t412 = extract<55:48>(v2057)
  t413 = extract<47:40>(v2057)
  t414 = extract<39:32>(v2057)
  t415 = extract<31:24>(v2057)
  t416 = extract<23:16>(v2057)
  t417 = extract<15:8>(v2057)
  t418 = extract<63:56>(v2403)
  t419 = extract<55:48>(v2403)
  t420 = extract<47:40>(v2403)
  t421 = extract<39:32>(v2403)
  t422 = extract<31:24>(v2403)
  t423 = extract<23:16>(v2403)
  t424 = extract<15:8>(v2403)
  t425 = extract<63:56>(v2059)
  t426 = extract<55:48>(v2059)
  t427 = extract<47:40>(v2059)
  t428 = extract<39:32>(v2059)
  t429 = extract<31:24>(v2059)
  t430 = extract<23:16>(v2059)
  t431 = extract<15:8>(v2059)
  t432 = extract<63:56>(v2049)
  t433 = extract<55:48>(v2049)
  t434 = extract<47:40>(v2049)
  t435 = extract<39:32>(v2049)
  t436 = extract<31:24>(v2049)
  t437 = extract<23:16>(v2049)
  t438 = extract<15:8>(v2049)
  t439 = extract<63:56>(v2805)
  t440 = extract<55:48>(v2805)
  t441 = extract<47:40>(v2805)
  t442 = extract<39:32>(v2805)
  t443 = extract<31:24>(v2805)
  t444 = extract<23:16>(v2805)
  t445 = extract<15:8>(v2805)
  t446 = extract<63:56>(v2947)
  t447 = extract<55:48>(v2947)
  t448 = extract<47:40>(v2947)
  t449 = extract<39:32>(v2947)
  t450 = extract<31:24>(v2947)
  t451 = extract<23:16>(v2947)
  t452 = extract<15:8>(v2947)
  t453 = extract<63:56>(v2960)
  t454 = extract<55:48>(v2960)
  t455 = extract<47:40>(v2960)
  t456 = extract<39:32>(v2960)
  t457 = extract<31:24>(v2960)
  t458 = extract<23:16>(v2960)
  t459 = extract<15:8>(v2960)
  t460 = extract<63:56>(v2865)
  t461 = extract<55:48>(v2865)
  t462 = extract<47:40>(v2865)
  t463 = extract<39:32>(v2865)
  t464 = extract<31:24>(v2865)
  t465 = extract<23:16>(v2865)
  t466 = extract<15:8>(v2865)
  t467 = extract<63:56>(v3109)
  t468 = extract<55:48>(v3109)
  t469 = extract<47:40>(v3109)
  t470 = extract<39:32>(v3109)
  t471 = extract<31:24>(v3109)
  t472 = extract<23:16>(v3109)
  t473 = extract<15:8>(v3109)
  t474 = extract<63:56>(v2945)
  t475 = extract<55:48>(v2945)
  t476 = extract<47:40>(v2945)
  t477 = extract<39:32>(v2945)
  t478 = extract<31:24>(v2945)
  t479 = extract<23:16>(v2945)
  t480 = extract<15:8>(v2945)
  t481 = (v4368 - v4375)
  t482 = (extract<31:0>(v4387) & extract<31:0>(v4302))
  t483 = extract<63:56>(v4390)
  t484 = extract<55:48>(v4390)
  t485 = extract<47:40>(v4390)
  t486 = extract<39:32>(v4390)
  t487 = extract<31:24>(v4389)
  t488 = extract<23:16>(v4389)
  t489 = extract<15:8>(v4389)
  t490 = extract<31:0>(v4805)
  t491 = (v4819 ^ extract<31:0>(v4812))
  t492 = (((extract<7:0>(v4805) ^ (((v5154 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850))))) & extract<7:0>(v4822)) ^ (((v5154 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4805) ^ extract<7:0>(v4850)) & extract<7:0>(v4822)) ^ extract<7:0>(v4850)))))
  t493 = zext<?>(v5195)
  t494 = (v5196 & 0x1)
  t495 = extract<63:56>(v5200)
  t496 = extract<55:48>(v5200)
  t497 = extract<47:40>(v5200)
  t498 = extract<39:32>(v5200)
  t499 = extract<31:24>(v5199)
  t500 = extract<23:16>(v5199)
  t501 = extract<15:8>(v5199)
  t502 = (v5539 - v5546)
  t503 = (((v5477 == 1) ? 0x1 : 0x0) & 0x1)
  t504 = zext<?>(v5560)
  t505 = (extract<31:0>(v5558) & v5561)
  t506 = extract<63:56>(v5565)
  t507 = extract<55:48>(v5565)
  t508 = extract<47:40>(v5565)
  t509 = extract<39:32>(v5565)
  t510 = extract<31:24>(v5564)
  t511 = extract<23:16>(v5564)
  t512 = extract<15:8>(v5564)
  t513 = extract<63:56>(v5679)
  t514 = extract<55:48>(v5679)
  t515 = extract<47:40>(v5679)
  t516 = extract<39:32>(v5679)
  t517 = extract<31:24>(v5679)
  t518 = extract<23:16>(v5679)
  t519 = extract<15:8>(v5679)
  t520 = (v5992 - v5999)
  t521 = (((v5930 == 1) ? 0x1 : 0x0) & 0x1)
  t522 = zext<?>(v6013)
  t523 = (extract<31:0>(v6011) & v6014)
  t524 = extract<63:56>(v6076)
  t525 = extract<55:48>(v6076)
  t526 = extract<47:40>(v6076)
  t527 = extract<39:32>(v6076)
  t528 = extract<31:24>(v6076)
  t529 = extract<23:16>(v6076)
  t530 = extract<15:8>(v6076)
  t531 = extract<63:56>(v6018)
  t532 = extract<55:48>(v6018)
  t533 = extract<47:40>(v6018)
  t534 = extract<39:32>(v6018)
  t535 = extract<31:24>(v6017)
  t536 = extract<23:16>(v6017)
  t537 = extract<15:8>(v6017)
  t538 = extract<63:56>(v6205)
  t539 = extract<55:48>(v6205)
  t540 = extract<47:40>(v6205)
  t541 = extract<39:32>(v6205)
  t542 = extract<31:24>(v6205)
  t543 = extract<23:16>(v6205)
  t544 = extract<15:8>(v6205)
  t545 = extract<63:56>(v6290)
  t546 = extract<55:48>(v6290)
  t547 = extract<47:40>(v6290)
  t548 = extract<39:32>(v6290)
  t549 = extract<31:24>(v6290)
  t550 = extract<23:16>(v6290)
  t551 = extract<15:8>(v6290)
  t552 = extract<63:56>(v6307)
  t553 = extract<55:48>(v6307)
  t554 = extract<47:40>(v6307)
  t555 = extract<39:32>(v6307)
  t556 = extract<31:24>(v6307)
  t557 = extract<23:16>(v6307)
  t558 = extract<15:8>(v6307)
  t559 = extract<63:56>(v6330)
  t560 = extract<55:48>(v6330)
  t561 = extract<47:40>(v6330)
  t562 = extract<39:32>(v6330)
  t563 = extract<31:24>(v6330)
  t564 = extract<23:16>(v6330)
  t565 = extract<15:8>(v6330)
  t566 = extract<63:56>(v6355)
  t567 = extract<55:48>(v6355)
  t568 = extract<47:40>(v6355)
  t569 = extract<39:32>(v6355)
  t570 = extract<31:24>(v6355)
  t571 = extract<23:16>(v6355)
  t572 = extract<15:8>(v6355)
  t573 = extract<63:56>(v6386)
  t574 = extract<55:48>(v6386)
  t575 = extract<47:40>(v6386)
  t576 = extract<39:32>(v6386)
  t577 = extract<31:24>(v6386)
  t578 = extract<23:16>(v6386)
  t579 = extract<15:8>(v6386)
  t580 = extract<63:56>(v6419)
  t581 = extract<55:48>(v6419)
  t582 = extract<47:40>(v6419)
  t583 = extract<39:32>(v6419)
  t584 = extract<31:24>(v6419)
  t585 = extract<23:16>(v6419)
  t586 = extract<15:8>(v6419)
  t587 = extract<63:56>(v6488)
  t588 = extract<55:48>(v6488)
  t589 = extract<47:40>(v6488)
  t590 = extract<39:32>(v6488)
  t591 = extract<31:24>(v6488)
  t592 = extract<23:16>(v6488)
  t593 = extract<15:8>(v6488)
  t594 = extract<63:56>(v6521)
  t595 = extract<55:48>(v6521)
  t596 = extract<47:40>(v6521)
  t597 = extract<39:32>(v6521)
  t598 = extract<31:24>(v6521)
  t599 = extract<23:16>(v6521)
  t600 = extract<15:8>(v6521)
  t601 = extract<63:56>(v6718)
  t602 = extract<55:48>(v6718)
  t603 = extract<47:40>(v6718)
  t604 = extract<39:32>(v6718)
  t605 = extract<31:24>(v6718)
  t606 = extract<23:16>(v6718)
  t607 = extract<15:8>(v6718)
  t608 = extract<63:56>(v6708)
  t609 = extract<55:48>(v6708)
  t610 = extract<47:40>(v6708)
  t611 = extract<39:32>(v6708)
  t612 = extract<31:24>(v6708)
  t613 = extract<23:16>(v6708)
  t614 = extract<15:8>(v6708)
  t615 = extract<63:56>(v6784)
  t616 = extract<55:48>(v6784)
  t617 = extract<47:40>(v6784)
  t618 = extract<39:32>(v6784)
  t619 = extract<31:24>(v6784)
  t620 = extract<23:16>(v6784)
  t621 = extract<15:8>(v6784)
  t622 = extract<63:56>(v6871)
  t623 = extract<55:48>(v6871)
  t624 = extract<47:40>(v6871)
  t625 = extract<39:32>(v6871)
  t626 = extract<31:24>(v6871)
  t627 = extract<23:16>(v6871)
  t628 = extract<15:8>(v6871)
  t629 = extract<63:56>(v6914)
  t630 = extract<55:48>(v6914)
  t631 = extract<47:40>(v6914)
  t632 = extract<39:32>(v6914)
  t633 = extract<31:24>(v6914)
  t634 = extract<23:16>(v6914)
  t635 = extract<15:8>(v6914)
  t636 = extract<63:56>(v7019)
  t637 = extract<55:48>(v7019)
  t638 = extract<47:40>(v7019)
  t639 = extract<39:32>(v7019)
  t640 = extract<31:24>(v7019)
  t641 = extract<23:16>(v7019)
  t642 = extract<15:8>(v7019)
  t643 = extract<63:56>(v7088)
  t644 = extract<55:48>(v7088)
  t645 = extract<47:40>(v7088)
  t646 = extract<39:32>(v7088)
  t647 = extract<31:24>(v7088)
  t648 = extract<23:16>(v7088)
  t649 = extract<15:8>(v7088)
  t650 = extract<7:0>(v7325)
  t651 = (0x2 * extract<7:0>(v7325))
  t652 = (0x3 * extract<7:0>(v7325))
  t653 = (0x4 * extract<7:0>(v7325))
  t654 = (0x5 * extract<7:0>(v7325))
  t655 = (0x6 * extract<7:0>(v7325))
  t656 = (0x7 * extract<7:0>(v7325))
  t657 = (0x8 * extract<7:0>(v7325))
  t658 = (0x9 * extract<7:0>(v7325))
  t659 = (0xa * extract<7:0>(v7325))
  t660 = (0xb * extract<7:0>(v7325))
  t661 = (0xc * extract<7:0>(v7325))
  t662 = (0xd * extract<7:0>(v7325))
  t663 = (0xe * extract<7:0>(v7325))
  t664 = (0xf * extract<7:0>(v7325))
  t665 = (0x10 * extract<7:0>(v7325))
  t666 = (0x11 * extract<7:0>(v7325))
  t667 = (0x12 * extract<7:0>(v7325))
  t668 = (0x13 * extract<7:0>(v7325))
  t669 = (0x14 * extract<7:0>(v7325))
  t670 = (0x15 * extract<7:0>(v7325))
  t671 = (0x16 * extract<7:0>(v7325))
  t672 = (0x17 * extract<7:0>(v7325))
  t673 = (0x18 * extract<7:0>(v7325))
  t674 = (0x19 * extract<7:0>(v7325))
  t675 = (0x1a * extract<7:0>(v7325))
  t676 = (0x1b * extract<7:0>(v7325))
  t677 = (0x1c * extract<7:0>(v7325))
  t678 = (0x1d * extract<7:0>(v7325))
  t679 = (0x1e * extract<7:0>(v7325))
  t680 = (0x1f * extract<7:0>(v7325))
  t681 = (0x20 * extract<7:0>(v7325))
  t682 = (0x21 * extract<7:0>(v7325))
  t683 = (0x22 * extract<7:0>(v7325))
  t684 = (0x23 * extract<7:0>(v7325))
  t685 = (0x24 * extract<7:0>(v7325))
  t686 = (0x25 * extract<7:0>(v7325))
  t687 = (0x26 * extract<7:0>(v7325))
  t688 = (0x27 * extract<7:0>(v7325))
  t689 = (0x28 * extract<7:0>(v7325))
  t690 = (0x29 * extract<7:0>(v7325))
  t691 = (0x2a * extract<7:0>(v7325))
  t692 = (0x2b * extract<7:0>(v7325))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427fa049: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a19b6a: mov rbp, rsp
    rbp = v2770;

    // 0x142a19b74: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142a19b7c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142a19b88: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142a19b8d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142a19b99: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142a19bc1: mov r15, rdi
    r15 = v2861;

    // 0x142a19bc4: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142a19bd3: mov r8, rcx
    r8 = v2867;

    // 0x142a19bd6: sub r8, rax
    r8 = t1;

    // 0x142a19bd9: mov r9, r8
    r9 = v2871;

    // 0x142a19bdc: sub r9, rsi
    r9 = t2;

    // 0x142a19be9: add r10, r9
    r10 = t3;

    // 0x142a19bec: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142a19bf8: imul r10, r15
    r10 = v2891;

    // 0x142a19bfc: add rsi, rax
    rsi = t4;

    // 0x142a19bff: add rsi, r10
    rsi = t5;

    // 0x142a19c02: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142a19c0e: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x142a19c16: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142a19c22: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142a19c4c: mov rsi, rcx
    rsi = v2867;

    // 0x142a19c4f: sub rsi, r13
    rsi = t6;

    // 0x142a19c52: mov r10, rsi
    r10 = v2988;

    // 0x142a19c55: sub r10, r9
    r10 = t7;

    // 0x142a19c62: add r11, r10
    r11 = t8;

    // 0x142a19c65: imul r11, r15
    r11 = v3008;

    // 0x142a19c69: add r9, r13
    r9 = t9;

    // 0x142a19c6c: add r9, r11
    r9 = t10;

    // 0x142a19c8e: sub r8, r9
    r8 = t11;

    // 0x142a19c9b: add r10, r8
    r10 = t12;

    // 0x142a19c9e: imul r10, r15
    r10 = v3079;

    // 0x142a19ca2: add r9, rax
    r9 = t13;

    // 0x142a19ca5: add r9, r10
    r9 = t14;

    // 0x142a19cb2: mov r8, qword ptr [r8 + r9]
    r8 = v2865;

    // 0x142a19cc3: mov r10, rsi
    r10 = v2988;

    // 0x142a19cc6: sub r10, r9
    r10 = t15;

    // 0x142a19cd3: add r11, r10
    r11 = t16;

    // 0x142a19cd6: imul r11, r15
    r11 = v3132;

    // 0x142a19cda: add r9, r13
    r9 = t17;

    // 0x142a19cdd: add r9, r11
    r9 = t18;

    // 0x142a19cfb: mov r10, rsi
    r10 = v2988;

    // 0x142a19cfe: sub r10, r9
    r10 = t19;

    // 0x142a19d0b: add r11, r10
    r11 = t20;

    // 0x142a19d0e: imul r11, r15
    r11 = v3190;

    // 0x142a19d12: add r9, r13
    r9 = t21;

    // 0x142a19d15: add r9, r11
    r9 = t22;

    // 0x142a19d33: mov r9, rsi
    r9 = v2988;

    // 0x142a19d36: sub r9, r8
    r9 = t23;

    // 0x142a19d43: add r10, r9
    r10 = t24;

    // 0x142a19d46: imul r10, r15
    r10 = v3252;

    // 0x142a19d4a: add r8, r13
    r8 = t25;

    // 0x142a19d4d: add r8, r10
    r8 = t26;

    // 0x142a19d5f: mov r9, rcx
    r9 = v2867;

    // 0x142a19d62: sub r9, rdx
    r9 = t27;

    // 0x142a19d65: imul r9, r15
    r9 = v3299;

    // 0x142a19d69: mov r11, r15
    r11 = v2863;

    // 0x142a19da1: mov r10, r13
    r10 = v2945;

    // 0x142a19da4: sub r10, rdx
    r10 = t28;

    // 0x142a19da7: add r10, r8
    r10 = t29;

    // 0x142a19daa: add rdx, r9
    rdx = t30;

    // 0x142a19dad: sub r10, r9
    r10 = t31;

    // 0x142a19dba: add r8, r10
    r8 = t32;

    // 0x142a19dbd: imul r8, rdi
    r8 = v3397;

    // 0x142a19dc1: mov r9, rdi
    r9 = v3330;

    // 0x142a19ddc: sub rsi, r10
    rsi = t33;

    // 0x142a19de9: add rdx, rsi
    rdx = t34;

    // 0x142a19df0: imul rdx, r11
    rdx = v3443;

    // 0x142a19df4: add r10, r13
    r10 = t35;

    // 0x142a19df7: add r10, rdx
    r10 = t36;

    // 0x142a19e07: mov rax, qword ptr [rbp - 0x10]
    rax = v2820;

    // 0x142a19e1e: imul r8, r11
    r8 = v3511;

    // 0x142a19e55: imul rdx, rdi
    rdx = v3569;

    // 0x142a19e83: imul rsi, r9
    rsi = v3619;

    // 0x142a19e87: mov r13, r9
    r13 = v3409;

    // 0x142a19ebf: mov r9, qword ptr [rbp - 0x58]
    r9 = v2932;

    // 0x142a19ec3: mov rcx, r9
    rcx = v3715;

    // 0x142a19ed4: mov rax, rcx
    rax = v3719;

    // 0x142a19eda: mov rsi, rax
    rsi = v3730;

    // 0x142a19f00: imul rbx, rdi
    rbx = v3707;

    // 0x142a19f04: add rax, rsi
    rax = v3735;

    // 0x142a19f24: add rsi, rsi
    rsi = v3806;

    // 0x142a19f31: add rcx, rax
    rcx = v3821;

    // 0x142a19f34: mov r10, rcx
    r10 = v3823;

    // 0x142a19f37: sub rcx, rsi
    rcx = v3823;

    // 0x142a19f40: mov rdi, rax
    rdi = v3775;

    // 0x142a19f53: mov rsi, rax
    rsi = v3775;

    // 0x142a19f8e: mov rax, rdi
    rax = v3957;

    // 0x142a19fae: imul rcx, r13
    rcx = v4003;

    // 0x142a19fbf: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2947;

    // 0x142a19fc3: mov r10, rdi
    r10 = v4035;

    // 0x142a19fc6: xor r10, rsi
    r10 = t37;

    // 0x142a19fc9: imul r10, rsi
    r10 = t38;

    // 0x142a19fcd: mov rcx, r10
    rcx = v4046;

    // 0x142a19fd0: shr rcx, 0x3c
    rcx = t39;

    // 0x142a19fd4: mov rdx, r10
    rdx = v4046;

    // 0x142a19fd7: shr rdx, 0x20
    rdx = t40;

    // 0x142a19fdb: shr rdx, cl
    rdx = t41;

    // 0x142a19fde: xor rdx, r10
    rdx = t42;

    // 0x142a19feb: mov rbx, rdi
    rbx = v4035;

    // 0x142a19fee: xor rbx, r11
    rbx = t43;

    // 0x142a19ff1: imul rbx, r11
    rbx = t44;

    // 0x142a19ff5: mov rcx, rbx
    rcx = v4093;

    // 0x142a19ff8: shr rcx, 0x3c
    rcx = t45;

    // 0x142a19ffc: mov r10, rbx
    r10 = v4093;

    // 0x142a19fff: shr r10, 0x20
    r10 = t46;

    // 0x142a1a003: shr r10, cl
    r10 = t47;

    // 0x142a1a006: imul rdx, rsi
    rdx = t48;

    // 0x142a1a00a: xor r10, rbx
    r10 = t49;

    // 0x142a1a00d: imul r10, r11
    r10 = t50;

    // 0x142a1a011: xor r10, rdx
    r10 = t51;

    // 0x142a1a01e: mov rbx, rdi
    rbx = v4035;

    // 0x142a1a021: xor rbx, r11
    rbx = t52;

    // 0x142a1a024: imul rbx, r11
    rbx = t53;

    // 0x142a1a028: mov rcx, rbx
    rcx = v4155;

    // 0x142a1a02b: shr rcx, 0x3c
    rcx = t54;

    // 0x142a1a02f: mov r14, rbx
    r14 = v4155;

    // 0x142a1a032: shr r14, 0x20
    r14 = t55;

    // 0x142a1a036: shr r14, cl
    r14 = t56;

    // 0x142a1a043: add rsi, r10
    rsi = t57;

    // 0x142a1a046: xor r14, rbx
    r14 = t58;

    // 0x142a1a049: imul r14, r11
    r14 = t59;

    // 0x142a1a04d: xor r14, rdx
    r14 = t60;

    // 0x142a1a05a: xor r10, r14
    r10 = t61;

    // 0x142a1a067: mov rbx, rdi
    rbx = v4035;

    // 0x142a1a06a: xor rbx, r11
    rbx = t62;

    // 0x142a1a06d: imul rbx, r11
    rbx = t63;

    // 0x142a1a071: mov rcx, rbx
    rcx = v4232;

    // 0x142a1a074: shr rcx, 0x3c
    rcx = t64;

    // 0x142a1a078: mov r14, rbx
    r14 = v4232;

    // 0x142a1a07b: shr r14, 0x20
    r14 = t65;

    // 0x142a1a07f: shr r14, cl
    r14 = t66;

    // 0x142a1a082: xor r14, rbx
    r14 = t67;

    // 0x142a1a085: imul r14, r11
    r14 = t68;

    // 0x142a1a089: xor r14, rdx
    r14 = t69;

    // 0x142a1a096: xor rcx, r14
    rcx = t70;

    // 0x142a1a09b: or rcx, r10
    rcx = t71;

    // 0x142a1a09e: sete bl
    rbx = t72;

    // 0x142a1a0ab: mov r11, rdi
    r11 = v4035;

    // 0x142a1a0ae: xor r11, r10
    r11 = t73;

    // 0x142a1a0b1: imul r11, r10
    r11 = t74;

    // 0x142a1a0b5: mov rcx, r11
    rcx = v4315;

    // 0x142a1a0b8: shr rcx, 0x3c
    rcx = t75;

    // 0x142a1a0bc: mov r14, r11
    r14 = v4315;

    // 0x142a1a0bf: shr r14, 0x20
    r14 = t76;

    // 0x142a1a0c3: shr r14, cl
    r14 = t77;

    // 0x142a1a0d4: xor r14, r11
    r14 = t78;

    // 0x142a1a0d7: imul r14, r10
    r14 = t79;

    // 0x142a1a0db: xor r14, rdx
    r14 = t80;

    // 0x142a1a0f0: sete al
    rax = t81;

    // 0x142a1a0f3: and eax, ebx
    rax = t82;

    // 0x142a1a0f9: imul rsi, rax
    rsi = t83;

    // 0x142a1a0fd: mov rax, qword ptr [rbp - 8]
    rax = v3311;

    // 0x142a1a101: mov r14, qword ptr [rbp - 0x18]
    r14 = v2833;

    // 0x142a1a112: sub r8, rsi
    r8 = t84;

    // 0x142a1a11c: imul r8, rax
    r8 = v4425;

    // 0x142a1a12a: mov rdx, r9
    rdx = v3715;

    // 0x142a1a12d: xor rdx, rax
    rdx = v4450;

    // 0x142a1a134: mov rcx, rdx
    rcx = v4461;

    // 0x142a1a13b: mov r10, rdx
    r10 = v4461;

    // 0x142a1a145: add r8, rsi
    r8 = t85;

    // 0x142a1a159: mov rsi, r9
    rsi = v3715;

    // 0x142a1a15c: xor rsi, rdx
    rsi = v4509;

    // 0x142a1a163: mov rcx, rsi
    rcx = v4520;

    // 0x142a1a16a: mov rax, rsi
    rax = v4520;

    // 0x142a1a195: mov r11, r9
    r11 = v3715;

    // 0x142a1a198: xor r11, r10
    r11 = v4576;

    // 0x142a1a19f: mov rcx, r11
    rcx = v4587;

    // 0x142a1a1a6: mov rsi, r11
    rsi = v4587;

    // 0x142a1a1c4: mov r11, r9
    r11 = v3715;

    // 0x142a1a1c7: xor r11, r10
    r11 = v4634;

    // 0x142a1a1ce: mov rcx, r11
    rcx = v4645;

    // 0x142a1a1d5: mov rbx, r11
    rbx = v4645;

    // 0x142a1a210: sub r13, r8
    r13 = t86;

    // 0x142a1a265: mov r9, qword ptr [rbp - 0x48]
    r9 = v2865;

    // 0x142a1a269: add r10, r9
    r10 = t87;

    // 0x142a1a26c: add r10, rcx
    r10 = t88;

    // 0x142a1a26f: mov rax, rdi
    rax = v4035;

    // 0x142a1a272: shr rdi, 0x3f
    rdi = t89;

    // 0x142a1a276: shr r10, 0x3f
    r10 = t90;

    // 0x142a1a27a: mov ebx, edi
    rbx = t91;

    // 0x142a1a27c: xor ebx, r10d
    rbx = t92;

    // 0x142a1a27f: imul rsi, r9
    rsi = t93;

    // 0x142a1a283: add rsi, rax
    rsi = t94;

    // 0x142a1a286: add r11, rsi
    r11 = t95;

    // 0x142a1a289: shr r11, 0x3f
    r11 = t96;

    // 0x142a1a28d: mov r10d, edi
    r10 = t97;

    // 0x142a1a290: xor r10b, r11b
    r10 = t98;

    // 0x142a1a293: and r10b, bl
    r10 = t99;

    // 0x142a1a2a0: mov rdx, rsi
    rdx = v4834;

    // 0x142a1a2a3: xor rdx, r14
    rdx = t100;

    // 0x142a1a2a6: imul rdx, r14
    rdx = t101;

    // 0x142a1a2aa: mov rcx, rdx
    rcx = v4885;

    // 0x142a1a2ad: shr rcx, 0x3c
    rcx = t102;

    // 0x142a1a2b8: mov r12, rdx
    r12 = v4885;

    // 0x142a1a2bb: shr r12, 0x20
    r12 = t103;

    // 0x142a1a2bf: shr r12, cl
    r12 = t104;

    // 0x142a1a2c2: xor r10b, r11b
    r10 = t105;

    // 0x142a1a2c5: xor r12, rdx
    r12 = t106;

    // 0x142a1a2c8: imul r12, r14
    r12 = t107;

    // 0x142a1a2d6: mov r14, rsi
    r14 = v4834;

    // 0x142a1a2d9: xor r14, rdx
    r14 = t108;

    // 0x142a1a2dc: imul r14, rdx
    r14 = t109;

    // 0x142a1a2e0: mov rcx, r14
    rcx = v4954;

    // 0x142a1a2e3: shr rcx, 0x3c
    rcx = t110;

    // 0x142a1a2e7: mov r11, r14
    r11 = v4954;

    // 0x142a1a2ea: shr r11, 0x20
    r11 = t111;

    // 0x142a1a2ee: shr r11, cl
    r11 = t112;

    // 0x142a1a2f1: xor r11, r14
    r11 = t113;

    // 0x142a1a2f4: imul r11, rdx
    r11 = t114;

    // 0x142a1a2f8: xor r12, r11
    r12 = t115;

    // 0x142a1a305: xor r14, r12
    r14 = t116;

    // 0x142a1a312: mov rax, rsi
    rax = v4834;

    // 0x142a1a315: xor rax, rdx
    rax = t117;

    // 0x142a1a318: imul rax, rdx
    rax = t118;

    // 0x142a1a31c: mov rcx, rax
    rcx = v5021;

    // 0x142a1a31f: shr rcx, 0x3c
    rcx = t119;

    // 0x142a1a323: mov r12, rax
    r12 = v5021;

    // 0x142a1a326: shr r12, 0x20
    r12 = t120;

    // 0x142a1a32a: shr r12, cl
    r12 = t121;

    // 0x142a1a32d: xor r12, rax
    r12 = t122;

    // 0x142a1a330: imul r12, rdx
    r12 = t123;

    // 0x142a1a334: xor r12, r11
    r12 = t124;

    // 0x142a1a341: xor rax, r12
    rax = t125;

    // 0x142a1a34e: xor rsi, rdx
    rsi = t126;

    // 0x142a1a351: imul rsi, rdx
    rsi = t127;

    // 0x142a1a355: mov rcx, rsi
    rcx = v5086;

    // 0x142a1a358: shr rcx, 0x3c
    rcx = t128;

    // 0x142a1a35c: mov r12, rsi
    r12 = v5086;

    // 0x142a1a35f: shr r12, 0x20
    r12 = t129;

    // 0x142a1a363: shr r12, cl
    r12 = t130;

    // 0x142a1a366: or rax, r14
    rax = t131;

    // 0x142a1a369: xor r12, rsi
    r12 = t132;

    // 0x142a1a36c: imul r12, rdx
    r12 = t133;

    // 0x142a1a370: xor r12, r11
    r12 = t134;

    // 0x142a1a37d: xor rcx, r12
    rcx = t135;

    // 0x142a1a380: or rcx, rax
    rcx = t136;

    // 0x142a1a383: not r10b
    r10 = t137;

    // 0x142a1a386: setne al
    rax = t138;

    // 0x142a1a389: and al, r10b
    rax = t139;

    // 0x142a1a38c: xor dil, al
    rdi = t140;

    // 0x142a1a38f: and dil, bl
    rdi = t141;

    // 0x142a1a392: xor dil, al
    rdi = t142;

    // 0x142a1a395: or dil, r15b
    rdi = t142;

    // 0x142a1a398: movzx eax, dil
    rax = t143;

    // 0x142a1a39c: and eax, dword ptr [rbp - 8]
    rax = t144;

    // 0x142a1a39f: mov r11, rax
    r11 = v5200;

    // 0x142a1a3b3: imul rax, r9
    rax = t145;

    // 0x142a1a3c1: mov rdi, rax
    rdi = v5229;

    // 0x142a1a3c4: xor rdi, rsi
    rdi = t146;

    // 0x142a1a3c7: imul rdi, rsi
    rdi = t147;

    // 0x142a1a3cb: mov rcx, rdi
    rcx = v5244;

    // 0x142a1a3ce: shr rcx, 0x3c
    rcx = t148;

    // 0x142a1a3d2: mov rdx, rdi
    rdx = v5244;

    // 0x142a1a3d5: shr rdx, 0x20
    rdx = t149;

    // 0x142a1a3d9: shr rdx, cl
    rdx = t150;

    // 0x142a1a3dc: xor rdx, rdi
    rdx = t151;

    // 0x142a1a3e9: mov r10, rax
    r10 = v5229;

    // 0x142a1a3ec: xor r10, r9
    r10 = t152;

    // 0x142a1a3ef: imul r10, r9
    r10 = t153;

    // 0x142a1a3f3: mov rcx, r10
    rcx = v5291;

    // 0x142a1a3f6: shr rcx, 0x3c
    rcx = t154;

    // 0x142a1a3fa: mov rdi, r10
    rdi = v5291;

    // 0x142a1a3fd: shr rdi, 0x20
    rdi = t155;

    // 0x142a1a401: shr rdi, cl
    rdi = t156;

    // 0x142a1a404: imul rdx, rsi
    rdx = t157;

    // 0x142a1a408: xor rdi, r10
    rdi = t158;

    // 0x142a1a40b: imul rdi, r9
    rdi = t159;

    // 0x142a1a40f: xor rdi, rdx
    rdi = t160;

    // 0x142a1a41c: mov r9, rax
    r9 = v5229;

    // 0x142a1a41f: xor r9, rsi
    r9 = t161;

    // 0x142a1a422: imul r9, rsi
    r9 = t162;

    // 0x142a1a426: mov rcx, r9
    rcx = v5353;

    // 0x142a1a429: shr rcx, 0x3c
    rcx = t163;

    // 0x142a1a42d: mov r10, r9
    r10 = v5353;

    // 0x142a1a430: shr r10, 0x20
    r10 = t164;

    // 0x142a1a434: shr r10, cl
    r10 = t165;

    // 0x142a1a441: xor rcx, rdi
    rcx = t166;

    // 0x142a1a444: xor r10, r9
    r10 = t167;

    // 0x142a1a447: imul r10, rsi
    r10 = t168;

    // 0x142a1a44b: xor r10, rdx
    r10 = t169;

    // 0x142a1a458: xor r9, r10
    r9 = t170;

    // 0x142a1a45b: imul r13, r11
    r13 = t171;

    // 0x142a1a45f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2833;

    // 0x142a1a466: mov r10, qword ptr [rbp - 0x30]
    r10 = v3540;

    // 0x142a1a46d: lea rdi, [r8 + r13]
    rdi = t172;

    // 0x142a1a47b: sub rsi, rdi
    rsi = t173;

    // 0x142a1a47e: neg rdi
    rdi = t174;

    // 0x142a1a48c: imul rsi, r11
    rsi = v5439;

    // 0x142a1a490: or r9, rcx
    r9 = t175;

    // 0x142a1a493: sete bl
    rbx = t176;

    // 0x142a1a496: and bl, r10b
    rbx = t177;

    // 0x142a1a4a3: mov r10, rax
    r10 = v5229;

    // 0x142a1a4a6: xor r10, r9
    r10 = t178;

    // 0x142a1a4a9: imul r10, r9
    r10 = t179;

    // 0x142a1a4ad: mov rcx, r10
    rcx = v5499;

    // 0x142a1a4b0: shr rcx, 0x3c
    rcx = t180;

    // 0x142a1a4b4: mov r11, r10
    r11 = v5499;

    // 0x142a1a4b7: shr r11, 0x20
    r11 = t181;

    // 0x142a1a4bb: shr r11, cl
    r11 = t182;

    // 0x142a1a4be: xor r11, r10
    r11 = t183;

    // 0x142a1a4c1: imul r11, r9
    r11 = t184;

    // 0x142a1a4c5: xor r11, rdx
    r11 = t185;

    // 0x142a1a4db: sete r9b
    r9 = t186;

    // 0x142a1a4df: movzx ecx, bl
    rcx = t187;

    // 0x142a1a4e2: and r9d, ecx
    r9 = t188;

    // 0x142a1a4e5: mov r11, r9
    r11 = v5565;

    // 0x142a1a4f6: xor rax, r9
    rax = t189;

    // 0x142a1a4f9: imul rax, r9
    rax = t190;

    // 0x142a1a4fd: mov rcx, rax
    rcx = v5594;

    // 0x142a1a500: shr rcx, 0x3c
    rcx = t191;

    // 0x142a1a504: mov r10, rax
    r10 = v5594;

    // 0x142a1a507: shr r10, 0x20
    r10 = t192;

    // 0x142a1a50b: shr r10, cl
    r10 = t193;

    // 0x142a1a50e: xor r10, rax
    r10 = t194;

    // 0x142a1a511: imul r10, r9
    r10 = t195;

    // 0x142a1a515: xor r10, rdx
    r10 = t196;

    // 0x142a1a518: sub r10, r8
    r10 = t197;

    // 0x142a1a51b: sub r10, r13
    r10 = t198;

    // 0x142a1a51e: sub r10, rsi
    r10 = t199;

    // 0x142a1a52b: add rax, r10
    rax = t200;

    // 0x142a1a52e: imul rax, r11
    rax = t201;

    // 0x142a1a532: lea rcx, [rsi + rax]
    rcx = t202;

    // 0x142a1a53a: sub rdi, rcx
    rdi = t203;

    // 0x142a1a547: add rdx, rdi
    rdx = t204;

    // 0x142a1a554: mov r9, qword ptr [rbp - 0x50]
    r9 = v2947;

    // 0x142a1a558: mov rbx, r9
    rbx = v5712;

    // 0x142a1a55b: xor rbx, r11
    rbx = t205;

    // 0x142a1a55e: imul rbx, r11
    rbx = t206;

    // 0x142a1a562: mov rcx, rbx
    rcx = v5723;

    // 0x142a1a565: shr rcx, 0x3c
    rcx = t207;

    // 0x142a1a569: mov r10, rbx
    r10 = v5723;

    // 0x142a1a56c: shr r10, 0x20
    r10 = t208;

    // 0x142a1a570: shr r10, cl
    r10 = t209;

    // 0x142a1a57d: mov r15, r9
    r15 = v5712;

    // 0x142a1a580: xor r15, r14
    r15 = t210;

    // 0x142a1a583: imul r15, r14
    r15 = t211;

    // 0x142a1a587: mov rcx, r15
    rcx = v5763;

    // 0x142a1a58a: shr rcx, 0x3c
    rcx = t212;

    // 0x142a1a58e: mov rdi, r15
    rdi = v5763;

    // 0x142a1a591: shr rdi, 0x20
    rdi = t213;

    // 0x142a1a595: shr rdi, cl
    rdi = t214;

    // 0x142a1a598: xor r10, rbx
    r10 = t215;

    // 0x142a1a59b: imul r10, r11
    r10 = t216;

    // 0x142a1a59f: xor rdi, r15
    rdi = t217;

    // 0x142a1a5a2: imul rdi, r14
    rdi = t218;

    // 0x142a1a5a6: xor r10, rdi
    r10 = t219;

    // 0x142a1a5b3: xor r11, r10
    r11 = t220;

    // 0x142a1a5c0: mov rbx, r9
    rbx = v5712;

    // 0x142a1a5c3: xor rbx, r10
    rbx = t221;

    // 0x142a1a5c6: imul rbx, r10
    rbx = t222;

    // 0x142a1a5ca: mov rcx, rbx
    rcx = v5841;

    // 0x142a1a5cd: shr rcx, 0x3c
    rcx = t223;

    // 0x142a1a5d1: mov r14, rbx
    r14 = v5841;

    // 0x142a1a5d4: shr r14, 0x20
    r14 = t224;

    // 0x142a1a5d8: shr r14, cl
    r14 = t225;

    // 0x142a1a5db: xor r14, rbx
    r14 = t226;

    // 0x142a1a5de: imul r14, r10
    r14 = t227;

    // 0x142a1a5e2: xor r14, rdi
    r14 = t228;

    // 0x142a1a5ef: xor rcx, r14
    rcx = t229;

    // 0x142a1a5f5: mov r10, qword ptr [rbp - 0x38]
    r10 = v3409;

    // 0x142a1a603: imul rdx, rbx
    rdx = v5702;

    // 0x142a1a607: or rcx, r11
    rcx = t230;

    // 0x142a1a60a: sete bl
    rbx = t231;

    // 0x142a1a60d: and bl, r10b
    rbx = t232;

    // 0x142a1a61a: mov r11, r9
    r11 = v5712;

    // 0x142a1a61d: xor r11, r10
    r11 = t233;

    // 0x142a1a620: imul r11, r10
    r11 = t234;

    // 0x142a1a624: mov rcx, r11
    rcx = v5952;

    // 0x142a1a627: shr rcx, 0x3c
    rcx = t235;

    // 0x142a1a62b: mov r14, r11
    r14 = v5952;

    // 0x142a1a62e: shr r14, 0x20
    r14 = t236;

    // 0x142a1a632: shr r14, cl
    r14 = t237;

    // 0x142a1a635: xor r14, r11
    r14 = t238;

    // 0x142a1a638: imul r14, r10
    r14 = t239;

    // 0x142a1a63c: xor r14, rdi
    r14 = t240;

    // 0x142a1a652: sete r12b
    r12 = t241;

    // 0x142a1a656: movzx ecx, bl
    rcx = t242;

    // 0x142a1a659: and r12d, ecx
    r12 = t243;

    // 0x142a1a666: mov r11, r9
    r11 = v5712;

    // 0x142a1a669: xor r11, r10
    r11 = t244;

    // 0x142a1a66c: imul r11, r10
    r11 = t245;

    // 0x142a1a670: mov rcx, r11
    rcx = v6036;

    // 0x142a1a673: shr rcx, 0x3c
    rcx = t246;

    // 0x142a1a677: mov r14, r11
    r14 = v6036;

    // 0x142a1a67a: shr r14, 0x20
    r14 = t247;

    // 0x142a1a67e: shr r14, cl
    r14 = t248;

    // 0x142a1a681: xor r14, r11
    r14 = t249;

    // 0x142a1a684: imul r14, r10
    r14 = t250;

    // 0x142a1a688: xor r14, rdi
    r14 = t251;

    // 0x142a1a68f: mov rcx, r14
    rcx = v6076;

    // 0x142a1a692: sub rcx, r8
    rcx = t252;

    // 0x142a1a695: sub rcx, r13
    rcx = t253;

    // 0x142a1a698: sub rcx, rsi
    rcx = t254;

    // 0x142a1a69b: sub rcx, rax
    rcx = t255;

    // 0x142a1a69e: sub rcx, rdx
    rcx = t256;

    // 0x142a1a6ab: add rax, rcx
    rax = t257;

    // 0x142a1a6ae: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x142a1a6b2: add r8, rcx
    r8 = t258;

    // 0x142a1a6b5: add r8, r13
    r8 = t259;

    // 0x142a1a6b8: add r8, qword ptr [rbp - 0x20]
    r8 = t260;

    // 0x142a1a6bc: add r8, rdx
    r8 = t261;

    // 0x142a1a6c9: add rdx, r8
    rdx = t262;

    // 0x142a1a6cc: imul rax, r12
    rax = t263;

    // 0x142a1a6d4: add rdx, rax
    rdx = t264;

    // 0x142a1a6e5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2865;

    // 0x142a1a6e9: imul rax, rdx
    rax = t265;

    // 0x142a1a6f7: add r15, rax
    r15 = t266;

    // 0x142a1a6fa: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4433;

    // 0x142a1a6fe: imul r15, rsi
    r15 = v6234;

    // 0x142a1a70c: imul rax, rdx
    rax = t267;

    // 0x142a1a710: sub rax, r15
    rax = t268;

    // 0x142a1a71d: add rdx, rax
    rdx = t269;

    // 0x142a1a720: mov r8, rdx
    r8 = v6264;

    // 0x142a1a723: mov r10, rsi
    r10 = v6242;

    // 0x142a1a726: mov rdx, rsi
    rdx = v6242;

    // 0x142a1a729: imul r10, r9
    r10 = v5712;

    // 0x142a1a737: imul rsi, r9
    rsi = t270;

    // 0x142a1a73b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5200;

    // 0x142a1a73f: imul r8, rdi
    r8 = t271;

    // 0x142a1a754: imul r8, r10
    r8 = t272;

    // 0x142a1a75f: add rsi, r8
    rsi = t273;

    // 0x142a1a762: imul rsi, rdi
    rsi = t274;

    // 0x142a1a77a: imul rsi, rdi
    rsi = t275;

    // 0x142a1a78f: imul r8, qword ptr [rbp - 0x10]
    r8 = t276;

    // 0x142a1a79e: add rcx, r8
    rcx = t277;

    // 0x142a1a7a1: imul rcx, rdx
    rcx = v6378;

    // 0x142a1a7a9: sub r8, rcx
    r8 = t278;

    // 0x142a1a7b6: add rcx, r8
    rcx = t279;

    // 0x142a1a7b9: imul rcx, rdi
    rcx = t280;

    // 0x142a1a7bd: mov rsi, rcx
    rsi = v6419;

    // 0x142a1a7c4: or rdi, rdx
    rdi = t281;

    // 0x142a1a7c7: or r12, qword ptr [rbp - 8]
    r12 = t282;

    // 0x142a1a7cb: mov r13, r12
    r13 = v6443;

    // 0x142a1a7ce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5455;

    // 0x142a1a7d5: or r13, rcx
    r13 = t283;

    // 0x142a1a7d8: mov r14, qword ptr [rbp - 0x30]
    r14 = v5565;

    // 0x142a1a7dc: or r13, r14
    r13 = t284;

    // 0x142a1a7df: sub r8, rsi
    r8 = t285;

    // 0x142a1a7ec: add rdx, r8
    rdx = t286;

    // 0x142a1a7ef: imul rdx, rcx
    rdx = v6480;

    // 0x142a1a7f7: sub r8, rdx
    r8 = t287;

    // 0x142a1a804: add rdx, r8
    rdx = t288;

    // 0x142a1a807: imul rdx, r14
    rdx = t289;

    // 0x142a1a80f: or r14, rcx
    r14 = t290;

    // 0x142a1a81c: imul r11, r10
    r11 = t291;

    // 0x142a1a820: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2805;

    // 0x142a1a827: sub r10, r9
    r10 = t292;

    // 0x142a1a82a: add r11, r9
    r11 = t293;

    // 0x142a1a837: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2932;

    // 0x142a1a83f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3411;

    // 0x142a1a846: sub rsi, rbx
    rsi = v6569;

    // 0x142a1a84d: imul rdi, r10
    rdi = t294;

    // 0x142a1a851: add r9, rdi
    r9 = t295;

    // 0x142a1a862: sub rdx, r9
    rdx = t296;

    // 0x142a1a86f: add rax, rdx
    rax = t297;

    // 0x142a1a872: imul rax, r14
    rax = t298;

    // 0x142a1a876: add rdi, rax
    rdi = t299;

    // 0x142a1a879: sub r10, rdi
    r10 = t300;

    // 0x142a1a87c: add rsi, rbx
    rsi = v6575;

    // 0x142a1a87f: sub rbx, r9
    rbx = t301;

    // 0x142a1a882: sub rbx, rax
    rbx = t302;

    // 0x142a1a885: add rax, r9
    rax = t303;

    // 0x142a1a888: mov r9, qword ptr [rbp - 8]
    r9 = v5908;

    // 0x142a1a88c: imul rbx, r9
    rbx = v6664;

    // 0x142a1a890: sub r10, rbx
    r10 = t304;

    // 0x142a1a893: add rax, rbx
    rax = t305;

    // 0x142a1a896: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6018;

    // 0x142a1a89a: imul r10, rbx
    r10 = t306;

    // 0x142a1a89e: add rax, r10
    rax = t307;

    // 0x142a1a8a1: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x142a1a8a8: mov r10, qword ptr [rbp - 0x20]
    r10 = v6205;

    // 0x142a1a8b3: sub rcx, rsi
    rcx = v6571;

    // 0x142a1a8ba: mov rax, qword ptr [rbp - 0xb8]
    rax = v3957;

    // 0x142a1a8c1: sub rax, rsi
    rax = v6754;

    // 0x142a1a8c4: sub rax, rcx
    rax = v6756;

    // 0x142a1a8c7: add rcx, rsi
    rcx = v6648;

    // 0x142a1a8ca: imul rax, r12
    rax = t308;

    // 0x142a1a8ce: add rcx, rax
    rcx = v6780;

    // 0x142a1a8d8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2865;

    // 0x142a1a8dc: lea rax, [r15 + rcx]
    rax = t309;

    // 0x142a1a8ea: imul rcx, rdx
    rcx = t310;

    // 0x142a1a8ee: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6290;

    // 0x142a1a8f5: add r15, rdx
    r15 = t311;

    // 0x142a1a8f8: add rdx, rax
    rdx = t312;

    // 0x142a1a8fb: sub rcx, r15
    rcx = t313;

    // 0x142a1a8fe: imul rcx, r14
    rcx = t314;

    // 0x142a1a902: add r15, rcx
    r15 = t315;

    // 0x142a1a905: add rdx, rcx
    rdx = t316;

    // 0x142a1a908: neg r15
    r15 = t317;

    // 0x142a1a90b: imul r15, r12
    r15 = t318;

    // 0x142a1a90f: add rdx, r15
    rdx = t319;

    // 0x142a1a919: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6330;

    // 0x142a1a920: add r11, rcx
    r11 = t320;

    // 0x142a1a923: mov rax, qword ptr [rbp - 0xa0]
    rax = v6307;

    // 0x142a1a92a: sub rax, rcx
    rax = t321;

    // 0x142a1a92d: imul rax, r13
    rax = t322;

    // 0x142a1a931: add rax, r11
    rax = t323;

    // 0x142a1a945: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2833;

    // 0x142a1a94c: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2960;

    // 0x142a1a953: sub rax, rsi
    rax = t324;

    // 0x142a1a960: add rcx, rax
    rcx = t325;

    // 0x142a1a963: imul rcx, r14
    rcx = t326;

    // 0x142a1a974: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2945;

    // 0x142a1a97b: sub rdx, rsi
    rdx = t327;

    // 0x142a1a97e: add rdx, rax
    rdx = t328;

    // 0x142a1a981: lea rax, [rcx + rsi]
    rax = t329;

    // 0x142a1a985: sub rdx, rcx
    rdx = t330;

    // 0x142a1a992: add rcx, rdx
    rcx = t331;

    // 0x142a1a995: imul rcx, r12
    rcx = t332;

    // 0x142a1a999: add rcx, rax
    rcx = t333;

    // 0x142a1a99c: mov r12, rdi
    r12 = v6716;

    // 0x142a1a9a6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x142a1a9aa: mov rax, qword ptr [rbp - 0x38]
    rax = v6076;

    // 0x142a1a9ae: add rax, rdx
    rax = t334;

    // 0x142a1a9b1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6355;

    // 0x142a1a9b8: sub rax, rsi
    rax = t335;

    // 0x142a1a9bb: mov rcx, rax
    rcx = v7054;

    // 0x142a1a9c8: add rax, rcx
    rax = t336;

    // 0x142a1a9d5: add rcx, rsi
    rcx = t337;

    // 0x142a1a9d8: imul rax, rbx
    rax = t338;

    // 0x142a1a9dc: add rcx, rax
    rcx = t339;

    // 0x142a1aa15: imul rax, qword ptr [rbp - 0x10]
    rax = t340;

    // 0x142a1aa1a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6521;

    // 0x142a1aa1e: sub r8, rdi
    r8 = t341;

    // 0x142a1aa2b: add rcx, r8
    rcx = t342;

    // 0x142a1aa2e: imul rcx, r9
    rcx = v7159;

    // 0x142a1aa32: sub r8, rcx
    r8 = t343;

    // 0x142a1aa3f: add rdx, r8
    rdx = t344;

    // 0x142a1aa42: imul rdx, rbx
    rdx = t345;

    // 0x142a1aa46: add rax, qword ptr [rbp - 0x68]
    rax = t346;

    // 0x142a1aa4a: add rax, qword ptr [rbp - 0x80]
    rax = t347;

    // 0x142a1aa4e: add rax, qword ptr [rbp - 0x78]
    rax = t348;

    // 0x142a1aa52: add rax, qword ptr [rbp - 0x40]
    rax = t349;

    // 0x142a1aa56: add rax, rdi
    rax = t350;

    // 0x142a1aa59: add rax, rcx
    rax = t351;

    // 0x142a1aa5c: add rax, rdx
    rax = t352;

    // 0x142a1aa69: add rcx, rax
    rcx = t353;

    // 0x142a1aa6c: add rcx, r10
    rcx = t354;

    // 0x142a1aa76: pop rbp
    rbp = v2057;

    // 0x14044ad45: mov rsp, r12
    rsp = v7027;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6708;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6784;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6871;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6914;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7019;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044ad55: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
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
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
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
    *(uint8_t*)0x7fff001fee97 = t369;
    *(uint8_t*)0x7fff001fee96 = t370;
    *(uint8_t*)0x7fff001fee95 = t371;
    *(uint8_t*)0x7fff001fee94 = t372;
    *(uint8_t*)0x7fff001fee93 = t373;
    *(uint8_t*)0x7fff001fee92 = t374;
    *(uint8_t*)0x7fff001fee91 = t375;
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
    *(uint8_t*)0x7fff001feecf = t376;
    *(uint8_t*)0x7fff001feece = t377;
    *(uint8_t*)0x7fff001feecd = t378;
    *(uint8_t*)0x7fff001feecc = t379;
    *(uint8_t*)0x7fff001feecb = t380;
    *(uint8_t*)0x7fff001feeca = t381;
    *(uint8_t*)0x7fff001feec9 = t382;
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
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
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
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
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
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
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
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t425;
    *(uint8_t*)0x7fff001fef9e = t426;
    *(uint8_t*)0x7fff001fef9d = t427;
    *(uint8_t*)0x7fff001fef9c = t428;
    *(uint8_t*)0x7fff001fef9b = t429;
    *(uint8_t*)0x7fff001fef9a = t430;
    *(uint8_t*)0x7fff001fef99 = t431;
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
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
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

    // 0x1403b1c62: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427fa05a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427fa06b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a19b69: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a19b78: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x61;
    *(uint8_t*)0x7fff001fedd6 = 0xe3;
    *(uint8_t*)0x7fff001fedd5 = 0x68;
    *(uint8_t*)0x7fff001fedd4 = 0x30;
    *(uint8_t*)0x7fff001fedd3 = 0xa5;
    *(uint8_t*)0x7fff001fedd2 = 0xd0;
    *(uint8_t*)0x7fff001fedd1 = 0x78;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x142a19b81: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t439;
    *(uint8_t*)0x7fff001fed66 = t440;
    *(uint8_t*)0x7fff001fed65 = t441;
    *(uint8_t*)0x7fff001fed64 = t442;
    *(uint8_t*)0x7fff001fed63 = t443;
    *(uint8_t*)0x7fff001fed62 = t444;
    *(uint8_t*)0x7fff001fed61 = t445;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x142a19b95: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x142a19bba: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc1b06bb82d6cb096;

    // 0x142a19bf4: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2899;

    // 0x142a19c0a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2932;

    // 0x142a19c1e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t446;
    *(uint8_t*)0x7fff001fede6 = t447;
    *(uint8_t*)0x7fff001fede5 = t448;
    *(uint8_t*)0x7fff001fede4 = t449;
    *(uint8_t*)0x7fff001fede3 = t450;
    *(uint8_t*)0x7fff001fede2 = t451;
    *(uint8_t*)0x7fff001fede1 = t452;
    *(uint64_t*)0x7fff001fede0 = v2947;

    // 0x142a19c2a: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t453;
    *(uint8_t*)0x7fff001fed5e = t454;
    *(uint8_t*)0x7fff001fed5d = t455;
    *(uint8_t*)0x7fff001fed5c = t456;
    *(uint8_t*)0x7fff001fed5b = t457;
    *(uint8_t*)0x7fff001fed5a = t458;
    *(uint8_t*)0x7fff001fed59 = t459;
    *(uint64_t*)0x7fff001fed58 = v2960;

    // 0x142a19c79: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t460;
    *(uint8_t*)0x7fff001fedee = t461;
    *(uint8_t*)0x7fff001feded = t462;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint8_t*)0x7fff001fedeb = t464;
    *(uint8_t*)0x7fff001fedea = t465;
    *(uint8_t*)0x7fff001fede9 = t466;
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x142a19c7d: mov qword ptr [r10 + r9], rax
    *(uint8_t*)0x7fff001fed57 = t460;
    *(uint8_t*)0x7fff001fed56 = t461;
    *(uint8_t*)0x7fff001fed55 = t462;
    *(uint8_t*)0x7fff001fed54 = t463;
    *(uint8_t*)0x7fff001fed53 = t464;
    *(uint8_t*)0x7fff001fed52 = t465;
    *(uint8_t*)0x7fff001fed51 = t466;
    *(uint64_t*)0x7fff001fed50 = v2865;

    // 0x142a19d22: mov qword ptr [r10 + r9], r8
    *(uint8_t*)0x7fff001fed57 = t467;
    *(uint8_t*)0x7fff001fed56 = t468;
    *(uint8_t*)0x7fff001fed55 = t469;
    *(uint8_t*)0x7fff001fed54 = t470;
    *(uint8_t*)0x7fff001fed53 = t471;
    *(uint8_t*)0x7fff001fed52 = t472;
    *(uint8_t*)0x7fff001fed51 = t473;
    *(uint64_t*)0x7fff001fed50 = v3109;

    // 0x142a19d78: cmp r14, r10
    *(bytes<0>*)<sym> = 0x797818b77e6b340;

    // 0x142a19d89: mov dword ptr [r10 + r8], ebx
    *(uint32_t*)0x7fff001fed50 = 0x6f68f788;

    // 0x142a19d9a: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t474;
    *(uint8_t*)0x7fff001fed6e = t475;
    *(uint8_t*)0x7fff001fed6d = t476;
    *(uint8_t*)0x7fff001fed6c = t477;
    *(uint8_t*)0x7fff001fed6b = t478;
    *(uint8_t*)0x7fff001fed6a = t479;
    *(uint8_t*)0x7fff001fed69 = t480;
    *(uint64_t*)0x7fff001fed68 = v2945;

    // 0x142a19dc8: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3411;

    // 0x142a19dec: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3311;

    // 0x142a19e2e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7197e580b01c6dae;

    // 0x142a19e59: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3540;

    // 0x142a19e8a: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3409;

    // 0x142a19e9b: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xf8;
    *(uint8_t*)0x7fff001fee1e = 0xbc;
    *(uint8_t*)0x7fff001fee1d = 0x3f;
    *(uint8_t*)0x7fff001fee1c = 0x40;
    *(uint8_t*)0x7fff001fee1b = 0xdc;
    *(uint8_t*)0x7fff001fee1a = 0x23;
    *(uint8_t*)0x7fff001fee19 = 0x5c;
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x142a19f13: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3411;

    // 0x142a19f65: cmp r10, rsi
    *(bytes<0>*)<sym> = v3882;

    // 0x142a19f6e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a19f80: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xb7;
    *(uint8_t*)0x7fff001fed7e = 0x50;
    *(uint8_t*)0x7fff001fed7d = 0x25;
    *(uint8_t*)0x7fff001fed7c = 0xaa;
    *(uint8_t*)0x7fff001fed7b = 0x16;
    *(uint8_t*)0x7fff001fed7a = 0xb4;
    *(uint8_t*)0x7fff001fed79 = 0x1e;
    *(uint64_t*)0x7fff001fed78 = v3957;

    // 0x142a1a0d0: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v4025;

    // 0x142a1a0e8: cmp r14, rax
    *(bytes<0>*)<sym> = t481;

    // 0x142a1a0f3: and eax, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x142a1a0f5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t483;
    *(uint8_t*)0x7fff001fee26 = t484;
    *(uint8_t*)0x7fff001fee25 = t485;
    *(uint8_t*)0x7fff001fee24 = t486;
    *(uint8_t*)0x7fff001fee23 = t487;
    *(uint8_t*)0x7fff001fee22 = t488;
    *(uint8_t*)0x7fff001fee21 = t489;
    *(uint64_t*)0x7fff001fee20 = v4390;

    // 0x142a1a118: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4433;

    // 0x142a1a27a: mov ebx, edi
    *(bytes<0>*)<sym> = t490;

    // 0x142a1a27c: xor ebx, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x142a1a28d: mov r10d, edi
    *(bytes<0>*)<sym> = t490;

    // 0x142a1a2b1: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142a1a398: movzx eax, dil
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x142a1a39c: and eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t494;

    // 0x142a1a3a2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t495;
    *(uint8_t*)0x7fff001fee0e = t496;
    *(uint8_t*)0x7fff001fee0d = t497;
    *(uint8_t*)0x7fff001fee0c = t498;
    *(uint8_t*)0x7fff001fee0b = t499;
    *(uint8_t*)0x7fff001fee0a = t500;
    *(uint8_t*)0x7fff001fee09 = t501;
    *(uint64_t*)0x7fff001fee08 = v5200;

    // 0x142a1a485: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5455;

    // 0x142a1a4d2: cmp r11, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x142a1a4df: movzx ecx, bl
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x142a1a4e2: and r9d, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x142a1a4e8: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t506;
    *(uint8_t*)0x7fff001fee06 = t507;
    *(uint8_t*)0x7fff001fee05 = t508;
    *(uint8_t*)0x7fff001fee04 = t509;
    *(uint8_t*)0x7fff001fee03 = t510;
    *(uint8_t*)0x7fff001fee02 = t511;
    *(uint8_t*)0x7fff001fee01 = t512;
    *(uint64_t*)0x7fff001fee00 = v5565;

    // 0x142a1a536: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = v5679;

    // 0x142a1a5ff: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5908;

    // 0x142a1a649: cmp r14, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x142a1a656: movzx ecx, bl
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x142a1a659: and r12d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x142a1a68b: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v6076;

    // 0x142a1a6d0: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v6018;

    // 0x142a1a6d7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t538;
    *(uint8_t*)0x7fff001fee16 = t539;
    *(uint8_t*)0x7fff001fee15 = t540;
    *(uint8_t*)0x7fff001fee14 = t541;
    *(uint8_t*)0x7fff001fee13 = t542;
    *(uint8_t*)0x7fff001fee12 = t543;
    *(uint8_t*)0x7fff001fee11 = t544;
    *(uint64_t*)0x7fff001fee10 = v6205;

    // 0x142a1a743: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t545;
    *(uint8_t*)0x7fff001feda6 = t546;
    *(uint8_t*)0x7fff001feda5 = t547;
    *(uint8_t*)0x7fff001feda4 = t548;
    *(uint8_t*)0x7fff001feda3 = t549;
    *(uint8_t*)0x7fff001feda2 = t550;
    *(uint8_t*)0x7fff001feda1 = t551;
    *(uint64_t*)0x7fff001feda0 = v6290;

    // 0x142a1a758: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t552;
    *(uint8_t*)0x7fff001fed96 = t553;
    *(uint8_t*)0x7fff001fed95 = t554;
    *(uint8_t*)0x7fff001fed94 = t555;
    *(uint8_t*)0x7fff001fed93 = t556;
    *(uint8_t*)0x7fff001fed92 = t557;
    *(uint8_t*)0x7fff001fed91 = t558;
    *(uint64_t*)0x7fff001fed90 = v6307;

    // 0x142a1a766: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t559;
    *(uint8_t*)0x7fff001fed9e = t560;
    *(uint8_t*)0x7fff001fed9d = t561;
    *(uint8_t*)0x7fff001fed9c = t562;
    *(uint8_t*)0x7fff001fed9b = t563;
    *(uint8_t*)0x7fff001fed9a = t564;
    *(uint8_t*)0x7fff001fed99 = t565;
    *(uint64_t*)0x7fff001fed98 = v6330;

    // 0x142a1a77e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t566;
    *(uint8_t*)0x7fff001fedae = t567;
    *(uint8_t*)0x7fff001fedad = t568;
    *(uint8_t*)0x7fff001fedac = t569;
    *(uint8_t*)0x7fff001fedab = t570;
    *(uint8_t*)0x7fff001fedaa = t571;
    *(uint8_t*)0x7fff001feda9 = t572;
    *(uint64_t*)0x7fff001feda8 = v6355;

    // 0x142a1a7a5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t573;
    *(uint8_t*)0x7fff001fedb6 = t574;
    *(uint8_t*)0x7fff001fedb5 = t575;
    *(uint8_t*)0x7fff001fedb4 = t576;
    *(uint8_t*)0x7fff001fedb3 = t577;
    *(uint8_t*)0x7fff001fedb2 = t578;
    *(uint8_t*)0x7fff001fedb1 = t579;
    *(uint64_t*)0x7fff001fedb0 = v6386;

    // 0x142a1a7c0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t580;
    *(uint8_t*)0x7fff001fedbe = t581;
    *(uint8_t*)0x7fff001fedbd = t582;
    *(uint8_t*)0x7fff001fedbc = t583;
    *(uint8_t*)0x7fff001fedbb = t584;
    *(uint8_t*)0x7fff001fedba = t585;
    *(uint8_t*)0x7fff001fedb9 = t586;
    *(uint64_t*)0x7fff001fedb8 = v6419;

    // 0x142a1a7f3: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t587;
    *(uint8_t*)0x7fff001fedf6 = t588;
    *(uint8_t*)0x7fff001fedf5 = t589;
    *(uint8_t*)0x7fff001fedf4 = t590;
    *(uint8_t*)0x7fff001fedf3 = t591;
    *(uint8_t*)0x7fff001fedf2 = t592;
    *(uint8_t*)0x7fff001fedf1 = t593;
    *(uint64_t*)0x7fff001fedf0 = v6488;

    // 0x142a1a80b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t594;
    *(uint8_t*)0x7fff001fee0e = t595;
    *(uint8_t*)0x7fff001fee0d = t596;
    *(uint8_t*)0x7fff001fee0c = t597;
    *(uint8_t*)0x7fff001fee0b = t598;
    *(uint8_t*)0x7fff001fee0a = t599;
    *(uint8_t*)0x7fff001fee09 = t600;
    *(uint64_t*)0x7fff001fee08 = v6521;

    // 0x142a1a8ac: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t601;
    *(uint8_t*)0x7fff001fee46 = t602;
    *(uint8_t*)0x7fff001fee45 = t603;
    *(uint8_t*)0x7fff001fee44 = t604;
    *(uint8_t*)0x7fff001fee43 = t605;
    *(uint8_t*)0x7fff001fee42 = t606;
    *(uint8_t*)0x7fff001fee41 = t607;
    *(uint64_t*)0x7fff001fee40 = v6718;

    // 0x142a1a8af: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t608;
    *(uint8_t*)0x7fff001fee4e = t609;
    *(uint8_t*)0x7fff001fee4d = t610;
    *(uint8_t*)0x7fff001fee4c = t611;
    *(uint8_t*)0x7fff001fee4b = t612;
    *(uint8_t*)0x7fff001fee4a = t613;
    *(uint8_t*)0x7fff001fee49 = t614;
    *(uint64_t*)0x7fff001fee48 = v6708;

    // 0x142a1a8d1: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v6784;

    // 0x142a1a912: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t622;
    *(uint8_t*)0x7fff001fef96 = t623;
    *(uint8_t*)0x7fff001fef95 = t624;
    *(uint8_t*)0x7fff001fef94 = t625;
    *(uint8_t*)0x7fff001fef93 = t626;
    *(uint8_t*)0x7fff001fef92 = t627;
    *(uint8_t*)0x7fff001fef91 = t628;
    *(uint64_t*)0x7fff001fef90 = v6871;

    // 0x142a1a934: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t629;
    *(uint8_t*)0x7fff001fef9e = t630;
    *(uint8_t*)0x7fff001fef9d = t631;
    *(uint8_t*)0x7fff001fef9c = t632;
    *(uint8_t*)0x7fff001fef9b = t633;
    *(uint8_t*)0x7fff001fef9a = t634;
    *(uint8_t*)0x7fff001fef99 = t635;
    *(uint64_t*)0x7fff001fef98 = v6914;

    // 0x142a1a99f: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t636;
    *(uint8_t*)0x7fff001fefb6 = t637;
    *(uint8_t*)0x7fff001fefb5 = t638;
    *(uint8_t*)0x7fff001fefb4 = t639;
    *(uint8_t*)0x7fff001fefb3 = t640;
    *(uint8_t*)0x7fff001fefb2 = t641;
    *(uint8_t*)0x7fff001fefb1 = t642;
    *(uint64_t*)0x7fff001fefb0 = v7019;

    // 0x142a1a9df: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v7088;

    // 0x142a1a9f0: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xc;
    *(uint8_t*)0x7fff001fefe6 = 0xd;
    *(uint8_t*)0x7fff001fefe5 = 0xd9;
    *(uint8_t*)0x7fff001fefe4 = 0xb1;
    *(uint8_t*)0x7fff001fefe3 = 0xbc;
    *(uint8_t*)0x7fff001fefe2 = 0x9;
    *(uint8_t*)0x7fff001fefe1 = 0x1f;
    *(uint64_t*)0x7fff001fefe0 = v7107;

    // 0x142a1aa04: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xd8;
    *(uint8_t*)0x7fff001fefee = 0xb5;
    *(uint8_t*)0x7fff001fefed = 0x3b;
    *(uint8_t*)0x7fff001fefec = 0x1d;
    *(uint8_t*)0x7fff001fefeb = 0xea;
    *(uint8_t*)0x7fff001fefea = 0x94;
    *(uint8_t*)0x7fff001fefe9 = 0xe1;
    *(uint64_t*)0x7fff001fefe8 = v7122;

    // 0x14044ad48: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x14044ad4d;

    // 0x14044ad55: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x14044ad59;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t650;
    *(uint8_t*)0xb75025aa16b41ec9 = t650;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t651;
    *(uint8_t*)0xb75025aa16b41ec9 = t651;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t652;
    *(uint8_t*)0xb75025aa16b41ec9 = t652;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t653;
    *(uint8_t*)0xb75025aa16b41ec9 = t653;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t654;
    *(uint8_t*)0xb75025aa16b41ec9 = t654;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t655;
    *(uint8_t*)0xb75025aa16b41ec9 = t655;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t656;
    *(uint8_t*)0xb75025aa16b41ec9 = t656;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t657;
    *(uint8_t*)0xb75025aa16b41ec9 = t657;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t658;
    *(uint8_t*)0xb75025aa16b41ec9 = t658;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t659;
    *(uint8_t*)0xb75025aa16b41ec9 = t659;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t660;
    *(uint8_t*)0xb75025aa16b41ec9 = t660;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t661;
    *(uint8_t*)0xb75025aa16b41ec9 = t661;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t662;
    *(uint8_t*)0xb75025aa16b41ec9 = t662;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t663;
    *(uint8_t*)0xb75025aa16b41ec9 = t663;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t664;
    *(uint8_t*)0xb75025aa16b41ec9 = t664;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t665;
    *(uint8_t*)0xb75025aa16b41ec9 = t665;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t666;
    *(uint8_t*)0xb75025aa16b41ec9 = t666;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t667;
    *(uint8_t*)0xb75025aa16b41ec9 = t667;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t668;
    *(uint8_t*)0xb75025aa16b41ec9 = t668;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t669;
    *(uint8_t*)0xb75025aa16b41ec9 = t669;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t670;
    *(uint8_t*)0xb75025aa16b41ec9 = t670;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t671;
    *(uint8_t*)0xb75025aa16b41ec9 = t671;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t672;
    *(uint8_t*)0xb75025aa16b41ec9 = t672;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t673;
    *(uint8_t*)0xb75025aa16b41ec9 = t673;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t674;
    *(uint8_t*)0xb75025aa16b41ec9 = t674;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t675;
    *(uint8_t*)0xb75025aa16b41ec9 = t675;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t676;
    *(uint8_t*)0xb75025aa16b41ec9 = t676;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t677;
    *(uint8_t*)0xb75025aa16b41ec9 = t677;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t678;
    *(uint8_t*)0xb75025aa16b41ec9 = t678;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t679;
    *(uint8_t*)0xb75025aa16b41ec9 = t679;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t680;
    *(uint8_t*)0xb75025aa16b41ec9 = t680;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t681;
    *(uint8_t*)0xb75025aa16b41ec9 = t681;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t682;
    *(uint8_t*)0xb75025aa16b41ec9 = t682;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t683;
    *(uint8_t*)0xb75025aa16b41ec9 = t683;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t684;
    *(uint8_t*)0xb75025aa16b41ec9 = t684;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t685;
    *(uint8_t*)0xb75025aa16b41ec9 = t685;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t686;
    *(uint8_t*)0xb75025aa16b41ec9 = t686;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t687;
    *(uint8_t*)0xb75025aa16b41ec9 = t687;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t688;
    *(uint8_t*)0xb75025aa16b41ec9 = t688;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t689;
    *(uint8_t*)0xb75025aa16b41ec9 = t689;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t690;
    *(uint8_t*)0xb75025aa16b41ec9 = t690;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t691;
    *(uint8_t*)0xb75025aa16b41ec9 = t691;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t692;
    *(uint8_t*)0xb75025aa16b41ec9 = t692;
```
