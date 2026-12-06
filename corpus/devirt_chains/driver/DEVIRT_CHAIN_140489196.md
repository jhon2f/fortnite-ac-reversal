# Devirtualized pseudocode — chain driver_140489196

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140489196` |
| seed | `0x7a7380fd993310d4` |
| insns_emulated | `4000` |
| expected_insns | `896` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x28f9c90ac6c2e68a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 852 |
| raw mem_writes | 7156 |
| stmts after lifting | 8008 |
| constant-only writes before fold | 7194 |
| constant-only writes after fold  | 7194 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6566 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x28f9c90ac6c2cec6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x28f9c90ac6c2e68c
```

## CSE common sub-expressions

```
    t1 = (v2828 - v2792)
    t2 = (v2838 - v2798)
    t3 = (v2848 + v2840)
    t4 = (v2798 + v2792)
    t5 = (v2830 - v2908)
    t6 = (v2923 + v2915)
    t7 = (v2908 + v2792)
    t8 = (v3749 ^ v3747)
    t9 = (v3751 * v3747)
   t10 = (v3762 >> 0x3c)
   t11 = (v3771 >> 0x20)
   t12 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t13 = (v3780 ^ v3758)
   t14 = (v3805 * v3747)
   t15 = (v3818 ^ v3816)
   t16 = (v3820 * v3816)
   t17 = (v3831 >> 0x3c)
   t18 = (v3840 >> 0x20)
   t19 = (v3842 >> (zext<64>(extract<7:0>(v3833)) & 0x3f))
   t20 = (v3849 ^ v3827)
   t21 = (v3856 * v3816)
   t22 = (v3863 ^ v3812)
   t23 = (v3874 + v3867)
   t24 = (v3886 ^ v3884)
   t25 = (v3888 * v3884)
   t26 = (v3899 >> 0x3c)
   t27 = (v3908 >> 0x20)
   t28 = (v3910 >> (zext<64>(extract<7:0>(v3901)) & 0x3f))
   t29 = (v3917 ^ v3895)
   t30 = (v3924 * v3884)
   t31 = (v3931 ^ v3812)
   t32 = (v3944 ^ v3942)
   t33 = (v3946 * v3942)
   t34 = (v3957 >> 0x3c)
   t35 = (v3966 >> 0x20)
   t36 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t37 = (v3982 ^ v3935)
   t38 = (v3975 ^ v3953)
   t39 = (v3991 * v3942)
   t40 = (v3998 ^ v3812)
   t41 = (v4009 ^ v4002)
   t42 = (v4011 | v3984)
   t43 = concat(0x0, ((v4030 == 1) ? 0x1 : 0x0))
   t44 = (v3711 ^ v4034)
   t45 = (v4036 * v4034)
   t46 = (v4047 >> 0x3c)
   t47 = (v4056 >> 0x20)
   t48 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t49 = (v4065 ^ v4043)
   t50 = (v4072 * v4034)
   t51 = (v4079 ^ v3812)
   t52 = concat(0x0, ((v4105 == 1) ? 0x1 : 0x0))
   t53 = (v4115 ^ v4113)
   t54 = (v4117 * v4113)
   t55 = (v4128 >> 0x3c)
   t56 = (v4137 >> 0x20)
   t57 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t58 = zext<?>(v4153)
   t59 = (v4146 ^ v4124)
   t60 = (v4172 * v4113)
   t61 = (v4185 ^ v4183)
   t62 = (v4187 * v4183)
   t63 = (v4198 >> 0x3c)
   t64 = (v4207 >> 0x20)
   t65 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t66 = (v4216 ^ v4194)
   t67 = (v4223 * v4183)
   t68 = (v4179 ^ v4230)
   t69 = (v4241 ^ v4234)
   t70 = (v4252 ^ v4250)
   t71 = (v4254 * v4250)
   t72 = (v4265 >> 0x3c)
   t73 = (v4274 >> 0x20)
   t74 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t75 = (v4283 ^ v4261)
   t76 = (v4290 * v4250)
   t77 = (v4297 ^ v4230)
   t78 = (v4310 ^ v4308)
   t79 = (v4312 * v4308)
   t80 = (v4323 >> 0x3c)
   t81 = (v4332 >> 0x20)
   t82 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t83 = (v4348 ^ v4301)
   t84 = (v4350 | v4243)
   t85 = (v4341 ^ v4319)
   t86 = (v4364 * v4308)
   t87 = (v4371 ^ v4230)
   t88 = (v4382 ^ v4375)
   t89 = (v3876 * v4154)
   t90 = (v4417 - v4391)
   t91 = (v4384 | v4357)
   t92 = concat(0x0, ((v4443 == 1) ? 0x1 : 0x0))
   t93 = (v4449 ^ v4447)
   t94 = (v4451 * v4447)
   t95 = (v4462 >> 0x3c)
   t96 = (v4471 >> 0x20)
   t97 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t98 = (v4480 ^ v4458)
   t99 = (v4487 * v4447)
  t100 = (v4494 ^ v4230)
  t101 = (v4524 - v4516)
  t102 = (v4534 + v4526)
  t103 = (v4548 ^ v4546)
  t104 = (v4552 * v4546)
  t105 = (v4563 >> 0x3c)
  t106 = (v4572 >> 0x20)
  t107 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
  t108 = (v4581 ^ v4559)
  t109 = (v4597 ^ v4595)
  t110 = (v4599 * v4595)
  t111 = (v4610 >> 0x3c)
  t112 = (v4619 >> 0x20)
  t113 = (v4621 >> (zext<64>(extract<7:0>(v4612)) & 0x3f))
  t114 = (v4588 * v4546)
  t115 = (v4628 ^ v4606)
  t116 = (v4639 * v4595)
  t117 = (v4646 ^ v4635)
  t118 = (v4659 ^ v4657)
  t119 = (v4661 * v4657)
  t120 = (v4672 >> 0x3c)
  t121 = (v4681 >> 0x20)
  t122 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
  t123 = (v4697 ^ v4650)
  t124 = (v4690 ^ v4668)
  t125 = (v4706 * v4657)
  t126 = (v4713 ^ v4635)
  t127 = (v4724 ^ v4717)
  t128 = (v4726 | v4699)
  t129 = concat(extract<63:8>(v4755), ((v4760 == 1) ? 0x1 : 0x0))
  t130 = (v4777 ^ v4764)
  t131 = (v4779 * v4764)
  t132 = (v4790 >> 0x3c)
  t133 = (v4799 >> 0x20)
  t134 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
  t135 = (v4808 ^ v4786)
  t136 = (v4815 * v4764)
  t137 = (v4822 ^ v4635)
  t138 = concat(0x0, ((v4848 == 1) ? 0x1 : 0x0))
  t139 = (v4979 ^ v4977)
  t140 = (v4981 * v4977)
  t141 = (v4992 >> 0x3c)
  t142 = (v5001 >> 0x20)
  t143 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
  t144 = (v5010 ^ v4988)
  t145 = (v5017 * v4977)
  t146 = (v5024 ^ v4635)
  t147 = (v5043 - v5035)
  t148 = (v5066 + v5045)
  t149 = (v5206 - v5193)
  t150 = (v5592 - v5594)
  t151 = (v5622 ^ v5620)
  t152 = (v5624 * v5620)
  t153 = (v5635 >> 0x3c)
  t154 = (v5644 >> 0x20)
  t155 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
  t156 = (v5660 + v5612)
  t157 = (v5653 ^ v5631)
  t158 = (v5670 * v5620)
  t159 = (v5683 ^ v5681)
  t160 = (v5685 * v5681)
  t161 = (v5696 >> 0x3c)
  t162 = (v5705 >> 0x20)
  t163 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
  t164 = (v5714 ^ v5692)
  t165 = (v5721 * v5681)
  t166 = (v5728 ^ v5677)
  t167 = (v5741 ^ v5739)
  t168 = (v5743 * v5739)
  t169 = (v5754 >> 0x3c)
  t170 = (v5763 >> 0x20)
  t171 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
  t172 = (v5779 ^ v5732)
  t173 = (v5772 ^ v5750)
  t174 = (v5788 * v5739)
  t175 = (v5795 ^ v5677)
  t176 = (v5806 ^ v5799)
  t177 = (v5808 | v5781)
  t178 = (v5824 ^ v5822)
  t179 = (v5826 * v5822)
  t180 = (v5837 >> 0x3c)
  t181 = (v5846 >> 0x20)
  t182 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
  t183 = (v5855 ^ v5833)
  t184 = (v5862 * v5822)
  t185 = (v5869 ^ v5677)
  t186 = (v5880 ^ v5873)
  t187 = (v5882 | v5815)
  t188 = concat(0x0, ((v5905 == 1) ? 0x1 : 0x0))
  t189 = (v4111 ^ v5916)
  t190 = (v5918 * v5916)
  t191 = (v5929 >> 0x3c)
  t192 = (v5938 >> 0x20)
  t193 = (v5940 >> (zext<64>(extract<7:0>(v5931)) & 0x3f))
  t194 = (v5947 ^ v5925)
  t195 = (v5954 * v5916)
  t196 = (v5961 ^ v5677)
  t197 = (v5972 - v5594)
  t198 = (v6006 + v5998)
  t199 = (v6018 + v6016)
  t200 = (v6135 - v6133)
  t201 = (v6145 + v6137)
  t202 = (v6169 + v6161)
  t203 = (v5965 - v6185)
  t204 = (v6338 + v6330)
  t205 = (v6368 * v4154)
  t206 = (v6374 + v6370)
  t207 = (v6399 + v6048)
  t208 = (v6401 + 0x24cc3)
  t209 = (v6430 + v6422)
  t210 = (v6463 + v6455)
  t211 = (v6399 + v6490)
  t212 = (v6531 + v6523)
  t213 = (v6553 + v6545)
  t214 = (v6572 * v6574)
  t215 = (v6870 ^ v6866)
  t216 = (v6872 * v6866)
  t217 = (v6883 >> 0x3c)
  t218 = (v6892 >> 0x20)
  t219 = (v6894 >> (zext<64>(extract<7:0>(v6885)) & 0x3f))
  t220 = (v6901 ^ v6879)
  t221 = (v6868 ^ v6915)
  t222 = (v6917 * v6915)
  t223 = (v6928 >> 0x3c)
  t224 = (v6937 >> 0x20)
  t225 = (v6939 >> (zext<64>(extract<7:0>(v6930)) & 0x3f))
  t226 = (v6908 * v6953)
  t227 = (v6946 ^ v6924)
  t228 = (v6959 * v6915)
  t229 = (v6966 ^ v6955)
  t230 = (v6977 ^ v6970)
  t231 = (v6979 - v6841)
  t232 = (v7002 + v6994)
  t233 = (v7229 * v4154)
  t234 = (v7231 + v4889)
  t235 = (v7291 + v7283)
  t236 = (v7293 + v6403)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2870)
  t322 = extract<55:48>(v2870)
  t323 = extract<47:40>(v2870)
  t324 = extract<39:32>(v2870)
  t325 = extract<31:24>(v2870)
  t326 = extract<23:16>(v2870)
  t327 = extract<15:8>(v2870)
  t328 = extract<63:56>(v3067)
  t329 = extract<55:48>(v3067)
  t330 = extract<47:40>(v3067)
  t331 = extract<39:32>(v3067)
  t332 = extract<31:24>(v3067)
  t333 = extract<23:16>(v3067)
  t334 = extract<15:8>(v3067)
  t335 = (v4083 - v4090)
  t336 = (extract<31:0>(v4109) & extract<31:0>(v4032))
  t337 = extract<63:56>(v4154)
  t338 = extract<55:48>(v4154)
  t339 = extract<47:40>(v4154)
  t340 = extract<39:32>(v4154)
  t341 = extract<31:24>(v4153)
  t342 = extract<23:16>(v4153)
  t343 = extract<15:8>(v4153)
  t344 = extract<63:56>(v4498)
  t345 = extract<55:48>(v4498)
  t346 = extract<47:40>(v4498)
  t347 = extract<39:32>(v4498)
  t348 = extract<31:24>(v4498)
  t349 = extract<23:16>(v4498)
  t350 = extract<15:8>(v4498)
  t351 = extract<63:56>(v4550)
  t352 = extract<55:48>(v4550)
  t353 = extract<47:40>(v4550)
  t354 = extract<39:32>(v4550)
  t355 = extract<31:24>(v4550)
  t356 = extract<23:16>(v4550)
  t357 = extract<15:8>(v4550)
  t358 = (v4833 - v4840)
  t359 = extract<63:56>(v4863)
  t360 = extract<55:48>(v4863)
  t361 = extract<47:40>(v4863)
  t362 = extract<39:32>(v4863)
  t363 = extract<31:24>(v4863)
  t364 = extract<23:16>(v4863)
  t365 = extract<15:8>(v4863)
  t366 = extract<63:56>(v4876)
  t367 = extract<55:48>(v4876)
  t368 = extract<47:40>(v4876)
  t369 = extract<39:32>(v4876)
  t370 = extract<31:24>(v4876)
  t371 = extract<23:16>(v4876)
  t372 = extract<15:8>(v4876)
  t373 = extract<63:56>(v4902)
  t374 = extract<55:48>(v4902)
  t375 = extract<47:40>(v4902)
  t376 = extract<39:32>(v4902)
  t377 = extract<31:24>(v4902)
  t378 = extract<23:16>(v4902)
  t379 = extract<15:8>(v4902)
  t380 = extract<63:56>(v4915)
  t381 = extract<55:48>(v4915)
  t382 = extract<47:40>(v4915)
  t383 = extract<39:32>(v4915)
  t384 = extract<31:24>(v4915)
  t385 = extract<23:16>(v4915)
  t386 = extract<15:8>(v4915)
  t387 = extract<63:56>(v5035)
  t388 = extract<55:48>(v5035)
  t389 = extract<47:40>(v5035)
  t390 = extract<39:32>(v5035)
  t391 = extract<31:24>(v5035)
  t392 = extract<23:16>(v5035)
  t393 = extract<15:8>(v5035)
  t394 = extract<63:56>(v5193)
  t395 = extract<55:48>(v5193)
  t396 = extract<47:40>(v5193)
  t397 = extract<39:32>(v5193)
  t398 = extract<31:24>(v5193)
  t399 = extract<23:16>(v5193)
  t400 = extract<15:8>(v5193)
  t401 = extract<63:56>(v6114)
  t402 = extract<55:48>(v6114)
  t403 = extract<47:40>(v6114)
  t404 = extract<39:32>(v6114)
  t405 = extract<31:24>(v6114)
  t406 = extract<23:16>(v6114)
  t407 = extract<15:8>(v6114)
  t408 = extract<63:56>(v6340)
  t409 = extract<55:48>(v6340)
  t410 = extract<47:40>(v6340)
  t411 = extract<39:32>(v6340)
  t412 = extract<31:24>(v6340)
  t413 = extract<23:16>(v6340)
  t414 = extract<15:8>(v6340)
  t415 = extract<63:56>(v6403)
  t416 = extract<55:48>(v6403)
  t417 = extract<47:40>(v6403)
  t418 = extract<39:32>(v6403)
  t419 = extract<31:24>(v6403)
  t420 = extract<23:16>(v6403)
  t421 = extract<15:8>(v6403)
  t422 = extract<63:56>(v6730)
  t423 = extract<55:48>(v6730)
  t424 = extract<47:40>(v6730)
  t425 = extract<39:32>(v6730)
  t426 = extract<31:24>(v6730)
  t427 = extract<23:16>(v6730)
  t428 = extract<15:8>(v6730)
  t429 = extract<63:56>(v6793)
  t430 = extract<55:48>(v6793)
  t431 = extract<47:40>(v6793)
  t432 = extract<39:32>(v6793)
  t433 = extract<31:24>(v6793)
  t434 = extract<23:16>(v6793)
  t435 = extract<15:8>(v6793)
  t436 = extract<63:56>(v6824)
  t437 = extract<55:48>(v6824)
  t438 = extract<47:40>(v6824)
  t439 = extract<39:32>(v6824)
  t440 = extract<31:24>(v6824)
  t441 = extract<23:16>(v6824)
  t442 = extract<15:8>(v6824)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14101fc36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417417f3: mov rbp, rsp
    rbp = v2770;

    // 0x1417417fd: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141741805: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14174182d: mov r10, rsi
    r10 = v2822;

    // 0x141741837: mov r9, rsi
    r9 = v2826;

    // 0x14174183a: sub r9, rcx
    r9 = t1;

    // 0x14174183d: mov rax, r9
    rax = v2830;

    // 0x141741840: sub rax, r8
    rax = t2;

    // 0x14174184d: add rdx, rax
    rdx = t3;

    // 0x141741854: add r8, rcx
    r8 = t4;

    // 0x141741857: add r8, rdx
    r8 = v2862;

    // 0x141741880: sub r9, rbx
    r9 = t5;

    // 0x14174188d: add r8, r9
    r8 = t6;

    // 0x141741894: mov r14, r10
    r14 = v2824;

    // 0x1417418d7: sub r9, r8
    r9 = v3019;

    // 0x1417418e7: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1417418f3: add rbx, rcx
    rbx = t7;

    // 0x1417418f6: add rbx, r8
    rbx = v3051;

    // 0x1417418f9: add rbx, r10
    rbx = v3059;

    // 0x141741914: mov rbx, r14
    rbx = v2937;

    // 0x141741917: add rcx, rax
    rcx = v2898;

    // 0x14174192a: mov r12, rdi
    r12 = v3045;

    // 0x141741930: mov rax, rdi
    rax = v3045;

    // 0x141741945: mov r13, r11
    r13 = v3178;

    // 0x141741953: add r13, r14
    r13 = v3191;

    // 0x14174195d: mov r8, r15
    r8 = v3203;

    // 0x141741964: add r8, r13
    r8 = v3195;

    // 0x1417419da: mov r12, rsi
    r12 = v3233;

    // 0x141741a89: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x141741a90: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141741aae: mov rdi, rcx
    rdi = v3738;

    // 0x141741abb: mov r8, rsi
    r8 = v3711;

    // 0x141741abe: xor r8, rdx
    r8 = t8;

    // 0x141741ac1: imul r8, rdx
    r8 = t9;

    // 0x141741ac5: mov rcx, r8
    rcx = v3758;

    // 0x141741ac8: shr rcx, 0x3c
    rcx = t10;

    // 0x141741acc: mov r9, r8
    r9 = v3758;

    // 0x141741acf: shr r9, 0x20
    r9 = t11;

    // 0x141741ad3: shr r9, cl
    r9 = t12;

    // 0x141741ae0: xor r9, r8
    r9 = t13;

    // 0x141741ae3: imul r9, rdx
    r9 = t14;

    // 0x141741af1: mov rdx, rsi
    rdx = v3711;

    // 0x141741af4: xor rdx, rax
    rdx = t15;

    // 0x141741af7: imul rdx, rax
    rdx = t16;

    // 0x141741afb: mov rcx, rdx
    rcx = v3827;

    // 0x141741afe: shr rcx, 0x3c
    rcx = t17;

    // 0x141741b02: mov r10, rdx
    r10 = v3827;

    // 0x141741b05: shr r10, 0x20
    r10 = t18;

    // 0x141741b09: shr r10, cl
    r10 = t19;

    // 0x141741b0c: xor r10, rdx
    r10 = t20;

    // 0x141741b0f: imul r10, rax
    r10 = t21;

    // 0x141741b13: xor r10, r9
    r10 = t22;

    // 0x141741b20: add r8, r10
    r8 = t23;

    // 0x141741b2d: mov r10, rsi
    r10 = v3711;

    // 0x141741b30: xor r10, rdx
    r10 = t24;

    // 0x141741b33: imul r10, rdx
    r10 = t25;

    // 0x141741b37: mov rcx, r10
    rcx = v3895;

    // 0x141741b3a: shr rcx, 0x3c
    rcx = t26;

    // 0x141741b3e: mov rax, r10
    rax = v3895;

    // 0x141741b41: shr rax, 0x20
    rax = t27;

    // 0x141741b45: shr rax, cl
    rax = t28;

    // 0x141741b48: xor rax, r10
    rax = t29;

    // 0x141741b4b: imul rax, rdx
    rax = t30;

    // 0x141741b4f: xor rax, r9
    rax = t31;

    // 0x141741b5c: mov r10, rsi
    r10 = v3711;

    // 0x141741b5f: xor r10, rdx
    r10 = t32;

    // 0x141741b62: imul r10, rdx
    r10 = t33;

    // 0x141741b66: mov rcx, r10
    rcx = v3953;

    // 0x141741b69: shr rcx, 0x3c
    rcx = t34;

    // 0x141741b6d: mov r11, r10
    r11 = v3953;

    // 0x141741b70: shr r11, 0x20
    r11 = t35;

    // 0x141741b74: shr r11, cl
    r11 = t36;

    // 0x141741b81: xor rcx, rax
    rcx = t37;

    // 0x141741b84: xor r11, r10
    r11 = t38;

    // 0x141741b87: imul r11, rdx
    r11 = t39;

    // 0x141741b8b: xor r11, r9
    r11 = t40;

    // 0x141741b98: xor rax, r11
    rax = t41;

    // 0x141741b9e: or rax, rcx
    rax = t42;

    // 0x141741ba1: sete r10b
    r10 = t43;

    // 0x141741baf: xor rsi, rax
    rsi = t44;

    // 0x141741bb2: imul rsi, rax
    rsi = t45;

    // 0x141741bb6: mov rcx, rsi
    rcx = v4043;

    // 0x141741bb9: shr rcx, 0x3c
    rcx = t46;

    // 0x141741bbd: mov rdx, rsi
    rdx = v4043;

    // 0x141741bc0: shr rdx, 0x20
    rdx = t47;

    // 0x141741bc4: shr rdx, cl
    rdx = t48;

    // 0x141741bc7: xor rdx, rsi
    rdx = t49;

    // 0x141741bca: imul rdx, rax
    rdx = t50;

    // 0x141741bce: xor rdx, r9
    rdx = t51;

    // 0x141741be0: sete cl
    rcx = t52;

    // 0x141741be3: mov rdi, rcx
    rdi = v4107;

    // 0x141741be6: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141741bf8: mov rdx, rsi
    rdx = v4111;

    // 0x141741bfb: xor rdx, rax
    rdx = t53;

    // 0x141741bfe: imul rdx, rax
    rdx = t54;

    // 0x141741c02: mov rcx, rdx
    rcx = v4124;

    // 0x141741c05: shr rcx, 0x3c
    rcx = t55;

    // 0x141741c09: mov r9, rdx
    r9 = v4124;

    // 0x141741c0c: shr r9, 0x20
    r9 = t56;

    // 0x141741c10: shr r9, cl
    r9 = t57;

    // 0x141741c13: and edi, r10d
    rdi = t58;

    // 0x141741c1d: xor r9, rdx
    r9 = t59;

    // 0x141741c20: imul r9, rax
    r9 = t60;

    // 0x141741c2e: mov rdx, rsi
    rdx = v4111;

    // 0x141741c31: xor rdx, rax
    rdx = t61;

    // 0x141741c34: imul rdx, rax
    rdx = t62;

    // 0x141741c38: mov rcx, rdx
    rcx = v4194;

    // 0x141741c3b: shr rcx, 0x3c
    rcx = t63;

    // 0x141741c3f: mov r10, rdx
    r10 = v4194;

    // 0x141741c42: shr r10, 0x20
    r10 = t64;

    // 0x141741c46: shr r10, cl
    r10 = t65;

    // 0x141741c49: xor r10, rdx
    r10 = t66;

    // 0x141741c4c: imul r10, rax
    r10 = t67;

    // 0x141741c50: xor r9, r10
    r9 = t68;

    // 0x141741c5d: xor rax, r9
    rax = t69;

    // 0x141741c6a: mov r11, rsi
    r11 = v4111;

    // 0x141741c6d: xor r11, rdx
    r11 = t70;

    // 0x141741c70: imul r11, rdx
    r11 = t71;

    // 0x141741c74: mov rcx, r11
    rcx = v4261;

    // 0x141741c77: shr rcx, 0x3c
    rcx = t72;

    // 0x141741c7b: mov r9, r11
    r9 = v4261;

    // 0x141741c7e: shr r9, 0x20
    r9 = t73;

    // 0x141741c82: shr r9, cl
    r9 = t74;

    // 0x141741c85: xor r9, r11
    r9 = t75;

    // 0x141741c88: imul r9, rdx
    r9 = t76;

    // 0x141741c8c: xor r9, r10
    r9 = t77;

    // 0x141741c99: mov r11, rsi
    r11 = v4111;

    // 0x141741c9c: xor r11, rdx
    r11 = t78;

    // 0x141741c9f: imul r11, rdx
    r11 = t79;

    // 0x141741ca3: mov rcx, r11
    rcx = v4319;

    // 0x141741ca6: shr rcx, 0x3c
    rcx = t80;

    // 0x141741caa: mov r14, r11
    r14 = v4319;

    // 0x141741cad: shr r14, 0x20
    r14 = t81;

    // 0x141741cb1: shr r14, cl
    r14 = t82;

    // 0x141741cbe: xor rcx, r9
    rcx = t83;

    // 0x141741cc1: or rcx, rax
    rcx = t84;

    // 0x141741cc4: xor r14, r11
    r14 = t85;

    // 0x141741cc7: imul r14, rdx
    r14 = t86;

    // 0x141741ccb: xor r14, r10
    r14 = t87;

    // 0x141741cd8: xor rax, r14
    rax = t88;

    // 0x141741cdb: imul r8, rdi
    r8 = t89;

    // 0x141741cdf: mov r13, qword ptr [rbp - 8]
    r13 = v2794;

    // 0x141741cf6: sub r9, r8
    r9 = t90;

    // 0x141741cff: or rax, rcx
    rax = t91;

    // 0x141741d02: sete dil
    rdi = t92;

    // 0x141741d10: mov rdx, rsi
    rdx = v4111;

    // 0x141741d13: xor rdx, rax
    rdx = t93;

    // 0x141741d16: imul rdx, rax
    rdx = t94;

    // 0x141741d1a: mov rcx, rdx
    rcx = v4458;

    // 0x141741d1d: shr rcx, 0x3c
    rcx = t95;

    // 0x141741d21: mov r11, rdx
    r11 = v4458;

    // 0x141741d24: shr r11, 0x20
    r11 = t96;

    // 0x141741d28: shr r11, cl
    r11 = t97;

    // 0x141741d2b: xor r11, rdx
    r11 = t98;

    // 0x141741d2e: imul r11, rax
    r11 = t99;

    // 0x141741d32: xor r11, r10
    r11 = t100;

    // 0x141741d39: add r9, r8
    r9 = v4391;

    // 0x141741d3c: mov rax, r11
    rax = v4498;

    // 0x141741d3f: sub rax, r9
    rax = t101;

    // 0x141741d4c: add r10, rax
    r10 = t102;

    // 0x141741d4f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141741d61: mov rdx, rcx
    rdx = v4544;

    // 0x141741d64: mov r11, rcx
    r11 = v4544;

    // 0x141741d67: xor rdx, rax
    rdx = t103;

    // 0x141741d6a: imul rdx, rax
    rdx = t104;

    // 0x141741d6e: mov rcx, rdx
    rcx = v4559;

    // 0x141741d71: shr rcx, 0x3c
    rcx = t105;

    // 0x141741d75: mov r8, rdx
    r8 = v4559;

    // 0x141741d78: shr r8, 0x20
    r8 = t106;

    // 0x141741d7c: shr r8, cl
    r8 = t107;

    // 0x141741d7f: xor r8, rdx
    r8 = t108;

    // 0x141741d8c: mov r15, r11
    r15 = v4550;

    // 0x141741d8f: xor r15, rdx
    r15 = t109;

    // 0x141741d92: imul r15, rdx
    r15 = t110;

    // 0x141741d96: mov rcx, r15
    rcx = v4606;

    // 0x141741d99: shr rcx, 0x3c
    rcx = t111;

    // 0x141741d9d: mov r14, r15
    r14 = v4606;

    // 0x141741da0: shr r14, 0x20
    r14 = t112;

    // 0x141741da4: shr r14, cl
    r14 = t113;

    // 0x141741da7: imul r8, rax
    r8 = t114;

    // 0x141741dab: xor r14, r15
    r14 = t115;

    // 0x141741dae: imul r14, rdx
    r14 = t116;

    // 0x141741db2: xor r14, r8
    r14 = t117;

    // 0x141741dbf: mov rdx, r11
    rdx = v4550;

    // 0x141741dc2: xor rdx, rax
    rdx = t118;

    // 0x141741dc5: imul rdx, rax
    rdx = t119;

    // 0x141741dc9: mov rcx, rdx
    rcx = v4668;

    // 0x141741dcc: shr rcx, 0x3c
    rcx = t120;

    // 0x141741dd0: mov r15, rdx
    r15 = v4668;

    // 0x141741dd3: shr r15, 0x20
    r15 = t121;

    // 0x141741dd7: shr r15, cl
    r15 = t122;

    // 0x141741de4: xor rcx, r14
    rcx = t123;

    // 0x141741de7: xor r15, rdx
    r15 = t124;

    // 0x141741dea: imul r15, rax
    r15 = t125;

    // 0x141741dee: xor r15, r8
    r15 = t126;

    // 0x141741dfb: xor rax, r15
    rax = t127;

    // 0x141741e08: or rax, rcx
    rax = t128;

    // 0x141741e0b: sete al
    rax = t129;

    // 0x141741e1f: mov r14, r11
    r14 = v4550;

    // 0x141741e22: xor r14, rdi
    r14 = t130;

    // 0x141741e25: imul r14, rdi
    r14 = t131;

    // 0x141741e29: mov rcx, r14
    rcx = v4786;

    // 0x141741e2c: shr rcx, 0x3c
    rcx = t132;

    // 0x141741e30: mov r15, r14
    r15 = v4786;

    // 0x141741e33: shr r15, 0x20
    r15 = t133;

    // 0x141741e37: shr r15, cl
    r15 = t134;

    // 0x141741e3a: xor r15, r14
    r15 = t135;

    // 0x141741e3d: imul r15, rdi
    r15 = t136;

    // 0x141741e43: xor r15, r8
    r15 = t137;

    // 0x141741e53: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141741e5b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141741e64: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141741e70: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141741e7c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141741e8b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141741ea4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2870;

    // 0x141741eba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3067;

    // 0x141741ec7: sete cl
    rcx = t138;

    // 0x141741ecf: mov r14, rcx
    r14 = v4957;

    // 0x141741ee0: mov rdx, r11
    rdx = v4550;

    // 0x141741ee3: xor rdx, rax
    rdx = t139;

    // 0x141741ee6: imul rdx, rax
    rdx = t140;

    // 0x141741eea: mov rcx, rdx
    rcx = v4988;

    // 0x141741eed: shr rcx, 0x3c
    rcx = t141;

    // 0x141741ef1: mov r15, rdx
    r15 = v4988;

    // 0x141741ef4: shr r15, 0x20
    r15 = t142;

    // 0x141741ef8: shr r15, cl
    r15 = t143;

    // 0x141741efb: xor r15, rdx
    r15 = t144;

    // 0x141741efe: imul r15, rax
    r15 = t145;

    // 0x141741f02: xor r15, r8
    r15 = t146;

    // 0x141741f05: add r10, r9
    r10 = v4516;

    // 0x141741f08: mov rax, r15
    rax = v5028;

    // 0x141741f0b: sub rax, r10
    rax = t147;

    // 0x141741f0e: mov r9, r10
    r9 = v5035;

    // 0x141741f1f: add r10, rax
    r10 = t148;

    // 0x141741f2c: mov r11, rdi
    r11 = v4949;

    // 0x141741f2f: xor rdi, rdx
    rdi = v5076;

    // 0x141741f36: mov rcx, rdi
    rcx = v5087;

    // 0x141741f3d: mov rax, rdi
    rax = v5087;

    // 0x141741f54: mov r8, r11
    r8 = v5078;

    // 0x141741f57: xor r8, rdi
    r8 = v5123;

    // 0x141741f5e: mov rcx, r8
    rcx = v5134;

    // 0x141741f65: mov rbx, r8
    rbx = v5134;

    // 0x141741f81: mov r13, qword ptr [rbp - 0x10]
    r13 = v2997;

    // 0x141741f88: lea rdx, [r9 + r10]
    rdx = v5053;

    // 0x141741f9a: sub r9, rdx
    r9 = t149;

    // 0x141741fd1: mov rbx, r11
    rbx = v5078;

    // 0x141741fd4: mov rdx, r11
    rdx = v5078;

    // 0x141741fd7: xor rbx, r8
    rbx = v5269;

    // 0x141741fde: mov rcx, rbx
    rcx = v5282;

    // 0x141741fe5: mov r14, rbx
    r14 = v5282;

    // 0x141742014: or rcx, rdi
    rcx = v5249;

    // 0x141742024: mov r8, r11
    r8 = v5078;

    // 0x14174202b: xor r8, rdi
    r8 = v5367;

    // 0x141742032: mov rcx, r8
    rcx = v5389;

    // 0x141742039: mov r14, r8
    r14 = v5389;

    // 0x14174204d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3110;

    // 0x141742051: mov r12, qword ptr [rbp - 0x88]
    r12 = v3787;

    // 0x14174208a: mov r14, rdi
    r14 = v5497;

    // 0x141742097: mov r8, rdx
    r8 = v5273;

    // 0x14174209a: xor r8, rdi
    r8 = v5501;

    // 0x1417420a1: mov rcx, r8
    rcx = v5512;

    // 0x1417420a8: mov r11, r8
    r11 = v5512;

    // 0x1417420b8: mov rdx, r14
    rdx = v5543;

    // 0x1417420d0: mov rax, r11
    rax = v5574;

    // 0x1417420d3: mov r11, qword ptr [rbp - 0x30]
    r11 = v5035;

    // 0x1417420d7: sub rax, r11
    rax = t150;

    // 0x1417420da: sub rax, r10
    rax = v5596;

    // 0x1417420dd: sub rax, r9
    rax = v5604;

    // 0x1417420ea: mov r14, rsi
    r14 = v4111;

    // 0x1417420ed: xor r14, rdi
    r14 = t151;

    // 0x1417420f0: imul r14, rdi
    r14 = t152;

    // 0x1417420f4: mov rcx, r14
    rcx = v5631;

    // 0x1417420f7: shr rcx, 0x3c
    rcx = t153;

    // 0x1417420fb: mov rbx, r14
    rbx = v5631;

    // 0x1417420fe: shr rbx, 0x20
    rbx = t154;

    // 0x141742102: shr rbx, cl
    rbx = t155;

    // 0x14174210f: add r8, rax
    r8 = t156;

    // 0x141742112: xor rbx, r14
    rbx = t157;

    // 0x141742115: imul rbx, rdi
    rbx = t158;

    // 0x141742123: mov r14, rsi
    r14 = v4111;

    // 0x141742126: xor r14, rdi
    r14 = t159;

    // 0x141742129: imul r14, rdi
    r14 = t160;

    // 0x14174212d: mov rcx, r14
    rcx = v5692;

    // 0x141742130: shr rcx, 0x3c
    rcx = t161;

    // 0x141742134: mov rax, r14
    rax = v5692;

    // 0x141742137: shr rax, 0x20
    rax = t162;

    // 0x14174213b: shr rax, cl
    rax = t163;

    // 0x14174213e: xor rax, r14
    rax = t164;

    // 0x141742141: imul rax, rdi
    rax = t165;

    // 0x141742145: xor rax, rbx
    rax = t166;

    // 0x141742152: mov r14, rsi
    r14 = v4111;

    // 0x141742155: xor r14, rdi
    r14 = t167;

    // 0x141742158: imul r14, rdi
    r14 = t168;

    // 0x14174215c: mov rcx, r14
    rcx = v5750;

    // 0x14174215f: shr rcx, 0x3c
    rcx = t169;

    // 0x141742163: mov r12, r14
    r12 = v5750;

    // 0x141742166: shr r12, 0x20
    r12 = t170;

    // 0x14174216a: shr r12, cl
    r12 = t171;

    // 0x141742177: xor rcx, rax
    rcx = t172;

    // 0x14174217a: xor r12, r14
    r12 = t173;

    // 0x14174217d: imul r12, rdi
    r12 = t174;

    // 0x141742181: xor r12, rbx
    r12 = t175;

    // 0x14174218e: xor rax, r12
    rax = t176;

    // 0x141742191: or rax, rcx
    rax = t177;

    // 0x14174219e: mov r14, rsi
    r14 = v4111;

    // 0x1417421a1: xor r14, rdi
    r14 = t178;

    // 0x1417421a4: imul r14, rdi
    r14 = t179;

    // 0x1417421a8: mov rcx, r14
    rcx = v5833;

    // 0x1417421ab: shr rcx, 0x3c
    rcx = t180;

    // 0x1417421af: mov r12, r14
    r12 = v5833;

    // 0x1417421b2: shr r12, 0x20
    r12 = t181;

    // 0x1417421b6: shr r12, cl
    r12 = t182;

    // 0x1417421b9: xor r12, r14
    r12 = t183;

    // 0x1417421bc: imul r12, rdi
    r12 = t184;

    // 0x1417421c0: xor r12, rbx
    r12 = t185;

    // 0x1417421cd: xor rcx, r12
    rcx = t186;

    // 0x1417421d7: or rcx, rax
    rcx = t187;

    // 0x1417421da: sete r12b
    r12 = t188;

    // 0x1417421eb: xor rsi, rdi
    rsi = t189;

    // 0x1417421ee: imul rsi, rdi
    rsi = t190;

    // 0x1417421f2: mov rcx, rsi
    rcx = v5925;

    // 0x1417421f5: shr rcx, 0x3c
    rcx = t191;

    // 0x1417421f9: mov rax, rsi
    rax = v5925;

    // 0x1417421fc: shr rax, 0x20
    rax = t192;

    // 0x141742200: shr rax, cl
    rax = t193;

    // 0x141742203: xor rax, rsi
    rax = t194;

    // 0x141742206: imul rax, rdi
    rax = t195;

    // 0x14174220a: xor rax, rbx
    rax = t196;

    // 0x14174220d: mov rcx, rax
    rcx = v5965;

    // 0x141742210: sub rcx, r11
    rcx = t197;

    // 0x141742213: sub rcx, r10
    rcx = v5974;

    // 0x141742216: sub rcx, r9
    rcx = v5982;

    // 0x141742219: sub rcx, r8
    rcx = v5990;

    // 0x141742226: add rsi, rcx
    rsi = t198;

    // 0x141742229: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4850;

    // 0x14174222d: mov r14, qword ptr [rbp - 0x38]
    r14 = v5193;

    // 0x141742231: add r14, rdi
    r14 = t199;

    // 0x141742234: add r14, r9
    r14 = v6020;

    // 0x141742237: add r14, r8
    r14 = v6028;

    // 0x14174223e: add r14, rsi
    r14 = v6036;

    // 0x14174224f: mov r8, qword ptr [rbp - 0x40]
    r8 = v4932;

    // 0x141742253: sub rcx, r8
    rcx = v6058;

    // 0x141742263: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4399;

    // 0x14174226b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4863;

    // 0x14174226f: sub r9, r8
    r9 = v6091;

    // 0x14174227a: sub r9, rdx
    r9 = v6093;

    // 0x141742281: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4889;

    // 0x141742285: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4498;

    // 0x141742289: sub rdx, rcx
    rdx = t200;

    // 0x141742296: add r11, rdx
    r11 = t201;

    // 0x141742299: mov r8, qword ptr [rbp - 0x80]
    r8 = v4733;

    // 0x1417422a1: sub r15, r11
    r15 = v5028;

    // 0x1417422ae: add rbx, r15
    rbx = t202;

    // 0x1417422b1: mov r9, qword ptr [rbp - 0x20]
    r9 = v4957;

    // 0x1417422b9: add r11, rcx
    r11 = v6133;

    // 0x1417422bc: mov rcx, r11
    rcx = v6185;

    // 0x1417422c2: mov rdx, rcx
    rdx = v6195;

    // 0x1417422c5: sub rdx, rbx
    rdx = v6203;

    // 0x1417422c8: mov r13, rbx
    r13 = v6181;

    // 0x1417422d8: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5216;

    // 0x1417422ea: sub rcx, r13
    rcx = v6231;

    // 0x1417422ed: sub rcx, r15
    rcx = v6250;

    // 0x1417422f0: mov rdi, r15
    rdi = v6227;

    // 0x141742304: mov r15, qword ptr [rbp - 0x18]
    r15 = v5543;

    // 0x141742310: sub rax, r11
    rax = t203;

    // 0x141742313: sub rax, r13
    rax = v6306;

    // 0x141742316: sub rax, rdi
    rax = v6314;

    // 0x141742319: sub rax, rdx
    rax = v6322;

    // 0x141742326: add rcx, rax
    rcx = t204;

    // 0x14174232d: mov r10, r8
    r10 = v6155;

    // 0x141742330: or r10, rsi
    r10 = v6085;

    // 0x14174233d: imul rax, qword ptr [rbp - 0x98]
    rax = t205;

    // 0x14174234f: add rdx, rax
    rdx = t206;

    // 0x141742364: lea rsi, [rcx + r14]
    rsi = t207;

    // 0x141742368: add rsi, 0x24cc3
    rsi = t208;

    // 0x141742373: sub rax, rdx
    rax = v6370;

    // 0x141742380: add rdx, rax
    rdx = t209;

    // 0x14174238e: sub rax, rdx
    rax = v6422;

    // 0x14174239b: add rsi, rax
    rsi = t210;

    // 0x14174239e: mov rdx, r9
    rdx = v6179;

    // 0x1417423ac: sub rax, rsi
    rax = v6455;

    // 0x1417423af: add rcx, rax
    rcx = t211;

    // 0x1417423b2: mov r14, rbx
    r14 = v6225;

    // 0x1417423c0: sub rax, rcx
    rax = v6490;

    // 0x1417423cd: add r13, rax
    r13 = t212;

    // 0x1417423d4: sub rax, r13
    rax = v6523;

    // 0x1417423e1: add rbx, rax
    rbx = t213;

    // 0x1417423e4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2956;

    // 0x1417423e8: or rdi, r12
    rdi = v6563;

    // 0x1417423f5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4915;

    // 0x1417423fc: imul r8, rsi
    r8 = t214;

    // 0x141742400: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5078;

    // 0x141742404: sub rsi, rcx
    rsi = v6574;

    // 0x141742407: mov r9, r14
    r9 = v6506;

    // 0x14174240a: or r9, rdx
    r9 = v6473;

    // 0x14174240d: mov rax, rdx
    rax = v6473;

    // 0x141742410: or r9, r10
    r9 = v6361;

    // 0x141742417: sub r8, rcx
    r8 = v6576;

    // 0x14174241a: sub r8, r9
    r8 = v6612;

    // 0x141742421: sub rsi, r9
    rsi = v6582;

    // 0x141742424: sub rsi, r8
    rsi = v6632;

    // 0x14174242b: mov rdx, qword ptr [rbp - 8]
    rdx = v6340;

    // 0x14174243f: mov rbx, r12
    rbx = v5909;

    // 0x141742442: or rbx, r14
    rbx = v6506;

    // 0x141742445: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4733;

    // 0x141742449: or rdx, rax
    rdx = v6599;

    // 0x14174244c: or rdx, rbx
    rdx = v6686;

    // 0x14174244f: or rdx, r15
    rdx = v6289;

    // 0x141742457: add rdx, qword ptr [rbp - 0x40]
    rdx = v6101;

    // 0x14174245b: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x141742462: mov rax, qword ptr [rbp - 0x10]
    rax = v6403;

    // 0x14174246f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5484;

    // 0x141742476: or rcx, qword ptr [rbp - 0xc8]
    rcx = v5345;

    // 0x14174247d: or rdi, qword ptr [rbp - 0xd8]
    rdi = v6565;

    // 0x141742484: or rdi, rcx
    rdi = v6763;

    // 0x141742491: imul rdx, rdi
    rdx = v6777;

    // 0x1417424a2: imul rcx, qword ptr [rbp - 0xf0]
    rcx = v4876;

    // 0x1417424b9: imul rcx, rdi
    rcx = v6808;

    // 0x1417424ca: imul rdx, qword ptr [rbp - 0xf8]
    rdx = v4902;

    // 0x1417424da: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3045;

    // 0x1417424de: mov r14, qword ptr [rbp - 0x88]
    r14 = v3787;

    // 0x1417424fa: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4550;

    // 0x141742501: mov rax, r10
    rax = v6868;

    // 0x141742504: xor rax, rcx
    rax = t215;

    // 0x141742507: imul rax, rcx
    rax = t216;

    // 0x14174250b: mov rcx, rax
    rcx = v6879;

    // 0x14174250e: shr rcx, 0x3c
    rcx = t217;

    // 0x141742512: mov rdx, rax
    rdx = v6879;

    // 0x141742515: shr rdx, 0x20
    rdx = t218;

    // 0x141742519: shr rdx, cl
    rdx = t219;

    // 0x14174251c: xor rdx, rax
    rdx = t220;

    // 0x141742529: xor r10, r15
    r10 = t221;

    // 0x14174252c: imul r10, r15
    r10 = t222;

    // 0x141742530: mov rcx, r10
    rcx = v6924;

    // 0x141742533: shr rcx, 0x3c
    rcx = t223;

    // 0x141742537: mov rax, r10
    rax = v6924;

    // 0x14174253a: shr rax, 0x20
    rax = t224;

    // 0x14174253e: shr rax, cl
    rax = t225;

    // 0x14174254b: imul rdx, rcx
    rdx = t226;

    // 0x14174254f: xor rax, r10
    rax = t227;

    // 0x141742552: imul rax, r15
    rax = t228;

    // 0x141742556: xor rax, rdx
    rax = t229;

    // 0x141742563: xor rcx, rax
    rcx = t230;

    // 0x141742566: sub rcx, r14
    rcx = t231;

    // 0x141742569: sub rcx, rdi
    rcx = v6986;

    // 0x141742576: add rax, rcx
    rax = t232;

    // 0x14174257e: or rbx, qword ptr [rbp - 0x18]
    rbx = v5543;

    // 0x141742582: lea rcx, [rdi + r14]
    rcx = v6841;

    // 0x141742586: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6843;

    // 0x14174258a: sub rdx, rdi
    rdx = v7025;

    // 0x14174258d: add rcx, rax
    rcx = v7023;

    // 0x141742590: sub rdx, rax
    rdx = v7027;

    // 0x141742597: add rdx, rcx
    rdx = v7035;

    // 0x1417425a2: mov rax, qword ptr [rbp - 0x28]
    rax = v5078;

    // 0x1417425a6: add rax, r9
    rax = v6608;

    // 0x1417425a9: add rax, r8
    rax = v6628;

    // 0x1417425ac: add rsi, rax
    rsi = v7084;

    // 0x1417425b7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4850;

    // 0x1417425be: add r11, qword ptr [rbp - 0x50]
    r11 = v7113;

    // 0x1417425c2: add r11, qword ptr [rbp - 0x38]
    r11 = v7121;

    // 0x1417425c6: add r11, qword ptr [rbp - 0x30]
    r11 = v7129;

    // 0x1417425d7: add rax, qword ptr [rbp - 8]
    rax = v7147;

    // 0x14174262d: imul rax, qword ptr [rbp - 0x98]
    rax = t233;

    // 0x141742635: add rax, qword ptr [rbp - 0x78]
    rax = t234;

    // 0x141742639: add rax, qword ptr [rbp - 0x48]
    rax = v7235;

    // 0x14174263d: add rax, qword ptr [rbp - 0xb0]
    rax = v7243;

    // 0x141742644: add rax, qword ptr [rbp - 0xa8]
    rax = v7251;

    // 0x14174264b: add rax, qword ptr [rbp - 0xa0]
    rax = v7259;

    // 0x141742652: add rax, r13
    rax = v7267;

    // 0x141742655: add rax, qword ptr [rbp - 0x58]
    rax = v7275;

    // 0x141742663: add rcx, rax
    rcx = t235;

    // 0x141742666: add rcx, qword ptr [rbp - 0x10]
    rcx = t236;

    // 0x141742671: pop rbp
    rbp = v2057;

    // 0x14043c001: mov rsp, r12
    rsp = v6728;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6720;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6793;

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
    r9 = v6824;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7092;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043c011: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x1404891ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14101fc47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14101fc58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417417f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141741826: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf6ee706d30f2f05a;

    // 0x14174185a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t321;
    *(uint8_t*)0x7fff001fee0e = t322;
    *(uint8_t*)0x7fff001fee0d = t323;
    *(uint8_t*)0x7fff001fee0c = t324;
    *(uint8_t*)0x7fff001fee0b = t325;
    *(uint8_t*)0x7fff001fee0a = t326;
    *(uint8_t*)0x7fff001fee09 = t327;
    *(uint64_t*)0x7fff001fee08 = v2870;

    // 0x1417418a3: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xed762fc93223c74f;

    // 0x1417418a9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2956;

    // 0x1417418b9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x1417418bd: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xed762fc93223c750;

    // 0x1417418c3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2997;

    // 0x1417418fc: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t328;
    *(uint8_t*)0x7fff001fee16 = t329;
    *(uint8_t*)0x7fff001fee15 = t330;
    *(uint8_t*)0x7fff001fee14 = t331;
    *(uint8_t*)0x7fff001fee13 = t332;
    *(uint8_t*)0x7fff001fee12 = t333;
    *(uint8_t*)0x7fff001fee11 = t334;
    *(uint64_t*)0x7fff001fee10 = v3067;

    // 0x14174191a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3110;

    // 0x141741923: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141741933: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3045;

    // 0x1417419a0: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417419a9: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417419e4: cmp r14, r13
    *(bytes<0>*)<sym> = v3191;

    // 0x1417419eb: cmp rsi, r13
    *(bytes<0>*)<sym> = v3233;

    // 0x141741a4d: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141741a56: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141741a69: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141741a73: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141741ad9: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x28;
    *(uint8_t*)0x7fff001fedae = 0xf9;
    *(uint8_t*)0x7fff001fedad = 0xc9;
    *(uint8_t*)0x7fff001fedac = 0xa;
    *(uint8_t*)0x7fff001fedab = 0xc6;
    *(uint8_t*)0x7fff001fedaa = 0xc2;
    *(uint8_t*)0x7fff001feda9 = 0xce;
    *(uint64_t*)0x7fff001feda8 = v3787;

    // 0x141741bdd: cmp rdx, rax
    *(bytes<0>*)<sym> = t335;

    // 0x141741c13: and edi, r10d
    *(bytes<0>*)<sym> = t336;

    // 0x141741c16: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t337;
    *(uint8_t*)0x7fff001fed9e = t338;
    *(uint8_t*)0x7fff001fed9d = t339;
    *(uint8_t*)0x7fff001fed9c = t340;
    *(uint8_t*)0x7fff001fed9b = t341;
    *(uint8_t*)0x7fff001fed9a = t342;
    *(uint8_t*)0x7fff001fed99 = t343;
    *(uint64_t*)0x7fff001fed98 = v4154;

    // 0x141741ce8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4399;

    // 0x141741d35: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t344;
    *(uint8_t*)0x7fff001fede6 = t345;
    *(uint8_t*)0x7fff001fede5 = t346;
    *(uint8_t*)0x7fff001fede4 = t347;
    *(uint8_t*)0x7fff001fede3 = t348;
    *(uint8_t*)0x7fff001fede2 = t349;
    *(uint8_t*)0x7fff001fede1 = t350;
    *(uint64_t*)0x7fff001fede0 = v4498;

    // 0x141741e00: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4733;

    // 0x141741e18: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t351;
    *(uint8_t*)0x7fff001fed4e = t352;
    *(uint8_t*)0x7fff001fed4d = t353;
    *(uint8_t*)0x7fff001fed4c = t354;
    *(uint8_t*)0x7fff001fed4b = t355;
    *(uint8_t*)0x7fff001fed4a = t356;
    *(uint8_t*)0x7fff001fed49 = t357;
    *(uint64_t*)0x7fff001fed48 = v4550;

    // 0x141741e50: cmp r15, rax
    *(bytes<0>*)<sym> = t358;

    // 0x141741e57: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x18;
    *(uint8_t*)0x7fff001fedc6 = 0x2c;
    *(uint8_t*)0x7fff001fedc5 = 0xc1;
    *(uint8_t*)0x7fff001fedc4 = 0xd;
    *(uint8_t*)0x7fff001fedc3 = 0xea;
    *(uint8_t*)0x7fff001fedc2 = 0x9b;
    *(uint8_t*)0x7fff001fedc1 = 0x54;
    *(uint64_t*)0x7fff001fedc0 = v4850;

    // 0x141741e60: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t359;
    *(uint8_t*)0x7fff001fedd6 = t360;
    *(uint8_t*)0x7fff001fedd5 = t361;
    *(uint8_t*)0x7fff001fedd4 = t362;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v4863;

    // 0x141741e69: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t366;
    *(uint8_t*)0x7fff001fed46 = t367;
    *(uint8_t*)0x7fff001fed45 = t368;
    *(uint8_t*)0x7fff001fed44 = t369;
    *(uint8_t*)0x7fff001fed43 = t370;
    *(uint8_t*)0x7fff001fed42 = t371;
    *(uint8_t*)0x7fff001fed41 = t372;
    *(uint64_t*)0x7fff001fed40 = v4876;

    // 0x141741e78: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4889;

    // 0x141741e84: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t373;
    *(uint8_t*)0x7fff001fed3e = t374;
    *(uint8_t*)0x7fff001fed3d = t375;
    *(uint8_t*)0x7fff001fed3c = t376;
    *(uint8_t*)0x7fff001fed3b = t377;
    *(uint8_t*)0x7fff001fed3a = t378;
    *(uint8_t*)0x7fff001fed39 = t379;
    *(uint64_t*)0x7fff001fed38 = v4902;

    // 0x141741e93: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t380;
    *(uint8_t*)0x7fff001fed56 = t381;
    *(uint8_t*)0x7fff001fed55 = t382;
    *(uint8_t*)0x7fff001fed54 = t383;
    *(uint8_t*)0x7fff001fed53 = t384;
    *(uint8_t*)0x7fff001fed52 = t385;
    *(uint8_t*)0x7fff001fed51 = t386;
    *(uint64_t*)0x7fff001fed50 = v4915;

    // 0x141741eac: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4932;

    // 0x141741ed2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4957;

    // 0x141741f11: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t387;
    *(uint8_t*)0x7fff001fee06 = t388;
    *(uint8_t*)0x7fff001fee05 = t389;
    *(uint8_t*)0x7fff001fee04 = t390;
    *(uint8_t*)0x7fff001fee03 = t391;
    *(uint8_t*)0x7fff001fee02 = t392;
    *(uint8_t*)0x7fff001fee01 = t393;
    *(uint64_t*)0x7fff001fee00 = v5035;

    // 0x141741f8c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t394;
    *(uint8_t*)0x7fff001fedfe = t395;
    *(uint8_t*)0x7fff001fedfd = t396;
    *(uint8_t*)0x7fff001fedfc = t397;
    *(uint8_t*)0x7fff001fedfb = t398;
    *(uint8_t*)0x7fff001fedfa = t399;
    *(uint8_t*)0x7fff001fedf9 = t400;
    *(uint64_t*)0x7fff001fedf8 = v5193;

    // 0x141741fa0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5216;

    // 0x141741fc0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5256;

    // 0x14174200d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5345;

    // 0x141742027: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5078;

    // 0x141742058: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x28;
    *(uint8_t*)0x7fff001ff00e = 0xf9;
    *(uint8_t*)0x7fff001ff00d = 0xc9;
    *(uint8_t*)0x7fff001ff00c = 0xa;
    *(uint8_t*)0x7fff001ff00b = 0xc6;
    *(uint8_t*)0x7fff001ff00a = 0xc2;
    *(uint8_t*)0x7fff001ff009 = 0xce;
    *(uint64_t*)0x7fff001ff008 = v5422;

    // 0x141742078: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14174207f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5484;

    // 0x1417420bb: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x1417420c9: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x3b;
    *(uint8_t*)0x7fff001fed66 = 0x71;
    *(uint8_t*)0x7fff001fed65 = 0x2e;
    *(uint8_t*)0x7fff001fed64 = 0x20;
    *(uint8_t*)0x7fff001fed63 = 0xab;
    *(uint8_t*)0x7fff001fed62 = 0xd7;
    *(uint8_t*)0x7fff001fed61 = 0x39;
    *(uint64_t*)0x7fff001fed60 = v5574;

    // 0x141742276: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6101;

    // 0x14174227d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t401;
    *(uint8_t*)0x7fff001fedd6 = t402;
    *(uint8_t*)0x7fff001fedd5 = t403;
    *(uint8_t*)0x7fff001fedd4 = t404;
    *(uint8_t*)0x7fff001fedd3 = t405;
    *(uint8_t*)0x7fff001fedd2 = t406;
    *(uint8_t*)0x7fff001fedd1 = t407;
    *(uint64_t*)0x7fff001fedd0 = v6114;

    // 0x1417422e6: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6213;

    // 0x1417422f3: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6227;

    // 0x14174230c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6291;

    // 0x141742329: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t408;
    *(uint8_t*)0x7fff001fee2e = t409;
    *(uint8_t*)0x7fff001fee2d = t410;
    *(uint8_t*)0x7fff001fee2c = t411;
    *(uint8_t*)0x7fff001fee2b = t412;
    *(uint8_t*)0x7fff001fee2a = t413;
    *(uint8_t*)0x7fff001fee29 = t414;
    *(uint64_t*)0x7fff001fee28 = v6340;

    // 0x141742356: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6384;

    // 0x14174236f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
    *(uint64_t*)0x7fff001fee20 = v6403;

    // 0x141742387: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6440;

    // 0x1417423a5: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6475;

    // 0x1417423b9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6508;

    // 0x141742433: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6654;

    // 0x14174243b: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6669;

    // 0x141742466: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v6730;

    // 0x14174246a: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6720;

    // 0x1417424aa: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v6793;

    // 0x1417424d2: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v6824;

    // 0x1417424e8: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xd7;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x36;
    *(uint8_t*)0x7fff001fedcc = 0xf5;
    *(uint8_t*)0x7fff001fedcb = 0x39;
    *(uint8_t*)0x7fff001fedca = 0x3d;
    *(uint8_t*)0x7fff001fedc9 = 0x31;
    *(uint64_t*)0x7fff001fedc8 = v6843;

    // 0x14174259a: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x28;
    *(uint8_t*)0x7fff001fef36 = 0xf9;
    *(uint8_t*)0x7fff001fef35 = 0xc9;
    *(uint8_t*)0x7fff001fef34 = 0xa;
    *(uint8_t*)0x7fff001fef33 = 0xc6;
    *(uint8_t*)0x7fff001fef32 = 0xc2;
    *(uint8_t*)0x7fff001fef31 = 0xce;
    *(uint64_t*)0x7fff001fef30 = v7055;

    // 0x1417425af: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7092;

    // 0x1417425db: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0xfd;
    *(uint64_t*)0x7fff001fefd8 = v7155;

    // 0x1417425ed: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xb0;
    *(uint8_t*)0x7fff001fefe6 = 0x9b;
    *(uint8_t*)0x7fff001fefe5 = 0x6d;
    *(uint8_t*)0x7fff001fefe4 = 0x7;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0xbc;
    *(uint8_t*)0x7fff001fefe1 = 0x8d;
    *(uint64_t*)0x7fff001fefe0 = v7174;

    // 0x1417425ff: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x6d;
    *(uint8_t*)0x7fff001fefee = 0xe;
    *(uint8_t*)0x7fff001fefed = 0xdb;
    *(uint8_t*)0x7fff001fefec = 0x8e;
    *(uint8_t*)0x7fff001fefeb = 0x39;
    *(uint8_t*)0x7fff001fefea = 0x5a;
    *(uint8_t*)0x7fff001fefe9 = 0x1;
    *(uint64_t*)0x7fff001fefe8 = v7187;

    // 0x14174261b: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x58;
    *(uint8_t*)0x7fff001feff6 = 0xae;
    *(uint8_t*)0x7fff001feff5 = 0xbb;
    *(uint8_t*)0x7fff001feff4 = 0x64;
    *(uint8_t*)0x7fff001feff3 = 0xe3;
    *(uint8_t*)0x7fff001feff2 = 0x75;
    *(uint8_t*)0x7fff001feff1 = 0x65;
    *(uint64_t*)0x7fff001feff0 = v7210;

    // 0x14043c004: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x14043c009;

    // 0x14043c011: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x14043c015;

    // 0x28f9c90ac6c2e68a: add byte ptr [rax], al
    *(uint8_t*)0x28f9c90ac6c2cec6 = 0x92;
```
