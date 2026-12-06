# Devirtualized pseudocode — chain driver_14049f93d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049f93d` |
| seed | `0x2acb61b7a3fc97a9` |
| insns_emulated | `4000` |
| expected_insns | `1538` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25888` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1488 |
| raw mem_writes | 6210 |
| stmts after lifting | 3052 |
| constant-only writes before fold | 1528 |
| constant-only writes after fold  | 1528 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 848 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2588a
```

## CSE common sub-expressions

```
    t1 = (v3737 ^ v3735)
    t2 = (v3741 * v3735)
    t3 = (v3752 >> 0x3c)
    t4 = (v3761 >> 0x20)
    t5 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
    t6 = (v3779 ^ v3777)
    t7 = (v3783 * v3777)
    t8 = (v3794 >> 0x3c)
    t9 = (v3803 >> 0x20)
   t10 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t11 = (v3770 ^ v3748)
   t12 = (v3819 * v3735)
   t13 = (v3812 ^ v3790)
   t14 = (v3830 * v3777)
   t15 = (v3837 ^ v3826)
   t16 = (v3848 ^ v3841)
   t17 = (v3870 ^ v3857)
   t18 = (v3872 * v3857)
   t19 = (v3883 >> 0x3c)
   t20 = (v3892 >> 0x20)
   t21 = (v3894 >> (zext<64>(extract<7:0>(v3885)) & 0x3f))
   t22 = (v3901 ^ v3879)
   t23 = (v3908 * v3857)
   t24 = (v3915 ^ v3826)
   t25 = (v3937 ^ v3930)
   t26 = (v3939 | v3850)
   t27 = concat(extract<63:8>(v3850), ((v3973 == 1) ? 0x1 : 0x0))
   t28 = (v3979 ^ v3977)
   t29 = (v3981 * v3977)
   t30 = (v3992 >> 0x3c)
   t31 = (v4001 >> 0x20)
   t32 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
   t33 = (v4010 ^ v3988)
   t34 = (v4017 * v3977)
   t35 = (v4024 ^ v3826)
   t36 = concat(0x0, ((v4059 == 1) ? 0x1 : 0x0))
   t37 = (v4078 * v4065)
   t38 = (v4086 ^ v4084)
   t39 = (v4088 * v4084)
   t40 = (v4099 >> 0x3c)
   t41 = (v4108 >> 0x20)
   t42 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t43 = (v4117 ^ v4095)
   t44 = (v4144 * v4084)
   t45 = (v4157 ^ v4155)
   t46 = (v4159 * v4155)
   t47 = (v4170 >> 0x3c)
   t48 = (v4179 >> 0x20)
   t49 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t50 = (v4188 ^ v4166)
   t51 = (v4195 * v4155)
   t52 = (v4151 ^ v4202)
   t53 = (v4217 ^ v4215)
   t54 = (v4230 * v4215)
   t55 = (v4241 >> 0x3c)
   t56 = (v4250 >> 0x20)
   t57 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t58 = (v4266 ^ v4206)
   t59 = (v4259 ^ v4237)
   t60 = (v4275 * v4215)
   t61 = (v4282 ^ v4213)
   t62 = (v4304 ^ v4286)
   t63 = (v4306 | v4268)
   t64 = (v4080 ^ v4320)
   t65 = (v4322 * v4320)
   t66 = (v4333 >> 0x3c)
   t67 = (v4342 >> 0x20)
   t68 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t69 = (v4351 ^ v4329)
   t70 = (v4358 * v4320)
   t71 = (v4365 ^ v4213)
   t72 = (v4376 ^ v4369)
   t73 = (v4378 | v4313)
   t74 = concat(0x0, ((v4397 == 1) ? 0x1 : 0x0))
   t75 = (v5237 * v4065)
   t76 = zext<?>(v5243)
   t77 = zext<?>(v5246)
   t78 = (v5283 >> 0x18)
   t79 = concat(0x0, (((~(v5323) & ~(v5327)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5331)
   t81 = (v5340 << 0x18)
   t82 = (v5361 | v5247)
   t83 = zext<?>(v5375)
   t84 = (v5239 >> 0x30)
   t85 = zext<?>(v5410)
   t86 = concat(0x0, (((~(v5428) & ~(v5432)) == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v5448 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5452)
   t89 = zext<?>(v5460)
   t90 = zext<?>(v5468)
   t91 = (v5469 << 0x30)
   t92 = (v5368 & v5484)
   t93 = (v5486 | v5477)
   t94 = (v5767 - v5493)
   t95 = zext<?>(v5908)
   t96 = zext<?>(v5911)
   t97 = concat(0x0, (((~(v5961) & ~(v5965)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5971)
   t99 = (v5980 << 0x18)
  t100 = (v5992 | v5912)
  t101 = zext<?>(v6017)
  t102 = zext<?>(v6026)
  t103 = concat(0x0, (((~(v6043) & ~(v6047)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, ((v6063 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6067)
  t106 = zext<?>(v6075)
  t107 = zext<?>(v6083)
  t108 = (v6006 & v6092)
  t109 = (v6084 << 0x30)
  t110 = (v6094 | v6101)
  t111 = (v6126 - v6108)
  t112 = (v6151 * v5000)
  t113 = (v6157 >> 0x6)
  t114 = (v6166 >> 0xd)
  t115 = zext<?>(v6175)
  t116 = zext<?>(v6180)
  t117 = zext<?>(v6188)
  t118 = zext<?>(v6191)
  t119 = (v6199 >> 0x2)
  t120 = zext<?>(v6208)
  t121 = zext<?>(v6211)
  t122 = zext<?>(v6219)
  t123 = zext<?>(v6224)
  t124 = zext<?>(v6234)
  t125 = zext<?>(v6242)
  t126 = zext<?>(v6250)
  t127 = zext<?>(v6258)
  t128 = zext<?>(v6266)
  t129 = zext<?>(v6274)
  t130 = zext<?>(v6293)
  t131 = zext<?>(v6301)
  t132 = zext<?>(v6309)
  t133 = (v6319 >> 0x7)
  t134 = zext<?>(v6339)
  t135 = zext<?>(v6347)
  t136 = zext<?>(v6355)
  t137 = zext<?>(v6363)
  t138 = zext<?>(v6404)
  t139 = zext<?>(v6407)
  t140 = zext<?>(v6415)
  t141 = zext<?>(v6418)
  t142 = zext<?>(v6426)
  t143 = zext<?>(v6434)
  t144 = zext<?>(v6437)
  t145 = zext<?>(v6445)
  t146 = zext<?>(v6448)
  t147 = zext<?>(v6456)
  t148 = zext<?>(v6464)
  t149 = (v6472 >> 0x19)
  t150 = zext<?>(v6481)
  t151 = zext<?>(v6484)
  t152 = zext<?>(v6492)
  t153 = zext<?>(v6495)
  t154 = zext<?>(v6503)
  t155 = zext<?>(v6511)
  t156 = zext<?>(v6519)
  t157 = zext<?>(v6527)
  t158 = zext<?>(v6530)
  t159 = zext<?>(v6538)
  t160 = (v6546 >> 0xb)
  t161 = zext<?>(v6566)
  t162 = (v6574 >> 0x14)
  t163 = (v6594 >> 0x4)
  t164 = zext<?>(v6603)
  t165 = zext<?>(v6611)
  t166 = zext<?>(v6619)
  t167 = zext<?>(v6622)
  t168 = zext<?>(v6632)
  t169 = zext<?>(v6651)
  t170 = zext<?>(v6661)
  t171 = zext<?>(v6669)
  t172 = zext<?>(v6677)
  t173 = zext<?>(v6701)
  t174 = zext<?>(v6709)
  t175 = zext<?>(v6737)
  t176 = zext<?>(v6745)
  t177 = concat(0x0, (((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6820)
  t179 = zext<?>(v6831)
  t180 = zext<?>(v6862)
  t181 = zext<?>(v6870)
  t182 = zext<?>(v6878)
  t183 = zext<?>(v6886)
  t184 = zext<?>(v6894)
  t185 = zext<?>(v6902)
  t186 = zext<?>(v6907)
  t187 = zext<?>(v6917)
  t188 = concat(extract<63:8>(v6918), (extract<7:0>(v6915) ^ v6290))
  t189 = concat(extract<63:8>(v6918), ((extract<7:0>(v6915) ^ v6290) ^ extract<7:0>(v6907)))
  t190 = zext<?>(v6934)
  t191 = zext<?>(v6939)
  t192 = zext<?>(v6947)
  t193 = zext<?>(v6955)
  t194 = concat(extract<63:8>(v6474), (extract<7:0>(v6474) ^ extract<7:0>(v6955)))
  t195 = zext<?>(v6970)
  t196 = zext<?>(v6975)
  t197 = zext<?>(v6983)
  t198 = concat(extract<63:8>(v6984), (extract<7:0>(v6973) ^ extract<7:0>(v6986)))
  t199 = concat(extract<63:8>(v6995), (extract<7:0>(v6995) ^ extract<7:0>(v6986)))
  t200 = concat(extract<63:8>(v6995), ((extract<7:0>(v6995) ^ extract<7:0>(v6986)) ^ extract<7:0>(v6975)))
  t201 = concat(extract<63:8>(v6596), (extract<7:0>(v6596) ^ v6290))
  t202 = concat(extract<63:8>(v6596), ((extract<7:0>(v6596) ^ v6290) ^ ((extract<7:0>(v6995) ^ extract<7:0>(v6986)) ^ extract<7:0>(v6975))))
  t203 = concat(extract<63:8>(v6474), ((extract<7:0>(v6474) ^ extract<7:0>(v6955)) & 0x7f))
  t204 = concat(extract<63:8>(v6596), (((extract<7:0>(v6596) ^ v6290) ^ ((extract<7:0>(v6995) ^ extract<7:0>(v6986)) ^ extract<7:0>(v6975))) << 0x7))
  t205 = concat(extract<63:8>(v6596), ((((extract<7:0>(v6596) ^ v6290) ^ ((extract<7:0>(v6995) ^ extract<7:0>(v6986)) ^ extract<7:0>(v6975))) << 0x7) | ((extract<7:0>(v6474) ^ extract<7:0>(v6955)) & 0x7f)))
  t206 = concat(extract<63:8>(v6596), 0x0)
  t207 = concat(extract<63:8>(v6984), ((extract<7:0>(v6973) ^ extract<7:0>(v6986)) ^ ((extract<7:0>(v6915) ^ v6290) ^ extract<7:0>(v6907))))
  t208 = concat(extract<63:8>(v6895), (extract<7:0>(v6894) & 0x3f))
  t209 = concat(extract<63:8>(v6984), (((extract<7:0>(v6973) ^ extract<7:0>(v6986)) ^ ((extract<7:0>(v6915) ^ v6290) ^ extract<7:0>(v6907))) << 0x6))
  t210 = concat(extract<63:8>(v6918), (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7104)
  t212 = concat(extract<63:8>(v6474), ((v7118 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, ((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, (((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)) | (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v6474), 0x0)
  t216 = concat(extract<63:8>(v6984), ((((extract<7:0>(v6973) ^ extract<7:0>(v6986)) ^ ((extract<7:0>(v6915) ^ v6290) ^ extract<7:0>(v6907))) << 0x6) + (extract<7:0>(v6894) & 0x3f)))
  t217 = concat(extract<63:8>(v6984), (((((extract<7:0>(v6973) ^ extract<7:0>(v6986)) ^ ((extract<7:0>(v6915) ^ v6290) ^ extract<7:0>(v6907))) << 0x6) + (extract<7:0>(v6894) & 0x3f)) + (((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)) | (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))))
  t218 = zext<?>(v7244)
  t219 = zext<?>(v7253)
  t220 = zext<?>(v7256)
  t221 = zext<?>(v7264)
  t222 = (v7416 ^ v7414)
  t223 = (v7418 * v7414)
  t224 = (v7429 >> 0x3c)
  t225 = (v7438 >> 0x20)
  t226 = (v7440 >> (zext<64>(extract<7:0>(v7431)) & 0x3f))
  t227 = (v7447 ^ v7425)
  t228 = (v7464 * v7414)
  t229 = (v7471 ^ v3826)
  t230 = (v7583 ^ v7579)
  t231 = (v7585 * v7579)
  t232 = (v7596 >> 0x3c)
  t233 = (v7605 >> 0x20)
  t234 = (v7607 >> (zext<64>(extract<7:0>(v7598)) & 0x3f))
  t235 = (v7621 + v7571)
  t236 = (v7614 ^ v7592)
  t237 = (v7631 * v7579)
  t238 = (v7638 ^ v4213)
  t239 = (v7684 + v7676)
  t240 = (v7969 ^ v7965)
  t241 = (v7971 * v7965)
  t242 = (v7982 >> 0x3c)
  t243 = (v7991 >> 0x20)
  t244 = (v7993 >> (zext<64>(extract<7:0>(v7984)) & 0x3f))
  t245 = (v8000 ^ v7978)
  t246 = (v7967 ^ v8016)
  t247 = (v8018 * v8016)
  t248 = (v8029 >> 0x3c)
  t249 = (v8038 >> 0x20)
  t250 = (v8040 >> (zext<64>(extract<7:0>(v8031)) & 0x3f))
  t251 = (v8007 * v7965)
  t252 = (v8047 ^ v8025)
  t253 = (v8058 * v8016)
  t254 = (v8065 ^ v8054)
  t255 = (v8076 ^ v8069)
  t256 = (v8078 + v2792)
  t257 = (v8093 * v8085)
  t258 = (v8099 * v8101)
  t259 = (v8175 + v8167)
  t260 = (v8269 + v8261)
  t261 = (v8439 * v8441)
  t262 = (v8443 - v8447)
  t263 = (v8441 - v8447)
  t264 = (v8980 & v8796)
  t265 = (v8970 & v8796)
  t266 = (v9003 >> 0x21)
  t267 = zext<?>(v9014)
  t268 = zext<?>(v9030)
  t269 = zext<?>(v9054)
  t270 = (v9055 << 0x21)
  t271 = (v8959 - v9070)
  t272 = (v9171 - v9077)
  t273 = (v9270 * v9272)
  t274 = (v9274 - v9077)
  t275 = (v9272 - v9077)
  t276 = (v9781 * v9783)
  t277 = (v9802 * v9800)
  t278 = (v9804 + v9785)
  t279 = (v9816 * v9783)
  t280 = (v9796 * v9779)
  t281 = (v9783 * v9800)
  t282 = (v9822 + v9830)
  t283 = (v9834 + v9830)
  t284 = (v9998 + v4987)
  t285 = zext<?>(v10034)
  t286 = zext<?>(v10037)
  t287 = zext<?>(v10045)
  t288 = zext<?>(v10072)
  t289 = (v10017 + v9992)
  t290 = zext<?>(v10099)
  t291 = zext<?>(v10126)
  t292 = zext<?>(v10134)
  t293 = zext<?>(v10155)
  t294 = zext<?>(v10178)
  t295 = zext<?>(v10186)
  t296 = (v10194 * v10187)
  t297 = (v10210 * v10212)
  t298 = (v10369 ^ v4974)
  t299 = (v10535 + v10527)
  t300 = (v10626 + v7642)
  t301 = (v11045 * v11043)
  t302 = (v11051 >> 0x20)
  t303 = (v11060 >> 0x3c)
  t304 = (v11053 >> (zext<64>(extract<7:0>(v11062)) & 0x3f))
  t305 = (v11069 ^ v11047)
  t306 = (v11078 * v11043)
  t307 = (v11085 ^ v11039)
  t308 = (v11110 * v11089)
  t309 = -(v11112)
  t310 = (v11128 * v11089)
  t311 = (v11134 ^ v11039)
  t312 = (v11136 ^ v11130)
  t313 = (v11150 * v11089)
  t314 = (v11156 - v11152)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = extract<63:56>(v3781)
  t400 = extract<55:48>(v3781)
  t401 = extract<47:40>(v3781)
  t402 = extract<39:32>(v3781)
  t403 = extract<31:24>(v3781)
  t404 = extract<23:16>(v3781)
  t405 = extract<15:8>(v3781)
  t406 = extract<63:56>(v3826)
  t407 = extract<55:48>(v3826)
  t408 = extract<47:40>(v3826)
  t409 = extract<39:32>(v3826)
  t410 = extract<31:24>(v3826)
  t411 = extract<23:16>(v3826)
  t412 = extract<15:8>(v3826)
  t413 = (v4037 - v4044)
  t414 = extract<63:56>(v4065)
  t415 = extract<55:48>(v4065)
  t416 = extract<47:40>(v4065)
  t417 = extract<39:32>(v4065)
  t418 = extract<31:24>(v4065)
  t419 = extract<23:16>(v4065)
  t420 = extract<15:8>(v4065)
  t421 = extract<63:56>(v4080)
  t422 = extract<55:48>(v4080)
  t423 = extract<47:40>(v4080)
  t424 = extract<39:32>(v4080)
  t425 = extract<31:24>(v4080)
  t426 = extract<23:16>(v4080)
  t427 = extract<15:8>(v4080)
  t428 = extract<63:56>(v4213)
  t429 = extract<55:48>(v4213)
  t430 = extract<47:40>(v4213)
  t431 = extract<39:32>(v4213)
  t432 = extract<31:24>(v4213)
  t433 = extract<23:16>(v4213)
  t434 = extract<15:8>(v4213)
  t435 = extract<63:56>(v4907)
  t436 = extract<55:48>(v4907)
  t437 = extract<47:40>(v4907)
  t438 = extract<39:32>(v4907)
  t439 = extract<31:24>(v4907)
  t440 = extract<23:16>(v4907)
  t441 = extract<15:8>(v4907)
  t442 = extract<63:56>(v4933)
  t443 = extract<55:48>(v4933)
  t444 = extract<47:40>(v4933)
  t445 = extract<39:32>(v4933)
  t446 = extract<31:24>(v4933)
  t447 = extract<23:16>(v4933)
  t448 = extract<15:8>(v4933)
  t449 = extract<63:56>(v4946)
  t450 = extract<55:48>(v4946)
  t451 = extract<47:40>(v4946)
  t452 = extract<39:32>(v4946)
  t453 = extract<31:24>(v4946)
  t454 = extract<23:16>(v4946)
  t455 = extract<15:8>(v4946)
  t456 = extract<63:56>(v4961)
  t457 = extract<55:48>(v4961)
  t458 = extract<47:40>(v4961)
  t459 = extract<39:32>(v4961)
  t460 = extract<31:24>(v4961)
  t461 = extract<23:16>(v4961)
  t462 = extract<15:8>(v4961)
  t463 = extract<63:56>(v4974)
  t464 = extract<55:48>(v4974)
  t465 = extract<47:40>(v4974)
  t466 = extract<39:32>(v4974)
  t467 = extract<31:24>(v4974)
  t468 = extract<23:16>(v4974)
  t469 = extract<15:8>(v4974)
  t470 = extract<63:56>(v4987)
  t471 = extract<55:48>(v4987)
  t472 = extract<47:40>(v4987)
  t473 = extract<39:32>(v4987)
  t474 = extract<31:24>(v4987)
  t475 = extract<23:16>(v4987)
  t476 = extract<15:8>(v4987)
  t477 = extract<63:56>(v5000)
  t478 = extract<55:48>(v5000)
  t479 = extract<47:40>(v5000)
  t480 = extract<39:32>(v5000)
  t481 = extract<31:24>(v5000)
  t482 = extract<23:16>(v5000)
  t483 = extract<15:8>(v5000)
  t484 = extract<31:0>(v5239)
  t485 = (v5243 & 0xffffff)
  t486 = extract<63:56>(v5239)
  t487 = extract<55:48>(v5239)
  t488 = extract<47:40>(v5239)
  t489 = extract<39:32>(v5239)
  t490 = extract<31:24>(v5239)
  t491 = extract<23:16>(v5239)
  t492 = extract<15:8>(v5239)
  t493 = extract<63:56>(v5296)
  t494 = extract<55:48>(v5296)
  t495 = extract<47:40>(v5296)
  t496 = extract<39:32>(v5296)
  t497 = extract<31:24>(v5296)
  t498 = extract<23:16>(v5296)
  t499 = extract<15:8>(v5296)
  t500 = -(v5246)
  t501 = (extract<31:0>(v5296) + extract<31:0>(v5329))
  t502 = (v5331 & 0xffffff)
  t503 = extract<63:56>(v5392)
  t504 = extract<55:48>(v5392)
  t505 = extract<47:40>(v5392)
  t506 = extract<39:32>(v5392)
  t507 = extract<31:24>(v5392)
  t508 = extract<23:16>(v5392)
  t509 = extract<15:8>(v5392)
  t510 = extract<31:0>(v5392)
  t511 = -(v5375)
  t512 = (extract<31:0>(v5450) & extract<31:0>(v5329))
  t513 = (v5452 | extract<31:0>(v5434))
  t514 = (v5460 + v5410)
  t515 = extract<31:0>(v5906)
  t516 = (v5908 & 0xffffff)
  t517 = -(v5911)
  t518 = (extract<31:0>(v5969) + extract<31:0>(v5967))
  t519 = (v5971 & 0xffffff)
  t520 = -(v6026)
  t521 = (extract<31:0>(v6065) & extract<31:0>(v5967))
  t522 = (v6067 | extract<31:0>(v6049))
  t523 = (v6075 + v6017)
  t524 = extract<63:56>(v6108)
  t525 = extract<55:48>(v6108)
  t526 = extract<47:40>(v6108)
  t527 = extract<39:32>(v6108)
  t528 = extract<31:24>(v6108)
  t529 = extract<23:16>(v6108)
  t530 = extract<15:8>(v6108)
  t531 = extract<63:56>(v6136)
  t532 = extract<55:48>(v6136)
  t533 = extract<47:40>(v6136)
  t534 = extract<39:32>(v6136)
  t535 = extract<31:24>(v6136)
  t536 = extract<23:16>(v6136)
  t537 = extract<15:8>(v6136)
  t538 = extract<31:0>(v6168)
  t539 = (v6175 ^ extract<31:0>(v6159))
  t540 = extract<31:0>(v6153)
  t541 = (v6188 >> 0x9)
  t542 = (v6208 >> 0xf)
  t543 = (v6219 >> 0x16)
  t544 = (v6211 ^ v6224)
  t545 = (v6224 ^ v6191)
  t546 = (v6191 ^ extract<31:0>(v6201))
  t547 = (v6250 ^ v6180)
  t548 = (v6234 ^ v6258)
  t549 = (extract<31:0>(v6159) ^ extract<31:0>(v6201))
  t550 = extract<63:56>(v6178)
  t551 = extract<55:48>(v6178)
  t552 = extract<47:40>(v6178)
  t553 = extract<39:32>(v6178)
  t554 = extract<31:24>(v6178)
  t555 = extract<23:16>(v6178)
  t556 = extract<15:8>(v6178)
  t557 = (v6211 ^ extract<31:0>(v6178))
  t558 = (v6293 ^ v6274)
  t559 = (v6242 ^ v6301)
  t560 = extract<63:56>(v6321)
  t561 = extract<55:48>(v6321)
  t562 = extract<47:40>(v6321)
  t563 = extract<39:32>(v6321)
  t564 = extract<31:24>(v6321)
  t565 = extract<23:16>(v6321)
  t566 = extract<15:8>(v6321)
  t567 = (extract<31:0>(v6321) ^ extract<31:0>(v6317))
  t568 = (v6339 << 0x7)
  t569 = (v6266 ^ v6347)
  t570 = (v6309 ^ v6347)
  t571 = extract<31:0>(v6317)
  t572 = (v6404 >> 0x5)
  t573 = (v6415 >> 0xe)
  t574 = (v6418 ^ v6407)
  t575 = (v6434 >> 0xc)
  t576 = (v6445 >> 0x1b)
  t577 = (v6448 ^ v6437)
  t578 = (v6456 ^ v6426)
  t579 = extract<31:0>(v6474)
  t580 = (v6481 & 0x1f)
  t581 = (v6492 >> 0x12)
  t582 = (v6495 & 0x1f)
  t583 = (v6503 ^ v6484)
  t584 = (v6511 ^ v6464)
  t585 = (v6527 >> 0x15)
  t586 = (v6530 ^ v6519)
  t587 = extract<63:56>(v6548)
  t588 = extract<55:48>(v6548)
  t589 = extract<47:40>(v6548)
  t590 = extract<39:32>(v6548)
  t591 = extract<31:24>(v6548)
  t592 = extract<23:16>(v6548)
  t593 = extract<15:8>(v6548)
  t594 = (extract<31:0>(v6548) ^ extract<31:0>(v6178))
  t595 = extract<63:56>(v6576)
  t596 = extract<55:48>(v6576)
  t597 = extract<47:40>(v6576)
  t598 = extract<39:32>(v6576)
  t599 = extract<31:24>(v6576)
  t600 = extract<23:16>(v6576)
  t601 = extract<15:8>(v6576)
  t602 = (extract<31:0>(v6576) ^ extract<31:0>(v6596))
  t603 = (v6603 ^ v6566)
  t604 = (v6619 >> 0x11)
  t605 = (v6622 & 0x3f)
  t606 = extract<63:56>(v6222)
  t607 = extract<55:48>(v6222)
  t608 = extract<47:40>(v6222)
  t609 = extract<39:32>(v6222)
  t610 = extract<31:24>(v6222)
  t611 = extract<23:16>(v6222)
  t612 = extract<15:8>(v6222)
  t613 = (extract<31:0>(v6222) >> 0x18)
  t614 = (v6651 & 0x3f)
  t615 = (v6661 ^ v6632)
  t616 = (v6669 ^ v6611)
  t617 = (extract<31:0>(v6317) >> 0x1a)
  t618 = (v6677 ^ v6701)
  t619 = (v6355 & 0xfff)
  t620 = -(extract<15:0>(v6737))
  t621 = (v6538 + extract<31:0>(v6801))
  t622 = (v6820 & 0xfff)
  t623 = extract<31:24>(v6831)
  t624 = extract<23:16>(v6831)
  t625 = extract<15:8>(v6831)
  t626 = extract<7:0>(v6831)
  t627 = (0xfff & v6820)
  t628 = (v6820 << 0xc)
  t629 = (v6870 | v6745)
  t630 = (v6701 ^ v6622)
  t631 = (v6886 ^ v6651)
  t632 = extract<31:0>(v6596)
  t633 = (v6902 ^ extract<31:0>(v6905))
  t634 = extract<31:0>(v6915)
  t635 = extract<31:0>(v6905)
  t636 = (v6934 >> 0x10)
  t637 = (extract<31:0>(v6905) >> 0x17)
  t638 = (v6947 ^ v6939)
  t639 = extract<31:0>(v6937)
  t640 = (v6970 ^ extract<31:0>(v6973))
  t641 = extract<31:0>(v6973)
  t642 = -(extract<15:0>(v6831))
  t643 = (v7104 & 0xfff)
  t644 = (v6878 & 0xffffff)
  t645 = (((((extract<7:0>(v6973) ^ extract<7:0>(v6986)) ^ ((extract<7:0>(v6915) ^ v6290) ^ extract<7:0>(v6907))) << 0x6) + (extract<7:0>(v6894) & 0x3f)) + (((((~(v6793) & ~(v6797)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)) | (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0)))
  t646 = zext<?>(v7252)
  t647 = (v7253 << 0x18)
  t648 = (v7244 | v7256)
  t649 = extract<31:24>(v7264)
  t650 = extract<23:16>(v7264)
  t651 = extract<15:8>(v7264)
  t652 = extract<7:0>(v7264)
  t653 = extract<63:56>(v7475)
  t654 = extract<55:48>(v7475)
  t655 = extract<47:40>(v7475)
  t656 = extract<39:32>(v7475)
  t657 = extract<31:24>(v7475)
  t658 = extract<23:16>(v7475)
  t659 = extract<15:8>(v7475)
  t660 = extract<63:56>(v7642)
  t661 = extract<55:48>(v7642)
  t662 = extract<47:40>(v7642)
  t663 = extract<39:32>(v7642)
  t664 = extract<31:24>(v7642)
  t665 = extract<23:16>(v7642)
  t666 = extract<15:8>(v7642)
  t667 = extract<63:56>(v8580)
  t668 = extract<55:48>(v8580)
  t669 = extract<47:40>(v8580)
  t670 = extract<39:32>(v8580)
  t671 = extract<31:24>(v8580)
  t672 = extract<23:16>(v8580)
  t673 = extract<15:8>(v8580)
  t674 = extract<31:0>(v9005)
  t675 = (v8989 - v8982)
  t676 = (extract<31:0>(v9005) + zext<?>(v9024))
  t677 = (v9030 - (v9014 + zext<?>(v9048)))
  t678 = extract<63:56>(v9249)
  t679 = extract<55:48>(v9249)
  t680 = extract<47:40>(v9249)
  t681 = extract<39:32>(v9249)
  t682 = extract<31:24>(v9249)
  t683 = extract<23:16>(v9249)
  t684 = extract<15:8>(v9249)
  t685 = extract<63:56>(v9370)
  t686 = extract<55:48>(v9370)
  t687 = extract<47:40>(v9370)
  t688 = extract<39:32>(v9370)
  t689 = extract<31:24>(v9370)
  t690 = extract<23:16>(v9370)
  t691 = extract<15:8>(v9370)
  t692 = extract<63:56>(v9878)
  t693 = extract<55:48>(v9878)
  t694 = extract<47:40>(v9878)
  t695 = extract<39:32>(v9878)
  t696 = extract<31:24>(v9878)
  t697 = extract<23:16>(v9878)
  t698 = extract<15:8>(v9878)
  t699 = extract<31:0>(v10032)
  t700 = (v10034 >> 0x13)
  t701 = (v10037 ^ extract<31:0>(v10032))
  t702 = (v10045 << 0x1d)
  t703 = extract<63:56>(v10080)
  t704 = extract<55:48>(v10080)
  t705 = extract<47:40>(v10080)
  t706 = extract<39:32>(v10080)
  t707 = extract<31:24>(v10080)
  t708 = extract<23:16>(v10080)
  t709 = extract<15:8>(v10080)
  t710 = (v10072 ^ v10045)
  t711 = (v10099 >> 0x1)
  t712 = (v10126 ^ v10099)
  t713 = (v10134 << 0x1e)
  t714 = (v10134 >> 0x16)
  t715 = (v10178 | v10155)
  t716 = extract<63:56>(v10634)
  t717 = extract<55:48>(v10634)
  t718 = extract<47:40>(v10634)
  t719 = extract<39:32>(v10634)
  t720 = extract<31:24>(v10634)
  t721 = extract<23:16>(v10634)
  t722 = extract<15:8>(v10634)
  t723 = extract<63:56>(v10917)
  t724 = extract<55:48>(v10917)
  t725 = extract<47:40>(v10917)
  t726 = extract<39:32>(v10917)
  t727 = extract<31:24>(v10917)
  t728 = extract<23:16>(v10917)
  t729 = extract<15:8>(v10917)
  t730 = extract<63:56>(v10925)
  t731 = extract<55:48>(v10925)
  t732 = extract<47:40>(v10925)
  t733 = extract<39:32>(v10925)
  t734 = extract<31:24>(v10925)
  t735 = extract<23:16>(v10925)
  t736 = extract<15:8>(v10925)
  t737 = extract<63:56>(v10957)
  t738 = extract<55:48>(v10957)
  t739 = extract<47:40>(v10957)
  t740 = extract<39:32>(v10957)
  t741 = extract<31:24>(v10957)
  t742 = extract<23:16>(v10957)
  t743 = extract<15:8>(v10957)
  t744 = extract<63:56>(v10955)
  t745 = extract<55:48>(v10955)
  t746 = extract<47:40>(v10955)
  t747 = extract<39:32>(v10955)
  t748 = extract<31:24>(v10955)
  t749 = extract<23:16>(v10955)
  t750 = extract<15:8>(v10955)
  t751 = extract<7:0>(v11103)
  t752 = (0x2 * extract<7:0>(v11103))
  t753 = (0x3 * extract<7:0>(v11103))
  t754 = (0x4 * extract<7:0>(v11103))
  t755 = (0x5 * extract<7:0>(v11103))
  t756 = (0x6 * extract<7:0>(v11103))
  t757 = (0x7 * extract<7:0>(v11103))
  t758 = (0x8 * extract<7:0>(v11103))
  t759 = (0x9 * extract<7:0>(v11103))
  t760 = (0xa * extract<7:0>(v11103))
  t761 = (0xb * extract<7:0>(v11103))
  t762 = (0xc * extract<7:0>(v11103))
  t763 = (0xd * extract<7:0>(v11103))
  t764 = (0xe * extract<7:0>(v11103))
  t765 = (0xf * extract<7:0>(v11103))
  t766 = (0x10 * extract<7:0>(v11103))
  t767 = (0x11 * extract<7:0>(v11103))
  t768 = (0x12 * extract<7:0>(v11103))
  t769 = (0x13 * extract<7:0>(v11103))
  t770 = (0x14 * extract<7:0>(v11103))
  t771 = (0x15 * extract<7:0>(v11103))
  t772 = (0x16 * extract<7:0>(v11103))
  t773 = (0x17 * extract<7:0>(v11103))
  t774 = (0x18 * extract<7:0>(v11103))
  t775 = (0x19 * extract<7:0>(v11103))
  t776 = (0x1a * extract<7:0>(v11103))
  t777 = (0x1b * extract<7:0>(v11103))
  t778 = (0x1c * extract<7:0>(v11103))
  t779 = (0x1d * extract<7:0>(v11103))
  t780 = (0x1e * extract<7:0>(v11103))
  t781 = (0x1f * extract<7:0>(v11103))
  t782 = (0x20 * extract<7:0>(v11103))
  t783 = (0x21 * extract<7:0>(v11103))
  t784 = (0x22 * extract<7:0>(v11103))
  t785 = (0x23 * extract<7:0>(v11103))
  t786 = (0x24 * extract<7:0>(v11103))
  t787 = (0x25 * extract<7:0>(v11103))
  t788 = (0x26 * extract<7:0>(v11103))
  t789 = (0x27 * extract<7:0>(v11103))
  t790 = (0x28 * extract<7:0>(v11103))
  t791 = (0x29 * extract<7:0>(v11103))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140145f2e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429e7039: mov rbp, rsp
    rbp = v2770;

    // 0x1429e7043: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1429e704b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1429e7053: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1429e70bd: mov r8, rsi
    r8 = v2912;

    // 0x1429e70d5: sub rax, rcx
    rax = v2948;

    // 0x1429e70db: add r10, rcx
    r10 = v2964;

    // 0x1429e70e2: add r10, rax
    r10 = v2972;

    // 0x1429e710c: mov rdi, rax
    rdi = v3033;

    // 0x1429e710f: xor rdi, rdx
    rdi = v3035;

    // 0x1429e7116: mov rcx, rdi
    rcx = v3046;

    // 0x1429e711d: mov r13, rdi
    r13 = v3046;

    // 0x1429e7131: mov r10, rax
    r10 = v3033;

    // 0x1429e7134: mov r11, rax
    r11 = v3033;

    // 0x1429e7137: xor r10, r9
    r10 = v3075;

    // 0x1429e713e: mov rcx, r10
    rcx = v3088;

    // 0x1429e7145: mov rax, r10
    rax = v3088;

    // 0x1429e7167: mov r9, r11
    r9 = v3079;

    // 0x1429e716e: xor r9, rdi
    r9 = v3139;

    // 0x1429e7175: mov rcx, r9
    rcx = v3161;

    // 0x1429e717c: mov rdx, r9
    rdx = v3161;

    // 0x1429e7183: shr rdx, cl
    rdx = v3176;

    // 0x1429e7190: xor r11, r10
    r11 = v3190;

    // 0x1429e7197: mov rcx, r11
    rcx = v3199;

    // 0x1429e719e: mov rbx, r11
    rbx = v3199;

    // 0x1429e723f: mov rdx, r14
    rdx = v2794;

    // 0x1429e7242: xor rdx, rax
    rdx = v3431;

    // 0x1429e7249: mov rcx, rdx
    rcx = v3442;

    // 0x1429e7250: mov rsi, rdx
    rsi = v3442;

    // 0x1429e7264: mov r9, r14
    r9 = v2794;

    // 0x1429e7267: xor r9, rdi
    r9 = v3471;

    // 0x1429e726e: mov rcx, r9
    rcx = v3482;

    // 0x1429e7275: mov r10, r9
    r10 = v3482;

    // 0x1429e72a7: mov rdi, r14
    rdi = v2794;

    // 0x1429e72aa: xor rdi, rax
    rdi = v3549;

    // 0x1429e72b1: mov rcx, rdi
    rcx = v3560;

    // 0x1429e72b8: mov r9, rdi
    r9 = v3560;

    // 0x1429e72bf: shr r9, cl
    r9 = v3575;

    // 0x1429e72f2: mov rdi, r14
    rdi = v2794;

    // 0x1429e72f5: xor rdi, rdx
    rdi = v3643;

    // 0x1429e72fc: mov rcx, rdi
    rcx = v3654;

    // 0x1429e7303: mov r9, rdi
    r9 = v3654;

    // 0x1429e730a: shr r9, cl
    r9 = v3669;

    // 0x1429e7332: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1429e7344: mov rdx, rcx
    rdx = v3733;

    // 0x1429e7347: mov r10, rcx
    r10 = v3733;

    // 0x1429e734a: xor rdx, rax
    rdx = t1;

    // 0x1429e734d: imul rdx, rax
    rdx = t2;

    // 0x1429e7351: mov rcx, rdx
    rcx = v3748;

    // 0x1429e7354: shr rcx, 0x3c
    rcx = t3;

    // 0x1429e7358: mov rsi, rdx
    rsi = v3748;

    // 0x1429e735b: shr rsi, 0x20
    rsi = t4;

    // 0x1429e735f: shr rsi, cl
    rsi = t5;

    // 0x1429e736c: mov r9, r10
    r9 = v3739;

    // 0x1429e736f: mov r11, r10
    r11 = v3739;

    // 0x1429e7372: xor r9, rdi
    r9 = t6;

    // 0x1429e7375: imul r9, rdi
    r9 = t7;

    // 0x1429e7379: mov rcx, r9
    rcx = v3790;

    // 0x1429e737c: shr rcx, 0x3c
    rcx = t8;

    // 0x1429e7380: mov r10, r9
    r10 = v3790;

    // 0x1429e7383: shr r10, 0x20
    r10 = t9;

    // 0x1429e7387: shr r10, cl
    r10 = t10;

    // 0x1429e738a: xor rsi, rdx
    rsi = t11;

    // 0x1429e738d: imul rsi, rax
    rsi = t12;

    // 0x1429e7391: xor r10, r9
    r10 = t13;

    // 0x1429e7394: imul r10, rdi
    r10 = t14;

    // 0x1429e7398: xor r10, rsi
    r10 = t15;

    // 0x1429e73a5: xor rax, r10
    rax = t16;

    // 0x1429e73b9: mov rdi, r11
    rdi = v3781;

    // 0x1429e73bc: xor rdi, rdx
    rdi = t17;

    // 0x1429e73bf: imul rdi, rdx
    rdi = t18;

    // 0x1429e73c3: mov rcx, rdi
    rcx = v3879;

    // 0x1429e73c6: shr rcx, 0x3c
    rcx = t19;

    // 0x1429e73ca: mov r9, rdi
    r9 = v3879;

    // 0x1429e73cd: shr r9, 0x20
    r9 = t20;

    // 0x1429e73d1: shr r9, cl
    r9 = t21;

    // 0x1429e73d4: xor r9, rdi
    r9 = t22;

    // 0x1429e73d7: imul r9, rdx
    r9 = t23;

    // 0x1429e73e2: xor r9, rsi
    r9 = t24;

    // 0x1429e73ef: xor rcx, r9
    rcx = t25;

    // 0x1429e73f2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2796;

    // 0x1429e73f6: mov r15, r8
    r15 = v2914;

    // 0x1429e7400: or rcx, rax
    rcx = t26;

    // 0x1429e7403: sete al
    rax = t27;

    // 0x1429e7410: mov rdi, r11
    rdi = v3781;

    // 0x1429e7413: xor rdi, rdx
    rdi = t28;

    // 0x1429e7416: imul rdi, rdx
    rdi = t29;

    // 0x1429e741a: mov rcx, rdi
    rcx = v3988;

    // 0x1429e741d: shr rcx, 0x3c
    rcx = t30;

    // 0x1429e7421: mov r9, rdi
    r9 = v3988;

    // 0x1429e7424: shr r9, 0x20
    r9 = t31;

    // 0x1429e7428: shr r9, cl
    r9 = t32;

    // 0x1429e742b: xor r9, rdi
    r9 = t33;

    // 0x1429e742e: imul r9, rdx
    r9 = t34;

    // 0x1429e7437: xor r9, rsi
    r9 = t35;

    // 0x1429e7449: sete cl
    rcx = t36;

    // 0x1429e744c: mov r10, rcx
    r10 = v4061;

    // 0x1429e744f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1429e7462: imul rsi, rax
    rsi = t37;

    // 0x1429e7470: mov r9, rsi
    r9 = v4080;

    // 0x1429e7473: xor r9, rdi
    r9 = t38;

    // 0x1429e7476: imul r9, rdi
    r9 = t39;

    // 0x1429e747a: mov rcx, r9
    rcx = v4095;

    // 0x1429e747d: shr rcx, 0x3c
    rcx = t40;

    // 0x1429e7481: mov rax, r9
    rax = v4095;

    // 0x1429e7484: shr rax, 0x20
    rax = t41;

    // 0x1429e7488: shr rax, cl
    rax = t42;

    // 0x1429e7498: xor rax, r9
    rax = t43;

    // 0x1429e749b: imul rax, rdi
    rax = t44;

    // 0x1429e74a9: mov rdi, rsi
    rdi = v4080;

    // 0x1429e74ac: xor rdi, rdx
    rdi = t45;

    // 0x1429e74af: imul rdi, rdx
    rdi = t46;

    // 0x1429e74b3: mov rcx, rdi
    rcx = v4166;

    // 0x1429e74b6: shr rcx, 0x3c
    rcx = t47;

    // 0x1429e74ba: mov r9, rdi
    r9 = v4166;

    // 0x1429e74bd: shr r9, 0x20
    r9 = t48;

    // 0x1429e74c1: shr r9, cl
    r9 = t49;

    // 0x1429e74c4: xor r9, rdi
    r9 = t50;

    // 0x1429e74c7: imul r9, rdx
    r9 = t51;

    // 0x1429e74cb: xor rax, r9
    rax = t52;

    // 0x1429e74ce: mov r10, r9
    r10 = v4202;

    // 0x1429e74db: mov rdi, rsi
    rdi = v4080;

    // 0x1429e74e5: xor rdi, rdx
    rdi = t53;

    // 0x1429e74e8: imul rdi, rdx
    rdi = t54;

    // 0x1429e74ec: mov rcx, rdi
    rcx = v4237;

    // 0x1429e74ef: shr rcx, 0x3c
    rcx = t55;

    // 0x1429e74f3: mov r9, rdi
    r9 = v4237;

    // 0x1429e74f6: shr r9, 0x20
    r9 = t56;

    // 0x1429e74fa: shr r9, cl
    r9 = t57;

    // 0x1429e7507: xor rcx, rax
    rcx = t58;

    // 0x1429e750a: xor r9, rdi
    r9 = t59;

    // 0x1429e750d: imul r9, rdx
    r9 = t60;

    // 0x1429e7511: xor r9, r10
    r9 = t61;

    // 0x1429e7525: xor rax, r9
    rax = t62;

    // 0x1429e7528: or rax, rcx
    rax = t63;

    // 0x1429e7535: xor rsi, rdx
    rsi = t64;

    // 0x1429e7538: imul rsi, rdx
    rsi = t65;

    // 0x1429e753c: mov rcx, rsi
    rcx = v4329;

    // 0x1429e753f: shr rcx, 0x3c
    rcx = t66;

    // 0x1429e7543: mov r9, rsi
    r9 = v4329;

    // 0x1429e7546: shr r9, 0x20
    r9 = t67;

    // 0x1429e754a: shr r9, cl
    r9 = t68;

    // 0x1429e754d: xor r9, rsi
    r9 = t69;

    // 0x1429e7550: imul r9, rdx
    r9 = t70;

    // 0x1429e7554: xor r9, r10
    r9 = t71;

    // 0x1429e7561: xor rcx, r9
    rcx = t72;

    // 0x1429e7566: or rcx, rax
    rcx = t73;

    // 0x1429e7569: sete dl
    rdx = t74;

    // 0x1429e756c: mov r10, rdx
    r10 = v4399;

    // 0x1429e7579: mov rdi, r14
    rdi = v2794;

    // 0x1429e757c: xor rdi, rdx
    rdi = v4403;

    // 0x1429e7583: mov rcx, rdi
    rcx = v4414;

    // 0x1429e758a: mov rax, rdi
    rax = v4414;

    // 0x1429e75a1: mov r9, r14
    r9 = v2794;

    // 0x1429e75a4: xor r9, rdi
    r9 = v4450;

    // 0x1429e75ab: mov rcx, r9
    rcx = v4461;

    // 0x1429e75b2: mov rsi, r9
    rsi = v4461;

    // 0x1429e75d4: mov rdi, r14
    rdi = v2794;

    // 0x1429e75de: xor rdi, rdx
    rdi = v4512;

    // 0x1429e75e5: mov rcx, rdi
    rcx = v4534;

    // 0x1429e75ec: mov r9, rdi
    r9 = v4534;

    // 0x1429e762b: mov r8, r10
    r8 = v4621;

    // 0x1429e7632: mov r13, qword ptr [rbp - 0x38]
    r13 = v3020;

    // 0x1429e7639: mov r11, qword ptr [rbp - 0x50]
    r11 = v2796;

    // 0x1429e7650: mov r9, r14
    r9 = v2794;

    // 0x1429e7653: xor r9, rdi
    r9 = v4663;

    // 0x1429e765a: mov rcx, r9
    rcx = v4674;

    // 0x1429e7661: mov r10, r9
    r10 = v4674;

    // 0x1429e769a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2809;

    // 0x1429e76a3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4126;

    // 0x1429e76aa: or rdx, rsi
    rdx = v4744;

    // 0x1429e76be: or rcx, rax
    rcx = v4795;

    // 0x1429e76c1: or rcx, qword ptr [rbp - 0x58]
    rcx = v4808;

    // 0x1429e76c5: or rcx, qword ptr [rbp - 0x18]
    rcx = v4815;

    // 0x1429e76c9: or rcx, rdx
    rcx = v4822;

    // 0x1429e76d3: mov rax, rcx
    rax = v4829;

    // 0x1429e76d6: or rax, qword ptr [rbp - 0x40]
    rax = v4847;

    // 0x1429e76da: or rax, r8
    rax = v4849;

    // 0x1429e76e7: imul rcx, rax
    rcx = v4863;

    // 0x1429e7708: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1429e7713: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1429e772b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1429e7737: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1429e7746: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1429e774e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1429e775d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1429e776c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1429e777b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1429e7794: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2984;

    // 0x1429e77e2: mov r8, r11
    r8 = v4645;

    // 0x1429e77e5: mov r9, qword ptr [rbp - 8]
    r9 = v2792;

    // 0x1429e77f2: sub rsi, rdx
    rsi = v5111;

    // 0x1429e7816: sub rcx, rdx
    rcx = v5158;

    // 0x1429e781c: add rax, rdx
    rax = v5174;

    // 0x1429e7823: sub rcx, rdi
    rcx = v5166;

    // 0x1429e7826: add rax, rdi
    rax = v5182;

    // 0x1429e782d: add rax, rcx
    rax = v5202;

    // 0x1429e7851: imul rdx, qword ptr [rbp - 0x48]
    rdx = t75;

    // 0x1429e7856: lea r11d, [rax + rdx]
    r11 = t76;

    // 0x1429e785a: and r11d, esi
    r11 = t77;

    // 0x1429e785d: mov rcx, rax
    rcx = v5224;

    // 0x1429e786c: mov r15, rdx
    r15 = v5239;

    // 0x1429e7876: shr r15, 0x18
    r15 = t78;

    // 0x1429e7887: seta r10b
    r10 = t79;

    // 0x1429e788b: add r15d, r10d
    r15 = t80;

    // 0x1429e788e: add ecx, r15d
    rcx = t80;

    // 0x1429e7895: mov r12d, ecx
    r12 = t80;

    // 0x1429e7898: shl rcx, 0x18
    rcx = t81;

    // 0x1429e789c: or rcx, r11
    rcx = t82;

    // 0x1429e789f: and r12d, esi
    r12 = t83;

    // 0x1429e78a2: mov r11, rax
    r11 = v5224;

    // 0x1429e78a9: shr rdx, 0x30
    rdx = t84;

    // 0x1429e78b4: add r11d, edx
    r11 = t85;

    // 0x1429e78bc: seta al
    rax = t86;

    // 0x1429e78c8: sete bl
    rbx = t87;

    // 0x1429e78cb: and ebx, r10d
    rbx = t88;

    // 0x1429e78ce: or ebx, eax
    rbx = t89;

    // 0x1429e78d0: add ebx, r11d
    rbx = t90;

    // 0x1429e78d3: shl rbx, 0x30
    rbx = t91;

    // 0x1429e78e1: and rcx, rax
    rcx = t92;

    // 0x1429e78e4: or rcx, rbx
    rcx = t93;

    // 0x1429e7904: mov r12, r8
    r12 = v5091;

    // 0x1429e7914: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5041;

    // 0x1429e791e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2809;

    // 0x1429e7929: sub rax, r13
    rax = v5554;

    // 0x1429e7956: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2818;

    // 0x1429e7961: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2914;

    // 0x1429e7970: sub rbx, rdi
    rbx = v5617;

    // 0x1429e7977: add rdi, rax
    rdi = v5590;

    // 0x1429e798a: sub rax, rbx
    rax = v5664;

    // 0x1429e79c4: mov rdx, r13
    rdx = v5550;

    // 0x1429e79c7: sub r10, r13
    r10 = v5580;

    // 0x1429e79ca: sub r10, r11
    r10 = v5728;

    // 0x1429e79cd: mov rax, qword ptr [rbp - 0x38]
    rax = v3020;

    // 0x1429e79ea: sub rax, rcx
    rax = t94;

    // 0x1429e79f1: imul rax, rsi
    rax = v5769;

    // 0x1429e79f9: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4959;

    // 0x1429e7a03: add r9, rdx
    r9 = v5787;

    // 0x1429e7a06: add r9, r11
    r9 = v5795;

    // 0x1429e7a09: add r9, r10
    r9 = v5803;

    // 0x1429e7a1e: add rdi, rbx
    rdi = v5823;

    // 0x1429e7a21: add rdi, r8
    rdi = v5831;

    // 0x1429e7a38: add rcx, r12
    rcx = v5868;

    // 0x1429e7a4b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5239;

    // 0x1429e7a52: lea r8d, [rax + rdi]
    r8 = t95;

    // 0x1429e7a56: and r8d, edx
    r8 = t96;

    // 0x1429e7a59: mov rdi, rax
    rdi = v5821;

    // 0x1429e7a5c: mov r9, rax
    r9 = v5821;

    // 0x1429e7a79: seta al
    rax = t97;

    // 0x1429e7a7c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5296;

    // 0x1429e7a83: add ecx, eax
    rcx = t98;

    // 0x1429e7a85: add edi, ecx
    rdi = t98;

    // 0x1429e7a87: mov r11, rcx
    r11 = v5972;

    // 0x1429e7a8a: mov ecx, edi
    rcx = t98;

    // 0x1429e7a8c: shl rdi, 0x18
    rdi = t99;

    // 0x1429e7a90: or rdi, r8
    rdi = t100;

    // 0x1429e7a93: mov rdx, rdi
    rdx = v5999;

    // 0x1429e7a96: mov r8, r9
    r8 = v5921;

    // 0x1429e7a9d: add r8d, dword ptr [rbp - 0x90]
    r8 = t101;

    // 0x1429e7aa4: and ecx, r10d
    rcx = t102;

    // 0x1429e7aab: seta dil
    rdi = t103;

    // 0x1429e7ab8: sete cl
    rcx = t104;

    // 0x1429e7abb: and ecx, eax
    rcx = t105;

    // 0x1429e7abd: or ecx, edi
    rcx = t106;

    // 0x1429e7abf: add ecx, r8d
    rcx = t107;

    // 0x1429e7acc: and rdx, rax
    rdx = t108;

    // 0x1429e7acf: shl rcx, 0x30
    rcx = t109;

    // 0x1429e7ad3: or rdx, rcx
    rdx = t110;

    // 0x1429e7ae4: sub rax, rdx
    rax = t111;

    // 0x1429e7ae7: imul rax, rsi
    rax = v6128;

    // 0x1429e7afc: imul rcx, qword ptr [rbp - 0x100]
    rcx = t112;

    // 0x1429e7b04: mov rax, rcx
    rax = v6153;

    // 0x1429e7b07: shr rax, 6
    rax = t113;

    // 0x1429e7b0b: mov rdx, rcx
    rdx = v6153;

    // 0x1429e7b0e: shr rdx, 0xd
    rdx = t114;

    // 0x1429e7b12: mov esi, edx
    rsi = t115;

    // 0x1429e7b14: mov r10, rdx
    r10 = v6168;

    // 0x1429e7b17: xor esi, eax
    rsi = t116;

    // 0x1429e7b19: mov ebx, ecx
    rbx = t117;

    // 0x1429e7b1b: shr ebx, 9
    rbx = t118;

    // 0x1429e7b1e: mov rdi, rcx
    rdi = v6153;

    // 0x1429e7b21: shr rdi, 2
    rdi = t119;

    // 0x1429e7b25: mov r8d, ecx
    r8 = t120;

    // 0x1429e7b28: shr r8d, 0xf
    r8 = t121;

    // 0x1429e7b2c: mov edx, ecx
    rdx = t122;

    // 0x1429e7b2e: mov r9, rcx
    r9 = v6153;

    // 0x1429e7b31: shr edx, 0x16
    rdx = t123;

    // 0x1429e7b34: mov ecx, r8d
    rcx = t121;

    // 0x1429e7b37: xor ecx, edx
    rcx = t124;

    // 0x1429e7b39: xor edx, ebx
    rdx = t125;

    // 0x1429e7b3b: xor ebx, edi
    rbx = t126;

    // 0x1429e7b3d: xor ebx, esi
    rbx = t127;

    // 0x1429e7b3f: xor ecx, ebx
    rcx = t128;

    // 0x1429e7b41: xor eax, edi
    rax = t129;

    // 0x1429e7b47: xor r8d, r10d
    r8 = t130;

    // 0x1429e7b4a: xor r8d, eax
    r8 = t131;

    // 0x1429e7b4d: xor edx, r8d
    rdx = t132;

    // 0x1429e7b50: mov r8, r9
    r8 = v6222;

    // 0x1429e7b53: mov rax, r9
    rax = v6222;

    // 0x1429e7b56: shr rax, 7
    rax = t133;

    // 0x1429e7b5e: xor eax, r8d
    rax = t134;

    // 0x1429e7b61: shl eax, 7
    rax = t135;

    // 0x1429e7b64: xor ecx, eax
    rcx = t136;

    // 0x1429e7b66: xor edx, eax
    rdx = t137;

    // 0x1429e7b68: add ecx, r14d
    rcx = t136;

    // 0x1429e7b70: mov r12d, ecx
    r12 = t136;

    // 0x1429e7b73: sub ecx, edx
    rcx = t136;

    // 0x1429e7b75: mov eax, r8d
    rax = t138;

    // 0x1429e7b78: shr eax, 5
    rax = t139;

    // 0x1429e7b7b: mov edx, r8d
    rdx = t140;

    // 0x1429e7b7e: shr edx, 0xe
    rdx = t141;

    // 0x1429e7b81: xor edx, eax
    rdx = t142;

    // 0x1429e7b83: mov eax, r8d
    rax = t143;

    // 0x1429e7b86: shr eax, 0xc
    rax = t144;

    // 0x1429e7b89: mov esi, r8d
    rsi = t145;

    // 0x1429e7b8c: shr esi, 0x1b
    rsi = t146;

    // 0x1429e7b8f: xor esi, eax
    rsi = t147;

    // 0x1429e7b91: xor esi, edx
    rsi = t148;

    // 0x1429e7b93: mov r11, r9
    r11 = v6222;

    // 0x1429e7b96: shr r11, 0x19
    r11 = t149;

    // 0x1429e7b9a: mov eax, r11d
    rax = t150;

    // 0x1429e7b9d: and eax, 0x1f
    rax = t151;

    // 0x1429e7ba0: mov edx, r8d
    rdx = t152;

    // 0x1429e7ba3: shr edx, 0x12
    rdx = t153;

    // 0x1429e7ba6: and edx, 0x1f
    rdx = t154;

    // 0x1429e7ba9: xor edx, eax
    rdx = t155;

    // 0x1429e7bab: xor edx, esi
    rdx = t156;

    // 0x1429e7bad: mov r13d, r8d
    r13 = t157;

    // 0x1429e7bb0: shr r13d, 0x15
    r13 = t158;

    // 0x1429e7bb4: xor r13d, edx
    r13 = t159;

    // 0x1429e7bb7: mov rax, r9
    rax = v6222;

    // 0x1429e7bba: shr rax, 0xb
    rax = t160;

    // 0x1429e7bc5: xor eax, r10d
    rax = t161;

    // 0x1429e7bc8: mov rdx, r9
    rdx = v6222;

    // 0x1429e7bcb: shr rdx, 0x14
    rdx = t162;

    // 0x1429e7bd6: mov rbx, r9
    rbx = v6222;

    // 0x1429e7bd9: shr rbx, 4
    rbx = t163;

    // 0x1429e7bdd: xor edx, ebx
    rdx = t164;

    // 0x1429e7bdf: xor edx, eax
    rdx = t165;

    // 0x1429e7be1: mov r10d, r8d
    r10 = t166;

    // 0x1429e7be4: shr r10d, 0x11
    r10 = t167;

    // 0x1429e7be8: mov edi, r10d
    rdi = t167;

    // 0x1429e7beb: and edi, 0x3f
    rdi = t168;

    // 0x1429e7bf2: shr r9d, 0x18
    r9 = t169;

    // 0x1429e7bf6: mov esi, r9d
    rsi = t169;

    // 0x1429e7bf9: and esi, 0x3f
    rsi = t170;

    // 0x1429e7bfc: xor esi, edi
    rsi = t171;

    // 0x1429e7bfe: xor esi, edx
    rsi = t172;

    // 0x1429e7c0d: shr r8d, 0x1a
    r8 = t173;

    // 0x1429e7c11: xor esi, r8d
    rsi = t174;

    // 0x1429e7c22: mov edi, r12d
    rdi = t136;

    // 0x1429e7c25: and edi, r15d
    rdi = t175;

    // 0x1429e7c28: and ecx, r15d
    rcx = t176;

    // 0x1429e7c3b: add r14d, r13d
    r14 = t159;

    // 0x1429e7c44: mov eax, edi
    rax = t175;

    // 0x1429e7c46: seta r12b
    r12 = t177;

    // 0x1429e7c53: add r14d, r12d
    r14 = t178;

    // 0x1429e7c56: mov eax, r14d
    rax = t178;

    // 0x1429e7c59: and eax, r15d
    rax = t179;

    // 0x1429e7c62: sub r14d, esi
    r14 = t178;

    // 0x1429e7c65: sub r14d, edi
    r14 = t178;

    // 0x1429e7c68: and r15d, r14d
    r15 = t180;

    // 0x1429e7c6b: shl r14d, 0xc
    r14 = t181;

    // 0x1429e7c6f: or r14d, ecx
    r14 = t182;

    // 0x1429e7c72: xor r8d, r10d
    r8 = t183;

    // 0x1429e7c75: xor r8d, r9d
    r8 = t184;

    // 0x1429e7c78: mov ecx, ebx
    rcx = t185;

    // 0x1429e7c7a: mov r10, qword ptr [rbp - 0x38]
    r10 = v6222;

    // 0x1429e7c7e: xor ecx, r10d
    rcx = t186;

    // 0x1429e7c81: mov rax, qword ptr [rbp - 0x28]
    rax = v6321;

    // 0x1429e7c85: mov r9d, eax
    r9 = t187;

    // 0x1429e7c88: xor r9b, byte ptr [rbp - 0x20]
    r9 = t188;

    // 0x1429e7c8c: xor r9b, cl
    r9 = t189;

    // 0x1429e7c8f: mov ecx, r10d
    rcx = t190;

    // 0x1429e7c92: mov rax, r10
    rax = v6905;

    // 0x1429e7c95: shr ecx, 0x10
    rcx = t191;

    // 0x1429e7c98: shr r10d, 0x17
    r10 = t192;

    // 0x1429e7c9c: xor r10d, ecx
    r10 = t193;

    // 0x1429e7c9f: xor r11b, r10b
    r11 = t194;

    // 0x1429e7ca2: mov r10d, eax
    r10 = t195;

    // 0x1429e7ca5: mov rax, qword ptr [rbp - 0x120]
    rax = v6576;

    // 0x1429e7cac: xor r10d, eax
    r10 = t196;

    // 0x1429e7caf: mov ecx, eax
    rcx = t197;

    // 0x1429e7cb1: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6548;

    // 0x1429e7cb8: xor cl, dl
    rcx = t198;

    // 0x1429e7cba: mov rax, qword ptr [rbp - 0x28]
    rax = v6321;

    // 0x1429e7cbe: xor al, dl
    rax = t199;

    // 0x1429e7cc0: xor al, r10b
    rax = t200;

    // 0x1429e7cc3: xor bl, byte ptr [rbp - 0x20]
    rbx = t201;

    // 0x1429e7cc6: xor bl, al
    rbx = t202;

    // 0x1429e7cc8: and r11b, 0x7f
    r11 = t203;

    // 0x1429e7ccc: shl bl, 7
    rbx = t204;

    // 0x1429e7ccf: or bl, r11b
    rbx = t205;

    // 0x1429e7cde: and bl, al
    rbx = t206;

    // 0x1429e7ce0: xor cl, r9b
    rcx = t207;

    // 0x1429e7ce7: and r8b, 0x3f
    r8 = t208;

    // 0x1429e7ceb: shl cl, 6
    rcx = t209;

    // 0x1429e7cee: mov eax, dword ptr [rbp - 0xdc]
    rax = t179;

    // 0x1429e7cfb: seta r9b
    r9 = t210;

    // 0x1429e7cff: add r13d, r12d
    r13 = t211;

    // 0x1429e7d09: sete r11b
    r11 = t212;

    // 0x1429e7d0d: and r12b, r11b
    r12 = t213;

    // 0x1429e7d10: or r12b, r9b
    r12 = t214;

    // 0x1429e7d17: seta r11b
    r11 = t215;

    // 0x1429e7d25: mov rax, qword ptr [rbp - 0x30]
    rax = v5839;

    // 0x1429e7d29: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5876;

    // 0x1429e7d4a: add cl, r8b
    rcx = t216;

    // 0x1429e7d4d: add cl, r10b
    rcx = t216;

    // 0x1429e7d50: add cl, r12b
    rcx = t217;

    // 0x1429e7d53: sub cl, dil
    rcx = t217;

    // 0x1429e7d5b: and r14d, eax
    r14 = t218;

    // 0x1429e7d5e: movzx eax, cl
    rax = t219;

    // 0x1429e7d61: shl eax, 0x18
    rax = t220;

    // 0x1429e7d64: or r14d, eax
    r14 = t221;

    // 0x1429e7d71: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3079;

    // 0x1429e7d75: xor rdx, rax
    rdx = v7272;

    // 0x1429e7d7c: mov rcx, rdx
    rcx = v7283;

    // 0x1429e7d83: mov rsi, rdx
    rsi = v7283;

    // 0x1429e7d8d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6108;

    // 0x1429e7d94: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6136;

    // 0x1429e7dad: mov r9, rsi
    r9 = v7334;

    // 0x1429e7dc1: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2794;

    // 0x1429e7dc8: mov rsi, r12
    rsi = v7356;

    // 0x1429e7dcb: xor rsi, rdx
    rsi = v7354;

    // 0x1429e7dd2: mov rcx, rsi
    rcx = v7367;

    // 0x1429e7dd9: mov rax, rsi
    rax = v7367;

    // 0x1429e7dfb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3781;

    // 0x1429e7e02: xor rdi, rsi
    rdi = t222;

    // 0x1429e7e05: imul rdi, rsi
    rdi = t223;

    // 0x1429e7e09: mov rcx, rdi
    rcx = v7425;

    // 0x1429e7e0c: shr rcx, 0x3c
    rcx = t224;

    // 0x1429e7e10: mov r8, rdi
    r8 = v7425;

    // 0x1429e7e13: shr r8, 0x20
    r8 = t225;

    // 0x1429e7e17: shr r8, cl
    r8 = t226;

    // 0x1429e7e27: xor r8, rdi
    r8 = t227;

    // 0x1429e7e2a: imul r8, rsi
    r8 = t228;

    // 0x1429e7e2e: xor r8, qword ptr [rbp - 0x140]
    r8 = t229;

    // 0x1429e7e35: mov rdi, r8
    rdi = v7475;

    // 0x1429e7e46: mov r13, qword ptr [rbp - 0x10]
    r13 = v2809;

    // 0x1429e7e4a: mov rax, r13
    rax = v7497;

    // 0x1429e7e5b: add rsi, rax
    rsi = v7505;

    // 0x1429e7e66: sub rax, rsi
    rax = v7501;

    // 0x1429e7e69: add rdx, rax
    rdx = v7456;

    // 0x1429e7e71: sub rax, rdx
    rax = v7527;

    // 0x1429e7e7e: add r8, rax
    r8 = v7555;

    // 0x1429e7e86: lea r9, [rax + rdi]
    r9 = v7482;

    // 0x1429e7e8a: sub r9, r8
    r9 = v7569;

    // 0x1429e7e97: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4080;

    // 0x1429e7e9e: mov r14, rdi
    r14 = v7581;

    // 0x1429e7ea1: xor r14, rbx
    r14 = t230;

    // 0x1429e7ea4: imul r14, rbx
    r14 = t231;

    // 0x1429e7ea8: mov rcx, r14
    rcx = v7592;

    // 0x1429e7eab: shr rcx, 0x3c
    rcx = t232;

    // 0x1429e7eaf: mov r15, r14
    r15 = v7592;

    // 0x1429e7eb2: shr r15, 0x20
    r15 = t233;

    // 0x1429e7eb6: shr r15, cl
    r15 = t234;

    // 0x1429e7ec3: add r10, r9
    r10 = t235;

    // 0x1429e7ec6: xor r15, r14
    r15 = t236;

    // 0x1429e7ec9: imul r15, rbx
    r15 = t237;

    // 0x1429e7ecd: xor r15, qword ptr [rbp - 0x138]
    r15 = t238;

    // 0x1429e7ed8: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4126;

    // 0x1429e7ee3: lea rcx, [rax + r15]
    rcx = v7642;

    // 0x1429e7ee7: sub rcx, r8
    rcx = v7666;

    // 0x1429e7eea: sub rcx, r10
    rcx = v7668;

    // 0x1429e7ef7: add r9, rcx
    r9 = t239;

    // 0x1429e7f04: mov r15, r12
    r15 = v7356;

    // 0x1429e7f07: xor r15, r14
    r15 = v7694;

    // 0x1429e7f0e: mov rcx, r15
    rcx = v7705;

    // 0x1429e7f15: mov rbx, r15
    rbx = v7705;

    // 0x1429e7f32: add rbx, rax
    rbx = v7745;

    // 0x1429e7f39: sub rax, r14
    rax = v7547;

    // 0x1429e7f3c: sub rax, r9
    rax = v7766;

    // 0x1429e7f49: add rcx, rax
    rcx = v7782;

    // 0x1429e7f4c: sub rbx, r8
    rbx = v7756;

    // 0x1429e7f4f: sub rbx, r10
    rbx = v7792;

    // 0x1429e7f57: sub rbx, r9
    rbx = v7800;

    // 0x1429e7f5a: sub rbx, rcx
    rbx = v7812;

    // 0x1429e7f80: add rax, qword ptr [rbp - 0x118]
    rax = v4894;

    // 0x1429e7f87: add rax, rsi
    rax = v7854;

    // 0x1429e7f8a: add rax, rdx
    rax = v7862;

    // 0x1429e7f8d: add rax, r14
    rax = v7870;

    // 0x1429e7f90: add rax, r9
    rax = v7878;

    // 0x1429e7f93: add rax, rcx
    rax = v7886;

    // 0x1429e7f96: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4744;

    // 0x1429e7fae: add rax, r10
    rax = v7910;

    // 0x1429e7fb5: mov rax, qword ptr [rbp - 0x50]
    rax = v2796;

    // 0x1429e7fc1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5224;

    // 0x1429e7fd2: mov rax, rdi
    rax = v7581;

    // 0x1429e7fd5: mov rsi, rdi
    rsi = v7581;

    // 0x1429e7fd8: xor rsi, r9
    rsi = t240;

    // 0x1429e7fdb: imul rsi, r9
    rsi = t241;

    // 0x1429e7fdf: mov rcx, rsi
    rcx = v7978;

    // 0x1429e7fe2: shr rcx, 0x3c
    rcx = t242;

    // 0x1429e7fe6: mov r10, rsi
    r10 = v7978;

    // 0x1429e7fe9: shr r10, 0x20
    r10 = t243;

    // 0x1429e7fed: shr r10, cl
    r10 = t244;

    // 0x1429e7ff0: xor r10, rsi
    r10 = t245;

    // 0x1429e7ff3: mov rsi, rdi
    rsi = v7581;

    // 0x1429e8000: xor rax, rbx
    rax = t246;

    // 0x1429e8003: imul rax, rbx
    rax = t247;

    // 0x1429e8007: mov rcx, rax
    rcx = v8025;

    // 0x1429e800a: shr rcx, 0x3c
    rcx = t248;

    // 0x1429e800e: mov r14, rax
    r14 = v8025;

    // 0x1429e8011: shr r14, 0x20
    r14 = t249;

    // 0x1429e8015: shr r14, cl
    r14 = t250;

    // 0x1429e8018: imul r10, r9
    r10 = t251;

    // 0x1429e801c: xor r14, rax
    r14 = t252;

    // 0x1429e801f: imul r14, rbx
    r14 = t253;

    // 0x1429e8023: xor r14, r10
    r14 = t254;

    // 0x1429e8030: xor rcx, r14
    rcx = t255;

    // 0x1429e8033: add rcx, qword ptr [rbp - 8]
    rcx = t256;

    // 0x1429e8041: imul rbx, rcx
    rbx = t257;

    // 0x1429e804f: mov rax, qword ptr [rbp - 0x48]
    rax = v4065;

    // 0x1429e8053: imul r9, rax
    r9 = t258;

    // 0x1429e8057: sub r9, rdx
    r9 = v8103;

    // 0x1429e805e: add rdx, r9
    rdx = v8115;

    // 0x1429e8061: sub rax, rdx
    rax = v8101;

    // 0x1429e8064: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3413;

    // 0x1429e8068: mov r10, rdi
    r10 = v8135;

    // 0x1429e806f: add r9, r10
    r9 = v8139;

    // 0x1429e8075: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3715;

    // 0x1429e8081: sub rax, rcx
    rax = v8127;

    // 0x1429e808e: add r14, rax
    r14 = t259;

    // 0x1429e8091: mov r12, qword ptr [rbp - 0x58]
    r12 = v3950;

    // 0x1429e8099: sub rsi, rdx
    rsi = v8014;

    // 0x1429e809c: sub rsi, r10
    rsi = v8191;

    // 0x1429e809f: sub rsi, r9
    rsi = v8199;

    // 0x1429e80a2: sub rsi, r14
    rsi = v8207;

    // 0x1429e80a9: mov r13, r11
    r13 = v7660;

    // 0x1429e80ac: sub rbx, rdx
    rbx = v8095;

    // 0x1429e80af: sub rbx, r10
    rbx = v8229;

    // 0x1429e80b2: sub rbx, r9
    rbx = v8237;

    // 0x1429e80b5: sub rbx, r14
    rbx = v8245;

    // 0x1429e80b8: sub rbx, rsi
    rbx = v8253;

    // 0x1429e80c5: add r15, rbx
    r15 = t260;

    // 0x1429e80c8: add rcx, rdx
    rcx = v8119;

    // 0x1429e80cb: mov r11, qword ptr [rbp - 0x148]
    r11 = v4933;

    // 0x1429e80d2: sub r11, rdx
    r11 = v8287;

    // 0x1429e80d5: sub r11, r10
    r11 = v8289;

    // 0x1429e80d8: sub r11, r9
    r11 = v8297;

    // 0x1429e80db: sub r11, r14
    r11 = v8305;

    // 0x1429e80e2: sub r11, rsi
    r11 = v8313;

    // 0x1429e80e5: add rcx, rdx
    rcx = v8321;

    // 0x1429e80e8: sub rax, rdx
    rax = v8167;

    // 0x1429e80eb: mov r10, qword ptr [rbp - 0x78]
    r10 = v4621;

    // 0x1429e80f3: add rcx, r15
    rcx = v8349;

    // 0x1429e80f6: sub r11, r15
    r11 = v8323;

    // 0x1429e80f9: sub rax, r15
    rax = v8339;

    // 0x1429e80fc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4782;

    // 0x1429e8104: add rcx, r11
    rcx = v8379;

    // 0x1429e8107: sub rax, r11
    rax = v8369;

    // 0x1429e810a: mov r11, r8
    r11 = v7902;

    // 0x1429e8111: add rax, rcx
    rax = v8383;

    // 0x1429e8114: mov r14, qword ptr [rbp - 0x70]
    r14 = v2673;

    // 0x1429e8118: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7918;

    // 0x1429e812d: mov rax, qword ptr [rbp - 0x150]
    rax = v4907;

    // 0x1429e8134: imul rcx, rax
    rcx = t261;

    // 0x1429e8138: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4987;

    // 0x1429e813f: sub rcx, rsi
    rcx = t262;

    // 0x1429e8142: mov r8, qword ptr [rbp - 0x10]
    r8 = v2809;

    // 0x1429e814a: sub rax, rsi
    rax = t263;

    // 0x1429e814d: sub rax, rcx
    rax = v8463;

    // 0x1429e8154: add rcx, rdi
    rcx = v8479;

    // 0x1429e8157: sub rax, rdi
    rax = v8471;

    // 0x1429e815a: add rsi, rcx
    rsi = v8447;

    // 0x1429e8165: add rsi, rcx
    rsi = v8499;

    // 0x1429e8168: sub rax, rcx
    rax = v8491;

    // 0x1429e816b: mov r9, r12
    r9 = v8185;

    // 0x1429e816e: or r9, rbx
    r9 = v8377;

    // 0x1429e8171: or r13, r10
    r13 = v8347;

    // 0x1429e8178: or r9, r11
    r9 = v8399;

    // 0x1429e817b: or r9, r13
    r9 = v8544;

    // 0x1429e8182: add rax, rsi
    rax = v8519;

    // 0x1429e8189: mov rdi, r14
    rdi = v8413;

    // 0x1429e818c: mov rax, qword ptr [rbp - 0x50]
    rax = v2796;

    // 0x1429e8198: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4920;

    // 0x1429e819f: mov rsi, rdx
    rsi = v8620;

    // 0x1429e81ba: mov rax, qword ptr [rbp - 0x68]
    rax = v3079;

    // 0x1429e81be: mov r15, rax
    r15 = v8642;

    // 0x1429e81c1: xor r15, r14
    r15 = v8640;

    // 0x1429e81c8: mov rcx, r15
    rcx = v8653;

    // 0x1429e81cf: mov rsi, r15
    rsi = v8653;

    // 0x1429e81f8: xor rax, r14
    rax = v8699;

    // 0x1429e81ff: mov rcx, rax
    rcx = v8708;

    // 0x1429e8206: mov r10, rax
    r10 = v8708;

    // 0x1429e8234: mov rsi, rdx
    rsi = v8620;

    // 0x1429e823e: add rsi, rbx
    rsi = v8774;

    // 0x1429e824b: mov r15, r14
    r15 = v8766;

    // 0x1429e8251: mov rdx, qword ptr [rbp - 8]
    rdx = v2792;

    // 0x1429e825c: mov rcx, rdx
    rcx = v8807;

    // 0x1429e826d: mov r13, rcx
    r13 = v8820;

    // 0x1429e828c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3413;

    // 0x1429e8294: add rsi, r15
    rsi = v8788;

    // 0x1429e8297: add r15, rbx
    r15 = v8784;

    // 0x1429e829a: mov rbx, r9
    rbx = v8569;

    // 0x1429e829d: mov r8, qword ptr [rbp - 0x18]
    r8 = v3715;

    // 0x1429e82a1: or rbx, r8
    rbx = v8915;

    // 0x1429e82ab: add r15, rsi
    r15 = v8897;

    // 0x1429e82b2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5224;

    // 0x1429e82b6: mov rbx, rdi
    rbx = v8955;

    // 0x1429e82b9: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4946;

    // 0x1429e82c0: or rbx, rsi
    rbx = v8959;

    // 0x1429e82c3: lea r14, [rdi + rsi]
    r14 = v8959;

    // 0x1429e82c7: mov r15, r14
    r15 = v8968;

    // 0x1429e82cd: mov rbx, rsi
    rbx = v8959;

    // 0x1429e82d0: and rbx, r11
    rbx = t264;

    // 0x1429e82d3: and r15, r11
    r15 = t265;

    // 0x1429e82da: mov r12, rsi
    r12 = v8959;

    // 0x1429e82dd: shr r12, 0x21
    r12 = t266;

    // 0x1429e82e3: or eax, r12d
    rax = t267;

    // 0x1429e82e9: adc edi, r12d
    rdi = t268;

    // 0x1429e82f2: sbb edi, eax
    rdi = t269;

    // 0x1429e82f4: shl rdi, 0x21
    rdi = t270;

    // 0x1429e82f8: or rdi, r14
    rdi = v9063;

    // 0x1429e82fb: mov r12, rdi
    r12 = v9070;

    // 0x1429e8318: sub rsi, rdi
    rsi = t271;

    // 0x1429e831b: mov rax, rsi
    rax = v9098;

    // 0x1429e831e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2809;

    // 0x1429e8326: mov r14, rbx
    r14 = v9090;

    // 0x1429e8352: sub r14, r12
    r14 = t272;

    // 0x1429e8355: sub r14, rax
    r14 = v9175;

    // 0x1429e8358: mov rdx, rcx
    rdx = v8891;

    // 0x1429e835f: add r14, rax
    r14 = v9110;

    // 0x1429e8362: sub rsi, r14
    rsi = v9098;

    // 0x1429e8365: lea rax, [r14 + r12]
    rax = v9077;

    // 0x1429e836c: mov rcx, r8
    rcx = v8915;

    // 0x1429e8373: add rax, r14
    rax = v9213;

    // 0x1429e8376: sub rsi, r14
    rsi = v9205;

    // 0x1429e837d: add rsi, rax
    rsi = v9229;

    // 0x1429e8380: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x1429e8395: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4961;

    // 0x1429e839c: imul rbx, rsi
    rbx = t273;

    // 0x1429e83a0: sub rbx, r12
    rbx = t274;

    // 0x1429e83a7: sub rsi, r12
    rsi = t275;

    // 0x1429e83aa: sub rsi, rbx
    rsi = v9290;

    // 0x1429e83ad: mov rax, rsi
    rax = v9298;

    // 0x1429e83b4: add rbx, rax
    rbx = v9308;

    // 0x1429e83b7: sub rsi, rax
    rsi = v9298;

    // 0x1429e83ba: add r12, rbx
    r12 = v9077;

    // 0x1429e83c0: mov r11, rcx
    r11 = v9223;

    // 0x1429e83c7: add r12, rbx
    r12 = v9328;

    // 0x1429e83ca: sub rsi, rbx
    rsi = v9320;

    // 0x1429e83d1: add rsi, r12
    rsi = v9350;

    // 0x1429e83db: mov rax, qword ptr [rbp - 0x198]
    rax = v3384;

    // 0x1429e83e9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3345;

    // 0x1429e8408: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2794;

    // 0x1429e8413: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4795;

    // 0x1429e841a: or rdi, qword ptr [rbp - 0x58]
    rdi = v9428;

    // 0x1429e841e: or rdi, r11
    rdi = v9430;

    // 0x1429e8424: mov r12, rdi
    r12 = v9444;

    // 0x1429e8435: mov r14, r12
    r14 = v9453;

    // 0x1429e843c: add r14, r15
    r14 = v9424;

    // 0x1429e8451: add rax, r12
    rax = v9473;

    // 0x1429e8458: add rbx, r12
    rbx = v9473;

    // 0x1429e845b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8544;

    // 0x1429e8463: add r14, rax
    r14 = v9505;

    // 0x1429e8466: sub rbx, rax
    rbx = v9495;

    // 0x1429e8469: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4744;

    // 0x1429e8470: mov rax, r13
    rax = v9525;

    // 0x1429e8473: mov r11, qword ptr [rbp - 0x80]
    r11 = v4782;

    // 0x1429e8477: or rax, r11
    rax = v9529;

    // 0x1429e847e: add rbx, r14
    rbx = v9509;

    // 0x1429e84a2: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4974;

    // 0x1429e84a9: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5017;

    // 0x1429e84b0: sub rbx, rcx
    rbx = v9580;

    // 0x1429e84b3: mov r14, rbx
    r14 = v9584;

    // 0x1429e84bb: add rcx, r14
    rcx = v9594;

    // 0x1429e84be: mov rax, r15
    rax = v9572;

    // 0x1429e84ce: mov r12, qword ptr [rbp - 8]
    r12 = v2792;

    // 0x1429e84df: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8820;

    // 0x1429e84fb: sub rax, rcx
    rax = v9675;

    // 0x1429e8503: add rcx, rax
    rcx = v9687;

    // 0x1429e8506: add rax, r14
    rax = v9594;

    // 0x1429e8509: sub rbx, rax
    rbx = v9584;

    // 0x1429e8514: add rcx, rax
    rcx = v9723;

    // 0x1429e8517: sub rbx, rax
    rbx = v9707;

    // 0x1429e851e: add rbx, rcx
    rbx = v9727;

    // 0x1429e8528: mov rax, qword ptr [rbp - 0x188]
    rax = v4879;

    // 0x1429e8544: mov r15, qword ptr [rbp - 0x108]
    r15 = v3781;

    // 0x1429e854b: imul rbx, r15
    rbx = t276;

    // 0x1429e854f: or rdi, rsi
    rdi = v9444;

    // 0x1429e8552: imul rdi, r15
    rdi = v9783;

    // 0x1429e8560: mov r9, rdi
    r9 = v9796;

    // 0x1429e8563: imul r9, r14
    r9 = t277;

    // 0x1429e8567: add r9, rbx
    r9 = t278;

    // 0x1429e856e: imul rbx, r15
    rbx = t279;

    // 0x1429e8572: add rbx, qword ptr [rbp - 0xb8]
    rbx = v9818;

    // 0x1429e8579: imul rdi, rax
    rdi = t280;

    // 0x1429e857d: imul r15, r14
    r15 = t281;

    // 0x1429e8581: add rbx, rdi
    rbx = t282;

    // 0x1429e8584: add r15, rdi
    r15 = t283;

    // 0x1429e858b: add r9, rbx
    r9 = v9808;

    // 0x1429e858e: sub r15, rbx
    r15 = v9846;

    // 0x1429e8595: add r15, r9
    r15 = v9858;

    // 0x1429e85b9: mov rax, r10
    rax = v9908;

    // 0x1429e85c9: mov r9, qword ptr [rbp - 8]
    r9 = v2792;

    // 0x1429e85e4: mov rax, qword ptr [rbp - 0xd0]
    rax = v9400;

    // 0x1429e860e: add r9, qword ptr [rbp - 0xf0]
    r9 = t284;

    // 0x1429e8615: or rax, qword ptr [rbp - 0x78]
    rax = v9983;

    // 0x1429e8619: imul r9, rax
    r9 = v10002;

    // 0x1429e861d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2796;

    // 0x1429e8626: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6222;

    // 0x1429e862a: mov eax, edi
    rax = t285;

    // 0x1429e862c: shr eax, cl
    rax = t286;

    // 0x1429e862e: xor eax, edi
    rax = t287;

    // 0x1429e8638: mov ebx, eax
    rbx = t287;

    // 0x1429e863a: shl ebx, cl
    rbx = t288;

    // 0x1429e863c: add r9, rsi
    r9 = t289;

    // 0x1429e8646: xor ebx, eax
    rbx = t290;

    // 0x1429e8650: mov r9d, ebx
    r9 = t290;

    // 0x1429e8653: shr r9d, cl
    r9 = t291;

    // 0x1429e8656: xor r9d, ebx
    r9 = t292;

    // 0x1429e8668: mov eax, r9d
    rax = t292;

    // 0x1429e866b: shl eax, 0x1e
    rax = t293;

    // 0x1429e8674: shr r9d, cl
    r9 = t294;

    // 0x1429e8677: or r9d, eax
    r9 = t295;

    // 0x1429e8684: imul rsi, r9
    rsi = t296;

    // 0x1429e86a3: mov r14, qword ptr [rbp - 0x100]
    r14 = v5000;

    // 0x1429e86aa: imul r11, r14
    r11 = t297;

    // 0x1429e86ae: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5821;

    // 0x1429e86b5: sub r11, r8
    r11 = v10214;

    // 0x1429e86b8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2809;

    // 0x1429e86c0: add r8, r11
    r8 = v10230;

    // 0x1429e86c3: sub r14, r8
    r14 = v10212;

    // 0x1429e86c6: mov rax, qword ptr [rbp - 0x40]
    rax = v3413;

    // 0x1429e86ea: add r9, rdx
    r9 = v10273;

    // 0x1429e86f5: add r11, rax
    r11 = v10287;

    // 0x1429e86fb: mov r15, qword ptr [rbp - 0x18]
    r15 = v3715;

    // 0x1429e8707: add rax, r8
    rax = v10234;

    // 0x1429e870a: add rax, r11
    rax = v10309;

    // 0x1429e870d: sub rsi, rax
    rsi = v10196;

    // 0x1429e8710: mov r11, qword ptr [rbp - 0x58]
    r11 = v3950;

    // 0x1429e8718: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6222;

    // 0x1429e871c: sub rcx, rax
    rcx = v10345;

    // 0x1429e871f: sub rcx, rsi
    rcx = v10347;

    // 0x1429e8734: xor rdx, qword ptr [rbp - 0x110]
    rdx = t298;

    // 0x1429e873b: sub rdx, rax
    rdx = v10377;

    // 0x1429e8742: sub r14, rbx
    r14 = v10242;

    // 0x1429e8745: add rax, rsi
    rax = v10341;

    // 0x1429e8748: sub rdx, rsi
    rdx = v10384;

    // 0x1429e874b: sub r14, rsi
    r14 = v10394;

    // 0x1429e874e: add rax, rcx
    rax = v10363;

    // 0x1429e8751: sub rdx, rcx
    rdx = v10410;

    // 0x1429e8754: sub r14, rcx
    r14 = v10418;

    // 0x1429e8757: mov r12, qword ptr [rbp - 0x80]
    r12 = v4782;

    // 0x1429e875f: add rax, rdx
    rax = v10452;

    // 0x1429e8762: sub r14, rdx
    r14 = v10442;

    // 0x1429e8765: mov rcx, r14
    rcx = v10464;

    // 0x1429e8768: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4744;

    // 0x1429e8773: add rcx, rax
    rcx = v10456;

    // 0x1429e8776: mov r8, qword ptr [rbp - 0x70]
    r8 = v2673;

    // 0x1429e878b: sub rax, r10
    rax = v10501;

    // 0x1429e8792: mov rbx, r11
    rbx = v10339;

    // 0x1429e8795: add rax, r10
    rax = v10252;

    // 0x1429e8798: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7475;

    // 0x1429e879c: sub rdx, rax
    rdx = v10525;

    // 0x1429e87a9: add rcx, rdx
    rcx = t299;

    // 0x1429e87ac: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4126;

    // 0x1429e87b7: mov r11, qword ptr [rbp - 0x118]
    r11 = v4894;

    // 0x1429e87be: lea rdx, [rcx + r11]
    rdx = v10551;

    // 0x1429e87c2: add rdx, rax
    rdx = v10553;

    // 0x1429e87d2: add rax, r11
    rax = v10551;

    // 0x1429e87d5: add rax, rcx
    rax = v10573;

    // 0x1429e87e5: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4621;

    // 0x1429e87ed: add rcx, rsi
    rcx = v10591;

    // 0x1429e8804: add rax, qword ptr [rbp - 0x20]
    rax = t300;

    // 0x1429e8826: mov r8, qword ptr [rbp - 8]
    r8 = v10258;

    // 0x1429e882a: sub r8, r9
    r8 = v10669;

    // 0x1429e8831: sub r8, r15
    r8 = v10671;

    // 0x1429e883e: lea rcx, [r8 + rax]
    rcx = v10691;

    // 0x1429e884d: sub r8, rcx
    r8 = v10683;

    // 0x1429e885a: add rdx, r8
    rdx = v10715;

    // 0x1429e8861: sub r8, rdx
    r8 = v10707;

    // 0x1429e886e: add rsi, r8
    rsi = v10737;

    // 0x1429e8875: sub r8, rsi
    r8 = v10729;

    // 0x1429e8882: add rax, r8
    rax = v10759;

    // 0x1429e8889: sub r8, rax
    r8 = v10751;

    // 0x1429e8896: add r10, r8
    r10 = v10781;

    // 0x1429e889d: add r13, qword ptr [rbp - 0xf8]
    r13 = v4959;

    // 0x1429e88a4: add r13, r9
    r13 = v10795;

    // 0x1429e88a7: add r13, r15
    r13 = v10803;

    // 0x1429e88aa: add r13, rcx
    r13 = v10811;

    // 0x1429e88ad: add r13, rdx
    r13 = v10819;

    // 0x1429e88b0: add r13, rsi
    r13 = v10827;

    // 0x1429e88b3: add r13, rax
    r13 = v10835;

    // 0x1429e88b6: add r13, r10
    r13 = v10843;

    // 0x1429e88ca: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1429e88d5: pop rbp
    rbp = v2057;

    // 0x1403afb3d: mov rsp, r12
    rsp = v10877;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8405;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8580;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8936;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9249;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9370;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9542;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9747;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9766;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9878;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10080;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10480;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10911;

    // 0x14014ff7b: mov rax, rcx
    rax = v10905;

    // 0x14014ff88: mov r10, rsi
    r10 = v11039;

    // 0x14014ff8b: imul r10, r8
    r10 = t301;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11047;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t302;

    // 0x14014ff96: mov rcx, r10
    rcx = v11047;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t303;

    // 0x14014ff9d: shr rbx, cl
    rbx = t304;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10961;

    // 0x14014ffa3: xor rbx, r10
    rbx = t305;

    // 0x14014ffa6: imul rbx, r8
    rbx = t306;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t307;

    // 0x14014ffb1: or rax, r9
    rax = v10935;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t308;

    // 0x14014ffc9: neg rcx
    rcx = t309;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t310;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t311;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t312;

    // 0x14014fff8: imul rdx, rbx
    rdx = t313;

    // 0x140150003: sub r9, rdx
    r9 = t314;

    // 0x140150006: mov rdx, rax
    rdx = v11103;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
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
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x14049f954: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140145f3f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140145f50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429e7038: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429e7079: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1429e7091: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2809;

    // 0x1429e709f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xea957ae90b0da4fd;

    // 0x1429e70b2: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xea957ae90b0da4fe;

    // 0x1429e70b5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x46;
    *(uint8_t*)0x7fff001fede6 = 0x16;
    *(uint8_t*)0x7fff001fede5 = 0xd;
    *(uint8_t*)0x7fff001fede4 = 0xdc;
    *(uint8_t*)0x7fff001fede3 = 0x85;
    *(uint8_t*)0x7fff001fede2 = 0xb0;
    *(uint8_t*)0x7fff001fede1 = 0x87;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x1429e70c7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1429e70ce: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x1429e70e5: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2984;

    // 0x1429e70f5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8aea30aff36f4d24;

    // 0x1429e70fb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3020;

    // 0x1429e716a: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3079;

    // 0x1429e71b6: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v3124;

    // 0x1429e71d5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x961abf31032804e9;

    // 0x1429e71dc: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3306;

    // 0x1429e71f6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3f8a02569319ac8e;

    // 0x1429e71fd: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v3345;

    // 0x1429e7217: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe76da3e9afc74f7c;

    // 0x1429e721e: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3384;

    // 0x1429e7231: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3413;

    // 0x1429e72c9: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x65;
    *(uint8_t*)0x7fff001fecde = 0x4e;
    *(uint8_t*)0x7fff001fecdd = 0x8b;
    *(uint8_t*)0x7fff001fecdc = 0x43;
    *(uint8_t*)0x7fff001fecdb = 0x5a;
    *(uint8_t*)0x7fff001fecda = 0x34;
    *(uint8_t*)0x7fff001fecd9 = 0x64;
    *(uint64_t*)0x7fff001fecd8 = v3518;

    // 0x1429e7321: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2e71829d0cb2af95;

    // 0x1429e732e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3715;

    // 0x1429e73b2: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t399;
    *(uint8_t*)0x7fff001fed2e = t400;
    *(uint8_t*)0x7fff001fed2d = t401;
    *(uint8_t*)0x7fff001fed2c = t402;
    *(uint8_t*)0x7fff001fed2b = t403;
    *(uint8_t*)0x7fff001fed2a = t404;
    *(uint8_t*)0x7fff001fed29 = t405;
    *(uint64_t*)0x7fff001fed28 = v3781;

    // 0x1429e73db: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t406;
    *(uint8_t*)0x7fff001fecf6 = t407;
    *(uint8_t*)0x7fff001fecf5 = t408;
    *(uint8_t*)0x7fff001fecf4 = t409;
    *(uint8_t*)0x7fff001fecf3 = t410;
    *(uint8_t*)0x7fff001fecf2 = t411;
    *(uint8_t*)0x7fff001fecf1 = t412;
    *(uint64_t*)0x7fff001fecf0 = v3826;

    // 0x1429e73fc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3950;

    // 0x1429e7446: cmp r9, rax
    *(bytes<0>*)<sym> = t413;

    // 0x1429e7454: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t414;
    *(uint8_t*)0x7fff001fedee = t415;
    *(uint8_t*)0x7fff001feded = t416;
    *(uint8_t*)0x7fff001fedec = t417;
    *(uint8_t*)0x7fff001fedeb = t418;
    *(uint8_t*)0x7fff001fedea = t419;
    *(uint8_t*)0x7fff001fede9 = t420;
    *(uint64_t*)0x7fff001fede8 = v4065;

    // 0x1429e7491: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4126;

    // 0x1429e74de: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t421;
    *(uint8_t*)0x7fff001fed06 = t422;
    *(uint8_t*)0x7fff001fed05 = t423;
    *(uint8_t*)0x7fff001fed04 = t424;
    *(uint8_t*)0x7fff001fed03 = t425;
    *(uint8_t*)0x7fff001fed02 = t426;
    *(uint8_t*)0x7fff001fed01 = t427;
    *(uint64_t*)0x7fff001fed00 = v4080;

    // 0x1429e7514: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t428;
    *(uint8_t*)0x7fff001fecfe = t429;
    *(uint8_t*)0x7fff001fecfd = t430;
    *(uint8_t*)0x7fff001fecfc = t431;
    *(uint8_t*)0x7fff001fecfb = t432;
    *(uint8_t*)0x7fff001fecfa = t433;
    *(uint8_t*)0x7fff001fecf9 = t434;
    *(uint64_t*)0x7fff001fecf8 = v4213;

    // 0x1429e75d7: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x1429e760d: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x4a;
    *(uint8_t*)0x7fff001fed0e = 0x1c;
    *(uint8_t*)0x7fff001fed0d = 0x8a;
    *(uint8_t*)0x7fff001fed0c = 0x89;
    *(uint8_t*)0x7fff001fed0b = 0x57;
    *(uint8_t*)0x7fff001fed0a = 0xf9;
    *(uint8_t*)0x7fff001fed09 = 0x72;
    *(uint64_t*)0x7fff001fed08 = v4501;

    // 0x1429e7621: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v2914;

    // 0x1429e762e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4621;

    // 0x1429e7682: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc2ff3c0d548e4fde;

    // 0x1429e7693: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4744;

    // 0x1429e76b0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4782;

    // 0x1429e76b7: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4795;

    // 0x1429e76cc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4829;

    // 0x1429e7701: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4879;

    // 0x1429e770c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xbf;
    *(uint8_t*)0x7fff001fed1e = 0xae;
    *(uint8_t*)0x7fff001fed1d = 0xea;
    *(uint8_t*)0x7fff001fed1c = 0xb8;
    *(uint8_t*)0x7fff001fed1b = 0x87;
    *(uint8_t*)0x7fff001fed1a = 0x70;
    *(uint8_t*)0x7fff001fed19 = 0xd0;
    *(uint64_t*)0x7fff001fed18 = v4894;

    // 0x1429e7718: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t435;
    *(uint8_t*)0x7fff001fece6 = t436;
    *(uint8_t*)0x7fff001fece5 = t437;
    *(uint8_t*)0x7fff001fece4 = t438;
    *(uint8_t*)0x7fff001fece3 = t439;
    *(uint8_t*)0x7fff001fece2 = t440;
    *(uint8_t*)0x7fff001fece1 = t441;
    *(uint64_t*)0x7fff001fece0 = v4907;

    // 0x1429e7724: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v4920;

    // 0x1429e7730: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t442;
    *(uint8_t*)0x7fff001fecee = t443;
    *(uint8_t*)0x7fff001feced = t444;
    *(uint8_t*)0x7fff001fecec = t445;
    *(uint8_t*)0x7fff001feceb = t446;
    *(uint8_t*)0x7fff001fecea = t447;
    *(uint8_t*)0x7fff001fece9 = t448;
    *(uint64_t*)0x7fff001fece8 = v4933;

    // 0x1429e773f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t449;
    *(uint8_t*)0x7fff001fecce = t450;
    *(uint8_t*)0x7fff001feccd = t451;
    *(uint8_t*)0x7fff001feccc = t452;
    *(uint8_t*)0x7fff001feccb = t453;
    *(uint8_t*)0x7fff001fecca = t454;
    *(uint8_t*)0x7fff001fecc9 = t455;
    *(uint64_t*)0x7fff001fecc8 = v4946;

    // 0x1429e7756: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t456;
    *(uint8_t*)0x7fff001fecc6 = t457;
    *(uint8_t*)0x7fff001fecc5 = t458;
    *(uint8_t*)0x7fff001fecc4 = t459;
    *(uint8_t*)0x7fff001fecc3 = t460;
    *(uint8_t*)0x7fff001fecc2 = t461;
    *(uint8_t*)0x7fff001fecc1 = t462;
    *(uint64_t*)0x7fff001fecc0 = v4961;

    // 0x1429e7765: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t463;
    *(uint8_t*)0x7fff001fed26 = t464;
    *(uint8_t*)0x7fff001fed25 = t465;
    *(uint8_t*)0x7fff001fed24 = t466;
    *(uint8_t*)0x7fff001fed23 = t467;
    *(uint8_t*)0x7fff001fed22 = t468;
    *(uint8_t*)0x7fff001fed21 = t469;
    *(uint64_t*)0x7fff001fed20 = v4974;

    // 0x1429e7774: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t470;
    *(uint8_t*)0x7fff001fed46 = t471;
    *(uint8_t*)0x7fff001fed45 = t472;
    *(uint8_t*)0x7fff001fed44 = t473;
    *(uint8_t*)0x7fff001fed43 = t474;
    *(uint8_t*)0x7fff001fed42 = t475;
    *(uint8_t*)0x7fff001fed41 = t476;
    *(uint64_t*)0x7fff001fed40 = v4987;

    // 0x1429e7783: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t477;
    *(uint8_t*)0x7fff001fed36 = t478;
    *(uint8_t*)0x7fff001fed35 = t479;
    *(uint8_t*)0x7fff001fed34 = t480;
    *(uint8_t*)0x7fff001fed33 = t481;
    *(uint8_t*)0x7fff001fed32 = t482;
    *(uint8_t*)0x7fff001fed31 = t483;
    *(uint64_t*)0x7fff001fed30 = v5000;

    // 0x1429e779c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5017;

    // 0x1429e77ba: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5041;

    // 0x1429e7809: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v4959;

    // 0x1429e7856: lea r11d, [rax + rdx]
    *(bytes<0>*)<sym> = t484;

    // 0x1429e785a: and r11d, esi
    *(bytes<0>*)<sym> = t485;

    // 0x1429e7860: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5224;

    // 0x1429e786f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t486;
    *(uint8_t*)0x7fff001fedae = t487;
    *(uint8_t*)0x7fff001fedad = t488;
    *(uint8_t*)0x7fff001fedac = t489;
    *(uint8_t*)0x7fff001fedab = t490;
    *(uint8_t*)0x7fff001fedaa = t491;
    *(uint8_t*)0x7fff001feda9 = t492;
    *(uint64_t*)0x7fff001feda8 = v5239;

    // 0x1429e787a: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t493;
    *(uint8_t*)0x7fff001fed9e = t494;
    *(uint8_t*)0x7fff001fed9d = t495;
    *(uint8_t*)0x7fff001fed9c = t496;
    *(uint8_t*)0x7fff001fed9b = t497;
    *(uint8_t*)0x7fff001fed9a = t498;
    *(uint8_t*)0x7fff001fed99 = t499;
    *(uint64_t*)0x7fff001fed98 = v5296;

    // 0x1429e7884: cmp edi, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1429e788b: add r15d, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x1429e7891: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1429e789f: and r12d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x1429e78ad: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t503;
    *(uint8_t*)0x7fff001feda6 = t504;
    *(uint8_t*)0x7fff001feda5 = t505;
    *(uint8_t*)0x7fff001feda4 = t506;
    *(uint8_t*)0x7fff001feda3 = t507;
    *(uint8_t*)0x7fff001feda2 = t508;
    *(uint8_t*)0x7fff001feda1 = t509;
    *(uint64_t*)0x7fff001feda0 = v5392;

    // 0x1429e78b4: add r11d, edx
    *(bytes<0>*)<sym> = t510;

    // 0x1429e78b9: cmp ebx, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x1429e78c1: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t502;

    // 0x1429e78cb: and ebx, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x1429e78ce: or ebx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1429e78d0: add ebx, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x1429e7a24: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5839;

    // 0x1429e7a3b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x14;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v5876;

    // 0x1429e7a52: lea r8d, [rax + rdi]
    *(bytes<0>*)<sym> = t515;

    // 0x1429e7a56: and r8d, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1429e7a5f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5821;

    // 0x1429e7a76: cmp ecx, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x1429e7a83: add ecx, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1429e7a9d: add r8d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t510;

    // 0x1429e7aa4: and ecx, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x1429e7aa9: cmp ebx, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1429e7ab1: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t519;

    // 0x1429e7abb: and ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1429e7abd: or ecx, edi
    *(bytes<0>*)<sym> = t522;

    // 0x1429e7abf: add ecx, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x1429e7ad6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t524;
    *(uint8_t*)0x7fff001fed9e = t525;
    *(uint8_t*)0x7fff001fed9d = t526;
    *(uint8_t*)0x7fff001fed9c = t527;
    *(uint8_t*)0x7fff001fed9b = t528;
    *(uint8_t*)0x7fff001fed9a = t529;
    *(uint8_t*)0x7fff001fed99 = t530;
    *(uint64_t*)0x7fff001fed98 = v6108;

    // 0x1429e7aeb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t531;
    *(uint8_t*)0x7fff001feda6 = t532;
    *(uint8_t*)0x7fff001feda5 = t533;
    *(uint8_t*)0x7fff001feda4 = t534;
    *(uint8_t*)0x7fff001feda3 = t535;
    *(uint8_t*)0x7fff001feda2 = t536;
    *(uint8_t*)0x7fff001feda1 = t537;
    *(uint64_t*)0x7fff001feda0 = v6136;

    // 0x1429e7b12: mov esi, edx
    *(bytes<0>*)<sym> = t538;

    // 0x1429e7b17: xor esi, eax
    *(bytes<0>*)<sym> = t539;

    // 0x1429e7b19: mov ebx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x1429e7b1b: shr ebx, 9
    *(bytes<0>*)<sym> = t541;

    // 0x1429e7b25: mov r8d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x1429e7b28: shr r8d, 0xf
    *(bytes<0>*)<sym> = t542;

    // 0x1429e7b2c: mov edx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x1429e7b31: shr edx, 0x16
    *(bytes<0>*)<sym> = t543;

    // 0x1429e7b37: xor ecx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x1429e7b39: xor edx, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1429e7b3b: xor ebx, edi
    *(bytes<0>*)<sym> = t546;

    // 0x1429e7b3d: xor ebx, esi
    *(bytes<0>*)<sym> = t547;

    // 0x1429e7b3f: xor ecx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1429e7b41: xor eax, edi
    *(bytes<0>*)<sym> = t549;

    // 0x1429e7b43: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t550;
    *(uint8_t*)0x7fff001fee16 = t551;
    *(uint8_t*)0x7fff001fee15 = t552;
    *(uint8_t*)0x7fff001fee14 = t553;
    *(uint8_t*)0x7fff001fee13 = t554;
    *(uint8_t*)0x7fff001fee12 = t555;
    *(uint8_t*)0x7fff001fee11 = t556;
    *(uint64_t*)0x7fff001fee10 = v6178;

    // 0x1429e7b47: xor r8d, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x1429e7b4a: xor r8d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1429e7b4d: xor edx, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x1429e7b5a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t560;
    *(uint8_t*)0x7fff001fee0e = t561;
    *(uint8_t*)0x7fff001fee0d = t562;
    *(uint8_t*)0x7fff001fee0c = t563;
    *(uint8_t*)0x7fff001fee0b = t564;
    *(uint8_t*)0x7fff001fee0a = t565;
    *(uint8_t*)0x7fff001fee09 = t566;
    *(uint64_t*)0x7fff001fee08 = v6321;

    // 0x1429e7b5e: xor eax, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x1429e7b61: shl eax, 7
    *(bytes<0>*)<sym> = t568;

    // 0x1429e7b64: xor ecx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x1429e7b66: xor edx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x1429e7b75: mov eax, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1429e7b78: shr eax, 5
    *(bytes<0>*)<sym> = t572;

    // 0x1429e7b7b: mov edx, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1429e7b7e: shr edx, 0xe
    *(bytes<0>*)<sym> = t573;

    // 0x1429e7b81: xor edx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x1429e7b83: mov eax, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1429e7b86: shr eax, 0xc
    *(bytes<0>*)<sym> = t575;

    // 0x1429e7b89: mov esi, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1429e7b8c: shr esi, 0x1b
    *(bytes<0>*)<sym> = t576;

    // 0x1429e7b8f: xor esi, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1429e7b91: xor esi, edx
    *(bytes<0>*)<sym> = t578;

    // 0x1429e7b9a: mov eax, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x1429e7b9d: and eax, 0x1f
    *(bytes<0>*)<sym> = t580;

    // 0x1429e7ba0: mov edx, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1429e7ba3: shr edx, 0x12
    *(bytes<0>*)<sym> = t581;

    // 0x1429e7ba6: and edx, 0x1f
    *(bytes<0>*)<sym> = t582;

    // 0x1429e7ba9: xor edx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1429e7bab: xor edx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x1429e7bad: mov r13d, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1429e7bb0: shr r13d, 0x15
    *(bytes<0>*)<sym> = t585;

    // 0x1429e7bb4: xor r13d, edx
    *(bytes<0>*)<sym> = t586;

    // 0x1429e7bbe: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t587;
    *(uint8_t*)0x7fff001fedae = t588;
    *(uint8_t*)0x7fff001fedad = t589;
    *(uint8_t*)0x7fff001fedac = t590;
    *(uint8_t*)0x7fff001fedab = t591;
    *(uint8_t*)0x7fff001fedaa = t592;
    *(uint8_t*)0x7fff001feda9 = t593;
    *(uint64_t*)0x7fff001feda8 = v6548;

    // 0x1429e7bc5: xor eax, r10d
    *(bytes<0>*)<sym> = t594;

    // 0x1429e7bcf: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t595;
    *(uint8_t*)0x7fff001fed16 = t596;
    *(uint8_t*)0x7fff001fed15 = t597;
    *(uint8_t*)0x7fff001fed14 = t598;
    *(uint8_t*)0x7fff001fed13 = t599;
    *(uint8_t*)0x7fff001fed12 = t600;
    *(uint8_t*)0x7fff001fed11 = t601;
    *(uint64_t*)0x7fff001fed10 = v6576;

    // 0x1429e7bdd: xor edx, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x1429e7bdf: xor edx, eax
    *(bytes<0>*)<sym> = t603;

    // 0x1429e7be1: mov r10d, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x1429e7be4: shr r10d, 0x11
    *(bytes<0>*)<sym> = t604;

    // 0x1429e7beb: and edi, 0x3f
    *(bytes<0>*)<sym> = t605;

    // 0x1429e7bee: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t606;
    *(uint8_t*)0x7fff001fedfe = t607;
    *(uint8_t*)0x7fff001fedfd = t608;
    *(uint8_t*)0x7fff001fedfc = t609;
    *(uint8_t*)0x7fff001fedfb = t610;
    *(uint8_t*)0x7fff001fedfa = t611;
    *(uint8_t*)0x7fff001fedf9 = t612;
    *(uint64_t*)0x7fff001fedf8 = v6222;

    // 0x1429e7bf2: shr r9d, 0x18
    *(bytes<0>*)<sym> = t613;

    // 0x1429e7bf9: and esi, 0x3f
    *(bytes<0>*)<sym> = t614;

    // 0x1429e7bfc: xor esi, edi
    *(bytes<0>*)<sym> = t615;

    // 0x1429e7bfe: xor esi, edx
    *(bytes<0>*)<sym> = t616;

    // 0x1429e7c00: mov dword ptr [rbp - 0xe0], r14d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1429e7c0d: shr r8d, 0x1a
    *(bytes<0>*)<sym> = t617;

    // 0x1429e7c11: xor esi, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x1429e7c25: and edi, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x1429e7c28: and ecx, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x1429e7c35: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1429e7c41: cmp dx, di
    *(bytes<0>*)<sym> = t620;

    // 0x1429e7c4c: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e7c53: add r14d, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x1429e7c59: and eax, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x1429e7c5c: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = t623;
    *(uint8_t*)0x7fff001fed56 = t624;
    *(uint8_t*)0x7fff001fed55 = t625;
    *(uint8_t*)0x7fff001fed54 = t626;
    *(uint32_t*)0x7fff001fed54 = v6831;

    // 0x1429e7c68: and r15d, r14d
    *(bytes<0>*)<sym> = t627;

    // 0x1429e7c6b: shl r14d, 0xc
    *(bytes<0>*)<sym> = t628;

    // 0x1429e7c6f: or r14d, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x1429e7c72: xor r8d, r10d
    *(bytes<0>*)<sym> = t630;

    // 0x1429e7c75: xor r8d, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x1429e7c78: mov ecx, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x1429e7c7e: xor ecx, r10d
    *(bytes<0>*)<sym> = t633;

    // 0x1429e7c85: mov r9d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1429e7c8f: mov ecx, r10d
    *(bytes<0>*)<sym> = t635;

    // 0x1429e7c95: shr ecx, 0x10
    *(bytes<0>*)<sym> = t636;

    // 0x1429e7c98: shr r10d, 0x17
    *(bytes<0>*)<sym> = t637;

    // 0x1429e7c9c: xor r10d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x1429e7ca2: mov r10d, eax
    *(bytes<0>*)<sym> = t639;

    // 0x1429e7cac: xor r10d, eax
    *(bytes<0>*)<sym> = t640;

    // 0x1429e7caf: mov ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x1429e7cf4: cmp word ptr [rbp - 0xe4], ax
    *(bytes<0>*)<sym> = t642;

    // 0x1429e7cff: add r13d, r12d
    *(bytes<0>*)<sym> = t621;

    // 0x1429e7d02: test r13d, 0xfff
    *(bytes<0>*)<sym> = t643;

    // 0x1429e7d13: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e7d30: mov qword ptr [r9 + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7150;

    // 0x1429e7d38: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429e7d5b: and r14d, eax
    *(bytes<0>*)<sym> = t644;

    // 0x1429e7d5e: movzx eax, cl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1429e7d61: shl eax, 0x18
    *(bytes<0>*)<sym> = t647;

    // 0x1429e7d64: or r14d, eax
    *(bytes<0>*)<sym> = t648;

    // 0x1429e7d9b: mov dword ptr [rdi + rcx], r14d
    *(uint8_t*)0x7fff001fed5b = t649;
    *(uint8_t*)0x7fff001fed5a = t650;
    *(uint8_t*)0x7fff001fed59 = t651;
    *(uint8_t*)0x7fff001fed58 = t652;
    *(uint32_t*)0x7fff001fed58 = v7264;

    // 0x1429e7db0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xa7;
    *(uint8_t*)0x7fff001fed8e = 0xa4;
    *(uint8_t*)0x7fff001fed8d = 0x85;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0x12;
    *(uint8_t*)0x7fff001fed8a = 0x9e;
    *(uint8_t*)0x7fff001fed89 = 0x53;
    *(uint64_t*)0x7fff001fed88 = v7334;

    // 0x1429e7e38: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t653;
    *(uint8_t*)0x7fff001fee0e = t654;
    *(uint8_t*)0x7fff001fee0d = t655;
    *(uint8_t*)0x7fff001fee0c = t656;
    *(uint8_t*)0x7fff001fee0b = t657;
    *(uint8_t*)0x7fff001fee0a = t658;
    *(uint8_t*)0x7fff001fee09 = t659;
    *(uint64_t*)0x7fff001fee08 = v7475;

    // 0x1429e7ed4: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t660;
    *(uint8_t*)0x7fff001fee16 = t661;
    *(uint8_t*)0x7fff001fee15 = t662;
    *(uint8_t*)0x7fff001fee14 = t663;
    *(uint8_t*)0x7fff001fee13 = t664;
    *(uint8_t*)0x7fff001fee12 = t665;
    *(uint8_t*)0x7fff001fee11 = t666;
    *(uint64_t*)0x7fff001fee10 = v7642;

    // 0x1429e7fb1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x53;
    *(uint8_t*)0x7fff001fee06 = 0xaa;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x26;
    *(uint8_t*)0x7fff001fee03 = 0xcf;
    *(uint8_t*)0x7fff001fee02 = 0x82;
    *(uint8_t*)0x7fff001fee01 = 0x74;
    *(uint64_t*)0x7fff001fee00 = v7918;

    // 0x1429e811c: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = 0x53;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0x8;
    *(uint8_t*)0x7fff001fee44 = 0x26;
    *(uint8_t*)0x7fff001fee43 = 0xcf;
    *(uint8_t*)0x7fff001fee42 = 0x82;
    *(uint8_t*)0x7fff001fee41 = 0x74;
    *(uint64_t*)0x7fff001fee40 = v8415;

    // 0x1429e811f: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8405;

    // 0x1429e8174: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8544;

    // 0x1429e8185: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t667;
    *(uint8_t*)0x7fff001fee76 = t668;
    *(uint8_t*)0x7fff001fee75 = t669;
    *(uint8_t*)0x7fff001fee74 = t670;
    *(uint8_t*)0x7fff001fee73 = t671;
    *(uint8_t*)0x7fff001fee72 = t672;
    *(uint8_t*)0x7fff001fee71 = t673;
    *(uint64_t*)0x7fff001fee70 = v8580;

    // 0x1429e8267: cmp r12, r15
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1429e8270: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3f;
    *(uint64_t*)0x7fff001fedc8 = v8820;

    // 0x1429e82ae: mov qword ptr [rdi + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8936;

    // 0x1429e82e3: or eax, r12d
    *(bytes<0>*)<sym> = t674;

    // 0x1429e82e6: cmp r15, rbx
    *(bytes<0>*)<sym> = t675;

    // 0x1429e82e9: adc edi, r12d
    *(bytes<0>*)<sym> = t676;

    // 0x1429e82ef: cmp r15, r14
    *(bytes<0>*)<sym> = v8989;

    // 0x1429e82f2: sbb edi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1429e8337: cmp r15, r14
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x1429e8384: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t678;
    *(uint8_t*)0x7fff001feece = t679;
    *(uint8_t*)0x7fff001feecd = t680;
    *(uint8_t*)0x7fff001feecc = t681;
    *(uint8_t*)0x7fff001feecb = t682;
    *(uint8_t*)0x7fff001feeca = t683;
    *(uint8_t*)0x7fff001feec9 = t684;
    *(uint64_t*)0x7fff001feec8 = v9249;

    // 0x1429e83d4: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t685;
    *(uint8_t*)0x7fff001fef2e = t686;
    *(uint8_t*)0x7fff001fef2d = t687;
    *(uint8_t*)0x7fff001fef2c = t688;
    *(uint8_t*)0x7fff001fef2b = t689;
    *(uint8_t*)0x7fff001fef2a = t690;
    *(uint8_t*)0x7fff001fef29 = t691;
    *(uint64_t*)0x7fff001fef28 = v9370;

    // 0x1429e83f3: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9400;

    // 0x1429e8481: mov qword ptr [r8 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9542;

    // 0x1429e84dc: cmp r12, rax
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1429e8521: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v9747;

    // 0x1429e852f: mov qword ptr [r8 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9766;

    // 0x1429e8598: mov qword ptr [r8 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t692;
    *(uint8_t*)0x7fff001fef96 = t693;
    *(uint8_t*)0x7fff001fef95 = t694;
    *(uint8_t*)0x7fff001fef94 = t695;
    *(uint8_t*)0x7fff001fef93 = t696;
    *(uint8_t*)0x7fff001fef92 = t697;
    *(uint8_t*)0x7fff001fef91 = t698;
    *(uint64_t*)0x7fff001fef90 = v9878;

    // 0x1429e85d7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x1429e862a: mov eax, edi
    *(bytes<0>*)<sym> = t699;

    // 0x1429e862c: shr eax, cl
    *(bytes<0>*)<sym> = t700;

    // 0x1429e862e: xor eax, edi
    *(bytes<0>*)<sym> = t701;

    // 0x1429e863a: shl ebx, cl
    *(bytes<0>*)<sym> = t702;

    // 0x1429e863f: mov qword ptr [r8 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t703;
    *(uint8_t*)0x7fff001fef9e = t704;
    *(uint8_t*)0x7fff001fef9d = t705;
    *(uint8_t*)0x7fff001fef9c = t706;
    *(uint8_t*)0x7fff001fef9b = t707;
    *(uint8_t*)0x7fff001fef9a = t708;
    *(uint8_t*)0x7fff001fef99 = t709;
    *(uint64_t*)0x7fff001fef98 = v10080;

    // 0x1429e8646: xor ebx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x1429e8653: shr r9d, cl
    *(bytes<0>*)<sym> = t711;

    // 0x1429e8656: xor r9d, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1429e866b: shl eax, 0x1e
    *(bytes<0>*)<sym> = t713;

    // 0x1429e8674: shr r9d, cl
    *(bytes<0>*)<sym> = t714;

    // 0x1429e8677: or r9d, eax
    *(bytes<0>*)<sym> = t715;

    // 0x1429e86dc: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10258;

    // 0x1429e877a: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10480;

    // 0x1429e87f0: mov qword ptr [r8 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10605;

    // 0x1429e8808: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t716;
    *(uint8_t*)0x7fff001fefe6 = t717;
    *(uint8_t*)0x7fff001fefe5 = t718;
    *(uint8_t*)0x7fff001fefe4 = t719;
    *(uint8_t*)0x7fff001fefe3 = t720;
    *(uint8_t*)0x7fff001fefe2 = t721;
    *(uint8_t*)0x7fff001fefe1 = t722;
    *(uint64_t*)0x7fff001fefe0 = v10634;

    // 0x1403afb40: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x1403afb45;

    // 0x1403afb4d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x1403afb51;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t723;
    *(uint8_t*)0x7fff001feff6 = t724;
    *(uint8_t*)0x7fff001feff5 = t725;
    *(uint8_t*)0x7fff001feff4 = t726;
    *(uint8_t*)0x7fff001feff3 = t727;
    *(uint8_t*)0x7fff001feff2 = t728;
    *(uint8_t*)0x7fff001feff1 = t729;
    *(uint64_t*)0x7fff001feff0 = v10917;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t730;
    *(uint8_t*)0x7fff001fefee = t731;
    *(uint8_t*)0x7fff001fefed = t732;
    *(uint8_t*)0x7fff001fefec = t733;
    *(uint8_t*)0x7fff001fefeb = t734;
    *(uint8_t*)0x7fff001fefea = t735;
    *(uint8_t*)0x7fff001fefe9 = t736;
    *(uint64_t*)0x7fff001fefe8 = v10925;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t737;
    *(uint8_t*)0x7fff001fefe6 = t738;
    *(uint8_t*)0x7fff001fefe5 = t739;
    *(uint8_t*)0x7fff001fefe4 = t740;
    *(uint8_t*)0x7fff001fefe3 = t741;
    *(uint8_t*)0x7fff001fefe2 = t742;
    *(uint8_t*)0x7fff001fefe1 = t743;
    *(uint64_t*)0x7fff001fefe0 = v10957;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t744;
    *(uint8_t*)0x7fff001fefde = t745;
    *(uint8_t*)0x7fff001fefdd = t746;
    *(uint8_t*)0x7fff001fefdc = t747;
    *(uint8_t*)0x7fff001fefdb = t748;
    *(uint8_t*)0x7fff001fefda = t749;
    *(uint8_t*)0x7fff001fefd9 = t750;
    *(uint64_t*)0x7fff001fefd8 = v10955;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;
```
