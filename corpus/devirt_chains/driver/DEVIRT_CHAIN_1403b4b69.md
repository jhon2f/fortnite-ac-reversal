# Devirtualized pseudocode — chain driver_1403b4b69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b4b69` |
| seed | `0x772e20e9194207eb` |
| insns_emulated | `2144` |
| expected_insns | `2083` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14039397d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1897 |
| raw mem_writes | 2159 |
| stmts after lifting | 4056 |
| constant-only writes before fold | 2425 |
| constant-only writes after fold  | 2425 |
| byte-stores coalesced | 203 |
| stmts killed by DCE | 1285 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff2d0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = (v2882 * v2792)
    t4 = (v2901 ^ v2899)
    t5 = (v2916 * v2899)
    t6 = (v2927 >> 0x3c)
    t7 = (v2936 >> 0x20)
    t8 = (v2938 >> (zext<64>(extract<7:0>(v2929)) & 0x3f))
    t9 = zext<?>(v2952)
   t10 = zext<?>(v2960)
   t11 = (v2967 ^ v2965)
   t12 = (v2969 * v2965)
   t13 = (v2980 >> 0x3c)
   t14 = (v2989 >> 0x20)
   t15 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
   t16 = zext<?>(v3005)
   t17 = zext<?>(v3013)
   t18 = zext<?>(v3031)
   t19 = concat(extract<63:8>(v3039), (extract<7:0>(v3031) ^ 0xe5))
   t20 = concat(extract<63:8>(v3039), ((extract<7:0>(v3031) ^ 0xe5) + 0x30))
   t21 = zext<?>(v3056)
   t22 = zext<?>(v3074)
   t23 = concat(extract<63:8>(v3032), (extract<7:0>(v3031) ^ 0xad))
   t24 = concat(extract<63:8>(v3032), ((extract<7:0>(v3031) ^ 0xad) + 0x72))
   t25 = zext<?>(v3097)
   t26 = zext<?>(v3107)
   t27 = zext<?>(v3110)
   t28 = zext<?>(v3118)
   t29 = zext<?>(v3137)
   t30 = concat(extract<63:8>(v3138), 0x0)
   t31 = (v3153 * v3119)
   t32 = (v3269 - v3219)
   t33 = (v3271 + v3262)
   t34 = (v3287 + v3279)
   t35 = (v3359 - v3219)
   t36 = (v3369 - v3355)
   t37 = (v3355 + v3219)
   t38 = (v3422 - v3415)
   t39 = (v3432 + v3424)
   t40 = (v3415 + v3219)
   t41 = (v3446 + v3442)
   t42 = (v3361 - v3501)
   t43 = (v3516 + v3508)
   t44 = (v3501 + v3219)
   t45 = (v3541 + v3526)
   t46 = (v3757 * v2792)
   t47 = zext<?>(v3763)
   t48 = zext<?>(v3766)
   t49 = (v3803 >> 0x19)
   t50 = concat(0x0, (((~(v3821) & ~(v3825)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3829)
   t52 = (v3832 << 0x19)
   t53 = (v3767 | v3842)
   t54 = zext<?>(v3856)
   t55 = (v3871 >> 0x32)
   t56 = zext<?>(v3880)
   t57 = concat(0x0, (((~(v3909) & ~(v3913)) == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, ((v3929 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3933)
   t60 = zext<?>(v3941)
   t61 = zext<?>(v3949)
   t62 = (v3950 << 0x32)
   t63 = (v3849 & v3965)
   t64 = (v3967 - v3974)
   t65 = (v3976 + v3958)
   t66 = zext<?>(v4102)
   t67 = zext<?>(v4105)
   t68 = concat(0x0, (((~(v4153) & ~(v4157)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4161)
   t70 = zext<?>(v4178)
   t71 = (v4170 << 0x19)
   t72 = (v4106 | v4186)
   t73 = zext<?>(v4209)
   t74 = concat(0x0, (((~(v4227) & ~(v4231)) == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((v4247 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4251)
   t77 = zext<?>(v4259)
   t78 = zext<?>(v4267)
   t79 = (v4193 & v3965)
   t80 = (v4268 << 0x32)
   t81 = (v4276 - v4085)
   t82 = (v4290 + v4283)
   t83 = zext<?>(v4312)
   t84 = zext<?>(v4320)
   t85 = zext<?>(v4327)
   t86 = zext<?>(v4336)
   t87 = zext<?>(v4353)
   t88 = zext<?>(v4361)
   t89 = zext<?>(v4369)
   t90 = zext<?>(v4401)
   t91 = zext<?>(v4409)
   t92 = zext<?>(v4412)
   t93 = zext<?>(v4422)
   t94 = concat(0x0, (((~(v4439) & ~(v4443)) == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (((~(v4456) & ~(v4460)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4464)
   t97 = zext<?>(v4475)
   t98 = zext<?>(v4483)
   t99 = zext<?>(v4492)
  t100 = zext<?>(v4501)
  t101 = zext<?>(v4509)
  t102 = zext<?>(v4517)
  t103 = zext<?>(v4536)
  t104 = zext<?>(v4544)
  t105 = concat(extract<63:8>(v4413), (((~(v4554) & ~(v4558)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4562)
  t107 = concat(extract<63:8>(v4563), ((v4576 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, ((((~(v4439) & ~(v4443)) == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)))
  t109 = concat(0x0, (((((~(v4439) & ~(v4443)) == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)) | (((~(v4554) & ~(v4558)) == 1) ? 0x1 : 0x0)))
  t110 = concat(extract<63:8>(v4476), (((~(v4596) & ~(v4600)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v4604)
  t112 = zext<?>(v4613)
  t113 = concat(extract<63:8>(v4502), ((v4627 == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, ((((~(v4456) & ~(v4460)) == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)))
  t115 = concat(0x0, (((((~(v4456) & ~(v4460)) == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)) | (((~(v4596) & ~(v4600)) == 1) ? 0x1 : 0x0)))
  t116 = concat(0x0, ((((((~(v4456) & ~(v4460)) == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)) | (((~(v4596) & ~(v4600)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4544)))
  t117 = concat(extract<63:8>(v4537), (extract<7:0>(v4536) + 0x8))
  t118 = concat(extract<63:8>(v4537), ((extract<7:0>(v4536) + 0x8) + (((((~(v4439) & ~(v4443)) == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)) | (((~(v4554) & ~(v4558)) == 1) ? 0x1 : 0x0))))
  t119 = concat(extract<63:8>(v4537), (((extract<7:0>(v4536) + 0x8) + (((((~(v4439) & ~(v4443)) == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)) | (((~(v4554) & ~(v4558)) == 1) ? 0x1 : 0x0))) - ((((((~(v4456) & ~(v4460)) == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)) | (((~(v4596) & ~(v4600)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4544))))
  t120 = zext<?>(v4678)
  t121 = zext<?>(v4681)
  t122 = zext<?>(v4689)
  t123 = zext<?>(v4697)
  t124 = (v4761 ^ v4757)
  t125 = (v4763 * v4757)
  t126 = (v4774 >> 0x3c)
  t127 = (v4783 >> 0x20)
  t128 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
  t129 = (v4801 ^ v4799)
  t130 = (v4805 * v4799)
  t131 = (v4816 >> 0x3c)
  t132 = (v4825 >> 0x20)
  t133 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
  t134 = (v4841 ^ v4770)
  t135 = (v4843 * v4757)
  t136 = (v4834 ^ v4812)
  t137 = (v4854 * v4799)
  t138 = (v4861 ^ v4850)
  t139 = (v4872 ^ v4865)
  t140 = (v4885 ^ v4881)
  t141 = (v4887 * v4881)
  t142 = (v4898 >> 0x3c)
  t143 = (v4907 >> 0x20)
  t144 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
  t145 = (v4916 ^ v4894)
  t146 = (v4923 * v4881)
  t147 = (v4930 ^ v4850)
  t148 = (v4941 ^ v4934)
  t149 = (v4943 | v4874)
  t150 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
  t151 = (v4989 ^ v4987)
  t152 = (v4991 * v4987)
  t153 = (v5002 >> 0x3c)
  t154 = (v5011 >> 0x20)
  t155 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
  t156 = (v5020 ^ v4998)
  t157 = (v5034 * v4987)
  t158 = (v5041 ^ v4850)
  t159 = (v5052 ^ v5045)
  t160 = concat(0x0, ((v5066 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5081)
  t162 = (v4749 * v5082)
  t163 = (v5089 + v4952)
  t164 = (v5109 * v3234)
  t165 = (v5150 * v5082)
  t166 = (v5158 + v4952)
  t167 = (v6474 ^ v6472)
  t168 = (v6476 * v6472)
  t169 = (v6487 >> 0x3c)
  t170 = (v6496 >> 0x20)
  t171 = (v6500 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t172 = (v6507 ^ v6498)
  t173 = (v6524 * v6472)
  t174 = (v6531 ^ v4850)
  t175 = (v6581 - v5968)
  t176 = (v6583 - v6221)
  t177 = (v6615 + v6607)
  t178 = (v7165 & v7161)
  t179 = (v7174 | v7167)
  t180 = (v7183 * v7176)
  t181 = (v7189 * v7176)
  t182 = (v7191 + v7163)
  t183 = (v7233 - v7235)
  t184 = (v7247 + v7239)
  t185 = (v7185 + v7235)
  t186 = (v7191 - v7235)
  t187 = (v7281 + v7265)
  t188 = (v7304 + v7296)
  t189 = (v7314 * v7163)
  t190 = (v7316 + v7265)
  t191 = zext<?>(v7389)
  t192 = (v7397 + v7358)
  t193 = zext<?>(v7407)
  t194 = zext<?>(v7434)
  t195 = zext<?>(v7442)
  t196 = zext<?>(v7469)
  t197 = zext<?>(v7513)
  t198 = zext<?>(v7521)
  t199 = (v7524 * v7522)
  t200 = (v7530 * v7522)
  t201 = (v7526 - v7536)
  t202 = (v7550 * v7536)
  t203 = (v7532 - v7536)
  t204 = (v8111 * v3119)
  t205 = (v8117 | v4967)
  t206 = concat(extract<63:8>(v8119), ((v8124 == 0) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v8119), (((v8124 == 0) ? 0x1 : 0x0) | 0x1))
  t208 = zext<?>(v8136)
  t209 = (v8139 * v3159)
  t210 = (v8146 + v8113)
  t211 = concat(extract<63:8>(v8225), 0x1)
  t212 = (v8360 - v8338)
  t213 = (v8378 + v8370)
  t214 = concat(extract<63:8>(v8225), 0x0)
  t215 = (v8623 * v8621)
  t216 = zext<?>(v9038)
  t217 = zext<?>(v9189)
  t218 = zext<?>(v9250)
  t219 = zext<?>(v9281)
  t220 = zext<?>(v9312)
  t221 = zext<?>(v9493)
  t222 = zext<?>(v9584)
  t223 = zext<?>(v9645)
  t224 = zext<?>(v9736)
  t225 = (v9873 - v9914)
  t226 = (v10804 ^ v10802)
  t227 = (v10806 * v10802)
  t228 = (v10817 >> 0x3c)
  t229 = (v10826 >> 0x20)
  t230 = (v10828 >> (zext<64>(extract<7:0>(v10819)) & 0x3f))
  t231 = (v10835 ^ v10813)
  t232 = (v10851 ^ v10849)
  t233 = (v10853 * v10849)
  t234 = (v10864 >> 0x3c)
  t235 = (v10873 >> 0x20)
  t236 = (v10875 >> (zext<64>(extract<7:0>(v10866)) & 0x3f))
  t237 = (v10842 * v10802)
  t238 = (v10882 ^ v10860)
  t239 = (v10893 * v10849)
  t240 = (v10900 ^ v10889)
  t241 = (v10913 ^ v10911)
  t242 = (v10915 * v10911)
  t243 = (v10926 >> 0x3c)
  t244 = (v10935 >> 0x20)
  t245 = (v10937 >> (zext<64>(extract<7:0>(v10928)) & 0x3f))
  t246 = (v10951 + v10904)
  t247 = (v10944 ^ v10922)
  t248 = (v10961 * v10911)
  t249 = (v10968 ^ v10889)
  t250 = (v10979 ^ v10972)
  t251 = (v10990 ^ v10988)
  t252 = (v11003 * v10988)
  t253 = (v11014 >> 0x3c)
  t254 = (v11023 >> 0x20)
  t255 = (v11025 >> (zext<64>(extract<7:0>(v11016)) & 0x3f))
  t256 = (v11032 ^ v11010)
  t257 = (v11039 * v10988)
  t258 = (v11046 ^ v10889)
  t259 = (v11057 ^ v11050)
  t260 = (v11059 | v10981)
  t261 = concat(0x0, ((v11078 == 1) ? 0x1 : 0x0))
  t262 = (v11084 ^ v11082)
  t263 = (v11086 * v11082)
  t264 = (v11097 >> 0x3c)
  t265 = (v11106 >> 0x20)
  t266 = (v11108 >> (zext<64>(extract<7:0>(v11099)) & 0x3f))
  t267 = (v11115 ^ v11093)
  t268 = (v11122 * v11082)
  t269 = (v11129 ^ v10889)
  t270 = concat(0x0, ((v11155 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v11159)
  t272 = (v11160 * v10953)
  t273 = (v11415 - v11167)
  t274 = (v11417 + 0x27638)
  t275 = (v11643 + v11167)
  t276 = (v11167 + v11433)
  t277 = (v11672 - v11664)
  t278 = (v11682 + v11674)
  t279 = (v11939 - v11931)
  t280 = (v12133 - v11931)
  t281 = (v12140 - v11962)
  t282 = (v12156 + v12148)
  t283 = (v12225 - v11931)
  t284 = (v12227 - v12212)
  t285 = (v12589 - v11931)
  t286 = (v12596 - v11962)
  t287 = (v12628 + v12620)
  t288 = (v11433 + v11645)
  t289 = (v12646 + v12212)
  t290 = (v12670 + v12662)
  t291 = (v12716 - v12718)
  t292 = (v12720 - v12709)
  t293 = (v12736 + v12728)
  t294 = (v12862 - v12847)
  t295 = (v12878 + v12870)
  t296 = (v12888 + v12847)
  t297 = (v12904 + v12896)
  t298 = -(v12928)
  t299 = (v13058 - v10385)
  t300 = (v13095 + v13049)
  t301 = (v13111 + v13103)
  t302 = (v13197 - v13190)
  t303 = (v13231 - v13207)
  t304 = (v13247 + v13239)
  t305 = (v13497 + v13190)
  t306 = (v13628 + v11645)
  t307 = (v13683 + v12684)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<63:56>(v2792)
  t393 = extract<55:48>(v2792)
  t394 = extract<47:40>(v2792)
  t395 = extract<39:32>(v2792)
  t396 = extract<31:24>(v2792)
  t397 = extract<23:16>(v2792)
  t398 = extract<15:8>(v2792)
  t399 = extract<63:56>(v2884)
  t400 = extract<55:48>(v2884)
  t401 = extract<47:40>(v2884)
  t402 = extract<39:32>(v2884)
  t403 = extract<31:24>(v2884)
  t404 = extract<23:16>(v2884)
  t405 = extract<15:8>(v2884)
  t406 = (extract<31:0>(v2923) ^ extract<31:0>(v2945))
  t407 = (0xeacd949b * v2952)
  t408 = (extract<31:0>(v2976) ^ extract<31:0>(v2998))
  t409 = (0x1a6545cb * v3005)
  t410 = extract<63:56>(v3018)
  t411 = extract<55:48>(v3018)
  t412 = extract<47:40>(v3018)
  t413 = extract<39:32>(v3018)
  t414 = extract<31:24>(v3018)
  t415 = extract<23:16>(v3018)
  t416 = extract<15:8>(v3018)
  t417 = (v3013 ^ v2960)
  t418 = (extract<31:0>(v3018) * 0x5f593aad)
  t419 = extract<63:56>(v3057)
  t420 = extract<55:48>(v3057)
  t421 = extract<47:40>(v3057)
  t422 = extract<39:32>(v3057)
  t423 = extract<31:24>(v3056)
  t424 = extract<23:16>(v3056)
  t425 = extract<15:8>(v3056)
  t426 = (v3056 << (zext<32>(((extract<7:0>(v3031) ^ 0xe5) + 0x30)) & 0x1f))
  t427 = (v3074 ^ v3056)
  t428 = extract<31:0>(v3089)
  t429 = (v3097 >> (zext<32>(((extract<7:0>(v3031) ^ 0xad) + 0x72)) & 0x1f))
  t430 = (v3110 ^ v3097)
  t431 = extract<63:56>(v3119)
  t432 = extract<55:48>(v3119)
  t433 = extract<47:40>(v3119)
  t434 = extract<39:32>(v3119)
  t435 = extract<31:24>(v3118)
  t436 = extract<23:16>(v3118)
  t437 = extract<15:8>(v3118)
  t438 = extract<31:0>(v2876)
  t439 = extract<63:56>(v3159)
  t440 = extract<55:48>(v3159)
  t441 = extract<47:40>(v3159)
  t442 = extract<39:32>(v3159)
  t443 = extract<31:24>(v3159)
  t444 = extract<23:16>(v3159)
  t445 = extract<15:8>(v3159)
  t446 = extract<63:56>(v3221)
  t447 = extract<55:48>(v3221)
  t448 = extract<47:40>(v3221)
  t449 = extract<39:32>(v3221)
  t450 = extract<31:24>(v3221)
  t451 = extract<23:16>(v3221)
  t452 = extract<15:8>(v3221)
  t453 = extract<63:56>(v3234)
  t454 = extract<55:48>(v3234)
  t455 = extract<47:40>(v3234)
  t456 = extract<39:32>(v3234)
  t457 = extract<31:24>(v3234)
  t458 = extract<23:16>(v3234)
  t459 = extract<15:8>(v3234)
  t460 = extract<63:56>(v3219)
  t461 = extract<55:48>(v3219)
  t462 = extract<47:40>(v3219)
  t463 = extract<39:32>(v3219)
  t464 = extract<31:24>(v3219)
  t465 = extract<23:16>(v3219)
  t466 = extract<15:8>(v3219)
  t467 = extract<31:0>(v3759)
  t468 = (v3763 & 0x1ffffff)
  t469 = -(v3766)
  t470 = extract<31:0>((v3827 + v3805))
  t471 = (v3829 & 0x1ffffff)
  t472 = extract<31:0>(v3873)
  t473 = -(v3856)
  t474 = (extract<31:0>(v3931) & extract<31:0>(v3827))
  t475 = (v3933 | extract<31:0>(v3915))
  t476 = (v3941 + v3880)
  t477 = (v4102 & 0x1ffffff)
  t478 = -(v4105)
  t479 = (extract<31:0>(v3805) + extract<31:0>(v4159))
  t480 = (0x1ffffff & v4161)
  t481 = -(v4178)
  t482 = (v4161 & 0x1ffffff)
  t483 = (extract<31:0>(v4249) & extract<31:0>(v4159))
  t484 = (v4251 | extract<31:0>(v4233))
  t485 = (v4259 + v4209)
  t486 = (0x810d72a & v3056)
  t487 = extract<31:0>((v4075 + v4310))
  t488 = (v4320 - v4312)
  t489 = (v4327 - v4312)
  t490 = (v3056 & 0xfff)
  t491 = (v4320 & 0xfff)
  t492 = (v4336 & 0xfff)
  t493 = (v3056 >> 0xc)
  t494 = extract<31:0>((v4390 + v4402))
  t495 = (v4401 & 0xfff)
  t496 = (v4312 >> 0xb)
  t497 = (extract<15:0>(v4353) - extract<15:0>(v4361))
  t498 = (extract<15:0>(v4369) - extract<15:0>(v4361))
  t499 = (v4409 + extract<31:0>(v4445))
  t500 = (v4464 & 0xfff)
  t501 = (v4464 - v4422)
  t502 = (v4483 - extract<31:0>(v4462))
  t503 = (0xfff & v4492)
  t504 = (v4492 << 0xc)
  t505 = (v4509 | v4369)
  t506 = (v3056 >> 0x18)
  t507 = (v4312 >> 0x17)
  t508 = (extract<15:0>(v4412) - extract<15:0>(v4475))
  t509 = (0x810d + extract<31:0>(v4445))
  t510 = (v4562 & 0xfff)
  t511 = (extract<15:0>(v4501) - extract<15:0>(v4475))
  t512 = (v4422 + extract<31:0>(v4462))
  t513 = -(v4604)
  t514 = (v4613 & 0xfff)
  t515 = (((extract<7:0>(v4536) + 0x8) + (((((~(v4439) & ~(v4443)) == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)) | (((~(v4554) & ~(v4558)) == 1) ? 0x1 : 0x0))) - ((((((~(v4456) & ~(v4460)) == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)) | (((~(v4596) & ~(v4600)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4544)))
  t516 = zext<?>(v4677)
  t517 = (v4678 << 0x18)
  t518 = (v4517 & 0xffffff)
  t519 = (v4689 | v4681)
  t520 = extract<63:56>(v4967)
  t521 = extract<55:48>(v4967)
  t522 = extract<47:40>(v4967)
  t523 = extract<39:32>(v4967)
  t524 = extract<31:24>(v4967)
  t525 = extract<23:16>(v4967)
  t526 = extract<15:8>(v4967)
  t527 = extract<31:24>(v4697)
  t528 = extract<23:16>(v4697)
  t529 = extract<15:8>(v4697)
  t530 = extract<63:56>(v5061)
  t531 = extract<55:48>(v5061)
  t532 = extract<47:40>(v5061)
  t533 = extract<39:32>(v5061)
  t534 = extract<31:24>(v5061)
  t535 = extract<23:16>(v5061)
  t536 = extract<15:8>(v5061)
  t537 = (extract<31:0>(v5079) & extract<31:0>(v4985))
  t538 = extract<63:56>(v5116)
  t539 = extract<55:48>(v5116)
  t540 = extract<47:40>(v5116)
  t541 = extract<39:32>(v5116)
  t542 = extract<31:24>(v5116)
  t543 = extract<23:16>(v5116)
  t544 = extract<15:8>(v5116)
  t545 = extract<63:56>(v6535)
  t546 = extract<55:48>(v6535)
  t547 = extract<47:40>(v6535)
  t548 = extract<39:32>(v6535)
  t549 = extract<31:24>(v6535)
  t550 = extract<23:16>(v6535)
  t551 = extract<15:8>(v6535)
  t552 = (v3056 << 0x5)
  t553 = (v7389 ^ v3056)
  t554 = (v7407 >> 0xf)
  t555 = (v7434 ^ v7407)
  t556 = (v7442 << 0x19)
  t557 = extract<63:56>(v7494)
  t558 = extract<55:48>(v7494)
  t559 = extract<47:40>(v7494)
  t560 = extract<39:32>(v7494)
  t561 = extract<31:24>(v7494)
  t562 = extract<23:16>(v7494)
  t563 = extract<15:8>(v7494)
  t564 = (v7469 ^ v7442)
  t565 = ~(v7513)
  t566 = (((v8124 == 0) ? 0x1 : 0x0) | 0x1)
  t567 = zext<?>(v8135)
  t568 = extract<63:56>(v8225)
  t569 = extract<55:48>(v8225)
  t570 = extract<47:40>(v8225)
  t571 = extract<39:32>(v8225)
  t572 = extract<31:24>(v8225)
  t573 = extract<23:16>(v8225)
  t574 = extract<15:8>(v8225)
  t575 = extract<63:56>(v7612)
  t576 = extract<55:48>(v7612)
  t577 = extract<47:40>(v7612)
  t578 = extract<39:32>(v7612)
  t579 = extract<31:24>(v7612)
  t580 = extract<23:16>(v7612)
  t581 = extract<15:8>(v7612)
  t582 = extract<63:56>(v8150)
  t583 = extract<55:48>(v8150)
  t584 = extract<47:40>(v8150)
  t585 = extract<39:32>(v8150)
  t586 = extract<31:24>(v8150)
  t587 = extract<23:16>(v8150)
  t588 = extract<15:8>(v8150)
  t589 = extract<63:56>(v8633)
  t590 = extract<55:48>(v8633)
  t591 = extract<47:40>(v8633)
  t592 = extract<39:32>(v8633)
  t593 = extract<31:24>(v8633)
  t594 = extract<23:16>(v8633)
  t595 = extract<15:8>(v8633)
  t596 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8642, v8643, v8644, v8645, v8646, v8647, v8648, v8649)
  t597 = concat(v8261, v8262, v8263, v8264, v8265, v8266, v8267, v8268, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t598 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t599 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v8250, v8251, v8252, v8253, v8254, v8255, v8256, v8257)
  t600 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t601 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t602 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t603 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v8239, v8240, v8241, v8242, v8243, v8244, v8245, v8246)
  t604 = concat(v8228, v8229, v8230, v8231, v8232, v8233, v8234, v8235, v8215, v8216, v8217, v8218, v8219, v8220, v8221, v8222)
  t605 = extract<63:56>(v8948)
  t606 = extract<55:48>(v8948)
  t607 = extract<47:40>(v8948)
  t608 = extract<39:32>(v8948)
  t609 = extract<31:24>(v8948)
  t610 = extract<23:16>(v8948)
  t611 = extract<15:8>(v8948)
  t612 = extract<63:56>(v9873)
  t613 = extract<55:48>(v9873)
  t614 = extract<47:40>(v9873)
  t615 = extract<39:32>(v9873)
  t616 = extract<31:24>(v9873)
  t617 = extract<23:16>(v9873)
  t618 = extract<15:8>(v9873)
  t619 = extract<63:56>(v10346)
  t620 = extract<55:48>(v10346)
  t621 = extract<47:40>(v10346)
  t622 = extract<39:32>(v10346)
  t623 = extract<31:24>(v10346)
  t624 = extract<23:16>(v10346)
  t625 = extract<15:8>(v10346)
  t626 = extract<63:56>(v10359)
  t627 = extract<55:48>(v10359)
  t628 = extract<47:40>(v10359)
  t629 = extract<39:32>(v10359)
  t630 = extract<31:24>(v10359)
  t631 = extract<23:16>(v10359)
  t632 = extract<15:8>(v10359)
  t633 = extract<63:56>(v10413)
  t634 = extract<55:48>(v10413)
  t635 = extract<47:40>(v10413)
  t636 = extract<39:32>(v10413)
  t637 = extract<31:24>(v10413)
  t638 = extract<23:16>(v10413)
  t639 = extract<15:8>(v10413)
  t640 = extract<63:56>(v10385)
  t641 = extract<55:48>(v10385)
  t642 = extract<47:40>(v10385)
  t643 = extract<39:32>(v10385)
  t644 = extract<31:24>(v10385)
  t645 = extract<23:16>(v10385)
  t646 = extract<15:8>(v10385)
  t647 = (v11133 - v11140)
  t648 = (extract<31:0>(v11157) & extract<31:0>(v11080))
  t649 = extract<63:56>(v11645)
  t650 = extract<55:48>(v11645)
  t651 = extract<47:40>(v11645)
  t652 = extract<39:32>(v11645)
  t653 = extract<31:24>(v11645)
  t654 = extract<23:16>(v11645)
  t655 = extract<15:8>(v11645)
  t656 = extract<63:56>(v12212)
  t657 = extract<55:48>(v12212)
  t658 = extract<47:40>(v12212)
  t659 = extract<39:32>(v12212)
  t660 = extract<31:24>(v12212)
  t661 = extract<23:16>(v12212)
  t662 = extract<15:8>(v12212)
  t663 = extract<63:56>(v12684)
  t664 = extract<55:48>(v12684)
  t665 = extract<47:40>(v12684)
  t666 = extract<39:32>(v12684)
  t667 = extract<31:24>(v12684)
  t668 = extract<23:16>(v12684)
  t669 = extract<15:8>(v12684)
  t670 = extract<63:56>(v12692)
  t671 = extract<55:48>(v12692)
  t672 = extract<47:40>(v12692)
  t673 = extract<39:32>(v12692)
  t674 = extract<31:24>(v12692)
  t675 = extract<23:16>(v12692)
  t676 = extract<15:8>(v12692)
  t677 = extract<63:56>(v12918)
  t678 = extract<55:48>(v12918)
  t679 = extract<47:40>(v12918)
  t680 = extract<39:32>(v12918)
  t681 = extract<31:24>(v12918)
  t682 = extract<23:16>(v12918)
  t683 = extract<15:8>(v12918)
  t684 = extract<63:56>(v12950)
  t685 = extract<55:48>(v12950)
  t686 = extract<47:40>(v12950)
  t687 = extract<39:32>(v12950)
  t688 = extract<31:24>(v12950)
  t689 = extract<23:16>(v12950)
  t690 = extract<15:8>(v12950)
  t691 = extract<63:56>(v13207)
  t692 = extract<55:48>(v13207)
  t693 = extract<47:40>(v13207)
  t694 = extract<39:32>(v13207)
  t695 = extract<31:24>(v13207)
  t696 = extract<23:16>(v13207)
  t697 = extract<15:8>(v13207)
  t698 = extract<63:56>(v13432)
  t699 = extract<55:48>(v13432)
  t700 = extract<47:40>(v13432)
  t701 = extract<39:32>(v13432)
  t702 = extract<31:24>(v13432)
  t703 = extract<23:16>(v13432)
  t704 = extract<15:8>(v13432)
  t705 = extract<63:56>(v13507)
  t706 = extract<55:48>(v13507)
  t707 = extract<47:40>(v13507)
  t708 = extract<39:32>(v13507)
  t709 = extract<31:24>(v13507)
  t710 = extract<23:16>(v13507)
  t711 = extract<15:8>(v13507)
  t712 = extract<63:56>(v13630)
  t713 = extract<55:48>(v13630)
  t714 = extract<47:40>(v13630)
  t715 = extract<39:32>(v13630)
  t716 = extract<31:24>(v13630)
  t717 = extract<23:16>(v13630)
  t718 = extract<15:8>(v13630)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142511f17: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416424c8: mov rbp, rsp
    rbp = v2770;

    // 0x1416424d2: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x1416424d7: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1416424df: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1416424eb: mov rsi, rax
    rsi = v2798;

    // 0x1416424ee: mov r15, rax
    r15 = v2798;

    // 0x1416424f1: sub rsi, rdx
    rsi = t1;

    // 0x141642519: mov r13, r8
    r13 = v2843;

    // 0x14164253d: setb bl
    rbx = t2;

    // 0x14164254d: imul rcx, r10
    rcx = t3;

    // 0x141642562: mov rax, rcx
    rax = v2884;

    // 0x141642565: mov r9, rcx
    r9 = v2884;

    // 0x14164256c: xor rax, rdi
    rax = t4;

    // 0x14164256f: imul rax, rdi
    rax = t5;

    // 0x141642573: mov rcx, rax
    rcx = v2923;

    // 0x141642576: shr rcx, 0x3c
    rcx = t6;

    // 0x14164257a: mov r8, rax
    r8 = v2923;

    // 0x14164257d: shr r8, 0x20
    r8 = t7;

    // 0x141642581: shr r8, cl
    r8 = t8;

    // 0x141642584: xor eax, r8d
    rax = t9;

    // 0x141642587: imul edi, eax
    rdi = t10;

    // 0x141642594: mov r8, r9
    r8 = v2903;

    // 0x141642597: xor r8, rax
    r8 = t11;

    // 0x14164259a: imul r8, rax
    r8 = t12;

    // 0x14164259e: mov rcx, r8
    rcx = v2976;

    // 0x1416425a1: shr rcx, 0x3c
    rcx = t13;

    // 0x1416425a5: mov r9, r8
    r9 = v2976;

    // 0x1416425a8: shr r9, 0x20
    r9 = t14;

    // 0x1416425ac: shr r9, cl
    r9 = t15;

    // 0x1416425af: xor r8d, r9d
    r8 = t16;

    // 0x1416425b2: imul eax, r8d
    rax = t17;

    // 0x1416425b6: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1416425c2: xor eax, edi
    rax = t18;

    // 0x1416425c4: mov ecx, eax
    rcx = t18;

    // 0x1416425c6: xor cl, 0xe5
    rcx = t19;

    // 0x1416425c9: add cl, 0x30
    rcx = t20;

    // 0x1416425cc: imul r8d, r8d, 0x5f593aad
    r8 = t21;

    // 0x1416425d7: mov edi, r8d
    rdi = t21;

    // 0x1416425da: shl edi, cl
    rdi = t22;

    // 0x1416425dc: xor al, 0xad
    rax = t23;

    // 0x1416425de: add al, 0x72
    rax = t24;

    // 0x1416425e0: xor edi, r8d
    rdi = t25;

    // 0x1416425e3: mov r8d, edi
    r8 = t25;

    // 0x1416425e6: mov ecx, eax
    rcx = t26;

    // 0x1416425e8: shr r8d, cl
    r8 = t27;

    // 0x1416425eb: xor r8d, edi
    r8 = t28;

    // 0x1416425f5: mov eax, ebx
    rax = t29;

    // 0x1416425f7: or al, r13b
    rax = t30;

    // 0x14164260b: imul rax, r8
    rax = t31;

    // 0x14164260f: add rax, qword ptr [r12 + 0x128]
    rax = v3155;

    // 0x14164261e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141642626: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14164262e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14164263d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141642649: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141642651: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141642660: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141642687: mov rsi, r9
    rsi = v3191;

    // 0x14164268a: sub rsi, r8
    rsi = t32;

    // 0x14164268d: add rsi, rax
    rsi = t33;

    // 0x14164269a: add rdx, rsi
    rdx = t34;

    // 0x1416426d4: imul rdi, r11
    rdi = v3325;

    // 0x1416426db: imul rdx, r11
    rdx = v3289;

    // 0x1416426df: mov rax, r15
    rax = v2802;

    // 0x1416426e2: sub rax, r8
    rax = t35;

    // 0x1416426e5: mov rdi, rax
    rdi = v3361;

    // 0x1416426e8: sub rdi, rdx
    rdi = t36;

    // 0x1416426eb: add rdx, r8
    rdx = t37;

    // 0x141642707: mov rsi, rax
    rsi = v3361;

    // 0x14164270a: sub rsi, rdx
    rsi = t38;

    // 0x141642717: add rdi, rsi
    rdi = t39;

    // 0x14164271a: imul rdi, r11
    rdi = v3434;

    // 0x14164271e: add rdx, r8
    rdx = t40;

    // 0x141642728: add rdx, rdi
    rdx = t41;

    // 0x141642754: sub rax, rdx
    rax = t42;

    // 0x141642761: add rsi, rax
    rsi = t43;

    // 0x141642764: imul rsi, r11
    rsi = v3518;

    // 0x14164276c: add rdx, r8
    rdx = t44;

    // 0x14164276f: add rdx, rsi
    rdx = t45;

    // 0x1416427a1: mov rdx, r15
    rdx = v2802;

    // 0x1416427b8: add rsi, rax
    rsi = v3601;

    // 0x1416427cd: mov rsi, r9
    rsi = v3191;

    // 0x1416427f0: imul rcx, r11
    rcx = v3685;

    // 0x141642833: imul rdi, r10
    rdi = t46;

    // 0x141642837: lea r10d, [r15 + rdi]
    r10 = t47;

    // 0x14164283b: and r10d, ecx
    r10 = t48;

    // 0x14164283e: mov r8, r15
    r8 = v3744;

    // 0x141642851: mov r13, rdi
    r13 = v3759;

    // 0x141642854: shr r13, 0x19
    r13 = t49;

    // 0x14164285e: seta r9b
    r9 = t50;

    // 0x141642862: lea ebx, [r9 + r13]
    rbx = t51;

    // 0x141642866: add r8d, ebx
    r8 = t51;

    // 0x141642869: mov r11d, r8d
    r11 = t51;

    // 0x14164286c: shl r8, 0x19
    r8 = t52;

    // 0x141642870: or r10, r8
    r10 = t53;

    // 0x141642873: and r11d, ecx
    r11 = t54;

    // 0x14164287a: mov r8, rdi
    r8 = v3759;

    // 0x14164287d: shr r8, 0x32
    r8 = t55;

    // 0x141642881: add r15d, r8d
    r15 = t56;

    // 0x141642891: seta r12b
    r12 = t57;

    // 0x14164289d: sete al
    rax = t58;

    // 0x1416428a0: and eax, r9d
    rax = t59;

    // 0x1416428a3: or eax, r12d
    rax = t60;

    // 0x1416428a6: add eax, r15d
    rax = t61;

    // 0x1416428a9: shl rax, 0x32
    rax = t62;

    // 0x1416428b7: and r10, r9
    r10 = t63;

    // 0x1416428be: sub r10, rbx
    r10 = t64;

    // 0x1416428c1: add r10, rax
    r10 = t65;

    // 0x1416428f5: imul r11, qword ptr [rbp - 0x28]
    r11 = v4022;

    // 0x14164290a: mov r14, qword ptr [rbp - 0x20]
    r14 = v2845;

    // 0x141642919: mov r12, rbx
    r12 = v3974;

    // 0x141642928: lea ebx, [rax + rdi]
    rbx = t66;

    // 0x14164292b: and ebx, ecx
    rbx = t67;

    // 0x14164292d: mov rdi, rax
    rdi = v4091;

    // 0x141642930: mov rdx, rax
    rdx = v4091;

    // 0x141642945: seta al
    rax = t68;

    // 0x141642948: add r13d, eax
    r13 = t69;

    // 0x14164294b: add edi, r13d
    rdi = t69;

    // 0x14164294e: and ecx, edi
    rcx = t70;

    // 0x141642950: shl rdi, 0x19
    rdi = t71;

    // 0x141642954: or rbx, rdi
    rbx = t72;

    // 0x141642957: mov rsi, rdx
    rsi = v4115;

    // 0x14164295e: add esi, r8d
    rsi = t73;

    // 0x141642966: seta dil
    rdi = t74;

    // 0x141642973: sete cl
    rcx = t75;

    // 0x141642976: and ecx, eax
    rcx = t76;

    // 0x141642978: or ecx, edi
    rcx = t77;

    // 0x14164297a: add ecx, esi
    rcx = t78;

    // 0x14164297c: and rbx, r9
    rbx = t79;

    // 0x14164297f: shl rcx, 0x32
    rcx = t80;

    // 0x141642983: sub rbx, r12
    rbx = t81;

    // 0x141642986: add rbx, rcx
    rbx = t82;

    // 0x141642989: mov rdx, r15
    rdx = v4075;

    // 0x14164298e: mov rax, qword ptr [rbp - 0x48]
    rax = v3057;

    // 0x141642992: and ecx, eax
    rcx = t83;

    // 0x141642994: lea r11d, [r15 + rax]
    r11 = t84;

    // 0x141642998: mov rdi, rax
    rdi = v4310;

    // 0x14164299b: mov eax, r11d
    rax = t84;

    // 0x14164299e: sub r11d, ecx
    r11 = t85;

    // 0x1416429a1: sub r11d, ecx
    r11 = t86;

    // 0x1416429ad: mov rdx, rdi
    rdx = v4323;

    // 0x1416429b0: and edi, esi
    rdi = t87;

    // 0x1416429b2: and eax, esi
    rax = t88;

    // 0x1416429b4: and r11d, esi
    r11 = t89;

    // 0x1416429b7: mov r14, r15
    r14 = v4075;

    // 0x1416429c2: mov r12d, edx
    r12 = t21;

    // 0x1416429c5: mov r13, rdx
    r13 = v4351;

    // 0x1416429c8: shr r12d, 0xc
    r12 = t90;

    // 0x1416429cc: lea edx, [r15 + r12]
    rdx = t91;

    // 0x1416429d0: and r12d, esi
    r12 = t92;

    // 0x1416429d3: mov r10d, ecx
    r10 = t83;

    // 0x1416429d6: shr r10d, 0xb
    r10 = t93;

    // 0x1416429e0: seta r8b
    r8 = t94;

    // 0x1416429eb: seta r9b
    r9 = t95;

    // 0x1416429ef: add edx, r8d
    rdx = t96;

    // 0x1416429f2: mov eax, edx
    rax = t96;

    // 0x1416429f4: and eax, esi
    rax = t97;

    // 0x1416429f6: sub edx, r10d
    rdx = t98;

    // 0x1416429f9: sub edx, r9d
    rdx = t99;

    // 0x1416429fc: and esi, edx
    rsi = t100;

    // 0x1416429fe: shl edx, 0xc
    rdx = t101;

    // 0x141642a01: or edx, r11d
    rdx = t102;

    // 0x141642a0a: mov r11d, r13d
    r11 = t21;

    // 0x141642a0d: shr r11d, 0x18
    r11 = t103;

    // 0x141642a11: shr ecx, 0x17
    rcx = t104;

    // 0x141642a18: seta r12b
    r12 = t105;

    // 0x141642a1c: add r15d, r8d
    r15 = t106;

    // 0x141642a26: sete r15b
    r15 = t107;

    // 0x141642a2a: and r8b, r15b
    r8 = t108;

    // 0x141642a2d: or r8b, r12b
    r8 = t109;

    // 0x141642a33: seta al
    rax = t110;

    // 0x141642a36: add r10d, r9d
    r10 = t111;

    // 0x141642a39: neg r10d
    r10 = t112;

    // 0x141642a43: sete sil
    rsi = t113;

    // 0x141642a47: and r9b, sil
    r9 = t114;

    // 0x141642a4a: or r9b, al
    r9 = t115;

    // 0x141642a4d: add r9b, cl
    r9 = t116;

    // 0x141642a50: add r11b, dil
    r11 = t117;

    // 0x141642a53: add r11b, r8b
    r11 = t118;

    // 0x141642a56: sub r11b, r9b
    r11 = t119;

    // 0x141642a59: movzx eax, r11b
    rax = t120;

    // 0x141642a5d: shl eax, 0x18
    rax = t121;

    // 0x141642a60: and edx, 0xffffff
    rdx = t122;

    // 0x141642a66: or edx, eax
    rdx = t123;

    // 0x141642a6f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3191;

    // 0x141642a84: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x141642aa5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2884;

    // 0x141642aa9: mov rdi, r12
    rdi = v4759;

    // 0x141642aac: xor rdi, rax
    rdi = t124;

    // 0x141642aaf: imul rdi, rax
    rdi = t125;

    // 0x141642ab3: mov rcx, rdi
    rcx = v4770;

    // 0x141642ab6: shr rcx, 0x3c
    rcx = t126;

    // 0x141642aba: mov r9, rdi
    r9 = v4770;

    // 0x141642abd: shr r9, 0x20
    r9 = t127;

    // 0x141642ac1: shr r9, cl
    r9 = t128;

    // 0x141642ace: mov r11, r12
    r11 = v4759;

    // 0x141642ad1: mov r14, r12
    r14 = v4759;

    // 0x141642ad4: xor r11, r10
    r11 = t129;

    // 0x141642ad7: imul r11, r10
    r11 = t130;

    // 0x141642adb: mov rcx, r11
    rcx = v4812;

    // 0x141642ade: shr rcx, 0x3c
    rcx = t131;

    // 0x141642ae2: mov r15, r11
    r15 = v4812;

    // 0x141642ae5: shr r15, 0x20
    r15 = t132;

    // 0x141642ae9: shr r15, cl
    r15 = t133;

    // 0x141642aec: mov r12, r9
    r12 = v4792;

    // 0x141642aef: xor r12, rdi
    r12 = t134;

    // 0x141642af2: imul r12, rax
    r12 = t135;

    // 0x141642af6: xor r15, r11
    r15 = t136;

    // 0x141642af9: imul r15, r10
    r15 = t137;

    // 0x141642afd: xor r15, r12
    r15 = t138;

    // 0x141642b0a: xor rdi, r15
    rdi = t139;

    // 0x141642b17: mov r9, r14
    r9 = v4803;

    // 0x141642b1a: mov r10, r14
    r10 = v4803;

    // 0x141642b1d: xor r10, rax
    r10 = t140;

    // 0x141642b20: imul r10, rax
    r10 = t141;

    // 0x141642b24: mov rcx, r10
    rcx = v4894;

    // 0x141642b27: shr rcx, 0x3c
    rcx = t142;

    // 0x141642b2b: mov r11, r10
    r11 = v4894;

    // 0x141642b2e: shr r11, 0x20
    r11 = t143;

    // 0x141642b32: shr r11, cl
    r11 = t144;

    // 0x141642b35: xor r11, r10
    r11 = t145;

    // 0x141642b38: imul r11, rax
    r11 = t146;

    // 0x141642b3c: xor r11, r12
    r11 = t147;

    // 0x141642b49: xor rcx, r11
    rcx = t148;

    // 0x141642b55: or rcx, rdi
    rcx = t149;

    // 0x141642b5f: sete al
    rax = t150;

    // 0x141642b6c: mov r10, r9
    r10 = v4883;

    // 0x141642b6f: xor r10, rdi
    r10 = t151;

    // 0x141642b72: imul r10, rdi
    r10 = t152;

    // 0x141642b76: mov rcx, r10
    rcx = v4998;

    // 0x141642b79: shr rcx, 0x3c
    rcx = t153;

    // 0x141642b7d: mov r11, r10
    r11 = v4998;

    // 0x141642b80: shr r11, 0x20
    r11 = t154;

    // 0x141642b84: shr r11, cl
    r11 = t155;

    // 0x141642b8b: xor r11, r10
    r11 = t156;

    // 0x141642b8e: imul r11, rdi
    r11 = t157;

    // 0x141642b92: xor r11, r12
    r11 = t158;

    // 0x141642ba2: xor rcx, r11
    rcx = t159;

    // 0x141642bac: sete r15b
    r15 = t160;

    // 0x141642bb0: and r15d, eax
    r15 = t161;

    // 0x141642bb3: imul r8, r15
    r8 = t162;

    // 0x141642bb7: add r8, rsi
    r8 = t163;

    // 0x141642bba: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2845;

    // 0x141642bcf: imul rax, qword ptr [rbp - 0x90]
    rax = t164;

    // 0x141642bf9: imul rcx, r15
    rcx = t165;

    // 0x141642bfd: add rcx, rsi
    rcx = t166;

    // 0x141642c00: mov rdi, rcx
    rdi = v5162;

    // 0x141642c0d: mov r13, qword ptr [rbp - 0x40]
    r13 = v3206;

    // 0x141642c11: mov rsi, r13
    rsi = v5174;

    // 0x141642c14: xor rsi, rax
    rsi = v5172;

    // 0x141642c1b: mov rcx, rsi
    rcx = v5185;

    // 0x141642c22: mov r11, rsi
    r11 = v5185;

    // 0x141642c36: mov r10, r13
    r10 = v5174;

    // 0x141642c39: xor r10, r8
    r10 = v5214;

    // 0x141642c40: mov rcx, r10
    rcx = v5225;

    // 0x141642c47: mov rdx, r10
    rdx = v5225;

    // 0x141642c69: mov r8, r13
    r8 = v5174;

    // 0x141642c6c: xor r8, rsi
    r8 = v5276;

    // 0x141642c73: mov rcx, r8
    rcx = v5287;

    // 0x141642c7a: mov rax, r8
    rax = v5287;

    // 0x141642c98: mov r8, r13
    r8 = v5174;

    // 0x141642c9b: xor r8, rsi
    r8 = v5334;

    // 0x141642ca2: mov rcx, r8
    rcx = v5345;

    // 0x141642ca9: mov r10, r8
    r10 = v5345;

    // 0x141642d21: mov r10, r13
    r10 = v5174;

    // 0x141642d24: xor r10, r8
    r10 = v5486;

    // 0x141642d2b: mov rcx, r10
    rcx = v5497;

    // 0x141642d32: mov r11, r10
    r11 = v5497;

    // 0x141642d5d: mov rdi, rcx
    rdi = v5558;

    // 0x141642d6e: mov r8, r13
    r8 = v5174;

    // 0x141642d71: xor r8, rsi
    r8 = v5578;

    // 0x141642d78: mov rcx, r8
    rcx = v5589;

    // 0x141642d7f: mov rdx, r8
    rdx = v5589;

    // 0x141642d96: mov r11, r13
    r11 = v5174;

    // 0x141642d99: xor r11, r10
    r11 = v5625;

    // 0x141642da0: mov rcx, r11
    rcx = v5636;

    // 0x141642da7: mov r8, r11
    r8 = v5636;

    // 0x141642dc9: mov r10, r13
    r10 = v5174;

    // 0x141642dcc: xor r10, rsi
    r10 = v5687;

    // 0x141642dd3: mov rcx, r10
    rcx = v5698;

    // 0x141642dda: mov r11, r10
    r11 = v5698;

    // 0x141642de1: shr r11, cl
    r11 = v5713;

    // 0x141642e0e: or r8, rcx
    r8 = v5729;

    // 0x141642e1f: mov r10, r13
    r10 = v5174;

    // 0x141642e22: xor r10, r8
    r10 = v5783;

    // 0x141642e29: mov rcx, r10
    rcx = v5794;

    // 0x141642e30: mov r11, r10
    r11 = v5794;

    // 0x141642e5b: mov r10, rcx
    r10 = v5855;

    // 0x141642e6c: mov r8, r13
    r8 = v5174;

    // 0x141642e6f: xor r8, rsi
    r8 = v5875;

    // 0x141642e76: mov rcx, r8
    rcx = v5886;

    // 0x141642e7d: mov r11, r8
    r11 = v5886;

    // 0x141642e98: mov rcx, r11
    rcx = v5926;

    // 0x141642e9b: sub rcx, rax
    rcx = v5944;

    // 0x141642eab: imul r13, r10
    r13 = v5956;

    // 0x141642eaf: add r13, rax
    r13 = v5964;

    // 0x141642ebc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4091;

    // 0x141642ec0: mov r8, rdi
    r8 = v5978;

    // 0x141642ec3: xor r8, rsi
    r8 = v5976;

    // 0x141642eca: mov rcx, r8
    rcx = v5989;

    // 0x141642ed1: mov rdx, r8
    rdx = v5989;

    // 0x141642ee5: mov r11, rdi
    r11 = v5978;

    // 0x141642ee8: xor r11, r10
    r11 = v6018;

    // 0x141642eef: mov rcx, r11
    rcx = v6029;

    // 0x141642ef6: mov rax, r11
    rax = v6029;

    // 0x141642f1e: mov r10, rcx
    r10 = v6089;

    // 0x141642f32: mov rsi, rdi
    rsi = v5978;

    // 0x141642f35: xor rsi, rdx
    rsi = v6109;

    // 0x141642f3c: mov rcx, rsi
    rcx = v6120;

    // 0x141642f43: mov r8, rsi
    r8 = v6120;

    // 0x141642f6b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2796;

    // 0x141642f71: mov r14, qword ptr [rbp - 0x28]
    r14 = v2864;

    // 0x141642f89: imul r9, rcx
    r9 = v6213;

    // 0x141642f8d: mov rcx, r10
    rcx = v6096;

    // 0x141642fa0: mov r10, rdi
    r10 = v5978;

    // 0x141642fa3: xor r10, r8
    r10 = v6236;

    // 0x141642faa: mov rcx, r10
    rcx = v6247;

    // 0x141642fb1: mov r11, r10
    r11 = v6247;

    // 0x141642fe1: mov r10, rcx
    r10 = v6328;

    // 0x141642fee: xor rdi, rdx
    rdi = v6332;

    // 0x141642ff5: mov rcx, rdi
    rcx = v6341;

    // 0x141642ffc: mov rsi, rdi
    rsi = v6341;

    // 0x141643022: mov rax, rsi
    rax = v6401;

    // 0x141643047: add r8, rdx
    r8 = v6451;

    // 0x141643054: mov rax, qword ptr [rbp - 0x18]
    rax = v2884;

    // 0x141643058: xor rax, r10
    rax = t167;

    // 0x14164305b: imul rax, r10
    rax = t168;

    // 0x14164305f: mov rcx, rax
    rcx = v6483;

    // 0x141643062: shr rcx, 0x3c
    rcx = t169;

    // 0x141643066: mov rsi, rax
    rsi = v6483;

    // 0x141643069: mov r11, rax
    r11 = v6483;

    // 0x14164306c: shr rsi, 0x20
    rsi = t170;

    // 0x141643070: shr rsi, cl
    rsi = t171;

    // 0x141643080: xor rsi, r11
    rsi = t172;

    // 0x141643083: imul rsi, r10
    rsi = t173;

    // 0x141643087: xor rsi, r12
    rsi = t174;

    // 0x141643093: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2845;

    // 0x1416430a5: mov rcx, rsi
    rcx = v6535;

    // 0x1416430a8: sub rcx, r13
    rcx = t175;

    // 0x1416430ab: sub rcx, r9
    rcx = t176;

    // 0x1416430ae: sub rcx, rax
    rcx = v6591;

    // 0x1416430b1: sub rcx, rdx
    rcx = v6599;

    // 0x1416430be: add r14, rcx
    r14 = t177;

    // 0x1416430cb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4075;

    // 0x1416430cf: mov r10, rsi
    r10 = v6627;

    // 0x1416430d9: mov rcx, r10
    rcx = v6638;

    // 0x1416430e0: mov r8, r10
    r8 = v6638;

    // 0x1416430e7: shr r8, cl
    r8 = v6653;

    // 0x1416430f4: mov r12, rsi
    r12 = v6627;

    // 0x1416430fe: mov rcx, r12
    rcx = v6678;

    // 0x141643105: mov r9, r12
    r9 = v6678;

    // 0x14164310c: shr r9, cl
    r9 = v6693;

    // 0x141643137: mov r11, rsi
    r11 = v6627;

    // 0x141643141: mov rcx, r11
    rcx = v6756;

    // 0x141643148: mov rbx, r11
    rbx = v6756;

    // 0x141643169: mov r12, rdi
    r12 = v6555;

    // 0x141643188: mov r11, rsi
    r11 = v6627;

    // 0x141643192: mov rcx, r11
    rcx = v6856;

    // 0x141643199: mov rbx, r11
    rbx = v6856;

    // 0x1416431a7: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5410;

    // 0x1416431ae: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5427;

    // 0x1416431d9: mov r11, rdi
    r11 = v6944;

    // 0x1416431ed: mov rcx, rsi
    rcx = v6957;

    // 0x1416431f4: mov r15, rsi
    r15 = v6957;

    // 0x14164320f: mov rcx, r15
    rcx = v7006;

    // 0x141643215: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6221;

    // 0x14164321f: sub rcx, rax
    rcx = v7025;

    // 0x141643222: sub rcx, rdx
    rcx = v7033;

    // 0x141643225: sub rcx, r14
    rcx = v7041;

    // 0x14164323c: add r13, rdx
    r13 = v7075;

    // 0x14164323f: add r13, rax
    r13 = v7083;

    // 0x141643242: add r13, r14
    r13 = v7091;

    // 0x141643249: mov r14, r11
    r14 = v6988;

    // 0x141643259: add r13, rdi
    r13 = v7115;

    // 0x141643260: mov r9, qword ptr [rbp - 0x30]
    r9 = v2796;

    // 0x141643272: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x141643279: mov rcx, r8
    rcx = v7163;

    // 0x14164327c: and rcx, rbx
    rcx = t178;

    // 0x141643282: or rdx, rcx
    rdx = t179;

    // 0x14164328f: imul rax, rdx
    rax = t180;

    // 0x14164329d: imul rcx, rdx
    rcx = t181;

    // 0x1416432a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5558;

    // 0x1416432a5: or rdx, qword ptr [rbp - 0x70]
    rdx = v5855;

    // 0x1416432a9: mov rsi, rdx
    rsi = v7197;

    // 0x1416432ac: mov r13, rdx
    r13 = v7197;

    // 0x1416432b7: or rsi, qword ptr [rbp - 0x28]
    rsi = v7219;

    // 0x1416432bb: lea rdi, [rcx + r8]
    rdi = t182;

    // 0x1416432bf: imul rsi, rdi
    rsi = v7233;

    // 0x1416432c3: sub rdi, rsi
    rdi = t183;

    // 0x1416432d0: add rdx, rdi
    rdx = t184;

    // 0x1416432d3: add rax, rsi
    rax = t185;

    // 0x1416432d6: sub rcx, rsi
    rcx = t186;

    // 0x1416432d9: mov r10, qword ptr [rbp - 0x18]
    r10 = v6564;

    // 0x1416432ee: add rsi, rcx
    rsi = t187;

    // 0x1416432f1: sub rsi, rdx
    rsi = v7288;

    // 0x1416432fe: add rdi, rsi
    rdi = t188;

    // 0x14164330b: imul rsi, r8
    rsi = t189;

    // 0x14164330f: add rsi, rcx
    rsi = t190;

    // 0x141643312: add rax, rdx
    rax = v7257;

    // 0x141643315: sub rsi, rdx
    rsi = v7320;

    // 0x141643318: mov r11, qword ptr [rbp - 0x60]
    r11 = v6814;

    // 0x141643320: add rax, rdi
    rax = v7328;

    // 0x141643323: sub rsi, rdi
    rsi = v7336;

    // 0x141643326: mov rdi, r9
    rdi = v7142;

    // 0x141643331: mov r8, qword ptr [rbp - 0x48]
    r8 = v3057;

    // 0x141643335: mov edx, r8d
    rdx = t21;

    // 0x141643338: shl edx, cl
    rdx = t191;

    // 0x141643344: add r9, rsi
    r9 = t192;

    // 0x141643347: xor edx, r8d
    rdx = t193;

    // 0x141643352: mov esi, edx
    rsi = t193;

    // 0x141643354: shr esi, cl
    rsi = t194;

    // 0x141643356: xor esi, edx
    rsi = t195;

    // 0x141643360: mov edx, esi
    rdx = t195;

    // 0x141643362: shl edx, cl
    rdx = t196;

    // 0x141643364: mov rdi, r14
    rdi = v7111;

    // 0x14164336f: add r9, rax
    r9 = v7350;

    // 0x141643376: xor edx, esi
    rdx = t197;

    // 0x141643378: not edx
    rdx = t198;

    // 0x141643384: imul rax, rdx
    rax = t199;

    // 0x141643392: imul r14, rdx
    r14 = t200;

    // 0x141643396: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3018;

    // 0x14164339d: sub rax, rdx
    rax = t201;

    // 0x1416433ae: imul rcx, rdx
    rcx = t202;

    // 0x1416433b2: sub r14, rdx
    r14 = t203;

    // 0x1416433b5: add rdx, rax
    rdx = v7536;

    // 0x1416433b8: sub rcx, rax
    rcx = v7552;

    // 0x1416433bb: sub r14, rax
    r14 = v7556;

    // 0x1416433c2: add rdx, rcx
    rdx = v7564;

    // 0x1416433c5: sub r14, rcx
    r14 = v7580;

    // 0x1416433cc: add r14, rdx
    r14 = v7592;

    // 0x1416433dd: mov r12, qword ptr [rbp - 0x40]
    r12 = v3206;

    // 0x1416433e5: mov r8, r13
    r8 = v7206;

    // 0x1416433ec: mov r13, r12
    r13 = v7624;

    // 0x1416433f9: mov r12, r8
    r12 = v7632;

    // 0x141643400: add r12, rcx
    r12 = v7626;

    // 0x141643411: mov r10, qword ptr [rbp - 0x110]
    r10 = v3247;

    // 0x141643418: mov rax, r10
    rax = v7660;

    // 0x14164341b: xor rax, r11
    rax = v7658;

    // 0x141643422: mov rcx, rax
    rcx = v7671;

    // 0x141643429: mov rsi, rax
    rsi = v7671;

    // 0x141643440: mov rdx, r10
    rdx = v7660;

    // 0x141643443: xor rdx, r9
    rdx = v7707;

    // 0x14164344a: mov rcx, rdx
    rcx = v7718;

    // 0x141643451: mov rax, rdx
    rax = v7718;

    // 0x141643473: mov r9, r10
    r9 = v7660;

    // 0x141643476: xor r9, rdx
    r9 = v7769;

    // 0x14164347d: mov rcx, r9
    rcx = v7780;

    // 0x141643484: mov r11, r9
    r11 = v7780;

    // 0x1416434b2: or rdx, rcx
    rdx = v7811;

    // 0x1416434bf: xor r10, rax
    r10 = v7852;

    // 0x1416434c6: mov rcx, r10
    rcx = v7861;

    // 0x1416434cd: mov r9, r10
    r9 = v7861;

    // 0x1416434ee: mov r9, qword ptr [rbp - 0x10]
    r9 = v6193;

    // 0x1416434f2: or r9, qword ptr [rbp - 0x28]
    r9 = v7917;

    // 0x1416434fe: add rax, r8
    rax = v7654;

    // 0x141643503: or rcx, rdx
    rcx = v7845;

    // 0x14164350d: add rbx, rax
    rbx = v7932;

    // 0x141643510: add rbx, rsi
    rbx = v7954;

    // 0x141643517: mov r10, r9
    r10 = v7919;

    // 0x14164351e: sub r8, rbx
    r8 = v7654;

    // 0x141643521: add rdi, r8
    rdi = v7989;

    // 0x141643524: mov r9, qword ptr [rbp - 0x18]
    r9 = v6564;

    // 0x14164352c: sub rax, rbx
    rax = v7932;

    // 0x14164352f: sub rax, rdi
    rax = v8011;

    // 0x14164353c: add rcx, rax
    rcx = v8027;

    // 0x14164354d: add rax, r8
    rax = v7989;

    // 0x141643550: add rbx, r12
    rbx = v7646;

    // 0x141643553: sub rax, rdi
    rax = v8043;

    // 0x141643556: add rbx, rdi
    rbx = v8007;

    // 0x141643559: mov r13, qword ptr [rbp - 0x60]
    r13 = v6814;

    // 0x141643561: sub rax, rcx
    rax = v8059;

    // 0x141643564: add rbx, rcx
    rbx = v8077;

    // 0x141643567: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7111;

    // 0x14164356f: add rbx, rax
    rbx = v8099;

    // 0x14164357c: imul rax, qword ptr [rbp - 0x118]
    rax = t204;

    // 0x141643584: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5061;

    // 0x14164358b: or rcx, qword ptr [rbp - 0xe8]
    rcx = t205;

    // 0x141643592: setne cl
    rcx = t206;

    // 0x141643595: or cl, byte ptr [rbp - 2]
    rcx = t207;

    // 0x141643598: movzx edx, cl
    rdx = t208;

    // 0x14164359b: or rdx, rsi
    rdx = v8137;

    // 0x14164359e: imul rdx, qword ptr [rbp - 0x120]
    rdx = t209;

    // 0x1416435a6: add rdx, rax
    rdx = t210;

    // 0x1416435a9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6310;

    // 0x1416435b7: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x1416435c0: mov rax, qword ptr [rbp - 0x80]
    rax = v3643;

    // 0x1416435da: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1416435e1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7123;

    // 0x1416435e9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7494;

    // 0x141643607: setne cl
    rcx = t211;

    // 0x141643614: mov r11, qword ptr [rbp - 0x78]
    r11 = v3178;

    // 0x14164361b: mov r8, qword ptr [rbp - 0x50]
    r8 = v7197;

    // 0x14164361f: imul rsi, r8
    rsi = v8277;

    // 0x141643623: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4091;

    // 0x14164362d: mov rdi, rdx
    rdi = v8301;

    // 0x14164363d: imul rdx, r10
    rdx = v8313;

    // 0x141643641: mov r14, r10
    r14 = v7983;

    // 0x14164365c: mov rax, qword ptr [rbp - 0xb0]
    rax = v6535;

    // 0x141643663: sub rax, rdx
    rax = t212;

    // 0x141643666: sub rax, rsi
    rax = v8362;

    // 0x141643673: add r9, rax
    r9 = t213;

    // 0x14164367d: sub r15, rsi
    r15 = v8392;

    // 0x141643680: sub r15, r9
    r15 = v8400;

    // 0x14164369a: imul r10, r8
    r10 = v8426;

    // 0x1416436ab: imul rdi, r14
    rdi = v8434;

    // 0x1416436c7: mov r15, qword ptr [rbp - 0x18]
    r15 = v6564;

    // 0x1416436cf: sub r10, r8
    r10 = v8446;

    // 0x1416436df: mov rax, r13
    rax = v8075;

    // 0x1416436e6: sub r10, r14
    r10 = v8472;

    // 0x1416436f6: mov r10, qword ptr [rbp - 0x38]
    r10 = v7111;

    // 0x141643702: or r10, rax
    r10 = v8490;

    // 0x141643705: or cl, byte ptr [rbp - 1]
    rcx = t211;

    // 0x141643708: and cl, byte ptr [rbp - 0x40]
    rcx = t214;

    // 0x14164370e: or rax, r15
    rax = v8466;

    // 0x141643711: or rax, r10
    rax = v8524;

    // 0x141643714: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3219;

    // 0x14164371f: add rcx, qword ptr [rbp - 0x80]
    rcx = v3643;

    // 0x14164372b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3221;

    // 0x141643732: mov r15, qword ptr [rbp - 0x128]
    r15 = v3744;

    // 0x141643739: sub rcx, r15
    rcx = v8586;

    // 0x141643740: add rcx, r15
    rcx = v8588;

    // 0x14164374b: mov rax, qword ptr [rbp - 0x90]
    rax = v3234;

    // 0x14164375c: imul rcx, rax
    rcx = t215;

    // 0x141643764: add rcx, rax
    rcx = v8621;

    // 0x141643772: add rdx, rsi
    rdx = v8652;

    // 0x141643775: add rdx, r9
    rdx = v8660;

    // 0x141643785: add rax, rbx
    rax = v8516;

    // 0x141643790: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5442;

    // 0x141643797: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5926;

    // 0x1416437ae: imul rax, qword ptr [rbp - 0x70]
    rax = v8719;

    // 0x1416437d7: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8766;

    // 0x141643810: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3193;

    // 0x141643827: add rcx, rax
    rcx = v8849;

    // 0x14164383c: imul rax, qword ptr [rbp - 0x50]
    rax = v8876;

    // 0x141643847: add rax, r8
    rax = v8890;

    // 0x14164384a: add rax, r14
    rax = v8898;

    // 0x14164384d: add rax, r13
    rax = v8906;

    // 0x141643868: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8804;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8857;

    // 0x14038d65a: mov rsp, r12
    rsp = v8210;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;

    // 0x14038d691: mov r12, rsp
    r12 = v9759;

    // 0x141af85d9: mov rbp, rsp
    rbp = v9851;

    // 0x141af85e3: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141af860a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v9812;

    // 0x141af8619: sub r8, r9
    r8 = t225;

    // 0x141af866d: mov r10, rdx
    r10 = v10002;

    // 0x141af8670: xor r10, rsi
    r10 = v10004;

    // 0x141af8677: mov rcx, r10
    rcx = v10015;

    // 0x141af867e: mov rax, r10
    rax = v10015;

    // 0x141af8692: mov rbx, rdx
    rbx = v10002;

    // 0x141af8695: xor rbx, r11
    rbx = v10044;

    // 0x141af869c: mov rcx, rbx
    rcx = v10055;

    // 0x141af86a3: mov r14, rbx
    r14 = v10055;

    // 0x141af86e8: mov r11, rdx
    r11 = v10002;

    // 0x141af86f2: xor r11, r10
    r11 = v10146;

    // 0x141af86f9: mov rcx, r11
    rcx = v10168;

    // 0x141af8700: mov r14, r11
    r14 = v10168;

    // 0x141af8711: mov r13, rax
    r13 = v10091;

    // 0x141af873f: xor rdx, r10
    rdx = v10256;

    // 0x141af8746: mov rcx, rdx
    rcx = v10265;

    // 0x141af874d: mov rbx, rdx
    rbx = v10265;

    // 0x141af8772: mov rcx, qword ptr [r12]
    rcx = v9791;

    // 0x141af877d: mov rcx, qword ptr [r12 + 8]
    rcx = v8225;

    // 0x141af8786: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7612;

    // 0x141af87a1: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x141af87c1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8633;

    // 0x141af87dc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9899;

    // 0x141af87f3: imul rdi, rcx
    rdi = v9994;

    // 0x141af8814: mov r12, qword ptr [rbp - 0x10]
    r12 = v9941;

    // 0x141af8892: mov rax, qword ptr [rbp - 0x18]
    rax = v9886;

    // 0x141af88a2: imul r9, rdi
    r9 = v10625;

    // 0x141af88c4: imul r8, rcx
    r8 = v10658;

    // 0x141af88e1: mov rsi, r12
    rsi = v10496;

    // 0x141af88e8: add r11, rdx
    r11 = v10712;

    // 0x141af88f5: mov r12, r15
    r12 = v9912;

    // 0x141af892c: add r9, rdx
    r9 = v10782;

    // 0x141af8939: mov rdi, r10
    rdi = v10385;

    // 0x141af893c: xor rdi, rsi
    rdi = t226;

    // 0x141af893f: imul rdi, rsi
    rdi = t227;

    // 0x141af8943: mov rcx, rdi
    rcx = v10813;

    // 0x141af8946: shr rcx, 0x3c
    rcx = t228;

    // 0x141af894a: mov rdx, rdi
    rdx = v10813;

    // 0x141af894d: shr rdx, 0x20
    rdx = t229;

    // 0x141af8951: shr rdx, cl
    rdx = t230;

    // 0x141af8954: xor rdx, rdi
    rdx = t231;

    // 0x141af8961: mov rbx, r10
    rbx = v10385;

    // 0x141af8964: xor rbx, r8
    rbx = t232;

    // 0x141af8967: imul rbx, r8
    rbx = t233;

    // 0x141af896b: mov rcx, rbx
    rcx = v10860;

    // 0x141af896e: shr rcx, 0x3c
    rcx = t234;

    // 0x141af8972: mov rdi, rbx
    rdi = v10860;

    // 0x141af8975: shr rdi, 0x20
    rdi = t235;

    // 0x141af8979: shr rdi, cl
    rdi = t236;

    // 0x141af897c: imul rdx, rsi
    rdx = t237;

    // 0x141af8980: xor rdi, rbx
    rdi = t238;

    // 0x141af8983: imul rdi, r8
    rdi = t239;

    // 0x141af8987: xor rdi, rdx
    rdi = t240;

    // 0x141af8994: mov rbx, r10
    rbx = v10385;

    // 0x141af8997: xor rbx, r8
    rbx = t241;

    // 0x141af899a: imul rbx, r8
    rbx = t242;

    // 0x141af899e: mov rcx, rbx
    rcx = v10922;

    // 0x141af89a1: shr rcx, 0x3c
    rcx = t243;

    // 0x141af89a5: mov r14, rbx
    r14 = v10922;

    // 0x141af89a8: shr r14, 0x20
    r14 = t244;

    // 0x141af89ac: shr r14, cl
    r14 = t245;

    // 0x141af89b9: add rsi, rdi
    rsi = t246;

    // 0x141af89bc: xor r14, rbx
    r14 = t247;

    // 0x141af89bf: imul r14, r8
    r14 = t248;

    // 0x141af89c3: xor r14, rdx
    r14 = t249;

    // 0x141af89d0: xor r8, r14
    r8 = t250;

    // 0x141af89dd: mov rbx, r10
    rbx = v10385;

    // 0x141af89e4: xor rbx, rdi
    rbx = t251;

    // 0x141af89e7: imul rbx, rdi
    rbx = t252;

    // 0x141af89eb: mov rcx, rbx
    rcx = v11010;

    // 0x141af89ee: shr rcx, 0x3c
    rcx = t253;

    // 0x141af89f2: mov r14, rbx
    r14 = v11010;

    // 0x141af89f5: shr r14, 0x20
    r14 = t254;

    // 0x141af89f9: shr r14, cl
    r14 = t255;

    // 0x141af89fc: xor r14, rbx
    r14 = t256;

    // 0x141af89ff: imul r14, rdi
    r14 = t257;

    // 0x141af8a03: xor r14, rdx
    r14 = t258;

    // 0x141af8a10: xor rcx, r14
    rcx = t259;

    // 0x141af8a15: or rcx, r8
    rcx = t260;

    // 0x141af8a18: sete dil
    rdi = t261;

    // 0x141af8a26: mov rbx, r10
    rbx = v10385;

    // 0x141af8a29: xor rbx, r8
    rbx = t262;

    // 0x141af8a2c: imul rbx, r8
    rbx = t263;

    // 0x141af8a30: mov rcx, rbx
    rcx = v11093;

    // 0x141af8a33: shr rcx, 0x3c
    rcx = t264;

    // 0x141af8a37: mov r14, rbx
    r14 = v11093;

    // 0x141af8a3a: shr r14, 0x20
    r14 = t265;

    // 0x141af8a3e: shr r14, cl
    r14 = t266;

    // 0x141af8a41: xor r14, rbx
    r14 = t267;

    // 0x141af8a44: imul r14, r8
    r14 = t268;

    // 0x141af8a48: xor r14, rdx
    r14 = t269;

    // 0x141af8a5b: sete r10b
    r10 = t270;

    // 0x141af8a5f: and r10d, edi
    r10 = t271;

    // 0x141af8a62: imul r10, rsi
    r10 = t272;

    // 0x141af8a70: mov rax, qword ptr [rbp - 0x28]
    rax = v9899;

    // 0x141af8a74: mov rdi, rax
    rdi = v11173;

    // 0x141af8a77: xor rdi, rdx
    rdi = v11171;

    // 0x141af8a7e: mov rcx, rdi
    rcx = v11184;

    // 0x141af8a85: mov rsi, rdi
    rsi = v11184;

    // 0x141af8a99: mov r14, rax
    r14 = v11173;

    // 0x141af8a9c: xor r14, rbx
    r14 = v11213;

    // 0x141af8aa3: mov rcx, r14
    rcx = v11224;

    // 0x141af8aaa: mov r15, r14
    r15 = v11224;

    // 0x141af8ad2: mov r14, rcx
    r14 = v11284;

    // 0x141af8ae6: mov rdi, rax
    rdi = v11173;

    // 0x141af8ae9: xor rdi, rdx
    rdi = v11304;

    // 0x141af8af0: mov rcx, rdi
    rcx = v11315;

    // 0x141af8af7: mov rbx, rdi
    rbx = v11315;

    // 0x141af8b3d: sub r8, r10
    r8 = t273;

    // 0x141af8b40: add r8, 0x27638
    r8 = t274;

    // 0x141af8b47: imul r8, rcx
    r8 = v11425;

    // 0x141af8b4b: mov rcx, r14
    rcx = v11291;

    // 0x141af8b5e: mov rdx, rax
    rdx = v11173;

    // 0x141af8b61: mov r14, rax
    r14 = v11173;

    // 0x141af8b64: xor r14, rdi
    r14 = v11448;

    // 0x141af8b6b: mov rcx, r14
    rcx = v11461;

    // 0x141af8b72: mov r15, r14
    r15 = v11461;

    // 0x141af8bb9: mov r14, rcx
    r14 = v11554;

    // 0x141af8bca: mov rdi, rdx
    rdi = v11450;

    // 0x141af8bcd: xor rdi, rax
    rdi = v11574;

    // 0x141af8bd4: mov rcx, rdi
    rcx = v11585;

    // 0x141af8bdb: mov rdx, rdi
    rdx = v11585;

    // 0x141af8bf6: mov rax, qword ptr [rbp - 0x90]
    rax = v10333;

    // 0x141af8bfd: add rax, r10
    rax = t275;

    // 0x141af8c04: add r10, r8
    r10 = t276;

    // 0x141af8c07: mov rax, rdx
    rax = v11625;

    // 0x141af8c0a: sub rax, r10
    rax = t277;

    // 0x141af8c17: add r13, rax
    r13 = t278;

    // 0x141af8c24: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10387;

    // 0x141af8c28: mov rdi, rdx
    rdi = v11694;

    // 0x141af8c2b: xor rdi, rsi
    rdi = v11692;

    // 0x141af8c32: mov rcx, rdi
    rcx = v11705;

    // 0x141af8c39: mov rax, rdi
    rax = v11705;

    // 0x141af8c40: shr rax, cl
    rax = v11720;

    // 0x141af8c4d: mov r11, rdx
    r11 = v11694;

    // 0x141af8c50: mov r15, rdx
    r15 = v11694;

    // 0x141af8c53: xor r11, r9
    r11 = v11734;

    // 0x141af8c5a: mov rcx, r11
    rcx = v11747;

    // 0x141af8c61: mov rbx, r11
    rbx = v11747;

    // 0x141af8c89: mov rbx, rcx
    rbx = v11807;

    // 0x141af8c9d: mov rdi, rdx
    rdi = v11694;

    // 0x141af8ca0: xor rdi, rsi
    rdi = v11827;

    // 0x141af8ca7: mov rcx, rdi
    rcx = v11838;

    // 0x141af8cae: mov r9, rdi
    r9 = v11838;

    // 0x141af8ce9: add r10, r13
    r10 = v11664;

    // 0x141af8cf6: sub r11, r10
    r11 = t279;

    // 0x141af8d03: imul r11, rcx
    r11 = v11941;

    // 0x141af8d07: mov rcx, rbx
    rcx = v11814;

    // 0x141af8d1a: mov r9, r15
    r9 = v11738;

    // 0x141af8d1d: mov rdi, r15
    rdi = v11738;

    // 0x141af8d20: xor rdi, rsi
    rdi = v11977;

    // 0x141af8d27: mov rcx, rdi
    rcx = v11990;

    // 0x141af8d2e: mov r14, rdi
    r14 = v11990;

    // 0x141af8d66: mov rdi, r9
    rdi = v11979;

    // 0x141af8d69: xor rdi, rsi
    rdi = v12073;

    // 0x141af8d70: mov rcx, rdi
    rcx = v12084;

    // 0x141af8d77: mov r14, rdi
    r14 = v12084;

    // 0x141af8d91: sub r14, r10
    r14 = t280;

    // 0x141af8d94: sub r14, r11
    r14 = t281;

    // 0x141af8da1: add r9, r14
    r9 = t282;

    // 0x141af8dae: mov r12, qword ptr [rbp - 0x28]
    r12 = v9899;

    // 0x141af8db2: mov rbx, r12
    rbx = v12168;

    // 0x141af8db5: xor rbx, rdi
    rbx = v12166;

    // 0x141af8dbc: mov rcx, rbx
    rcx = v12179;

    // 0x141af8dc3: mov r14, rbx
    r14 = v12179;

    // 0x141af8dd1: lea rax, [r11 + r9]
    rax = v11962;

    // 0x141af8de6: sub rsi, r10
    rsi = t283;

    // 0x141af8de9: sub rsi, rax
    rsi = t284;

    // 0x141af8dfd: mov r13, r12
    r13 = v12168;

    // 0x141af8e00: xor r13, rbx
    r13 = v12254;

    // 0x141af8e07: mov rcx, r13
    rcx = v12265;

    // 0x141af8e0e: mov rdi, r13
    rdi = v12265;

    // 0x141af8e15: shr rdi, cl
    rdi = v12280;

    // 0x141af8e39: mov rax, r12
    rax = v12168;

    // 0x141af8e3c: xor rax, r13
    rax = v12321;

    // 0x141af8e43: mov rcx, rax
    rcx = v12332;

    // 0x141af8e4a: mov r14, rax
    r14 = v12332;

    // 0x141af8e68: mov rax, r12
    rax = v12168;

    // 0x141af8e6b: xor rax, rdx
    rax = v12379;

    // 0x141af8e72: mov rcx, rax
    rcx = v12390;

    // 0x141af8e79: mov r13, rax
    r13 = v12390;

    // 0x141af8e80: shr r13, cl
    r13 = v12405;

    // 0x141af8eaa: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10736;

    // 0x141af8eb3: mov r12, qword ptr [rbp - 0x10]
    r12 = v9941;

    // 0x141af8ee4: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10002;

    // 0x141af8eeb: xor rdi, rax
    rdi = v12524;

    // 0x141af8ef2: mov rcx, rdi
    rcx = v12535;

    // 0x141af8ef9: mov rdx, rdi
    rdx = v12535;

    // 0x141af8f15: sub rdx, r10
    rdx = t285;

    // 0x141af8f18: sub rdx, r11
    rdx = t286;

    // 0x141af8f1b: sub rdx, r9
    rdx = v12604;

    // 0x141af8f1e: sub rdx, rsi
    rdx = v12612;

    // 0x141af8f2b: add rax, rdx
    rax = t287;

    // 0x141af8f2e: add r8, qword ptr [rbp - 0x20]
    r8 = t288;

    // 0x141af8f32: add r8, qword ptr [rbp - 0xb8]
    r8 = v12638;

    // 0x141af8f39: add r8, qword ptr [rbp - 0xa8]
    r8 = t289;

    // 0x141af8f40: add r8, rsi
    r8 = v12654;

    // 0x141af8f4d: add rcx, r8
    rcx = t290;

    // 0x141af8f54: add rcx, rax
    rcx = v12672;

    // 0x141af8f57: mov r12, rcx
    r12 = v12684;

    // 0x141af8f68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10736;

    // 0x141af8f6f: mov rax, qword ptr [rbp - 0x40]
    rax = v10346;

    // 0x141af8f73: mov r11, qword ptr [rbp - 0x18]
    r11 = v9886;

    // 0x141af8f77: sub rax, r11
    rax = t291;

    // 0x141af8f7a: sub rax, rsi
    rax = t292;

    // 0x141af8f87: add r9, rax
    r9 = t293;

    // 0x141af8f8a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11530;

    // 0x141af8fa6: mov r10, qword ptr [rbp - 0x100]
    r10 = v10583;

    // 0x141af8fbd: or r15, qword ptr [rbp - 0xc0]
    r15 = v11949;

    // 0x141af8fcd: mov rdx, r15
    rdx = v12797;

    // 0x141af8fd0: or rdx, r13
    rdx = v12829;

    // 0x141af8fd6: or rdx, rax
    rdx = v12831;

    // 0x141af8fd9: imul r9, rdx
    r9 = v12738;

    // 0x141af8fea: mov r13, rdi
    r13 = v12707;

    // 0x141af8ff0: sub rax, r9
    rax = t294;

    // 0x141af8ffd: add rdi, rax
    rdi = t295;

    // 0x141af9003: add rsi, r9
    rsi = t296;

    // 0x141af9010: add rax, rsi
    rax = t297;

    // 0x141af9017: add rax, rdi
    rax = v12906;

    // 0x141af901a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10387;

    // 0x141af901e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10359;

    // 0x141af9025: sub rsi, rdi
    rsi = t298;

    // 0x141af902c: add rsi, rdi
    rsi = v12928;

    // 0x141af902f: mov rdi, rsi
    rdi = v12942;

    // 0x141af9032: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12053;

    // 0x141af903d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10426;

    // 0x141af9058: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9768;

    // 0x141af9088: mov rax, qword ptr [rbp - 0x118]
    rax = v10372;

    // 0x141af90a0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11402;

    // 0x141af90a7: imul r9, rcx
    r9 = v13079;

    // 0x141af90ae: sub rax, qword ptr [rbp - 0x78]
    rax = t299;

    // 0x141af90b2: add rax, r8
    rax = t300;

    // 0x141af90bf: add r8, rax
    r8 = t301;

    // 0x141af90cf: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9899;

    // 0x141af90e3: mov rdi, r14
    rdi = v12571;

    // 0x141af90e6: or rdi, rdx
    rdi = v12840;

    // 0x141af90e9: imul rdi, r11
    rdi = v13142;

    // 0x141af90fa: mov r11, qword ptr [rbp - 0x40]
    r11 = v12759;

    // 0x141af90fe: or r11, r10
    r11 = v12777;

    // 0x141af9104: xor r15, qword ptr [rbp - 0x80]
    r15 = v13165;

    // 0x141af9108: mov r10, qword ptr [rbp - 0x50]
    r10 = v10413;

    // 0x141af910c: sub r10, r15
    r10 = t302;

    // 0x141af910f: imul r10, rdx
    r10 = v13199;

    // 0x141af9127: sub rax, r10
    rax = t303;

    // 0x141af9134: add r13, rax
    r13 = t304;

    // 0x141af9137: mov rax, rcx
    rax = v13081;

    // 0x141af9144: imul rax, rcx
    rax = v13259;

    // 0x141af9148: mov r12, qword ptr [rbp - 0xb0]
    r12 = v12484;

    // 0x141af914f: mov rdx, r11
    rdx = v13175;

    // 0x141af9152: or rdx, r12
    rdx = v13265;

    // 0x141af9155: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11554;

    // 0x141af9159: or rdx, rcx
    rdx = v13276;

    // 0x141af915c: mov r11, qword ptr [rbp - 0x38]
    r11 = v12797;

    // 0x141af9160: or rdx, r11
    rdx = v13285;

    // 0x141af9174: sub rax, r10
    rax = v13261;

    // 0x141af9184: imul rbx, r11
    rbx = v13318;

    // 0x141af919c: sub rax, r11
    rax = v13330;

    // 0x141af919f: mov rcx, rax
    rcx = v13352;

    // 0x141af91b3: or rdx, r14
    rdx = v13287;

    // 0x141af91be: or r14, r12
    r14 = v13265;

    // 0x141af91c5: or r14, rsi
    r14 = v13398;

    // 0x141af91d0: add r14, qword ptr [rbp - 0x88]
    r14 = v10426;

    // 0x141af91d7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9768;

    // 0x141af91e2: add r8, qword ptr [rbp - 0x78]
    r8 = v10385;

    // 0x141af91f4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10400;

    // 0x141af91fb: imul rdx, rsi
    rdx = v13464;

    // 0x141af9209: mov rdx, rcx
    rdx = v13419;

    // 0x141af920c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13207;

    // 0x141af9210: add rcx, r15
    rcx = t305;

    // 0x141af9213: add r13, rcx
    r13 = v13499;

    // 0x141af922b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10333;

    // 0x141af924e: sub rdi, rsi
    rdi = v13537;

    // 0x141af9251: mov r8, rdi
    r8 = v13567;

    // 0x141af9265: add rsi, rcx
    rsi = v13528;

    // 0x141af9275: add rcx, rdi
    rcx = v13601;

    // 0x141af927f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13060;

    // 0x141af9283: add rcx, qword ptr [rbp - 0x20]
    rcx = t306;

    // 0x141af928e: add r9, r10
    r9 = v13087;

    // 0x141af9294: add r9, r11
    r9 = v13657;

    // 0x141af9297: add r9, rax
    r9 = v13665;

    // 0x141af92a7: add rax, qword ptr [rbp - 0x10]
    rax = t307;

    // 0x141af92ab: mov r12, rdx
    r12 = v13495;

    // 0x141af92b5: pop rbp
    rbp = v8948;

    // 0x14039396d: mov rsp, r12
    rsp = v13699;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12918;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12950;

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
    rsi = v13411;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13432;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13182;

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
    r10 = v8150;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13476;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13507;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039397d: ret
    rsp = 0x7fff001ff2d0;

    // 0x1403b4b71: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4b76;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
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
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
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
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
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
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b4b80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142511f28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142511f39: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416424c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416424fe: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8040da1eae293eb;

    // 0x141642501: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141642512: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf8040da1eae293ec;

    // 0x141642529: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe44bfc055989126;

    // 0x14164253a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe44bfc055989125;

    // 0x141642540: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141642551: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t392;
    *(uint8_t*)0x7fff001fed46 = t393;
    *(uint8_t*)0x7fff001fed45 = t394;
    *(uint8_t*)0x7fff001fed44 = t395;
    *(uint8_t*)0x7fff001fed43 = t396;
    *(uint8_t*)0x7fff001fed42 = t397;
    *(uint8_t*)0x7fff001fed41 = t398;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141642568: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t399;
    *(uint8_t*)0x7fff001fee1e = t400;
    *(uint8_t*)0x7fff001fee1d = t401;
    *(uint8_t*)0x7fff001fee1c = t402;
    *(uint8_t*)0x7fff001fee1b = t403;
    *(uint8_t*)0x7fff001fee1a = t404;
    *(uint8_t*)0x7fff001fee19 = t405;
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x141642584: xor eax, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x141642587: imul edi, eax
    *(bytes<0>*)<sym> = t407;

    // 0x1416425af: xor r8d, r9d
    *(bytes<0>*)<sym> = t408;

    // 0x1416425b2: imul eax, r8d
    *(bytes<0>*)<sym> = t409;

    // 0x1416425bb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t410;
    *(uint8_t*)0x7fff001fed2e = t411;
    *(uint8_t*)0x7fff001fed2d = t412;
    *(uint8_t*)0x7fff001fed2c = t413;
    *(uint8_t*)0x7fff001fed2b = t414;
    *(uint8_t*)0x7fff001fed2a = t415;
    *(uint8_t*)0x7fff001fed29 = t416;
    *(uint64_t*)0x7fff001fed28 = v3018;

    // 0x1416425c2: xor eax, edi
    *(bytes<0>*)<sym> = t417;

    // 0x1416425cc: imul r8d, r8d, 0x5f593aad
    *(bytes<0>*)<sym> = t418;

    // 0x1416425d3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t419;
    *(uint8_t*)0x7fff001fedee = t420;
    *(uint8_t*)0x7fff001feded = t421;
    *(uint8_t*)0x7fff001fedec = t422;
    *(uint8_t*)0x7fff001fedeb = t423;
    *(uint8_t*)0x7fff001fedea = t424;
    *(uint8_t*)0x7fff001fede9 = t425;
    *(uint64_t*)0x7fff001fede8 = v3057;

    // 0x1416425da: shl edi, cl
    *(bytes<0>*)<sym> = t426;

    // 0x1416425e0: xor edi, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x1416425e6: mov ecx, eax
    *(bytes<0>*)<sym> = t428;

    // 0x1416425e8: shr r8d, cl
    *(bytes<0>*)<sym> = t429;

    // 0x1416425eb: xor r8d, edi
    *(bytes<0>*)<sym> = t430;

    // 0x1416425ee: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t431;
    *(uint8_t*)0x7fff001fed1e = t432;
    *(uint8_t*)0x7fff001fed1d = t433;
    *(uint8_t*)0x7fff001fed1c = t434;
    *(uint8_t*)0x7fff001fed1b = t435;
    *(uint8_t*)0x7fff001fed1a = t436;
    *(uint8_t*)0x7fff001fed19 = t437;
    *(uint64_t*)0x7fff001fed18 = v3119;

    // 0x1416425f5: mov eax, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x141642617: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t439;
    *(uint8_t*)0x7fff001fed16 = t440;
    *(uint8_t*)0x7fff001fed15 = t441;
    *(uint8_t*)0x7fff001fed14 = t442;
    *(uint8_t*)0x7fff001fed13 = t443;
    *(uint8_t*)0x7fff001fed12 = t444;
    *(uint8_t*)0x7fff001fed11 = t445;
    *(uint64_t*)0x7fff001fed10 = v3159;

    // 0x141642622: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0xe3;
    *(uint8_t*)0x7fff001fedbd = 0x25;
    *(uint8_t*)0x7fff001fedbc = 0xac;
    *(uint8_t*)0x7fff001fedbb = 0xcd;
    *(uint8_t*)0x7fff001fedba = 0x75;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v3178;

    // 0x141642636: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3193;

    // 0x141642645: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3206;

    // 0x141642659: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t446;
    *(uint8_t*)0x7fff001fed06 = t447;
    *(uint8_t*)0x7fff001fed05 = t448;
    *(uint8_t*)0x7fff001fed04 = t449;
    *(uint8_t*)0x7fff001fed03 = t450;
    *(uint8_t*)0x7fff001fed02 = t451;
    *(uint8_t*)0x7fff001fed01 = t452;
    *(uint64_t*)0x7fff001fed00 = v3221;

    // 0x141642668: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t453;
    *(uint8_t*)0x7fff001feda6 = t454;
    *(uint8_t*)0x7fff001feda5 = t455;
    *(uint8_t*)0x7fff001feda4 = t456;
    *(uint8_t*)0x7fff001feda3 = t457;
    *(uint8_t*)0x7fff001feda2 = t458;
    *(uint8_t*)0x7fff001feda1 = t459;
    *(uint64_t*)0x7fff001feda0 = v3234;

    // 0x141642673: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3247;

    // 0x1416426f2: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2845;

    // 0x1416426f6: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001ff098 = v3347;

    // 0x141642721: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
    *(uint64_t*)0x7fff001feda8 = v3219;

    // 0x141642768: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2864;

    // 0x141642789: mov word ptr [rsi + rdx], ax
    *(uint16_t*)0x7fff001fedd8 = 0xd72a;

    // 0x14164279a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3191;

    // 0x1416427c9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3643;

    // 0x141642837: lea r10d, [r15 + rdi]
    *(bytes<0>*)<sym> = t467;

    // 0x14164283b: and r10d, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x141642841: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3744;

    // 0x14164285b: cmp ebx, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x141642862: lea ebx, [r9 + r13]
    *(bytes<0>*)<sym> = t470;

    // 0x141642873: and r11d, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x141642881: add r15d, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x141642884: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14164288e: cmp eax, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x141642897: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t471;

    // 0x1416428a0: and eax, r9d
    *(bytes<0>*)<sym> = t474;

    // 0x1416428a3: or eax, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x1416428a6: add eax, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x1416428ce: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xce;
    *(uint8_t*)0x7fff001fee06 = 0x8d;
    *(uint8_t*)0x7fff001fee05 = 0x45;
    *(uint8_t*)0x7fff001fee04 = 0x3e;
    *(uint8_t*)0x7fff001fee03 = 0xdd;
    *(uint8_t*)0x7fff001fee02 = 0xb6;
    *(uint8_t*)0x7fff001fee01 = 0xb9;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x141642928: lea ebx, [rax + rdi]
    *(bytes<0>*)<sym> = t467;

    // 0x14164292b: and ebx, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x141642933: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4091;

    // 0x141642943: cmp esi, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x141642948: add r13d, eax
    *(bytes<0>*)<sym> = t479;

    // 0x14164294e: and ecx, edi
    *(bytes<0>*)<sym> = t480;

    // 0x14164295e: add esi, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x141642963: cmp r10d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x14164296c: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t482;

    // 0x141642976: and ecx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x141642978: or ecx, edi
    *(bytes<0>*)<sym> = t484;

    // 0x14164297a: add ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x141642992: and ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141642994: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t487;

    // 0x14164299e: sub r11d, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1416429a1: sub r11d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x1416429b0: and edi, esi
    *(bytes<0>*)<sym> = t490;

    // 0x1416429b2: and eax, esi
    *(bytes<0>*)<sym> = t491;

    // 0x1416429b4: and r11d, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1416429ba: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4075;

    // 0x1416429c8: shr r12d, 0xc
    *(bytes<0>*)<sym> = t493;

    // 0x1416429cc: lea edx, [r15 + r12]
    *(bytes<0>*)<sym> = t494;

    // 0x1416429d0: and r12d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x1416429d6: shr r10d, 0xb
    *(bytes<0>*)<sym> = t496;

    // 0x1416429dd: cmp di, ax
    *(bytes<0>*)<sym> = t497;

    // 0x1416429e7: cmp r11w, ax
    *(bytes<0>*)<sym> = t498;

    // 0x1416429ef: add edx, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1416429f4: and eax, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1416429f6: sub edx, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x1416429f9: sub edx, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x1416429fc: and esi, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1416429fe: shl edx, 0xc
    *(bytes<0>*)<sym> = t504;

    // 0x141642a01: or edx, r11d
    *(bytes<0>*)<sym> = t505;

    // 0x141642a0d: shr r11d, 0x18
    *(bytes<0>*)<sym> = t506;

    // 0x141642a11: shr ecx, 0x17
    *(bytes<0>*)<sym> = t507;

    // 0x141642a14: cmp r12w, ax
    *(bytes<0>*)<sym> = t508;

    // 0x141642a1c: add r15d, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x141642a1f: test r15d, 0xfff
    *(bytes<0>*)<sym> = t510;

    // 0x141642a30: cmp si, ax
    *(bytes<0>*)<sym> = t511;

    // 0x141642a36: add r10d, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x141642a39: neg r10d
    *(bytes<0>*)<sym> = t513;

    // 0x141642a3c: test r10d, 0xfff
    *(bytes<0>*)<sym> = t514;

    // 0x141642a59: movzx eax, r11b
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x141642a5d: shl eax, 0x18
    *(bytes<0>*)<sym> = t517;

    // 0x141642a60: and edx, 0xffffff
    *(bytes<0>*)<sym> = t518;

    // 0x141642a66: or edx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x141642a76: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4709;

    // 0x141642b58: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t520;
    *(uint8_t*)0x7fff001fed4e = t521;
    *(uint8_t*)0x7fff001fed4d = t522;
    *(uint8_t*)0x7fff001fed4c = t523;
    *(uint8_t*)0x7fff001fed4b = t524;
    *(uint8_t*)0x7fff001fed4a = t525;
    *(uint8_t*)0x7fff001fed49 = t526;
    *(uint64_t*)0x7fff001fed48 = v4967;

    // 0x141642b87: mov dword ptr [rbx + r14], edx
    *(uint8_t*)0x7fff001feddb = t527;
    *(uint8_t*)0x7fff001fedda = t528;
    *(uint8_t*)0x7fff001fedd9 = t529;
    *(uint32_t*)0x7fff001fedd8 = v4697;

    // 0x141642ba5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t530;
    *(uint8_t*)0x7fff001fed56 = t531;
    *(uint8_t*)0x7fff001fed55 = t532;
    *(uint8_t*)0x7fff001fed54 = t533;
    *(uint8_t*)0x7fff001fed53 = t534;
    *(uint8_t*)0x7fff001fed52 = t535;
    *(uint8_t*)0x7fff001fed51 = t536;
    *(uint64_t*)0x7fff001fed50 = v5061;

    // 0x141642bb0: and r15d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141642bd7: mov qword ptr [r8 + r14], rax
    *(uint8_t*)0x7fff001feddf = t538;
    *(uint8_t*)0x7fff001fedde = t539;
    *(uint8_t*)0x7fff001feddd = t540;
    *(uint8_t*)0x7fff001feddc = t541;
    *(uint8_t*)0x7fff001feddb = t542;
    *(uint8_t*)0x7fff001fedda = t543;
    *(uint8_t*)0x7fff001fedd9 = t544;
    *(uint64_t*)0x7fff001fedd8 = v5116;

    // 0x141642cdb: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5410;

    // 0x141642cf0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5427;

    // 0x141642cfa: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xa0;
    *(uint8_t*)0x7fff001fed3e = 0xef;
    *(uint8_t*)0x7fff001fed3d = 0x29;
    *(uint8_t*)0x7fff001fed3c = 0x59;
    *(uint8_t*)0x7fff001fed3b = 0x8e;
    *(uint8_t*)0x7fff001fed3a = 0x51;
    *(uint8_t*)0x7fff001fed39 = 0x83;
    *(uint64_t*)0x7fff001fed38 = v5442;

    // 0x141642d50: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x295fed51df6ff27;

    // 0x141642d60: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5558;

    // 0x141642e4e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141642e5e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5855;

    // 0x141642e91: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xd5;
    *(uint8_t*)0x7fff001fed5e = 0xbd;
    *(uint8_t*)0x7fff001fed5d = 0x22;
    *(uint8_t*)0x7fff001fed5c = 0xa4;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0xec;
    *(uint8_t*)0x7fff001fed59 = 0xe5;
    *(uint64_t*)0x7fff001fed58 = v5926;

    // 0x141642f21: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5b;
    *(uint8_t*)0x7fff001fed76 = 0x5e;
    *(uint8_t*)0x7fff001fed75 = 0x3d;
    *(uint8_t*)0x7fff001fed74 = 0x2d;
    *(uint8_t*)0x7fff001fed73 = 0xf5;
    *(uint8_t*)0x7fff001fed72 = 0x26;
    *(uint8_t*)0x7fff001fed71 = 0x47;
    *(uint64_t*)0x7fff001fed70 = v6089;

    // 0x141642f64: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x41;
    *(uint8_t*)0x7fff001fed6e = 0x98;
    *(uint8_t*)0x7fff001fed6d = 0x29;
    *(uint8_t*)0x7fff001fed6c = 0xc8;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xb6;
    *(uint8_t*)0x7fff001fed69 = 0xc5;
    *(uint64_t*)0x7fff001fed68 = v6169;

    // 0x141642f78: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6193;

    // 0x141642fd7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xe0;
    *(uint8_t*)0x7fff001fed7e = 0xf;
    *(uint8_t*)0x7fff001fed7d = 0xc;
    *(uint8_t*)0x7fff001fed7c = 0x49;
    *(uint8_t*)0x7fff001fed7b = 0x60;
    *(uint8_t*)0x7fff001fed7a = 0xd1;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v6310;

    // 0x14164300d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6372;

    // 0x14164301b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x23;
    *(uint8_t*)0x7fff001fed66 = 0x59;
    *(uint8_t*)0x7fff001fed65 = 0xb5;
    *(uint8_t*)0x7fff001fed64 = 0x5a;
    *(uint8_t*)0x7fff001fed63 = 0x9d;
    *(uint8_t*)0x7fff001fed62 = 0xe6;
    *(uint8_t*)0x7fff001fed61 = 0x1c;
    *(uint64_t*)0x7fff001fed60 = v6401;

    // 0x141643040: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xf8;
    *(uint8_t*)0x7fff001fed9e = 0xf6;
    *(uint8_t*)0x7fff001fed9d = 0xe7;
    *(uint8_t*)0x7fff001fed9c = 0x7b;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x70;
    *(uint8_t*)0x7fff001fed99 = 0x29;
    *(uint64_t*)0x7fff001fed98 = v6221;

    // 0x14164308a: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t545;
    *(uint8_t*)0x7fff001fed86 = t546;
    *(uint8_t*)0x7fff001fed85 = t547;
    *(uint8_t*)0x7fff001fed84 = t548;
    *(uint8_t*)0x7fff001fed83 = t549;
    *(uint8_t*)0x7fff001fed82 = t550;
    *(uint8_t*)0x7fff001fed81 = t551;
    *(uint64_t*)0x7fff001fed80 = v6535;

    // 0x14164309d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6564;

    // 0x14164316f: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6814;

    // 0x1416431b5: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6889;

    // 0x1416431d2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcab2282fc2d8880f;

    // 0x14164325c: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x58;
    *(uint8_t*)0x7fff001fee16 = 0x4f;
    *(uint8_t*)0x7fff001fee15 = 0xe2;
    *(uint8_t*)0x7fff001fee14 = 0x7a;
    *(uint8_t*)0x7fff001fee13 = 0xc3;
    *(uint8_t*)0x7fff001fee12 = 0xe4;
    *(uint8_t*)0x7fff001fee11 = 0x9f;
    *(uint64_t*)0x7fff001fee10 = v7123;

    // 0x1416432af: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7197;

    // 0x141643338: shl edx, cl
    *(bytes<0>*)<sym> = t552;

    // 0x141643347: xor edx, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x141643354: shr esi, cl
    *(bytes<0>*)<sym> = t554;

    // 0x141643356: xor esi, edx
    *(bytes<0>*)<sym> = t555;

    // 0x141643362: shl edx, cl
    *(bytes<0>*)<sym> = t556;

    // 0x141643367: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7111;

    // 0x141643372: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t557;
    *(uint8_t*)0x7fff001fedee = t558;
    *(uint8_t*)0x7fff001feded = t559;
    *(uint8_t*)0x7fff001fedec = t560;
    *(uint8_t*)0x7fff001fedeb = t561;
    *(uint8_t*)0x7fff001fedea = t562;
    *(uint8_t*)0x7fff001fede9 = t563;
    *(uint64_t*)0x7fff001fede8 = v7494;

    // 0x141643376: xor edx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x141643378: not edx
    *(bytes<0>*)<sym> = t565;

    // 0x141643598: movzx edx, cl
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x1416435c4: sub qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
    *(uint64_t*)0x7fff001feda8 = v3219;

    // 0x1416435e5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x58;
    *(uint8_t*)0x7fff001fee46 = 0x4f;
    *(uint8_t*)0x7fff001fee45 = 0xe2;
    *(uint8_t*)0x7fff001fee44 = 0x7a;
    *(uint8_t*)0x7fff001fee43 = 0xc3;
    *(uint8_t*)0x7fff001fee42 = 0xe4;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v8212;

    // 0x1416435ed: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t568;
    *(uint8_t*)0x7fff001fee4e = t569;
    *(uint8_t*)0x7fff001fee4d = t570;
    *(uint8_t*)0x7fff001fee4c = t571;
    *(uint8_t*)0x7fff001fee4b = t572;
    *(uint8_t*)0x7fff001fee4a = t573;
    *(uint8_t*)0x7fff001fee49 = t574;
    *(uint64_t*)0x7fff001fee48 = v8225;

    // 0x1416435f2: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t575;
    *(uint8_t*)0x7fff001fee76 = t576;
    *(uint8_t*)0x7fff001fee75 = t577;
    *(uint8_t*)0x7fff001fee74 = t578;
    *(uint8_t*)0x7fff001fee73 = t579;
    *(uint8_t*)0x7fff001fee72 = t580;
    *(uint8_t*)0x7fff001fee71 = t581;
    *(uint64_t*)0x7fff001fee70 = v7612;

    // 0x1416435f7: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8103;

    // 0x1416435ff: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = t582;
    *(uint8_t*)0x7fff001fef6e = t583;
    *(uint8_t*)0x7fff001fef6d = t584;
    *(uint8_t*)0x7fff001fef6c = t585;
    *(uint8_t*)0x7fff001fef6b = t586;
    *(uint8_t*)0x7fff001fef6a = t587;
    *(uint8_t*)0x7fff001fef69 = t588;
    *(uint64_t*)0x7fff001fef68 = v8150;

    // 0x141643644: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7983;

    // 0x141643723: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8567;

    // 0x141643743: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8602;

    // 0x141643767: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v8633;

    // 0x141643788: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8686;

    // 0x1416437f2: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8804;

    // 0x14164382a: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8857;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v8952;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff287 = v2644;
    *(uint8_t*)0x7fff001ff286 = v2645;
    *(uint8_t*)0x7fff001ff285 = v2646;
    *(uint8_t*)0x7fff001ff284 = v2647;
    *(uint8_t*)0x7fff001ff283 = v2648;
    *(uint8_t*)0x7fff001ff282 = v2649;
    *(uint8_t*)0x7fff001ff281 = v2650;
    *(uint8_t*)0x7fff001ff280 = v2651;
    *(uint8_t*)0x7fff001ff27f = v8642;
    *(uint8_t*)0x7fff001ff27e = v8643;
    *(uint8_t*)0x7fff001ff27d = v8644;
    *(uint8_t*)0x7fff001ff27c = v8645;
    *(uint8_t*)0x7fff001ff27b = v8646;
    *(uint8_t*)0x7fff001ff27a = v8647;
    *(uint8_t*)0x7fff001ff279 = v8648;
    *(uint128_t*)0x7fff001ff278 = v9038;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff237 = v8261;
    *(uint8_t*)0x7fff001ff236 = v8262;
    *(uint8_t*)0x7fff001ff235 = v8263;
    *(uint8_t*)0x7fff001ff234 = v8264;
    *(uint8_t*)0x7fff001ff233 = v8265;
    *(uint8_t*)0x7fff001ff232 = v8266;
    *(uint8_t*)0x7fff001ff231 = v8267;
    *(uint8_t*)0x7fff001ff230 = v8268;
    *(uint8_t*)0x7fff001ff22f = v2524;
    *(uint8_t*)0x7fff001ff22e = v2525;
    *(uint8_t*)0x7fff001ff22d = v2526;
    *(uint8_t*)0x7fff001ff22c = v2527;
    *(uint8_t*)0x7fff001ff22b = v2528;
    *(uint8_t*)0x7fff001ff22a = v2529;
    *(uint8_t*)0x7fff001ff229 = v2530;
    *(uint128_t*)0x7fff001ff228 = v9189;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v2494;
    *(uint8_t*)0x7fff001ff216 = v2495;
    *(uint8_t*)0x7fff001ff215 = v2496;
    *(uint8_t*)0x7fff001ff214 = v2497;
    *(uint8_t*)0x7fff001ff213 = v2498;
    *(uint8_t*)0x7fff001ff212 = v2499;
    *(uint8_t*)0x7fff001ff211 = v2500;
    *(uint8_t*)0x7fff001ff210 = v2501;
    *(uint8_t*)0x7fff001ff20f = v2483;
    *(uint8_t*)0x7fff001ff20e = v2484;
    *(uint8_t*)0x7fff001ff20d = v2485;
    *(uint8_t*)0x7fff001ff20c = v2486;
    *(uint8_t*)0x7fff001ff20b = v2487;
    *(uint8_t*)0x7fff001ff20a = v2488;
    *(uint8_t*)0x7fff001ff209 = v2489;
    *(uint128_t*)0x7fff001ff208 = v9250;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t599;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff207 = v2472;
    *(uint8_t*)0x7fff001ff206 = v2473;
    *(uint8_t*)0x7fff001ff205 = v2474;
    *(uint8_t*)0x7fff001ff204 = v2475;
    *(uint8_t*)0x7fff001ff203 = v2476;
    *(uint8_t*)0x7fff001ff202 = v2477;
    *(uint8_t*)0x7fff001ff201 = v2478;
    *(uint8_t*)0x7fff001ff200 = v2479;
    *(uint8_t*)0x7fff001ff1ff = v8250;
    *(uint8_t*)0x7fff001ff1fe = v8251;
    *(uint8_t*)0x7fff001ff1fd = v8252;
    *(uint8_t*)0x7fff001ff1fc = v8253;
    *(uint8_t*)0x7fff001ff1fb = v8254;
    *(uint8_t*)0x7fff001ff1fa = v8255;
    *(uint8_t*)0x7fff001ff1f9 = v8256;
    *(uint128_t*)0x7fff001ff1f8 = v9281;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1f7 = v2450;
    *(uint8_t*)0x7fff001ff1f6 = v2451;
    *(uint8_t*)0x7fff001ff1f5 = v2452;
    *(uint8_t*)0x7fff001ff1f4 = v2453;
    *(uint8_t*)0x7fff001ff1f3 = v2454;
    *(uint8_t*)0x7fff001ff1f2 = v2455;
    *(uint8_t*)0x7fff001ff1f1 = v2456;
    *(uint8_t*)0x7fff001ff1ef = v2431;
    *(uint8_t*)0x7fff001ff1ee = v2432;
    *(uint8_t*)0x7fff001ff1ed = v2433;
    *(uint8_t*)0x7fff001ff1ec = v2434;
    *(uint8_t*)0x7fff001ff1eb = v2435;
    *(uint8_t*)0x7fff001ff1ea = v2436;
    *(uint8_t*)0x7fff001ff1e9 = v2437;
    *(uint128_t*)0x7fff001ff1e8 = v9312;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x1;
    *(uint8_t*)0x7fff001ff1cb = 0x40;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x3d;
    *(uint128_t*)0x7fff001ff1c8 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x7f;
    *(uint8_t*)0x7fff001ff1b4 = 0xff;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x1f;
    *(uint8_t*)0x7fff001ff1b1 = 0xf0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t601;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v2233;
    *(uint8_t*)0x7fff001ff196 = v2234;
    *(uint8_t*)0x7fff001ff195 = v2235;
    *(uint8_t*)0x7fff001ff194 = v2236;
    *(uint8_t*)0x7fff001ff193 = v2237;
    *(uint8_t*)0x7fff001ff192 = v2238;
    *(uint8_t*)0x7fff001ff191 = v2239;
    *(uint8_t*)0x7fff001ff18f = v2214;
    *(uint8_t*)0x7fff001ff18e = v2215;
    *(uint8_t*)0x7fff001ff18d = v2216;
    *(uint8_t*)0x7fff001ff18c = v2217;
    *(uint8_t*)0x7fff001ff18b = v2218;
    *(uint8_t*)0x7fff001ff18a = v2219;
    *(uint8_t*)0x7fff001ff189 = v2220;
    *(uint128_t*)0x7fff001ff188 = v9493;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v2184;
    *(uint8_t*)0x7fff001ff166 = v2185;
    *(uint8_t*)0x7fff001ff165 = v2186;
    *(uint8_t*)0x7fff001ff164 = v2187;
    *(uint8_t*)0x7fff001ff163 = v2188;
    *(uint8_t*)0x7fff001ff162 = v2189;
    *(uint8_t*)0x7fff001ff161 = v2190;
    *(uint8_t*)0x7fff001ff160 = v2191;
    *(uint8_t*)0x7fff001ff15f = v2165;
    *(uint8_t*)0x7fff001ff15e = v2166;
    *(uint8_t*)0x7fff001ff15d = v2167;
    *(uint8_t*)0x7fff001ff15c = v2168;
    *(uint8_t*)0x7fff001ff15b = v2169;
    *(uint8_t*)0x7fff001ff15a = v2170;
    *(uint8_t*)0x7fff001ff159 = v2171;
    *(uint128_t*)0x7fff001ff158 = v9584;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x60;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x4;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t603;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v2143;
    *(uint8_t*)0x7fff001ff146 = v2144;
    *(uint8_t*)0x7fff001ff145 = v2145;
    *(uint8_t*)0x7fff001ff144 = v2146;
    *(uint8_t*)0x7fff001ff143 = v2147;
    *(uint8_t*)0x7fff001ff142 = v2148;
    *(uint8_t*)0x7fff001ff141 = v2149;
    *(uint8_t*)0x7fff001ff140 = v2150;
    *(uint8_t*)0x7fff001ff13f = v8239;
    *(uint8_t*)0x7fff001ff13e = v8240;
    *(uint8_t*)0x7fff001ff13d = v8241;
    *(uint8_t*)0x7fff001ff13c = v8242;
    *(uint8_t*)0x7fff001ff13b = v8243;
    *(uint8_t*)0x7fff001ff13a = v8244;
    *(uint8_t*)0x7fff001ff139 = v8245;
    *(uint128_t*)0x7fff001ff138 = v9645;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t604;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v8228;
    *(uint8_t*)0x7fff001ff116 = v8229;
    *(uint8_t*)0x7fff001ff115 = v8230;
    *(uint8_t*)0x7fff001ff114 = v8231;
    *(uint8_t*)0x7fff001ff113 = v8232;
    *(uint8_t*)0x7fff001ff112 = v8233;
    *(uint8_t*)0x7fff001ff111 = v8234;
    *(uint8_t*)0x7fff001ff10f = v8215;
    *(uint8_t*)0x7fff001ff10e = v8216;
    *(uint8_t*)0x7fff001ff10d = v8217;
    *(uint8_t*)0x7fff001ff10c = v8218;
    *(uint8_t*)0x7fff001ff10b = v8219;
    *(uint8_t*)0x7fff001ff10a = v8220;
    *(uint8_t*)0x7fff001ff109 = v8221;
    *(uint128_t*)0x7fff001ff108 = v9736;

    // 0x141434d39: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff108 = v9791;

    // 0x141434d4a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff2a8 = v9812;

    // 0x141af85d8: push rbp
    *(uint8_t*)0x7fff001ff0f7 = t605;
    *(uint8_t*)0x7fff001ff0f6 = t606;
    *(uint8_t*)0x7fff001ff0f5 = t607;
    *(uint8_t*)0x7fff001ff0f4 = t608;
    *(uint8_t*)0x7fff001ff0f3 = t609;
    *(uint8_t*)0x7fff001ff0f2 = t610;
    *(uint8_t*)0x7fff001ff0f1 = t611;
    *(uint64_t*)0x7fff001ff0f0 = v8948;

    // 0x141af85eb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001ff05f = t612;
    *(uint8_t*)0x7fff001ff05e = t613;
    *(uint8_t*)0x7fff001ff05d = t614;
    *(uint8_t*)0x7fff001ff05c = t615;
    *(uint8_t*)0x7fff001ff05b = t616;
    *(uint8_t*)0x7fff001ff05a = t617;
    *(uint8_t*)0x7fff001ff059 = t618;
    *(uint64_t*)0x7fff001ff058 = v9873;

    // 0x141af85fa: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001ff0d8 = v9886;

    // 0x141af8606: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v9899;

    // 0x141af8629: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xff588268294d4b1c;

    // 0x141af8630: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001ff0e0 = v9941;

    // 0x141af864b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001ff0d0 = v9965;

    // 0x141af86d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af86eb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10002;

    // 0x141af8714: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001ff0b8 = v10091;

    // 0x141af8725: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af8732: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint32_t*)0x7fff001ff098 = 0x1;

    // 0x141af876b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af876e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x7f;
    *(uint8_t*)0x7fff001ff08c = 0xff;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x1f;
    *(uint8_t*)0x7fff001ff089 = 0xf1;
    *(uint64_t*)0x7fff001ff088 = v9768;

    // 0x141af8776: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001ff067 = 0x5f;
    *(uint8_t*)0x7fff001ff066 = 0x58;
    *(uint8_t*)0x7fff001ff065 = 0xfa;
    *(uint8_t*)0x7fff001ff064 = 0xff;
    *(uint8_t*)0x7fff001ff063 = 0x83;
    *(uint8_t*)0x7fff001ff062 = 0x74;
    *(uint8_t*)0x7fff001ff061 = 0x76;
    *(uint64_t*)0x7fff001ff060 = v10333;

    // 0x141af8782: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff0b7 = t619;
    *(uint8_t*)0x7fff001ff0b6 = t620;
    *(uint8_t*)0x7fff001ff0b5 = t621;
    *(uint8_t*)0x7fff001ff0b4 = t622;
    *(uint8_t*)0x7fff001ff0b3 = t623;
    *(uint8_t*)0x7fff001ff0b2 = t624;
    *(uint8_t*)0x7fff001ff0b1 = t625;
    *(uint64_t*)0x7fff001ff0b0 = v10346;

    // 0x141af878b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fefe7 = t626;
    *(uint8_t*)0x7fff001fefe6 = t627;
    *(uint8_t*)0x7fff001fefe5 = t628;
    *(uint8_t*)0x7fff001fefe4 = t629;
    *(uint8_t*)0x7fff001fefe3 = t630;
    *(uint8_t*)0x7fff001fefe2 = t631;
    *(uint8_t*)0x7fff001fefe1 = t632;
    *(uint64_t*)0x7fff001fefe0 = v10359;

    // 0x141af879a: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint64_t*)0x7fff001fefd8 = v10372;

    // 0x141af87b1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v10387;

    // 0x141af87bd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v10400;

    // 0x141af87c9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001ff0a7 = t633;
    *(uint8_t*)0x7fff001ff0a6 = t634;
    *(uint8_t*)0x7fff001ff0a5 = t635;
    *(uint8_t*)0x7fff001ff0a4 = t636;
    *(uint8_t*)0x7fff001ff0a3 = t637;
    *(uint8_t*)0x7fff001ff0a2 = t638;
    *(uint8_t*)0x7fff001ff0a1 = t639;
    *(uint64_t*)0x7fff001ff0a0 = v10413;

    // 0x141af87d5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v10426;

    // 0x141af87ec: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x1;
    *(uint32_t*)0x7fff001ff09c = 0x1;

    // 0x141af8833: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5025272b8d44d14b;

    // 0x141af8836: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff0ef = 0x0;

    // 0x141af8844: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5025272b8d44d14c;

    // 0x141af885c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5d6a986d97df1a76;

    // 0x141af8863: mov qword ptr [rdi + r9], rbx
    *(uint64_t*)0x7fff001fefd0 = v10488;

    // 0x141af8871: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5d6a986d97df1a75;

    // 0x141af887c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v10583;

    // 0x141af89e0: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001ff07f = t640;
    *(uint8_t*)0x7fff001ff07e = t641;
    *(uint8_t*)0x7fff001ff07d = t642;
    *(uint8_t*)0x7fff001ff07c = t643;
    *(uint8_t*)0x7fff001ff07b = t644;
    *(uint8_t*)0x7fff001ff07a = t645;
    *(uint8_t*)0x7fff001ff079 = t646;
    *(uint64_t*)0x7fff001ff078 = v10385;

    // 0x141af8a58: cmp r14, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x141af8a5f: and r10d, edi
    *(bytes<0>*)<sym> = t648;

    // 0x141af8ad5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001ff00f = 0xfd;
    *(uint8_t*)0x7fff001ff00e = 0xb9;
    *(uint8_t*)0x7fff001ff00d = 0x8b;
    *(uint8_t*)0x7fff001ff00c = 0x6f;
    *(uint8_t*)0x7fff001ff00b = 0xdc;
    *(uint8_t*)0x7fff001ff00a = 0xa2;
    *(uint8_t*)0x7fff001ff009 = 0x8e;
    *(uint64_t*)0x7fff001ff008 = v11284;

    // 0x141af8b18: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001ff017 = 0xcb;
    *(uint8_t*)0x7fff001ff016 = 0x51;
    *(uint8_t*)0x7fff001ff015 = 0xd;
    *(uint8_t*)0x7fff001ff014 = 0x2e;
    *(uint8_t*)0x7fff001ff013 = 0x72;
    *(uint8_t*)0x7fff001ff012 = 0xfa;
    *(uint8_t*)0x7fff001ff011 = 0x8e;
    *(uint64_t*)0x7fff001ff010 = v11364;

    // 0x141af8b22: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001ff0af = 0xb9;
    *(uint8_t*)0x7fff001ff0ae = 0xb6;
    *(uint8_t*)0x7fff001ff0ad = 0xdb;
    *(uint8_t*)0x7fff001ff0ac = 0x8d;
    *(uint8_t*)0x7fff001ff0ab = 0xc8;
    *(uint8_t*)0x7fff001ff0aa = 0x11;
    *(uint8_t*)0x7fff001ff0a9 = 0x64;
    *(uint64_t*)0x7fff001ff0a8 = v10736;

    // 0x141af8b2c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v11402;

    // 0x141af8b86: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001fefd7 = 0xa6;
    *(uint8_t*)0x7fff001fefd6 = 0xab;
    *(uint8_t*)0x7fff001fefd5 = 0xf9;
    *(uint8_t*)0x7fff001fefd4 = 0xa5;
    *(uint8_t*)0x7fff001fefd3 = 0x6;
    *(uint8_t*)0x7fff001fefd2 = 0x8f;
    *(uint8_t*)0x7fff001fefd1 = 0x5a;
    *(uint64_t*)0x7fff001fefd0 = v10794;

    // 0x141af8ba4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001ff01f = 0x8a;
    *(uint8_t*)0x7fff001ff01e = 0xa3;
    *(uint8_t*)0x7fff001ff01d = 0x7f;
    *(uint8_t*)0x7fff001ff01c = 0xf9;
    *(uint8_t*)0x7fff001ff01b = 0x13;
    *(uint8_t*)0x7fff001ff01a = 0xe6;
    *(uint8_t*)0x7fff001ff019 = 0x12;
    *(uint64_t*)0x7fff001ff018 = v11530;

    // 0x141af8bbc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v11554;

    // 0x141af8bef: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fefff = 0x4;
    *(uint8_t*)0x7fff001feffe = 0xeb;
    *(uint8_t*)0x7fff001feffd = 0xea;
    *(uint8_t*)0x7fff001feffc = 0x45;
    *(uint8_t*)0x7fff001feffb = 0x1f;
    *(uint8_t*)0x7fff001feffa = 0xe4;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = v11625;

    // 0x141af8c00: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff0d7 = t649;
    *(uint8_t*)0x7fff001ff0d6 = t650;
    *(uint8_t*)0x7fff001ff0d5 = t651;
    *(uint8_t*)0x7fff001ff0d4 = t652;
    *(uint8_t*)0x7fff001ff0d3 = t653;
    *(uint8_t*)0x7fff001ff0d2 = t654;
    *(uint8_t*)0x7fff001ff0d1 = t655;
    *(uint64_t*)0x7fff001ff0d0 = v11645;

    // 0x141af8c8c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001ff027 = 0x71;
    *(uint8_t*)0x7fff001ff026 = 0x60;
    *(uint8_t*)0x7fff001ff025 = 0xf;
    *(uint8_t*)0x7fff001ff024 = 0xc7;
    *(uint8_t*)0x7fff001ff023 = 0xe4;
    *(uint8_t*)0x7fff001ff022 = 0x9a;
    *(uint8_t*)0x7fff001ff021 = 0xae;
    *(uint64_t*)0x7fff001ff020 = v11807;

    // 0x141af8ccf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001ff02f = 0x5f;
    *(uint8_t*)0x7fff001ff02e = 0xd;
    *(uint8_t*)0x7fff001ff02d = 0x88;
    *(uint8_t*)0x7fff001ff02c = 0xcc;
    *(uint8_t*)0x7fff001ff02b = 0xfa;
    *(uint8_t*)0x7fff001ff02a = 0x80;
    *(uint8_t*)0x7fff001ff029 = 0xbc;
    *(uint64_t*)0x7fff001ff028 = v11887;

    // 0x141af8cda: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v11905;

    // 0x141af8cfc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v11949;

    // 0x141af8d54: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff0c7 = 0x34;
    *(uint8_t*)0x7fff001ff0c6 = 0x82;
    *(uint8_t*)0x7fff001ff0c5 = 0x87;
    *(uint8_t*)0x7fff001ff0c4 = 0x82;
    *(uint8_t*)0x7fff001ff0c3 = 0xcf;
    *(uint8_t*)0x7fff001ff0c2 = 0x52;
    *(uint8_t*)0x7fff001ff0c1 = 0x8a;
    *(uint64_t*)0x7fff001ff0c0 = v12053;

    // 0x141af8dd5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001ff04f = t656;
    *(uint8_t*)0x7fff001ff04e = t657;
    *(uint8_t*)0x7fff001ff04d = t658;
    *(uint8_t*)0x7fff001ff04c = t659;
    *(uint8_t*)0x7fff001ff04b = t660;
    *(uint8_t*)0x7fff001ff04a = t661;
    *(uint8_t*)0x7fff001ff049 = t662;
    *(uint64_t*)0x7fff001ff048 = v12212;

    // 0x141af8ec5: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v12484;

    // 0x141af8f5a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001ff0e7 = t663;
    *(uint8_t*)0x7fff001ff0e6 = t664;
    *(uint8_t*)0x7fff001ff0e5 = t665;
    *(uint8_t*)0x7fff001ff0e4 = t666;
    *(uint8_t*)0x7fff001ff0e3 = t667;
    *(uint8_t*)0x7fff001ff0e2 = t668;
    *(uint8_t*)0x7fff001ff0e1 = t669;
    *(uint64_t*)0x7fff001ff0e0 = v12684;

    // 0x141af8fa2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v12759;

    // 0x141af8fc4: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v12797;

    // 0x141af9044: sub qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001ff05f = t612;
    *(uint8_t*)0x7fff001ff05e = t613;
    *(uint8_t*)0x7fff001ff05d = t614;
    *(uint8_t*)0x7fff001ff05c = t615;
    *(uint8_t*)0x7fff001ff05b = t616;
    *(uint8_t*)0x7fff001ff05a = t617;
    *(uint8_t*)0x7fff001ff059 = t618;
    *(uint64_t*)0x7fff001ff058 = v9873;

    // 0x141af905c: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001ff10f = t670;
    *(uint8_t*)0x7fff001ff10e = t671;
    *(uint8_t*)0x7fff001ff10d = t672;
    *(uint8_t*)0x7fff001ff10c = t673;
    *(uint8_t*)0x7fff001ff10b = t674;
    *(uint8_t*)0x7fff001ff10a = t675;
    *(uint8_t*)0x7fff001ff109 = t676;
    *(uint64_t*)0x7fff001ff108 = v12692;

    // 0x141af905f: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001ff117 = t677;
    *(uint8_t*)0x7fff001ff116 = t678;
    *(uint8_t*)0x7fff001ff115 = t679;
    *(uint8_t*)0x7fff001ff114 = t680;
    *(uint8_t*)0x7fff001ff113 = t681;
    *(uint8_t*)0x7fff001ff112 = t682;
    *(uint8_t*)0x7fff001ff111 = t683;
    *(uint64_t*)0x7fff001ff110 = v12918;

    // 0x141af9063: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001ff13f = t684;
    *(uint8_t*)0x7fff001ff13e = t685;
    *(uint8_t*)0x7fff001ff13d = t686;
    *(uint8_t*)0x7fff001ff13c = t687;
    *(uint8_t*)0x7fff001ff13b = t688;
    *(uint8_t*)0x7fff001ff13a = t689;
    *(uint8_t*)0x7fff001ff139 = t690;
    *(uint64_t*)0x7fff001ff138 = v12950;

    // 0x141af9092: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff0df = 0xa0;
    *(uint8_t*)0x7fff001ff0de = 0xa7;
    *(uint8_t*)0x7fff001ff0dd = 0x5;
    *(uint8_t*)0x7fff001ff0dc = 0x1;
    *(uint8_t*)0x7fff001ff0db = 0xbc;
    *(uint8_t*)0x7fff001ff0da = 0xcc;
    *(uint8_t*)0x7fff001ff0d9 = 0xe6;
    *(uint64_t*)0x7fff001ff0d8 = v13060;

    // 0x141af9113: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001ff0a7 = t691;
    *(uint8_t*)0x7fff001ff0a6 = t692;
    *(uint8_t*)0x7fff001ff0a5 = t693;
    *(uint8_t*)0x7fff001ff0a4 = t694;
    *(uint8_t*)0x7fff001ff0a3 = t695;
    *(uint8_t*)0x7fff001ff0a2 = t696;
    *(uint8_t*)0x7fff001ff0a1 = t697;
    *(uint64_t*)0x7fff001ff0a0 = v13207;

    // 0x141af91db: mov qword ptr [rcx + 0x88], r14
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint64_t*)0x7fff001ff190 = v13411;

    // 0x141af91e6: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001ff1f7 = t698;
    *(uint8_t*)0x7fff001ff1f6 = t699;
    *(uint8_t*)0x7fff001ff1f5 = t700;
    *(uint8_t*)0x7fff001ff1f4 = t701;
    *(uint8_t*)0x7fff001ff1f3 = t702;
    *(uint8_t*)0x7fff001ff1f2 = t703;
    *(uint8_t*)0x7fff001ff1f1 = t704;
    *(uint64_t*)0x7fff001ff1f0 = v13432;

    // 0x141af91ed: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v13182;

    // 0x141af9202: mov qword ptr [rcx + 0x158], rdx
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint64_t*)0x7fff001ff260 = v13476;

    // 0x141af9216: mov qword ptr [rdx + 0x170], r13
    *(uint8_t*)0x7fff001ff27f = t705;
    *(uint8_t*)0x7fff001ff27e = t706;
    *(uint8_t*)0x7fff001ff27d = t707;
    *(uint8_t*)0x7fff001ff27c = t708;
    *(uint8_t*)0x7fff001ff27b = t709;
    *(uint8_t*)0x7fff001ff27a = t710;
    *(uint8_t*)0x7fff001ff279 = t711;
    *(uint64_t*)0x7fff001ff278 = v13507;

    // 0x141af9278: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001ff2a7 = 0x12;
    *(uint8_t*)0x7fff001ff2a6 = 0x6e;
    *(uint8_t*)0x7fff001ff2a5 = 0x4b;
    *(uint8_t*)0x7fff001ff2a4 = 0xaa;
    *(uint8_t*)0x7fff001ff2a3 = 0x91;
    *(uint8_t*)0x7fff001ff2a2 = 0xc;
    *(uint8_t*)0x7fff001ff2a1 = 0x4e;
    *(uint64_t*)0x7fff001ff2a0 = v13609;

    // 0x141af9287: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff2af = t712;
    *(uint8_t*)0x7fff001ff2ae = t713;
    *(uint8_t*)0x7fff001ff2ad = t714;
    *(uint8_t*)0x7fff001ff2ac = t715;
    *(uint8_t*)0x7fff001ff2ab = t716;
    *(uint8_t*)0x7fff001ff2aa = t717;
    *(uint8_t*)0x7fff001ff2a9 = t718;
    *(uint64_t*)0x7fff001ff2a8 = v13630;

    // 0x140393970: call 0x14038d18e
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x1;
    *(uint8_t*)0x7fff001ff103 = 0x40;
    *(uint8_t*)0x7fff001ff102 = 0x39;
    *(uint8_t*)0x7fff001ff101 = 0x39;
    *(uint64_t*)0x7fff001ff100 = 0x140393975;
```
