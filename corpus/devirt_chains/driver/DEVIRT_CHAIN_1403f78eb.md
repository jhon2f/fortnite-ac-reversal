# Devirtualized pseudocode — chain driver_1403f78eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f78eb` |
| seed | `0x92a3afc05ac9b29a` |
| insns_emulated | `4000` |
| expected_insns | `1552` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140aa83b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3300 |
| raw mem_writes | 5319 |
| stmts after lifting | 8619 |
| constant-only writes before fold | 5595 |
| constant-only writes after fold  | 5595 |
| byte-stores coalesced | 574 |
| stmts killed by DCE | 4333 |
| CSE duplicate RHS avoided | 105 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fea88
   rip = 0x140aa83b3
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2792)
    t2 = (v2792 >> 0x21)
    t3 = zext<?>(v2925)
    t4 = zext<?>(v2930)
    t5 = zext<?>(v2963)
    t6 = (v2971 >> 0x1e)
    t7 = (v2980 >> 0x1d)
    t8 = zext<?>(v3023)
    t9 = concat(0x0, (((~(v3041) & ~(v3045)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3066)
   t11 = (v3085 << 0x1e)
   t12 = (v2964 | v3097)
   t13 = (v2807 >> 0x3b)
   t14 = zext<?>(v3157)
   t15 = zext<?>(v3165)
   t16 = (v3134 >> 0x3c)
   t17 = concat(0x0, (((~(v3182) & ~(v3186)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3190)
   t19 = concat(extract<63:8>(v3191), ((v3204 == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((((~(v3041) & ~(v3045)) == 1) ? 0x1 : 0x0) & ((v3204 == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, (((((~(v3041) & ~(v3045)) == 1) ? 0x1 : 0x0) & ((v3204 == 1) ? 0x1 : 0x0)) | (((~(v3182) & ~(v3186)) == 1) ? 0x1 : 0x0)))
   t22 = concat(0x0, extract<7:0>(v3173))
   t23 = concat(0x0, (extract<7:0>(v3173) + (((((~(v3041) & ~(v3045)) == 1) ? 0x1 : 0x0) & ((v3204 == 1) ? 0x1 : 0x0)) | (((~(v3182) & ~(v3186)) == 1) ? 0x1 : 0x0))))
   t24 = zext<?>(v3321)
   t25 = (v3322 << 0x3c)
   t26 = (v3104 & v3331)
   t27 = (v3333 | v3324)
   t28 = (v3412 - v3340)
   t29 = (v3404 ^ v2053)
   t30 = (v3585 - v3268)
   t31 = (v3589 - v3576)
   t32 = (v3605 + v3597)
   t33 = (v3576 + v3268)
   t34 = (v3778 >> 0x28)
   t35 = (0xc + v3268)
   t36 = (v3798 & v3800)
   t37 = zext<?>(v3817)
   t38 = zext<?>(v3820)
   t39 = (v3821 << 0x28)
   t40 = (v3842 | v3802)
   t41 = (v3856 - v3849)
   t42 = (v3849 - v3587)
   t43 = (v3874 * v3559)
   t44 = zext<?>(v3880)
   t45 = zext<?>(v3883)
   t46 = zext<?>(v3893)
   t47 = zext<?>(v3898)
   t48 = concat(extract<63:16>(v3884), (extract<15:0>(v3883) + zext<?>(v3908)))
   t49 = zext<?>(v3922)
   t50 = zext<?>(v3930)
   t51 = zext<?>(v3938)
   t52 = zext<?>(v3957)
   t53 = zext<?>(v3960)
   t54 = concat(extract<63:8>(v3968), (extract<7:0>(v3960) ^ extract<7:0>(v3938)))
   t55 = concat(extract<63:8>(v3968), ((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)))
   t56 = concat(extract<63:8>(v3968), (((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938)))
   t57 = zext<?>(v3991)
   t58 = (v3996 ^ v3994)
   t59 = (v3998 * v3994)
   t60 = (v4009 >> 0x3c)
   t61 = (v4018 >> 0x20)
   t62 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t63 = (v4036 ^ v4034)
   t64 = (v4038 * v4034)
   t65 = (v4049 >> 0x3c)
   t66 = (v4058 >> 0x20)
   t67 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t68 = (v4027 ^ v4005)
   t69 = (v4074 * v3994)
   t70 = (v4067 ^ v4045)
   t71 = (v4085 * v4034)
   t72 = (v4081 ^ v4092)
   t73 = (v4103 ^ v4096)
   t74 = (v4114 ^ v4112)
   t75 = (v4116 * v4112)
   t76 = (v4127 >> 0x3c)
   t77 = (v4136 >> 0x20)
   t78 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t79 = (v4145 ^ v4123)
   t80 = (v4152 * v4112)
   t81 = (v4159 ^ v4092)
   t82 = (v4170 ^ v4163)
   t83 = (v4181 ^ v4179)
   t84 = (v4183 * v4179)
   t85 = (v4194 >> 0x3c)
   t86 = (v4203 >> 0x20)
   t87 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
   t88 = (v4172 | v4105)
   t89 = (v4212 ^ v4190)
   t90 = (v4226 * v4179)
   t91 = (v4233 ^ v4092)
   t92 = (v4244 ^ v4237)
   t93 = (v4246 | v4219)
   t94 = concat(extract<63:8>(v3968), ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938))))
   t95 = concat(extract<63:8>(v4253), ((v4258 == 0) ? 0x1 : 0x0))
   t96 = concat(extract<63:8>(v4253), (((v4258 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938)))))
   t97 = concat(extract<63:8>(v4271), (extract<7:0>(v3960) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938))))))
   t98 = concat(extract<63:8>(v4271), ((extract<7:0>(v3960) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938))))) & extract<7:0>(v3960)))
   t99 = concat(extract<63:8>(v4271), (((extract<7:0>(v3960) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938))))) & extract<7:0>(v3960)) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938))))))
  t100 = zext<?>(v4295)
  t101 = (v3858 * v4296)
  t102 = (v4309 + v3866)
  t103 = concat(extract<63:8>(v4271), 0x1)
  t104 = concat(extract<63:8>(v4271), 0x0)
  t105 = concat(extract<63:8>(v4271), 0x7)
  t106 = (v5269 * v5323)
  t107 = (v5339 + v5325)
  t108 = (v5379 & v5381)
  t109 = zext<?>(v5407)
  t110 = (v5408 << 0x28)
  t111 = (v5416 | v5383)
  t112 = (v5430 - v5423)
  t113 = (v5361 + v5440)
  t114 = (v5423 - v5442)
  t115 = (v5458 + v5450)
  t116 = (v5432 * v5323)
  t117 = (v5460 + v5468)
  t118 = zext<?>(v5495)
  t119 = zext<?>(v5498)
  t120 = concat(extract<63:8>(v5516), (extract<7:0>(v5498) & 0xe1))
  t121 = zext<?>(v5525)
  t122 = zext<?>(v5530)
  t123 = concat(extract<63:8>(v5526), (extract<7:0>((v5499 + v5514)) - extract<7:0>((v5518 + v5518))))
  t124 = concat(extract<63:8>(v5528), (extract<7:0>((v5499 + v5514)) & 0x1f))
  t125 = concat(extract<63:8>(v5499), (extract<7:0>(v5498) >> 0x5))
  t126 = concat(extract<63:8>(v5516), ((extract<7:0>(v5498) & 0xe1) >> 0x4))
  t127 = concat(extract<63:8>(v5499), (((extract<7:0>(v5498) >> 0x5) + 0x7) + zext<?>(v5591)))
  t128 = concat(extract<63:8>(v5526), ((extract<7:0>((v5499 + v5514)) - extract<7:0>((v5518 + v5518))) & 0x1f))
  t129 = concat(extract<63:8>(v5499), ((((extract<7:0>(v5498) >> 0x5) + 0x7) + zext<?>(v5591)) - (((extract<7:0>(v5498) & 0xe1) >> 0x4) + zext<?>(v5614))))
  t130 = concat(extract<63:8>(v5499), (((((extract<7:0>(v5498) >> 0x5) + 0x7) + zext<?>(v5591)) - (((extract<7:0>(v5498) & 0xe1) >> 0x4) + zext<?>(v5614))) << 0x5))
  t131 = concat(extract<63:8>(v5526), (((extract<7:0>((v5499 + v5514)) - extract<7:0>((v5518 + v5518))) & 0x1f) - 0xbf))
  t132 = concat(extract<63:8>(v5526), ((((extract<7:0>((v5499 + v5514)) - extract<7:0>((v5518 + v5518))) & 0x1f) - 0xbf) + (((((extract<7:0>(v5498) >> 0x5) + 0x7) + zext<?>(v5591)) - (((extract<7:0>(v5498) & 0xe1) >> 0x4) + zext<?>(v5614))) << 0x5)))
  t133 = concat(extract<63:8>(v5526), (((((extract<7:0>((v5499 + v5514)) - extract<7:0>((v5518 + v5518))) & 0x1f) - 0xbf) + (((((extract<7:0>(v5498) >> 0x5) + 0x7) + zext<?>(v5591)) - (((extract<7:0>(v5498) & 0xe1) >> 0x4) + zext<?>(v5614))) << 0x5)) + 0xbd))
  t134 = concat(extract<63:16>(v5526), 0x0)
  t135 = concat(extract<63:8>(v5661), 0xbf)
  t136 = concat(extract<63:8>(v5661), 0x2)
  t137 = (0x8 + v5440)
  t138 = (v5888 & v5892)
  t139 = zext<?>(v5911)
  t140 = (v5912 << 0x28)
  t141 = (v5927 | v5894)
  t142 = (v5941 - v5934)
  t143 = (v5934 - v5329)
  t144 = (v5943 * v5959)
  t145 = (v5961 + v5951)
  t146 = (v6329 - v5329)
  t147 = (v6341 - v5890)
  t148 = concat(extract<63:8>(v5890), 0x1)
  t149 = concat(extract<63:8>(v5890), (0x1 | v4294))
  t150 = zext<?>(v6397)
  t151 = (v6398 * v6343)
  t152 = (v6400 + v6331)
  t153 = (v6516 * v6509)
  t154 = (v6499 * v6509)
  t155 = (v6518 + v6455)
  t156 = (v6522 + v6455)
  t157 = concat(extract<63:8>(v8028), 0x0)
  t158 = concat(extract<63:8>(v8028), 0x1)
  t159 = (v8557 - v8555)
  t160 = (v8681 - v8683)
  t161 = (v8674 - v8683)
  t162 = (v8713 + v8705)
  t163 = (v8865 * v8867)
  t164 = (v8886 * v8884)
  t165 = (v8888 + v8869)
  t166 = (v8880 * v8863)
  t167 = (v8904 * v8867)
  t168 = (v8906 * v8884)
  t169 = (v8908 + v8900)
  t170 = (v8912 + v8900)
  t171 = concat(extract<63:8>(v9257), (v4294 ^ 0x1))
  t172 = concat(extract<63:8>(v9257), ((v4294 ^ 0x1) | 0x1))
  t173 = zext<?>(v9274)
  t174 = (v10127 - v10129)
  t175 = (v10155 - v10143)
  t176 = (v10273 * v10125)
  t177 = (v10263 - v10173)
  t178 = (v10269 - v10173)
  t179 = (v10301 - v10173)
  t180 = (v10275 - v10173)
  t181 = zext<?>(v11619)
  t182 = zext<?>(v11696)
  t183 = zext<?>(v11773)
  t184 = zext<?>(v11926)
  t185 = zext<?>(v12155)
  t186 = zext<?>(v12194)
  t187 = zext<?>(v12271)
  t188 = zext<?>(v12386)
  t189 = zext<?>(v12425)
  t190 = zext<?>(v12464)
  t191 = ((v12813 == 0) ? v12806 : v12815)
  t192 = ((v12813 == 0) ? v12819 : v12692)
  t193 = ((v12813 == 1) ? v12836 : v12834)
  t194 = ((v12813 == 1) ? v12836 : v12840)
  t195 = ((v12813 == 0) ? v12690 : v12686)
  t196 = ((v12813 == 0) ? v12848 : v12688)
  t197 = ((v12813 == 1) ? v12690 : v12852)
  t198 = ((v12868 == 1) ? v12667 : v12856)
  t199 = (v12819 ^ v12872)
  t200 = ((v12886 == 1) ? v12633 : v12888)
  t201 = ((v12886 == 1) ? v12637 : v12633)
  t202 = ((v12886 == 1) ? v12650 : v12874)
  t203 = ((v12908 == 1) ? v12872 : v12896)
  t204 = ((v12917 == 1) ? v12921 : v12919)
  t205 = zext<?>(v13279)
  t206 = zext<?>(v13370)
  t207 = zext<?>(v13401)
  t208 = zext<?>(v13432)
  t209 = zext<?>(v13523)
  t210 = zext<?>(v13584)
  t211 = zext<?>(v13615)
  t212 = zext<?>(v13796)
  t213 = zext<?>(v13917)
  t214 = zext<?>(v13978)
  t215 = zext<?>(v14039)
  t216 = (v14932 - v14928)
  t217 = concat(extract<63:8>(v14539), 0x0)
  t218 = zext<?>(v15198)
  t219 = concat(extract<63:8>(v15199), 0x1)
  t220 = (v16052 - v16054)
  t221 = (v16025 - v16054)
  t222 = (v16068 - v16064)
  t223 = (v16084 + v16076)
  t224 = (v16086 + v16094)
  t225 = (v16056 - v16064)
  t226 = (v16064 + v16054)
  t227 = (v16114 + v16116)
  t228 = (v16106 - v16116)
  t229 = zext<?>(v20022)
  t230 = zext<?>(v20025)
  t231 = zext<?>(v20035)
  t232 = zext<?>(v20050)
  t233 = zext<?>(v20053)
  t234 = zext<?>(v20061)
  t235 = zext<?>(v20076)
  t236 = zext<?>(v20088)
  t237 = zext<?>(v20096)
  t238 = zext<?>(v20108)
  t239 = zext<?>(v20117)
  t240 = zext<?>(v20133)
  t241 = zext<?>(v20141)
  t242 = zext<?>(v20269)
  t243 = zext<?>(v20297)
  t244 = zext<?>(v20320)
  t245 = zext<?>(v20335)
  t246 = zext<?>(v20347)
  t247 = zext<?>(v20355)
  t248 = zext<?>(v20364)
  t249 = zext<?>(v20373)
  t250 = zext<?>(v20382)
  t251 = zext<?>(v20385)
  t252 = zext<?>(v20398)
  t253 = zext<?>(v20406)
  t254 = zext<?>(v20414)
  t255 = zext<?>(v20455)
  t256 = zext<?>(v20476)
  t257 = zext<?>(v20511)
  t258 = concat(0x0, (((~(v20544) & ~(v20548)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v20560)
  t260 = zext<?>(v20571)
  t261 = zext<?>(v20630)
  t262 = concat(extract<63:16>(v20653), (extract<15:0>(v20560) + zext<?>(v20647)))
  t263 = zext<?>(v20663)
  t264 = zext<?>(v20672)
  t265 = concat(0x0, (((~(v20689) & ~(v20693)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v20697)
  t267 = zext<?>(v20708)
  t268 = zext<?>(v20717)
  t269 = zext<?>(v20728)
  t270 = zext<?>(v20736)
  t271 = zext<?>(v20744)
  t272 = zext<?>(v20752)
  t273 = concat(0x0, (((~(v20796) & ~(v20800)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v20806)
  t275 = concat(0x0, ((v20821 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v20825)
  t277 = zext<?>(v20833)
  t278 = zext<?>(v20841)
  t279 = zext<?>(v20846)
  t280 = zext<?>(v20851)
  t281 = (v20860 >> 0x1a)
  t282 = zext<?>(v20871)
  t283 = zext<?>(v20883)
  t284 = zext<?>(v20893)
  t285 = zext<?>(v20903)
  t286 = zext<?>(v20911)
  t287 = concat(0x0, (((~(v20927) & ~(v20931)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v20935)
  t289 = zext<?>(v20944)
  t290 = zext<?>(v20953)
  t291 = zext<?>(v20970)
  t292 = zext<?>(v20979)
  t293 = zext<?>(v20993)
  t294 = zext<?>(v21001)
  t295 = zext<?>(v21052)
  t296 = zext<?>(v21151)
  t297 = concat(0x0, (((~(v21168) & ~(v21172)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v21183)
  t299 = concat(extract<63:16>(v21184), (extract<15:0>(v20695) | extract<15:0>(v20672)))
  t300 = concat(0x0, ((v21191 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v21195)
  t302 = zext<?>(v21203)
  t303 = zext<?>(v21225)
  t304 = concat(extract<63:16>(v21141), (extract<15:0>(v21052) + zext<?>(v21213)))
  t305 = zext<?>(v21236)
  t306 = zext<?>(v21245)
  t307 = zext<?>(v21255)
  t308 = zext<?>(v21263)
  t309 = zext<?>(v21266)
  t310 = (v23094 & v23090)
  t311 = (v23096 | v23103)
  t312 = (v23142 * v23105)
  t313 = zext<?>(v23175)
  t314 = zext<?>(v23178)
  t315 = zext<?>(v23186)
  t316 = (v23222 * v23187)
  t317 = (v23259 + v23242)
  t318 = (v23263 + v23162)
  t319 = zext<?>(v23489)
  t320 = zext<?>(v23494)
  t321 = zext<?>(v23502)
  t322 = zext<?>(v23505)
  t323 = (v23513 >> 0x18)
  t324 = zext<?>(v23535)
  t325 = zext<?>(v23538)
  t326 = zext<?>(v23554)
  t327 = (v23555 << 0x18)
  t328 = (v23565 | v23506)
  t329 = zext<?>(v23579)
  t330 = (v23515 >> 0x30)
  t331 = zext<?>(v23613)
  t332 = concat(extract<63:16>(v23614), (extract<15:0>(v23587) + zext<?>(v23607)))
  t333 = zext<?>(v23625)
  t334 = (v23626 << 0x30)
  t335 = (v23572 & v23635)
  t336 = (v23637 | v23628)
  t337 = (v23662 - v23644)
  t338 = (v23687 - v23644)
  t339 = (v23689 - v23672)
  t340 = zext<?>(v24046)
  t341 = zext<?>(v24054)
  t342 = zext<?>(v24065)
  t343 = zext<?>(v24076)
  t344 = zext<?>(v24215)
  t345 = zext<?>(v24230)
  t346 = zext<?>(v24245)
  t347 = zext<?>(v24264)
  t348 = zext<?>(v24279)
  t349 = zext<?>(v24294)
  t350 = extract<63:56>(v2048)
  t351 = extract<55:48>(v2048)
  t352 = extract<47:40>(v2048)
  t353 = extract<39:32>(v2048)
  t354 = extract<31:24>(v2048)
  t355 = extract<23:16>(v2048)
  t356 = extract<15:8>(v2048)
  t357 = extract<63:56>(v2050)
  t358 = extract<55:48>(v2050)
  t359 = extract<47:40>(v2050)
  t360 = extract<39:32>(v2050)
  t361 = extract<31:24>(v2050)
  t362 = extract<23:16>(v2050)
  t363 = extract<15:8>(v2050)
  t364 = extract<63:56>(v2054)
  t365 = extract<55:48>(v2054)
  t366 = extract<47:40>(v2054)
  t367 = extract<39:32>(v2054)
  t368 = extract<31:24>(v2054)
  t369 = extract<23:16>(v2054)
  t370 = extract<15:8>(v2054)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2056)
  t379 = extract<55:48>(v2056)
  t380 = extract<47:40>(v2056)
  t381 = extract<39:32>(v2056)
  t382 = extract<31:24>(v2056)
  t383 = extract<23:16>(v2056)
  t384 = extract<15:8>(v2056)
  t385 = extract<63:56>(v2051)
  t386 = extract<55:48>(v2051)
  t387 = extract<47:40>(v2051)
  t388 = extract<39:32>(v2051)
  t389 = extract<31:24>(v2051)
  t390 = extract<23:16>(v2051)
  t391 = extract<15:8>(v2051)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2055)
  t400 = extract<55:48>(v2055)
  t401 = extract<47:40>(v2055)
  t402 = extract<39:32>(v2055)
  t403 = extract<31:24>(v2055)
  t404 = extract<23:16>(v2055)
  t405 = extract<15:8>(v2055)
  t406 = extract<63:56>(v2057)
  t407 = extract<55:48>(v2057)
  t408 = extract<47:40>(v2057)
  t409 = extract<39:32>(v2057)
  t410 = extract<31:24>(v2057)
  t411 = extract<23:16>(v2057)
  t412 = extract<15:8>(v2057)
  t413 = extract<63:56>(v2403)
  t414 = extract<55:48>(v2403)
  t415 = extract<47:40>(v2403)
  t416 = extract<39:32>(v2403)
  t417 = extract<31:24>(v2403)
  t418 = extract<23:16>(v2403)
  t419 = extract<15:8>(v2403)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2049)
  t428 = extract<55:48>(v2049)
  t429 = extract<47:40>(v2049)
  t430 = extract<39:32>(v2049)
  t431 = extract<31:24>(v2049)
  t432 = extract<23:16>(v2049)
  t433 = extract<15:8>(v2049)
  t434 = extract<63:56>(v2792)
  t435 = extract<55:48>(v2792)
  t436 = extract<47:40>(v2792)
  t437 = extract<39:32>(v2792)
  t438 = extract<31:24>(v2792)
  t439 = extract<23:16>(v2792)
  t440 = extract<15:8>(v2792)
  t441 = extract<31:0>(v2807)
  t442 = (v2925 & 0x3fffffff)
  t443 = extract<31:0>(v2973)
  t444 = -(v2930)
  t445 = (v3023 + extract<31:0>(v3047))
  t446 = (v3066 & 0x3fffffff)
  t447 = -(v3157)
  t448 = (extract<31:0>(v2973) + extract<31:0>(v3047))
  t449 = (v3190 & 0x3fffffff)
  t450 = (extract<7:0>(v3173) + (((((~(v3041) & ~(v3045)) == 1) ? 0x1 : 0x0) & ((v3204 == 1) ? 0x1 : 0x0)) | (((~(v3182) & ~(v3186)) == 1) ? 0x1 : 0x0)))
  t451 = zext<?>(v3320)
  t452 = extract<63:56>(v3450)
  t453 = extract<55:48>(v3450)
  t454 = extract<47:40>(v3450)
  t455 = extract<39:32>(v3450)
  t456 = extract<31:24>(v3450)
  t457 = extract<23:16>(v3450)
  t458 = extract<15:8>(v3450)
  t459 = extract<63:56>(v3468)
  t460 = extract<55:48>(v3468)
  t461 = extract<47:40>(v3468)
  t462 = extract<39:32>(v3468)
  t463 = extract<31:24>(v3468)
  t464 = extract<23:16>(v3468)
  t465 = extract<15:8>(v3468)
  t466 = extract<63:56>(v3481)
  t467 = extract<55:48>(v3481)
  t468 = extract<47:40>(v3481)
  t469 = extract<39:32>(v3481)
  t470 = extract<31:24>(v3481)
  t471 = extract<23:16>(v3481)
  t472 = extract<15:8>(v3481)
  t473 = extract<63:56>(v3546)
  t474 = extract<55:48>(v3546)
  t475 = extract<47:40>(v3546)
  t476 = extract<39:32>(v3546)
  t477 = extract<31:24>(v3546)
  t478 = extract<23:16>(v3546)
  t479 = extract<15:8>(v3546)
  t480 = extract<63:56>(v3559)
  t481 = extract<55:48>(v3559)
  t482 = extract<47:40>(v3559)
  t483 = extract<39:32>(v3559)
  t484 = extract<31:24>(v3559)
  t485 = extract<23:16>(v3559)
  t486 = extract<15:8>(v3559)
  t487 = extract<63:56>(v3268)
  t488 = extract<55:48>(v3268)
  t489 = extract<47:40>(v3268)
  t490 = extract<39:32>(v3268)
  t491 = extract<31:24>(v3268)
  t492 = extract<23:16>(v3268)
  t493 = extract<15:8>(v3268)
  t494 = extract<63:56>(v3780)
  t495 = extract<55:48>(v3780)
  t496 = extract<47:40>(v3780)
  t497 = extract<39:32>(v3780)
  t498 = extract<31:24>(v3780)
  t499 = extract<23:16>(v3780)
  t500 = extract<15:8>(v3780)
  t501 = (v3802 - 0xc)
  t502 = extract<31:0>(v3780)
  t503 = (v3817 + zext<?>(v3811))
  t504 = extract<31:0>(v3876)
  t505 = (v3880 >> 0x12)
  t506 = extract<31:0>((v3876 + v3891))
  t507 = (v3893 & 0x3ffff)
  t508 = (v3898 - 0x38001)
  t509 = (extract<31:0>(v3914) - 0x1)
  t510 = (v3922 >> 0xd)
  t511 = (v3930 & 0x1)
  t512 = extract<63:56>(v3876)
  t513 = extract<55:48>(v3876)
  t514 = extract<47:40>(v3876)
  t515 = extract<39:32>(v3876)
  t516 = extract<31:24>(v3876)
  t517 = extract<23:16>(v3876)
  t518 = extract<15:8>(v3876)
  t519 = (v3957 >> 0x1f)
  t520 = (((extract<7:0>(v3960) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938))))) & extract<7:0>(v3960)) ^ (((v4258 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3960) ^ extract<7:0>(v3938)) & extract<7:0>(v3960)) ^ extract<7:0>(v3938)))))
  t521 = zext<?>(v4294)
  t522 = extract<63:56>(v4296)
  t523 = extract<55:48>(v4296)
  t524 = extract<47:40>(v4296)
  t525 = extract<39:32>(v4296)
  t526 = extract<31:24>(v4295)
  t527 = extract<23:16>(v4295)
  t528 = extract<15:8>(v4295)
  t529 = (v5383 - v3992)
  t530 = zext<?>(v5401)
  t531 = extract<31:0>((v5493 * 0x8))
  t532 = (0xf3ae7ce1 >> (zext<32>(extract<7:0>((v5493 * 0x8))) & 0x1f))
  t533 = extract<31:0>((v5499 + v5514))
  t534 = extract<31:0>((v5518 + v5518))
  t535 = ((extract<7:0>((v5499 + v5514)) & 0x1f) - 0x1)
  t536 = ((extract<7:0>((v5499 + v5514)) & 0x1f) - ((extract<7:0>((v5499 + v5514)) - extract<7:0>((v5518 + v5518))) & 0x1f))
  t537 = (v5894 - 0x8)
  t538 = (extract<31:0>(v5909) + zext<?>(v5903))
  t539 = (0x1 | v4294)
  t540 = zext<?>(v6396)
  t541 = extract<63:56>(v8653)
  t542 = extract<55:48>(v8653)
  t543 = extract<47:40>(v8653)
  t544 = extract<39:32>(v8653)
  t545 = extract<31:24>(v8653)
  t546 = extract<23:16>(v8653)
  t547 = extract<15:8>(v8653)
  t548 = extract<63:56>(v8819)
  t549 = extract<55:48>(v8819)
  t550 = extract<47:40>(v8819)
  t551 = extract<39:32>(v8819)
  t552 = extract<31:24>(v8819)
  t553 = extract<23:16>(v8819)
  t554 = extract<15:8>(v8819)
  t555 = extract<63:56>(v8999)
  t556 = extract<55:48>(v8999)
  t557 = extract<47:40>(v8999)
  t558 = extract<39:32>(v8999)
  t559 = extract<31:24>(v8999)
  t560 = extract<23:16>(v8999)
  t561 = extract<15:8>(v8999)
  t562 = ((v4294 ^ 0x1) | 0x1)
  t563 = zext<?>(v9273)
  t564 = extract<63:56>(v9691)
  t565 = extract<55:48>(v9691)
  t566 = extract<47:40>(v9691)
  t567 = extract<39:32>(v9691)
  t568 = extract<31:24>(v9691)
  t569 = extract<23:16>(v9691)
  t570 = extract<15:8>(v9691)
  t571 = extract<63:56>(v9704)
  t572 = extract<55:48>(v9704)
  t573 = extract<47:40>(v9704)
  t574 = extract<39:32>(v9704)
  t575 = extract<31:24>(v9704)
  t576 = extract<23:16>(v9704)
  t577 = extract<15:8>(v9704)
  t578 = extract<63:56>(v9717)
  t579 = extract<55:48>(v9717)
  t580 = extract<47:40>(v9717)
  t581 = extract<39:32>(v9717)
  t582 = extract<31:24>(v9717)
  t583 = extract<23:16>(v9717)
  t584 = extract<15:8>(v9717)
  t585 = extract<63:56>(v10435)
  t586 = extract<55:48>(v10435)
  t587 = extract<47:40>(v10435)
  t588 = extract<39:32>(v10435)
  t589 = extract<31:24>(v10435)
  t590 = extract<23:16>(v10435)
  t591 = extract<15:8>(v10435)
  t592 = extract<63:56>(v10839)
  t593 = extract<55:48>(v10839)
  t594 = extract<47:40>(v10839)
  t595 = extract<39:32>(v10839)
  t596 = extract<31:24>(v10839)
  t597 = extract<23:16>(v10839)
  t598 = extract<15:8>(v10839)
  t599 = extract<63:56>(v10845)
  t600 = extract<55:48>(v10845)
  t601 = extract<47:40>(v10845)
  t602 = extract<39:32>(v10845)
  t603 = extract<31:24>(v10845)
  t604 = extract<23:16>(v10845)
  t605 = extract<15:8>(v10845)
  t606 = extract<63:56>(v10851)
  t607 = extract<55:48>(v10851)
  t608 = extract<47:40>(v10851)
  t609 = extract<39:32>(v10851)
  t610 = extract<31:24>(v10851)
  t611 = extract<23:16>(v10851)
  t612 = extract<15:8>(v10851)
  t613 = extract<63:56>(v10859)
  t614 = extract<55:48>(v10859)
  t615 = extract<47:40>(v10859)
  t616 = extract<39:32>(v10859)
  t617 = extract<31:24>(v10859)
  t618 = extract<23:16>(v10859)
  t619 = extract<15:8>(v10859)
  t620 = extract<63:56>(v10889)
  t621 = extract<55:48>(v10889)
  t622 = extract<47:40>(v10889)
  t623 = extract<39:32>(v10889)
  t624 = extract<31:24>(v10889)
  t625 = extract<23:16>(v10889)
  t626 = extract<15:8>(v10889)
  t627 = extract<63:56>(v10869)
  t628 = extract<55:48>(v10869)
  t629 = extract<47:40>(v10869)
  t630 = extract<39:32>(v10869)
  t631 = extract<31:24>(v10869)
  t632 = extract<23:16>(v10869)
  t633 = extract<15:8>(v10869)
  t634 = extract<63:56>(v10873)
  t635 = extract<55:48>(v10873)
  t636 = extract<47:40>(v10873)
  t637 = extract<39:32>(v10873)
  t638 = extract<31:24>(v10873)
  t639 = extract<23:16>(v10873)
  t640 = extract<15:8>(v10873)
  t641 = extract<63:56>(v10875)
  t642 = extract<55:48>(v10875)
  t643 = extract<47:40>(v10875)
  t644 = extract<39:32>(v10875)
  t645 = extract<31:24>(v10875)
  t646 = extract<23:16>(v10875)
  t647 = extract<15:8>(v10875)
  t648 = extract<63:56>(v10881)
  t649 = extract<55:48>(v10881)
  t650 = extract<47:40>(v10881)
  t651 = extract<39:32>(v10881)
  t652 = extract<31:24>(v10881)
  t653 = extract<23:16>(v10881)
  t654 = extract<15:8>(v10881)
  t655 = extract<63:56>(v11261)
  t656 = extract<55:48>(v11261)
  t657 = extract<47:40>(v11261)
  t658 = extract<39:32>(v11261)
  t659 = extract<31:24>(v11261)
  t660 = extract<23:16>(v11261)
  t661 = extract<15:8>(v11261)
  t662 = extract<63:56>(v10891)
  t663 = extract<55:48>(v10891)
  t664 = extract<47:40>(v10891)
  t665 = extract<39:32>(v10891)
  t666 = extract<31:24>(v10891)
  t667 = extract<23:16>(v10891)
  t668 = extract<15:8>(v10891)
  t669 = extract<63:56>(v10895)
  t670 = extract<55:48>(v10895)
  t671 = extract<47:40>(v10895)
  t672 = extract<39:32>(v10895)
  t673 = extract<31:24>(v10895)
  t674 = extract<23:16>(v10895)
  t675 = extract<15:8>(v10895)
  t676 = concat(v10952, v10953, v10954, v10955, v10956, v10957, v10958, v10959, v10933, v10934, v10935, v10936, v10937, v10938, v10939, v10940)
  t677 = concat(v10982, v10983, v10984, v10985, v10986, v10987, v10988, v10989, v10963, v10964, v10965, v10966, v10967, v10968, v10969, v10970)
  t678 = concat(v11023, v11024, v11025, v11026, v11027, v11028, v11029, v11030, v11012, v11013, v11014, v11015, v11016, v11017, v11018, v11019)
  t679 = concat(v11129, v11130, v11131, v11132, v11133, v11134, v11135, v11136, v11091, v11092, v11093, v11094, v11095, v11096, v11097, v11098)
  t680 = concat(v11319, v11320, v11321, v11322, v11323, v11324, v11325, v11326, v11308, v11309, v11310, v11311, v11312, v11313, v11314, v11315)
  t681 = concat(v11341, v11342, v11343, v11344, v11345, v11346, v11347, v11348, v11330, v11331, v11332, v11333, v11334, v11335, v11336, v11337)
  t682 = concat(v11382, v11383, v11384, v11385, v11386, v11387, v11388, v11389, v11363, v11364, v11365, v11366, v11367, v11368, v11369, v11370)
  t683 = concat(v11442, v11443, v11444, v11445, v11446, v11447, v11448, v11449, v11423, v11424, v11425, v11426, v11427, v11428, v11429, v11430)
  t684 = concat(v11472, v11473, v11474, v11475, v11476, v11477, v11478, v11479, v11453, v11454, v11455, v11456, v11457, v11458, v11459, v11460)
  t685 = concat(v11483, v11484, v11485, v11486, v11487, v11488, v11489, v11490, v11464, v11465, v11466, v11467, v11468, v11469, v11470, v11471)
  t686 = extract<63:56>(v12620)
  t687 = extract<55:48>(v12620)
  t688 = extract<47:40>(v12620)
  t689 = extract<39:32>(v12620)
  t690 = extract<31:24>(v12620)
  t691 = extract<23:16>(v12620)
  t692 = extract<15:8>(v12620)
  t693 = extract<63:56>(v12637)
  t694 = extract<55:48>(v12637)
  t695 = extract<47:40>(v12637)
  t696 = extract<39:32>(v12637)
  t697 = extract<31:24>(v12637)
  t698 = extract<23:16>(v12637)
  t699 = extract<15:8>(v12637)
  t700 = extract<63:56>(v12650)
  t701 = extract<55:48>(v12650)
  t702 = extract<47:40>(v12650)
  t703 = extract<39:32>(v12650)
  t704 = extract<31:24>(v12650)
  t705 = extract<23:16>(v12650)
  t706 = extract<15:8>(v12650)
  t707 = extract<63:56>(v12667)
  t708 = extract<55:48>(v12667)
  t709 = extract<47:40>(v12667)
  t710 = extract<39:32>(v12667)
  t711 = extract<31:24>(v12667)
  t712 = extract<23:16>(v12667)
  t713 = extract<15:8>(v12667)
  t714 = extract<63:56>(v12682)
  t715 = extract<55:48>(v12682)
  t716 = extract<47:40>(v12682)
  t717 = extract<39:32>(v12682)
  t718 = extract<31:24>(v12682)
  t719 = extract<23:16>(v12682)
  t720 = extract<15:8>(v12682)
  t721 = extract<63:56>(v12680)
  t722 = extract<55:48>(v12680)
  t723 = extract<47:40>(v12680)
  t724 = extract<39:32>(v12680)
  t725 = extract<31:24>(v12680)
  t726 = extract<23:16>(v12680)
  t727 = extract<15:8>(v12680)
  t728 = extract<63:56>(v12688)
  t729 = extract<55:48>(v12688)
  t730 = extract<47:40>(v12688)
  t731 = extract<39:32>(v12688)
  t732 = extract<31:24>(v12688)
  t733 = extract<23:16>(v12688)
  t734 = extract<15:8>(v12688)
  t735 = extract<63:56>(v12684)
  t736 = extract<55:48>(v12684)
  t737 = extract<47:40>(v12684)
  t738 = extract<39:32>(v12684)
  t739 = extract<31:24>(v12684)
  t740 = extract<23:16>(v12684)
  t741 = extract<15:8>(v12684)
  t742 = extract<63:56>(v12686)
  t743 = extract<55:48>(v12686)
  t744 = extract<47:40>(v12686)
  t745 = extract<39:32>(v12686)
  t746 = extract<31:24>(v12686)
  t747 = extract<23:16>(v12686)
  t748 = extract<15:8>(v12686)
  t749 = extract<63:56>(v12821)
  t750 = extract<55:48>(v12821)
  t751 = extract<47:40>(v12821)
  t752 = extract<39:32>(v12821)
  t753 = extract<31:24>(v12821)
  t754 = extract<23:16>(v12821)
  t755 = extract<15:8>(v12821)
  t756 = extract<63:56>(v12910)
  t757 = extract<55:48>(v12910)
  t758 = extract<47:40>(v12910)
  t759 = extract<39:32>(v12910)
  t760 = extract<31:24>(v12910)
  t761 = extract<23:16>(v12910)
  t762 = extract<15:8>(v12910)
  t763 = extract<63:56>(v12890)
  t764 = extract<55:48>(v12890)
  t765 = extract<47:40>(v12890)
  t766 = extract<39:32>(v12890)
  t767 = extract<31:24>(v12890)
  t768 = extract<23:16>(v12890)
  t769 = extract<15:8>(v12890)
  t770 = extract<63:56>(v12892)
  t771 = extract<55:48>(v12892)
  t772 = extract<47:40>(v12892)
  t773 = extract<39:32>(v12892)
  t774 = extract<31:24>(v12892)
  t775 = extract<23:16>(v12892)
  t776 = extract<15:8>(v12892)
  t777 = extract<63:56>(v12894)
  t778 = extract<55:48>(v12894)
  t779 = extract<47:40>(v12894)
  t780 = extract<39:32>(v12894)
  t781 = extract<31:24>(v12894)
  t782 = extract<23:16>(v12894)
  t783 = extract<15:8>(v12894)
  t784 = extract<63:56>(v12870)
  t785 = extract<55:48>(v12870)
  t786 = extract<47:40>(v12870)
  t787 = extract<39:32>(v12870)
  t788 = extract<31:24>(v12870)
  t789 = extract<23:16>(v12870)
  t790 = extract<15:8>(v12870)
  t791 = extract<63:56>(v13018)
  t792 = extract<55:48>(v13018)
  t793 = extract<47:40>(v13018)
  t794 = extract<39:32>(v13018)
  t795 = extract<31:24>(v13018)
  t796 = extract<23:16>(v13018)
  t797 = extract<15:8>(v13018)
  t798 = extract<63:56>(v12844)
  t799 = extract<55:48>(v12844)
  t800 = extract<47:40>(v12844)
  t801 = extract<39:32>(v12844)
  t802 = extract<31:24>(v12844)
  t803 = extract<23:16>(v12844)
  t804 = extract<15:8>(v12844)
  t805 = extract<63:56>(v12850)
  t806 = extract<55:48>(v12850)
  t807 = extract<47:40>(v12850)
  t808 = extract<39:32>(v12850)
  t809 = extract<31:24>(v12850)
  t810 = extract<23:16>(v12850)
  t811 = extract<15:8>(v12850)
  t812 = extract<63:56>(v12854)
  t813 = extract<55:48>(v12854)
  t814 = extract<47:40>(v12854)
  t815 = extract<39:32>(v12854)
  t816 = extract<31:24>(v12854)
  t817 = extract<23:16>(v12854)
  t818 = extract<15:8>(v12854)
  t819 = extract<63:56>(v13117)
  t820 = extract<55:48>(v13117)
  t821 = extract<47:40>(v13117)
  t822 = extract<39:32>(v13117)
  t823 = extract<31:24>(v13117)
  t824 = extract<23:16>(v13117)
  t825 = extract<15:8>(v13117)
  t826 = extract<63:56>(v13111)
  t827 = extract<55:48>(v13111)
  t828 = extract<47:40>(v13111)
  t829 = extract<39:32>(v13111)
  t830 = extract<31:24>(v13111)
  t831 = extract<23:16>(v13111)
  t832 = extract<15:8>(v13111)
  t833 = extract<63:56>(v13115)
  t834 = extract<55:48>(v13115)
  t835 = extract<47:40>(v13115)
  t836 = extract<39:32>(v13115)
  t837 = extract<31:24>(v13115)
  t838 = extract<23:16>(v13115)
  t839 = extract<15:8>(v13115)
  t840 = extract<63:56>(v13107)
  t841 = extract<55:48>(v13107)
  t842 = extract<47:40>(v13107)
  t843 = extract<39:32>(v13107)
  t844 = extract<31:24>(v13107)
  t845 = extract<23:16>(v13107)
  t846 = extract<15:8>(v13107)
  t847 = extract<63:56>(v13105)
  t848 = extract<55:48>(v13105)
  t849 = extract<47:40>(v13105)
  t850 = extract<39:32>(v13105)
  t851 = extract<31:24>(v13105)
  t852 = extract<23:16>(v13105)
  t853 = extract<15:8>(v13105)
  t854 = extract<63:56>(v13109)
  t855 = extract<55:48>(v13109)
  t856 = extract<47:40>(v13109)
  t857 = extract<39:32>(v13109)
  t858 = extract<31:24>(v13109)
  t859 = extract<23:16>(v13109)
  t860 = extract<15:8>(v13109)
  t861 = extract<63:56>(v13119)
  t862 = extract<55:48>(v13119)
  t863 = extract<47:40>(v13119)
  t864 = extract<39:32>(v13119)
  t865 = extract<31:24>(v13119)
  t866 = extract<23:16>(v13119)
  t867 = extract<15:8>(v13119)
  t868 = concat(v13221, v13222, v13223, v13224, v13225, v13226, v13227, v13228, v13210, v13211, v13212, v13213, v13214, v13215, v13216, v13217)
  t869 = concat(v13065, v13066, v13067, v13068, v13069, v13070, v13071, v13072, v12476, v12477, v12478, v12479, v12480, v12481, v12482, v12483)
  t870 = concat(v12429, v12430, v12431, v12432, v12433, v12434, v12435, v12436, v13199, v13200, v13201, v13202, v13203, v13204, v13205, v13206)
  t871 = concat(v13188, v13189, v13190, v13191, v13192, v13193, v13194, v13195, v12398, v12399, v12400, v12401, v12402, v12403, v12404, v12405)
  t872 = concat(v13177, v13178, v13179, v13180, v13181, v13182, v13183, v13184, v12283, v12284, v12285, v12286, v12287, v12288, v12289, v12290)
  t873 = concat(v12198, v12199, v12200, v12201, v12202, v12203, v12204, v12205, v13166, v13167, v13168, v13169, v13170, v13171, v13172, v13173)
  t874 = concat(v13155, v13156, v13157, v13158, v13159, v13160, v13161, v13162, v13008, v13009, v13010, v13011, v13012, v13013, v13014, v13015)
  t875 = concat(v11930, v11931, v11932, v11933, v11934, v11935, v11936, v11937, v13144, v13145, v13146, v13147, v13148, v13149, v13150, v13151)
  t876 = concat(v13133, v13134, v13135, v13136, v13137, v13138, v13139, v13140, v13122, v13123, v13124, v13125, v13126, v13127, v13128, v13129)
  t877 = concat(v12956, v12957, v12958, v12959, v12960, v12961, v12962, v12963, v11708, v11709, v11710, v11711, v11712, v11713, v11714, v11715)
  t878 = concat(v11623, v11624, v11625, v11626, v11627, v11628, v11629, v11630, v12945, v12946, v12947, v12948, v12949, v12950, v12951, v12952)
  t879 = extract<63:56>(v14090)
  t880 = extract<55:48>(v14090)
  t881 = extract<47:40>(v14090)
  t882 = extract<39:32>(v14090)
  t883 = extract<31:24>(v14090)
  t884 = extract<23:16>(v14090)
  t885 = extract<15:8>(v14090)
  t886 = extract<63:56>(v14128)
  t887 = extract<55:48>(v14128)
  t888 = extract<47:40>(v14128)
  t889 = extract<39:32>(v14128)
  t890 = extract<31:24>(v14128)
  t891 = extract<23:16>(v14128)
  t892 = extract<15:8>(v14128)
  t893 = extract<63:56>(v14134)
  t894 = extract<55:48>(v14134)
  t895 = extract<47:40>(v14134)
  t896 = extract<39:32>(v14134)
  t897 = extract<31:24>(v14134)
  t898 = extract<23:16>(v14134)
  t899 = extract<15:8>(v14134)
  t900 = extract<63:56>(v14140)
  t901 = extract<55:48>(v14140)
  t902 = extract<47:40>(v14140)
  t903 = extract<39:32>(v14140)
  t904 = extract<31:24>(v14140)
  t905 = extract<23:16>(v14140)
  t906 = extract<15:8>(v14140)
  t907 = extract<63:56>(v14148)
  t908 = extract<55:48>(v14148)
  t909 = extract<47:40>(v14148)
  t910 = extract<39:32>(v14148)
  t911 = extract<31:24>(v14148)
  t912 = extract<23:16>(v14148)
  t913 = extract<15:8>(v14148)
  t914 = extract<63:56>(v14178)
  t915 = extract<55:48>(v14178)
  t916 = extract<47:40>(v14178)
  t917 = extract<39:32>(v14178)
  t918 = extract<31:24>(v14178)
  t919 = extract<23:16>(v14178)
  t920 = extract<15:8>(v14178)
  t921 = extract<63:56>(v14158)
  t922 = extract<55:48>(v14158)
  t923 = extract<47:40>(v14158)
  t924 = extract<39:32>(v14158)
  t925 = extract<31:24>(v14158)
  t926 = extract<23:16>(v14158)
  t927 = extract<15:8>(v14158)
  t928 = extract<63:56>(v14162)
  t929 = extract<55:48>(v14162)
  t930 = extract<47:40>(v14162)
  t931 = extract<39:32>(v14162)
  t932 = extract<31:24>(v14162)
  t933 = extract<23:16>(v14162)
  t934 = extract<15:8>(v14162)
  t935 = extract<63:56>(v14164)
  t936 = extract<55:48>(v14164)
  t937 = extract<47:40>(v14164)
  t938 = extract<39:32>(v14164)
  t939 = extract<31:24>(v14164)
  t940 = extract<23:16>(v14164)
  t941 = extract<15:8>(v14164)
  t942 = extract<63:56>(v14170)
  t943 = extract<55:48>(v14170)
  t944 = extract<47:40>(v14170)
  t945 = extract<39:32>(v14170)
  t946 = extract<31:24>(v14170)
  t947 = extract<23:16>(v14170)
  t948 = extract<15:8>(v14170)
  t949 = extract<63:56>(v14539)
  t950 = extract<55:48>(v14539)
  t951 = extract<47:40>(v14539)
  t952 = extract<39:32>(v14539)
  t953 = extract<31:24>(v14539)
  t954 = extract<23:16>(v14539)
  t955 = extract<15:8>(v14539)
  t956 = extract<63:56>(v14180)
  t957 = extract<55:48>(v14180)
  t958 = extract<47:40>(v14180)
  t959 = extract<39:32>(v14180)
  t960 = extract<31:24>(v14180)
  t961 = extract<23:16>(v14180)
  t962 = extract<15:8>(v14180)
  t963 = extract<63:56>(v14184)
  t964 = extract<55:48>(v14184)
  t965 = extract<47:40>(v14184)
  t966 = extract<39:32>(v14184)
  t967 = extract<31:24>(v14184)
  t968 = extract<23:16>(v14184)
  t969 = extract<15:8>(v14184)
  t970 = extract<63:56>(v14928)
  t971 = extract<55:48>(v14928)
  t972 = extract<47:40>(v14928)
  t973 = extract<39:32>(v14928)
  t974 = extract<31:24>(v14928)
  t975 = extract<23:16>(v14928)
  t976 = extract<15:8>(v14928)
  t977 = extract<31:0>(v15027)
  t978 = extract<63:56>(v15368)
  t979 = extract<55:48>(v15368)
  t980 = extract<47:40>(v15368)
  t981 = extract<39:32>(v15368)
  t982 = extract<31:24>(v15368)
  t983 = extract<23:16>(v15368)
  t984 = extract<15:8>(v15368)
  t985 = extract<63:56>(v15381)
  t986 = extract<55:48>(v15381)
  t987 = extract<47:40>(v15381)
  t988 = extract<39:32>(v15381)
  t989 = extract<31:24>(v15381)
  t990 = extract<23:16>(v15381)
  t991 = extract<15:8>(v15381)
  t992 = extract<63:56>(v15407)
  t993 = extract<55:48>(v15407)
  t994 = extract<47:40>(v15407)
  t995 = extract<39:32>(v15407)
  t996 = extract<31:24>(v15407)
  t997 = extract<23:16>(v15407)
  t998 = extract<15:8>(v15407)
  t999 = extract<63:56>(v15446)
  t1000 = extract<55:48>(v15446)
  t1001 = extract<47:40>(v15446)
  t1002 = extract<39:32>(v15446)
  t1003 = extract<31:24>(v15446)
  t1004 = extract<23:16>(v15446)
  t1005 = extract<15:8>(v15446)
  t1006 = extract<63:56>(v15459)
  t1007 = extract<55:48>(v15459)
  t1008 = extract<47:40>(v15459)
  t1009 = extract<39:32>(v15459)
  t1010 = extract<31:24>(v15459)
  t1011 = extract<23:16>(v15459)
  t1012 = extract<15:8>(v15459)
  t1013 = extract<63:56>(v15472)
  t1014 = extract<55:48>(v15472)
  t1015 = extract<47:40>(v15472)
  t1016 = extract<39:32>(v15472)
  t1017 = extract<31:24>(v15472)
  t1018 = extract<23:16>(v15472)
  t1019 = extract<15:8>(v15472)
  t1020 = extract<63:56>(v15498)
  t1021 = extract<55:48>(v15498)
  t1022 = extract<47:40>(v15498)
  t1023 = extract<39:32>(v15498)
  t1024 = extract<31:24>(v15498)
  t1025 = extract<23:16>(v15498)
  t1026 = extract<15:8>(v15498)
  t1027 = extract<63:56>(v15511)
  t1028 = extract<55:48>(v15511)
  t1029 = extract<47:40>(v15511)
  t1030 = extract<39:32>(v15511)
  t1031 = extract<31:24>(v15511)
  t1032 = extract<23:16>(v15511)
  t1033 = extract<15:8>(v15511)
  t1034 = extract<63:56>(v15524)
  t1035 = extract<55:48>(v15524)
  t1036 = extract<47:40>(v15524)
  t1037 = extract<39:32>(v15524)
  t1038 = extract<31:24>(v15524)
  t1039 = extract<23:16>(v15524)
  t1040 = extract<15:8>(v15524)
  t1041 = extract<31:0>(v20020)
  t1042 = (v20022 >> 0x2)
  t1043 = (v20025 & 0xfff)
  t1044 = extract<31:24>(v20035)
  t1045 = extract<23:16>(v20035)
  t1046 = extract<15:8>(v20035)
  t1047 = (v20050 >> 0xe)
  t1048 = (v20053 & 0xfff)
  t1049 = extract<31:24>(v20061)
  t1050 = extract<23:16>(v20061)
  t1051 = extract<15:8>(v20061)
  t1052 = (v20035 * 0x54)
  t1053 = extract<31:24>(v20076)
  t1054 = extract<23:16>(v20076)
  t1055 = extract<15:8>(v20076)
  t1056 = (v20076 << 0xc)
  t1057 = (v20035 * 0xb01)
  t1058 = extract<31:24>(v20096)
  t1059 = extract<23:16>(v20096)
  t1060 = extract<15:8>(v20096)
  t1061 = (v20088 + v20096)
  t1062 = (v20061 * 0xb01)
  t1063 = extract<63:56>(v20118)
  t1064 = extract<55:48>(v20118)
  t1065 = extract<47:40>(v20118)
  t1066 = extract<39:32>(v20118)
  t1067 = extract<31:24>(v20117)
  t1068 = extract<23:16>(v20117)
  t1069 = extract<15:8>(v20117)
  t1070 = (v20117 << 0xc)
  t1071 = (v20133 + v20108)
  t1072 = (v20108 & 0xffffff)
  t1073 = extract<31:24>(v20269)
  t1074 = extract<23:16>(v20269)
  t1075 = extract<15:8>(v20269)
  t1076 = extract<63:56>(v20150)
  t1077 = extract<55:48>(v20150)
  t1078 = extract<47:40>(v20150)
  t1079 = extract<39:32>(v20150)
  t1080 = extract<31:24>(v20141)
  t1081 = extract<23:16>(v20141)
  t1082 = extract<15:8>(v20141)
  t1083 = (v20141 & 0xffffff)
  t1084 = extract<63:56>(v20298)
  t1085 = extract<55:48>(v20298)
  t1086 = extract<47:40>(v20298)
  t1087 = extract<39:32>(v20298)
  t1088 = extract<31:24>(v20297)
  t1089 = extract<23:16>(v20297)
  t1090 = extract<15:8>(v20297)
  t1091 = (v20141 & 0x7ff)
  t1092 = extract<31:24>(v20320)
  t1093 = extract<23:16>(v20320)
  t1094 = extract<15:8>(v20320)
  t1095 = extract<7:0>(v20320)
  t1096 = (v20141 & 0x147)
  t1097 = (v20347 + v20347)
  t1098 = (0x147 + v20141)
  t1099 = -(v20355)
  t1100 = extract<31:0>((v20177 + v20374))
  t1101 = (v20382 + 0x147)
  t1102 = (v20364 & 0x7ff)
  t1103 = (v20385 & 0x7ff)
  t1104 = (v20297 >> 0xb)
  t1105 = extract<63:56>(v20456)
  t1106 = extract<55:48>(v20456)
  t1107 = extract<47:40>(v20456)
  t1108 = extract<39:32>(v20456)
  t1109 = extract<31:24>(v20455)
  t1110 = extract<23:16>(v20455)
  t1111 = extract<15:8>(v20455)
  t1112 = (v20455 & 0x7ff)
  t1113 = extract<31:24>(v20476)
  t1114 = extract<23:16>(v20476)
  t1115 = extract<15:8>(v20476)
  t1116 = extract<7:0>(v20476)
  t1117 = (v20297 >> 0xa)
  t1118 = extract<31:24>(v20511)
  t1119 = extract<23:16>(v20511)
  t1120 = extract<15:8>(v20511)
  t1121 = extract<7:0>(v20511)
  t1122 = -(extract<15:0>(v20335))
  t1123 = (v20455 + extract<31:0>(v20550))
  t1124 = (v20560 & 0x7ff)
  t1125 = extract<31:24>(v20571)
  t1126 = extract<23:16>(v20571)
  t1127 = extract<15:8>(v20571)
  t1128 = extract<31:24>(v20630)
  t1129 = extract<23:16>(v20630)
  t1130 = extract<15:8>(v20630)
  t1131 = (extract<15:0>(v20406) - extract<15:0>(v20398))
  t1132 = (v20560 + v20560)
  t1133 = (v20663 & 0x1f0)
  t1134 = (extract<15:0>(v20414) - extract<15:0>(v20406))
  t1135 = (extract<31:0>(v20655) + 0xf8)
  t1136 = (v20697 - extract<31:0>(v20695))
  t1137 = (v20708 - v20672)
  t1138 = (v20717 << 0xb)
  t1139 = (v20728 | v20414)
  t1140 = (v20697 & 0x7ff)
  t1141 = (v20717 & 0x7ff)
  t1142 = extract<31:24>(v20752)
  t1143 = extract<23:16>(v20752)
  t1144 = extract<15:8>(v20752)
  t1145 = -(extract<15:0>(v20571))
  t1146 = extract<31:0>((v20550 + v20804))
  t1147 = (v20806 & 0x7ff)
  t1148 = (extract<31:0>(v20823) & extract<31:0>(v20550))
  t1149 = (v20825 | extract<31:0>(v20802))
  t1150 = (v20035 * 0xfd6)
  t1151 = (v20061 * 0x54)
  t1152 = (v20846 + v20841)
  t1153 = (extract<31:0>(v20862) & 0xff)
  t1154 = (v20297 >> 0x16)
  t1155 = (v20076 >> 0xc)
  t1156 = (v20117 >> 0xc)
  t1157 = (v20871 * 0xb01)
  t1158 = (v20096 - v20269)
  t1159 = (v20911 + v20851)
  t1160 = (v20903 + v20893)
  t1161 = (v20944 + v20935)
  t1162 = (v20297 - v20269)
  t1163 = ((v20953 + extract<31:0>(v20933)) + zext<?>(v20964))
  t1164 = extract<31:0>((v20884 + (v20971 * 0x4)))
  t1165 = extract<63:56>(v20980)
  t1166 = extract<55:48>(v20980)
  t1167 = extract<47:40>(v20980)
  t1168 = extract<39:32>(v20980)
  t1169 = extract<31:24>((v20884 + (v20971 * 0x4)))
  t1170 = extract<23:16>((v20884 + (v20971 * 0x4)))
  t1171 = extract<15:8>((v20884 + (v20971 * 0x4)))
  t1172 = (v20297 >> 0x15)
  t1173 = extract<31:0>((v20994 + (v20971 * 0x8)))
  t1174 = extract<31:24>((v20994 + (v20971 * 0x8)))
  t1175 = extract<23:16>((v20994 + (v20971 * 0x8)))
  t1176 = extract<15:8>((v20994 + (v20971 * 0x8)))
  t1177 = (v20979 + v20833)
  t1178 = (v21052 & 0x1a9)
  t1179 = (extract<15:0>(v20752) - extract<15:0>(v20744))
  t1180 = extract<31:0>(v20695)
  t1181 = (extract<31:0>(v21193) & extract<31:0>(v20695))
  t1182 = (v21195 | extract<31:0>(v21174))
  t1183 = (extract<15:0>(v20744) - extract<15:0>(v20630))
  t1184 = extract<31:0>((v21204 + (v21152 * 0x2)))
  t1185 = (extract<31:0>(v21228) - v21225)
  t1186 = (v21236 << 0x16)
  t1187 = (v20736 & 0x3fffff)
  t1188 = extract<31:0>((v21246 + v21256))
  t1189 = (v21263 + 0x6a400000)
  t1190 = extract<31:24>(v21266)
  t1191 = extract<23:16>(v21266)
  t1192 = extract<15:8>(v21266)
  t1193 = extract<63:56>(v23105)
  t1194 = extract<55:48>(v23105)
  t1195 = extract<47:40>(v23105)
  t1196 = extract<39:32>(v23105)
  t1197 = extract<31:24>(v23105)
  t1198 = extract<23:16>(v23105)
  t1199 = extract<15:8>(v23105)
  t1200 = extract<63:56>(v23154)
  t1201 = extract<55:48>(v23154)
  t1202 = extract<47:40>(v23154)
  t1203 = extract<39:32>(v23154)
  t1204 = extract<31:24>(v23154)
  t1205 = extract<23:16>(v23154)
  t1206 = extract<15:8>(v23154)
  t1207 = extract<31:0>(v23092)
  t1208 = (v23175 & 0xffffff00)
  t1209 = (v23178 | 0x1)
  t1210 = extract<63:56>(v23187)
  t1211 = extract<55:48>(v23187)
  t1212 = extract<47:40>(v23187)
  t1213 = extract<39:32>(v23187)
  t1214 = extract<31:24>(v23186)
  t1215 = extract<23:16>(v23186)
  t1216 = extract<15:8>(v23186)
  t1217 = extract<63:56>(v23234)
  t1218 = extract<55:48>(v23234)
  t1219 = extract<47:40>(v23234)
  t1220 = extract<39:32>(v23234)
  t1221 = extract<31:24>(v23234)
  t1222 = extract<23:16>(v23234)
  t1223 = extract<15:8>(v23234)
  t1224 = extract<63:56>(v23449)
  t1225 = extract<55:48>(v23449)
  t1226 = extract<47:40>(v23449)
  t1227 = extract<39:32>(v23449)
  t1228 = extract<31:24>(v23449)
  t1229 = extract<23:16>(v23449)
  t1230 = extract<15:8>(v23449)
  t1231 = extract<63:56>(v23468)
  t1232 = extract<55:48>(v23468)
  t1233 = extract<47:40>(v23468)
  t1234 = extract<39:32>(v23468)
  t1235 = extract<31:24>(v23468)
  t1236 = extract<23:16>(v23468)
  t1237 = extract<15:8>(v23468)
  t1238 = extract<31:0>(v23487)
  t1239 = (v23489 & 0xffffff)
  t1240 = extract<31:0>((0xc + v23487))
  t1241 = (v23502 & 0xffffff)
  t1242 = extract<63:56>(v23517)
  t1243 = extract<55:48>(v23517)
  t1244 = extract<47:40>(v23517)
  t1245 = extract<39:32>(v23517)
  t1246 = extract<31:24>(v23517)
  t1247 = extract<23:16>(v23517)
  t1248 = extract<15:8>(v23517)
  t1249 = extract<31:0>(v23517)
  t1250 = (v23535 & 0xffffff)
  t1251 = (v23505 - v23494)
  t1252 = (extract<31:0>(v23517) + zext<?>(v23548))
  t1253 = (v23554 & 0xffffff)
  t1254 = extract<63:56>(v23587)
  t1255 = extract<55:48>(v23587)
  t1256 = extract<47:40>(v23587)
  t1257 = extract<39:32>(v23587)
  t1258 = extract<31:24>(v23587)
  t1259 = extract<23:16>(v23587)
  t1260 = extract<15:8>(v23587)
  t1261 = (v23579 - v23538)
  t1262 = extract<31:0>(v23587)
  t1263 = (extract<15:0>(v23587) + zext<?>(v23607))
  t1264 = zext<?>(v23624)
  t1265 = extract<63:56>(v23644)
  t1266 = extract<55:48>(v23644)
  t1267 = extract<47:40>(v23644)
  t1268 = extract<39:32>(v23644)
  t1269 = extract<31:24>(v23644)
  t1270 = extract<23:16>(v23644)
  t1271 = extract<15:8>(v23644)
  t1272 = extract<63:56>(v23672)
  t1273 = extract<55:48>(v23672)
  t1274 = extract<47:40>(v23672)
  t1275 = extract<39:32>(v23672)
  t1276 = extract<31:24>(v23672)
  t1277 = extract<23:16>(v23672)
  t1278 = extract<15:8>(v23672)
  t1279 = extract<63:56>(v23705)
  t1280 = extract<55:48>(v23705)
  t1281 = extract<47:40>(v23705)
  t1282 = extract<39:32>(v23705)
  t1283 = extract<31:24>(v23705)
  t1284 = extract<23:16>(v23705)
  t1285 = extract<15:8>(v23705)
  t1286 = (v20141 & 0x129)
  t1287 = (v24046 + v24046)
  t1288 = (v20141 + 0x129)
  t1289 = (v24065 - v24054)
  t1290 = extract<31:24>(v24215)
  t1291 = extract<23:16>(v24215)
  t1292 = extract<15:8>(v24215)
  t1293 = extract<31:24>(v24230)
  t1294 = extract<23:16>(v24230)
  t1295 = extract<15:8>(v24230)
  t1296 = extract<7:0>(v24230)
  t1297 = extract<63:56>(v24246)
  t1298 = extract<55:48>(v24246)
  t1299 = extract<47:40>(v24246)
  t1300 = extract<39:32>(v24246)
  t1301 = extract<31:24>(v24245)
  t1302 = extract<23:16>(v24245)
  t1303 = extract<15:8>(v24245)
  t1304 = extract<31:24>(v24264)
  t1305 = extract<23:16>(v24264)
  t1306 = extract<15:8>(v24264)
  t1307 = extract<7:0>(v24264)
  t1308 = (v24065 & 0x7ff)
  t1309 = extract<31:24>(v24279)
  t1310 = extract<23:16>(v24279)
  t1311 = extract<15:8>(v24279)
  t1312 = (v24076 & 0x7ff)
  t1313 = extract<31:24>(v24294)
  t1314 = extract<23:16>(v24294)
  t1315 = extract<15:8>(v24294)
  t1316 = extract<7:0>(v24294)
  t1317 = extract<63:56>(v24370)
  t1318 = extract<55:48>(v24370)
  t1319 = extract<47:40>(v24370)
  t1320 = extract<39:32>(v24370)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b06feb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407cd874: mov rbp, rsp
    rbp = v2770;

    // 0x1407cd87e: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1407cd886: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1407cd892: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1407cd8a4: mov rax, r8
    rax = v2794;

    // 0x1407cd8aa: and rcx, rdi
    rcx = t1;

    // 0x1407cd8b0: mov rcx, r8
    rcx = v2794;

    // 0x1407cd8c2: shr rdi, 0x21
    rdi = t2;

    // 0x1407cd8ca: add rdi, rcx
    rdi = v2852;

    // 0x1407cd8cd: mov r8, rdi
    r8 = v2867;

    // 0x1407cd8d8: add r8, rax
    r8 = v2827;

    // 0x1407cd8ea: lea ecx, [r8 + rsi]
    rcx = t3;

    // 0x1407cd8ee: mov r14d, ecx
    r14 = t3;

    // 0x1407cd8f1: and r14d, eax
    r14 = t4;

    // 0x1407cd8fb: sub ecx, edx
    rcx = t3;

    // 0x1407cd8fd: and ecx, eax
    rcx = t5;

    // 0x1407cd8ff: mov r10, rsi
    r10 = v2807;

    // 0x1407cd902: shr r10, 0x1e
    r10 = t6;

    // 0x1407cd906: mov rdx, rsi
    rdx = v2807;

    // 0x1407cd909: shr rdx, 0x1d
    rdx = t7;

    // 0x1407cd90d: mov r9, r8
    r9 = v2891;

    // 0x1407cd917: mov r15, r8
    r15 = v2891;

    // 0x1407cd924: add r15d, r10d
    r15 = t8;

    // 0x1407cd92c: seta dl
    rdx = t9;

    // 0x1407cd937: add r15d, edx
    r15 = t10;

    // 0x1407cd93a: mov r14d, r15d
    r14 = t10;

    // 0x1407cd93d: sub r15d, r9d
    r15 = t10;

    // 0x1407cd940: sub r15d, ebx
    r15 = t10;

    // 0x1407cd943: mov r13, r12
    r13 = v2673;

    // 0x1407cd946: mov r12d, r15d
    r12 = t10;

    // 0x1407cd949: shl r15, 0x1e
    r15 = t11;

    // 0x1407cd94d: or rcx, r15
    rcx = t12;

    // 0x1407cd950: mov r15, r8
    r15 = v2891;

    // 0x1407cd95d: mov r15, rsi
    r15 = v2807;

    // 0x1407cd960: shr rsi, 0x3b
    rsi = t13;

    // 0x1407cd96b: and r14d, eax
    r14 = t14;

    // 0x1407cd96e: and r12d, eax
    r12 = t15;

    // 0x1407cd971: shr r15, 0x3c
    r15 = t16;

    // 0x1407cd978: seta r8b
    r8 = t17;

    // 0x1407cd97c: add r10d, edx
    r10 = t18;

    // 0x1407cd986: sete r10b
    r10 = t19;

    // 0x1407cd98a: and dl, r10b
    rdx = t20;

    // 0x1407cd98d: or dl, r8b
    rdx = t21;

    // 0x1407cd997: mov r10, qword ptr [r13]
    r10 = v2710;

    // 0x1407cd9af: mov r10, qword ptr [r13 + 0x50]
    r10 = v2054;

    // 0x1407cd9bd: mov r11, qword ptr [r13 + 0x198]
    r11 = v2731;

    // 0x1407cd9c7: add dil, r15b
    rdi = t22;

    // 0x1407cd9ca: add dil, dl
    rdi = t23;

    // 0x1407cd9cd: sub dil, bl
    rdi = t23;

    // 0x1407cd9d0: movzx edx, dil
    rdx = t24;

    // 0x1407cd9d4: shl rdx, 0x3c
    rdx = t25;

    // 0x1407cd9e2: and rcx, rsi
    rcx = t26;

    // 0x1407cd9e5: or rcx, rdx
    rcx = t27;

    // 0x1407cda0c: mov r9, rdi
    r9 = v3378;

    // 0x1407cda2d: mov rdx, r10
    rdx = v3268;

    // 0x1407cda30: sub rdx, rcx
    rdx = t28;

    // 0x1407cda33: mov r8, r9
    r8 = v3380;

    // 0x1407cda45: xor rdi, qword ptr [r13 + 0xf8]
    rdi = t29;

    // 0x1407cda50: mov rdi, qword ptr [r13 + 8]
    rdi = v2048;

    // 0x1407cda58: mov rdi, qword ptr [r13 + 0x30]
    rdi = v2050;

    // 0x1407cda63: mov rdi, qword ptr [r13 + 0xa8]
    rdi = v2315;

    // 0x1407cda6e: mov rdi, qword ptr [r13 + 0xc0]
    rdi = v2390;

    // 0x1407cda98: mov rdi, qword ptr [r13 + 0x150]
    rdi = v2403;

    // 0x1407cdaa6: mov r9, qword ptr [r13 + 0x170]
    r9 = v2049;

    // 0x1407cdac9: mov rdx, rdi
    rdx = v3583;

    // 0x1407cdacc: mov r11, rdi
    r11 = v3583;

    // 0x1407cdacf: sub rdx, r10
    rdx = t30;

    // 0x1407cdad2: sub rdx, rcx
    rdx = t31;

    // 0x1407cdadf: add rdi, rdx
    rdi = t32;

    // 0x1407cdae6: add rcx, r10
    rcx = t33;

    // 0x1407cdae9: add rcx, rdi
    rcx = v3619;

    // 0x1407cdaf8: mov rdi, r14
    rdi = v3572;

    // 0x1407cdb0f: or r8, rdi
    r8 = v3646;

    // 0x1407cdb12: mov rdx, r14
    rdx = v3572;

    // 0x1407cdb28: or r8, rax
    r8 = v3733;

    // 0x1407cdb39: mov rsi, r10
    rsi = v3268;

    // 0x1407cdb3c: shr rsi, 0x28
    rsi = t34;

    // 0x1407cdb44: lea rax, [r10 + 0xc]
    rax = t35;

    // 0x1407cdb52: and rax, rdx
    rax = t36;

    // 0x1407cdb59: mov r10d, esi
    r10 = t37;

    // 0x1407cdb5c: adc r10d, 0
    r10 = t38;

    // 0x1407cdb6e: shl r10, 0x28
    r10 = t39;

    // 0x1407cdb72: or r10, rax
    r10 = t40;

    // 0x1407cdb7c: sub rdi, r10
    rdi = t41;

    // 0x1407cdb7f: sub r10, r11
    r10 = t42;

    // 0x1407cdb8c: imul rsi, r9
    rsi = t43;

    // 0x1407cdb90: mov eax, esi
    rax = t44;

    // 0x1407cdb92: shr eax, 0x12
    rax = t45;

    // 0x1407cdb9a: lea edx, [rsi + rcx]
    rdx = t46;

    // 0x1407cdba2: and edx, ebx
    rdx = t47;

    // 0x1407cdba6: adc ax, 0
    rax = t48;

    // 0x1407cdbaa: dec eax
    rax = t49;

    // 0x1407cdbac: shr eax, 0xd
    rax = t50;

    // 0x1407cdbaf: and eax, 1
    rax = t51;

    // 0x1407cdbb9: mov ebx, esi
    rbx = t52;

    // 0x1407cdbbb: shr ebx, 0x1f
    rbx = t53;

    // 0x1407cdbbe: mov r11d, ebx
    r11 = t53;

    // 0x1407cdbc1: xor r11b, al
    r11 = t54;

    // 0x1407cdbc4: and r11b, bl
    r11 = t55;

    // 0x1407cdbc7: xor r11b, al
    r11 = t56;

    // 0x1407cdbca: mov r9d, esi
    r9 = t57;

    // 0x1407cdbd7: mov rdx, r9
    rdx = v3992;

    // 0x1407cdbda: xor rdx, rax
    rdx = t58;

    // 0x1407cdbdd: imul rdx, rax
    rdx = t59;

    // 0x1407cdbe1: mov rcx, rdx
    rcx = v4005;

    // 0x1407cdbe4: shr rcx, 0x3c
    rcx = t60;

    // 0x1407cdbe8: mov r12, rdx
    r12 = v4005;

    // 0x1407cdbeb: shr r12, 0x20
    r12 = t61;

    // 0x1407cdbef: shr r12, cl
    r12 = t62;

    // 0x1407cdbfc: mov rsi, r9
    rsi = v3992;

    // 0x1407cdbff: xor rsi, r13
    rsi = t63;

    // 0x1407cdc02: imul rsi, r13
    rsi = t64;

    // 0x1407cdc06: mov rcx, rsi
    rcx = v4045;

    // 0x1407cdc09: shr rcx, 0x3c
    rcx = t65;

    // 0x1407cdc0d: mov r15, rsi
    r15 = v4045;

    // 0x1407cdc10: shr r15, 0x20
    r15 = t66;

    // 0x1407cdc14: shr r15, cl
    r15 = t67;

    // 0x1407cdc17: xor r12, rdx
    r12 = t68;

    // 0x1407cdc1a: imul r12, rax
    r12 = t69;

    // 0x1407cdc1e: xor r15, rsi
    r15 = t70;

    // 0x1407cdc21: imul r15, r13
    r15 = t71;

    // 0x1407cdc25: xor r12, r15
    r12 = t72;

    // 0x1407cdc32: xor rax, r12
    rax = t73;

    // 0x1407cdc3f: mov rsi, r9
    rsi = v3992;

    // 0x1407cdc42: xor rsi, rdx
    rsi = t74;

    // 0x1407cdc45: imul rsi, rdx
    rsi = t75;

    // 0x1407cdc49: mov rcx, rsi
    rcx = v4123;

    // 0x1407cdc4c: shr rcx, 0x3c
    rcx = t76;

    // 0x1407cdc50: mov r12, rsi
    r12 = v4123;

    // 0x1407cdc53: shr r12, 0x20
    r12 = t77;

    // 0x1407cdc57: shr r12, cl
    r12 = t78;

    // 0x1407cdc5a: xor r12, rsi
    r12 = t79;

    // 0x1407cdc5d: imul r12, rdx
    r12 = t80;

    // 0x1407cdc61: xor r12, r15
    r12 = t81;

    // 0x1407cdc6e: xor rdx, r12
    rdx = t82;

    // 0x1407cdc7b: mov r12, r9
    r12 = v3992;

    // 0x1407cdc7e: xor r12, rsi
    r12 = t83;

    // 0x1407cdc81: imul r12, rsi
    r12 = t84;

    // 0x1407cdc85: mov rcx, r12
    rcx = v4190;

    // 0x1407cdc88: shr rcx, 0x3c
    rcx = t85;

    // 0x1407cdc8c: mov r13, r12
    r13 = v4190;

    // 0x1407cdc8f: shr r13, 0x20
    r13 = t86;

    // 0x1407cdc93: shr r13, cl
    r13 = t87;

    // 0x1407cdc96: or rdx, rax
    rdx = t88;

    // 0x1407cdc99: xor r13, r12
    r13 = t89;

    // 0x1407cdc9c: imul r13, rsi
    r13 = t90;

    // 0x1407cdca0: xor r13, r15
    r13 = t91;

    // 0x1407cdcad: xor rax, r13
    rax = t92;

    // 0x1407cdcb0: or rax, rdx
    rax = t93;

    // 0x1407cdcb3: not r11b
    r11 = t94;

    // 0x1407cdcb6: setne al
    rax = t95;

    // 0x1407cdcb9: and al, r11b
    rax = t96;

    // 0x1407cdcbc: mov ecx, ebx
    rcx = t53;

    // 0x1407cdcbe: xor cl, al
    rcx = t97;

    // 0x1407cdcc0: and cl, bl
    rcx = t98;

    // 0x1407cdcc2: xor cl, al
    rcx = t99;

    // 0x1407cdcc4: movzx eax, cl
    rax = t100;

    // 0x1407cdccb: imul rdi, rax
    rdi = t101;

    // 0x1407cdccf: add rdi, r10
    rdi = t102;

    // 0x1407cdcd2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3380;

    // 0x1407cdcf6: setne cl
    rcx = t103;

    // 0x1407cdcfe: sbb cl, 0
    rcx = t104;

    // 0x1407cdd01: shl cl, 5
    rcx = t104;

    // 0x1407cdd04: or cl, dl
    rcx = t105;

    // 0x1407cdd23: mov r15, rdx
    r15 = v4434;

    // 0x1407cdd89: add rax, rcx
    rax = v4600;

    // 0x1407cdda7: mov r15, rax
    r15 = v4617;

    // 0x1407cdeea: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x1407cdef9: mov rcx, r11
    rcx = v5226;

    // 0x1407cdefc: mov r15, qword ptr [rbp - 0x10]
    r15 = v3494;

    // 0x1407cdf03: add rcx, rax
    rcx = v5232;

    // 0x1407cdf10: mov r13, qword ptr [rbp - 0x38]
    r13 = v3286;

    // 0x1407cdf50: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4296;

    // 0x1407cdf54: imul rdx, rsi
    rdx = t106;

    // 0x1407cdf5f: add rbx, rax
    rbx = v5331;

    // 0x1407cdf62: add rbx, rdx
    rbx = t107;

    // 0x1407cdf7a: lea rax, [r9 + r14]
    rax = v3992;

    // 0x1407cdf88: and rax, rcx
    rax = t108;

    // 0x1407cdf8b: mov rcx, r14
    rcx = v3572;

    // 0x1407cdf95: adc ecx, 0
    rcx = t109;

    // 0x1407cdf98: shl rcx, 0x28
    rcx = t110;

    // 0x1407cdf9c: or rcx, rax
    rcx = t111;

    // 0x1407cdf9f: mov rax, r11
    rax = v5226;

    // 0x1407cdfa2: sub rax, rcx
    rax = t112;

    // 0x1407cdfa5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3268;

    // 0x1407cdfac: add r15, r14
    r15 = t113;

    // 0x1407cdfaf: sub rcx, r15
    rcx = t114;

    // 0x1407cdfbc: add r11, rcx
    r11 = t115;

    // 0x1407cdfbf: imul rax, rsi
    rax = t116;

    // 0x1407cdfc3: add r11, rax
    r11 = t117;

    // 0x1407cdfc6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4323;

    // 0x1407cdfd2: mov rax, qword ptr [rbp - 0xd8]
    rax = v3876;

    // 0x1407cdfd9: lea ecx, [rax*8]
    rcx = t118;

    // 0x1407cdfe0: shr r10d, cl
    r10 = t119;

    // 0x1407cdfe3: add r11, r15
    r11 = v5442;

    // 0x1407cdfeb: mov esi, r10d
    rsi = t119;

    // 0x1407cdfee: and sil, cl
    rsi = t120;

    // 0x1407cdff1: lea eax, [r10 + rcx]
    rax = t121;

    // 0x1407cdff5: mov ebx, eax
    rbx = t121;

    // 0x1407cdff7: lea edx, [rsi + rsi]
    rdx = t122;

    // 0x1407cdffa: sub al, dl
    rax = t123;

    // 0x1407ce009: and bl, 0x1f
    rbx = t124;

    // 0x1407ce013: shr r10b, 5
    r10 = t125;

    // 0x1407ce017: shr sil, 4
    rsi = t126;

    // 0x1407ce01e: adc r10b, r15b
    r10 = t127;

    // 0x1407ce021: and al, 0x1f
    rax = t128;

    // 0x1407ce025: sbb r10b, sil
    r10 = t129;

    // 0x1407ce028: shl r10b, 5
    r10 = t130;

    // 0x1407ce02c: sub al, dl
    rax = t131;

    // 0x1407ce02e: add al, r10b
    rax = t132;

    // 0x1407ce031: add al, 0xbd
    rax = t133;

    // 0x1407ce033: mov r15, r8
    r15 = v4321;

    // 0x1407ce036: mul r15b
    rax = t134;

    // 0x1407ce039: add al, dl
    rax = t135;

    // 0x1407ce03b: add al, 0x43
    rax = t136;

    // 0x1407ce058: mov rdx, r12
    rdx = v5329;

    // 0x1407ce05b: mov r8, qword ptr [rbp - 0x10]
    r8 = v3494;

    // 0x1407ce079: add rax, rsi
    rax = v5730;

    // 0x1407ce089: mov r11, r13
    r11 = v5250;

    // 0x1407ce0dc: lea rcx, [r14 + 8]
    rcx = t137;

    // 0x1407ce0e0: mov rbx, r14
    rbx = v5440;

    // 0x1407ce0ed: and rcx, rdx
    rcx = t138;

    // 0x1407ce0f4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3780;

    // 0x1407ce0f8: adc esi, 0
    rsi = t139;

    // 0x1407ce0ff: shl rsi, 0x28
    rsi = t140;

    // 0x1407ce103: or rsi, rcx
    rsi = t141;

    // 0x1407ce10d: sub r13, rsi
    r13 = t142;

    // 0x1407ce110: sub rsi, r12
    rsi = t143;

    // 0x1407ce113: mov r14, qword ptr [rbp - 0x28]
    r14 = v4296;

    // 0x1407ce117: imul r13, r14
    r13 = t144;

    // 0x1407ce11b: add r13, rsi
    r13 = t145;

    // 0x1407ce15b: mov r9, qword ptr [rbp - 0x88]
    r9 = v5308;

    // 0x1407ce162: mov r8, r9
    r8 = v6046;

    // 0x1407ce165: xor r8, rsi
    r8 = v6044;

    // 0x1407ce16c: mov rcx, r8
    rcx = v6057;

    // 0x1407ce173: mov rax, r8
    rax = v6057;

    // 0x1407ce19c: mov r8, r9
    r8 = v6046;

    // 0x1407ce19f: xor r8, rsi
    r8 = v6122;

    // 0x1407ce1a6: mov rcx, r8
    rcx = v6133;

    // 0x1407ce1ad: mov rdx, r8
    rdx = v6133;

    // 0x1407ce1c1: mov rdi, rax
    rdi = v6118;

    // 0x1407ce1ce: mov r8, r9
    r8 = v6046;

    // 0x1407ce1d1: mov rax, r9
    rax = v6046;

    // 0x1407ce1d4: xor r8, rsi
    r8 = v6182;

    // 0x1407ce1db: mov rcx, r8
    rcx = v6195;

    // 0x1407ce1e2: mov r9, r8
    r9 = v6195;

    // 0x1407ce221: mov rsi, rax
    rsi = v6186;

    // 0x1407ce224: xor rsi, rdx
    rsi = v6278;

    // 0x1407ce22b: mov rcx, rsi
    rcx = v6289;

    // 0x1407ce232: mov r9, rsi
    r9 = v6289;

    // 0x1407ce243: mov rcx, rbx
    rcx = v5890;

    // 0x1407ce246: sub rcx, r12
    rcx = t146;

    // 0x1407ce250: mov rdx, r10
    rdx = v6339;

    // 0x1407ce253: sub rdx, rbx
    rdx = t147;

    // 0x1407ce26b: mov rdi, rax
    rdi = v6374;

    // 0x1407ce271: setne bl
    rbx = t148;

    // 0x1407ce274: mov r9, r14
    r9 = v5959;

    // 0x1407ce277: or bl, r9b
    rbx = t149;

    // 0x1407ce27a: movzx r14d, bl
    r14 = t150;

    // 0x1407ce27e: imul r14, rdx
    r14 = t151;

    // 0x1407ce282: add r14, rcx
    r14 = t152;

    // 0x1407ce292: mov rax, qword ptr [rbp - 0x10]
    rax = v3494;

    // 0x1407ce2ad: mov rcx, r10
    rcx = v6339;

    // 0x1407ce2c1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5287;

    // 0x1407ce2c8: mov rdx, rdi
    rdx = v6479;

    // 0x1407ce2cb: or rdx, r9
    rdx = v6387;

    // 0x1407ce2ce: mov rdi, r11
    rdi = v6441;

    // 0x1407ce2d1: imul rdi, rdx
    rdi = t153;

    // 0x1407ce2d5: imul rsi, rdx
    rsi = t154;

    // 0x1407ce2d9: add rdi, rcx
    rdi = t155;

    // 0x1407ce2dc: add rsi, rcx
    rsi = t156;

    // 0x1407ce2df: mov rax, rsi
    rax = v6534;

    // 0x1407ce2ec: mov r10, qword ptr [rbp - 0x48]
    r10 = v3572;

    // 0x1407ce2f0: mov r8, r10
    r8 = v6546;

    // 0x1407ce2f3: xor r8, rdx
    r8 = v6544;

    // 0x1407ce2fa: mov rcx, r8
    rcx = v6557;

    // 0x1407ce301: mov rbx, r8
    rbx = v6557;

    // 0x1407ce315: mov r11, r10
    r11 = v6546;

    // 0x1407ce318: xor r11, r9
    r11 = v6586;

    // 0x1407ce31f: mov rcx, r11
    rcx = v6597;

    // 0x1407ce326: mov rsi, r11
    rsi = v6597;

    // 0x1407ce348: mov r8, r10
    r8 = v6546;

    // 0x1407ce34b: xor r8, rdx
    r8 = v6648;

    // 0x1407ce352: mov rcx, r8
    rcx = v6659;

    // 0x1407ce359: mov r9, r8
    r9 = v6659;

    // 0x1407ce3ba: mov r9, r10
    r9 = v6546;

    // 0x1407ce3bd: xor r9, rdx
    r9 = v6793;

    // 0x1407ce3c4: mov rcx, r9
    rcx = v6804;

    // 0x1407ce3cb: mov rbx, r9
    rbx = v6804;

    // 0x1407ce40a: xor r10, r9
    r10 = v6896;

    // 0x1407ce411: mov rcx, r10
    rcx = v6905;

    // 0x1407ce418: mov r15, r10
    r15 = v6905;

    // 0x1407ce43f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6093;

    // 0x1407ce45f: mov rdi, rax
    rdi = v6997;

    // 0x1407ce474: mov r11, r13
    r11 = v7017;

    // 0x1407ce47e: mov rcx, r11
    rcx = v7030;

    // 0x1407ce485: mov rsi, r11
    rsi = v7030;

    // 0x1407ce499: mov rbx, r13
    rbx = v7017;

    // 0x1407ce4a3: mov rcx, rbx
    rcx = v7070;

    // 0x1407ce4aa: mov rax, rbx
    rax = v7070;

    // 0x1407ce4dc: mov r9, r13
    r9 = v7017;

    // 0x1407ce4e6: mov rcx, r9
    rcx = v7148;

    // 0x1407ce4ed: mov r11, r9
    r11 = v7148;

    // 0x1407ce512: mov r12, qword ptr [rbp - 0x38]
    r12 = v3286;

    // 0x1407ce519: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3380;

    // 0x1407ce52d: sub rdi, r8
    rdi = v7232;

    // 0x1407ce544: mov r9, r13
    r9 = v7017;

    // 0x1407ce54e: mov rcx, r9
    rcx = v7266;

    // 0x1407ce555: mov r10, r9
    r10 = v7266;

    // 0x1407ce586: mov r11, rsi
    r11 = v7336;

    // 0x1407ce597: mov r9, r13
    r9 = v7017;

    // 0x1407ce5a1: mov rcx, r9
    rcx = v7367;

    // 0x1407ce5a8: mov r10, r9
    r10 = v7367;

    // 0x1407ce5af: shr r10, cl
    r10 = v7382;

    // 0x1407ce5c3: add rdi, r8
    rdi = v7204;

    // 0x1407ce5c6: mov rax, r10
    rax = v7407;

    // 0x1407ce5c9: sub rax, rdi
    rax = v7433;

    // 0x1407ce5e7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5308;

    // 0x1407ce5ee: xor rsi, rax
    rsi = v7464;

    // 0x1407ce5f5: mov rcx, rsi
    rcx = v7475;

    // 0x1407ce5fc: mov r8, rsi
    r8 = v7475;

    // 0x1407ce61c: mov rsi, r8
    rsi = v7515;

    // 0x1407ce61f: sub rsi, rdi
    rsi = v7537;

    // 0x1407ce622: mov rax, rsi
    rax = v7539;

    // 0x1407ce625: sub rax, rbx
    rax = v7547;

    // 0x1407ce632: mov r9, r13
    r9 = v7017;

    // 0x1407ce63c: mov rcx, r9
    rcx = v7568;

    // 0x1407ce643: mov r10, r9
    r10 = v7568;

    // 0x1407ce66b: mov r9, r13
    r9 = v7017;

    // 0x1407ce675: mov rcx, r9
    rcx = v7629;

    // 0x1407ce67c: mov rax, r9
    rax = v7629;

    // 0x1407ce68d: mov r14, qword ptr [rbp - 0x18]
    r14 = v6479;

    // 0x1407ce6bd: mov r10, r13
    r10 = v7017;

    // 0x1407ce6c7: mov rcx, r10
    rcx = v7730;

    // 0x1407ce6ce: mov r11, r10
    r11 = v7730;

    // 0x1407ce6d5: shr r11, cl
    r11 = v7745;

    // 0x1407ce700: mov r11, r13
    r11 = v7017;

    // 0x1407ce70a: mov rcx, r11
    rcx = v7807;

    // 0x1407ce711: mov r15, r11
    r15 = v7807;

    // 0x1407ce73d: mov r11, rcx
    r11 = v7868;

    // 0x1407ce754: mov rcx, r13
    rcx = v7893;

    // 0x1407ce75b: mov r10, r13
    r10 = v7893;

    // 0x1407ce768: mov r8, r11
    r8 = v7922;

    // 0x1407ce795: sub rsi, rbx
    rsi = v7992;

    // 0x1407ce798: sub rsi, rdi
    rsi = v8000;

    // 0x1407ce7a8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4296;

    // 0x1407ce7ac: mov r11d, ecx
    r11 = t100;

    // 0x1407ce7af: and r11b, dl
    r11 = t157;

    // 0x1407ce7b6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7425;

    // 0x1407ce7be: mov r9, r14
    r9 = v8043;

    // 0x1407ce7c4: sub r9, rdi
    r9 = v8047;

    // 0x1407ce7c7: sub r9, rax
    r9 = v8055;

    // 0x1407ce7d4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3572;

    // 0x1407ce7d8: mov r12, rdx
    r12 = v8073;

    // 0x1407ce7db: xor r12, r15
    r12 = v8071;

    // 0x1407ce7e2: mov rcx, r12
    rcx = v8084;

    // 0x1407ce7e9: mov r10, r12
    r10 = v8084;

    // 0x1407ce7fd: add r8, r9
    r8 = v8113;

    // 0x1407ce811: mov r15, rdx
    r15 = v8073;

    // 0x1407ce814: xor r15, r9
    r15 = v8134;

    // 0x1407ce81b: mov rcx, r15
    rcx = v8145;

    // 0x1407ce822: mov r12, r15
    r12 = v8145;

    // 0x1407ce84b: sete r11b
    r11 = t158;

    // 0x1407ce859: mov r15, rdx
    r15 = v8073;

    // 0x1407ce85c: xor r15, r9
    r15 = v8210;

    // 0x1407ce863: mov rcx, r15
    rcx = v8221;

    // 0x1407ce86a: mov r12, r15
    r12 = v8221;

    // 0x1407ce899: mov r12, rdx
    r12 = v8073;

    // 0x1407ce89c: xor r12, r15
    r12 = v8280;

    // 0x1407ce8a3: mov rcx, r12
    rcx = v8291;

    // 0x1407ce8aa: mov r13, r12
    r13 = v8291;

    // 0x1407ce8d5: mov r13, rsi
    r13 = v8185;

    // 0x1407ce8f1: xor rdx, r9
    rdx = v8379;

    // 0x1407ce8f8: mov rcx, rdx
    rcx = v8388;

    // 0x1407ce8ff: mov r12, rdx
    r12 = v8388;

    // 0x1407ce906: shr r12, cl
    r12 = v8403;

    // 0x1407ce91a: mov rcx, r12
    rcx = v8428;

    // 0x1407ce91d: sub rcx, r14
    rcx = v8446;

    // 0x1407ce920: sub rcx, rdi
    rcx = v8448;

    // 0x1407ce923: sub rcx, rax
    rcx = v8456;

    // 0x1407ce926: sub rcx, r8
    rcx = v8464;

    // 0x1407ce936: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7425;

    // 0x1407ce93a: add rcx, qword ptr [rbp - 0xe8]
    rcx = v3232;

    // 0x1407ce941: add rcx, rbx
    rcx = v8492;

    // 0x1407ce944: add rcx, rdi
    rcx = v8500;

    // 0x1407ce947: add rcx, rax
    rcx = v8508;

    // 0x1407ce94a: add rcx, r8
    rcx = v8516;

    // 0x1407ce951: add rcx, rsi
    rcx = v8524;

    // 0x1407ce958: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3450;

    // 0x1407ce95c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3468;

    // 0x1407ce960: sub rsi, rcx
    rsi = t159;

    // 0x1407ce963: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7336;

    // 0x1407ce967: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7214;

    // 0x1407ce96b: or rdi, rbx
    rdi = v8569;

    // 0x1407ce96e: mov rax, rdi
    rax = v8571;

    // 0x1407ce971: mov r11, rdi
    r11 = v8571;

    // 0x1407ce978: mov r10, qword ptr [rbp - 0x78]
    r10 = v6997;

    // 0x1407ce97c: or rax, r10
    rax = v8593;

    // 0x1407ce97f: mov r14, qword ptr [rbp - 0x18]
    r14 = v7671;

    // 0x1407ce983: mov rdi, r14
    rdi = v8602;

    // 0x1407ce986: mov r9, r13
    r9 = v8352;

    // 0x1407ce989: or rdi, r13
    rdi = v8352;

    // 0x1407ce98c: or rdi, r15
    rdi = v8372;

    // 0x1407ce98f: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7922;

    // 0x1407ce996: or rdi, r12
    rdi = v8622;

    // 0x1407ce99d: or rdi, rax
    rdi = v8595;

    // 0x1407ce9a4: add rdi, rcx
    rdi = v8555;

    // 0x1407ce9b9: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3481;

    // 0x1407ce9c0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3268;

    // 0x1407ce9c7: sub rdi, r8
    rdi = t160;

    // 0x1407ce9ce: sub rcx, r8
    rcx = t161;

    // 0x1407ce9d1: sub rcx, rax
    rcx = v8697;

    // 0x1407ce9de: add rsi, rcx
    rsi = t162;

    // 0x1407ce9e1: lea rcx, [rax + r8]
    rcx = v8683;

    // 0x1407ce9e5: sub rdi, rax
    rdi = v8685;

    // 0x1407ce9e8: mov rax, rsi
    rax = v8715;

    // 0x1407ce9ef: add rcx, rax
    rcx = v8723;

    // 0x1407ce9f2: sub rdi, rax
    rdi = v8725;

    // 0x1407ce9f5: sub rsi, rax
    rsi = v8715;

    // 0x1407ce9f8: mov rax, r12
    rax = v8622;

    // 0x1407ce9ff: add rcx, rax
    rcx = v8739;

    // 0x1407cea02: sub rsi, rax
    rsi = v8755;

    // 0x1407cea05: sub rdi, rax
    rdi = v8747;

    // 0x1407cea0c: add rcx, rsi
    rcx = v8769;

    // 0x1407cea0f: mov rax, rdi
    rax = v8785;

    // 0x1407cea12: sub rax, rsi
    rax = v8805;

    // 0x1407cea19: add rax, rcx
    rax = v8797;

    // 0x1407cea23: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6867;

    // 0x1407cea2a: or rdx, r14
    rdx = v8838;

    // 0x1407cea2d: mov r13, r14
    r13 = v8602;

    // 0x1407cea37: or rdx, qword ptr [rbp - 0x100]
    rdx = v8849;

    // 0x1407cea4c: mov r8, qword ptr [rbp - 0x168]
    r8 = v2792;

    // 0x1407cea53: imul rsi, r8
    rsi = t163;

    // 0x1407cea57: or rdx, r11
    rdx = v8856;

    // 0x1407cea5a: imul rdx, r8
    rdx = v8867;

    // 0x1407cea68: mov rax, rdx
    rax = v8880;

    // 0x1407cea6b: imul rax, rdi
    rax = t164;

    // 0x1407cea6f: add rax, rsi
    rax = t165;

    // 0x1407cea72: imul rdx, rcx
    rdx = t166;

    // 0x1407cea80: mov rsi, r8
    rsi = v8867;

    // 0x1407cea83: imul r11, r8
    r11 = t167;

    // 0x1407cea87: imul rsi, rdi
    rsi = t168;

    // 0x1407cea8b: add r11, rdx
    r11 = t169;

    // 0x1407cea8e: add rsi, rdx
    rsi = t170;

    // 0x1407cea91: mov rcx, r11
    rcx = v8916;

    // 0x1407cea98: add rax, rcx
    rax = v8892;

    // 0x1407cea9b: sub rsi, rcx
    rsi = v8924;

    // 0x1407cea9e: sub r11, rcx
    r11 = v8916;

    // 0x1407ceaa5: mov rcx, r9
    rcx = v8606;

    // 0x1407ceaac: add rax, rsi
    rax = v8938;

    // 0x1407ceaaf: sub r11, rsi
    r11 = v8954;

    // 0x1407ceab6: add r11, rax
    r11 = v8979;

    // 0x1407ceabd: mov r8, qword ptr [rbp - 0x50]
    r8 = v2794;

    // 0x1407ceac1: mov r9, qword ptr [rbp - 0x150]
    r9 = v3749;

    // 0x1407ceacb: mov rax, r8
    rax = v9022;

    // 0x1407cead2: add r9, rax
    r9 = v9020;

    // 0x1407cead5: sub r8, rax
    r8 = v9022;

    // 0x1407ceadc: mov rax, qword ptr [rbp - 0x110]
    rax = v6699;

    // 0x1407ceaf8: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5308;

    // 0x1407ceaff: mov rdx, rbx
    rdx = v9072;

    // 0x1407ceb16: lea rax, [r9 + rdi]
    rax = v9036;

    // 0x1407ceb1a: sub r8, rdi
    r8 = v9044;

    // 0x1407ceb1d: sub rdx, rdi
    rdx = v9076;

    // 0x1407ceb20: sub rsi, rdi
    rsi = v9090;

    // 0x1407ceb23: mov rdi, r8
    rdi = v9100;

    // 0x1407ceb2b: add rax, rdi
    rax = v9098;

    // 0x1407ceb2e: sub rdx, rdi
    rdx = v9108;

    // 0x1407ceb31: sub rsi, rdi
    rsi = v9116;

    // 0x1407ceb34: mov rdi, rdx
    rdi = v9138;

    // 0x1407ceb3b: add rax, rdi
    rax = v9130;

    // 0x1407ceb3e: sub rsi, rdi
    rsi = v9146;

    // 0x1407ceb41: sub rdx, rdi
    rdx = v9138;

    // 0x1407ceb44: mov rdi, rsi
    rdi = v9168;

    // 0x1407ceb4b: add rax, rdi
    rax = v9160;

    // 0x1407ceb4e: sub rdx, rdi
    rdx = v9176;

    // 0x1407ceb51: sub rsi, rdi
    rsi = v9168;

    // 0x1407ceb58: add rax, rdx
    rax = v9190;

    // 0x1407ceb5b: sub rsi, rdx
    rsi = v9206;

    // 0x1407ceb66: add rsi, rax
    rsi = v9218;

    // 0x1407ceb69: mov rax, qword ptr [rbp - 0x28]
    rax = v4296;

    // 0x1407ceb6d: xor al, 1
    rax = t171;

    // 0x1407ceb6f: or al, byte ptr [rbp - 1]
    rax = t172;

    // 0x1407ceb72: movzx eax, al
    rax = t173;

    // 0x1407ceb85: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3520;

    // 0x1407ceb94: add rcx, rdx
    rcx = v9293;

    // 0x1407ceb9b: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4434;

    // 0x1407ceba2: add rdx, rdx
    rdx = v9322;

    // 0x1407ceba5: mov rax, qword ptr [rbp - 0xc0]
    rax = v4340;

    // 0x1407cebac: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4414;

    // 0x1407cebb3: add rax, rdi
    rax = v9334;

    // 0x1407cebb6: mov r10, rax
    r10 = v9336;

    // 0x1407cebb9: sub r10, rdx
    r10 = v9344;

    // 0x1407cebca: mov rax, qword ptr [rbp - 0x80]
    rax = v6714;

    // 0x1407cebe3: or r10, rdx
    r10 = v9396;

    // 0x1407cebf0: mov rdx, rbx
    rdx = v9072;

    // 0x1407cebf3: xor rdx, rax
    rdx = v9419;

    // 0x1407cebfa: mov rcx, rdx
    rcx = v9430;

    // 0x1407cec01: mov r8, rdx
    r8 = v9430;

    // 0x1407cec18: xor rbx, r12
    rbx = v9466;

    // 0x1407cec1f: mov rcx, rbx
    rcx = v9475;

    // 0x1407cec26: mov r8, rbx
    r8 = v9475;

    // 0x1407cec50: mov r15, qword ptr [rbp - 0x158]
    r15 = v4344;

    // 0x1407cec77: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3533;

    // 0x1407cec7e: sub r10, r8
    r10 = v9586;

    // 0x1407cec8a: mov r8, r11
    r8 = v9604;

    // 0x1407cecb2: mov r15, qword ptr [rbp - 0x20]
    r15 = v8536;

    // 0x1407cecc2: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3093;

    // 0x1407ceccc: mov r13, qword ptr [rbp - 0x68]
    r13 = v8653;

    // 0x1407cecd4: mov r14, qword ptr [rbp - 0x90]
    r14 = v8819;

    // 0x1407cecdf: mov r14, qword ptr [rbp - 0x38]
    r14 = v8999;

    // 0x1407ced0c: mov rax, qword ptr [rbp - 0xc0]
    rax = v4340;

    // 0x1407ced1d: mov rdi, rax
    rdi = v9811;

    // 0x1407ced20: add rsi, rsi
    rsi = v9824;

    // 0x1407ced23: mov rax, rcx
    rax = v9822;

    // 0x1407ced26: sub rax, rsi
    rax = v9841;

    // 0x1407ced32: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9303;

    // 0x1407ced3d: mov rdi, r15
    rdi = v9678;

    // 0x1407ced57: or rax, rsi
    rax = v9908;

    // 0x1407ced5e: sub rdx, r11
    rdx = v9922;

    // 0x1407ced74: mov rcx, r8
    rcx = v9608;

    // 0x1407ced77: sub rcx, rdx
    rcx = v9944;

    // 0x1407ced7a: add rcx, rsi
    rcx = v9940;

    // 0x1407ced7d: mov r15, qword ptr [rbp - 0x18]
    r15 = v7671;

    // 0x1407ced85: add rcx, rdx
    rcx = v9934;

    // 0x1407ced96: sub r8, rcx
    r8 = v9608;

    // 0x1407ced99: add r8, rdx
    r8 = v9978;

    // 0x1407ceda6: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3533;

    // 0x1407cedbf: add r11, rcx
    r11 = v9968;

    // 0x1407cedc2: sub rax, rcx
    rax = v10002;

    // 0x1407cedc5: sub rdx, rcx
    rdx = v10008;

    // 0x1407cedc8: sub rax, r10
    rax = v10020;

    // 0x1407cedcb: sub rdx, r10
    rdx = v10028;

    // 0x1407cedce: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7922;

    // 0x1407cedd9: add r11, r8
    r11 = v10054;

    // 0x1407ceddc: sub rax, r8
    rax = v10036;

    // 0x1407ceddf: sub rdx, r8
    rdx = v10044;

    // 0x1407cede7: add r11, rax
    r11 = v10082;

    // 0x1407cedea: sub rdx, rax
    rdx = v10074;

    // 0x1407cedf2: add rdx, r11
    rdx = v10086;

    // 0x1407cedfc: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3559;

    // 0x1407cee03: mov rcx, rdi
    rcx = v10125;

    // 0x1407cee06: mov rax, qword ptr [rbp - 0x178]
    rax = v3546;

    // 0x1407cee0d: sub rcx, rax
    rcx = t174;

    // 0x1407cee15: add rcx, rax
    rcx = v10129;

    // 0x1407cee22: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6093;

    // 0x1407cee2d: sub r8, rcx
    r8 = t175;

    // 0x1407cee30: mov r13, qword ptr [rbp - 0x70]
    r13 = v7214;

    // 0x1407cee38: add r8, rcx
    r8 = v10143;

    // 0x1407cee42: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5977;

    // 0x1407cee92: imul rdx, rdi
    rdx = t176;

    // 0x1407cee96: sub rax, r8
    rax = t177;

    // 0x1407cee99: mov r10, qword ptr [rbp - 0x10]
    r10 = v7336;

    // 0x1407ceea1: sub rcx, r8
    rcx = t178;

    // 0x1407ceea4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3876;

    // 0x1407ceeab: sub rdi, r8
    rdi = t179;

    // 0x1407ceeae: sub rdx, r8
    rdx = t180;

    // 0x1407ceeb1: lea rsi, [r8 + rax]
    rsi = v10173;

    // 0x1407ceeb5: sub rcx, rax
    rcx = v10293;

    // 0x1407ceeb8: sub rdi, rax
    rdi = v10303;

    // 0x1407ceebb: sub rdx, rax
    rdx = v10311;

    // 0x1407ceebe: mov rbx, r15
    rbx = v9962;

    // 0x1407ceec5: add rsi, rcx
    rsi = v10319;

    // 0x1407ceec8: sub rdi, rcx
    rdi = v10329;

    // 0x1407ceecb: sub rdx, rcx
    rdx = v10337;

    // 0x1407ceece: mov rax, rdi
    rax = v10359;

    // 0x1407ceed5: mov r15, r9
    r15 = v10052;

    // 0x1407ceed8: add rsi, rax
    rsi = v10351;

    // 0x1407ceedb: sub rdx, rax
    rdx = v10367;

    // 0x1407ceede: sub rdi, rax
    rdi = v10359;

    // 0x1407ceee1: mov r11, qword ptr [rbp - 0x30]
    r11 = v8606;

    // 0x1407ceee9: add rsi, rdx
    rsi = v10383;

    // 0x1407ceeec: sub rdi, rdx
    rdi = v10399;

    // 0x1407ceeef: mov r14, qword ptr [rbp - 0x40]
    r14 = v8372;

    // 0x1407ceef7: add rdi, rsi
    rdi = v10413;

    // 0x1407ceefa: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3093;

    // 0x1407cef13: mov r8, qword ptr [rbp - 0x130]
    r8 = v6729;

    // 0x1407cef21: lea rax, [r8 + rdx]
    rax = v10458;

    // 0x1407cef25: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7407;

    // 0x1407cef40: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7515;

    // 0x1407cef4a: add rdx, rcx
    rdx = v10494;

    // 0x1407cef4d: sub rdi, rdx
    rdi = v10500;

    // 0x1407cef5d: mov r9, rdi
    r9 = v10516;

    // 0x1407cef75: sub r9, rsi
    r9 = v10534;

    // 0x1407cef7f: add rdx, r8
    rdx = v10458;

    // 0x1407cef82: lea r8, [rdx + rsi]
    r8 = v10570;

    // 0x1407cef86: add r8, rdi
    r8 = v10578;

    // 0x1407cef9a: mov r8, qword ptr [rbp - 0x108]
    r8 = v8428;

    // 0x1407cefa4: sub r8, rsi
    r8 = v10604;

    // 0x1407cefa7: sub r8, rdi
    r8 = v10612;

    // 0x1407cefaa: sub r8, r9
    r8 = v10620;

    // 0x1407cefc5: add rax, rcx
    rax = v10650;

    // 0x1407cefc8: add rax, rsi
    rax = v10658;

    // 0x1407cefcb: add rax, rdi
    rax = v10666;

    // 0x1407cefce: add rax, r9
    rax = v10674;

    // 0x1407cefde: add rcx, rdx
    rcx = v10692;

    // 0x1407ceff3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6997;

    // 0x1407cf013: add rdx, rcx
    rdx = v10733;

    // 0x1407cf01b: sub rcx, rdx
    rcx = v10729;

    // 0x1407cf01e: mov rsi, rdx
    rsi = v10743;

    // 0x1407cf02b: add rdx, rcx
    rdx = v10757;

    // 0x1407cf033: add rax, qword ptr [rbp - 0xe0]
    rax = v3507;

    // 0x1407cf03a: add rax, rsi
    rax = v10771;

    // 0x1407cf03d: add rax, rdx
    rax = v10779;

    // 0x1407cf058: pop rbp
    rbp = v2057;

    // 0x1403a8f6e: mov rsp, r12
    rsp = v10443;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9691;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9704;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9717;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9249;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9868;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10106;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10435;

    // 0x14038d2f8: pop rax
    rax = v10871;

    // 0x14038d313: pop rax
    rax = v11139;

    // 0x14038d3d5: pop rbx
    rbx = v10889;

    // 0x14038d3d6: pop rax
    rax = v11186;

    // 0x142368f57: mov rax, qword ptr [r12 + 0xb8]
    rax = v11248;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11564;

    // 0x14038efcd: mov rsp, r12
    rsp = v11531;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;

    // 0x14038f004: mov r12, rsp
    r12 = v11604;

    // 0x1400dc98e: mov rbp, rsp
    rbp = v12598;

    // 0x1400dc995: mov rax, qword ptr [r12]
    rax = v10839;

    // 0x1400dc99d: mov r15, qword ptr [r12 + 0x28]
    r15 = v10845;

    // 0x1400dc9a7: mov r13, qword ptr [r12 + 0x48]
    r13 = v10851;

    // 0x1400dc9b0: mov r9, qword ptr [r12 + 0x80]
    r9 = v10859;

    // 0x1400dc9cc: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v10869;

    // 0x1400dc9d8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v10873;

    // 0x1400dc9e0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v10875;

    // 0x1400dc9e8: mov r11, qword ptr [r12 + 0x118]
    r11 = v10881;

    // 0x1400dc9f0: mov r10, qword ptr [r12 + 0x148]
    r10 = v11261;

    // 0x1400dc9f8: mov r14, qword ptr [r12 + 0x150]
    r14 = v10891;

    // 0x1400dca00: mov rbx, qword ptr [r12 + 0x168]
    rbx = v10895;

    // 0x1400dca54: cmovne r11, rax
    r11 = t191;

    // 0x1400dca62: cmovne rdi, r13
    rdi = t192;

    // 0x1400dca75: cmove rax, rdx
    rax = t193;

    // 0x1400dca80: cmove rsi, rdx
    rsi = t194;

    // 0x1400dca84: cmovne r10, rbx
    r10 = t195;

    // 0x1400dca88: mov rax, qword ptr [rax]
    rax = v3093;

    // 0x1400dca95: cmovne r14, rdx
    r14 = t196;

    // 0x1400dca99: mov r9, qword ptr [rsi]
    r9 = v3093;

    // 0x1400dca9c: cmove r9, rbx
    r9 = t197;

    // 0x1400dcaa6: cmove rdx, qword ptr [rbp - 0x20]
    rdx = t198;

    // 0x1400dcaab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12620;

    // 0x1400dcaaf: xor r13, rdi
    r13 = t199;

    // 0x1400dcab5: mov rsi, r13
    rsi = v12874;

    // 0x1400dcab8: cmove rsi, r15
    rsi = t200;

    // 0x1400dcabc: cmove r15, qword ptr [rbp - 0x18]
    r15 = t201;

    // 0x1400dcac1: cmove r13, qword ptr [rbp - 0x10]
    r13 = t202;

    // 0x1400dcacd: cmove rax, rdi
    rax = t203;

    // 0x1400dcadf: cmove rbx, rdi
    rbx = t204;

    // 0x1400dcb1a: mov rax, qword ptr [rbp - 8]
    rax = v12821;

    // 0x1400dcb4e: pop rbp
    rbp = v10881;

    // 0x142427936: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v12988;

    // 0x142427956: mov rsi, qword ptr [rcx + 0x58]
    rsi = v12686;

    // 0x14242795a: mov rdi, qword ptr [rcx + 0x60]
    rdi = v12684;

    // 0x14242795e: mov r8, qword ptr [rcx + 0x68]
    r8 = v12688;

    // 0x142427962: mov r9, qword ptr [rcx + 0x70]
    r9 = v12650;

    // 0x142427966: mov r10, qword ptr [rcx + 0x78]
    r10 = v12635;

    // 0x14242796a: mov r11, qword ptr [rcx + 0x80]
    r11 = v12680;

    // 0x142427971: mov rbx, qword ptr [rcx + 0x88]
    rbx = v12637;

    // 0x142427978: mov rcx, qword ptr [rcx + 0x90]
    rcx = v12682;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v13231;

    // 0x14038d534: mov rsp, r12
    rsp = v12579;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;
    zmm0 = t211;
    zmm0 = t212;
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;

    // 0x14038d56b: mov r12, rsp
    r12 = v14062;

    // 0x141f87bfd: mov rax, qword ptr [r12 + 0x190]
    rax = v13119;

    // 0x1403b81ac: mov rsp, r12
    rsp = v14071;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12910;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12890;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v13117;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v13111;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12870;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v13115;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v14090;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13107;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13105;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v13109;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12854;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v14160;

    // 0x14038d0c9: pop rax
    rax = v14417;

    // 0x14038d18b: pop rbx
    rbx = v14178;

    // 0x14038d18c: pop rax
    rax = v14464;

    // 0x140019907: mov rax, qword ptr [r12]
    rax = v14813;

    // 0x140aa65fb: mov rbp, rsp
    rbp = v14906;

    // 0x140aa65fe: sub rsp, 0x3a8
    rsp = 0x7fff001fea88;

    // 0x140aa6605: mov r13, qword ptr [r12 + 0x50]
    r13 = v14140;

    // 0x140aa660a: mov r14, qword ptr [r12 + 0x198]
    r14 = v14867;

    // 0x140aa6619: sub rax, r13
    rax = t216;

    // 0x140aa6635: mov r15, rdx
    r15 = v14970;

    // 0x140aa6658: mov r11, qword ptr [r12 + 0xf0]
    r11 = v14542;

    // 0x140aa666d: setb bl
    rbx = t217;

    // 0x140aa667d: mov rsi, r11
    rsi = v15015;

    // 0x140aa6680: xor rsi, rdx
    rsi = v15033;

    // 0x140aa6687: mov rcx, rsi
    rcx = v15044;

    // 0x140aa668e: mov r10, rsi
    r10 = v15044;

    // 0x140aa66a2: mov r8, r11
    r8 = v15015;

    // 0x140aa66a5: xor r8, rdi
    r8 = v15073;

    // 0x140aa66ac: mov rcx, r8
    rcx = v15084;

    // 0x140aa66b3: mov r9, r8
    r9 = v15084;

    // 0x140aa66e5: mov rsi, r11
    rsi = v15015;

    // 0x140aa66e8: xor rsi, rdx
    rsi = v15151;

    // 0x140aa66ef: mov rcx, rsi
    rcx = v15162;

    // 0x140aa66f6: mov rdi, rsi
    rdi = v15162;

    // 0x140aa6703: mov ecx, ebx
    rcx = t218;

    // 0x140aa6705: or cl, r15b
    rcx = t219;

    // 0x140aa670f: mov r15, r10
    r15 = v15120;

    // 0x140aa6729: imul rax, rbx
    rax = v14934;

    // 0x140aa6749: or r9, r8
    r9 = v15144;

    // 0x140aa6768: mov r10, r11
    r10 = v15015;

    // 0x140aa676b: xor r10, r8
    r10 = v15293;

    // 0x140aa6772: mov rcx, r10
    rcx = v15315;

    // 0x140aa6779: mov r9, r10
    r9 = v15315;

    // 0x140aa678a: mov rcx, qword ptr [r12]
    rcx = v14846;

    // 0x140aa6795: mov rcx, qword ptr [r12 + 8]
    rcx = v14128;

    // 0x140aa67a1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v14134;

    // 0x140aa67ad: mov rcx, qword ptr [r12 + 0x48]
    rcx = v14138;

    // 0x140aa67b9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v14148;

    // 0x140aa67c8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v14451;

    // 0x140aa67d4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v14526;

    // 0x140aa67e3: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v14158;

    // 0x140aa67f2: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v14162;

    // 0x140aa6801: mov rcx, qword ptr [r12 + 0x120]
    rcx = v14170;

    // 0x140aa6810: mov rcx, qword ptr [r12 + 0x128]
    rcx = v14172;

    // 0x140aa681f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v14539;

    // 0x140aa682e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v14180;

    // 0x140aa683d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14184;

    // 0x140aa6886: imul rax, r10
    rax = v15599;

    // 0x140aa689a: mov r9, rbx
    r9 = v15241;

    // 0x140aa689d: imul rdx, rbx
    rdx = v15615;

    // 0x140aa68d3: imul rdx, r10
    rdx = v15679;

    // 0x140aa68e0: imul rcx, rbx
    rcx = v15693;

    // 0x140aa6919: imul rdx, r10
    rdx = v15755;

    // 0x140aa6926: imul rcx, rbx
    rcx = v15769;

    // 0x140aa695f: imul rdx, r10
    rdx = v15831;

    // 0x140aa696c: imul rcx, rbx
    rcx = v15845;

    // 0x140aa69a5: mov r15, r8
    r15 = v15597;

    // 0x140aa69a8: imul rdx, r10
    rdx = v15907;

    // 0x140aa69b5: imul rcx, rbx
    rcx = v15923;

    // 0x140aa69f7: mov rsi, rcx
    rsi = v16008;

    // 0x140aa6a0e: mov rax, r8
    rax = v15597;

    // 0x140aa6a21: mov rax, r13
    rax = v15605;

    // 0x140aa6a24: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v15407;

    // 0x140aa6a2b: sub rax, rbx
    rax = t220;

    // 0x140aa6a2e: imul rsi, rax
    rsi = v16056;

    // 0x140aa6a32: sub rcx, rbx
    rcx = t221;

    // 0x140aa6a35: sub rcx, rsi
    rcx = t222;

    // 0x140aa6a42: add rdi, rcx
    rdi = t223;

    // 0x140aa6a45: imul rdx, r10
    rdx = v16044;

    // 0x140aa6a49: add rdi, rdx
    rdi = t224;

    // 0x140aa6a4c: sub rax, rsi
    rax = t225;

    // 0x140aa6a4f: lea rcx, [rsi + rbx]
    rcx = t226;

    // 0x140aa6a53: imul rdi, qword ptr [rbp - 0x158]
    rdi = v16098;

    // 0x140aa6a5b: add rcx, rdi
    rcx = t227;

    // 0x140aa6a5e: sub rax, rdi
    rax = t228;

    // 0x140aa6a61: imul rax, qword ptr [rbp - 0x118]
    rax = v16128;

    // 0x140aa6a91: mov rdx, r8
    rdx = v15597;

    // 0x140aa6a94: mov r11, qword ptr [rbp - 0xa8]
    r11 = v15015;

    // 0x140aa6a9b: sub rdx, r11
    rdx = v16183;

    // 0x140aa6a9e: imul rdx, r10
    rdx = v16187;

    // 0x140aa6aa2: mov rsi, r13
    rsi = v15605;

    // 0x140aa6aa5: sub rsi, r11
    rsi = v16199;

    // 0x140aa6aab: add rdx, r11
    rdx = v16195;

    // 0x140aa6aae: imul rsi, r9
    rsi = v16209;

    // 0x140aa6aca: mov r8, r11
    r8 = v16185;

    // 0x140aa6acd: mov r9, r11
    r9 = v16185;

    // 0x140aa6af8: or rax, rdi
    rax = v16249;

    // 0x140aa6b03: mov rdx, r8
    rdx = v16258;

    // 0x140aa6b0f: mov r11, rdx
    r11 = v16354;

    // 0x140aa6b31: or rax, rcx
    rax = v16403;

    // 0x140aa6b34: mov rcx, r15
    rcx = v15909;

    // 0x140aa6b41: imul rcx, r10
    rcx = v16419;

    // 0x140aa6b45: mov rdx, r13
    rdx = v15605;

    // 0x140aa6b48: mov rbx, r13
    rbx = v15605;

    // 0x140aa6b54: mov r13, qword ptr [rbp - 0x18]
    r13 = v15241;

    // 0x140aa6b58: imul rdx, r13
    rdx = v16462;

    // 0x140aa6b82: mov rdx, rcx
    rdx = v16532;

    // 0x140aa6b89: or r8, rdx
    r8 = v16508;

    // 0x140aa6ba3: or r8, rdx
    r8 = v16588;

    // 0x140aa6ba9: imul r15, r10
    r15 = v16602;

    // 0x140aa6bb7: imul rbx, r13
    rbx = v16633;

    // 0x140aa6bc5: mov r9, qword ptr [rbp - 0x160]
    r9 = v15723;

    // 0x140aa6bd2: mov r10, qword ptr [rbp - 0x168]
    r10 = v15799;

    // 0x140aa6beb: mov r14, r10
    r14 = v16669;

    // 0x140aa6bf1: mov r15, r9
    r15 = v16658;

    // 0x140aa6bfd: mov r11, rax
    r11 = v16693;

    // 0x140aa6c13: mov rdx, rdi
    rdx = v16726;

    // 0x140aa6c54: mov r15, rdx
    r15 = v16829;

    // 0x140aa6cf9: mov rax, qword ptr [rbp - 0x160]
    rax = v15723;

    // 0x140aa6d07: mov rax, qword ptr [rbp - 0x168]
    rax = v15799;

    // 0x140aa6d30: mov rax, qword ptr [rbp - 0x1d8]
    rax = v16693;

    // 0x140aa6d46: mov r13, qword ptr [rbp - 0x188]
    r13 = v16900;

    // 0x140aa6d60: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16809;

    // 0x140aa6dab: mov r15, qword ptr [rbp - 0x78]
    r15 = v16949;

    // 0x140aa6daf: mov rcx, qword ptr [rbp - 0x190]
    rcx = v16867;

    // 0x140aa6e04: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16610;

    // 0x140aa6e33: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v15015;

    // 0x140aa6e47: mov rax, qword ptr [rbp - 0xe0]
    rax = v16262;

    // 0x140aa6e57: or rsi, rax
    rsi = v17547;

    // 0x140aa6e5f: mov rax, qword ptr [rbp - 0xb8]
    rax = v16354;

    // 0x140aa6e7e: or rsi, rax
    rsi = v17624;

    // 0x140aa6e81: mov r8, rsi
    r8 = v17631;

    // 0x140aa6e84: mov rax, rdi
    rax = v17541;

    // 0x140aa6ece: mov rsi, rcx
    rsi = v17733;

    // 0x140aa6ed8: mov rax, qword ptr [rbp - 0x150]
    rax = v15875;

    // 0x140aa6ee7: mov rdi, rax
    rdi = v17754;

    // 0x140aa6eff: imul r9, qword ptr [rbp - 0x88]
    r9 = v17806;

    // 0x140aa6f1b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v17839;

    // 0x140aa6f26: mov r8, rdi
    r8 = v17781;

    // 0x140aa6fa2: mov r15, rdi
    r15 = v18040;

    // 0x140aa7054: mov r11, qword ptr [rbp - 0x150]
    r11 = v15875;

    // 0x140aa7074: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v18040;

    // 0x140aa709c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v15015;

    // 0x140aa70de: mov rdi, qword ptr [rbp - 0x68]
    rdi = v16641;

    // 0x140aa70e2: mov r14, qword ptr [rbp - 0x80]
    r14 = v17458;

    // 0x140aa711a: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v18344;

    // 0x140aa718e: mov rax, qword ptr [rbp - 0x110]
    rax = v17638;

    // 0x140aa7195: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v17814;

    // 0x140aa71bf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17847;

    // 0x140aa71c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v15015;

    // 0x140aa71dd: mov rax, qword ptr [rbp - 0xe0]
    rax = v16262;

    // 0x140aa71ed: or r12, rax
    r12 = v18853;

    // 0x140aa71f5: mov rax, qword ptr [rbp - 0xb8]
    rax = v16354;

    // 0x140aa7214: or r12, rax
    r12 = v18930;

    // 0x140aa7217: mov r8, qword ptr [rbp - 0x108]
    r8 = v15964;

    // 0x140aa7221: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15647;

    // 0x140aa723b: imul rdi, qword ptr [rbp - 0x88]
    rdi = v18979;

    // 0x140aa7254: imul rcx, qword ptr [rbp - 0x18]
    rcx = v19012;

    // 0x140aa7262: mov r10, rdx
    r10 = v18948;

    // 0x140aa72b9: mov r9, rdx
    r9 = v19146;

    // 0x140aa737f: mov rdx, r8
    rdx = v18944;

    // 0x140aa738d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15647;

    // 0x140aa73e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19146;

    // 0x140aa7456: mov rdi, qword ptr [rbp - 0x28]
    rdi = v18987;

    // 0x140aa74a8: mov rax, qword ptr [rbp - 0xa8]
    rax = v15015;

    // 0x140aa74be: mov r11, rcx
    r11 = v19914;

    // 0x140aa74c4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v16262;

    // 0x140aa74cd: mov rdx, rcx
    rdx = v19942;

    // 0x140aa74d4: or r11, rdx
    r11 = v19936;

    // 0x140aa74fb: or r11, rdx
    r11 = v20006;

    // 0x140aa74fe: mov rax, qword ptr [rbp - 0x120]
    rax = v14928;

    // 0x140aa7505: mov edx, eax
    rdx = t229;

    // 0x140aa7507: shr edx, 2
    rdx = t230;

    // 0x140aa750f: and edx, ecx
    rdx = t231;

    // 0x140aa7517: mov edi, eax
    rdi = t232;

    // 0x140aa7519: shr edi, 0xe
    rdi = t233;

    // 0x140aa751c: and edi, ecx
    rdi = t234;

    // 0x140aa7524: imul esi, edx, 0x54
    rsi = t235;

    // 0x140aa752d: shl esi, 0xc
    rsi = t236;

    // 0x140aa7530: imul eax, edx, 0xb01
    rax = t237;

    // 0x140aa753c: add esi, eax
    rsi = t238;

    // 0x140aa753e: imul eax, edi, 0xb01
    rax = t239;

    // 0x140aa754b: shl eax, 0xc
    rax = t240;

    // 0x140aa754e: add eax, esi
    rax = t241;

    // 0x140aa7550: mov r9, rax
    r9 = v20142;

    // 0x140aa7553: mov rax, qword ptr [rbp - 0x40]
    rax = v16140;

    // 0x140aa755e: lea edx, [rax + r9]
    rdx = t241;

    // 0x140aa7562: mov r10, rax
    r10 = v20152;

    // 0x140aa7565: mov edi, edx
    rdi = t241;

    // 0x140aa7567: sub edx, ecx
    rdx = t241;

    // 0x140aa757a: imul rcx, qword ptr [rbp - 0x88]
    rcx = v20198;

    // 0x140aa7596: imul rax, qword ptr [rbp - 0x18]
    rax = v20231;

    // 0x140aa75a5: mov r11, r10
    r11 = v20173;

    // 0x140aa75b4: and esi, eax
    rsi = t242;

    // 0x140aa75c3: mov esi, r9d
    rsi = t241;

    // 0x140aa75c6: and esi, eax
    rsi = t243;

    // 0x140aa75c8: mov r13, rsi
    r13 = v20298;

    // 0x140aa75d2: mov eax, r9d
    rax = t241;

    // 0x140aa75d5: and eax, ebx
    rax = t244;

    // 0x140aa75dd: and edi, ebx
    rdi = t245;

    // 0x140aa75e5: mov esi, edx
    rsi = t241;

    // 0x140aa75e7: and esi, r15d
    rsi = t246;

    // 0x140aa75ea: add esi, esi
    rsi = t247;

    // 0x140aa75ec: add r15d, edx
    r15 = t248;

    // 0x140aa75ef: neg esi
    rsi = t249;

    // 0x140aa75f1: lea r10d, [rdx + rsi]
    r10 = t250;

    // 0x140aa75f5: add r10d, 0x147
    r10 = t251;

    // 0x140aa75fc: mov r9d, edx
    r9 = t241;

    // 0x140aa7604: and r9d, eax
    r9 = t252;

    // 0x140aa7607: and r15d, eax
    r15 = t253;

    // 0x140aa760a: and r10d, eax
    r10 = t254;

    // 0x140aa7616: mov r12, rdx
    r12 = v20424;

    // 0x140aa7623: mov esi, r13d
    rsi = t243;

    // 0x140aa7626: shr esi, 0xb
    rsi = t255;

    // 0x140aa7629: mov edx, esi
    rdx = t255;

    // 0x140aa762f: and edx, eax
    rdx = t256;

    // 0x140aa7649: mov eax, r13d
    rax = t243;

    // 0x140aa764c: shr eax, 0xa
    rax = t257;

    // 0x140aa7660: seta dl
    rdx = t258;

    // 0x140aa7663: add esi, r12d
    rsi = t255;

    // 0x140aa7666: add esi, edx
    rsi = t259;

    // 0x140aa7668: mov eax, esi
    rax = t259;

    // 0x140aa766a: and eax, r8d
    rax = t260;

    // 0x140aa766d: mov ebx, eax
    rbx = t260;

    // 0x140aa7675: sub esi, r13d
    rsi = t259;

    // 0x140aa7687: sub esi, eax
    rsi = t259;

    // 0x140aa7689: mov eax, esi
    rax = t259;

    // 0x140aa768b: and eax, r8d
    rax = t261;

    // 0x140aa7698: mov r9d, esi
    r9 = t259;

    // 0x140aa769b: adc r9w, 0
    r9 = t262;

    // 0x140aa76a0: add esi, esi
    rsi = t263;

    // 0x140aa76a2: and esi, 0x1f0
    rsi = t264;

    // 0x140aa76af: seta r12b
    r12 = t265;

    // 0x140aa76b3: add r9d, 0xf8
    r9 = t266;

    // 0x140aa76ba: mov r15d, r9d
    r15 = t266;

    // 0x140aa76bd: sub r9d, r12d
    r9 = t267;

    // 0x140aa76c0: sub r9d, esi
    r9 = t268;

    // 0x140aa76c3: mov eax, r9d
    rax = t268;

    // 0x140aa76c6: shl r9d, 0xb
    r9 = t269;

    // 0x140aa76ca: or r9d, r10d
    r9 = t270;

    // 0x140aa76cd: and r15d, r8d
    r15 = t271;

    // 0x140aa76d0: and eax, r8d
    rax = t272;

    // 0x140aa76e9: seta cl
    rcx = t273;

    // 0x140aa76ec: mov rdi, qword ptr [rbp - 0x28]
    rdi = v20456;

    // 0x140aa76f0: lea r10d, [rdx + rdi]
    r10 = t274;

    // 0x140aa76fd: sete dil
    rdi = t275;

    // 0x140aa7701: and edi, edx
    rdi = t276;

    // 0x140aa7703: or edi, ecx
    rdi = t277;

    // 0x140aa7705: imul ecx, dword ptr [rbp - 0x238], 0xfd6
    rcx = t278;

    // 0x140aa770f: imul ebx, dword ptr [rbp - 0x230], 0x54
    rbx = t279;

    // 0x140aa7716: add ebx, ecx
    rbx = t280;

    // 0x140aa7718: mov rcx, qword ptr [rbp - 0x120]
    rcx = v14928;

    // 0x140aa771f: shr rcx, 0x1a
    rcx = t281;

    // 0x140aa7729: and ecx, r10d
    rcx = t282;

    // 0x140aa772c: mov r8, qword ptr [rbp - 0x200]
    r8 = v20298;

    // 0x140aa7733: mov r10d, r8d
    r10 = t243;

    // 0x140aa7736: shr r10d, 0x16
    r10 = t283;

    // 0x140aa773a: mov r14d, dword ptr [rbp - 0x240]
    r14 = t235;

    // 0x140aa7741: shr r14d, 0xc
    r14 = t284;

    // 0x140aa7745: mov rax, qword ptr [rbp - 0x220]
    rax = v20118;

    // 0x140aa774c: shr eax, 0xc
    rax = t285;

    // 0x140aa774f: imul ecx, ecx, 0xb01
    rcx = t286;

    // 0x140aa7758: mov edx, dword ptr [rbp - 0x228]
    rdx = t242;

    // 0x140aa7764: seta r11b
    r11 = t287;

    // 0x140aa7768: add ecx, ebx
    rcx = t288;

    // 0x140aa776a: add eax, r14d
    rax = t289;

    // 0x140aa776d: add eax, ecx
    rax = t290;

    // 0x140aa7772: adc eax, r11d
    rax = t291;

    // 0x140aa7775: lea edx, [r10 + rax*4]
    rdx = t292;

    // 0x140aa7780: shr r8d, 0x15
    r8 = t293;

    // 0x140aa7784: lea r8d, [r8 + rax*8]
    r8 = t294;

    // 0x140aa778f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16140;

    // 0x140aa779f: mov r8, qword ptr [rbp - 0x58]
    r8 = v20769;

    // 0x140aa77a3: add edx, r8d
    rdx = t292;

    // 0x140aa77a6: sub edx, ecx
    rdx = t292;

    // 0x140aa77a8: add edx, edi
    rdx = t295;

    // 0x140aa77ac: mov r11d, dword ptr [rbp - 0x210]
    r11 = t261;

    // 0x140aa77be: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v19020;

    // 0x140aa77c5: mov r8, qword ptr [rbp - 0x90]
    r8 = v19794;

    // 0x140aa77f4: sub edx, edi
    rdx = t295;

    // 0x140aa77f6: mov ecx, edx
    rcx = t295;

    // 0x140aa77f8: and ecx, 0x1a9
    rcx = t296;

    // 0x140aa7808: seta dil
    rdi = t297;

    // 0x140aa780f: mov ebx, r12d
    rbx = t298;

    // 0x140aa7812: or bx, si
    rbx = t299;

    // 0x140aa7815: sete r8b
    r8 = t300;

    // 0x140aa7819: and r8d, r12d
    r8 = t301;

    // 0x140aa781c: or r8d, edi
    r8 = t302;

    // 0x140aa7823: mov rsi, qword ptr [rbp - 0x178]
    rsi = v20013;

    // 0x140aa782a: mov rdi, qword ptr [rbp - 0x258]
    rdi = v20206;

    // 0x140aa7835: lea ecx, [r8 + rcx*2]
    rcx = t303;

    // 0x140aa7839: adc dx, 0
    rdx = t304;

    // 0x140aa783d: sub edx, ecx
    rdx = t305;

    // 0x140aa783f: shl edx, 0x16
    rdx = t306;

    // 0x140aa7847: and r9d, ecx
    r9 = t307;

    // 0x140aa784a: lea eax, [rdx + r9]
    rax = t308;

    // 0x140aa784e: add eax, 0x6a400000
    rax = t309;

    // 0x140aa7853: mov rcx, qword ptr [rbp - 0x180]
    rcx = v20239;

    // 0x140aa785d: mov r11, qword ptr [rbp - 0x38]
    r11 = v15420;

    // 0x140aa7861: mov rax, r11
    rax = v21284;

    // 0x140aa787f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v14930;

    // 0x140aa7899: imul rax, qword ptr [rbp - 0x1d0]
    rax = v21330;

    // 0x140aa78a1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v15015;

    // 0x140aa78bb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v16262;

    // 0x140aa78c5: mov rsi, r8
    rsi = v21374;

    // 0x140aa78cc: or rcx, rsi
    rcx = v21348;

    // 0x140aa78f5: or rcx, rsi
    rcx = v21438;

    // 0x140aa7909: imul rdx, qword ptr [rbp - 0x88]
    rdx = v21454;

    // 0x140aa7914: mov r8, qword ptr [rbp - 0x158]
    r8 = v15002;

    // 0x140aa791b: imul rdx, r8
    rdx = v21476;

    // 0x140aa795c: mov rax, r8
    rax = v21484;

    // 0x140aa795f: imul rdi, r8
    rdi = v21534;

    // 0x140aa7969: imul rdx, qword ptr [rbp - 0x118]
    rdx = v21566;

    // 0x140aa7982: mov rsi, r10
    rsi = v21288;

    // 0x140aa7988: mov rcx, rsi
    rcx = v21600;

    // 0x140aa79a3: imul rdx, rax
    rdx = v21620;

    // 0x140aa79a7: mov r10, rax
    r10 = v21637;

    // 0x140aa79aa: mov rax, r8
    rax = v21591;

    // 0x140aa79b0: mov r8, r11
    r8 = v21284;

    // 0x140aa79ca: mov rcx, rsi
    rcx = v21600;

    // 0x140aa79dd: imul rdx, r10
    rdx = v21697;

    // 0x140aa79f4: mov rcx, rsi
    rcx = v21600;

    // 0x140aa7a07: imul rdi, r10
    rdi = v21746;

    // 0x140aa7a0b: mov rdx, r8
    rdx = v21655;

    // 0x140aa7a28: mov rcx, rsi
    rcx = v21600;

    // 0x140aa7a42: imul r8, r10
    r8 = v21808;

    // 0x140aa7a59: mov rcx, rsi
    rcx = v21600;

    // 0x140aa7a6c: imul r8, r10
    r8 = v21868;

    // 0x140aa7a73: mov rbx, rax
    rbx = v21880;

    // 0x140aa7a80: mov rax, qword ptr [rbp - 0x1a0]
    rax = v15394;

    // 0x140aa7a87: mov r11, rax
    r11 = v21892;

    // 0x140aa7a91: mov rcx, r11
    rcx = v21903;

    // 0x140aa7a98: mov rdx, r11
    rdx = v21903;

    // 0x140aa7abd: mov r10, rax
    r10 = v21892;

    // 0x140aa7ac7: mov rcx, r10
    rcx = v21973;

    // 0x140aa7ace: mov r8, r10
    r8 = v21973;

    // 0x140aa7ae5: mov r14, rax
    r14 = v21892;

    // 0x140aa7aef: mov rcx, r14
    rcx = v22020;

    // 0x140aa7af6: mov r10, r14
    r10 = v22020;

    // 0x140aa7afd: shr r10, cl
    r10 = v22035;

    // 0x140aa7b15: mov rbx, rax
    rbx = v21892;

    // 0x140aa7b1f: mov rcx, rbx
    rcx = v22075;

    // 0x140aa7b26: mov r14, rbx
    r14 = v22075;

    // 0x140aa7b65: mov rdx, rax
    rdx = v22184;

    // 0x140aa7bb9: mov rbx, r8
    rbx = v22280;

    // 0x140aa7bbc: xor rbx, r11
    rbx = v22282;

    // 0x140aa7bc3: mov rcx, rbx
    rcx = v22293;

    // 0x140aa7bca: mov r10, rbx
    r10 = v22293;

    // 0x140aa7be1: mov r14, r8
    r14 = v22280;

    // 0x140aa7be4: xor r14, rbx
    r14 = v22329;

    // 0x140aa7beb: mov rcx, r14
    rcx = v22340;

    // 0x140aa7bf2: mov r15, r14
    r15 = v22340;

    // 0x140aa7c24: mov r14, r8
    r14 = v22280;

    // 0x140aa7c27: xor r14, r11
    r14 = v22403;

    // 0x140aa7c2e: mov rcx, r14
    rcx = v22414;

    // 0x140aa7c35: mov r15, r14
    r15 = v22414;

    // 0x140aa7c64: xor r8, r14
    r8 = v22473;

    // 0x140aa7c6b: mov rcx, r8
    rcx = v22482;

    // 0x140aa7c72: mov r15, r8
    r15 = v22482;

    // 0x140aa7c96: mov r13, qword ptr [rbp - 0x40]
    r13 = v16140;

    // 0x140aa7cfa: mov r15, r13
    r15 = v22541;

    // 0x140aa7cfd: xor r15, r11
    r15 = v22683;

    // 0x140aa7d04: mov rcx, r15
    rcx = v22694;

    // 0x140aa7d0b: mov r14, r15
    r14 = v22694;

    // 0x140aa7d1f: mov r10, r13
    r10 = v22541;

    // 0x140aa7d22: xor r10, r12
    r10 = v22723;

    // 0x140aa7d29: mov rcx, r10
    rcx = v22734;

    // 0x140aa7d30: mov rax, r10
    rax = v22734;

    // 0x140aa7d62: mov r14, r13
    r14 = v22541;

    // 0x140aa7d65: xor r14, r10
    r14 = v22801;

    // 0x140aa7d6c: mov rcx, r14
    rcx = v22812;

    // 0x140aa7d73: mov r15, r14
    r15 = v22812;

    // 0x140aa7d9e: mov r15, r13
    r15 = v22541;

    // 0x140aa7da1: xor r15, r10
    r15 = v22868;

    // 0x140aa7da8: mov rcx, r15
    rcx = v22879;

    // 0x140aa7daf: mov r12, r15
    r12 = v22879;

    // 0x140aa7de3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v21657;

    // 0x140aa7dea: mov rax, qword ptr [rax + rcx]
    rax = v21558;

    // 0x140aa7dff: mov rax, qword ptr [rax + r9]
    rax = v21558;

    // 0x140aa7e42: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v15407;

    // 0x140aa7e49: mov rdx, r8
    rdx = v23092;

    // 0x140aa7e4c: and rdx, rax
    rdx = t310;

    // 0x140aa7e52: or rdx, rax
    rdx = t311;

    // 0x140aa7e5c: mov r10, rdx
    r10 = v23105;

    // 0x140aa7e5f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v22262;

    // 0x140aa7e7b: imul rcx, rdx
    rcx = t312;

    // 0x140aa7e8d: add rdx, rcx
    rdx = v23144;

    // 0x140aa7e90: mov r10, rdx
    r10 = v23154;

    // 0x140aa7e9a: mov ecx, r8d
    rcx = t313;

    // 0x140aa7e9d: and ecx, 0xffffff00
    rcx = t314;

    // 0x140aa7ea3: or ecx, eax
    rcx = t315;

    // 0x140aa7eac: mov r8, rcx
    r8 = v23187;

    // 0x140aa7ec4: imul rax, rcx
    rax = t316;

    // 0x140aa7ed6: add rcx, rax
    rcx = v23224;

    // 0x140aa7ed9: mov r8, rcx
    r8 = v23234;

    // 0x140aa7eed: mov rcx, qword ptr [rbp - 0x90]
    rcx = v21768;

    // 0x140aa7ef4: mov r9, qword ptr [rax + rcx]
    r9 = v21558;

    // 0x140aa7f02: mov rdi, qword ptr [rax + rdi]
    rdi = v21558;

    // 0x140aa7f10: mov rdx, qword ptr [rbp - 0x198]
    rdx = v14930;

    // 0x140aa7f1a: mov rax, rsi
    rax = v21600;

    // 0x140aa7f2d: mov rbx, qword ptr [rbp - 0x178]
    rbx = v21643;

    // 0x140aa7f34: imul rcx, rbx
    rcx = v23288;

    // 0x140aa7f38: mov r14, qword ptr [rbp - 0x38]
    r14 = v15420;

    // 0x140aa7f56: mov rax, rsi
    rax = v21600;

    // 0x140aa7f69: imul rcx, rbx
    rcx = v23352;

    // 0x140aa7f97: imul rax, rbx
    rax = v23410;

    // 0x140aa7fa8: add r9, r8
    r9 = t317;

    // 0x140aa7fb2: add rdi, r10
    rdi = t318;

    // 0x140aa7fbc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v14928;

    // 0x140aa7fc3: mov eax, edx
    rax = t319;

    // 0x140aa7fca: and eax, esi
    rax = t320;

    // 0x140aa7fcc: lea ecx, [rdx + 0xc]
    rcx = t321;

    // 0x140aa7fcf: and ecx, esi
    rcx = t322;

    // 0x140aa7fd1: mov r8, rdx
    r8 = v23487;

    // 0x140aa7fd4: mov rdi, rdx
    rdi = v23487;

    // 0x140aa7fd7: shr r8, 0x18
    r8 = t323;

    // 0x140aa7fe2: mov edx, r8d
    rdx = t324;

    // 0x140aa7fe5: and edx, esi
    rdx = t325;

    // 0x140aa7fe9: adc r8d, 0
    r8 = t326;

    // 0x140aa7fed: mov eax, r8d
    rax = t326;

    // 0x140aa7ff0: shl r8, 0x18
    r8 = t327;

    // 0x140aa7ff4: or r8, rcx
    r8 = t328;

    // 0x140aa7ff7: and eax, esi
    rax = t329;

    // 0x140aa7ff9: shr rdi, 0x30
    rdi = t330;

    // 0x140aa8006: mov eax, edi
    rax = t331;

    // 0x140aa8008: adc ax, 0
    rax = t332;

    // 0x140aa800c: movzx eax, ax
    rax = t333;

    // 0x140aa800f: shl rax, 0x30
    rax = t334;

    // 0x140aa801d: and r8, rcx
    r8 = t335;

    // 0x140aa8020: or r8, rax
    r8 = t336;

    // 0x140aa8031: sub rcx, r8
    rcx = t337;

    // 0x140aa8034: imul rcx, qword ptr [rbp - 0x88]
    rcx = v23664;

    // 0x140aa804a: sub rax, r8
    rax = t338;

    // 0x140aa804d: sub rax, rcx
    rax = t339;

    // 0x140aa8050: imul rax, qword ptr [rbp - 0x18]
    rax = v23697;

    // 0x140aa805c: mov rax, qword ptr [rbp - 0x168]
    rax = v15799;

    // 0x140aa806b: mov rsi, qword ptr [rbp - 0x150]
    rsi = v15875;

    // 0x140aa8072: mov r10, qword ptr [rbp - 0x108]
    r10 = v15964;

    // 0x140aa807f: mov rdx, qword ptr [rbp - 0x160]
    rdx = v15723;

    // 0x140aa808f: mov rdi, qword ptr [rbp - 0x2d0]
    rdi = v16726;

    // 0x140aa80a5: mov rcx, r10
    rcx = v23734;

    // 0x140aa80c3: mov r11, qword ptr [rbp - 0x20]
    r11 = v15647;

    // 0x140aa80f1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v20150;

    // 0x140aa80fe: add r10d, edi
    r10 = t241;

    // 0x140aa8101: sub r10d, eax
    r10 = t241;

    // 0x140aa8106: mov rdi, qword ptr [rbp - 0x148]
    rdi = v17733;

    // 0x140aa810d: lea eax, [r10 + rdi]
    rax = t241;

    // 0x140aa8111: sub eax, ebx
    rax = t241;

    // 0x140aa8113: mov r13d, r10d
    r13 = t241;

    // 0x140aa8116: sub r10d, ebx
    r10 = t241;

    // 0x140aa8119: mov r8d, r10d
    r8 = t241;

    // 0x140aa8122: mov r15d, eax
    r15 = t241;

    // 0x140aa8125: sub eax, r10d
    rax = t241;

    // 0x140aa812d: mov ebx, eax
    rbx = t241;

    // 0x140aa812f: and ebx, edi
    rbx = t340;

    // 0x140aa8131: add ebx, ebx
    rbx = t341;

    // 0x140aa8133: mov r10d, eax
    r10 = t241;

    // 0x140aa8136: add eax, edi
    rax = t342;

    // 0x140aa8138: mov edi, eax
    rdi = t342;

    // 0x140aa813a: sub eax, ebx
    rax = t343;

    // 0x140aa813c: mov r11, qword ptr [rbp - 0x10]
    r11 = v19146;

    // 0x140aa815e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v23848;

    // 0x140aa8185: and r15d, ebx
    r15 = t344;

    // 0x140aa818f: and r13d, ebx
    r13 = t345;

    // 0x140aa8199: and r8d, ebx
    r8 = t346;

    // 0x140aa81a3: and r10d, ebx
    r10 = t347;

    // 0x140aa81ad: and edi, ebx
    rdi = t348;

    // 0x140aa81b5: and eax, ebx
    rax = t349;

    // 0x140aa81bd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v19184;

    // 0x140aa81c4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v18004;

    // 0x140aa81d1: mov rax, qword ptr [rbp - 0xb0]
    rax = v20424;

    // 0x140aa81da: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v16915;

    // 0x140aa81e8: mov r11, qword ptr [rbp - 0x28]
    r11 = v20456;

    // 0x140aa81ec: add r11d, edi
    r11 = t255;

    // 0x140aa8216: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v24122;

    // 0x140aa8223: mov rdi, rax
    rdi = v24451;

    // 0x140aa8226: mov r13, qword ptr [rbp - 0x60]
    r13 = v18078;

    // 0x140aa8242: mov rbx, rsi
    rbx = v24149;

    // 0x140aa824f: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v16964;

    // 0x140aa825f: mov r8, qword ptr [rbp - 0x78]
    r8 = v16949;

    // 0x140aa8268: mov r11, rsi
    r11 = v24547;

    // 0x140aa827d: and r15d, dword ptr [rbp - 0xd0]
    r15 = 0x0;

    // 0x140aa82b4: mov rax, qword ptr [rbp - 0x1e0]
    rax = v24163;

    // 0x140aa82c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v24087;

    // 0x140aa82d1: mov r9, r12
    r9 = v24347;

    // 0x140aa82dd: mov rsi, r9
    rsi = v24725;

    // 0x140aa82ee: mov r8d, dword ptr [rbp - 0x50]
    r8 = 0x0;

    // 0x140aa82f7: mov r11, r13
    r11 = v24457;

    // 0x140aa8304: mov r14, qword ptr [rbp - 0x20]
    r14 = v24505;

    // 0x140aa8331: neg edx
    rdx = 0x0;

    // 0x140aa8339: and esi, ecx
    rsi = 0x0;

    // 0x140aa8344: mov ebx, dword ptr [rbp - 0x12c]
    rbx = t345;

    // 0x140aa835c: mov r13, qword ptr [rbp - 0x108]
    r13 = v24197;

    // 0x140aa8368: seta cl
    rcx = 0x0;

    // 0x140aa8372: mov r12, qword ptr [rbp - 0xa0]
    r12 = v18004;

    // 0x140aa8392: mov r9, rax
    r9 = v24671;

    // 0x140aa8395: shr r9d, 0xa
    r9 = 0x0;

    // 0x140aa839c: mov r10, qword ptr [rbp - 0x78]
    r10 = v16949;

    // 0x140aa83b0: sub r12d, r11d
    r12 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t364;
    *(uint8_t*)0x7fff001fee96 = t365;
    *(uint8_t*)0x7fff001fee95 = t366;
    *(uint8_t*)0x7fff001fee94 = t367;
    *(uint8_t*)0x7fff001fee93 = t368;
    *(uint8_t*)0x7fff001fee92 = t369;
    *(uint8_t*)0x7fff001fee91 = t370;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t371;
    *(uint8_t*)0x7fff001feece = t372;
    *(uint8_t*)0x7fff001feecd = t373;
    *(uint8_t*)0x7fff001feecc = t374;
    *(uint8_t*)0x7fff001feecb = t375;
    *(uint8_t*)0x7fff001feeca = t376;
    *(uint8_t*)0x7fff001feec9 = t377;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t378;
    *(uint8_t*)0x7fff001fee26 = t379;
    *(uint8_t*)0x7fff001fee25 = t380;
    *(uint8_t*)0x7fff001fee24 = t381;
    *(uint8_t*)0x7fff001fee23 = t382;
    *(uint8_t*)0x7fff001fee22 = t383;
    *(uint8_t*)0x7fff001fee21 = t384;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t392;
    *(uint8_t*)0x7fff001fef3e = t393;
    *(uint8_t*)0x7fff001fef3d = t394;
    *(uint8_t*)0x7fff001fef3c = t395;
    *(uint8_t*)0x7fff001fef3b = t396;
    *(uint8_t*)0x7fff001fef3a = t397;
    *(uint8_t*)0x7fff001fef39 = t398;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t399;
    *(uint8_t*)0x7fff001fef46 = t400;
    *(uint8_t*)0x7fff001fef45 = t401;
    *(uint8_t*)0x7fff001fef44 = t402;
    *(uint8_t*)0x7fff001fef43 = t403;
    *(uint8_t*)0x7fff001fef42 = t404;
    *(uint8_t*)0x7fff001fef41 = t405;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t413;
    *(uint8_t*)0x7fff001fef96 = t414;
    *(uint8_t*)0x7fff001fef95 = t415;
    *(uint8_t*)0x7fff001fef94 = t416;
    *(uint8_t*)0x7fff001fef93 = t417;
    *(uint8_t*)0x7fff001fef92 = t418;
    *(uint8_t*)0x7fff001fef91 = t419;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t420;
    *(uint8_t*)0x7fff001fef9e = t421;
    *(uint8_t*)0x7fff001fef9d = t422;
    *(uint8_t*)0x7fff001fef9c = t423;
    *(uint8_t*)0x7fff001fef9b = t424;
    *(uint8_t*)0x7fff001fef9a = t425;
    *(uint8_t*)0x7fff001fef99 = t426;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t427;
    *(uint8_t*)0x7fff001fefb6 = t428;
    *(uint8_t*)0x7fff001fefb5 = t429;
    *(uint8_t*)0x7fff001fefb4 = t430;
    *(uint8_t*)0x7fff001fefb3 = t431;
    *(uint8_t*)0x7fff001fefb2 = t432;
    *(uint8_t*)0x7fff001fefb1 = t433;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403f7902: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b06ffc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b0700d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407cd873: push rbp
    *(uint8_t*)0x7fff001fee37 = t406;
    *(uint8_t*)0x7fff001fee36 = t407;
    *(uint8_t*)0x7fff001fee35 = t408;
    *(uint8_t*)0x7fff001fee34 = t409;
    *(uint8_t*)0x7fff001fee33 = t410;
    *(uint8_t*)0x7fff001fee32 = t411;
    *(uint8_t*)0x7fff001fee31 = t412;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407cd88e: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1407cd8b7: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t434;
    *(uint8_t*)0x7fff001fecce = t435;
    *(uint8_t*)0x7fff001feccd = t436;
    *(uint8_t*)0x7fff001feccc = t437;
    *(uint8_t*)0x7fff001feccb = t438;
    *(uint8_t*)0x7fff001fecca = t439;
    *(uint8_t*)0x7fff001fecc9 = t440;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x1407cd8ea: lea ecx, [r8 + rsi]
    *(bytes<0>*)<sym> = t441;

    // 0x1407cd8f1: and r14d, eax
    *(bytes<0>*)<sym> = t442;

    // 0x1407cd8fd: and ecx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x1407cd924: add r15d, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x1407cd929: cmp ebx, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x1407cd931: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cd937: add r15d, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1407cd96b: and r14d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x1407cd96e: and r12d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x1407cd975: cmp r11d, r14d
    *(bytes<0>*)<sym> = t447;

    // 0x1407cd97c: add r10d, edx
    *(bytes<0>*)<sym> = t448;

    // 0x1407cd97f: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t449;

    // 0x1407cd990: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cd99b: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v3232;

    // 0x1407cd9a8: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cd9d0: movzx edx, dil
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x1407cd9f2: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc5ab0079105f9af9;

    // 0x1407cda05: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xc5ab0079105f9afa;

    // 0x1407cda1c: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3286;

    // 0x1407cda36: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3380;

    // 0x1407cda3e: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3093;

    // 0x1407cda4c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t452;
    *(uint8_t*)0x7fff001fedce = t453;
    *(uint8_t*)0x7fff001fedcd = t454;
    *(uint8_t*)0x7fff001fedcc = t455;
    *(uint8_t*)0x7fff001fedcb = t456;
    *(uint8_t*)0x7fff001fedca = t457;
    *(uint8_t*)0x7fff001fedc9 = t458;
    *(uint64_t*)0x7fff001fedc8 = v3450;

    // 0x1407cda54: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v3468;

    // 0x1407cda5c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t466;
    *(uint8_t*)0x7fff001feda6 = t467;
    *(uint8_t*)0x7fff001feda5 = t468;
    *(uint8_t*)0x7fff001feda4 = t469;
    *(uint8_t*)0x7fff001feda3 = t470;
    *(uint8_t*)0x7fff001feda2 = t471;
    *(uint8_t*)0x7fff001feda1 = t472;
    *(uint64_t*)0x7fff001feda0 = v3481;

    // 0x1407cda6a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3494;

    // 0x1407cda75: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3507;

    // 0x1407cda83: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v3520;

    // 0x1407cda91: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3533;

    // 0x1407cda9f: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t473;
    *(uint8_t*)0x7fff001fecbe = t474;
    *(uint8_t*)0x7fff001fecbd = t475;
    *(uint8_t*)0x7fff001fecbc = t476;
    *(uint8_t*)0x7fff001fecbb = t477;
    *(uint8_t*)0x7fff001fecba = t478;
    *(uint8_t*)0x7fff001fecb9 = t479;
    *(uint64_t*)0x7fff001fecb8 = v3546;

    // 0x1407cdaad: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t480;
    *(uint8_t*)0x7fff001fecc6 = t481;
    *(uint8_t*)0x7fff001fecc5 = t482;
    *(uint8_t*)0x7fff001fecc4 = t483;
    *(uint8_t*)0x7fff001fecc3 = t484;
    *(uint8_t*)0x7fff001fecc2 = t485;
    *(uint8_t*)0x7fff001fecc1 = t486;
    *(uint64_t*)0x7fff001fecc0 = v3559;

    // 0x1407cdb03: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x40;

    // 0x1407cdb19: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cdb2b: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v3749;

    // 0x1407cdb32: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t487;
    *(uint8_t*)0x7fff001fed86 = t488;
    *(uint8_t*)0x7fff001fed85 = t489;
    *(uint8_t*)0x7fff001fed84 = t490;
    *(uint8_t*)0x7fff001fed83 = t491;
    *(uint8_t*)0x7fff001fed82 = t492;
    *(uint8_t*)0x7fff001fed81 = t493;
    *(uint64_t*)0x7fff001fed80 = v3268;

    // 0x1407cdb40: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t494;
    *(uint8_t*)0x7fff001fee16 = t495;
    *(uint8_t*)0x7fff001fee15 = t496;
    *(uint8_t*)0x7fff001fee14 = t497;
    *(uint8_t*)0x7fff001fee13 = t498;
    *(uint8_t*)0x7fff001fee12 = t499;
    *(uint8_t*)0x7fff001fee11 = t500;
    *(uint64_t*)0x7fff001fee10 = v3780;

    // 0x1407cdb55: cmp rax, 0xc
    *(bytes<0>*)<sym> = t501;

    // 0x1407cdb59: mov r10d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x1407cdb5c: adc r10d, 0
    *(bytes<0>*)<sym> = t503;

    // 0x1407cdb6a: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v3749;

    // 0x1407cdb90: mov eax, esi
    *(bytes<0>*)<sym> = t504;

    // 0x1407cdb92: shr eax, 0x12
    *(bytes<0>*)<sym> = t505;

    // 0x1407cdb9a: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t506;

    // 0x1407cdba2: and edx, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x1407cdba4: cmp edx, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x1407cdbaa: dec eax
    *(bytes<0>*)<sym> = t509;

    // 0x1407cdbac: shr eax, 0xd
    *(bytes<0>*)<sym> = t510;

    // 0x1407cdbaf: and eax, 1
    *(bytes<0>*)<sym> = t511;

    // 0x1407cdbb2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t512;
    *(uint8_t*)0x7fff001fed5e = t513;
    *(uint8_t*)0x7fff001fed5d = t514;
    *(uint8_t*)0x7fff001fed5c = t515;
    *(uint8_t*)0x7fff001fed5b = t516;
    *(uint8_t*)0x7fff001fed5a = t517;
    *(uint8_t*)0x7fff001fed59 = t518;
    *(uint64_t*)0x7fff001fed58 = v3876;

    // 0x1407cdbb9: mov ebx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x1407cdbbb: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t519;

    // 0x1407cdbca: mov r9d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x1407cdcc4: movzx eax, cl
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x1407cdcc7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v4296;

    // 0x1407cdcda: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4323;

    // 0x1407cdcea: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v4344;

    // 0x1407cdcf4: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe7;

    // 0x1407cdcfc: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1407cdd0a: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v4414;

    // 0x1407cdd19: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4340;

    // 0x1407cdd26: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v4434;

    // 0x1407cdd55: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cdd5c: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407cddae: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x2a53b;

    // 0x1407cde0b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffd4054;

    // 0x1407cde12: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffdb8aa;

    // 0x1407cde4a: cmp edx, eax
    *(bytes<0>*)<sym> = 0x31d91;

    // 0x1407cde54: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x2;

    // 0x1407cdead: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x15b2d;

    // 0x1407cdecd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x20000;

    // 0x1407cded2: cmp esi, eax
    *(bytes<0>*)<sym> = 0x21;

    // 0x1407cdf37: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v5287;

    // 0x1407cdf49: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5308;

    // 0x1407cdf76: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3572;

    // 0x1407cdf92: cmp rax, r9
    *(bytes<0>*)<sym> = t529;

    // 0x1407cdf95: adc ecx, 0
    *(bytes<0>*)<sym> = t530;

    // 0x1407cdfd9: lea ecx, [rax*8]
    *(bytes<0>*)<sym> = t531;

    // 0x1407cdfe0: shr r10d, cl
    *(bytes<0>*)<sym> = t532;

    // 0x1407cdff1: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t533;

    // 0x1407cdff7: lea edx, [rsi + rsi]
    *(bytes<0>*)<sym> = t534;

    // 0x1407ce01b: cmp bl, r9b
    *(bytes<0>*)<sym> = t535;

    // 0x1407ce023: cmp bl, al
    *(bytes<0>*)<sym> = t536;

    // 0x1407ce047: mov byte ptr [rdx + r11], al
    *(uint8_t*)0x18 = 0x2;

    // 0x1407ce0aa: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xea;
    *(uint64_t*)0x7fff001ff008 = v5767;

    // 0x1407ce0c9: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x27ce1;

    // 0x1407ce0d1: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1c2;

    // 0x1407ce0f0: cmp rcx, 8
    *(bytes<0>*)<sym> = t537;

    // 0x1407ce0f8: adc esi, 0
    *(bytes<0>*)<sym> = t538;

    // 0x1407ce127: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v5977;

    // 0x1407ce141: mov dword ptr [rbp - 0x9c], esi
    *(uint32_t*)0x7fff001fed94 = 0x3ceb;

    // 0x1407ce147: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1407ce184: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v6093;

    // 0x1407ce203: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6180;

    // 0x1407ce27a: movzx r14d, bl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x1407ce2b5: test r8, r8
    *(bytes<0>*)<sym> = v6271;

    // 0x1407ce2bd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6479;

    // 0x1407ce36e: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v6699;

    // 0x1407ce379: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6714;

    // 0x1407ce380: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v6729;

    // 0x1407ce3a9: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6780;

    // 0x1407ce3f1: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6867;

    // 0x1407ce438: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb653c60fab0da951;

    // 0x1407ce44e: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6980;

    // 0x1407ce462: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6997;

    // 0x1407ce51f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7214;

    // 0x1407ce575: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2b2d73ccc8a37f4;

    // 0x1407ce589: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7336;

    // 0x1407ce5bc: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v7407;

    // 0x1407ce5cc: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7425;

    // 0x1407ce611: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v7515;

    // 0x1407ce698: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7671;

    // 0x1407ce6ac: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9578717d532a8625;

    // 0x1407ce6ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc0652129491ca98e;

    // 0x1407ce72f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1ca7d8f5b21ab8a5;

    // 0x1407ce76b: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v7922;

    // 0x1407ce78b: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v7977;

    // 0x1407ce848: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ce888: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ce8c8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407ce913: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v8428;

    // 0x1407ce954: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8536;

    // 0x1407ce974: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v8571;

    // 0x1407ce999: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v8624;

    // 0x1407ce9a7: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t541;
    *(uint8_t*)0x7fff001fedce = t542;
    *(uint8_t*)0x7fff001fedcd = t543;
    *(uint8_t*)0x7fff001fedcc = t544;
    *(uint8_t*)0x7fff001fedcb = t545;
    *(uint8_t*)0x7fff001fedca = t546;
    *(uint8_t*)0x7fff001fedc9 = t547;
    *(uint64_t*)0x7fff001fedc8 = v8653;

    // 0x1407cea1c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t548;
    *(uint8_t*)0x7fff001feda6 = t549;
    *(uint8_t*)0x7fff001feda5 = t550;
    *(uint8_t*)0x7fff001feda4 = t551;
    *(uint8_t*)0x7fff001feda3 = t552;
    *(uint8_t*)0x7fff001feda2 = t553;
    *(uint8_t*)0x7fff001feda1 = t554;
    *(uint64_t*)0x7fff001feda0 = v8819;

    // 0x1407ceaa8: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8606;

    // 0x1407ceab9: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t555;
    *(uint8_t*)0x7fff001fedfe = t556;
    *(uint8_t*)0x7fff001fedfd = t557;
    *(uint8_t*)0x7fff001fedfc = t558;
    *(uint8_t*)0x7fff001fedfb = t559;
    *(uint8_t*)0x7fff001fedfa = t560;
    *(uint8_t*)0x7fff001fedf9 = t561;
    *(uint64_t*)0x7fff001fedf8 = v8999;

    // 0x1407ceb5e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8372;

    // 0x1407ceb72: movzx eax, al
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x1407ceb97: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9303;

    // 0x1407cebbe: cmp rdi, rax
    *(bytes<0>*)<sym> = v9334;

    // 0x1407cebc4: cmp rax, r10
    *(bytes<0>*)<sym> = v9336;

    // 0x1407ceca5: cmp r13b, r15b
    *(bytes<0>*)<sym> = 0x1d;

    // 0x1407cecbe: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v9665;

    // 0x1407cecc9: mov qword ptr [r15], r13
    *(uint64_t*)0x7fff001fee40 = v9665;

    // 0x1407cecd0: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t564;
    *(uint8_t*)0x7fff001fee4e = t565;
    *(uint8_t*)0x7fff001fee4d = t566;
    *(uint8_t*)0x7fff001fee4c = t567;
    *(uint8_t*)0x7fff001fee4b = t568;
    *(uint8_t*)0x7fff001fee4a = t569;
    *(uint8_t*)0x7fff001fee49 = t570;
    *(uint64_t*)0x7fff001fee48 = v9691;

    // 0x1407cecdb: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t571;
    *(uint8_t*)0x7fff001fee76 = t572;
    *(uint8_t*)0x7fff001fee75 = t573;
    *(uint8_t*)0x7fff001fee74 = t574;
    *(uint8_t*)0x7fff001fee73 = t575;
    *(uint8_t*)0x7fff001fee72 = t576;
    *(uint8_t*)0x7fff001fee71 = t577;
    *(uint64_t*)0x7fff001fee70 = v9704;

    // 0x1407cece3: mov qword ptr [r15 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t578;
    *(uint8_t*)0x7fff001feece = t579;
    *(uint8_t*)0x7fff001feecd = t580;
    *(uint8_t*)0x7fff001feecc = t581;
    *(uint8_t*)0x7fff001feecb = t582;
    *(uint8_t*)0x7fff001feeca = t583;
    *(uint8_t*)0x7fff001feec9 = t584;
    *(uint64_t*)0x7fff001feec8 = v9717;

    // 0x1407cecea: mov qword ptr [r15 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9249;

    // 0x1407cecf9: cmp dil, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1407ced01: cmp dil, al
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1407ced2b: cmp rdi, rcx
    *(bytes<0>*)<sym> = v9831;

    // 0x1407ced36: mov qword ptr [r15 + 0x108], rdi
    *(uint64_t*)0x7fff001fef48 = v9868;

    // 0x1407ced40: cmp rcx, rax
    *(bytes<0>*)<sym> = v9822;

    // 0x1407cedf5: mov qword ptr [rdi + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v10106;

    // 0x1407cee68: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffe7c00;

    // 0x1407cef01: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v10435;

    // 0x1407cefe1: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10700;

    // 0x1403a8f7e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x1403a8f82;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t592;
    *(uint8_t*)0x7fff001fee3e = t593;
    *(uint8_t*)0x7fff001fee3d = t594;
    *(uint8_t*)0x7fff001fee3c = t595;
    *(uint8_t*)0x7fff001fee3b = t596;
    *(uint8_t*)0x7fff001fee3a = t597;
    *(uint8_t*)0x7fff001fee39 = t598;
    *(uint64_t*)0x7fff001fee38 = v10839;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t599;
    *(uint8_t*)0x7fff001fee66 = t600;
    *(uint8_t*)0x7fff001fee65 = t601;
    *(uint8_t*)0x7fff001fee64 = t602;
    *(uint8_t*)0x7fff001fee63 = t603;
    *(uint8_t*)0x7fff001fee62 = t604;
    *(uint8_t*)0x7fff001fee61 = t605;
    *(uint64_t*)0x7fff001fee60 = v10845;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v10849;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t606;
    *(uint8_t*)0x7fff001fee86 = t607;
    *(uint8_t*)0x7fff001fee85 = t608;
    *(uint8_t*)0x7fff001fee84 = t609;
    *(uint8_t*)0x7fff001fee83 = t610;
    *(uint8_t*)0x7fff001fee82 = t611;
    *(uint8_t*)0x7fff001fee81 = t612;
    *(uint64_t*)0x7fff001fee80 = v10851;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t613;
    *(uint8_t*)0x7fff001feebe = t614;
    *(uint8_t*)0x7fff001feebd = t615;
    *(uint8_t*)0x7fff001feebc = t616;
    *(uint8_t*)0x7fff001feebb = t617;
    *(uint8_t*)0x7fff001feeba = t618;
    *(uint8_t*)0x7fff001feeb9 = t619;
    *(uint64_t*)0x7fff001feeb8 = v10859;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v10871;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v11125;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v11139;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v11173;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v11186;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t620;
    *(uint8_t*)0x7fff001fee1e = t621;
    *(uint8_t*)0x7fff001fee1d = t622;
    *(uint8_t*)0x7fff001fee1c = t623;
    *(uint8_t*)0x7fff001fee1b = t624;
    *(uint8_t*)0x7fff001fee1a = t625;
    *(uint8_t*)0x7fff001fee19 = t626;
    *(uint64_t*)0x7fff001fee18 = v10889;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v11248;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t627;
    *(uint8_t*)0x7fff001fef1e = t628;
    *(uint8_t*)0x7fff001fef1d = t629;
    *(uint8_t*)0x7fff001fef1c = t630;
    *(uint8_t*)0x7fff001fef1b = t631;
    *(uint8_t*)0x7fff001fef1a = t632;
    *(uint8_t*)0x7fff001fef19 = t633;
    *(uint64_t*)0x7fff001fef18 = v10869;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v11264;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v10873;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t641;
    *(uint8_t*)0x7fff001fef36 = t642;
    *(uint8_t*)0x7fff001fef35 = t643;
    *(uint8_t*)0x7fff001fef34 = t644;
    *(uint8_t*)0x7fff001fef33 = t645;
    *(uint8_t*)0x7fff001fef32 = t646;
    *(uint8_t*)0x7fff001fef31 = t647;
    *(uint64_t*)0x7fff001fef30 = v10875;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v10877;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t648;
    *(uint8_t*)0x7fff001fef56 = t649;
    *(uint8_t*)0x7fff001fef55 = t650;
    *(uint8_t*)0x7fff001fef54 = t651;
    *(uint8_t*)0x7fff001fef53 = t652;
    *(uint8_t*)0x7fff001fef52 = t653;
    *(uint8_t*)0x7fff001fef51 = t654;
    *(uint64_t*)0x7fff001fef50 = v10881;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v10883;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t655;
    *(uint8_t*)0x7fff001fef86 = t656;
    *(uint8_t*)0x7fff001fef85 = t657;
    *(uint8_t*)0x7fff001fef84 = t658;
    *(uint8_t*)0x7fff001fef83 = t659;
    *(uint8_t*)0x7fff001fef82 = t660;
    *(uint8_t*)0x7fff001fef81 = t661;
    *(uint64_t*)0x7fff001fef80 = v11261;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t662;
    *(uint8_t*)0x7fff001fef8e = t663;
    *(uint8_t*)0x7fff001fef8d = t664;
    *(uint8_t*)0x7fff001fef8c = t665;
    *(uint8_t*)0x7fff001fef8b = t666;
    *(uint8_t*)0x7fff001fef8a = t667;
    *(uint8_t*)0x7fff001fef89 = t668;
    *(uint64_t*)0x7fff001fef88 = v10891;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t669;
    *(uint8_t*)0x7fff001fefa6 = t670;
    *(uint8_t*)0x7fff001fefa5 = t671;
    *(uint8_t*)0x7fff001fefa4 = t672;
    *(uint8_t*)0x7fff001fefa3 = t673;
    *(uint8_t*)0x7fff001fefa2 = t674;
    *(uint8_t*)0x7fff001fefa1 = t675;
    *(uint64_t*)0x7fff001fefa0 = v10895;

    // 0x142368f72: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v11564;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11586;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t676;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v10952;
    *(uint8_t*)0x7fff001fedae = v10953;
    *(uint8_t*)0x7fff001fedad = v10954;
    *(uint8_t*)0x7fff001fedac = v10955;
    *(uint8_t*)0x7fff001fedab = v10956;
    *(uint8_t*)0x7fff001fedaa = v10957;
    *(uint8_t*)0x7fff001feda9 = v10958;
    *(uint8_t*)0x7fff001feda7 = v10933;
    *(uint8_t*)0x7fff001feda6 = v10934;
    *(uint8_t*)0x7fff001feda5 = v10935;
    *(uint8_t*)0x7fff001feda4 = v10936;
    *(uint8_t*)0x7fff001feda3 = v10937;
    *(uint8_t*)0x7fff001feda2 = v10938;
    *(uint8_t*)0x7fff001feda1 = v10939;
    *(uint128_t*)0x7fff001feda0 = v11619;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t677;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v10982;
    *(uint8_t*)0x7fff001fedce = v10983;
    *(uint8_t*)0x7fff001fedcd = v10984;
    *(uint8_t*)0x7fff001fedcc = v10985;
    *(uint8_t*)0x7fff001fedcb = v10986;
    *(uint8_t*)0x7fff001fedca = v10987;
    *(uint8_t*)0x7fff001fedc9 = v10988;
    *(uint8_t*)0x7fff001fedc7 = v10963;
    *(uint8_t*)0x7fff001fedc6 = v10964;
    *(uint8_t*)0x7fff001fedc5 = v10965;
    *(uint8_t*)0x7fff001fedc4 = v10966;
    *(uint8_t*)0x7fff001fedc3 = v10967;
    *(uint8_t*)0x7fff001fedc2 = v10968;
    *(uint8_t*)0x7fff001fedc1 = v10969;
    *(uint128_t*)0x7fff001fedc0 = v11696;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t678;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v11023;
    *(uint8_t*)0x7fff001fedee = v11024;
    *(uint8_t*)0x7fff001feded = v11025;
    *(uint8_t*)0x7fff001fedec = v11026;
    *(uint8_t*)0x7fff001fedeb = v11027;
    *(uint8_t*)0x7fff001fedea = v11028;
    *(uint8_t*)0x7fff001fede9 = v11029;
    *(uint8_t*)0x7fff001fede7 = v11012;
    *(uint8_t*)0x7fff001fede6 = v11013;
    *(uint8_t*)0x7fff001fede5 = v11014;
    *(uint8_t*)0x7fff001fede4 = v11015;
    *(uint8_t*)0x7fff001fede3 = v11016;
    *(uint8_t*)0x7fff001fede2 = v11017;
    *(uint8_t*)0x7fff001fede1 = v11018;
    *(uint128_t*)0x7fff001fede0 = v11773;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t679;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v11129;
    *(uint8_t*)0x7fff001fee2e = v11130;
    *(uint8_t*)0x7fff001fee2d = v11131;
    *(uint8_t*)0x7fff001fee2c = v11132;
    *(uint8_t*)0x7fff001fee2b = v11133;
    *(uint8_t*)0x7fff001fee2a = v11134;
    *(uint8_t*)0x7fff001fee29 = v11135;
    *(uint8_t*)0x7fff001fee27 = v11091;
    *(uint8_t*)0x7fff001fee26 = v11092;
    *(uint8_t*)0x7fff001fee25 = v11093;
    *(uint8_t*)0x7fff001fee24 = v11094;
    *(uint8_t*)0x7fff001fee23 = v11095;
    *(uint8_t*)0x7fff001fee22 = v11096;
    *(uint8_t*)0x7fff001fee21 = v11097;
    *(uint128_t*)0x7fff001fee20 = v11926;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t680;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v11319;
    *(uint8_t*)0x7fff001fee8e = v11320;
    *(uint8_t*)0x7fff001fee8d = v11321;
    *(uint8_t*)0x7fff001fee8c = v11322;
    *(uint8_t*)0x7fff001fee8b = v11323;
    *(uint8_t*)0x7fff001fee8a = v11324;
    *(uint8_t*)0x7fff001fee89 = v11325;
    *(uint8_t*)0x7fff001fee87 = v11308;
    *(uint8_t*)0x7fff001fee86 = v11309;
    *(uint8_t*)0x7fff001fee85 = v11310;
    *(uint8_t*)0x7fff001fee84 = v11311;
    *(uint8_t*)0x7fff001fee83 = v11312;
    *(uint8_t*)0x7fff001fee82 = v11313;
    *(uint8_t*)0x7fff001fee81 = v11314;
    *(uint128_t*)0x7fff001fee80 = v12155;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t681;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v11341;
    *(uint8_t*)0x7fff001fee9e = v11342;
    *(uint8_t*)0x7fff001fee9d = v11343;
    *(uint8_t*)0x7fff001fee9c = v11344;
    *(uint8_t*)0x7fff001fee9b = v11345;
    *(uint8_t*)0x7fff001fee9a = v11346;
    *(uint8_t*)0x7fff001fee99 = v11347;
    *(uint8_t*)0x7fff001fee97 = v11330;
    *(uint8_t*)0x7fff001fee96 = v11331;
    *(uint8_t*)0x7fff001fee95 = v11332;
    *(uint8_t*)0x7fff001fee94 = v11333;
    *(uint8_t*)0x7fff001fee93 = v11334;
    *(uint8_t*)0x7fff001fee92 = v11335;
    *(uint8_t*)0x7fff001fee91 = v11336;
    *(uint128_t*)0x7fff001fee90 = v12194;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t682;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v11382;
    *(uint8_t*)0x7fff001feebe = v11383;
    *(uint8_t*)0x7fff001feebd = v11384;
    *(uint8_t*)0x7fff001feebc = v11385;
    *(uint8_t*)0x7fff001feebb = v11386;
    *(uint8_t*)0x7fff001feeba = v11387;
    *(uint8_t*)0x7fff001feeb9 = v11388;
    *(uint8_t*)0x7fff001feeb7 = v11363;
    *(uint8_t*)0x7fff001feeb6 = v11364;
    *(uint8_t*)0x7fff001feeb5 = v11365;
    *(uint8_t*)0x7fff001feeb4 = v11366;
    *(uint8_t*)0x7fff001feeb3 = v11367;
    *(uint8_t*)0x7fff001feeb2 = v11368;
    *(uint8_t*)0x7fff001feeb1 = v11369;
    *(uint128_t*)0x7fff001feeb0 = v12271;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t683;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v11442;
    *(uint8_t*)0x7fff001feeee = v11443;
    *(uint8_t*)0x7fff001feeed = v11444;
    *(uint8_t*)0x7fff001feeec = v11445;
    *(uint8_t*)0x7fff001feeeb = v11446;
    *(uint8_t*)0x7fff001feeea = v11447;
    *(uint8_t*)0x7fff001feee9 = v11448;
    *(uint8_t*)0x7fff001feee7 = v11423;
    *(uint8_t*)0x7fff001feee6 = v11424;
    *(uint8_t*)0x7fff001feee5 = v11425;
    *(uint8_t*)0x7fff001feee4 = v11426;
    *(uint8_t*)0x7fff001feee3 = v11427;
    *(uint8_t*)0x7fff001feee2 = v11428;
    *(uint8_t*)0x7fff001feee1 = v11429;
    *(uint128_t*)0x7fff001feee0 = v12386;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t684;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v11472;
    *(uint8_t*)0x7fff001feefe = v11473;
    *(uint8_t*)0x7fff001feefd = v11474;
    *(uint8_t*)0x7fff001feefc = v11475;
    *(uint8_t*)0x7fff001feefb = v11476;
    *(uint8_t*)0x7fff001feefa = v11477;
    *(uint8_t*)0x7fff001feef9 = v11478;
    *(uint8_t*)0x7fff001feef7 = v11453;
    *(uint8_t*)0x7fff001feef6 = v11454;
    *(uint8_t*)0x7fff001feef5 = v11455;
    *(uint8_t*)0x7fff001feef4 = v11456;
    *(uint8_t*)0x7fff001feef3 = v11457;
    *(uint8_t*)0x7fff001feef2 = v11458;
    *(uint8_t*)0x7fff001feef1 = v11459;
    *(uint128_t*)0x7fff001feef0 = v12425;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t685;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v11483;
    *(uint8_t*)0x7fff001fef0e = v11484;
    *(uint8_t*)0x7fff001fef0d = v11485;
    *(uint8_t*)0x7fff001fef0c = v11486;
    *(uint8_t*)0x7fff001fef0b = v11487;
    *(uint8_t*)0x7fff001fef0a = v11488;
    *(uint8_t*)0x7fff001fef09 = v11489;
    *(uint8_t*)0x7fff001fef07 = v11464;
    *(uint8_t*)0x7fff001fef06 = v11465;
    *(uint8_t*)0x7fff001fef05 = v11466;
    *(uint8_t*)0x7fff001fef04 = v11467;
    *(uint8_t*)0x7fff001fef03 = v11468;
    *(uint8_t*)0x7fff001fef02 = v11469;
    *(uint8_t*)0x7fff001fef01 = v11470;
    *(uint128_t*)0x7fff001fef00 = v12464;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400dc98d: push rbp
    *(uint8_t*)0x7fff001fed97 = t648;
    *(uint8_t*)0x7fff001fed96 = t649;
    *(uint8_t*)0x7fff001fed95 = t650;
    *(uint8_t*)0x7fff001fed94 = t651;
    *(uint8_t*)0x7fff001fed93 = t652;
    *(uint8_t*)0x7fff001fed92 = t653;
    *(uint8_t*)0x7fff001fed91 = t654;
    *(uint64_t*)0x7fff001fed90 = v10881;

    // 0x1400dc999: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed6f = t686;
    *(uint8_t*)0x7fff001fed6e = t687;
    *(uint8_t*)0x7fff001fed6d = t688;
    *(uint8_t*)0x7fff001fed6c = t689;
    *(uint8_t*)0x7fff001fed6b = t690;
    *(uint8_t*)0x7fff001fed6a = t691;
    *(uint8_t*)0x7fff001fed69 = t692;
    *(uint64_t*)0x7fff001fed68 = v12620;

    // 0x1400dc9ac: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fed7f = t693;
    *(uint8_t*)0x7fff001fed7e = t694;
    *(uint8_t*)0x7fff001fed7d = t695;
    *(uint8_t*)0x7fff001fed7c = t696;
    *(uint8_t*)0x7fff001fed7b = t697;
    *(uint8_t*)0x7fff001fed7a = t698;
    *(uint8_t*)0x7fff001fed79 = t699;
    *(uint64_t*)0x7fff001fed78 = v12637;

    // 0x1400dc9b8: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fed87 = t700;
    *(uint8_t*)0x7fff001fed86 = t701;
    *(uint8_t*)0x7fff001fed85 = t702;
    *(uint8_t*)0x7fff001fed84 = t703;
    *(uint8_t*)0x7fff001fed83 = t704;
    *(uint8_t*)0x7fff001fed82 = t705;
    *(uint8_t*)0x7fff001fed81 = t706;
    *(uint64_t*)0x7fff001fed80 = v12650;

    // 0x1400dc9d4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fed77 = t707;
    *(uint8_t*)0x7fff001fed76 = t708;
    *(uint8_t*)0x7fff001fed75 = t709;
    *(uint8_t*)0x7fff001fed74 = t710;
    *(uint8_t*)0x7fff001fed73 = t711;
    *(uint8_t*)0x7fff001fed72 = t712;
    *(uint8_t*)0x7fff001fed71 = t713;
    *(uint64_t*)0x7fff001fed70 = v12667;

    // 0x1400dca10: mov qword ptr [rcx - 8], rsi
    *(uint8_t*)0x7fff001feff7 = t714;
    *(uint8_t*)0x7fff001feff6 = t715;
    *(uint8_t*)0x7fff001feff5 = t716;
    *(uint8_t*)0x7fff001feff4 = t717;
    *(uint8_t*)0x7fff001feff3 = t718;
    *(uint8_t*)0x7fff001feff2 = t719;
    *(uint8_t*)0x7fff001feff1 = t720;
    *(uint64_t*)0x7fff001feff0 = v12682;

    // 0x1400dca14: mov qword ptr [rcx - 0x10], r13
    *(uint8_t*)0x7fff001fefef = t693;
    *(uint8_t*)0x7fff001fefee = t694;
    *(uint8_t*)0x7fff001fefed = t695;
    *(uint8_t*)0x7fff001fefec = t696;
    *(uint8_t*)0x7fff001fefeb = t697;
    *(uint8_t*)0x7fff001fefea = t698;
    *(uint8_t*)0x7fff001fefe9 = t699;
    *(uint64_t*)0x7fff001fefe8 = v12637;

    // 0x1400dca18: mov qword ptr [rcx - 0x18], rdx
    *(uint8_t*)0x7fff001fefe7 = t721;
    *(uint8_t*)0x7fff001fefe6 = t722;
    *(uint8_t*)0x7fff001fefe5 = t723;
    *(uint8_t*)0x7fff001fefe4 = t724;
    *(uint8_t*)0x7fff001fefe3 = t725;
    *(uint8_t*)0x7fff001fefe2 = t726;
    *(uint8_t*)0x7fff001fefe1 = t727;
    *(uint64_t*)0x7fff001fefe0 = v12680;

    // 0x1400dca1c: mov qword ptr [rcx - 0x20], rax
    *(uint64_t*)0x7fff001fefd8 = v12635;

    // 0x1400dca20: mov qword ptr [rcx - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t700;
    *(uint8_t*)0x7fff001fefd6 = t701;
    *(uint8_t*)0x7fff001fefd5 = t702;
    *(uint8_t*)0x7fff001fefd4 = t703;
    *(uint8_t*)0x7fff001fefd3 = t704;
    *(uint8_t*)0x7fff001fefd2 = t705;
    *(uint8_t*)0x7fff001fefd1 = t706;
    *(uint64_t*)0x7fff001fefd0 = v12650;

    // 0x1400dca24: mov qword ptr [rcx - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t728;
    *(uint8_t*)0x7fff001fefce = t729;
    *(uint8_t*)0x7fff001fefcd = t730;
    *(uint8_t*)0x7fff001fefcc = t731;
    *(uint8_t*)0x7fff001fefcb = t732;
    *(uint8_t*)0x7fff001fefca = t733;
    *(uint8_t*)0x7fff001fefc9 = t734;
    *(uint64_t*)0x7fff001fefc8 = v12688;

    // 0x1400dca28: mov qword ptr [rcx - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t735;
    *(uint8_t*)0x7fff001fefc6 = t736;
    *(uint8_t*)0x7fff001fefc5 = t737;
    *(uint8_t*)0x7fff001fefc4 = t738;
    *(uint8_t*)0x7fff001fefc3 = t739;
    *(uint8_t*)0x7fff001fefc2 = t740;
    *(uint8_t*)0x7fff001fefc1 = t741;
    *(uint64_t*)0x7fff001fefc0 = v12684;

    // 0x1400dca30: mov qword ptr [rcx - 0x40], r10
    *(uint8_t*)0x7fff001fefbf = t742;
    *(uint8_t*)0x7fff001fefbe = t743;
    *(uint8_t*)0x7fff001fefbd = t744;
    *(uint8_t*)0x7fff001fefbc = t745;
    *(uint8_t*)0x7fff001fefbb = t746;
    *(uint8_t*)0x7fff001fefba = t747;
    *(uint8_t*)0x7fff001fefb9 = t748;
    *(uint64_t*)0x7fff001fefb8 = v12686;

    // 0x1400dca3c: mov qword ptr [r8 + 0x373f55], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v12771;

    // 0x1400dca4a: test rbx, rbx
    *(bytes<0>*)<sym> = v12690;

    // 0x1400dca66: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fed8f = t749;
    *(uint8_t*)0x7fff001fed8e = t750;
    *(uint8_t*)0x7fff001fed8d = t751;
    *(uint8_t*)0x7fff001fed8c = t752;
    *(uint8_t*)0x7fff001fed8b = t753;
    *(uint8_t*)0x7fff001fed8a = t754;
    *(uint8_t*)0x7fff001fed89 = t755;
    *(uint64_t*)0x7fff001fed88 = v12821;

    // 0x1400dcaa3: test rbx, rbx
    *(bytes<0>*)<sym> = v12690;

    // 0x1400dcab2: test rbx, rbx
    *(bytes<0>*)<sym> = v12690;

    // 0x1400dcaca: test rbx, rbx
    *(bytes<0>*)<sym> = v12690;

    // 0x1400dcad1: test rbx, rbx
    *(bytes<0>*)<sym> = v12690;

    // 0x1400dcaea: mov qword ptr [rbx], r8
    *(uint64_t*)0x7fff001fed60 = v12925;

    // 0x1400dcaed: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feda7 = t756;
    *(uint8_t*)0x7fff001feda6 = t757;
    *(uint8_t*)0x7fff001feda5 = t758;
    *(uint8_t*)0x7fff001feda4 = t759;
    *(uint8_t*)0x7fff001feda3 = t760;
    *(uint8_t*)0x7fff001feda2 = t761;
    *(uint8_t*)0x7fff001feda1 = t762;
    *(uint64_t*)0x7fff001feda0 = v12910;

    // 0x1400dcaf1: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fedcf = t763;
    *(uint8_t*)0x7fff001fedce = t764;
    *(uint8_t*)0x7fff001fedcd = t765;
    *(uint8_t*)0x7fff001fedcc = t766;
    *(uint8_t*)0x7fff001fedcb = t767;
    *(uint8_t*)0x7fff001fedca = t768;
    *(uint8_t*)0x7fff001fedc9 = t769;
    *(uint64_t*)0x7fff001fedc8 = v12890;

    // 0x1400dcaf6: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fedef = t770;
    *(uint8_t*)0x7fff001fedee = t771;
    *(uint8_t*)0x7fff001feded = t772;
    *(uint8_t*)0x7fff001fedec = t773;
    *(uint8_t*)0x7fff001fedeb = t774;
    *(uint8_t*)0x7fff001fedea = t775;
    *(uint8_t*)0x7fff001fede9 = t776;
    *(uint64_t*)0x7fff001fede8 = v12892;

    // 0x1400dcafb: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001fee27 = t777;
    *(uint8_t*)0x7fff001fee26 = t778;
    *(uint8_t*)0x7fff001fee25 = t779;
    *(uint8_t*)0x7fff001fee24 = t780;
    *(uint8_t*)0x7fff001fee23 = t781;
    *(uint8_t*)0x7fff001fee22 = t782;
    *(uint8_t*)0x7fff001fee21 = t783;
    *(uint64_t*)0x7fff001fee20 = v12894;

    // 0x1400dcb0a: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fee40 = v12988;

    // 0x1400dcb12: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fee87 = t784;
    *(uint8_t*)0x7fff001fee86 = t785;
    *(uint8_t*)0x7fff001fee85 = t786;
    *(uint8_t*)0x7fff001fee84 = t787;
    *(uint8_t*)0x7fff001fee83 = t788;
    *(uint8_t*)0x7fff001fee82 = t789;
    *(uint8_t*)0x7fff001fee81 = t790;
    *(uint64_t*)0x7fff001fee80 = v12870;

    // 0x1400dcb1e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fee8f = t791;
    *(uint8_t*)0x7fff001fee8e = t792;
    *(uint8_t*)0x7fff001fee8d = t793;
    *(uint8_t*)0x7fff001fee8c = t794;
    *(uint8_t*)0x7fff001fee8b = t795;
    *(uint8_t*)0x7fff001fee8a = t796;
    *(uint8_t*)0x7fff001fee89 = t797;
    *(uint64_t*)0x7fff001fee88 = v13018;

    // 0x1400dcb32: mov qword ptr [r12 + 0x148], r10
    *(uint8_t*)0x7fff001feeef = t798;
    *(uint8_t*)0x7fff001feeee = t799;
    *(uint8_t*)0x7fff001feeed = t800;
    *(uint8_t*)0x7fff001feeec = t801;
    *(uint8_t*)0x7fff001feeeb = t802;
    *(uint8_t*)0x7fff001feeea = t803;
    *(uint8_t*)0x7fff001feee9 = t804;
    *(uint64_t*)0x7fff001feee8 = v12844;

    // 0x1400dcb3a: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001feef7 = t805;
    *(uint8_t*)0x7fff001feef6 = t806;
    *(uint8_t*)0x7fff001feef5 = t807;
    *(uint8_t*)0x7fff001feef4 = t808;
    *(uint8_t*)0x7fff001feef3 = t809;
    *(uint8_t*)0x7fff001feef2 = t810;
    *(uint8_t*)0x7fff001feef1 = t811;
    *(uint64_t*)0x7fff001feef0 = v12850;

    // 0x1400dcb42: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fef0f = t812;
    *(uint8_t*)0x7fff001fef0e = t813;
    *(uint8_t*)0x7fff001fef0d = t814;
    *(uint8_t*)0x7fff001fef0c = t815;
    *(uint8_t*)0x7fff001fef0b = t816;
    *(uint8_t*)0x7fff001fef0a = t817;
    *(uint8_t*)0x7fff001fef09 = t818;
    *(uint64_t*)0x7fff001fef08 = v12854;

    // 0x14242797f: mov qword ptr [r12 + 0x40], r10
    *(uint64_t*)0x7fff001fede0 = v13113;

    // 0x142427984: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t819;
    *(uint8_t*)0x7fff001fedee = t820;
    *(uint8_t*)0x7fff001feded = t821;
    *(uint8_t*)0x7fff001fedec = t822;
    *(uint8_t*)0x7fff001fedeb = t823;
    *(uint8_t*)0x7fff001fedea = t824;
    *(uint8_t*)0x7fff001fede9 = t825;
    *(uint64_t*)0x7fff001fede8 = v13117;

    // 0x142427989: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee27 = t826;
    *(uint8_t*)0x7fff001fee26 = t827;
    *(uint8_t*)0x7fff001fee25 = t828;
    *(uint8_t*)0x7fff001fee24 = t829;
    *(uint8_t*)0x7fff001fee23 = t830;
    *(uint8_t*)0x7fff001fee22 = t831;
    *(uint8_t*)0x7fff001fee21 = t832;
    *(uint64_t*)0x7fff001fee20 = v13111;

    // 0x142427991: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee88 = v13092;

    // 0x142427999: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fee97 = t833;
    *(uint8_t*)0x7fff001fee96 = t834;
    *(uint8_t*)0x7fff001fee95 = t835;
    *(uint8_t*)0x7fff001fee94 = t836;
    *(uint8_t*)0x7fff001fee93 = t837;
    *(uint8_t*)0x7fff001fee92 = t838;
    *(uint8_t*)0x7fff001fee91 = t839;
    *(uint64_t*)0x7fff001fee90 = v13115;

    // 0x1424279a1: mov qword ptr [r12 + 0x118], rdi
    *(uint8_t*)0x7fff001feebf = t840;
    *(uint8_t*)0x7fff001feebe = t841;
    *(uint8_t*)0x7fff001feebd = t842;
    *(uint8_t*)0x7fff001feebc = t843;
    *(uint8_t*)0x7fff001feebb = t844;
    *(uint8_t*)0x7fff001feeba = t845;
    *(uint8_t*)0x7fff001feeb9 = t846;
    *(uint64_t*)0x7fff001feeb8 = v13107;

    // 0x1424279a9: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001feeef = t847;
    *(uint8_t*)0x7fff001feeee = t848;
    *(uint8_t*)0x7fff001feeed = t849;
    *(uint8_t*)0x7fff001feeec = t850;
    *(uint8_t*)0x7fff001feeeb = t851;
    *(uint8_t*)0x7fff001feeea = t852;
    *(uint8_t*)0x7fff001feee9 = t853;
    *(uint64_t*)0x7fff001feee8 = v13105;

    // 0x1424279b1: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001feef7 = t854;
    *(uint8_t*)0x7fff001feef6 = t855;
    *(uint8_t*)0x7fff001feef5 = t856;
    *(uint8_t*)0x7fff001feef4 = t857;
    *(uint8_t*)0x7fff001feef3 = t858;
    *(uint8_t*)0x7fff001feef2 = t859;
    *(uint8_t*)0x7fff001feef1 = t860;
    *(uint64_t*)0x7fff001feef0 = v13109;

    // 0x1424279b9: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fef37 = t861;
    *(uint8_t*)0x7fff001fef36 = t862;
    *(uint8_t*)0x7fff001fef35 = t863;
    *(uint8_t*)0x7fff001fef34 = t864;
    *(uint8_t*)0x7fff001fef33 = t865;
    *(uint8_t*)0x7fff001fef32 = t866;
    *(uint8_t*)0x7fff001fef31 = t867;
    *(uint64_t*)0x7fff001fef30 = v13119;

    // 0x1424279d4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fef40 = v13231;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v13253;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t868;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v13221;
    *(uint8_t*)0x7fff001fefd6 = v13222;
    *(uint8_t*)0x7fff001fefd5 = v13223;
    *(uint8_t*)0x7fff001fefd4 = v13224;
    *(uint8_t*)0x7fff001fefd3 = v13225;
    *(uint8_t*)0x7fff001fefd2 = v13226;
    *(uint8_t*)0x7fff001fefd1 = v13227;
    *(uint8_t*)0x7fff001fefcf = v13210;
    *(uint8_t*)0x7fff001fefce = v13211;
    *(uint8_t*)0x7fff001fefcd = v13212;
    *(uint8_t*)0x7fff001fefcc = v13213;
    *(uint8_t*)0x7fff001fefcb = v13214;
    *(uint8_t*)0x7fff001fefca = v13215;
    *(uint8_t*)0x7fff001fefc9 = v13216;
    *(uint128_t*)0x7fff001fefc8 = v13279;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t869;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v13065;
    *(uint8_t*)0x7fff001fefa6 = v13066;
    *(uint8_t*)0x7fff001fefa5 = v13067;
    *(uint8_t*)0x7fff001fefa4 = v13068;
    *(uint8_t*)0x7fff001fefa3 = v13069;
    *(uint8_t*)0x7fff001fefa2 = v13070;
    *(uint8_t*)0x7fff001fefa1 = v13071;
    *(uint8_t*)0x7fff001fef9f = v12476;
    *(uint8_t*)0x7fff001fef9e = v12477;
    *(uint8_t*)0x7fff001fef9d = v12478;
    *(uint8_t*)0x7fff001fef9c = v12479;
    *(uint8_t*)0x7fff001fef9b = v12480;
    *(uint8_t*)0x7fff001fef9a = v12481;
    *(uint8_t*)0x7fff001fef99 = v12482;
    *(uint128_t*)0x7fff001fef98 = v13370;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t870;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v12429;
    *(uint8_t*)0x7fff001fef96 = v12430;
    *(uint8_t*)0x7fff001fef95 = v12431;
    *(uint8_t*)0x7fff001fef94 = v12432;
    *(uint8_t*)0x7fff001fef93 = v12433;
    *(uint8_t*)0x7fff001fef92 = v12434;
    *(uint8_t*)0x7fff001fef91 = v12435;
    *(uint8_t*)0x7fff001fef8f = v13199;
    *(uint8_t*)0x7fff001fef8e = v13200;
    *(uint8_t*)0x7fff001fef8d = v13201;
    *(uint8_t*)0x7fff001fef8c = v13202;
    *(uint8_t*)0x7fff001fef8b = v13203;
    *(uint8_t*)0x7fff001fef8a = v13204;
    *(uint8_t*)0x7fff001fef89 = v13205;
    *(uint128_t*)0x7fff001fef88 = v13401;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t871;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v13188;
    *(uint8_t*)0x7fff001fef86 = v13189;
    *(uint8_t*)0x7fff001fef85 = v13190;
    *(uint8_t*)0x7fff001fef84 = v13191;
    *(uint8_t*)0x7fff001fef83 = v13192;
    *(uint8_t*)0x7fff001fef82 = v13193;
    *(uint8_t*)0x7fff001fef81 = v13194;
    *(uint8_t*)0x7fff001fef7f = v12398;
    *(uint8_t*)0x7fff001fef7e = v12399;
    *(uint8_t*)0x7fff001fef7d = v12400;
    *(uint8_t*)0x7fff001fef7c = v12401;
    *(uint8_t*)0x7fff001fef7b = v12402;
    *(uint8_t*)0x7fff001fef7a = v12403;
    *(uint8_t*)0x7fff001fef79 = v12404;
    *(uint128_t*)0x7fff001fef78 = v13432;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t872;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v13177;
    *(uint8_t*)0x7fff001fef56 = v13178;
    *(uint8_t*)0x7fff001fef55 = v13179;
    *(uint8_t*)0x7fff001fef54 = v13180;
    *(uint8_t*)0x7fff001fef53 = v13181;
    *(uint8_t*)0x7fff001fef52 = v13182;
    *(uint8_t*)0x7fff001fef51 = v13183;
    *(uint8_t*)0x7fff001fef4f = v12283;
    *(uint8_t*)0x7fff001fef4e = v12284;
    *(uint8_t*)0x7fff001fef4d = v12285;
    *(uint8_t*)0x7fff001fef4c = v12286;
    *(uint8_t*)0x7fff001fef4b = v12287;
    *(uint8_t*)0x7fff001fef4a = v12288;
    *(uint8_t*)0x7fff001fef49 = v12289;
    *(uint128_t*)0x7fff001fef48 = v13523;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t873;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v12198;
    *(uint8_t*)0x7fff001fef36 = v12199;
    *(uint8_t*)0x7fff001fef35 = v12200;
    *(uint8_t*)0x7fff001fef34 = v12201;
    *(uint8_t*)0x7fff001fef33 = v12202;
    *(uint8_t*)0x7fff001fef32 = v12203;
    *(uint8_t*)0x7fff001fef31 = v12204;
    *(uint8_t*)0x7fff001fef2f = v13166;
    *(uint8_t*)0x7fff001fef2e = v13167;
    *(uint8_t*)0x7fff001fef2d = v13168;
    *(uint8_t*)0x7fff001fef2c = v13169;
    *(uint8_t*)0x7fff001fef2b = v13170;
    *(uint8_t*)0x7fff001fef2a = v13171;
    *(uint8_t*)0x7fff001fef29 = v13172;
    *(uint128_t*)0x7fff001fef28 = v13584;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t874;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v13155;
    *(uint8_t*)0x7fff001fef26 = v13156;
    *(uint8_t*)0x7fff001fef25 = v13157;
    *(uint8_t*)0x7fff001fef24 = v13158;
    *(uint8_t*)0x7fff001fef23 = v13159;
    *(uint8_t*)0x7fff001fef22 = v13160;
    *(uint8_t*)0x7fff001fef21 = v13161;
    *(uint8_t*)0x7fff001fef1f = v13008;
    *(uint8_t*)0x7fff001fef1e = v13009;
    *(uint8_t*)0x7fff001fef1d = v13010;
    *(uint8_t*)0x7fff001fef1c = v13011;
    *(uint8_t*)0x7fff001fef1b = v13012;
    *(uint8_t*)0x7fff001fef1a = v13013;
    *(uint8_t*)0x7fff001fef19 = v13014;
    *(uint128_t*)0x7fff001fef18 = v13615;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t875;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v11930;
    *(uint8_t*)0x7fff001feec6 = v11931;
    *(uint8_t*)0x7fff001feec5 = v11932;
    *(uint8_t*)0x7fff001feec4 = v11933;
    *(uint8_t*)0x7fff001feec3 = v11934;
    *(uint8_t*)0x7fff001feec2 = v11935;
    *(uint8_t*)0x7fff001feec1 = v11936;
    *(uint8_t*)0x7fff001feebf = v13144;
    *(uint8_t*)0x7fff001feebe = v13145;
    *(uint8_t*)0x7fff001feebd = v13146;
    *(uint8_t*)0x7fff001feebc = v13147;
    *(uint8_t*)0x7fff001feebb = v13148;
    *(uint8_t*)0x7fff001feeba = v13149;
    *(uint8_t*)0x7fff001feeb9 = v13150;
    *(uint128_t*)0x7fff001feeb8 = v13796;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t876;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v13133;
    *(uint8_t*)0x7fff001fee86 = v13134;
    *(uint8_t*)0x7fff001fee85 = v13135;
    *(uint8_t*)0x7fff001fee84 = v13136;
    *(uint8_t*)0x7fff001fee83 = v13137;
    *(uint8_t*)0x7fff001fee82 = v13138;
    *(uint8_t*)0x7fff001fee81 = v13139;
    *(uint8_t*)0x7fff001fee7f = v13122;
    *(uint8_t*)0x7fff001fee7e = v13123;
    *(uint8_t*)0x7fff001fee7d = v13124;
    *(uint8_t*)0x7fff001fee7c = v13125;
    *(uint8_t*)0x7fff001fee7b = v13126;
    *(uint8_t*)0x7fff001fee7a = v13127;
    *(uint8_t*)0x7fff001fee79 = v13128;
    *(uint128_t*)0x7fff001fee78 = v13917;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t877;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee67 = v12956;
    *(uint8_t*)0x7fff001fee66 = v12957;
    *(uint8_t*)0x7fff001fee65 = v12958;
    *(uint8_t*)0x7fff001fee64 = v12959;
    *(uint8_t*)0x7fff001fee63 = v12960;
    *(uint8_t*)0x7fff001fee62 = v12961;
    *(uint8_t*)0x7fff001fee61 = v12962;
    *(uint8_t*)0x7fff001fee5f = v11708;
    *(uint8_t*)0x7fff001fee5e = v11709;
    *(uint8_t*)0x7fff001fee5d = v11710;
    *(uint8_t*)0x7fff001fee5c = v11711;
    *(uint8_t*)0x7fff001fee5b = v11712;
    *(uint8_t*)0x7fff001fee5a = v11713;
    *(uint8_t*)0x7fff001fee59 = v11714;
    *(uint128_t*)0x7fff001fee58 = v13978;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t878;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee47 = v11623;
    *(uint8_t*)0x7fff001fee46 = v11624;
    *(uint8_t*)0x7fff001fee45 = v11625;
    *(uint8_t*)0x7fff001fee44 = v11626;
    *(uint8_t*)0x7fff001fee43 = v11627;
    *(uint8_t*)0x7fff001fee42 = v11628;
    *(uint8_t*)0x7fff001fee41 = v11629;
    *(uint8_t*)0x7fff001fee3f = v12945;
    *(uint8_t*)0x7fff001fee3e = v12946;
    *(uint8_t*)0x7fff001fee3d = v12947;
    *(uint8_t*)0x7fff001fee3c = v12948;
    *(uint8_t*)0x7fff001fee3b = v12949;
    *(uint8_t*)0x7fff001fee3a = v12950;
    *(uint8_t*)0x7fff001fee39 = v12951;
    *(uint128_t*)0x7fff001fee38 = v14039;

    // 0x141f87c05: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t879;
    *(uint8_t*)0x7fff001fef36 = t880;
    *(uint8_t*)0x7fff001fef35 = t881;
    *(uint8_t*)0x7fff001fef34 = t882;
    *(uint8_t*)0x7fff001fef33 = t883;
    *(uint8_t*)0x7fff001fef32 = t884;
    *(uint8_t*)0x7fff001fef31 = t885;
    *(uint64_t*)0x7fff001fef30 = v14090;

    // 0x1403a8f8a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x1403a8f8f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t886;
    *(uint8_t*)0x7fff001fee4e = t887;
    *(uint8_t*)0x7fff001fee4d = t888;
    *(uint8_t*)0x7fff001fee4c = t889;
    *(uint8_t*)0x7fff001fee4b = t890;
    *(uint8_t*)0x7fff001fee4a = t891;
    *(uint8_t*)0x7fff001fee49 = t892;
    *(uint64_t*)0x7fff001fee48 = v14128;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t893;
    *(uint8_t*)0x7fff001fee76 = t894;
    *(uint8_t*)0x7fff001fee75 = t895;
    *(uint8_t*)0x7fff001fee74 = t896;
    *(uint8_t*)0x7fff001fee73 = t897;
    *(uint8_t*)0x7fff001fee72 = t898;
    *(uint8_t*)0x7fff001fee71 = t899;
    *(uint64_t*)0x7fff001fee70 = v14134;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v14138;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t900;
    *(uint8_t*)0x7fff001fee96 = t901;
    *(uint8_t*)0x7fff001fee95 = t902;
    *(uint8_t*)0x7fff001fee94 = t903;
    *(uint8_t*)0x7fff001fee93 = t904;
    *(uint8_t*)0x7fff001fee92 = t905;
    *(uint8_t*)0x7fff001fee91 = t906;
    *(uint64_t*)0x7fff001fee90 = v14140;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t907;
    *(uint8_t*)0x7fff001feece = t908;
    *(uint8_t*)0x7fff001feecd = t909;
    *(uint8_t*)0x7fff001feecc = t910;
    *(uint8_t*)0x7fff001feecb = t911;
    *(uint8_t*)0x7fff001feeca = t912;
    *(uint8_t*)0x7fff001feec9 = t913;
    *(uint64_t*)0x7fff001feec8 = v14148;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v14160;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v14403;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v14417;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v14451;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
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
    *(uint64_t*)0x7fff001fee28 = v14464;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t914;
    *(uint8_t*)0x7fff001fee26 = t915;
    *(uint8_t*)0x7fff001fee25 = t916;
    *(uint8_t*)0x7fff001fee24 = t917;
    *(uint8_t*)0x7fff001fee23 = t918;
    *(uint8_t*)0x7fff001fee22 = t919;
    *(uint8_t*)0x7fff001fee21 = t920;
    *(uint64_t*)0x7fff001fee20 = v14178;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v14526;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t921;
    *(uint8_t*)0x7fff001fef2e = t922;
    *(uint8_t*)0x7fff001fef2d = t923;
    *(uint8_t*)0x7fff001fef2c = t924;
    *(uint8_t*)0x7fff001fef2b = t925;
    *(uint8_t*)0x7fff001fef2a = t926;
    *(uint8_t*)0x7fff001fef29 = t927;
    *(uint64_t*)0x7fff001fef28 = v14158;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14542;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t928;
    *(uint8_t*)0x7fff001fef3e = t929;
    *(uint8_t*)0x7fff001fef3d = t930;
    *(uint8_t*)0x7fff001fef3c = t931;
    *(uint8_t*)0x7fff001fef3b = t932;
    *(uint8_t*)0x7fff001fef3a = t933;
    *(uint8_t*)0x7fff001fef39 = t934;
    *(uint64_t*)0x7fff001fef38 = v14162;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t935;
    *(uint8_t*)0x7fff001fef46 = t936;
    *(uint8_t*)0x7fff001fef45 = t937;
    *(uint8_t*)0x7fff001fef44 = t938;
    *(uint8_t*)0x7fff001fef43 = t939;
    *(uint8_t*)0x7fff001fef42 = t940;
    *(uint8_t*)0x7fff001fef41 = t941;
    *(uint64_t*)0x7fff001fef40 = v14164;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14166;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t942;
    *(uint8_t*)0x7fff001fef66 = t943;
    *(uint8_t*)0x7fff001fef65 = t944;
    *(uint8_t*)0x7fff001fef64 = t945;
    *(uint8_t*)0x7fff001fef63 = t946;
    *(uint8_t*)0x7fff001fef62 = t947;
    *(uint8_t*)0x7fff001fef61 = t948;
    *(uint64_t*)0x7fff001fef60 = v14170;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14172;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t949;
    *(uint8_t*)0x7fff001fef96 = t950;
    *(uint8_t*)0x7fff001fef95 = t951;
    *(uint8_t*)0x7fff001fef94 = t952;
    *(uint8_t*)0x7fff001fef93 = t953;
    *(uint8_t*)0x7fff001fef92 = t954;
    *(uint8_t*)0x7fff001fef91 = t955;
    *(uint64_t*)0x7fff001fef90 = v14539;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t956;
    *(uint8_t*)0x7fff001fef9e = t957;
    *(uint8_t*)0x7fff001fef9d = t958;
    *(uint8_t*)0x7fff001fef9c = t959;
    *(uint8_t*)0x7fff001fef9b = t960;
    *(uint8_t*)0x7fff001fef9a = t961;
    *(uint8_t*)0x7fff001fef99 = t962;
    *(uint64_t*)0x7fff001fef98 = v14180;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t963;
    *(uint8_t*)0x7fff001fefb6 = t964;
    *(uint8_t*)0x7fff001fefb5 = t965;
    *(uint8_t*)0x7fff001fefb4 = t966;
    *(uint8_t*)0x7fff001fefb3 = t967;
    *(uint8_t*)0x7fff001fefb2 = t968;
    *(uint8_t*)0x7fff001fefb1 = t969;
    *(uint64_t*)0x7fff001fefb0 = v14184;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a8f99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v14813;

    // 0x140019918: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x63;
    *(uint8_t*)0x7fff001fee46 = 0xa4;
    *(uint8_t*)0x7fff001fee45 = 0xa3;
    *(uint8_t*)0x7fff001fee44 = 0x7e;
    *(uint8_t*)0x7fff001fee43 = 0x71;
    *(uint8_t*)0x7fff001fee42 = 0xf5;
    *(uint8_t*)0x7fff001fee41 = 0xf6;
    *(uint64_t*)0x7fff001fee40 = v14846;

    // 0x140019929: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xde;
    *(uint8_t*)0x7fff001fefde = 0xfd;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x82;
    *(uint8_t*)0x7fff001fefdb = 0x88;
    *(uint8_t*)0x7fff001fefda = 0x60;
    *(uint8_t*)0x7fff001fefd9 = 0xf8;
    *(uint64_t*)0x7fff001fefd8 = v14867;

    // 0x140aa65fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t942;
    *(uint8_t*)0x7fff001fee36 = t943;
    *(uint8_t*)0x7fff001fee35 = t944;
    *(uint8_t*)0x7fff001fee34 = t945;
    *(uint8_t*)0x7fff001fee33 = t946;
    *(uint8_t*)0x7fff001fee32 = t947;
    *(uint8_t*)0x7fff001fee31 = t948;
    *(uint64_t*)0x7fff001fee30 = v14170;

    // 0x140aa661c: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t970;
    *(uint8_t*)0x7fff001fed16 = t971;
    *(uint8_t*)0x7fff001fed15 = t972;
    *(uint8_t*)0x7fff001fed14 = t973;
    *(uint8_t*)0x7fff001fed13 = t974;
    *(uint8_t*)0x7fff001fed12 = t975;
    *(uint8_t*)0x7fff001fed11 = t976;
    *(uint64_t*)0x7fff001fed10 = v14928;

    // 0x140aa662f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2082b98e4f2f48b8;

    // 0x140aa6638: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14970;

    // 0x140aa664b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5b37d16b33a3f886;

    // 0x140aa6651: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15002;

    // 0x140aa666a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5b37d16b33a3f885;

    // 0x140aa6670: mov byte ptr [rbp - 0x29], bl
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x140aa6703: mov ecx, ebx
    *(bytes<0>*)<sym> = t977;

    // 0x140aa6712: mov qword ptr [rbp - 0x360], r10
    *(uint8_t*)0x7fff001fead7 = 0xa3;
    *(uint8_t*)0x7fff001fead6 = 0xa3;
    *(uint8_t*)0x7fff001fead5 = 0xc3;
    *(uint8_t*)0x7fff001fead4 = 0x98;
    *(uint8_t*)0x7fff001fead3 = 0x86;
    *(uint8_t*)0x7fff001fead2 = 0xd0;
    *(uint8_t*)0x7fff001fead1 = 0xa5;
    *(uint64_t*)0x7fff001fead0 = v15120;

    // 0x140aa674c: mov qword ptr [rbp - 0x380], r9
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v15273;

    // 0x140aa6761: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15015;

    // 0x140aa6783: mov qword ptr [rbp - 0x368], r12
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x7f;
    *(uint8_t*)0x7fff001feacc = 0xff;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x1f;
    *(uint8_t*)0x7fff001feac9 = 0xee;
    *(uint64_t*)0x7fff001feac8 = v14809;

    // 0x140aa678e: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x63;
    *(uint8_t*)0x7fff001feb56 = 0xa4;
    *(uint8_t*)0x7fff001feb55 = 0xa3;
    *(uint8_t*)0x7fff001feb54 = 0x7e;
    *(uint8_t*)0x7fff001feb53 = 0x71;
    *(uint8_t*)0x7fff001feb52 = 0xf5;
    *(uint8_t*)0x7fff001feb51 = 0xf6;
    *(uint64_t*)0x7fff001feb50 = v15355;

    // 0x140aa679a: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t978;
    *(uint8_t*)0x7fff001febd6 = t979;
    *(uint8_t*)0x7fff001febd5 = t980;
    *(uint8_t*)0x7fff001febd4 = t981;
    *(uint8_t*)0x7fff001febd3 = t982;
    *(uint8_t*)0x7fff001febd2 = t983;
    *(uint8_t*)0x7fff001febd1 = t984;
    *(uint64_t*)0x7fff001febd0 = v15368;

    // 0x140aa67a6: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t985;
    *(uint8_t*)0x7fff001feac6 = t986;
    *(uint8_t*)0x7fff001feac5 = t987;
    *(uint8_t*)0x7fff001feac4 = t988;
    *(uint8_t*)0x7fff001feac3 = t989;
    *(uint8_t*)0x7fff001feac2 = t990;
    *(uint8_t*)0x7fff001feac1 = t991;
    *(uint64_t*)0x7fff001feac0 = v15381;

    // 0x140aa67b2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v15394;

    // 0x140aa67c1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t992;
    *(uint8_t*)0x7fff001fec8e = t993;
    *(uint8_t*)0x7fff001fec8d = t994;
    *(uint8_t*)0x7fff001fec8c = t995;
    *(uint8_t*)0x7fff001fec8b = t996;
    *(uint8_t*)0x7fff001fec8a = t997;
    *(uint8_t*)0x7fff001fec89 = t998;
    *(uint64_t*)0x7fff001fec88 = v15407;

    // 0x140aa67d0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v15420;

    // 0x140aa67dc: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x1;
    *(uint8_t*)0x7fff001fea8b = 0x40;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x3d;
    *(uint64_t*)0x7fff001fea88 = v15433;

    // 0x140aa67eb: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = t999;
    *(uint8_t*)0x7fff001feaae = t1000;
    *(uint8_t*)0x7fff001feaad = t1001;
    *(uint8_t*)0x7fff001feaac = t1002;
    *(uint8_t*)0x7fff001feaab = t1003;
    *(uint8_t*)0x7fff001feaaa = t1004;
    *(uint8_t*)0x7fff001feaa9 = t1005;
    *(uint64_t*)0x7fff001feaa8 = v15446;

    // 0x140aa67fa: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t1006;
    *(uint8_t*)0x7fff001febce = t1007;
    *(uint8_t*)0x7fff001febcd = t1008;
    *(uint8_t*)0x7fff001febcc = t1009;
    *(uint8_t*)0x7fff001febcb = t1010;
    *(uint8_t*)0x7fff001febca = t1011;
    *(uint8_t*)0x7fff001febc9 = t1012;
    *(uint64_t*)0x7fff001febc8 = v15459;

    // 0x140aa6809: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t1013;
    *(uint8_t*)0x7fff001febc6 = t1014;
    *(uint8_t*)0x7fff001febc5 = t1015;
    *(uint8_t*)0x7fff001febc4 = t1016;
    *(uint8_t*)0x7fff001febc3 = t1017;
    *(uint8_t*)0x7fff001febc2 = t1018;
    *(uint8_t*)0x7fff001febc1 = t1019;
    *(uint64_t*)0x7fff001febc0 = v15472;

    // 0x140aa6818: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v15485;

    // 0x140aa6827: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t1020;
    *(uint8_t*)0x7fff001feaa6 = t1021;
    *(uint8_t*)0x7fff001feaa5 = t1022;
    *(uint8_t*)0x7fff001feaa4 = t1023;
    *(uint8_t*)0x7fff001feaa3 = t1024;
    *(uint8_t*)0x7fff001feaa2 = t1025;
    *(uint8_t*)0x7fff001feaa1 = t1026;
    *(uint64_t*)0x7fff001feaa0 = v15498;

    // 0x140aa6836: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t1027;
    *(uint8_t*)0x7fff001fea9e = t1028;
    *(uint8_t*)0x7fff001fea9d = t1029;
    *(uint8_t*)0x7fff001fea9c = t1030;
    *(uint8_t*)0x7fff001fea9b = t1031;
    *(uint8_t*)0x7fff001fea9a = t1032;
    *(uint8_t*)0x7fff001fea99 = t1033;
    *(uint64_t*)0x7fff001fea98 = v15511;

    // 0x140aa6845: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t1034;
    *(uint8_t*)0x7fff001fea96 = t1035;
    *(uint8_t*)0x7fff001fea95 = t1036;
    *(uint8_t*)0x7fff001fea94 = t1037;
    *(uint8_t*)0x7fff001fea93 = t1038;
    *(uint8_t*)0x7fff001fea92 = t1039;
    *(uint8_t*)0x7fff001fea91 = t1040;
    *(uint64_t*)0x7fff001fea90 = v15524;

    // 0x140aa684c: mov qword ptr [rax + r13], r11
    *(uint64_t*)0x7fff001fed08 = v15015;

    // 0x140aa6867: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v15568;

    // 0x140aa68b1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15647;

    // 0x140aa68f4: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v15723;

    // 0x140aa693a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15799;

    // 0x140aa6980: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v15875;

    // 0x140aa69b9: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v15241;

    // 0x140aa69cd: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v15964;

    // 0x140aa69de: cmp r14, rax
    *(bytes<0>*)<sym> = 0x954ab49414a7ec0b;

    // 0x140aa69e1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140aa69f1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x954ab49414a7ec0c;

    // 0x140aa69fa: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16008;

    // 0x140aa6a6c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16140;

    // 0x140aa6a7a: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0xde;
    *(uint8_t*)0x7fff001fec9e = 0xfd;
    *(uint8_t*)0x7fff001fec9d = 0x34;
    *(uint8_t*)0x7fff001fec9c = 0x82;
    *(uint8_t*)0x7fff001fec9b = 0x88;
    *(uint8_t*)0x7fff001fec9a = 0x60;
    *(uint8_t*)0x7fff001fec99 = 0xf8;
    *(uint64_t*)0x7fff001fec98 = v14930;

    // 0x140aa6abc: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140aa6adc: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140aa6adf: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x140aa6ae4: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v16262;

    // 0x140aa6aee: mov qword ptr [rsi + rdx], r12
    *(uint64_t*)0x7fff001fed08 = v16175;

    // 0x140aa6b0a: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6b12: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v16354;

    // 0x140aa6b3a: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15590;

    // 0x140aa6b77: cmp r8d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6b8e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6bad: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v16610;

    // 0x140aa6bbb: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v16641;

    // 0x140aa6bdd: mov dword ptr [rbp - 0x2b8], edx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x140aa6bf7: mov dword ptr [rbp - 0x100], ebx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140aa6c00: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v16693;

    // 0x140aa6c16: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v16726;

    // 0x140aa6c47: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16809;

    // 0x140aa6c57: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v16829;

    // 0x140aa6c5e: mov dword ptr [rbp - 0xf0], r9d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140aa6c6c: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v16867;

    // 0x140aa6c75: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6c7b: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16900;

    // 0x140aa6c87: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v16915;

    // 0x140aa6c90: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6c96: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16949;

    // 0x140aa6ca2: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v16964;

    // 0x140aa6cb8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6cc5: mov dword ptr [rbp - 0x1b8], r11d
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x140aa6cd8: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d16: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x140aa6d26: mov dword ptr [rbp - 0x60], r14d
    *(uint32_t*)0x7fff001fedd0 = 0x4e1;

    // 0x140aa6d3a: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x140aa6d55: cmp word ptr [rbp - 0xf0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d6a: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d79: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x140aa6d89: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d91: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6da4: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6dbd: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6dd1: mov dword ptr [rbp - 0x2a4], ecx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x140aa6de1: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x140aa6dfc: cmp word ptr [rbp - 0x60], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6e0b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v17458;

    // 0x140aa6e2d: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0xb3670f57;

    // 0x140aa6e44: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x10;

    // 0x140aa6e5c: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6eb2: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140aa6ed1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17733;

    // 0x140aa6ef5: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v17638;

    // 0x140aa6f07: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v17814;

    // 0x140aa6f20: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v17847;

    // 0x140aa6f4d: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140aa6f8a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18004;

    // 0x140aa6f94: mov dword ptr [rbp - 0x1ac], edx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x140aa6fa5: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18040;

    // 0x140aa6faf: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x140aa6fbb: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v18078;

    // 0x140aa6fc5: mov dword ptr [rbp - 0x248], edx
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x140aa6fd3: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6fdd: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6ff4: mov dword ptr [rbp - 0x180], esi
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140aa700a: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x204;

    // 0x140aa7020: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7061: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v18344;

    // 0x140aa706a: cmp word ptr [rbp - 0x1ac], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa707f: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70d4: cmp dword ptr [rbp - 0xc4], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70f1: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70fa: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v18554;

    // 0x140aa7109: mov dword ptr [rbp - 0x2b4], esi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x140aa7115: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140aa712f: cmp cx, word ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7148: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7169: cmp word ptr [rbp - 0xf8], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa717c: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa718b: cmp bx, cx
    *(bytes<0>*)<sym> = 0x149;

    // 0x140aa71d9: cmp r12d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x14;

    // 0x140aa71f2: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7243: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v18987;

    // 0x140aa7259: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v19020;

    // 0x140aa7276: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140aa72bc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v19146;

    // 0x140aa72c3: mov dword ptr [rbp - 0x29c], ecx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x140aa72d1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v19184;

    // 0x140aa72d8: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140aa72e4: mov dword ptr [rbp - 0xd0], ebx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140aa72f0: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140aa72ff: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7308: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa730e: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140aa732d: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140aa733b: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7356: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7386: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19472;

    // 0x140aa7396: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19494;

    // 0x140aa73a4: mov dword ptr [rbp - 0x298], r14d
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x140aa73b0: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x140aa73da: cmp word ptr [rbp - 0xc4], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa73ee: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7403: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7417: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7421: cmp word ptr [rbp - 0xb0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7436: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7452: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa745e: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v19794;

    // 0x140aa7476: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa74a2: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x579ec539;

    // 0x140aa74bb: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa74d9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7505: mov edx, eax
    *(bytes<0>*)<sym> = t1041;

    // 0x140aa7507: shr edx, 2
    *(bytes<0>*)<sym> = t1042;

    // 0x140aa750f: and edx, ecx
    *(bytes<0>*)<sym> = t1043;

    // 0x140aa7511: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = t1044;
    *(uint8_t*)0x7fff001febfa = t1045;
    *(uint8_t*)0x7fff001febf9 = t1046;
    *(uint32_t*)0x7fff001febf8 = v20035;

    // 0x140aa7517: mov edi, eax
    *(bytes<0>*)<sym> = t1041;

    // 0x140aa7519: shr edi, 0xe
    *(bytes<0>*)<sym> = t1047;

    // 0x140aa751c: and edi, ecx
    *(bytes<0>*)<sym> = t1048;

    // 0x140aa751e: mov dword ptr [rbp - 0x230], edi
    *(uint8_t*)0x7fff001fec03 = t1049;
    *(uint8_t*)0x7fff001fec02 = t1050;
    *(uint8_t*)0x7fff001fec01 = t1051;
    *(uint32_t*)0x7fff001fec00 = v20061;

    // 0x140aa7524: imul esi, edx, 0x54
    *(bytes<0>*)<sym> = t1052;

    // 0x140aa7527: mov dword ptr [rbp - 0x240], esi
    *(uint8_t*)0x7fff001febf3 = t1053;
    *(uint8_t*)0x7fff001febf2 = t1054;
    *(uint8_t*)0x7fff001febf1 = t1055;
    *(uint32_t*)0x7fff001febf0 = v20076;

    // 0x140aa752d: shl esi, 0xc
    *(bytes<0>*)<sym> = t1056;

    // 0x140aa7530: imul eax, edx, 0xb01
    *(bytes<0>*)<sym> = t1057;

    // 0x140aa7536: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = t1058;
    *(uint8_t*)0x7fff001febe2 = t1059;
    *(uint8_t*)0x7fff001febe1 = t1060;
    *(uint32_t*)0x7fff001febe0 = v20096;

    // 0x140aa753c: add esi, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x140aa753e: imul eax, edi, 0xb01
    *(bytes<0>*)<sym> = t1062;

    // 0x140aa7544: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t1063;
    *(uint8_t*)0x7fff001fec16 = t1064;
    *(uint8_t*)0x7fff001fec15 = t1065;
    *(uint8_t*)0x7fff001fec14 = t1066;
    *(uint8_t*)0x7fff001fec13 = t1067;
    *(uint8_t*)0x7fff001fec12 = t1068;
    *(uint8_t*)0x7fff001fec11 = t1069;
    *(uint64_t*)0x7fff001fec10 = v20118;

    // 0x140aa754b: shl eax, 0xc
    *(bytes<0>*)<sym> = t1070;

    // 0x140aa754e: add eax, esi
    *(bytes<0>*)<sym> = t1071;

    // 0x140aa7570: mov qword ptr [rbp - 0x178], r11
    *(uint64_t*)0x7fff001fecb8 = v20013;

    // 0x140aa7582: mov qword ptr [rbp - 0x258], rcx
    *(uint64_t*)0x7fff001febd8 = v20206;

    // 0x140aa759b: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v20239;

    // 0x140aa75b4: and esi, eax
    *(bytes<0>*)<sym> = t1072;

    // 0x140aa75b6: mov dword ptr [rbp - 0x228], esi
    *(uint8_t*)0x7fff001fec0b = t1073;
    *(uint8_t*)0x7fff001fec0a = t1074;
    *(uint8_t*)0x7fff001fec09 = t1075;
    *(uint32_t*)0x7fff001fec08 = v20269;

    // 0x140aa75bc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t1076;
    *(uint8_t*)0x7fff001fed9e = t1077;
    *(uint8_t*)0x7fff001fed9d = t1078;
    *(uint8_t*)0x7fff001fed9c = t1079;
    *(uint8_t*)0x7fff001fed9b = t1080;
    *(uint8_t*)0x7fff001fed9a = t1081;
    *(uint8_t*)0x7fff001fed99 = t1082;
    *(uint64_t*)0x7fff001fed98 = v20150;

    // 0x140aa75c6: and esi, eax
    *(bytes<0>*)<sym> = t1083;

    // 0x140aa75cb: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t1084;
    *(uint8_t*)0x7fff001fec36 = t1085;
    *(uint8_t*)0x7fff001fec35 = t1086;
    *(uint8_t*)0x7fff001fec34 = t1087;
    *(uint8_t*)0x7fff001fec33 = t1088;
    *(uint8_t*)0x7fff001fec32 = t1089;
    *(uint8_t*)0x7fff001fec31 = t1090;
    *(uint64_t*)0x7fff001fec30 = v20298;

    // 0x140aa75d5: and eax, ebx
    *(bytes<0>*)<sym> = t1091;

    // 0x140aa75d7: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = t1092;
    *(uint8_t*)0x7fff001fecfe = t1093;
    *(uint8_t*)0x7fff001fecfd = t1094;
    *(uint8_t*)0x7fff001fecfc = t1095;
    *(uint32_t*)0x7fff001fecfc = v20320;

    // 0x140aa75dd: and edi, ebx
    *(bytes<0>*)<sym> = t1091;

    // 0x140aa75e7: and esi, r15d
    *(bytes<0>*)<sym> = t1096;

    // 0x140aa75ea: add esi, esi
    *(bytes<0>*)<sym> = t1097;

    // 0x140aa75ec: add r15d, edx
    *(bytes<0>*)<sym> = t1098;

    // 0x140aa75ef: neg esi
    *(bytes<0>*)<sym> = t1099;

    // 0x140aa75f1: lea r10d, [rdx + rsi]
    *(bytes<0>*)<sym> = t1100;

    // 0x140aa75f5: add r10d, 0x147
    *(bytes<0>*)<sym> = t1101;

    // 0x140aa7604: and r9d, eax
    *(bytes<0>*)<sym> = t1091;

    // 0x140aa7607: and r15d, eax
    *(bytes<0>*)<sym> = t1102;

    // 0x140aa760a: and r10d, eax
    *(bytes<0>*)<sym> = t1103;

    // 0x140aa7619: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20424;

    // 0x140aa7626: shr esi, 0xb
    *(bytes<0>*)<sym> = t1104;

    // 0x140aa762b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t1105;
    *(uint8_t*)0x7fff001fee0e = t1106;
    *(uint8_t*)0x7fff001fee0d = t1107;
    *(uint8_t*)0x7fff001fee0c = t1108;
    *(uint8_t*)0x7fff001fee0b = t1109;
    *(uint8_t*)0x7fff001fee0a = t1110;
    *(uint8_t*)0x7fff001fee09 = t1111;
    *(uint64_t*)0x7fff001fee08 = v20456;

    // 0x140aa762f: and edx, eax
    *(bytes<0>*)<sym> = t1112;

    // 0x140aa7637: mov dword ptr [rbp - 0x294], edx
    *(uint8_t*)0x7fff001feb9f = t1113;
    *(uint8_t*)0x7fff001feb9e = t1114;
    *(uint8_t*)0x7fff001feb9d = t1115;
    *(uint8_t*)0x7fff001feb9c = t1116;
    *(uint32_t*)0x7fff001feb9c = v20476;

    // 0x140aa764c: shr eax, 0xa
    *(bytes<0>*)<sym> = t1117;

    // 0x140aa764f: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = t1118;
    *(uint8_t*)0x7fff001fec42 = t1119;
    *(uint8_t*)0x7fff001fec41 = t1120;
    *(uint8_t*)0x7fff001fec40 = t1121;
    *(uint32_t*)0x7fff001fec40 = v20511;

    // 0x140aa765d: cmp cx, di
    *(bytes<0>*)<sym> = t1122;

    // 0x140aa7666: add esi, edx
    *(bytes<0>*)<sym> = t1123;

    // 0x140aa766a: and eax, r8d
    *(bytes<0>*)<sym> = t1124;

    // 0x140aa766f: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = t1125;
    *(uint8_t*)0x7fff001fec3a = t1126;
    *(uint8_t*)0x7fff001fec39 = t1127;
    *(uint32_t*)0x7fff001fec38 = v20571;

    // 0x140aa767a: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7681: mov dword ptr [rbp - 0x218], eax
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140aa768b: and eax, r8d
    *(bytes<0>*)<sym> = t1124;

    // 0x140aa768e: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = t1128;
    *(uint8_t*)0x7fff001fec22 = t1129;
    *(uint8_t*)0x7fff001fec21 = t1130;
    *(uint32_t*)0x7fff001fec20 = v20630;

    // 0x140aa7694: cmp r15w, r9w
    *(bytes<0>*)<sym> = t1131;

    // 0x140aa76a0: add esi, esi
    *(bytes<0>*)<sym> = t1132;

    // 0x140aa76a2: and esi, 0x1f0
    *(bytes<0>*)<sym> = t1133;

    // 0x140aa76ab: cmp r10w, r15w
    *(bytes<0>*)<sym> = t1134;

    // 0x140aa76b3: add r9d, 0xf8
    *(bytes<0>*)<sym> = t1135;

    // 0x140aa76bd: sub r9d, r12d
    *(bytes<0>*)<sym> = t1136;

    // 0x140aa76c0: sub r9d, esi
    *(bytes<0>*)<sym> = t1137;

    // 0x140aa76c6: shl r9d, 0xb
    *(bytes<0>*)<sym> = t1138;

    // 0x140aa76ca: or r9d, r10d
    *(bytes<0>*)<sym> = t1139;

    // 0x140aa76cd: and r15d, r8d
    *(bytes<0>*)<sym> = t1140;

    // 0x140aa76d0: and eax, r8d
    *(bytes<0>*)<sym> = t1141;

    // 0x140aa76d3: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = t1142;
    *(uint8_t*)0x7fff001fec2a = t1143;
    *(uint8_t*)0x7fff001fec29 = t1144;
    *(uint32_t*)0x7fff001fec28 = v20752;

    // 0x140aa76df: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20769;

    // 0x140aa76e5: cmp r14w, bx
    *(bytes<0>*)<sym> = t1145;

    // 0x140aa76f0: lea r10d, [rdx + rdi]
    *(bytes<0>*)<sym> = t1146;

    // 0x140aa76f6: test r10d, 0x7ff
    *(bytes<0>*)<sym> = t1147;

    // 0x140aa7701: and edi, edx
    *(bytes<0>*)<sym> = t1148;

    // 0x140aa7703: or edi, ecx
    *(bytes<0>*)<sym> = t1149;

    // 0x140aa7705: imul ecx, dword ptr [rbp - 0x238], 0xfd6
    *(bytes<0>*)<sym> = t1150;

    // 0x140aa770f: imul ebx, dword ptr [rbp - 0x230], 0x54
    *(bytes<0>*)<sym> = t1151;

    // 0x140aa7716: add ebx, ecx
    *(bytes<0>*)<sym> = t1152;

    // 0x140aa7729: and ecx, r10d
    *(bytes<0>*)<sym> = t1153;

    // 0x140aa7736: shr r10d, 0x16
    *(bytes<0>*)<sym> = t1154;

    // 0x140aa7741: shr r14d, 0xc
    *(bytes<0>*)<sym> = t1155;

    // 0x140aa774c: shr eax, 0xc
    *(bytes<0>*)<sym> = t1156;

    // 0x140aa774f: imul ecx, ecx, 0xb01
    *(bytes<0>*)<sym> = t1157;

    // 0x140aa775e: cmp dword ptr [rbp - 0x250], edx
    *(bytes<0>*)<sym> = t1158;

    // 0x140aa7768: add ecx, ebx
    *(bytes<0>*)<sym> = t1159;

    // 0x140aa776a: add eax, r14d
    *(bytes<0>*)<sym> = t1160;

    // 0x140aa776d: add eax, ecx
    *(bytes<0>*)<sym> = t1161;

    // 0x140aa776f: cmp r8d, edx
    *(bytes<0>*)<sym> = t1162;

    // 0x140aa7772: adc eax, r11d
    *(bytes<0>*)<sym> = t1163;

    // 0x140aa7775: lea edx, [r10 + rax*4]
    *(bytes<0>*)<sym> = t1164;

    // 0x140aa7779: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = t1165;
    *(uint8_t*)0x7fff001feae6 = t1166;
    *(uint8_t*)0x7fff001feae5 = t1167;
    *(uint8_t*)0x7fff001feae4 = t1168;
    *(uint8_t*)0x7fff001feae3 = t1169;
    *(uint8_t*)0x7fff001feae2 = t1170;
    *(uint8_t*)0x7fff001feae1 = t1171;
    *(uint64_t*)0x7fff001feae0 = v20980;

    // 0x140aa7780: shr r8d, 0x15
    *(bytes<0>*)<sym> = t1172;

    // 0x140aa7784: lea r8d, [r8 + rax*8]
    *(bytes<0>*)<sym> = t1173;

    // 0x140aa7788: mov dword ptr [rbp - 0x200], r8d
    *(uint8_t*)0x7fff001fec33 = t1174;
    *(uint8_t*)0x7fff001fec32 = t1175;
    *(uint8_t*)0x7fff001fec31 = t1176;
    *(uint32_t*)0x7fff001fec30 = v21001;

    // 0x140aa7796: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x140aa77a8: add edx, edi
    *(bytes<0>*)<sym> = t1177;

    // 0x140aa77b3: cmp r11w, word ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa77e5: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa77f8: and ecx, 0x1a9
    *(bytes<0>*)<sym> = t1178;

    // 0x140aa7800: cmp word ptr [rbp - 0x208], r15w
    *(bytes<0>*)<sym> = t1179;

    // 0x140aa780f: mov ebx, r12d
    *(bytes<0>*)<sym> = t1180;

    // 0x140aa7819: and r8d, r12d
    *(bytes<0>*)<sym> = t1181;

    // 0x140aa781c: or r8d, edi
    *(bytes<0>*)<sym> = t1182;

    // 0x140aa781f: cmp r15w, r11w
    *(bytes<0>*)<sym> = t1183;

    // 0x140aa7835: lea ecx, [r8 + rcx*2]
    *(bytes<0>*)<sym> = t1184;

    // 0x140aa783d: sub edx, ecx
    *(bytes<0>*)<sym> = t1185;

    // 0x140aa783f: shl edx, 0x16
    *(bytes<0>*)<sym> = t1186;

    // 0x140aa7847: and r9d, ecx
    *(bytes<0>*)<sym> = t1187;

    // 0x140aa784a: lea eax, [rdx + r9]
    *(bytes<0>*)<sym> = t1188;

    // 0x140aa784e: add eax, 0x6a400000
    *(bytes<0>*)<sym> = t1189;

    // 0x140aa785a: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001fed0b = t1190;
    *(uint8_t*)0x7fff001fed0a = t1191;
    *(uint8_t*)0x7fff001fed09 = t1192;
    *(uint32_t*)0x7fff001fed08 = v21266;

    // 0x140aa786e: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x2;
    *(uint64_t*)0x7fff001fec28 = v21290;

    // 0x140aa78b5: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa78d1: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7971: mov qword ptr [rdx + rsi], rcx
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0xe3;
    *(uint8_t*)0x7fff001fed0d = 0x1;
    *(uint8_t*)0x7fff001fed0c = 0xf6;
    *(uint8_t*)0x7fff001fed0b = 0x30;
    *(uint8_t*)0x7fff001fed0a = 0xd7;
    *(uint8_t*)0x7fff001fed09 = 0x27;
    *(uint64_t*)0x7fff001fed08 = v21558;

    // 0x140aa79b6: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v21657;

    // 0x140aa7a14: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0x5a;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v21768;

    // 0x140aa7a3b: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v21643;

    // 0x140aa7aa5: mov qword ptr [rbp - 0x348], rbx
    *(uint8_t*)0x7fff001feaef = 0xf1;
    *(uint8_t*)0x7fff001feaee = 0xef;
    *(uint8_t*)0x7fff001feaed = 0x35;
    *(uint8_t*)0x7fff001feaec = 0x18;
    *(uint8_t*)0x7fff001feaeb = 0x18;
    *(uint8_t*)0x7fff001feaea = 0x74;
    *(uint8_t*)0x7fff001feae9 = 0x97;
    *(uint64_t*)0x7fff001feae8 = v21932;

    // 0x140aa7b37: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0xb8;
    *(uint8_t*)0x7fff001fec3e = 0x7b;
    *(uint8_t*)0x7fff001fec3d = 0xba;
    *(uint8_t*)0x7fff001fec3c = 0xda;
    *(uint8_t*)0x7fff001fec3b = 0xe8;
    *(uint8_t*)0x7fff001fec3a = 0x6a;
    *(uint8_t*)0x7fff001fec39 = 0x35;
    *(uint64_t*)0x7fff001fec38 = v21958;

    // 0x140aa7b55: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x575d46c9ab9c8185;

    // 0x140aa7b5b: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v22171;

    // 0x140aa7b7a: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v22204;

    // 0x140aa7b93: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22233;

    // 0x140aa7ba4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22262;

    // 0x140aa7c14: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7c53: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7c90: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7cc0: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140aa7ccd: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7dee: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x1f;
    *(uint8_t*)0x7fff001fed5e = 0xe3;
    *(uint8_t*)0x7fff001fed5d = 0x1;
    *(uint8_t*)0x7fff001fed5c = 0xf6;
    *(uint8_t*)0x7fff001fed5b = 0x30;
    *(uint8_t*)0x7fff001fed5a = 0xd7;
    *(uint8_t*)0x7fff001fed59 = 0x27;
    *(uint64_t*)0x7fff001fed58 = v22960;

    // 0x140aa7e03: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x1f;
    *(uint8_t*)0x7fff001febe6 = 0xe3;
    *(uint8_t*)0x7fff001febe5 = 0x1;
    *(uint8_t*)0x7fff001febe4 = 0xf6;
    *(uint8_t*)0x7fff001febe3 = 0x30;
    *(uint8_t*)0x7fff001febe2 = 0xd7;
    *(uint8_t*)0x7fff001febe1 = 0x27;
    *(uint64_t*)0x7fff001febe0 = v22975;

    // 0x140aa7e18: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v22586;

    // 0x140aa7e29: cmp r8b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140aa7e2f: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140aa7e55: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t1193;
    *(uint8_t*)0x7fff001fec0e = t1194;
    *(uint8_t*)0x7fff001fec0d = t1195;
    *(uint8_t*)0x7fff001fec0c = t1196;
    *(uint8_t*)0x7fff001fec0b = t1197;
    *(uint8_t*)0x7fff001fec0a = t1198;
    *(uint8_t*)0x7fff001fec09 = t1199;
    *(uint64_t*)0x7fff001fec08 = v23105;

    // 0x140aa7e6a: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v23127;

    // 0x140aa7e93: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t1200;
    *(uint8_t*)0x7fff001fec26 = t1201;
    *(uint8_t*)0x7fff001fec25 = t1202;
    *(uint8_t*)0x7fff001fec24 = t1203;
    *(uint8_t*)0x7fff001fec23 = t1204;
    *(uint8_t*)0x7fff001fec22 = t1205;
    *(uint8_t*)0x7fff001fec21 = t1206;
    *(uint64_t*)0x7fff001fec20 = v23154;

    // 0x140aa7e9a: mov ecx, r8d
    *(bytes<0>*)<sym> = t1207;

    // 0x140aa7e9d: and ecx, 0xffffff00
    *(bytes<0>*)<sym> = t1208;

    // 0x140aa7ea3: or ecx, eax
    *(bytes<0>*)<sym> = t1209;

    // 0x140aa7ea5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t1210;
    *(uint8_t*)0x7fff001fed3e = t1211;
    *(uint8_t*)0x7fff001fed3d = t1212;
    *(uint8_t*)0x7fff001fed3c = t1213;
    *(uint8_t*)0x7fff001fed3b = t1214;
    *(uint8_t*)0x7fff001fed3a = t1215;
    *(uint8_t*)0x7fff001fed39 = t1216;
    *(uint64_t*)0x7fff001fed38 = v23187;

    // 0x140aa7eb3: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v23207;

    // 0x140aa7edc: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t1217;
    *(uint8_t*)0x7fff001febde = t1218;
    *(uint8_t*)0x7fff001febdd = t1219;
    *(uint8_t*)0x7fff001febdc = t1220;
    *(uint8_t*)0x7fff001febdb = t1221;
    *(uint8_t*)0x7fff001febda = t1222;
    *(uint8_t*)0x7fff001febd9 = t1223;
    *(uint64_t*)0x7fff001febd8 = v23234;

    // 0x140aa7f42: mov qword ptr [rbp - 0x340], r11
    *(uint8_t*)0x7fff001feaf7 = 0xef;
    *(uint8_t*)0x7fff001feaf6 = 0x72;
    *(uint8_t*)0x7fff001feaf5 = 0x59;
    *(uint8_t*)0x7fff001feaf4 = 0xa1;
    *(uint8_t*)0x7fff001feaf3 = 0x4e;
    *(uint8_t*)0x7fff001feaf2 = 0x2e;
    *(uint8_t*)0x7fff001feaf1 = 0x9c;
    *(uint64_t*)0x7fff001feaf0 = v23312;

    // 0x140aa7f73: mov qword ptr [rbp - 0x330], r11
    *(uint8_t*)0x7fff001feb07 = 0xff;
    *(uint8_t*)0x7fff001feb06 = 0xb6;
    *(uint8_t*)0x7fff001feb05 = 0x94;
    *(uint8_t*)0x7fff001feb04 = 0x58;
    *(uint8_t*)0x7fff001feb03 = 0xc7;
    *(uint8_t*)0x7fff001feb02 = 0x82;
    *(uint8_t*)0x7fff001feb01 = 0x5c;
    *(uint64_t*)0x7fff001feb00 = v23372;

    // 0x140aa7fa1: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x34;
    *(uint8_t*)0x7fff001feb16 = 0xe8;
    *(uint8_t*)0x7fff001feb15 = 0x48;
    *(uint8_t*)0x7fff001feb14 = 0x40;
    *(uint8_t*)0x7fff001feb13 = 0x9a;
    *(uint8_t*)0x7fff001feb12 = 0x3b;
    *(uint8_t*)0x7fff001feb11 = 0xf8;
    *(uint64_t*)0x7fff001feb10 = v23430;

    // 0x140aa7fab: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t1224;
    *(uint8_t*)0x7fff001fecbe = t1225;
    *(uint8_t*)0x7fff001fecbd = t1226;
    *(uint8_t*)0x7fff001fecbc = t1227;
    *(uint8_t*)0x7fff001fecbb = t1228;
    *(uint8_t*)0x7fff001fecba = t1229;
    *(uint8_t*)0x7fff001fecb9 = t1230;
    *(uint64_t*)0x7fff001fecb8 = v23449;

    // 0x140aa7fb5: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t1231;
    *(uint8_t*)0x7fff001fec1e = t1232;
    *(uint8_t*)0x7fff001fec1d = t1233;
    *(uint8_t*)0x7fff001fec1c = t1234;
    *(uint8_t*)0x7fff001fec1b = t1235;
    *(uint8_t*)0x7fff001fec1a = t1236;
    *(uint8_t*)0x7fff001fec19 = t1237;
    *(uint64_t*)0x7fff001fec18 = v23468;

    // 0x140aa7fc3: mov eax, edx
    *(bytes<0>*)<sym> = t1238;

    // 0x140aa7fca: and eax, esi
    *(bytes<0>*)<sym> = t1239;

    // 0x140aa7fcc: lea ecx, [rdx + 0xc]
    *(bytes<0>*)<sym> = t1240;

    // 0x140aa7fcf: and ecx, esi
    *(bytes<0>*)<sym> = t1241;

    // 0x140aa7fdb: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = t1242;
    *(uint8_t*)0x7fff001feafe = t1243;
    *(uint8_t*)0x7fff001feafd = t1244;
    *(uint8_t*)0x7fff001feafc = t1245;
    *(uint8_t*)0x7fff001feafb = t1246;
    *(uint8_t*)0x7fff001feafa = t1247;
    *(uint8_t*)0x7fff001feaf9 = t1248;
    *(uint64_t*)0x7fff001feaf8 = v23517;

    // 0x140aa7fe2: mov edx, r8d
    *(bytes<0>*)<sym> = t1249;

    // 0x140aa7fe5: and edx, esi
    *(bytes<0>*)<sym> = t1250;

    // 0x140aa7fe7: cmp ecx, eax
    *(bytes<0>*)<sym> = t1251;

    // 0x140aa7fe9: adc r8d, 0
    *(bytes<0>*)<sym> = t1252;

    // 0x140aa7ff7: and eax, esi
    *(bytes<0>*)<sym> = t1253;

    // 0x140aa7ffd: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001feb0f = t1254;
    *(uint8_t*)0x7fff001feb0e = t1255;
    *(uint8_t*)0x7fff001feb0d = t1256;
    *(uint8_t*)0x7fff001feb0c = t1257;
    *(uint8_t*)0x7fff001feb0b = t1258;
    *(uint8_t*)0x7fff001feb0a = t1259;
    *(uint8_t*)0x7fff001feb09 = t1260;
    *(uint64_t*)0x7fff001feb08 = v23587;

    // 0x140aa8004: cmp eax, edx
    *(bytes<0>*)<sym> = t1261;

    // 0x140aa8006: mov eax, edi
    *(bytes<0>*)<sym> = t1262;

    // 0x140aa800c: movzx eax, ax
    *(bytes<0>*)<sym> = t1263;
    *(bytes<0>*)<sym> = t1264;

    // 0x140aa8023: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = t1265;
    *(uint8_t*)0x7fff001feb26 = t1266;
    *(uint8_t*)0x7fff001feb25 = t1267;
    *(uint8_t*)0x7fff001feb24 = t1268;
    *(uint8_t*)0x7fff001feb23 = t1269;
    *(uint8_t*)0x7fff001feb22 = t1270;
    *(uint8_t*)0x7fff001feb21 = t1271;
    *(uint64_t*)0x7fff001feb20 = v23644;

    // 0x140aa803c: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t1272;
    *(uint8_t*)0x7fff001feb2e = t1273;
    *(uint8_t*)0x7fff001feb2d = t1274;
    *(uint8_t*)0x7fff001feb2c = t1275;
    *(uint8_t*)0x7fff001feb2b = t1276;
    *(uint8_t*)0x7fff001feb2a = t1277;
    *(uint8_t*)0x7fff001feb29 = t1278;
    *(uint64_t*)0x7fff001feb28 = v23672;

    // 0x140aa8055: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t1279;
    *(uint8_t*)0x7fff001feb1e = t1280;
    *(uint8_t*)0x7fff001feb1d = t1281;
    *(uint8_t*)0x7fff001feb1c = t1282;
    *(uint8_t*)0x7fff001feb1b = t1283;
    *(uint8_t*)0x7fff001feb1a = t1284;
    *(uint8_t*)0x7fff001feb19 = t1285;
    *(uint64_t*)0x7fff001feb18 = v23705;

    // 0x140aa80bc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v23848;

    // 0x140aa812f: and ebx, edi
    *(bytes<0>*)<sym> = t1286;

    // 0x140aa8131: add ebx, ebx
    *(bytes<0>*)<sym> = t1287;

    // 0x140aa8136: add eax, edi
    *(bytes<0>*)<sym> = t1288;

    // 0x140aa813a: sub eax, ebx
    *(bytes<0>*)<sym> = t1289;

    // 0x140aa8144: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v24087;

    // 0x140aa814f: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140aa8155: mov qword ptr [rbp - 0x1e8], r14
    *(uint64_t*)0x7fff001fec48 = v24122;

    // 0x140aa8169: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v24163;

    // 0x140aa8177: mov dword ptr [rbp - 0x38], r14d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140aa817e: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v24197;

    // 0x140aa8185: and r15d, ebx
    *(bytes<0>*)<sym> = t1091;

    // 0x140aa8188: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = t1290;
    *(uint8_t*)0x7fff001fed9a = t1291;
    *(uint8_t*)0x7fff001fed99 = t1292;
    *(uint32_t*)0x7fff001fed98 = v24215;

    // 0x140aa818f: and r13d, ebx
    *(bytes<0>*)<sym> = t1091;

    // 0x140aa8192: mov dword ptr [rbp - 0x12c], r13d
    *(uint8_t*)0x7fff001fed07 = t1293;
    *(uint8_t*)0x7fff001fed06 = t1294;
    *(uint8_t*)0x7fff001fed05 = t1295;
    *(uint8_t*)0x7fff001fed04 = t1296;
    *(uint32_t*)0x7fff001fed04 = v24230;

    // 0x140aa8199: and r8d, ebx
    *(bytes<0>*)<sym> = t1091;

    // 0x140aa819c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t1297;
    *(uint8_t*)0x7fff001fed36 = t1298;
    *(uint8_t*)0x7fff001fed35 = t1299;
    *(uint8_t*)0x7fff001fed34 = t1300;
    *(uint8_t*)0x7fff001fed33 = t1301;
    *(uint8_t*)0x7fff001fed32 = t1302;
    *(uint8_t*)0x7fff001fed31 = t1303;
    *(uint64_t*)0x7fff001fed30 = v24246;

    // 0x140aa81a3: and r10d, ebx
    *(bytes<0>*)<sym> = t1091;

    // 0x140aa81a6: mov dword ptr [rbp - 0x27c], r10d
    *(uint8_t*)0x7fff001febb7 = t1304;
    *(uint8_t*)0x7fff001febb6 = t1305;
    *(uint8_t*)0x7fff001febb5 = t1306;
    *(uint8_t*)0x7fff001febb4 = t1307;
    *(uint32_t*)0x7fff001febb4 = v24264;

    // 0x140aa81ad: and edi, ebx
    *(bytes<0>*)<sym> = t1308;

    // 0x140aa81af: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = t1309;
    *(uint8_t*)0x7fff001fecea = t1310;
    *(uint8_t*)0x7fff001fece9 = t1311;
    *(uint32_t*)0x7fff001fece8 = v24279;

    // 0x140aa81b5: and eax, ebx
    *(bytes<0>*)<sym> = t1312;

    // 0x140aa81b7: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = t1313;
    *(uint8_t*)0x7fff001febaa = t1314;
    *(uint8_t*)0x7fff001feba9 = t1315;
    *(uint8_t*)0x7fff001feba8 = t1316;
    *(uint32_t*)0x7fff001feba8 = v24294;

    // 0x140aa81e4: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v24349;

    // 0x140aa81ef: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t1317;
    *(uint8_t*)0x7fff001fee0e = t1318;
    *(uint8_t*)0x7fff001fee0d = t1319;
    *(uint8_t*)0x7fff001fee0c = t1320;
    *(uint8_t*)0x7fff001fee0b = t1109;
    *(uint8_t*)0x7fff001fee0a = t1110;
    *(uint8_t*)0x7fff001fee09 = t1111;
    *(uint64_t*)0x7fff001fee08 = v24370;

    // 0x140aa81f8: cmp word ptr [rbp - 0xc0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8207: cmp word ptr [rbp - 0x140], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8211: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140aa821d: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8233: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa823a: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140aa823f: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8248: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v24505;

    // 0x140aa8272: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v24561;

    // 0x140aa828b: mov dword ptr [rbp - 0x284], eax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x140aa8293: mov dword ptr [rbp - 0x28c], esi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x140aa829e: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v24622;

    // 0x140aa82a7: cmp word ptr [rbp - 0x44], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa82af: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x140aa82bb: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa82c2: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v24681;

    // 0x140aa82cd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v24696;

    // 0x140aa82e5: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140aa82fa: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v24457;

    // 0x140aa8308: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v24582;

    // 0x140aa831e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v24833;

    // 0x140aa832a: mov dword ptr [rbp - 0x280], r9d
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x140aa8333: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140aa833b: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v24882;

    // 0x140aa834a: cmp word ptr [rbp - 0x134], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8354: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140aa8363: cmp r13w, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa836b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v24943;

    // 0x140aa83a9: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v24453;
```
