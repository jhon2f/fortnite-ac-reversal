# Devirtualized pseudocode — chain driver_14048a2a1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048a2a1` |
| seed | `0x94829c24656540e` |
| insns_emulated | `3704` |
| expected_insns | `1041` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc639994abd06d59` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 968 |
| raw mem_writes | 6443 |
| stmts after lifting | 2293 |
| constant-only writes before fold | 1202 |
| constant-only writes after fold  | 1202 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xc639994abd05907
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc639994abd06d5b
```

## CSE common sub-expressions

```
    t1 = (v2908 - v2906)
    t2 = (v2941 - v2846)
    t3 = (v3044 - v2980)
    t4 = (v3060 + v3052)
    t5 = (v3811 ^ v3809)
    t6 = (v3815 * v3809)
    t7 = (v3826 >> 0x3c)
    t8 = (v3835 >> 0x20)
    t9 = (v3837 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
   t10 = (v3844 ^ v3822)
   t11 = (v3851 * v3809)
   t12 = (v3864 ^ v3862)
   t13 = (v3866 * v3862)
   t14 = (v3877 >> 0x3c)
   t15 = (v3886 >> 0x20)
   t16 = (v3888 >> (zext<64>(extract<7:0>(v3879)) & 0x3f))
   t17 = (v3895 ^ v3873)
   t18 = (v3902 * v3862)
   t19 = (v3858 ^ v3909)
   t20 = concat(0x0, ((v3935 == 1) ? 0x1 : 0x0))
   t21 = (v3956 ^ v3954)
   t22 = (v3969 * v3954)
   t23 = (v3980 >> 0x3c)
   t24 = (v3989 >> 0x20)
   t25 = (v3991 >> (zext<64>(extract<7:0>(v3982)) & 0x3f))
   t26 = (v3998 ^ v3976)
   t27 = (v4005 * v3954)
   t28 = (v4012 ^ v3909)
   t29 = (v4023 ^ v4016)
   t30 = (v4049 ^ v4047)
   t31 = (v4051 * v4047)
   t32 = (v4062 >> 0x3c)
   t33 = (v4071 >> 0x20)
   t34 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t35 = (v4080 ^ v4058)
   t36 = (v4087 * v4047)
   t37 = (v4094 ^ v3909)
   t38 = (v4105 ^ v4098)
   t39 = concat(0x0, ((v4112 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v4167)
   t41 = zext<?>(v4170)
   t42 = (v4178 >> 0x1d)
   t43 = concat(0x0, (((~(v4216) & ~(v4220)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4224)
   t45 = zext<?>(v4233)
   t46 = zext<?>(v4242)
   t47 = (v4234 << 0x1d)
   t48 = (v4171 | v4250)
   t49 = (v4264 >> 0x3a)
   t50 = concat(0x0, (0x12 + extract<7:0>(v4266)))
   t51 = concat(0x9f010, (((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0))
   t52 = concat(extract<63:8>(v4243), ((v4303 == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, ((((~(v4216) & ~(v4220)) == 1) ? 0x1 : 0x0) & ((v4303 == 1) ? 0x1 : 0x0)))
   t54 = concat(0x0, (((((~(v4216) & ~(v4220)) == 1) ? 0x1 : 0x0) & ((v4303 == 1) ? 0x1 : 0x0)) | (((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0)))
   t55 = concat(0x0, ((((((~(v4216) & ~(v4220)) == 1) ? 0x1 : 0x0) & ((v4303 == 1) ? 0x1 : 0x0)) | (((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0)) + (0x12 + extract<7:0>(v4266))))
   t56 = (v4329 & v4257)
   t57 = zext<?>(v4339)
   t58 = (v4340 << 0x3a)
   t59 = (v4331 | v4342)
   t60 = (v4358 ^ v4356)
   t61 = (v4360 * v4356)
   t62 = (v4371 >> 0x3c)
   t63 = (v4380 >> 0x20)
   t64 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t65 = (v4389 ^ v4367)
   t66 = (v4405 ^ v4403)
   t67 = (v4407 * v4403)
   t68 = (v4418 >> 0x3c)
   t69 = (v4427 >> 0x20)
   t70 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t71 = (v4396 * v4356)
   t72 = (v4436 ^ v4414)
   t73 = (v4447 * v4403)
   t74 = (v4454 ^ v4443)
   t75 = concat(0x0, ((v4480 == 1) ? 0x1 : 0x0))
   t76 = (v4493 ^ v4491)
   t77 = (v4495 * v4491)
   t78 = (v4506 >> 0x3c)
   t79 = (v4515 >> 0x20)
   t80 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t81 = (v4524 ^ v4502)
   t82 = (v4531 * v4491)
   t83 = (v4538 ^ v4443)
   t84 = (v4565 ^ v4563)
   t85 = (v4567 * v4563)
   t86 = (v4578 >> 0x3c)
   t87 = (v4587 >> 0x20)
   t88 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t89 = (v4596 ^ v4574)
   t90 = (v4603 * v4563)
   t91 = (v4610 ^ v4443)
   t92 = concat(0x0, ((v4636 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((v4112 == 0) ? 0x1 : 0x0) | ((v4030 == 0) ? 0x1 : 0x0)))
   t94 = concat(0x0, ((((v4112 == 0) ? 0x1 : 0x0) | ((v4030 == 0) ? 0x1 : 0x0)) | ((v3935 == 0) ? 0x1 : 0x0)))
   t95 = zext<?>(v5003)
   t96 = zext<?>(v5008)
   t97 = zext<?>(v5016)
   t98 = concat(0x0, (((v4636 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)))
   t99 = concat(0x0, ((((v4636 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)) & 0x1))
  t100 = zext<?>(v5071)
  t101 = zext<?>(v5074)
  t102 = zext<?>(v5082)
  t103 = (v5092 * v5090)
  t104 = extract<127:64>((zext<?>(v5092) * 0xdc68d1c8cc254b5e))
  t105 = (v5103 * v5083)
  t106 = (v5101 + v5105)
  t107 = (v5117 * v5083)
  t108 = (v5125 * v5123)
  t109 = extract<127:64>((zext<?>(v5125) * 0x6ddfdf4f1b16ddbc))
  t110 = (v5128 + v5119)
  t111 = (v5132 + v5142)
  t112 = ((v5163 + v5134) + zext<?>(v5146))
  t113 = (v5184 + v5099)
  t114 = ((v5205 + v5109) + zext<?>(v5188))
  t115 = (v4349 ^ v5648)
  t116 = (v5650 * v5648)
  t117 = (v5661 >> 0x3c)
  t118 = (v5670 >> 0x20)
  t119 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
  t120 = (v5679 ^ v5657)
  t121 = (v5686 * v5648)
  t122 = (v5693 ^ v4443)
  t123 = concat(0x9a263134c49a34, ((v4030 == 0) ? 0x1 : 0x0))
  t124 = concat(0x9a263134c49a34, (((v4030 == 0) ? 0x1 : 0x0) | ((v3935 == 0) ? 0x1 : 0x0)))
  t125 = concat(0x9a263134c49a34, ((((v4030 == 0) ? 0x1 : 0x0) | ((v3935 == 0) ? 0x1 : 0x0)) | ((v4112 == 0) ? 0x1 : 0x0)))
  t126 = zext<?>(v5733)
  t127 = concat(extract<63:8>(v5734), (((v4480 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)))
  t128 = zext<?>(v5744)
  t129 = zext<?>(v5749)
  t130 = concat(extract<63:8>(v5734), ((((v4480 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)) & 0x1))
  t131 = zext<?>(v5778)
  t132 = zext<?>(v5783)
  t133 = (v5836 * v5757)
  t134 = -(v5857)
  t135 = (v5869 + v5861)
  t136 = (v5871 + v5704)
  t137 = (v5879 * v5784)
  t138 = (v5891 - v5887)
  t139 = (v5901 + v5893)
  t140 = (v5893 - v5911)
  t141 = (v5936 + v5928)
  t142 = (v5958 + v5950)
  t143 = (v5861 + v6019)
  t144 = (v6099 - v5887)
  t145 = (v6107 - v5911)
  t146 = (v6123 - v6095)
  t147 = (v6139 + v6131)
  t148 = (v5857 + v6164)
  t149 = (v6183 + v5887)
  t150 = (v6191 + v5911)
  t151 = (v6207 + v6095)
  t152 = (v6223 + v6215)
  t153 = (v6262 - v6258)
  t154 = (v6312 | v6291)
  t155 = (v6293 + v6291)
  t156 = (v6321 - v6314)
  t157 = (v6340 + v6333)
  t158 = zext<?>(v6352)
  t159 = (v6342 - v6353)
  t160 = (v6264 >> 0x2a)
  t161 = zext<?>(v6399)
  t162 = (v6434 - v6379)
  t163 = (v6453 * v5750)
  t164 = (v6461 + v6379)
  t165 = (v6473 - v6465)
  t166 = (v6483 * v6475)
  t167 = (v6491 & v6489)
  t168 = (v6323 & v6489)
  t169 = (v6350 & v6489)
  t170 = (v6360 & v6489)
  t171 = (v6291 >> 0x2a)
  t172 = concat(0x0, (((~(v6548) & ~(v6552)) == 1) ? 0x1 : 0x0))
  t173 = (v6558 + v6556)
  t174 = zext<?>(v6626)
  t175 = concat(0x0, (((~(v6645) & ~(v6649)) == 1) ? 0x1 : 0x0))
  t176 = (v6362 & v6489)
  t177 = zext<?>(v6668)
  t178 = zext<?>(v6677)
  t179 = zext<?>(v6694)
  t180 = zext<?>(v6703)
  t181 = (v6704 << 0x2a)
  t182 = (v6653 - v6465)
  t183 = (v6719 + v6712)
  t184 = (v6727 - v6485)
  t185 = (v6485 + v6745)
  t186 = (v6475 - v6749)
  t187 = (v6749 + v6465)
  t188 = -(v6465)
  t189 = (v6786 - v6485)
  t190 = (v6794 - v6745)
  t191 = (v6845 + v6816)
  t192 = (v6897 * v6905)
  t193 = -(v6907)
  t194 = (v6929 * v6919)
  t195 = (v6937 - v6907)
  t196 = (v6945 - v6931)
  t197 = (v6931 + v6961)
  t198 = (v6911 + v6965)
  t199 = (v6919 - v6965)
  t200 = (v6983 + v3724)
  t201 = (v6991 - v6931)
  t202 = (v6999 - v6961)
  t203 = (v7023 + v7047)
  t204 = (v7039 - v7047)
  t205 = (v7088 - v7081)
  t206 = (v7090 + v7098)
  t207 = (v7108 * v7100)
  t208 = (v7114 - v7081)
  t209 = (v7116 - v7110)
  t210 = (v7124 + v7098)
  t211 = (v7152 * v7132)
  t212 = (v7165 | v6905)
  t213 = (v7167 | v7158)
  t214 = (v7174 | v6927)
  t215 = (v7181 * v7100)
  t216 = (v7100 - v7110)
  t217 = (v7192 - v7154)
  t218 = (v7132 - v7154)
  t219 = (v7110 + v7142)
  t220 = (v7216 + v7154)
  t221 = (v7208 - v7232)
  t222 = (v7224 + v7232)
  t223 = (v7244 + v7252)
  t224 = (v7188 + v7142)
  t225 = (v7303 - v7305)
  t226 = (v7307 + v7315)
  t227 = (v7332 | v4025)
  t228 = concat(0x0, ((v7339 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7428)
  t230 = (v7436 | v7150)
  t231 = (v7443 * v7317)
  t232 = (v7454 - v7450)
  t233 = (v7456 - v7305)
  t234 = (v7474 + v7464)
  t235 = (v7317 - v7490)
  t236 = (v7494 - v7450)
  t237 = (v7450 + v6434)
  t238 = (v7514 + v7490)
  t239 = (v7522 + v7510)
  t240 = (v7632 * v7640)
  t241 = (v7658 - v7642)
  t242 = (v7674 + v7666)
  t243 = (v7676 + v5697)
  t244 = (v7684 * v7150)
  t245 = (v7694 - v7642)
  t246 = (v7707 - v7701)
  t247 = (v7715 - v7606)
  t248 = (v7731 + v7723)
  t249 = (v7745 - v7701)
  t250 = (v7747 - v7741)
  t251 = (v7763 + v7755)
  t252 = (v7666 + v6019)
  t253 = (v7773 - v7741)
  t254 = (v7787 - v7701)
  t255 = (v7811 + v7803)
  t256 = (v7823 + v7642)
  t257 = (v7831 + v7701)
  t258 = (v7839 + v7741)
  t259 = (v7863 + v7855)
  t260 = (v7900 * v7640)
  t261 = -(v7908)
  t262 = (v7924 + v7908)
  t263 = (v7942 + v7934)
  t264 = (v7914 + 0xfffffffffffc0a44)
  t265 = (v7944 + v7960)
  t266 = (v7983 * v7640)
  t267 = (v7991 * v7640)
  t268 = (v8003 + v7999)
  t269 = (v8005 * v7705)
  t270 = (v7999 - v8013)
  t271 = (v8025 + v8017)
  t272 = (v8017 - v8035)
  t273 = (v8047 + v8039)
  t274 = (v8069 + v8061)
  t275 = (v8061 - v8079)
  t276 = (v8093 + v8091)
  t277 = (v7985 + v7932)
  t278 = (v8107 + v8013)
  t279 = (v8115 + v8035)
  t280 = (v8131 + v8079)
  t281 = (v8147 + v6237)
  t282 = (v8163 + v8155)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2054)
  t298 = extract<55:48>(v2054)
  t299 = extract<47:40>(v2054)
  t300 = extract<39:32>(v2054)
  t301 = extract<31:24>(v2054)
  t302 = extract<23:16>(v2054)
  t303 = extract<15:8>(v2054)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2051)
  t319 = extract<55:48>(v2051)
  t320 = extract<47:40>(v2051)
  t321 = extract<39:32>(v2051)
  t322 = extract<31:24>(v2051)
  t323 = extract<23:16>(v2051)
  t324 = extract<15:8>(v2051)
  t325 = extract<63:56>(v2053)
  t326 = extract<55:48>(v2053)
  t327 = extract<47:40>(v2053)
  t328 = extract<39:32>(v2053)
  t329 = extract<31:24>(v2053)
  t330 = extract<23:16>(v2053)
  t331 = extract<15:8>(v2053)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2403)
  t347 = extract<55:48>(v2403)
  t348 = extract<47:40>(v2403)
  t349 = extract<39:32>(v2403)
  t350 = extract<31:24>(v2403)
  t351 = extract<23:16>(v2403)
  t352 = extract<15:8>(v2403)
  t353 = extract<63:56>(v2059)
  t354 = extract<55:48>(v2059)
  t355 = extract<47:40>(v2059)
  t356 = extract<39:32>(v2059)
  t357 = extract<31:24>(v2059)
  t358 = extract<23:16>(v2059)
  t359 = extract<15:8>(v2059)
  t360 = extract<63:56>(v2049)
  t361 = extract<55:48>(v2049)
  t362 = extract<47:40>(v2049)
  t363 = extract<39:32>(v2049)
  t364 = extract<31:24>(v2049)
  t365 = extract<23:16>(v2049)
  t366 = extract<15:8>(v2049)
  t367 = extract<63:56>(v2846)
  t368 = extract<55:48>(v2846)
  t369 = extract<47:40>(v2846)
  t370 = extract<39:32>(v2846)
  t371 = extract<31:24>(v2846)
  t372 = extract<23:16>(v2846)
  t373 = extract<15:8>(v2846)
  t374 = extract<63:56>(v2976)
  t375 = extract<55:48>(v2976)
  t376 = extract<47:40>(v2976)
  t377 = extract<39:32>(v2976)
  t378 = extract<31:24>(v2976)
  t379 = extract<23:16>(v2976)
  t380 = extract<15:8>(v2976)
  t381 = extract<63:56>(v3147)
  t382 = extract<55:48>(v3147)
  t383 = extract<47:40>(v3147)
  t384 = extract<39:32>(v3147)
  t385 = extract<31:24>(v3147)
  t386 = extract<23:16>(v3147)
  t387 = extract<15:8>(v3147)
  t388 = (v3913 - v3920)
  t389 = extract<63:56>(v3813)
  t390 = extract<55:48>(v3813)
  t391 = extract<47:40>(v3813)
  t392 = extract<39:32>(v3813)
  t393 = extract<31:24>(v3813)
  t394 = extract<23:16>(v3813)
  t395 = extract<15:8>(v3813)
  t396 = extract<63:56>(v4025)
  t397 = extract<55:48>(v4025)
  t398 = extract<47:40>(v4025)
  t399 = extract<39:32>(v4025)
  t400 = extract<31:24>(v4025)
  t401 = extract<23:16>(v4025)
  t402 = extract<15:8>(v4025)
  t403 = extract<63:56>(v4107)
  t404 = extract<55:48>(v4107)
  t405 = extract<47:40>(v4107)
  t406 = extract<39:32>(v4107)
  t407 = extract<31:24>(v4107)
  t408 = extract<23:16>(v4107)
  t409 = extract<15:8>(v4107)
  t410 = extract<31:0>((v4165 + v4150))
  t411 = (v4167 & 0x1fffffff)
  t412 = (0x9f01000 - v4170)
  t413 = (extract<31:0>(v4182) + extract<31:0>(v4222))
  t414 = (0x52d0a175 + v4224)
  t415 = (0x1fffffff & v4233)
  t416 = (0x12d0a175 - v4242)
  t417 = (v4224 & 0x1fffffff)
  t418 = ((((((~(v4216) & ~(v4220)) == 1) ? 0x1 : 0x0) & ((v4303 == 1) ? 0x1 : 0x0)) | (((~(v4290) & ~(v4294)) == 1) ? 0x1 : 0x0)) + (0x12 + extract<7:0>(v4266)))
  t419 = zext<?>(v4338)
  t420 = (v4458 - v4465)
  t421 = extract<31:0>(v4482)
  t422 = (v4542 - v4549)
  t423 = (v4614 - v4621)
  t424 = ((((v4112 == 0) ? 0x1 : 0x0) | ((v4030 == 0) ? 0x1 : 0x0)) | ((v3935 == 0) ? 0x1 : 0x0))
  t425 = zext<?>(v5002)
  t426 = (v5003 & 0x1)
  t427 = (v5008 | 0x1)
  t428 = ((((v4636 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)) & 0x1)
  t429 = zext<?>(v5070)
  t430 = (v5071 & extract<31:0>(v4482))
  t431 = (v5074 | v5016)
  t432 = extract<63:56>(v5144)
  t433 = extract<55:48>(v5144)
  t434 = extract<47:40>(v5144)
  t435 = extract<39:32>(v5144)
  t436 = extract<31:24>(v5144)
  t437 = extract<23:16>(v5144)
  t438 = extract<15:8>(v5144)
  t439 = extract<63:56>(v5165)
  t440 = extract<55:48>(v5165)
  t441 = extract<47:40>(v5165)
  t442 = extract<39:32>(v5165)
  t443 = extract<31:24>(v5165)
  t444 = extract<23:16>(v5165)
  t445 = extract<15:8>(v5165)
  t446 = extract<63:56>(v5186)
  t447 = extract<55:48>(v5186)
  t448 = extract<47:40>(v5186)
  t449 = extract<39:32>(v5186)
  t450 = extract<31:24>(v5186)
  t451 = extract<23:16>(v5186)
  t452 = extract<15:8>(v5186)
  t453 = extract<63:56>(v5207)
  t454 = extract<55:48>(v5207)
  t455 = extract<47:40>(v5207)
  t456 = extract<39:32>(v5207)
  t457 = extract<31:24>(v5207)
  t458 = extract<23:16>(v5207)
  t459 = extract<15:8>(v5207)
  t460 = extract<63:56>(v5697)
  t461 = extract<55:48>(v5697)
  t462 = extract<47:40>(v5697)
  t463 = extract<39:32>(v5697)
  t464 = extract<31:24>(v5697)
  t465 = extract<23:16>(v5697)
  t466 = extract<15:8>(v5697)
  t467 = ((((v4030 == 0) ? 0x1 : 0x0) | ((v3935 == 0) ? 0x1 : 0x0)) | ((v4112 == 0) ? 0x1 : 0x0))
  t468 = zext<?>(v5743)
  t469 = (v5744 & 0x1)
  t470 = extract<63:56>(v5750)
  t471 = extract<55:48>(v5750)
  t472 = extract<47:40>(v5750)
  t473 = extract<39:32>(v5750)
  t474 = extract<31:24>(v5749)
  t475 = extract<23:16>(v5749)
  t476 = extract<15:8>(v5749)
  t477 = ((((v4480 == 1) ? 0x1 : 0x0) & ((v4557 == 1) ? 0x1 : 0x0)) & 0x1)
  t478 = zext<?>(v5777)
  t479 = (extract<31:0>(v5781) & v5778)
  t480 = extract<63:56>(v5784)
  t481 = extract<55:48>(v5784)
  t482 = extract<47:40>(v5784)
  t483 = extract<39:32>(v5784)
  t484 = extract<31:24>(v5783)
  t485 = extract<23:16>(v5783)
  t486 = extract<15:8>(v5783)
  t487 = extract<63:56>(v6237)
  t488 = extract<55:48>(v6237)
  t489 = extract<47:40>(v6237)
  t490 = extract<39:32>(v6237)
  t491 = extract<31:24>(v6237)
  t492 = extract<23:16>(v6237)
  t493 = extract<15:8>(v6237)
  t494 = (extract<31:0>(v6325) & 0x735c52c6)
  t495 = extract<63:56>(v6264)
  t496 = extract<55:48>(v6264)
  t497 = extract<47:40>(v6264)
  t498 = extract<39:32>(v6264)
  t499 = extract<31:24>(v6264)
  t500 = extract<23:16>(v6264)
  t501 = extract<15:8>(v6264)
  t502 = (extract<31:0>(v6392) - 0x3a469a)
  t503 = extract<63:56>(v6507)
  t504 = extract<55:48>(v6507)
  t505 = extract<47:40>(v6507)
  t506 = extract<39:32>(v6507)
  t507 = extract<31:24>(v6507)
  t508 = extract<23:16>(v6507)
  t509 = extract<15:8>(v6507)
  t510 = (v6493 - v6500)
  t511 = (0x3a469a | extract<31:0>(v6532))
  t512 = (v6641 - v6500)
  t513 = (v6525 - v6653)
  t514 = ((extract<31:0>(v6651) + v6626) + zext<?>(v6662))
  t515 = (0x3a469a + extract<31:0>(v6532))
  t516 = (v6525 - v6641)
  t517 = ((v6677 + extract<31:0>(v6554)) + zext<?>(v6688))
  t518 = (v6694 - v6668)
  t519 = extract<63:56>(v6849)
  t520 = extract<55:48>(v6849)
  t521 = extract<47:40>(v6849)
  t522 = extract<39:32>(v6849)
  t523 = extract<31:24>(v6849)
  t524 = extract<23:16>(v6849)
  t525 = extract<15:8>(v6849)
  t526 = extract<63:56>(v7343)
  t527 = extract<55:48>(v7343)
  t528 = extract<47:40>(v7343)
  t529 = extract<39:32>(v7343)
  t530 = extract<31:24>(v7343)
  t531 = extract<23:16>(v7343)
  t532 = extract<15:8>(v7343)
  t533 = extract<63:56>(v7356)
  t534 = extract<55:48>(v7356)
  t535 = extract<47:40>(v7356)
  t536 = extract<39:32>(v7356)
  t537 = extract<31:24>(v7356)
  t538 = extract<23:16>(v7356)
  t539 = extract<15:8>(v7356)
  t540 = extract<63:56>(v7071)
  t541 = extract<55:48>(v7071)
  t542 = extract<47:40>(v7071)
  t543 = extract<39:32>(v7071)
  t544 = extract<31:24>(v7071)
  t545 = extract<23:16>(v7071)
  t546 = extract<15:8>(v7071)
  t547 = extract<63:56>(v7256)
  t548 = extract<55:48>(v7256)
  t549 = extract<47:40>(v7256)
  t550 = extract<39:32>(v7256)
  t551 = extract<31:24>(v7256)
  t552 = extract<23:16>(v7256)
  t553 = extract<15:8>(v7256)
  t554 = extract<63:56>(v7264)
  t555 = extract<55:48>(v7264)
  t556 = extract<47:40>(v7264)
  t557 = extract<39:32>(v7264)
  t558 = extract<31:24>(v7264)
  t559 = extract<23:16>(v7264)
  t560 = extract<15:8>(v7264)
  t561 = (extract<31:0>(v7426) & extract<31:0>(v7424))
  t562 = extract<63:56>(v7530)
  t563 = extract<55:48>(v7530)
  t564 = extract<47:40>(v7530)
  t565 = extract<39:32>(v7530)
  t566 = extract<31:24>(v7530)
  t567 = extract<23:16>(v7530)
  t568 = extract<15:8>(v7530)
  t569 = extract<63:56>(v7879)
  t570 = extract<55:48>(v7879)
  t571 = extract<47:40>(v7879)
  t572 = extract<39:32>(v7879)
  t573 = extract<31:24>(v7879)
  t574 = extract<23:16>(v7879)
  t575 = extract<15:8>(v7879)
  t576 = extract<63:56>(v7964)
  t577 = extract<55:48>(v7964)
  t578 = extract<47:40>(v7964)
  t579 = extract<39:32>(v7964)
  t580 = extract<31:24>(v7964)
  t581 = extract<23:16>(v7964)
  t582 = extract<15:8>(v7964)
  t583 = extract<7:0>(v8231)
  t584 = (0x2 * extract<7:0>(v8231))
  t585 = (0x3 * extract<7:0>(v8231))
  t586 = (0x4 * extract<7:0>(v8231))
  t587 = (0x5 * extract<7:0>(v8231))
  t588 = (0x6 * extract<7:0>(v8231))
  t589 = (0x7 * extract<7:0>(v8231))
  t590 = (0x8 * extract<7:0>(v8231))
  t591 = (0x9 * extract<7:0>(v8231))
  t592 = (0xa * extract<7:0>(v8231))
  t593 = (0xb * extract<7:0>(v8231))
  t594 = (0xc * extract<7:0>(v8231))
  t595 = (0xd * extract<7:0>(v8231))
  t596 = (0xe * extract<7:0>(v8231))
  t597 = (0xf * extract<7:0>(v8231))
  t598 = (0x10 * extract<7:0>(v8231))
  t599 = (0x11 * extract<7:0>(v8231))
  t600 = (0x12 * extract<7:0>(v8231))
  t601 = (0x13 * extract<7:0>(v8231))
  t602 = (0x14 * extract<7:0>(v8231))
  t603 = (0x15 * extract<7:0>(v8231))
  t604 = (0x16 * extract<7:0>(v8231))
  t605 = (0x17 * extract<7:0>(v8231))
  t606 = (0x18 * extract<7:0>(v8231))
  t607 = (0x19 * extract<7:0>(v8231))
  t608 = (0x1a * extract<7:0>(v8231))
  t609 = (0x1b * extract<7:0>(v8231))
  t610 = (0x1c * extract<7:0>(v8231))
  t611 = (0x1d * extract<7:0>(v8231))
  t612 = (0x1e * extract<7:0>(v8231))
  t613 = (0x1f * extract<7:0>(v8231))
  t614 = (0x20 * extract<7:0>(v8231))
  t615 = (0x21 * extract<7:0>(v8231))
  t616 = (0x22 * extract<7:0>(v8231))
  t617 = (0x23 * extract<7:0>(v8231))
  t618 = (0x24 * extract<7:0>(v8231))
  t619 = (0x25 * extract<7:0>(v8231))
  t620 = (0x26 * extract<7:0>(v8231))
  t621 = (0x27 * extract<7:0>(v8231))
  t622 = (0x28 * extract<7:0>(v8231))
  t623 = (0x29 * extract<7:0>(v8231))
  t624 = (0x2a * extract<7:0>(v8231))
  t625 = (0x2b * extract<7:0>(v8231))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425773ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407c91c2: mov rbp, rsp
    rbp = v2809;

    // 0x1407c91cc: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1407c91d8: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1407c91e0: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1407c91f7: mov rax, qword ptr [r12 + 0x1b0]
    rax = v2770;

    // 0x1407c9215: mov r10, rdx
    r10 = v2891;

    // 0x1407c9223: mov rcx, r9
    rcx = v2846;

    // 0x1407c9226: sub rcx, rdi
    rcx = t1;

    // 0x1407c923d: sub rdx, r9
    rdx = t2;

    // 0x1407c9244: mov r9, r8
    r9 = v2934;

    // 0x1407c924e: add rdx, rcx
    rdx = v2910;

    // 0x1407c9251: imul rdx, r10
    rdx = v2968;

    // 0x1407c9255: mov r8, rdx
    r8 = v2976;

    // 0x1407c9271: mov r11, rdx
    r11 = v3010;

    // 0x1407c9285: mov rdx, r14
    rdx = v2831;

    // 0x1407c928e: sub rdx, r8
    rdx = t3;

    // 0x1407c929b: add rax, rdx
    rax = t4;

    // 0x1407c929e: mov rdx, rax
    rdx = v3062;

    // 0x1407c92a1: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1407c92a9: mov rax, rsi
    rax = v2844;

    // 0x1407c92b3: add rax, rcx
    rax = v3072;

    // 0x1407c92c2: mov r10, rsi
    r10 = v2844;

    // 0x1407c92c5: mov r9, rsi
    r9 = v2844;

    // 0x1407c92cb: mov rbx, rsi
    rbx = v2844;

    // 0x1407c92dc: imul rdx, r11
    rdx = v3070;

    // 0x1407c92ee: mov r11, r8
    r11 = v3162;

    // 0x1407c9300: add r11, rax
    r11 = v3175;

    // 0x1407c930a: mov rdx, r14
    rdx = v3198;

    // 0x1407c9311: add rdx, r11
    rdx = v3190;

    // 0x1407c9358: mov rsi, rdx
    rsi = v3211;

    // 0x1407c93a6: add r10, rax
    r10 = v3438;

    // 0x1407c93b0: add r10, rax
    r10 = v3461;

    // 0x1407c93b7: add r14, r10
    r14 = v3465;

    // 0x1407c93be: add r8, r14
    r8 = v3480;

    // 0x1407c93c1: mov rax, qword ptr [rbp - 0x60]
    rax = v3228;

    // 0x1407c93c5: mov r10, rax
    r10 = v3503;

    // 0x1407c93e2: mov r8, rax
    r8 = v3503;

    // 0x1407c944b: mov rcx, rax
    rcx = v3724;

    // 0x1407c944e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3088;

    // 0x1407c9458: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3746;

    // 0x1407c9473: mov r12, qword ptr [rbp - 0x50]
    r12 = v2861;

    // 0x1407c9480: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1407c9484: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1407c9495: mov rdx, rcx
    rdx = v3807;

    // 0x1407c9498: mov r8, rcx
    r8 = v3807;

    // 0x1407c949b: xor rdx, rax
    rdx = t5;

    // 0x1407c949e: imul rdx, rax
    rdx = t6;

    // 0x1407c94a2: mov rcx, rdx
    rcx = v3822;

    // 0x1407c94a5: shr rcx, 0x3c
    rcx = t7;

    // 0x1407c94a9: mov rsi, rdx
    rsi = v3822;

    // 0x1407c94ac: shr rsi, 0x20
    rsi = t8;

    // 0x1407c94b0: shr rsi, cl
    rsi = t9;

    // 0x1407c94b3: xor rsi, rdx
    rsi = t10;

    // 0x1407c94b6: imul rsi, rax
    rsi = t11;

    // 0x1407c94c4: mov rdi, r8
    rdi = v3813;

    // 0x1407c94c7: xor rdi, rax
    rdi = t12;

    // 0x1407c94ca: imul rdi, rax
    rdi = t13;

    // 0x1407c94ce: mov rcx, rdi
    rcx = v3873;

    // 0x1407c94d1: shr rcx, 0x3c
    rcx = t14;

    // 0x1407c94d5: mov rdx, rdi
    rdx = v3873;

    // 0x1407c94d8: shr rdx, 0x20
    rdx = t15;

    // 0x1407c94dc: shr rdx, cl
    rdx = t16;

    // 0x1407c94df: xor rdx, rdi
    rdx = t17;

    // 0x1407c94e2: imul rdx, rax
    rdx = t18;

    // 0x1407c94e6: xor rsi, rdx
    rsi = t19;

    // 0x1407c94f8: sete cl
    rcx = t20;

    // 0x1407c9510: mov rsi, r8
    rsi = v3813;

    // 0x1407c951a: xor rsi, rax
    rsi = t21;

    // 0x1407c951d: imul rsi, rax
    rsi = t22;

    // 0x1407c9521: mov rcx, rsi
    rcx = v3976;

    // 0x1407c9524: shr rcx, 0x3c
    rcx = t23;

    // 0x1407c9528: mov rdi, rsi
    rdi = v3976;

    // 0x1407c952b: shr rdi, 0x20
    rdi = t24;

    // 0x1407c952f: shr rdi, cl
    rdi = t25;

    // 0x1407c9532: xor rdi, rsi
    rdi = t26;

    // 0x1407c9535: imul rdi, rax
    rdi = t27;

    // 0x1407c9539: xor rdi, rdx
    rdi = t28;

    // 0x1407c9546: xor rax, rdi
    rax = t29;

    // 0x1407c955e: mov rsi, r8
    rsi = v3813;

    // 0x1407c9561: xor rsi, rax
    rsi = t30;

    // 0x1407c9564: imul rsi, rax
    rsi = t31;

    // 0x1407c9568: mov rcx, rsi
    rcx = v4058;

    // 0x1407c956b: shr rcx, 0x3c
    rcx = t32;

    // 0x1407c956f: mov rdi, rsi
    rdi = v4058;

    // 0x1407c9572: shr rdi, 0x20
    rdi = t33;

    // 0x1407c9576: shr rdi, cl
    rdi = t34;

    // 0x1407c9579: xor rdi, rsi
    rdi = t35;

    // 0x1407c957c: imul rdi, rax
    rdi = t36;

    // 0x1407c9580: xor rdi, rdx
    rdi = t37;

    // 0x1407c958d: xor rax, rdi
    rax = t38;

    // 0x1407c9597: setne r14b
    r14 = t39;

    // 0x1407c95c7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2846;

    // 0x1407c95ce: lea eax, [rdx + rcx]
    rax = t40;

    // 0x1407c95d1: and eax, esi
    rax = t41;

    // 0x1407c95d3: mov rdi, rdx
    rdi = v4165;

    // 0x1407c95d6: mov r10, rdx
    r10 = v4165;

    // 0x1407c95d9: shr rdi, 0x1d
    rdi = t42;

    // 0x1407c95dd: mov r8, rcx
    r8 = v4150;

    // 0x1407c95ee: seta dl
    rdx = t43;

    // 0x1407c95f1: add edi, edx
    rdi = t44;

    // 0x1407c95f3: add r8d, edi
    r8 = t45;

    // 0x1407c95f6: and esi, r8d
    rsi = t46;

    // 0x1407c95f9: shl r8, 0x1d
    r8 = t47;

    // 0x1407c95fd: or rax, r8
    rax = t48;

    // 0x1407c9600: mov r8, r10
    r8 = v4180;

    // 0x1407c9603: shr r8, 0x3a
    r8 = t49;

    // 0x1407c960b: add cl, r8b
    rcx = t50;

    // 0x1407c9611: seta bl
    rbx = t51;

    // 0x1407c961a: sete sil
    rsi = t52;

    // 0x1407c961e: and dl, sil
    rdx = t53;

    // 0x1407c9621: or dl, bl
    rdx = t54;

    // 0x1407c9623: add dl, cl
    rdx = t55;

    // 0x1407c962f: and r8, rax
    r8 = t56;

    // 0x1407c9632: movzx eax, dl
    rax = t57;

    // 0x1407c9635: shl rax, 0x3a
    rax = t58;

    // 0x1407c9639: or r8, rax
    r8 = t59;

    // 0x1407c9646: mov rdx, r8
    rdx = v4349;

    // 0x1407c9649: xor rdx, rax
    rdx = t60;

    // 0x1407c964c: imul rdx, rax
    rdx = t61;

    // 0x1407c9650: mov rcx, rdx
    rcx = v4367;

    // 0x1407c9653: shr rcx, 0x3c
    rcx = t62;

    // 0x1407c9657: mov r15, rdx
    r15 = v4367;

    // 0x1407c965a: shr r15, 0x20
    r15 = t63;

    // 0x1407c965e: shr r15, cl
    r15 = t64;

    // 0x1407c9661: xor r15, rdx
    r15 = t65;

    // 0x1407c966e: mov rsi, r8
    rsi = v4349;

    // 0x1407c9671: xor rsi, rdx
    rsi = t66;

    // 0x1407c9674: imul rsi, rdx
    rsi = t67;

    // 0x1407c9678: mov rcx, rsi
    rcx = v4414;

    // 0x1407c967b: shr rcx, 0x3c
    rcx = t68;

    // 0x1407c967f: mov rdi, rsi
    rdi = v4414;

    // 0x1407c9682: shr rdi, 0x20
    rdi = t69;

    // 0x1407c9686: shr rdi, cl
    rdi = t70;

    // 0x1407c9689: imul r15, rax
    r15 = t71;

    // 0x1407c968d: xor rdi, rsi
    rdi = t72;

    // 0x1407c9690: imul rdi, rdx
    rdi = t73;

    // 0x1407c9694: xor rdi, r15
    rdi = t74;

    // 0x1407c96a6: sete cl
    rcx = t75;

    // 0x1407c96b6: mov rdx, r8
    rdx = v4349;

    // 0x1407c96b9: xor rdx, rax
    rdx = t76;

    // 0x1407c96bc: imul rdx, rax
    rdx = t77;

    // 0x1407c96c0: mov rcx, rdx
    rcx = v4502;

    // 0x1407c96c3: shr rcx, 0x3c
    rcx = t78;

    // 0x1407c96c7: mov rsi, rdx
    rsi = v4502;

    // 0x1407c96ca: shr rsi, 0x20
    rsi = t79;

    // 0x1407c96ce: shr rsi, cl
    rsi = t80;

    // 0x1407c96d1: xor rsi, rdx
    rsi = t81;

    // 0x1407c96d4: imul rsi, rax
    rsi = t82;

    // 0x1407c96d8: xor rsi, r15
    rsi = t83;

    // 0x1407c96f6: mov rdx, r8
    rdx = v4349;

    // 0x1407c96f9: xor rdx, rax
    rdx = t84;

    // 0x1407c96fc: imul rdx, rax
    rdx = t85;

    // 0x1407c9700: mov rcx, rdx
    rcx = v4574;

    // 0x1407c9703: shr rcx, 0x3c
    rcx = t86;

    // 0x1407c9707: mov rsi, rdx
    rsi = v4574;

    // 0x1407c970a: shr rsi, 0x20
    rsi = t87;

    // 0x1407c970e: shr rsi, cl
    rsi = t88;

    // 0x1407c9711: xor rsi, rdx
    rsi = t89;

    // 0x1407c9714: imul rsi, rax
    rsi = t90;

    // 0x1407c9718: xor rsi, r15
    rsi = t91;

    // 0x1407c972a: sete cl
    rcx = t92;

    // 0x1407c973b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2844;

    // 0x1407c9742: mov rsi, rdi
    rsi = v4653;

    // 0x1407c9745: xor rsi, rdx
    rsi = v4651;

    // 0x1407c974c: mov rcx, rsi
    rcx = v4664;

    // 0x1407c9753: mov rax, rsi
    rax = v4664;

    // 0x1407c976e: mov rsi, rdi
    rsi = v4653;

    // 0x1407c9771: mov r11, rdi
    r11 = v4653;

    // 0x1407c9774: xor rsi, rdx
    rsi = v4704;

    // 0x1407c977b: mov rcx, rsi
    rcx = v4717;

    // 0x1407c9782: mov r13, rsi
    r13 = v4717;

    // 0x1407c9793: mov rdi, r12
    rdi = v3786;

    // 0x1407c9798: mov r10, qword ptr [rbp - 0x30]
    r10 = v2891;

    // 0x1407c979f: mov r12, rcx
    r12 = v4763;

    // 0x1407c97cb: mov rdx, r11
    rdx = v4708;

    // 0x1407c97ce: xor rdx, rax
    rdx = v4806;

    // 0x1407c97d5: mov rcx, rdx
    rcx = v4817;

    // 0x1407c97dc: mov rsi, rdx
    rsi = v4817;

    // 0x1407c97e3: shr rsi, cl
    rsi = v4832;

    // 0x1407c980d: mov rdx, r11
    rdx = v4708;

    // 0x1407c9810: xor rdx, rax
    rdx = v4880;

    // 0x1407c9817: mov rcx, rdx
    rcx = v4891;

    // 0x1407c981e: mov rsi, rdx
    rsi = v4891;

    // 0x1407c9850: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3010;

    // 0x1407c9858: or r14b, byte ptr [rbp - 0x28]
    r14 = t93;

    // 0x1407c985c: or r14b, byte ptr [rbp - 8]
    r14 = t94;

    // 0x1407c9860: movzx eax, r14b
    rax = t95;

    // 0x1407c9867: and eax, edi
    rax = t96;

    // 0x1407c9869: or eax, ecx
    rax = t97;

    // 0x1407c9875: or eax, ecx
    rax = t97;

    // 0x1407c9877: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4638;

    // 0x1407c987b: and cl, byte ptr [rbp - 0x48]
    rcx = t98;

    // 0x1407c987e: and cl, dil
    rcx = t99;

    // 0x1407c9881: movzx esi, cl
    rsi = t100;

    // 0x1407c9884: and esi, dword ptr [rbp - 0x20]
    rsi = t101;

    // 0x1407c9887: or esi, eax
    rsi = t102;

    // 0x1407c9893: mov rax, rsi
    rax = v5083;

    // 0x1407c9896: mul rcx
    rax = t103;
    rdx = t104;

    // 0x1407c9899: mov rdi, rax
    rdi = v5094;

    // 0x1407c989c: mov rcx, rdx
    rcx = v5095;

    // 0x1407c98a9: imul rax, rsi
    rax = t105;

    // 0x1407c98ad: add rcx, rax
    rcx = t106;

    // 0x1407c98ba: imul r10, rsi
    r10 = t107;

    // 0x1407c98c8: mov rax, rsi
    rax = v5083;

    // 0x1407c98cb: mul rdx
    rax = t108;
    rdx = t109;

    // 0x1407c98ce: mov r12, rax
    r12 = v5127;

    // 0x1407c98d1: add rdx, r10
    rdx = t110;

    // 0x1407c98de: add r12, rsi
    r12 = t111;

    // 0x1407c98f2: adc rax, rdx
    rax = t112;

    // 0x1407c9906: add r9, rdi
    r9 = t113;

    // 0x1407c991a: adc rax, rcx
    rax = t114;

    // 0x1407c9924: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x1407c9939: mov rdi, rdx
    rdi = v5228;

    // 0x1407c993c: xor rdi, rsi
    rdi = v5230;

    // 0x1407c9943: mov rcx, rdi
    rcx = v5241;

    // 0x1407c994a: mov rax, rdi
    rax = v5241;

    // 0x1407c9965: mov r10, rdx
    r10 = v5228;

    // 0x1407c9968: xor r10, rsi
    r10 = v5281;

    // 0x1407c996f: mov rcx, r10
    rcx = v5292;

    // 0x1407c9976: mov rdi, r10
    rdi = v5292;

    // 0x1407c99a1: mov r10, rdx
    r10 = v5228;

    // 0x1407c99a4: xor r10, rax
    r10 = v5349;

    // 0x1407c99ab: mov rcx, r10
    rcx = v5360;

    // 0x1407c99b2: mov r11, r10
    r11 = v5360;

    // 0x1407c99d0: mov r10, rdx
    r10 = v5228;

    // 0x1407c99d3: xor r10, rax
    r10 = v5407;

    // 0x1407c99da: mov rcx, r10
    rcx = v5418;

    // 0x1407c99e1: mov r14, r10
    r14 = v5418;

    // 0x1407c9a45: xor rdx, r10
    rdx = v5533;

    // 0x1407c9a4c: mov rcx, rdx
    rcx = v5542;

    // 0x1407c9a53: mov r11, rdx
    r11 = v5542;

    // 0x1407c9a82: mov rdx, rcx
    rdx = v5610;

    // 0x1407c9a91: mov r14, qword ptr [rbp - 0x50]
    r14 = v2861;

    // 0x1407c9aac: xor r8, rax
    r8 = t115;

    // 0x1407c9aaf: imul r8, rax
    r8 = t116;

    // 0x1407c9ab3: mov rcx, r8
    rcx = v5657;

    // 0x1407c9ab6: shr rcx, 0x3c
    rcx = t117;

    // 0x1407c9aba: mov rsi, r8
    rsi = v5657;

    // 0x1407c9abd: shr rsi, 0x20
    rsi = t118;

    // 0x1407c9ac1: shr rsi, cl
    rsi = t119;

    // 0x1407c9ac4: xor rsi, r8
    rsi = t120;

    // 0x1407c9ac7: imul rsi, rax
    rsi = t121;

    // 0x1407c9acb: xor rsi, r15
    rsi = t122;

    // 0x1407c9ace: mov rdi, rsi
    rdi = v5697;

    // 0x1407c9ad8: mov al, byte ptr [rbp - 0x28]
    rax = t123;

    // 0x1407c9adb: or al, byte ptr [rbp - 8]
    rax = t124;

    // 0x1407c9ade: or al, byte ptr [rbp - 0x80]
    rax = t125;

    // 0x1407c9ae1: mov ebx, dword ptr [rbp - 0x20]
    rbx = t126;

    // 0x1407c9ae4: and bl, byte ptr [rbp - 0x48]
    rbx = t127;

    // 0x1407c9ae7: movzx eax, al
    rax = t128;

    // 0x1407c9aed: and eax, ecx
    rax = t129;

    // 0x1407c9aef: mov rsi, rax
    rsi = v5750;

    // 0x1407c9af6: and bl, cl
    rbx = t130;

    // 0x1407c9af8: movzx eax, bl
    rax = t131;

    // 0x1407c9afb: mov r9, qword ptr [rbp - 0x10]
    r9 = v4638;

    // 0x1407c9aff: and r9d, eax
    r9 = t132;

    // 0x1407c9b06: mov rax, qword ptr [rbp - 0x30]
    rax = v2891;

    // 0x1407c9b0d: mov rcx, rdx
    rcx = v5614;

    // 0x1407c9b10: mov r8, rdx
    r8 = v5614;

    // 0x1407c9b24: sub rdx, rcx
    rdx = v5834;

    // 0x1407c9b27: mov r12, rcx
    r12 = v5811;

    // 0x1407c9b31: imul rdx, rsi
    rdx = t133;

    // 0x1407c9b35: sub r8, rdx
    r8 = t134;

    // 0x1407c9b42: add rsi, r8
    rsi = t135;

    // 0x1407c9b45: add rsi, rdi
    rsi = t136;

    // 0x1407c9b48: imul rsi, r9
    rsi = t137;

    // 0x1407c9b4c: mov rcx, r8
    rcx = v5861;

    // 0x1407c9b4f: sub rcx, rsi
    rcx = t138;

    // 0x1407c9b5c: add rdi, rcx
    rdi = t139;

    // 0x1407c9b5f: imul rdi, qword ptr [rbp - 0xa0]
    rdi = v5903;

    // 0x1407c9b6e: sub rcx, rdi
    rcx = t140;

    // 0x1407c9b7b: add r10, rcx
    r10 = t141;

    // 0x1407c9b82: sub rcx, r10
    rcx = v5928;

    // 0x1407c9b8f: add rax, rcx
    rax = t142;

    // 0x1407c9b9c: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2844;

    // 0x1407c9ba3: xor rbx, r11
    rbx = v5968;

    // 0x1407c9baa: mov rcx, rbx
    rcx = v5979;

    // 0x1407c9bb1: mov r15, rbx
    r15 = v5979;

    // 0x1407c9bd6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3010;

    // 0x1407c9beb: imul rax, rcx
    rax = v5960;

    // 0x1407c9bef: add r8, r15
    r8 = t143;

    // 0x1407c9bf2: sub r8, rsi
    r8 = t144;

    // 0x1407c9bf5: sub r8, rdi
    r8 = t145;

    // 0x1407c9bf8: sub r8, r10
    r8 = v6115;

    // 0x1407c9bfb: sub r8, rax
    r8 = t146;

    // 0x1407c9c08: add rcx, r8
    rcx = t147;

    // 0x1407c9c0b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x1407c9c0f: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x1407c9c16: add r8, r12
    r8 = v6151;

    // 0x1407c9c1d: add rdx, r8
    rdx = t148;

    // 0x1407c9c20: add rdx, rsi
    rdx = t149;

    // 0x1407c9c23: add rdx, rdi
    rdx = t150;

    // 0x1407c9c26: add rdx, r10
    rdx = v6199;

    // 0x1407c9c29: add rdx, rax
    rdx = t151;

    // 0x1407c9c36: add rax, rdx
    rax = t152;

    // 0x1407c9c3d: add rax, rcx
    rax = v6225;

    // 0x1407c9c44: mov rdx, qword ptr [rbx + 0x170]
    rdx = v2049;

    // 0x1407c9c4b: mov rdi, qword ptr [rbx + 0x1a0]
    rdi = v2742;

    // 0x1407c9c52: mov r15, rbx
    r15 = v6149;

    // 0x1407c9c55: mov rax, rdx
    rax = v6256;

    // 0x1407c9c58: mov r10, rdx
    r10 = v6256;

    // 0x1407c9c5b: sub rax, rdi
    rax = t153;

    // 0x1407c9c5e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2934;

    // 0x1407c9c6d: mov r8, qword ptr [rbx + 0x88]
    r8 = v2058;

    // 0x1407c9c74: add rax, rdi
    rax = v6258;

    // 0x1407c9c7b: mov rcx, rax
    rcx = v6293;

    // 0x1407c9c7e: or rcx, r8
    rcx = t154;

    // 0x1407c9c81: lea rdx, [rax + r8]
    rdx = t155;

    // 0x1407c9c85: mov r12, rdx
    r12 = v6321;

    // 0x1407c9c88: sub rdx, rcx
    rdx = t156;

    // 0x1407c9c8d: mov rcx, rdx
    rcx = v6325;

    // 0x1407c9c90: add rcx, rax
    rcx = t157;

    // 0x1407c9c93: mov rbx, rdx
    rbx = v6325;

    // 0x1407c9c96: and edx, eax
    rdx = t158;

    // 0x1407c9c98: mov r11, rcx
    r11 = v6342;

    // 0x1407c9c9b: sub rcx, rdx
    rcx = t159;

    // 0x1407c9c9e: mov rdx, rdi
    rdx = v6258;

    // 0x1407c9ca5: mov rdi, r10
    rdi = v6264;

    // 0x1407c9caf: shr r10, 0x2a
    r10 = t160;

    // 0x1407c9cb3: sub r10d, edx
    r10 = t161;

    // 0x1407c9cdf: sub rax, rdi
    rax = t162;

    // 0x1407c9ce2: imul rax, qword ptr [rbp - 8]
    rax = t163;

    // 0x1407c9ce7: add rax, rdi
    rax = t164;

    // 0x1407c9cea: mov rdi, qword ptr [r15 + 8]
    rdi = v2048;

    // 0x1407c9cee: sub rdi, rax
    rdi = t165;

    // 0x1407c9cf1: mov r9, qword ptr [rbp - 0x10]
    r9 = v5784;

    // 0x1407c9cf5: imul r9, rdi
    r9 = t166;

    // 0x1407c9d03: mov rsi, r8
    rsi = v6291;

    // 0x1407c9d06: and rsi, r14
    rsi = t167;

    // 0x1407c9d09: and r12, r14
    r12 = t168;

    // 0x1407c9d0c: and rbx, r14
    rbx = t169;

    // 0x1407c9d16: and r11, r14
    r11 = t170;

    // 0x1407c9d19: shr r8, 0x2a
    r8 = t171;

    // 0x1407c9d22: seta bl
    rbx = t172;

    // 0x1407c9d2c: mov r13, qword ptr [rbp - 0x90]
    r13 = v2976;

    // 0x1407c9d33: lea rsi, [r13 + rsi]
    rsi = t173;

    // 0x1407c9d38: mov r13, qword ptr [r15 + 0xc0]
    r13 = v2390;

    // 0x1407c9d62: mov r13, qword ptr [rbp - 0x148]
    r13 = v3147;

    // 0x1407c9d69: mov r15, qword ptr [rbp - 0x120]
    r15 = v3758;

    // 0x1407c9d7b: or edx, r8d
    rdx = t174;

    // 0x1407c9d80: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6507;

    // 0x1407c9d8a: seta sil
    rsi = t175;

    // 0x1407c9d8e: and rcx, r14
    rcx = t176;

    // 0x1407c9d94: adc esi, edx
    rsi = t177;

    // 0x1407c9d96: add r10d, r8d
    r10 = t178;

    // 0x1407c9d9c: adc r10d, ebx
    r10 = t179;

    // 0x1407c9d9f: sub r10d, esi
    r10 = t180;

    // 0x1407c9da2: shl r10, 0x2a
    r10 = t181;

    // 0x1407c9da6: sub rcx, rax
    rcx = t182;

    // 0x1407c9da9: add rcx, r10
    rcx = t183;

    // 0x1407c9dac: sub rcx, r9
    rcx = t184;

    // 0x1407c9daf: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4763;

    // 0x1407c9db6: imul rcx, r14
    rcx = v6735;

    // 0x1407c9dba: lea rdx, [r9 + rcx]
    rdx = t185;

    // 0x1407c9dbe: sub rdi, rdx
    rdi = t186;

    // 0x1407c9dc1: add rdx, rax
    rdx = t187;

    // 0x1407c9dc4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3228;

    // 0x1407c9dc8: sub rsi, rax
    rsi = t188;

    // 0x1407c9dcb: mov rax, qword ptr [rbp - 0x130]
    rax = v3539;

    // 0x1407c9dd6: add rsi, rax
    rsi = v6769;

    // 0x1407c9dd9: sub rsi, r9
    rsi = t189;

    // 0x1407c9ddc: sub rsi, rcx
    rsi = t190;

    // 0x1407c9ddf: mov r13, qword ptr [rbp - 0x20]
    r13 = v5915;

    // 0x1407c9de7: add rdx, rdi
    rdx = v6759;

    // 0x1407c9dea: sub rsi, rdi
    rsi = v6802;

    // 0x1407c9ded: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6057;

    // 0x1407c9df1: mov r15, rbx
    r15 = v6832;

    // 0x1407c9df4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6082;

    // 0x1407c9df8: or r15, rdi
    r15 = v6836;

    // 0x1407c9dfb: imul rsi, r15
    rsi = v6824;

    // 0x1407c9dff: add rsi, rdx
    rsi = t191;

    // 0x1407c9e10: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2844;

    // 0x1407c9e25: mov rcx, rdx
    rcx = v6870;

    // 0x1407c9e33: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6434;

    // 0x1407c9e37: add rdx, rcx
    rdx = v6895;

    // 0x1407c9e3a: mov r10, qword ptr [rbp - 8]
    r10 = v5750;

    // 0x1407c9e3e: imul rdx, r10
    rdx = t192;

    // 0x1407c9e42: add rax, rdx
    rax = v6907;

    // 0x1407c9e45: sub rsi, rdx
    rsi = t193;

    // 0x1407c9e48: mov r12, qword ptr [rbp - 0x10]
    r12 = v5784;

    // 0x1407c9e4c: mov r8, r12
    r8 = v6927;

    // 0x1407c9e4f: imul r8, rsi
    r8 = t194;

    // 0x1407c9e53: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3088;

    // 0x1407c9e5a: add r11, rcx
    r11 = v6935;

    // 0x1407c9e5d: sub r11, rdx
    r11 = t195;

    // 0x1407c9e60: sub r11, r8
    r11 = t196;

    // 0x1407c9e63: imul r11, r14
    r11 = v6953;

    // 0x1407c9e67: lea r9, [r8 + r11]
    r9 = t197;

    // 0x1407c9e6b: add rax, r9
    rax = t198;

    // 0x1407c9e6e: sub rsi, r9
    rsi = t199;

    // 0x1407c9e71: sub rcx, rdx
    rcx = t193;

    // 0x1407c9e74: add rcx, qword ptr [rbp - 0x138]
    rcx = t200;

    // 0x1407c9e7b: sub rcx, r8
    rcx = t201;

    // 0x1407c9e7e: sub rcx, r11
    rcx = t202;

    // 0x1407c9e81: mov rdx, rsi
    rdx = v6975;

    // 0x1407c9e84: mov r8, r13
    r8 = v6810;

    // 0x1407c9e8b: add rax, rdx
    rax = v6967;

    // 0x1407c9e8e: sub rcx, rdx
    rcx = v7007;

    // 0x1407c9e91: sub rsi, rdx
    rsi = v6975;

    // 0x1407c9e94: imul rcx, rdi
    rcx = v7031;

    // 0x1407c9e98: add rax, rcx
    rax = t203;

    // 0x1407c9e9b: sub rsi, rcx
    rsi = t204;

    // 0x1407c9ea2: add rsi, rax
    rsi = v7051;

    // 0x1407c9eb3: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2846;

    // 0x1407c9eba: sub r9, rdx
    r9 = t205;

    // 0x1407c9ec7: add r9, rax
    r9 = t206;

    // 0x1407c9eca: mov rcx, r10
    rcx = v6905;

    // 0x1407c9ecd: imul rcx, r9
    rcx = t207;

    // 0x1407c9ed1: mov r11, qword ptr [rbp - 0x128]
    r11 = v3813;

    // 0x1407c9ed8: sub r11, rdx
    r11 = t208;

    // 0x1407c9edb: sub r11, rcx
    r11 = t209;

    // 0x1407c9ede: add r11, rax
    r11 = t210;

    // 0x1407c9eee: mov r13, r12
    r13 = v6927;

    // 0x1407c9ef1: mov rdx, r12
    rdx = v6927;

    // 0x1407c9ef4: imul rdx, r11
    rdx = t211;

    // 0x1407c9ef8: or r15, r8
    r15 = v6838;

    // 0x1407c9efb: mov r8, r14
    r8 = v6743;

    // 0x1407c9efe: or r8, r10
    r8 = t212;

    // 0x1407c9f01: or r8, r15
    r8 = t213;

    // 0x1407c9f04: or r8, r12
    r8 = t214;

    // 0x1407c9f07: imul r8, r9
    r8 = t215;

    // 0x1407c9f0b: sub r9, rcx
    r9 = t216;

    // 0x1407c9f0e: sub r9, rdx
    r9 = t217;

    // 0x1407c9f11: sub r11, rdx
    r11 = t218;

    // 0x1407c9f14: add rcx, rax
    rcx = t219;

    // 0x1407c9f17: add rcx, rdx
    rcx = t220;

    // 0x1407c9f1a: imul r9, r14
    r9 = v7200;

    // 0x1407c9f1e: sub r11, r9
    r11 = t221;

    // 0x1407c9f21: add rcx, r9
    rcx = t222;

    // 0x1407c9f24: imul r11, r15
    r11 = v7236;

    // 0x1407c9f28: add rcx, r11
    rcx = t223;

    // 0x1407c9f2b: add r8, rax
    r8 = t224;

    // 0x1407c9f2e: mov r9, qword ptr [rbp - 0x110]
    r9 = v5207;

    // 0x1407c9f35: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6575;

    // 0x1407c9f40: mov rax, qword ptr [rbp - 0xf0]
    rax = v5186;

    // 0x1407c9f4a: add rdx, r9
    rdx = v7276;

    // 0x1407c9f4d: add rdx, qword ptr [rbp - 0xf8]
    rdx = v5485;

    // 0x1407c9f54: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6264;

    // 0x1407c9f5b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6414;

    // 0x1407c9f62: sub rdi, r9
    rdi = t225;

    // 0x1407c9f6f: add rdi, r10
    rdi = t226;

    // 0x1407c9f74: mov r11, qword ptr [rbp - 0x140]
    r11 = v4107;

    // 0x1407c9f7b: or r11, qword ptr [rbp - 0x150]
    r11 = t227;

    // 0x1407c9f82: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1407c9f86: mov r11, qword ptr [rbp - 0x18]
    r11 = v6237;

    // 0x1407c9f8e: mov r11, qword ptr [rbp - 0x60]
    r11 = v6849;

    // 0x1407c9fbf: sete bl
    rbx = t228;

    // 0x1407c9fc2: mov rax, qword ptr [rbp - 0x158]
    rax = v3937;

    // 0x1407c9fc9: and eax, ebx
    rax = t229;

    // 0x1407c9fcb: or rax, qword ptr [rbp - 0xe8]
    rax = v7429;

    // 0x1407c9fd2: or rax, r13
    rax = t230;

    // 0x1407c9fd5: imul rax, rdi
    rax = t231;

    // 0x1407c9fd9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6258;

    // 0x1407c9fdd: sub rdx, rax
    rdx = t232;

    // 0x1407c9fe0: sub rdx, r9
    rdx = t233;

    // 0x1407c9fe3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6276;

    // 0x1407c9fe7: add rsi, r10
    rsi = v7315;

    // 0x1407c9fea: add rsi, rdx
    rsi = t234;

    // 0x1407c9fed: imul rsi, r14
    rsi = v7482;

    // 0x1407c9ff1: sub rdi, rsi
    rdi = t235;

    // 0x1407c9ff4: sub rdi, rax
    rdi = t236;

    // 0x1407c9ff7: imul rdi, r15
    rdi = v7502;

    // 0x1407c9ffb: add rax, qword ptr [rbp - 0x30]
    rax = t237;

    // 0x1407c9fff: add rax, rsi
    rax = t238;

    // 0x1407ca002: add rax, rdi
    rax = t239;

    // 0x1407ca00d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5165;

    // 0x1407ca014: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6588;

    // 0x1407ca01f: mov rax, qword ptr [rbp - 0x100]
    rax = v5144;

    // 0x1407ca029: add rdx, rcx
    rdx = v7553;

    // 0x1407ca02c: add rdx, qword ptr [rbp - 0x108]
    rdx = v5502;

    // 0x1407ca04d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2861;

    // 0x1407ca071: mov r10, qword ptr [rbp - 8]
    r10 = v5750;

    // 0x1407ca075: imul rcx, r10
    rcx = t240;

    // 0x1407ca079: mov r9, qword ptr [rbp - 0x78]
    r9 = v6151;

    // 0x1407ca07d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6562;

    // 0x1407ca08a: sub r9, rcx
    r9 = t241;

    // 0x1407ca097: add rdx, r9
    rdx = t242;

    // 0x1407ca09a: add rdx, qword ptr [rbp - 0xe0]
    rdx = t243;

    // 0x1407ca0ae: imul rdx, r13
    rdx = t244;

    // 0x1407ca0b2: mov r15, r13
    r15 = v7150;

    // 0x1407ca0b5: sub rdi, rcx
    rdi = t245;

    // 0x1407ca0b8: sub rdi, rdx
    rdi = t246;

    // 0x1407ca0bb: sub rdi, rax
    rdi = t247;

    // 0x1407ca0c8: add rsi, rdi
    rsi = t248;

    // 0x1407ca0cb: imul rsi, r14
    rsi = v7733;

    // 0x1407ca0cf: mov r8, r9
    r8 = v7666;

    // 0x1407ca0d2: sub r8, rdx
    r8 = t249;

    // 0x1407ca0d5: sub r8, rsi
    r8 = t250;

    // 0x1407ca0e2: add rdi, r8
    rdi = t251;

    // 0x1407ca0e5: add r9, qword ptr [rbp - 0x80]
    r9 = t252;

    // 0x1407ca0e9: mov r11, qword ptr [rbp - 0x20]
    r11 = v5915;

    // 0x1407ca0f1: sub r9, rsi
    r9 = t253;

    // 0x1407ca0f4: sub r9, rdx
    r9 = t254;

    // 0x1407ca0f7: sub r9, rdi
    r9 = v7795;

    // 0x1407ca104: add r8, r9
    r8 = t255;

    // 0x1407ca107: mov r9, rbx
    r9 = v7648;

    // 0x1407ca10d: add rax, rcx
    rax = t256;

    // 0x1407ca110: add rax, rdx
    rax = t257;

    // 0x1407ca113: add rax, rsi
    rax = t258;

    // 0x1407ca116: add rax, rdi
    rax = v7847;

    // 0x1407ca123: add rcx, rax
    rcx = t259;

    // 0x1407ca126: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6057;

    // 0x1407ca12e: add rcx, r8
    rcx = v7865;

    // 0x1407ca140: sub rax, qword ptr [rbp - 0xd8]
    rax = v7898;

    // 0x1407ca147: imul rax, r10
    rax = t260;

    // 0x1407ca14b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5815;

    // 0x1407ca14f: sub rdx, rax
    rdx = t261;

    // 0x1407ca152: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6164;

    // 0x1407ca159: mov r13, r9
    r13 = v7821;

    // 0x1407ca15c: add rsi, rax
    rsi = t262;

    // 0x1407ca169: add rax, rsi
    rax = t263;

    // 0x1407ca16c: add rdx, -0x3f5bc
    rdx = t264;

    // 0x1407ca173: imul rdx, r14
    rdx = v7952;

    // 0x1407ca177: add rax, rdx
    rax = t265;

    // 0x1407ca18c: imul rax, r10
    rax = t266;

    // 0x1407ca1a1: imul r8, r10
    r8 = t267;

    // 0x1407ca1af: add rcx, r8
    rcx = t268;

    // 0x1407ca1b2: imul rcx, r15
    rcx = t269;

    // 0x1407ca1b6: sub r8, rcx
    r8 = t270;

    // 0x1407ca1c3: add rdx, r8
    rdx = t271;

    // 0x1407ca1c6: imul rdx, r14
    rdx = v8027;

    // 0x1407ca1ca: sub r8, rdx
    r8 = t272;

    // 0x1407ca1d7: add rsi, r8
    rsi = t273;

    // 0x1407ca1de: sub r8, rsi
    r8 = v8039;

    // 0x1407ca1eb: add rdi, r8
    rdi = t274;

    // 0x1407ca1ee: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8071;

    // 0x1407ca1f3: sub r8, rdi
    r8 = t275;

    // 0x1407ca1f6: mov r9, r8
    r9 = v8083;

    // 0x1407ca203: add r8, r9
    r8 = t276;

    // 0x1407ca20a: add rax, r13
    rax = t277;

    // 0x1407ca20d: add rax, rcx
    rax = t278;

    // 0x1407ca210: add rax, rdx
    rax = t279;

    // 0x1407ca213: add rax, rsi
    rax = v8123;

    // 0x1407ca216: add rax, rdi
    rax = t280;

    // 0x1407ca219: add rax, r8
    rax = v8139;

    // 0x1407ca21c: add rax, qword ptr [rbp - 0x18]
    rax = t281;

    // 0x1407ca22a: add rcx, rax
    rcx = t282;

    // 0x1407ca234: pop rbp
    rbp = v2057;

    // 0x1403ad6ae: mov rsp, r12
    rsp = v7341;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7356;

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
    rax = v7071;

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
    rbx = v7256;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7264;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7530;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ad6be: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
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
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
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
    *(uint8_t*)0x7fff001fee97 = t297;
    *(uint8_t*)0x7fff001fee96 = t298;
    *(uint8_t*)0x7fff001fee95 = t299;
    *(uint8_t*)0x7fff001fee94 = t300;
    *(uint8_t*)0x7fff001fee93 = t301;
    *(uint8_t*)0x7fff001fee92 = t302;
    *(uint8_t*)0x7fff001fee91 = t303;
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
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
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
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t325;
    *(uint8_t*)0x7fff001fef3e = t326;
    *(uint8_t*)0x7fff001fef3d = t327;
    *(uint8_t*)0x7fff001fef3c = t328;
    *(uint8_t*)0x7fff001fef3b = t329;
    *(uint8_t*)0x7fff001fef3a = t330;
    *(uint8_t*)0x7fff001fef39 = t331;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t332;
    *(uint8_t*)0x7fff001fef46 = t333;
    *(uint8_t*)0x7fff001fef45 = t334;
    *(uint8_t*)0x7fff001fef44 = t335;
    *(uint8_t*)0x7fff001fef43 = t336;
    *(uint8_t*)0x7fff001fef42 = t337;
    *(uint8_t*)0x7fff001fef41 = t338;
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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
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
    *(uint8_t*)0x7fff001fef97 = t346;
    *(uint8_t*)0x7fff001fef96 = t347;
    *(uint8_t*)0x7fff001fef95 = t348;
    *(uint8_t*)0x7fff001fef94 = t349;
    *(uint8_t*)0x7fff001fef93 = t350;
    *(uint8_t*)0x7fff001fef92 = t351;
    *(uint8_t*)0x7fff001fef91 = t352;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t353;
    *(uint8_t*)0x7fff001fef9e = t354;
    *(uint8_t*)0x7fff001fef9d = t355;
    *(uint8_t*)0x7fff001fef9c = t356;
    *(uint8_t*)0x7fff001fef9b = t357;
    *(uint8_t*)0x7fff001fef9a = t358;
    *(uint8_t*)0x7fff001fef99 = t359;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t360;
    *(uint8_t*)0x7fff001fefb6 = t361;
    *(uint8_t*)0x7fff001fefb5 = t362;
    *(uint8_t*)0x7fff001fefb4 = t363;
    *(uint8_t*)0x7fff001fefb3 = t364;
    *(uint8_t*)0x7fff001fefb2 = t365;
    *(uint8_t*)0x7fff001fefb1 = t366;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14048a2b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142577400: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14257740e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142577420: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142577432: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x33;
    *(uint8_t*)0x7fff001fefee = 0xb2;
    *(uint8_t*)0x7fff001fefed = 0x14;
    *(uint8_t*)0x7fff001fefec = 0xde;
    *(uint8_t*)0x7fff001fefeb = 0x4d;
    *(uint8_t*)0x7fff001fefea = 0x38;
    *(uint8_t*)0x7fff001fefe9 = 0x82;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142577447: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xbb;
    *(uint8_t*)0x7fff001feff6 = 0x67;
    *(uint8_t*)0x7fff001feff5 = 0xa2;
    *(uint8_t*)0x7fff001feff4 = 0xb5;
    *(uint8_t*)0x7fff001feff3 = 0x38;
    *(uint8_t*)0x7fff001feff2 = 0xf7;
    *(uint8_t*)0x7fff001feff1 = 0x70;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1407c91c1: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407c91d4: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1407c91e8: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t367;
    *(uint8_t*)0x7fff001fed8e = t368;
    *(uint8_t*)0x7fff001fed8d = t369;
    *(uint8_t*)0x7fff001fed8c = t370;
    *(uint8_t*)0x7fff001fed8b = t371;
    *(uint8_t*)0x7fff001fed8a = t372;
    *(uint8_t*)0x7fff001fed89 = t373;
    *(uint64_t*)0x7fff001fed88 = v2846;

    // 0x1407c920b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x22ca2dc42ecd3a5e;

    // 0x1407c920e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xbb;
    *(uint8_t*)0x7fff001fede6 = 0x67;
    *(uint8_t*)0x7fff001fede5 = 0xa2;
    *(uint8_t*)0x7fff001fede4 = 0xb5;
    *(uint8_t*)0x7fff001fede3 = 0x38;
    *(uint8_t*)0x7fff001fede2 = 0xf7;
    *(uint8_t*)0x7fff001fede1 = 0x70;
    *(uint64_t*)0x7fff001fede0 = v2861;

    // 0x1407c9218: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2891;

    // 0x1407c922c: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x134e20a;

    // 0x1407c9247: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2934;

    // 0x1407c9258: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t374;
    *(uint8_t*)0x7fff001feda6 = t375;
    *(uint8_t*)0x7fff001feda5 = t376;
    *(uint8_t*)0x7fff001feda4 = t377;
    *(uint8_t*)0x7fff001feda3 = t378;
    *(uint8_t*)0x7fff001feda2 = t379;
    *(uint8_t*)0x7fff001feda1 = t380;
    *(uint64_t*)0x7fff001feda0 = v2976;

    // 0x1407c926b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x38ee41e5213355a;

    // 0x1407c9274: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3010;

    // 0x1407c92b6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x86;
    *(uint8_t*)0x7fff001fed86 = 0xd6;
    *(uint8_t*)0x7fff001fed85 = 0x7;
    *(uint8_t*)0x7fff001fed84 = 0x2c;
    *(uint8_t*)0x7fff001fed83 = 0x14;
    *(uint8_t*)0x7fff001fed82 = 0x3d;
    *(uint8_t*)0x7fff001fed81 = 0xe4;
    *(uint64_t*)0x7fff001fed80 = v3088;

    // 0x1407c92ce: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x1407c92e0: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t381;
    *(uint8_t*)0x7fff001fecee = t382;
    *(uint8_t*)0x7fff001feced = t383;
    *(uint8_t*)0x7fff001fecec = t384;
    *(uint8_t*)0x7fff001feceb = t385;
    *(uint8_t*)0x7fff001fecea = t386;
    *(uint8_t*)0x7fff001fece9 = t387;
    *(uint64_t*)0x7fff001fece8 = v3147;

    // 0x1407c92fc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3175;

    // 0x1407c9324: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3228;

    // 0x1407c9328: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1407c9371: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c9377: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x505907;

    // 0x1407c93ce: cmp qword ptr [rbp - 8], r11
    *(bytes<0>*)<sym> = v3175;

    // 0x1407c93d5: cmp rax, r11
    *(bytes<0>*)<sym> = v3503;

    // 0x1407c93db: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3539;

    // 0x1407c9404: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c9412: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c9420: cmp esi, edi
    *(bytes<0>*)<sym> = 0x332957;

    // 0x1407c9444: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xc;
    *(uint8_t*)0x7fff001fecfe = 0x63;
    *(uint8_t*)0x7fff001fecfd = 0x99;
    *(uint8_t*)0x7fff001fecfc = 0x94;
    *(uint8_t*)0x7fff001fecfb = 0xab;
    *(uint8_t*)0x7fff001fecfa = 0xd0;
    *(uint8_t*)0x7fff001fecf9 = 0x59;
    *(uint64_t*)0x7fff001fecf8 = v3724;

    // 0x1407c9460: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0x99;
    *(uint8_t*)0x7fff001fed14 = 0x94;
    *(uint8_t*)0x7fff001fed13 = 0xab;
    *(uint8_t*)0x7fff001fed12 = 0xd0;
    *(uint8_t*)0x7fff001fed11 = 0x59;
    *(uint64_t*)0x7fff001fed10 = v3758;

    // 0x1407c9477: cmp r12, rax
    *(bytes<0>*)<sym> = 0x40650e062dbc7e40;

    // 0x1407c947d: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1407c94f5: cmp rsi, rax
    *(bytes<0>*)<sym> = t388;

    // 0x1407c94fb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3937;

    // 0x1407c9513: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t389;
    *(uint8_t*)0x7fff001fed0e = t390;
    *(uint8_t*)0x7fff001fed0d = t391;
    *(uint8_t*)0x7fff001fed0c = t392;
    *(uint8_t*)0x7fff001fed0b = t393;
    *(uint8_t*)0x7fff001fed0a = t394;
    *(uint8_t*)0x7fff001fed09 = t395;
    *(uint64_t*)0x7fff001fed08 = v3813;

    // 0x1407c9549: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t396;
    *(uint8_t*)0x7fff001fece6 = t397;
    *(uint8_t*)0x7fff001fece5 = t398;
    *(uint8_t*)0x7fff001fece4 = t399;
    *(uint8_t*)0x7fff001fece3 = t400;
    *(uint8_t*)0x7fff001fece2 = t401;
    *(uint8_t*)0x7fff001fece1 = t402;
    *(uint64_t*)0x7fff001fece0 = v4025;

    // 0x1407c9590: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t403;
    *(uint8_t*)0x7fff001fecf6 = t404;
    *(uint8_t*)0x7fff001fecf5 = t405;
    *(uint8_t*)0x7fff001fecf4 = t406;
    *(uint8_t*)0x7fff001fecf3 = t407;
    *(uint8_t*)0x7fff001fecf2 = t408;
    *(uint8_t*)0x7fff001fecf1 = t409;
    *(uint64_t*)0x7fff001fecf0 = v4107;

    // 0x1407c95ce: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t410;

    // 0x1407c95d1: and eax, esi
    *(bytes<0>*)<sym> = t411;

    // 0x1407c95ec: cmp ebx, eax
    *(bytes<0>*)<sym> = t412;

    // 0x1407c95f1: add edi, edx
    *(bytes<0>*)<sym> = t413;

    // 0x1407c95f3: add r8d, edi
    *(bytes<0>*)<sym> = t414;

    // 0x1407c95f6: and esi, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x1407c960e: cmp r9d, esi
    *(bytes<0>*)<sym> = t416;

    // 0x1407c9614: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t417;

    // 0x1407c9632: movzx eax, dl
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x1407c96a3: cmp rdi, rax
    *(bytes<0>*)<sym> = t420;

    // 0x1407c96a9: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = t421;

    // 0x1407c96e5: cmp rsi, rax
    *(bytes<0>*)<sym> = t422;

    // 0x1407c9727: cmp rsi, rax
    *(bytes<0>*)<sym> = t423;

    // 0x1407c972d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4638;

    // 0x1407c97a2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4763;

    // 0x1407c97b6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe28fef44bb03c65a;

    // 0x1407c97fa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc3ed59c51977090a;

    // 0x1407c983c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc1443cf1a953b2ff;

    // 0x1407c9860: movzx eax, r14b
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x1407c9867: and eax, edi
    *(bytes<0>*)<sym> = t426;

    // 0x1407c9869: or eax, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1407c9881: movzx esi, cl
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x1407c9884: and esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t430;

    // 0x1407c9887: or esi, eax
    *(bytes<0>*)<sym> = t431;

    // 0x1407c98e1: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t432;
    *(uint8_t*)0x7fff001fed36 = t433;
    *(uint8_t*)0x7fff001fed35 = t434;
    *(uint8_t*)0x7fff001fed34 = t435;
    *(uint8_t*)0x7fff001fed33 = t436;
    *(uint8_t*)0x7fff001fed32 = t437;
    *(uint8_t*)0x7fff001fed31 = t438;
    *(uint64_t*)0x7fff001fed30 = v5144;

    // 0x1407c98f5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t439;
    *(uint8_t*)0x7fff001fed1e = t440;
    *(uint8_t*)0x7fff001fed1d = t441;
    *(uint8_t*)0x7fff001fed1c = t442;
    *(uint8_t*)0x7fff001fed1b = t443;
    *(uint8_t*)0x7fff001fed1a = t444;
    *(uint8_t*)0x7fff001fed19 = t445;
    *(uint64_t*)0x7fff001fed18 = v5165;

    // 0x1407c9909: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t446;
    *(uint8_t*)0x7fff001fed46 = t447;
    *(uint8_t*)0x7fff001fed45 = t448;
    *(uint8_t*)0x7fff001fed44 = t449;
    *(uint8_t*)0x7fff001fed43 = t450;
    *(uint8_t*)0x7fff001fed42 = t451;
    *(uint8_t*)0x7fff001fed41 = t452;
    *(uint64_t*)0x7fff001fed40 = v5186;

    // 0x1407c991d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t453;
    *(uint8_t*)0x7fff001fed26 = t454;
    *(uint8_t*)0x7fff001fed25 = t455;
    *(uint8_t*)0x7fff001fed24 = t456;
    *(uint8_t*)0x7fff001fed23 = t457;
    *(uint8_t*)0x7fff001fed22 = t458;
    *(uint8_t*)0x7fff001fed21 = t459;
    *(uint64_t*)0x7fff001fed20 = v5207;

    // 0x1407c9a1a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5485;

    // 0x1407c9a2c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5502;

    // 0x1407c9a71: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa71ed2a4b46355c3;

    // 0x1407c9a95: cmp r14, rax
    *(bytes<0>*)<sym> = 0x40650e062dbc7e3f;

    // 0x1407c9a9b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5635;

    // 0x1407c9ad1: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t460;
    *(uint8_t*)0x7fff001fed56 = t461;
    *(uint8_t*)0x7fff001fed55 = t462;
    *(uint8_t*)0x7fff001fed54 = t463;
    *(uint8_t*)0x7fff001fed53 = t464;
    *(uint8_t*)0x7fff001fed52 = t465;
    *(uint8_t*)0x7fff001fed51 = t466;
    *(uint64_t*)0x7fff001fed50 = v5697;

    // 0x1407c9ae1: mov ebx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t421;

    // 0x1407c9ae7: movzx eax, al
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x1407c9aed: and eax, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1407c9af2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t470;
    *(uint8_t*)0x7fff001fee2e = t471;
    *(uint8_t*)0x7fff001fee2d = t472;
    *(uint8_t*)0x7fff001fee2c = t473;
    *(uint8_t*)0x7fff001fee2b = t474;
    *(uint8_t*)0x7fff001fee2a = t475;
    *(uint8_t*)0x7fff001fee29 = t476;
    *(uint64_t*)0x7fff001fee28 = v5750;

    // 0x1407c9af8: movzx eax, bl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x1407c9aff: and r9d, eax
    *(bytes<0>*)<sym> = t479;

    // 0x1407c9b02: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v5784;

    // 0x1407c9b16: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5815;

    // 0x1407c9b2a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5811;

    // 0x1407c9b6a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5915;

    // 0x1407c9bc5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x78;
    *(uint8_t*)0x7fff001fedb6 = 0x1a;
    *(uint8_t*)0x7fff001fedb5 = 0xc7;
    *(uint8_t*)0x7fff001fedb4 = 0x75;
    *(uint8_t*)0x7fff001fedb3 = 0x71;
    *(uint8_t*)0x7fff001fedb2 = 0x13;
    *(uint8_t*)0x7fff001fedb1 = 0xa5;
    *(uint64_t*)0x7fff001fedb0 = v6019;

    // 0x1407c9bdd: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6057;

    // 0x1407c9be7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6082;

    // 0x1407c9c12: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x62;
    *(uint8_t*)0x7fff001fedbe = 0xda;
    *(uint8_t*)0x7fff001fedbd = 0xc;
    *(uint8_t*)0x7fff001fedbc = 0x4f;
    *(uint8_t*)0x7fff001fedbb = 0xcc;
    *(uint8_t*)0x7fff001fedba = 0x39;
    *(uint8_t*)0x7fff001fedb9 = 0x96;
    *(uint64_t*)0x7fff001fedb8 = v6151;

    // 0x1407c9c19: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x62;
    *(uint8_t*)0x7fff001fedf6 = 0xda;
    *(uint8_t*)0x7fff001fedf5 = 0xc;
    *(uint8_t*)0x7fff001fedf4 = 0x4f;
    *(uint8_t*)0x7fff001fedf3 = 0xcc;
    *(uint8_t*)0x7fff001fedf2 = 0x39;
    *(uint8_t*)0x7fff001fedf1 = 0x96;
    *(uint64_t*)0x7fff001fedf0 = v6164;

    // 0x1407c9c40: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t487;
    *(uint8_t*)0x7fff001fee1e = t488;
    *(uint8_t*)0x7fff001fee1d = t489;
    *(uint8_t*)0x7fff001fee1c = t490;
    *(uint8_t*)0x7fff001fee1b = t491;
    *(uint8_t*)0x7fff001fee1a = t492;
    *(uint8_t*)0x7fff001fee19 = t493;
    *(uint64_t*)0x7fff001fee18 = v6237;

    // 0x1407c9c69: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6276;

    // 0x1407c9c77: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xe9;
    *(uint8_t*)0x7fff001fedce = 0x1a;
    *(uint8_t*)0x7fff001fedcd = 0x69;
    *(uint8_t*)0x7fff001fedcc = 0x7b;
    *(uint8_t*)0x7fff001fedcb = 0x73;
    *(uint8_t*)0x7fff001fedca = 0x5c;
    *(uint8_t*)0x7fff001fedc9 = 0x52;
    *(uint64_t*)0x7fff001fedc8 = v6258;

    // 0x1407c9c96: and edx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1407c9ca8: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t495;
    *(uint8_t*)0x7fff001fed6e = t496;
    *(uint8_t*)0x7fff001fed6d = t497;
    *(uint8_t*)0x7fff001fed6c = t498;
    *(uint8_t*)0x7fff001fed6b = t499;
    *(uint8_t*)0x7fff001fed6a = t500;
    *(uint8_t*)0x7fff001fed69 = t501;
    *(uint64_t*)0x7fff001fed68 = v6264;

    // 0x1407c9cb3: sub r10d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x1407c9cc7: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xc1;
    *(uint8_t*)0x7fff001fed66 = 0x87;
    *(uint8_t*)0x7fff001fed65 = 0x2f;
    *(uint8_t*)0x7fff001fed64 = 0xf2;
    *(uint8_t*)0x7fff001fed63 = 0x50;
    *(uint8_t*)0x7fff001fed62 = 0xec;
    *(uint8_t*)0x7fff001fed61 = 0x23;
    *(uint64_t*)0x7fff001fed60 = v6414;

    // 0x1407c9cdb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xc6;
    *(uint8_t*)0x7fff001fee06 = 0x97;
    *(uint8_t*)0x7fff001fee05 = 0xe7;
    *(uint8_t*)0x7fff001fee04 = 0x37;
    *(uint8_t*)0x7fff001fee03 = 0x54;
    *(uint8_t*)0x7fff001fee02 = 0x58;
    *(uint8_t*)0x7fff001fee01 = 0xe1;
    *(uint64_t*)0x7fff001fee00 = v6434;

    // 0x1407c9d0f: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t503;
    *(uint8_t*)0x7fff001fed7e = t504;
    *(uint8_t*)0x7fff001fed7d = t505;
    *(uint8_t*)0x7fff001fed7c = t506;
    *(uint8_t*)0x7fff001fed7b = t507;
    *(uint8_t*)0x7fff001fed7a = t508;
    *(uint8_t*)0x7fff001fed79 = t509;
    *(uint64_t*)0x7fff001fed78 = v6507;

    // 0x1407c9d1f: cmp rsi, r12
    *(bytes<0>*)<sym> = t510;

    // 0x1407c9d3f: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v6562;

    // 0x1407c9d4d: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6575;

    // 0x1407c9d5b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6588;

    // 0x1407c9d70: mov qword ptr [r13 + rsi], r15
    *(uint8_t*)0x7fff001ff00f = 0xc;
    *(uint8_t*)0x7fff001ff00e = 0x63;
    *(uint8_t*)0x7fff001ff00d = 0x99;
    *(uint8_t*)0x7fff001ff00c = 0x94;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0xd0;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v6603;

    // 0x1407c9d7b: or edx, r8d
    *(bytes<0>*)<sym> = t511;

    // 0x1407c9d87: cmp r15, r12
    *(bytes<0>*)<sym> = t512;

    // 0x1407c9d91: cmp r11, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1407c9d94: adc esi, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1407c9d96: add r10d, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x1407c9d99: cmp r11, r15
    *(bytes<0>*)<sym> = t516;

    // 0x1407c9d9c: adc r10d, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x1407c9d9f: sub r10d, esi
    *(bytes<0>*)<sym> = t518;

    // 0x1407c9e02: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t519;
    *(uint8_t*)0x7fff001fedd6 = t520;
    *(uint8_t*)0x7fff001fedd5 = t521;
    *(uint8_t*)0x7fff001fedd4 = t522;
    *(uint8_t*)0x7fff001fedd3 = t523;
    *(uint8_t*)0x7fff001fedd2 = t524;
    *(uint8_t*)0x7fff001fedd1 = t525;
    *(uint64_t*)0x7fff001fedd0 = v6849;

    // 0x1407c9f8a: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t526;
    *(uint8_t*)0x7fff001fee46 = t527;
    *(uint8_t*)0x7fff001fee45 = t528;
    *(uint8_t*)0x7fff001fee44 = t529;
    *(uint8_t*)0x7fff001fee43 = t530;
    *(uint8_t*)0x7fff001fee42 = t531;
    *(uint8_t*)0x7fff001fee41 = t532;
    *(uint64_t*)0x7fff001fee40 = v7343;

    // 0x1407c9f92: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t533;
    *(uint8_t*)0x7fff001fee4e = t534;
    *(uint8_t*)0x7fff001fee4d = t535;
    *(uint8_t*)0x7fff001fee4c = t536;
    *(uint8_t*)0x7fff001fee4b = t537;
    *(uint8_t*)0x7fff001fee4a = t538;
    *(uint8_t*)0x7fff001fee49 = t539;
    *(uint64_t*)0x7fff001fee48 = v7356;

    // 0x1407c9f97: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t540;
    *(uint8_t*)0x7fff001fef36 = t541;
    *(uint8_t*)0x7fff001fef35 = t542;
    *(uint8_t*)0x7fff001fef34 = t543;
    *(uint8_t*)0x7fff001fef33 = t544;
    *(uint8_t*)0x7fff001fef32 = t545;
    *(uint8_t*)0x7fff001fef31 = t546;
    *(uint64_t*)0x7fff001fef30 = v7071;

    // 0x1407c9f9f: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t547;
    *(uint8_t*)0x7fff001fef96 = t548;
    *(uint8_t*)0x7fff001fef95 = t549;
    *(uint8_t*)0x7fff001fef94 = t550;
    *(uint8_t*)0x7fff001fef93 = t551;
    *(uint8_t*)0x7fff001fef92 = t552;
    *(uint8_t*)0x7fff001fef91 = t553;
    *(uint64_t*)0x7fff001fef90 = v7256;

    // 0x1407c9fa7: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t554;
    *(uint8_t*)0x7fff001fef9e = t555;
    *(uint8_t*)0x7fff001fef9d = t556;
    *(uint8_t*)0x7fff001fef9c = t557;
    *(uint8_t*)0x7fff001fef9b = t558;
    *(uint8_t*)0x7fff001fef9a = t559;
    *(uint8_t*)0x7fff001fef99 = t560;
    *(uint64_t*)0x7fff001fef98 = v7264;

    // 0x1407c9faf: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7282;

    // 0x1407c9fb7: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7295;

    // 0x1407c9fc9: and eax, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1407ca005: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v7530;

    // 0x1407ca033: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7559;

    // 0x1407ca03b: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7572;

    // 0x1407ca131: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t569;
    *(uint8_t*)0x7fff001fefde = t570;
    *(uint8_t*)0x7fff001fefdd = t571;
    *(uint8_t*)0x7fff001fefdc = t572;
    *(uint8_t*)0x7fff001fefdb = t573;
    *(uint8_t*)0x7fff001fefda = t574;
    *(uint8_t*)0x7fff001fefd9 = t575;
    *(uint64_t*)0x7fff001fefd8 = v7879;

    // 0x1407ca17a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t576;
    *(uint8_t*)0x7fff001fefe6 = t577;
    *(uint8_t*)0x7fff001fefe5 = t578;
    *(uint8_t*)0x7fff001fefe4 = t579;
    *(uint8_t*)0x7fff001fefe3 = t580;
    *(uint8_t*)0x7fff001fefe2 = t581;
    *(uint8_t*)0x7fff001fefe1 = t582;
    *(uint64_t*)0x7fff001fefe0 = v7964;

    // 0x1403ad6b1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad6b6;

    // 0x1403ad6be: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ad6c2;

    // 0xc639994abd05907: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t583;
    *(uint8_t*)0xc639994abd05907 = t583;

    // 0xc639994abd05909: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t584;
    *(uint8_t*)0xc639994abd05907 = t584;

    // 0xc639994abd0590b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t585;
    *(uint8_t*)0xc639994abd05907 = t585;

    // 0xc639994abd0590d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t586;
    *(uint8_t*)0xc639994abd05907 = t586;

    // 0xc639994abd0590f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t587;
    *(uint8_t*)0xc639994abd05907 = t587;

    // 0xc639994abd05911: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t588;
    *(uint8_t*)0xc639994abd05907 = t588;

    // 0xc639994abd05913: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t589;
    *(uint8_t*)0xc639994abd05907 = t589;

    // 0xc639994abd05915: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t590;
    *(uint8_t*)0xc639994abd05907 = t590;

    // 0xc639994abd05917: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t591;
    *(uint8_t*)0xc639994abd05907 = t591;

    // 0xc639994abd05919: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t592;
    *(uint8_t*)0xc639994abd05907 = t592;

    // 0xc639994abd0591b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t593;
    *(uint8_t*)0xc639994abd05907 = t593;

    // 0xc639994abd0591d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t594;
    *(uint8_t*)0xc639994abd05907 = t594;

    // 0xc639994abd0591f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t595;
    *(uint8_t*)0xc639994abd05907 = t595;

    // 0xc639994abd05921: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t596;
    *(uint8_t*)0xc639994abd05907 = t596;

    // 0xc639994abd05923: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t597;
    *(uint8_t*)0xc639994abd05907 = t597;

    // 0xc639994abd05925: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t598;
    *(uint8_t*)0xc639994abd05907 = t598;

    // 0xc639994abd05927: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t599;
    *(uint8_t*)0xc639994abd05907 = t599;

    // 0xc639994abd05929: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t600;
    *(uint8_t*)0xc639994abd05907 = t600;

    // 0xc639994abd0592b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t601;
    *(uint8_t*)0xc639994abd05907 = t601;

    // 0xc639994abd0592d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t602;
    *(uint8_t*)0xc639994abd05907 = t602;

    // 0xc639994abd0592f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t603;
    *(uint8_t*)0xc639994abd05907 = t603;

    // 0xc639994abd05931: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t604;
    *(uint8_t*)0xc639994abd05907 = t604;

    // 0xc639994abd05933: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t605;
    *(uint8_t*)0xc639994abd05907 = t605;

    // 0xc639994abd05935: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t606;
    *(uint8_t*)0xc639994abd05907 = t606;

    // 0xc639994abd05937: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t607;
    *(uint8_t*)0xc639994abd05907 = t607;

    // 0xc639994abd05939: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t608;
    *(uint8_t*)0xc639994abd05907 = t608;

    // 0xc639994abd0593b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t609;
    *(uint8_t*)0xc639994abd05907 = t609;

    // 0xc639994abd0593d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t610;
    *(uint8_t*)0xc639994abd05907 = t610;

    // 0xc639994abd0593f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t611;
    *(uint8_t*)0xc639994abd05907 = t611;

    // 0xc639994abd05941: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t612;
    *(uint8_t*)0xc639994abd05907 = t612;

    // 0xc639994abd05943: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t613;
    *(uint8_t*)0xc639994abd05907 = t613;

    // 0xc639994abd05945: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t614;
    *(uint8_t*)0xc639994abd05907 = t614;

    // 0xc639994abd05947: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t615;
    *(uint8_t*)0xc639994abd05907 = t615;

    // 0xc639994abd05949: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t616;
    *(uint8_t*)0xc639994abd05907 = t616;

    // 0xc639994abd0594b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t617;
    *(uint8_t*)0xc639994abd05907 = t617;

    // 0xc639994abd0594d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t618;
    *(uint8_t*)0xc639994abd05907 = t618;

    // 0xc639994abd0594f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t619;
    *(uint8_t*)0xc639994abd05907 = t619;

    // 0xc639994abd05951: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t620;
    *(uint8_t*)0xc639994abd05907 = t620;

    // 0xc639994abd05953: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t621;
    *(uint8_t*)0xc639994abd05907 = t621;

    // 0xc639994abd05955: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t622;
    *(uint8_t*)0xc639994abd05907 = t622;

    // 0xc639994abd05957: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t623;
    *(uint8_t*)0xc639994abd05907 = t623;

    // 0xc639994abd05959: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t624;
    *(uint8_t*)0xc639994abd05907 = t624;

    // 0xc639994abd0595b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t625;
    *(uint8_t*)0xc639994abd05907 = t625;
```
