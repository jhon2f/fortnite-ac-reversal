# Devirtualized pseudocode — chain bdll_1803f64bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f64bc` |
| seed | `0xb82a6db53109c907` |
| insns_emulated | `3698` |
| expected_insns | `965` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57523b773efab25f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 976 |
| raw mem_writes | 6444 |
| stmts after lifting | 2304 |
| constant-only writes before fold | 1102 |
| constant-only writes after fold  | 1102 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 591 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec6ac16117aa9668
   rdx = 0x10
   r12 = 0x0
   r13 = 0x41acf6aa6db648c8
   rsp = 0x7fff001fef48
   rip = 0x57523b773efab261
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2792)
    t2 = (v2828 - v2809)
    t3 = (v2838 + v2830)
    t4 = (v2809 + v2792)
    t5 = (v2983 + v2937)
    t6 = (v3421 + v3510)
    t7 = zext<?>(v3739)
    t8 = zext<?>(v3742)
    t9 = zext<?>(v3750)
   t10 = zext<?>(v3755)
   t11 = (v3763 >> 0x1d)
   t12 = zext<?>(v3774)
   t13 = zext<?>(v3777)
   t14 = zext<?>(v3793)
   t15 = (v3794 << 0x1d)
   t16 = (v3756 | v3804)
   t17 = zext<?>(v3818)
   t18 = (v3826 >> 0x3a)
   t19 = concat(extract<63:8>(v3828), (extract<7:0>(v3828) + zext<?>(v3837)))
   t20 = zext<?>(v3852)
   t21 = (v3853 << 0x3a)
   t22 = (v3811 & v3862)
   t23 = (v3864 - v3871)
   t24 = (v3873 + v3855)
   t25 = zext<?>(v3895)
   t26 = zext<?>(v3898)
   t27 = zext<?>(v3906)
   t28 = (v3914 >> 0x17)
   t29 = zext<?>(v3923)
   t30 = zext<?>(v3926)
   t31 = zext<?>(v3942)
   t32 = zext<?>(v3951)
   t33 = (v3943 << 0x17)
   t34 = (v3907 | v3959)
   t35 = (v3973 >> 0x2e)
   t36 = zext<?>(v3990)
   t37 = (v4006 & v3966)
   t38 = (v3991 << 0x2e)
   t39 = (v4008 | v4015)
   t40 = (v4031 - v4022)
   t41 = (v4056 - v4022)
   t42 = (v4058 + v4047)
   t43 = (v4022 + v4041)
   t44 = (v4066 - v4041)
   t45 = (v4090 + v4082)
   t46 = (v4442 ^ v4440)
   t47 = (v4444 * v4440)
   t48 = (v4455 >> 0x3c)
   t49 = (v4464 >> 0x20)
   t50 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
   t51 = (v4482 ^ v4480)
   t52 = (v4484 * v4480)
   t53 = (v4495 >> 0x3c)
   t54 = (v4504 >> 0x20)
   t55 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
   t56 = (v4473 ^ v4451)
   t57 = (v4520 * v4440)
   t58 = (v4513 ^ v4491)
   t59 = (v4531 * v4480)
   t60 = (v4527 ^ v4538)
   t61 = (v4549 ^ v4542)
   t62 = (v4560 ^ v4558)
   t63 = (v4562 * v4558)
   t64 = (v4573 >> 0x3c)
   t65 = (v4582 >> 0x20)
   t66 = (v4584 >> (zext<64>(extract<7:0>(v4575)) & 0x3f))
   t67 = (v4591 ^ v4569)
   t68 = (v4598 * v4558)
   t69 = (v4605 ^ v4538)
   t70 = (v4616 ^ v4609)
   t71 = (v4627 ^ v4625)
   t72 = (v4629 * v4625)
   t73 = (v4640 >> 0x3c)
   t74 = (v4649 >> 0x20)
   t75 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t76 = (v4618 | v4551)
   t77 = (v4658 ^ v4636)
   t78 = (v4672 * v4625)
   t79 = (v4679 ^ v4538)
   t80 = (v4690 ^ v4683)
   t81 = (v4692 | v4665)
   t82 = concat(0x0, ((v4756 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4762)
   t84 = (v4785 ^ v4783)
   t85 = (v4787 * v4783)
   t86 = (v4798 >> 0x3c)
   t87 = (v4807 >> 0x20)
   t88 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t89 = (v4816 ^ v4794)
   t90 = (v4823 * v4783)
   t91 = (v4830 ^ v4538)
   t92 = (v4860 - v4852)
   t93 = (v4870 + v4862)
   t94 = (v4872 * v4770)
   t95 = (v4888 ^ v4884)
   t96 = (v4890 * v4884)
   t97 = (v4901 >> 0x3c)
   t98 = (v4910 >> 0x20)
   t99 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
  t100 = (v4880 + v4852)
  t101 = (v4919 ^ v4897)
  t102 = (v4934 * v4884)
  t103 = (v4947 ^ v4945)
  t104 = (v4949 * v4945)
  t105 = (v4960 >> 0x3c)
  t106 = (v4969 >> 0x20)
  t107 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
  t108 = (v4978 ^ v4956)
  t109 = (v4985 * v4945)
  t110 = (v4992 ^ v4941)
  t111 = (v5003 ^ v4996)
  t112 = (v5014 ^ v5012)
  t113 = (v5016 * v5012)
  t114 = (v5027 >> 0x3c)
  t115 = (v5036 >> 0x20)
  t116 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
  t117 = (v5045 ^ v5023)
  t118 = (v5052 * v5012)
  t119 = (v5059 ^ v4941)
  t120 = (v5072 ^ v5070)
  t121 = (v5076 * v5070)
  t122 = (v5087 >> 0x3c)
  t123 = (v5096 >> 0x20)
  t124 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
  t125 = (v5112 ^ v5063)
  t126 = (v5114 | v5005)
  t127 = (v5105 ^ v5083)
  t128 = (v5128 * v5070)
  t129 = (v5135 ^ v4941)
  t130 = (v5146 ^ v5139)
  t131 = (v5164 - v4926)
  t132 = (v5148 | v5121)
  t133 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
  t134 = (v5211 ^ v5209)
  t135 = (v5213 * v5209)
  t136 = (v5224 >> 0x3c)
  t137 = (v5233 >> 0x20)
  t138 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
  t139 = zext<?>(v5249)
  t140 = (v5242 ^ v5220)
  t141 = (v5270 * v5209)
  t142 = (v5277 ^ v4941)
  t143 = (v5299 - v4926)
  t144 = (v5301 - v5187)
  t145 = (v5359 + v5309)
  t146 = (v5361 * v5257)
  t147 = (v5187 + v5514)
  t148 = (v5529 + v4926)
  t149 = (v5539 - v5531)
  t150 = (v5726 - v4926)
  t151 = (v5728 - v5187)
  t152 = (v5736 - v5514)
  t153 = (v5744 - v5551)
  t154 = (v5760 + v5752)
  t155 = (v5531 + v3330)
  t156 = (v5770 + v5551)
  t157 = (v5778 + v5786)
  t158 = (v5825 - v5832)
  t159 = (v5842 + v5834)
  t160 = (v5852 | v4734)
  t161 = (v5844 * v5854)
  t162 = (v5832 + v5861)
  t163 = (v5877 - v5867)
  t164 = (v5892 + v5884)
  t165 = (v5902 | v5174)
  t166 = (v5894 * v5904)
  t167 = (v5917 - v5867)
  t168 = (v5924 - v5911)
  t169 = (v5940 + v5932)
  t170 = (v5867 + v5911)
  t171 = (v5911 + v5861)
  t172 = (v5950 + v5968)
  t173 = (v5958 + v5968)
  t174 = -(v5980)
  t175 = (v6023 ^ v3408)
  t176 = (v6038 - v6031)
  t177 = -(v6056)
  t178 = (v6066 * v5865)
  t179 = (v6040 - v6078)
  t180 = (v6096 - v6056)
  t181 = (v6098 - v6074)
  t182 = (v6116 - v6074)
  t183 = (v6074 + v6056)
  t184 = (v6106 * v5904)
  t185 = (v6124 - v6140)
  t186 = (v6152 - v6140)
  t187 = (v6132 + v6140)
  t188 = (v6154 - v6170)
  t189 = (v6162 + v6170)
  t190 = (v6094 + v6226)
  t191 = (v6257 + v6255)
  t192 = (v6273 + v6255)
  t193 = (v6289 * v5865)
  t194 = (v6306 - v6302)
  t195 = (v6322 + v6314)
  t196 = (v6324 * v5904)
  t197 = (v6281 - v6302)
  t198 = (v6375 - v6302)
  t199 = (v6391 + v6302)
  t200 = (v6365 - v6332)
  t201 = (v6383 - v6332)
  t202 = (v6399 + v6332)
  t203 = (v6415 - v6433)
  t204 = (v6423 + v6433)
  t205 = (v6465 - v6467)
  t206 = (v6488 * v6469)
  t207 = (v6467 + v6490)
  t208 = zext<?>(v6517)
  t209 = zext<?>(v6520)
  t210 = zext<?>(v6528)
  t211 = zext<?>(v6537)
  t212 = zext<?>(v6542)
  t213 = zext<?>(v6550)
  t214 = zext<?>(v6559)
  t215 = zext<?>(v6562)
  t216 = zext<?>(v6571)
  t217 = (v6581 >> 0x1d)
  t218 = (v6590 >> 0x1c)
  t219 = zext<?>(v6599)
  t220 = concat(0x0, ((v6616 == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, (((~(v6633) & ~(v6637)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6641)
  t223 = zext<?>(v6652)
  t224 = zext<?>(v6657)
  t225 = zext<?>(v6665)
  t226 = zext<?>(v6674)
  t227 = zext<?>(v6683)
  t228 = (v6675 << 0x1d)
  t229 = (v6572 | v6691)
  t230 = (v6705 >> 0x3a)
  t231 = (v6515 >> 0x39)
  t232 = concat(extract<63:8>(v6714), (extract<7:0>(v6714) & 0x11))
  t233 = concat(0x1f7e70, ((v6730 == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v6642), ((v6743 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((v6616 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)))
  t236 = concat(0x0, ((((v6616 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | ((v6730 == 1) ? 0x1 : 0x0)))
  t237 = concat(extract<63:8>(v6771), (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v6821)
  t239 = zext<?>(v6829)
  t240 = concat(extract<63:8>(v6658), ((v6843 == 1) ? 0x1 : 0x0))
  t241 = concat(0x0, ((((~(v6633) & ~(v6637)) == 1) ? 0x1 : 0x0) & ((v6843 == 1) ? 0x1 : 0x0)))
  t242 = concat(0x0, (((((~(v6633) & ~(v6637)) == 1) ? 0x1 : 0x0) & ((v6843 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, ((((((~(v6633) & ~(v6637)) == 1) ? 0x1 : 0x0) & ((v6843 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6714) & 0x11)))
  t244 = concat(0x0, (((((v6616 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | ((v6730 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6707)))
  t245 = concat(0x0, ((((((v6616 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | ((v6730 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6707)) - ((((((~(v6633) & ~(v6637)) == 1) ? 0x1 : 0x0) & ((v6843 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6714) & 0x11))))
  t246 = (v6698 & v6885)
  t247 = concat(0x0, (((((((v6616 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | ((v6730 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6707)) - ((((((~(v6633) & ~(v6637)) == 1) ? 0x1 : 0x0) & ((v6843 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6714) & 0x11))) + 0x28))
  t248 = zext<?>(v6903)
  t249 = (v6904 << 0x3a)
  t250 = (v6887 | v6906)
  t251 = (v6920 * v6913)
  t252 = (v6913 - v6926)
  t253 = (v6922 - v6926)
  t254 = (v6926 + v6938)
  t255 = (v6942 - v6938)
  t256 = (v6938 + v6490)
  t257 = (v6958 * v6974)
  t258 = (v6950 + v6976)
  t259 = (v6966 + v6976)
  t260 = (v6996 - v6988)
  t261 = (v6980 + v7008)
  t262 = (v7008 + v6988)
  t263 = -(v7020)
  t264 = (v7209 * v6974)
  t265 = (v7258 - v7244)
  t266 = (v7290 * v7124)
  t267 = (v7280 - v7298)
  t268 = (v7310 + v7302)
  t269 = (v7302 - v7320)
  t270 = (v7332 + v7324)
  t271 = (v7334 * v6974)
  t272 = (v7324 - v7342)
  t273 = (v7354 + v7346)
  t274 = (v7368 | v6974)
  t275 = (v7375 | v5865)
  t276 = (v7400 * 0xeabd05704f5c0296)
  t277 = (v7407 + v6346)
  t278 = (v7436 + v7244)
  t279 = (v7452 - v7244)
  t280 = (v7444 + v7274)
  t281 = (v7454 - v7274)
  t282 = (v7503 - v7501)
  t283 = (v7513 + v7505)
  t284 = (v7515 * v4763)
  t285 = (v7523 + v7501)
  t286 = (v7535 - v7527)
  t287 = (v7545 + v7537)
  t288 = (v7547 * v7382)
  t289 = (v7555 + v7559)
  t290 = (v7561 + v7527)
  t291 = (v7571 - v7563)
  t292 = (v7527 + v7559)
  t293 = (v7581 + v7555)
  t294 = (v7597 + v7589)
  t295 = (v7346 - v7364)
  t296 = (v7667 + v7659)
  t297 = (v7681 + v7298)
  t298 = (v7689 + v7320)
  t299 = (v7697 + v7342)
  t300 = (v7705 + v7364)
  t301 = (v7729 + v7721)
  t302 = (v7731 + v5802)
  t303 = (v7965 * v7963)
  t304 = (v7971 >> 0x20)
  t305 = (v7980 >> 0x3c)
  t306 = (v7973 >> (zext<64>(extract<7:0>(v7982)) & 0x3f))
  t307 = (v7967 ^ v7989)
  t308 = (v8029 * v7963)
  t309 = (v8036 ^ v7803)
  t310 = (v8091 * v8040)
  t311 = (v8108 ^ v8093)
  t312 = zext<?>(v8119)
  t313 = (v8129 * v8040)
  t314 = (v8135 ^ v8131)
  t315 = (((v8163 | v8167) == 1) ? v8081 : v8153)
  t316 = (((~(v8184) & ~(v8188)) == 1) ? v8137 : v8180)
  t317 = (v8192 * v8040)
  t318 = (v8198 ^ v7803)
  t319 = (v8211 ^ v8194)
  t320 = (v8225 * v8040)
  t321 = (v8231 - v8227)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2054)
  t365 = extract<55:48>(v2054)
  t366 = extract<47:40>(v2054)
  t367 = extract<39:32>(v2054)
  t368 = extract<31:24>(v2054)
  t369 = extract<23:16>(v2054)
  t370 = extract<15:8>(v2054)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2247)
  t379 = extract<55:48>(v2247)
  t380 = extract<47:40>(v2247)
  t381 = extract<39:32>(v2247)
  t382 = extract<31:24>(v2247)
  t383 = extract<23:16>(v2247)
  t384 = extract<15:8>(v2247)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v3343)
  t407 = extract<55:48>(v3343)
  t408 = extract<47:40>(v3343)
  t409 = extract<39:32>(v3343)
  t410 = extract<31:24>(v3343)
  t411 = extract<23:16>(v3343)
  t412 = extract<15:8>(v3343)
  t413 = extract<63:56>(v3356)
  t414 = extract<55:48>(v3356)
  t415 = extract<47:40>(v3356)
  t416 = extract<39:32>(v3356)
  t417 = extract<31:24>(v3356)
  t418 = extract<23:16>(v3356)
  t419 = extract<15:8>(v3356)
  t420 = extract<63:56>(v3369)
  t421 = extract<55:48>(v3369)
  t422 = extract<47:40>(v3369)
  t423 = extract<39:32>(v3369)
  t424 = extract<31:24>(v3369)
  t425 = extract<23:16>(v3369)
  t426 = extract<15:8>(v3369)
  t427 = extract<63:56>(v3382)
  t428 = extract<55:48>(v3382)
  t429 = extract<47:40>(v3382)
  t430 = extract<39:32>(v3382)
  t431 = extract<31:24>(v3382)
  t432 = extract<23:16>(v3382)
  t433 = extract<15:8>(v3382)
  t434 = extract<63:56>(v3395)
  t435 = extract<55:48>(v3395)
  t436 = extract<47:40>(v3395)
  t437 = extract<39:32>(v3395)
  t438 = extract<31:24>(v3395)
  t439 = extract<23:16>(v3395)
  t440 = extract<15:8>(v3395)
  t441 = extract<63:56>(v3408)
  t442 = extract<55:48>(v3408)
  t443 = extract<47:40>(v3408)
  t444 = extract<39:32>(v3408)
  t445 = extract<31:24>(v3408)
  t446 = extract<23:16>(v3408)
  t447 = extract<15:8>(v3408)
  t448 = extract<63:56>(v3529)
  t449 = extract<55:48>(v3529)
  t450 = extract<47:40>(v3529)
  t451 = extract<39:32>(v3529)
  t452 = extract<31:24>(v3529)
  t453 = extract<23:16>(v3529)
  t454 = extract<15:8>(v3529)
  t455 = extract<31:0>(v3737)
  t456 = (v3739 & 0x1fffffff)
  t457 = extract<31:0>((0x8 + v3737))
  t458 = (v3750 & 0x1fffffff)
  t459 = extract<31:0>(v3767)
  t460 = (v3774 & 0x1fffffff)
  t461 = (v3755 - v3742)
  t462 = (extract<31:0>(v3767) + zext<?>(v3787))
  t463 = (v3793 & 0x1fffffff)
  t464 = (v3818 - v3777)
  t465 = (extract<7:0>(v3828) + zext<?>(v3837))
  t466 = zext<?>(v3851)
  t467 = extract<31:0>(v3765)
  t468 = (v3895 & 0x7fffff)
  t469 = (v3750 & 0x7fffff)
  t470 = extract<31:0>(v3916)
  t471 = (v3923 & 0x7fffff)
  t472 = (v3906 - v3898)
  t473 = (extract<31:0>(v3916) + zext<?>(v3936))
  t474 = (0x7fffff & v3942)
  t475 = (v3951 - v3926)
  t476 = (extract<31:0>(v3975) + zext<?>(v3984))
  t477 = (extract<31:0>(v4760) & 0x1)
  t478 = extract<63:56>(v4763)
  t479 = extract<55:48>(v4763)
  t480 = extract<47:40>(v4763)
  t481 = extract<39:32>(v4763)
  t482 = extract<31:24>(v4762)
  t483 = extract<23:16>(v4762)
  t484 = extract<15:8>(v4762)
  t485 = extract<63:56>(v4834)
  t486 = extract<55:48>(v4834)
  t487 = extract<47:40>(v4834)
  t488 = extract<39:32>(v4834)
  t489 = extract<31:24>(v4834)
  t490 = extract<23:16>(v4834)
  t491 = extract<15:8>(v4834)
  t492 = (extract<31:0>(v5207) & 0x1)
  t493 = extract<63:56>(v5250)
  t494 = extract<55:48>(v5250)
  t495 = extract<47:40>(v5250)
  t496 = extract<39:32>(v5250)
  t497 = extract<31:24>(v5249)
  t498 = extract<23:16>(v5249)
  t499 = extract<15:8>(v5249)
  t500 = extract<63:56>(v5281)
  t501 = extract<55:48>(v5281)
  t502 = extract<47:40>(v5281)
  t503 = extract<39:32>(v5281)
  t504 = extract<31:24>(v5281)
  t505 = extract<23:16>(v5281)
  t506 = extract<15:8>(v5281)
  t507 = extract<63:56>(v5802)
  t508 = extract<55:48>(v5802)
  t509 = extract<47:40>(v5802)
  t510 = extract<39:32>(v5802)
  t511 = extract<31:24>(v5802)
  t512 = extract<23:16>(v5802)
  t513 = extract<15:8>(v5802)
  t514 = extract<63:56>(v5865)
  t515 = extract<55:48>(v5865)
  t516 = extract<47:40>(v5865)
  t517 = extract<39:32>(v5865)
  t518 = extract<31:24>(v5865)
  t519 = extract<23:16>(v5865)
  t520 = extract<15:8>(v5865)
  t521 = extract<63:56>(v6469)
  t522 = extract<55:48>(v6469)
  t523 = extract<47:40>(v6469)
  t524 = extract<39:32>(v6469)
  t525 = extract<31:24>(v6469)
  t526 = extract<23:16>(v6469)
  t527 = extract<15:8>(v6469)
  t528 = extract<63:56>(v6494)
  t529 = extract<55:48>(v6494)
  t530 = extract<47:40>(v6494)
  t531 = extract<39:32>(v6494)
  t532 = extract<31:24>(v6494)
  t533 = extract<23:16>(v6494)
  t534 = extract<15:8>(v6494)
  t535 = extract<31:0>(v6515)
  t536 = (v6517 & 0x5be715)
  t537 = (v6520 + v6520)
  t538 = extract<31:0>((v6515 + v6513))
  t539 = (v6537 & 0x1fffffff)
  t540 = -(v6528)
  t541 = extract<31:0>((v6515 + v6551))
  t542 = (v6559 + 0x5be715)
  t543 = (v6562 & 0x1fffffff)
  t544 = (extract<31:0>(v6592) & 0x1efce1f4)
  t545 = (v6542 - 0x5be715)
  t546 = (v6571 - v6542)
  t547 = (extract<31:0>(v6583) + extract<31:0>(v6622))
  t548 = extract<31:0>((v6642 + v6650))
  t549 = (v6652 & 0x1fffffff)
  t550 = (v6652 - v6599)
  t551 = (v6665 - extract<31:0>(v6639))
  t552 = (0x1fffffff & v6674)
  t553 = (v6657 - 0x1f7e70fa)
  t554 = (v6641 & 0x1fffffff)
  t555 = (v6683 - v6657)
  t556 = extract<63:56>(v6771)
  t557 = extract<55:48>(v6771)
  t558 = extract<47:40>(v6771)
  t559 = extract<39:32>(v6771)
  t560 = extract<31:24>(v6771)
  t561 = extract<23:16>(v6771)
  t562 = extract<15:8>(v6771)
  t563 = extract<63:56>(v6002)
  t564 = extract<55:48>(v6002)
  t565 = extract<47:40>(v6002)
  t566 = extract<39:32>(v6002)
  t567 = extract<31:24>(v6002)
  t568 = extract<23:16>(v6002)
  t569 = extract<15:8>(v6002)
  t570 = extract<63:56>(v6218)
  t571 = extract<55:48>(v6218)
  t572 = extract<47:40>(v6218)
  t573 = extract<39:32>(v6218)
  t574 = extract<31:24>(v6218)
  t575 = extract<23:16>(v6218)
  t576 = extract<15:8>(v6218)
  t577 = extract<63:56>(v6457)
  t578 = extract<55:48>(v6457)
  t579 = extract<47:40>(v6457)
  t580 = extract<39:32>(v6457)
  t581 = extract<31:24>(v6457)
  t582 = extract<23:16>(v6457)
  t583 = extract<15:8>(v6457)
  t584 = (v6599 | extract<31:0>(v6639))
  t585 = -(v6821)
  t586 = (v6829 & 0x1fffffff)
  t587 = (((((((v6616 == 1) ? 0x1 : 0x0) & ((v6743 == 1) ? 0x1 : 0x0)) | ((v6730 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6707)) - ((((((~(v6633) & ~(v6637)) == 1) ? 0x1 : 0x0) & ((v6843 == 1) ? 0x1 : 0x0)) | (((~(v6763) & ~(v6767)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6714) & 0x11))) + 0x28)
  t588 = zext<?>(v6902)
  t589 = extract<63:56>(v7042)
  t590 = extract<55:48>(v7042)
  t591 = extract<47:40>(v7042)
  t592 = extract<39:32>(v7042)
  t593 = extract<31:24>(v7042)
  t594 = extract<23:16>(v7042)
  t595 = extract<15:8>(v7042)
  t596 = extract<63:56>(v7411)
  t597 = extract<55:48>(v7411)
  t598 = extract<47:40>(v7411)
  t599 = extract<39:32>(v7411)
  t600 = extract<31:24>(v7411)
  t601 = extract<23:16>(v7411)
  t602 = extract<15:8>(v7411)
  t603 = extract<63:56>(v7482)
  t604 = extract<55:48>(v7482)
  t605 = extract<47:40>(v7482)
  t606 = extract<39:32>(v7482)
  t607 = extract<31:24>(v7482)
  t608 = extract<23:16>(v7482)
  t609 = extract<15:8>(v7482)
  t610 = extract<63:56>(v7611)
  t611 = extract<55:48>(v7611)
  t612 = extract<47:40>(v7611)
  t613 = extract<39:32>(v7611)
  t614 = extract<31:24>(v7611)
  t615 = extract<23:16>(v7611)
  t616 = extract<15:8>(v7611)
  t617 = extract<63:56>(v7797)
  t618 = extract<55:48>(v7797)
  t619 = extract<47:40>(v7797)
  t620 = extract<39:32>(v7797)
  t621 = extract<31:24>(v7797)
  t622 = extract<23:16>(v7797)
  t623 = extract<15:8>(v7797)
  t624 = extract<63:56>(v7801)
  t625 = extract<55:48>(v7801)
  t626 = extract<47:40>(v7801)
  t627 = extract<39:32>(v7801)
  t628 = extract<31:24>(v7801)
  t629 = extract<23:16>(v7801)
  t630 = extract<15:8>(v7801)
  t631 = extract<63:56>(v7821)
  t632 = extract<55:48>(v7821)
  t633 = extract<47:40>(v7821)
  t634 = extract<39:32>(v7821)
  t635 = extract<31:24>(v7821)
  t636 = extract<23:16>(v7821)
  t637 = extract<15:8>(v7821)
  t638 = extract<63:56>(v7811)
  t639 = extract<55:48>(v7811)
  t640 = extract<47:40>(v7811)
  t641 = extract<39:32>(v7811)
  t642 = extract<31:24>(v7811)
  t643 = extract<23:16>(v7811)
  t644 = extract<15:8>(v7811)
  t645 = extract<63:56>(v7817)
  t646 = extract<55:48>(v7817)
  t647 = extract<47:40>(v7817)
  t648 = extract<39:32>(v7817)
  t649 = extract<31:24>(v7817)
  t650 = extract<23:16>(v7817)
  t651 = extract<15:8>(v7817)
  t652 = extract<63:56>(v7775)
  t653 = extract<55:48>(v7775)
  t654 = extract<47:40>(v7775)
  t655 = extract<39:32>(v7775)
  t656 = extract<31:24>(v7775)
  t657 = extract<23:16>(v7775)
  t658 = extract<15:8>(v7775)
  t659 = extract<63:56>(v7831)
  t660 = extract<55:48>(v7831)
  t661 = extract<47:40>(v7831)
  t662 = extract<39:32>(v7831)
  t663 = extract<31:24>(v7831)
  t664 = extract<23:16>(v7831)
  t665 = extract<15:8>(v7831)
  t666 = extract<63:56>(v7809)
  t667 = extract<55:48>(v7809)
  t668 = extract<47:40>(v7809)
  t669 = extract<39:32>(v7809)
  t670 = extract<31:24>(v7809)
  t671 = extract<23:16>(v7809)
  t672 = extract<15:8>(v7809)
  t673 = extract<63:56>(v7959)
  t674 = extract<55:48>(v7959)
  t675 = extract<47:40>(v7959)
  t676 = extract<39:32>(v7959)
  t677 = extract<31:24>(v7959)
  t678 = extract<23:16>(v7959)
  t679 = extract<15:8>(v7959)
  t680 = extract<31:0>(v8110)
  t681 = -(v8081)
  t682 = extract<63:56>(v8081)
  t683 = extract<55:48>(v8081)
  t684 = extract<47:40>(v8081)
  t685 = extract<39:32>(v8081)
  t686 = extract<31:24>(v8081)
  t687 = extract<23:16>(v8081)
  t688 = extract<15:8>(v8081)
  t689 = -(v8146)
  t690 = extract<63:56>(v7803)
  t691 = extract<55:48>(v7803)
  t692 = extract<47:40>(v7803)
  t693 = extract<39:32>(v7803)
  t694 = extract<31:24>(v7803)
  t695 = extract<23:16>(v7803)
  t696 = extract<15:8>(v7803)
  t697 = extract<7:0>(v8227)
  t698 = (0x2 * extract<7:0>(v8227))
  t699 = (0x3 * extract<7:0>(v8227))
  t700 = (0x4 * extract<7:0>(v8227))
  t701 = (0x5 * extract<7:0>(v8227))
  t702 = (0x6 * extract<7:0>(v8227))
  t703 = (0x7 * extract<7:0>(v8227))
  t704 = (0x8 * extract<7:0>(v8227))
  t705 = (0x9 * extract<7:0>(v8227))
  t706 = (0xa * extract<7:0>(v8227))
  t707 = (0xb * extract<7:0>(v8227))
  t708 = (0xc * extract<7:0>(v8227))
  t709 = (0xd * extract<7:0>(v8227))
  t710 = (0xe * extract<7:0>(v8227))
  t711 = (0xf * extract<7:0>(v8227))
  t712 = (0x10 * extract<7:0>(v8227))
  t713 = (0x11 * extract<7:0>(v8227))
  t714 = (0x12 * extract<7:0>(v8227))
  t715 = (0x13 * extract<7:0>(v8227))
  t716 = (0x14 * extract<7:0>(v8227))
  t717 = (0x15 * extract<7:0>(v8227))
  t718 = (0x16 * extract<7:0>(v8227))
  t719 = (0x17 * extract<7:0>(v8227))
  t720 = (0x18 * extract<7:0>(v8227))
  t721 = (0x19 * extract<7:0>(v8227))
  t722 = (0x1a * extract<7:0>(v8227))
  t723 = (0x1b * extract<7:0>(v8227))
  t724 = (0x1c * extract<7:0>(v8227))
  t725 = (0x1d * extract<7:0>(v8227))
  t726 = (0x1e * extract<7:0>(v8227))
  t727 = (0x1f * extract<7:0>(v8227))
  t728 = (0x20 * extract<7:0>(v8227))
  t729 = (0x21 * extract<7:0>(v8227))
  t730 = (0x22 * extract<7:0>(v8227))
  t731 = (0x23 * extract<7:0>(v8227))
  t732 = (0x24 * extract<7:0>(v8227))
  t733 = (0x25 * extract<7:0>(v8227))
  t734 = (0x26 * extract<7:0>(v8227))
  t735 = (0x27 * extract<7:0>(v8227))
  t736 = (0x28 * extract<7:0>(v8227))
  t737 = (0x29 * extract<7:0>(v8227))
  t738 = (0x2a * extract<7:0>(v8227))
  t739 = (0x2b * extract<7:0>(v8227))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811fc9d4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181425b86: mov rbp, rsp
    rbp = v2770;

    // 0x181425b90: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181425b98: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x181425bb1: mov rsi, r12
    rsi = v2673;

    // 0x181425bb8: sub r11, rax
    r11 = t1;

    // 0x181425bbb: mov rcx, r11
    rcx = v2820;

    // 0x181425bbe: sub rcx, rdx
    rcx = t2;

    // 0x181425bcb: add r8, rcx
    r8 = t3;

    // 0x181425be2: mov r10, r9
    r10 = v2865;

    // 0x181425c01: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181425c23: imul r8, r13
    r8 = v2840;

    // 0x181425c31: mov rdi, r9
    rdi = v2910;

    // 0x181425c34: mov rbx, r9
    rbx = v2910;

    // 0x181425c37: xor rbx, r10
    rbx = v2941;

    // 0x181425c3e: mov rcx, rbx
    rcx = v2954;

    // 0x181425c45: mov r9, rbx
    r9 = v2954;

    // 0x181425c4f: add rdx, rax
    rdx = t4;

    // 0x181425c52: add rdx, r8
    rdx = t5;

    // 0x181425c66: mov rbx, rdi
    rbx = v2943;

    // 0x181425c69: xor rbx, r10
    rbx = v3010;

    // 0x181425c70: mov rcx, rbx
    rcx = v3021;

    // 0x181425c77: mov r8, rbx
    r8 = v3021;

    // 0x181425c95: mov rbx, rdi
    rbx = v2943;

    // 0x181425c9c: xor rbx, r10
    rbx = v3068;

    // 0x181425ca3: mov rcx, rbx
    rcx = v3090;

    // 0x181425caa: mov r14, rbx
    r14 = v3090;

    // 0x181425cb1: shr r14, cl
    r14 = v3105;

    // 0x181425cd8: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2398;

    // 0x181425ce0: mov r10, r12
    r10 = v3155;

    // 0x181425cfc: mov r14, rdi
    r14 = v2943;

    // 0x181425cff: xor r14, r8
    r14 = v3194;

    // 0x181425d06: mov rcx, r14
    rcx = v3205;

    // 0x181425d0d: mov r15, r14
    r15 = v3205;

    // 0x181425d38: mov rdi, rcx
    rdi = v3266;

    // 0x181425d5b: add rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x181425d66: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x181425d70: mov rcx, qword ptr [rsi + 8]
    rcx = v2059;

    // 0x181425d78: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x181425d83: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x181425d8b: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x181425d96: mov rcx, qword ptr [rsi + 0xc8]
    rcx = v2051;

    // 0x181425da1: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x181425daf: mov r14, qword ptr [rsi + 0x80]
    r14 = v2049;

    // 0x181425dce: imul r11, r13
    r11 = v2820;

    // 0x181425de0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2794;

    // 0x181425de7: mov rdx, r10
    rdx = v3170;

    // 0x181425ded: mov r15, rax
    r15 = v3450;

    // 0x181425e1f: add r14, rdx
    r14 = t6;

    // 0x181425e3b: imul rdx, r13
    rdx = v3569;

    // 0x181425e85: mov r15, rcx
    r15 = v3696;

    // 0x181425ea5: mov rax, qword ptr [rbp - 0x30]
    rax = v3343;

    // 0x181425ea9: mov ebx, eax
    rbx = t7;

    // 0x181425eab: and ebx, ecx
    rbx = t8;

    // 0x181425ead: lea r10d, [rax + 8]
    r10 = t9;

    // 0x181425eb1: mov r11d, r10d
    r11 = t9;

    // 0x181425eb4: and r11d, ecx
    r11 = t10;

    // 0x181425eb7: mov r13, rax
    r13 = v3737;

    // 0x181425eba: mov r12, rax
    r12 = v3737;

    // 0x181425ebd: shr r13, 0x1d
    r13 = t11;

    // 0x181425ec1: mov eax, r13d
    rax = t12;

    // 0x181425ec4: and eax, ecx
    rax = t13;

    // 0x181425ec9: adc r13d, 0
    r13 = t14;

    // 0x181425ecd: mov ebx, r13d
    rbx = t14;

    // 0x181425ed0: shl r13, 0x1d
    r13 = t15;

    // 0x181425ed4: or r11, r13
    r11 = t16;

    // 0x181425ed7: and ebx, ecx
    rbx = t17;

    // 0x181425ed9: mov r13, r12
    r13 = v3765;

    // 0x181425edc: shr r13, 0x3a
    r13 = t18;

    // 0x181425ee2: adc r13b, 0
    r13 = t19;

    // 0x181425ee6: movzx eax, r13b
    rax = t20;

    // 0x181425eea: shl rax, 0x3a
    rax = t21;

    // 0x181425ef8: and r11, rcx
    r11 = t22;

    // 0x181425eff: sub r11, rcx
    r11 = t23;

    // 0x181425f02: add r11, rax
    r11 = t24;

    // 0x181425f05: imul r11, r8
    r11 = v3881;

    // 0x181425f0e: mov ebx, r12d
    rbx = t25;

    // 0x181425f11: and ebx, eax
    rbx = t26;

    // 0x181425f13: and r10d, eax
    r10 = t27;

    // 0x181425f16: mov r13, r12
    r13 = v3765;

    // 0x181425f19: shr r13, 0x17
    r13 = t28;

    // 0x181425f1d: mov ecx, r13d
    rcx = t29;

    // 0x181425f20: and ecx, eax
    rcx = t30;

    // 0x181425f25: adc r13d, 0
    r13 = t31;

    // 0x181425f29: and eax, r13d
    rax = t32;

    // 0x181425f2c: shl r13, 0x17
    r13 = t33;

    // 0x181425f30: or r10, r13
    r10 = t34;

    // 0x181425f33: mov rbx, r12
    rbx = v3765;

    // 0x181425f36: shr rbx, 0x2e
    rbx = t35;

    // 0x181425f3c: adc ebx, 0
    rbx = t36;

    // 0x181425f4d: and rax, r10
    rax = t37;

    // 0x181425f50: shl rbx, 0x2e
    rbx = t38;

    // 0x181425f54: or rax, rbx
    rax = t39;

    // 0x181425f5b: mov rcx, r15
    rcx = v4029;

    // 0x181425f5e: sub rcx, rax
    rcx = t40;

    // 0x181425f61: imul rcx, qword ptr [rbp - 0x48]
    rcx = v4033;

    // 0x181425f73: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3155;

    // 0x181425f77: mov r10, rbx
    r10 = v4054;

    // 0x181425f7a: sub r10, rax
    r10 = t41;

    // 0x181425f7d: add r10, rdx
    r10 = t42;

    // 0x181425f80: add rax, rcx
    rax = t43;

    // 0x181425f83: sub r10, rcx
    r10 = t44;

    // 0x181425f90: add rcx, r10
    rcx = t45;

    // 0x181425f9e: imul rcx, r8
    rcx = v4092;

    // 0x181425faa: mov rdx, rbx
    rdx = v4054;

    // 0x181425fcd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2897;

    // 0x181425fd1: imul rcx, rbx
    rcx = v4159;

    // 0x181426008: mov r13, qword ptr [rbp - 0x28]
    r13 = v2865;

    // 0x18142600c: imul rcx, r13
    rcx = v4208;

    // 0x181426048: imul rsi, r13
    rsi = v4295;

    // 0x18142604c: add rdi, r10
    rdi = v3482;

    // 0x181426059: imul rdi, r8
    rdi = v4315;

    // 0x181426060: imul rdx, r8
    rdx = v4257;

    // 0x18142606e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2943;

    // 0x181426072: xor rdi, rax
    rdi = v4358;

    // 0x181426079: mov rcx, rdi
    rcx = v4369;

    // 0x181426080: mov r10, rdi
    r10 = v4369;

    // 0x181426098: mov r11, r10
    r11 = v4420;

    // 0x1814260ac: mov rdi, r12
    rdi = v3765;

    // 0x1814260af: xor rdi, rdx
    rdi = t46;

    // 0x1814260b2: imul rdi, rdx
    rdi = t47;

    // 0x1814260b6: mov rcx, rdi
    rcx = v4451;

    // 0x1814260b9: shr rcx, 0x3c
    rcx = t48;

    // 0x1814260bd: mov rsi, rdi
    rsi = v4451;

    // 0x1814260c0: shr rsi, 0x20
    rsi = t49;

    // 0x1814260c4: shr rsi, cl
    rsi = t50;

    // 0x1814260d1: mov r10, r12
    r10 = v3765;

    // 0x1814260d4: xor r10, r9
    r10 = t51;

    // 0x1814260d7: imul r10, r9
    r10 = t52;

    // 0x1814260db: mov rcx, r10
    rcx = v4491;

    // 0x1814260de: shr rcx, 0x3c
    rcx = t53;

    // 0x1814260e2: mov rax, r10
    rax = v4491;

    // 0x1814260e5: shr rax, 0x20
    rax = t54;

    // 0x1814260e9: shr rax, cl
    rax = t55;

    // 0x1814260ec: xor rsi, rdi
    rsi = t56;

    // 0x1814260ef: imul rsi, rdx
    rsi = t57;

    // 0x1814260f3: xor rax, r10
    rax = t58;

    // 0x1814260f6: imul rax, r9
    rax = t59;

    // 0x1814260fa: xor rsi, rax
    rsi = t60;

    // 0x181426107: xor rdx, rsi
    rdx = t61;

    // 0x181426114: mov rdi, r12
    rdi = v3765;

    // 0x181426117: xor rdi, rsi
    rdi = t62;

    // 0x18142611a: imul rdi, rsi
    rdi = t63;

    // 0x18142611e: mov rcx, rdi
    rcx = v4569;

    // 0x181426121: shr rcx, 0x3c
    rcx = t64;

    // 0x181426125: mov r9, rdi
    r9 = v4569;

    // 0x181426128: shr r9, 0x20
    r9 = t65;

    // 0x18142612c: shr r9, cl
    r9 = t66;

    // 0x18142612f: xor r9, rdi
    r9 = t67;

    // 0x181426132: imul r9, rsi
    r9 = t68;

    // 0x181426136: xor r9, rax
    r9 = t69;

    // 0x181426143: xor rsi, r9
    rsi = t70;

    // 0x181426150: mov r9, r12
    r9 = v3765;

    // 0x181426153: xor r9, rdi
    r9 = t71;

    // 0x181426156: imul r9, rdi
    r9 = t72;

    // 0x18142615a: mov rcx, r9
    rcx = v4636;

    // 0x18142615d: shr rcx, 0x3c
    rcx = t73;

    // 0x181426161: mov r10, r9
    r10 = v4636;

    // 0x181426164: shr r10, 0x20
    r10 = t74;

    // 0x181426168: shr r10, cl
    r10 = t75;

    // 0x18142616b: or rsi, rdx
    rsi = t76;

    // 0x18142616e: xor r10, r9
    r10 = t77;

    // 0x181426171: imul r10, rdi
    r10 = t78;

    // 0x181426175: xor r10, rax
    r10 = t79;

    // 0x181426182: xor rcx, r10
    rcx = t80;

    // 0x181426197: mov r8, rbx
    r8 = v4167;

    // 0x18142619a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x1814261ab: sub rdx, rdi
    rdx = v4724;

    // 0x1814261b6: imul rdx, r9
    rdx = v4726;

    // 0x1814261ba: or rcx, rsi
    rcx = t81;

    // 0x1814261c2: sete cl
    rcx = t82;

    // 0x1814261c5: and ecx, r8d
    rcx = t83;

    // 0x1814261c8: mov r10, rcx
    r10 = v4763;

    // 0x1814261d9: mov r9, r12
    r9 = v3765;

    // 0x1814261dc: xor r9, rsi
    r9 = t84;

    // 0x1814261df: imul r9, rsi
    r9 = t85;

    // 0x1814261e3: mov rcx, r9
    rcx = v4794;

    // 0x1814261e6: shr rcx, 0x3c
    rcx = t86;

    // 0x1814261ea: mov r11, r9
    r11 = v4794;

    // 0x1814261ed: shr r11, 0x20
    r11 = t87;

    // 0x1814261f1: shr r11, cl
    r11 = t88;

    // 0x1814261f4: xor r11, r9
    r11 = t89;

    // 0x1814261f7: imul r11, rsi
    r11 = t90;

    // 0x1814261fb: xor r11, rax
    r11 = t91;

    // 0x181426205: add rdx, rdi
    rdx = v4747;

    // 0x181426208: mov rax, r11
    rax = v4834;

    // 0x18142620b: sub rax, rdx
    rax = t92;

    // 0x181426218: add r12, rax
    r12 = t93;

    // 0x18142621b: imul r12, r10
    r12 = t94;

    // 0x181426229: mov r15, qword ptr [rbp - 0x80]
    r15 = v3369;

    // 0x18142622d: mov r9, r15
    r9 = v4886;

    // 0x181426230: xor r9, rsi
    r9 = t95;

    // 0x181426233: imul r9, rsi
    r9 = t96;

    // 0x181426237: mov rcx, r9
    rcx = v4897;

    // 0x18142623a: shr rcx, 0x3c
    rcx = t97;

    // 0x18142623e: mov rax, r9
    rax = v4897;

    // 0x181426241: shr rax, 0x20
    rax = t98;

    // 0x181426245: shr rax, cl
    rax = t99;

    // 0x181426248: add r12, rdx
    r12 = t100;

    // 0x18142624b: xor rax, r9
    rax = t101;

    // 0x18142624e: imul rax, rsi
    rax = t102;

    // 0x18142625c: mov rsi, r15
    rsi = v4886;

    // 0x18142625f: xor rsi, rdx
    rsi = t103;

    // 0x181426262: imul rsi, rdx
    rsi = t104;

    // 0x181426266: mov rcx, rsi
    rcx = v4956;

    // 0x181426269: shr rcx, 0x3c
    rcx = t105;

    // 0x18142626d: mov r9, rsi
    r9 = v4956;

    // 0x181426270: shr r9, 0x20
    r9 = t106;

    // 0x181426274: shr r9, cl
    r9 = t107;

    // 0x181426277: xor r9, rsi
    r9 = t108;

    // 0x18142627a: imul r9, rdx
    r9 = t109;

    // 0x18142627e: xor r9, rax
    r9 = t110;

    // 0x18142628b: xor rdx, r9
    rdx = t111;

    // 0x181426298: mov r10, r15
    r10 = v4886;

    // 0x18142629b: xor r10, r9
    r10 = t112;

    // 0x18142629e: imul r10, r9
    r10 = t113;

    // 0x1814262a2: mov rcx, r10
    rcx = v5023;

    // 0x1814262a5: shr rcx, 0x3c
    rcx = t114;

    // 0x1814262a9: mov rsi, r10
    rsi = v5023;

    // 0x1814262ac: shr rsi, 0x20
    rsi = t115;

    // 0x1814262b0: shr rsi, cl
    rsi = t116;

    // 0x1814262b3: xor rsi, r10
    rsi = t117;

    // 0x1814262b6: imul rsi, r9
    rsi = t118;

    // 0x1814262ba: xor rsi, rax
    rsi = t119;

    // 0x1814262c7: mov r10, r15
    r10 = v4886;

    // 0x1814262ca: mov rdi, r15
    rdi = v4886;

    // 0x1814262cd: xor r10, r9
    r10 = t120;

    // 0x1814262d0: imul r10, r9
    r10 = t121;

    // 0x1814262d4: mov rcx, r10
    rcx = v5083;

    // 0x1814262d7: shr rcx, 0x3c
    rcx = t122;

    // 0x1814262db: mov r11, r10
    r11 = v5083;

    // 0x1814262de: shr r11, 0x20
    r11 = t123;

    // 0x1814262e2: shr r11, cl
    r11 = t124;

    // 0x1814262ef: xor rcx, rsi
    rcx = t125;

    // 0x1814262f2: or rcx, rdx
    rcx = t126;

    // 0x1814262f5: xor r11, r10
    r11 = t127;

    // 0x1814262f8: imul r11, r9
    r11 = t128;

    // 0x1814262fc: xor r11, rax
    r11 = t129;

    // 0x181426309: xor rdx, r11
    rdx = t130;

    // 0x18142631c: sub r15, r12
    r15 = t131;

    // 0x181426329: imul r15, rsi
    r15 = v5166;

    // 0x181426330: or rdx, rcx
    rdx = t132;

    // 0x181426333: sete r9b
    r9 = t133;

    // 0x181426337: mov r10, r9
    r10 = v5205;

    // 0x181426344: mov r9, rdi
    r9 = v5074;

    // 0x181426347: xor r9, rdx
    r9 = t134;

    // 0x18142634a: imul r9, rdx
    r9 = t135;

    // 0x18142634e: mov rcx, r9
    rcx = v5220;

    // 0x181426351: shr rcx, 0x3c
    rcx = t136;

    // 0x181426355: mov r11, r9
    r11 = v5220;

    // 0x181426358: shr r11, 0x20
    r11 = t137;

    // 0x18142635c: shr r11, cl
    r11 = t138;

    // 0x18142635f: and r10d, r13d
    r10 = t139;

    // 0x181426362: mov rsi, r10
    rsi = v5250;

    // 0x181426369: xor r11, r9
    r11 = t140;

    // 0x18142636c: imul r11, rdx
    r11 = t141;

    // 0x181426370: xor r11, rax
    r11 = t142;

    // 0x18142637a: mov rdx, r11
    rdx = v5281;

    // 0x18142637d: sub rdx, r12
    rdx = t143;

    // 0x181426380: sub rdx, r15
    rdx = t144;

    // 0x18142638d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2943;

    // 0x181426391: mov r10, rdi
    r10 = v5319;

    // 0x181426394: xor r10, r9
    r10 = v5317;

    // 0x18142639b: mov rcx, r10
    rcx = v5330;

    // 0x1814263a2: mov rax, r10
    rax = v5330;

    // 0x1814263b6: add r13, rdx
    r13 = t145;

    // 0x1814263ca: mov r9, rdi
    r9 = v5319;

    // 0x1814263cd: xor r9, rdx
    r9 = v5380;

    // 0x1814263d4: mov rcx, r9
    rcx = v5391;

    // 0x1814263db: mov r10, r9
    r10 = v5391;

    // 0x181426406: mov r10, rdi
    r10 = v5319;

    // 0x181426409: xor r10, rdx
    r10 = v5447;

    // 0x181426410: mov rcx, r10
    rcx = v5458;

    // 0x181426417: mov r11, r10
    r11 = v5458;

    // 0x181426438: imul r13, rsi
    r13 = t146;

    // 0x18142643f: mov r8, qword ptr [rbp - 0x38]
    r8 = v3733;

    // 0x181426446: lea rsi, [r15 + r13]
    rsi = t147;

    // 0x18142644a: add rsi, r12
    rsi = t148;

    // 0x181426457: sub rdx, rsi
    rdx = t149;

    // 0x18142645e: imul rdx, r10
    rdx = v5541;

    // 0x181426462: mov rbx, r10
    rbx = v5549;

    // 0x181426476: mov r11, rdi
    r11 = v5319;

    // 0x181426479: xor r11, r10
    r11 = v5566;

    // 0x181426480: mov rcx, r11
    rcx = v5577;

    // 0x181426487: mov r14, r11
    r14 = v5577;

    // 0x1814264bc: xor rdi, r10
    rdi = v5650;

    // 0x1814264c3: mov rcx, rdi
    rcx = v5659;

    // 0x1814264ca: mov r14, rdi
    r14 = v5659;

    // 0x1814264ec: mov rax, r14
    rax = v5708;

    // 0x1814264ef: sub rax, r12
    rax = t150;

    // 0x1814264f2: sub rax, r15
    rax = t151;

    // 0x1814264f5: sub rax, r13
    rax = t152;

    // 0x1814264f8: sub rax, rdx
    rax = t153;

    // 0x181426505: add rcx, rax
    rcx = t154;

    // 0x181426508: add rsi, qword ptr [rbp - 0xa8]
    rsi = t155;

    // 0x18142650f: add rsi, rdx
    rsi = t156;

    // 0x18142651c: add rsi, rax
    rsi = t157;

    // 0x181426523: mov rdi, r8
    rdi = v5690;

    // 0x181426526: add rsi, rcx
    rsi = v5788;

    // 0x181426537: mov r9, qword ptr [rbp - 0x10]
    r9 = v2794;

    // 0x18142653e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3356;

    // 0x181426545: sub rcx, rsi
    rcx = t158;

    // 0x181426552: add rax, rcx
    rax = t159;

    // 0x181426555: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4763;

    // 0x181426559: or rcx, qword ptr [rbp - 0x40]
    rcx = t160;

    // 0x18142655d: imul rax, rcx
    rax = t161;

    // 0x181426561: mov r14, rcx
    r14 = v5854;

    // 0x181426564: add rsi, rax
    rsi = t162;

    // 0x181426574: sub rcx, rsi
    rcx = t163;

    // 0x181426581: add r10, rcx
    r10 = t164;

    // 0x181426584: mov r13, qword ptr [rbp - 0x28]
    r13 = v5250;

    // 0x181426588: or r13, qword ptr [rbp - 0x88]
    r13 = t165;

    // 0x18142658f: imul r10, r13
    r10 = t166;

    // 0x1814265a0: sub rcx, rsi
    rcx = t167;

    // 0x1814265a3: sub rcx, r10
    rcx = t168;

    // 0x1814265b0: add rdx, rcx
    rdx = t169;

    // 0x1814265b3: add rsi, r10
    rsi = t170;

    // 0x1814265b6: add r10, rax
    r10 = t171;

    // 0x1814265b9: mov r8, rbx
    r8 = v5555;

    // 0x1814265bc: imul rdx, rbx
    rdx = v5942;

    // 0x1814265c0: add rsi, rdx
    rsi = t172;

    // 0x1814265c3: add r10, rdx
    r10 = t173;

    // 0x1814265c6: neg r10
    r10 = t174;

    // 0x1814265cd: mov r15, rdi
    r15 = v5800;

    // 0x1814265d0: add r10, rsi
    r10 = v5972;

    // 0x1814265e0: mov rbx, r9
    rbx = v5823;

    // 0x1814265f0: xor rax, qword ptr [rbp - 0x90]
    rax = t175;

    // 0x1814265f7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3369;

    // 0x1814265fb: sub rdx, rax
    rdx = t176;

    // 0x1814265fe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3266;

    // 0x181426602: mov rcx, rsi
    rcx = v6048;

    // 0x181426609: add rax, rcx
    rax = v6031;

    // 0x18142660c: mov r9, qword ptr [rbp - 0x48]
    r9 = v4117;

    // 0x181426610: sub r9, rax
    r9 = t177;

    // 0x181426613: imul r9, r14
    r9 = t178;

    // 0x181426617: add rcx, r9
    rcx = v6074;

    // 0x18142661a: sub rdx, rcx
    rdx = t179;

    // 0x18142661d: mov r11, qword ptr [rbp - 0x30]
    r11 = v3343;

    // 0x181426621: mov rcx, r11
    rcx = v6094;

    // 0x181426624: sub rcx, rax
    rcx = t180;

    // 0x181426627: sub rcx, r9
    rcx = t181;

    // 0x18142662a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4100;

    // 0x181426631: sub rdi, rax
    rdi = t177;

    // 0x181426634: sub rdi, r9
    rdi = t182;

    // 0x181426637: add r9, rax
    r9 = t183;

    // 0x18142663a: imul rcx, r13
    rcx = t184;

    // 0x18142663e: sub rdi, rcx
    rdi = t185;

    // 0x181426641: mov rax, rdx
    rax = v6086;

    // 0x181426644: sub rax, rcx
    rax = t186;

    // 0x181426647: add r9, rcx
    r9 = t187;

    // 0x18142664a: imul rdi, r8
    rdi = v6144;

    // 0x18142664e: mov r12, r8
    r12 = v5966;

    // 0x181426658: sub rax, rdi
    rax = t188;

    // 0x18142665b: add r9, rdi
    r9 = t189;

    // 0x181426669: add r9, rax
    r9 = v6195;

    // 0x18142666c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3510;

    // 0x181426673: add r11, rax
    r11 = t190;

    // 0x181426676: mov r8, r11
    r8 = v6228;

    // 0x181426693: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3529;

    // 0x18142669a: add rdi, rax
    rdi = t191;

    // 0x18142669d: mov rdx, rsi
    rdx = v6048;

    // 0x1814266a4: sub r8, rdx
    r8 = v6236;

    // 0x1814266a7: add r8, rax
    r8 = t192;

    // 0x1814266aa: mov rax, r8
    rax = v6281;

    // 0x1814266b4: imul rax, r14
    rax = t193;

    // 0x1814266b8: sub rcx, rdx
    rcx = v6247;

    // 0x1814266bb: sub rcx, rax
    rcx = t194;

    // 0x1814266c8: add rsi, rcx
    rsi = t195;

    // 0x1814266cb: imul rsi, r13
    rsi = t196;

    // 0x1814266e8: sub r8, rax
    r8 = t197;

    // 0x1814266eb: mov rcx, rdi
    rcx = v6259;

    // 0x1814266ee: sub rcx, rdx
    rcx = v6373;

    // 0x1814266f1: sub rcx, rax
    rcx = t198;

    // 0x1814266f4: add rdx, r11
    rdx = v6346;

    // 0x1814266f7: add rdx, rax
    rdx = t199;

    // 0x1814266fa: sub r8, rsi
    r8 = t200;

    // 0x1814266fd: sub rcx, rsi
    rcx = t201;

    // 0x181426700: add rdx, rsi
    rdx = t202;

    // 0x181426703: mov rax, r8
    rax = v6407;

    // 0x181426706: imul rax, r12
    rax = v6431;

    // 0x18142670a: sub rcx, rax
    rcx = t203;

    // 0x18142670d: add rdx, rax
    rdx = t204;

    // 0x181426714: add rdx, rcx
    rdx = v6445;

    // 0x181426717: mov rax, qword ptr [rbp - 0x60]
    rax = v3382;

    // 0x18142671b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3395;

    // 0x18142671f: sub rax, rcx
    rax = t205;

    // 0x181426726: mov r15, r14
    r15 = v5865;

    // 0x181426729: imul r15, rax
    r15 = t206;

    // 0x18142672d: add rcx, r15
    rcx = t207;

    // 0x181426739: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3408;

    // 0x181426740: mov eax, ebx
    rax = t208;

    // 0x181426742: and eax, ecx
    rax = t209;

    // 0x181426744: add eax, eax
    rax = t210;

    // 0x181426746: lea esi, [rbx + rcx]
    rsi = t211;

    // 0x18142674f: and esi, r8d
    rsi = t212;

    // 0x181426752: neg eax
    rax = t213;

    // 0x181426754: lea edi, [rbx + rax]
    rdi = t214;

    // 0x181426757: add edi, 0x5be715
    rdi = t215;

    // 0x18142675d: and edi, r8d
    rdi = t216;

    // 0x181426766: mov rax, rbx
    rax = v6515;

    // 0x181426769: shr rax, 0x1d
    rax = t217;

    // 0x18142676d: mov r13, rbx
    r13 = v6515;

    // 0x181426770: shr r13, 0x1c
    r13 = t218;

    // 0x181426774: and r13d, 0x1efce1f4
    r13 = t219;

    // 0x181426780: setb r12b
    r12 = t220;

    // 0x181426789: seta r8b
    r8 = t221;

    // 0x18142678d: add eax, r12d
    rax = t222;

    // 0x181426796: lea esi, [rax + r14]
    rsi = t223;

    // 0x18142679a: mov ecx, esi
    rcx = t223;

    // 0x18142679c: and ecx, r11d
    rcx = t224;

    // 0x18142679f: sub esi, r13d
    rsi = t225;

    // 0x1814267a2: sub esi, r8d
    rsi = t226;

    // 0x1814267a5: and r11d, esi
    r11 = t227;

    // 0x1814267a8: shl rsi, 0x1d
    rsi = t228;

    // 0x1814267ac: or rdi, rsi
    rdi = t229;

    // 0x1814267af: mov rsi, rbx
    rsi = v6515;

    // 0x1814267b2: shr rsi, 0x3a
    rsi = t230;

    // 0x1814267b6: shr rbx, 0x39
    rbx = t231;

    // 0x1814267ba: and bl, 0x11
    rbx = t232;

    // 0x1814267c0: setb r14b
    r14 = t233;

    // 0x1814267c9: sete al
    rax = t234;

    // 0x1814267cc: and r12b, al
    r12 = t235;

    // 0x1814267cf: or r12b, r14b
    r12 = t236;

    // 0x1814267d5: mov r14, qword ptr [rbp - 0x98]
    r14 = v2816;

    // 0x1814267dc: mov rax, qword ptr [rbp - 0x38]
    rax = v5802;

    // 0x1814267f2: mov rdx, r14
    rdx = v6769;

    // 0x1814267f5: seta al
    rax = t237;

    // 0x1814267f8: or r13d, r8d
    r13 = t238;

    // 0x1814267fb: neg r13d
    r13 = t239;

    // 0x181426805: sete cl
    rcx = t240;

    // 0x181426808: and r8b, cl
    r8 = t241;

    // 0x18142680b: or r8b, al
    r8 = t242;

    // 0x18142680e: add r8b, bl
    r8 = t243;

    // 0x181426811: add r12b, sil
    r12 = t244;

    // 0x181426814: sub r12b, r8b
    r12 = t245;

    // 0x181426821: and rdi, rax
    rdi = t246;

    // 0x181426824: add r12b, 0x28
    r12 = t247;

    // 0x181426828: movzx eax, r12b
    rax = t248;

    // 0x18142682c: shl rax, 0x3a
    rax = t249;

    // 0x181426830: or rdi, rax
    rdi = t250;

    // 0x18142683d: imul rax, rdi
    rax = t251;

    // 0x181426841: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6494;

    // 0x181426845: sub rdi, rcx
    rdi = t252;

    // 0x181426848: mov r8, qword ptr [rbp - 0x88]
    r8 = v5174;

    // 0x18142684f: imul rdi, r8
    rdi = v6928;

    // 0x181426853: sub rax, rcx
    rax = t253;

    // 0x181426856: add rcx, rdi
    rcx = t254;

    // 0x181426859: sub rax, rdi
    rax = t255;

    // 0x18142685c: add rdi, r15
    rdi = t256;

    // 0x18142685f: mov r14, qword ptr [rbp - 0x28]
    r14 = v5250;

    // 0x181426863: imul rax, r14
    rax = t257;

    // 0x181426867: add rcx, rax
    rcx = t258;

    // 0x18142686a: add rdi, rax
    rdi = t259;

    // 0x18142686d: mov rax, qword ptr [rbp - 0x60]
    rax = v6469;

    // 0x181426871: sub rax, rdi
    rax = t260;

    // 0x181426874: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5966;

    // 0x18142687b: imul rax, r12
    rax = v6998;

    // 0x18142687f: add rcx, rax
    rcx = t261;

    // 0x181426882: add rax, rdi
    rax = t262;

    // 0x181426885: neg rax
    rax = t263;

    // 0x181426888: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6000;

    // 0x181426893: add rax, rcx
    rax = v7012;

    // 0x1814268bf: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1814268ca: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2943;

    // 0x1814268ce: mov r10, qword ptr [rbp - 0x70]
    r10 = v3696;

    // 0x1814268d2: sub rbx, r10
    rbx = v7103;

    // 0x1814268db: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4763;

    // 0x1814268df: or rcx, rdi
    rcx = v7124;

    // 0x1814268e6: add r10, rcx
    r10 = v7133;

    // 0x1814268e9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3155;

    // 0x1814268ed: sub rsi, r10
    rsi = v7145;

    // 0x1814268f7: imul r9, r8
    r9 = v7166;

    // 0x1814268fb: mov r15, r8
    r15 = v6936;

    // 0x1814268fe: add rcx, r9
    rcx = v7174;

    // 0x181426901: mov rsi, r9
    rsi = v7174;

    // 0x18142690b: mov r9, rbx
    r9 = v7201;

    // 0x18142691c: mov r11, qword ptr [rbp - 0x50]
    r11 = v3266;

    // 0x18142692e: add rcx, rdx
    rcx = v7230;

    // 0x181426931: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7232;

    // 0x181426936: imul r9, r14
    r9 = t264;

    // 0x18142693a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4117;

    // 0x18142693e: sub rbx, r10
    rbx = v7248;

    // 0x181426944: sub rbx, r9
    rbx = t265;

    // 0x181426947: imul rbx, r12
    rbx = v7266;

    // 0x18142694b: mov r10, r12
    r10 = v7006;

    // 0x18142695e: imul rsi, rdi
    rsi = t266;

    // 0x181426962: sub rdx, rsi
    rdx = t267;

    // 0x18142696f: add rdi, rdx
    rdi = t268;

    // 0x181426972: imul rdi, r8
    rdi = v7312;

    // 0x181426976: sub rdx, rdi
    rdx = t269;

    // 0x181426983: add r8, rdx
    r8 = t270;

    // 0x181426986: imul r8, r14
    r8 = t271;

    // 0x18142698a: sub rdx, r8
    rdx = t272;

    // 0x181426997: add r12, rdx
    r12 = t273;

    // 0x18142699a: imul r12, r10
    r12 = v7356;

    // 0x1814269a1: or r10, r14
    r10 = t274;

    // 0x1814269a4: mov r15, r14
    r15 = v6974;

    // 0x1814269a7: or r10, qword ptr [rbp - 0xc0]
    r10 = t275;

    // 0x1814269ae: mov r14, r13
    r14 = v7036;

    // 0x1814269b1: or r11, r13
    r11 = v7036;

    // 0x1814269b4: or r11, r10
    r11 = v7384;

    // 0x1814269b7: imul r11, qword ptr [rbp - 0xa0]
    r11 = t276;

    // 0x1814269bf: add r11, qword ptr [rbp - 0x30]
    r11 = t277;

    // 0x1814269c3: mov r13, qword ptr [rbp - 0x98]
    r13 = v2816;

    // 0x1814269d1: mov rax, qword ptr [rbp - 0x70]
    rax = v7137;

    // 0x1814269d5: mov r10, qword ptr [rbp - 0x10]
    r10 = v7174;

    // 0x1814269d9: add rax, r10
    rax = v7434;

    // 0x1814269dc: add rax, r9
    rax = t278;

    // 0x1814269df: mov r10, qword ptr [rbp - 0x20]
    r10 = v7201;

    // 0x1814269e3: sub r10, r9
    r10 = t279;

    // 0x1814269e6: add rax, rbx
    rax = t280;

    // 0x1814269e9: sub r10, rbx
    r10 = t281;

    // 0x1814269f0: add r10, rax
    r10 = v7462;

    // 0x1814269fa: mov r9, qword ptr [rbp - 0x108]
    r9 = v4420;

    // 0x181426a01: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4834;

    // 0x181426a08: sub r10, r9
    r10 = t282;

    // 0x181426a15: add rax, r10
    rax = t283;

    // 0x181426a18: imul rax, qword ptr [rbp - 0x18]
    rax = t284;

    // 0x181426a1d: add rax, r9
    rax = t285;

    // 0x181426a20: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5281;

    // 0x181426a27: sub r10, rax
    r10 = t286;

    // 0x181426a34: add r9, r10
    r9 = t287;

    // 0x181426a37: imul r9, r15
    r9 = t288;

    // 0x181426a3b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3330;

    // 0x181426a42: lea r10, [r9 + rbx]
    r10 = t289;

    // 0x181426a46: add r10, rax
    r10 = t290;

    // 0x181426a53: sub r11, r10
    r11 = t291;

    // 0x181426a56: add rax, rbx
    rax = t292;

    // 0x181426a59: add rax, r9
    rax = t293;

    // 0x181426a66: add r9, rax
    r9 = t294;

    // 0x181426a6d: add r9, r11
    r9 = v7599;

    // 0x181426a92: sub rdx, r12
    rdx = t295;

    // 0x181426a9f: add rax, rdx
    rax = t296;

    // 0x181426aad: add rcx, rsi
    rcx = t297;

    // 0x181426ab0: add rcx, rdi
    rcx = t298;

    // 0x181426ab3: add rcx, r8
    rcx = t299;

    // 0x181426ab6: add rcx, r12
    rcx = t300;

    // 0x181426ab9: add rcx, rax
    rcx = v7713;

    // 0x181426ac6: add rax, rcx
    rax = t301;

    // 0x181426ac9: add rax, qword ptr [rbp - 0x38]
    rax = t302;

    // 0x181426acd: mov r12, r13
    r12 = v7419;

    // 0x181426ad7: pop rbp
    rbp = v2057;

    // 0x1803b1226: mov rsp, r12
    rsp = v7747;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6002;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6218;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6457;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7042;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7411;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7482;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v7781;

    // 0x18006d4e7: mov r12, rdx
    r12 = v7791;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v7789;

    // 0x18006d4f7: mov rdi, r9
    rdi = v7803;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t303;

    // 0x18006d4fe: mov r8, rdi
    r8 = v7967;

    // 0x18006d501: shr r8, 0x20
    r8 = t304;

    // 0x18006d505: mov rcx, rdi
    rcx = v7967;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t305;

    // 0x18006d50c: shr r8, cl
    r8 = t306;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v4346;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v8008;

    // 0x18006d52d: sub rcx, r15
    rcx = v8010;

    // 0x18006d539: xor rdi, r8
    rdi = t307;

    // 0x18006d53c: imul rdi, rdx
    rdi = t308;

    // 0x18006d540: xor rdi, r9
    rdi = t309;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v8006;

    // 0x18006d54f: sub rcx, r12
    rcx = v8060;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v7957;

    // 0x18006d55b: sub rax, r12
    rax = v8008;

    // 0x18006d568: imul rcx, rdi
    rcx = t310;

    // 0x18006d57b: xor r13, rcx
    r13 = t311;

    // 0x18006d57e: mov rbp, rax
    rbp = v8083;

    // 0x18006d581: mov ecx, r13d
    rcx = t312;

    // 0x18006d591: imul rcx, rdi
    rcx = t313;

    // 0x18006d59f: xor rdx, rcx
    rdx = t314;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v8137;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v8144;

    // 0x18006d5a8: add rbp, rax
    rbp = v8083;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t315;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t316;

    // 0x18006d5c8: imul rax, rdi
    rax = t317;

    // 0x18006d5db: xor rcx, r9
    rcx = t318;

    // 0x18006d5de: xor rcx, rax
    rcx = t319;

    // 0x18006d5eb: imul rax, rdi
    rax = t320;

    // 0x18006d5f6: sub r8, rax
    r8 = t321;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v8190;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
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
    *(uint8_t*)0x7fff001fee7f = t329;
    *(uint8_t*)0x7fff001fee7e = t330;
    *(uint8_t*)0x7fff001fee7d = t331;
    *(uint8_t*)0x7fff001fee7c = t332;
    *(uint8_t*)0x7fff001fee7b = t333;
    *(uint8_t*)0x7fff001fee7a = t334;
    *(uint8_t*)0x7fff001fee79 = t335;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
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
    *(uint8_t*)0x7fff001feee7 = t357;
    *(uint8_t*)0x7fff001feee6 = t358;
    *(uint8_t*)0x7fff001feee5 = t359;
    *(uint8_t*)0x7fff001feee4 = t360;
    *(uint8_t*)0x7fff001feee3 = t361;
    *(uint8_t*)0x7fff001feee2 = t362;
    *(uint8_t*)0x7fff001feee1 = t363;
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
    *(uint8_t*)0x7fff001feeff = t364;
    *(uint8_t*)0x7fff001feefe = t365;
    *(uint8_t*)0x7fff001feefd = t366;
    *(uint8_t*)0x7fff001feefc = t367;
    *(uint8_t*)0x7fff001feefb = t368;
    *(uint8_t*)0x7fff001feefa = t369;
    *(uint8_t*)0x7fff001feef9 = t370;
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
    *(uint8_t*)0x7fff001fef0f = t371;
    *(uint8_t*)0x7fff001fef0e = t372;
    *(uint8_t*)0x7fff001fef0d = t373;
    *(uint8_t*)0x7fff001fef0c = t374;
    *(uint8_t*)0x7fff001fef0b = t375;
    *(uint8_t*)0x7fff001fef0a = t376;
    *(uint8_t*)0x7fff001fef09 = t377;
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
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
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
    *(uint8_t*)0x7fff001fef7f = t392;
    *(uint8_t*)0x7fff001fef7e = t393;
    *(uint8_t*)0x7fff001fef7d = t394;
    *(uint8_t*)0x7fff001fef7c = t395;
    *(uint8_t*)0x7fff001fef7b = t396;
    *(uint8_t*)0x7fff001fef7a = t397;
    *(uint8_t*)0x7fff001fef79 = t398;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t399;
    *(uint8_t*)0x7fff001fefbe = t400;
    *(uint8_t*)0x7fff001fefbd = t401;
    *(uint8_t*)0x7fff001fefbc = t402;
    *(uint8_t*)0x7fff001fefbb = t403;
    *(uint8_t*)0x7fff001fefba = t404;
    *(uint8_t*)0x7fff001fefb9 = t405;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f64d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811fc9e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811fc9f6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181425b85: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181425ba0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x181425bdb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5bb33b2d9a1f6868;

    // 0x181425be5: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x181425bf6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x845efd06c3dd46b6;

    // 0x181425bfd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x181425c13: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x845efd06c3dd46b5;

    // 0x181425c19: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181425c98: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2943;

    // 0x181425ce3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3155;

    // 0x181425d2b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x75b419802793575c;

    // 0x181425d3b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3266;

    // 0x181425d54: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2816;

    // 0x181425d5f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3311;

    // 0x181425d69: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6c;
    *(uint8_t*)0x7fff001fed8e = 0x19;
    *(uint8_t*)0x7fff001fed8d = 0x69;
    *(uint8_t*)0x7fff001fed8c = 0xf8;
    *(uint8_t*)0x7fff001fed8b = 0x5f;
    *(uint8_t*)0x7fff001fed8a = 0xf2;
    *(uint8_t*)0x7fff001fed89 = 0x33;
    *(uint64_t*)0x7fff001fed88 = v3330;

    // 0x181425d74: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t406;
    *(uint8_t*)0x7fff001fee06 = t407;
    *(uint8_t*)0x7fff001fee05 = t408;
    *(uint8_t*)0x7fff001fee04 = t409;
    *(uint8_t*)0x7fff001fee03 = t410;
    *(uint8_t*)0x7fff001fee02 = t411;
    *(uint8_t*)0x7fff001fee01 = t412;
    *(uint64_t*)0x7fff001fee00 = v3343;

    // 0x181425d7c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t413;
    *(uint8_t*)0x7fff001fed56 = t414;
    *(uint8_t*)0x7fff001fed55 = t415;
    *(uint8_t*)0x7fff001fed54 = t416;
    *(uint8_t*)0x7fff001fed53 = t417;
    *(uint8_t*)0x7fff001fed52 = t418;
    *(uint8_t*)0x7fff001fed51 = t419;
    *(uint64_t*)0x7fff001fed50 = v3356;

    // 0x181425d87: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t420;
    *(uint8_t*)0x7fff001fedb6 = t421;
    *(uint8_t*)0x7fff001fedb5 = t422;
    *(uint8_t*)0x7fff001fedb4 = t423;
    *(uint8_t*)0x7fff001fedb3 = t424;
    *(uint8_t*)0x7fff001fedb2 = t425;
    *(uint8_t*)0x7fff001fedb1 = t426;
    *(uint64_t*)0x7fff001fedb0 = v3369;

    // 0x181425d92: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t427;
    *(uint8_t*)0x7fff001fedd6 = t428;
    *(uint8_t*)0x7fff001fedd5 = t429;
    *(uint8_t*)0x7fff001fedd4 = t430;
    *(uint8_t*)0x7fff001fedd3 = t431;
    *(uint8_t*)0x7fff001fedd2 = t432;
    *(uint8_t*)0x7fff001fedd1 = t433;
    *(uint64_t*)0x7fff001fedd0 = v3382;

    // 0x181425d9d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t434;
    *(uint8_t*)0x7fff001fedde = t435;
    *(uint8_t*)0x7fff001feddd = t436;
    *(uint8_t*)0x7fff001feddc = t437;
    *(uint8_t*)0x7fff001feddb = t438;
    *(uint8_t*)0x7fff001fedda = t439;
    *(uint8_t*)0x7fff001fedd9 = t440;
    *(uint64_t*)0x7fff001fedd8 = v3395;

    // 0x181425da8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t441;
    *(uint8_t*)0x7fff001feda6 = t442;
    *(uint8_t*)0x7fff001feda5 = t443;
    *(uint8_t*)0x7fff001feda4 = t444;
    *(uint8_t*)0x7fff001feda3 = t445;
    *(uint8_t*)0x7fff001feda2 = t446;
    *(uint8_t*)0x7fff001feda1 = t447;
    *(uint64_t*)0x7fff001feda0 = v3408;

    // 0x181425dca: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2935;

    // 0x181425df0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3450;

    // 0x181425e0e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x81;
    *(uint8_t*)0x7fff001fed36 = 0x66;
    *(uint8_t*)0x7fff001fed35 = 0x15;
    *(uint8_t*)0x7fff001fed34 = 0x7e;
    *(uint8_t*)0x7fff001fed33 = 0xc6;
    *(uint8_t*)0x7fff001fed32 = 0x29;
    *(uint8_t*)0x7fff001fed31 = 0x71;
    *(uint64_t*)0x7fff001fed30 = v3492;

    // 0x181425e18: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x7e;
    *(uint8_t*)0x7fff001fed4e = 0x99;
    *(uint8_t*)0x7fff001fed4d = 0x6a;
    *(uint8_t*)0x7fff001fed4c = 0x82;
    *(uint8_t*)0x7fff001fed4b = 0x39;
    *(uint8_t*)0x7fff001fed4a = 0xb6;
    *(uint8_t*)0x7fff001fed49 = 0x9e;
    *(uint64_t*)0x7fff001fed48 = v3510;

    // 0x181425e22: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t448;
    *(uint8_t*)0x7fff001fed46 = t449;
    *(uint8_t*)0x7fff001fed45 = t450;
    *(uint8_t*)0x7fff001fed44 = t451;
    *(uint8_t*)0x7fff001fed43 = t452;
    *(uint8_t*)0x7fff001fed42 = t453;
    *(uint8_t*)0x7fff001fed41 = t454;
    *(uint64_t*)0x7fff001fed40 = v3529;

    // 0x181425e2c: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3548;

    // 0x181425e6a: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181425e75: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181425e88: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3696;

    // 0x181425e99: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x1961302f5be0f61a;

    // 0x181425ea9: mov ebx, eax
    *(bytes<0>*)<sym> = t455;

    // 0x181425eab: and ebx, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x181425ead: lea r10d, [rax + 8]
    *(bytes<0>*)<sym> = t457;

    // 0x181425eb4: and r11d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x181425ec1: mov eax, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x181425ec4: and eax, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x181425ec6: cmp r11d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x181425ec9: adc r13d, 0
    *(bytes<0>*)<sym> = t462;

    // 0x181425ed7: and ebx, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x181425ee0: cmp ebx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x181425ee6: movzx eax, r13b
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x181425f0e: mov ebx, r12d
    *(bytes<0>*)<sym> = t467;

    // 0x181425f11: and ebx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x181425f13: and r10d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x181425f1d: mov ecx, r13d
    *(bytes<0>*)<sym> = t470;

    // 0x181425f20: and ecx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x181425f22: cmp r10d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x181425f25: adc r13d, 0
    *(bytes<0>*)<sym> = t473;

    // 0x181425f29: and eax, r13d
    *(bytes<0>*)<sym> = t474;

    // 0x181425f3a: cmp eax, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x181425f3c: adc ebx, 0
    *(bytes<0>*)<sym> = t476;

    // 0x181425f3f: mov dword ptr [rdx + r14], r15d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x181425f97: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4100;

    // 0x181425fa6: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4117;

    // 0x181426030: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xc;
    *(uint8_t*)0x7fff001fed26 = 0x39;
    *(uint8_t*)0x7fff001fed25 = 0x2d;
    *(uint8_t*)0x7fff001fed24 = 0x11;
    *(uint8_t*)0x7fff001fed23 = 0x9c;
    *(uint8_t*)0x7fff001fed22 = 0xfd;
    *(uint8_t*)0x7fff001fed21 = 0x5;
    *(uint64_t*)0x7fff001fed20 = v4267;

    // 0x181426055: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3733;

    // 0x18142608a: mov qword ptr [rdx + r15], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4346;

    // 0x18142609b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x85;
    *(uint8_t*)0x7fff001fed2e = 0xdb;
    *(uint8_t*)0x7fff001fed2d = 0x2d;
    *(uint8_t*)0x7fff001fed2c = 0x96;
    *(uint8_t*)0x7fff001fed2b = 0xa3;
    *(uint8_t*)0x7fff001fed2a = 0xce;
    *(uint8_t*)0x7fff001fed29 = 0xa;
    *(uint64_t*)0x7fff001fed28 = v4420;

    // 0x1814261b2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4734;

    // 0x1814261c5: and ecx, r8d
    *(bytes<0>*)<sym> = t477;

    // 0x1814261cb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t478;
    *(uint8_t*)0x7fff001fee1e = t479;
    *(uint8_t*)0x7fff001fee1d = t480;
    *(uint8_t*)0x7fff001fee1c = t481;
    *(uint8_t*)0x7fff001fee1b = t482;
    *(uint8_t*)0x7fff001fee1a = t483;
    *(uint8_t*)0x7fff001fee19 = t484;
    *(uint64_t*)0x7fff001fee18 = v4763;

    // 0x1814261fe: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t485;
    *(uint8_t*)0x7fff001fed3e = t486;
    *(uint8_t*)0x7fff001fed3d = t487;
    *(uint8_t*)0x7fff001fed3c = t488;
    *(uint8_t*)0x7fff001fed3b = t489;
    *(uint8_t*)0x7fff001fed3a = t490;
    *(uint8_t*)0x7fff001fed39 = t491;
    *(uint64_t*)0x7fff001fed38 = v4834;

    // 0x181426322: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5174;

    // 0x18142635f: and r10d, r13d
    *(bytes<0>*)<sym> = t492;

    // 0x181426365: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t493;
    *(uint8_t*)0x7fff001fee0e = t494;
    *(uint8_t*)0x7fff001fee0d = t495;
    *(uint8_t*)0x7fff001fee0c = t496;
    *(uint8_t*)0x7fff001fee0b = t497;
    *(uint8_t*)0x7fff001fee0a = t498;
    *(uint8_t*)0x7fff001fee09 = t499;
    *(uint64_t*)0x7fff001fee08 = v5250;

    // 0x181426373: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t500;
    *(uint8_t*)0x7fff001fed5e = t501;
    *(uint8_t*)0x7fff001fed5d = t502;
    *(uint8_t*)0x7fff001fed5c = t503;
    *(uint8_t*)0x7fff001fed5b = t504;
    *(uint8_t*)0x7fff001fed5a = t505;
    *(uint8_t*)0x7fff001fed59 = t506;
    *(uint64_t*)0x7fff001fed58 = v5281;

    // 0x1814264ab: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x92d5ea3379536b7a;

    // 0x1814264e5: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xb6;
    *(uint8_t*)0x7fff001fed6e = 0xab;
    *(uint8_t*)0x7fff001fed6d = 0x6f;
    *(uint8_t*)0x7fff001fed6c = 0x6f;
    *(uint8_t*)0x7fff001fed6b = 0x35;
    *(uint8_t*)0x7fff001fed6a = 0xbb;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v5708;

    // 0x181426529: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t507;
    *(uint8_t*)0x7fff001fedfe = t508;
    *(uint8_t*)0x7fff001fedfd = t509;
    *(uint8_t*)0x7fff001fedfc = t510;
    *(uint8_t*)0x7fff001fedfb = t511;
    *(uint8_t*)0x7fff001fedfa = t512;
    *(uint8_t*)0x7fff001fedf9 = t513;
    *(uint64_t*)0x7fff001fedf8 = v5802;

    // 0x181426651: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5966;

    // 0x181426662: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6000;

    // 0x1814266ad: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t514;
    *(uint8_t*)0x7fff001fed76 = t515;
    *(uint8_t*)0x7fff001fed75 = t516;
    *(uint8_t*)0x7fff001fed74 = t517;
    *(uint8_t*)0x7fff001fed73 = t518;
    *(uint8_t*)0x7fff001fed72 = t519;
    *(uint8_t*)0x7fff001fed71 = t520;
    *(uint64_t*)0x7fff001fed70 = v5865;

    // 0x1814266e4: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x15;
    *(uint8_t*)0x7fff001fee06 = 0x43;
    *(uint8_t*)0x7fff001fee05 = 0x5a;
    *(uint8_t*)0x7fff001fee04 = 0x8f;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0xa4;
    *(uint8_t*)0x7fff001fee01 = 0x1;
    *(uint64_t*)0x7fff001fee00 = v6346;

    // 0x181426722: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t521;
    *(uint8_t*)0x7fff001fedd6 = t522;
    *(uint8_t*)0x7fff001fedd5 = t523;
    *(uint8_t*)0x7fff001fedd4 = t524;
    *(uint8_t*)0x7fff001fedd3 = t525;
    *(uint8_t*)0x7fff001fedd2 = t526;
    *(uint8_t*)0x7fff001fedd1 = t527;
    *(uint64_t*)0x7fff001fedd0 = v6469;

    // 0x181426730: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t528;
    *(uint8_t*)0x7fff001fedde = t529;
    *(uint8_t*)0x7fff001feddd = t530;
    *(uint8_t*)0x7fff001feddc = t531;
    *(uint8_t*)0x7fff001feddb = t532;
    *(uint8_t*)0x7fff001fedda = t533;
    *(uint8_t*)0x7fff001fedd9 = t534;
    *(uint64_t*)0x7fff001fedd8 = v6494;

    // 0x181426740: mov eax, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x181426742: and eax, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x181426744: add eax, eax
    *(bytes<0>*)<sym> = t537;

    // 0x181426746: lea esi, [rbx + rcx]
    *(bytes<0>*)<sym> = t538;

    // 0x18142674f: and esi, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x181426752: neg eax
    *(bytes<0>*)<sym> = t540;

    // 0x181426754: lea edi, [rbx + rax]
    *(bytes<0>*)<sym> = t541;

    // 0x181426757: add edi, 0x5be715
    *(bytes<0>*)<sym> = t542;

    // 0x18142675d: and edi, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x181426774: and r13d, 0x1efce1f4
    *(bytes<0>*)<sym> = t544;

    // 0x18142677e: cmp esi, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x181426787: cmp edi, esi
    *(bytes<0>*)<sym> = t546;

    // 0x18142678d: add eax, r12d
    *(bytes<0>*)<sym> = t547;

    // 0x181426796: lea esi, [rax + r14]
    *(bytes<0>*)<sym> = t548;

    // 0x18142679c: and ecx, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x18142679f: sub esi, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x1814267a2: sub esi, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x1814267a5: and r11d, esi
    *(bytes<0>*)<sym> = t552;

    // 0x1814267bd: cmp ecx, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x1814267c4: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x1814267d2: cmp r11d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1814267e0: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t556;
    *(uint8_t*)0x7fff001fee46 = t557;
    *(uint8_t*)0x7fff001fee45 = t558;
    *(uint8_t*)0x7fff001fee44 = t559;
    *(uint8_t*)0x7fff001fee43 = t560;
    *(uint8_t*)0x7fff001fee42 = t561;
    *(uint8_t*)0x7fff001fee41 = t562;
    *(uint64_t*)0x7fff001fee40 = v6771;

    // 0x1814267e3: mov qword ptr [r14 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t563;
    *(uint8_t*)0x7fff001fee7e = t564;
    *(uint8_t*)0x7fff001fee7d = t565;
    *(uint8_t*)0x7fff001fee7c = t566;
    *(uint8_t*)0x7fff001fee7b = t567;
    *(uint8_t*)0x7fff001fee7a = t568;
    *(uint8_t*)0x7fff001fee79 = t569;
    *(uint64_t*)0x7fff001fee78 = v6002;

    // 0x1814267e7: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t570;
    *(uint8_t*)0x7fff001feebe = t571;
    *(uint8_t*)0x7fff001feebd = t572;
    *(uint8_t*)0x7fff001feebc = t573;
    *(uint8_t*)0x7fff001feebb = t574;
    *(uint8_t*)0x7fff001feeba = t575;
    *(uint8_t*)0x7fff001feeb9 = t576;
    *(uint64_t*)0x7fff001feeb8 = v6218;

    // 0x1814267eb: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t577;
    *(uint8_t*)0x7fff001feec6 = t578;
    *(uint8_t*)0x7fff001feec5 = t579;
    *(uint8_t*)0x7fff001feec4 = t580;
    *(uint8_t*)0x7fff001feec3 = t581;
    *(uint8_t*)0x7fff001feec2 = t582;
    *(uint8_t*)0x7fff001feec1 = t583;
    *(uint64_t*)0x7fff001feec0 = v6457;

    // 0x1814267f8: or r13d, r8d
    *(bytes<0>*)<sym> = t584;

    // 0x1814267fb: neg r13d
    *(bytes<0>*)<sym> = t585;

    // 0x1814267fe: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t586;

    // 0x181426828: movzx eax, r12b
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x181426896: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t589;
    *(uint8_t*)0x7fff001fef0e = t590;
    *(uint8_t*)0x7fff001fef0d = t591;
    *(uint8_t*)0x7fff001fef0c = t592;
    *(uint8_t*)0x7fff001fef0b = t593;
    *(uint8_t*)0x7fff001fef0a = t594;
    *(uint8_t*)0x7fff001fef09 = t595;
    *(uint64_t*)0x7fff001fef08 = v7042;

    // 0x1814268a7: add qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xea;
    *(uint8_t*)0x7fff001fed96 = 0xbd;
    *(uint8_t*)0x7fff001fed95 = 0x5;
    *(uint8_t*)0x7fff001fed94 = 0x70;
    *(uint8_t*)0x7fff001fed93 = 0x4f;
    *(uint8_t*)0x7fff001fed92 = 0x5c;
    *(uint8_t*)0x7fff001fed91 = 0x2;
    *(uint64_t*)0x7fff001fed90 = 0xeabd05704f5c0296;

    // 0x1814268f0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7137;

    // 0x181426904: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0xc4;
    *(uint8_t*)0x7fff001fee26 = 0x2c;
    *(uint8_t*)0x7fff001fee25 = 0xda;
    *(uint8_t*)0x7fff001fee24 = 0xf9;
    *(uint8_t*)0x7fff001fee23 = 0xb2;
    *(uint8_t*)0x7fff001fee22 = 0x53;
    *(uint8_t*)0x7fff001fee21 = 0xd2;
    *(uint64_t*)0x7fff001fee20 = v7174;

    // 0x18142690e: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x3b;
    *(uint8_t*)0x7fff001fee16 = 0xd3;
    *(uint8_t*)0x7fff001fee15 = 0x25;
    *(uint8_t*)0x7fff001fee14 = 0x6;
    *(uint8_t*)0x7fff001fee13 = 0x4d;
    *(uint8_t*)0x7fff001fee12 = 0xac;
    *(uint8_t*)0x7fff001fee11 = 0x2d;
    *(uint64_t*)0x7fff001fee10 = v7201;

    // 0x1814269ca: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t596;
    *(uint8_t*)0x7fff001fef3e = t597;
    *(uint8_t*)0x7fff001fef3d = t598;
    *(uint8_t*)0x7fff001fef3c = t599;
    *(uint8_t*)0x7fff001fef3b = t600;
    *(uint8_t*)0x7fff001fef3a = t601;
    *(uint8_t*)0x7fff001fef39 = t602;
    *(uint64_t*)0x7fff001fef38 = v7411;

    // 0x1814269f3: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v7482;

    // 0x181426a70: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v7611;

    // 0x181426a8b: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7640;

    // 0x1803b1229: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1803b122e;

    // 0x1803b1236: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1803b123b;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t617;
    *(uint8_t*)0x7fff001feff6 = t618;
    *(uint8_t*)0x7fff001feff5 = t619;
    *(uint8_t*)0x7fff001feff4 = t620;
    *(uint8_t*)0x7fff001feff3 = t621;
    *(uint8_t*)0x7fff001feff2 = t622;
    *(uint8_t*)0x7fff001feff1 = t623;
    *(uint64_t*)0x7fff001feff0 = v7797;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t624;
    *(uint8_t*)0x7fff001fefee = t625;
    *(uint8_t*)0x7fff001fefed = t626;
    *(uint8_t*)0x7fff001fefec = t627;
    *(uint8_t*)0x7fff001fefeb = t628;
    *(uint8_t*)0x7fff001fefea = t629;
    *(uint8_t*)0x7fff001fefe9 = t630;
    *(uint64_t*)0x7fff001fefe8 = v7801;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t631;
    *(uint8_t*)0x7fff001fefe6 = t632;
    *(uint8_t*)0x7fff001fefe5 = t633;
    *(uint8_t*)0x7fff001fefe4 = t634;
    *(uint8_t*)0x7fff001fefe3 = t635;
    *(uint8_t*)0x7fff001fefe2 = t636;
    *(uint8_t*)0x7fff001fefe1 = t637;
    *(uint64_t*)0x7fff001fefe0 = v7821;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = t638;
    *(uint8_t*)0x7fff001fefde = t639;
    *(uint8_t*)0x7fff001fefdd = t640;
    *(uint8_t*)0x7fff001fefdc = t641;
    *(uint8_t*)0x7fff001fefdb = t642;
    *(uint8_t*)0x7fff001fefda = t643;
    *(uint8_t*)0x7fff001fefd9 = t644;
    *(uint64_t*)0x7fff001fefd8 = v7811;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t645;
    *(uint8_t*)0x7fff001fefd6 = t646;
    *(uint8_t*)0x7fff001fefd5 = t647;
    *(uint8_t*)0x7fff001fefd4 = t648;
    *(uint8_t*)0x7fff001fefd3 = t649;
    *(uint8_t*)0x7fff001fefd2 = t650;
    *(uint8_t*)0x7fff001fefd1 = t651;
    *(uint64_t*)0x7fff001fefd0 = v7817;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t652;
    *(uint8_t*)0x7fff001fefce = t653;
    *(uint8_t*)0x7fff001fefcd = t654;
    *(uint8_t*)0x7fff001fefcc = t655;
    *(uint8_t*)0x7fff001fefcb = t656;
    *(uint8_t*)0x7fff001fefca = t657;
    *(uint8_t*)0x7fff001fefc9 = t658;
    *(uint64_t*)0x7fff001fefc8 = v7775;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t659;
    *(uint8_t*)0x7fff001fefc6 = t660;
    *(uint8_t*)0x7fff001fefc5 = t661;
    *(uint8_t*)0x7fff001fefc4 = t662;
    *(uint8_t*)0x7fff001fefc3 = t663;
    *(uint8_t*)0x7fff001fefc2 = t664;
    *(uint8_t*)0x7fff001fefc1 = t665;
    *(uint64_t*)0x7fff001fefc0 = v7831;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t666;
    *(uint8_t*)0x7fff001fefbe = t667;
    *(uint8_t*)0x7fff001fefbd = t668;
    *(uint8_t*)0x7fff001fefbc = t669;
    *(uint8_t*)0x7fff001fefbb = t670;
    *(uint8_t*)0x7fff001fefba = t671;
    *(uint8_t*)0x7fff001fefb9 = t672;
    *(uint64_t*)0x7fff001fefb8 = v7809;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v7957;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v7957;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v7959;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8062;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8004;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t680;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t681;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t682;
    *(uint8_t*)0x7fff001fefae = t683;
    *(uint8_t*)0x7fff001fefad = t684;
    *(uint8_t*)0x7fff001fefac = t685;
    *(uint8_t*)0x7fff001fefab = t686;
    *(uint8_t*)0x7fff001fefaa = t687;
    *(uint8_t*)0x7fff001fefa9 = t688;
    *(uint64_t*)0x7fff001fefa8 = v8081;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t689;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t690;
    *(uint8_t*)0x7fff001fefa6 = t691;
    *(uint8_t*)0x7fff001fefa5 = t692;
    *(uint8_t*)0x7fff001fefa4 = t693;
    *(uint8_t*)0x7fff001fefa3 = t694;
    *(uint8_t*)0x7fff001fefa2 = t695;
    *(uint8_t*)0x7fff001fefa1 = t696;
    *(uint64_t*)0x7fff001fefa0 = v7803;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x57523b773efa9e0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x57523b773efa9e11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x57523b773efa9e13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x57523b773efa9e15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x57523b773efa9e17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x57523b773efa9e19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x57523b773efa9e1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x57523b773efa9e1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x57523b773efa9e1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x57523b773efa9e21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x57523b773efa9e23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x57523b773efa9e25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x57523b773efa9e27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x57523b773efa9e29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x57523b773efa9e2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x57523b773efa9e2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x57523b773efa9e2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x57523b773efa9e31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x57523b773efa9e33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x57523b773efa9e35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x57523b773efa9e37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x57523b773efa9e39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x57523b773efa9e3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x57523b773efa9e3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x57523b773efa9e3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x57523b773efa9e41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x57523b773efa9e43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x57523b773efa9e45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x57523b773efa9e47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x57523b773efa9e49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x57523b773efa9e4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x57523b773efa9e4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x57523b773efa9e4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x57523b773efa9e51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x57523b773efa9e53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x57523b773efa9e55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x57523b773efa9e57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x57523b773efa9e59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x57523b773efa9e5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x57523b773efa9e5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x57523b773efa9e5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x57523b773efa9e61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x57523b773efa9e63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;
```
