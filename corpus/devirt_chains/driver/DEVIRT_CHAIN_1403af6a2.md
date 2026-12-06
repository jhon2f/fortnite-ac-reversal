# Devirtualized pseudocode — chain driver_1403af6a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403af6a2` |
| seed | `0x98ddfa2027d6be48` |
| insns_emulated | `3463` |
| expected_insns | `1066` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25806` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 5986 |
| stmts after lifting | 2500 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 721 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.84 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25808
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3327 + v3308)
    t3 = (v3348 + v3308)
    t4 = (v4282 ^ v4280)
    t5 = (v4286 * v4280)
    t6 = (v4297 >> 0x3c)
    t7 = (v4306 >> 0x20)
    t8 = (v4308 >> (zext<64>(extract<7:0>(v4299)) & 0x3f))
    t9 = (v4315 ^ v4293)
   t10 = (v4332 * v4280)
   t11 = (v4345 ^ v4343)
   t12 = (v4349 * v4343)
   t13 = (v4360 >> 0x3c)
   t14 = (v4369 >> 0x20)
   t15 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t16 = (v4378 ^ v4356)
   t17 = (v4385 * v4343)
   t18 = (v4339 ^ v4392)
   t19 = (v4405 ^ v4403)
   t20 = (v4407 * v4403)
   t21 = (v4418 >> 0x3c)
   t22 = (v4427 >> 0x20)
   t23 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t24 = (v4443 + v4396)
   t25 = (v4436 ^ v4414)
   t26 = (v4453 * v4403)
   t27 = (v4460 ^ v4392)
   t28 = (v4473 ^ v4471)
   t29 = (v4486 * v4471)
   t30 = (v4497 >> 0x3c)
   t31 = (v4506 >> 0x20)
   t32 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t33 = (v4522 ^ v4464)
   t34 = (v4515 ^ v4493)
   t35 = (v4531 * v4471)
   t36 = (v4538 ^ v4392)
   t37 = (v4549 ^ v4542)
   t38 = (v4551 | v4524)
   t39 = concat(0x0, ((v4593 == 1) ? 0x1 : 0x0))
   t40 = (v4599 ^ v4597)
   t41 = (v4601 * v4597)
   t42 = (v4612 >> 0x3c)
   t43 = (v4621 >> 0x20)
   t44 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t45 = (v4630 ^ v4608)
   t46 = (v4771 * v4597)
   t47 = (v4778 ^ v4392)
   t48 = concat(0x0, ((v4804 == 1) ? 0x1 : 0x0))
   t49 = (v4814 ^ v4810)
   t50 = (v4816 * v4810)
   t51 = (v4827 >> 0x3c)
   t52 = (v4836 >> 0x20)
   t53 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t54 = zext<?>(v4852)
   t55 = (v4845 ^ v4823)
   t56 = (v4873 * v4810)
   t57 = (v4886 ^ v4884)
   t58 = (v4890 * v4884)
   t59 = (v4901 >> 0x3c)
   t60 = (v4910 >> 0x20)
   t61 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
   t62 = (v4919 ^ v4897)
   t63 = (v4926 * v4884)
   t64 = (v4933 ^ v4880)
   t65 = (v4944 ^ v4937)
   t66 = (v4812 ^ v4953)
   t67 = (v4955 * v4953)
   t68 = (v4966 >> 0x3c)
   t69 = (v4975 >> 0x20)
   t70 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t71 = (v4984 ^ v4962)
   t72 = (v4991 * v4953)
   t73 = (v4998 ^ v4880)
   t74 = (v5011 ^ v5009)
   t75 = (v5026 * v5009)
   t76 = (v5037 >> 0x3c)
   t77 = (v5046 >> 0x20)
   t78 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t79 = (v5062 ^ v5002)
   t80 = (v5064 | v4946)
   t81 = (v5055 ^ v5033)
   t82 = (v5078 * v5009)
   t83 = (v5085 ^ v4880)
   t84 = (v5096 ^ v5089)
   t85 = (v4445 * v4860)
   t86 = (v5144 - v5105)
   t87 = (v5098 | v5071)
   t88 = concat(0x0, ((v5170 == 1) ? 0x1 : 0x0))
   t89 = (v5182 ^ v5180)
   t90 = (v5184 * v5180)
   t91 = (v5195 >> 0x3c)
   t92 = (v5204 >> 0x20)
   t93 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
   t94 = zext<?>(v5226)
   t95 = (v5213 ^ v5191)
   t96 = (v5245 * v5180)
   t97 = (v5252 ^ v4880)
   t98 = (v5154 + v5105)
   t99 = (v5256 - v5263)
  t100 = (v5279 + v5271)
  t101 = (v5281 * v5227)
  t102 = (v5289 + v5263)
  t103 = (v5536 - v5301)
  t104 = (v5776 - v5538)
  t105 = (v5860 + v5799)
  t106 = (v6055 - v6047)
  t107 = (v6347 - v5538)
  t108 = (v6381 + v6373)
  t109 = (v6047 + v4648)
  t110 = (v6504 * v6506)
  t111 = (v6512 | v5126)
  t112 = (v6471 - v6508)
  t113 = (v6521 * v6514)
  t114 = (v6506 - v6508)
  t115 = (v6546 - v6529)
  t116 = (v6508 + v6489)
  t117 = (v6562 + v6529)
  t118 = (v6672 | v6502)
  t119 = (v6692 * v6664)
  t120 = (v6645 + v6694)
  t121 = (v6127 - v6698)
  t122 = (v6706 + v6662)
  t123 = (v6664 - v6694)
  t124 = (v6768 + v6760)
  t125 = zext<?>(v6805)
  t126 = zext<?>(v6813)
  t127 = concat(extract<63:8>(v6806), 0x76)
  t128 = concat(extract<63:8>(v6694), ((v5170 == 0) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v6694), (((v5170 == 0) ? 0x1 : 0x0) & 0x76))
  t130 = (v6855 - v6853)
  t131 = zext<?>(v6866)
  t132 = (v6857 * v6869)
  t133 = (v6887 + v6853)
  t134 = zext<?>(v6921)
  t135 = (v6954 >> 0x1f)
  t136 = zext<?>(v6963)
  t137 = zext<?>(v6966)
  t138 = concat(0x0, (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((~(v7000) & ~(v7004)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v7008)
  t141 = zext<?>(v7019)
  t142 = zext<?>(v7027)
  t143 = zext<?>(v7036)
  t144 = zext<?>(v7045)
  t145 = (v7037 << 0x1f)
  t146 = (v7067 >> 0x3e)
  t147 = concat(0x0, extract<7:0>(v7069))
  t148 = concat(0x0, (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7104)
  t150 = concat(extract<63:8>(v7105), ((v7118 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, ((((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, (((((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)) | (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v7105), (((~(v7138) & ~(v7142)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7146)
  t155 = zext<?>(v7155)
  t156 = concat(extract<63:8>(v7020), ((v7169 == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (extract<7:0>(v7069) + (((((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)) | (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))))
  t158 = concat(0x0, ((((~(v7000) & ~(v7004)) == 1) ? 0x1 : 0x0) & ((v7169 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v7000) & ~(v7004)) == 1) ? 0x1 : 0x0) & ((v7169 == 1) ? 0x1 : 0x0)) | (((~(v7138) & ~(v7142)) == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, ((((((~(v7000) & ~(v7004)) == 1) ? 0x1 : 0x0) & ((v7169 == 1) ? 0x1 : 0x0)) | (((~(v7138) & ~(v7142)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7069)))
  t161 = concat(0x0, ((extract<7:0>(v7069) + (((((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)) | (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))) - ((((((~(v7000) & ~(v7004)) == 1) ? 0x1 : 0x0) & ((v7169 == 1) ? 0x1 : 0x0)) | (((~(v7138) & ~(v7142)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7069))))
  t162 = (v7219 & v7060)
  t163 = zext<?>(v7229)
  t164 = (v7230 << 0x3e)
  t165 = (v7221 | v7232)
  t166 = (v7246 - v6803)
  t167 = (v7248 * v7256)
  t168 = -(v6803)
  t169 = (v7262 - v7258)
  t170 = (v6803 + v7284)
  t171 = -(v7284)
  t172 = (v7331 - v7333)
  t173 = concat(extract<63:8>(v7020), 0x1)
  t174 = (0x1f36b + (v7361 + v7363))
  t175 = (v7464 + v7333)
  t176 = (v7487 - v7239)
  t177 = (v7489 * v6869)
  t178 = (v7497 + v7239)
  t179 = (v7540 | v7547)
  t180 = (v7567 * v7556)
  t181 = (v7575 + v7565)
  t182 = (v7609 - v7602)
  t183 = (v7611 + v7619)
  t184 = (v7629 * v7621)
  t185 = (v7602 + v7631)
  t186 = (v7643 - v7635)
  t187 = (v7645 + v7619)
  t188 = (v7621 - v7631)
  t189 = (v7689 + v7681)
  t190 = (v7556 * v3350)
  t191 = (v7722 + v6481)
  t192 = (v7745 - v7747)
  t193 = (v7757 + v7747)
  t194 = (v7780 - v7782)
  t195 = (v7792 + v7782)
  t196 = (v7843 & 0xffffffffffffff00)
  t197 = (v7852 | v7845)
  t198 = (v7841 - v7854)
  t199 = (v7869 * v7547)
  t200 = (v7877 * v7547)
  t201 = (v7871 * v7861)
  t202 = -(v7854)
  t203 = (v7891 - v7883)
  t204 = (v7899 * v6514)
  t205 = (v7854 + v7883)
  t206 = (v7861 - v7883)
  t207 = (v7911 + v7907)
  t208 = (v7935 - v7907)
  t209 = (v8129 + v7879)
  t210 = (v7879 - v8139)
  t211 = (v8151 + v8143)
  t212 = (v8153 * v5227)
  t213 = (v8143 - v8161)
  t214 = (v8173 + v8165)
  t215 = (v8187 + v8195)
  t216 = (v7873 + v8088)
  t217 = (v8209 + v8139)
  t218 = (v8217 + v8161)
  t219 = (v8249 + v8241)
  t220 = (v8251 + v7365)
  t221 = (v8433 * v8431)
  t222 = (v8439 >> 0x20)
  t223 = (v8448 >> 0x3c)
  t224 = (v8441 >> (zext<64>(extract<7:0>(v8450)) & 0x3f))
  t225 = (v8457 ^ v8435)
  t226 = (v8466 * v8431)
  t227 = (v8473 ^ v8427)
  t228 = (v8429 << 0x30)
  t229 = (v8484 | v8323)
  t230 = (v8498 * v8477)
  t231 = -(v8500)
  t232 = (v8516 * v8477)
  t233 = (v8522 ^ v8427)
  t234 = (v8524 ^ v8518)
  t235 = (v8538 * v8477)
  t236 = (v8544 - v8540)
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
  t321 = extract<63:56>(v3329)
  t322 = extract<55:48>(v3329)
  t323 = extract<47:40>(v3329)
  t324 = extract<39:32>(v3329)
  t325 = extract<31:24>(v3329)
  t326 = extract<23:16>(v3329)
  t327 = extract<15:8>(v3329)
  t328 = extract<63:56>(v3350)
  t329 = extract<55:48>(v3350)
  t330 = extract<47:40>(v3350)
  t331 = extract<39:32>(v3350)
  t332 = extract<31:24>(v3350)
  t333 = extract<23:16>(v3350)
  t334 = extract<15:8>(v3350)
  t335 = extract<63:56>(v4347)
  t336 = extract<55:48>(v4347)
  t337 = extract<47:40>(v4347)
  t338 = extract<39:32>(v4347)
  t339 = extract<31:24>(v4347)
  t340 = extract<23:16>(v4347)
  t341 = extract<15:8>(v4347)
  t342 = extract<63:56>(v4661)
  t343 = extract<55:48>(v4661)
  t344 = extract<47:40>(v4661)
  t345 = extract<39:32>(v4661)
  t346 = extract<31:24>(v4661)
  t347 = extract<23:16>(v4661)
  t348 = extract<15:8>(v4661)
  t349 = extract<63:56>(v4687)
  t350 = extract<55:48>(v4687)
  t351 = extract<47:40>(v4687)
  t352 = extract<39:32>(v4687)
  t353 = extract<31:24>(v4687)
  t354 = extract<23:16>(v4687)
  t355 = extract<15:8>(v4687)
  t356 = extract<63:56>(v4702)
  t357 = extract<55:48>(v4702)
  t358 = extract<47:40>(v4702)
  t359 = extract<39:32>(v4702)
  t360 = extract<31:24>(v4702)
  t361 = extract<23:16>(v4702)
  t362 = extract<15:8>(v4702)
  t363 = extract<63:56>(v4715)
  t364 = extract<55:48>(v4715)
  t365 = extract<47:40>(v4715)
  t366 = extract<39:32>(v4715)
  t367 = extract<31:24>(v4715)
  t368 = extract<23:16>(v4715)
  t369 = extract<15:8>(v4715)
  t370 = extract<63:56>(v4728)
  t371 = extract<55:48>(v4728)
  t372 = extract<47:40>(v4728)
  t373 = extract<39:32>(v4728)
  t374 = extract<31:24>(v4728)
  t375 = extract<23:16>(v4728)
  t376 = extract<15:8>(v4728)
  t377 = extract<63:56>(v4741)
  t378 = extract<55:48>(v4741)
  t379 = extract<47:40>(v4741)
  t380 = extract<39:32>(v4741)
  t381 = extract<31:24>(v4741)
  t382 = extract<23:16>(v4741)
  t383 = extract<15:8>(v4741)
  t384 = (v4782 - v4789)
  t385 = (extract<31:0>(v4808) & extract<31:0>(v4595))
  t386 = extract<63:56>(v4853)
  t387 = extract<55:48>(v4853)
  t388 = extract<47:40>(v4853)
  t389 = extract<39:32>(v4853)
  t390 = extract<31:24>(v4852)
  t391 = extract<23:16>(v4852)
  t392 = extract<15:8>(v4852)
  t393 = extract<63:56>(v4888)
  t394 = extract<55:48>(v4888)
  t395 = extract<47:40>(v4888)
  t396 = extract<39:32>(v4888)
  t397 = extract<31:24>(v4888)
  t398 = extract<23:16>(v4888)
  t399 = extract<15:8>(v4888)
  t400 = ((v5170 == 0) ? 0x1 : 0x0)
  t401 = (extract<31:0>(v5174) & 0x1)
  t402 = extract<63:56>(v5227)
  t403 = extract<55:48>(v5227)
  t404 = extract<47:40>(v5227)
  t405 = extract<39:32>(v5227)
  t406 = extract<31:24>(v5226)
  t407 = extract<23:16>(v5226)
  t408 = extract<15:8>(v5226)
  t409 = extract<63:56>(v5538)
  t410 = extract<55:48>(v5538)
  t411 = extract<47:40>(v5538)
  t412 = extract<39:32>(v5538)
  t413 = extract<31:24>(v5538)
  t414 = extract<23:16>(v5538)
  t415 = extract<15:8>(v5538)
  t416 = extract<63:56>(v6452)
  t417 = extract<55:48>(v6452)
  t418 = extract<47:40>(v6452)
  t419 = extract<39:32>(v6452)
  t420 = extract<31:24>(v6452)
  t421 = extract<23:16>(v6452)
  t422 = extract<15:8>(v6452)
  t423 = extract<63:56>(v6514)
  t424 = extract<55:48>(v6514)
  t425 = extract<47:40>(v6514)
  t426 = extract<39:32>(v6514)
  t427 = extract<31:24>(v6514)
  t428 = extract<23:16>(v6514)
  t429 = extract<15:8>(v6514)
  t430 = extract<63:56>(v6674)
  t431 = extract<55:48>(v6674)
  t432 = extract<47:40>(v6674)
  t433 = extract<39:32>(v6674)
  t434 = extract<31:24>(v6674)
  t435 = extract<23:16>(v6674)
  t436 = extract<15:8>(v6674)
  t437 = extract<63:56>(v6782)
  t438 = extract<55:48>(v6782)
  t439 = extract<47:40>(v6782)
  t440 = extract<39:32>(v6782)
  t441 = extract<31:24>(v6782)
  t442 = extract<23:16>(v6782)
  t443 = extract<15:8>(v6782)
  t444 = extract<31:0>(v6803)
  t445 = (((v5170 == 0) ? 0x1 : 0x0) & 0x76)
  t446 = zext<?>(v6865)
  t447 = extract<63:56>(v6869)
  t448 = extract<55:48>(v6869)
  t449 = extract<47:40>(v6869)
  t450 = extract<39:32>(v6869)
  t451 = extract<31:24>(v6866)
  t452 = extract<23:16>(v6866)
  t453 = extract<15:8>(v6866)
  t454 = extract<63:56>(v6891)
  t455 = extract<55:48>(v6891)
  t456 = extract<47:40>(v6891)
  t457 = extract<39:32>(v6891)
  t458 = extract<31:24>(v6891)
  t459 = extract<23:16>(v6891)
  t460 = extract<15:8>(v6891)
  t461 = (v6813 & 0x7fffffff)
  t462 = extract<31:0>(v6956)
  t463 = -(v6921)
  t464 = (v6963 + extract<31:0>(v6989))
  t465 = (v7008 & 0x7fffffff)
  t466 = (v7008 - v6966)
  t467 = (v7027 - extract<31:0>(v7006))
  t468 = (0x7fffffff & v7036)
  t469 = -(v7019)
  t470 = (extract<31:0>(v6956) + extract<31:0>(v6989))
  t471 = (v7104 & 0x7fffffff)
  t472 = (v7045 - v7019)
  t473 = (v6966 + extract<31:0>(v7006))
  t474 = -(v7146)
  t475 = (v7155 & 0x7fffffff)
  t476 = ((extract<7:0>(v7069) + (((((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0) & ((v7118 == 1) ? 0x1 : 0x0)) | (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))) - ((((((~(v7000) & ~(v7004)) == 1) ? 0x1 : 0x0) & ((v7169 == 1) ? 0x1 : 0x0)) | (((~(v7138) & ~(v7142)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7069)))
  t477 = zext<?>(v7228)
  t478 = extract<63:56>(v7365)
  t479 = extract<55:48>(v7365)
  t480 = extract<47:40>(v7365)
  t481 = extract<39:32>(v7365)
  t482 = extract<31:24>(v7365)
  t483 = extract<23:16>(v7365)
  t484 = extract<15:8>(v7365)
  t485 = extract<63:56>(v6635)
  t486 = extract<55:48>(v6635)
  t487 = extract<47:40>(v6635)
  t488 = extract<39:32>(v6635)
  t489 = extract<31:24>(v6635)
  t490 = extract<23:16>(v6635)
  t491 = extract<15:8>(v6635)
  t492 = extract<63:56>(v7402)
  t493 = extract<55:48>(v7402)
  t494 = extract<47:40>(v7402)
  t495 = extract<39:32>(v7402)
  t496 = extract<31:24>(v7402)
  t497 = extract<23:16>(v7402)
  t498 = extract<15:8>(v7402)
  t499 = extract<63:56>(v7415)
  t500 = extract<55:48>(v7415)
  t501 = extract<47:40>(v7415)
  t502 = extract<39:32>(v7415)
  t503 = extract<31:24>(v7415)
  t504 = extract<23:16>(v7415)
  t505 = extract<15:8>(v7415)
  t506 = extract<63:56>(v7314)
  t507 = extract<55:48>(v7314)
  t508 = extract<47:40>(v7314)
  t509 = extract<39:32>(v7314)
  t510 = extract<31:24>(v7314)
  t511 = extract<23:16>(v7314)
  t512 = extract<15:8>(v7314)
  t513 = extract<63:56>(v7468)
  t514 = extract<55:48>(v7468)
  t515 = extract<47:40>(v7468)
  t516 = extract<39:32>(v7468)
  t517 = extract<31:24>(v7468)
  t518 = extract<23:16>(v7468)
  t519 = extract<15:8>(v7468)
  t520 = extract<63:56>(v7501)
  t521 = extract<55:48>(v7501)
  t522 = extract<47:40>(v7501)
  t523 = extract<39:32>(v7501)
  t524 = extract<31:24>(v7501)
  t525 = extract<23:16>(v7501)
  t526 = extract<15:8>(v7501)
  t527 = extract<63:56>(v7579)
  t528 = extract<55:48>(v7579)
  t529 = extract<47:40>(v7579)
  t530 = extract<39:32>(v7579)
  t531 = extract<31:24>(v7579)
  t532 = extract<23:16>(v7579)
  t533 = extract<15:8>(v7579)
  t534 = extract<63:56>(v7703)
  t535 = extract<55:48>(v7703)
  t536 = extract<47:40>(v7703)
  t537 = extract<39:32>(v7703)
  t538 = extract<31:24>(v7703)
  t539 = extract<23:16>(v7703)
  t540 = extract<15:8>(v7703)
  t541 = extract<63:56>(v7726)
  t542 = extract<55:48>(v7726)
  t543 = extract<47:40>(v7726)
  t544 = extract<39:32>(v7726)
  t545 = extract<31:24>(v7726)
  t546 = extract<23:16>(v7726)
  t547 = extract<15:8>(v7726)
  t548 = extract<63:56>(v7761)
  t549 = extract<55:48>(v7761)
  t550 = extract<47:40>(v7761)
  t551 = extract<39:32>(v7761)
  t552 = extract<31:24>(v7761)
  t553 = extract<23:16>(v7761)
  t554 = extract<15:8>(v7761)
  t555 = extract<63:56>(v7796)
  t556 = extract<55:48>(v7796)
  t557 = extract<47:40>(v7796)
  t558 = extract<39:32>(v7796)
  t559 = extract<31:24>(v7796)
  t560 = extract<23:16>(v7796)
  t561 = extract<15:8>(v7796)
  t562 = extract<63:56>(v7949)
  t563 = extract<55:48>(v7949)
  t564 = extract<47:40>(v7949)
  t565 = extract<39:32>(v7949)
  t566 = extract<31:24>(v7949)
  t567 = extract<23:16>(v7949)
  t568 = extract<15:8>(v7949)
  t569 = extract<63:56>(v8305)
  t570 = extract<55:48>(v8305)
  t571 = extract<47:40>(v8305)
  t572 = extract<39:32>(v8305)
  t573 = extract<31:24>(v8305)
  t574 = extract<23:16>(v8305)
  t575 = extract<15:8>(v8305)
  t576 = extract<63:56>(v8313)
  t577 = extract<55:48>(v8313)
  t578 = extract<47:40>(v8313)
  t579 = extract<39:32>(v8313)
  t580 = extract<31:24>(v8313)
  t581 = extract<23:16>(v8313)
  t582 = extract<15:8>(v8313)
  t583 = extract<63:56>(v8345)
  t584 = extract<55:48>(v8345)
  t585 = extract<47:40>(v8345)
  t586 = extract<39:32>(v8345)
  t587 = extract<31:24>(v8345)
  t588 = extract<23:16>(v8345)
  t589 = extract<15:8>(v8345)
  t590 = extract<63:56>(v8343)
  t591 = extract<55:48>(v8343)
  t592 = extract<47:40>(v8343)
  t593 = extract<39:32>(v8343)
  t594 = extract<31:24>(v8343)
  t595 = extract<23:16>(v8343)
  t596 = extract<15:8>(v8343)
  t597 = extract<7:0>(v8491)
  t598 = (0x2 * extract<7:0>(v8491))
  t599 = (0x3 * extract<7:0>(v8491))
  t600 = (0x4 * extract<7:0>(v8491))
  t601 = (0x5 * extract<7:0>(v8491))
  t602 = (0x6 * extract<7:0>(v8491))
  t603 = (0x7 * extract<7:0>(v8491))
  t604 = (0x8 * extract<7:0>(v8491))
  t605 = (0x9 * extract<7:0>(v8491))
  t606 = (0xa * extract<7:0>(v8491))
  t607 = (0xb * extract<7:0>(v8491))
  t608 = (0xc * extract<7:0>(v8491))
  t609 = (0xd * extract<7:0>(v8491))
  t610 = (0xe * extract<7:0>(v8491))
  t611 = (0xf * extract<7:0>(v8491))
  t612 = (0x10 * extract<7:0>(v8491))
  t613 = (0x11 * extract<7:0>(v8491))
  t614 = (0x12 * extract<7:0>(v8491))
  t615 = (0x13 * extract<7:0>(v8491))
  t616 = (0x14 * extract<7:0>(v8491))
  t617 = (0x15 * extract<7:0>(v8491))
  t618 = (0x16 * extract<7:0>(v8491))
  t619 = (0x17 * extract<7:0>(v8491))
  t620 = (0x18 * extract<7:0>(v8491))
  t621 = (0x19 * extract<7:0>(v8491))
  t622 = (0x1a * extract<7:0>(v8491))
  t623 = (0x1b * extract<7:0>(v8491))
  t624 = (0x1c * extract<7:0>(v8491))
  t625 = (0x1d * extract<7:0>(v8491))
  t626 = (0x1e * extract<7:0>(v8491))
  t627 = (0x1f * extract<7:0>(v8491))
  t628 = (0x20 * extract<7:0>(v8491))
  t629 = (0x21 * extract<7:0>(v8491))
  t630 = (0x22 * extract<7:0>(v8491))
  t631 = (0x23 * extract<7:0>(v8491))
  t632 = (0x24 * extract<7:0>(v8491))
  t633 = (0x25 * extract<7:0>(v8491))
  t634 = (0x26 * extract<7:0>(v8491))
  t635 = (0x27 * extract<7:0>(v8491))
  t636 = (0x28 * extract<7:0>(v8491))
  t637 = (0x29 * extract<7:0>(v8491))
  t638 = (0x2a * extract<7:0>(v8491))
  t639 = (0x2b * extract<7:0>(v8491))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181a20: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141757900: mov rbp, rsp
    rbp = v2770;

    // 0x14175790a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141757912: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14175792e: mov rax, rdx
    rax = v2805;

    // 0x141757934: mov rsi, rax
    rsi = v2809;

    // 0x14175795b: mov r10, r9
    r10 = v2854;

    // 0x141757972: mov r14, r9
    r14 = v2875;

    // 0x141757982: setb bl
    rbx = t1;

    // 0x141757988: or bl, r10b
    rbx = t1;

    // 0x14175798e: imul r8, rsi
    r8 = v2829;

    // 0x1417579c7: mov r8, rax
    r8 = v2809;

    // 0x1417579da: imul r9, rsi
    r9 = v2986;

    // 0x1417579f5: mov r8, rax
    r8 = v2809;

    // 0x141757a08: imul r9, rsi
    r9 = v3046;

    // 0x141757a23: mov r8, rax
    r8 = v2809;

    // 0x141757a36: imul r9, rsi
    r9 = v3106;

    // 0x141757a51: mov r8, rax
    r8 = v2809;

    // 0x141757a64: imul r9, rsi
    r9 = v3166;

    // 0x141757a7f: mov r8, rax
    r8 = v2809;

    // 0x141757a92: imul r9, rsi
    r9 = v3226;

    // 0x141757aad: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141757ad7: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141757adc: add rsi, r11
    rsi = t2;

    // 0x141757ae6: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141757aee: add rsi, r11
    rsi = t3;

    // 0x141757b2d: mov rsi, r8
    rsi = v3274;

    // 0x141757b69: imul r8, r11
    r8 = v3431;

    // 0x141757b91: add r15, r8
    r15 = v3489;

    // 0x141757bc1: imul rsi, r11
    rsi = v3559;

    // 0x141757bdd: add rdi, rsi
    rdi = v3584;

    // 0x141757bed: imul rcx, r11
    rcx = v3631;

    // 0x141757c08: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141757c10: mov rsi, rax
    rsi = v3673;

    // 0x141757c13: mov r9, rax
    r9 = v3673;

    // 0x141757c2b: mov rax, rsi
    rax = v3690;

    // 0x141757c31: mov rcx, rax
    rcx = v3701;

    // 0x141757c34: add rbx, r8
    rbx = v3661;

    // 0x141757c93: add rax, rcx
    rax = v3706;

    // 0x141757cbf: mov r10, rax
    r10 = v3854;

    // 0x141757cc6: mov r8, rax
    r8 = v3854;

    // 0x141757cea: mov rdi, r12
    rdi = v2673;

    // 0x141757d0f: mov r15, rax
    r15 = v3854;

    // 0x141757d95: mov r14, rdx
    r14 = v4231;

    // 0x141757d9f: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x141757da6: mov r15, rdi
    r15 = v3998;

    // 0x141757db3: mov r8, rcx
    r8 = v4276;

    // 0x141757db6: mov r9, rcx
    r9 = v4276;

    // 0x141757db9: xor r8, rdx
    r8 = t4;

    // 0x141757dbc: imul r8, rdx
    r8 = t5;

    // 0x141757dc0: mov rcx, r8
    rcx = v4293;

    // 0x141757dc3: shr rcx, 0x3c
    rcx = t6;

    // 0x141757dc7: mov rsi, r8
    rsi = v4293;

    // 0x141757dca: shr rsi, 0x20
    rsi = t7;

    // 0x141757dce: shr rsi, cl
    rsi = t8;

    // 0x141757dde: xor rsi, r8
    rsi = t9;

    // 0x141757de1: imul rsi, rdx
    rsi = t10;

    // 0x141757def: mov r8, r9
    r8 = v4284;

    // 0x141757df2: mov rbx, r9
    rbx = v4284;

    // 0x141757df5: xor r8, rax
    r8 = t11;

    // 0x141757df8: imul r8, rax
    r8 = t12;

    // 0x141757dfc: mov rcx, r8
    rcx = v4356;

    // 0x141757dff: shr rcx, 0x3c
    rcx = t13;

    // 0x141757e03: mov rdx, r8
    rdx = v4356;

    // 0x141757e06: shr rdx, 0x20
    rdx = t14;

    // 0x141757e0a: shr rdx, cl
    rdx = t15;

    // 0x141757e0d: xor rdx, r8
    rdx = t16;

    // 0x141757e10: imul rdx, rax
    rdx = t17;

    // 0x141757e14: xor rsi, rdx
    rsi = t18;

    // 0x141757e21: mov r10, rbx
    r10 = v4347;

    // 0x141757e24: xor r10, r9
    r10 = t19;

    // 0x141757e27: imul r10, r9
    r10 = t20;

    // 0x141757e2b: mov rcx, r10
    rcx = v4414;

    // 0x141757e2e: shr rcx, 0x3c
    rcx = t21;

    // 0x141757e32: mov r8, r10
    r8 = v4414;

    // 0x141757e35: shr r8, 0x20
    r8 = t22;

    // 0x141757e39: shr r8, cl
    r8 = t23;

    // 0x141757e46: add rax, rsi
    rax = t24;

    // 0x141757e49: xor r8, r10
    r8 = t25;

    // 0x141757e4c: imul r8, r9
    r8 = t26;

    // 0x141757e50: xor r8, rdx
    r8 = t27;

    // 0x141757e5d: mov r9, rbx
    r9 = v4347;

    // 0x141757e67: xor r9, rsi
    r9 = t28;

    // 0x141757e6a: imul r9, rsi
    r9 = t29;

    // 0x141757e6e: mov rcx, r9
    rcx = v4493;

    // 0x141757e71: shr rcx, 0x3c
    rcx = t30;

    // 0x141757e75: mov r10, r9
    r10 = v4493;

    // 0x141757e78: shr r10, 0x20
    r10 = t31;

    // 0x141757e7c: shr r10, cl
    r10 = t32;

    // 0x141757e89: xor rcx, r8
    rcx = t33;

    // 0x141757e8c: xor r10, r9
    r10 = t34;

    // 0x141757e8f: imul r10, rsi
    r10 = t35;

    // 0x141757e93: xor r10, rdx
    r10 = t36;

    // 0x141757ea0: xor r8, r10
    r8 = t37;

    // 0x141757ea3: imul rdi, r11
    rdi = v4324;

    // 0x141757eb3: or r8, rcx
    r8 = t38;

    // 0x141757eb6: sete sil
    rsi = t39;

    // 0x141757ec4: mov r9, rbx
    r9 = v4347;

    // 0x141757ec7: xor r9, r8
    r9 = t40;

    // 0x141757eca: imul r9, r8
    r9 = t41;

    // 0x141757ece: mov rcx, r9
    rcx = v4608;

    // 0x141757ed1: shr rcx, 0x3c
    rcx = t42;

    // 0x141757ed5: mov r10, r9
    r10 = v4608;

    // 0x141757ed8: shr r10, 0x20
    r10 = t43;

    // 0x141757edc: shr r10, cl
    r10 = t44;

    // 0x141757ee6: mov rbx, qword ptr [r15]
    rbx = v2710;

    // 0x141757ef0: mov rdi, qword ptr [r15 + 0x30]
    rdi = v2050;

    // 0x141757f06: mov rdi, qword ptr [r15 + 0x50]
    rdi = v2054;

    // 0x141757f11: mov r14, qword ptr [r15 + 0x88]
    r14 = v2058;

    // 0x141757f18: mov rbx, qword ptr [r15 + 0xe8]
    rbx = v2051;

    // 0x141757f26: mov rbx, qword ptr [r15 + 0xf8]
    rbx = v2053;

    // 0x141757f34: mov rdi, qword ptr [r15 + 0x150]
    rdi = v2403;

    // 0x141757f42: mov rbx, qword ptr [r15 + 0x170]
    rbx = v2049;

    // 0x141757f5a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2916;

    // 0x141757f5e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2946;

    // 0x141757f66: xor r10, r9
    r10 = t45;

    // 0x141757f69: imul r10, r8
    r10 = t46;

    // 0x141757f6d: xor r10, rdx
    r10 = t47;

    // 0x141757f7f: sete dl
    rdx = t48;

    // 0x141757f82: mov r10, rdx
    r10 = v4806;

    // 0x141757f8f: mov r9, r14
    r9 = v4700;

    // 0x141757f92: mov r8, r14
    r8 = v4700;

    // 0x141757f95: xor r8, rdi
    r8 = t49;

    // 0x141757f98: imul r8, rdi
    r8 = t50;

    // 0x141757f9c: mov rcx, r8
    rcx = v4823;

    // 0x141757f9f: shr rcx, 0x3c
    rcx = t51;

    // 0x141757fa3: mov rdx, r8
    rdx = v4823;

    // 0x141757fa6: shr rdx, 0x20
    rdx = t52;

    // 0x141757faa: shr rdx, cl
    rdx = t53;

    // 0x141757fad: and r10d, esi
    r10 = t54;

    // 0x141757fb0: mov r14, r10
    r14 = v4853;

    // 0x141757fba: xor rdx, r8
    rdx = t55;

    // 0x141757fbd: imul rdx, rdi
    rdx = t56;

    // 0x141757fcb: mov rdi, r9
    rdi = v4812;

    // 0x141757fce: mov r10, r9
    r10 = v4812;

    // 0x141757fd1: xor rdi, rsi
    rdi = t57;

    // 0x141757fd4: imul rdi, rsi
    rdi = t58;

    // 0x141757fd8: mov rcx, rdi
    rcx = v4897;

    // 0x141757fdb: shr rcx, 0x3c
    rcx = t59;

    // 0x141757fdf: mov r8, rdi
    r8 = v4897;

    // 0x141757fe2: shr r8, 0x20
    r8 = t60;

    // 0x141757fe6: shr r8, cl
    r8 = t61;

    // 0x141757fe9: xor r8, rdi
    r8 = t62;

    // 0x141757fec: imul r8, rsi
    r8 = t63;

    // 0x141757ff0: xor r8, rdx
    r8 = t64;

    // 0x141757ffd: xor rsi, r8
    rsi = t65;

    // 0x14175800a: xor r9, r8
    r9 = t66;

    // 0x14175800d: imul r9, r8
    r9 = t67;

    // 0x141758011: mov rcx, r9
    rcx = v4962;

    // 0x141758014: shr rcx, 0x3c
    rcx = t68;

    // 0x141758018: mov rdi, r9
    rdi = v4962;

    // 0x14175801b: shr rdi, 0x20
    rdi = t69;

    // 0x14175801f: shr rdi, cl
    rdi = t70;

    // 0x141758022: xor rdi, r9
    rdi = t71;

    // 0x141758025: imul rdi, r8
    rdi = t72;

    // 0x141758029: xor rdi, rdx
    rdi = t73;

    // 0x141758036: mov r9, r10
    r9 = v4888;

    // 0x141758039: mov rbx, r10
    rbx = v4888;

    // 0x141758043: xor r9, r8
    r9 = t74;

    // 0x141758046: imul r9, r8
    r9 = t75;

    // 0x14175804a: mov rcx, r9
    rcx = v5033;

    // 0x14175804d: shr rcx, 0x3c
    rcx = t76;

    // 0x141758051: mov r10, r9
    r10 = v5033;

    // 0x141758054: shr r10, 0x20
    r10 = t77;

    // 0x141758058: shr r10, cl
    r10 = t78;

    // 0x141758065: xor rcx, rdi
    rcx = t79;

    // 0x141758068: or rcx, rsi
    rcx = t80;

    // 0x14175806b: xor r10, r9
    r10 = t81;

    // 0x14175806e: imul r10, r8
    r10 = t82;

    // 0x141758072: xor r10, rdx
    r10 = t83;

    // 0x14175807f: xor rdi, r10
    rdi = t84;

    // 0x141758082: imul rax, r14
    rax = t85;

    // 0x141758094: mov r8, rsi
    r8 = v5122;

    // 0x1417580a8: sub rsi, rax
    rsi = t86;

    // 0x1417580ab: imul rsi, r8
    rsi = v5146;

    // 0x1417580b2: or rdi, rcx
    rdi = t87;

    // 0x1417580b5: sete r8b
    r8 = t88;

    // 0x1417580b9: mov r10, r8
    r10 = v5172;

    // 0x1417580ca: mov r8, rbx
    r8 = v5013;

    // 0x1417580cd: xor r8, rdi
    r8 = t89;

    // 0x1417580d0: imul r8, rdi
    r8 = t90;

    // 0x1417580d4: mov rcx, r8
    rcx = v5191;

    // 0x1417580d7: shr rcx, 0x3c
    rcx = t91;

    // 0x1417580db: mov r9, r8
    r9 = v5191;

    // 0x1417580de: shr r9, 0x20
    r9 = t92;

    // 0x1417580e2: shr r9, cl
    r9 = t93;

    // 0x1417580ef: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3006;

    // 0x1417580f3: mov rcx, qword ptr [rcx + rbx]
    rcx = v4758;

    // 0x1417580f7: and r10d, r11d
    r10 = t94;

    // 0x1417580fe: xor r9, r8
    r9 = t95;

    // 0x141758101: imul r9, rdi
    r9 = t96;

    // 0x141758105: xor r9, rdx
    r9 = t97;

    // 0x141758108: add rsi, rax
    rsi = t98;

    // 0x14175810b: sub r9, rsi
    r9 = t99;

    // 0x141758118: add rax, r9
    rax = t100;

    // 0x14175811b: imul rax, r10
    rax = t101;

    // 0x14175811f: add rax, rsi
    rax = t102;

    // 0x141758122: mov r10, rax
    r10 = v5293;

    // 0x14175812f: mov r8, rcx
    r8 = v5224;

    // 0x141758132: mov rsi, rcx
    rsi = v5224;

    // 0x14175813c: mov rcx, rsi
    rcx = v5316;

    // 0x141758143: mov rax, rsi
    rax = v5316;

    // 0x14175815a: mov r9, r8
    r9 = v5305;

    // 0x141758164: mov rcx, r9
    rcx = v5363;

    // 0x14175816b: mov rsi, r9
    rsi = v5363;

    // 0x14175818d: mov rdi, r8
    rdi = v5305;

    // 0x141758197: mov rcx, rdi
    rcx = v5425;

    // 0x14175819e: mov r9, rdi
    r9 = v5425;

    // 0x1417581b5: mov rsi, rcx
    rsi = v5456;

    // 0x1417581e7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2877;

    // 0x1417581f7: mov r9, r10
    r9 = v5301;

    // 0x1417581fa: sub rdi, r10
    rdi = t103;

    // 0x14175820b: mov r14, rdi
    r14 = v5561;

    // 0x14175820e: mov rcx, rsi
    rcx = v5463;

    // 0x141758221: mov rdi, r8
    rdi = v5305;

    // 0x141758224: mov r11, r8
    r11 = v5305;

    // 0x141758235: mov rcx, rdi
    rcx = v5602;

    // 0x14175823c: mov r10, rdi
    r10 = v5602;

    // 0x14175826b: mov r8, rcx
    r8 = v5683;

    // 0x141758278: mov rdi, r11
    rdi = v5582;

    // 0x141758282: mov rcx, rdi
    rcx = v5698;

    // 0x141758289: mov r10, rdi
    r10 = v5698;

    // 0x1417582ae: mov rax, r10
    rax = v5758;

    // 0x1417582b1: sub rax, r9
    rax = t104;

    // 0x1417582b4: mov r15, r9
    r15 = v5538;

    // 0x1417582be: sub rax, r14
    rax = v5778;

    // 0x1417582d2: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3673;

    // 0x1417582d9: mov r10, r11
    r10 = v5820;

    // 0x1417582dc: xor r10, rdi
    r10 = v5818;

    // 0x1417582e3: mov rcx, r10
    rcx = v5831;

    // 0x1417582ea: mov rdx, r10
    rdx = v5831;

    // 0x1417582fe: add rsi, rax
    rsi = t105;

    // 0x141758312: mov r10, r11
    r10 = v5820;

    // 0x141758315: xor r10, rdi
    r10 = v5881;

    // 0x14175831c: mov rcx, r10
    rcx = v5892;

    // 0x141758323: mov rax, r10
    rax = v5892;

    // 0x141758341: mov r10, r11
    r10 = v5820;

    // 0x141758344: mov r9, r11
    r9 = v5820;

    // 0x141758347: xor r10, rdi
    r10 = v5939;

    // 0x14175834e: mov rcx, r10
    rcx = v5952;

    // 0x141758355: mov r11, r10
    r11 = v5952;

    // 0x141758383: mov rdx, rsi
    rdx = v5862;

    // 0x141758394: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2856;

    // 0x1417583a2: add r8, r15
    r8 = v5786;

    // 0x1417583af: sub rdx, r8
    rdx = t106;

    // 0x1417583cb: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3066;

    // 0x1417583cf: mov rcx, qword ptr [rcx + rdi]
    rcx = v4758;

    // 0x1417583e4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3126;

    // 0x1417583e8: mov rcx, qword ptr [rcx + rdi]
    rcx = v4758;

    // 0x1417583fd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3186;

    // 0x141758401: mov r12, qword ptr [rcx + rdi]
    r12 = v4758;

    // 0x14175840f: mov r10, qword ptr [rbp - 0x68]
    r10 = v3246;

    // 0x141758413: mov rcx, qword ptr [rcx + r10]
    rcx = v4758;

    // 0x14175841b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3741;

    // 0x14175841f: mov r10, qword ptr [rbp - 0x48]
    r10 = v3779;

    // 0x141758427: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3796;

    // 0x14175842b: mov r10, qword ptr [rbp - 0x40]
    r10 = v3839;

    // 0x141758444: mov r11, r9
    r11 = v5943;

    // 0x141758447: mov rdi, r9
    rdi = v5943;

    // 0x14175844a: xor r11, r10
    r11 = v6171;

    // 0x141758451: mov rcx, r11
    rcx = v6184;

    // 0x141758458: mov r15, r11
    r15 = v6184;

    // 0x14175846c: mov r13, qword ptr [rbp - 0x60]
    r13 = v3708;

    // 0x141758470: mov r9, qword ptr [rbp - 0x110]
    r9 = v4562;

    // 0x1417584a3: mov rbx, rsi
    rbx = v6271;

    // 0x1417584b0: xor rdi, r10
    rdi = v6280;

    // 0x1417584b7: mov rcx, rdi
    rcx = v6289;

    // 0x1417584be: mov rsi, rdi
    rsi = v6289;

    // 0x1417584d6: mov rax, rsi
    rax = v6329;

    // 0x1417584d9: sub rax, qword ptr [rbp - 0xe8]
    rax = t107;

    // 0x1417584e0: sub rax, qword ptr [rbp - 0xf0]
    rax = v6349;

    // 0x1417584e7: sub rax, qword ptr [rbp - 0xf8]
    rax = v6357;

    // 0x1417584ee: sub rax, rdx
    rax = v6365;

    // 0x1417584fb: add rsi, rax
    rsi = t108;

    // 0x1417584fe: add r8, qword ptr [rbp - 0xd0]
    r8 = t109;

    // 0x141758505: add r8, rdx
    r8 = v6391;

    // 0x141758508: mov rdx, r8
    rdx = v6399;

    // 0x141758513: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2794;

    // 0x141758523: mov rax, r14
    rax = v6150;

    // 0x141758529: add rdx, rsi
    rdx = v6407;

    // 0x141758530: add rax, qword ptr [rbp - 0x88]
    rax = v3308;

    // 0x141758545: mov rdi, rcx
    rdi = v6481;

    // 0x14175854f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4853;

    // 0x141758556: mov r13, rdx
    r13 = v6502;

    // 0x141758559: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3329;

    // 0x141758560: imul r13, rcx
    r13 = t110;

    // 0x141758564: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5227;

    // 0x141758568: or rsi, qword ptr [rbp - 0x38]
    rsi = t111;

    // 0x14175856c: sub rax, r13
    rax = t112;

    // 0x14175856f: imul rax, rsi
    rax = t113;

    // 0x141758573: mov r10, rsi
    r10 = v6514;

    // 0x14175857a: sub rcx, r13
    rcx = t114;

    // 0x14175857d: sub rcx, rax
    rcx = t115;

    // 0x141758580: add r13, rdi
    r13 = t116;

    // 0x141758583: add r13, rax
    r13 = t117;

    // 0x141758586: mov rax, rbx
    rax = v6278;

    // 0x141758589: or rax, qword ptr [rbp - 0x20]
    rax = v6065;

    // 0x14175858d: mov r11, rax
    r11 = v6580;

    // 0x141758590: mov rbx, rax
    rbx = v6580;

    // 0x141758597: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5548;

    // 0x14175859e: or r11, r9
    r11 = v6602;

    // 0x1417585a1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5729;

    // 0x1417585a5: or r11, rsi
    r11 = v6611;

    // 0x1417585b3: add r13, rcx
    r13 = v6570;

    // 0x1417585c3: mov r8, qword ptr [rbp - 0x138]
    r8 = v4674;

    // 0x1417585da: mov rdi, r10
    rdi = v6533;

    // 0x1417585dd: or rdi, rdx
    rdi = t118;

    // 0x1417585e4: mov rdx, rdi
    rdx = v6674;

    // 0x1417585e7: imul rdx, r8
    rdx = t119;

    // 0x1417585eb: add rax, rdx
    rax = t120;

    // 0x1417585ee: sub r12, rax
    r12 = t121;

    // 0x1417585f1: add r12, rcx
    r12 = t122;

    // 0x1417585f4: sub r8, rdx
    r8 = t123;

    // 0x1417585f7: or rsi, r9
    rsi = v6602;

    // 0x141758602: sub r8, r12
    r8 = v6722;

    // 0x141758605: add r12, rax
    r12 = v6698;

    // 0x141758612: add rax, r12
    rax = t124;

    // 0x141758619: add rax, r8
    rax = v6770;

    // 0x141758623: mov r12, qword ptr [rbp - 0x148]
    r12 = v4687;

    // 0x14175862a: or eax, r12d
    rax = t125;

    // 0x14175862d: lea r10d, [r14 + r12]
    r10 = t126;

    // 0x141758631: mov r8d, r10d
    r8 = t126;

    // 0x141758637: mov al, byte ptr [rbp - 0x28]
    rax = t127;

    // 0x141758640: or al, cl
    rax = t127;

    // 0x141758642: mov dl, byte ptr [rbp - 1]
    rdx = t128;

    // 0x141758645: or dl, cl
    rdx = t128;

    // 0x141758647: and dl, al
    rdx = t129;

    // 0x141758649: mov rax, qword ptr [rbp - 0xc8]
    rax = v4728;

    // 0x141758650: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4661;

    // 0x141758657: sub rcx, rax
    rcx = t130;

    // 0x14175865a: movzx edx, dl
    rdx = t131;

    // 0x14175865d: or rdx, r11
    rdx = v6867;

    // 0x141758667: imul rcx, rdx
    rcx = t132;

    // 0x14175866b: add rcx, rax
    rcx = t133;

    // 0x14175867f: and r8d, esi
    r8 = t134;

    // 0x141758685: mov rdi, r14
    rdi = v6150;

    // 0x141758692: mov rcx, r12
    rcx = v6803;

    // 0x141758695: shr rcx, 0x1f
    rcx = t135;

    // 0x141758699: lea r9d, [rdi + rcx]
    r9 = t136;

    // 0x14175869d: or edi, ecx
    rdi = t137;

    // 0x1417586a4: seta dl
    rdx = t138;

    // 0x1417586ac: seta al
    rax = t139;

    // 0x1417586af: add r9d, edx
    r9 = t140;

    // 0x1417586b2: mov ebx, r9d
    rbx = t140;

    // 0x1417586b5: and ebx, esi
    rbx = t141;

    // 0x1417586b7: sub r9d, edi
    r9 = t142;

    // 0x1417586ba: sub r9d, eax
    r9 = t143;

    // 0x1417586bd: and esi, r9d
    rsi = t144;

    // 0x1417586c0: shl r9, 0x1f
    r9 = t145;

    // 0x1417586c4: or r10, r9
    r10 = v7053;

    // 0x1417586c7: mov r9, r12
    r9 = v6803;

    // 0x1417586ca: shr r9, 0x3e
    r9 = t146;

    // 0x1417586ce: mov r8, r14
    r8 = v6150;

    // 0x1417586d8: or r11b, r9b
    r11 = t147;

    // 0x1417586de: seta r15b
    r15 = t148;

    // 0x1417586e2: add ecx, edx
    rcx = t149;

    // 0x1417586ea: sete cl
    rcx = t150;

    // 0x1417586ed: and dl, cl
    rdx = t151;

    // 0x1417586ef: or dl, r15b
    rdx = t152;

    // 0x1417586f4: seta cl
    rcx = t153;

    // 0x1417586f7: add edi, eax
    rdi = t154;

    // 0x1417586f9: neg edi
    rdi = t155;

    // 0x141758701: sete bl
    rbx = t156;

    // 0x141758704: add r8b, r9b
    r8 = t147;

    // 0x141758707: add r8b, dl
    r8 = t157;

    // 0x14175870a: and al, bl
    rax = t158;

    // 0x14175870c: or al, cl
    rax = t159;

    // 0x14175870e: add al, r11b
    rax = t160;

    // 0x141758711: sub r8b, al
    r8 = t161;

    // 0x14175871e: and rdi, r10
    rdi = t162;

    // 0x141758721: movzx eax, r8b
    rax = t163;

    // 0x141758725: shl rax, 0x3e
    rax = t164;

    // 0x141758729: or rdi, rax
    rdi = t165;

    // 0x14175872c: mov rax, rdi
    rax = v7239;

    // 0x14175872f: sub rax, r12
    rax = t166;

    // 0x141758732: mov r10, qword ptr [rbp - 0x18]
    r10 = v6514;

    // 0x141758736: imul rax, r10
    rax = t167;

    // 0x14175873a: sub r14, r12
    r14 = t168;

    // 0x14175873d: sub r14, rax
    r14 = t169;

    // 0x141758740: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6730;

    // 0x141758748: add r14, rax
    r14 = v7258;

    // 0x14175874b: add r12, r14
    r12 = t170;

    // 0x14175874e: neg r14
    r14 = t171;

    // 0x141758751: mov r15, qword ptr [rbp - 0x40]
    r15 = v6580;

    // 0x141758759: add r14, r12
    r14 = v7292;

    // 0x14175875c: mov rax, qword ptr [rbp - 0x118]
    rax = v5665;

    // 0x14175876a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4888;

    // 0x141758771: mov r9, qword ptr [rbp - 0x100]
    r9 = v6110;

    // 0x141758778: sub rsi, r9
    rsi = t172;

    // 0x14175877b: mov bl, byte ptr [rbp - 2]
    rbx = t173;

    // 0x141758796: mov rax, qword ptr [rbp - 0x68]
    rax = v6452;

    // 0x14175879a: lea rax, [rcx + rax + 0x1f36b]
    rax = t174;

    // 0x1417587a6: mov r12, qword ptr [rbp - 0x160]
    r12 = v4278;

    // 0x1417587b6: mov rax, qword ptr [rbp - 0xa0]
    rax = v6891;

    // 0x1417587c2: mov rax, qword ptr [rbp - 0x50]
    rax = v6782;

    // 0x1417587db: or rcx, r15
    rcx = v7455;

    // 0x1417587de: imul rsi, rcx
    rsi = v7335;

    // 0x1417587e2: add rsi, r9
    rsi = t175;

    // 0x1417587ed: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4702;

    // 0x1417587f4: sub rsi, rdi
    rsi = t176;

    // 0x1417587f7: imul rsi, qword ptr [rbp - 0x98]
    rsi = t177;

    // 0x1417587ff: add rsi, rdi
    rsi = t178;

    // 0x14175880a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5548;

    // 0x141758811: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6065;

    // 0x141758815: or r9, rbx
    r9 = v7522;

    // 0x141758818: mov r13, qword ptr [rbp - 0x60]
    r13 = v6278;

    // 0x14175881c: or r9, r13
    r9 = v7531;

    // 0x14175881f: or r9, r10
    r9 = v7256;

    // 0x141758822: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4853;

    // 0x141758829: or r9, r14
    r9 = t179;

    // 0x14175882c: or r9, qword ptr [rbp - 0x10]
    r9 = v7549;

    // 0x141758830: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3673;

    // 0x141758837: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4231;

    // 0x141758841: imul rsi, r9
    rsi = t180;

    // 0x141758845: add rsi, rdi
    rsi = t181;

    // 0x14175885a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2794;

    // 0x141758864: mov r8, qword ptr [rbp - 0x170]
    r8 = v4715;

    // 0x14175886b: sub r8, rsi
    r8 = t182;

    // 0x141758878: add r8, rdi
    r8 = t183;

    // 0x14175887b: mov rax, qword ptr [rbp - 0x58]
    rax = v6674;

    // 0x14175887f: imul rax, r8
    rax = t184;

    // 0x141758883: add rsi, rax
    rsi = t185;

    // 0x141758886: mov r10, qword ptr [rbp - 0x70]
    r10 = v6133;

    // 0x14175888a: sub r10, rsi
    r10 = t186;

    // 0x14175888d: add r10, rdi
    r10 = t187;

    // 0x141758890: sub r8, rax
    r8 = t188;

    // 0x141758897: sub r8, r10
    r8 = v7661;

    // 0x14175889a: add r10, rsi
    r10 = v7635;

    // 0x1417588a7: add rsi, r10
    rsi = t189;

    // 0x1417588ae: add rsi, r8
    rsi = v7691;

    // 0x1417588b9: imul r9, qword ptr [rbp - 0x190]
    r9 = t190;

    // 0x1417588c1: add r9, qword ptr [rbp - 0x88]
    r9 = t191;

    // 0x1417588d0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4728;

    // 0x1417588d7: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5305;

    // 0x1417588de: sub rsi, rdi
    rsi = t192;

    // 0x1417588e1: imul rsi, rcx
    rsi = v7749;

    // 0x1417588e5: add rsi, rdi
    rsi = t193;

    // 0x1417588f0: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4347;

    // 0x1417588f7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6093;

    // 0x1417588fe: sub rsi, rdi
    rsi = t194;

    // 0x141758901: imul rsi, rcx
    rsi = v7784;

    // 0x141758905: add rsi, rdi
    rsi = t195;

    // 0x14175891a: mov rcx, r11
    rcx = v7600;

    // 0x141758926: mov r11, qword ptr [rbp - 0x188]
    r11 = v4741;

    // 0x14175892d: mov rsi, r11
    rsi = v7841;

    // 0x141758930: and rsi, 0xffffffffffffff00
    rsi = t196;

    // 0x14175893b: or r8, rsi
    r8 = t197;

    // 0x14175893e: sub r11, r8
    r11 = t198;

    // 0x14175894b: mov r9, r14
    r9 = v7547;

    // 0x14175894e: imul rcx, r14
    rcx = t199;

    // 0x14175895c: imul rsi, r14
    rsi = t200;

    // 0x141758960: imul r9, r11
    r9 = t201;

    // 0x141758964: mov r14, qword ptr [rbp - 0x80]
    r14 = v6156;

    // 0x141758968: mov r10, r14
    r10 = v7887;

    // 0x14175896b: sub r10, r8
    r10 = t202;

    // 0x14175896e: sub r10, r9
    r10 = t203;

    // 0x141758971: imul r10, qword ptr [rbp - 0x18]
    r10 = t204;

    // 0x141758976: add r8, r9
    r8 = t205;

    // 0x141758979: sub r11, r9
    r11 = t206;

    // 0x14175897c: add r8, r10
    r8 = t207;

    // 0x14175897f: mov r9, r11
    r9 = v7919;

    // 0x141758982: sub r9, r10
    r9 = t208;

    // 0x14175898d: add r9, r8
    r9 = v7927;

    // 0x141758998: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4648;

    // 0x14175899f: mov r8, r11
    r8 = v7968;

    // 0x1417589a2: mov r10, r14
    r10 = v7887;

    // 0x1417589a5: sub r8, r14
    r8 = v7970;

    // 0x1417589bd: add r10, r9
    r10 = v7992;

    // 0x1417589c0: sub r8, r9
    r8 = v7996;

    // 0x1417589d4: add r9, r10
    r9 = v8004;

    // 0x141758a0a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3274;

    // 0x141758a11: mov r9, r11
    r9 = v7968;

    // 0x141758a24: add r8, rdi
    r8 = v8102;

    // 0x141758a39: add rdi, rsi
    rdi = t209;

    // 0x141758a3c: imul rdi, qword ptr [rbp - 0x38]
    rdi = v8131;

    // 0x141758a41: sub rsi, rdi
    rsi = t210;

    // 0x141758a4e: add r8, rsi
    r8 = t211;

    // 0x141758a51: imul r8, qword ptr [rbp - 0x30]
    r8 = t212;

    // 0x141758a56: sub rsi, r8
    rsi = t213;

    // 0x141758a63: add r9, rsi
    r9 = t214;

    // 0x141758a6a: sub rsi, r9
    rsi = v8165;

    // 0x141758a77: add rsi, rax
    rsi = t215;

    // 0x141758a7e: add rcx, r10
    rcx = t216;

    // 0x141758a81: add rcx, rdi
    rcx = t217;

    // 0x141758a84: add rcx, r8
    rcx = t218;

    // 0x141758a87: add rcx, r9
    rcx = v8225;

    // 0x141758a8a: add rcx, rsi
    rcx = v8233;

    // 0x141758a97: add rdx, rcx
    rdx = t219;

    // 0x141758a9a: add rdx, qword ptr [rbp - 0x28]
    rdx = t220;

    // 0x141758aa5: pop rbp
    rbp = v2057;

    // 0x1403ecb5c: mov rsp, r12
    rsp = v7378;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6635;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7402;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7415;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7314;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7468;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7501;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7579;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7703;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7726;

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
    rbx = v7761;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7796;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7949;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8299;

    // 0x14014ff7b: mov rax, rcx
    rax = v8293;

    // 0x14014ff88: mov r10, rsi
    r10 = v8427;

    // 0x14014ff8b: imul r10, r8
    r10 = t221;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8435;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t222;

    // 0x14014ff96: mov rcx, r10
    rcx = v8435;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t223;

    // 0x14014ff9d: shr rbx, cl
    rbx = t224;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8349;

    // 0x14014ffa3: xor rbx, r10
    rbx = t225;

    // 0x14014ffa6: imul rbx, r8
    rbx = t226;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t227;

    // 0x14014ffad: shl rax, 0x30
    rax = t228;

    // 0x14014ffb1: or rax, r9
    rax = t229;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t230;

    // 0x14014ffc9: neg rcx
    rcx = t231;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t232;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t233;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t234;

    // 0x14014fff8: imul rdx, rbx
    rdx = t235;

    // 0x140150003: sub r9, rdx
    r9 = t236;

    // 0x140150006: mov rdx, rax
    rdx = v8491;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x1403af6b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181a31: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181a42: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417578ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141757954: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xaffbd995f7ef2014;

    // 0x14175796b: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf15b8c0f62e4c5bc;

    // 0x14175797f: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf15b8c0f62e4c5bb;

    // 0x141757985: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141757998: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2916;

    // 0x1417579b6: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2946;

    // 0x1417579e4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x141757a12: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3066;

    // 0x141757a40: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x141757a6e: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3186;

    // 0x141757a9c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3246;

    // 0x141757ab8: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3276;

    // 0x141757abc: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3274;

    // 0x141757ad0: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3308;

    // 0x141757adf: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t321;
    *(uint8_t*)0x7fff001feda6 = t322;
    *(uint8_t*)0x7fff001feda5 = t323;
    *(uint8_t*)0x7fff001feda4 = t324;
    *(uint8_t*)0x7fff001feda3 = t325;
    *(uint8_t*)0x7fff001feda2 = t326;
    *(uint8_t*)0x7fff001feda1 = t327;
    *(uint64_t*)0x7fff001feda0 = v3329;

    // 0x141757af1: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t328;
    *(uint8_t*)0x7fff001feca6 = t329;
    *(uint8_t*)0x7fff001feca5 = t330;
    *(uint8_t*)0x7fff001feca4 = t331;
    *(uint8_t*)0x7fff001feca3 = t332;
    *(uint8_t*)0x7fff001feca2 = t333;
    *(uint8_t*)0x7fff001feca1 = t334;
    *(uint64_t*)0x7fff001feca0 = v3350;

    // 0x141757b02: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xbe318143869f24f;

    // 0x141757b19: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xbe318143869f250;

    // 0x141757bd5: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x141757c16: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3673;

    // 0x141757c37: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3708;

    // 0x141757c4a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3741;

    // 0x141757c51: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2856;

    // 0x141757c5c: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3779;

    // 0x141757c6a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3796;

    // 0x141757c8f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3839;

    // 0x141757cd7: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757ce1: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d28: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d39: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d46: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141757d98: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x3b;
    *(uint8_t*)0x7fff001fecbe = 0xf1;
    *(uint8_t*)0x7fff001fecbd = 0xe0;
    *(uint8_t*)0x7fff001fecbc = 0xa5;
    *(uint8_t*)0x7fff001fecbb = 0x1d;
    *(uint8_t*)0x7fff001fecba = 0x6d;
    *(uint8_t*)0x7fff001fecb9 = 0x27;
    *(uint64_t*)0x7fff001fecb8 = v4231;

    // 0x141757e60: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t335;
    *(uint8_t*)0x7fff001fecb6 = t336;
    *(uint8_t*)0x7fff001fecb5 = t337;
    *(uint8_t*)0x7fff001fecb4 = t338;
    *(uint8_t*)0x7fff001fecb3 = t339;
    *(uint8_t*)0x7fff001fecb2 = t340;
    *(uint8_t*)0x7fff001fecb1 = t341;
    *(uint64_t*)0x7fff001fecb0 = v4347;

    // 0x141757eaa: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v4562;

    // 0x141757edf: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v4278;

    // 0x141757ee9: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xc1;
    *(uint8_t*)0x7fff001fed66 = 0xf5;
    *(uint8_t*)0x7fff001fed65 = 0x18;
    *(uint8_t*)0x7fff001fed64 = 0x3f;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0x94;
    *(uint8_t*)0x7fff001fed61 = 0x92;
    *(uint64_t*)0x7fff001fed60 = v4648;

    // 0x141757ef4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t342;
    *(uint8_t*)0x7fff001fed96 = t343;
    *(uint8_t*)0x7fff001fed95 = t344;
    *(uint8_t*)0x7fff001fed94 = t345;
    *(uint8_t*)0x7fff001fed93 = t346;
    *(uint8_t*)0x7fff001fed92 = t347;
    *(uint8_t*)0x7fff001fed91 = t348;
    *(uint64_t*)0x7fff001fed90 = v4661;

    // 0x141757eff: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v4674;

    // 0x141757f0a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t349;
    *(uint8_t*)0x7fff001fecee = t350;
    *(uint8_t*)0x7fff001feced = t351;
    *(uint8_t*)0x7fff001fecec = t352;
    *(uint8_t*)0x7fff001feceb = t353;
    *(uint8_t*)0x7fff001fecea = t354;
    *(uint8_t*)0x7fff001fece9 = t355;
    *(uint64_t*)0x7fff001fece8 = v4687;

    // 0x141757f1f: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t356;
    *(uint8_t*)0x7fff001fecce = t357;
    *(uint8_t*)0x7fff001feccd = t358;
    *(uint8_t*)0x7fff001feccc = t359;
    *(uint8_t*)0x7fff001feccb = t360;
    *(uint8_t*)0x7fff001fecca = t361;
    *(uint8_t*)0x7fff001fecc9 = t362;
    *(uint64_t*)0x7fff001fecc8 = v4702;

    // 0x141757f2d: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t363;
    *(uint8_t*)0x7fff001fecc6 = t364;
    *(uint8_t*)0x7fff001fecc5 = t365;
    *(uint8_t*)0x7fff001fecc4 = t366;
    *(uint8_t*)0x7fff001fecc3 = t367;
    *(uint8_t*)0x7fff001fecc2 = t368;
    *(uint8_t*)0x7fff001fecc1 = t369;
    *(uint64_t*)0x7fff001fecc0 = v4715;

    // 0x141757f3b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v4728;

    // 0x141757f49: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t377;
    *(uint8_t*)0x7fff001fecae = t378;
    *(uint8_t*)0x7fff001fecad = t379;
    *(uint8_t*)0x7fff001fecac = t380;
    *(uint8_t*)0x7fff001fecab = t381;
    *(uint8_t*)0x7fff001fecaa = t382;
    *(uint8_t*)0x7fff001feca9 = t383;
    *(uint64_t*)0x7fff001feca8 = v4741;

    // 0x141757f62: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fed57 = 0xc3;
    *(uint8_t*)0x7fff001fed56 = 0x9a;
    *(uint8_t*)0x7fff001fed55 = 0xe7;
    *(uint8_t*)0x7fff001fed54 = 0x5c;
    *(uint8_t*)0x7fff001fed53 = 0x78;
    *(uint8_t*)0x7fff001fed52 = 0xd9;
    *(uint8_t*)0x7fff001fed51 = 0x4f;
    *(uint64_t*)0x7fff001fed50 = v4758;

    // 0x141757f7c: cmp r10, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x141757fad: and r10d, esi
    *(bytes<0>*)<sym> = t385;

    // 0x141757fb3: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t386;
    *(uint8_t*)0x7fff001fed7e = t387;
    *(uint8_t*)0x7fff001fed7d = t388;
    *(uint8_t*)0x7fff001fed7c = t389;
    *(uint8_t*)0x7fff001fed7b = t390;
    *(uint8_t*)0x7fff001fed7a = t391;
    *(uint8_t*)0x7fff001fed79 = t392;
    *(uint64_t*)0x7fff001fed78 = v4853;

    // 0x14175803c: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t393;
    *(uint8_t*)0x7fff001fecf6 = t394;
    *(uint8_t*)0x7fff001fecf5 = t395;
    *(uint8_t*)0x7fff001fecf4 = t396;
    *(uint8_t*)0x7fff001fecf3 = t397;
    *(uint8_t*)0x7fff001fecf2 = t398;
    *(uint8_t*)0x7fff001fecf1 = t399;
    *(uint64_t*)0x7fff001fecf0 = v4888;

    // 0x14175809a: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5126;

    // 0x1417580bc: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2f = t400;

    // 0x1417580f7: and r10d, r11d
    *(bytes<0>*)<sym> = t401;

    // 0x1417580fa: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t402;
    *(uint8_t*)0x7fff001fee06 = t403;
    *(uint8_t*)0x7fff001fee05 = t404;
    *(uint8_t*)0x7fff001fee04 = t405;
    *(uint8_t*)0x7fff001fee03 = t406;
    *(uint8_t*)0x7fff001fee02 = t407;
    *(uint8_t*)0x7fff001fee01 = t408;
    *(uint64_t*)0x7fff001fee00 = v5227;

    // 0x1417581b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xc0;
    *(uint8_t*)0x7fff001fed0e = 0x8d;
    *(uint8_t*)0x7fff001fed0d = 0x8e;
    *(uint8_t*)0x7fff001fed0c = 0xdb;
    *(uint8_t*)0x7fff001fed0b = 0x4f;
    *(uint8_t*)0x7fff001fed0a = 0xab;
    *(uint8_t*)0x7fff001fed09 = 0x64;
    *(uint64_t*)0x7fff001fed08 = v5456;

    // 0x1417581d6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x56;
    *(uint8_t*)0x7fff001fed16 = 0xf1;
    *(uint8_t*)0x7fff001fed15 = 0x14;
    *(uint8_t*)0x7fff001fed14 = 0xb5;
    *(uint8_t*)0x7fff001fed13 = 0xdf;
    *(uint8_t*)0x7fff001fed12 = 0xf2;
    *(uint8_t*)0x7fff001fed11 = 0xe8;
    *(uint64_t*)0x7fff001fed10 = v5496;

    // 0x1417581e0: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x47;
    *(uint8_t*)0x7fff001fed8e = 0xd6;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xe2;
    *(uint8_t*)0x7fff001fed8b = 0x44;
    *(uint8_t*)0x7fff001fed8a = 0xe3;
    *(uint8_t*)0x7fff001fed89 = 0x2b;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141758200: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5548;

    // 0x141758227: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xc3;
    *(uint8_t*)0x7fff001fed06 = 0x9a;
    *(uint8_t*)0x7fff001fed05 = 0xe7;
    *(uint8_t*)0x7fff001fed04 = 0x5c;
    *(uint8_t*)0x7fff001fed03 = 0x78;
    *(uint8_t*)0x7fff001fed02 = 0xd9;
    *(uint8_t*)0x7fff001fed01 = 0x4f;
    *(uint64_t*)0x7fff001fed00 = v5305;

    // 0x141758261: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xe5;
    *(uint8_t*)0x7fff001fed1e = 0x4e;
    *(uint8_t*)0x7fff001fed1d = 0xec;
    *(uint8_t*)0x7fff001fed1c = 0x96;
    *(uint8_t*)0x7fff001fed1b = 0x1c;
    *(uint8_t*)0x7fff001fed1a = 0x20;
    *(uint8_t*)0x7fff001fed19 = 0x37;
    *(uint64_t*)0x7fff001fed18 = v5665;

    // 0x141758299: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5729;

    // 0x1417582a7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0xed;
    *(uint8_t*)0x7fff001fecde = 0x3a;
    *(uint8_t*)0x7fff001fecdd = 0xf6;
    *(uint8_t*)0x7fff001fecdc = 0xba;
    *(uint8_t*)0x7fff001fecdb = 0xb2;
    *(uint8_t*)0x7fff001fecda = 0x10;
    *(uint8_t*)0x7fff001fecd9 = 0xc3;
    *(uint64_t*)0x7fff001fecd8 = v5758;

    // 0x1417582b7: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v5538;

    // 0x1417582c1: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5565;

    // 0x14175838a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6019;

    // 0x1417583b6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6065;

    // 0x1417583d3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xc3;
    *(uint8_t*)0x7fff001fed2e = 0x9a;
    *(uint8_t*)0x7fff001fed2d = 0xe7;
    *(uint8_t*)0x7fff001fed2c = 0x5c;
    *(uint8_t*)0x7fff001fed2b = 0x78;
    *(uint8_t*)0x7fff001fed2a = 0xd9;
    *(uint8_t*)0x7fff001fed29 = 0x4f;
    *(uint64_t*)0x7fff001fed28 = v6093;

    // 0x1417583ec: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xc3;
    *(uint8_t*)0x7fff001fed36 = 0x9a;
    *(uint8_t*)0x7fff001fed35 = 0xe7;
    *(uint8_t*)0x7fff001fed34 = 0x5c;
    *(uint8_t*)0x7fff001fed33 = 0x78;
    *(uint8_t*)0x7fff001fed32 = 0xd9;
    *(uint8_t*)0x7fff001fed31 = 0x4f;
    *(uint64_t*)0x7fff001fed30 = v6110;

    // 0x141758417: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xc3;
    *(uint8_t*)0x7fff001fedc6 = 0x9a;
    *(uint8_t*)0x7fff001fedc5 = 0xe7;
    *(uint8_t*)0x7fff001fedc4 = 0x5c;
    *(uint8_t*)0x7fff001fedc3 = 0x78;
    *(uint8_t*)0x7fff001fedc2 = 0xd9;
    *(uint8_t*)0x7fff001fedc1 = 0x4f;
    *(uint64_t*)0x7fff001fedc0 = v6133;

    // 0x141758433: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6156;

    // 0x141758477: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6217;

    // 0x141758492: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x883fe23873c6a2d;

    // 0x1417584d2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x9f;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0xa;
    *(uint8_t*)0x7fff001fedbc = 0x9f;
    *(uint8_t*)0x7fff001fedbb = 0xa4;
    *(uint8_t*)0x7fff001fedba = 0xa5;
    *(uint8_t*)0x7fff001fedb9 = 0x4e;
    *(uint64_t*)0x7fff001fedb8 = v6329;

    // 0x14175850b: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6278;

    // 0x14175852c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t416;
    *(uint8_t*)0x7fff001fedce = t417;
    *(uint8_t*)0x7fff001fedcd = t418;
    *(uint8_t*)0x7fff001fedcc = t419;
    *(uint8_t*)0x7fff001fedcb = t420;
    *(uint8_t*)0x7fff001fedca = t421;
    *(uint8_t*)0x7fff001fedc9 = t422;
    *(uint64_t*)0x7fff001fedc8 = v6452;

    // 0x141758548: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x4e;
    *(uint8_t*)0x7fff001fedae = 0x51;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0x96;
    *(uint8_t*)0x7fff001fedab = 0xbe;
    *(uint8_t*)0x7fff001fedaa = 0xef;
    *(uint8_t*)0x7fff001feda9 = 0xcf;
    *(uint64_t*)0x7fff001feda8 = v6481;

    // 0x141758576: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t423;
    *(uint8_t*)0x7fff001fee1e = t424;
    *(uint8_t*)0x7fff001fee1d = t425;
    *(uint8_t*)0x7fff001fee1c = t426;
    *(uint8_t*)0x7fff001fee1b = t427;
    *(uint8_t*)0x7fff001fee1a = t428;
    *(uint8_t*)0x7fff001fee19 = t429;
    *(uint64_t*)0x7fff001fee18 = v6514;

    // 0x141758593: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6580;

    // 0x1417585ac: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6613;

    // 0x1417585e0: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t430;
    *(uint8_t*)0x7fff001fedde = t431;
    *(uint8_t*)0x7fff001feddd = t432;
    *(uint8_t*)0x7fff001feddc = t433;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v6674;

    // 0x1417585fa: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6730;

    // 0x14175861c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t437;
    *(uint8_t*)0x7fff001fede6 = t438;
    *(uint8_t*)0x7fff001fede5 = t439;
    *(uint8_t*)0x7fff001fede4 = t440;
    *(uint8_t*)0x7fff001fede3 = t441;
    *(uint8_t*)0x7fff001fede2 = t442;
    *(uint8_t*)0x7fff001fede1 = t443;
    *(uint64_t*)0x7fff001fede0 = v6782;

    // 0x14175862a: or eax, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x14175862d: lea r10d, [r14 + r12]
    *(bytes<0>*)<sym> = t444;

    // 0x14175865a: movzx edx, dl
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x141758660: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t447;
    *(uint8_t*)0x7fff001fed9e = t448;
    *(uint8_t*)0x7fff001fed9d = t449;
    *(uint8_t*)0x7fff001fed9c = t450;
    *(uint8_t*)0x7fff001fed9b = t451;
    *(uint8_t*)0x7fff001fed9a = t452;
    *(uint8_t*)0x7fff001fed99 = t453;
    *(uint64_t*)0x7fff001fed98 = v6869;

    // 0x14175866e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t454;
    *(uint8_t*)0x7fff001fed96 = t455;
    *(uint8_t*)0x7fff001fed95 = t456;
    *(uint8_t*)0x7fff001fed94 = t457;
    *(uint8_t*)0x7fff001fed93 = t458;
    *(uint8_t*)0x7fff001fed92 = t459;
    *(uint8_t*)0x7fff001fed91 = t460;
    *(uint64_t*)0x7fff001fed90 = v6891;

    // 0x14175867f: and r8d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x141758699: lea r9d, [rdi + rcx]
    *(bytes<0>*)<sym> = t462;

    // 0x14175869d: or edi, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x1417586a1: cmp eax, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x1417586a9: cmp r10d, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x1417586af: add r9d, edx
    *(bytes<0>*)<sym> = t464;

    // 0x1417586b5: and ebx, esi
    *(bytes<0>*)<sym> = t465;

    // 0x1417586b7: sub r9d, edi
    *(bytes<0>*)<sym> = t466;

    // 0x1417586ba: sub r9d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x1417586bd: and esi, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x1417586db: cmp r15d, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x1417586e2: add ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x1417586e4: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t471;

    // 0x1417586f2: cmp esi, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x1417586f7: add edi, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1417586f9: neg edi
    *(bytes<0>*)<sym> = t474;

    // 0x1417586fb: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t475;

    // 0x141758721: movzx eax, r8b
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x1417587a2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t478;
    *(uint8_t*)0x7fff001fee0e = t479;
    *(uint8_t*)0x7fff001fee0d = t480;
    *(uint8_t*)0x7fff001fee0c = t481;
    *(uint8_t*)0x7fff001fee0b = t482;
    *(uint8_t*)0x7fff001fee0a = t483;
    *(uint8_t*)0x7fff001fee09 = t484;
    *(uint64_t*)0x7fff001fee08 = v7365;

    // 0x1417587ad: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t478;
    *(uint8_t*)0x7fff001fee46 = t479;
    *(uint8_t*)0x7fff001fee45 = t480;
    *(uint8_t*)0x7fff001fee44 = t481;
    *(uint8_t*)0x7fff001fee43 = t482;
    *(uint8_t*)0x7fff001fee42 = t483;
    *(uint8_t*)0x7fff001fee41 = t484;
    *(uint64_t*)0x7fff001fee40 = v7365;

    // 0x1417587b1: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v6635;

    // 0x1417587bd: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
    *(uint64_t*)0x7fff001fee70 = v7402;

    // 0x1417587c6: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t499;
    *(uint8_t*)0x7fff001fee8e = t500;
    *(uint8_t*)0x7fff001fee8d = t501;
    *(uint8_t*)0x7fff001fee8c = t502;
    *(uint8_t*)0x7fff001fee8b = t503;
    *(uint8_t*)0x7fff001fee8a = t504;
    *(uint8_t*)0x7fff001fee89 = t505;
    *(uint64_t*)0x7fff001fee88 = v7415;

    // 0x1417587cb: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t506;
    *(uint8_t*)0x7fff001fee96 = t507;
    *(uint8_t*)0x7fff001fee95 = t508;
    *(uint8_t*)0x7fff001fee94 = t509;
    *(uint8_t*)0x7fff001fee93 = t510;
    *(uint8_t*)0x7fff001fee92 = t511;
    *(uint8_t*)0x7fff001fee91 = t512;
    *(uint64_t*)0x7fff001fee90 = v7314;

    // 0x1417587e5: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t513;
    *(uint8_t*)0x7fff001feece = t514;
    *(uint8_t*)0x7fff001feecd = t515;
    *(uint8_t*)0x7fff001feecc = t516;
    *(uint8_t*)0x7fff001feecb = t517;
    *(uint8_t*)0x7fff001feeca = t518;
    *(uint8_t*)0x7fff001feec9 = t519;
    *(uint64_t*)0x7fff001feec8 = v7468;

    // 0x141758802: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t520;
    *(uint8_t*)0x7fff001fef2e = t521;
    *(uint8_t*)0x7fff001fef2d = t522;
    *(uint8_t*)0x7fff001fef2c = t523;
    *(uint8_t*)0x7fff001fef2b = t524;
    *(uint8_t*)0x7fff001fef2a = t525;
    *(uint8_t*)0x7fff001fef29 = t526;
    *(uint64_t*)0x7fff001fef28 = v7501;

    // 0x141758848: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t527;
    *(uint8_t*)0x7fff001fef36 = t528;
    *(uint8_t*)0x7fff001fef35 = t529;
    *(uint8_t*)0x7fff001fef34 = t530;
    *(uint8_t*)0x7fff001fef33 = t531;
    *(uint8_t*)0x7fff001fef32 = t532;
    *(uint8_t*)0x7fff001fef31 = t533;
    *(uint64_t*)0x7fff001fef30 = v7579;

    // 0x1417588b1: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t534;
    *(uint8_t*)0x7fff001fef3e = t535;
    *(uint8_t*)0x7fff001fef3d = t536;
    *(uint8_t*)0x7fff001fef3c = t537;
    *(uint8_t*)0x7fff001fef3b = t538;
    *(uint8_t*)0x7fff001fef3a = t539;
    *(uint8_t*)0x7fff001fef39 = t540;
    *(uint64_t*)0x7fff001fef38 = v7703;

    // 0x1417588c8: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t541;
    *(uint8_t*)0x7fff001fef46 = t542;
    *(uint8_t*)0x7fff001fef45 = t543;
    *(uint8_t*)0x7fff001fef44 = t544;
    *(uint8_t*)0x7fff001fef43 = t545;
    *(uint8_t*)0x7fff001fef42 = t546;
    *(uint8_t*)0x7fff001fef41 = t547;
    *(uint64_t*)0x7fff001fef40 = v7726;

    // 0x1417588e8: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t548;
    *(uint8_t*)0x7fff001fef96 = t549;
    *(uint8_t*)0x7fff001fef95 = t550;
    *(uint8_t*)0x7fff001fef94 = t551;
    *(uint8_t*)0x7fff001fef93 = t552;
    *(uint8_t*)0x7fff001fef92 = t553;
    *(uint8_t*)0x7fff001fef91 = t554;
    *(uint64_t*)0x7fff001fef90 = v7761;

    // 0x141758908: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
    *(uint64_t*)0x7fff001fef98 = v7796;

    // 0x141758990: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v7949;

    // 0x1417589d7: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v8034;

    // 0x1417589ec: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v8055;

    // 0x141758a27: mov qword ptr [r12 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v8110;

    // 0x1403ecb5f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1403ecb64;

    // 0x1403ecb6c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1403ecb70;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v8305;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t576;
    *(uint8_t*)0x7fff001fefee = t577;
    *(uint8_t*)0x7fff001fefed = t578;
    *(uint8_t*)0x7fff001fefec = t579;
    *(uint8_t*)0x7fff001fefeb = t580;
    *(uint8_t*)0x7fff001fefea = t581;
    *(uint8_t*)0x7fff001fefe9 = t582;
    *(uint64_t*)0x7fff001fefe8 = v8313;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t583;
    *(uint8_t*)0x7fff001fefe6 = t584;
    *(uint8_t*)0x7fff001fefe5 = t585;
    *(uint8_t*)0x7fff001fefe4 = t586;
    *(uint8_t*)0x7fff001fefe3 = t587;
    *(uint8_t*)0x7fff001fefe2 = t588;
    *(uint8_t*)0x7fff001fefe1 = t589;
    *(uint64_t*)0x7fff001fefe0 = v8345;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t590;
    *(uint8_t*)0x7fff001fefde = t591;
    *(uint8_t*)0x7fff001fefdd = t592;
    *(uint8_t*)0x7fff001fefdc = t593;
    *(uint8_t*)0x7fff001fefdb = t594;
    *(uint8_t*)0x7fff001fefda = t595;
    *(uint8_t*)0x7fff001fefd9 = t596;
    *(uint64_t*)0x7fff001fefd8 = v8343;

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
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;
```
