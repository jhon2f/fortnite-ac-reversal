# Devirtualized pseudocode — chain driver_140415ad8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140415ad8` |
| seed | `0x790ecada67a2c6d1` |
| insns_emulated | `3610` |
| expected_insns | `907` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 898 |
| raw mem_writes | 6330 |
| stmts after lifting | 2104 |
| constant-only writes before fold | 1173 |
| constant-only writes after fold  | 1173 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6c
```

## CSE common sub-expressions

```
    t1 = (v3939 >> 0x20)
    t2 = (v3906 & v3964)
    t3 = (v3980 >> 0x21)
    t4 = zext<?>(v3997)
    t5 = (v3908 & v3964)
    t6 = (v4021 << 0x21)
    t7 = (v4029 | v4006)
    t8 = (v4036 - v3738)
    t9 = (v4054 - v3824)
   t10 = (v4103 ^ v4101)
   t11 = (v4105 * v4101)
   t12 = (v4116 >> 0x3c)
   t13 = (v4125 >> 0x20)
   t14 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t15 = (v4143 ^ v4141)
   t16 = (v4145 * v4141)
   t17 = (v4156 >> 0x3c)
   t18 = (v4165 >> 0x20)
   t19 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t20 = (v4134 ^ v4112)
   t21 = (v4181 * v4101)
   t22 = (v4174 ^ v4152)
   t23 = (v4192 * v4141)
   t24 = (v4205 ^ v4203)
   t25 = (v4207 * v4203)
   t26 = (v4218 >> 0x3c)
   t27 = (v4227 >> 0x20)
   t28 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t29 = (v4236 ^ v4214)
   t30 = (v4243 * v4203)
   t31 = (v4250 ^ v4188)
   t32 = (v4263 ^ v4261)
   t33 = (v4276 * v4261)
   t34 = (v4287 >> 0x3c)
   t35 = (v4296 >> 0x20)
   t36 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t37 = (v4312 ^ v4254)
   t38 = (v4305 ^ v4283)
   t39 = (v4321 * v4261)
   t40 = (v4328 ^ v4188)
   t41 = (v4339 ^ v4332)
   t42 = (v4199 ^ v4188)
   t43 = (v4366 + v4348)
   t44 = (v4341 | v4314)
   t45 = concat(0x0, ((v4388 == 1) ? 0x1 : 0x0))
   t46 = (v4394 ^ v4392)
   t47 = (v4396 * v4392)
   t48 = (v4407 >> 0x3c)
   t49 = (v4416 >> 0x20)
   t50 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t51 = (v4425 ^ v4403)
   t52 = (v4432 * v4392)
   t53 = (v4439 ^ v4188)
   t54 = concat(0x0, ((v4458 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4464)
   t56 = (v4368 * v4472)
   t57 = (v4761 - v4744)
   t58 = (v4784 + v4744)
   t59 = (v5017 - v5024)
   t60 = (v5040 + v5032)
   t61 = (v5377 - v5054)
   t62 = (v5531 - v5054)
   t63 = (v5533 - v5400)
   t64 = (v5553 ^ v5549)
   t65 = (v5555 * v5549)
   t66 = (v5566 >> 0x3c)
   t67 = (v5575 >> 0x20)
   t68 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t69 = (v5591 + v5541)
   t70 = (v5584 ^ v5562)
   t71 = (v5601 * v5549)
   t72 = (v5614 ^ v5612)
   t73 = (v5616 * v5612)
   t74 = (v5627 >> 0x3c)
   t75 = (v5636 >> 0x20)
   t76 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t77 = (v5645 ^ v5623)
   t78 = (v5652 * v5612)
   t79 = (v5659 ^ v5608)
   t80 = (v5672 ^ v5670)
   t81 = (v5674 * v5670)
   t82 = (v5685 >> 0x3c)
   t83 = (v5694 >> 0x20)
   t84 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t85 = (v5710 ^ v5663)
   t86 = (v5703 ^ v5681)
   t87 = (v5719 * v5670)
   t88 = (v5726 ^ v5608)
   t89 = (v5737 ^ v5730)
   t90 = (v5772 + v5054)
   t91 = (v5782 - v5774)
   t92 = (v5739 | v5712)
   t93 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
   t94 = (v5827 ^ v5825)
   t95 = (v5829 * v5825)
   t96 = (v5840 >> 0x3c)
   t97 = (v5849 >> 0x20)
   t98 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
   t99 = (v5858 ^ v5836)
  t100 = (v5865 * v5825)
  t101 = (v5872 ^ v5608)
  t102 = concat(0x0, ((v5898 == 1) ? 0x1 : 0x0))
  t103 = (v5551 ^ v5904)
  t104 = (v5906 * v5904)
  t105 = (v5917 >> 0x3c)
  t106 = (v5926 >> 0x20)
  t107 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t108 = (v5935 ^ v5913)
  t109 = (v5951 * v5904)
  t110 = (v5958 ^ v5608)
  t111 = (v5969 - v5054)
  t112 = (v5971 - v5400)
  t113 = (v6003 + v5995)
  t114 = (v5774 + v4804)
  t115 = (v6029 + v6021)
  t116 = (v6135 | v4465)
  t117 = (v6137 * v6077)
  t118 = -(v6144)
  t119 = (v6164 + v6144)
  t120 = (v6077 - v6168)
  t121 = -(v6215)
  t122 = (v6257 - v6259)
  t123 = concat(extract<63:8>(v6200), 0x0)
  t124 = (v6309 - v6313)
  t125 = -(v6337)
  t126 = zext<?>(v6376)
  t127 = zext<?>(v6384)
  t128 = zext<?>(v6464)
  t129 = zext<?>(v6467)
  t130 = zext<?>(v6475)
  t131 = (v6499 >> 0x1d)
  t132 = zext<?>(v6508)
  t133 = zext<?>(v6511)
  t134 = zext<?>(v6519)
  t135 = zext<?>(v6522)
  t136 = concat(0x0, (((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6574)
  t138 = zext<?>(v6590)
  t139 = zext<?>(v6599)
  t140 = (v6591 << 0x1d)
  t141 = (v6374 >> 0x3a)
  t142 = concat(0x0, extract<7:0>(v6628))
  t143 = concat(extract<63:8>(v6512), 0x0)
  t144 = concat(extract<63:8>(v6721), (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6758)
  t146 = zext<?>(v6767)
  t147 = concat(extract<63:8>(v6768), ((v6781 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6628)))
  t151 = concat(0x0, (extract<7:0>(v6628) - ((((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6628))))
  t152 = (v6831 & v6614)
  t153 = zext<?>(v6841)
  t154 = (v6842 << 0x3a)
  t155 = (v6833 | v6844)
  t156 = (v6858 - v6851)
  t157 = (v6893 * v6895)
  t158 = (v6901 + v6897)
  t159 = (v6897 - v6913)
  t160 = (v6925 + v6917)
  t161 = (v6947 + v6939)
  t162 = (v7003 - v6991)
  t163 = (v7124 - v7126)
  t164 = (v7136 + v7126)
  t165 = (v7148 - v7140)
  t166 = (v7158 + v7150)
  t167 = (v5962 - v7140)
  t168 = (v7188 + v7180)
  t169 = (v7140 + v4804)
  t170 = (v7214 + v7206)
  t171 = (v7249 * v6895)
  t172 = (v6939 - v6959)
  t173 = (v7263 + v7255)
  t174 = (v7285 + v7277)
  t175 = (v7307 + v7299)
  t176 = (v7251 + v2792)
  t177 = (v7321 + v6913)
  t178 = (v7337 + v6959)
  t179 = (v7377 + v7369)
  t180 = (v7379 + v6054)
  t181 = (v7563 * v7561)
  t182 = (v7569 >> 0x20)
  t183 = (v7578 >> 0x3c)
  t184 = (v7571 >> (zext<64>(extract<7:0>(v7580)) & 0x3f))
  t185 = (v7587 ^ v7565)
  t186 = (v7596 * v7561)
  t187 = (v7603 ^ v7557)
  t188 = (v7559 << 0x30)
  t189 = (v7614 | v7453)
  t190 = (v7628 * v7607)
  t191 = -(v7630)
  t192 = (v7646 * v7607)
  t193 = (v7652 ^ v7557)
  t194 = (v7654 ^ v7648)
  t195 = (v7668 * v7607)
  t196 = (v7674 - v7670)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = (extract<31:0>(v3982) + zext<?>(v3991))
  t282 = extract<63:56>(v4054)
  t283 = extract<55:48>(v4054)
  t284 = extract<47:40>(v4054)
  t285 = extract<39:32>(v4054)
  t286 = extract<31:24>(v4054)
  t287 = extract<23:16>(v4054)
  t288 = extract<15:8>(v4054)
  t289 = extract<63:56>(v3904)
  t290 = extract<55:48>(v3904)
  t291 = extract<47:40>(v3904)
  t292 = extract<39:32>(v3904)
  t293 = extract<31:24>(v3904)
  t294 = extract<23:16>(v3904)
  t295 = extract<15:8>(v3904)
  t296 = extract<63:56>(v4348)
  t297 = extract<55:48>(v4348)
  t298 = extract<47:40>(v4348)
  t299 = extract<39:32>(v4348)
  t300 = extract<31:24>(v4348)
  t301 = extract<23:16>(v4348)
  t302 = extract<15:8>(v4348)
  t303 = (v4443 - v4450)
  t304 = (extract<31:0>(v4462) & extract<31:0>(v4390))
  t305 = extract<63:56>(v4465)
  t306 = extract<55:48>(v4465)
  t307 = extract<47:40>(v4465)
  t308 = extract<39:32>(v4465)
  t309 = extract<31:24>(v4464)
  t310 = extract<23:16>(v4464)
  t311 = extract<15:8>(v4464)
  t312 = extract<63:56>(v4817)
  t313 = extract<55:48>(v4817)
  t314 = extract<47:40>(v4817)
  t315 = extract<39:32>(v4817)
  t316 = extract<31:24>(v4817)
  t317 = extract<23:16>(v4817)
  t318 = extract<15:8>(v4817)
  t319 = extract<63:56>(v4830)
  t320 = extract<55:48>(v4830)
  t321 = extract<47:40>(v4830)
  t322 = extract<39:32>(v4830)
  t323 = extract<31:24>(v4830)
  t324 = extract<23:16>(v4830)
  t325 = extract<15:8>(v4830)
  t326 = extract<63:56>(v4843)
  t327 = extract<55:48>(v4843)
  t328 = extract<47:40>(v4843)
  t329 = extract<39:32>(v4843)
  t330 = extract<31:24>(v4843)
  t331 = extract<23:16>(v4843)
  t332 = extract<15:8>(v4843)
  t333 = extract<63:56>(v4856)
  t334 = extract<55:48>(v4856)
  t335 = extract<47:40>(v4856)
  t336 = extract<39:32>(v4856)
  t337 = extract<31:24>(v4856)
  t338 = extract<23:16>(v4856)
  t339 = extract<15:8>(v4856)
  t340 = extract<63:56>(v4869)
  t341 = extract<55:48>(v4869)
  t342 = extract<47:40>(v4869)
  t343 = extract<39:32>(v4869)
  t344 = extract<31:24>(v4869)
  t345 = extract<23:16>(v4869)
  t346 = extract<15:8>(v4869)
  t347 = extract<63:56>(v4882)
  t348 = extract<55:48>(v4882)
  t349 = extract<47:40>(v4882)
  t350 = extract<39:32>(v4882)
  t351 = extract<31:24>(v4882)
  t352 = extract<23:16>(v4882)
  t353 = extract<15:8>(v4882)
  t354 = (v5876 - v5883)
  t355 = extract<63:56>(v6054)
  t356 = extract<55:48>(v6054)
  t357 = extract<47:40>(v6054)
  t358 = extract<39:32>(v6054)
  t359 = extract<31:24>(v6054)
  t360 = extract<23:16>(v6054)
  t361 = extract<15:8>(v6054)
  t362 = extract<63:56>(v6229)
  t363 = extract<55:48>(v6229)
  t364 = extract<47:40>(v6229)
  t365 = extract<39:32>(v6229)
  t366 = extract<31:24>(v6229)
  t367 = extract<23:16>(v6229)
  t368 = extract<15:8>(v6229)
  t369 = extract<31:0>(v6374)
  t370 = extract<63:56>(v6443)
  t371 = extract<55:48>(v6443)
  t372 = extract<47:40>(v6443)
  t373 = extract<39:32>(v6443)
  t374 = extract<31:24>(v6443)
  t375 = extract<23:16>(v6443)
  t376 = extract<15:8>(v6443)
  t377 = (v6464 & 0x1fffffff)
  t378 = (v6384 & 0x1fffffff)
  t379 = extract<31:0>(v6501)
  t380 = (v6508 & 0x1fffffff)
  t381 = -(v6475)
  t382 = (v6519 & 0x1fffffff)
  t383 = -(extract<31:0>(v6562))
  t384 = (0x1fffffff & v6590)
  t385 = (v6599 - v6574)
  t386 = extract<63:56>(v6695)
  t387 = extract<55:48>(v6695)
  t388 = extract<47:40>(v6695)
  t389 = extract<39:32>(v6695)
  t390 = extract<31:24>(v6695)
  t391 = extract<23:16>(v6695)
  t392 = extract<15:8>(v6695)
  t393 = extract<63:56>(v6708)
  t394 = extract<55:48>(v6708)
  t395 = extract<47:40>(v6708)
  t396 = extract<39:32>(v6708)
  t397 = extract<31:24>(v6708)
  t398 = extract<23:16>(v6708)
  t399 = extract<15:8>(v6708)
  t400 = extract<63:56>(v6721)
  t401 = extract<55:48>(v6721)
  t402 = extract<47:40>(v6721)
  t403 = extract<39:32>(v6721)
  t404 = extract<31:24>(v6721)
  t405 = extract<23:16>(v6721)
  t406 = extract<15:8>(v6721)
  t407 = extract<63:56>(v6362)
  t408 = extract<55:48>(v6362)
  t409 = extract<47:40>(v6362)
  t410 = extract<39:32>(v6362)
  t411 = extract<31:24>(v6362)
  t412 = extract<23:16>(v6362)
  t413 = extract<15:8>(v6362)
  t414 = (v6522 + extract<31:0>(v6562))
  t415 = -(v6758)
  t416 = (v6767 & 0x1fffffff)
  t417 = (extract<7:0>(v6628) - ((((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6781 == 1) ? 0x1 : 0x0)) | (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6628)))
  t418 = zext<?>(v6840)
  t419 = extract<63:56>(v6874)
  t420 = extract<55:48>(v6874)
  t421 = extract<47:40>(v6874)
  t422 = extract<39:32>(v6874)
  t423 = extract<31:24>(v6874)
  t424 = extract<23:16>(v6874)
  t425 = extract<15:8>(v6874)
  t426 = extract<63:56>(v7230)
  t427 = extract<55:48>(v7230)
  t428 = extract<47:40>(v7230)
  t429 = extract<39:32>(v7230)
  t430 = extract<31:24>(v7230)
  t431 = extract<23:16>(v7230)
  t432 = extract<15:8>(v7230)
  t433 = extract<63:56>(v7435)
  t434 = extract<55:48>(v7435)
  t435 = extract<47:40>(v7435)
  t436 = extract<39:32>(v7435)
  t437 = extract<31:24>(v7435)
  t438 = extract<23:16>(v7435)
  t439 = extract<15:8>(v7435)
  t440 = extract<63:56>(v7443)
  t441 = extract<55:48>(v7443)
  t442 = extract<47:40>(v7443)
  t443 = extract<39:32>(v7443)
  t444 = extract<31:24>(v7443)
  t445 = extract<23:16>(v7443)
  t446 = extract<15:8>(v7443)
  t447 = extract<63:56>(v7475)
  t448 = extract<55:48>(v7475)
  t449 = extract<47:40>(v7475)
  t450 = extract<39:32>(v7475)
  t451 = extract<31:24>(v7475)
  t452 = extract<23:16>(v7475)
  t453 = extract<15:8>(v7475)
  t454 = extract<7:0>(v7621)
  t455 = (0x2 * extract<7:0>(v7621))
  t456 = (0x3 * extract<7:0>(v7621))
  t457 = (0x4 * extract<7:0>(v7621))
  t458 = (0x5 * extract<7:0>(v7621))
  t459 = (0x6 * extract<7:0>(v7621))
  t460 = (0x7 * extract<7:0>(v7621))
  t461 = (0x8 * extract<7:0>(v7621))
  t462 = (0x9 * extract<7:0>(v7621))
  t463 = (0xa * extract<7:0>(v7621))
  t464 = (0xb * extract<7:0>(v7621))
  t465 = (0xc * extract<7:0>(v7621))
  t466 = (0xd * extract<7:0>(v7621))
  t467 = (0xe * extract<7:0>(v7621))
  t468 = (0xf * extract<7:0>(v7621))
  t469 = (0x10 * extract<7:0>(v7621))
  t470 = (0x11 * extract<7:0>(v7621))
  t471 = (0x12 * extract<7:0>(v7621))
  t472 = (0x13 * extract<7:0>(v7621))
  t473 = (0x14 * extract<7:0>(v7621))
  t474 = (0x15 * extract<7:0>(v7621))
  t475 = (0x16 * extract<7:0>(v7621))
  t476 = (0x17 * extract<7:0>(v7621))
  t477 = (0x18 * extract<7:0>(v7621))
  t478 = (0x19 * extract<7:0>(v7621))
  t479 = (0x1a * extract<7:0>(v7621))
  t480 = (0x1b * extract<7:0>(v7621))
  t481 = (0x1c * extract<7:0>(v7621))
  t482 = (0x1d * extract<7:0>(v7621))
  t483 = (0x1e * extract<7:0>(v7621))
  t484 = (0x1f * extract<7:0>(v7621))
  t485 = (0x20 * extract<7:0>(v7621))
  t486 = (0x21 * extract<7:0>(v7621))
  t487 = (0x22 * extract<7:0>(v7621))
  t488 = (0x23 * extract<7:0>(v7621))
  t489 = (0x24 * extract<7:0>(v7621))
  t490 = (0x25 * extract<7:0>(v7621))
  t491 = (0x26 * extract<7:0>(v7621))
  t492 = (0x27 * extract<7:0>(v7621))
  t493 = (0x28 * extract<7:0>(v7621))
  t494 = (0x29 * extract<7:0>(v7621))
  t495 = (0x2a * extract<7:0>(v7621))
  t496 = (0x2b * extract<7:0>(v7621))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401abead: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141486d39: mov rbp, rsp
    rbp = v2770;

    // 0x141486d43: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141486d4b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141486d67: mov rcx, rax
    rcx = v2805;

    // 0x141486d74: mov rdx, rcx
    rdx = v2809;

    // 0x141486daf: mov r11, r10
    r11 = v2884;

    // 0x141486dc8: mov r10, r8
    r10 = v2865;

    // 0x141486dd5: add rbx, rsi
    rbx = v2919;

    // 0x141486e00: add r8, rsi
    r8 = v2977;

    // 0x141486e27: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141486e32: mov rdi, rax
    rdi = v3034;

    // 0x141486e45: imul r15, rsi
    r15 = v3054;

    // 0x141486e71: imul rdi, r11
    rdi = v3104;

    // 0x141486ea3: add r15, r8
    r15 = v3170;

    // 0x141486ec3: imul r8, rsi
    r8 = v3220;

    // 0x141486ee7: imul rdx, r11
    rdx = v3259;

    // 0x141486ef8: mov rbx, r9
    rbx = v2794;

    // 0x141486f18: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141486f24: add r8, rdi
    r8 = v3327;

    // 0x141486f30: mov r11, rsi
    r11 = v3335;

    // 0x141486f36: mov r14, rsi
    r14 = v3335;

    // 0x141486f47: mov r9, r8
    r9 = v3387;

    // 0x141486f55: add r9, rdi
    r9 = v3400;

    // 0x141486f5f: mov rax, r10
    rax = v3412;

    // 0x141486f66: add rax, r9
    rax = v3404;

    // 0x141486f87: mov r12, rax
    r12 = v3425;

    // 0x141486f8d: add rax, rdx
    rax = v3449;

    // 0x141486f90: add r12, r12
    r12 = v3464;

    // 0x141486f93: mov rdx, rax
    rdx = v3471;

    // 0x141486f96: sub rdx, r12
    rdx = v3487;

    // 0x141486fa3: mov r13, rax
    r13 = v3471;

    // 0x141486fd6: mov r11, rsi
    r11 = v3335;

    // 0x141486fea: mov r10, rcx
    r10 = v3442;

    // 0x141487034: mov r11, r10
    r11 = v3731;

    // 0x14148705b: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x141487063: mov rax, r14
    rax = v3777;

    // 0x14148706e: mov rdi, rsi
    rdi = v3335;

    // 0x141487080: add rdi, rax
    rdi = v3788;

    // 0x141487083: imul rcx, qword ptr [rbp - 8]
    rcx = v3767;

    // 0x141487092: mov rdx, r14
    rdx = v3777;

    // 0x14148709e: mov r8, rdi
    r8 = v3816;

    // 0x1414870a9: add rdi, rax
    rdi = v3846;

    // 0x1414870af: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x1414870bc: add r9, r9
    r9 = v3887;

    // 0x1414870bf: lea rax, [rdi + rdx]
    rax = v3883;

    // 0x1414870c3: mov r13, rdx
    r13 = v3883;

    // 0x1414870c6: mov rdx, rax
    rdx = v3902;

    // 0x1414870c9: sub rax, r9
    rax = v3902;

    // 0x1414870d0: mov r12, rdi
    r12 = v3867;

    // 0x1414870da: mov r8, r13
    r8 = v3904;

    // 0x1414870dd: shr r8, 0x20
    r8 = t1;

    // 0x1414870e1: mov r9, rdi
    r9 = v3867;

    // 0x1414870f8: and rdx, r8
    rdx = t2;

    // 0x1414870fb: mov r10, r13
    r10 = v3904;

    // 0x1414870fe: shr r10, 0x21
    r10 = t3;

    // 0x141487105: adc r12d, r10d
    r12 = t4;

    // 0x141487108: and rax, r8
    rax = t5;

    // 0x14148710e: sbb r12d, edi
    r12 = t4;

    // 0x141487111: shl r12, 0x21
    r12 = t6;

    // 0x141487115: or r12, rax
    r12 = t7;

    // 0x14148711f: sub r12, r11
    r12 = t8;

    // 0x141487129: sub r12, rcx
    r12 = t9;

    // 0x141487131: add r12, rcx
    r12 = v3824;

    // 0x141487141: mov rdi, r13
    rdi = v3904;

    // 0x141487144: xor rdi, rax
    rdi = t10;

    // 0x141487147: imul rdi, rax
    rdi = t11;

    // 0x14148714b: mov rcx, rdi
    rcx = v4112;

    // 0x14148714e: shr rcx, 0x3c
    rcx = t12;

    // 0x141487152: mov rdx, rdi
    rdx = v4112;

    // 0x141487155: shr rdx, 0x20
    rdx = t13;

    // 0x141487159: shr rdx, cl
    rdx = t14;

    // 0x141487166: mov r9, r13
    r9 = v3904;

    // 0x141487169: xor r9, r8
    r9 = t15;

    // 0x14148716c: imul r9, r8
    r9 = t16;

    // 0x141487170: mov rcx, r9
    rcx = v4152;

    // 0x141487173: shr rcx, 0x3c
    rcx = t17;

    // 0x141487177: mov rsi, r9
    rsi = v4152;

    // 0x14148717a: shr rsi, 0x20
    rsi = t18;

    // 0x14148717e: shr rsi, cl
    rsi = t19;

    // 0x141487181: xor rdx, rdi
    rdx = t20;

    // 0x141487184: imul rdx, rax
    rdx = t21;

    // 0x141487188: xor rsi, r9
    rsi = t22;

    // 0x14148718b: imul rsi, r8
    rsi = t23;

    // 0x141487199: mov r8, r13
    r8 = v3904;

    // 0x14148719c: xor r8, rdi
    r8 = t24;

    // 0x14148719f: imul r8, rdi
    r8 = t25;

    // 0x1414871a3: mov rcx, r8
    rcx = v4214;

    // 0x1414871a6: shr rcx, 0x3c
    rcx = t26;

    // 0x1414871aa: mov rax, r8
    rax = v4214;

    // 0x1414871ad: shr rax, 0x20
    rax = t27;

    // 0x1414871b1: shr rax, cl
    rax = t28;

    // 0x1414871b4: xor rax, r8
    rax = t29;

    // 0x1414871b7: imul rax, rdi
    rax = t30;

    // 0x1414871bb: xor rax, rdx
    rax = t31;

    // 0x1414871c8: mov r8, r13
    r8 = v3904;

    // 0x1414871d2: xor r8, rdi
    r8 = t32;

    // 0x1414871d5: imul r8, rdi
    r8 = t33;

    // 0x1414871d9: mov rcx, r8
    rcx = v4283;

    // 0x1414871dc: shr rcx, 0x3c
    rcx = t34;

    // 0x1414871e0: mov r9, r8
    r9 = v4283;

    // 0x1414871e3: shr r9, 0x20
    r9 = t35;

    // 0x1414871e7: shr r9, cl
    r9 = t36;

    // 0x1414871f4: xor rcx, rax
    rcx = t37;

    // 0x1414871f7: xor r9, r8
    r9 = t38;

    // 0x1414871fa: imul r9, rdi
    r9 = t39;

    // 0x1414871fe: xor r9, rdx
    r9 = t40;

    // 0x14148720b: xor r8, r9
    r8 = t41;

    // 0x14148720e: xor rsi, rdx
    rsi = t42;

    // 0x141487222: add rbx, rsi
    rbx = t43;

    // 0x141487227: or r8, rcx
    r8 = t44;

    // 0x14148722a: sete dil
    rdi = t45;

    // 0x141487238: mov r9, r13
    r9 = v3904;

    // 0x14148723b: xor r9, r8
    r9 = t46;

    // 0x14148723e: imul r9, r8
    r9 = t47;

    // 0x141487242: mov rcx, r9
    rcx = v4403;

    // 0x141487245: shr rcx, 0x3c
    rcx = t48;

    // 0x141487249: mov r10, r9
    r10 = v4403;

    // 0x14148724c: shr r10, 0x20
    r10 = t49;

    // 0x141487250: shr r10, cl
    r10 = t50;

    // 0x141487253: xor r10, r9
    r10 = t51;

    // 0x141487256: imul r10, r8
    r10 = t52;

    // 0x14148725a: xor r10, rdx
    r10 = t53;

    // 0x14148726f: sete cl
    rcx = t54;

    // 0x141487272: and ecx, edi
    rcx = t55;

    // 0x141487274: mov rsi, rcx
    rsi = v4465;

    // 0x141487285: mov r9, r14
    r9 = v3777;

    // 0x14148728f: mov rcx, r9
    rcx = v4496;

    // 0x141487296: mov r8, r9
    r8 = v4496;

    // 0x1414872aa: mov r11, r14
    r11 = v3777;

    // 0x1414872b4: mov rcx, r11
    rcx = v4536;

    // 0x1414872bb: mov rdx, r11
    rdx = v4536;

    // 0x1414872ed: mov r9, r14
    r9 = v3777;

    // 0x1414872f7: mov rcx, r9
    rcx = v4614;

    // 0x1414872fe: mov r10, r9
    r10 = v4614;

    // 0x141487329: mov r10, r14
    r10 = v3777;

    // 0x141487333: mov rcx, r10
    rcx = v4681;

    // 0x14148733a: mov r11, r10
    r11 = v4681;

    // 0x14148735e: imul rbx, rsi
    rbx = t56;

    // 0x141487362: mov rax, qword ptr [rbp - 0x38]
    rax = v3030;

    // 0x141487369: mov r11, qword ptr [rbp - 0x18]
    r11 = v2794;

    // 0x14148737a: sub rdi, rbx
    rdi = t57;

    // 0x141487385: imul rdi, rsi
    rdi = v4763;

    // 0x14148738f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x141487393: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14148739a: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1414873a2: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1414873aa: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1414873b8: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x1414873c6: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1414873d1: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x1414873e9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2927;

    // 0x141487402: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2985;

    // 0x14148741f: mov r9, r14
    r9 = v3777;

    // 0x141487429: mov rcx, r9
    rcx = v4942;

    // 0x141487430: mov r10, r9
    r10 = v4942;

    // 0x14148744c: mov rcx, r13
    rcx = v4929;

    // 0x14148745f: add rdi, rbx
    rdi = t58;

    // 0x141487462: sub r10, rdi
    r10 = t59;

    // 0x14148746f: add rbx, r10
    rbx = t60;

    // 0x141487476: add rbx, rdi
    rbx = v5024;

    // 0x141487483: mov rsi, r14
    rsi = v3777;

    // 0x14148748d: mov rcx, rsi
    rcx = v5073;

    // 0x141487494: mov rax, rsi
    rax = v5073;

    // 0x14148749b: shr rax, cl
    rax = v5088;

    // 0x1414874ab: mov r8, r14
    r8 = v3777;

    // 0x1414874b5: mov rcx, r8
    rcx = v5120;

    // 0x1414874bc: mov rsi, r8
    rsi = v5120;

    // 0x1414874de: mov rdi, r14
    rdi = v3777;

    // 0x1414874e8: mov rcx, rdi
    rcx = v5182;

    // 0x1414874ef: mov r8, rdi
    r8 = v5182;

    // 0x141487506: mov r9, rcx
    r9 = v5213;

    // 0x141487527: mov r15, rcx
    r15 = v5253;

    // 0x14148753b: mov rsi, r14
    rsi = v3777;

    // 0x14148754c: mov rcx, rsi
    rcx = v5295;

    // 0x141487553: mov rdi, rsi
    rdi = v5295;

    // 0x141487574: mov rsi, rcx
    rsi = v5344;

    // 0x14148757e: mov rdi, qword ptr [rbp - 8]
    rdi = v2886;

    // 0x141487587: mov r13, r11
    r13 = v4752;

    // 0x141487594: sub r10, rbx
    r10 = t61;

    // 0x14148759e: imul r10, rcx
    r10 = v5379;

    // 0x1414875a2: mov rcx, r15
    rcx = v5260;

    // 0x1414875b0: mov r15, rdx
    r15 = v5427;

    // 0x1414875c4: mov rcx, r14
    rcx = v5440;

    // 0x1414875cb: mov r9, r14
    r9 = v5440;

    // 0x1414875df: mov r11, qword ptr [rbp - 0x20]
    r11 = v3341;

    // 0x1414875fc: mov rdx, r9
    rdx = v5513;

    // 0x1414875ff: sub rdx, rbx
    rdx = t62;

    // 0x141487602: sub rdx, r10
    rdx = t63;

    // 0x14148760f: mov r8, qword ptr [rbp - 0x48]
    r8 = v4869;

    // 0x141487613: mov r9, r8
    r9 = v5551;

    // 0x141487616: xor r9, rsi
    r9 = t64;

    // 0x141487619: imul r9, rsi
    r9 = t65;

    // 0x14148761d: mov rcx, r9
    rcx = v5562;

    // 0x141487620: shr rcx, 0x3c
    rcx = t66;

    // 0x141487624: mov rax, r9
    rax = v5562;

    // 0x141487627: shr rax, 0x20
    rax = t67;

    // 0x14148762b: shr rax, cl
    rax = t68;

    // 0x141487638: add rdi, rdx
    rdi = t69;

    // 0x14148763b: xor rax, r9
    rax = t70;

    // 0x14148763e: imul rax, rsi
    rax = t71;

    // 0x14148764c: mov r9, r8
    r9 = v5551;

    // 0x14148764f: xor r9, rsi
    r9 = t72;

    // 0x141487652: imul r9, rsi
    r9 = t73;

    // 0x141487656: mov rcx, r9
    rcx = v5623;

    // 0x141487659: shr rcx, 0x3c
    rcx = t74;

    // 0x14148765d: mov rdx, r9
    rdx = v5623;

    // 0x141487660: shr rdx, 0x20
    rdx = t75;

    // 0x141487664: shr rdx, cl
    rdx = t76;

    // 0x141487667: xor rdx, r9
    rdx = t77;

    // 0x14148766a: imul rdx, rsi
    rdx = t78;

    // 0x14148766e: xor rdx, rax
    rdx = t79;

    // 0x14148767b: mov r9, r8
    r9 = v5551;

    // 0x14148767e: xor r9, rsi
    r9 = t80;

    // 0x141487681: imul r9, rsi
    r9 = t81;

    // 0x141487685: mov rcx, r9
    rcx = v5681;

    // 0x141487688: shr rcx, 0x3c
    rcx = t82;

    // 0x14148768c: mov r11, r9
    r11 = v5681;

    // 0x14148768f: shr r11, 0x20
    r11 = t83;

    // 0x141487693: shr r11, cl
    r11 = t84;

    // 0x1414876a0: xor rcx, rdx
    rcx = t85;

    // 0x1414876a3: xor r11, r9
    r11 = t86;

    // 0x1414876a6: imul r11, rsi
    r11 = t87;

    // 0x1414876aa: xor r11, rax
    r11 = t88;

    // 0x1414876b7: xor r9, r11
    r9 = t89;

    // 0x1414876be: mov rdx, r13
    rdx = v5375;

    // 0x1414876cb: mov r14, qword ptr [rbp - 0x10]
    r14 = v2911;

    // 0x1414876d2: lea rdx, [r10 + rdi]
    rdx = v5400;

    // 0x1414876d6: add rdx, rbx
    rdx = t90;

    // 0x1414876e3: sub rsi, rdx
    rsi = t91;

    // 0x1414876f2: or r9, rcx
    r9 = t92;

    // 0x1414876f5: sete r11b
    r11 = t93;

    // 0x141487706: mov r14, r8
    r14 = v5551;

    // 0x141487709: xor r14, r9
    r14 = t94;

    // 0x14148770c: imul r14, r9
    r14 = t95;

    // 0x141487710: mov rcx, r14
    rcx = v5836;

    // 0x141487713: shr rcx, 0x3c
    rcx = t96;

    // 0x141487717: mov r15, r14
    r15 = v5836;

    // 0x14148771a: shr r15, 0x20
    r15 = t97;

    // 0x14148771e: shr r15, cl
    r15 = t98;

    // 0x141487721: xor r15, r14
    r15 = t99;

    // 0x141487724: imul r15, r9
    r15 = t100;

    // 0x141487728: xor r15, rax
    r15 = t101;

    // 0x14148773b: sete r9b
    r9 = t102;

    // 0x14148773f: mov r15, r9
    r15 = v5900;

    // 0x14148774c: xor r8, r9
    r8 = t103;

    // 0x14148774f: imul r8, r9
    r8 = t104;

    // 0x141487753: mov rcx, r8
    rcx = v5913;

    // 0x141487756: shr rcx, 0x3c
    rcx = t105;

    // 0x14148775a: mov r13, r8
    r13 = v5913;

    // 0x14148775d: shr r13, 0x20
    r13 = t106;

    // 0x141487761: shr r13, cl
    r13 = t107;

    // 0x14148776b: xor r13, r8
    r13 = t108;

    // 0x14148776e: imul r13, r9
    r13 = t109;

    // 0x141487772: xor r13, rax
    r13 = t110;

    // 0x141487775: mov rax, r13
    rax = v5962;

    // 0x141487778: sub rax, rbx
    rax = t111;

    // 0x14148777b: sub rax, r10
    rax = t112;

    // 0x14148777e: sub rax, rdi
    rax = v5979;

    // 0x141487781: sub rax, rsi
    rax = v5987;

    // 0x14148778e: add rcx, rax
    rcx = t113;

    // 0x141487791: add rdx, qword ptr [rbp - 0x80]
    rdx = t114;

    // 0x141487795: add rdx, rsi
    rdx = v6013;

    // 0x1414877a2: add rax, rdx
    rax = t115;

    // 0x1414877b0: add rax, rcx
    rax = v6031;

    // 0x1414877b7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4973;

    // 0x1414877bb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4817;

    // 0x1414877bf: sub rdi, rdx
    rdi = v6075;

    // 0x1414877c2: mov rax, qword ptr [rbp - 0x30]
    rax = v4988;

    // 0x1414877c6: or rax, qword ptr [rbp - 0x70]
    rax = v4771;

    // 0x1414877ca: mov r8, rax
    r8 = v6087;

    // 0x1414877d4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x1414877de: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4899;

    // 0x1414877e5: mov rax, rsi
    rax = v6124;

    // 0x1414877eb: mov rcx, r8
    rcx = v6094;

    // 0x1414877ee: or rcx, qword ptr [rbp - 0x78]
    rcx = t116;

    // 0x1414877f2: imul rcx, rdi
    rcx = t117;

    // 0x1414877f6: sub rax, rdx
    rax = v6128;

    // 0x1414877f9: sub rax, rcx
    rax = t118;

    // 0x1414877fc: imul rax, qword ptr [rbp - 0x28]
    rax = v6156;

    // 0x141487801: add rax, rcx
    rax = t119;

    // 0x141487804: sub rdi, rax
    rdi = t120;

    // 0x14148780c: lea rcx, [rax + rdx]
    rcx = v6168;

    // 0x141487810: mov r8, rdx
    r8 = v6073;

    // 0x141487813: add rcx, rdi
    rcx = v6188;

    // 0x141487816: add rdi, rax
    rdi = v6168;

    // 0x141487819: or r15, qword ptr [rbp - 8]
    r15 = v5792;

    // 0x14148781d: mov rax, rdi
    rax = v6200;

    // 0x141487820: neg rax
    rax = t121;

    // 0x141487827: add rax, rcx
    rax = v6192;

    // 0x14148782e: mov r9, qword ptr [rbp - 0x90]
    r9 = v5344;

    // 0x14148783c: mov r11, qword ptr [rbp - 0x58]
    r11 = v4830;

    // 0x141487840: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4869;

    // 0x141487844: sub r11, rdx
    r11 = t122;

    // 0x141487847: mov dil, byte ptr [rbp - 0x40]
    rdi = t123;

    // 0x141487865: mov r9, rdx
    r9 = v6259;

    // 0x141487868: mov rbx, rdx
    rbx = v6259;

    // 0x14148786b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3777;

    // 0x141487872: sub r9, rdx
    r9 = t124;

    // 0x141487879: add r9, rdx
    r9 = v6313;

    // 0x14148787c: mov r10, r8
    r10 = v6190;

    // 0x14148787f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3904;

    // 0x141487886: sub r10, rdx
    r10 = t125;

    // 0x141487894: add r10, rdx
    r10 = v6337;

    // 0x141487897: mov r12, rsi
    r12 = v6124;

    // 0x14148789d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4856;

    // 0x1414878a4: or edx, r14d
    rdx = t126;

    // 0x1414878a7: add esi, r14d
    rsi = t127;

    // 0x1414878aa: mov r8d, esi
    r8 = t127;

    // 0x1414878b7: or rcx, r15
    rcx = v6208;

    // 0x1414878be: mov rax, r11
    rax = v6261;

    // 0x1414878c5: add rax, rbx
    rax = v6311;

    // 0x1414878d1: mov ebx, r14d
    rbx = t128;

    // 0x1414878d4: and ebx, edx
    rbx = t129;

    // 0x1414878d6: and r8d, edx
    r8 = t130;

    // 0x1414878db: mov r15, r12
    r15 = v6370;

    // 0x1414878e2: mov rcx, r14
    rcx = v6374;

    // 0x1414878e5: shr rcx, 0x1d
    rcx = t131;

    // 0x1414878e9: mov r11d, ecx
    r11 = t132;

    // 0x1414878ec: and r11d, edx
    r11 = t133;

    // 0x1414878ef: lea eax, [r15 + rcx]
    rax = t134;

    // 0x1414878f3: or ecx, r15d
    rcx = t135;

    // 0x141487904: seta bl
    rbx = t136;

    // 0x141487907: add eax, edi
    rax = t134;

    // 0x141487909: mov r8d, eax
    r8 = t134;

    // 0x14148790c: and r8d, edx
    r8 = t137;

    // 0x141487911: sub eax, ebx
    rax = t138;

    // 0x141487913: and edx, eax
    rdx = t139;

    // 0x141487915: shl rax, 0x1d
    rax = t140;

    // 0x141487919: or rsi, rax
    rsi = v6607;

    // 0x141487920: shr r14, 0x3a
    r14 = t141;

    // 0x141487927: or al, r14b
    rax = t142;

    // 0x14148792d: seta r11b
    r11 = t143;

    // 0x141487948: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x14148794c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6054;

    // 0x141487953: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6229;

    // 0x14148795b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6443;

    // 0x14148796e: seta dl
    rdx = t144;

    // 0x141487971: add ecx, ebx
    rcx = t145;

    // 0x141487973: neg ecx
    rcx = t146;

    // 0x14148797b: sete cl
    rcx = t147;

    // 0x14148797e: add r12b, r14b
    r12 = t142;

    // 0x141487981: add r12b, dil
    r12 = t142;

    // 0x141487984: and bl, cl
    rbx = t148;

    // 0x141487986: or bl, dl
    rbx = t149;

    // 0x141487988: add bl, al
    rbx = t150;

    // 0x14148798a: sub r12b, bl
    r12 = t151;

    // 0x141487997: and rax, rsi
    rax = t152;

    // 0x14148799a: movzx ecx, r12b
    rcx = t153;

    // 0x14148799e: shl rcx, 0x3a
    rcx = t154;

    // 0x1414879a2: or rax, rcx
    rax = t155;

    // 0x1414879a5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4843;

    // 0x1414879ac: sub rcx, rax
    rcx = t156;

    // 0x1414879af: mov r12, qword ptr [rbp - 0x40]
    r12 = v6419;

    // 0x1414879b7: add rcx, rax
    rcx = v6851;

    // 0x1414879cb: mov r10, qword ptr [rbp - 0x78]
    r10 = v4465;

    // 0x1414879cf: imul rsi, r10
    rsi = t157;

    // 0x1414879dd: add rdx, rsi
    rdx = t158;

    // 0x1414879e0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4771;

    // 0x1414879e4: imul rdx, rbx
    rdx = v6903;

    // 0x1414879e8: sub rsi, rdx
    rsi = t159;

    // 0x1414879f5: add rdi, rsi
    rdi = t160;

    // 0x1414879fd: sub rsi, rdi
    rsi = v6917;

    // 0x141487a0a: add r9, rsi
    r9 = t161;

    // 0x141487a0d: mov rax, qword ptr [rbp - 0x28]
    rax = v5387;

    // 0x141487a11: imul r9, rax
    r9 = v6949;

    // 0x141487a15: mov r15, qword ptr [rbp - 0x20]
    r15 = v5484;

    // 0x141487a19: or rax, r15
    rax = v6957;

    // 0x141487a23: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3335;

    // 0x141487a2a: mov r8, qword ptr [rbp - 0x100]
    r8 = v3738;

    // 0x141487a34: imul rcx, rax
    rcx = v6983;

    // 0x141487a3b: mov rax, qword ptr [rbp - 0x108]
    rax = v4054;

    // 0x141487a42: sub rax, rcx
    rax = t162;

    // 0x141487a45: mov r14, qword ptr [rbp - 0x98]
    r14 = v6208;

    // 0x141487a50: add rax, r8
    rax = v6995;

    // 0x141487a5a: mov rax, qword ptr [rbp - 0x48]
    rax = v4869;

    // 0x141487a5e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4973;

    // 0x141487a62: sub rax, rcx
    rax = v7038;

    // 0x141487a69: add rax, rcx
    rax = v7040;

    // 0x141487a73: mov r8, qword ptr [rbp - 0x18]
    r8 = v6282;

    // 0x141487a77: or r8, r15
    r8 = v6963;

    // 0x141487a7a: or r8, r14
    r8 = v7013;

    // 0x141487a7d: mov rax, qword ptr [rbp - 0xf0]
    rax = v4882;

    // 0x141487a84: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4916;

    // 0x141487a8b: sub rax, rcx
    rax = v7089;

    // 0x141487a92: add r8, rcx
    r8 = v7091;

    // 0x141487aa6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4348;

    // 0x141487aad: sub rax, rcx
    rax = t163;

    // 0x141487ab0: imul rax, rbx
    rax = v7128;

    // 0x141487ab4: add rax, rcx
    rax = t164;

    // 0x141487ab7: mov r8, qword ptr [rbp - 0x38]
    r8 = v5513;

    // 0x141487abb: sub r8, rax
    r8 = t165;

    // 0x141487ac8: add rcx, r8
    rcx = t166;

    // 0x141487acf: sub r13, rax
    r13 = t167;

    // 0x141487ad2: sub r13, rcx
    r13 = v7172;

    // 0x141487adf: add r8, r13
    r8 = t168;

    // 0x141487ae2: add rax, qword ptr [rbp - 0x80]
    rax = t169;

    // 0x141487ae6: add rax, rcx
    rax = v7198;

    // 0x141487af3: add rcx, rax
    rcx = t170;

    // 0x141487af6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5944;

    // 0x141487b01: add rcx, r8
    rcx = v7216;

    // 0x141487b15: imul rax, r10
    rax = t171;

    // 0x141487b19: sub rsi, r9
    rsi = t172;

    // 0x141487b26: add rcx, rsi
    rcx = t173;

    // 0x141487b2d: sub rsi, rcx
    rsi = v7255;

    // 0x141487b3a: add r8, rsi
    r8 = t174;

    // 0x141487b42: sub rsi, r8
    rsi = v7277;

    // 0x141487b4f: add r10, rsi
    r10 = t175;

    // 0x141487b56: add rax, qword ptr [rbp - 0x88]
    rax = t176;

    // 0x141487b5d: add rax, rdx
    rax = t177;

    // 0x141487b60: add rax, rdi
    rax = v7329;

    // 0x141487b63: add rax, r9
    rax = t178;

    // 0x141487b66: add rax, rcx
    rax = v7345;

    // 0x141487b69: add rax, r8
    rax = v7353;

    // 0x141487b6c: add rax, r10
    rax = v7361;

    // 0x141487b79: add rcx, rax
    rcx = t179;

    // 0x141487b7c: add rcx, qword ptr [rbp - 0x10]
    rcx = t180;

    // 0x141487b80: mov r12, r11
    r12 = v6693;

    // 0x141487b8a: pop rbp
    rbp = v2057;

    // 0x14041512a: mov rsp, r12
    rsp = v7395;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6708;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6721;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6327;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6362;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6874;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7019;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7054;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7105;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7429;

    // 0x14014ff7b: mov rax, rcx
    rax = v7423;

    // 0x14014ff88: mov r10, rsi
    r10 = v7557;

    // 0x14014ff8b: imul r10, r8
    r10 = t181;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7565;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t182;

    // 0x14014ff96: mov rcx, r10
    rcx = v7565;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t183;

    // 0x14014ff9d: shr rbx, cl
    rbx = t184;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7479;

    // 0x14014ffa3: xor rbx, r10
    rbx = t185;

    // 0x14014ffa6: imul rbx, r8
    rbx = t186;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t187;

    // 0x14014ffad: shl rax, 0x30
    rax = t188;

    // 0x14014ffb1: or rax, r9
    rax = t189;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t190;

    // 0x14014ffc9: neg rcx
    rcx = t191;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t192;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t193;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t194;

    // 0x14014fff8: imul rdx, rbx
    rdx = t195;

    // 0x140150003: sub r9, rdx
    r9 = t196;

    // 0x140150006: mov rdx, rax
    rdx = v7621;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x140415aef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401abebe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401abecf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141486d38: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141486d6d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141486d94: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xba3c13762e8d67d0;

    // 0x141486da8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x155806e55de3082a;

    // 0x141486dbc: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x155806e55de30829;

    // 0x141486dd8: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x141486e03: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2985;

    // 0x141486e20: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x430b1672c491d944;

    // 0x141486e49: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3030;

    // 0x141486e6d: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x141486e9b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x141486efb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141486f27: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3341;

    // 0x141486f83: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141486fb3: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141486ff4: cmp rdi, r9
    *(bytes<0>*)<sym> = v3400;

    // 0x141486ffb: cmp rcx, r9
    *(bytes<0>*)<sym> = v3442;

    // 0x14148701b: cmp eax, 0x6e1bdd51
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487071: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3335;

    // 0x141487102: cmp rdx, r9
    *(bytes<0>*)<sym> = v3973;

    // 0x141487105: adc r12d, r10d
    *(bytes<0>*)<sym> = t281;

    // 0x14148710b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487118: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0x7b;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0xad;
    *(uint8_t*)0x7fff001fed33 = 0xc3;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0xaa;
    *(uint64_t*)0x7fff001fed30 = v3738;

    // 0x141487122: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t282;
    *(uint8_t*)0x7fff001fed2e = t283;
    *(uint8_t*)0x7fff001fed2d = t284;
    *(uint8_t*)0x7fff001fed2c = t285;
    *(uint8_t*)0x7fff001fed2b = t286;
    *(uint8_t*)0x7fff001fed2a = t287;
    *(uint8_t*)0x7fff001fed29 = t288;
    *(uint64_t*)0x7fff001fed28 = v4054;

    // 0x1414871cb: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t289;
    *(uint8_t*)0x7fff001fed56 = t290;
    *(uint8_t*)0x7fff001fed55 = t291;
    *(uint8_t*)0x7fff001fed54 = t292;
    *(uint8_t*)0x7fff001fed53 = t293;
    *(uint8_t*)0x7fff001fed52 = t294;
    *(uint8_t*)0x7fff001fed51 = t295;
    *(uint64_t*)0x7fff001fed50 = v3904;

    // 0x141487211: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t296;
    *(uint8_t*)0x7fff001fed3e = t297;
    *(uint8_t*)0x7fff001fed3d = t298;
    *(uint8_t*)0x7fff001fed3c = t299;
    *(uint8_t*)0x7fff001fed3b = t300;
    *(uint8_t*)0x7fff001fed3a = t301;
    *(uint8_t*)0x7fff001fed39 = t302;
    *(uint64_t*)0x7fff001fed38 = v4348;

    // 0x141487267: cmp r10, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x141487272: and ecx, edi
    *(bytes<0>*)<sym> = t304;

    // 0x141487277: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t305;
    *(uint8_t*)0x7fff001fedbe = t306;
    *(uint8_t*)0x7fff001fedbd = t307;
    *(uint8_t*)0x7fff001fedbc = t308;
    *(uint8_t*)0x7fff001fedbb = t309;
    *(uint8_t*)0x7fff001fedba = t310;
    *(uint8_t*)0x7fff001fedb9 = t311;
    *(uint64_t*)0x7fff001fedb8 = v4465;

    // 0x141487381: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4771;

    // 0x141487396: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x69;
    *(uint8_t*)0x7fff001fedb6 = 0x63;
    *(uint8_t*)0x7fff001fedb5 = 0x2f;
    *(uint8_t*)0x7fff001fedb4 = 0x4b;
    *(uint8_t*)0x7fff001fedb3 = 0xe2;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v4804;

    // 0x14148739e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t312;
    *(uint8_t*)0x7fff001fede6 = t313;
    *(uint8_t*)0x7fff001fede5 = t314;
    *(uint8_t*)0x7fff001fede4 = t315;
    *(uint8_t*)0x7fff001fede3 = t316;
    *(uint8_t*)0x7fff001fede2 = t317;
    *(uint8_t*)0x7fff001fede1 = t318;
    *(uint64_t*)0x7fff001fede0 = v4817;

    // 0x1414873a6: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t319;
    *(uint8_t*)0x7fff001fedde = t320;
    *(uint8_t*)0x7fff001feddd = t321;
    *(uint8_t*)0x7fff001feddc = t322;
    *(uint8_t*)0x7fff001feddb = t323;
    *(uint8_t*)0x7fff001fedda = t324;
    *(uint8_t*)0x7fff001fedd9 = t325;
    *(uint64_t*)0x7fff001fedd8 = v4830;

    // 0x1414873b1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t326;
    *(uint8_t*)0x7fff001fed5e = t327;
    *(uint8_t*)0x7fff001fed5d = t328;
    *(uint8_t*)0x7fff001fed5c = t329;
    *(uint8_t*)0x7fff001fed5b = t330;
    *(uint8_t*)0x7fff001fed5a = t331;
    *(uint8_t*)0x7fff001fed59 = t332;
    *(uint64_t*)0x7fff001fed58 = v4843;

    // 0x1414873bf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t333;
    *(uint8_t*)0x7fff001fed66 = t334;
    *(uint8_t*)0x7fff001fed65 = t335;
    *(uint8_t*)0x7fff001fed64 = t336;
    *(uint8_t*)0x7fff001fed63 = t337;
    *(uint8_t*)0x7fff001fed62 = t338;
    *(uint8_t*)0x7fff001fed61 = t339;
    *(uint64_t*)0x7fff001fed60 = v4856;

    // 0x1414873cd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t340;
    *(uint8_t*)0x7fff001fedee = t341;
    *(uint8_t*)0x7fff001feded = t342;
    *(uint8_t*)0x7fff001fedec = t343;
    *(uint8_t*)0x7fff001fedeb = t344;
    *(uint8_t*)0x7fff001fedea = t345;
    *(uint8_t*)0x7fff001fede9 = t346;
    *(uint64_t*)0x7fff001fede8 = v4869;

    // 0x1414873d8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t347;
    *(uint8_t*)0x7fff001fed46 = t348;
    *(uint8_t*)0x7fff001fed45 = t349;
    *(uint8_t*)0x7fff001fed44 = t350;
    *(uint8_t*)0x7fff001fed43 = t351;
    *(uint8_t*)0x7fff001fed42 = t352;
    *(uint8_t*)0x7fff001fed41 = t353;
    *(uint64_t*)0x7fff001fed40 = v4882;

    // 0x1414873f1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4899;

    // 0x14148740a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4916;

    // 0x141487448: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4973;

    // 0x141487451: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4988;

    // 0x141487509: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4d;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0x23;
    *(uint8_t*)0x7fff001fed94 = 0xea;
    *(uint8_t*)0x7fff001fed93 = 0x6e;
    *(uint8_t*)0x7fff001fed92 = 0x83;
    *(uint8_t*)0x7fff001fed91 = 0x10;
    *(uint64_t*)0x7fff001fed90 = v5213;

    // 0x14148752a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0x2e;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xcd;
    *(uint8_t*)0x7fff001fed8b = 0xcc;
    *(uint8_t*)0x7fff001fed8a = 0x2d;
    *(uint8_t*)0x7fff001fed89 = 0x94;
    *(uint64_t*)0x7fff001fed88 = v5253;

    // 0x14148753e: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3777;

    // 0x141487577: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x80;
    *(uint8_t*)0x7fff001feda6 = 0xf7;
    *(uint8_t*)0x7fff001feda5 = 0xfa;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x2c;
    *(uint8_t*)0x7fff001feda2 = 0x2;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v5344;

    // 0x14148759a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5387;

    // 0x1414875e3: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4093;

    // 0x1414875ea: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5484;

    // 0x1414875f8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0x10;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0x86;
    *(uint8_t*)0x7fff001fedfa = 0xeb;
    *(uint8_t*)0x7fff001fedf9 = 0x5a;
    *(uint64_t*)0x7fff001fedf8 = v5513;

    // 0x1414876ea: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5792;

    // 0x141487738: cmp r15, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x1414877a9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5944;

    // 0x1414877b3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
    *(uint64_t*)0x7fff001fee20 = v6054;

    // 0x1414877cd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6087;

    // 0x14148782a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t362;
    *(uint8_t*)0x7fff001fede6 = t363;
    *(uint8_t*)0x7fff001fede5 = t364;
    *(uint8_t*)0x7fff001fede4 = t365;
    *(uint8_t*)0x7fff001fede3 = t366;
    *(uint8_t*)0x7fff001fede2 = t367;
    *(uint8_t*)0x7fff001fede1 = t368;
    *(uint64_t*)0x7fff001fede0 = v6229;

    // 0x141487857: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6282;

    // 0x14148788d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6208;

    // 0x1414878a4: or edx, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x1414878a7: add esi, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x1414878ba: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6419;

    // 0x1414878c8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t370;
    *(uint8_t*)0x7fff001fedde = t371;
    *(uint8_t*)0x7fff001feddd = t372;
    *(uint8_t*)0x7fff001feddc = t373;
    *(uint8_t*)0x7fff001feddb = t374;
    *(uint8_t*)0x7fff001fedda = t375;
    *(uint8_t*)0x7fff001fedd9 = t376;
    *(uint64_t*)0x7fff001fedd8 = v6443;

    // 0x1414878d1: mov ebx, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x1414878d4: and ebx, edx
    *(bytes<0>*)<sym> = t377;

    // 0x1414878d6: and r8d, edx
    *(bytes<0>*)<sym> = t378;

    // 0x1414878e9: mov r11d, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x1414878ec: and r11d, edx
    *(bytes<0>*)<sym> = t380;

    // 0x1414878ef: lea eax, [r15 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x1414878f3: or ecx, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x1414878f8: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487901: cmp esi, r8d
    *(bytes<0>*)<sym> = t381;

    // 0x14148790c: and r8d, edx
    *(bytes<0>*)<sym> = t382;

    // 0x141487911: sub eax, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x141487913: and edx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x14148792a: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487934: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487945: cmp edx, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x141487950: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v6695;

    // 0x141487957: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v6708;

    // 0x14148795f: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v6721;

    // 0x141487963: mov qword ptr [r11 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6327;

    // 0x141487967: mov qword ptr [r11 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t407;
    *(uint8_t*)0x7fff001feece = t408;
    *(uint8_t*)0x7fff001feecd = t409;
    *(uint8_t*)0x7fff001feecc = t410;
    *(uint8_t*)0x7fff001feecb = t411;
    *(uint8_t*)0x7fff001feeca = t412;
    *(uint8_t*)0x7fff001feec9 = t413;
    *(uint64_t*)0x7fff001feec8 = v6362;

    // 0x141487971: add ecx, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x141487973: neg ecx
    *(bytes<0>*)<sym> = t415;

    // 0x141487975: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t416;

    // 0x14148799a: movzx ecx, r12b
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x1414879ba: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t419;
    *(uint8_t*)0x7fff001fef2e = t420;
    *(uint8_t*)0x7fff001fef2d = t421;
    *(uint8_t*)0x7fff001fef2c = t422;
    *(uint8_t*)0x7fff001fef2b = t423;
    *(uint8_t*)0x7fff001fef2a = t424;
    *(uint8_t*)0x7fff001fef29 = t425;
    *(uint64_t*)0x7fff001fef28 = v6874;

    // 0x141487a53: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7019;

    // 0x141487a6c: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7054;

    // 0x141487a95: mov qword ptr [r11 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7105;

    // 0x141487b04: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t426;
    *(uint8_t*)0x7fff001fefde = t427;
    *(uint8_t*)0x7fff001fefdd = t428;
    *(uint8_t*)0x7fff001fefdc = t429;
    *(uint8_t*)0x7fff001fefdb = t430;
    *(uint8_t*)0x7fff001fefda = t431;
    *(uint8_t*)0x7fff001fefd9 = t432;
    *(uint64_t*)0x7fff001fefd8 = v7230;

    // 0x14041512d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x140415132;

    // 0x14041513a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x14041513e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t433;
    *(uint8_t*)0x7fff001feff6 = t434;
    *(uint8_t*)0x7fff001feff5 = t435;
    *(uint8_t*)0x7fff001feff4 = t436;
    *(uint8_t*)0x7fff001feff3 = t437;
    *(uint8_t*)0x7fff001feff2 = t438;
    *(uint8_t*)0x7fff001feff1 = t439;
    *(uint64_t*)0x7fff001feff0 = v7435;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t440;
    *(uint8_t*)0x7fff001fefee = t441;
    *(uint8_t*)0x7fff001fefed = t442;
    *(uint8_t*)0x7fff001fefec = t443;
    *(uint8_t*)0x7fff001fefeb = t444;
    *(uint8_t*)0x7fff001fefea = t445;
    *(uint8_t*)0x7fff001fefe9 = t446;
    *(uint64_t*)0x7fff001fefe8 = v7443;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t447;
    *(uint8_t*)0x7fff001fefe6 = t448;
    *(uint8_t*)0x7fff001fefe5 = t449;
    *(uint8_t*)0x7fff001fefe4 = t450;
    *(uint8_t*)0x7fff001fefe3 = t451;
    *(uint8_t*)0x7fff001fefe2 = t452;
    *(uint8_t*)0x7fff001fefe1 = t453;
    *(uint64_t*)0x7fff001fefe0 = v7475;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7473;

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
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;
```
