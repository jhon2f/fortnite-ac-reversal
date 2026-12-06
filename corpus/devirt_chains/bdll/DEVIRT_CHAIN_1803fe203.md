# Devirtualized pseudocode — chain bdll_1803fe203

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe203` |
| seed | `0x21b8ea250012cfad` |
| insns_emulated | `4000` |
| expected_insns | `1196` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7c9c3b9220539858` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2263 |
| raw mem_writes | 4965 |
| stmts after lifting | 4302 |
| constant-only writes before fold | 2556 |
| constant-only writes after fold  | 2556 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 1847 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.03 |

## Final register state (meta.final_regs)

```
   rax = 0x7c9c3b9220538c9a
   rcx = 0x0
   rdx = 0x1803049d8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7c9c3b922053985a
```

## CSE common sub-expressions

```
    t1 = (v2796 + v2247)
    t2 = (v2875 - v2867)
    t3 = (v2885 + v2877)
    t4 = (v3872 * v3349)
    t5 = (v3891 + v3901)
    t6 = (v3905 >> 0x3f)
    t7 = (v3920 >> 0x3f)
    t8 = (v3931 ^ v3929)
    t9 = (v3933 * v3929)
   t10 = (v3944 >> 0x3c)
   t11 = (v3953 >> 0x20)
   t12 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
   t13 = zext<?>(v3969)
   t14 = concat(extract<63:8>(v3970), (extract<7:0>(v3922) & extract<7:0>(v3913)))
   t15 = concat(extract<63:8>(v3970), ((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)))
   t16 = (v3962 ^ v3940)
   t17 = (v3986 * v3929)
   t18 = (v3999 ^ v3997)
   t19 = (v4001 * v3997)
   t20 = (v4012 >> 0x3c)
   t21 = (v4021 >> 0x20)
   t22 = (v4023 >> (zext<64>(extract<7:0>(v4014)) & 0x3f))
   t23 = (v4030 ^ v4008)
   t24 = (v4037 * v3997)
   t25 = (v4044 ^ v3993)
   t26 = (v4057 ^ v4055)
   t27 = (v4070 * v4055)
   t28 = (v4081 >> 0x3c)
   t29 = (v4090 >> 0x20)
   t30 = (v4092 >> (zext<64>(extract<7:0>(v4083)) & 0x3f))
   t31 = (v4106 ^ v4048)
   t32 = (v4099 ^ v4077)
   t33 = (v4115 * v4055)
   t34 = (v4122 ^ v3993)
   t35 = (v4133 ^ v4126)
   t36 = (v4135 | v4108)
   t37 = (v3899 ^ v4149)
   t38 = (v4151 * v4149)
   t39 = (v4162 >> 0x3c)
   t40 = (v4171 >> 0x20)
   t41 = (v4173 >> (zext<64>(extract<7:0>(v4164)) & 0x3f))
   t42 = (v4180 ^ v4158)
   t43 = (v4187 * v4149)
   t44 = (v4194 ^ v3993)
   t45 = (v4205 ^ v4198)
   t46 = concat(extract<63:8>(v3970), (((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)) ^ 0x1))
   t47 = (v4207 | v4142)
   t48 = concat(extract<63:8>(v4268), ((v4273 == 0) ? 0x1 : 0x0))
   t49 = concat(extract<63:8>(v4268), (((v4273 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)) ^ 0x1)))
   t50 = concat(extract<63:8>(v3922), (extract<7:0>(v3922) & (((v4273 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)) ^ 0x1))))
   t51 = concat(extract<63:8>(v3922), ((extract<7:0>(v3922) & (((v4273 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)) ^ 0x1))) ^ (((v4273 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)) ^ 0x1))))
   t52 = zext<?>(v4299)
   t53 = (v4313 * v4300)
   t54 = (v4319 + v4315)
   t55 = (v4327 - v4257)
   t56 = (v4343 + v4335)
   t57 = (v5641 + v5641)
   t58 = (v4804 - v5643)
   t59 = -(v5643)
   t60 = (v5645 >> 0x3f)
   t61 = (v5668 * v5641)
   t62 = (v5633 + v5670)
   t63 = (v5704 >> 0x3f)
   t64 = (v5715 ^ v5713)
   t65 = (v5717 * v5713)
   t66 = (v5728 >> 0x3c)
   t67 = (v5737 >> 0x20)
   t68 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
   t69 = zext<?>(v5753)
   t70 = concat(extract<63:8>(v5754), (extract<7:0>(v5661) & extract<7:0>(v5706)))
   t71 = concat(extract<63:8>(v5754), ((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)))
   t72 = (v5746 ^ v5724)
   t73 = (v5770 * v5713)
   t74 = (v5783 ^ v5781)
   t75 = (v5785 * v5781)
   t76 = (v5796 >> 0x3c)
   t77 = (v5805 >> 0x20)
   t78 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
   t79 = (v5814 ^ v5792)
   t80 = (v5821 * v5781)
   t81 = (v5777 ^ v5828)
   t82 = (v5841 ^ v5839)
   t83 = (v5843 * v5839)
   t84 = (v5854 >> 0x3c)
   t85 = (v5863 >> 0x20)
   t86 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
   t87 = (v5879 ^ v5832)
   t88 = (v5872 ^ v5850)
   t89 = (v5888 * v5839)
   t90 = (v5895 ^ v5828)
   t91 = (v5653 ^ v5906)
   t92 = (v5908 * v5906)
   t93 = (v5919 >> 0x3c)
   t94 = (v5928 >> 0x20)
   t95 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
   t96 = (v5944 ^ v5899)
   t97 = (v5946 | v5881)
   t98 = (v5937 ^ v5915)
   t99 = (v5960 * v5906)
  t100 = (v5967 ^ v5828)
  t101 = (v5978 ^ v5971)
  t102 = concat(extract<63:8>(v5754), (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))
  t103 = (v5980 | v5953)
  t104 = concat(extract<63:8>(v5953), ((v6009 == 0) ? 0x1 : 0x0))
  t105 = concat(extract<63:8>(v5953), (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1)))
  t106 = concat(extract<63:8>(v6030), (extract<7:0>(v6030) & (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))))
  t107 = concat(extract<63:8>(v6030), ((extract<7:0>(v6030) & (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))) ^ (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))))
  t108 = zext<?>(v6046)
  t109 = concat(extract<63:8>(v6047), (((extract<7:0>(v6030) & (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))) ^ (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))) | v4310))
  t110 = zext<?>(v6057)
  t111 = (v6015 * v6058)
  t112 = (v6181 ^ v6177)
  t113 = (v6183 * v6177)
  t114 = (v6194 >> 0x3c)
  t115 = (v6203 >> 0x20)
  t116 = (v6205 >> (zext<64>(extract<7:0>(v6196)) & 0x3f))
  t117 = (v6212 ^ v6190)
  t118 = (v6228 ^ v6226)
  t119 = (v6230 * v6226)
  t120 = (v6241 >> 0x3c)
  t121 = (v6250 >> 0x20)
  t122 = (v6252 >> (zext<64>(extract<7:0>(v6243)) & 0x3f))
  t123 = (v6219 * v6177)
  t124 = (v6259 ^ v6237)
  t125 = (v6270 * v6226)
  t126 = (v6266 ^ v6277)
  t127 = (v6290 ^ v6288)
  t128 = (v6292 * v6288)
  t129 = (v6303 >> 0x3c)
  t130 = (v6312 >> 0x20)
  t131 = (v6314 >> (zext<64>(extract<7:0>(v6305)) & 0x3f))
  t132 = (v6328 ^ v6281)
  t133 = (v6321 ^ v6299)
  t134 = (v6337 * v6288)
  t135 = (v6344 ^ v6277)
  t136 = (v6355 ^ v6348)
  t137 = (v6357 | v6330)
  t138 = (v6373 ^ v6371)
  t139 = (v6375 * v6371)
  t140 = (v6386 >> 0x3c)
  t141 = (v6395 >> 0x20)
  t142 = (v6397 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
  t143 = (v6404 ^ v6382)
  t144 = (v6411 * v6371)
  t145 = (v6418 ^ v6277)
  t146 = (v6429 ^ v6422)
  t147 = (v6104 - v5335)
  t148 = (v6431 | v6364)
  t149 = concat(0x0, ((v6500 == 1) ? 0x1 : 0x0))
  t150 = (v6179 ^ v6506)
  t151 = (v6508 * v6506)
  t152 = (v6519 >> 0x3c)
  t153 = (v6528 >> 0x20)
  t154 = (v6530 >> (zext<64>(extract<7:0>(v6521)) & 0x3f))
  t155 = (v6537 ^ v6515)
  t156 = (v6546 * v6506)
  t157 = (v6553 ^ v6277)
  t158 = (v6557 - v6169)
  t159 = (v6580 + v6572)
  t160 = concat(extract<63:8>(v6030), 0x0)
  t161 = concat(extract<63:8>(v6615), 0x0)
  t162 = concat(extract<63:8>(v6515), 0x1)
  t163 = -(v7345)
  t164 = (v7774 - v7766)
  t165 = (v7877 ^ v3899)
  t166 = (v7886 - v7879)
  t167 = (v7875 ^ v7867)
  t168 = (v7904 - v7879)
  t169 = (v7879 + v7900)
  t170 = (v7911 - v7900)
  t171 = (v7888 - v7900)
  t172 = (v8090 + v5670)
  t173 = (v8150 + v8142)
  t174 = (v8142 + v8097)
  t175 = (v8142 + v5685)
  t176 = (v8160 - v8174)
  t177 = (v8178 + v8186)
  t178 = (v8172 - v8174)
  t179 = (v8162 - v8174)
  t180 = (v8226 + v8174)
  t181 = -(v8382)
  t182 = (v8370 - v8465)
  t183 = (v8532 - v8097)
  t184 = (v8542 + v8534)
  t185 = (v8097 + v8586)
  t186 = (v8588 + v8582)
  t187 = (v9229 + v2053)
  t188 = (v12040 ^ v12036)
  t189 = (v12042 * v12036)
  t190 = (v12053 >> 0x3c)
  t191 = (v12062 >> 0x20)
  t192 = (v12064 >> (zext<64>(extract<7:0>(v12055)) & 0x3f))
  t193 = (v12071 ^ v12049)
  t194 = (v12096 * v12036)
  t195 = (v12109 ^ v12107)
  t196 = (v12111 * v12107)
  t197 = (v12122 >> 0x3c)
  t198 = (v12131 >> 0x20)
  t199 = (v12133 >> (zext<64>(extract<7:0>(v12124)) & 0x3f))
  t200 = (v12140 ^ v12118)
  t201 = (v12147 * v12107)
  t202 = (v12103 ^ v12154)
  t203 = (v12167 ^ v12165)
  t204 = (v12169 * v12165)
  t205 = (v12180 >> 0x3c)
  t206 = (v12189 >> 0x20)
  t207 = (v12191 >> (zext<64>(extract<7:0>(v12182)) & 0x3f))
  t208 = (v12205 ^ v12158)
  t209 = (v12198 ^ v12176)
  t210 = (v12227 * v12165)
  t211 = (v12234 ^ v12154)
  t212 = (v12245 ^ v12238)
  t213 = (v12311 | v12254)
  t214 = concat(0x0, ((v12318 == 1) ? 0x1 : 0x0))
  t215 = (v12324 ^ v12322)
  t216 = (v12326 * v12322)
  t217 = (v12337 >> 0x3c)
  t218 = (v12346 >> 0x20)
  t219 = (v12348 >> (zext<64>(extract<7:0>(v12339)) & 0x3f))
  t220 = (v12355 ^ v12333)
  t221 = (v12362 * v12322)
  t222 = concat(0x0, (((v12318 == 1) ? 0x1 : 0x0) & 0x1))
  t223 = (v12369 ^ v12154)
  t224 = (v12387 ^ v12380)
  t225 = concat(0x0, ((v12394 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v12412)
  t227 = zext<?>(v12415)
  t228 = (v12438 ^ v12436)
  t229 = (v12440 * v12436)
  t230 = (v12451 >> 0x3c)
  t231 = (v12460 >> 0x20)
  t232 = (v12462 >> (zext<64>(extract<7:0>(v12453)) & 0x3f))
  t233 = (v12469 ^ v12447)
  t234 = (v12476 * v12436)
  t235 = (v12483 ^ v12154)
  t236 = (v12513 - v12505)
  t237 = (v12523 + v12515)
  t238 = (v12525 * v12423)
  t239 = (v12533 + v12505)
  t240 = (v12295 - v12537)
  t241 = (v12577 - v12537)
  t242 = (v12579 - v12573)
  t243 = (v12692 - v12537)
  t244 = (v12694 - v12573)
  t245 = (v12758 + v12710)
  t246 = (v13126 - v12537)
  t247 = (v13128 - v12573)
  t248 = (v13160 + v13152)
  t249 = (v12537 + v9014)
  t250 = (v13170 + v12573)
  t251 = (v13202 + v13194)
  t252 = (v13304 * v13297)
  t253 = (v13314 - v13308)
  t254 = (v13341 - v13308)
  t255 = (v13351 + v13361)
  t256 = (v13343 - v13361)
  t257 = (v13437 - v13446)
  t258 = (v13456 + v13448)
  t259 = (v13466 | v12207)
  t260 = (v13468 | v12247)
  t261 = concat(0x7fff001fed, ((v13480 == 0) ? 0x1 : 0x0))
  t262 = zext<?>(v13626)
  t263 = zext<?>(v13631)
  t264 = (v13632 | v13359)
  t265 = (v13458 * v13639)
  t266 = (v13661 + v13657)
  t267 = (v13671 - v13663)
  t268 = -(v13695)
  t269 = (v13736 * v13738)
  t270 = (v13754 * v13752)
  t271 = (v13756 + v13740)
  t272 = (v13748 * v13734)
  t273 = (v13781 * v13738)
  t274 = (v13787 + v13783)
  t275 = (v13803 + v13795)
  t276 = (v13813 * v13752)
  t277 = (v13805 + v13768)
  t278 = (v13815 + v13768)
  t279 = (v13760 + v13837)
  t280 = (v13827 - v13837)
  t281 = (v13819 - v13837)
  t282 = (v13865 * v13867)
  t283 = (v13841 + v13869)
  t284 = (v13857 - v13869)
  t285 = (v13849 - v13869)
  t286 = (v13873 + v13899)
  t287 = (v13889 - v13899)
  t288 = (v13951 - v13944)
  t289 = (v13961 + v13953)
  t290 = (v14043 | v13897)
  t291 = (v14059 * v13314)
  t292 = (v14124 | v13867)
  t293 = (v14126 | v13744)
  t294 = (v14133 | v13897)
  t295 = (v14154 * v14147)
  t296 = (v14160 + v14156)
  t297 = (v14162 * v9354)
  t298 = (v14191 + v9244)
  t299 = (v14223 + v14217)
  t300 = (v14970 * v13639)
  t301 = (v14991 - v14978)
  t302 = (v15007 + v14999)
  t303 = -(v15023)
  t304 = (v15216 - v15212)
  t305 = (v15226 + v15218)
  t306 = (v15228 * v15236)
  t307 = (v15238 + v15212)
  t308 = (v15250 - v15242)
  t309 = (v15264 - v15242)
  t310 = (v15284 + v15282)
  t311 = (v15300 - v15242)
  t312 = (v15328 + v15326)
  t313 = (v15242 + v15190)
  t314 = (v15362 + v15354)
  t315 = (v15468 * v15236)
  t316 = (v15458 - v15470)
  t317 = (v15450 + v15474)
  t318 = (v15474 - v15490)
  t319 = (v15502 + v15494)
  t320 = (v15466 + v15516)
  t321 = (v15544 + v15536)
  t322 = (v15566 + v15470)
  t323 = (v15574 + v15490)
  t324 = (v15606 + v14800)
  t325 = (v15622 + v15614)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2247)
  t383 = extract<55:48>(v2247)
  t384 = extract<47:40>(v2247)
  t385 = extract<39:32>(v2247)
  t386 = extract<31:24>(v2247)
  t387 = extract<23:16>(v2247)
  t388 = extract<15:8>(v2247)
  t389 = extract<63:56>(v2058)
  t390 = extract<55:48>(v2058)
  t391 = extract<47:40>(v2058)
  t392 = extract<39:32>(v2058)
  t393 = extract<31:24>(v2058)
  t394 = extract<23:16>(v2058)
  t395 = extract<15:8>(v2058)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v3185)
  t411 = extract<55:48>(v3185)
  t412 = extract<47:40>(v3185)
  t413 = extract<39:32>(v3185)
  t414 = extract<31:24>(v3185)
  t415 = extract<23:16>(v3185)
  t416 = extract<15:8>(v3185)
  t417 = extract<63:56>(v3237)
  t418 = extract<55:48>(v3237)
  t419 = extract<47:40>(v3237)
  t420 = extract<39:32>(v3237)
  t421 = extract<31:24>(v3237)
  t422 = extract<23:16>(v3237)
  t423 = extract<15:8>(v3237)
  t424 = extract<63:56>(v3250)
  t425 = extract<55:48>(v3250)
  t426 = extract<47:40>(v3250)
  t427 = extract<39:32>(v3250)
  t428 = extract<31:24>(v3250)
  t429 = extract<23:16>(v3250)
  t430 = extract<15:8>(v3250)
  t431 = extract<63:56>(v3310)
  t432 = extract<55:48>(v3310)
  t433 = extract<47:40>(v3310)
  t434 = extract<39:32>(v3310)
  t435 = extract<31:24>(v3310)
  t436 = extract<23:16>(v3310)
  t437 = extract<15:8>(v3310)
  t438 = extract<63:56>(v3336)
  t439 = extract<55:48>(v3336)
  t440 = extract<47:40>(v3336)
  t441 = extract<39:32>(v3336)
  t442 = extract<31:24>(v3336)
  t443 = extract<23:16>(v3336)
  t444 = extract<15:8>(v3336)
  t445 = extract<63:56>(v3351)
  t446 = extract<55:48>(v3351)
  t447 = extract<47:40>(v3351)
  t448 = extract<39:32>(v3351)
  t449 = extract<31:24>(v3351)
  t450 = extract<23:16>(v3351)
  t451 = extract<15:8>(v3351)
  t452 = extract<31:0>(v3922)
  t453 = extract<63:56>(v3899)
  t454 = extract<55:48>(v3899)
  t455 = extract<47:40>(v3899)
  t456 = extract<39:32>(v3899)
  t457 = extract<31:24>(v3899)
  t458 = extract<23:16>(v3899)
  t459 = extract<15:8>(v3899)
  t460 = ((extract<7:0>(v3922) & (((v4273 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)) ^ 0x1))) ^ (((v4273 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3922) & extract<7:0>(v3913)) ^ extract<7:0>(v3913)) ^ 0x1)))
  t461 = zext<?>(v4298)
  t462 = extract<63:56>(v4300)
  t463 = extract<55:48>(v4300)
  t464 = extract<47:40>(v4300)
  t465 = extract<39:32>(v4300)
  t466 = extract<31:24>(v4299)
  t467 = extract<23:16>(v4299)
  t468 = extract<15:8>(v4299)
  t469 = extract<63:56>(v5670)
  t470 = extract<55:48>(v5670)
  t471 = extract<47:40>(v5670)
  t472 = extract<39:32>(v5670)
  t473 = extract<31:24>(v5670)
  t474 = extract<23:16>(v5670)
  t475 = extract<15:8>(v5670)
  t476 = extract<63:56>(v5685)
  t477 = extract<55:48>(v5685)
  t478 = extract<47:40>(v5685)
  t479 = extract<39:32>(v5685)
  t480 = extract<31:24>(v5685)
  t481 = extract<23:16>(v5685)
  t482 = extract<15:8>(v5685)
  t483 = extract<31:0>(v5661)
  t484 = extract<31:0>(v6039)
  t485 = (((extract<7:0>(v6030) & (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))) ^ (((v6009 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v5661) & extract<7:0>(v5706)) ^ extract<7:0>(v5661)) ^ 0x1))) | v4310)
  t486 = zext<?>(v6056)
  t487 = extract<63:56>(v6987)
  t488 = extract<55:48>(v6987)
  t489 = extract<47:40>(v6987)
  t490 = extract<39:32>(v6987)
  t491 = extract<31:24>(v6987)
  t492 = extract<23:16>(v6987)
  t493 = extract<15:8>(v6987)
  t494 = extract<63:56>(v7006)
  t495 = extract<55:48>(v7006)
  t496 = extract<47:40>(v7006)
  t497 = extract<39:32>(v7006)
  t498 = extract<31:24>(v7006)
  t499 = extract<23:16>(v7006)
  t500 = extract<15:8>(v7006)
  t501 = extract<63:56>(v7345)
  t502 = extract<55:48>(v7345)
  t503 = extract<47:40>(v7345)
  t504 = extract<39:32>(v7345)
  t505 = extract<31:24>(v7345)
  t506 = extract<23:16>(v7345)
  t507 = extract<15:8>(v7345)
  t508 = extract<63:56>(v7820)
  t509 = extract<55:48>(v7820)
  t510 = extract<47:40>(v7820)
  t511 = extract<39:32>(v7820)
  t512 = extract<31:24>(v7820)
  t513 = extract<23:16>(v7820)
  t514 = extract<15:8>(v7820)
  t515 = extract<63:56>(v7991)
  t516 = extract<55:48>(v7991)
  t517 = extract<47:40>(v7991)
  t518 = extract<39:32>(v7991)
  t519 = extract<31:24>(v7991)
  t520 = extract<23:16>(v7991)
  t521 = extract<15:8>(v7991)
  t522 = extract<63:56>(v8316)
  t523 = extract<55:48>(v8316)
  t524 = extract<47:40>(v8316)
  t525 = extract<39:32>(v8316)
  t526 = extract<31:24>(v8316)
  t527 = extract<23:16>(v8316)
  t528 = extract<15:8>(v8316)
  t529 = extract<63:56>(v8513)
  t530 = extract<55:48>(v8513)
  t531 = extract<47:40>(v8513)
  t532 = extract<39:32>(v8513)
  t533 = extract<31:24>(v8513)
  t534 = extract<23:16>(v8513)
  t535 = extract<15:8>(v8513)
  t536 = extract<63:56>(v8596)
  t537 = extract<55:48>(v8596)
  t538 = extract<47:40>(v8596)
  t539 = extract<39:32>(v8596)
  t540 = extract<31:24>(v8596)
  t541 = extract<23:16>(v8596)
  t542 = extract<15:8>(v8596)
  t543 = extract<63:56>(v8987)
  t544 = extract<55:48>(v8987)
  t545 = extract<47:40>(v8987)
  t546 = extract<39:32>(v8987)
  t547 = extract<31:24>(v8987)
  t548 = extract<23:16>(v8987)
  t549 = extract<15:8>(v8987)
  t550 = extract<63:56>(v9244)
  t551 = extract<55:48>(v9244)
  t552 = extract<47:40>(v9244)
  t553 = extract<39:32>(v9244)
  t554 = extract<31:24>(v9244)
  t555 = extract<23:16>(v9244)
  t556 = extract<15:8>(v9244)
  t557 = extract<63:56>(v9263)
  t558 = extract<55:48>(v9263)
  t559 = extract<47:40>(v9263)
  t560 = extract<39:32>(v9263)
  t561 = extract<31:24>(v9263)
  t562 = extract<23:16>(v9263)
  t563 = extract<15:8>(v9263)
  t564 = extract<63:56>(v9289)
  t565 = extract<55:48>(v9289)
  t566 = extract<47:40>(v9289)
  t567 = extract<39:32>(v9289)
  t568 = extract<31:24>(v9289)
  t569 = extract<23:16>(v9289)
  t570 = extract<15:8>(v9289)
  t571 = extract<63:56>(v9302)
  t572 = extract<55:48>(v9302)
  t573 = extract<47:40>(v9302)
  t574 = extract<39:32>(v9302)
  t575 = extract<31:24>(v9302)
  t576 = extract<23:16>(v9302)
  t577 = extract<15:8>(v9302)
  t578 = extract<63:56>(v9315)
  t579 = extract<55:48>(v9315)
  t580 = extract<47:40>(v9315)
  t581 = extract<39:32>(v9315)
  t582 = extract<31:24>(v9315)
  t583 = extract<23:16>(v9315)
  t584 = extract<15:8>(v9315)
  t585 = extract<63:56>(v9328)
  t586 = extract<55:48>(v9328)
  t587 = extract<47:40>(v9328)
  t588 = extract<39:32>(v9328)
  t589 = extract<31:24>(v9328)
  t590 = extract<23:16>(v9328)
  t591 = extract<15:8>(v9328)
  t592 = extract<63:56>(v9341)
  t593 = extract<55:48>(v9341)
  t594 = extract<47:40>(v9341)
  t595 = extract<39:32>(v9341)
  t596 = extract<31:24>(v9341)
  t597 = extract<23:16>(v9341)
  t598 = extract<15:8>(v9341)
  t599 = extract<63:56>(v9354)
  t600 = extract<55:48>(v9354)
  t601 = extract<47:40>(v9354)
  t602 = extract<39:32>(v9354)
  t603 = extract<31:24>(v9354)
  t604 = extract<23:16>(v9354)
  t605 = extract<15:8>(v9354)
  t606 = extract<63:56>(v12207)
  t607 = extract<55:48>(v12207)
  t608 = extract<47:40>(v12207)
  t609 = extract<39:32>(v12207)
  t610 = extract<31:24>(v12207)
  t611 = extract<23:16>(v12207)
  t612 = extract<15:8>(v12207)
  t613 = extract<63:56>(v12247)
  t614 = extract<55:48>(v12247)
  t615 = extract<47:40>(v12247)
  t616 = extract<39:32>(v12247)
  t617 = extract<31:24>(v12247)
  t618 = extract<23:16>(v12247)
  t619 = extract<15:8>(v12247)
  t620 = extract<63:56>(v12389)
  t621 = extract<55:48>(v12389)
  t622 = extract<47:40>(v12389)
  t623 = extract<39:32>(v12389)
  t624 = extract<31:24>(v12389)
  t625 = extract<23:16>(v12389)
  t626 = extract<15:8>(v12389)
  t627 = (((v12318 == 1) ? 0x1 : 0x0) & 0x1)
  t628 = zext<?>(v12411)
  t629 = (extract<31:0>(v12409) & v12412)
  t630 = extract<63:56>(v12416)
  t631 = extract<55:48>(v12416)
  t632 = extract<47:40>(v12416)
  t633 = extract<39:32>(v12416)
  t634 = extract<31:24>(v12415)
  t635 = extract<23:16>(v12415)
  t636 = extract<15:8>(v12415)
  t637 = extract<63:56>(v12487)
  t638 = extract<55:48>(v12487)
  t639 = extract<47:40>(v12487)
  t640 = extract<39:32>(v12487)
  t641 = extract<31:24>(v12487)
  t642 = extract<23:16>(v12487)
  t643 = extract<15:8>(v12487)
  t644 = extract<63:56>(v13229)
  t645 = extract<55:48>(v13229)
  t646 = extract<47:40>(v13229)
  t647 = extract<39:32>(v13229)
  t648 = extract<31:24>(v13229)
  t649 = extract<23:16>(v13229)
  t650 = extract<15:8>(v13229)
  t651 = extract<63:56>(v13314)
  t652 = extract<55:48>(v13314)
  t653 = extract<47:40>(v13314)
  t654 = extract<39:32>(v13314)
  t655 = extract<31:24>(v13314)
  t656 = extract<23:16>(v13314)
  t657 = extract<15:8>(v13314)
  t658 = extract<63:56>(v13416)
  t659 = extract<55:48>(v13416)
  t660 = extract<47:40>(v13416)
  t661 = extract<39:32>(v13416)
  t662 = extract<31:24>(v13416)
  t663 = extract<23:16>(v13416)
  t664 = extract<15:8>(v13416)
  t665 = ((v13480 == 0) ? 0x1 : 0x0)
  t666 = zext<?>(v13625)
  t667 = (v13626 & 0x1)
  t668 = extract<63:56>(v13639)
  t669 = extract<55:48>(v13639)
  t670 = extract<47:40>(v13639)
  t671 = extract<39:32>(v13639)
  t672 = extract<31:24>(v13639)
  t673 = extract<23:16>(v13639)
  t674 = extract<15:8>(v13639)
  t675 = extract<63:56>(v13715)
  t676 = extract<55:48>(v13715)
  t677 = extract<47:40>(v13715)
  t678 = extract<39:32>(v13715)
  t679 = extract<31:24>(v13715)
  t680 = extract<23:16>(v13715)
  t681 = extract<15:8>(v13715)
  t682 = extract<63:56>(v13923)
  t683 = extract<55:48>(v13923)
  t684 = extract<47:40>(v13923)
  t685 = extract<39:32>(v13923)
  t686 = extract<31:24>(v13923)
  t687 = extract<23:16>(v13923)
  t688 = extract<15:8>(v13923)
  t689 = extract<63:56>(v14070)
  t690 = extract<55:48>(v14070)
  t691 = extract<47:40>(v14070)
  t692 = extract<39:32>(v14070)
  t693 = extract<31:24>(v14070)
  t694 = extract<23:16>(v14070)
  t695 = extract<15:8>(v14070)
  t696 = extract<63:56>(v14170)
  t697 = extract<55:48>(v14170)
  t698 = extract<47:40>(v14170)
  t699 = extract<39:32>(v14170)
  t700 = extract<31:24>(v14170)
  t701 = extract<23:16>(v14170)
  t702 = extract<15:8>(v14170)
  t703 = extract<63:56>(v14231)
  t704 = extract<55:48>(v14231)
  t705 = extract<47:40>(v14231)
  t706 = extract<39:32>(v14231)
  t707 = extract<31:24>(v14231)
  t708 = extract<23:16>(v14231)
  t709 = extract<15:8>(v14231)
  t710 = extract<63:56>(v14800)
  t711 = extract<55:48>(v14800)
  t712 = extract<47:40>(v14800)
  t713 = extract<39:32>(v14800)
  t714 = extract<31:24>(v14800)
  t715 = extract<23:16>(v14800)
  t716 = extract<15:8>(v14800)
  t717 = extract<63:56>(v14815)
  t718 = extract<55:48>(v14815)
  t719 = extract<47:40>(v14815)
  t720 = extract<39:32>(v14815)
  t721 = extract<31:24>(v14815)
  t722 = extract<23:16>(v14815)
  t723 = extract<15:8>(v14815)
  t724 = extract<63:56>(v14828)
  t725 = extract<55:48>(v14828)
  t726 = extract<47:40>(v14828)
  t727 = extract<39:32>(v14828)
  t728 = extract<31:24>(v14828)
  t729 = extract<23:16>(v14828)
  t730 = extract<15:8>(v14828)
  t731 = extract<63:56>(v14841)
  t732 = extract<55:48>(v14841)
  t733 = extract<47:40>(v14841)
  t734 = extract<39:32>(v14841)
  t735 = extract<31:24>(v14841)
  t736 = extract<23:16>(v14841)
  t737 = extract<15:8>(v14841)
  t738 = extract<63:56>(v14867)
  t739 = extract<55:48>(v14867)
  t740 = extract<47:40>(v14867)
  t741 = extract<39:32>(v14867)
  t742 = extract<31:24>(v14867)
  t743 = extract<23:16>(v14867)
  t744 = extract<15:8>(v14867)
  t745 = extract<63:56>(v14893)
  t746 = extract<55:48>(v14893)
  t747 = extract<47:40>(v14893)
  t748 = extract<39:32>(v14893)
  t749 = extract<31:24>(v14893)
  t750 = extract<23:16>(v14893)
  t751 = extract<15:8>(v14893)
  t752 = extract<63:56>(v14906)
  t753 = extract<55:48>(v14906)
  t754 = extract<47:40>(v14906)
  t755 = extract<39:32>(v14906)
  t756 = extract<31:24>(v14906)
  t757 = extract<23:16>(v14906)
  t758 = extract<15:8>(v14906)
  t759 = extract<63:56>(v15051)
  t760 = extract<55:48>(v15051)
  t761 = extract<47:40>(v15051)
  t762 = extract<39:32>(v15051)
  t763 = extract<31:24>(v15051)
  t764 = extract<23:16>(v15051)
  t765 = extract<15:8>(v15051)
  t766 = extract<63:56>(v15378)
  t767 = extract<55:48>(v15378)
  t768 = extract<47:40>(v15378)
  t769 = extract<39:32>(v15378)
  t770 = extract<31:24>(v15378)
  t771 = extract<23:16>(v15378)
  t772 = extract<15:8>(v15378)
  t773 = extract<7:0>(v15712)
  t774 = (0x2 * extract<7:0>(v15712))
  t775 = (0x3 * extract<7:0>(v15712))
  t776 = (0x4 * extract<7:0>(v15712))
  t777 = (0x5 * extract<7:0>(v15712))
  t778 = (0x6 * extract<7:0>(v15712))
  t779 = (0x7 * extract<7:0>(v15712))
  t780 = (0x8 * extract<7:0>(v15712))
  t781 = (0x9 * extract<7:0>(v15712))
  t782 = (0xa * extract<7:0>(v15712))
  t783 = (0xb * extract<7:0>(v15712))
  t784 = (0xc * extract<7:0>(v15712))
  t785 = (0xd * extract<7:0>(v15712))
  t786 = (0xe * extract<7:0>(v15712))
  t787 = (0xf * extract<7:0>(v15712))
  t788 = (0x10 * extract<7:0>(v15712))
  t789 = (0x11 * extract<7:0>(v15712))
  t790 = (0x12 * extract<7:0>(v15712))
  t791 = (0x13 * extract<7:0>(v15712))
  t792 = (0x14 * extract<7:0>(v15712))
  t793 = (0x15 * extract<7:0>(v15712))
  t794 = (0x16 * extract<7:0>(v15712))
  t795 = (0x17 * extract<7:0>(v15712))
  t796 = (0x18 * extract<7:0>(v15712))
  t797 = (0x19 * extract<7:0>(v15712))
  t798 = (0x1a * extract<7:0>(v15712))
  t799 = (0x1b * extract<7:0>(v15712))
  t800 = (0x1c * extract<7:0>(v15712))
  t801 = (0x1d * extract<7:0>(v15712))
  t802 = (0x1e * extract<7:0>(v15712))
  t803 = (0x1f * extract<7:0>(v15712))
  t804 = (0x20 * extract<7:0>(v15712))
  t805 = (0x21 * extract<7:0>(v15712))
  t806 = (0x22 * extract<7:0>(v15712))
  t807 = (0x23 * extract<7:0>(v15712))
  t808 = (0x24 * extract<7:0>(v15712))
  t809 = (0x25 * extract<7:0>(v15712))
  t810 = (0x26 * extract<7:0>(v15712))
  t811 = (0x27 * extract<7:0>(v15712))
  t812 = (0x28 * extract<7:0>(v15712))
  t813 = (0x29 * extract<7:0>(v15712))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181206fc7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180761e22: mov rbp, rsp
    rbp = v2770;

    // 0x180761e2c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180761e6c: mov rsi, rcx
    rsi = v2850;

    // 0x180761e73: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180761e7b: add rdx, qword ptr [r12 + 0xf0]
    rdx = t1;

    // 0x180761e8a: sub rcx, rdx
    rcx = t2;

    // 0x180761e97: add rax, rcx
    rax = t3;

    // 0x180761ea8: mov r8, rdi
    r8 = v2865;

    // 0x180761eab: xor r8, rsi
    r8 = v2899;

    // 0x180761eb2: mov rcx, r8
    rcx = v2910;

    // 0x180761eb9: mov r9, r8
    r9 = v2910;

    // 0x180761ec3: add rax, rdx
    rax = v2867;

    // 0x180761ed7: mov rsi, rdi
    rsi = v2865;

    // 0x180761eda: xor rsi, rdx
    rsi = v2958;

    // 0x180761ee1: mov rcx, rsi
    rcx = v2969;

    // 0x180761ee8: mov r8, rsi
    r8 = v2969;

    // 0x180761efc: mov r10, r9
    r10 = v2954;

    // 0x180761f16: mov r8, rdi
    r8 = v2865;

    // 0x180761f20: xor r8, rdx
    r8 = v3027;

    // 0x180761f27: mov rcx, r8
    rcx = v3049;

    // 0x180761f2e: mov r9, r8
    r9 = v3049;

    // 0x180761f35: shr r9, cl
    r9 = v3064;

    // 0x180761f65: mov r8, rdi
    r8 = v2865;

    // 0x180761f68: xor r8, rsi
    r8 = v3132;

    // 0x180761f6f: mov rcx, r8
    rcx = v3143;

    // 0x180761f76: mov r9, r8
    r9 = v3143;

    // 0x180761f7d: shr r9, cl
    r9 = v3158;

    // 0x180761f80: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180761f8b: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180761fb2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180761fbb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180761fe4: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180761ff0: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180761fff: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18076200b: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18076201a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180762022: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180762056: mov rcx, r11
    rcx = v3379;

    // 0x180762077: mov rbx, rdi
    rbx = v3366;

    // 0x18076207a: xor rbx, r9
    rbx = v3418;

    // 0x180762081: mov rcx, rbx
    rcx = v3429;

    // 0x180762088: mov r10, rbx
    r10 = v3429;

    // 0x18076209c: mov r15, rdi
    r15 = v3366;

    // 0x18076209f: xor r15, r14
    r15 = v3458;

    // 0x1807620a6: mov rcx, r15
    rcx = v3469;

    // 0x1807620ad: mov r8, r15
    r8 = v3469;

    // 0x1807620df: mov rbx, rdi
    rbx = v3366;

    // 0x1807620e2: xor rbx, r10
    rbx = v3536;

    // 0x1807620e9: mov rcx, rbx
    rcx = v3547;

    // 0x1807620f0: mov r14, rbx
    r14 = v3547;

    // 0x18076211b: mov r14, rdi
    r14 = v3366;

    // 0x18076211e: xor r14, rbx
    r14 = v3603;

    // 0x180762125: mov rcx, r14
    rcx = v3614;

    // 0x18076212c: mov r15, r14
    r15 = v3614;

    // 0x180762157: mov rcx, rdi
    rcx = v3366;

    // 0x18076215e: mov r8, rdi
    r8 = v3366;

    // 0x180762177: sub r9, rdi
    r9 = v3716;

    // 0x180762192: mov r9, rdi
    r9 = v3366;

    // 0x1807621fb: mov rsi, rdx
    rsi = v3349;

    // 0x1807621fe: imul r10, rdx
    r10 = t4;

    // 0x180762202: add rbx, r10
    rbx = t5;

    // 0x180762205: shr rbx, 0x3f
    rbx = t6;

    // 0x180762209: mov r11, rdx
    r11 = v3349;

    // 0x18076220c: shr r11, 0x3f
    r11 = t7;

    // 0x18076221a: mov r13, rdx
    r13 = v3349;

    // 0x18076221d: xor r13, rax
    r13 = t8;

    // 0x180762220: imul r13, rax
    r13 = t9;

    // 0x180762224: mov rcx, r13
    rcx = v3940;

    // 0x180762227: shr rcx, 0x3c
    rcx = t10;

    // 0x18076222b: mov rdx, r13
    rdx = v3940;

    // 0x18076222e: shr rdx, 0x20
    rdx = t11;

    // 0x180762232: shr rdx, cl
    rdx = t12;

    // 0x180762235: mov r10d, r11d
    r10 = t13;

    // 0x180762238: and r10b, bl
    r10 = t14;

    // 0x18076223b: xor r10b, bl
    r10 = t15;

    // 0x18076223e: xor rdx, r13
    rdx = t16;

    // 0x180762241: imul rdx, rax
    rdx = t17;

    // 0x18076224f: mov r13, rsi
    r13 = v3899;

    // 0x180762252: xor r13, rax
    r13 = t18;

    // 0x180762255: imul r13, rax
    r13 = t19;

    // 0x180762259: mov rcx, r13
    rcx = v4008;

    // 0x18076225c: shr rcx, 0x3c
    rcx = t20;

    // 0x180762260: mov rbx, r13
    rbx = v4008;

    // 0x180762263: shr rbx, 0x20
    rbx = t21;

    // 0x180762267: shr rbx, cl
    rbx = t22;

    // 0x18076226a: xor rbx, r13
    rbx = t23;

    // 0x18076226d: imul rbx, rax
    rbx = t24;

    // 0x180762271: xor rbx, rdx
    rbx = t25;

    // 0x18076227e: mov rax, rsi
    rax = v3899;

    // 0x180762285: xor rax, r14
    rax = t26;

    // 0x180762288: imul rax, r14
    rax = t27;

    // 0x18076228c: mov rcx, rax
    rcx = v4077;

    // 0x18076228f: shr rcx, 0x3c
    rcx = t28;

    // 0x180762293: mov r13, rax
    r13 = v4077;

    // 0x180762296: shr r13, 0x20
    r13 = t29;

    // 0x18076229a: shr r13, cl
    r13 = t30;

    // 0x1807622a7: xor rcx, rbx
    rcx = t31;

    // 0x1807622aa: xor r13, rax
    r13 = t32;

    // 0x1807622ad: imul r13, r14
    r13 = t33;

    // 0x1807622b1: xor r13, rdx
    r13 = t34;

    // 0x1807622be: xor rbx, r13
    rbx = t35;

    // 0x1807622c1: or rbx, rcx
    rbx = t36;

    // 0x1807622ce: xor rsi, rax
    rsi = t37;

    // 0x1807622d1: imul rsi, rax
    rsi = t38;

    // 0x1807622d5: mov rcx, rsi
    rcx = v4158;

    // 0x1807622d8: shr rcx, 0x3c
    rcx = t39;

    // 0x1807622dc: mov r13, rsi
    r13 = v4158;

    // 0x1807622df: shr r13, 0x20
    r13 = t40;

    // 0x1807622e3: shr r13, cl
    r13 = t41;

    // 0x1807622e6: xor r13, rsi
    r13 = t42;

    // 0x1807622e9: imul r13, rax
    r13 = t43;

    // 0x1807622ed: xor r13, rdx
    r13 = t44;

    // 0x1807622fa: xor rax, r13
    rax = t45;

    // 0x180762313: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3399;

    // 0x180762317: imul rdx, rcx
    rdx = v4255;

    // 0x18076231b: xor r10b, 1
    r10 = t46;

    // 0x18076231f: or rax, rbx
    rax = t47;

    // 0x180762322: setne al
    rax = t48;

    // 0x180762325: and al, r10b
    rax = t49;

    // 0x180762328: and r11b, al
    r11 = t50;

    // 0x18076232b: xor r11b, al
    r11 = t51;

    // 0x18076232e: movzx eax, r11b
    rax = t52;

    // 0x180762336: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3842;

    // 0x18076233a: imul rcx, rax
    rcx = t53;

    // 0x180762341: add r8, rcx
    r8 = t54;

    // 0x180762344: sub r8, rdx
    r8 = t55;

    // 0x180762351: add rax, r8
    rax = t56;

    // 0x180762360: add r12, rax
    r12 = v4361;

    // 0x180762375: mov rax, r13
    rax = v4383;

    // 0x18076238f: add rcx, r13
    rcx = v4407;

    // 0x1807623a7: mov rax, rdi
    rax = v3366;

    // 0x1807623aa: mov r14, rdi
    r14 = v3366;

    // 0x1807623d4: mov r12, rdi
    r12 = v3366;

    // 0x18076240a: mov r15, r12
    r15 = v4520;

    // 0x180762454: or rdx, r11
    rdx = v4772;

    // 0x180762464: mov rdi, rdx
    rdi = v4779;

    // 0x180762470: lea r10, [rdx + r8]
    r10 = v4804;

    // 0x1807624f7: mov r9, rdx
    r9 = v4779;

    // 0x1807624fa: xor r9, rdi
    r9 = v5010;

    // 0x180762501: mov rcx, r9
    rcx = v5021;

    // 0x180762508: mov r15, r9
    r15 = v5021;

    // 0x18076252c: mov r9, rdx
    r9 = v4779;

    // 0x18076252f: xor r9, rdi
    r9 = v5077;

    // 0x180762536: mov rcx, r9
    rcx = v5088;

    // 0x18076253d: mov r10, r9
    r10 = v5088;

    // 0x18076255b: mov r14, rdx
    r14 = v4779;

    // 0x18076255e: xor r14, rdi
    r14 = v5135;

    // 0x180762565: mov rcx, r14
    rcx = v5146;

    // 0x18076256c: mov r9, r14
    r9 = v5146;

    // 0x180762597: xor rdx, rdi
    rdx = v5202;

    // 0x18076259e: mov rcx, rdx
    rcx = v5211;

    // 0x1807625a5: mov r10, rdx
    r10 = v5211;

    // 0x1807625f0: or r11, qword ptr [rbp - 0x18]
    r11 = v5315;

    // 0x1807625f4: imul r11, rax
    r11 = v4708;

    // 0x1807625fd: mov rax, qword ptr [rbp - 0x10]
    rax = v4383;

    // 0x18076260b: mov rsi, rax
    rsi = v5341;

    // 0x18076260e: mov r9, rax
    r9 = v5341;

    // 0x180762628: mov rcx, rdi
    rcx = v5401;

    // 0x180762632: mov r10, r9
    r10 = v5356;

    // 0x180762635: mov r14, r9
    r14 = v5356;

    // 0x180762664: mov rdi, r10
    rdi = v5488;

    // 0x180762681: mov rax, r14
    rax = v5421;

    // 0x180762688: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2792;

    // 0x1807626be: btr rdx, 0x3f
    rdx = v5508;

    // 0x1807626e0: mov rax, qword ptr [rbp - 0x60]
    rax = v3899;

    // 0x1807626e4: lea r15, [rax + rax]
    r15 = t57;

    // 0x1807626e8: sub r8, r15
    r8 = t58;

    // 0x1807626eb: neg r15
    r15 = t59;

    // 0x1807626ee: shr r8, 0x3f
    r8 = t60;

    // 0x1807626f2: mov rsi, rcx
    rsi = v5633;

    // 0x1807626f5: imul rsi, rax
    rsi = t61;

    // 0x180762700: add rcx, rsi
    rcx = t62;

    // 0x18076270a: mov rbx, rcx
    rbx = v5685;

    // 0x18076270d: shr rbx, 0x3f
    rbx = t63;

    // 0x18076271b: mov r9, r15
    r9 = v5653;

    // 0x18076271e: xor r9, rdi
    r9 = t64;

    // 0x180762721: imul r9, rdi
    r9 = t65;

    // 0x180762725: mov rcx, r9
    rcx = v5724;

    // 0x180762728: shr rcx, 0x3c
    rcx = t66;

    // 0x18076272c: mov r14, r9
    r14 = v5724;

    // 0x18076272f: shr r14, 0x20
    r14 = t67;

    // 0x180762733: shr r14, cl
    r14 = t68;

    // 0x180762736: mov eax, r8d
    rax = t69;

    // 0x180762739: and al, bl
    rax = t70;

    // 0x18076273b: xor al, r8b
    rax = t71;

    // 0x18076273e: xor r14, r9
    r14 = t72;

    // 0x180762741: imul r14, rdi
    r14 = t73;

    // 0x18076274f: mov r9, r15
    r9 = v5653;

    // 0x180762752: xor r9, rdi
    r9 = t74;

    // 0x180762755: imul r9, rdi
    r9 = t75;

    // 0x180762759: mov rcx, r9
    rcx = v5792;

    // 0x18076275c: shr rcx, 0x3c
    rcx = t76;

    // 0x180762760: mov r8, r9
    r8 = v5792;

    // 0x180762763: shr r8, 0x20
    r8 = t77;

    // 0x180762767: shr r8, cl
    r8 = t78;

    // 0x18076276a: xor r8, r9
    r8 = t79;

    // 0x18076276d: imul r8, rdi
    r8 = t80;

    // 0x180762771: xor r14, r8
    r14 = t81;

    // 0x18076277e: mov r10, r15
    r10 = v5653;

    // 0x180762781: xor r10, rdi
    r10 = t82;

    // 0x180762784: imul r10, rdi
    r10 = t83;

    // 0x180762788: mov rcx, r10
    rcx = v5850;

    // 0x18076278b: shr rcx, 0x3c
    rcx = t84;

    // 0x18076278f: mov r9, r10
    r9 = v5850;

    // 0x180762792: shr r9, 0x20
    r9 = t85;

    // 0x180762796: shr r9, cl
    r9 = t86;

    // 0x1807627a3: xor r12, r14
    r12 = t87;

    // 0x1807627a6: xor r9, r10
    r9 = t88;

    // 0x1807627a9: imul r9, rdi
    r9 = t89;

    // 0x1807627ad: xor r9, r8
    r9 = t90;

    // 0x1807627ba: xor r15, rdi
    r15 = t91;

    // 0x1807627bd: imul r15, rdi
    r15 = t92;

    // 0x1807627c1: mov rcx, r15
    rcx = v5915;

    // 0x1807627c4: shr rcx, 0x3c
    rcx = t93;

    // 0x1807627c8: mov r10, r15
    r10 = v5915;

    // 0x1807627cb: shr r10, 0x20
    r10 = t94;

    // 0x1807627cf: shr r10, cl
    r10 = t95;

    // 0x1807627dc: xor rcx, r9
    rcx = t96;

    // 0x1807627df: or rcx, r12
    rcx = t97;

    // 0x1807627e2: xor r10, r15
    r10 = t98;

    // 0x1807627e5: imul r10, rdi
    r10 = t99;

    // 0x1807627e9: xor r10, r8
    r10 = t100;

    // 0x1807627f6: xor rdi, r10
    rdi = t101;

    // 0x1807627f9: mov r8, rdx
    r8 = v5615;

    // 0x1807627ff: xor al, 1
    rax = t102;

    // 0x180762801: or rdi, rcx
    rdi = t103;

    // 0x180762804: setne cl
    rcx = t104;

    // 0x180762811: and cl, al
    rcx = t105;

    // 0x180762813: mov r12, rbx
    r12 = v5706;

    // 0x180762816: and r12b, cl
    r12 = t106;

    // 0x180762819: xor r12b, cl
    r12 = t107;

    // 0x18076281c: mov eax, r12d
    rax = t108;

    // 0x18076281f: or al, byte ptr [rbp - 0x20]
    rax = t109;

    // 0x180762822: movzx eax, al
    rax = t110;

    // 0x180762825: imul rsi, rax
    rsi = t111;

    // 0x180762833: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2865;

    // 0x18076283a: xor rdx, rax
    rdx = v6064;

    // 0x180762841: mov rcx, rdx
    rcx = v6075;

    // 0x180762848: mov rdi, rdx
    rdi = v6075;

    // 0x180762852: add rsi, r8
    rsi = v6060;

    // 0x180762883: sub rax, rcx
    rax = v6155;

    // 0x180762886: imul rax, qword ptr [rbp - 0x18]
    rax = v6157;

    // 0x18076288b: add rax, rcx
    rax = v6165;

    // 0x180762898: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3185;

    // 0x18076289c: mov rdi, rbx
    rdi = v6179;

    // 0x18076289f: xor rdi, r8
    rdi = t112;

    // 0x1807628a2: imul rdi, r8
    rdi = t113;

    // 0x1807628a6: mov rcx, rdi
    rcx = v6190;

    // 0x1807628a9: shr rcx, 0x3c
    rcx = t114;

    // 0x1807628ad: mov rdx, rdi
    rdx = v6190;

    // 0x1807628b0: shr rdx, 0x20
    rdx = t115;

    // 0x1807628b4: shr rdx, cl
    rdx = t116;

    // 0x1807628b7: xor rdx, rdi
    rdx = t117;

    // 0x1807628c4: mov r10, rbx
    r10 = v6179;

    // 0x1807628c7: xor r10, r9
    r10 = t118;

    // 0x1807628ca: imul r10, r9
    r10 = t119;

    // 0x1807628ce: mov rcx, r10
    rcx = v6237;

    // 0x1807628d1: shr rcx, 0x3c
    rcx = t120;

    // 0x1807628d5: mov rdi, r10
    rdi = v6237;

    // 0x1807628d8: shr rdi, 0x20
    rdi = t121;

    // 0x1807628dc: shr rdi, cl
    rdi = t122;

    // 0x1807628df: imul rdx, r8
    rdx = t123;

    // 0x1807628e3: xor rdi, r10
    rdi = t124;

    // 0x1807628e6: imul rdi, r9
    rdi = t125;

    // 0x1807628ea: xor rdx, rdi
    rdx = t126;

    // 0x1807628f7: mov r9, rbx
    r9 = v6179;

    // 0x1807628fa: xor r9, r8
    r9 = t127;

    // 0x1807628fd: imul r9, r8
    r9 = t128;

    // 0x180762901: mov rcx, r9
    rcx = v6299;

    // 0x180762904: shr rcx, 0x3c
    rcx = t129;

    // 0x180762908: mov r10, r9
    r10 = v6299;

    // 0x18076290b: shr r10, 0x20
    r10 = t130;

    // 0x18076290f: shr r10, cl
    r10 = t131;

    // 0x18076291c: xor rcx, rdx
    rcx = t132;

    // 0x18076291f: xor r10, r9
    r10 = t133;

    // 0x180762922: imul r10, r8
    r10 = t134;

    // 0x180762926: xor r10, rdi
    r10 = t135;

    // 0x180762933: xor r9, r10
    r9 = t136;

    // 0x180762936: or r9, rcx
    r9 = t137;

    // 0x180762943: mov r8, rbx
    r8 = v6179;

    // 0x180762946: xor r8, rdx
    r8 = t138;

    // 0x180762949: imul r8, rdx
    r8 = t139;

    // 0x18076294d: mov rcx, r8
    rcx = v6382;

    // 0x180762950: shr rcx, 0x3c
    rcx = t140;

    // 0x180762954: mov r10, r8
    r10 = v6382;

    // 0x180762957: shr r10, 0x20
    r10 = t141;

    // 0x18076295b: shr r10, cl
    r10 = t142;

    // 0x18076295e: xor r10, r8
    r10 = t143;

    // 0x180762961: imul r10, rdx
    r10 = t144;

    // 0x180762965: xor r10, rdi
    r10 = t145;

    // 0x180762972: xor rcx, r10
    rcx = t146;

    // 0x180762975: sub rsi, r11
    rsi = t147;

    // 0x180762978: mov r15, qword ptr [rbp - 0x28]
    r15 = v2850;

    // 0x180762980: mov r10, qword ptr [rbp - 0x58]
    r10 = v2792;

    // 0x180762995: mov r8, rdx
    r8 = v6472;

    // 0x1807629a2: or rcx, r9
    rcx = t148;

    // 0x1807629a9: sete r14b
    r14 = t149;

    // 0x1807629b7: xor rbx, r10
    rbx = t150;

    // 0x1807629ba: imul rbx, r10
    rbx = t151;

    // 0x1807629be: mov rcx, rbx
    rcx = v6515;

    // 0x1807629c1: shr rcx, 0x3c
    rcx = t152;

    // 0x1807629c5: mov r11, rbx
    r11 = v6515;

    // 0x1807629c8: shr r11, 0x20
    r11 = t153;

    // 0x1807629cc: shr r11, cl
    r11 = t154;

    // 0x1807629d3: xor r11, rbx
    r11 = t155;

    // 0x1807629d6: imul r11, r10
    r11 = t156;

    // 0x1807629da: xor r11, rdi
    r11 = t157;

    // 0x1807629dd: sub r11, rax
    r11 = t158;

    // 0x1807629e0: sub r11, r8
    r11 = v6564;

    // 0x1807629ed: add rcx, r11
    rcx = t159;

    // 0x1807629f7: and r12b, r15b
    r12 = t160;

    // 0x1807629fa: mov r9, qword ptr [rbp - 0x20]
    r9 = v4300;

    // 0x1807629fe: and r9b, r15b
    r9 = t161;

    // 0x180762a0d: lea rsi, [rax + r8]
    rsi = v6169;

    // 0x180762a11: add rsi, rcx
    rsi = v6641;

    // 0x180762a1b: add rsi, rdx
    rsi = v6643;

    // 0x180762a32: add rax, r8
    rax = v6681;

    // 0x180762a35: add rax, rcx
    rax = v6689;

    // 0x180762a38: add rax, rdx
    rax = v6697;

    // 0x180762a57: add rcx, rdi
    rcx = v6715;

    // 0x180762a66: mov rax, rdx
    rax = v6759;

    // 0x180762a69: or rax, rcx
    rax = v6761;

    // 0x180762a6f: lea rsi, [rdx + rax]
    rsi = v6772;

    // 0x180762a7a: lea rdi, [rdx + rcx]
    rdi = v6761;

    // 0x180762a9d: or rax, rsi
    rax = v6811;

    // 0x180762aa3: mov rsi, rdx
    rsi = v6848;

    // 0x180762aa6: or rsi, rcx
    rsi = v6761;

    // 0x180762aac: add rsi, rdx
    rsi = v6859;

    // 0x180762ab6: add rdx, rcx
    rdx = v6761;

    // 0x180762ad1: or r15, rsi
    r15 = v6908;

    // 0x180762ad4: sub r15, rax
    r15 = v6938;

    // 0x180762adc: add r15, rax
    r15 = v6841;

    // 0x180762adf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4242;

    // 0x180762ae3: or rcx, qword ptr [rbp - 0x68]
    rcx = v6965;

    // 0x180762aeb: mov rax, qword ptr [rbp - 0x48]
    rax = v3237;

    // 0x180762aef: sub rax, r15
    rax = v6985;

    // 0x180762af6: imul rax, rcx
    rax = v6987;

    // 0x180762b3d: mov rdx, r8
    rdx = v7106;

    // 0x180762b44: or r11, rdx
    r11 = v7116;

    // 0x180762b63: setbe bl
    rbx = t162;

    // 0x180762b82: mov r12, r9
    r12 = v7221;

    // 0x180762b96: or r11, r12
    r11 = v7231;

    // 0x180762bc5: btr r11, 0x3f
    r11 = v7247;

    // 0x180762bca: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7006;

    // 0x180762bce: add rcx, r15
    rcx = v7343;

    // 0x180762bd8: sub r11, rcx
    r11 = t163;

    // 0x180762bdb: add r11, rax
    r11 = v7364;

    // 0x180762bde: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4383;

    // 0x180762c09: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6628;

    // 0x180762c0d: or rdx, qword ptr [rbp - 0x50]
    rdx = v6590;

    // 0x180762c2d: mov rcx, rdx
    rcx = v7503;

    // 0x180762c34: or rax, rcx
    rax = v7513;

    // 0x180762c37: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5358;

    // 0x180762c4b: mov r8, rcx
    r8 = v7529;

    // 0x180762c86: mov rbx, r8
    rbx = v7620;

    // 0x180762c8d: or rax, rbx
    rax = v7639;

    // 0x180762cb3: btr rax, 0x3f
    rax = v7646;

    // 0x180762cb8: sub rax, qword ptr [rbp - 0xb0]
    rax = t163;

    // 0x180762cc6: add rax, rcx
    rax = v7733;

    // 0x180762cc9: sub rax, r11
    rax = v7750;

    // 0x180762ccc: add r11, qword ptr [rbp - 0x78]
    r11 = v7006;

    // 0x180762cd0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6987;

    // 0x180762cd4: sub rcx, r11
    rcx = t164;

    // 0x180762cd7: add r11, r15
    r11 = v7766;

    // 0x180762cda: mov r9, qword ptr [rbp - 0x70]
    r9 = v7449;

    // 0x180762ce2: sub rcx, rax
    rcx = v7776;

    // 0x180762ce5: add r11, rax
    r11 = v7784;

    // 0x180762ce8: mov r8, qword ptr [rbp - 0x88]
    r8 = v6723;

    // 0x180762cf3: add r11, rcx
    r11 = v7806;

    // 0x180762cf6: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x180762cfd: mov rax, qword ptr [rbp - 0x20]
    rax = v6740;

    // 0x180762d12: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2792;

    // 0x180762d26: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3351;

    // 0x180762d2d: mov rax, rsi
    rax = v7875;

    // 0x180762d30: xor rax, qword ptr [rbp - 0x60]
    rax = t165;

    // 0x180762d34: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3250;

    // 0x180762d3b: sub rdx, rax
    rdx = t166;

    // 0x180762d3e: mov r12, qword ptr [rbp - 0x80]
    r12 = v6967;

    // 0x180762d42: mov rcx, r12
    rcx = v7896;

    // 0x180762d45: imul rcx, rdx
    rcx = v7888;

    // 0x180762d49: xor rsi, r11
    rsi = t167;

    // 0x180762d4c: sub rsi, rax
    rsi = t168;

    // 0x180762d4f: add rax, rcx
    rax = t169;

    // 0x180762d52: sub rsi, rcx
    rsi = t170;

    // 0x180762d55: sub rdx, rcx
    rdx = t171;

    // 0x180762d58: mov rcx, r9
    rcx = v7792;

    // 0x180762d5b: mov r15, qword ptr [rbp - 0x30]
    r15 = v6454;

    // 0x180762d5f: or rcx, r15
    rcx = v7945;

    // 0x180762d6a: add rax, rsi
    rax = v7919;

    // 0x180762d6d: mov rcx, rdx
    rcx = v7935;

    // 0x180762d70: sub rcx, rsi
    rcx = v7977;

    // 0x180762d77: add rcx, rax
    rcx = v7969;

    // 0x180762d7e: mov rax, qword ptr [rbp - 0xe8]
    rax = v4838;

    // 0x180762d85: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4856;

    // 0x180762d8c: add rax, rcx
    rax = v8012;

    // 0x180762da7: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4947;

    // 0x180762db2: or rbx, rax
    rbx = v8032;

    // 0x180762db5: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4975;

    // 0x180762dc0: add r14, qword ptr [rbp - 0xf8]
    r14 = v4915;

    // 0x180762dd4: add rax, qword ptr [rbp - 0xc0]
    rax = t172;

    // 0x180762ddb: mov r9, rbx
    r9 = v8064;

    // 0x180762de8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5315;

    // 0x180762dec: imul r14, rdi
    r14 = v8115;

    // 0x180762df0: mov rcx, r9
    rcx = v8107;

    // 0x180762df6: mov r8, qword ptr [rbp - 0x118]
    r8 = v3310;

    // 0x180762dfd: add r8, rcx
    r8 = t173;

    // 0x180762e00: lea rdx, [rcx + rax]
    rdx = t174;

    // 0x180762e04: add rcx, qword ptr [rbp - 0xc8]
    rcx = t175;

    // 0x180762e0b: mov rsi, r8
    rsi = v8152;

    // 0x180762e0e: mov r10, r8
    r10 = v8152;

    // 0x180762e11: imul rsi, r12
    rsi = v8170;

    // 0x180762e15: sub rdx, rsi
    rdx = t176;

    // 0x180762e22: add rdx, r8
    rdx = t177;

    // 0x180762e29: sub r10, rsi
    r10 = t178;

    // 0x180762e2c: sub r10, rdx
    r10 = v8200;

    // 0x180762e2f: sub rcx, rsi
    rcx = t179;

    // 0x180762e32: mov r8, r14
    r8 = v8136;

    // 0x180762e38: add r8, rsi
    r8 = t180;

    // 0x180762e3b: sub rcx, rdx
    rcx = v8216;

    // 0x180762e3e: add r8, rdx
    r8 = v8234;

    // 0x180762e41: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7449;

    // 0x180762e49: mov rdx, r10
    rdx = v8208;

    // 0x180762e4c: sub rdx, rcx
    rdx = v8264;

    // 0x180762e4f: add r8, rcx
    r8 = v8250;

    // 0x180762e52: mov r10, qword ptr [rbp - 0x88]
    r10 = v6723;

    // 0x180762e5d: mov r14, qword ptr [rbp - 0x58]
    r14 = v2792;

    // 0x180762e6a: mov rsi, r13
    rsi = v6544;

    // 0x180762e70: add r8, rdx
    r8 = v8274;

    // 0x180762e73: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x180762e82: mov r15, qword ptr [rbp - 0x10]
    r15 = v4383;

    // 0x180762e86: mov rdx, r15
    rdx = v8337;

    // 0x180762e8c: sub rdx, rsi
    rdx = v8341;

    // 0x180762e93: add rdx, rsi
    rdx = v8309;

    // 0x180762e96: mov r8, qword ptr [rbp - 0x120]
    r8 = v3336;

    // 0x180762e9d: sub r8, rdx
    r8 = v8368;

    // 0x180762ea0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6967;

    // 0x180762ea4: mov rsi, rdi
    rsi = v8378;

    // 0x180762ea7: imul rsi, r8
    rsi = v8370;

    // 0x180762eab: mov rcx, r14
    rcx = v8288;

    // 0x180762eb7: sub r13, rdx
    r13 = v8403;

    // 0x180762ebd: mov rcx, r15
    rcx = v8418;

    // 0x180762ec0: sub r13, rsi
    r13 = t181;

    // 0x180762ec3: mov r15, qword ptr [rbp - 0x30]
    r15 = v6454;

    // 0x180762ecb: sub rcx, rdx
    rcx = v8425;

    // 0x180762ece: sub rcx, rsi
    rcx = t181;

    // 0x180762ed1: sub rcx, r13
    rcx = v8449;

    // 0x180762ed4: add r13, rsi
    r13 = v8382;

    // 0x180762ed7: sub r8, r13
    r8 = t182;

    // 0x180762eda: add r13, rdx
    r13 = v8465;

    // 0x180762ee1: sub r8, rcx
    r8 = v8473;

    // 0x180762ee4: add r13, rcx
    r13 = v8481;

    // 0x180762eeb: add r13, r8
    r13 = v8501;

    // 0x180762ef6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3899;

    // 0x180762efa: sub rdx, rax
    rdx = t183;

    // 0x180762f07: add rcx, rdx
    rcx = t184;

    // 0x180762f11: or rdx, qword ptr [rbp - 0x130]
    rdx = v2820;

    // 0x180762f18: or rdx, r10
    rdx = v8561;

    // 0x180762f1b: or rdx, rbx
    rdx = v8568;

    // 0x180762f1e: imul rdx, rcx
    rdx = v8544;

    // 0x180762f2c: add rax, rcx
    rax = t185;

    // 0x180762f2f: add rax, rdx
    rax = t186;

    // 0x180762f3a: mov rax, qword ptr [rbp - 0x100]
    rax = v4520;

    // 0x180762f41: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8064;

    // 0x180762f48: imul rax, qword ptr [rbp - 0x38]
    rax = v8619;

    // 0x180762f50: add r9, qword ptr [rbp - 0x98]
    r9 = v2865;

    // 0x180762f57: mov rcx, rdi
    rcx = v8378;

    // 0x180762f61: sub r11, rcx
    r11 = v8653;

    // 0x180762f6f: sub r9, rcx
    r9 = v8639;

    // 0x180762f72: add rax, rcx
    rax = v8649;

    // 0x180762f75: sub r9, r11
    r9 = v8689;

    // 0x180762f78: add rax, r11
    rax = v8677;

    // 0x180762f7f: add rax, r9
    rax = v8721;

    // 0x180762f94: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6123;

    // 0x180762f9e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4242;

    // 0x180762fa2: imul rax, rsi
    rax = v8748;

    // 0x180762fce: add rdx, rcx
    rdx = v8790;

    // 0x180762ff2: add rax, rcx
    rax = v8827;

    // 0x180762ff5: imul rax, rsi
    rax = v8829;

    // 0x18076300e: sub rcx, rsi
    rcx = v8841;

    // 0x180763023: sub rcx, rdi
    rcx = v8857;

    // 0x18076302e: sub rcx, rdx
    rcx = v8879;

    // 0x180763049: add rax, rsi
    rax = v8921;

    // 0x18076304c: add rax, rdi
    rax = v8929;

    // 0x18076304f: add rax, rdx
    rax = v8937;

    // 0x180763052: add rax, r8
    rax = v8945;

    // 0x18076306d: pop rbp
    rbp = v2057;

    // 0x1814c8c2e: mov rbp, rsp
    rbp = v8992;

    // 0x1814c8c38: mov rax, qword ptr [r12]
    rax = v7830;

    // 0x1814c8c43: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1814c8c4b: mov r9, qword ptr [r12 + 0x198]
    r9 = v8802;

    // 0x1814c8c94: mov rdi, rdx
    rdi = v9108;

    // 0x1814c8cad: mov r8, rdx
    r8 = v9140;

    // 0x1814c8cc8: mov rax, rcx
    rax = v9164;

    // 0x1814c8ccb: mov r11, rcx
    r11 = v9164;

    // 0x1814c8cd1: mov rcx, rax
    rcx = v9170;

    // 0x1814c8ce4: mov rcx, rdi
    rcx = v9110;

    // 0x1814c8ce7: or rcx, r8
    rcx = v9142;

    // 0x1814c8cf1: add rdx, rsi
    rdx = v9211;

    // 0x1814c8d09: add rsi, qword ptr [r12 + 0x138]
    rsi = t187;

    // 0x1814c8d18: mov rsi, qword ptr [r12 + 0x38]
    rsi = v7820;

    // 0x1814c8d21: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1814c8d2a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v7991;

    // 0x1814c8d36: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8316;

    // 0x1814c8d42: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1814c8d51: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1814c8d5d: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v8513;

    // 0x1814c8d6c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1814c8d8a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8725;

    // 0x1814c8db8: mov r8, rsi
    r8 = v9395;

    // 0x1814c8dd2: or rdx, r8
    rdx = v9410;

    // 0x1814c8df7: or rdx, rsi
    rdx = v9508;

    // 0x1814c8dfa: mov rsi, r11
    rsi = v9168;

    // 0x1814c8e1c: mov rsi, rax
    rsi = v9170;

    // 0x1814c8e36: add rdx, rdi
    rdx = v9582;

    // 0x1814c8e6e: mov r12, r10
    r12 = v9027;

    // 0x1814c8e74: add rdx, rsi
    rdx = v9646;

    // 0x1814c8ea3: mov rcx, rdx
    rcx = v9677;

    // 0x1814c8ec0: mov r11, rax
    r11 = v9664;

    // 0x1814c8ec3: xor r11, r10
    r11 = v9716;

    // 0x1814c8eca: mov rcx, r11
    rcx = v9727;

    // 0x1814c8ed1: mov rsi, r11
    rsi = v9727;

    // 0x1814c8ee5: mov r14, rax
    r14 = v9664;

    // 0x1814c8ee8: xor r14, rbx
    r14 = v9756;

    // 0x1814c8eef: mov rcx, r14
    rcx = v9767;

    // 0x1814c8ef6: mov r15, r14
    r15 = v9767;

    // 0x1814c8f28: mov rbx, rax
    rbx = v9664;

    // 0x1814c8f2b: xor rbx, r11
    rbx = v9834;

    // 0x1814c8f32: mov rcx, rbx
    rcx = v9845;

    // 0x1814c8f39: mov r14, rbx
    r14 = v9845;

    // 0x1814c8f64: mov r14, rax
    r14 = v9664;

    // 0x1814c8f67: xor r14, rbx
    r14 = v9901;

    // 0x1814c8f6e: mov rcx, r14
    rcx = v9912;

    // 0x1814c8f75: mov r15, r14
    r15 = v9912;

    // 0x1814c8f9f: mov rsi, rax
    rsi = v9664;

    // 0x1814c8fa6: mov r10, rax
    r10 = v9664;

    // 0x1814c9021: mov rsi, r12
    rsi = v9644;

    // 0x1814c904e: imul rdi, rax
    rdi = v9708;

    // 0x1814c9055: imul r10, qword ptr [rbp - 0x10]
    r10 = v10259;

    // 0x1814c907d: mov r13, qword ptr [rbp - 8]
    r13 = v9140;

    // 0x1814c9096: mov rax, rdx
    rax = v9677;

    // 0x1814c90b3: mov rax, rcx
    rax = v10320;

    // 0x1814c90b6: mov rbx, rcx
    rbx = v10320;

    // 0x1814c90b9: xor rbx, r11
    rbx = v10351;

    // 0x1814c90c0: mov rcx, rbx
    rcx = v10364;

    // 0x1814c90c7: mov r10, rbx
    r10 = v10364;

    // 0x1814c90db: mov r15, rax
    r15 = v10353;

    // 0x1814c90de: xor r15, r14
    r15 = v10393;

    // 0x1814c90e5: mov rcx, r15
    rcx = v10404;

    // 0x1814c90ec: mov r12, r15
    r12 = v10404;

    // 0x1814c9122: mov rbx, rax
    rbx = v10353;

    // 0x1814c9125: xor rbx, r10
    rbx = v10471;

    // 0x1814c912c: mov rcx, rbx
    rcx = v10493;

    // 0x1814c9133: mov r14, rbx
    r14 = v10493;

    // 0x1814c915a: or rcx, r11
    rcx = v10464;

    // 0x1814c916a: mov r11, rax
    r11 = v10353;

    // 0x1814c916d: xor r11, r10
    r11 = v10576;

    // 0x1814c9174: mov rcx, r11
    rcx = v10587;

    // 0x1814c917b: mov r14, r11
    r14 = v10587;

    // 0x1814c91b6: imul r8, r15
    r8 = v10343;

    // 0x1814c9203: mov rdi, rdx
    rdi = v9677;

    // 0x1814c9226: imul r8, r15
    r8 = v10782;

    // 0x1814c923e: mov rdi, rdx
    rdi = v9677;

    // 0x1814c9261: imul r8, r15
    r8 = v10852;

    // 0x1814c9279: mov rdi, rdx
    rdi = v9677;

    // 0x1814c929c: imul r8, r15
    r8 = v10922;

    // 0x1814c92b4: mov rdi, rdx
    rdi = v9677;

    // 0x1814c92d7: imul r8, r15
    r8 = v10992;

    // 0x1814c92ef: mov rdi, rdx
    rdi = v9677;

    // 0x1814c9312: imul r8, r15
    r8 = v11062;

    // 0x1814c9326: mov rdi, rdx
    rdi = v9677;

    // 0x1814c9349: imul r8, r15
    r8 = v11121;

    // 0x1814c9350: mov r14, rax
    r14 = v11151;

    // 0x1814c93a9: mov r9, rdx
    r9 = v11247;

    // 0x1814c93ac: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9380;

    // 0x1814c93c0: mov r8, rcx
    r8 = v11259;

    // 0x1814c93c3: mov rbx, rcx
    rbx = v11259;

    // 0x1814c93c6: xor r8, rsi
    r8 = v11261;

    // 0x1814c93cd: mov rcx, r8
    rcx = v11274;

    // 0x1814c93d4: mov rdx, r8
    rdx = v11274;

    // 0x1814c93de: imul rdi, r15
    rdi = v11229;

    // 0x1814c93e5: mov rax, r9
    rax = v11307;

    // 0x1814c93f9: mov rdi, rbx
    rdi = v11265;

    // 0x1814c93fc: xor rdi, rsi
    rdi = v11328;

    // 0x1814c9403: mov rcx, rdi
    rcx = v11339;

    // 0x1814c940a: mov r9, rdi
    r9 = v11339;

    // 0x1814c941e: mov r10, rbx
    r10 = v11265;

    // 0x1814c9421: xor r10, r8
    r10 = v11368;

    // 0x1814c9428: mov rcx, r10
    rcx = v11379;

    // 0x1814c942f: mov r11, r10
    r11 = v11379;

    // 0x1814c9436: shr r11, cl
    r11 = v11394;

    // 0x1814c9468: mov r8, rbx
    r8 = v11265;

    // 0x1814c946b: xor r8, rdi
    r8 = v11446;

    // 0x1814c9472: mov rcx, r8
    rcx = v11468;

    // 0x1814c9479: mov r10, r8
    r10 = v11468;

    // 0x1814c94a4: mov r10, rbx
    r10 = v11265;

    // 0x1814c94a7: xor r10, r8
    r10 = v11524;

    // 0x1814c94ae: mov rcx, r10
    rcx = v11535;

    // 0x1814c94b5: mov r11, r10
    r11 = v11535;

    // 0x1814c94bc: shr r11, cl
    r11 = v11550;

    // 0x1814c94bf: or rdi, rsi
    rdi = v11439;

    // 0x1814c94e3: mov rdx, qword ptr [rbp - 8]
    rdx = v9140;

    // 0x1814c94e7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10812;

    // 0x1814c94f3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10882;

    // 0x1814c94ff: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10952;

    // 0x1814c950b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11022;

    // 0x1814c9547: or rcx, rdi
    rcx = v11564;

    // 0x1814c954e: mov rax, rsi
    rax = v11755;

    // 0x1814c955b: mov r8, r13
    r8 = v11257;

    // 0x1814c955e: xor r8, rdi
    r8 = v11759;

    // 0x1814c9565: mov rcx, r8
    rcx = v11770;

    // 0x1814c956c: mov rsi, r8
    rsi = v11770;

    // 0x1814c9583: mov r11, r13
    r11 = v11257;

    // 0x1814c9586: mov r9, r13
    r9 = v11257;

    // 0x1814c9589: xor r11, r10
    r11 = v11806;

    // 0x1814c9590: mov rcx, r11
    rcx = v11819;

    // 0x1814c9597: mov r8, r11
    r8 = v11819;

    // 0x1814c95b9: mov r10, r13
    r10 = v11257;

    // 0x1814c95bc: xor r10, rdi
    r10 = v11870;

    // 0x1814c95c3: mov rcx, r10
    rcx = v11881;

    // 0x1814c95ca: mov r11, r10
    r11 = v11881;

    // 0x1814c9605: mov r10, r13
    r10 = v11257;

    // 0x1814c9608: xor r10, rdi
    r10 = v11953;

    // 0x1814c960f: mov rcx, r10
    rcx = v11964;

    // 0x1814c9616: mov r11, r10
    r11 = v11964;

    // 0x1814c964a: mov r14, qword ptr [rbp - 0x18]
    r14 = v9328;

    // 0x1814c964e: mov r10, r14
    r10 = v12038;

    // 0x1814c9651: xor r10, r8
    r10 = t188;

    // 0x1814c9654: imul r10, r8
    r10 = t189;

    // 0x1814c9658: mov rcx, r10
    rcx = v12049;

    // 0x1814c965b: shr rcx, 0x3c
    rcx = t190;

    // 0x1814c965f: mov rsi, r10
    rsi = v12049;

    // 0x1814c9662: shr rsi, 0x20
    rsi = t191;

    // 0x1814c9666: shr rsi, cl
    rsi = t192;

    // 0x1814c9672: xor rsi, r10
    rsi = t193;

    // 0x1814c9675: imul rsi, r8
    rsi = t194;

    // 0x1814c9683: mov r10, r14
    r10 = v12038;

    // 0x1814c9686: xor r10, r8
    r10 = t195;

    // 0x1814c9689: imul r10, r8
    r10 = t196;

    // 0x1814c968d: mov rcx, r10
    rcx = v12118;

    // 0x1814c9690: shr rcx, 0x3c
    rcx = t197;

    // 0x1814c9694: mov rdi, r10
    rdi = v12118;

    // 0x1814c9697: shr rdi, 0x20
    rdi = t198;

    // 0x1814c969b: shr rdi, cl
    rdi = t199;

    // 0x1814c969e: xor rdi, r10
    rdi = t200;

    // 0x1814c96a1: imul rdi, r8
    rdi = t201;

    // 0x1814c96a5: xor rsi, rdi
    rsi = t202;

    // 0x1814c96b2: mov r10, r14
    r10 = v12038;

    // 0x1814c96b5: xor r10, r8
    r10 = t203;

    // 0x1814c96b8: imul r10, r8
    r10 = t204;

    // 0x1814c96bc: mov rcx, r10
    rcx = v12176;

    // 0x1814c96bf: shr rcx, 0x3c
    rcx = t205;

    // 0x1814c96c3: mov r11, r10
    r11 = v12176;

    // 0x1814c96c6: shr r11, 0x20
    r11 = t206;

    // 0x1814c96ca: shr r11, cl
    r11 = t207;

    // 0x1814c96d7: xor rcx, rsi
    rcx = t208;

    // 0x1814c96da: mov rsi, rcx
    rsi = v12207;

    // 0x1814c96e4: xor r11, r10
    r11 = t209;

    // 0x1814c96e7: imul r11, r8
    r11 = t210;

    // 0x1814c96eb: xor r11, rdi
    r11 = t211;

    // 0x1814c96f8: xor rcx, r11
    rcx = t212;

    // 0x1814c96fb: mov r10, rcx
    r10 = v12247;

    // 0x1814c9705: imul rdx, rax
    rdx = v11733;

    // 0x1814c9709: mov r12, qword ptr [rbp - 0x60]
    r12 = v9029;

    // 0x1814c9710: mov rax, qword ptr [rbp - 0x10]
    rax = v9078;

    // 0x1814c9727: mov r8, r13
    r8 = v12295;

    // 0x1814c972d: imul r8, rcx
    r8 = v12299;

    // 0x1814c9731: mov rcx, rsi
    rcx = v12214;

    // 0x1814c9734: or rcx, r10
    rcx = t213;

    // 0x1814c9737: sete bl
    rbx = t214;

    // 0x1814c9744: mov r10, r14
    r10 = v12038;

    // 0x1814c9747: xor r10, rsi
    r10 = t215;

    // 0x1814c974a: imul r10, rsi
    r10 = t216;

    // 0x1814c974e: mov rcx, r10
    rcx = v12333;

    // 0x1814c9751: shr rcx, 0x3c
    rcx = t217;

    // 0x1814c9755: mov r11, r10
    r11 = v12333;

    // 0x1814c9758: shr r11, 0x20
    r11 = t218;

    // 0x1814c975c: shr r11, cl
    r11 = t219;

    // 0x1814c975f: xor r11, r10
    r11 = t220;

    // 0x1814c9762: imul r11, rsi
    r11 = t221;

    // 0x1814c9766: and bl, al
    rbx = t222;

    // 0x1814c9768: xor r11, rdi
    r11 = t223;

    // 0x1814c9775: xor rcx, r11
    rcx = t224;

    // 0x1814c9785: sete r10b
    r10 = t225;

    // 0x1814c9789: movzx ecx, bl
    rcx = t226;

    // 0x1814c978c: and r10d, ecx
    r10 = t227;

    // 0x1814c978f: mov rsi, r10
    rsi = v12416;

    // 0x1814c97a0: mov r11, r14
    r11 = v12038;

    // 0x1814c97a3: xor r11, r10
    r11 = t228;

    // 0x1814c97a6: imul r11, r10
    r11 = t229;

    // 0x1814c97aa: mov rcx, r11
    rcx = v12447;

    // 0x1814c97ad: shr rcx, 0x3c
    rcx = t230;

    // 0x1814c97b1: mov rbx, r11
    rbx = v12447;

    // 0x1814c97b4: shr rbx, 0x20
    rbx = t231;

    // 0x1814c97b8: shr rbx, cl
    rbx = t232;

    // 0x1814c97bb: xor rbx, r11
    rbx = t233;

    // 0x1814c97be: imul rbx, r10
    rbx = t234;

    // 0x1814c97c2: xor rbx, rdi
    rbx = t235;

    // 0x1814c97cf: mov rcx, rbx
    rcx = v12487;

    // 0x1814c97d2: sub rcx, r8
    rcx = t236;

    // 0x1814c97df: add rbx, rcx
    rbx = t237;

    // 0x1814c97e2: imul rbx, rsi
    rbx = t238;

    // 0x1814c97e6: add rbx, r8
    rbx = t239;

    // 0x1814c97f3: sub r13, rbx
    r13 = t240;

    // 0x1814c97f6: imul r13, rax
    r13 = v12565;

    // 0x1814c9804: sub r14, rbx
    r14 = t241;

    // 0x1814c9807: sub r14, r13
    r14 = t242;

    // 0x1814c9814: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10353;

    // 0x1814c9818: xor rdi, rdx
    rdi = v12595;

    // 0x1814c981f: mov rcx, rdi
    rcx = v12606;

    // 0x1814c9826: mov r8, rdi
    r8 = v12606;

    // 0x1814c9842: mov rsi, qword ptr [rbp - 8]
    rsi = v9140;

    // 0x1814c9856: mov rdi, r8
    rdi = v12646;

    // 0x1814c9859: sub rdi, rbx
    rdi = t243;

    // 0x1814c985c: sub rdi, r13
    rdi = t244;

    // 0x1814c985f: sub rdi, r14
    rdi = v12702;

    // 0x1814c986c: mov r11, r9
    r11 = v11810;

    // 0x1814c986f: xor r11, r8
    r11 = v12718;

    // 0x1814c9876: mov rcx, r11
    rcx = v12729;

    // 0x1814c987d: mov rdx, r11
    rdx = v12729;

    // 0x1814c9891: add r10, rdi
    r10 = t245;

    // 0x1814c98a5: mov r8, r9
    r8 = v11810;

    // 0x1814c98a8: xor r8, rdi
    r8 = v12779;

    // 0x1814c98af: mov rcx, r8
    rcx = v12790;

    // 0x1814c98b6: mov r11, r8
    r11 = v12790;

    // 0x1814c98c7: mov r12, r15
    r12 = v10653;

    // 0x1814c98f8: mov r11, r9
    r11 = v11810;

    // 0x1814c98fb: mov rax, r9
    rax = v11810;

    // 0x1814c98fe: xor r11, r8
    r11 = v12880;

    // 0x1814c9905: mov rcx, r11
    rcx = v12893;

    // 0x1814c990c: mov r15, r11
    r15 = v12893;

    // 0x1814c9940: mov r11, rax
    r11 = v12884;

    // 0x1814c9943: mov rsi, rax
    rsi = v12884;

    // 0x1814c9946: xor r11, r9
    r11 = v12966;

    // 0x1814c994d: mov rcx, r11
    rcx = v12979;

    // 0x1814c9954: mov r15, r11
    r15 = v12979;

    // 0x1814c9984: xor rsi, r9
    rsi = v13045;

    // 0x1814c998b: mov rcx, rsi
    rcx = v13054;

    // 0x1814c9992: mov r15, rsi
    r15 = v13054;

    // 0x1814c99b2: mov rcx, r15
    rcx = v13108;

    // 0x1814c99b5: sub rcx, rbx
    rcx = t246;

    // 0x1814c99b8: sub rcx, r13
    rcx = t247;

    // 0x1814c99bb: sub rcx, r14
    rcx = v13136;

    // 0x1814c99be: sub rcx, r10
    rcx = v13144;

    // 0x1814c99cb: add rdx, rcx
    rdx = t248;

    // 0x1814c99ce: add rbx, qword ptr [rbp - 0xb0]
    rbx = t249;

    // 0x1814c99d5: add rbx, r13
    rbx = t250;

    // 0x1814c99d8: add rbx, r14
    rbx = v13178;

    // 0x1814c99db: add rbx, r10
    rbx = v13186;

    // 0x1814c99e8: add rsi, rbx
    rsi = t251;

    // 0x1814c99eb: mov rcx, rax
    rcx = v13090;

    // 0x1814c99f9: add rsi, rdx
    rsi = v13204;

    // 0x1814c9a03: mov r13, qword ptr [rbp - 0x60]
    r13 = v9029;

    // 0x1814c9a0c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9263;

    // 0x1814c9a10: mov r15, qword ptr [rbp - 0x20]
    r15 = v10353;

    // 0x1814c9a14: sub rdi, r15
    rdi = v13254;

    // 0x1814c9a26: mov r11, qword ptr [rbp - 0x58]
    r11 = v9108;

    // 0x1814c9a2a: or r10, r11
    r10 = v13286;

    // 0x1814c9a2d: mov rax, r10
    rax = v13288;

    // 0x1814c9a30: or rax, qword ptr [rbp - 0x68]
    rax = v12416;

    // 0x1814c9a34: mov rdx, rdi
    rdx = v13258;

    // 0x1814c9a37: mov r9, rdi
    r9 = v13258;

    // 0x1814c9a3a: imul rdx, rax
    rdx = t252;

    // 0x1814c9a3e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9328;

    // 0x1814c9a42: sub rdi, r15
    rdi = v13312;

    // 0x1814c9a49: sub rdi, rdx
    rdi = t253;

    // 0x1814c9a4c: mov r8, r9
    r8 = v13306;

    // 0x1814c9a4f: sub r8, rdx
    r8 = t254;

    // 0x1814c9a52: add rdx, r15
    rdx = v13308;

    // 0x1814c9a55: mov r14, qword ptr [rbp - 0x10]
    r14 = v12552;

    // 0x1814c9a59: imul rdi, r14
    rdi = v13333;

    // 0x1814c9a5d: add rdx, rdi
    rdx = t255;

    // 0x1814c9a60: sub r8, rdi
    r8 = t256;

    // 0x1814c9a63: or r12, rcx
    r12 = v13212;

    // 0x1814c9a66: mov rbx, r12
    rbx = v13381;

    // 0x1814c9a6d: mov r9, qword ptr [rbp - 0x48]
    r9 = v12675;

    // 0x1814c9a71: or rbx, r9
    rbx = v13401;

    // 0x1814c9a74: mov rcx, r8
    rcx = v13373;

    // 0x1814c9a7b: add rcx, rdx
    rcx = v13365;

    // 0x1814c9a8f: mov r15, r13
    r15 = v13248;

    // 0x1814c9a92: mov r8, qword ptr [rbp - 0x170]
    r8 = v9289;

    // 0x1814c9a99: sub rdi, r8
    rdi = t257;

    // 0x1814c9aa6: add rdx, rdi
    rdx = t258;

    // 0x1814c9aa9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12389;

    // 0x1814c9ab0: or rcx, qword ptr [rbp - 0xd8]
    rcx = t259;

    // 0x1814c9ab7: or rcx, qword ptr [rbp - 0xe0]
    rcx = t260;

    // 0x1814c9ad8: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10690;

    // 0x1814c9ae3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11620;

    // 0x1814c9aeb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11637;

    // 0x1814c9af3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11654;

    // 0x1814c9afb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11671;

    // 0x1814c9b03: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11686;

    // 0x1814c9b0e: setne sil
    rsi = t261;

    // 0x1814c9b12: or sil, r11b
    rsi = t261;

    // 0x1814c9b15: movzx ecx, sil
    rcx = t262;

    // 0x1814c9b19: mov r13, qword ptr [rbp - 0x90]
    r13 = v12277;

    // 0x1814c9b20: and ecx, r13d
    rcx = t263;

    // 0x1814c9b23: or rcx, r14
    rcx = t264;

    // 0x1814c9b2a: imul rdx, rcx
    rdx = t265;

    // 0x1814c9b2e: mov rsi, r8
    rsi = v13446;

    // 0x1814c9b31: add rsi, rdx
    rsi = t266;

    // 0x1814c9b3e: sub rcx, rsi
    rcx = t267;

    // 0x1814c9b45: mov r11, r9
    r11 = v13401;

    // 0x1814c9b48: add rsi, rcx
    rsi = v13663;

    // 0x1814c9b4b: add rcx, rdx
    rcx = v13657;

    // 0x1814c9b4e: neg rcx
    rcx = t268;

    // 0x1814c9b55: add rcx, rsi
    rcx = v13687;

    // 0x1814c9b6a: mov r14, qword ptr [rbp - 0x80]
    r14 = v9302;

    // 0x1814c9b6e: imul r9, r14
    r9 = t269;

    // 0x1814c9b72: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12078;

    // 0x1814c9b79: mov rdi, rcx
    rdi = v13744;

    // 0x1814c9b7c: imul rdi, r14
    rdi = v13738;

    // 0x1814c9b8a: mov rdx, rdi
    rdx = v13748;

    // 0x1814c9b8d: imul rdx, r8
    rdx = t270;

    // 0x1814c9b91: add rdx, r9
    rdx = t271;

    // 0x1814c9b94: imul rdi, rsi
    rdi = t272;

    // 0x1814c9ba9: imul rsi, r14
    rsi = t273;

    // 0x1814c9bb1: add r9, rsi
    r9 = t274;

    // 0x1814c9bbe: add rsi, r9
    rsi = t275;

    // 0x1814c9bc1: mov r9, r14
    r9 = v13738;

    // 0x1814c9bc4: imul r9, r8
    r9 = t276;

    // 0x1814c9bc8: add rsi, rdi
    rsi = t277;

    // 0x1814c9bcb: add r9, rdi
    r9 = t278;

    // 0x1814c9bce: mov rdi, rsi
    rdi = v13819;

    // 0x1814c9bd1: imul rdi, r13
    rdi = v13835;

    // 0x1814c9bd5: add rdx, rdi
    rdx = t279;

    // 0x1814c9bd8: sub r9, rdi
    r9 = t280;

    // 0x1814c9bdb: sub rsi, rdi
    rsi = t281;

    // 0x1814c9bde: mov rdi, r9
    rdi = v13849;

    // 0x1814c9be1: mov r8, qword ptr [rbp - 0x68]
    r8 = v12416;

    // 0x1814c9be5: imul rdi, r8
    rdi = t282;

    // 0x1814c9be9: add rdx, rdi
    rdx = t283;

    // 0x1814c9bec: sub rsi, rdi
    rsi = t284;

    // 0x1814c9bef: sub r9, rdi
    r9 = t285;

    // 0x1814c9bf2: mov r12, qword ptr [rbp - 0x10]
    r12 = v12552;

    // 0x1814c9bf6: imul rsi, r12
    rsi = v13881;

    // 0x1814c9bfa: add rdx, rsi
    rdx = t286;

    // 0x1814c9bfd: sub r9, rsi
    r9 = t287;

    // 0x1814c9c04: add r9, rdx
    r9 = v13903;

    // 0x1814c9c18: mov rdi, qword ptr [rbp - 0x180]
    rdi = v9315;

    // 0x1814c9c1f: sub rdi, rdx
    rdi = t288;

    // 0x1814c9c2c: add rsi, rdi
    rsi = t289;

    // 0x1814c9c2f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10242;

    // 0x1814c9c4e: or rax, rbx
    rax = v13403;

    // 0x1814c9c55: add rdi, rsi
    rdi = v13998;

    // 0x1814c9c5c: or r10, r11
    r10 = v13685;

    // 0x1814c9c5f: or r10, r8
    r10 = v13867;

    // 0x1814c9c62: or r10, r12
    r10 = t290;

    // 0x1814c9c65: mov r9, qword ptr [rbp - 8]
    r9 = v13381;

    // 0x1814c9c69: or r10, r9
    r10 = v14050;

    // 0x1814c9c6c: imul r10, qword ptr [rbp - 0x18]
    r10 = t291;

    // 0x1814c9c71: add r10, qword ptr [rbp - 0x20]
    r10 = v14066;

    // 0x1814c9c79: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9341;

    // 0x1814c9c80: mov rsi, qword ptr [rbp - 0x178]
    rsi = v9600;

    // 0x1814c9c87: sub rdx, rsi
    rdx = v14089;

    // 0x1814c9c8e: add rdx, rsi
    rdx = v14091;

    // 0x1814c9c98: mov rax, r13
    rax = v13629;

    // 0x1814c9c9b: or rax, r8
    rax = t292;

    // 0x1814c9c9e: or rax, rcx
    rax = t293;

    // 0x1814c9ca1: or rax, r12
    rax = t294;

    // 0x1814c9ca4: or rax, rbx
    rax = v14140;

    // 0x1814c9cb1: imul rdx, rax
    rdx = t295;

    // 0x1814c9cbf: add rax, rdx
    rax = t296;

    // 0x1814c9cc2: imul rax, qword ptr [rbp - 0x188]
    rax = t297;

    // 0x1814c9cea: add rdx, qword ptr [rbp - 0x190]
    rdx = t298;

    // 0x1814c9cf1: mov rsi, qword ptr [rbp - 0x198]
    rsi = v9048;

    // 0x1814c9cf8: or rsi, qword ptr [rbp - 0xc8]
    rsi = v14201;

    // 0x1814c9cff: or rsi, r9
    rsi = v14203;

    // 0x1814c9d02: imul rsi, rdx
    rsi = v14193;

    // 0x1814c9d13: add rcx, rsi
    rcx = t299;

    // 0x1814c9d1f: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9536;

    // 0x1814c9d26: mov rcx, r8
    rcx = v14252;

    // 0x1814c9d3a: mov r13, r9
    r13 = v14277;

    // 0x1814c9d4c: add r13, rax
    r13 = v14290;

    // 0x1814c9d56: mov r15, rdx
    r15 = v14313;

    // 0x1814c9d5d: add r15, r13
    r15 = v14305;

    // 0x1814c9da9: mov r10, r15
    r10 = v14384;

    // 0x1814c9db8: mov rax, qword ptr [rbp - 0x148]
    rax = v11191;

    // 0x1814c9dbf: mov r11, qword ptr [rbp - 0x120]
    r11 = v11701;

    // 0x1814c9e17: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9536;

    // 0x1814c9e74: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v9367;

    // 0x1814c9e7b: mov r8, qword ptr [rbp - 0x140]
    r8 = v11716;

    // 0x1814c9e93: mov r14, qword ptr [rbp - 0xe8]
    r14 = v13229;

    // 0x1814c9e9a: mov r12, qword ptr [rbp - 0x168]
    r12 = v8324;

    // 0x1814c9ea5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13416;

    // 0x1814c9eae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13715;

    // 0x1814c9eb7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v13923;

    // 0x1814c9ec3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v14017;

    // 0x1814c9ecf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14070;

    // 0x1814c9edb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14105;

    // 0x1814c9eea: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14170;

    // 0x1814c9ef6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14231;

    // 0x1814c9f1d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9380;

    // 0x1814c9f24: sub rbx, rdx
    rbx = v14929;

    // 0x1814c9f2a: imul rbx, qword ptr [rbp - 0x40]
    rbx = t300;

    // 0x1814c9f3d: sub rax, rdx
    rax = v14984;

    // 0x1814c9f40: sub rax, rbx
    rax = t301;

    // 0x1814c9f4d: add rcx, rax
    rcx = t302;

    // 0x1814c9f50: mov r15, qword ptr [rbp - 0x48]
    r15 = v12675;

    // 0x1814c9f58: add rcx, rbx
    rcx = v14978;

    // 0x1814c9f5b: add rdx, rcx
    rdx = v15023;

    // 0x1814c9f5e: neg rcx
    rcx = t303;

    // 0x1814c9f66: add rcx, rdx
    rcx = v15031;

    // 0x1814c9f7b: mov rdi, qword ptr [rbp - 0x150]
    rdi = v11265;

    // 0x1814c9f82: mov rdx, rdi
    rdx = v15072;

    // 0x1814c9f85: xor rdx, rax
    rdx = v15070;

    // 0x1814c9f8c: mov rcx, rdx
    rcx = v15083;

    // 0x1814c9f93: mov rsi, rdx
    rsi = v15083;

    // 0x1814c9fae: mov rdx, rdi
    rdx = v15072;

    // 0x1814c9fb1: xor rdx, rax
    rdx = v15123;

    // 0x1814c9fb8: mov rcx, rdx
    rcx = v15134;

    // 0x1814c9fbb: mov rdi, rdx
    rdi = v15134;

    // 0x1814c9fe0: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9014;

    // 0x1814c9ff7: mov r8, qword ptr [rbp - 0x98]
    r8 = v12078;

    // 0x1814c9ffe: imul rcx, r8
    rcx = v15202;

    // 0x1814ca002: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12487;

    // 0x1814ca009: sub rdx, rcx
    rdx = t304;

    // 0x1814ca016: add rax, rdx
    rax = t305;

    // 0x1814ca019: mov r13, qword ptr [rbp - 0x68]
    r13 = v12416;

    // 0x1814ca01d: imul rax, r13
    rax = t306;

    // 0x1814ca021: add rax, rcx
    rax = t307;

    // 0x1814ca02e: sub rcx, rax
    rcx = t308;

    // 0x1814ca035: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12646;

    // 0x1814ca03c: sub rdx, rax
    rdx = t309;

    // 0x1814ca03f: sub rdx, rcx
    rdx = v15266;

    // 0x1814ca042: mov rsi, rdx
    rsi = v15274;

    // 0x1814ca04f: add rdx, rsi
    rdx = t310;

    // 0x1814ca052: mov r10, qword ptr [rbp - 0xf0]
    r10 = v12832;

    // 0x1814ca05d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v13108;

    // 0x1814ca064: sub rsi, rax
    rsi = t311;

    // 0x1814ca067: sub rsi, rcx
    rsi = v15302;

    // 0x1814ca06a: sub rsi, rdx
    rsi = v15310;

    // 0x1814ca06d: mov r9, rsi
    r9 = v15318;

    // 0x1814ca07a: add rsi, r9
    rsi = t312;

    // 0x1814ca07d: add rax, rdi
    rax = t313;

    // 0x1814ca080: add rax, rcx
    rax = v15338;

    // 0x1814ca083: add rax, rdx
    rax = v15346;

    // 0x1814ca090: add rcx, rax
    rcx = t314;

    // 0x1814ca093: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v13090;

    // 0x1814ca09e: add rcx, rsi
    rcx = v15364;

    // 0x1814ca0a9: mov rcx, rdi
    rcx = v15190;

    // 0x1814ca0ac: mov r11, qword ptr [rbp - 0x78]
    r11 = v9276;

    // 0x1814ca0d9: imul rax, r8
    rax = v15438;

    // 0x1814ca0e7: imul rdi, r8
    rdi = v15444;

    // 0x1814ca0f9: imul rsi, qword ptr [rbp - 0x90]
    rsi = v15452;

    // 0x1814ca112: imul r8, r13
    r8 = t315;

    // 0x1814ca116: sub rdi, r8
    rdi = t316;

    // 0x1814ca119: add rcx, rdi
    rcx = t317;

    // 0x1814ca11c: imul rcx, qword ptr [rbp - 0x10]
    rcx = v15482;

    // 0x1814ca121: sub rdi, rcx
    rdi = t318;

    // 0x1814ca12e: add r9, rdi
    r9 = t319;

    // 0x1814ca135: sub rdi, r9
    rdi = v15494;

    // 0x1814ca138: add rdx, rdi
    rdx = t320;

    // 0x1814ca13f: sub rdi, rdx
    rdi = v15516;

    // 0x1814ca14c: add r10, rdi
    r10 = t321;

    // 0x1814ca159: add rax, r8
    rax = t322;

    // 0x1814ca15c: add rax, rcx
    rax = t323;

    // 0x1814ca15f: add rax, r9
    rax = v15582;

    // 0x1814ca162: add rax, rdx
    rax = v15590;

    // 0x1814ca165: add rax, r10
    rax = v15598;

    // 0x1814ca168: add rax, r14
    rax = t324;

    // 0x1814ca175: add rcx, rax
    rcx = t325;

    // 0x1814ca17f: pop rbp
    rbp = v8987;

    // 0x18039591e: mov rsp, r12
    rsp = v14802;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14815;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14828;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14841;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14854;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14867;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14880;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14893;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8596;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14906;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15051;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039592e: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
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
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001feebf = t347;
    *(uint8_t*)0x7fff001feebe = t348;
    *(uint8_t*)0x7fff001feebd = t349;
    *(uint8_t*)0x7fff001feebc = t350;
    *(uint8_t*)0x7fff001feebb = t351;
    *(uint8_t*)0x7fff001feeba = t352;
    *(uint8_t*)0x7fff001feeb9 = t353;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t354;
    *(uint8_t*)0x7fff001feec6 = t355;
    *(uint8_t*)0x7fff001feec5 = t356;
    *(uint8_t*)0x7fff001feec4 = t357;
    *(uint8_t*)0x7fff001feec3 = t358;
    *(uint8_t*)0x7fff001feec2 = t359;
    *(uint8_t*)0x7fff001feec1 = t360;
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
    *(uint8_t*)0x7fff001feee7 = t361;
    *(uint8_t*)0x7fff001feee6 = t362;
    *(uint8_t*)0x7fff001feee5 = t363;
    *(uint8_t*)0x7fff001feee4 = t364;
    *(uint8_t*)0x7fff001feee3 = t365;
    *(uint8_t*)0x7fff001feee2 = t366;
    *(uint8_t*)0x7fff001feee1 = t367;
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
    *(uint8_t*)0x7fff001feeff = t368;
    *(uint8_t*)0x7fff001feefe = t369;
    *(uint8_t*)0x7fff001feefd = t370;
    *(uint8_t*)0x7fff001feefc = t371;
    *(uint8_t*)0x7fff001feefb = t372;
    *(uint8_t*)0x7fff001feefa = t373;
    *(uint8_t*)0x7fff001feef9 = t374;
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
    *(uint8_t*)0x7fff001fef0f = t375;
    *(uint8_t*)0x7fff001fef0e = t376;
    *(uint8_t*)0x7fff001fef0d = t377;
    *(uint8_t*)0x7fff001fef0c = t378;
    *(uint8_t*)0x7fff001fef0b = t379;
    *(uint8_t*)0x7fff001fef0a = t380;
    *(uint8_t*)0x7fff001fef09 = t381;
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
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef7f = t396;
    *(uint8_t*)0x7fff001fef7e = t397;
    *(uint8_t*)0x7fff001fef7d = t398;
    *(uint8_t*)0x7fff001fef7c = t399;
    *(uint8_t*)0x7fff001fef7b = t400;
    *(uint8_t*)0x7fff001fef7a = t401;
    *(uint8_t*)0x7fff001fef79 = t402;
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
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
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

    // 0x1803fe21a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181206fd8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181206fe9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180761e21: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180761e4d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55bc37f290775f09;

    // 0x180761e53: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v2820;

    // 0x180761e66: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55bc37f290775f0a;

    // 0x180761e6f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2850;

    // 0x180761f19: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2865;

    // 0x180761f42: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3016;

    // 0x180761f84: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3172;

    // 0x180761f90: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t410;
    *(uint8_t*)0x7fff001fede6 = t411;
    *(uint8_t*)0x7fff001fede5 = t412;
    *(uint8_t*)0x7fff001fede4 = t413;
    *(uint8_t*)0x7fff001fede3 = t414;
    *(uint8_t*)0x7fff001fede2 = t415;
    *(uint8_t*)0x7fff001fede1 = t416;
    *(uint64_t*)0x7fff001fede0 = v3185;

    // 0x180761fa8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9296a8b190e9227;

    // 0x180761fab: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x180761fb7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v3237;

    // 0x180761fc0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t424;
    *(uint8_t*)0x7fff001fed26 = t425;
    *(uint8_t*)0x7fff001fed25 = t426;
    *(uint8_t*)0x7fff001fed24 = t427;
    *(uint8_t*)0x7fff001fed23 = t428;
    *(uint8_t*)0x7fff001fed22 = t429;
    *(uint8_t*)0x7fff001fed21 = t430;
    *(uint64_t*)0x7fff001fed20 = v3250;

    // 0x180761fd2: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3267;

    // 0x180761fe9: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3291;

    // 0x180761ff8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t431;
    *(uint8_t*)0x7fff001fed1e = t432;
    *(uint8_t*)0x7fff001fed1d = t433;
    *(uint8_t*)0x7fff001fed1c = t434;
    *(uint8_t*)0x7fff001fed1b = t435;
    *(uint8_t*)0x7fff001fed1a = t436;
    *(uint8_t*)0x7fff001fed19 = t437;
    *(uint64_t*)0x7fff001fed18 = v3310;

    // 0x180762007: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3323;

    // 0x180762013: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t438;
    *(uint8_t*)0x7fff001fed16 = t439;
    *(uint8_t*)0x7fff001fed15 = t440;
    *(uint8_t*)0x7fff001fed14 = t441;
    *(uint8_t*)0x7fff001fed13 = t442;
    *(uint8_t*)0x7fff001fed12 = t443;
    *(uint8_t*)0x7fff001fed11 = t444;
    *(uint64_t*)0x7fff001fed10 = v3336;

    // 0x18076202a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t445;
    *(uint8_t*)0x7fff001fed2e = t446;
    *(uint8_t*)0x7fff001fed2d = t447;
    *(uint8_t*)0x7fff001fed2c = t448;
    *(uint8_t*)0x7fff001fed2b = t449;
    *(uint8_t*)0x7fff001fed2a = t450;
    *(uint8_t*)0x7fff001fed29 = t451;
    *(uint64_t*)0x7fff001fed28 = v3351;

    // 0x180762069: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3399;

    // 0x18076217d: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180762184: cmp r9, r8
    *(bytes<0>*)<sym> = v3726;

    // 0x1807621ac: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1807621c3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3842;

    // 0x180762235: mov r10d, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x180762281: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t453;
    *(uint8_t*)0x7fff001fedd6 = t454;
    *(uint8_t*)0x7fff001fedd5 = t455;
    *(uint8_t*)0x7fff001fedd4 = t456;
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint64_t*)0x7fff001fedd0 = v3899;

    // 0x18076230f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4242;

    // 0x18076232e: movzx eax, r11b
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x180762332: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t462;
    *(uint8_t*)0x7fff001fee16 = t463;
    *(uint8_t*)0x7fff001fee15 = t464;
    *(uint8_t*)0x7fff001fee14 = t465;
    *(uint8_t*)0x7fff001fee13 = t466;
    *(uint8_t*)0x7fff001fee12 = t467;
    *(uint8_t*)0x7fff001fee11 = t468;
    *(uint64_t*)0x7fff001fee10 = v4300;

    // 0x180762371: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4383;

    // 0x180762399: cmp rcx, rax
    *(bytes<0>*)<sym> = v4417;

    // 0x18076240d: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v4520;

    // 0x180762446: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762477: cmp r10, rdi
    *(bytes<0>*)<sym> = v4808;

    // 0x180762495: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v4856;

    // 0x18076249c: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v4838;

    // 0x1807624aa: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4887;

    // 0x1807624bc: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4915;

    // 0x1807624ce: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4947;

    // 0x1807624d2: cmp rcx, r10
    *(bytes<0>*)<sym> = v4915;

    // 0x1807624db: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4975;

    // 0x1807625ec: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5315;

    // 0x180762615: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5358;

    // 0x18076261e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762640: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18076264c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762696: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807626a6: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807626f9: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t469;
    *(uint8_t*)0x7fff001fed76 = t470;
    *(uint8_t*)0x7fff001fed75 = t471;
    *(uint8_t*)0x7fff001fed74 = t472;
    *(uint8_t*)0x7fff001fed73 = t473;
    *(uint8_t*)0x7fff001fed72 = t474;
    *(uint8_t*)0x7fff001fed71 = t475;
    *(uint64_t*)0x7fff001fed70 = v5670;

    // 0x180762703: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t476;
    *(uint8_t*)0x7fff001fed6e = t477;
    *(uint8_t*)0x7fff001fed6d = t478;
    *(uint8_t*)0x7fff001fed6c = t479;
    *(uint8_t*)0x7fff001fed6b = t480;
    *(uint8_t*)0x7fff001fed6a = t481;
    *(uint8_t*)0x7fff001fed69 = t482;
    *(uint64_t*)0x7fff001fed68 = v5685;

    // 0x180762736: mov eax, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x18076281c: mov eax, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x180762822: movzx eax, al
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x180762860: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v6123;

    // 0x180762987: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6454;

    // 0x1807629f3: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6590;

    // 0x180762a09: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6628;

    // 0x180762a4c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6723;

    // 0x180762a5a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6740;

    // 0x180762a80: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180762a93: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6790;

    // 0x180762abc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762ac6: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6883;

    // 0x180762ae7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6967;

    // 0x180762af2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t487;
    *(uint8_t*)0x7fff001fedee = t488;
    *(uint8_t*)0x7fff001feded = t489;
    *(uint8_t*)0x7fff001fedec = t490;
    *(uint8_t*)0x7fff001fedeb = t491;
    *(uint8_t*)0x7fff001fedea = t492;
    *(uint8_t*)0x7fff001fede9 = t493;
    *(uint64_t*)0x7fff001fede8 = v6987;

    // 0x180762afa: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t494;
    *(uint8_t*)0x7fff001fedbe = t495;
    *(uint8_t*)0x7fff001fedbd = t496;
    *(uint8_t*)0x7fff001fedbc = t497;
    *(uint8_t*)0x7fff001fedbb = t498;
    *(uint8_t*)0x7fff001fedba = t499;
    *(uint8_t*)0x7fff001fedb9 = t500;
    *(uint64_t*)0x7fff001fedb8 = v7006;

    // 0x180762b2a: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762b31: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180762b5c: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762bab: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762bb4: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762bd1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t501;
    *(uint8_t*)0x7fff001fed86 = t502;
    *(uint8_t*)0x7fff001fed85 = t503;
    *(uint8_t*)0x7fff001fed84 = t504;
    *(uint8_t*)0x7fff001fed83 = t505;
    *(uint8_t*)0x7fff001fed82 = t506;
    *(uint8_t*)0x7fff001fed81 = t507;
    *(uint64_t*)0x7fff001fed80 = v7345;

    // 0x180762c11: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v7449;

    // 0x180762c18: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762c21: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180762c57: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762ca0: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762ca8: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180762d01: mov qword ptr [r10], rax
    *(uint64_t*)0x7fff001fee40 = v7830;

    // 0x180762d04: mov qword ptr [r10 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
    *(uint64_t*)0x7fff001fee78 = v7820;

    // 0x180762d62: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7947;

    // 0x180762d7a: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t515;
    *(uint8_t*)0x7fff001feebe = t516;
    *(uint8_t*)0x7fff001feebd = t517;
    *(uint8_t*)0x7fff001feebc = t518;
    *(uint8_t*)0x7fff001feebb = t519;
    *(uint8_t*)0x7fff001feeba = t520;
    *(uint8_t*)0x7fff001feeb9 = t521;
    *(uint64_t*)0x7fff001feeb8 = v7991;

    // 0x180762da0: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = v8032;

    // 0x180762de4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v8064;

    // 0x180762e7a: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t522;
    *(uint8_t*)0x7fff001feec6 = t523;
    *(uint8_t*)0x7fff001feec5 = t524;
    *(uint8_t*)0x7fff001feec4 = t525;
    *(uint8_t*)0x7fff001feec3 = t526;
    *(uint8_t*)0x7fff001feec2 = t527;
    *(uint8_t*)0x7fff001feec1 = t528;
    *(uint64_t*)0x7fff001feec0 = v8316;

    // 0x180762eee: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t529;
    *(uint8_t*)0x7fff001fef0e = t530;
    *(uint8_t*)0x7fff001fef0d = t531;
    *(uint8_t*)0x7fff001fef0c = t532;
    *(uint8_t*)0x7fff001fef0b = t533;
    *(uint8_t*)0x7fff001fef0a = t534;
    *(uint8_t*)0x7fff001fef09 = t535;
    *(uint64_t*)0x7fff001fef08 = v8513;

    // 0x180762f32: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v8596;

    // 0x180762f82: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8725;

    // 0x180762fd1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8802;

    // 0x1814c8c2d: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v8987;

    // 0x1814c8c3c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x71;
    *(uint8_t*)0x7fff001fed86 = 0xb4;
    *(uint8_t*)0x7fff001fed85 = 0xc5;
    *(uint8_t*)0x7fff001fed84 = 0xc3;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0x1a;
    *(uint8_t*)0x7fff001fed81 = 0xcf;
    *(uint64_t*)0x7fff001fed80 = v9014;

    // 0x1814c8c5f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8db2c1b3a2812e87;

    // 0x1814c8c65: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9048;

    // 0x1814c8c78: cmp r9, rax
    *(bytes<0>*)<sym> = 0x42bc005145d32ffc;

    // 0x1814c8c7e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9078;

    // 0x1814c8c8e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x42bc005145d32ffb;

    // 0x1814c8c97: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9108;

    // 0x1814c8ca7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8db2c1b3a2812e88;

    // 0x1814c8cb0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9140;

    // 0x1814c8d02: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v8324;

    // 0x1814c8d11: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t550;
    *(uint8_t*)0x7fff001feca6 = t551;
    *(uint8_t*)0x7fff001feca5 = t552;
    *(uint8_t*)0x7fff001feca4 = t553;
    *(uint8_t*)0x7fff001feca3 = t554;
    *(uint8_t*)0x7fff001feca2 = t555;
    *(uint8_t*)0x7fff001feca1 = t556;
    *(uint64_t*)0x7fff001feca0 = v9244;

    // 0x1814c8d1d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t557;
    *(uint8_t*)0x7fff001fedc6 = t558;
    *(uint8_t*)0x7fff001fedc5 = t559;
    *(uint8_t*)0x7fff001fedc4 = t560;
    *(uint8_t*)0x7fff001fedc3 = t561;
    *(uint8_t*)0x7fff001fedc2 = t562;
    *(uint8_t*)0x7fff001fedc1 = t563;
    *(uint64_t*)0x7fff001fedc0 = v9263;

    // 0x1814c8d26: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v9276;

    // 0x1814c8d2f: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t564;
    *(uint8_t*)0x7fff001fecc6 = t565;
    *(uint8_t*)0x7fff001fecc5 = t566;
    *(uint8_t*)0x7fff001fecc4 = t567;
    *(uint8_t*)0x7fff001fecc3 = t568;
    *(uint8_t*)0x7fff001fecc2 = t569;
    *(uint8_t*)0x7fff001fecc1 = t570;
    *(uint64_t*)0x7fff001fecc0 = v9289;

    // 0x1814c8d3e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t571;
    *(uint8_t*)0x7fff001fedb6 = t572;
    *(uint8_t*)0x7fff001fedb5 = t573;
    *(uint8_t*)0x7fff001fedb4 = t574;
    *(uint8_t*)0x7fff001fedb3 = t575;
    *(uint8_t*)0x7fff001fedb2 = t576;
    *(uint8_t*)0x7fff001fedb1 = t577;
    *(uint64_t*)0x7fff001fedb0 = v9302;

    // 0x1814c8d4a: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t578;
    *(uint8_t*)0x7fff001fecb6 = t579;
    *(uint8_t*)0x7fff001fecb5 = t580;
    *(uint8_t*)0x7fff001fecb4 = t581;
    *(uint8_t*)0x7fff001fecb3 = t582;
    *(uint8_t*)0x7fff001fecb2 = t583;
    *(uint8_t*)0x7fff001fecb1 = t584;
    *(uint64_t*)0x7fff001fecb0 = v9315;

    // 0x1814c8d59: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t585;
    *(uint8_t*)0x7fff001fee1e = t586;
    *(uint8_t*)0x7fff001fee1d = t587;
    *(uint8_t*)0x7fff001fee1c = t588;
    *(uint8_t*)0x7fff001fee1b = t589;
    *(uint8_t*)0x7fff001fee1a = t590;
    *(uint8_t*)0x7fff001fee19 = t591;
    *(uint64_t*)0x7fff001fee18 = v9328;

    // 0x1814c8d65: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t592;
    *(uint8_t*)0x7fff001fedae = t593;
    *(uint8_t*)0x7fff001fedad = t594;
    *(uint8_t*)0x7fff001fedac = t595;
    *(uint8_t*)0x7fff001fedab = t596;
    *(uint8_t*)0x7fff001fedaa = t597;
    *(uint8_t*)0x7fff001feda9 = t598;
    *(uint64_t*)0x7fff001feda8 = v9341;

    // 0x1814c8d74: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t599;
    *(uint8_t*)0x7fff001fecae = t600;
    *(uint8_t*)0x7fff001fecad = t601;
    *(uint8_t*)0x7fff001fecac = t602;
    *(uint8_t*)0x7fff001fecab = t603;
    *(uint8_t*)0x7fff001fecaa = t604;
    *(uint8_t*)0x7fff001feca9 = t605;
    *(uint64_t*)0x7fff001feca8 = v9354;

    // 0x1814c8d83: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v9367;

    // 0x1814c8d92: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9380;

    // 0x1814c8dc5: cmp edx, edi
    *(bytes<0>*)<sym> = 0x20;

    // 0x1814c8ddc: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c8e08: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9536;

    // 0x1814c8e46: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9600;

    // 0x1814c8e9c: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v9027;

    // 0x1814c8fb5: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c8fc8: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c8fec: cmp r11d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c8ffa: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c904a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10242;

    // 0x1814c911e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10353;

    // 0x1814c9147: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v10451;

    // 0x1814c919c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c91c1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10690;

    // 0x1814c91e4: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x89;
    *(uint8_t*)0x7fff001fed06 = 0x1d;
    *(uint8_t*)0x7fff001fed05 = 0x50;
    *(uint8_t*)0x7fff001fed04 = 0xa8;
    *(uint8_t*)0x7fff001fed03 = 0xa4;
    *(uint8_t*)0x7fff001fed02 = 0xd4;
    *(uint8_t*)0x7fff001fed01 = 0x40;
    *(uint64_t*)0x7fff001fed00 = v10723;

    // 0x1814c91ef: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10742;

    // 0x1814c922d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10812;

    // 0x1814c9268: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10882;

    // 0x1814c92a3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10952;

    // 0x1814c92de: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11022;

    // 0x1814c935d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x76;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0xef;
    *(uint8_t*)0x7fff001fedd4 = 0x5b;
    *(uint8_t*)0x7fff001fedd3 = 0xeb;
    *(uint8_t*)0x7fff001fedd2 = 0x81;
    *(uint8_t*)0x7fff001fedd1 = 0x17;
    *(uint64_t*)0x7fff001fedd0 = v9029;

    // 0x1814c9375: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x79;
    *(uint8_t*)0x7fff001fecee = 0x64;
    *(uint8_t*)0x7fff001feced = 0xaf;
    *(uint8_t*)0x7fff001fecec = 0x2c;
    *(uint8_t*)0x7fff001feceb = 0x15;
    *(uint8_t*)0x7fff001fecea = 0x69;
    *(uint8_t*)0x7fff001fece9 = 0xf1;
    *(uint64_t*)0x7fff001fece8 = v11191;

    // 0x1814c9461: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11265;

    // 0x1814c94cc: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x75;
    *(uint8_t*)0x7fff001fecde = 0x5c;
    *(uint8_t*)0x7fff001fecdd = 0x1e;
    *(uint8_t*)0x7fff001fecdc = 0x8e;
    *(uint8_t*)0x7fff001fecdb = 0x94;
    *(uint8_t*)0x7fff001fecda = 0xba;
    *(uint8_t*)0x7fff001fecd9 = 0x51;
    *(uint64_t*)0x7fff001fecd8 = v11582;

    // 0x1814c94ef: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11620;

    // 0x1814c94fb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11637;

    // 0x1814c9507: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v11654;

    // 0x1814c9513: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v11671;

    // 0x1814c951b: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11686;

    // 0x1814c9526: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11701;

    // 0x1814c9531: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11716;

    // 0x1814c966b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12078;

    // 0x1814c96dd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t606;
    *(uint8_t*)0x7fff001fed5e = t607;
    *(uint8_t*)0x7fff001fed5d = t608;
    *(uint8_t*)0x7fff001fed5c = t609;
    *(uint8_t*)0x7fff001fed5b = t610;
    *(uint8_t*)0x7fff001fed5a = t611;
    *(uint8_t*)0x7fff001fed59 = t612;
    *(uint64_t*)0x7fff001fed58 = v12207;

    // 0x1814c96fe: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t613;
    *(uint8_t*)0x7fff001fed56 = t614;
    *(uint8_t*)0x7fff001fed55 = t615;
    *(uint8_t*)0x7fff001fed54 = t616;
    *(uint8_t*)0x7fff001fed53 = t617;
    *(uint8_t*)0x7fff001fed52 = t618;
    *(uint8_t*)0x7fff001fed51 = t619;
    *(uint64_t*)0x7fff001fed50 = v12247;

    // 0x1814c9716: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12277;

    // 0x1814c9778: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t620;
    *(uint8_t*)0x7fff001fed66 = t621;
    *(uint8_t*)0x7fff001fed65 = t622;
    *(uint8_t*)0x7fff001fed64 = t623;
    *(uint8_t*)0x7fff001fed63 = t624;
    *(uint8_t*)0x7fff001fed62 = t625;
    *(uint8_t*)0x7fff001fed61 = t626;
    *(uint64_t*)0x7fff001fed60 = v12389;

    // 0x1814c9789: movzx ecx, bl
    *(bytes<0>*)<sym> = t627;
    *(bytes<0>*)<sym> = t628;

    // 0x1814c978c: and r10d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x1814c9792: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t630;
    *(uint8_t*)0x7fff001fedce = t631;
    *(uint8_t*)0x7fff001fedcd = t632;
    *(uint8_t*)0x7fff001fedcc = t633;
    *(uint8_t*)0x7fff001fedcb = t634;
    *(uint8_t*)0x7fff001fedca = t635;
    *(uint8_t*)0x7fff001fedc9 = t636;
    *(uint64_t*)0x7fff001fedc8 = v12416;

    // 0x1814c97c5: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t637;
    *(uint8_t*)0x7fff001fed1e = t638;
    *(uint8_t*)0x7fff001fed1d = t639;
    *(uint8_t*)0x7fff001fed1c = t640;
    *(uint8_t*)0x7fff001fed1b = t641;
    *(uint8_t*)0x7fff001fed1a = t642;
    *(uint8_t*)0x7fff001fed19 = t643;
    *(uint64_t*)0x7fff001fed18 = v12487;

    // 0x1814c97ef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12552;

    // 0x1814c983b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xc6;
    *(uint8_t*)0x7fff001fed26 = 0x99;
    *(uint8_t*)0x7fff001fed25 = 0xef;
    *(uint8_t*)0x7fff001fed24 = 0xdf;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0x3b;
    *(uint8_t*)0x7fff001fed21 = 0x54;
    *(uint64_t*)0x7fff001fed20 = v12646;

    // 0x1814c984e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12675;

    // 0x1814c98d1: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12832;

    // 0x1814c98e7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe7574c3e136297a5;

    // 0x1814c992f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7bf71a89a5dc2111;

    // 0x1814c9974: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7aa09d78dc2e27c3;

    // 0x1814c99ab: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x69;
    *(uint8_t*)0x7fff001fed2e = 0xde;
    *(uint8_t*)0x7fff001fed2d = 0x89;
    *(uint8_t*)0x7fff001fed2c = 0x74;
    *(uint8_t*)0x7fff001fed2b = 0x6b;
    *(uint8_t*)0x7fff001fed2a = 0xb;
    *(uint8_t*)0x7fff001fed29 = 0x78;
    *(uint64_t*)0x7fff001fed28 = v13108;

    // 0x1814c99ee: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13090;

    // 0x1814c99fc: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t644;
    *(uint8_t*)0x7fff001fed4e = t645;
    *(uint8_t*)0x7fff001fed4d = t646;
    *(uint8_t*)0x7fff001fed4c = t647;
    *(uint8_t*)0x7fff001fed4b = t648;
    *(uint8_t*)0x7fff001fed4a = t649;
    *(uint8_t*)0x7fff001fed49 = t650;
    *(uint64_t*)0x7fff001fed48 = v13229;

    // 0x1814c9a1f: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13268;

    // 0x1814c9a45: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t651;
    *(uint8_t*)0x7fff001fee1e = t652;
    *(uint8_t*)0x7fff001fee1d = t653;
    *(uint8_t*)0x7fff001fee1c = t654;
    *(uint8_t*)0x7fff001fee1b = t655;
    *(uint8_t*)0x7fff001fee1a = t656;
    *(uint8_t*)0x7fff001fee19 = t657;
    *(uint64_t*)0x7fff001fee18 = v13314;

    // 0x1814c9a69: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13381;

    // 0x1814c9a7e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t658;
    *(uint8_t*)0x7fff001fedc6 = t659;
    *(uint8_t*)0x7fff001fedc5 = t660;
    *(uint8_t*)0x7fff001fedc4 = t661;
    *(uint8_t*)0x7fff001fedc3 = t662;
    *(uint8_t*)0x7fff001fedc2 = t663;
    *(uint8_t*)0x7fff001fedc1 = t664;
    *(uint64_t*)0x7fff001fedc0 = v13416;

    // 0x1814c9b0a: movups xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x891d50a8a4d440b8;

    // 0x1814c9b15: movzx ecx, sil
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x1814c9b20: and ecx, r13d
    *(bytes<0>*)<sym> = t667;

    // 0x1814c9b26: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t668;
    *(uint8_t*)0x7fff001fedf6 = t669;
    *(uint8_t*)0x7fff001fedf5 = t670;
    *(uint8_t*)0x7fff001fedf4 = t671;
    *(uint8_t*)0x7fff001fedf3 = t672;
    *(uint8_t*)0x7fff001fedf2 = t673;
    *(uint8_t*)0x7fff001fedf1 = t674;
    *(uint64_t*)0x7fff001fedf0 = v13639;

    // 0x1814c9b58: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t675;
    *(uint8_t*)0x7fff001fedfe = t676;
    *(uint8_t*)0x7fff001fedfd = t677;
    *(uint8_t*)0x7fff001fedfc = t678;
    *(uint8_t*)0x7fff001fedfb = t679;
    *(uint8_t*)0x7fff001fedfa = t680;
    *(uint8_t*)0x7fff001fedf9 = t681;
    *(uint64_t*)0x7fff001fedf8 = v13715;

    // 0x1814c9c07: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t682;
    *(uint8_t*)0x7fff001fedb6 = t683;
    *(uint8_t*)0x7fff001fedb5 = t684;
    *(uint8_t*)0x7fff001fedb4 = t685;
    *(uint8_t*)0x7fff001fedb3 = t686;
    *(uint8_t*)0x7fff001fedb2 = t687;
    *(uint8_t*)0x7fff001fedb1 = t688;
    *(uint64_t*)0x7fff001fedb0 = v13923;

    // 0x1814c9c58: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x64;
    *(uint8_t*)0x7fff001fee06 = 0xb8;
    *(uint8_t*)0x7fff001fee05 = 0x7d;
    *(uint8_t*)0x7fff001fee04 = 0xe9;
    *(uint8_t*)0x7fff001fee03 = 0xd0;
    *(uint8_t*)0x7fff001fee02 = 0x78;
    *(uint8_t*)0x7fff001fee01 = 0x42;
    *(uint64_t*)0x7fff001fee00 = v14017;

    // 0x1814c9c75: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t689;
    *(uint8_t*)0x7fff001fee1e = t690;
    *(uint8_t*)0x7fff001fee1d = t691;
    *(uint8_t*)0x7fff001fee1c = t692;
    *(uint8_t*)0x7fff001fee1b = t693;
    *(uint8_t*)0x7fff001fee1a = t694;
    *(uint8_t*)0x7fff001fee19 = t695;
    *(uint64_t*)0x7fff001fee18 = v14070;

    // 0x1814c9c91: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14105;

    // 0x1814c9cca: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t696;
    *(uint8_t*)0x7fff001fee0e = t697;
    *(uint8_t*)0x7fff001fee0d = t698;
    *(uint8_t*)0x7fff001fee0c = t699;
    *(uint8_t*)0x7fff001fee0b = t700;
    *(uint8_t*)0x7fff001fee0a = t701;
    *(uint8_t*)0x7fff001fee09 = t702;
    *(uint64_t*)0x7fff001fee08 = v14170;

    // 0x1814c9d16: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t703;
    *(uint8_t*)0x7fff001fee16 = t704;
    *(uint8_t*)0x7fff001fee15 = t705;
    *(uint8_t*)0x7fff001fee14 = t706;
    *(uint8_t*)0x7fff001fee13 = t707;
    *(uint8_t*)0x7fff001fee12 = t708;
    *(uint8_t*)0x7fff001fee11 = t709;
    *(uint64_t*)0x7fff001fee10 = v14231;

    // 0x1814c9d48: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14290;

    // 0x1814c9db2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xaf87bd41;

    // 0x1814c9dcd: mov qword ptr [r11 + r12], rax
    *(uint64_t*)0x7fff001fed70 = v14449;

    // 0x1814c9dd1: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xf02bce25;

    // 0x1814c9df2: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xdfaf7bb6;

    // 0x1814c9e10: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xb68f042d;

    // 0x1814c9e4b: cmp qword ptr [rbp - 0x58], r13
    *(bytes<0>*)<sym> = v14290;

    // 0x1814c9e56: cmp r13, r15
    *(bytes<0>*)<sym> = v14336;

    // 0x1814c9e62: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7f7eee59;

    // 0x1814c9e6e: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xff7eee59;

    // 0x1814c9e89: mov qword ptr [r8 + r9], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v14768;

    // 0x1814c9e90: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x30488cf8;

    // 0x1814c9ea1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t710;
    *(uint8_t*)0x7fff001fee46 = t711;
    *(uint8_t*)0x7fff001fee45 = t712;
    *(uint8_t*)0x7fff001fee44 = t713;
    *(uint8_t*)0x7fff001fee43 = t714;
    *(uint8_t*)0x7fff001fee42 = t715;
    *(uint8_t*)0x7fff001fee41 = t716;
    *(uint64_t*)0x7fff001fee40 = v14800;

    // 0x1814c9ea9: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t717;
    *(uint8_t*)0x7fff001fee7e = t718;
    *(uint8_t*)0x7fff001fee7d = t719;
    *(uint8_t*)0x7fff001fee7c = t720;
    *(uint8_t*)0x7fff001fee7b = t721;
    *(uint8_t*)0x7fff001fee7a = t722;
    *(uint8_t*)0x7fff001fee79 = t723;
    *(uint64_t*)0x7fff001fee78 = v14815;

    // 0x1814c9eb2: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t724;
    *(uint8_t*)0x7fff001feebe = t725;
    *(uint8_t*)0x7fff001feebd = t726;
    *(uint8_t*)0x7fff001feebc = t727;
    *(uint8_t*)0x7fff001feebb = t728;
    *(uint8_t*)0x7fff001feeba = t729;
    *(uint8_t*)0x7fff001feeb9 = t730;
    *(uint64_t*)0x7fff001feeb8 = v14828;

    // 0x1814c9ebb: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t731;
    *(uint8_t*)0x7fff001feec6 = t732;
    *(uint8_t*)0x7fff001feec5 = t733;
    *(uint8_t*)0x7fff001feec4 = t734;
    *(uint8_t*)0x7fff001feec3 = t735;
    *(uint8_t*)0x7fff001feec2 = t736;
    *(uint8_t*)0x7fff001feec1 = t737;
    *(uint64_t*)0x7fff001feec0 = v14841;

    // 0x1814c9ec7: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = 0x64;
    *(uint8_t*)0x7fff001feee6 = 0xb8;
    *(uint8_t*)0x7fff001feee5 = 0x7d;
    *(uint8_t*)0x7fff001feee4 = 0xe9;
    *(uint8_t*)0x7fff001feee3 = 0xd0;
    *(uint8_t*)0x7fff001feee2 = 0x78;
    *(uint8_t*)0x7fff001feee1 = 0x42;
    *(uint64_t*)0x7fff001feee0 = v14854;

    // 0x1814c9ed3: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t738;
    *(uint8_t*)0x7fff001feefe = t739;
    *(uint8_t*)0x7fff001feefd = t740;
    *(uint8_t*)0x7fff001feefc = t741;
    *(uint8_t*)0x7fff001feefb = t742;
    *(uint8_t*)0x7fff001feefa = t743;
    *(uint8_t*)0x7fff001feef9 = t744;
    *(uint64_t*)0x7fff001feef8 = v14867;

    // 0x1814c9ee2: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14880;

    // 0x1814c9eee: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t745;
    *(uint8_t*)0x7fff001fef36 = t746;
    *(uint8_t*)0x7fff001fef35 = t747;
    *(uint8_t*)0x7fff001fef34 = t748;
    *(uint8_t*)0x7fff001fef33 = t749;
    *(uint8_t*)0x7fff001fef32 = t750;
    *(uint8_t*)0x7fff001fef31 = t751;
    *(uint64_t*)0x7fff001fef30 = v14893;

    // 0x1814c9efa: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t752;
    *(uint8_t*)0x7fff001fef7e = t753;
    *(uint8_t*)0x7fff001fef7d = t754;
    *(uint8_t*)0x7fff001fef7c = t755;
    *(uint8_t*)0x7fff001fef7b = t756;
    *(uint8_t*)0x7fff001fef7a = t757;
    *(uint8_t*)0x7fff001fef79 = t758;
    *(uint64_t*)0x7fff001fef78 = v14906;

    // 0x1814c9f69: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t759;
    *(uint8_t*)0x7fff001fefb6 = t760;
    *(uint8_t*)0x7fff001fefb5 = t761;
    *(uint8_t*)0x7fff001fefb4 = t762;
    *(uint8_t*)0x7fff001fefb3 = t763;
    *(uint8_t*)0x7fff001fefb2 = t764;
    *(uint8_t*)0x7fff001fefb1 = t765;
    *(uint64_t*)0x7fff001fefb0 = v15051;

    // 0x1814ca0a1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t766;
    *(uint8_t*)0x7fff001fefde = t767;
    *(uint8_t*)0x7fff001fefdd = t768;
    *(uint8_t*)0x7fff001fefdc = t769;
    *(uint8_t*)0x7fff001fefdb = t770;
    *(uint8_t*)0x7fff001fefda = t771;
    *(uint8_t*)0x7fff001fefd9 = t772;
    *(uint64_t*)0x7fff001fefd8 = v15378;

    // 0x1814ca0c7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0xdd;
    *(uint64_t*)0x7fff001fefe0 = v15419;

    // 0x180395921: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x180395926;

    // 0x18039592e: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x180395930;

    // 0x7c9c3b9220538c9a: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t773;
    *(uint8_t*)0x7c9c3b9220538c9a = t773;

    // 0x7c9c3b9220538c9c: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t774;
    *(uint8_t*)0x7c9c3b9220538c9a = t774;

    // 0x7c9c3b9220538c9e: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t775;
    *(uint8_t*)0x7c9c3b9220538c9a = t775;

    // 0x7c9c3b9220538ca0: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t776;
    *(uint8_t*)0x7c9c3b9220538c9a = t776;

    // 0x7c9c3b9220538ca2: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t777;
    *(uint8_t*)0x7c9c3b9220538c9a = t777;

    // 0x7c9c3b9220538ca4: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t778;
    *(uint8_t*)0x7c9c3b9220538c9a = t778;

    // 0x7c9c3b9220538ca6: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t779;
    *(uint8_t*)0x7c9c3b9220538c9a = t779;

    // 0x7c9c3b9220538ca8: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t780;
    *(uint8_t*)0x7c9c3b9220538c9a = t780;

    // 0x7c9c3b9220538caa: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t781;
    *(uint8_t*)0x7c9c3b9220538c9a = t781;

    // 0x7c9c3b9220538cac: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t782;
    *(uint8_t*)0x7c9c3b9220538c9a = t782;

    // 0x7c9c3b9220538cae: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t783;
    *(uint8_t*)0x7c9c3b9220538c9a = t783;

    // 0x7c9c3b9220538cb0: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t784;
    *(uint8_t*)0x7c9c3b9220538c9a = t784;

    // 0x7c9c3b9220538cb2: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t785;
    *(uint8_t*)0x7c9c3b9220538c9a = t785;

    // 0x7c9c3b9220538cb4: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t786;
    *(uint8_t*)0x7c9c3b9220538c9a = t786;

    // 0x7c9c3b9220538cb6: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t787;
    *(uint8_t*)0x7c9c3b9220538c9a = t787;

    // 0x7c9c3b9220538cb8: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t788;
    *(uint8_t*)0x7c9c3b9220538c9a = t788;

    // 0x7c9c3b9220538cba: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t789;
    *(uint8_t*)0x7c9c3b9220538c9a = t789;

    // 0x7c9c3b9220538cbc: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t790;
    *(uint8_t*)0x7c9c3b9220538c9a = t790;

    // 0x7c9c3b9220538cbe: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t791;
    *(uint8_t*)0x7c9c3b9220538c9a = t791;

    // 0x7c9c3b9220538cc0: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t792;
    *(uint8_t*)0x7c9c3b9220538c9a = t792;

    // 0x7c9c3b9220538cc2: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t793;
    *(uint8_t*)0x7c9c3b9220538c9a = t793;

    // 0x7c9c3b9220538cc4: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t794;
    *(uint8_t*)0x7c9c3b9220538c9a = t794;

    // 0x7c9c3b9220538cc6: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t795;
    *(uint8_t*)0x7c9c3b9220538c9a = t795;

    // 0x7c9c3b9220538cc8: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t796;
    *(uint8_t*)0x7c9c3b9220538c9a = t796;

    // 0x7c9c3b9220538cca: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t797;
    *(uint8_t*)0x7c9c3b9220538c9a = t797;

    // 0x7c9c3b9220538ccc: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t798;
    *(uint8_t*)0x7c9c3b9220538c9a = t798;

    // 0x7c9c3b9220538cce: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t799;
    *(uint8_t*)0x7c9c3b9220538c9a = t799;

    // 0x7c9c3b9220538cd0: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t800;
    *(uint8_t*)0x7c9c3b9220538c9a = t800;

    // 0x7c9c3b9220538cd2: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t801;
    *(uint8_t*)0x7c9c3b9220538c9a = t801;

    // 0x7c9c3b9220538cd4: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t802;
    *(uint8_t*)0x7c9c3b9220538c9a = t802;

    // 0x7c9c3b9220538cd6: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t803;
    *(uint8_t*)0x7c9c3b9220538c9a = t803;

    // 0x7c9c3b9220538cd8: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t804;
    *(uint8_t*)0x7c9c3b9220538c9a = t804;

    // 0x7c9c3b9220538cda: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t805;
    *(uint8_t*)0x7c9c3b9220538c9a = t805;

    // 0x7c9c3b9220538cdc: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t806;
    *(uint8_t*)0x7c9c3b9220538c9a = t806;

    // 0x7c9c3b9220538cde: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t807;
    *(uint8_t*)0x7c9c3b9220538c9a = t807;

    // 0x7c9c3b9220538ce0: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t808;
    *(uint8_t*)0x7c9c3b9220538c9a = t808;

    // 0x7c9c3b9220538ce2: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t809;
    *(uint8_t*)0x7c9c3b9220538c9a = t809;

    // 0x7c9c3b9220538ce4: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t810;
    *(uint8_t*)0x7c9c3b9220538c9a = t810;

    // 0x7c9c3b9220538ce6: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t811;
    *(uint8_t*)0x7c9c3b9220538c9a = t811;

    // 0x7c9c3b9220538ce8: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t812;
    *(uint8_t*)0x7c9c3b9220538c9a = t812;

    // 0x7c9c3b9220538cea: add byte ptr [rax], al
    *(uint8_t*)0x7c9c3b9220538c9a = t813;
    *(uint8_t*)0x7c9c3b9220538c9a = t813;
```
