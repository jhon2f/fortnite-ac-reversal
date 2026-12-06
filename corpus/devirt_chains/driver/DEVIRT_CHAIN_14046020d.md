# Devirtualized pseudocode — chain driver_14046020d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046020d` |
| seed | `0x1d72dce71a018372` |
| insns_emulated | `3713` |
| expected_insns | `1019` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1d1d94d56e37797b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 994 |
| raw mem_writes | 6433 |
| stmts after lifting | 2305 |
| constant-only writes before fold | 1102 |
| constant-only writes after fold  | 1102 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 501 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0xe4303fbc2e10d332
   rcx = 0x0
   rdx = 0xf216918a1c7797c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x1d1d94d56e37797d
```

## CSE common sub-expressions

```
    t1 = (v3800 - v3802)
    t2 = (v3959 - v3802)
    t3 = (v3961 - v3946)
    t4 = (v3987 ^ v3983)
    t5 = (v3989 * v3983)
    t6 = (v4000 >> 0x3c)
    t7 = (v4009 >> 0x20)
    t8 = (v4011 >> (zext<64>(extract<7:0>(v4002)) & 0x3f))
    t9 = (v4018 ^ v3996)
   t10 = (v4034 ^ v4032)
   t11 = (v4038 * v4032)
   t12 = (v4049 >> 0x3c)
   t13 = (v4058 >> 0x20)
   t14 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t15 = (v4025 * v3983)
   t16 = (v4067 ^ v4045)
   t17 = (v4078 * v4032)
   t18 = (v4091 ^ v4089)
   t19 = (v4093 * v4089)
   t20 = (v4104 >> 0x3c)
   t21 = (v4113 >> 0x20)
   t22 = (v4115 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t23 = (v4122 ^ v4100)
   t24 = (v4129 * v4089)
   t25 = (v4136 ^ v4074)
   t26 = (v4147 ^ v4140)
   t27 = (v4158 ^ v4156)
   t28 = (v4160 * v4156)
   t29 = (v4171 >> 0x3c)
   t30 = (v4180 >> 0x20)
   t31 = (v4182 >> (zext<64>(extract<7:0>(v4173)) & 0x3f))
   t32 = (v4189 ^ v4167)
   t33 = (v4196 * v4156)
   t34 = (v4203 ^ v4074)
   t35 = (v4214 ^ v4207)
   t36 = (v3946 + v3969)
   t37 = (v4085 ^ v4074)
   t38 = (v4249 + v4231)
   t39 = (v4216 | v4149)
   t40 = concat(0x0, ((v4271 == 1) ? 0x1 : 0x0))
   t41 = (v4288 ^ v4275)
   t42 = (v4290 * v4275)
   t43 = (v4301 >> 0x3c)
   t44 = (v4310 >> 0x20)
   t45 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t46 = (v4319 ^ v4297)
   t47 = (v4326 * v4275)
   t48 = (v4333 ^ v4074)
   t49 = zext<?>(v4361)
   t50 = concat(0x0, ((v4359 == 1) ? 0x1 : 0x0))
   t51 = (v4370 ^ v4368)
   t52 = (v4372 * v4368)
   t53 = (v4383 >> 0x3c)
   t54 = (v4392 >> 0x20)
   t55 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t56 = zext<?>(v4408)
   t57 = (v4401 ^ v4379)
   t58 = (v4427 * v4368)
   t59 = (v4440 ^ v4438)
   t60 = (v4442 * v4438)
   t61 = (v4453 >> 0x3c)
   t62 = (v4462 >> 0x20)
   t63 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t64 = (v4471 ^ v4449)
   t65 = (v4478 * v4438)
   t66 = (v4251 * v4409)
   t67 = (v4515 - v4489)
   t68 = (v4434 ^ v4485)
   t69 = (v4536 ^ v4529)
   t70 = concat(0x0, ((v4550 == 0) ? 0x1 : 0x0))
   t71 = (v4567 ^ v4565)
   t72 = (v4569 * v4565)
   t73 = (v4580 >> 0x3c)
   t74 = (v4589 >> 0x20)
   t75 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t76 = (v4598 ^ v4576)
   t77 = (v4605 * v4565)
   t78 = (v4612 ^ v4485)
   t79 = (v4623 ^ v4616)
   t80 = concat(0x0, ((v4637 == 0) ? 0x1 : 0x0))
   t81 = (v4632 | v4545)
   t82 = concat(0x5597364e4474b8, ((v4657 == 1) ? 0x1 : 0x0))
   t83 = (v4663 ^ v4661)
   t84 = (v4678 * v4661)
   t85 = (v4689 >> 0x3c)
   t86 = (v4698 >> 0x20)
   t87 = (v4700 >> (zext<64>(extract<7:0>(v4691)) & 0x3f))
   t88 = (v4707 ^ v4685)
   t89 = (v4714 * v4661)
   t90 = (v4721 ^ v4485)
   t91 = concat(0x0, ((v4756 == 0) ? 0x1 : 0x0))
   t92 = concat(0x0, ((v4756 == 1) ? 0x1 : 0x0))
   t93 = (v4799 ^ v4797)
   t94 = (v4801 * v4797)
   t95 = (v4812 >> 0x3c)
   t96 = (v4821 >> 0x20)
   t97 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t98 = (v4830 ^ v4808)
   t99 = (v4837 * v4797)
  t100 = (v4844 ^ v4485)
  t101 = (v4874 - v4866)
  t102 = (v4884 + v4876)
  t103 = (v4898 ^ v4894)
  t104 = (v4900 * v4894)
  t105 = (v4911 >> 0x3c)
  t106 = (v4920 >> 0x20)
  t107 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
  t108 = (v4938 ^ v4936)
  t109 = (v4940 * v4936)
  t110 = (v4951 >> 0x3c)
  t111 = (v4960 >> 0x20)
  t112 = (v4962 >> (zext<64>(extract<7:0>(v4953)) & 0x3f))
  t113 = (v4929 ^ v4907)
  t114 = (v4976 * v4894)
  t115 = (v4969 ^ v4947)
  t116 = (v4987 * v4936)
  t117 = (v4994 ^ v4983)
  t118 = (v5005 ^ v4998)
  t119 = (v5029 ^ v5027)
  t120 = (v5031 * v5027)
  t121 = (v5042 >> 0x3c)
  t122 = (v5051 >> 0x20)
  t123 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
  t124 = (v5060 ^ v5038)
  t125 = (v5067 * v5027)
  t126 = (v5074 ^ v4983)
  t127 = (v5085 ^ v5078)
  t128 = (v4896 ^ v5107)
  t129 = (v5109 * v5107)
  t130 = (v5120 >> 0x3c)
  t131 = (v5129 >> 0x20)
  t132 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
  t133 = (v5138 ^ v5116)
  t134 = (v5145 * v5107)
  t135 = (v5152 ^ v4983)
  t136 = (v5163 ^ v5156)
  t137 = (v5187 | v5014)
  t138 = (v5189 | v5165)
  t139 = concat(0x0, ((v5201 == 0) ? 0x1 : 0x0))
  t140 = (v5298 - v5290)
  t141 = (v5308 + v5300)
  t142 = (v5352 - v5333)
  t143 = (v5381 - v5333)
  t144 = (v5403 ^ v5399)
  t145 = (v5405 * v5399)
  t146 = (v5416 >> 0x3c)
  t147 = (v5425 >> 0x20)
  t148 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
  t149 = (v5434 ^ v5412)
  t150 = (v5450 ^ v5448)
  t151 = (v5452 * v5448)
  t152 = (v5463 >> 0x3c)
  t153 = (v5472 >> 0x20)
  t154 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
  t155 = (v5441 * v5399)
  t156 = (v5481 ^ v5459)
  t157 = (v5492 * v5448)
  t158 = (v5499 ^ v5488)
  t159 = (v5512 ^ v5510)
  t160 = (v5514 * v5510)
  t161 = (v5525 >> 0x3c)
  t162 = (v5534 >> 0x20)
  t163 = (v5536 >> (zext<64>(extract<7:0>(v5527)) & 0x3f))
  t164 = (v5550 ^ v5503)
  t165 = (v5543 ^ v5521)
  t166 = (v5559 * v5510)
  t167 = (v5566 ^ v5488)
  t168 = (v5577 ^ v5570)
  t169 = (v5579 | v5552)
  t170 = (v5595 ^ v5593)
  t171 = (v5599 * v5593)
  t172 = (v5610 >> 0x3c)
  t173 = (v5619 >> 0x20)
  t174 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
  t175 = (v5628 ^ v5606)
  t176 = (v5635 * v5593)
  t177 = (v5642 ^ v5488)
  t178 = (v5653 ^ v5646)
  t179 = (v5655 | v5586)
  t180 = concat(0x0, ((v5697 == 1) ? 0x1 : 0x0))
  t181 = (v5714 ^ v5712)
  t182 = (v5716 * v5712)
  t183 = (v5727 >> 0x3c)
  t184 = (v5736 >> 0x20)
  t185 = (v5738 >> (zext<64>(extract<7:0>(v5729)) & 0x3f))
  t186 = (v5745 ^ v5723)
  t187 = (v5752 * v5712)
  t188 = (v5759 ^ v5488)
  t189 = (v5763 - v5333)
  t190 = (v5794 + v5786)
  t191 = (v5333 + v3034)
  t192 = (v5828 + v5820)
  t193 = (v5872 & v5874)
  t194 = (v5876 + v5876)
  t195 = (v5891 + v5874)
  t196 = (v5893 - v5883)
  t197 = (v5895 & v5905)
  t198 = (v5914 >> 0x29)
  t199 = (v5923 >> 0x28)
  t200 = zext<?>(v5932)
  t201 = zext<?>(v5948)
  t202 = (v5897 & v5905)
  t203 = zext<?>(v5972)
  t204 = zext<?>(v5981)
  t205 = (v5982 << 0x29)
  t206 = (v5990 | v5957)
  t207 = (v6004 * v3164)
  t208 = (v6006 - v5997)
  t209 = (v6018 + v6010)
  t210 = (v6067 - v6034)
  t211 = zext<?>(v6101)
  t212 = zext<?>(v6104)
  t213 = zext<?>(v6112)
  t214 = zext<?>(v6121)
  t215 = zext<?>(v6126)
  t216 = zext<?>(v6134)
  t217 = zext<?>(v6143)
  t218 = zext<?>(v6146)
  t219 = zext<?>(v6155)
  t220 = (v6163 >> 0x16)
  t221 = (v6172 >> 0x15)
  t222 = zext<?>(v6181)
  t223 = concat(0x0, ((v6198 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, (((~(v6215) & ~(v6219)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6223)
  t226 = zext<?>(v6234)
  t227 = zext<?>(v6239)
  t228 = zext<?>(v6247)
  t229 = zext<?>(v6256)
  t230 = zext<?>(v6265)
  t231 = (v6257 << 0x16)
  t232 = (v6156 | v6273)
  t233 = (v6287 >> 0x2c)
  t234 = (v5874 >> 0x2b)
  t235 = zext<?>(v6303)
  t236 = concat(0x0, ((v6320 == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, ((v6340 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v6344)
  t239 = zext<?>(v6352)
  t240 = zext<?>(v6360)
  t241 = zext<?>(v6368)
  t242 = concat(0x0, ((v6389 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v6393)
  t244 = concat(0x0, (((~(v6410) & ~(v6414)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v6418)
  t246 = zext<?>(v6426)
  t247 = zext<?>(v6435)
  t248 = zext<?>(v6444)
  t249 = (v6453 & v6280)
  t250 = zext<?>(v6462)
  t251 = (v6463 << 0x2c)
  t252 = (v6455 - v6034)
  t253 = (v6478 + v6471)
  t254 = (v6539 - v6541)
  t255 = (v6555 * v6541)
  t256 = (v6672 | v5007)
  t257 = (v6674 | v5087)
  t258 = concat(extract<63:8>(v6726), ((v6731 == 1) ? 0x1 : 0x0))
  t259 = concat(extract<63:8>(v6623), 0x0)
  t260 = concat(extract<63:8>(v6623), 0x1)
  t261 = concat(extract<63:8>(v6623), (0x1 | ((v6731 == 1) ? 0x1 : 0x0)))
  t262 = zext<?>(v6809)
  t263 = zext<?>(v6814)
  t264 = concat(0x0, (((v4756 == 0) ? 0x1 : 0x0) | 0x1))
  t265 = (v6842 | v6849)
  t266 = zext<?>(v6858)
  t267 = concat(extract<63:8>(v6859), (((v4637 == 0) ? 0x1 : 0x0) | ((v4550 == 0) ? 0x1 : 0x0)))
  t268 = (v6824 | v6861)
  t269 = concat(0x0, ((((v4756 == 0) ? 0x1 : 0x0) | 0x1) | (((v4637 == 0) ? 0x1 : 0x0) | ((v4550 == 0) ? 0x1 : 0x0))))
  t270 = zext<?>(v6885)
  t271 = zext<?>(v6888)
  t272 = (v6896 * v6689)
  t273 = (v6851 | v6870)
  t274 = (v6933 * v6926)
  t275 = (v6939 + v6935)
  t276 = (v6941 * v3125)
  t277 = (v6531 - v3216)
  t278 = (v7113 - v4231)
  t279 = (v7127 * v4409)
  t280 = (v7129 + v7133)
  t281 = (v7210 * v6926)
  t282 = (v7216 + v7212)
  t283 = (v7252 - v7245)
  t284 = (v7262 + v7254)
  t285 = (v7294 + v7288)
  t286 = (v7325 ^ v7321)
  t287 = (v7327 * v7321)
  t288 = (v7338 >> 0x3c)
  t289 = (v7347 >> 0x20)
  t290 = (v7349 >> (zext<64>(extract<7:0>(v7340)) & 0x3f))
  t291 = (v7356 ^ v7334)
  t292 = (v7323 ^ v7370)
  t293 = (v7372 * v7370)
  t294 = (v7383 >> 0x3c)
  t295 = (v7392 >> 0x20)
  t296 = (v7394 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t297 = (v7363 * v7321)
  t298 = (v7401 ^ v7379)
  t299 = (v7412 * v7370)
  t300 = (v7419 ^ v7408)
  t301 = (v7430 ^ v7423)
  t302 = (v7439 * v7432)
  t303 = (v7441 - v7447)
  t304 = (v7463 + v7455)
  t305 = (v7483 - v7447)
  t306 = (v7481 - v7447)
  t307 = (v7624 - v7616)
  t308 = (v7634 + v7626)
  t309 = (v7656 - v7648)
  t310 = (v7666 + v7658)
  t311 = (v7682 + v7648)
  t312 = (v7692 - v7684)
  t313 = (v7648 + v7680)
  t314 = (v7718 + v7710)
  t315 = (v7772 * v4409)
  t316 = (v7788 + v7780)
  t317 = (v7133 + v7802)
  t318 = (v7830 + v7822)
  t319 = (v7852 + v7844)
  t320 = (v7874 + v7866)
  t321 = (v7774 + v3112)
  t322 = (v7944 + v7936)
  t323 = (v7946 + v5853)
  t324 = (v8114 * v8112)
  t325 = (v8120 >> 0x20)
  t326 = (v8129 >> 0x3c)
  t327 = (v8122 >> (zext<64>(extract<7:0>(v8131)) & 0x3f))
  t328 = (v8138 ^ v8116)
  t329 = (v8145 * v8112)
  t330 = (v8152 ^ v8110)
  t331 = (v8163 * v8156)
  t332 = (v8169 ^ v8110)
  t333 = (v8171 ^ v8165)
  t334 = zext<?>(v8185)
  t335 = zext<?>(v8190)
  t336 = (v8198 * v8156)
  t337 = (v8204 - v8200)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2058)
  t360 = extract<55:48>(v2058)
  t361 = extract<47:40>(v2058)
  t362 = extract<39:32>(v2058)
  t363 = extract<31:24>(v2058)
  t364 = extract<23:16>(v2058)
  t365 = extract<15:8>(v2058)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2403)
  t402 = extract<55:48>(v2403)
  t403 = extract<47:40>(v2403)
  t404 = extract<39:32>(v2403)
  t405 = extract<31:24>(v2403)
  t406 = extract<23:16>(v2403)
  t407 = extract<15:8>(v2403)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2049)
  t416 = extract<55:48>(v2049)
  t417 = extract<47:40>(v2049)
  t418 = extract<39:32>(v2049)
  t419 = extract<31:24>(v2049)
  t420 = extract<23:16>(v2049)
  t421 = extract<15:8>(v2049)
  t422 = extract<63:56>(v3047)
  t423 = extract<55:48>(v3047)
  t424 = extract<47:40>(v3047)
  t425 = extract<39:32>(v3047)
  t426 = extract<31:24>(v3047)
  t427 = extract<23:16>(v3047)
  t428 = extract<15:8>(v3047)
  t429 = extract<63:56>(v3060)
  t430 = extract<55:48>(v3060)
  t431 = extract<47:40>(v3060)
  t432 = extract<39:32>(v3060)
  t433 = extract<31:24>(v3060)
  t434 = extract<23:16>(v3060)
  t435 = extract<15:8>(v3060)
  t436 = extract<63:56>(v3086)
  t437 = extract<55:48>(v3086)
  t438 = extract<47:40>(v3086)
  t439 = extract<39:32>(v3086)
  t440 = extract<31:24>(v3086)
  t441 = extract<23:16>(v3086)
  t442 = extract<15:8>(v3086)
  t443 = extract<63:56>(v3099)
  t444 = extract<55:48>(v3099)
  t445 = extract<47:40>(v3099)
  t446 = extract<39:32>(v3099)
  t447 = extract<31:24>(v3099)
  t448 = extract<23:16>(v3099)
  t449 = extract<15:8>(v3099)
  t450 = extract<63:56>(v3125)
  t451 = extract<55:48>(v3125)
  t452 = extract<47:40>(v3125)
  t453 = extract<39:32>(v3125)
  t454 = extract<31:24>(v3125)
  t455 = extract<23:16>(v3125)
  t456 = extract<15:8>(v3125)
  t457 = extract<63:56>(v3151)
  t458 = extract<55:48>(v3151)
  t459 = extract<47:40>(v3151)
  t460 = extract<39:32>(v3151)
  t461 = extract<31:24>(v3151)
  t462 = extract<23:16>(v3151)
  t463 = extract<15:8>(v3151)
  t464 = extract<63:56>(v3164)
  t465 = extract<55:48>(v3164)
  t466 = extract<47:40>(v3164)
  t467 = extract<39:32>(v3164)
  t468 = extract<31:24>(v3164)
  t469 = extract<23:16>(v3164)
  t470 = extract<15:8>(v3164)
  t471 = extract<63:56>(v3190)
  t472 = extract<55:48>(v3190)
  t473 = extract<47:40>(v3190)
  t474 = extract<39:32>(v3190)
  t475 = extract<31:24>(v3190)
  t476 = extract<23:16>(v3190)
  t477 = extract<15:8>(v3190)
  t478 = extract<63:56>(v3203)
  t479 = extract<55:48>(v3203)
  t480 = extract<47:40>(v3203)
  t481 = extract<39:32>(v3203)
  t482 = extract<31:24>(v3203)
  t483 = extract<23:16>(v3203)
  t484 = extract<15:8>(v3203)
  t485 = extract<63:56>(v3216)
  t486 = extract<55:48>(v3216)
  t487 = extract<47:40>(v3216)
  t488 = extract<39:32>(v3216)
  t489 = extract<31:24>(v3216)
  t490 = extract<23:16>(v3216)
  t491 = extract<15:8>(v3216)
  t492 = extract<63:56>(v4231)
  t493 = extract<55:48>(v4231)
  t494 = extract<47:40>(v4231)
  t495 = extract<39:32>(v4231)
  t496 = extract<31:24>(v4231)
  t497 = extract<23:16>(v4231)
  t498 = extract<15:8>(v4231)
  t499 = (v4337 - v4344)
  t500 = extract<31:0>(v3060)
  t501 = (extract<31:0>(v4366) & extract<31:0>(v4273))
  t502 = extract<63:56>(v4409)
  t503 = extract<55:48>(v4409)
  t504 = extract<47:40>(v4409)
  t505 = extract<39:32>(v4409)
  t506 = extract<31:24>(v4408)
  t507 = extract<23:16>(v4408)
  t508 = extract<15:8>(v4408)
  t509 = extract<63:56>(v4362)
  t510 = extract<55:48>(v4362)
  t511 = extract<47:40>(v4362)
  t512 = extract<39:32>(v4362)
  t513 = (v4734 - v4741)
  t514 = extract<63:56>(v4848)
  t515 = extract<55:48>(v4848)
  t516 = extract<47:40>(v4848)
  t517 = extract<39:32>(v4848)
  t518 = extract<31:24>(v4848)
  t519 = extract<23:16>(v4848)
  t520 = extract<15:8>(v4848)
  t521 = extract<63:56>(v5007)
  t522 = extract<55:48>(v5007)
  t523 = extract<47:40>(v5007)
  t524 = extract<39:32>(v5007)
  t525 = extract<31:24>(v5007)
  t526 = extract<23:16>(v5007)
  t527 = extract<15:8>(v5007)
  t528 = extract<63:56>(v5087)
  t529 = extract<55:48>(v5087)
  t530 = extract<47:40>(v5087)
  t531 = extract<39:32>(v5087)
  t532 = extract<31:24>(v5087)
  t533 = extract<23:16>(v5087)
  t534 = extract<15:8>(v5087)
  t535 = extract<63:56>(v5165)
  t536 = extract<55:48>(v5165)
  t537 = extract<47:40>(v5165)
  t538 = extract<39:32>(v5165)
  t539 = extract<31:24>(v5165)
  t540 = extract<23:16>(v5165)
  t541 = extract<15:8>(v5165)
  t542 = extract<63:56>(v5853)
  t543 = extract<55:48>(v5853)
  t544 = extract<47:40>(v5853)
  t545 = extract<39:32>(v5853)
  t546 = extract<31:24>(v5853)
  t547 = extract<23:16>(v5853)
  t548 = extract<15:8>(v5853)
  t549 = (extract<31:0>(v5925) & 0x2e7533)
  t550 = (v5907 - v5891)
  t551 = (extract<31:0>(v5916) + zext<?>(v5942))
  t552 = (v5907 - v5957)
  t553 = (v5948 - (v5932 + zext<?>(v5966)))
  t554 = (v5972 + 0x573a99)
  t555 = extract<31:0>(v5874)
  t556 = (v6101 & 0x123d61)
  t557 = (v6104 + v6104)
  t558 = extract<31:0>((v6099 + v5874))
  t559 = (v6121 & 0x3fffff)
  t560 = -(v6112)
  t561 = extract<31:0>((v6135 + v5874))
  t562 = (v6143 + 0x123d61)
  t563 = (v6146 & 0x3fffff)
  t564 = (extract<31:0>(v6174) & 0x2e2286)
  t565 = (v6126 - 0x123d61)
  t566 = (v6155 - v6126)
  t567 = (extract<31:0>(v6165) + extract<31:0>(v6204))
  t568 = extract<31:0>((v6224 + v6232))
  t569 = (v6234 & 0x3fffff)
  t570 = (v6234 - v6181)
  t571 = (v6247 - extract<31:0>(v6221))
  t572 = (0x3fffff & v6256)
  t573 = (extract<31:0>(v6296) & 0xd2d69)
  t574 = (v6239 - 0x371143)
  t575 = (v6223 & 0x3fffff)
  t576 = (extract<31:0>(v6342) & extract<31:0>(v6204))
  t577 = (v6344 | extract<31:0>(v6326))
  t578 = (v6181 | extract<31:0>(v6221))
  t579 = -(v6360)
  t580 = (v6368 & 0x3fffff)
  t581 = (extract<31:0>(v6391) & extract<31:0>(v6221))
  t582 = (v6265 - v6239)
  t583 = (extract<31:0>(v6416) | v6393)
  t584 = (v6418 + v6303)
  t585 = (v6352 + extract<31:0>(v6289))
  t586 = (v6435 - v6426)
  t587 = (v6444 + 0x696b4)
  t588 = extract<63:56>(v6746)
  t589 = extract<55:48>(v6746)
  t590 = extract<47:40>(v6746)
  t591 = extract<39:32>(v6746)
  t592 = extract<31:24>(v6746)
  t593 = extract<23:16>(v6746)
  t594 = extract<15:8>(v6746)
  t595 = extract<63:56>(v6510)
  t596 = extract<55:48>(v6510)
  t597 = extract<47:40>(v6510)
  t598 = extract<39:32>(v6510)
  t599 = extract<31:24>(v6510)
  t600 = extract<23:16>(v6510)
  t601 = extract<15:8>(v6510)
  t602 = extract<63:56>(v6623)
  t603 = extract<55:48>(v6623)
  t604 = extract<47:40>(v6623)
  t605 = extract<39:32>(v6623)
  t606 = extract<31:24>(v6623)
  t607 = extract<23:16>(v6623)
  t608 = extract<15:8>(v6623)
  t609 = (0x1 | ((v6731 == 1) ? 0x1 : 0x0))
  t610 = zext<?>(v6808)
  t611 = (0x1 & v6809)
  t612 = extract<31:0>(v6849)
  t613 = ((((v4756 == 0) ? 0x1 : 0x0) | 0x1) | (((v4637 == 0) ? 0x1 : 0x0) | ((v4550 == 0) ? 0x1 : 0x0)))
  t614 = zext<?>(v6884)
  t615 = (v6885 & v6814)
  t616 = extract<63:56>(v6907)
  t617 = extract<55:48>(v6907)
  t618 = extract<47:40>(v6907)
  t619 = extract<39:32>(v6907)
  t620 = extract<31:24>(v6907)
  t621 = extract<23:16>(v6907)
  t622 = extract<15:8>(v6907)
  t623 = extract<63:56>(v6949)
  t624 = extract<55:48>(v6949)
  t625 = extract<47:40>(v6949)
  t626 = extract<39:32>(v6949)
  t627 = extract<31:24>(v6949)
  t628 = extract<23:16>(v6949)
  t629 = extract<15:8>(v6949)
  t630 = extract<63:56>(v7302)
  t631 = extract<55:48>(v7302)
  t632 = extract<47:40>(v7302)
  t633 = extract<39:32>(v7302)
  t634 = extract<31:24>(v7302)
  t635 = extract<23:16>(v7302)
  t636 = extract<15:8>(v7302)
  t637 = extract<63:56>(v7597)
  t638 = extract<55:48>(v7597)
  t639 = extract<47:40>(v7597)
  t640 = extract<39:32>(v7597)
  t641 = extract<31:24>(v7597)
  t642 = extract<23:16>(v7597)
  t643 = extract<15:8>(v7597)
  t644 = extract<63:56>(v7732)
  t645 = extract<55:48>(v7732)
  t646 = extract<47:40>(v7732)
  t647 = extract<39:32>(v7732)
  t648 = extract<31:24>(v7732)
  t649 = extract<23:16>(v7732)
  t650 = extract<15:8>(v7732)
  t651 = extract<63:56>(v8008)
  t652 = extract<55:48>(v8008)
  t653 = extract<47:40>(v8008)
  t654 = extract<39:32>(v8008)
  t655 = extract<31:24>(v8008)
  t656 = extract<23:16>(v8008)
  t657 = extract<15:8>(v8008)
  t658 = extract<63:56>(v8040)
  t659 = extract<55:48>(v8040)
  t660 = extract<47:40>(v8040)
  t661 = extract<39:32>(v8040)
  t662 = extract<31:24>(v8040)
  t663 = extract<23:16>(v8040)
  t664 = extract<15:8>(v8040)
  t665 = extract<63:56>(v8038)
  t666 = extract<55:48>(v8038)
  t667 = extract<47:40>(v8038)
  t668 = extract<39:32>(v8038)
  t669 = extract<31:24>(v8038)
  t670 = extract<23:16>(v8038)
  t671 = extract<15:8>(v8038)
  t672 = (extract<31:0>(v8156) * 0x1bc8fa45)
  t673 = (v8185 ^ 0x55648713)
  t674 = extract<7:0>(v8200)
  t675 = (0x2 * extract<7:0>(v8200))
  t676 = (0x3 * extract<7:0>(v8200))
  t677 = (0x4 * extract<7:0>(v8200))
  t678 = (0x5 * extract<7:0>(v8200))
  t679 = (0x6 * extract<7:0>(v8200))
  t680 = (0x7 * extract<7:0>(v8200))
  t681 = (0x8 * extract<7:0>(v8200))
  t682 = (0x9 * extract<7:0>(v8200))
  t683 = (0xa * extract<7:0>(v8200))
  t684 = (0xb * extract<7:0>(v8200))
  t685 = (0xc * extract<7:0>(v8200))
  t686 = (0xd * extract<7:0>(v8200))
  t687 = (0xe * extract<7:0>(v8200))
  t688 = (0xf * extract<7:0>(v8200))
  t689 = (0x10 * extract<7:0>(v8200))
  t690 = (0x11 * extract<7:0>(v8200))
  t691 = (0x12 * extract<7:0>(v8200))
  t692 = (0x13 * extract<7:0>(v8200))
  t693 = (0x14 * extract<7:0>(v8200))
  t694 = (0x15 * extract<7:0>(v8200))
  t695 = (0x16 * extract<7:0>(v8200))
  t696 = (0x17 * extract<7:0>(v8200))
  t697 = (0x18 * extract<7:0>(v8200))
  t698 = (0x19 * extract<7:0>(v8200))
  t699 = (0x1a * extract<7:0>(v8200))
  t700 = (0x1b * extract<7:0>(v8200))
  t701 = (0x1c * extract<7:0>(v8200))
  t702 = (0x1d * extract<7:0>(v8200))
  t703 = (0x1e * extract<7:0>(v8200))
  t704 = (0x1f * extract<7:0>(v8200))
  t705 = (0x20 * extract<7:0>(v8200))
  t706 = (0x21 * extract<7:0>(v8200))
  t707 = (0x22 * extract<7:0>(v8200))
  t708 = (0x23 * extract<7:0>(v8200))
  t709 = (0x24 * extract<7:0>(v8200))
  t710 = (0x25 * extract<7:0>(v8200))
  t711 = (0x26 * extract<7:0>(v8200))
  t712 = (0x27 * extract<7:0>(v8200))
  t713 = (0x28 * extract<7:0>(v8200))
  t714 = (0x29 * extract<7:0>(v8200))
  t715 = (0x2a * extract<7:0>(v8200))
  t716 = (0x2b * extract<7:0>(v8200))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420ce97c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a11a09: mov rbp, rsp
    rbp = v2783;

    // 0x140a11a13: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140a11a2a: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x140a11a6b: mov r8, rdx
    r8 = v2873;

    // 0x140a11a7c: mov rsi, r13
    rsi = v2805;

    // 0x140a11aa9: add r9, r8
    r9 = v2877;

    // 0x140a11aeb: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140a11af6: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140a11b02: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x140a11b1a: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140a11b26: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140a11b32: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140a11b41: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140a11b4d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140a11b59: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x140a11b68: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140a11b83: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x140a11b92: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140a11b9e: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140a11bb9: mov r11, r15
    r11 = v2871;

    // 0x140a11bfb: add r9, r14
    r9 = v3314;

    // 0x140a11bfe: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3021;

    // 0x140a11c06: sub r9, r15
    r9 = v3322;

    // 0x140a11c0c: add r10, r15
    r10 = v3344;

    // 0x140a11c13: add r10, r9
    r10 = v3352;

    // 0x140a11c16: mov r9, r8
    r9 = v3125;

    // 0x140a11c19: mov r8, qword ptr [rbp - 0x50]
    r8 = v3138;

    // 0x140a11c1d: sub r9, r8
    r9 = v3372;

    // 0x140a11c24: add r9, r8
    r9 = v3374;

    // 0x140a11c76: add r9, rsi
    r9 = v3467;

    // 0x140a11c80: sub r9, r11
    r9 = v3475;

    // 0x140a11c83: add rdi, r11
    rdi = v3483;

    // 0x140a11c86: mov r14, rbx
    r14 = v2869;

    // 0x140a11c8d: add rdi, r9
    rdi = v3503;

    // 0x140a11cdc: mov r11, r8
    r11 = v3374;

    // 0x140a11cdf: xor r11, r9
    r11 = v3590;

    // 0x140a11ce6: mov rcx, r11
    rcx = v3601;

    // 0x140a11ced: mov r10, r11
    r10 = v3601;

    // 0x140a11cf4: shr r10, cl
    r10 = v3616;

    // 0x140a11cfb: mov r13, r14
    r13 = v3511;

    // 0x140a11d02: add rbx, rsi
    rbx = v3582;

    // 0x140a11d16: mov r11, r8
    r11 = v3374;

    // 0x140a11d19: xor r11, r9
    r11 = v3666;

    // 0x140a11d20: mov rcx, r11
    rcx = v3677;

    // 0x140a11d27: mov rsi, r11
    rsi = v3677;

    // 0x140a11d45: mov r11, r8
    r11 = v3374;

    // 0x140a11d48: xor r11, r9
    r11 = v3724;

    // 0x140a11d4f: mov rcx, r11
    rcx = v3735;

    // 0x140a11d56: mov r14, r11
    r14 = v3735;

    // 0x140a11d8b: mov rdx, qword ptr [rbp - 8]
    rdx = v3164;

    // 0x140a11d8f: sub r10, rdx
    r10 = t1;

    // 0x140a11d95: or rax, rcx
    rax = v3766;

    // 0x140a11dad: mov r14, r8
    r14 = v3374;

    // 0x140a11db0: xor r14, r11
    r14 = v3839;

    // 0x140a11db7: mov rcx, r14
    rcx = v3850;

    // 0x140a11dbe: mov r15, r14
    r15 = v3850;

    // 0x140a11dfe: imul r10, r11
    r10 = v3804;

    // 0x140a11e02: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2991;

    // 0x140a11e06: or rcx, r13
    rcx = v3950;

    // 0x140a11e10: sub r13, rdx
    r13 = t2;

    // 0x140a11e13: mov r8, rdx
    r8 = v3802;

    // 0x140a11e16: sub r13, r10
    r13 = t3;

    // 0x140a11e19: imul r13, rcx
    r13 = v3971;

    // 0x140a11e27: mov rax, qword ptr [rbp - 0x18]
    rax = v3099;

    // 0x140a11e2b: mov r9, rax
    r9 = v3985;

    // 0x140a11e2e: xor r9, rdi
    r9 = t4;

    // 0x140a11e31: imul r9, rdi
    r9 = t5;

    // 0x140a11e35: mov rcx, r9
    rcx = v3996;

    // 0x140a11e38: shr rcx, 0x3c
    rcx = t6;

    // 0x140a11e3c: mov rdx, r9
    rdx = v3996;

    // 0x140a11e3f: shr rdx, 0x20
    rdx = t7;

    // 0x140a11e43: shr rdx, cl
    rdx = t8;

    // 0x140a11e46: xor rdx, r9
    rdx = t9;

    // 0x140a11e53: mov r14, rax
    r14 = v3985;

    // 0x140a11e56: mov rbx, rax
    rbx = v3985;

    // 0x140a11e59: xor r14, r9
    r14 = t10;

    // 0x140a11e5c: imul r14, r9
    r14 = t11;

    // 0x140a11e60: mov rcx, r14
    rcx = v4045;

    // 0x140a11e63: shr rcx, 0x3c
    rcx = t12;

    // 0x140a11e67: mov rax, r14
    rax = v4045;

    // 0x140a11e6a: shr rax, 0x20
    rax = t13;

    // 0x140a11e6e: shr rax, cl
    rax = t14;

    // 0x140a11e71: imul rdx, rdi
    rdx = t15;

    // 0x140a11e75: xor rax, r14
    rax = t16;

    // 0x140a11e78: imul rax, r9
    rax = t17;

    // 0x140a11e86: mov r9, rbx
    r9 = v4036;

    // 0x140a11e89: xor r9, rdi
    r9 = t18;

    // 0x140a11e8c: imul r9, rdi
    r9 = t19;

    // 0x140a11e90: mov rcx, r9
    rcx = v4100;

    // 0x140a11e93: shr rcx, 0x3c
    rcx = t20;

    // 0x140a11e97: mov r14, r9
    r14 = v4100;

    // 0x140a11e9a: shr r14, 0x20
    r14 = t21;

    // 0x140a11e9e: shr r14, cl
    r14 = t22;

    // 0x140a11ea1: xor r14, r9
    r14 = t23;

    // 0x140a11ea4: imul r14, rdi
    r14 = t24;

    // 0x140a11ea8: xor r14, rdx
    r14 = t25;

    // 0x140a11eb5: xor r9, r14
    r9 = t26;

    // 0x140a11ec2: mov r14, rbx
    r14 = v4036;

    // 0x140a11ec5: xor r14, rdi
    r14 = t27;

    // 0x140a11ec8: imul r14, rdi
    r14 = t28;

    // 0x140a11ecc: mov rcx, r14
    rcx = v4167;

    // 0x140a11ecf: shr rcx, 0x3c
    rcx = t29;

    // 0x140a11ed3: mov r15, r14
    r15 = v4167;

    // 0x140a11ed6: shr r15, 0x20
    r15 = t30;

    // 0x140a11eda: shr r15, cl
    r15 = t31;

    // 0x140a11edd: xor r15, r14
    r15 = t32;

    // 0x140a11ee0: imul r15, rdi
    r15 = t33;

    // 0x140a11ee4: xor r15, rdx
    r15 = t34;

    // 0x140a11ef1: xor rcx, r15
    rcx = t35;

    // 0x140a11ef4: add r10, r8
    r10 = t36;

    // 0x140a11ef7: xor rax, rdx
    rax = t37;

    // 0x140a11f08: add rdi, rax
    rdi = t38;

    // 0x140a11f0e: or rcx, r9
    rcx = t39;

    // 0x140a11f11: sete r14b
    r14 = t40;

    // 0x140a11f26: mov r12, rbx
    r12 = v4036;

    // 0x140a11f29: xor r12, r9
    r12 = t41;

    // 0x140a11f2c: imul r12, r9
    r12 = t42;

    // 0x140a11f30: mov rcx, r12
    rcx = v4297;

    // 0x140a11f33: shr rcx, 0x3c
    rcx = t43;

    // 0x140a11f37: mov r15, r12
    r15 = v4297;

    // 0x140a11f3a: shr r15, 0x20
    r15 = t44;

    // 0x140a11f3e: shr r15, cl
    r15 = t45;

    // 0x140a11f41: xor r15, r12
    r15 = t46;

    // 0x140a11f44: imul r15, r9
    r15 = t47;

    // 0x140a11f48: xor r15, rdx
    r15 = t48;

    // 0x140a11f5a: mov ebx, dword ptr [r13 + r10]
    rbx = t49;

    // 0x140a11f5f: sete al
    rax = t50;

    // 0x140a11f62: mov r8, rax
    r8 = v4364;

    // 0x140a11f6f: mov rdx, rbx
    rdx = v4362;

    // 0x140a11f72: xor rdx, rax
    rdx = t51;

    // 0x140a11f75: imul rdx, rax
    rdx = t52;

    // 0x140a11f79: mov rcx, rdx
    rcx = v4379;

    // 0x140a11f7c: shr rcx, 0x3c
    rcx = t53;

    // 0x140a11f80: mov r9, rdx
    r9 = v4379;

    // 0x140a11f83: shr r9, 0x20
    r9 = t54;

    // 0x140a11f87: shr r9, cl
    r9 = t55;

    // 0x140a11f8a: and r8d, r14d
    r8 = t56;

    // 0x140a11f91: xor r9, rdx
    r9 = t57;

    // 0x140a11f94: imul r9, rax
    r9 = t58;

    // 0x140a11fa2: mov r10, rbx
    r10 = v4362;

    // 0x140a11fa5: xor r10, rax
    r10 = t59;

    // 0x140a11fa8: imul r10, rax
    r10 = t60;

    // 0x140a11fac: mov rcx, r10
    rcx = v4449;

    // 0x140a11faf: shr rcx, 0x3c
    rcx = t61;

    // 0x140a11fb3: mov rdx, r10
    rdx = v4449;

    // 0x140a11fb6: shr rdx, 0x20
    rdx = t62;

    // 0x140a11fba: shr rdx, cl
    rdx = t63;

    // 0x140a11fbd: xor rdx, r10
    rdx = t64;

    // 0x140a11fc0: imul rdx, rax
    rdx = t65;

    // 0x140a11fc4: imul rdi, r8
    rdi = t66;

    // 0x140a11fc8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x140a11fcc: mov r13, qword ptr [rbp - 0x10]
    r13 = v3021;

    // 0x140a11fe1: sub rax, rdi
    rax = t67;

    // 0x140a11fe8: xor r9, rdx
    r9 = t68;

    // 0x140a11ff7: xor r10, r9
    r10 = t69;

    // 0x140a11ffa: setne cl
    rcx = t70;

    // 0x140a1200e: mov r14, rbx
    r14 = v4362;

    // 0x140a12011: xor r14, r9
    r14 = t71;

    // 0x140a12014: imul r14, r9
    r14 = t72;

    // 0x140a12018: mov rcx, r14
    rcx = v4576;

    // 0x140a1201b: shr rcx, 0x3c
    rcx = t73;

    // 0x140a1201f: mov r15, r14
    r15 = v4576;

    // 0x140a12022: shr r15, 0x20
    r15 = t74;

    // 0x140a12026: shr r15, cl
    r15 = t75;

    // 0x140a12029: xor r15, r14
    r15 = t76;

    // 0x140a1202c: imul r15, r9
    r15 = t77;

    // 0x140a12030: xor r15, rdx
    r15 = t78;

    // 0x140a12040: xor rcx, r15
    rcx = t79;

    // 0x140a12043: setne r8b
    r8 = t80;

    // 0x140a1204e: or rcx, r10
    rcx = t81;

    // 0x140a12051: sete r9b
    r9 = t82;

    // 0x140a1205f: mov r14, rbx
    r14 = v4362;

    // 0x140a12062: mov r12, rbx
    r12 = v4362;

    // 0x140a1206c: xor r14, r10
    r14 = t83;

    // 0x140a1206f: imul r14, r10
    r14 = t84;

    // 0x140a12073: mov rcx, r14
    rcx = v4685;

    // 0x140a12076: shr rcx, 0x3c
    rcx = t85;

    // 0x140a1207a: mov r15, r14
    r15 = v4685;

    // 0x140a1207d: shr r15, 0x20
    r15 = t86;

    // 0x140a12081: shr r15, cl
    r15 = t87;

    // 0x140a12084: xor r15, r14
    r15 = t88;

    // 0x140a12087: imul r15, r10
    r15 = t89;

    // 0x140a12091: xor r15, rdx
    r15 = t90;

    // 0x140a120a4: setne r8b
    r8 = t91;

    // 0x140a120b5: sete r8b
    r8 = t92;

    // 0x140a120bf: mov rbx, r8
    rbx = v4777;

    // 0x140a120d0: mov r10, r12
    r10 = v4665;

    // 0x140a120d3: xor r10, r9
    r10 = t93;

    // 0x140a120d6: imul r10, r9
    r10 = t94;

    // 0x140a120da: mov rcx, r10
    rcx = v4808;

    // 0x140a120dd: shr rcx, 0x3c
    rcx = t95;

    // 0x140a120e1: mov r8, r10
    r8 = v4808;

    // 0x140a120e4: shr r8, 0x20
    r8 = t96;

    // 0x140a120e8: shr r8, cl
    r8 = t97;

    // 0x140a120eb: xor r8, r10
    r8 = t98;

    // 0x140a120ee: imul r8, r9
    r8 = t99;

    // 0x140a120f2: xor r8, rdx
    r8 = t100;

    // 0x140a120fc: add rax, rdi
    rax = v4489;

    // 0x140a120ff: mov rcx, r8
    rcx = v4848;

    // 0x140a12102: sub rcx, rax
    rcx = t101;

    // 0x140a1210f: add rdx, rcx
    rdx = t102;

    // 0x140a1211c: mov r8, qword ptr [rbp - 0x20]
    r8 = v3203;

    // 0x140a12120: mov r10, r8
    r10 = v4896;

    // 0x140a12123: xor r10, r9
    r10 = t103;

    // 0x140a12126: imul r10, r9
    r10 = t104;

    // 0x140a1212a: mov rcx, r10
    rcx = v4907;

    // 0x140a1212d: shr rcx, 0x3c
    rcx = t105;

    // 0x140a12131: mov rdi, r10
    rdi = v4907;

    // 0x140a12134: shr rdi, 0x20
    rdi = t106;

    // 0x140a12138: shr rdi, cl
    rdi = t107;

    // 0x140a12145: mov r15, r8
    r15 = v4896;

    // 0x140a12148: xor r15, r14
    r15 = t108;

    // 0x140a1214b: imul r15, r14
    r15 = t109;

    // 0x140a1214f: mov rcx, r15
    rcx = v4947;

    // 0x140a12152: shr rcx, 0x3c
    rcx = t110;

    // 0x140a12156: mov r12, r15
    r12 = v4947;

    // 0x140a12159: shr r12, 0x20
    r12 = t111;

    // 0x140a1215d: shr r12, cl
    r12 = t112;

    // 0x140a12160: xor rdi, r10
    rdi = t113;

    // 0x140a12163: imul rdi, r9
    rdi = t114;

    // 0x140a12167: xor r12, r15
    r12 = t115;

    // 0x140a1216a: imul r12, r14
    r12 = t116;

    // 0x140a1216e: xor r12, rdi
    r12 = t117;

    // 0x140a1217b: xor rcx, r12
    rcx = t118;

    // 0x140a1217e: mov r12, rcx
    r12 = v5007;

    // 0x140a12192: mov r10, r8
    r10 = v4896;

    // 0x140a12195: xor r10, r9
    r10 = t119;

    // 0x140a12198: imul r10, r9
    r10 = t120;

    // 0x140a1219c: mov rcx, r10
    rcx = v5038;

    // 0x140a1219f: shr rcx, 0x3c
    rcx = t121;

    // 0x140a121a3: mov r14, r10
    r14 = v5038;

    // 0x140a121a6: shr r14, 0x20
    r14 = t122;

    // 0x140a121aa: shr r14, cl
    r14 = t123;

    // 0x140a121ad: xor r14, r10
    r14 = t124;

    // 0x140a121b0: imul r14, r9
    r14 = t125;

    // 0x140a121b4: xor r14, rdi
    r14 = t126;

    // 0x140a121c1: xor rcx, r14
    rcx = t127;

    // 0x140a121c4: mov r14, rcx
    r14 = v5087;

    // 0x140a121d8: xor r8, r9
    r8 = t128;

    // 0x140a121db: imul r8, r9
    r8 = t129;

    // 0x140a121df: mov rcx, r8
    rcx = v5116;

    // 0x140a121e2: shr rcx, 0x3c
    rcx = t130;

    // 0x140a121e6: mov r10, r8
    r10 = v5116;

    // 0x140a121e9: shr r10, 0x20
    r10 = t131;

    // 0x140a121ed: shr r10, cl
    r10 = t132;

    // 0x140a121f0: xor r10, r8
    r10 = t133;

    // 0x140a121f3: imul r10, r9
    r10 = t134;

    // 0x140a121f7: xor r10, rdi
    r10 = t135;

    // 0x140a12204: xor rdi, r10
    rdi = t136;

    // 0x140a12212: mov rcx, r14
    rcx = v5094;

    // 0x140a12215: or rcx, r12
    rcx = t137;

    // 0x140a12218: or rcx, rdi
    rcx = t138;

    // 0x140a12221: setne r15b
    r15 = t139;

    // 0x140a12235: mov r8, qword ptr [rbp - 0x50]
    r8 = v3138;

    // 0x140a12239: xor r8, rdi
    r8 = v5221;

    // 0x140a12240: mov rcx, r8
    rcx = v5232;

    // 0x140a12247: mov r9, r8
    r9 = v5232;

    // 0x140a12262: add rdx, rax
    rdx = v4866;

    // 0x140a12265: mov rcx, r9
    rcx = v5272;

    // 0x140a12268: sub rcx, rdx
    rcx = t140;

    // 0x140a12275: add rax, rcx
    rax = t141;

    // 0x140a12280: add rax, rdx
    rax = v5290;

    // 0x140a12283: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x140a12287: mov r12, qword ptr [rbp - 0x38]
    r12 = v3511;

    // 0x140a12298: sub rdx, rax
    rdx = t142;

    // 0x140a122a2: mov r14, rcx
    r14 = v5362;

    // 0x140a122b3: sub rsi, rax
    rsi = t143;

    // 0x140a122b6: sub rsi, rdx
    rsi = v5383;

    // 0x140a122c3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3125;

    // 0x140a122c7: mov r8, rbx
    r8 = v5401;

    // 0x140a122ca: xor r8, rdi
    r8 = t144;

    // 0x140a122cd: imul r8, rdi
    r8 = t145;

    // 0x140a122d1: mov rcx, r8
    rcx = v5412;

    // 0x140a122d4: shr rcx, 0x3c
    rcx = t146;

    // 0x140a122d8: mov r11, r8
    r11 = v5412;

    // 0x140a122db: shr r11, 0x20
    r11 = t147;

    // 0x140a122df: shr r11, cl
    r11 = t148;

    // 0x140a122e2: xor r11, r8
    r11 = t149;

    // 0x140a122ef: mov r10, rbx
    r10 = v5401;

    // 0x140a122f2: xor r10, r9
    r10 = t150;

    // 0x140a122f5: imul r10, r9
    r10 = t151;

    // 0x140a122f9: mov rcx, r10
    rcx = v5459;

    // 0x140a122fc: shr rcx, 0x3c
    rcx = t152;

    // 0x140a12300: mov r8, r10
    r8 = v5459;

    // 0x140a12303: shr r8, 0x20
    r8 = t153;

    // 0x140a12307: shr r8, cl
    r8 = t154;

    // 0x140a1230a: imul r11, rdi
    r11 = t155;

    // 0x140a1230e: xor r8, r10
    r8 = t156;

    // 0x140a12311: imul r8, r9
    r8 = t157;

    // 0x140a12315: xor r8, r11
    r8 = t158;

    // 0x140a12322: mov r9, rbx
    r9 = v5401;

    // 0x140a12325: xor r9, rdi
    r9 = t159;

    // 0x140a12328: imul r9, rdi
    r9 = t160;

    // 0x140a1232c: mov rcx, r9
    rcx = v5521;

    // 0x140a1232f: shr rcx, 0x3c
    rcx = t161;

    // 0x140a12333: mov r10, r9
    r10 = v5521;

    // 0x140a12336: shr r10, 0x20
    r10 = t162;

    // 0x140a1233a: shr r10, cl
    r10 = t163;

    // 0x140a12347: xor rcx, r8
    rcx = t164;

    // 0x140a1234a: xor r10, r9
    r10 = t165;

    // 0x140a1234d: imul r10, rdi
    r10 = t166;

    // 0x140a12351: xor r10, r11
    r10 = t167;

    // 0x140a1235e: xor rdi, r10
    rdi = t168;

    // 0x140a12361: or rdi, rcx
    rdi = t169;

    // 0x140a1236e: mov r9, rbx
    r9 = v5401;

    // 0x140a12371: mov r13, rbx
    r13 = v5401;

    // 0x140a12374: xor r9, r8
    r9 = t170;

    // 0x140a12377: imul r9, r8
    r9 = t171;

    // 0x140a1237b: mov rcx, r9
    rcx = v5606;

    // 0x140a1237e: shr rcx, 0x3c
    rcx = t172;

    // 0x140a12382: mov r10, r9
    r10 = v5606;

    // 0x140a12385: shr r10, 0x20
    r10 = t173;

    // 0x140a12389: shr r10, cl
    r10 = t174;

    // 0x140a1238c: xor r10, r9
    r10 = t175;

    // 0x140a1238f: imul r10, r8
    r10 = t176;

    // 0x140a12393: xor r10, r11
    r10 = t177;

    // 0x140a123a0: xor rcx, r10
    rcx = t178;

    // 0x140a123a6: mov r9, r12
    r9 = v5343;

    // 0x140a123b4: mov r10, r8
    r10 = v5673;

    // 0x140a123be: or rcx, rdi
    rcx = t179;

    // 0x140a123c6: sete cl
    rcx = t180;

    // 0x140a123cc: mov rbx, rcx
    rbx = v5703;

    // 0x140a123d9: mov r8, r13
    r8 = v5597;

    // 0x140a123dc: xor r8, rdi
    r8 = t181;

    // 0x140a123df: imul r8, rdi
    r8 = t182;

    // 0x140a123e3: mov rcx, r8
    rcx = v5723;

    // 0x140a123e6: shr rcx, 0x3c
    rcx = t183;

    // 0x140a123ea: mov r9, r8
    r9 = v5723;

    // 0x140a123ed: shr r9, 0x20
    r9 = t184;

    // 0x140a123f1: shr r9, cl
    r9 = t185;

    // 0x140a123f4: xor r9, r8
    r9 = t186;

    // 0x140a123f7: imul r9, rdi
    r9 = t187;

    // 0x140a123fb: xor r9, r11
    r9 = t188;

    // 0x140a123fe: sub r9, rax
    r9 = t189;

    // 0x140a12401: sub r9, rdx
    r9 = v5770;

    // 0x140a12404: sub r9, rsi
    r9 = v5778;

    // 0x140a12411: add rcx, r9
    rcx = t190;

    // 0x140a12414: add rax, qword ptr [rbp - 0x90]
    rax = t191;

    // 0x140a1241b: add rax, rdx
    rax = v5804;

    // 0x140a1241e: add rax, rsi
    rax = v5812;

    // 0x140a1242b: add rdx, rax
    rdx = t192;

    // 0x140a12436: add rdx, rcx
    rdx = v5830;

    // 0x140a12447: mov r13, qword ptr [rbp - 0x18]
    r13 = v3099;

    // 0x140a1244b: and rax, r13
    rax = t193;

    // 0x140a1244e: add rax, rax
    rax = t194;

    // 0x140a1245b: lea rcx, [rdx + r13]
    rcx = t195;

    // 0x140a1245f: mov rsi, rcx
    rsi = v5893;

    // 0x140a12462: sub rcx, rax
    rcx = t196;

    // 0x140a1246f: and rsi, rdi
    rsi = t197;

    // 0x140a12472: mov rax, r13
    rax = v5874;

    // 0x140a12475: shr rax, 0x29
    rax = t198;

    // 0x140a12479: mov r8, r13
    r8 = v5874;

    // 0x140a1247c: shr r8, 0x28
    r8 = t199;

    // 0x140a12480: and r8d, 0x2e7533
    r8 = t200;

    // 0x140a1248a: adc eax, 0
    rax = t201;

    // 0x140a1248d: and rcx, rdi
    rcx = t202;

    // 0x140a12493: sbb eax, r8d
    rax = t203;

    // 0x140a12496: add eax, 0x573a99
    rax = t204;

    // 0x140a1249b: shl rax, 0x29
    rax = t205;

    // 0x140a1249f: or rax, rcx
    rax = t206;

    // 0x140a124ac: imul rcx, qword ptr [rbp - 8]
    rcx = t207;

    // 0x140a124b1: sub rcx, rax
    rcx = t208;

    // 0x140a124be: add r9, rcx
    r9 = t209;

    // 0x140a124c1: mov r11, qword ptr [rbp - 0x60]
    r11 = v4497;

    // 0x140a124c9: add r9, rax
    r9 = v5997;

    // 0x140a124cc: or r15, r14
    r15 = v5368;

    // 0x140a124cf: or r15, qword ptr [rbp - 0x48]
    r15 = v4777;

    // 0x140a124d7: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3047;

    // 0x140a124de: sub r14, r9
    r14 = t210;

    // 0x140a124e5: or rbx, r10
    rbx = v5679;

    // 0x140a124f1: mov ecx, r13d
    rcx = t211;

    // 0x140a124f4: and ecx, eax
    rcx = t212;

    // 0x140a124f6: add ecx, ecx
    rcx = t213;

    // 0x140a124f8: lea edx, [rax + r13]
    rdx = t214;

    // 0x140a12501: and edx, edi
    rdx = t215;

    // 0x140a12503: neg ecx
    rcx = t216;

    // 0x140a12505: lea r10d, [rcx + r13]
    r10 = t217;

    // 0x140a12509: add r10d, 0x123d61
    r10 = t218;

    // 0x140a12510: and r10d, edi
    r10 = t219;

    // 0x140a12513: mov r8, r13
    r8 = v5874;

    // 0x140a12516: shr r8, 0x16
    r8 = t220;

    // 0x140a1251a: mov rbx, r13
    rbx = v5874;

    // 0x140a1251d: shr rbx, 0x15
    rbx = t221;

    // 0x140a12521: and ebx, 0x2e2286
    rbx = t222;

    // 0x140a1252b: setb sil
    rsi = t223;

    // 0x140a12534: seta cl
    rcx = t224;

    // 0x140a12537: add r8d, esi
    r8 = t225;

    // 0x140a1253f: lea r15d, [r8 + rax]
    r15 = t226;

    // 0x140a12543: mov edx, r15d
    rdx = t226;

    // 0x140a12546: and edx, edi
    rdx = t227;

    // 0x140a12548: sub r15d, ebx
    r15 = t228;

    // 0x140a1254b: sub r15d, ecx
    r15 = t229;

    // 0x140a1254e: and edi, r15d
    rdi = t230;

    // 0x140a12551: shl r15, 0x16
    r15 = t231;

    // 0x140a12555: or r10, r15
    r10 = t232;

    // 0x140a12558: mov r15, r13
    r15 = v5874;

    // 0x140a1255b: shr r15, 0x2c
    r15 = t233;

    // 0x140a1255f: shr r13, 0x2b
    r13 = t234;

    // 0x140a12563: and r13d, 0xd2d69
    r13 = t235;

    // 0x140a1256f: setb r12b
    r12 = t236;

    // 0x140a1257c: sete al
    rax = t237;

    // 0x140a1257f: and eax, esi
    rax = t238;

    // 0x140a12581: or eax, r12d
    rax = t239;

    // 0x140a12584: or ebx, ecx
    rbx = t240;

    // 0x140a12586: neg ebx
    rbx = t241;

    // 0x140a12590: sete sil
    rsi = t242;

    // 0x140a12594: and esi, ecx
    rsi = t243;

    // 0x140a1259a: seta cl
    rcx = t244;

    // 0x140a1259d: or ecx, esi
    rcx = t245;

    // 0x140a1259f: add ecx, r13d
    rcx = t246;

    // 0x140a125a2: add eax, r15d
    rax = t247;

    // 0x140a125a5: sub eax, ecx
    rax = t248;

    // 0x140a125b1: and rbx, r10
    rbx = t249;

    // 0x140a125b4: add eax, 0x696b4
    rax = t250;

    // 0x140a125b9: shl rax, 0x2c
    rax = t251;

    // 0x140a125bd: sub rbx, r9
    rbx = t252;

    // 0x140a125c0: add rbx, rax
    rbx = t253;

    // 0x140a125c3: lea rax, [r9 + r14]
    rax = v6034;

    // 0x140a125c7: sub rbx, r14
    rbx = v6486;

    // 0x140a125ca: mov r9, qword ptr [rbp - 8]
    r9 = v6081;

    // 0x140a125d2: add rbx, rax
    rbx = v6494;

    // 0x140a125df: mov r10, qword ptr [rbp - 0x30]
    r10 = v2820;

    // 0x140a125f3: mov rcx, rdx
    rcx = v6531;

    // 0x140a125f6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3060;

    // 0x140a125fd: sub rcx, rsi
    rcx = t254;

    // 0x140a1260e: imul rax, rsi
    rax = t255;

    // 0x140a12612: sub rax, rcx
    rax = v6557;

    // 0x140a1261a: add rax, rcx
    rax = v6551;

    // 0x140a1261d: add rsi, rax
    rsi = v6541;

    // 0x140a12620: mov r8, rsi
    r8 = v6581;

    // 0x140a12623: mov rcx, r9
    rcx = v6504;

    // 0x140a12626: or rcx, qword ptr [rbp - 0x20]
    rcx = v5362;

    // 0x140a1262a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5214;

    // 0x140a1262e: mov rsi, r11
    rsi = v6600;

    // 0x140a12631: or rsi, rcx
    rsi = v6593;

    // 0x140a1263b: add rax, r8
    rax = v6589;

    // 0x140a1264b: mov r8, qword ptr [rbp - 0x110]
    r8 = v3073;

    // 0x140a12666: add rdi, r8
    rdi = v6640;

    // 0x140a12669: mov r9, qword ptr [rbp - 0x98]
    r9 = v5165;

    // 0x140a12670: or r9, qword ptr [rbp - 0xa0]
    r9 = t256;

    // 0x140a1267d: mov r10, qword ptr [rbp - 0x118]
    r10 = v3086;

    // 0x140a12684: mov r15, qword ptr [rbp - 0x50]
    r15 = v3138;

    // 0x140a12688: sub r10, r15
    r10 = v6685;

    // 0x140a12697: mov r12, qword ptr [rbp - 0x28]
    r12 = v2991;

    // 0x140a1269b: or r8, r12
    r8 = v6717;

    // 0x140a1269e: or r9, qword ptr [rbp - 0xa8]
    r9 = t257;

    // 0x140a126a5: sete r9b
    r9 = t258;

    // 0x140a126a9: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3919;

    // 0x140a126b0: or r14, qword ptr [rbp - 0xe8]
    r14 = v3819;

    // 0x140a126b7: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2673;

    // 0x140a126be: mov r13, qword ptr [rbp - 0x10]
    r13 = v5853;

    // 0x140a126d1: setne al
    rax = t259;

    // 0x140a126d4: or al, r12b
    rax = t260;

    // 0x140a126d7: or al, r9b
    rax = t261;

    // 0x140a126da: movzx edi, al
    rdi = t262;

    // 0x140a126e0: and eax, edi
    rax = t263;

    // 0x140a126e2: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4758;

    // 0x140a126e9: mov rdi, r9
    rdi = v6822;

    // 0x140a126ec: or r9b, r12b
    r9 = t264;

    // 0x140a126ef: mov r14, r9
    r14 = v6826;

    // 0x140a126f2: or r12, r11
    r12 = v6717;

    // 0x140a126f5: or r12, rcx
    r12 = v6835;

    // 0x140a126f8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4639;

    // 0x140a126ff: or r12, r9
    r12 = t265;

    // 0x140a12702: mov ebx, r9d
    rbx = t266;

    // 0x140a12705: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4552;

    // 0x140a1270c: or bl, r9b
    rbx = t267;

    // 0x140a1270f: or rdi, r9
    rdi = t268;

    // 0x140a12712: or r14b, bl
    r14 = t269;

    // 0x140a12715: movzx r9d, r14b
    r9 = t270;

    // 0x140a12719: and r9d, eax
    r9 = t271;

    // 0x140a1271c: or r9, rcx
    r9 = v6889;

    // 0x140a1271f: imul r9, r10
    r9 = t272;

    // 0x140a12723: add r9, r15
    r9 = v6903;

    // 0x140a1272a: or r12, rdi
    r12 = t273;

    // 0x140a12737: imul rax, r12
    rax = t274;

    // 0x140a12745: add rdi, rax
    rdi = t275;

    // 0x140a12748: imul rdi, qword ptr [rbp - 0x68]
    rdi = t276;

    // 0x140a12757: mov r9, r15
    r9 = v6687;

    // 0x140a12764: mov rax, r15
    rax = v6687;

    // 0x140a12767: mov r13, r15
    r13 = v6687;

    // 0x140a1277f: or rax, r10
    rax = v6966;

    // 0x140a1279e: or r8, qword ptr [rbp - 0x38]
    r8 = v6719;

    // 0x140a127a2: lea rax, [r9 + r15]
    rax = v7033;

    // 0x140a127a6: imul r8, rax
    r8 = v7044;

    // 0x140a127b7: mov r14, qword ptr [rbp - 8]
    r14 = v6081;

    // 0x140a127bf: add r9, rdi
    r9 = v7058;

    // 0x140a127c9: sub rdx, qword ptr [rbp - 0x80]
    rdx = t277;

    // 0x140a127cd: mov rax, qword ptr [rbp - 0x60]
    rax = v4497;

    // 0x140a127df: sub r10, qword ptr [rbp - 0x78]
    r10 = t278;

    // 0x140a127f1: imul rbx, qword ptr [rbp - 0x70]
    rbx = t279;

    // 0x140a12800: lea rdi, [rbx + r11]
    rdi = t280;

    // 0x140a1280c: mov r15, qword ptr [rbp - 0x58]
    r15 = v5214;

    // 0x140a12810: or rax, r15
    rax = v7152;

    // 0x140a12813: or rax, rcx
    rax = v6593;

    // 0x140a12816: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3151;

    // 0x140a1281d: sub rcx, r13
    rcx = v7168;

    // 0x140a12820: mov r8, qword ptr [rbp - 0x48]
    r8 = v4777;

    // 0x140a12824: or rax, r8
    rax = v7178;

    // 0x140a1282b: add rax, r13
    rax = v6975;

    // 0x140a1283f: imul rax, r12
    rax = t281;

    // 0x140a1284d: add rcx, rax
    rcx = t282;

    // 0x140a1285f: mov r12, rsi
    r12 = v6744;

    // 0x140a12870: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3190;

    // 0x140a12877: sub rdi, rax
    rdi = t283;

    // 0x140a12884: add rcx, rdi
    rcx = t284;

    // 0x140a12887: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2839;

    // 0x140a1288e: or rdi, qword ptr [rbp - 0x18]
    rdi = v7272;

    // 0x140a12892: or rdi, r14
    rdi = v7274;

    // 0x140a12895: imul rdi, rcx
    rdi = v7264;

    // 0x140a128a6: add rcx, rdi
    rcx = t285;

    // 0x140a128ba: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4362;

    // 0x140a128c1: mov rsi, r13
    rsi = v7323;

    // 0x140a128c4: xor rsi, rax
    rsi = t286;

    // 0x140a128c7: imul rsi, rax
    rsi = t287;

    // 0x140a128cb: mov rcx, rsi
    rcx = v7334;

    // 0x140a128ce: shr rcx, 0x3c
    rcx = t288;

    // 0x140a128d2: mov rdi, rsi
    rdi = v7334;

    // 0x140a128d5: shr rdi, 0x20
    rdi = t289;

    // 0x140a128d9: shr rdi, cl
    rdi = t290;

    // 0x140a128dc: xor rdi, rsi
    rdi = t291;

    // 0x140a128e9: xor r13, rsi
    r13 = t292;

    // 0x140a128ec: imul r13, rsi
    r13 = t293;

    // 0x140a128f0: mov rcx, r13
    rcx = v7379;

    // 0x140a128f3: shr rcx, 0x3c
    rcx = t294;

    // 0x140a128f7: mov r9, r13
    r9 = v7379;

    // 0x140a128fa: shr r9, 0x20
    r9 = t295;

    // 0x140a128fe: shr r9, cl
    r9 = t296;

    // 0x140a12901: imul rdi, rax
    rdi = t297;

    // 0x140a12905: xor r9, r13
    r9 = t298;

    // 0x140a12908: imul r9, rsi
    r9 = t299;

    // 0x140a1290c: xor r9, rdi
    r9 = t300;

    // 0x140a12919: xor rax, r9
    rax = t301;

    // 0x140a12926: imul rcx, rax
    rcx = t302;

    // 0x140a1292a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3216;

    // 0x140a1292e: add rsi, rdx
    rsi = v7445;

    // 0x140a12931: sub rcx, rsi
    rcx = t303;

    // 0x140a1293e: add rax, rcx
    rax = t304;

    // 0x140a12941: mov r9, r8
    r9 = v7178;

    // 0x140a12952: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3229;

    // 0x140a1295d: sub rcx, rsi
    rcx = t305;

    // 0x140a12960: sub rdi, rsi
    rdi = t306;

    // 0x140a12963: add rsi, rax
    rsi = v7447;

    // 0x140a12966: add rdx, rax
    rdx = v7475;

    // 0x140a12969: sub rcx, rax
    rcx = v7487;

    // 0x140a1296c: sub rdi, rax
    rdi = v7495;

    // 0x140a12976: add rsi, rdx
    rsi = v7503;

    // 0x140a12979: sub rcx, rdx
    rcx = v7519;

    // 0x140a1297c: sub rdi, rdx
    rdi = v7527;

    // 0x140a1297f: mov r8, qword ptr [rbp - 0x20]
    r8 = v5362;

    // 0x140a12987: add rsi, rcx
    rsi = v7547;

    // 0x140a1298a: sub rdi, rcx
    rdi = v7563;

    // 0x140a12991: add rdi, rsi
    rdi = v7577;

    // 0x140a1299c: add r10, qword ptr [rbp - 0x78]
    r10 = v4231;

    // 0x140a129a0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4848;

    // 0x140a129a7: sub rcx, r10
    rcx = t307;

    // 0x140a129b4: add rax, rcx
    rax = t308;

    // 0x140a129bb: add rax, r10
    rax = v7616;

    // 0x140a129be: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5272;

    // 0x140a129c5: sub rdx, rax
    rdx = t309;

    // 0x140a129d2: add rcx, rdx
    rcx = t310;

    // 0x140a129d9: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3034;

    // 0x140a129e0: lea rdx, [rcx + rdi]
    rdx = v7680;

    // 0x140a129e4: add rdx, rax
    rdx = t311;

    // 0x140a129f1: sub rsi, rdx
    rsi = t312;

    // 0x140a129f4: add rax, rdi
    rax = t313;

    // 0x140a129f7: add rax, rcx
    rax = v7702;

    // 0x140a12a04: add rcx, rax
    rcx = t314;

    // 0x140a12a0b: add rcx, rsi
    rcx = v7720;

    // 0x140a12a35: imul rax, qword ptr [rbp - 0x70]
    rax = t315;

    // 0x140a12a3a: mov r10, qword ptr [rbp - 0x28]
    r10 = v7137;

    // 0x140a12a3e: sub rbx, r10
    rbx = v7129;

    // 0x140a12a4b: add rcx, rbx
    rcx = t316;

    // 0x140a12a52: sub rbx, rcx
    rbx = v7780;

    // 0x140a12a55: add r11, rbx
    r11 = t317;

    // 0x140a12a5c: sub rbx, r11
    rbx = v7802;

    // 0x140a12a69: add rdx, rbx
    rdx = t318;

    // 0x140a12a70: sub rbx, rdx
    rbx = v7822;

    // 0x140a12a7d: add rsi, rbx
    rsi = t319;

    // 0x140a12a88: sub rbx, rsi
    rbx = v7844;

    // 0x140a12a95: add rdi, rbx
    rdi = t320;

    // 0x140a12a9d: add rax, qword ptr [rbp - 0x88]
    rax = t321;

    // 0x140a12aa4: add rax, r10
    rax = v7888;

    // 0x140a12aa7: add rax, rcx
    rax = v7896;

    // 0x140a12aaa: add rax, r11
    rax = v7904;

    // 0x140a12aad: add rax, rdx
    rax = v7912;

    // 0x140a12ab0: add rax, rsi
    rax = v7920;

    // 0x140a12ab3: add rax, rdi
    rax = v7928;

    // 0x140a12ac0: add rcx, rax
    rcx = t322;

    // 0x140a12ac3: add rcx, qword ptr [rbp - 0x10]
    rcx = t323;

    // 0x140a12ace: pop rbp
    rbp = v2057;

    // 0x14049d4b1: mov rsp, r12
    rsp = v7241;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6510;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6623;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6664;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6907;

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
    r9 = v6949;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7080;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7191;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7226;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7302;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7597;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140052f1b: mov rsi, rcx
    rsi = v7988;

    // 0x140052f28: mov rdx, rcx
    rdx = v7988;

    // 0x140052f2b: imul rdx, rax
    rdx = t324;

    // 0x140052f2f: mov rbx, rdx
    rbx = v8116;

    // 0x140052f32: shr rbx, 0x20
    rbx = t325;

    // 0x140052f36: mov rcx, rdx
    rcx = v8116;

    // 0x140052f39: shr rcx, 0x3c
    rcx = t326;

    // 0x140052f3d: shr rbx, cl
    rbx = t327;

    // 0x140052f40: xor rbx, rdx
    rbx = t328;

    // 0x140052f43: imul rbx, rax
    rbx = t329;

    // 0x140052f47: xor rbx, rsi
    rbx = t330;

    // 0x140052f54: imul rax, rbx
    rax = t331;

    // 0x140052f62: xor rdx, rsi
    rdx = t332;

    // 0x140052f65: xor rdx, rax
    rdx = t333;

    // 0x140052f68: imul r8d, ebx, 0x1bc8fa45
    r8 = t334;

    // 0x140052f6f: xor r8d, 0x55648713
    r8 = t335;

    // 0x140052f80: imul rax, rbx
    rax = t336;

    // 0x140052f8b: sub r9, rax
    r9 = t337;

    // 0x140052f8e: xor ecx, ecx
    rcx = 0x0;

    // 0x140052f90: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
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
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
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
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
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
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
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
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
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
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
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
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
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

    // 0x140460224: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420ce98d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420ce99b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1420ce9b0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a11a08: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a11a23: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x34;
    *(uint8_t*)0x7fff001fed12 = 0x67;
    *(uint8_t*)0x7fff001fed11 = 0xb7;
    *(uint64_t*)0x7fff001fed10 = v2807;

    // 0x140a11a3e: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x9c6be8f76815e6d7;

    // 0x140a11a44: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2839;

    // 0x140a11a57: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x9c6be8f76815e6d8;

    // 0x140a11a79: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x68cf6;

    // 0x140a11aca: cmp rax, r8
    *(bytes<0>*)<sym> = 0xd1532aaf976a8769;

    // 0x140a11ad1: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2991;

    // 0x140a11ae1: cmp rax, r8
    *(bytes<0>*)<sym> = 0xd1532aaf976a876a;

    // 0x140a11ae7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3021;

    // 0x140a11aef: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x63;
    *(uint8_t*)0x7fff001feda6 = 0xd;
    *(uint8_t*)0x7fff001feda5 = 0x24;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0xec;
    *(uint8_t*)0x7fff001feda2 = 0xc8;
    *(uint8_t*)0x7fff001feda1 = 0xb1;
    *(uint64_t*)0x7fff001feda0 = v3034;

    // 0x140a11afb: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t422;
    *(uint8_t*)0x7fff001fed46 = t423;
    *(uint8_t*)0x7fff001fed45 = t424;
    *(uint8_t*)0x7fff001fed44 = t425;
    *(uint8_t*)0x7fff001fed43 = t426;
    *(uint8_t*)0x7fff001fed42 = t427;
    *(uint8_t*)0x7fff001fed41 = t428;
    *(uint64_t*)0x7fff001fed40 = v3047;

    // 0x140a11b07: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t429;
    *(uint8_t*)0x7fff001fed2e = t430;
    *(uint8_t*)0x7fff001fed2d = t431;
    *(uint8_t*)0x7fff001fed2c = t432;
    *(uint8_t*)0x7fff001fed2b = t433;
    *(uint8_t*)0x7fff001fed2a = t434;
    *(uint8_t*)0x7fff001fed29 = t435;
    *(uint64_t*)0x7fff001fed28 = v3060;

    // 0x140a11b13: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3073;

    // 0x140a11b1f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t436;
    *(uint8_t*)0x7fff001fed1e = t437;
    *(uint8_t*)0x7fff001fed1d = t438;
    *(uint8_t*)0x7fff001fed1c = t439;
    *(uint8_t*)0x7fff001fed1b = t440;
    *(uint8_t*)0x7fff001fed1a = t441;
    *(uint8_t*)0x7fff001fed19 = t442;
    *(uint64_t*)0x7fff001fed18 = v3086;

    // 0x140a11b2e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t443;
    *(uint8_t*)0x7fff001fee1e = t444;
    *(uint8_t*)0x7fff001fee1d = t445;
    *(uint8_t*)0x7fff001fee1c = t446;
    *(uint8_t*)0x7fff001fee1b = t447;
    *(uint8_t*)0x7fff001fee1a = t448;
    *(uint8_t*)0x7fff001fee19 = t449;
    *(uint64_t*)0x7fff001fee18 = v3099;

    // 0x140a11b3a: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3112;

    // 0x140a11b49: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t450;
    *(uint8_t*)0x7fff001fedce = t451;
    *(uint8_t*)0x7fff001fedcd = t452;
    *(uint8_t*)0x7fff001fedcc = t453;
    *(uint8_t*)0x7fff001fedcb = t454;
    *(uint8_t*)0x7fff001fedca = t455;
    *(uint8_t*)0x7fff001fedc9 = t456;
    *(uint64_t*)0x7fff001fedc8 = v3125;

    // 0x140a11b55: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3138;

    // 0x140a11b61: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t457;
    *(uint8_t*)0x7fff001fed0e = t458;
    *(uint8_t*)0x7fff001fed0d = t459;
    *(uint8_t*)0x7fff001fed0c = t460;
    *(uint8_t*)0x7fff001fed0b = t461;
    *(uint8_t*)0x7fff001fed0a = t462;
    *(uint8_t*)0x7fff001fed09 = t463;
    *(uint64_t*)0x7fff001fed08 = v3151;

    // 0x140a11b70: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t464;
    *(uint8_t*)0x7fff001fee2e = t465;
    *(uint8_t*)0x7fff001fee2d = t466;
    *(uint8_t*)0x7fff001fee2c = t467;
    *(uint8_t*)0x7fff001fee2b = t468;
    *(uint8_t*)0x7fff001fee2a = t469;
    *(uint8_t*)0x7fff001fee29 = t470;
    *(uint64_t*)0x7fff001fee28 = v3164;

    // 0x140a11b7c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3177;

    // 0x140a11b8b: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t471;
    *(uint8_t*)0x7fff001fecfe = t472;
    *(uint8_t*)0x7fff001fecfd = t473;
    *(uint8_t*)0x7fff001fecfc = t474;
    *(uint8_t*)0x7fff001fecfb = t475;
    *(uint8_t*)0x7fff001fecfa = t476;
    *(uint8_t*)0x7fff001fecf9 = t477;
    *(uint64_t*)0x7fff001fecf8 = v3190;

    // 0x140a11b9a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t478;
    *(uint8_t*)0x7fff001fee16 = t479;
    *(uint8_t*)0x7fff001fee15 = t480;
    *(uint8_t*)0x7fff001fee14 = t481;
    *(uint8_t*)0x7fff001fee13 = t482;
    *(uint8_t*)0x7fff001fee12 = t483;
    *(uint8_t*)0x7fff001fee11 = t484;
    *(uint64_t*)0x7fff001fee10 = v3203;

    // 0x140a11ba6: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t485;
    *(uint8_t*)0x7fff001fedb6 = t486;
    *(uint8_t*)0x7fff001fedb5 = t487;
    *(uint8_t*)0x7fff001fedb4 = t488;
    *(uint8_t*)0x7fff001fedb3 = t489;
    *(uint8_t*)0x7fff001fedb2 = t490;
    *(uint8_t*)0x7fff001fedb1 = t491;
    *(uint64_t*)0x7fff001fedb0 = v3216;

    // 0x140a11bb2: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xc4;
    *(uint8_t*)0x7fff001fecf2 = 0xeb;
    *(uint8_t*)0x7fff001fecf1 = 0x6d;
    *(uint64_t*)0x7fff001fecf0 = v3229;

    // 0x140a11bbc: mov qword ptr [r9 + r15], r14
    *(uint8_t*)0x7fff001fece7 = t429;
    *(uint8_t*)0x7fff001fece6 = t430;
    *(uint8_t*)0x7fff001fece5 = t431;
    *(uint8_t*)0x7fff001fece4 = t432;
    *(uint8_t*)0x7fff001fece3 = t433;
    *(uint8_t*)0x7fff001fece2 = t434;
    *(uint8_t*)0x7fff001fece1 = t435;
    *(uint64_t*)0x7fff001fece0 = v3060;

    // 0x140a11c31: mov qword ptr [r14 + r10], r9
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v3388;

    // 0x140a11c9a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x34;
    *(uint8_t*)0x7fff001fee06 = 0xef;
    *(uint8_t*)0x7fff001fee05 = 0x4f;
    *(uint8_t*)0x7fff001fee04 = 0x83;
    *(uint8_t*)0x7fff001fee03 = 0x74;
    *(uint8_t*)0x7fff001fee02 = 0xf1;
    *(uint8_t*)0x7fff001fee01 = 0x18;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x140a11cfe: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x140a11d98: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3819;

    // 0x140a11dd2: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x2f;
    *(uint64_t*)0x7fff001ff008 = v3647;

    // 0x140a11df0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3919;

    // 0x140a11efa: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t492;
    *(uint8_t*)0x7fff001fedbe = t493;
    *(uint8_t*)0x7fff001fedbd = t494;
    *(uint8_t*)0x7fff001fedbc = t495;
    *(uint8_t*)0x7fff001fedbb = t496;
    *(uint8_t*)0x7fff001fedba = t497;
    *(uint8_t*)0x7fff001fedb9 = t498;
    *(uint64_t*)0x7fff001fedb8 = v4231;

    // 0x140a11f1f: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140a11f57: cmp r15, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x140a11f5a: mov ebx, dword ptr [r13 + r10]
    *(bytes<0>*)<sym> = t500;

    // 0x140a11f8a: and r8d, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x140a11f8d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t502;
    *(uint8_t*)0x7fff001fedc6 = t503;
    *(uint8_t*)0x7fff001fedc5 = t504;
    *(uint8_t*)0x7fff001fedc4 = t505;
    *(uint8_t*)0x7fff001fedc3 = t506;
    *(uint8_t*)0x7fff001fedc2 = t507;
    *(uint8_t*)0x7fff001fedc1 = t508;
    *(uint64_t*)0x7fff001fedc0 = v4409;

    // 0x140a11fd3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4497;

    // 0x140a11ffd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4552;

    // 0x140a12047: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4639;

    // 0x140a12065: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t509;
    *(uint8_t*)0x7fff001fed3e = t510;
    *(uint8_t*)0x7fff001fed3d = t511;
    *(uint8_t*)0x7fff001fed3c = t512;
    *(uint8_t*)0x7fff001fed3b = t433;
    *(uint8_t*)0x7fff001fed3a = t434;
    *(uint8_t*)0x7fff001fed39 = t435;
    *(uint64_t*)0x7fff001fed38 = v4362;

    // 0x140a120a1: cmp r15, r9
    *(bytes<0>*)<sym> = t513;

    // 0x140a120a8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4758;

    // 0x140a120c2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4777;

    // 0x140a120f5: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t514;
    *(uint8_t*)0x7fff001fed36 = t515;
    *(uint8_t*)0x7fff001fed35 = t516;
    *(uint8_t*)0x7fff001fed34 = t517;
    *(uint8_t*)0x7fff001fed33 = t518;
    *(uint8_t*)0x7fff001fed32 = t519;
    *(uint8_t*)0x7fff001fed31 = t520;
    *(uint64_t*)0x7fff001fed30 = v4848;

    // 0x140a12181: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t521;
    *(uint8_t*)0x7fff001fed96 = t522;
    *(uint8_t*)0x7fff001fed95 = t523;
    *(uint8_t*)0x7fff001fed94 = t524;
    *(uint8_t*)0x7fff001fed93 = t525;
    *(uint8_t*)0x7fff001fed92 = t526;
    *(uint8_t*)0x7fff001fed91 = t527;
    *(uint64_t*)0x7fff001fed90 = v5007;

    // 0x140a121c7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t528;
    *(uint8_t*)0x7fff001fed8e = t529;
    *(uint8_t*)0x7fff001fed8d = t530;
    *(uint8_t*)0x7fff001fed8c = t531;
    *(uint8_t*)0x7fff001fed8b = t532;
    *(uint8_t*)0x7fff001fed8a = t533;
    *(uint8_t*)0x7fff001fed89 = t534;
    *(uint64_t*)0x7fff001fed88 = v5087;

    // 0x140a12207: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t535;
    *(uint8_t*)0x7fff001fed9e = t536;
    *(uint8_t*)0x7fff001fed9d = t537;
    *(uint8_t*)0x7fff001fed9c = t538;
    *(uint8_t*)0x7fff001fed9b = t539;
    *(uint8_t*)0x7fff001fed9a = t540;
    *(uint8_t*)0x7fff001fed99 = t541;
    *(uint64_t*)0x7fff001fed98 = v5165;

    // 0x140a1225b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xa1;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0x56;
    *(uint8_t*)0x7fff001fed5c = 0xa8;
    *(uint8_t*)0x7fff001fed5b = 0x5c;
    *(uint8_t*)0x7fff001fed5a = 0xb0;
    *(uint8_t*)0x7fff001fed59 = 0x9;
    *(uint64_t*)0x7fff001fed58 = v5272;

    // 0x140a1227c: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5214;

    // 0x140a122a5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5362;

    // 0x140a123b7: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5673;

    // 0x140a12432: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5710;

    // 0x140a12439: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t542;
    *(uint8_t*)0x7fff001fee26 = t543;
    *(uint8_t*)0x7fff001fee25 = t544;
    *(uint8_t*)0x7fff001fee24 = t545;
    *(uint8_t*)0x7fff001fee23 = t546;
    *(uint8_t*)0x7fff001fee22 = t547;
    *(uint8_t*)0x7fff001fee21 = t548;
    *(uint64_t*)0x7fff001fee20 = v5853;

    // 0x140a12480: and r8d, 0x2e7533
    *(bytes<0>*)<sym> = t549;

    // 0x140a12487: cmp rsi, rdx
    *(bytes<0>*)<sym> = t550;

    // 0x140a1248a: adc eax, 0
    *(bytes<0>*)<sym> = t551;

    // 0x140a12490: cmp rsi, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x140a12493: sbb eax, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x140a12496: add eax, 0x573a99
    *(bytes<0>*)<sym> = t554;

    // 0x140a124d3: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6049;

    // 0x140a124e8: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6081;

    // 0x140a124f1: mov ecx, r13d
    *(bytes<0>*)<sym> = t555;

    // 0x140a124f4: and ecx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x140a124f6: add ecx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x140a124f8: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t558;

    // 0x140a12501: and edx, edi
    *(bytes<0>*)<sym> = t559;

    // 0x140a12503: neg ecx
    *(bytes<0>*)<sym> = t560;

    // 0x140a12505: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t561;

    // 0x140a12509: add r10d, 0x123d61
    *(bytes<0>*)<sym> = t562;

    // 0x140a12510: and r10d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x140a12521: and ebx, 0x2e2286
    *(bytes<0>*)<sym> = t564;

    // 0x140a12529: cmp edx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x140a12531: cmp r10d, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140a12537: add r8d, esi
    *(bytes<0>*)<sym> = t567;

    // 0x140a1253f: lea r15d, [r8 + rax]
    *(bytes<0>*)<sym> = t568;

    // 0x140a12546: and edx, edi
    *(bytes<0>*)<sym> = t569;

    // 0x140a12548: sub r15d, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x140a1254b: sub r15d, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x140a1254e: and edi, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x140a12563: and r13d, 0xd2d69
    *(bytes<0>*)<sym> = t573;

    // 0x140a1256d: cmp edx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x140a12575: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t575;

    // 0x140a1257f: and eax, esi
    *(bytes<0>*)<sym> = t576;

    // 0x140a12581: or eax, r12d
    *(bytes<0>*)<sym> = t577;

    // 0x140a12584: or ebx, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x140a12586: neg ebx
    *(bytes<0>*)<sym> = t579;

    // 0x140a1258a: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = t580;

    // 0x140a12594: and esi, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x140a12598: cmp edi, edx
    *(bytes<0>*)<sym> = t582;

    // 0x140a1259d: or ecx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x140a1259f: add ecx, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x140a125a2: add eax, r15d
    *(bytes<0>*)<sym> = t585;

    // 0x140a125a5: sub eax, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x140a125b4: add eax, 0x696b4
    *(bytes<0>*)<sym> = t587;

    // 0x140a12693: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6699;

    // 0x140a126c2: mov qword ptr [rsi], r13
    *(uint8_t*)0x7fff001fee47 = t588;
    *(uint8_t*)0x7fff001fee46 = t589;
    *(uint8_t*)0x7fff001fee45 = t590;
    *(uint8_t*)0x7fff001fee44 = t591;
    *(uint8_t*)0x7fff001fee43 = t592;
    *(uint8_t*)0x7fff001fee42 = t593;
    *(uint8_t*)0x7fff001fee41 = t594;
    *(uint64_t*)0x7fff001fee40 = v6746;

    // 0x140a126c5: mov qword ptr [rsi + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t595;
    *(uint8_t*)0x7fff001fee4e = t596;
    *(uint8_t*)0x7fff001fee4d = t597;
    *(uint8_t*)0x7fff001fee4c = t598;
    *(uint8_t*)0x7fff001fee4b = t599;
    *(uint8_t*)0x7fff001fee4a = t600;
    *(uint8_t*)0x7fff001fee49 = t601;
    *(uint64_t*)0x7fff001fee48 = v6510;

    // 0x140a126c9: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t602;
    *(uint8_t*)0x7fff001fee76 = t603;
    *(uint8_t*)0x7fff001fee75 = t604;
    *(uint8_t*)0x7fff001fee74 = t605;
    *(uint8_t*)0x7fff001fee73 = t606;
    *(uint8_t*)0x7fff001fee72 = t607;
    *(uint8_t*)0x7fff001fee71 = t608;
    *(uint64_t*)0x7fff001fee70 = v6623;

    // 0x140a126cd: mov qword ptr [rsi + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6664;

    // 0x140a126da: movzx edi, al
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x140a126e0: and eax, edi
    *(bytes<0>*)<sym> = t611;

    // 0x140a12702: mov ebx, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x140a12715: movzx r9d, r14b
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x140a12719: and r9d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x140a12726: mov qword ptr [rsi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t616;
    *(uint8_t*)0x7fff001fee96 = t617;
    *(uint8_t*)0x7fff001fee95 = t618;
    *(uint8_t*)0x7fff001fee94 = t619;
    *(uint8_t*)0x7fff001fee93 = t620;
    *(uint8_t*)0x7fff001fee92 = t621;
    *(uint8_t*)0x7fff001fee91 = t622;
    *(uint64_t*)0x7fff001fee90 = v6907;

    // 0x140a1276e: cmp r10, r9
    *(bytes<0>*)<sym> = v6966;

    // 0x140a12774: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t623;
    *(uint8_t*)0x7fff001fef2e = t624;
    *(uint8_t*)0x7fff001fef2d = t625;
    *(uint8_t*)0x7fff001fef2c = t626;
    *(uint8_t*)0x7fff001fef2b = t627;
    *(uint8_t*)0x7fff001fef2a = t628;
    *(uint8_t*)0x7fff001fef29 = t629;
    *(uint64_t*)0x7fff001fef28 = v6949;

    // 0x140a127c2: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7080;

    // 0x140a12808: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7137;

    // 0x140a1282e: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7191;

    // 0x140a12858: mov qword ptr [rsi + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7226;

    // 0x140a128a9: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t630;
    *(uint8_t*)0x7fff001fef66 = t631;
    *(uint8_t*)0x7fff001fef65 = t632;
    *(uint8_t*)0x7fff001fef64 = t633;
    *(uint8_t*)0x7fff001fef63 = t634;
    *(uint8_t*)0x7fff001fef62 = t635;
    *(uint8_t*)0x7fff001fef61 = t636;
    *(uint64_t*)0x7fff001fef60 = v7302;

    // 0x140a12994: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t637;
    *(uint8_t*)0x7fff001fefb6 = t638;
    *(uint8_t*)0x7fff001fefb5 = t639;
    *(uint8_t*)0x7fff001fefb4 = t640;
    *(uint8_t*)0x7fff001fefb3 = t641;
    *(uint8_t*)0x7fff001fefb2 = t642;
    *(uint8_t*)0x7fff001fefb1 = t643;
    *(uint64_t*)0x7fff001fefb0 = v7597;

    // 0x140a12a0e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v7732;

    // 0x140a12a23: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7753;

    // 0x14049d4b4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x14049d4b9;

    // 0x14049d4c1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x14049d4c5;

    // 0x140052f14: push rsi
    *(uint8_t*)0x7fff001feff7 = t651;
    *(uint8_t*)0x7fff001feff6 = t652;
    *(uint8_t*)0x7fff001feff5 = t653;
    *(uint8_t*)0x7fff001feff4 = t654;
    *(uint8_t*)0x7fff001feff3 = t655;
    *(uint8_t*)0x7fff001feff2 = t656;
    *(uint8_t*)0x7fff001feff1 = t657;
    *(uint64_t*)0x7fff001feff0 = v8008;

    // 0x140052f15: push rdi
    *(uint8_t*)0x7fff001fefef = t658;
    *(uint8_t*)0x7fff001fefee = t659;
    *(uint8_t*)0x7fff001fefed = t660;
    *(uint8_t*)0x7fff001fefec = t661;
    *(uint8_t*)0x7fff001fefeb = t662;
    *(uint8_t*)0x7fff001fefea = t663;
    *(uint8_t*)0x7fff001fefe9 = t664;
    *(uint64_t*)0x7fff001fefe8 = v8040;

    // 0x140052f16: push rbx
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v8038;

    // 0x140052f68: imul r8d, ebx, 0x1bc8fa45
    *(bytes<0>*)<sym> = t672;

    // 0x140052f6f: xor r8d, 0x55648713
    *(bytes<0>*)<sym> = t673;

    // 0x140052f90: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x5;
    *(uint8_t*)0x7fff001fefb9 = 0x2f;
    *(uint64_t*)0x7fff001fefb8 = 0x140052f93;

    // 0x1d1d94d56e376525: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t674;
    *(uint8_t*)0xe4303fbc2e10d332 = t674;

    // 0x1d1d94d56e376527: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t675;
    *(uint8_t*)0xe4303fbc2e10d332 = t675;

    // 0x1d1d94d56e376529: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t676;
    *(uint8_t*)0xe4303fbc2e10d332 = t676;

    // 0x1d1d94d56e37652b: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t677;
    *(uint8_t*)0xe4303fbc2e10d332 = t677;

    // 0x1d1d94d56e37652d: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t678;
    *(uint8_t*)0xe4303fbc2e10d332 = t678;

    // 0x1d1d94d56e37652f: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t679;
    *(uint8_t*)0xe4303fbc2e10d332 = t679;

    // 0x1d1d94d56e376531: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t680;
    *(uint8_t*)0xe4303fbc2e10d332 = t680;

    // 0x1d1d94d56e376533: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t681;
    *(uint8_t*)0xe4303fbc2e10d332 = t681;

    // 0x1d1d94d56e376535: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t682;
    *(uint8_t*)0xe4303fbc2e10d332 = t682;

    // 0x1d1d94d56e376537: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t683;
    *(uint8_t*)0xe4303fbc2e10d332 = t683;

    // 0x1d1d94d56e376539: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t684;
    *(uint8_t*)0xe4303fbc2e10d332 = t684;

    // 0x1d1d94d56e37653b: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t685;
    *(uint8_t*)0xe4303fbc2e10d332 = t685;

    // 0x1d1d94d56e37653d: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t686;
    *(uint8_t*)0xe4303fbc2e10d332 = t686;

    // 0x1d1d94d56e37653f: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t687;
    *(uint8_t*)0xe4303fbc2e10d332 = t687;

    // 0x1d1d94d56e376541: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t688;
    *(uint8_t*)0xe4303fbc2e10d332 = t688;

    // 0x1d1d94d56e376543: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t689;
    *(uint8_t*)0xe4303fbc2e10d332 = t689;

    // 0x1d1d94d56e376545: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t690;
    *(uint8_t*)0xe4303fbc2e10d332 = t690;

    // 0x1d1d94d56e376547: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t691;
    *(uint8_t*)0xe4303fbc2e10d332 = t691;

    // 0x1d1d94d56e376549: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t692;
    *(uint8_t*)0xe4303fbc2e10d332 = t692;

    // 0x1d1d94d56e37654b: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t693;
    *(uint8_t*)0xe4303fbc2e10d332 = t693;

    // 0x1d1d94d56e37654d: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t694;
    *(uint8_t*)0xe4303fbc2e10d332 = t694;

    // 0x1d1d94d56e37654f: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t695;
    *(uint8_t*)0xe4303fbc2e10d332 = t695;

    // 0x1d1d94d56e376551: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t696;
    *(uint8_t*)0xe4303fbc2e10d332 = t696;

    // 0x1d1d94d56e376553: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t697;
    *(uint8_t*)0xe4303fbc2e10d332 = t697;

    // 0x1d1d94d56e376555: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t698;
    *(uint8_t*)0xe4303fbc2e10d332 = t698;

    // 0x1d1d94d56e376557: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t699;
    *(uint8_t*)0xe4303fbc2e10d332 = t699;

    // 0x1d1d94d56e376559: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t700;
    *(uint8_t*)0xe4303fbc2e10d332 = t700;

    // 0x1d1d94d56e37655b: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t701;
    *(uint8_t*)0xe4303fbc2e10d332 = t701;

    // 0x1d1d94d56e37655d: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t702;
    *(uint8_t*)0xe4303fbc2e10d332 = t702;

    // 0x1d1d94d56e37655f: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t703;
    *(uint8_t*)0xe4303fbc2e10d332 = t703;

    // 0x1d1d94d56e376561: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t704;
    *(uint8_t*)0xe4303fbc2e10d332 = t704;

    // 0x1d1d94d56e376563: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t705;
    *(uint8_t*)0xe4303fbc2e10d332 = t705;

    // 0x1d1d94d56e376565: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t706;
    *(uint8_t*)0xe4303fbc2e10d332 = t706;

    // 0x1d1d94d56e376567: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t707;
    *(uint8_t*)0xe4303fbc2e10d332 = t707;

    // 0x1d1d94d56e376569: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t708;
    *(uint8_t*)0xe4303fbc2e10d332 = t708;

    // 0x1d1d94d56e37656b: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t709;
    *(uint8_t*)0xe4303fbc2e10d332 = t709;

    // 0x1d1d94d56e37656d: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t710;
    *(uint8_t*)0xe4303fbc2e10d332 = t710;

    // 0x1d1d94d56e37656f: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t711;
    *(uint8_t*)0xe4303fbc2e10d332 = t711;

    // 0x1d1d94d56e376571: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t712;
    *(uint8_t*)0xe4303fbc2e10d332 = t712;

    // 0x1d1d94d56e376573: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t713;
    *(uint8_t*)0xe4303fbc2e10d332 = t713;

    // 0x1d1d94d56e376575: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t714;
    *(uint8_t*)0xe4303fbc2e10d332 = t714;

    // 0x1d1d94d56e376577: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t715;
    *(uint8_t*)0xe4303fbc2e10d332 = t715;

    // 0x1d1d94d56e376579: add byte ptr [rax], al
    *(uint8_t*)0xe4303fbc2e10d332 = t716;
    *(uint8_t*)0xe4303fbc2e10d332 = t716;
```
