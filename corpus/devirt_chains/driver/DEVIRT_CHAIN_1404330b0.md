# Devirtualized pseudocode — chain driver_1404330b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404330b0` |
| seed | `0xe745fc0a2e2ada20` |
| insns_emulated | `4000` |
| expected_insns | `1257` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd95c52ff1647b7f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2839 |
| raw mem_writes | 4721 |
| stmts after lifting | 6128 |
| constant-only writes before fold | 4209 |
| constant-only writes after fold  | 4209 |
| byte-stores coalesced | 360 |
| stmts killed by DCE | 3315 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9cd658b2ed516ed0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0xd95c52ff1647b7fa
```

## CSE common sub-expressions

```
    t1 = (v2892 - v2844)
    t2 = (v2896 - v2850)
    t3 = (v2912 + v2904)
    t4 = (v2850 + v2844)
    t5 = (v3325 - v2844)
    t6 = (v3327 - v3318)
    t7 = (v3367 + v3359)
    t8 = (v3699 - v3701)
    t9 = (v3318 + v3703)
   t10 = (v3719 + v3711)
   t11 = (v3721 + v3738)
   t12 = (v3873 - v3866)
   t13 = (v3883 + v3875)
   t14 = (v3866 + v3703)
   t15 = (v3901 + v3893)
   t16 = (v3903 + v3911)
   t17 = (v3923 * v2805)
   t18 = (v3931 ^ v3929)
   t19 = (v3933 * v3929)
   t20 = (v3944 >> 0x3c)
   t21 = (v3953 >> 0x20)
   t22 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
   t23 = (v3962 ^ v3940)
   t24 = (v3978 ^ v3976)
   t25 = (v3980 * v3976)
   t26 = (v3991 >> 0x3c)
   t27 = (v4000 >> 0x20)
   t28 = (v4002 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t29 = (v3969 * v3929)
   t30 = (v4009 ^ v3987)
   t31 = (v4020 * v3976)
   t32 = (v4027 ^ v4016)
   t33 = (v4040 ^ v4038)
   t34 = (v4053 * v4038)
   t35 = (v4064 >> 0x3c)
   t36 = (v4073 >> 0x20)
   t37 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t38 = (v4089 ^ v4031)
   t39 = (v4082 ^ v4060)
   t40 = (v4098 * v4038)
   t41 = (v4105 ^ v4016)
   t42 = (v4127 ^ v4109)
   t43 = (v4191 * v4193)
   t44 = (v4199 * v4193)
   t45 = (v4201 + v4205)
   t46 = (v4129 | v4091)
   t47 = concat(0x0, ((v4227 == 1) ? 0x1 : 0x0))
   t48 = (v3925 ^ v4231)
   t49 = (v4233 * v4231)
   t50 = (v4244 >> 0x3c)
   t51 = (v4253 >> 0x20)
   t52 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t53 = (v4262 ^ v4240)
   t54 = (v4269 * v4231)
   t55 = (v4276 ^ v4016)
   t56 = concat(0x0, ((v4295 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4364)
   t58 = (v4207 * v4365)
   t59 = (v4195 - v4378)
   t60 = (v4380 + v4372)
   t61 = (v4388 - v4182)
   t62 = (v4404 + v4396)
   t63 = (v4569 * v4376)
   t64 = concat(extract<63:8>(v4240), 0x1)
   t65 = (v4600 - v4577)
   t66 = (v4577 + v4567)
   t67 = (v4668 * v4376)
   t68 = (v4567 + v4676)
   t69 = (v4602 - v4676)
   t70 = (v4817 * v4819)
   t71 = (v4809 + v4821)
   t72 = (v4835 * v4819)
   t73 = (v4842 - v4771)
   t74 = (v4854 + v4846)
   t75 = (v4825 * v4680)
   t76 = (v4856 + v4875)
   t77 = (v4896 - v4889)
   t78 = (v4906 + v4898)
   t79 = (v4916 - v4771)
   t80 = (v4918 + v4889)
   t81 = (v4926 + v4934)
   t82 = (v4958 + v4950)
   t83 = (v5030 * v4680)
   t84 = (v5073 + v5065)
   t85 = (v5582 ^ v5578)
   t86 = (v5584 * v5578)
   t87 = (v5595 >> 0x3c)
   t88 = (v5604 >> 0x20)
   t89 = (v5606 >> (zext<64>(extract<7:0>(v5597)) & 0x3f))
   t90 = (v5613 ^ v5591)
   t91 = (v5629 ^ v5627)
   t92 = (v5631 * v5627)
   t93 = (v5642 >> 0x3c)
   t94 = (v5651 >> 0x20)
   t95 = (v5653 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
   t96 = (v5620 * v5578)
   t97 = (v5660 ^ v5638)
   t98 = (v5671 * v5627)
   t99 = (v5667 ^ v5678)
  t100 = (v5691 ^ v5689)
  t101 = (v5695 * v5689)
  t102 = (v5706 >> 0x3c)
  t103 = (v5715 >> 0x20)
  t104 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
  t105 = (v5731 ^ v5682)
  t106 = (v5724 ^ v5702)
  t107 = (v5740 * v5689)
  t108 = (v5747 ^ v5678)
  t109 = (v5758 ^ v5751)
  t110 = (v5760 | v5733)
  t111 = concat(0x0, ((v5812 == 1) ? 0x1 : 0x0))
  t112 = (v5818 ^ v5816)
  t113 = (v5820 * v5816)
  t114 = (v5831 >> 0x3c)
  t115 = (v5840 >> 0x20)
  t116 = (v5842 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
  t117 = (v5849 ^ v5827)
  t118 = (v5856 * v5816)
  t119 = (v5863 ^ v5678)
  t120 = concat(0x0, ((v5889 == 1) ? 0x1 : 0x0))
  t121 = (v5919 ^ v5917)
  t122 = (v5921 * v5917)
  t123 = (v5932 >> 0x3c)
  t124 = (v5941 >> 0x20)
  t125 = (v5943 >> (zext<64>(extract<7:0>(v5934)) & 0x3f))
  t126 = (v5950 ^ v5928)
  t127 = (v5957 * v5917)
  t128 = (v5964 ^ v5678)
  t129 = (v6004 + v5996)
  t130 = (v6036 ^ v6034)
  t131 = (v6038 * v6034)
  t132 = (v6049 >> 0x3c)
  t133 = (v6058 >> 0x20)
  t134 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
  t135 = (v6067 ^ v6045)
  t136 = (v6074 * v6034)
  t137 = (v6081 ^ v4016)
  t138 = (v6112 + v6104)
  t139 = concat(extract<63:8>(v6335), 0x0)
  t140 = concat(extract<63:8>(v6333), 0x0)
  t141 = (v6865 * v6867)
  t142 = (v6897 + v6889)
  t143 = (v6933 + v6925)
  t144 = (v7078 * v7080)
  t145 = (v7285 * v7287)
  t146 = (v7295 + v7289)
  t147 = (v7319 + v7311)
  t148 = (v7341 * v7287)
  t149 = (v7716 * v7718)
  t150 = (v7712 + v7720)
  t151 = (v7744 + v7736)
  t152 = (v7766 * v7718)
  t153 = concat(extract<63:8>(v7921), 0x0)
  t154 = zext<?>(v8188)
  t155 = zext<?>(v8191)
  t156 = zext<?>(v8199)
  t157 = zext<?>(v8202)
  t158 = zext<?>(v8210)
  t159 = zext<?>(v8219)
  t160 = zext<?>(v8222)
  t161 = zext<?>(v8230)
  t162 = zext<?>(v8239)
  t163 = zext<?>(v8242)
  t164 = zext<?>(v8251)
  t165 = (v8259 >> 0x1c)
  t166 = zext<?>(v8268)
  t167 = zext<?>(v8271)
  t168 = (v8279 >> 0x1b)
  t169 = zext<?>(v8288)
  t170 = concat(0x0, (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v8321)
  t172 = zext<?>(v8349)
  t173 = zext<?>(v8358)
  t174 = (v8359 << 0x1c)
  t175 = (v8252 | v8369)
  t176 = zext<?>(v8383)
  t177 = zext<?>(v8391)
  t178 = (v8399 >> 0x38)
  t179 = (v8186 >> 0x37)
  t180 = concat(extract<63:8>(v8408), (extract<7:0>(v8408) & 0xeb))
  t181 = concat(extract<63:8>(v8384), (((~(v8441) & ~(v8445)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v8449)
  t183 = zext<?>(v8458)
  t184 = concat(extract<63:8>(v8459), ((v8472 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, ((((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)) | (((~(v8441) & ~(v8445)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, ((((((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)) | (((~(v8441) & ~(v8445)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8408) & 0xeb)))
  t188 = concat(0x0, (zext<16>(((((((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)) | (((~(v8441) & ~(v8445)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8408) & 0xeb))) * 0x8f))
  t189 = concat(extract<63:8>(v8498), ((extract<7:0>((zext<16>(((((((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)) | (((~(v8441) & ~(v8445)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8408) & 0xeb))) * 0x8f)) + extract<7:0>(v8401)) + zext<?>(v8504)))
  t190 = (v8650 & v8376)
  t191 = concat(extract<63:8>(v8498), (((extract<7:0>((zext<16>(((((((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)) | (((~(v8441) & ~(v8445)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8408) & 0xeb))) * 0x8f)) + extract<7:0>(v8401)) + zext<?>(v8504)) + 0x75))
  t192 = zext<?>(v8668)
  t193 = (v8669 << 0x38)
  t194 = (v8680 + v8671)
  t195 = (v8789 - v8781)
  t196 = (v8799 + v8791)
  t197 = (v10792 - v9968)
  t198 = (v10809 + v9968)
  t199 = zext<?>(v11172)
  t200 = zext<?>(v11287)
  t201 = zext<?>(v11554)
  t202 = zext<?>(v11593)
  t203 = zext<?>(v11670)
  t204 = zext<?>(v11785)
  t205 = (v13056 - v12933)
  t206 = (v13058 - v13049)
  t207 = (v13074 + v13066)
  t208 = (v13094 + v13102)
  t209 = (v13223 - v12933)
  t210 = (v13225 - v13216)
  t211 = (v13241 + v13233)
  t212 = (v13261 + v13269)
  t213 = (v16600 - v16590)
  t214 = (v16578 - v16614)
  t215 = (v16590 + v16610)
  t216 = (v16658 - v16610)
  t217 = (v16724 + v16688)
  t218 = -(v18633)
  t219 = (v18651 + v18633)
  t220 = zext<?>(v19201)
  t221 = (v19206 - v19242)
  t222 = (v19474 - v19468)
  t223 = (v19576 + v19482)
  t224 = (v19965 << 0x30)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2403)
  t289 = extract<55:48>(v2403)
  t290 = extract<47:40>(v2403)
  t291 = extract<39:32>(v2403)
  t292 = extract<31:24>(v2403)
  t293 = extract<23:16>(v2403)
  t294 = extract<15:8>(v2403)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<63:56>(v2805)
  t310 = extract<55:48>(v2805)
  t311 = extract<47:40>(v2805)
  t312 = extract<39:32>(v2805)
  t313 = extract<31:24>(v2805)
  t314 = extract<23:16>(v2805)
  t315 = extract<15:8>(v2805)
  t316 = extract<63:56>(v2818)
  t317 = extract<55:48>(v2818)
  t318 = extract<47:40>(v2818)
  t319 = extract<39:32>(v2818)
  t320 = extract<31:24>(v2818)
  t321 = extract<23:16>(v2818)
  t322 = extract<15:8>(v2818)
  t323 = extract<63:56>(v2922)
  t324 = extract<55:48>(v2922)
  t325 = extract<47:40>(v2922)
  t326 = extract<39:32>(v2922)
  t327 = extract<31:24>(v2922)
  t328 = extract<23:16>(v2922)
  t329 = extract<15:8>(v2922)
  t330 = extract<63:56>(v2983)
  t331 = extract<55:48>(v2983)
  t332 = extract<47:40>(v2983)
  t333 = extract<39:32>(v2983)
  t334 = extract<31:24>(v2983)
  t335 = extract<23:16>(v2983)
  t336 = extract<15:8>(v2983)
  t337 = extract<63:56>(v3009)
  t338 = extract<55:48>(v3009)
  t339 = extract<47:40>(v3009)
  t340 = extract<39:32>(v3009)
  t341 = extract<31:24>(v3009)
  t342 = extract<23:16>(v3009)
  t343 = extract<15:8>(v3009)
  t344 = extract<63:56>(v3022)
  t345 = extract<55:48>(v3022)
  t346 = extract<47:40>(v3022)
  t347 = extract<39:32>(v3022)
  t348 = extract<31:24>(v3022)
  t349 = extract<23:16>(v3022)
  t350 = extract<15:8>(v3022)
  t351 = extract<63:56>(v3061)
  t352 = extract<55:48>(v3061)
  t353 = extract<47:40>(v3061)
  t354 = extract<39:32>(v3061)
  t355 = extract<31:24>(v3061)
  t356 = extract<23:16>(v3061)
  t357 = extract<15:8>(v3061)
  t358 = extract<63:56>(v3327)
  t359 = extract<55:48>(v3327)
  t360 = extract<47:40>(v3327)
  t361 = extract<39:32>(v3327)
  t362 = extract<31:24>(v3327)
  t363 = extract<23:16>(v3327)
  t364 = extract<15:8>(v3327)
  t365 = extract<63:56>(v2844)
  t366 = extract<55:48>(v2844)
  t367 = extract<47:40>(v2844)
  t368 = extract<39:32>(v2844)
  t369 = extract<31:24>(v2844)
  t370 = extract<23:16>(v2844)
  t371 = extract<15:8>(v2844)
  t372 = extract<63:56>(v3925)
  t373 = extract<55:48>(v3925)
  t374 = extract<47:40>(v3925)
  t375 = extract<39:32>(v3925)
  t376 = extract<31:24>(v3925)
  t377 = extract<23:16>(v3925)
  t378 = extract<15:8>(v3925)
  t379 = extract<63:56>(v4016)
  t380 = extract<55:48>(v4016)
  t381 = extract<47:40>(v4016)
  t382 = extract<39:32>(v4016)
  t383 = extract<31:24>(v4016)
  t384 = extract<23:16>(v4016)
  t385 = extract<15:8>(v4016)
  t386 = (v4280 - v4287)
  t387 = (extract<31:0>(v4362) & extract<31:0>(v4229))
  t388 = extract<63:56>(v4626)
  t389 = extract<55:48>(v4626)
  t390 = extract<47:40>(v4626)
  t391 = extract<39:32>(v4626)
  t392 = extract<31:24>(v4626)
  t393 = extract<23:16>(v4626)
  t394 = extract<15:8>(v4626)
  t395 = extract<63:56>(v4682)
  t396 = extract<55:48>(v4682)
  t397 = extract<47:40>(v4682)
  t398 = extract<39:32>(v4682)
  t399 = extract<31:24>(v4682)
  t400 = extract<23:16>(v4682)
  t401 = extract<15:8>(v4682)
  t402 = extract<63:56>(v4709)
  t403 = extract<55:48>(v4709)
  t404 = extract<47:40>(v4709)
  t405 = extract<39:32>(v4709)
  t406 = extract<31:24>(v4709)
  t407 = extract<23:16>(v4709)
  t408 = extract<15:8>(v4709)
  t409 = extract<63:56>(v4680)
  t410 = extract<55:48>(v4680)
  t411 = extract<47:40>(v4680)
  t412 = extract<39:32>(v4680)
  t413 = extract<31:24>(v4364)
  t414 = extract<23:16>(v4364)
  t415 = extract<15:8>(v4364)
  t416 = (v5874 - v5881)
  t417 = extract<63:56>(v5968)
  t418 = extract<55:48>(v5968)
  t419 = extract<47:40>(v5968)
  t420 = extract<39:32>(v5968)
  t421 = extract<31:24>(v5968)
  t422 = extract<23:16>(v5968)
  t423 = extract<15:8>(v5968)
  t424 = extract<63:56>(v7413)
  t425 = extract<55:48>(v7413)
  t426 = extract<47:40>(v7413)
  t427 = extract<39:32>(v7413)
  t428 = extract<31:24>(v7413)
  t429 = extract<23:16>(v7413)
  t430 = extract<15:8>(v7413)
  t431 = extract<63:56>(v7814)
  t432 = extract<55:48>(v7814)
  t433 = extract<47:40>(v7814)
  t434 = extract<39:32>(v7814)
  t435 = extract<31:24>(v7814)
  t436 = extract<23:16>(v7814)
  t437 = extract<15:8>(v7814)
  t438 = extract<63:56>(v7921)
  t439 = extract<55:48>(v7921)
  t440 = extract<47:40>(v7921)
  t441 = extract<39:32>(v7921)
  t442 = extract<31:24>(v7921)
  t443 = extract<23:16>(v7921)
  t444 = extract<15:8>(v7921)
  t445 = extract<31:0>(v8186)
  t446 = (v8188 & 0xfffffff)
  t447 = (v8199 & 0x9e38bb)
  t448 = (v8202 + v8202)
  t449 = extract<31:0>((0x89e38bb + v8186))
  t450 = (v8219 & 0xfffffff)
  t451 = -(v8210)
  t452 = extract<31:0>((v8186 + v8231))
  t453 = (v8239 + 0x89e38bb)
  t454 = (v8242 & 0xfffffff)
  t455 = extract<31:0>(v8261)
  t456 = (v8268 & 0xfffffff)
  t457 = (extract<31:0>(v8281) & 0xbf4b1a5)
  t458 = (v8251 - v8222)
  t459 = (v8222 - v8191)
  t460 = ((extract<31:0>(v8261) + 0xdfa58d2) + zext<?>(v8315))
  t461 = (v8321 - v8288)
  t462 = (v8349 - extract<31:0>(v8311))
  t463 = (v8358 & 0xfffffff)
  t464 = (v8321 & 0xfffffff)
  t465 = (v8383 - v8391)
  t466 = (v8288 + extract<31:0>(v8311))
  t467 = -(v8449)
  t468 = (v8458 & 0xfffffff)
  t469 = (v8391 - v8271)
  t470 = extract<63:56>(v8555)
  t471 = extract<55:48>(v8555)
  t472 = extract<47:40>(v8555)
  t473 = extract<39:32>(v8555)
  t474 = extract<31:24>(v8555)
  t475 = extract<23:16>(v8555)
  t476 = extract<15:8>(v8555)
  t477 = extract<63:56>(v8592)
  t478 = extract<55:48>(v8592)
  t479 = extract<47:40>(v8592)
  t480 = extract<39:32>(v8592)
  t481 = extract<31:24>(v8592)
  t482 = extract<23:16>(v8592)
  t483 = extract<15:8>(v8592)
  t484 = extract<63:56>(v8605)
  t485 = extract<55:48>(v8605)
  t486 = extract<47:40>(v8605)
  t487 = extract<39:32>(v8605)
  t488 = extract<31:24>(v8605)
  t489 = extract<23:16>(v8605)
  t490 = extract<15:8>(v8605)
  t491 = (((extract<7:0>((zext<16>(((((((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0) & ((v8472 == 1) ? 0x1 : 0x0)) | (((~(v8441) & ~(v8445)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8408) & 0xeb))) * 0x8f)) + extract<7:0>(v8401)) + zext<?>(v8504)) + 0x75)
  t492 = zext<?>(v8667)
  t493 = extract<63:56>(v9178)
  t494 = extract<55:48>(v9178)
  t495 = extract<47:40>(v9178)
  t496 = extract<39:32>(v9178)
  t497 = extract<31:24>(v9178)
  t498 = extract<23:16>(v9178)
  t499 = extract<15:8>(v9178)
  t500 = extract<63:56>(v9186)
  t501 = extract<55:48>(v9186)
  t502 = extract<47:40>(v9186)
  t503 = extract<39:32>(v9186)
  t504 = extract<31:24>(v9186)
  t505 = extract<23:16>(v9186)
  t506 = extract<15:8>(v9186)
  t507 = extract<63:56>(v9216)
  t508 = extract<55:48>(v9216)
  t509 = extract<47:40>(v9216)
  t510 = extract<39:32>(v9216)
  t511 = extract<31:24>(v9216)
  t512 = extract<23:16>(v9216)
  t513 = extract<15:8>(v9216)
  t514 = extract<63:56>(v9200)
  t515 = extract<55:48>(v9200)
  t516 = extract<47:40>(v9200)
  t517 = extract<39:32>(v9200)
  t518 = extract<31:24>(v9200)
  t519 = extract<23:16>(v9200)
  t520 = extract<15:8>(v9200)
  t521 = extract<63:56>(v9202)
  t522 = extract<55:48>(v9202)
  t523 = extract<47:40>(v9202)
  t524 = extract<39:32>(v9202)
  t525 = extract<31:24>(v9202)
  t526 = extract<23:16>(v9202)
  t527 = extract<15:8>(v9202)
  t528 = extract<63:56>(v9208)
  t529 = extract<55:48>(v9208)
  t530 = extract<47:40>(v9208)
  t531 = extract<39:32>(v9208)
  t532 = extract<31:24>(v9208)
  t533 = extract<23:16>(v9208)
  t534 = extract<15:8>(v9208)
  t535 = extract<63:56>(v9588)
  t536 = extract<55:48>(v9588)
  t537 = extract<47:40>(v9588)
  t538 = extract<39:32>(v9588)
  t539 = extract<31:24>(v9588)
  t540 = extract<23:16>(v9588)
  t541 = extract<15:8>(v9588)
  t542 = extract<63:56>(v9218)
  t543 = extract<55:48>(v9218)
  t544 = extract<47:40>(v9218)
  t545 = extract<39:32>(v9218)
  t546 = extract<31:24>(v9218)
  t547 = extract<23:16>(v9218)
  t548 = extract<15:8>(v9218)
  t549 = extract<63:56>(v10813)
  t550 = extract<55:48>(v10813)
  t551 = extract<47:40>(v10813)
  t552 = extract<39:32>(v10813)
  t553 = extract<31:24>(v10813)
  t554 = extract<23:16>(v10813)
  t555 = extract<15:8>(v10813)
  t556 = concat(v9369, v9370, v9371, v9372, v9373, v9374, v9375, v9376, v9350, v9351, v9352, v9353, v9354, v9355, v9356, v9357)
  t557 = concat(v10835, v10836, v10837, v10838, v10839, v10840, v10841, v10842, v9399, v9400, v9401, v9402, v9403, v9404, v9405, v9406)
  t558 = concat(v9657, v9658, v9659, v9660, v9661, v9662, v9663, v9664, v9646, v9647, v9648, v9649, v9650, v9651, v9652, v9653)
  t559 = concat(v9679, v9680, v9681, v9682, v9683, v9684, v9685, v9686, v9668, v9669, v9670, v9671, v9672, v9673, v9674, v9675)
  t560 = concat(v9720, v9721, v9722, v9723, v9724, v9725, v9726, v9727, v9709, v9710, v9711, v9712, v9713, v9714, v9715, v9716)
  t561 = concat(v9780, v9781, v9782, v9783, v9784, v9785, v9786, v9787, v9769, v9770, v9771, v9772, v9773, v9774, v9775, v9776)
  t562 = extract<63:56>(v12301)
  t563 = extract<55:48>(v12301)
  t564 = extract<47:40>(v12301)
  t565 = extract<39:32>(v12301)
  t566 = extract<31:24>(v12301)
  t567 = extract<23:16>(v12301)
  t568 = extract<15:8>(v12301)
  t569 = extract<63:56>(v12340)
  t570 = extract<55:48>(v12340)
  t571 = extract<47:40>(v12340)
  t572 = extract<39:32>(v12340)
  t573 = extract<31:24>(v12340)
  t574 = extract<23:16>(v12340)
  t575 = extract<15:8>(v12340)
  t576 = extract<63:56>(v13106)
  t577 = extract<55:48>(v13106)
  t578 = extract<47:40>(v13106)
  t579 = extract<39:32>(v13106)
  t580 = extract<31:24>(v13106)
  t581 = extract<23:16>(v13106)
  t582 = extract<15:8>(v13106)
  t583 = extract<63:56>(v13273)
  t584 = extract<55:48>(v13273)
  t585 = extract<47:40>(v13273)
  t586 = extract<39:32>(v13273)
  t587 = extract<31:24>(v13273)
  t588 = extract<23:16>(v13273)
  t589 = extract<15:8>(v13273)
  t590 = extract<63:56>(v16728)
  t591 = extract<55:48>(v16728)
  t592 = extract<47:40>(v16728)
  t593 = extract<39:32>(v16728)
  t594 = extract<31:24>(v16728)
  t595 = extract<23:16>(v16728)
  t596 = extract<15:8>(v16728)
  t597 = extract<63:56>(v19041)
  t598 = extract<55:48>(v19041)
  t599 = extract<47:40>(v19041)
  t600 = extract<39:32>(v19041)
  t601 = extract<31:24>(v19041)
  t602 = extract<23:16>(v19041)
  t603 = extract<15:8>(v19041)
  t604 = extract<63:56>(v18655)
  t605 = extract<55:48>(v18655)
  t606 = extract<47:40>(v18655)
  t607 = extract<39:32>(v18655)
  t608 = extract<31:24>(v18655)
  t609 = extract<23:16>(v18655)
  t610 = extract<15:8>(v18655)
  t611 = extract<31:0>(v19199)
  t612 = extract<63:56>(v19580)
  t613 = extract<55:48>(v19580)
  t614 = extract<47:40>(v19580)
  t615 = extract<39:32>(v19580)
  t616 = extract<31:24>(v19580)
  t617 = extract<23:16>(v19580)
  t618 = extract<15:8>(v19580)
  t619 = extract<63:56>(v19841)
  t620 = extract<55:48>(v19841)
  t621 = extract<47:40>(v19841)
  t622 = extract<39:32>(v19841)
  t623 = extract<31:24>(v19841)
  t624 = extract<23:16>(v19841)
  t625 = extract<15:8>(v19841)
  t626 = extract<63:56>(v19849)
  t627 = extract<55:48>(v19849)
  t628 = extract<47:40>(v19849)
  t629 = extract<39:32>(v19849)
  t630 = extract<31:24>(v19849)
  t631 = extract<23:16>(v19849)
  t632 = extract<15:8>(v19849)
  t633 = extract<63:56>(v19881)
  t634 = extract<55:48>(v19881)
  t635 = extract<47:40>(v19881)
  t636 = extract<39:32>(v19881)
  t637 = extract<31:24>(v19881)
  t638 = extract<23:16>(v19881)
  t639 = extract<15:8>(v19881)
  t640 = extract<63:56>(v19879)
  t641 = extract<55:48>(v19879)
  t642 = extract<47:40>(v19879)
  t643 = extract<39:32>(v19879)
  t644 = extract<31:24>(v19879)
  t645 = extract<23:16>(v19879)
  t646 = extract<15:8>(v19879)
  t647 = extract<7:0>(v20027)
  t648 = (0x2 * extract<7:0>(v20027))
  t649 = (0x3 * extract<7:0>(v20027))
  t650 = (0x4 * extract<7:0>(v20027))
  t651 = (0x5 * extract<7:0>(v20027))
  t652 = (0x6 * extract<7:0>(v20027))
  t653 = (0x7 * extract<7:0>(v20027))
  t654 = (0x8 * extract<7:0>(v20027))
  t655 = (0x9 * extract<7:0>(v20027))
  t656 = (0xa * extract<7:0>(v20027))
  t657 = (0xb * extract<7:0>(v20027))
  t658 = (0xc * extract<7:0>(v20027))
  t659 = (0xd * extract<7:0>(v20027))
  t660 = (0xe * extract<7:0>(v20027))
  t661 = (0xf * extract<7:0>(v20027))
  t662 = (0x10 * extract<7:0>(v20027))
  t663 = (0x11 * extract<7:0>(v20027))
  t664 = (0x12 * extract<7:0>(v20027))
  t665 = (0x13 * extract<7:0>(v20027))
  t666 = (0x14 * extract<7:0>(v20027))
  t667 = (0x15 * extract<7:0>(v20027))
  t668 = (0x16 * extract<7:0>(v20027))
  t669 = (0x17 * extract<7:0>(v20027))
  t670 = (0x18 * extract<7:0>(v20027))
  t671 = (0x19 * extract<7:0>(v20027))
  t672 = (0x1a * extract<7:0>(v20027))
  t673 = (0x1b * extract<7:0>(v20027))
  t674 = (0x1c * extract<7:0>(v20027))
  t675 = (0x1d * extract<7:0>(v20027))
  t676 = (0x1e * extract<7:0>(v20027))
  t677 = (0x1f * extract<7:0>(v20027))
  t678 = (0x20 * extract<7:0>(v20027))
  t679 = (0x21 * extract<7:0>(v20027))
  t680 = (0x22 * extract<7:0>(v20027))
  t681 = (0x23 * extract<7:0>(v20027))
  t682 = (0x24 * extract<7:0>(v20027))
  t683 = (0x25 * extract<7:0>(v20027))
  t684 = (0x26 * extract<7:0>(v20027))
  t685 = (0x27 * extract<7:0>(v20027))
  t686 = (0x28 * extract<7:0>(v20027))
  t687 = (0x29 * extract<7:0>(v20027))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140095170: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401428a0: mov rbp, rsp
    rbp = v2770;

    // 0x1401428aa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1401428b5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1401428be: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1401428d6: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1401428de: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14014291f: mov rcx, rdx
    rcx = v2890;

    // 0x140142922: mov r10, rdx
    r10 = v2890;

    // 0x140142925: sub rcx, r9
    rcx = t1;

    // 0x140142928: sub rcx, rax
    rcx = t2;

    // 0x140142935: add rdx, rcx
    rdx = t3;

    // 0x140142938: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140142948: add rax, r9
    rax = t4;

    // 0x14014294b: add rax, rdx
    rax = v2939;

    // 0x14014295d: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140142965: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140142974: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140142983: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140142992: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1401429a1: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1401429cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1401429f9: mov rax, r13
    rax = v3076;

    // 0x140142a18: or r13, rcx
    r13 = v3102;

    // 0x140142a2c: mov rax, r10
    rax = v2894;

    // 0x140142a50: add rdx, rcx
    rdx = v3209;

    // 0x140142a57: mov rax, r10
    rax = v2894;

    // 0x140142aa4: sub rcx, r9
    rcx = t5;

    // 0x140142aab: mov r15, r9
    r15 = v2844;

    // 0x140142ab2: sub rcx, rax
    rcx = t6;

    // 0x140142abf: add rdx, rcx
    rdx = t7;

    // 0x140142ad0: mov rdi, rcx
    rdi = v3377;

    // 0x140142ad3: mov rbx, rcx
    rbx = v3377;

    // 0x140142ad6: xor rdi, rsi
    rdi = v3379;

    // 0x140142add: mov rcx, rdi
    rcx = v3392;

    // 0x140142ae4: mov r11, rdi
    r11 = v3392;

    // 0x140142af8: mov r9, rbx
    r9 = v3383;

    // 0x140142afb: xor r9, r8
    r9 = v3421;

    // 0x140142b02: mov rcx, r9
    rcx = v3432;

    // 0x140142b09: mov r10, r9
    r10 = v3432;

    // 0x140142b3b: mov r10, rbx
    r10 = v3383;

    // 0x140142b45: mov r8, rbx
    r8 = v3383;

    // 0x140142b48: xor r8, rdi
    r8 = v3499;

    // 0x140142b4f: mov rcx, r8
    rcx = v3523;

    // 0x140142b56: mov r9, r8
    r9 = v3523;

    // 0x140142b80: or rcx, rsi
    rcx = v3492;

    // 0x140142b99: mov rdi, r10
    rdi = v3501;

    // 0x140142b9c: xor rdi, rsi
    rdi = v3615;

    // 0x140142ba3: mov rcx, rdi
    rcx = v3626;

    // 0x140142baa: mov r8, rdi
    r8 = v3626;

    // 0x140142bd7: mov rcx, r15
    rcx = v3346;

    // 0x140142be1: sub rcx, r8
    rcx = t8;

    // 0x140142be4: add rax, rcx
    rax = t9;

    // 0x140142bf1: add r13, rax
    r13 = t10;

    // 0x140142bf8: imul rdx, rax
    rdx = v3369;

    // 0x140142bfc: mov rdi, rax
    rdi = v3731;

    // 0x140142bff: add r13, rdx
    r13 = t11;

    // 0x140142c0c: mov r9, qword ptr [rbp - 0x40]
    r9 = v2846;

    // 0x140142c35: mov rdx, r14
    rdx = v2968;

    // 0x140142c4b: imul rsi, rdi
    rsi = v3805;

    // 0x140142c63: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3327;

    // 0x140142c67: sub rdx, rax
    rdx = t12;

    // 0x140142c74: add rsi, rdx
    rsi = t13;

    // 0x140142c77: add rax, rcx
    rax = t14;

    // 0x140142c84: add r9, rax
    r9 = t15;

    // 0x140142c87: imul rsi, rdi
    rsi = v3885;

    // 0x140142c8b: add r9, rsi
    r9 = t16;

    // 0x140142c98: imul r14, qword ptr [rbp - 0x30]
    r14 = t17;

    // 0x140142ca7: mov rdx, r14
    rdx = v3925;

    // 0x140142caa: xor rdx, rax
    rdx = t18;

    // 0x140142cad: imul rdx, rax
    rdx = t19;

    // 0x140142cb1: mov rcx, rdx
    rcx = v3940;

    // 0x140142cb4: shr rcx, 0x3c
    rcx = t20;

    // 0x140142cb8: mov r11, rdx
    r11 = v3940;

    // 0x140142cbb: shr r11, 0x20
    r11 = t21;

    // 0x140142cbf: shr r11, cl
    r11 = t22;

    // 0x140142cc2: xor r11, rdx
    r11 = t23;

    // 0x140142ccf: mov rbx, r14
    rbx = v3925;

    // 0x140142cd2: xor rbx, rsi
    rbx = t24;

    // 0x140142cd5: imul rbx, rsi
    rbx = t25;

    // 0x140142cd9: mov rcx, rbx
    rcx = v3987;

    // 0x140142cdc: shr rcx, 0x3c
    rcx = t26;

    // 0x140142ce0: mov rdx, rbx
    rdx = v3987;

    // 0x140142ce3: shr rdx, 0x20
    rdx = t27;

    // 0x140142ce7: shr rdx, cl
    rdx = t28;

    // 0x140142cea: imul r11, rax
    r11 = t29;

    // 0x140142cee: xor rdx, rbx
    rdx = t30;

    // 0x140142cf1: imul rdx, rsi
    rdx = t31;

    // 0x140142cf5: xor rdx, r11
    rdx = t32;

    // 0x140142d02: mov rsi, r14
    rsi = v3925;

    // 0x140142d09: xor rsi, rdi
    rsi = t33;

    // 0x140142d0c: imul rsi, rdi
    rsi = t34;

    // 0x140142d10: mov rcx, rsi
    rcx = v4060;

    // 0x140142d13: shr rcx, 0x3c
    rcx = t35;

    // 0x140142d17: mov rbx, rsi
    rbx = v4060;

    // 0x140142d1a: shr rbx, 0x20
    rbx = t36;

    // 0x140142d1e: shr rbx, cl
    rbx = t37;

    // 0x140142d2b: xor rax, rdx
    rax = t38;

    // 0x140142d2e: xor rbx, rsi
    rbx = t39;

    // 0x140142d31: imul rbx, rdi
    rbx = t40;

    // 0x140142d35: xor rbx, r11
    rbx = t41;

    // 0x140142d49: xor rcx, rbx
    rcx = t42;

    // 0x140142d4c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3303;

    // 0x140142d54: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2846;

    // 0x140142d8a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2922;

    // 0x140142d8e: imul rsi, rdx
    rsi = t43;

    // 0x140142d9c: imul rdi, rdx
    rdi = t44;

    // 0x140142da7: add rdi, rdx
    rdi = t45;

    // 0x140142dad: or rcx, rax
    rcx = t46;

    // 0x140142db0: sete r8b
    r8 = t47;

    // 0x140142dbe: xor r14, r10
    r14 = t48;

    // 0x140142dc1: imul r14, r10
    r14 = t49;

    // 0x140142dc5: mov rcx, r14
    rcx = v4240;

    // 0x140142dc8: shr rcx, 0x3c
    rcx = t50;

    // 0x140142dcc: mov rax, r14
    rax = v4240;

    // 0x140142dcf: shr rax, 0x20
    rax = t51;

    // 0x140142dd3: shr rax, cl
    rax = t52;

    // 0x140142dd6: xor rax, r14
    rax = t53;

    // 0x140142dd9: imul rax, r10
    rax = t54;

    // 0x140142ddd: xor rax, r11
    rax = t55;

    // 0x140142ded: mov rax, qword ptr [rbp - 0x10]
    rax = v3139;

    // 0x140142df1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3246;

    // 0x140142e07: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3217;

    // 0x140142e35: sete al
    rax = t56;

    // 0x140142e38: and eax, r8d
    rax = t57;

    // 0x140142e3b: imul rdi, rax
    rdi = t58;

    // 0x140142e3f: mov r8, rax
    r8 = v4365;

    // 0x140142e42: mov r10, qword ptr [rbp - 0x48]
    r10 = v2968;

    // 0x140142e46: sub rsi, r10
    rsi = t59;

    // 0x140142e49: add rsi, rdi
    rsi = t60;

    // 0x140142e4c: sub rsi, r12
    rsi = t61;

    // 0x140142e59: add rcx, rsi
    rcx = t62;

    // 0x140142e66: mov r13, qword ptr [rbp - 0x40]
    r13 = v2846;

    // 0x140142e6d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3776;

    // 0x140142e81: mov r9, qword ptr [rbp - 0x80]
    r9 = v3742;

    // 0x140142e85: imul rdx, r9
    rdx = v4437;

    // 0x140142e96: mov r15, qword ptr [rbp - 0x88]
    r15 = v2888;

    // 0x140142ea4: sub rax, rcx
    rax = v4467;

    // 0x140142eaa: mov rdi, r10
    rdi = v4378;

    // 0x140142eb0: add r12, rcx
    r12 = v4493;

    // 0x140142eb3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3303;

    // 0x140142ebb: add r12, rsi
    r12 = v4501;

    // 0x140142eed: mov rax, r12
    rax = v4557;

    // 0x140142efa: imul rax, r8
    rax = t63;

    // 0x140142efe: mov r14b, byte ptr [rbp - 0x20]
    r14 = t64;

    // 0x140142f02: or r14b, cl
    r14 = t64;

    // 0x140142f05: mov rbx, rcx
    rbx = v4509;

    // 0x140142f0b: mov rcx, r11
    rcx = v4592;

    // 0x140142f0e: mov rsi, r11
    rsi = v4592;

    // 0x140142f11: sub rcx, rax
    rcx = t65;

    // 0x140142f14: add rax, r10
    rax = t66;

    // 0x140142f1b: imul rcx, rdx
    rcx = v4604;

    // 0x140142f1f: mov r14, qword ptr [rbp - 0x50]
    r14 = v2844;

    // 0x140142f34: mov rcx, rdi
    rcx = v4491;

    // 0x140142f4a: imul rax, r8
    rax = t67;

    // 0x140142f4e: mov r11, r8
    r11 = v4376;

    // 0x140142f51: add r10, rax
    r10 = t68;

    // 0x140142f5b: sub rsi, rax
    rsi = t69;

    // 0x140142f5e: imul rsi, rdx
    rsi = v4701;

    // 0x140142fc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v3022;

    // 0x140142fcc: imul rdx, r8
    rdx = t70;

    // 0x140142fd0: add rsi, rdx
    rsi = t71;

    // 0x140142fe0: imul rdx, r8
    rdx = t72;

    // 0x140142fe4: sub rdx, rcx
    rdx = t73;

    // 0x140142ff1: add r8, rdx
    r8 = t74;

    // 0x140142ff8: imul rsi, r11
    rsi = t75;

    // 0x140142ffc: add r8, rsi
    r8 = t76;

    // 0x14014300c: mov rax, qword ptr [rbp - 0x28]
    rax = v3327;

    // 0x140143010: sub rax, rdx
    rax = t77;

    // 0x14014301d: add rsi, rax
    rsi = t78;

    // 0x140143020: mov rax, r14
    rax = v4626;

    // 0x140143023: sub rax, rcx
    rax = t79;

    // 0x140143026: add rax, rdx
    rax = t80;

    // 0x140143029: imul rsi, r9
    rsi = v4908;

    // 0x14014302d: add rax, rsi
    rax = t81;

    // 0x140143034: sub rax, r8
    rax = v4938;

    // 0x140143041: add rdx, rax
    rdx = t82;

    // 0x140143044: add r8, rcx
    r8 = v4771;

    // 0x14014304b: add r8, rdx
    r8 = v4968;

    // 0x140143062: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2970;

    // 0x14014306c: mov r8, qword ptr [rbp - 0x18]
    r8 = v4525;

    // 0x140143070: sub rcx, r8
    rcx = v5010;

    // 0x1401430a0: imul rsi, r11
    rsi = t83;

    // 0x1401430a4: add rsi, rdx
    rsi = t84;

    // 0x1401430ab: sub rdx, rsi
    rdx = v5065;

    // 0x1401430ae: add rsi, rcx
    rsi = v5047;

    // 0x1401430be: mov r10, rcx
    r10 = v5107;

    // 0x1401430cb: mov r11, qword ptr [rbp - 0x10]
    r11 = v4301;

    // 0x1401430cf: mov r9, r11
    r9 = v5119;

    // 0x1401430d2: xor r9, r8
    r9 = v5117;

    // 0x1401430d9: mov rcx, r9
    rcx = v5130;

    // 0x1401430e0: mov rsi, r9
    rsi = v5130;

    // 0x1401430ee: mov rdi, rbx
    rdi = v4590;

    // 0x1401430f1: add r10, rdx
    r10 = v5115;

    // 0x14014310c: mov r8, r11
    r8 = v5119;

    // 0x14014310f: xor r8, rdx
    r8 = v5195;

    // 0x140143116: mov rcx, r8
    rcx = v5206;

    // 0x14014311d: mov rbx, r8
    rbx = v5206;

    // 0x140143131: mov r10, r11
    r10 = v5119;

    // 0x140143134: mov rax, r11
    rax = v5119;

    // 0x140143137: xor r10, r9
    r10 = v5235;

    // 0x14014313e: mov rcx, r10
    rcx = v5248;

    // 0x140143145: mov r11, r10
    r11 = v5248;

    // 0x14014319a: mov r10, rax
    r10 = v5239;

    // 0x14014319d: mov r14, rax
    r14 = v5239;

    // 0x1401431a0: xor r10, r9
    r10 = v5363;

    // 0x1401431a7: mov rcx, r10
    rcx = v5376;

    // 0x1401431ae: mov r11, r10
    r11 = v5376;

    // 0x1401431b5: shr r11, cl
    r11 = v5391;

    // 0x1401431ed: mov r9, r14
    r9 = v5367;

    // 0x1401431f0: xor r9, r8
    r9 = v5468;

    // 0x1401431f7: mov rcx, r9
    rcx = v5479;

    // 0x1401431fe: mov r10, r9
    r10 = v5479;

    // 0x140143243: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3009;

    // 0x14014324a: mov rsi, rbx
    rsi = v5580;

    // 0x14014324d: xor rsi, r9
    rsi = t85;

    // 0x140143250: imul rsi, r9
    rsi = t86;

    // 0x140143254: mov rcx, rsi
    rcx = v5591;

    // 0x140143257: shr rcx, 0x3c
    rcx = t87;

    // 0x14014325b: mov r8, rsi
    r8 = v5591;

    // 0x14014325e: shr r8, 0x20
    r8 = t88;

    // 0x140143262: shr r8, cl
    r8 = t89;

    // 0x140143265: xor r8, rsi
    r8 = t90;

    // 0x140143272: mov r11, rbx
    r11 = v5580;

    // 0x140143275: xor r11, r10
    r11 = t91;

    // 0x140143278: imul r11, r10
    r11 = t92;

    // 0x14014327c: mov rcx, r11
    rcx = v5638;

    // 0x14014327f: shr rcx, 0x3c
    rcx = t93;

    // 0x140143283: mov rsi, r11
    rsi = v5638;

    // 0x140143286: shr rsi, 0x20
    rsi = t94;

    // 0x14014328a: shr rsi, cl
    rsi = t95;

    // 0x14014328d: imul r8, r9
    r8 = t96;

    // 0x140143291: xor rsi, r11
    rsi = t97;

    // 0x140143294: imul rsi, r10
    rsi = t98;

    // 0x140143298: xor r8, rsi
    r8 = t99;

    // 0x1401432a5: mov r10, rbx
    r10 = v5580;

    // 0x1401432a8: mov r14, rbx
    r14 = v5580;

    // 0x1401432ab: xor r10, r9
    r10 = t100;

    // 0x1401432ae: imul r10, r9
    r10 = t101;

    // 0x1401432b2: mov rcx, r10
    rcx = v5702;

    // 0x1401432b5: shr rcx, 0x3c
    rcx = t102;

    // 0x1401432b9: mov r11, r10
    r11 = v5702;

    // 0x1401432bc: shr r11, 0x20
    r11 = t103;

    // 0x1401432c0: shr r11, cl
    r11 = t104;

    // 0x1401432cd: xor rcx, r8
    rcx = t105;

    // 0x1401432d0: xor r11, r10
    r11 = t106;

    // 0x1401432d3: imul r11, r9
    r11 = t107;

    // 0x1401432d7: xor r11, rsi
    r11 = t108;

    // 0x1401432e4: xor r8, r11
    r8 = t109;

    // 0x1401432fb: sub r9, rdx
    r9 = v5780;

    // 0x140143309: or r8, rcx
    r8 = t110;

    // 0x14014330c: sete bl
    rbx = t111;

    // 0x140143319: mov r10, r14
    r10 = v5693;

    // 0x14014331c: xor r10, r8
    r10 = t112;

    // 0x14014331f: imul r10, r8
    r10 = t113;

    // 0x140143323: mov rcx, r10
    rcx = v5827;

    // 0x140143326: shr rcx, 0x3c
    rcx = t114;

    // 0x14014332a: mov r11, r10
    r11 = v5827;

    // 0x14014332d: shr r11, 0x20
    r11 = t115;

    // 0x140143331: shr r11, cl
    r11 = t116;

    // 0x140143334: xor r11, r10
    r11 = t117;

    // 0x140143337: imul r11, r8
    r11 = t118;

    // 0x14014333e: xor r11, rsi
    r11 = t119;

    // 0x140143354: sete r8b
    r8 = t120;

    // 0x14014335e: mov rbx, r8
    rbx = v5897;

    // 0x14014336f: mov r10, r14
    r10 = v5693;

    // 0x140143372: xor r10, r8
    r10 = t121;

    // 0x140143375: imul r10, r8
    r10 = t122;

    // 0x140143379: mov rcx, r10
    rcx = v5928;

    // 0x14014337c: shr rcx, 0x3c
    rcx = t123;

    // 0x140143380: mov r11, r10
    r11 = v5928;

    // 0x140143383: shr r11, 0x20
    r11 = t124;

    // 0x140143387: shr r11, cl
    r11 = t125;

    // 0x14014338a: xor r11, r10
    r11 = t126;

    // 0x14014338d: imul r11, r8
    r11 = t127;

    // 0x140143391: xor r11, rsi
    r11 = t128;

    // 0x14014339b: add r9, rdx
    r9 = v5767;

    // 0x14014339e: mov rcx, r11
    rcx = v5968;

    // 0x1401433a1: sub rcx, r9
    rcx = v5994;

    // 0x1401433ae: add rdx, rcx
    rdx = t129;

    // 0x1401433b1: mov rax, qword ptr [rbp - 0x38]
    rax = v4680;

    // 0x1401433c6: mov r10, qword ptr [rbp - 0x58]
    r10 = v3925;

    // 0x1401433ca: xor r10, rsi
    r10 = t130;

    // 0x1401433cd: imul r10, rsi
    r10 = t131;

    // 0x1401433d1: mov rcx, r10
    rcx = v6045;

    // 0x1401433d4: shr rcx, 0x3c
    rcx = t132;

    // 0x1401433d8: mov r8, r10
    r8 = v6045;

    // 0x1401433db: shr r8, 0x20
    r8 = t133;

    // 0x1401433df: shr r8, cl
    r8 = t134;

    // 0x1401433e2: xor r8, r10
    r8 = t135;

    // 0x1401433e5: imul r8, rsi
    r8 = t136;

    // 0x1401433e9: xor r8, qword ptr [rbp - 0xa0]
    r8 = t137;

    // 0x1401433f4: add rdx, r9
    rdx = v5986;

    // 0x1401433f7: sub r8, rdx
    r8 = v6085;

    // 0x140143404: add rsi, r8
    rsi = t138;

    // 0x140143411: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2831;

    // 0x140143418: mov r11, r15
    r11 = v6124;

    // 0x140143422: mov rcx, r11
    rcx = v6135;

    // 0x140143429: mov r10, r11
    r10 = v6135;

    // 0x14014343d: mov r14, r15
    r14 = v6124;

    // 0x140143447: mov rcx, r14
    rcx = v6175;

    // 0x14014344e: mov r9, r14
    r9 = v6175;

    // 0x14014347e: sub r8, r13
    r8 = v6241;

    // 0x1401434b1: mov r11, r15
    r11 = v6124;

    // 0x1401434bb: mov rcx, r11
    rcx = v6302;

    // 0x1401434c2: mov rbx, r11
    rbx = v6302;

    // 0x1401434cc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4743;

    // 0x1401434d0: mov rax, qword ptr [rbp - 0x98]
    rax = v4682;

    // 0x1401434d7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4709;

    // 0x1401434f9: sete dil
    rdi = t139;

    // 0x14014350e: mov r11, r15
    r11 = v6124;

    // 0x140143518: mov rcx, r11
    rcx = v6393;

    // 0x14014351f: mov rbx, r11
    rbx = v6393;

    // 0x140143540: sete al
    rax = t140;

    // 0x140143553: mov rbx, r15
    rbx = v6124;

    // 0x14014355d: mov rcx, rbx
    rcx = v6467;

    // 0x140143564: mov r11, rbx
    r11 = v6467;

    // 0x140143578: sub r11, rdx
    r11 = v6507;

    // 0x14014357b: sub r11, rsi
    r11 = v6514;

    // 0x14014357e: sub r11, r8
    r11 = v6522;

    // 0x140143598: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3383;

    // 0x14014359f: xor r11, r10
    r11 = v6548;

    // 0x1401435a6: mov rcx, r11
    rcx = v6559;

    // 0x1401435ad: mov rbx, r11
    rbx = v6559;

    // 0x1401435cc: mov rcx, rbx
    rcx = v6599;

    // 0x1401435cf: sub rcx, rdx
    rcx = v6617;

    // 0x1401435d2: sub rcx, rsi
    rcx = v6619;

    // 0x1401435d5: and dil, r14b
    rdi = t139;

    // 0x1401435d8: and dil, al
    rdi = t139;

    // 0x1401435df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3303;

    // 0x1401435e9: mov r11, rdx
    r11 = v6653;

    // 0x1401435f3: sub rcx, r8
    rcx = v6627;

    // 0x1401435f6: sub rcx, r9
    rcx = v6677;

    // 0x140143606: add r13, qword ptr [rbp - 0xe0]
    r13 = v2792;

    // 0x14014360d: add r13, r8
    r13 = v6703;

    // 0x140143610: add r13, r9
    r13 = v6711;

    // 0x140143613: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3742;

    // 0x14014361d: mov r15, rcx
    r15 = v6729;

    // 0x140143624: add r13, rdx
    r13 = v6719;

    // 0x140143631: mov rdx, rcx
    rdx = v6772;

    // 0x14014363b: add rdx, rcx
    rdx = v6783;

    // 0x140143668: or rdx, r8
    rdx = v6851;

    // 0x140143675: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x140143679: imul rsi, rcx
    rsi = t141;

    // 0x14014367d: sub rcx, rdx
    rcx = v6867;

    // 0x140143680: mov r8, rcx
    r8 = v6873;

    // 0x140143683: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5560;

    // 0x14014368b: sub rcx, r8
    rcx = v6873;

    // 0x140143698: add r9, rcx
    r9 = t142;

    // 0x14014369b: mov rax, rcx
    rax = v6889;

    // 0x14014369e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5790;

    // 0x1401436aa: sub rsi, rcx
    rsi = v6869;

    // 0x1401436ad: sub rsi, r9
    rsi = v6917;

    // 0x1401436ba: add r10, rsi
    r10 = t143;

    // 0x1401436bd: sub r12, rdx
    r12 = v4557;

    // 0x1401436c0: sub r12, r8
    r12 = v6943;

    // 0x1401436c3: mov r14, qword ptr [rbp - 0x28]
    r14 = v5897;

    // 0x1401436cb: sub r12, r9
    r12 = v6951;

    // 0x1401436d2: sub r12, r10
    r12 = v6965;

    // 0x1401436d5: add rcx, rdx
    rcx = v6973;

    // 0x1401436d8: sub rax, rdx
    rax = v6907;

    // 0x1401436db: mov r9, qword ptr [rbp - 0x38]
    r9 = v6016;

    // 0x1401436e3: add rcx, r12
    rcx = v7001;

    // 0x1401436e6: sub rax, r12
    rax = v6991;

    // 0x1401436e9: or r15, r11
    r15 = v6664;

    // 0x1401436ec: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6251;

    // 0x1401436f0: mov r11, rsi
    r11 = v7028;

    // 0x1401436f3: or r11, rbx
    r11 = v6909;

    // 0x1401436f6: or r11, r15
    r11 = v7021;

    // 0x1401436f9: or r15, rsi
    r15 = v7028;

    // 0x140143700: mov r8, r15
    r8 = v7046;

    // 0x140143703: add rax, rcx
    rax = v7005;

    // 0x140143717: mov r13, qword ptr [rbp - 0x148]
    r13 = v2818;

    // 0x14014371e: imul rcx, r13
    rcx = t144;

    // 0x140143722: mov rax, qword ptr [rbp - 0x18]
    rax = v4525;

    // 0x140143726: sub r13, rax
    r13 = v7080;

    // 0x140143729: mov rsi, rdi
    rsi = v6883;

    // 0x14014372c: mov r12, rdi
    r12 = v6883;

    // 0x14014372f: or rsi, rbx
    rsi = v6909;

    // 0x140143736: mov r15, rbx
    r15 = v6909;

    // 0x140143739: mov rdx, rsi
    rdx = v7100;

    // 0x140143740: mov r10, r14
    r10 = v6959;

    // 0x140143743: mov rsi, r14
    rsi = v6959;

    // 0x140143746: mov rbx, r9
    rbx = v6999;

    // 0x140143749: or rsi, r9
    rsi = v6999;

    // 0x14014374c: sub rcx, rax
    rcx = v7082;

    // 0x14014374f: sub rcx, rdx
    rcx = v7139;

    // 0x14014375a: sub r13, rdx
    r13 = v7088;

    // 0x14014375d: add rsi, rcx
    rsi = v7155;

    // 0x140143760: sub r13, rcx
    r13 = v7161;

    // 0x140143767: mov r14, r8
    r14 = v7057;

    // 0x14014376a: add r13, rsi
    r13 = v7169;

    // 0x14014377b: mov r8, qword ptr [rbp - 0x40]
    r8 = v2846;

    // 0x140143782: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4781;

    // 0x140143799: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2955;

    // 0x1401437aa: add rdx, rsi
    rdx = v7221;

    // 0x1401437d2: mov r9, qword ptr [rbp - 0x68]
    r9 = v2922;

    // 0x1401437d6: imul rcx, r9
    rcx = t145;

    // 0x1401437e8: add rdi, rcx
    rdi = t146;

    // 0x1401437ef: sub rdi, rsi
    rdi = v7299;

    // 0x1401437fc: add rcx, rdi
    rcx = t147;

    // 0x140143803: add rcx, rsi
    rcx = v7307;

    // 0x140143810: imul rax, r9
    rax = t148;

    // 0x140143814: sub rax, rcx
    rax = v7343;

    // 0x14014381b: add rax, rcx
    rax = v7333;

    // 0x14014381e: add r9, rax
    r9 = v7287;

    // 0x14014382d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4301;

    // 0x140143838: add rax, r9
    rax = v7367;

    // 0x14014383f: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2983;

    // 0x140143846: sub rcx, r8
    rcx = v7432;

    // 0x140143849: or r11, rbx
    r11 = v7130;

    // 0x14014384c: or r11, r10
    r11 = v7126;

    // 0x14014384f: mov r9, qword ptr [rbp - 0x100]
    r9 = v5439;

    // 0x140143856: or r9, r11
    r9 = v7456;

    // 0x140143859: or r11, r12
    r11 = v7098;

    // 0x140143860: add r11, r8
    r11 = v7402;

    // 0x140143871: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2996;

    // 0x14014387c: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3076;

    // 0x140143883: sub rcx, rsi
    rcx = v7499;

    // 0x14014388a: add rcx, rsi
    rcx = v7503;

    // 0x14014389b: sub rdi, rcx
    rdi = v7497;

    // 0x14014389e: mov r8, rdi
    r8 = v7531;

    // 0x1401438a5: sub rsi, rcx
    rsi = v7527;

    // 0x1401438a8: sub rsi, r8
    rsi = v7545;

    // 0x1401438af: mov rax, qword ptr [rbp - 0x20]
    rax = v4743;

    // 0x1401438b3: sub rax, rcx
    rax = v7565;

    // 0x1401438b6: sub rax, r8
    rax = v7567;

    // 0x1401438b9: sub rax, rsi
    rax = v7575;

    // 0x1401438bc: add rsi, r8
    rsi = v7541;

    // 0x1401438bf: sub rdi, rsi
    rdi = v7531;

    // 0x1401438c2: add rsi, rcx
    rsi = v7517;

    // 0x1401438c9: sub rdi, rax
    rdi = v7599;

    // 0x1401438cc: add rsi, rax
    rsi = v7615;

    // 0x1401438da: add rsi, rdi
    rsi = v7646;

    // 0x1401438dd: mov rax, qword ptr [rbp - 0x110]
    rax = v5350;

    // 0x1401438eb: mov rcx, r9
    rcx = v7458;

    // 0x1401438fb: imul rax, rcx
    rax = v7676;

    // 0x14014390c: mov r8, rcx
    r8 = v7684;

    // 0x140143942: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3022;

    // 0x140143946: imul rdx, rdi
    rdx = t149;

    // 0x14014394a: add rax, rdx
    rax = t150;

    // 0x140143951: sub rax, rcx
    rax = v7724;

    // 0x14014395e: add rdx, rax
    rdx = t151;

    // 0x140143965: add rdx, rcx
    rdx = v7732;

    // 0x140143972: mov rcx, rdi
    rcx = v7718;

    // 0x140143975: imul rax, rdi
    rax = t152;

    // 0x140143979: sub rax, rdx
    rax = v7770;

    // 0x140143980: add rax, rdx
    rax = v7758;

    // 0x140143983: add rcx, rax
    rcx = v7768;

    // 0x14014398d: add rax, rcx
    rax = v7794;

    // 0x1401439a8: mov rax, rcx
    rax = v7835;

    // 0x1401439ae: mov r13, rax
    r13 = v7841;

    // 0x1401439b6: mov r9, rdi
    r9 = v7848;

    // 0x1401439bd: add r9, rdx
    r9 = v7852;

    // 0x1401439ca: mov rax, rcx
    rax = v7835;

    // 0x1401439d1: add r9, rax
    r9 = v7856;

    // 0x1401439f0: mov rax, rcx
    rax = v7835;

    // 0x1401439f6: mov r15, rax
    r15 = v7894;

    // 0x1401439f9: add rdi, rdx
    rdi = v7888;

    // 0x1401439fc: add rdi, r10
    rdi = v7901;

    // 0x1401439ff: mov rax, qword ptr [rbp - 0x40]
    rax = v2846;

    // 0x140143a05: imul r8, qword ptr [rbp - 0xc0]
    r8 = v3009;

    // 0x140143a11: mov rcx, r15
    rcx = v7899;

    // 0x140143a14: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3048;

    // 0x140143a1b: add rcx, rdx
    rcx = v7938;

    // 0x140143a1e: mov r10, rdi
    r10 = v7909;

    // 0x140143a21: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3035;

    // 0x140143a28: adc r10, r14
    r10 = v7948;

    // 0x140143a2e: mov r8b, byte ptr [rbp - 0x88]
    r8 = t153;

    // 0x140143a35: and r8b, byte ptr [rbp - 0x98]
    r8 = t153;

    // 0x140143a3c: and r8b, byte ptr [rbp - 0xa0]
    r8 = t153;

    // 0x140143a4d: mov r8, qword ptr [rbp - 0x78]
    r8 = v3303;

    // 0x140143a54: or r11, rax
    r11 = v7985;

    // 0x140143a57: imul r10, r11
    r10 = v7952;

    // 0x140143a5f: add r13, r11
    r13 = v8014;

    // 0x140143a73: mov rax, rdx
    rax = v7938;

    // 0x140143a7d: mov rcx, rax
    rcx = v8054;

    // 0x140143a80: add rdx, r12
    rdx = v8050;

    // 0x140143a83: mov rax, r14
    rax = v7950;

    // 0x140143a8a: add rax, rdx
    rax = v8061;

    // 0x140143a8d: add rcx, r15
    rcx = v7899;

    // 0x140143a90: adc rax, rdi
    rax = v7909;

    // 0x140143a93: sub rcx, r11
    rcx = v8083;

    // 0x140143aa1: add rcx, r13
    rcx = v8018;

    // 0x140143aae: mov r12, qword ptr [rbp - 0x178]
    r12 = v3061;

    // 0x140143ab5: sub r12, qword ptr [rbp - 0x70]
    r12 = v8150;

    // 0x140143ab9: mov rax, qword ptr [rbp - 0x30]
    rax = v7100;

    // 0x140143abd: or rax, qword ptr [rbp - 0x28]
    rax = v5897;

    // 0x140143acf: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3009;

    // 0x140143ad6: mov ebx, edi
    rbx = t154;

    // 0x140143ad8: and ebx, r9d
    rbx = t155;

    // 0x140143adb: mov eax, edi
    rax = t156;

    // 0x140143add: and eax, 0x9e38bb
    rax = t157;

    // 0x140143ae2: add eax, eax
    rax = t158;

    // 0x140143ae4: lea r11d, [rdi + 0x89e38bb]
    r11 = t159;

    // 0x140143aeb: and r11d, r9d
    r11 = t160;

    // 0x140143aee: neg eax
    rax = t161;

    // 0x140143af0: lea r8d, [rdi + rax]
    r8 = t162;

    // 0x140143af4: add r8d, 0x89e38bb
    r8 = t163;

    // 0x140143afb: and r8d, r9d
    r8 = t164;

    // 0x140143afe: mov rdx, rdi
    rdx = v8186;

    // 0x140143b01: shr rdx, 0x1c
    rdx = t165;

    // 0x140143b05: mov r14d, edx
    r14 = t166;

    // 0x140143b08: and r14d, r9d
    r14 = t167;

    // 0x140143b0b: mov r10, rdi
    r10 = v8186;

    // 0x140143b0e: shr r10, 0x1b
    r10 = t168;

    // 0x140143b12: and r10d, 0xbf4b1a5
    r10 = t169;

    // 0x140143b1e: seta al
    rax = t170;

    // 0x140143b24: adc edx, 0xdfa58d2
    rdx = t171;

    // 0x140143b34: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4980;

    // 0x140143b3b: mov r15, qword ptr [rbp - 0x128]
    r15 = v5165;

    // 0x140143b46: mov r11d, edx
    r11 = t171;

    // 0x140143b49: sub r11d, r10d
    r11 = t172;

    // 0x140143b4c: sub r11d, eax
    r11 = t173;

    // 0x140143b4f: mov ebx, r11d
    rbx = t173;

    // 0x140143b52: shl r11, 0x1c
    r11 = t174;

    // 0x140143b56: or r8, r11
    r8 = t175;

    // 0x140143b59: and ebx, r9d
    rbx = t176;

    // 0x140143b5c: and edx, r9d
    rdx = t177;

    // 0x140143b5f: mov r9, rdi
    r9 = v8186;

    // 0x140143b62: shr r9, 0x38
    r9 = t178;

    // 0x140143b66: shr rdi, 0x37
    rdi = t179;

    // 0x140143b6a: and dil, 0xeb
    rdi = t180;

    // 0x140143b6e: mov r11, qword ptr [rbp - 0x40]
    r11 = v2846;

    // 0x140143b7c: seta bl
    rbx = t181;

    // 0x140143b7f: add r10d, eax
    r10 = t182;

    // 0x140143b82: neg r10d
    r10 = t183;

    // 0x140143b8c: sete r10b
    r10 = t184;

    // 0x140143b90: and al, r10b
    rax = t185;

    // 0x140143b93: or al, bl
    rax = t186;

    // 0x140143b95: add al, dil
    rax = t187;

    // 0x140143b98: mul r11b
    rax = t188;

    // 0x140143ba8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6753;

    // 0x140143bb7: mov rbx, qword ptr [rbp - 0x160]
    rbx = v2673;

    // 0x140143bc1: mov r10, qword ptr [rbp - 0x90]
    r10 = v7059;

    // 0x140143bcc: mov r10, qword ptr [rbp - 0x18]
    r10 = v7191;

    // 0x140143bd4: mov r10, qword ptr [rbp - 0x10]
    r10 = v7413;

    // 0x140143bdf: mov r10, qword ptr [rbp - 0x68]
    r10 = v7476;

    // 0x140143bf1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7921;

    // 0x140143bfc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7814;

    // 0x140143c07: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8131;

    // 0x140143c1c: adc al, r9b
    rax = t189;

    // 0x140143c29: and rcx, r8
    rcx = t190;

    // 0x140143c2c: add al, 0x75
    rax = t191;

    // 0x140143c2e: movzx eax, al
    rax = t192;

    // 0x140143c31: shl rax, 0x38
    rax = t193;

    // 0x140143c35: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4318;

    // 0x140143c39: sub rcx, rsi
    rcx = v8652;

    // 0x140143c3c: add rcx, rax
    rcx = t194;

    // 0x140143c3f: mov r8, qword ptr [rbp - 0x30]
    r8 = v8169;

    // 0x140143c47: sub rcx, r8
    rcx = v8688;

    // 0x140143c4a: mov rsi, r12
    rsi = v8152;

    // 0x140143c4d: sub rsi, r8
    rsi = v8708;

    // 0x140143c50: mov r12, qword ptr [rbp - 0x38]
    r12 = v6016;

    // 0x140143c58: add rax, rcx
    rax = v8720;

    // 0x140143c5b: sub rsi, rcx
    rsi = v8710;

    // 0x140143c66: add rsi, rax
    rsi = v8724;

    // 0x140143c7a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5299;

    // 0x140143c84: mov r10, qword ptr [rbp - 0x48]
    r10 = v5790;

    // 0x140143c8c: add rax, rcx
    rax = v8765;

    // 0x140143c8f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5968;

    // 0x140143c96: sub rsi, rax
    rsi = t195;

    // 0x140143ca3: add rcx, rsi
    rcx = t196;

    // 0x140143ca6: mov r15, qword ptr [rbp - 0x28]
    r15 = v5897;

    // 0x140143cbb: sub r8, rcx
    r8 = v8817;

    // 0x140143cbe: mov r11, qword ptr [rbp - 0x58]
    r11 = v6251;

    // 0x140143cc6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6599;

    // 0x140143cd0: sub rsi, rcx
    rsi = v8841;

    // 0x140143cd3: sub rsi, r8
    rsi = v8849;

    // 0x140143cd6: mov r9, rsi
    r9 = v8857;

    // 0x140143ced: add rax, rcx
    rax = v8877;

    // 0x140143cf0: add rax, r8
    rax = v8885;

    // 0x140143d00: mov r14, qword ptr [rbp - 0x80]
    r14 = v6729;

    // 0x140143d08: add rcx, rsi
    rcx = v8903;

    // 0x140143d1c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5560;

    // 0x140143d32: add rdi, rcx
    rdi = v8510;

    // 0x140143d39: sub rcx, rdi
    rcx = v8946;

    // 0x140143d46: add rsi, rcx
    rsi = v8970;

    // 0x140143d4d: sub rcx, rsi
    rcx = v8962;

    // 0x140143d5a: add r8, rcx
    r8 = v8992;

    // 0x140143d61: sub rcx, r8
    rcx = v8984;

    // 0x140143d6e: lea r10, [rcx + r9]
    r10 = v9014;

    // 0x140143d76: sub rcx, r10
    rcx = v9006;

    // 0x140143d83: add r11, rcx
    r11 = v9030;

    // 0x140143d8e: sub rcx, r11
    rcx = v9022;

    // 0x140143d91: add rcx, r9
    rcx = v9014;

    // 0x140143d98: add rax, qword ptr [rbp - 0xd8]
    rax = v2970;

    // 0x140143d9f: add rax, rdi
    rax = v9064;

    // 0x140143da2: add rax, rsi
    rax = v9072;

    // 0x140143da5: add rax, r8
    rax = v9080;

    // 0x140143da8: add rax, r10
    rax = v9088;

    // 0x140143dab: add rax, r11
    rax = v9096;

    // 0x140143dae: add rax, rcx
    rax = v9104;

    // 0x140143dc1: mov r12, rbx
    r12 = v8516;

    // 0x140143dcb: pop rbp
    rbp = v2057;

    // 0x14045675f: mov rsp, r12
    rsp = v9138;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8529;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8542;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8555;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8568;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7650;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8592;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8605;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8744;

    // 0x14038d0ae: pop rax
    rax = v9198;

    // 0x14038d0c9: pop rax
    rax = v9466;

    // 0x14038d18b: pop rbx
    rbx = v9216;

    // 0x14038d18c: pop rax
    rax = v9513;

    // 0x1421d61f2: mov rax, qword ptr [r12]
    rax = v9862;

    // 0x1414fd4d4: mov rax, qword ptr [r12 + 0x198]
    rax = v9914;

    // 0x1414fd4e6: mov rdi, rax
    rdi = v9968;

    // 0x1414fd4f0: mov rcx, rdi
    rcx = v9981;

    // 0x1414fd4f7: mov rsi, rdi
    rsi = v9981;

    // 0x1414fd50b: mov r9, rax
    r9 = v9968;

    // 0x1414fd515: mov rcx, r9
    rcx = v10021;

    // 0x1414fd51c: mov r10, r9
    r10 = v10021;

    // 0x1414fd54e: mov rdi, rax
    rdi = v9968;

    // 0x1414fd558: mov rcx, rdi
    rcx = v10100;

    // 0x1414fd55f: mov r9, rdi
    r9 = v10100;

    // 0x1414fd58a: mov r9, rax
    r9 = v9968;

    // 0x1414fd594: mov rcx, r9
    rcx = v10167;

    // 0x1414fd59b: mov r10, r9
    r10 = v10167;

    // 0x1414fd5ce: mov r9, rax
    r9 = v9968;

    // 0x1414fd5d8: mov rcx, r9
    rcx = v10250;

    // 0x1414fd5df: mov r10, r9
    r10 = v10250;

    // 0x1414fd5e9: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v9929;

    // 0x1414fd626: mov r9, qword ptr [r12 + 0xe8]
    r9 = v9196;

    // 0x1414fd646: mov r14, r9
    r14 = v10348;

    // 0x1414fd649: xor r14, r11
    r14 = v10361;

    // 0x1414fd650: mov rcx, r14
    rcx = v10372;

    // 0x1414fd657: mov r10, r14
    r10 = v10372;

    // 0x1414fd65e: shr r10, cl
    r10 = v10387;

    // 0x1414fd661: sub r8, rdi
    r8 = v10359;

    // 0x1414fd675: mov r14, r9
    r14 = v10348;

    // 0x1414fd678: xor r14, r11
    r14 = v10420;

    // 0x1414fd67f: mov rcx, r14
    rcx = v10431;

    // 0x1414fd686: mov r15, r14
    r15 = v10431;

    // 0x1414fd6b1: mov r15, r9
    r15 = v10348;

    // 0x1414fd6b4: xor r15, r14
    r15 = v10487;

    // 0x1414fd6bb: mov rcx, r15
    rcx = v10498;

    // 0x1414fd6c2: mov r13, r15
    r13 = v10498;

    // 0x1414fd6cc: imul r8, rsi
    r8 = v10401;

    // 0x1414fd6f8: mov r15, r9
    r15 = v10348;

    // 0x1414fd6fb: xor r15, r14
    r15 = v10567;

    // 0x1414fd702: mov rcx, r15
    rcx = v10578;

    // 0x1414fd709: mov r13, r15
    r13 = v10578;

    // 0x1414fd742: xor r9, r15
    r9 = v10653;

    // 0x1414fd749: mov rcx, r9
    rcx = v10662;

    // 0x1414fd750: mov rbx, r9
    rbx = v10662;

    // 0x1414fd774: sub rbx, rdi
    rbx = v10709;

    // 0x1414fd787: mov rbx, qword ptr [r12]
    rbx = v9895;

    // 0x1414fd78b: add rdi, rbx
    rdi = v10752;

    // 0x1414fd7a2: add rcx, r10
    rcx = v10772;

    // 0x1414fd7a5: mov rdi, qword ptr [r12 + 0x88]
    rdi = v9186;

    // 0x1414fd7ad: sub rdi, rax
    rdi = t197;

    // 0x1414fd7b0: or rsi, r11
    rsi = v10352;

    // 0x1414fd7b3: imul rdi, rsi
    rdi = v10794;

    // 0x1414fd7b7: add rdi, rax
    rdi = t198;

    // 0x1414fd7ba: mov rax, qword ptr [r12 + 0xc0]
    rax = v9575;

    // 0x1414fd804: add rdx, r9
    rdx = v10889;

    // 0x1414fd819: imul rdx, rsi
    rdx = v10916;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v10856;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v10897;

    // 0x14038d534: mov rsp, r12
    rsp = v9858;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;

    // 0x14038d56b: mov r12, rsp
    r12 = v10967;

    // 0x1413477c6: mov rbp, rsp
    rbp = v12059;

    // 0x1413477e7: mov r15, qword ptr [r12 + 0x198]
    r15 = v12020;

    // 0x14134781e: mov r8, rax
    r8 = v12107;

    // 0x14134785e: sub rdx, rsi
    rdx = v12196;

    // 0x14134786b: add rcx, rsi
    rcx = v12223;

    // 0x14134786e: mov rsi, qword ptr [r12]
    rsi = v11999;

    // 0x141347879: imul rdx, r14
    rdx = v12215;

    // 0x141347895: mov rdx, qword ptr [r12 + 0x88]
    rdx = v10813;

    // 0x1413478bf: mov rdx, qword ptr [r12 + 0x158]
    rdx = v9218;

    // 0x141347913: sub rdx, rsi
    rdx = v12406;

    // 0x141347919: add rcx, rsi
    rcx = v12422;

    // 0x14134791c: imul rdx, r14
    rdx = v12414;

    // 0x141347939: or r13, rdi
    r13 = v12368;

    // 0x141347946: mov rsi, r13
    rsi = v12472;

    // 0x141347949: xor rsi, rdx
    rsi = v12479;

    // 0x141347950: mov rcx, rsi
    rcx = v12490;

    // 0x141347957: mov rax, rsi
    rax = v12490;

    // 0x14134795e: shr rax, cl
    rax = v12505;

    // 0x141347972: mov rsi, r13
    rsi = v12472;

    // 0x141347975: xor rsi, rdx
    rsi = v12530;

    // 0x14134797c: mov rcx, rsi
    rcx = v12541;

    // 0x141347983: mov r8, rsi
    r8 = v12541;

    // 0x1413479d3: mov r9, r13
    r9 = v12472;

    // 0x1413479d6: xor r9, r8
    r9 = v12640;

    // 0x1413479dd: mov rcx, r9
    rcx = v12651;

    // 0x1413479e4: mov r10, r9
    r10 = v12651;

    // 0x1413479eb: shr r10, cl
    r10 = v12666;

    // 0x141347a1c: mov r10, r13
    r10 = v12472;

    // 0x141347a1f: xor r10, r9
    r10 = v12738;

    // 0x141347a26: mov rcx, r10
    rcx = v12749;

    // 0x141347a2d: mov rbx, r10
    rbx = v12749;

    // 0x141347a71: or rcx, qword ptr [rbp - 0xd0]
    rcx = v12837;

    // 0x141347a7c: imul r11, rcx
    r11 = v12600;

    // 0x141347a80: mov r10, qword ptr [rbp - 0x40]
    r10 = v12188;

    // 0x141347a8a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12081;

    // 0x141347a97: imul rsi, r14
    rsi = v12882;

    // 0x141347aa5: mov rax, rcx
    rax = v12890;

    // 0x141347aa8: mov r12, rcx
    r12 = v12890;

    // 0x141347ac5: mov r11, rax
    r11 = v12937;

    // 0x141347ad5: imul rax, r14
    rax = v12966;

    // 0x141347b2e: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12301;

    // 0x141347b35: sub rsi, r12
    rsi = t205;

    // 0x141347b38: sub rsi, rcx
    rsi = t206;

    // 0x141347b45: add rdi, rsi
    rdi = t207;

    // 0x141347b58: imul rdi, r9
    rdi = v13076;

    // 0x141347b5c: add rsi, rdi
    rsi = t208;

    // 0x141347b62: imul rdx, r9
    rdx = v13039;

    // 0x141347b87: imul rax, r14
    rax = v13156;

    // 0x141347bbc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v12340;

    // 0x141347bc3: sub rsi, r12
    rsi = t209;

    // 0x141347bc6: sub rsi, rcx
    rsi = t210;

    // 0x141347bd3: add rdi, rsi
    rdi = t211;

    // 0x141347be6: imul rdi, r9
    rdi = v13243;

    // 0x141347bea: add rsi, rdi
    rsi = t212;

    // 0x141347bf0: imul rdx, r9
    rdx = v13206;

    // 0x141347c19: imul rax, r14
    rax = v13334;

    // 0x141347c7b: imul rdi, r9
    rdi = v13411;

    // 0x141347c85: imul rcx, r9
    rcx = v13367;

    // 0x141347c9a: mov rax, r10
    rax = v12872;

    // 0x141347cb3: mov rsi, r9
    rsi = v12995;

    // 0x141347cbd: imul rcx, rax
    rcx = v13493;

    // 0x141347ce1: mov r9, r15
    r9 = v12096;

    // 0x141347cf4: mov r15, qword ptr [rbp - 0x38]
    r15 = v12184;

    // 0x141347cf8: imul rcx, r15
    rcx = v13575;

    // 0x141347d09: mov r11, qword ptr [rbp - 0xc0]
    r11 = v12314;

    // 0x141347d2f: imul rdx, rsi
    rdx = v13634;

    // 0x141347d36: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v12083;

    // 0x141347d3d: mov rsi, rdi
    rsi = v13670;

    // 0x141347d4e: mov rax, rsi
    rax = v13674;

    // 0x141347d54: mov r10, rax
    r10 = v13685;

    // 0x141347d59: mov rax, r9
    rax = v13563;

    // 0x141347d95: mov rdi, rdx
    rdi = v13751;

    // 0x141347d98: add rax, r10
    rax = v13690;

    // 0x141347db5: mov rsi, rax
    rsi = v13757;

    // 0x141347dbb: add rsi, rsi
    rsi = v13786;

    // 0x141347dbe: add rcx, rax
    rcx = v13782;

    // 0x141347dc1: mov rdx, rcx
    rdx = v13801;

    // 0x141347dc4: sub rcx, rsi
    rcx = v13801;

    // 0x141347dca: mov rsi, rax
    rsi = v13757;

    // 0x141347de0: mov r10, rax
    r10 = v13757;

    // 0x141347e2c: imul r10, r15
    r10 = v13979;

    // 0x141347e5a: mov r9, qword ptr [rbp - 8]
    r9 = v12995;

    // 0x141347e5e: imul rax, r9
    rax = v14017;

    // 0x141347e72: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13563;

    // 0x141347e79: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12188;

    // 0x141347e7d: mov rcx, rbx
    rcx = v14079;

    // 0x141347e90: imul rdx, r15
    rdx = v14093;

    // 0x141347ebd: imul rsi, r9
    rsi = v14140;

    // 0x141347ed5: mov rdx, rbx
    rdx = v14079;

    // 0x141347ef8: imul rcx, r15
    rcx = v14208;

    // 0x141347f15: imul rsi, r9
    rsi = v14255;

    // 0x141347f19: mov r12, r9
    r12 = v14046;

    // 0x141347f44: mov r11, rax
    r11 = v14323;

    // 0x141347f79: xor r13, rdi
    r13 = v14371;

    // 0x141347f80: mov rcx, r13
    rcx = v14380;

    // 0x141347f87: mov rsi, r13
    rsi = v14380;

    // 0x141347f8e: shr rsi, cl
    rsi = v14395;

    // 0x141347f9e: mov rax, qword ptr [rbp - 0x10]
    rax = v12368;

    // 0x141347fa2: mov r9, rax
    r9 = v14418;

    // 0x141347fa5: xor r9, r8
    r9 = v14416;

    // 0x141347fac: mov rcx, r9
    rcx = v14429;

    // 0x141347fb3: mov rdx, r9
    rdx = v14429;

    // 0x141347fd6: mov r9, rax
    r9 = v14418;

    // 0x141347fd9: xor r9, r8
    r9 = v14480;

    // 0x141347fe0: mov rcx, r9
    rcx = v14491;

    // 0x141347fe7: mov rdi, r9
    rdi = v14491;

    // 0x141347fee: shr rdi, cl
    rdi = v14506;

    // 0x141348008: mov r9, rax
    r9 = v14418;

    // 0x14134800b: xor r9, r8
    r9 = v14546;

    // 0x141348012: mov rcx, r9
    rcx = v14557;

    // 0x141348019: mov rbx, r9
    rbx = v14557;

    // 0x141348051: mov r9, rax
    r9 = v14418;

    // 0x141348054: xor r9, rdi
    r9 = v14623;

    // 0x14134805b: mov rcx, r9
    rcx = v14634;

    // 0x141348062: mov rbx, r9
    rbx = v14634;

    // 0x141348083: imul r11, r12
    r11 = v14331;

    // 0x1413480a1: mov r9, rax
    r9 = v14418;

    // 0x1413480a4: xor r9, r8
    r9 = v14721;

    // 0x1413480ab: mov rcx, r9
    rcx = v14732;

    // 0x1413480b2: mov rbx, r9
    rbx = v14732;

    // 0x1413480b9: shr rbx, cl
    rbx = v14747;

    // 0x1413480f3: add r15, rsi
    r15 = v14462;

    // 0x141348103: imul rax, qword ptr [rbp - 0x78]
    rax = v14838;

    // 0x141348108: mov rbx, rax
    rbx = v14846;

    // 0x141348115: mov rax, qword ptr [rbp - 0xb8]
    rax = v12083;

    // 0x14134811c: mov rdx, rax
    rdx = v14854;

    // 0x14134811f: xor rdx, r8
    rdx = v14852;

    // 0x141348126: mov rcx, rdx
    rcx = v14865;

    // 0x14134812d: mov rsi, rdx
    rsi = v14865;

    // 0x141348144: mov r10, rax
    r10 = v14854;

    // 0x141348147: xor r10, r9
    r10 = v14901;

    // 0x14134814e: mov rcx, r10
    rcx = v14912;

    // 0x141348155: mov rdx, r10
    rdx = v14912;

    // 0x141348177: mov r9, rax
    r9 = v14854;

    // 0x14134817a: mov r11, rax
    r11 = v14854;

    // 0x14134817d: xor r9, r8
    r9 = v14963;

    // 0x141348184: mov rcx, r9
    rcx = v14976;

    // 0x14134818b: mov r10, r9
    r10 = v14976;

    // 0x1413481b9: mov rax, qword ptr [rbp - 0x48]
    rax = v13563;

    // 0x1413481bd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12184;

    // 0x1413481cb: mov r13, rbx
    r13 = v14850;

    // 0x1413481e6: imul r10, rax
    r10 = v15080;

    // 0x1413481fa: mov r14, r11
    r14 = v14967;

    // 0x1413481fd: mov r8, r11
    r8 = v14967;

    // 0x141348200: xor r8, rsi
    r8 = v15112;

    // 0x141348207: mov rcx, r8
    rcx = v15125;

    // 0x14134820e: mov r11, r8
    r11 = v15125;

    // 0x14134821f: mov rsi, rdi
    rsi = v15043;

    // 0x141348248: mov r11, r14
    r11 = v15114;

    // 0x14134824b: xor r11, r8
    r11 = v15202;

    // 0x141348252: mov rcx, r11
    rcx = v15213;

    // 0x141348259: mov rsi, r11
    rsi = v15213;

    // 0x141348265: mov r9, rax
    r9 = v15242;

    // 0x141348289: mov rax, qword ptr [rbp - 0x80]
    rax = v12327;

    // 0x14134828d: mov r11, rax
    r11 = v15306;

    // 0x141348290: xor r11, r8
    r11 = v15304;

    // 0x141348297: mov rcx, r11
    rcx = v15317;

    // 0x14134829e: mov r14, r11
    r14 = v15317;

    // 0x1413482b9: lea r9, [r10 + rdi]
    r9 = v15099;

    // 0x1413482de: mov r12, rax
    r12 = v15306;

    // 0x1413482e1: mov rsi, rax
    rsi = v15306;

    // 0x1413482e4: xor r12, r11
    r12 = v15391;

    // 0x1413482eb: mov rcx, r12
    rcx = v15404;

    // 0x1413482f2: mov r8, r12
    r8 = v15404;

    // 0x141348310: mov r12, rax
    r12 = v15306;

    // 0x141348313: xor r12, r11
    r12 = v15451;

    // 0x14134831a: mov rcx, r12
    rcx = v15462;

    // 0x141348321: mov r13, r12
    r13 = v15462;

    // 0x14134834f: mov rdx, qword ptr [rbp - 8]
    rdx = v12995;

    // 0x141348362: imul rbx, rax
    rbx = v15372;

    // 0x141348377: mov r12, rsi
    r12 = v15395;

    // 0x14134837a: xor r12, r11
    r12 = v15564;

    // 0x141348381: mov rcx, r12
    rcx = v15575;

    // 0x141348388: mov r13, r12
    r13 = v15575;

    // 0x1413483bb: xor rsi, r11
    rsi = v15648;

    // 0x1413483c2: mov rcx, rsi
    rcx = v15657;

    // 0x1413483c9: mov r13, rsi
    r13 = v15657;

    // 0x1413483d7: mov r14, rax
    r14 = v15646;

    // 0x1413483f8: sub r13, rdi
    r13 = v15742;

    // 0x14134840b: mov rax, qword ptr [rbp - 0xb0]
    rax = v12250;

    // 0x141348434: add rax, rcx
    rax = v15815;

    // 0x14134843e: mov rax, qword ptr [rbp - 0x10]
    rax = v12368;

    // 0x141348451: mov r15, rax
    r15 = v15846;

    // 0x14134845a: mov rax, qword ptr [rbp - 0x58]
    rax = v12452;

    // 0x1413484cc: mov r9, r15
    r9 = v16007;

    // 0x14134851a: or rcx, r15
    rcx = v16000;

    // 0x14134852c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16115;

    // 0x14134857c: mov r11, qword ptr [rbp - 0x30]
    r11 = v14168;

    // 0x1413485b5: or rax, r8
    rax = v16523;

    // 0x1413485b8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12725;

    // 0x1413485d0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12275;

    // 0x1413485de: add rax, rsi
    rax = v16537;

    // 0x1413485e1: mov rcx, rsi
    rcx = v16586;

    // 0x1413485e4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12301;

    // 0x1413485eb: sub rsi, rax
    rsi = t213;

    // 0x1413485ee: imul rsi, qword ptr [rbp - 0x78]
    rsi = v16602;

    // 0x1413485f3: add rcx, rsi
    rcx = v16610;

    // 0x1413485f6: sub rdx, rcx
    rdx = t214;

    // 0x1413485f9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13563;

    // 0x141348605: mov r8, r11
    r8 = v16438;

    // 0x14134860e: add rax, rsi
    rax = t215;

    // 0x141348611: sub r8, rsi
    r8 = t216;

    // 0x141348614: mov rsi, qword ptr [rbp - 0x60]
    rsi = v15242;

    // 0x14134861c: add rax, rdx
    rax = v16666;

    // 0x14134861f: sub r8, rdx
    r8 = v16674;

    // 0x141348622: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15690;

    // 0x141348626: or rcx, qword ptr [rbp - 0x38]
    rcx = v15538;

    // 0x14134862e: imul r8, rcx
    r8 = v16696;

    // 0x141348632: add r8, rax
    r8 = t217;

    // 0x14134863c: mov rcx, rdi
    rcx = v16630;

    // 0x14134866e: or rax, rsi
    rax = v16682;

    // 0x141348675: mov r8, qword ptr [rbp - 0x50]
    r8 = v12288;

    // 0x141348679: add rcx, r8
    rcx = v16782;

    // 0x1413486af: mov rcx, r8
    rcx = v16828;

    // 0x1413486be: mov rdi, rsi
    rdi = v16932;

    // 0x1413486e1: mov r12, rdi
    r12 = v16934;

    // 0x14134870b: mov r9, r8
    r9 = v16828;

    // 0x141348736: mov rax, qword ptr [rbp - 0xd8]
    rax = v12353;

    // 0x1413487cd: mov rax, qword ptr [rbp - 0xd8]
    rax = v12353;

    // 0x141348865: btr r14, 0x3f
    r14 = v17318;

    // 0x14134886a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v16782;

    // 0x14134886e: mov rdi, qword ptr [rbp - 8]
    rdi = v16838;

    // 0x141348872: sub rsi, rdi
    rsi = v17565;

    // 0x141348883: add rsi, rax
    rsi = v17577;

    // 0x141348898: imul rsi, qword ptr [rbp - 0x10]
    rsi = v17608;

    // 0x14134889d: mov rax, rdi
    rax = v17567;

    // 0x1413488a0: add rax, rcx
    rax = v17618;

    // 0x1413488b0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12327;

    // 0x1413488ca: mov rsi, rcx
    rsi = v17672;

    // 0x1413488cd: mov r9, rcx
    r9 = v17672;

    // 0x1413488e8: mov r14, r9
    r14 = v17717;

    // 0x141348909: mov r9, qword ptr [rbp - 0x88]
    r9 = v12275;

    // 0x141348917: mov r12, r9
    r12 = v17824;

    // 0x141348939: mov r8, r12
    r8 = v17835;

    // 0x14134894c: mov rax, r14
    rax = v17767;

    // 0x141348993: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17903;

    // 0x1413489c1: or r13, rcx
    r13 = v18121;

    // 0x1413489cc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12275;

    // 0x1413489fa: mov r12, qword ptr [rbp - 0x80]
    r12 = v12327;

    // 0x141348a5a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v14285;

    // 0x141348a9b: or r13, r12
    r13 = v18425;

    // 0x141348a9e: mov r14, qword ptr [rbp - 0x88]
    r14 = v12275;

    // 0x141348aca: mov r15, qword ptr [rbp - 0xa8]
    r15 = v14352;

    // 0x141348ad1: mov r12, qword ptr [rbp - 0xf8]
    r12 = v14690;

    // 0x141348b1c: btr r13, 0x3f
    r13 = v18441;

    // 0x141348b21: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12301;

    // 0x141348b28: sub r13, rcx
    r13 = t218;

    // 0x141348b2b: add r13, rax
    r13 = v18635;

    // 0x141348b2e: imul r13, qword ptr [rbp - 0x10]
    r13 = v18643;

    // 0x141348b33: add r13, rcx
    r13 = t219;

    // 0x141348b36: mov r14, qword ptr [rbp - 0x80]
    r14 = v12327;

    // 0x141348b3a: add r14, qword ptr [rbp - 0x20]
    r14 = v16782;

    // 0x141348b43: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16438;

    // 0x141348b50: mov r8, rcx
    r8 = v18677;

    // 0x141348b5a: mov r9, rcx
    r9 = v18677;

    // 0x141348b8b: or rax, rdx
    rax = v18760;

    // 0x141348bfd: or rax, r15
    rax = v18957;

    // 0x141348c20: mov r12, qword ptr [rbp - 0x110]
    r12 = v11976;

    // 0x141348c27: mov r11, qword ptr [rbp - 0x90]
    r11 = v15827;

    // 0x141348c32: mov rdi, qword ptr [rbp - 0x98]
    rdi = v16728;

    // 0x141348c3e: mov rdi, qword ptr [rbp - 8]
    rdi = v17651;

    // 0x141348c5f: btr rax, 0x3f
    rax = v18964;

    // 0x141348c64: mov rdi, qword ptr [rbp - 0x20]
    rdi = v16782;

    // 0x141348c68: sub rdi, r14
    rdi = v19108;

    // 0x141348c6b: add rdi, rax
    rdi = v19110;

    // 0x141348c7f: add rdi, rax
    rdi = v19118;

    // 0x141348c82: mov r15, qword ptr [rbp - 0x10]
    r15 = v16706;

    // 0x141348c86: imul rdi, r15
    rdi = v19156;

    // 0x141348c8a: mov r13, qword ptr [rbp - 0x30]
    r13 = v17618;

    // 0x141348c8e: add r14, r13
    r14 = v19170;

    // 0x141348c9c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v12340;

    // 0x141348ca3: mov eax, edi
    rax = t220;

    // 0x141348ca5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12999;

    // 0x141348cac: sub rax, rdx
    rax = v19202;

    // 0x141348caf: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14806;

    // 0x141348cb7: add rdx, rcx
    rdx = v19216;

    // 0x141348cba: mov r9, qword ptr [rbp - 0x100]
    r9 = v14027;

    // 0x141348cc1: sub r9, rdx
    r9 = v19228;

    // 0x141348cc4: imul r9, qword ptr [rbp - 0x120]
    r9 = v19230;

    // 0x141348ccc: add rcx, r9
    rcx = v19238;

    // 0x141348ccf: sub rax, rcx
    rax = t221;

    // 0x141348cda: mov r8, qword ptr [rbp - 0x108]
    r8 = v13951;

    // 0x141348ce1: sub r8, rdx
    r8 = v19262;

    // 0x141348ce4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v12083;

    // 0x141348ceb: sub rsi, rdx
    rsi = v19272;

    // 0x141348cf8: mov r14, qword ptr [rbp - 0x48]
    r14 = v13563;

    // 0x141348cff: sub rcx, rdx
    rcx = v19286;

    // 0x141348d02: add rdx, r9
    rdx = v19238;

    // 0x141348d0e: add rdx, rax
    rdx = v19301;

    // 0x141348d11: sub r8, rax
    r8 = v19309;

    // 0x141348d14: sub rsi, rax
    rsi = v19317;

    // 0x141348d17: sub rcx, rax
    rcx = v19325;

    // 0x141348d1a: mov rax, r8
    rax = v19341;

    // 0x141348d1d: mov r10, qword ptr [rbp - 0x78]
    r10 = v15045;

    // 0x141348d21: imul rax, r10
    rax = v19365;

    // 0x141348d28: mov r8, rax
    r8 = v19369;

    // 0x141348d2b: mov rax, rsi
    rax = v19349;

    // 0x141348d34: mov rbx, qword ptr [rbp - 0x60]
    rbx = v15242;

    // 0x141348d3c: add rdx, rax
    rdx = v19373;

    // 0x141348d3f: sub rcx, rax
    rcx = v19393;

    // 0x141348d4f: imul rax, r15
    rax = v19425;

    // 0x141348d5e: mov rdx, r13
    rdx = v19170;

    // 0x141348d61: mov rax, qword ptr [rbp - 0x58]
    rax = v16438;

    // 0x141348d65: sub rdx, rax
    rdx = v19456;

    // 0x141348d68: imul rdx, r10
    rdx = v19460;

    // 0x141348d6c: mov rcx, rdi
    rcx = v19199;

    // 0x141348d6f: sub rcx, rax
    rcx = v19472;

    // 0x141348d72: add rax, rdx
    rax = v19468;

    // 0x141348d75: sub rcx, rdx
    rcx = t222;

    // 0x141348d78: mov r9, rcx
    r9 = v19490;

    // 0x141348d88: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v12314;

    // 0x141348d9f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v12353;

    // 0x141348da6: add rsi, rdx
    rsi = v19521;

    // 0x141348dae: mov r13, qword ptr [rbp - 0xa0]
    r13 = v18360;

    // 0x141348db5: add rdx, r13
    rdx = v19521;

    // 0x141348db8: sub rdx, rsi
    rdx = v19545;

    // 0x141348dbb: mov r8, rsi
    r8 = v19539;

    // 0x141348dbe: mov rsi, r15
    rsi = v19164;

    // 0x141348dc1: imul rdx, r15
    rdx = v19553;

    // 0x141348dc5: or rsi, rbx
    rsi = v19563;

    // 0x141348dc8: imul rsi, r9
    rsi = v19498;

    // 0x141348dcc: add rsi, rax
    rsi = t223;

    // 0x141348dd7: add r8, rcx
    r8 = v19511;

    // 0x141348e38: mov rsi, rbx
    rsi = v19401;

    // 0x141348e3b: or rsi, r10
    rsi = v19367;

    // 0x141348e48: imul rax, rsi
    rax = v19715;

    // 0x141348e59: imul rcx, qword ptr [rbp - 0x38]
    rcx = v19723;

    // 0x141348e68: imul rsi, rdx
    rsi = v19735;

    // 0x141348e7d: add rsi, rax
    rsi = v19769;

    // 0x141348e97: pop rbp
    rbp = v9208;

    // 0x1403f99be: mov rsp, r12
    rsp = v19026;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19041;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19054;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9178;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18655;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v19180;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19437;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9200;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9202;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9208;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9588;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19580;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19617;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v19835;

    // 0x14014ff7b: mov rax, rcx
    rax = v19829;

    // 0x14014ff88: mov r10, rsi
    r10 = v19963;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x96da5a91e172e7a4;

    // 0x14014ff8f: mov rbx, r10
    rbx = v19971;

    // 0x14014ff96: mov rcx, r10
    rcx = v19971;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v19885;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x6086cdde92885d81;

    // 0x14014ffad: shl rax, 0x30
    rax = t224;

    // 0x14014ffb1: or rax, r9
    rax = v20020;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0x9cd658b2ed516ed0;

    // 0x140150003: sub r9, rdx
    r9 = 0xd95c52ff1647b210;

    // 0x140150006: mov rdx, rax
    rdx = v20027;

    // 0x140150009: call r9
    rsp = 0x7fff001fef18;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t246;
    *(uint8_t*)0x7fff001feece = t247;
    *(uint8_t*)0x7fff001feecd = t248;
    *(uint8_t*)0x7fff001feecc = t249;
    *(uint8_t*)0x7fff001feecb = t250;
    *(uint8_t*)0x7fff001feeca = t251;
    *(uint8_t*)0x7fff001feec9 = t252;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t260;
    *(uint8_t*)0x7fff001fef2e = t261;
    *(uint8_t*)0x7fff001fef2d = t262;
    *(uint8_t*)0x7fff001fef2c = t263;
    *(uint8_t*)0x7fff001fef2b = t264;
    *(uint8_t*)0x7fff001fef2a = t265;
    *(uint8_t*)0x7fff001fef29 = t266;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t267;
    *(uint8_t*)0x7fff001fef3e = t268;
    *(uint8_t*)0x7fff001fef3d = t269;
    *(uint8_t*)0x7fff001fef3c = t270;
    *(uint8_t*)0x7fff001fef3b = t271;
    *(uint8_t*)0x7fff001fef3a = t272;
    *(uint8_t*)0x7fff001fef39 = t273;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404330c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140095181: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140095192: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14014289f: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401428ae: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1401428ba: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t309;
    *(uint8_t*)0x7fff001fee06 = t310;
    *(uint8_t*)0x7fff001fee05 = t311;
    *(uint8_t*)0x7fff001fee04 = t312;
    *(uint8_t*)0x7fff001fee03 = t313;
    *(uint8_t*)0x7fff001fee02 = t314;
    *(uint8_t*)0x7fff001fee01 = t315;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1401428c3: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t316;
    *(uint8_t*)0x7fff001fecee = t317;
    *(uint8_t*)0x7fff001feced = t318;
    *(uint8_t*)0x7fff001fecec = t319;
    *(uint8_t*)0x7fff001feceb = t320;
    *(uint8_t*)0x7fff001fecea = t321;
    *(uint8_t*)0x7fff001fece9 = t322;
    *(uint64_t*)0x7fff001fece8 = v2818;

    // 0x1401428cf: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x1401428fd: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb211c7cc2306fec9;

    // 0x140142911: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb211c7cc2306feca;

    // 0x140142940: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t323;
    *(uint8_t*)0x7fff001fedce = t324;
    *(uint8_t*)0x7fff001fedcd = t325;
    *(uint8_t*)0x7fff001fedcc = t326;
    *(uint8_t*)0x7fff001fedcb = t327;
    *(uint8_t*)0x7fff001fedca = t328;
    *(uint8_t*)0x7fff001fedc9 = t329;
    *(uint64_t*)0x7fff001fedc8 = v2922;

    // 0x140142956: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v2955;

    // 0x14014296d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v2970;

    // 0x14014297c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t330;
    *(uint8_t*)0x7fff001fece6 = t331;
    *(uint8_t*)0x7fff001fece5 = t332;
    *(uint8_t*)0x7fff001fece4 = t333;
    *(uint8_t*)0x7fff001fece3 = t334;
    *(uint8_t*)0x7fff001fece2 = t335;
    *(uint8_t*)0x7fff001fece1 = t336;
    *(uint64_t*)0x7fff001fece0 = v2983;

    // 0x14014298b: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v2996;

    // 0x14014299a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
    *(uint64_t*)0x7fff001fed70 = v3009;

    // 0x1401429a9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t344;
    *(uint8_t*)0x7fff001fedd6 = t345;
    *(uint8_t*)0x7fff001fedd5 = t346;
    *(uint8_t*)0x7fff001fedd4 = t347;
    *(uint8_t*)0x7fff001fedd3 = t348;
    *(uint8_t*)0x7fff001fedd2 = t349;
    *(uint8_t*)0x7fff001fedd1 = t350;
    *(uint64_t*)0x7fff001fedd0 = v3022;

    // 0x1401429b5: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3035;

    // 0x1401429c4: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3048;

    // 0x1401429d3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t351;
    *(uint8_t*)0x7fff001fecbe = t352;
    *(uint8_t*)0x7fff001fecbd = t353;
    *(uint8_t*)0x7fff001fecbc = t354;
    *(uint8_t*)0x7fff001fecbb = t355;
    *(uint8_t*)0x7fff001fecba = t356;
    *(uint8_t*)0x7fff001fecb9 = t357;
    *(uint64_t*)0x7fff001fecb8 = v3061;

    // 0x1401429e8: mov qword ptr [rbp - 0x168], r13
    *(uint64_t*)0x7fff001fecc8 = v3076;

    // 0x140142a0d: cmp rcx, rax
    *(bytes<0>*)<sym> = v3102;

    // 0x140142a1b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3139;

    // 0x140142a42: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2888;

    // 0x140142a53: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3217;

    // 0x140142a61: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3246;

    // 0x140142a6f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x140142a73: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7e86d8c9e1c0670f;

    // 0x140142a86: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7e86d8c9e1c06710;

    // 0x140142a8c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3303;

    // 0x140142aa7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t358;
    *(uint8_t*)0x7fff001fee0e = t359;
    *(uint8_t*)0x7fff001fee0d = t360;
    *(uint8_t*)0x7fff001fee0c = t361;
    *(uint8_t*)0x7fff001fee0b = t362;
    *(uint8_t*)0x7fff001fee0a = t363;
    *(uint8_t*)0x7fff001fee09 = t364;
    *(uint64_t*)0x7fff001fee08 = v3327;

    // 0x140142aae: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t365;
    *(uint8_t*)0x7fff001fede6 = t366;
    *(uint8_t*)0x7fff001fede5 = t367;
    *(uint8_t*)0x7fff001fede4 = t368;
    *(uint8_t*)0x7fff001fede3 = t369;
    *(uint8_t*)0x7fff001fede2 = t370;
    *(uint8_t*)0x7fff001fede1 = t371;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x140142b3e: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3383;

    // 0x140142b6a: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3468;

    // 0x140142b89: mov dword ptr [rbp - 0xd0], edi
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x140142bca: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140142bd1: mov dword ptr [rbp - 0xcc], esi
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x140142c1a: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2968;

    // 0x140142c21: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3776;

    // 0x140142c4f: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3742;

    // 0x140142d05: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t372;
    *(uint8_t*)0x7fff001fedde = t373;
    *(uint8_t*)0x7fff001feddd = t374;
    *(uint8_t*)0x7fff001feddc = t375;
    *(uint8_t*)0x7fff001feddb = t376;
    *(uint8_t*)0x7fff001fedda = t377;
    *(uint8_t*)0x7fff001fedd9 = t378;
    *(uint64_t*)0x7fff001fedd8 = v3925;

    // 0x140142d38: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t379;
    *(uint8_t*)0x7fff001fed96 = t380;
    *(uint8_t*)0x7fff001fed95 = t381;
    *(uint8_t*)0x7fff001fed94 = t382;
    *(uint8_t*)0x7fff001fed93 = t383;
    *(uint8_t*)0x7fff001fed92 = t384;
    *(uint8_t*)0x7fff001fed91 = t385;
    *(uint64_t*)0x7fff001fed90 = v4016;

    // 0x140142d68: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x140142dea: cmp rax, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x140142df9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4301;

    // 0x140142e0f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4318;

    // 0x140142e2a: movdqu xmmword ptr [r9 + r11], xmm1
    *(uint128_t*)0x7fff001feca0 = 0xe70000000000000000;

    // 0x140142e38: and eax, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x140142ecc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4525;

    // 0x140142f23: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001feca7 = t388;
    *(uint8_t*)0x7fff001feca6 = t389;
    *(uint8_t*)0x7fff001feca5 = t390;
    *(uint8_t*)0x7fff001feca4 = t391;
    *(uint8_t*)0x7fff001feca3 = t392;
    *(uint8_t*)0x7fff001feca2 = t393;
    *(uint8_t*)0x7fff001feca1 = t394;
    *(uint64_t*)0x7fff001feca0 = v4626;

    // 0x140142f54: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t395;
    *(uint8_t*)0x7fff001fed9e = t396;
    *(uint8_t*)0x7fff001fed9d = t397;
    *(uint8_t*)0x7fff001fed9c = t398;
    *(uint8_t*)0x7fff001fed9b = t399;
    *(uint8_t*)0x7fff001fed9a = t400;
    *(uint8_t*)0x7fff001fed99 = t401;
    *(uint64_t*)0x7fff001fed98 = v4682;

    // 0x140142f62: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t402;
    *(uint8_t*)0x7fff001feda6 = t403;
    *(uint8_t*)0x7fff001feda5 = t404;
    *(uint8_t*)0x7fff001feda4 = t405;
    *(uint8_t*)0x7fff001feda3 = t406;
    *(uint8_t*)0x7fff001feda2 = t407;
    *(uint8_t*)0x7fff001feda1 = t408;
    *(uint64_t*)0x7fff001feda0 = v4709;

    // 0x140142f86: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4743;

    // 0x140142fa7: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4781;

    // 0x140142ff4: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t409;
    *(uint8_t*)0x7fff001fedfe = t410;
    *(uint8_t*)0x7fff001fedfd = t411;
    *(uint8_t*)0x7fff001fedfc = t412;
    *(uint8_t*)0x7fff001fedfb = t413;
    *(uint8_t*)0x7fff001fedfa = t414;
    *(uint8_t*)0x7fff001fedf9 = t415;
    *(uint64_t*)0x7fff001fedf8 = v4680;

    // 0x14014304e: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4980;

    // 0x1401430f4: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v5165;

    // 0x140143160: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v5299;

    // 0x140143189: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5350;

    // 0x1401431d4: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5439;

    // 0x14014321e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6c1e79801aac2546;

    // 0x140143224: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5543;

    // 0x140143235: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5560;

    // 0x140143301: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5790;

    // 0x14014334b: cmp r11, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x140143361: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5897;

    // 0x140143394: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t417;
    *(uint8_t*)0x7fff001fed16 = t418;
    *(uint8_t*)0x7fff001fed15 = t419;
    *(uint8_t*)0x7fff001fed14 = t420;
    *(uint8_t*)0x7fff001fed13 = t421;
    *(uint8_t*)0x7fff001fed12 = t422;
    *(uint8_t*)0x7fff001fed11 = t423;
    *(uint64_t*)0x7fff001fed10 = v5968;

    // 0x1401433b8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6016;

    // 0x140143484: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6251;

    // 0x140143499: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6c48255e8d592647;

    // 0x1401434de: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001feca0 = v6331;

    // 0x1401434f6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcd35c23553b4bb84;

    // 0x14014353d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xac1ab28608991875;

    // 0x1401435c5: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v6599;

    // 0x1401435ec: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6653;

    // 0x140143620: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6729;

    // 0x140143627: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v6753;

    // 0x140143649: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffc1;

    // 0x140143650: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6807;

    // 0x140143706: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7059;

    // 0x140143732: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7100;

    // 0x14014376d: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7191;

    // 0x14014383b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
    *(uint64_t*)0x7fff001fee20 = v7413;

    // 0x140143863: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v7476;

    // 0x1401438cf: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v7189;

    // 0x140143990: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t431;
    *(uint8_t*)0x7fff001fedd6 = t432;
    *(uint8_t*)0x7fff001fedd5 = t433;
    *(uint8_t*)0x7fff001fedd4 = t434;
    *(uint8_t*)0x7fff001fedd3 = t435;
    *(uint8_t*)0x7fff001fedd2 = t436;
    *(uint8_t*)0x7fff001fedd1 = t437;
    *(uint64_t*)0x7fff001fedd0 = v7814;

    // 0x140143a0d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t438;
    *(uint8_t*)0x7fff001fee16 = t439;
    *(uint8_t*)0x7fff001fee15 = t440;
    *(uint8_t*)0x7fff001fee14 = t441;
    *(uint8_t*)0x7fff001fee13 = t442;
    *(uint8_t*)0x7fff001fee12 = t443;
    *(uint8_t*)0x7fff001fee11 = t444;
    *(uint64_t*)0x7fff001fee10 = v7921;

    // 0x140143aa7: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v8131;

    // 0x140143ac5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8169;

    // 0x140143ad6: mov ebx, edi
    *(bytes<0>*)<sym> = t445;

    // 0x140143ad8: and ebx, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x140143adb: mov eax, edi
    *(bytes<0>*)<sym> = t445;

    // 0x140143add: and eax, 0x9e38bb
    *(bytes<0>*)<sym> = t447;

    // 0x140143ae2: add eax, eax
    *(bytes<0>*)<sym> = t448;

    // 0x140143ae4: lea r11d, [rdi + 0x89e38bb]
    *(bytes<0>*)<sym> = t449;

    // 0x140143aeb: and r11d, r9d
    *(bytes<0>*)<sym> = t450;

    // 0x140143aee: neg eax
    *(bytes<0>*)<sym> = t451;

    // 0x140143af0: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t452;

    // 0x140143af4: add r8d, 0x89e38bb
    *(bytes<0>*)<sym> = t453;

    // 0x140143afb: and r8d, r9d
    *(bytes<0>*)<sym> = t454;

    // 0x140143b05: mov r14d, edx
    *(bytes<0>*)<sym> = t455;

    // 0x140143b08: and r14d, r9d
    *(bytes<0>*)<sym> = t456;

    // 0x140143b12: and r10d, 0xbf4b1a5
    *(bytes<0>*)<sym> = t457;

    // 0x140143b1b: cmp r8d, r11d
    *(bytes<0>*)<sym> = t458;

    // 0x140143b21: cmp r11d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x140143b24: adc edx, 0xdfa58d2
    *(bytes<0>*)<sym> = t460;

    // 0x140143b42: mov qword ptr [r11 + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x21;
    *(uint64_t*)0x7fff001ff008 = v8334;

    // 0x140143b49: sub r11d, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x140143b4c: sub r11d, eax
    *(bytes<0>*)<sym> = t462;

    // 0x140143b59: and ebx, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x140143b5c: and edx, r9d
    *(bytes<0>*)<sym> = t464;

    // 0x140143b7a: cmp ebx, edx
    *(bytes<0>*)<sym> = t465;

    // 0x140143b7f: add r10d, eax
    *(bytes<0>*)<sym> = t466;

    // 0x140143b82: neg r10d
    *(bytes<0>*)<sym> = t467;

    // 0x140143b85: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t468;

    // 0x140143b9b: cmp edx, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x140143bbe: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fee40 = v8514;

    // 0x140143bc8: mov qword ptr [rbx + 8], r10
    *(uint64_t*)0x7fff001fee48 = v8529;

    // 0x140143bd0: mov qword ptr [rbx + 0x30], r10
    *(uint64_t*)0x7fff001fee70 = v8542;

    // 0x140143bd8: mov qword ptr [rbx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
    *(uint64_t*)0x7fff001feec8 = v8555;

    // 0x140143be3: mov qword ptr [rbx + 0xe8], r10
    *(uint64_t*)0x7fff001fef28 = v8568;

    // 0x140143bea: mov qword ptr [rbx + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7650;

    // 0x140143bf5: mov qword ptr [rbx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t477;
    *(uint8_t*)0x7fff001fef96 = t478;
    *(uint8_t*)0x7fff001fef95 = t479;
    *(uint8_t*)0x7fff001fef94 = t480;
    *(uint8_t*)0x7fff001fef93 = t481;
    *(uint8_t*)0x7fff001fef92 = t482;
    *(uint8_t*)0x7fff001fef91 = t483;
    *(uint64_t*)0x7fff001fef90 = v8592;

    // 0x140143c00: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t484;
    *(uint8_t*)0x7fff001fef9e = t485;
    *(uint8_t*)0x7fff001fef9d = t486;
    *(uint8_t*)0x7fff001fef9c = t487;
    *(uint8_t*)0x7fff001fef9b = t488;
    *(uint8_t*)0x7fff001fef9a = t489;
    *(uint8_t*)0x7fff001fef99 = t490;
    *(uint64_t*)0x7fff001fef98 = v8605;

    // 0x140143c0e: mov qword ptr [rbx + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v8618;

    // 0x140143c15: mov qword ptr [rbx + 0x160], rcx
    *(uint64_t*)0x7fff001fefa0 = v8123;

    // 0x140143c2e: movzx eax, al
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x140143c69: mov qword ptr [rbx + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8744;

    // 0x140143d0b: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8917;

    // 0x14045676f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x140456773;

    // 0x14045912c: call 0x14038d063
    *(uint64_t*)0x7fff001fee30 = 0x140459131;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee40 = v9166;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee68 = v9172;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee80 = v9176;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t493;
    *(uint8_t*)0x7fff001fee8e = t494;
    *(uint8_t*)0x7fff001fee8d = t495;
    *(uint8_t*)0x7fff001fee8c = t496;
    *(uint8_t*)0x7fff001fee8b = t497;
    *(uint8_t*)0x7fff001fee8a = t498;
    *(uint8_t*)0x7fff001fee89 = t499;
    *(uint64_t*)0x7fff001fee88 = v9178;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t500;
    *(uint8_t*)0x7fff001feec6 = t501;
    *(uint8_t*)0x7fff001feec5 = t502;
    *(uint8_t*)0x7fff001feec4 = t503;
    *(uint8_t*)0x7fff001feec3 = t504;
    *(uint8_t*)0x7fff001feec2 = t505;
    *(uint8_t*)0x7fff001feec1 = t506;
    *(uint64_t*)0x7fff001feec0 = v9186;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v9198;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feec8 = v9452;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v9466;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v9500;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v9513;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t507;
    *(uint8_t*)0x7fff001fee1e = t508;
    *(uint8_t*)0x7fff001fee1d = t509;
    *(uint8_t*)0x7fff001fee1c = t510;
    *(uint8_t*)0x7fff001fee1b = t511;
    *(uint8_t*)0x7fff001fee1a = t512;
    *(uint8_t*)0x7fff001fee19 = t513;
    *(uint64_t*)0x7fff001fee18 = v9216;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001feef8 = v9575;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef20 = v9196;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v9591;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t514;
    *(uint8_t*)0x7fff001fef36 = t515;
    *(uint8_t*)0x7fff001fef35 = t516;
    *(uint8_t*)0x7fff001fef34 = t517;
    *(uint8_t*)0x7fff001fef33 = t518;
    *(uint8_t*)0x7fff001fef32 = t519;
    *(uint8_t*)0x7fff001fef31 = t520;
    *(uint64_t*)0x7fff001fef30 = v9200;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef3f = t521;
    *(uint8_t*)0x7fff001fef3e = t522;
    *(uint8_t*)0x7fff001fef3d = t523;
    *(uint8_t*)0x7fff001fef3c = t524;
    *(uint8_t*)0x7fff001fef3b = t525;
    *(uint8_t*)0x7fff001fef3a = t526;
    *(uint8_t*)0x7fff001fef39 = t527;
    *(uint64_t*)0x7fff001fef38 = v9202;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef40 = v9204;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t528;
    *(uint8_t*)0x7fff001fef5e = t529;
    *(uint8_t*)0x7fff001fef5d = t530;
    *(uint8_t*)0x7fff001fef5c = t531;
    *(uint8_t*)0x7fff001fef5b = t532;
    *(uint8_t*)0x7fff001fef5a = t533;
    *(uint8_t*)0x7fff001fef59 = t534;
    *(uint64_t*)0x7fff001fef58 = v9208;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef60 = v9210;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t535;
    *(uint8_t*)0x7fff001fef8e = t536;
    *(uint8_t*)0x7fff001fef8d = t537;
    *(uint8_t*)0x7fff001fef8c = t538;
    *(uint8_t*)0x7fff001fef8b = t539;
    *(uint8_t*)0x7fff001fef8a = t540;
    *(uint8_t*)0x7fff001fef89 = t541;
    *(uint64_t*)0x7fff001fef88 = v9588;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t542;
    *(uint8_t*)0x7fff001fef96 = t543;
    *(uint8_t*)0x7fff001fef95 = t544;
    *(uint8_t*)0x7fff001fef94 = t545;
    *(uint8_t*)0x7fff001fef93 = t546;
    *(uint8_t*)0x7fff001fef92 = t547;
    *(uint8_t*)0x7fff001fef91 = t548;
    *(uint64_t*)0x7fff001fef90 = v9218;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9222;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x14045913b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v9862;

    // 0x1421d6203: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v9895;

    // 0x1421d6211: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd0 = v9914;

    // 0x1421d6226: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefd8 = v9929;

    // 0x1414fd607: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x349ca9f93a077429;

    // 0x1414fd620: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x27d1c0ff54439d44;

    // 0x1414fd72d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5ecacc6ce6bc6cab;

    // 0x1414fd7c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v10784;

    // 0x1414fd7c6: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feec7 = t549;
    *(uint8_t*)0x7fff001feec6 = t550;
    *(uint8_t*)0x7fff001feec5 = t551;
    *(uint8_t*)0x7fff001feec4 = t552;
    *(uint8_t*)0x7fff001feec3 = t553;
    *(uint8_t*)0x7fff001feec2 = t554;
    *(uint8_t*)0x7fff001feec1 = t555;
    *(uint64_t*)0x7fff001feec0 = v10813;

    // 0x1414fd7e8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v10856;

    // 0x1414fd807: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0x74;
    *(uint64_t*)0x7fff001fefd8 = v10897;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v10949;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0xfcfcb9069a06c283;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t556;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v9369;
    *(uint8_t*)0x7fff001fee0e = v9370;
    *(uint8_t*)0x7fff001fee0d = v9371;
    *(uint8_t*)0x7fff001fee0c = v9372;
    *(uint8_t*)0x7fff001fee0b = v9373;
    *(uint8_t*)0x7fff001fee0a = v9374;
    *(uint8_t*)0x7fff001fee09 = v9375;
    *(uint8_t*)0x7fff001fee07 = v9350;
    *(uint8_t*)0x7fff001fee06 = v9351;
    *(uint8_t*)0x7fff001fee05 = v9352;
    *(uint8_t*)0x7fff001fee04 = v9353;
    *(uint8_t*)0x7fff001fee03 = v9354;
    *(uint8_t*)0x7fff001fee02 = v9355;
    *(uint8_t*)0x7fff001fee01 = v9356;
    *(uint128_t*)0x7fff001fee00 = v11172;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t557;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v10835;
    *(uint8_t*)0x7fff001fee3e = v10836;
    *(uint8_t*)0x7fff001fee3d = v10837;
    *(uint8_t*)0x7fff001fee3c = v10838;
    *(uint8_t*)0x7fff001fee3b = v10839;
    *(uint8_t*)0x7fff001fee3a = v10840;
    *(uint8_t*)0x7fff001fee39 = v10841;
    *(uint8_t*)0x7fff001fee37 = v9399;
    *(uint8_t*)0x7fff001fee36 = v9400;
    *(uint8_t*)0x7fff001fee35 = v9401;
    *(uint8_t*)0x7fff001fee34 = v9402;
    *(uint8_t*)0x7fff001fee33 = v9403;
    *(uint8_t*)0x7fff001fee32 = v9404;
    *(uint8_t*)0x7fff001fee31 = v9405;
    *(uint128_t*)0x7fff001fee30 = v11287;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x6;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xef;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x3d;
    *(uint128_t*)0x7fff001fee70 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t558;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v9657;
    *(uint8_t*)0x7fff001feeae = v9658;
    *(uint8_t*)0x7fff001feead = v9659;
    *(uint8_t*)0x7fff001feeac = v9660;
    *(uint8_t*)0x7fff001feeab = v9661;
    *(uint8_t*)0x7fff001feeaa = v9662;
    *(uint8_t*)0x7fff001feea9 = v9663;
    *(uint8_t*)0x7fff001feea7 = v9646;
    *(uint8_t*)0x7fff001feea6 = v9647;
    *(uint8_t*)0x7fff001feea5 = v9648;
    *(uint8_t*)0x7fff001feea4 = v9649;
    *(uint8_t*)0x7fff001feea3 = v9650;
    *(uint8_t*)0x7fff001feea2 = v9651;
    *(uint8_t*)0x7fff001feea1 = v9652;
    *(uint128_t*)0x7fff001feea0 = v11554;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t559;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9679;
    *(uint8_t*)0x7fff001feebe = v9680;
    *(uint8_t*)0x7fff001feebd = v9681;
    *(uint8_t*)0x7fff001feebc = v9682;
    *(uint8_t*)0x7fff001feebb = v9683;
    *(uint8_t*)0x7fff001feeba = v9684;
    *(uint8_t*)0x7fff001feeb9 = v9685;
    *(uint8_t*)0x7fff001feeb7 = v9668;
    *(uint8_t*)0x7fff001feeb6 = v9669;
    *(uint8_t*)0x7fff001feeb5 = v9670;
    *(uint8_t*)0x7fff001feeb4 = v9671;
    *(uint8_t*)0x7fff001feeb3 = v9672;
    *(uint8_t*)0x7fff001feeb2 = v9673;
    *(uint8_t*)0x7fff001feeb1 = v9674;
    *(uint128_t*)0x7fff001feeb0 = v11593;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t560;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v9720;
    *(uint8_t*)0x7fff001feede = v9721;
    *(uint8_t*)0x7fff001feedd = v9722;
    *(uint8_t*)0x7fff001feedc = v9723;
    *(uint8_t*)0x7fff001feedb = v9724;
    *(uint8_t*)0x7fff001feeda = v9725;
    *(uint8_t*)0x7fff001feed9 = v9726;
    *(uint8_t*)0x7fff001feed7 = v9709;
    *(uint8_t*)0x7fff001feed6 = v9710;
    *(uint8_t*)0x7fff001feed5 = v9711;
    *(uint8_t*)0x7fff001feed4 = v9712;
    *(uint8_t*)0x7fff001feed3 = v9713;
    *(uint8_t*)0x7fff001feed2 = v9714;
    *(uint8_t*)0x7fff001feed1 = v9715;
    *(uint128_t*)0x7fff001feed0 = v11670;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t561;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v9780;
    *(uint8_t*)0x7fff001fef0e = v9781;
    *(uint8_t*)0x7fff001fef0d = v9782;
    *(uint8_t*)0x7fff001fef0c = v9783;
    *(uint8_t*)0x7fff001fef0b = v9784;
    *(uint8_t*)0x7fff001fef0a = v9785;
    *(uint8_t*)0x7fff001fef09 = v9786;
    *(uint8_t*)0x7fff001fef07 = v9769;
    *(uint8_t*)0x7fff001fef06 = v9770;
    *(uint8_t*)0x7fff001fef05 = v9771;
    *(uint8_t*)0x7fff001fef04 = v9772;
    *(uint8_t*)0x7fff001fef03 = v9773;
    *(uint8_t*)0x7fff001fef02 = v9774;
    *(uint8_t*)0x7fff001fef01 = v9775;
    *(uint128_t*)0x7fff001fef00 = v11785;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0xffffffffffffff780000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108ae1c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fedb0 = v11999;

    // 0x14108ae2d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fef48 = v12020;

    // 0x1413477c5: push rbp
    *(uint8_t*)0x7fff001feda7 = t528;
    *(uint8_t*)0x7fff001feda6 = t529;
    *(uint8_t*)0x7fff001feda5 = t530;
    *(uint8_t*)0x7fff001feda4 = t531;
    *(uint8_t*)0x7fff001feda3 = t532;
    *(uint8_t*)0x7fff001feda2 = t533;
    *(uint8_t*)0x7fff001feda1 = t534;
    *(uint64_t*)0x7fff001feda0 = v9208;

    // 0x1413477e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12083;

    // 0x141347821: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12107;

    // 0x141347832: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x4b325df38131f9cd;

    // 0x141347846: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x4b325df38131f9ce;

    // 0x14134785a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fed60 = v12188;

    // 0x141347864: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fecf8 = v12081;

    // 0x141347872: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fecf0 = v12250;

    // 0x141347885: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12275;

    // 0x141347891: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12288;

    // 0x14134789d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fecdf = t562;
    *(uint8_t*)0x7fff001fecde = t563;
    *(uint8_t*)0x7fff001fecdd = t564;
    *(uint8_t*)0x7fff001fecdc = t565;
    *(uint8_t*)0x7fff001fecdb = t566;
    *(uint8_t*)0x7fff001fecda = t567;
    *(uint8_t*)0x7fff001fecd9 = t568;
    *(uint64_t*)0x7fff001fecd8 = v12301;

    // 0x1413478ac: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v12314;

    // 0x1413478bb: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12327;

    // 0x1413478c7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fecbf = t569;
    *(uint8_t*)0x7fff001fecbe = t570;
    *(uint8_t*)0x7fff001fecbd = t571;
    *(uint8_t*)0x7fff001fecbc = t572;
    *(uint8_t*)0x7fff001fecbb = t573;
    *(uint8_t*)0x7fff001fecba = t574;
    *(uint8_t*)0x7fff001fecb9 = t575;
    *(uint64_t*)0x7fff001fecb8 = v12340;

    // 0x1413478d6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12353;

    // 0x1413478ea: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fed90 = v12368;

    // 0x141347931: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fed48 = v12452;

    // 0x1413479c6: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1413479f8: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fed30 = v12526;

    // 0x141347a0e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fed88 = v12725;

    // 0x141347a55: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x141347a6a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v12837;

    // 0x141347a78: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fed28 = v12850;

    // 0x141347a9e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xed;
    *(uint64_t*)0x7fff001fec90 = v11976;

    // 0x141347ae6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a929e314bdb9646;

    // 0x141347afa: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12999;

    // 0x141347b66: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001feff7 = t576;
    *(uint8_t*)0x7fff001feff6 = t577;
    *(uint8_t*)0x7fff001feff5 = t578;
    *(uint8_t*)0x7fff001feff4 = t579;
    *(uint8_t*)0x7fff001feff3 = t580;
    *(uint8_t*)0x7fff001feff2 = t581;
    *(uint8_t*)0x7fff001feff1 = t582;
    *(uint64_t*)0x7fff001feff0 = v13106;

    // 0x141347b8b: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fed68 = v12184;

    // 0x141347bf4: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fefef = t583;
    *(uint8_t*)0x7fff001fefee = t584;
    *(uint8_t*)0x7fff001fefed = t585;
    *(uint8_t*)0x7fff001fefec = t586;
    *(uint8_t*)0x7fff001fefeb = t587;
    *(uint8_t*)0x7fff001fefea = t588;
    *(uint8_t*)0x7fff001fefe9 = t589;
    *(uint64_t*)0x7fff001fefe8 = v13273;

    // 0x141347c05: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fed40 = v12962;

    // 0x141347c89: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0xe;
    *(uint8_t*)0x7fff001fefe2 = 0xac;
    *(uint8_t*)0x7fff001fefe1 = 0x37;
    *(uint64_t*)0x7fff001fefe0 = v13441;

    // 0x141347cb6: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fed98 = v12995;

    // 0x141347d5c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fed5f = 0xed;
    *(uint8_t*)0x7fff001fed5e = 0xe3;
    *(uint8_t*)0x7fff001fed5d = 0x48;
    *(uint8_t*)0x7fff001fed5c = 0xa2;
    *(uint8_t*)0x7fff001fed5b = 0xd6;
    *(uint8_t*)0x7fff001fed5a = 0x76;
    *(uint8_t*)0x7fff001fed59 = 0x90;
    *(uint64_t*)0x7fff001fed58 = v13563;

    // 0x141347da7: mov dword ptr [rdx + r8], ecx
    *(uint8_t*)0x7fff001fecb3 = 0xb1;
    *(uint8_t*)0x7fff001fecb2 = 0x74;
    *(uint8_t*)0x7fff001fecb1 = 0x1c;
    *(uint8_t*)0x7fff001fecb0 = 0x22;
    *(uint32_t*)0x7fff001fecb0 = 0xb1741c22;

    // 0x141347df7: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141347e00: cmp rdx, r10
    *(bytes<0>*)<sym> = v13860;

    // 0x141347e15: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fec9f = 0x70;
    *(uint8_t*)0x7fff001fec9e = 0x17;
    *(uint8_t*)0x7fff001fec9d = 0xc0;
    *(uint8_t*)0x7fff001fec9c = 0xab;
    *(uint8_t*)0x7fff001fec9b = 0xa;
    *(uint8_t*)0x7fff001fec9a = 0xd7;
    *(uint8_t*)0x7fff001fec99 = 0x59;
    *(uint64_t*)0x7fff001fec98 = v13951;

    // 0x141347e53: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001feca7 = 0xd2;
    *(uint8_t*)0x7fff001feca6 = 0x8f;
    *(uint8_t*)0x7fff001feca5 = 0x4e;
    *(uint8_t*)0x7fff001feca4 = 0xe1;
    *(uint8_t*)0x7fff001feca3 = 0xe0;
    *(uint8_t*)0x7fff001feca2 = 0x8;
    *(uint8_t*)0x7fff001feca1 = 0xd7;
    *(uint64_t*)0x7fff001feca0 = v14027;

    // 0x141347ec4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v14168;

    // 0x141347f1f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed00 = v14285;

    // 0x141347f68: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x14;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v14352;

    // 0x141348087: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x2;
    *(uint64_t*)0x7fff001feca8 = v14690;

    // 0x1413480c6: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v14060;

    // 0x1413480de: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbe95919c9a129761;

    // 0x1413480eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14806;

    // 0x1413481c3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15045;

    // 0x1413481ce: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001fed10 = v14850;

    // 0x1413481e2: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fed7f = 0xfe;
    *(uint8_t*)0x7fff001fed7e = 0x9;
    *(uint8_t*)0x7fff001fed7d = 0x10;
    *(uint8_t*)0x7fff001fed7c = 0x8f;
    *(uint64_t*)0x7fff001fed78 = v15063;

    // 0x141348234: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x728051a87988b76f;

    // 0x141348268: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15242;

    // 0x14134835e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15538;

    // 0x1413483ab: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9142888b0471e65e;

    // 0x1413483dd: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15690;

    // 0x141348416: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fecf7 = 0x3;
    *(uint8_t*)0x7fff001fecf6 = 0x12;
    *(uint8_t*)0x7fff001fecf5 = 0x46;
    *(uint8_t*)0x7fff001fecf4 = 0x50;
    *(uint8_t*)0x7fff001fecf3 = 0x8c;
    *(uint8_t*)0x7fff001fecf2 = 0xea;
    *(uint8_t*)0x7fff001fecf1 = 0x47;
    *(uint64_t*)0x7fff001fecf0 = v15778;

    // 0x141348437: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fed17 = 0x36;
    *(uint8_t*)0x7fff001fed16 = 0xae;
    *(uint8_t*)0x7fff001fed15 = 0x5d;
    *(uint8_t*)0x7fff001fed14 = 0x34;
    *(uint8_t*)0x7fff001fed13 = 0xa7;
    *(uint8_t*)0x7fff001fed12 = 0x76;
    *(uint8_t*)0x7fff001fed11 = 0x5c;
    *(uint64_t*)0x7fff001fed10 = v15827;

    // 0x14134849d: cmp edx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484a6: cmp r11d, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484b0: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484ba: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484c3: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x1413484c9: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1413484d2: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fed90 = v16115;

    // 0x141348506: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x141348520: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348530: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134853b: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348544: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134855b: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134856c: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348584: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16438;

    // 0x14134858a: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134862a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16706;

    // 0x141348635: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed0f = t590;
    *(uint8_t*)0x7fff001fed0e = t591;
    *(uint8_t*)0x7fff001fed0d = t592;
    *(uint8_t*)0x7fff001fed0c = t593;
    *(uint8_t*)0x7fff001fed0b = t594;
    *(uint8_t*)0x7fff001fed0a = t595;
    *(uint8_t*)0x7fff001fed09 = t596;
    *(uint64_t*)0x7fff001fed08 = v16728;

    // 0x141348653: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fed88 = v16762;

    // 0x141348664: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc6;
    *(uint8_t*)0x7fff001fed86 = 0x2e;
    *(uint8_t*)0x7fff001fed85 = 0x71;
    *(uint8_t*)0x7fff001fed84 = 0xe4;
    *(uint8_t*)0x7fff001fed83 = 0xb0;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0x63;
    *(uint64_t*)0x7fff001fed80 = v16782;

    // 0x141348671: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16810;

    // 0x141348680: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fed98 = v16838;

    // 0x1413486b8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413486d5: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413486e4: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fed70 = v16934;

    // 0x141348715: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348727: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348730: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x141348758: mov dword ptr [rbp - 0xdc], r12d
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x14134876f: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348782: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413487fb: cmp dword ptr [rbp - 0xdc], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348818: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134882c: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134883c: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348848: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348859: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348894: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fed77 = 0x39;
    *(uint8_t*)0x7fff001fed76 = 0xd1;
    *(uint8_t*)0x7fff001fed75 = 0x8e;
    *(uint8_t*)0x7fff001fed74 = 0x1b;
    *(uint8_t*)0x7fff001fed73 = 0x4f;
    *(uint8_t*)0x7fff001fed72 = 0x34;
    *(uint8_t*)0x7fff001fed71 = 0x9c;
    *(uint64_t*)0x7fff001fed70 = v17618;

    // 0x1413488a6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fed9f = 0x7f;
    *(uint8_t*)0x7fff001fed9e = 0x32;
    *(uint8_t*)0x7fff001fed9d = 0x96;
    *(uint8_t*)0x7fff001fed9c = 0xb9;
    *(uint8_t*)0x7fff001fed9b = 0x35;
    *(uint8_t*)0x7fff001fed9a = 0xdb;
    *(uint8_t*)0x7fff001fed99 = 0x86;
    *(uint64_t*)0x7fff001fed98 = v17651;

    // 0x1413488f6: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348942: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348948: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17903;

    // 0x141348974: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348979: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413489a7: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413489ae: mov dword ptr [rbp - 0x50], r14d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1413489da: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413489e4: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x1413489ed: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348a18: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348a1f: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348a4d: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348a65: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18360;

    // 0x141348a71: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348abc: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348ad8: mov qword ptr [r12 + r11], r15
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x14;
    *(uint8_t*)0x7fff001fef79 = 0xff;
    *(uint64_t*)0x7fff001fef78 = v18506;

    // 0x141348ae6: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348afa: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348b05: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348b61: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348b6e: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141348b9d: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348bb8: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348bc1: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141348c00: cmp r9d, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348c0e: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348c1d: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x141348c2e: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fedb7 = 0x36;
    *(uint8_t*)0x7fff001fedb6 = 0xae;
    *(uint8_t*)0x7fff001fedb5 = 0x5d;
    *(uint8_t*)0x7fff001fedb4 = 0x34;
    *(uint8_t*)0x7fff001fedb3 = 0xa7;
    *(uint8_t*)0x7fff001fedb2 = 0x76;
    *(uint8_t*)0x7fff001fedb1 = 0x5c;
    *(uint64_t*)0x7fff001fedb0 = v19028;

    // 0x141348c39: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fedbf = t597;
    *(uint8_t*)0x7fff001fedbe = t598;
    *(uint8_t*)0x7fff001fedbd = t599;
    *(uint8_t*)0x7fff001fedbc = t600;
    *(uint8_t*)0x7fff001fedbb = t601;
    *(uint8_t*)0x7fff001fedba = t602;
    *(uint8_t*)0x7fff001fedb9 = t603;
    *(uint64_t*)0x7fff001fedb8 = v19041;

    // 0x141348c42: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0x32;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0xb9;
    *(uint8_t*)0x7fff001fede3 = 0x35;
    *(uint8_t*)0x7fff001fede2 = 0xdb;
    *(uint8_t*)0x7fff001fede1 = 0x86;
    *(uint64_t*)0x7fff001fede0 = v19054;

    // 0x141348c47: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001fee3f = t604;
    *(uint8_t*)0x7fff001fee3e = t605;
    *(uint8_t*)0x7fff001fee3d = t606;
    *(uint8_t*)0x7fff001fee3c = t607;
    *(uint8_t*)0x7fff001fee3b = t608;
    *(uint8_t*)0x7fff001fee3a = t609;
    *(uint8_t*)0x7fff001fee39 = t610;
    *(uint64_t*)0x7fff001fee38 = v18655;

    // 0x141348c56: test edx, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x141348c94: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v19180;

    // 0x141348ca3: mov eax, edi
    *(bytes<0>*)<sym> = t611;

    // 0x141348d56: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001feea7 = 0x7f;
    *(uint8_t*)0x7fff001feea6 = 0x32;
    *(uint8_t*)0x7fff001feea5 = 0x96;
    *(uint8_t*)0x7fff001feea4 = 0xb9;
    *(uint8_t*)0x7fff001feea3 = 0x35;
    *(uint8_t*)0x7fff001feea2 = 0xdb;
    *(uint8_t*)0x7fff001feea1 = 0x86;
    *(uint64_t*)0x7fff001feea0 = v19437;

    // 0x141348dcf: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef0f = t612;
    *(uint8_t*)0x7fff001fef0e = t613;
    *(uint8_t*)0x7fff001fef0d = t614;
    *(uint8_t*)0x7fff001fef0c = t615;
    *(uint8_t*)0x7fff001fef0b = t616;
    *(uint8_t*)0x7fff001fef0a = t617;
    *(uint8_t*)0x7fff001fef09 = t618;
    *(uint64_t*)0x7fff001fef08 = v19580;

    // 0x141348dea: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v19617;

    // 0x141348df2: mov qword ptr [r12 + 0x198], r13
    *(uint64_t*)0x7fff001fef48 = v19543;

    // 0x141348e14: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fef50 = v19658;

    // 0x141348e30: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fef58 = v19687;

    // 0x1403f99c1: call 0x14038d18e
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x3f;
    *(uint8_t*)0x7fff001feda9 = 0x99;
    *(uint64_t*)0x7fff001feda8 = 0x1403f99c6;

    // 0x1403f99ce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x3f;
    *(uint8_t*)0x7fff001fef69 = 0x99;
    *(uint64_t*)0x7fff001fef68 = 0x1403f99d2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef67 = t619;
    *(uint8_t*)0x7fff001fef66 = t620;
    *(uint8_t*)0x7fff001fef65 = t621;
    *(uint8_t*)0x7fff001fef64 = t622;
    *(uint8_t*)0x7fff001fef63 = t623;
    *(uint8_t*)0x7fff001fef62 = t624;
    *(uint8_t*)0x7fff001fef61 = t625;
    *(uint64_t*)0x7fff001fef60 = v19841;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef5f = t626;
    *(uint8_t*)0x7fff001fef5e = t627;
    *(uint8_t*)0x7fff001fef5d = t628;
    *(uint8_t*)0x7fff001fef5c = t629;
    *(uint8_t*)0x7fff001fef5b = t630;
    *(uint8_t*)0x7fff001fef5a = t631;
    *(uint8_t*)0x7fff001fef59 = t632;
    *(uint64_t*)0x7fff001fef58 = v19849;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef57 = t633;
    *(uint8_t*)0x7fff001fef56 = t634;
    *(uint8_t*)0x7fff001fef55 = t635;
    *(uint8_t*)0x7fff001fef54 = t636;
    *(uint8_t*)0x7fff001fef53 = t637;
    *(uint8_t*)0x7fff001fef52 = t638;
    *(uint8_t*)0x7fff001fef51 = t639;
    *(uint64_t*)0x7fff001fef50 = v19881;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef4f = t640;
    *(uint8_t*)0x7fff001fef4e = t641;
    *(uint8_t*)0x7fff001fef4d = t642;
    *(uint8_t*)0x7fff001fef4c = t643;
    *(uint8_t*)0x7fff001fef4b = t644;
    *(uint8_t*)0x7fff001fef4a = t645;
    *(uint8_t*)0x7fff001fef49 = t646;
    *(uint64_t*)0x7fff001fef48 = v19879;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x15;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = 0x14015000c;

    // 0xd95c52ff1647b210: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xd95c52ff1647b212: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xd95c52ff1647b214: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xd95c52ff1647b216: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xd95c52ff1647b218: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xd95c52ff1647b21a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xd95c52ff1647b21c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xd95c52ff1647b21e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xd95c52ff1647b220: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xd95c52ff1647b222: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xd95c52ff1647b224: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xd95c52ff1647b226: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xd95c52ff1647b228: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xd95c52ff1647b22a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xd95c52ff1647b22c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xd95c52ff1647b22e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xd95c52ff1647b230: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xd95c52ff1647b232: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xd95c52ff1647b234: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xd95c52ff1647b236: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xd95c52ff1647b238: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xd95c52ff1647b23a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xd95c52ff1647b23c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xd95c52ff1647b23e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xd95c52ff1647b240: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xd95c52ff1647b242: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xd95c52ff1647b244: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xd95c52ff1647b246: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xd95c52ff1647b248: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xd95c52ff1647b24a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xd95c52ff1647b24c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xd95c52ff1647b24e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xd95c52ff1647b250: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xd95c52ff1647b252: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xd95c52ff1647b254: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xd95c52ff1647b256: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xd95c52ff1647b258: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xd95c52ff1647b25a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xd95c52ff1647b25c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xd95c52ff1647b25e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xd95c52ff1647b260: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;
```
