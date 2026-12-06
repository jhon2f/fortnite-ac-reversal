# Devirtualized pseudocode — chain bdll_18039fd1b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039fd1b` |
| seed | `0x22e3b7026063f7f1` |
| insns_emulated | `4352` |
| expected_insns | `3887` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb92d03ea3cd45d48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1880 |
| raw mem_writes | 6341 |
| stmts after lifting | 3769 |
| constant-only writes before fold | 2087 |
| constant-only writes after fold  | 2087 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1473 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xb92d03ea3cd44b94
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x78bb7aeabba68be2
   rsp = 0x7fff001fef18
   rip = 0xb92d03ea3cd45d4a
```

## CSE common sub-expressions

```
    t1 = (v3043 * v3013)
    t2 = (v3258 ^ v3254)
    t3 = (v3260 * v3254)
    t4 = (v3271 >> 0x3c)
    t5 = (v3280 >> 0x20)
    t6 = (v3282 >> (zext<64>(extract<7:0>(v3273)) & 0x3f))
    t7 = (v3289 ^ v3267)
    t8 = (v3307 * v3254)
    t9 = (v3320 ^ v3318)
   t10 = (v3322 * v3318)
   t11 = (v3333 >> 0x3c)
   t12 = (v3342 >> 0x20)
   t13 = (v3344 >> (zext<64>(extract<7:0>(v3335)) & 0x3f))
   t14 = (v3351 ^ v3329)
   t15 = (v3358 * v3318)
   t16 = (v3365 ^ v3314)
   t17 = (v3378 ^ v3376)
   t18 = (v3391 * v3376)
   t19 = (v3402 >> 0x3c)
   t20 = (v3411 >> 0x20)
   t21 = (v3413 >> (zext<64>(extract<7:0>(v3404)) & 0x3f))
   t22 = (v3427 ^ v3369)
   t23 = (v3420 ^ v3398)
   t24 = (v3436 * v3376)
   t25 = (v3443 ^ v3314)
   t26 = (v3465 ^ v3447)
   t27 = (v3467 | v3429)
   t28 = (v3483 ^ v3481)
   t29 = (v3485 * v3481)
   t30 = (v3496 >> 0x3c)
   t31 = (v3505 >> 0x20)
   t32 = (v3507 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t33 = (v3514 ^ v3492)
   t34 = (v3521 * v3481)
   t35 = (v3528 ^ v3314)
   t36 = (v3539 ^ v3532)
   t37 = (v3541 | v3474)
   t38 = concat(0x0, ((v3567 == 1) ? 0x1 : 0x0))
   t39 = (v4360 ^ v4358)
   t40 = (v4364 * v4358)
   t41 = (v4375 >> 0x3c)
   t42 = (v4384 >> 0x20)
   t43 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t44 = (v4393 ^ v4371)
   t45 = (v4409 ^ v4407)
   t46 = (v4413 * v4407)
   t47 = (v4424 >> 0x3c)
   t48 = (v4433 >> 0x20)
   t49 = (v4435 >> (zext<64>(extract<7:0>(v4426)) & 0x3f))
   t50 = (v4400 * v4358)
   t51 = (v4442 ^ v4420)
   t52 = (v4453 * v4407)
   t53 = (v4449 ^ v4460)
   t54 = (v4473 ^ v4471)
   t55 = (v4486 * v4471)
   t56 = (v4497 >> 0x3c)
   t57 = (v4506 >> 0x20)
   t58 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t59 = (v4522 ^ v4464)
   t60 = (v4515 ^ v4493)
   t61 = (v4531 * v4471)
   t62 = (v4538 ^ v4460)
   t63 = (v4560 ^ v4542)
   t64 = (v4562 | v4524)
   t65 = concat(extract<63:8>(v4600), ((v4605 == 1) ? 0x1 : 0x0))
   t66 = (v4611 ^ v4609)
   t67 = (v4613 * v4609)
   t68 = (v4624 >> 0x3c)
   t69 = (v4633 >> 0x20)
   t70 = (v4635 >> (zext<64>(extract<7:0>(v4626)) & 0x3f))
   t71 = (v4642 ^ v4620)
   t72 = (v4649 * v4609)
   t73 = concat(extract<63:8>(v4600), 0x0)
   t74 = (v4656 ^ v4460)
   t75 = concat(0x0, ((v4682 == 1) ? 0x1 : 0x0))
   t76 = -(v4776)
   t77 = (v4790 * v4776)
   t78 = (v4941 + v4933)
   t79 = (v4981 + v2054)
   t80 = (v5018 + v5010)
   t81 = (v5010 + v2051)
   t82 = zext<?>(v5167)
   t83 = zext<?>(v5170)
   t84 = zext<?>(v5178)
   t85 = zext<?>(v5181)
   t86 = zext<?>(v5189)
   t87 = zext<?>(v5192)
   t88 = zext<?>(v5201)
   t89 = (v5218 >> 0x1f)
   t90 = zext<?>(v5229)
   t91 = zext<?>(v5232)
   t92 = zext<?>(v5265)
   t93 = zext<?>(v5268)
   t94 = zext<?>(v5286)
   t95 = (v5287 << 0x1f)
   t96 = (v5297 | v5202)
   t97 = zext<?>(v5311)
   t98 = (v5165 >> 0x3e)
   t99 = concat(0x0, (extract<7:0>(v5326) + zext<?>(v5335)))
  t100 = concat(extract<63:8>(v5233), 0x0)
  t101 = zext<?>(v5391)
  t102 = (v5392 << 0x3e)
  t103 = (v5304 & v5401)
  t104 = (v5403 - v5157)
  t105 = (v5410 + v5394)
  t106 = zext<?>(v5478)
  t107 = zext<?>(v5481)
  t108 = zext<?>(v5489)
  t109 = zext<?>(v5498)
  t110 = zext<?>(v5507)
  t111 = concat(0x0, (((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5550)
  t113 = zext<?>(v5567)
  t114 = concat(0x0, ((v5584 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5592)
  t116 = (v5601 << 0x1f)
  t117 = (v5603 | v5508)
  t118 = concat(0x0, extract<7:0>(v5326))
  t119 = concat(extract<63:8>(v5568), (((~(v5634) & ~(v5638)) == 1) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v5551), ((v5647 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, ((((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0) & ((v5647 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, (((((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0) & ((v5647 == 1) ? 0x1 : 0x0)) | (((~(v5634) & ~(v5638)) == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v5593), ((v5670 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((v5584 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0)))
  t125 = concat(0x0, ((((v5584 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5326)))
  t126 = concat(0x0, (((((v5584 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5326)) + (((((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0) & ((v5647 == 1) ? 0x1 : 0x0)) | (((~(v5634) & ~(v5638)) == 1) ? 0x1 : 0x0))))
  t127 = (v5610 & v5697)
  t128 = zext<?>(v5707)
  t129 = (v5708 << 0x3e)
  t130 = (v5699 - v5717)
  t131 = (v5719 + v5710)
  t132 = concat(extract<63:8>(v5508), 0x0)
  t133 = (v6500 ^ v6496)
  t134 = (v6502 * v6496)
  t135 = (v6513 >> 0x3c)
  t136 = (v6522 >> 0x20)
  t137 = (v6524 >> (zext<64>(extract<7:0>(v6515)) & 0x3f))
  t138 = (v6531 ^ v6509)
  t139 = (v6568 * v6496)
  t140 = (v6575 ^ v3314)
  t141 = (v6579 - v6366)
  t142 = (v6624 + v6616)
  t143 = (v6636 ^ v6634)
  t144 = (v6638 * v6634)
  t145 = (v6649 >> 0x3c)
  t146 = (v6658 >> 0x20)
  t147 = (v6660 >> (zext<64>(extract<7:0>(v6651)) & 0x3f))
  t148 = (v6667 ^ v6645)
  t149 = (v6674 * v6634)
  t150 = (v6681 ^ v4460)
  t151 = (v6685 - v6366)
  t152 = (v6736 + v6728)
  t153 = (v6792 ^ v6788)
  t154 = (v6794 * v6788)
  t155 = (v6805 >> 0x3c)
  t156 = (v6814 >> 0x20)
  t157 = (v6816 >> (zext<64>(extract<7:0>(v6807)) & 0x3f))
  t158 = (v6823 ^ v6801)
  t159 = (v6861 * v6788)
  t160 = (v6790 ^ v6872)
  t161 = (v6874 * v6872)
  t162 = (v6885 >> 0x3c)
  t163 = (v6894 >> 0x20)
  t164 = (v6896 >> (zext<64>(extract<7:0>(v6887)) & 0x3f))
  t165 = (v6903 ^ v6881)
  t166 = (v6910 * v6872)
  t167 = (v6917 ^ v6868)
  t168 = concat(extract<63:8>(v6887), ((v3567 == 0) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v6887), (((v3567 == 0) ? 0x1 : 0x0) | 0x1))
  t170 = (v6950 ^ v6921)
  t171 = (v6959 - v6952)
  t172 = zext<?>(v6970)
  t173 = (v6961 * v6973)
  t174 = (v6990 + v6952)
  t175 = (v6982 + v6998)
  t176 = (v7051 * v7057)
  t177 = (v7170 - v7172)
  t178 = (v7174 * v6973)
  t179 = (v7182 + v7172)
  t180 = (v7215 ^ v6921)
  t181 = (v7224 - v7217)
  t182 = (v7226 * v6973)
  t183 = (v7207 + v7217)
  t184 = (v7234 + v7238)
  t185 = (v7265 - v7217)
  t186 = (v7267 * v6973)
  t187 = (v7275 + v7238)
  t188 = (v7298 - v6952)
  t189 = (v7300 * v6973)
  t190 = (v7308 + v6998)
  t191 = (v7333 ^ v6921)
  t192 = (v7342 - v7335)
  t193 = (v7352 + v7344)
  t194 = (v7354 * v6973)
  t195 = (v7366 + v7335)
  t196 = (v7368 + v7362)
  t197 = concat(extract<63:8>(v6921), (extract<7:0>(v6921) ^ 0xab))
  t198 = concat(extract<63:8>(v6921), ((extract<7:0>(v6921) ^ 0xab) + 0xa3))
  t199 = zext<?>(v7500)
  t200 = (v9398 ^ v9396)
  t201 = (v9400 * v9396)
  t202 = (v9411 >> 0x3c)
  t203 = (v9420 >> 0x20)
  t204 = (v9422 >> (zext<64>(extract<7:0>(v9413)) & 0x3f))
  t205 = (v9438 ^ v9436)
  t206 = (v9440 * v9436)
  t207 = (v9451 >> 0x3c)
  t208 = (v9460 >> 0x20)
  t209 = (v9462 >> (zext<64>(extract<7:0>(v9453)) & 0x3f))
  t210 = (v9429 ^ v9407)
  t211 = (v9476 * v9396)
  t212 = (v9469 ^ v9447)
  t213 = (v9487 * v9436)
  t214 = (v9494 ^ v9483)
  t215 = concat(0x0, ((v9558 == 1) ? 0x1 : 0x0))
  t216 = (v9571 ^ v9569)
  t217 = (v9573 * v9569)
  t218 = (v9584 >> 0x3c)
  t219 = (v9593 >> 0x20)
  t220 = (v9595 >> (zext<64>(extract<7:0>(v9586)) & 0x3f))
  t221 = (v9602 ^ v9580)
  t222 = (v9609 * v9569)
  t223 = (v9616 ^ v9483)
  t224 = concat(0x0, ((v9642 == 1) ? 0x1 : 0x0))
  t225 = (v9648 ^ v9646)
  t226 = (v9650 * v9646)
  t227 = (v9661 >> 0x3c)
  t228 = (v9670 >> 0x20)
  t229 = (v9672 >> (zext<64>(extract<7:0>(v9663)) & 0x3f))
  t230 = (v9679 ^ v9657)
  t231 = (v9686 * v9646)
  t232 = (v9693 ^ v9483)
  t233 = concat(0x0, ((v9712 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v9718)
  t235 = (v8447 ^ v9746)
  t236 = (v9748 * v9746)
  t237 = (v9759 >> 0x3c)
  t238 = (v9768 >> 0x20)
  t239 = (v9770 >> (zext<64>(extract<7:0>(v9761)) & 0x3f))
  t240 = (v9777 ^ v9755)
  t241 = (v9784 * v9746)
  t242 = (v9791 ^ v9483)
  t243 = (v9831 + v9823)
  t244 = zext<?>(v10846)
  t245 = (v10867 >> 0x16)
  t246 = zext<?>(v10894)
  t247 = zext<?>(v10897)
  t248 = zext<?>(v10905)
  t249 = zext<?>(v10915)
  t250 = zext<?>(v10923)
  t251 = zext<?>(v10932)
  t252 = (v10940 >> 0x17)
  t253 = zext<?>(v10958)
  t254 = zext<?>(v10961)
  t255 = zext<?>(v11013)
  t256 = zext<?>(v11039)
  t257 = zext<?>(v11055)
  t258 = zext<?>(v11064)
  t259 = (v11056 << 0x17)
  t260 = (v10933 | v11072)
  t261 = (v10826 >> 0x2d)
  t262 = (v11111 >> 0x2e)
  t263 = concat(0x0, (((~(v11138) & ~(v11142)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v11177)
  t265 = zext<?>(v11256)
  t266 = zext<?>(v11273)
  t267 = (v11290 & v11079)
  t268 = zext<?>(v11299)
  t269 = (v11300 << 0x2e)
  t270 = (v11292 | v11308)
  t271 = (v11369 - v11315)
  t272 = (v11367 >> 0x25)
  t273 = (v11379 + v11315)
  t274 = (v11405 & v11440)
  t275 = (v11395 & v11440)
  t276 = (v11456 & v11440)
  t277 = (v11397 + v11465)
  t278 = (v11407 >> 0x26)
  t279 = concat(0x0, (((~(v11498) & ~(v11502)) == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v11506)
  t281 = (v11467 & v11440)
  t282 = zext<?>(v11530)
  t283 = zext<?>(v11573)
  t284 = zext<?>(v11582)
  t285 = (v11583 << 0x26)
  t286 = (v11591 | v11515)
  t287 = (v11605 * v11607)
  t288 = (v11607 - v11598)
  t289 = (v11648 - v11640)
  t290 = (v11315 - v11640)
  t291 = (v11806 + v11814)
  t292 = (v11865 * v11814)
  t293 = (v11867 + v11806)
  t294 = (v11961 * v11814)
  t295 = (v11963 + v11806)
  t296 = (v12078 - v8432)
  t297 = (v12080 - v8545)
  t298 = (v12104 + v12112)
  t299 = (v12267 - v12259)
  t300 = (v12277 + v12269)
  t301 = (v11609 - v11640)
  t302 = (v12919 + v9795)
  t303 = (v13362 * v13360)
  t304 = (v13368 >> 0x20)
  t305 = (v13377 >> 0x3c)
  t306 = (v13370 >> (zext<64>(extract<7:0>(v13379)) & 0x3f))
  t307 = (v13386 ^ v13364)
  t308 = (v13393 * v13360)
  t309 = (v13400 ^ v13350)
  t310 = (v13352 * v13404)
  t311 = -(v13437)
  t312 = (v13356 * v13404)
  t313 = -(v13453)
  t314 = (v13358 * v13404)
  t315 = (v13475 * v13404)
  t316 = (v13481 ^ v13350)
  t317 = (v13483 ^ v13477)
  t318 = -(v13469)
  t319 = (v13354 * v13404)
  t320 = (v13522 - v13518)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2247)
  t378 = extract<55:48>(v2247)
  t379 = extract<47:40>(v2247)
  t380 = extract<39:32>(v2247)
  t381 = extract<31:24>(v2247)
  t382 = extract<23:16>(v2247)
  t383 = extract<15:8>(v2247)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v3013)
  t406 = extract<55:48>(v3013)
  t407 = extract<47:40>(v3013)
  t408 = extract<39:32>(v3013)
  t409 = extract<31:24>(v3013)
  t410 = extract<23:16>(v3013)
  t411 = extract<15:8>(v3013)
  t412 = extract<63:56>(v3256)
  t413 = extract<55:48>(v3256)
  t414 = extract<47:40>(v3256)
  t415 = extract<39:32>(v3256)
  t416 = extract<31:24>(v3256)
  t417 = extract<23:16>(v3256)
  t418 = extract<15:8>(v3256)
  t419 = extract<63:56>(v3314)
  t420 = extract<55:48>(v3314)
  t421 = extract<47:40>(v3314)
  t422 = extract<39:32>(v3314)
  t423 = extract<31:24>(v3314)
  t424 = extract<23:16>(v3314)
  t425 = extract<15:8>(v3314)
  t426 = ((v3567 == 0) ? 0x1 : 0x0)
  t427 = extract<63:56>(v4411)
  t428 = extract<55:48>(v4411)
  t429 = extract<47:40>(v4411)
  t430 = extract<39:32>(v4411)
  t431 = extract<31:24>(v4411)
  t432 = extract<23:16>(v4411)
  t433 = extract<15:8>(v4411)
  t434 = extract<63:56>(v4460)
  t435 = extract<55:48>(v4460)
  t436 = extract<47:40>(v4460)
  t437 = extract<39:32>(v4460)
  t438 = extract<31:24>(v4460)
  t439 = extract<23:16>(v4460)
  t440 = extract<15:8>(v4460)
  t441 = (v4667 - v4674)
  t442 = extract<63:56>(v4943)
  t443 = extract<55:48>(v4943)
  t444 = extract<47:40>(v4943)
  t445 = extract<39:32>(v4943)
  t446 = extract<31:24>(v4943)
  t447 = extract<23:16>(v4943)
  t448 = extract<15:8>(v4943)
  t449 = extract<63:56>(v4989)
  t450 = extract<55:48>(v4989)
  t451 = extract<47:40>(v4989)
  t452 = extract<39:32>(v4989)
  t453 = extract<31:24>(v4989)
  t454 = extract<23:16>(v4989)
  t455 = extract<15:8>(v4989)
  t456 = extract<63:56>(v5020)
  t457 = extract<55:48>(v5020)
  t458 = extract<47:40>(v5020)
  t459 = extract<39:32>(v5020)
  t460 = extract<31:24>(v5020)
  t461 = extract<23:16>(v5020)
  t462 = extract<15:8>(v5020)
  t463 = extract<63:56>(v5039)
  t464 = extract<55:48>(v5039)
  t465 = extract<47:40>(v5039)
  t466 = extract<39:32>(v5039)
  t467 = extract<31:24>(v5039)
  t468 = extract<23:16>(v5039)
  t469 = extract<15:8>(v5039)
  t470 = extract<63:56>(v5118)
  t471 = extract<55:48>(v5118)
  t472 = extract<47:40>(v5118)
  t473 = extract<39:32>(v5118)
  t474 = extract<31:24>(v5118)
  t475 = extract<23:16>(v5118)
  t476 = extract<15:8>(v5118)
  t477 = extract<63:56>(v5131)
  t478 = extract<55:48>(v5131)
  t479 = extract<47:40>(v5131)
  t480 = extract<39:32>(v5131)
  t481 = extract<31:24>(v5131)
  t482 = extract<23:16>(v5131)
  t483 = extract<15:8>(v5131)
  t484 = extract<63:56>(v5144)
  t485 = extract<55:48>(v5144)
  t486 = extract<47:40>(v5144)
  t487 = extract<39:32>(v5144)
  t488 = extract<31:24>(v5144)
  t489 = extract<23:16>(v5144)
  t490 = extract<15:8>(v5144)
  t491 = extract<31:0>(v5165)
  t492 = (v5167 & 0x7fffffff)
  t493 = (v5178 & 0x7fffffff)
  t494 = (v5189 + 0x8)
  t495 = (v5192 & 0x7fffffff)
  t496 = extract<31:0>(v5222)
  t497 = (v5229 & 0x7fffffff)
  t498 = (v5265 & 0x7fffffff)
  t499 = (v5201 - v5181)
  t500 = (extract<31:0>(v5222) + zext<?>(v5278))
  t501 = (v5286 & 0x7fffffff)
  t502 = (v5311 - v5268)
  t503 = (extract<7:0>(v5326) + zext<?>(v5335))
  t504 = zext<?>(v5390)
  t505 = extract<31:0>(v5220)
  t506 = (v5478 & 0x7fffffff)
  t507 = (v5489 + 0x8)
  t508 = (v5498 & 0x7fffffff)
  t509 = -(v5481)
  t510 = (extract<31:0>(v5222) + extract<31:0>(v5548))
  t511 = (0x7fffffff & v5550)
  t512 = (v5507 - 0x8)
  t513 = (v5550 + extract<31:0>(v5590))
  t514 = -(v5567)
  t515 = (v5550 & 0x7fffffff)
  t516 = (v5592 & 0x7fffffff)
  t517 = (((((v5584 == 1) ? 0x1 : 0x0) & ((v5670 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5326)) + (((((~(v5542) & ~(v5546)) == 1) ? 0x1 : 0x0) & ((v5647 == 1) ? 0x1 : 0x0)) | (((~(v5634) & ~(v5638)) == 1) ? 0x1 : 0x0)))
  t518 = zext<?>(v5706)
  t519 = (((v3567 == 0) ? 0x1 : 0x0) | 0x1)
  t520 = zext<?>(v6969)
  t521 = extract<63:56>(v7006)
  t522 = extract<55:48>(v7006)
  t523 = extract<47:40>(v7006)
  t524 = extract<39:32>(v7006)
  t525 = extract<31:24>(v7006)
  t526 = extract<23:16>(v7006)
  t527 = extract<15:8>(v7006)
  t528 = extract<63:56>(v7151)
  t529 = extract<55:48>(v7151)
  t530 = extract<47:40>(v7151)
  t531 = extract<39:32>(v7151)
  t532 = extract<31:24>(v7151)
  t533 = extract<23:16>(v7151)
  t534 = extract<15:8>(v7151)
  t535 = extract<63:56>(v7186)
  t536 = extract<55:48>(v7186)
  t537 = extract<47:40>(v7186)
  t538 = extract<39:32>(v7186)
  t539 = extract<31:24>(v7186)
  t540 = extract<23:16>(v7186)
  t541 = extract<15:8>(v7186)
  t542 = extract<63:56>(v7246)
  t543 = extract<55:48>(v7246)
  t544 = extract<47:40>(v7246)
  t545 = extract<39:32>(v7246)
  t546 = extract<31:24>(v7246)
  t547 = extract<23:16>(v7246)
  t548 = extract<15:8>(v7246)
  t549 = extract<63:56>(v7279)
  t550 = extract<55:48>(v7279)
  t551 = extract<47:40>(v7279)
  t552 = extract<39:32>(v7279)
  t553 = extract<31:24>(v7279)
  t554 = extract<23:16>(v7279)
  t555 = extract<15:8>(v7279)
  t556 = extract<63:56>(v7312)
  t557 = extract<55:48>(v7312)
  t558 = extract<47:40>(v7312)
  t559 = extract<39:32>(v7312)
  t560 = extract<31:24>(v7312)
  t561 = extract<23:16>(v7312)
  t562 = extract<15:8>(v7312)
  t563 = extract<63:56>(v7376)
  t564 = extract<55:48>(v7376)
  t565 = extract<47:40>(v7376)
  t566 = extract<39:32>(v7376)
  t567 = extract<31:24>(v7376)
  t568 = extract<23:16>(v7376)
  t569 = extract<15:8>(v7376)
  t570 = extract<31:0>(v7492)
  t571 = extract<63:56>(v8077)
  t572 = extract<55:48>(v8077)
  t573 = extract<47:40>(v8077)
  t574 = extract<39:32>(v8077)
  t575 = extract<31:24>(v8077)
  t576 = extract<23:16>(v8077)
  t577 = extract<15:8>(v8077)
  t578 = extract<63:56>(v8366)
  t579 = extract<55:48>(v8366)
  t580 = extract<47:40>(v8366)
  t581 = extract<39:32>(v8366)
  t582 = extract<31:24>(v8366)
  t583 = extract<23:16>(v8366)
  t584 = extract<15:8>(v8366)
  t585 = extract<63:56>(v8393)
  t586 = extract<55:48>(v8393)
  t587 = extract<47:40>(v8393)
  t588 = extract<39:32>(v8393)
  t589 = extract<31:24>(v8393)
  t590 = extract<23:16>(v8393)
  t591 = extract<15:8>(v8393)
  t592 = extract<63:56>(v8406)
  t593 = extract<55:48>(v8406)
  t594 = extract<47:40>(v8406)
  t595 = extract<39:32>(v8406)
  t596 = extract<31:24>(v8406)
  t597 = extract<23:16>(v8406)
  t598 = extract<15:8>(v8406)
  t599 = extract<63:56>(v8419)
  t600 = extract<55:48>(v8419)
  t601 = extract<47:40>(v8419)
  t602 = extract<39:32>(v8419)
  t603 = extract<31:24>(v8419)
  t604 = extract<23:16>(v8419)
  t605 = extract<15:8>(v8419)
  t606 = extract<63:56>(v8434)
  t607 = extract<55:48>(v8434)
  t608 = extract<47:40>(v8434)
  t609 = extract<39:32>(v8434)
  t610 = extract<31:24>(v8434)
  t611 = extract<23:16>(v8434)
  t612 = extract<15:8>(v8434)
  t613 = extract<63:56>(v8449)
  t614 = extract<55:48>(v8449)
  t615 = extract<47:40>(v8449)
  t616 = extract<39:32>(v8449)
  t617 = extract<31:24>(v8449)
  t618 = extract<23:16>(v8449)
  t619 = extract<15:8>(v8449)
  t620 = extract<63:56>(v8447)
  t621 = extract<55:48>(v8447)
  t622 = extract<47:40>(v8447)
  t623 = extract<39:32>(v8447)
  t624 = extract<31:24>(v8447)
  t625 = extract<23:16>(v8447)
  t626 = extract<15:8>(v8447)
  t627 = (v9536 - v9543)
  t628 = (v9620 - v9627)
  t629 = (v9697 - v9704)
  t630 = (extract<31:0>(v9716) & extract<31:0>(v9644))
  t631 = extract<63:56>(v9795)
  t632 = extract<55:48>(v9795)
  t633 = extract<47:40>(v9795)
  t634 = extract<39:32>(v9795)
  t635 = extract<31:24>(v9795)
  t636 = extract<23:16>(v9795)
  t637 = extract<15:8>(v9795)
  t638 = extract<31:0>(v10826)
  t639 = (v10894 & 0x7fffff)
  t640 = (v10846 & 0x7fffff)
  t641 = (v10846 + 0x268be2)
  t642 = (v10923 & 0x7fffff)
  t643 = extract<31:0>(v10942)
  t644 = (extract<31:0>(v10942) & 0x7fffff)
  t645 = (v10958 & 0x7fffff)
  t646 = (v10932 - v10915)
  t647 = ((v10958 + 0x75d577) + zext<?>(v11049))
  t648 = (0x7fffff & v11055)
  t649 = (v10961 - v11013)
  t650 = extract<31:0>(v11144)
  t651 = extract<31:0>(v11113)
  t652 = (v11064 - v11039)
  t653 = ((v11256 + v11177) + zext<?>(v11267))
  t654 = (v11273 + 0x1e2ed)
  t655 = (v11442 - v11449)
  t656 = extract<31:0>(v11482)
  t657 = (v11515 - v11465)
  t658 = ((v11506 + extract<31:0>(v11504)) + zext<?>(v11524))
  t659 = (v11449 - v11458)
  t660 = extract<63:56>(v11432)
  t661 = extract<55:48>(v11432)
  t662 = extract<47:40>(v11432)
  t663 = extract<39:32>(v11432)
  t664 = extract<31:24>(v11432)
  t665 = extract<23:16>(v11432)
  t666 = extract<15:8>(v11432)
  t667 = (v11530 - zext<?>(v11541))
  t668 = (v11573 + 0x1e2edeb)
  t669 = extract<63:56>(v11744)
  t670 = extract<55:48>(v11744)
  t671 = extract<47:40>(v11744)
  t672 = extract<39:32>(v11744)
  t673 = extract<31:24>(v11744)
  t674 = extract<23:16>(v11744)
  t675 = extract<15:8>(v11744)
  t676 = extract<63:56>(v12446)
  t677 = extract<55:48>(v12446)
  t678 = extract<47:40>(v12446)
  t679 = extract<39:32>(v12446)
  t680 = extract<31:24>(v12446)
  t681 = extract<23:16>(v12446)
  t682 = extract<15:8>(v12446)
  t683 = extract<63:56>(v12927)
  t684 = extract<55:48>(v12927)
  t685 = extract<47:40>(v12927)
  t686 = extract<39:32>(v12927)
  t687 = extract<31:24>(v12927)
  t688 = extract<23:16>(v12927)
  t689 = extract<15:8>(v12927)
  t690 = extract<63:56>(v13172)
  t691 = extract<55:48>(v13172)
  t692 = extract<47:40>(v13172)
  t693 = extract<39:32>(v13172)
  t694 = extract<31:24>(v13172)
  t695 = extract<23:16>(v13172)
  t696 = extract<15:8>(v13172)
  t697 = extract<63:56>(v13176)
  t698 = extract<55:48>(v13176)
  t699 = extract<47:40>(v13176)
  t700 = extract<39:32>(v13176)
  t701 = extract<31:24>(v13176)
  t702 = extract<23:16>(v13176)
  t703 = extract<15:8>(v13176)
  t704 = extract<63:56>(v13196)
  t705 = extract<55:48>(v13196)
  t706 = extract<47:40>(v13196)
  t707 = extract<39:32>(v13196)
  t708 = extract<31:24>(v13196)
  t709 = extract<23:16>(v13196)
  t710 = extract<15:8>(v13196)
  t711 = extract<63:56>(v13186)
  t712 = extract<55:48>(v13186)
  t713 = extract<47:40>(v13186)
  t714 = extract<39:32>(v13186)
  t715 = extract<31:24>(v13186)
  t716 = extract<23:16>(v13186)
  t717 = extract<15:8>(v13186)
  t718 = extract<63:56>(v13192)
  t719 = extract<55:48>(v13192)
  t720 = extract<47:40>(v13192)
  t721 = extract<39:32>(v13192)
  t722 = extract<31:24>(v13192)
  t723 = extract<23:16>(v13192)
  t724 = extract<15:8>(v13192)
  t725 = extract<63:56>(v13150)
  t726 = extract<55:48>(v13150)
  t727 = extract<47:40>(v13150)
  t728 = extract<39:32>(v13150)
  t729 = extract<31:24>(v13150)
  t730 = extract<23:16>(v13150)
  t731 = extract<15:8>(v13150)
  t732 = extract<63:56>(v13206)
  t733 = extract<55:48>(v13206)
  t734 = extract<47:40>(v13206)
  t735 = extract<39:32>(v13206)
  t736 = extract<31:24>(v13206)
  t737 = extract<23:16>(v13206)
  t738 = extract<15:8>(v13206)
  t739 = extract<63:56>(v13184)
  t740 = extract<55:48>(v13184)
  t741 = extract<47:40>(v13184)
  t742 = extract<39:32>(v13184)
  t743 = extract<31:24>(v13184)
  t744 = extract<23:16>(v13184)
  t745 = extract<15:8>(v13184)
  t746 = extract<63:56>(v13156)
  t747 = extract<55:48>(v13156)
  t748 = extract<47:40>(v13156)
  t749 = extract<39:32>(v13156)
  t750 = extract<31:24>(v13156)
  t751 = extract<23:16>(v13156)
  t752 = extract<15:8>(v13156)
  t753 = extract<63:56>(v13469)
  t754 = extract<55:48>(v13469)
  t755 = extract<47:40>(v13469)
  t756 = extract<39:32>(v13469)
  t757 = extract<31:24>(v13469)
  t758 = extract<23:16>(v13469)
  t759 = extract<15:8>(v13469)
  t760 = extract<63:56>(v13518)
  t761 = extract<55:48>(v13518)
  t762 = extract<47:40>(v13518)
  t763 = extract<39:32>(v13518)
  t764 = extract<31:24>(v13518)
  t765 = extract<23:16>(v13518)
  t766 = extract<15:8>(v13518)
  t767 = extract<63:56>(v13490)
  t768 = extract<55:48>(v13490)
  t769 = extract<47:40>(v13490)
  t770 = extract<39:32>(v13490)
  t771 = extract<31:24>(v13490)
  t772 = extract<23:16>(v13490)
  t773 = extract<15:8>(v13490)
  t774 = extract<7:0>(v13535)
  t775 = (0x2 * extract<7:0>(v13535))
  t776 = (0x3 * extract<7:0>(v13535))
  t777 = (0x4 * extract<7:0>(v13535))
  t778 = (0x5 * extract<7:0>(v13535))
  t779 = (0x6 * extract<7:0>(v13535))
  t780 = (0x7 * extract<7:0>(v13535))
  t781 = (0x8 * extract<7:0>(v13535))
  t782 = (0x9 * extract<7:0>(v13535))
  t783 = (0xa * extract<7:0>(v13535))
  t784 = (0xb * extract<7:0>(v13535))
  t785 = (0xc * extract<7:0>(v13535))
  t786 = (0xd * extract<7:0>(v13535))
  t787 = (0xe * extract<7:0>(v13535))
  t788 = (0xf * extract<7:0>(v13535))
  t789 = (0x10 * extract<7:0>(v13535))
  t790 = (0x11 * extract<7:0>(v13535))
  t791 = (0x12 * extract<7:0>(v13535))
  t792 = (0x13 * extract<7:0>(v13535))
  t793 = (0x14 * extract<7:0>(v13535))
  t794 = (0x15 * extract<7:0>(v13535))
  t795 = (0x16 * extract<7:0>(v13535))
  t796 = (0x17 * extract<7:0>(v13535))
  t797 = (0x18 * extract<7:0>(v13535))
  t798 = (0x19 * extract<7:0>(v13535))
  t799 = (0x1a * extract<7:0>(v13535))
  t800 = (0x1b * extract<7:0>(v13535))
  t801 = (0x1c * extract<7:0>(v13535))
  t802 = (0x1d * extract<7:0>(v13535))
  t803 = (0x1e * extract<7:0>(v13535))
  t804 = (0x1f * extract<7:0>(v13535))
  t805 = (0x20 * extract<7:0>(v13535))
  t806 = (0x21 * extract<7:0>(v13535))
  t807 = (0x22 * extract<7:0>(v13535))
  t808 = (0x23 * extract<7:0>(v13535))
  t809 = (0x24 * extract<7:0>(v13535))
  t810 = (0x25 * extract<7:0>(v13535))
  t811 = (0x26 * extract<7:0>(v13535))
  t812 = (0x27 * extract<7:0>(v13535))
  t813 = (0x28 * extract<7:0>(v13535))
  t814 = (0x29 * extract<7:0>(v13535))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18114499f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180755cc4: mov rbp, rsp
    rbp = v2770;

    // 0x180755cce: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180755cdd: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180755d09: mov r14, rsi
    r14 = v2838;

    // 0x180755d10: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180755d43: mov rsi, rcx
    rsi = v2893;

    // 0x180755d46: mov r8, rcx
    r8 = v2893;

    // 0x180755d49: xor rsi, rdx
    rsi = v2895;

    // 0x180755d50: mov rcx, rsi
    rcx = v2908;

    // 0x180755d57: mov rdi, rsi
    rdi = v2908;

    // 0x180755d6e: mov r11, rcx
    r11 = v2939;

    // 0x180755d78: mov r9, rdi
    r9 = v2956;

    // 0x180755d85: mov rdx, r8
    rdx = v2899;

    // 0x180755d88: xor rdx, rax
    rdx = v2962;

    // 0x180755d8f: mov rcx, rdx
    rcx = v2973;

    // 0x180755d96: mov rdi, rdx
    rdi = v2973;

    // 0x180755da7: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180755dcb: imul rax, rcx
    rax = t1;

    // 0x180755dcf: mov r14, rax
    r14 = v3050;

    // 0x180755df7: mov rdx, r8
    rdx = v2899;

    // 0x180755dfe: xor rdx, rax
    rdx = v3092;

    // 0x180755e05: mov rcx, rdx
    rcx = v3114;

    // 0x180755e0c: mov rdi, rdx
    rdi = v3114;

    // 0x180755e20: mov r15, r9
    r15 = v2960;

    // 0x180755e4b: mov rdi, r8
    rdi = v2899;

    // 0x180755e4e: xor rdi, rdx
    rdi = v3214;

    // 0x180755e55: mov rcx, rdi
    rcx = v3225;

    // 0x180755e5c: mov rax, rdi
    rax = v3225;

    // 0x180755e70: mov rsi, r14
    rsi = v3054;

    // 0x180755e73: mov r9, r14
    r9 = v3054;

    // 0x180755e76: xor r9, r8
    r9 = t2;

    // 0x180755e79: imul r9, r8
    r9 = t3;

    // 0x180755e7d: mov rcx, r9
    rcx = v3267;

    // 0x180755e80: shr rcx, 0x3c
    rcx = t4;

    // 0x180755e84: mov r14, r9
    r14 = v3267;

    // 0x180755e87: shr r14, 0x20
    r14 = t5;

    // 0x180755e8b: shr r14, cl
    r14 = t6;

    // 0x180755e95: xor r14, r9
    r14 = t7;

    // 0x180755e98: imul r14, r8
    r14 = t8;

    // 0x180755ea6: mov r8, rsi
    r8 = v3256;

    // 0x180755ea9: xor r8, rdi
    r8 = t9;

    // 0x180755eac: imul r8, rdi
    r8 = t10;

    // 0x180755eb0: mov rcx, r8
    rcx = v3329;

    // 0x180755eb3: shr rcx, 0x3c
    rcx = t11;

    // 0x180755eb7: mov rdx, r8
    rdx = v3329;

    // 0x180755eba: shr rdx, 0x20
    rdx = t12;

    // 0x180755ebe: shr rdx, cl
    rdx = t13;

    // 0x180755ec1: xor rdx, r8
    rdx = t14;

    // 0x180755ec4: imul rdx, rdi
    rdx = t15;

    // 0x180755ec8: xor rdx, r14
    rdx = t16;

    // 0x180755ed5: mov r8, rsi
    r8 = v3256;

    // 0x180755edf: xor r8, rdi
    r8 = t17;

    // 0x180755ee2: imul r8, rdi
    r8 = t18;

    // 0x180755ee6: mov rcx, r8
    rcx = v3398;

    // 0x180755ee9: shr rcx, 0x3c
    rcx = t19;

    // 0x180755eed: mov r9, r8
    r9 = v3398;

    // 0x180755ef0: shr r9, 0x20
    r9 = t20;

    // 0x180755ef4: shr r9, cl
    r9 = t21;

    // 0x180755f01: xor rcx, rdx
    rcx = t22;

    // 0x180755f04: xor r9, r8
    r9 = t23;

    // 0x180755f07: imul r9, rdi
    r9 = t24;

    // 0x180755f0b: xor r9, r14
    r9 = t25;

    // 0x180755f1c: xor rdx, r9
    rdx = t26;

    // 0x180755f1f: or rdx, rcx
    rdx = t27;

    // 0x180755f2c: mov r8, rsi
    r8 = v3256;

    // 0x180755f2f: xor r8, rdi
    r8 = t28;

    // 0x180755f32: imul r8, rdi
    r8 = t29;

    // 0x180755f36: mov rcx, r8
    rcx = v3492;

    // 0x180755f39: shr rcx, 0x3c
    rcx = t30;

    // 0x180755f3d: mov r9, r8
    r9 = v3492;

    // 0x180755f40: shr r9, 0x20
    r9 = t31;

    // 0x180755f44: shr r9, cl
    r9 = t32;

    // 0x180755f47: xor r9, r8
    r9 = t33;

    // 0x180755f4a: imul r9, rdi
    r9 = t34;

    // 0x180755f4e: xor r9, r14
    r9 = t35;

    // 0x180755f5b: xor rcx, r9
    rcx = t36;

    // 0x180755f63: or rcx, rdx
    rcx = t37;

    // 0x180755f66: sete sil
    rsi = t38;

    // 0x180755f9f: mov r9, r10
    r9 = v2853;

    // 0x180755fa2: mov rdi, r10
    rdi = v2853;

    // 0x180755fa5: xor rdi, rdx
    rdi = v3636;

    // 0x180755fac: mov rcx, rdi
    rcx = v3649;

    // 0x180755fb3: mov rax, rdi
    rax = v3649;

    // 0x180755fca: mov r8, r10
    r8 = v2853;

    // 0x180755fcd: xor r8, rdi
    r8 = v3685;

    // 0x180755fd4: mov rcx, r8
    rcx = v3696;

    // 0x180755fdb: mov rsi, r8
    rsi = v3696;

    // 0x180756013: mov rdi, r10
    rdi = v2853;

    // 0x180756016: xor rdi, rax
    rdi = v3776;

    // 0x18075601d: mov rcx, rdi
    rcx = v3787;

    // 0x180756024: mov r8, rdi
    r8 = v3787;

    // 0x180756067: mov rdi, r10
    rdi = v2853;

    // 0x18075606a: xor rdi, rdx
    rdi = v3890;

    // 0x180756071: mov rcx, rdi
    rcx = v3901;

    // 0x180756078: mov r10, rdi
    r10 = v3901;

    // 0x1807560c2: mov r15, rbx
    r15 = v2805;

    // 0x1807560d5: mov rdi, r9
    rdi = v3638;

    // 0x1807560d8: xor rdi, rdx
    rdi = v4021;

    // 0x1807560df: mov rcx, rdi
    rcx = v4032;

    // 0x1807560e6: mov rsi, rdi
    rsi = v4032;

    // 0x1807560fa: mov rbx, r9
    rbx = v3638;

    // 0x1807560fd: xor rbx, r10
    rbx = v4061;

    // 0x180756104: mov rcx, rbx
    rcx = v4072;

    // 0x18075610b: mov r14, rbx
    r14 = v4072;

    // 0x180756141: mov r10, r9
    r10 = v3638;

    // 0x180756144: xor r10, rdi
    r10 = v4139;

    // 0x18075614b: mov rcx, r10
    rcx = v4161;

    // 0x180756152: mov rbx, r10
    rbx = v4161;

    // 0x180756186: mov r14, rdi
    r14 = v4241;

    // 0x180756199: xor r9, rdi
    r9 = v4259;

    // 0x1807561a0: mov rcx, r9
    rcx = v4268;

    // 0x1807561a7: mov rbx, r9
    rbx = v4268;

    // 0x1807561db: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1807561ed: mov rdi, rax
    rdi = v4356;

    // 0x1807561f0: mov r9, rax
    r9 = v4356;

    // 0x1807561f3: xor rdi, rdx
    rdi = t39;

    // 0x1807561f6: imul rdi, rdx
    rdi = t40;

    // 0x1807561fa: mov rcx, rdi
    rcx = v4371;

    // 0x1807561fd: shr rcx, 0x3c
    rcx = t41;

    // 0x180756201: mov rax, rdi
    rax = v4371;

    // 0x180756204: shr rax, 0x20
    rax = t42;

    // 0x180756208: shr rax, cl
    rax = t43;

    // 0x18075620b: xor rax, rdi
    rax = t44;

    // 0x180756218: mov r10, r9
    r10 = v4362;

    // 0x18075621b: mov rbx, r9
    rbx = v4362;

    // 0x18075621e: xor r10, rdi
    r10 = t45;

    // 0x180756221: imul r10, rdi
    r10 = t46;

    // 0x180756225: mov rcx, r10
    rcx = v4420;

    // 0x180756228: shr rcx, 0x3c
    rcx = t47;

    // 0x18075622c: mov r9, r10
    r9 = v4420;

    // 0x18075622f: shr r9, 0x20
    r9 = t48;

    // 0x180756233: shr r9, cl
    r9 = t49;

    // 0x180756236: imul rax, rdx
    rax = t50;

    // 0x18075623a: xor r9, r10
    r9 = t51;

    // 0x18075623d: imul r9, rdi
    r9 = t52;

    // 0x180756241: xor rax, r9
    rax = t53;

    // 0x18075624e: mov rdi, rbx
    rdi = v4411;

    // 0x180756258: xor rdi, rdx
    rdi = t54;

    // 0x18075625b: imul rdi, rdx
    rdi = t55;

    // 0x18075625f: mov rcx, rdi
    rcx = v4493;

    // 0x180756262: shr rcx, 0x3c
    rcx = t56;

    // 0x180756266: mov r10, rdi
    r10 = v4493;

    // 0x180756269: shr r10, 0x20
    r10 = t57;

    // 0x18075626d: shr r10, cl
    r10 = t58;

    // 0x18075627a: xor rcx, rax
    rcx = t59;

    // 0x18075627d: xor r10, rdi
    r10 = t60;

    // 0x180756280: imul r10, rdx
    r10 = t61;

    // 0x180756284: xor r10, r9
    r10 = t62;

    // 0x180756298: xor rdx, r10
    rdx = t63;

    // 0x18075629e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2838;

    // 0x1807562a5: mov r8, qword ptr [rbp - 0x28]
    r8 = v3569;

    // 0x1807562b0: or rdx, rcx
    rdx = t64;

    // 0x1807562b3: sete dl
    rdx = t65;

    // 0x1807562c0: mov r10, rbx
    r10 = v4411;

    // 0x1807562c3: xor r10, rax
    r10 = t66;

    // 0x1807562c6: imul r10, rax
    r10 = t67;

    // 0x1807562ca: mov rcx, r10
    rcx = v4620;

    // 0x1807562cd: shr rcx, 0x3c
    rcx = t68;

    // 0x1807562d1: mov rbx, r10
    rbx = v4620;

    // 0x1807562d4: shr rbx, 0x20
    rbx = t69;

    // 0x1807562d8: shr rbx, cl
    rbx = t70;

    // 0x1807562db: xor rbx, r10
    rbx = t71;

    // 0x1807562de: imul rbx, rax
    rbx = t72;

    // 0x1807562e2: and dl, dil
    rdx = t73;

    // 0x1807562e5: xor rbx, r9
    rbx = t74;

    // 0x1807562fa: sete dil
    rdi = t75;

    // 0x180756303: mov r9, rdi
    r9 = v4690;

    // 0x180756327: mov rcx, rdx
    rcx = v4721;

    // 0x180756331: or r11, qword ptr [rbp - 0x20]
    r11 = v3201;

    // 0x180756335: or r11, r13
    r11 = v3982;

    // 0x180756338: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3623;

    // 0x18075633f: or rdx, r11
    rdx = v4749;

    // 0x180756349: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3013;

    // 0x180756350: sub rcx, rdi
    rcx = t76;

    // 0x180756361: imul rdx, rdi
    rdx = t77;

    // 0x180756365: sub rdx, rcx
    rdx = v4792;

    // 0x180756373: add rdx, rcx
    rdx = v4786;

    // 0x180756388: or rax, r14
    rax = v4248;

    // 0x18075638b: or rax, qword ptr [rbp - 0x60]
    rax = v3861;

    // 0x180756393: or rax, qword ptr [rbp - 0x58]
    rax = v4865;

    // 0x180756397: mov rcx, r9
    rcx = v4697;

    // 0x18075639a: or rcx, r8
    rcx = v4582;

    // 0x1807563a1: or rax, qword ptr [rbp - 0x80]
    rax = v4872;

    // 0x1807563a5: or rax, rcx
    rax = v4899;

    // 0x1807563b2: imul rcx, rax
    rcx = v4913;

    // 0x1807563cd: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x1807563d7: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1807563dc: add rsi, rcx
    rsi = t78;

    // 0x1807563f0: sub rdx, rdi
    rdx = t76;

    // 0x1807563f3: add rdx, qword ptr [r12 + 0xb8]
    rdx = t79;

    // 0x18075640f: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180756417: add rsi, rdx
    rsi = t80;

    // 0x180756421: add rdx, qword ptr [r12 + 0xc8]
    rdx = t81;

    // 0x18075644c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180756454: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18075645d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18075646c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18075647b: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180756491: mov rax, qword ptr [rbp - 0xd8]
    rax = v3026;

    // 0x1807564a1: mov r11, qword ptr [rbp - 0x98]
    r11 = v3256;

    // 0x1807564a8: mov ecx, r11d
    rcx = t82;

    // 0x1807564ab: and ecx, ebx
    rcx = t83;

    // 0x1807564ad: lea r10d, [rax + r11]
    r10 = t84;

    // 0x1807564b1: and r10d, ebx
    r10 = t85;

    // 0x1807564b4: lea r9d, [rax + r11]
    r9 = t86;

    // 0x1807564b8: add r9d, 8
    r9 = t87;

    // 0x1807564bc: and r9d, ebx
    r9 = t88;

    // 0x1807564bf: mov rdi, rax
    rdi = v5161;

    // 0x1807564c6: mov r8, r11
    r8 = v5165;

    // 0x1807564c9: mov r13, r11
    r13 = v5165;

    // 0x1807564cc: shr r8, 0x1f
    r8 = t89;

    // 0x1807564d0: mov esi, r8d
    rsi = t90;

    // 0x1807564d3: and esi, ebx
    rsi = t91;

    // 0x1807564df: lea r14d, [rdi + r8]
    r14 = t92;

    // 0x1807564e3: and r14d, ebx
    r14 = t93;

    // 0x1807564eb: adc ecx, r8d
    rcx = t94;

    // 0x1807564ee: mov r10d, ecx
    r10 = t94;

    // 0x1807564f1: shl rcx, 0x1f
    rcx = t95;

    // 0x1807564f5: or rcx, r9
    rcx = t96;

    // 0x1807564f8: and r10d, ebx
    r10 = t97;

    // 0x1807564ff: shr r11, 0x3e
    r11 = t98;

    // 0x180756506: adc al, r11b
    rax = t99;

    // 0x18075650c: seta sil
    rsi = t100;

    // 0x180756520: add dl, al
    rdx = t99;

    // 0x180756522: movzx eax, dl
    rax = t101;

    // 0x180756525: shl rax, 0x3e
    rax = t102;

    // 0x180756533: and rcx, rdx
    rcx = t103;

    // 0x180756536: sub rcx, r15
    rcx = t104;

    // 0x180756539: add rcx, rax
    rcx = t105;

    // 0x18075655e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2838;

    // 0x180756566: mov rax, r15
    rax = v5157;

    // 0x180756579: lea edi, [rsi + r13]
    rdi = t106;

    // 0x18075657d: and edi, ebx
    rdi = t107;

    // 0x18075657f: add r13d, esi
    r13 = t108;

    // 0x180756582: add r13d, 8
    r13 = t109;

    // 0x180756586: and r13d, ebx
    r13 = t110;

    // 0x180756589: mov rdx, rsi
    rdx = v5467;

    // 0x18075659a: seta cl
    rcx = t111;

    // 0x18075659d: add r8d, ecx
    r8 = t112;

    // 0x1807565a0: add edx, r8d
    rdx = t112;

    // 0x1807565a3: and ebx, edx
    rbx = t113;

    // 0x1807565ab: setb al
    rax = t114;

    // 0x1807565ae: add edx, eax
    rdx = t115;

    // 0x1807565b0: mov r10, rdx
    r10 = v5593;

    // 0x1807565b3: shl r10, 0x1f
    r10 = t116;

    // 0x1807565b7: or r10, r13
    r10 = t117;

    // 0x1807565be: add sil, r11b
    rsi = t118;

    // 0x1807565c4: seta bl
    rbx = t119;

    // 0x1807565ce: sete r8b
    r8 = t120;

    // 0x1807565d2: and cl, r8b
    rcx = t121;

    // 0x1807565d5: or cl, bl
    rcx = t122;

    // 0x1807565dd: sete dl
    rdx = t123;

    // 0x1807565e0: and al, dl
    rax = t124;

    // 0x1807565e2: add al, sil
    rax = t125;

    // 0x1807565e5: add al, cl
    rax = t126;

    // 0x1807565f1: and r10, rcx
    r10 = t127;

    // 0x1807565f4: movzx eax, al
    rax = t128;

    // 0x1807565f7: shl rax, 0x3e
    rax = t129;

    // 0x180756602: sub r10, rcx
    r10 = t130;

    // 0x180756605: add r10, rax
    r10 = t131;

    // 0x18075662c: mov rdi, rax
    rdi = v5759;

    // 0x180756656: mov r12, rdi
    r12 = v5774;

    // 0x18075666a: seta r13b
    r13 = t132;

    // 0x1807566f8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2899;

    // 0x1807566fc: xor rsi, rdx
    rsi = v6124;

    // 0x180756703: mov rcx, rsi
    rcx = v6135;

    // 0x18075670a: mov rax, rsi
    rax = v6135;

    // 0x18075672e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3183;

    // 0x180756732: or rdx, qword ptr [rbp - 0x50]
    rdx = v3072;

    // 0x180756739: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3610;

    // 0x180756749: mov r8, qword ptr [rbp - 0x70]
    r8 = v3638;

    // 0x18075674d: mov rdi, r8
    rdi = v6221;

    // 0x180756750: xor rdi, rdx
    rdi = v6219;

    // 0x180756757: mov rcx, rdi
    rcx = v6232;

    // 0x18075675e: mov r10, rdi
    r10 = v6232;

    // 0x18075677a: imul r9, rsi
    r9 = v6184;

    // 0x18075677e: mov rcx, r10
    rcx = v6272;

    // 0x18075679b: mov r10, r8
    r10 = v6221;

    // 0x18075679e: xor r10, rdx
    r10 = v6314;

    // 0x1807567a5: mov rcx, r10
    rcx = v6325;

    // 0x1807567ac: mov rdi, r10
    rdi = v6325;

    // 0x1807567be: add r11, r9
    r11 = v6290;

    // 0x1807567c1: mov r9, r11
    r9 = v6358;

    // 0x1807567d2: mov r10, rdi
    r10 = v6379;

    // 0x1807567ea: imul rcx, rsi
    rcx = v6409;

    // 0x180756800: imul rsi, rdx
    rsi = v6432;

    // 0x18075681d: sub r10, rdx
    r10 = v6480;

    // 0x18075682a: mov rax, qword ptr [rbp - 0x98]
    rax = v3256;

    // 0x180756831: mov r15, rax
    r15 = v6498;

    // 0x180756834: xor r15, r14
    r15 = t133;

    // 0x180756837: imul r15, r14
    r15 = t134;

    // 0x18075683b: mov rcx, r15
    rcx = v6509;

    // 0x18075683e: shr rcx, 0x3c
    rcx = t135;

    // 0x180756842: mov r13, r15
    r13 = v6509;

    // 0x180756845: shr r13, 0x20
    r13 = t136;

    // 0x180756849: shr r13, cl
    r13 = t137;

    // 0x180756859: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4338;

    // 0x180756865: lea rcx, [r10 + r11]
    rcx = v6358;

    // 0x180756876: xor r13, r15
    r13 = t138;

    // 0x180756879: imul r13, r14
    r13 = t139;

    // 0x18075687d: xor r13, qword ptr [rbp - 0x68]
    r13 = t140;

    // 0x180756881: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4838;

    // 0x18075688c: sub r13, r9
    r13 = t141;

    // 0x18075688f: sub r13, rdx
    r13 = v6592;

    // 0x180756892: sub r13, rbx
    r13 = v6600;

    // 0x180756895: sub r13, r11
    r13 = v6608;

    // 0x1807568a2: add r14, r13
    r14 = t142;

    // 0x1807568af: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4411;

    // 0x1807568b6: xor rsi, r15
    rsi = t143;

    // 0x1807568b9: imul rsi, r15
    rsi = t144;

    // 0x1807568bd: mov rcx, rsi
    rcx = v6645;

    // 0x1807568c0: shr rcx, 0x3c
    rcx = t145;

    // 0x1807568c4: mov r13, rsi
    r13 = v6645;

    // 0x1807568c7: shr r13, 0x20
    r13 = t146;

    // 0x1807568cb: shr r13, cl
    r13 = t147;

    // 0x1807568ce: xor r13, rsi
    r13 = t148;

    // 0x1807568d1: imul r13, r15
    r13 = t149;

    // 0x1807568d5: xor r13, qword ptr [rbp - 0x140]
    r13 = t150;

    // 0x1807568dc: sub r13, r9
    r13 = t151;

    // 0x1807568df: sub r13, rdx
    r13 = v6692;

    // 0x1807568e2: sub r13, rbx
    r13 = v6700;

    // 0x1807568ea: sub r13, r11
    r13 = v6708;

    // 0x1807568ed: sub r13, r14
    r13 = v6720;

    // 0x1807568fa: add rdx, r13
    rdx = t152;

    // 0x1807568fd: mov rcx, r9
    rcx = v6366;

    // 0x180756904: add rcx, r10
    rcx = v6748;

    // 0x180756907: add rcx, r11
    rcx = v6756;

    // 0x18075690a: add rcx, r14
    rcx = v6764;

    // 0x18075690d: mov r9, rcx
    r9 = v6772;

    // 0x180756910: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4690;

    // 0x180756925: mov rsi, rax
    rsi = v6498;

    // 0x180756928: mov r11, rax
    r11 = v6498;

    // 0x18075692b: xor r11, r10
    r11 = t153;

    // 0x18075692e: imul r11, r10
    r11 = t154;

    // 0x180756932: mov rcx, r11
    rcx = v6801;

    // 0x180756935: shr rcx, 0x3c
    rcx = t155;

    // 0x180756939: mov rbx, r11
    rbx = v6801;

    // 0x18075693c: shr rbx, 0x20
    rbx = t156;

    // 0x180756940: shr rbx, cl
    rbx = t157;

    // 0x180756950: add r9, rdx
    r9 = v6832;

    // 0x180756953: mov rax, r9
    rax = v6840;

    // 0x18075695a: xor rbx, r11
    rbx = t158;

    // 0x18075695d: imul rbx, r10
    rbx = t159;

    // 0x18075696b: xor rsi, r10
    rsi = t160;

    // 0x18075696e: imul rsi, r10
    rsi = t161;

    // 0x180756972: mov rcx, rsi
    rcx = v6881;

    // 0x180756975: shr rcx, 0x3c
    rcx = t162;

    // 0x180756979: mov rdx, rsi
    rdx = v6881;

    // 0x18075697c: shr rdx, 0x20
    rdx = t163;

    // 0x180756980: shr rdx, cl
    rdx = t164;

    // 0x180756983: xor rdx, rsi
    rdx = t165;

    // 0x180756986: imul rdx, r10
    rdx = t166;

    // 0x18075698a: xor rdx, rbx
    rdx = t167;

    // 0x18075698d: mov cl, byte ptr [rbp - 1]
    rcx = t168;

    // 0x180756990: or cl, byte ptr [rbp - 2]
    rcx = t169;

    // 0x180756993: mov r9, qword ptr [rbp - 0x10]
    r9 = v2673;

    // 0x1807569a4: xor r11, rdx
    r11 = t170;

    // 0x1807569a7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4943;

    // 0x1807569ae: sub rsi, r11
    rsi = t171;

    // 0x1807569b1: movzx ecx, cl
    rcx = t172;

    // 0x1807569b4: or rcx, r14
    rcx = v6971;

    // 0x1807569b7: mov rax, r14
    rax = v6782;

    // 0x1807569ba: imul rsi, rcx
    rsi = t173;

    // 0x1807569c8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x1807569d2: add rbx, r11
    rbx = t174;

    // 0x1807569d5: add rsi, rbx
    rsi = t175;

    // 0x1807569dc: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4962;

    // 0x1807569e3: mov r10, rsi
    r10 = v7025;

    // 0x1807569ea: sub rsi, r10
    rsi = v7025;

    // 0x1807569f7: add r14, rsi
    r14 = v7041;

    // 0x1807569fa: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3013;

    // 0x180756a01: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4819;

    // 0x180756a08: lea r15, [rdi + r13]
    r15 = v7051;

    // 0x180756a16: imul r13, rsi
    r13 = t176;

    // 0x180756a1a: sub r13, rdi
    r13 = v7059;

    // 0x180756a1d: add r15, r10
    r15 = v7055;

    // 0x180756a20: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4989;

    // 0x180756a27: sub rdi, r10
    rdi = v7079;

    // 0x180756a2a: sub r13, r10
    r13 = v7063;

    // 0x180756a31: add r15, r14
    r15 = v7071;

    // 0x180756a34: sub rdi, r14
    rdi = v7081;

    // 0x180756a37: sub r13, r14
    r13 = v7089;

    // 0x180756a3a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4582;

    // 0x180756a42: add r15, rdi
    r15 = v7101;

    // 0x180756a45: sub r13, rdi
    r13 = v7117;

    // 0x180756a4c: add r13, r15
    r13 = v7131;

    // 0x180756a53: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5118;

    // 0x180756a5a: mov r8, qword ptr [rbp - 0x110]
    r8 = v5131;

    // 0x180756a61: sub rdi, r8
    rdi = t177;

    // 0x180756a64: imul rdi, rcx
    rdi = t178;

    // 0x180756a68: add rdi, r8
    rdi = t179;

    // 0x180756a89: xor r14, rdx
    r14 = t180;

    // 0x180756a8c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5020;

    // 0x180756a93: sub rdi, r14
    rdi = t181;

    // 0x180756a96: imul rdi, rcx
    rdi = t182;

    // 0x180756a9a: add r10, r14
    r10 = t183;

    // 0x180756a9d: add rdi, r10
    rdi = t184;

    // 0x180756aa7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5039;

    // 0x180756aae: sub rdi, r14
    rdi = t185;

    // 0x180756ab1: imul rdi, rcx
    rdi = t186;

    // 0x180756ab5: add rdi, r10
    rdi = t187;

    // 0x180756abf: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5058;

    // 0x180756ac6: sub rdi, r11
    rdi = t188;

    // 0x180756ac9: imul rdi, rcx
    rdi = t189;

    // 0x180756acd: add rdi, rbx
    rdi = t190;

    // 0x180756ad7: mov rax, r9
    rax = v6937;

    // 0x180756ae4: xor r10, rdx
    r10 = t191;

    // 0x180756ae7: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5144;

    // 0x180756aee: sub rdi, r10
    rdi = t192;

    // 0x180756afb: add r11, rdi
    r11 = t193;

    // 0x180756afe: imul r11, rcx
    r11 = t194;

    // 0x180756b0c: add rcx, r10
    rcx = t195;

    // 0x180756b0f: add rcx, r11
    rcx = t196;

    // 0x180756b19: mov r14, qword ptr [rbp - 0x70]
    r14 = v3638;

    // 0x180756b1d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4721;

    // 0x180756b24: sub rcx, r14
    rcx = v7397;

    // 0x180756b3d: sub r10, rcx
    r10 = v7413;

    // 0x180756b40: mov rdi, rcx
    rdi = v7407;

    // 0x180756b43: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4248;

    // 0x180756b4e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4009;

    // 0x180756b5b: mov r8, qword ptr [rbp - 0x30]
    r8 = v5774;

    // 0x180756b65: add r10, rdi
    r10 = v7425;

    // 0x180756b76: mov r11, r10
    r11 = v7461;

    // 0x180756b7c: xor dl, 0xab
    rdx = t197;

    // 0x180756b7f: add dl, 0xa3
    rdx = t198;

    // 0x180756b82: mov ecx, edx
    rcx = t199;

    // 0x180756b84: mov rdx, r8
    rdx = v7450;

    // 0x180756b89: mov rcx, r11
    rcx = v7477;

    // 0x180756b8c: sub r11, r14
    r11 = v7477;

    // 0x180756b8f: add rbx, r11
    rbx = v7514;

    // 0x180756b92: add rdx, r11
    rdx = v7514;

    // 0x180756b95: mov r15, qword ptr [rbp - 0x80]
    r15 = v4338;

    // 0x180756b9d: sub rbx, rcx
    rbx = v7522;

    // 0x180756ba0: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4838;

    // 0x180756bab: sub rdx, rcx
    rdx = v7530;

    // 0x180756bae: sub rdx, rbx
    rdx = v7558;

    // 0x180756bb5: mov rsi, rdx
    rsi = v7574;

    // 0x180756bb8: mov r11, r14
    r11 = v7395;

    // 0x180756bcd: sub r11, r10
    r11 = v7586;

    // 0x180756bd0: add rdx, rcx
    rdx = v7540;

    // 0x180756bd3: sub r11, rcx
    r11 = v7590;

    // 0x180756bd6: add rdx, rbx
    rdx = v7554;

    // 0x180756bd9: sub r11, rbx
    r11 = v7606;

    // 0x180756bdc: add rdx, rsi
    rdx = v7578;

    // 0x180756bdf: sub r11, rsi
    r11 = v7622;

    // 0x180756bea: add r11, rdx
    r11 = v7630;

    // 0x180756bf4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5077;

    // 0x180756bff: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5105;

    // 0x180756c03: mov r9, qword ptr [rbp - 0x48]
    r9 = v6417;

    // 0x180756c0b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6272;

    // 0x180756c1f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3982;

    // 0x180756c2a: mov r8, qword ptr [rbp - 0x40]
    r8 = v6379;

    // 0x180756c31: sub r8, rdx
    r8 = v7716;

    // 0x180756c34: add rcx, rdx
    rcx = v7686;

    // 0x180756c48: sub r8, rsi
    r8 = v7724;

    // 0x180756c5c: add rcx, rsi
    rcx = v7732;

    // 0x180756c5f: add rcx, r10
    rcx = v7776;

    // 0x180756c6f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5092;

    // 0x180756c79: add rcx, rdx
    rcx = v7812;

    // 0x180756c7c: add rcx, rsi
    rcx = v7820;

    // 0x180756c7f: add rcx, r10
    rcx = v7828;

    // 0x180756c82: mov rdx, rcx
    rdx = v7836;

    // 0x180756c96: add rcx, r8
    rcx = v7848;

    // 0x180756caa: mov r9, qword ptr [rbp - 0x78]
    r9 = v6445;

    // 0x180756cbf: mov r11, qword ptr [rbp - 0x38]
    r11 = v6212;

    // 0x180756cc3: imul r11, rdx
    r11 = v7895;

    // 0x180756cc7: sub r9, rcx
    r9 = v7881;

    // 0x180756cd1: sub r9, rdx
    r9 = v7903;

    // 0x180756ce5: sub r9, rsi
    r9 = v7923;

    // 0x180756d00: sub r9, r8
    r9 = v7945;

    // 0x180756d03: mov r10, r9
    r10 = v7975;

    // 0x180756d18: mov rdi, r11
    rdi = v7899;

    // 0x180756d1e: add rdi, rcx
    rdi = v8001;

    // 0x180756d21: add rdi, rdx
    rdi = v8009;

    // 0x180756d24: add rdi, rsi
    rdi = v8017;

    // 0x180756d27: add rdi, r8
    rdi = v8025;

    // 0x180756d2a: add rdi, r9
    rdi = v8033;

    // 0x180756d3e: mov r12, rax
    r12 = v7331;

    // 0x180756d48: pop rbp
    rbp = v2057;

    // 0x1804e336b: mov rbp, rsp
    rbp = v8082;

    // 0x1804e3375: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x1804e337a: mov r14, qword ptr [r12 + 0x198]
    r14 = v7860;

    // 0x1804e33b9: mov rsi, rcx
    rsi = v8148;

    // 0x1804e33d6: mov r9, r8
    r9 = v8181;

    // 0x1804e341b: sub r10, r9
    r10 = v8253;

    // 0x1804e3443: sub r8, r9
    r8 = v8181;

    // 0x1804e3449: add rax, r9
    rax = v8310;

    // 0x1804e344c: mov r9, qword ptr [r12]
    r9 = v6848;

    // 0x1804e3454: sub r8, r11
    r8 = v8302;

    // 0x1804e3457: add rax, r11
    rax = v8318;

    // 0x1804e345e: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1804e346b: mov r13, r15
    r13 = v8300;

    // 0x1804e346e: add rax, r8
    rax = v8347;

    // 0x1804e3471: mov r8, qword ptr [r12 + 0x38]
    r8 = v7006;

    // 0x1804e347a: mov r8, qword ptr [r12 + 0x78]
    r8 = v7151;

    // 0x1804e3486: mov r8, qword ptr [r12 + 0x80]
    r8 = v7186;

    // 0x1804e3495: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1804e349d: mov r8, qword ptr [r12 + 0xc8]
    r8 = v7279;

    // 0x1804e34ac: mov r10, qword ptr [r12 + 0x120]
    r10 = v7376;

    // 0x1804e34b4: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1804e34c0: mov r8, qword ptr [r12 + 0x170]
    r8 = v7650;

    // 0x1804e34f7: mov r9, r8
    r9 = v8481;

    // 0x1804e351e: mov rbx, r9
    rbx = v8505;

    // 0x1804e3535: mov rax, r8
    rax = v8509;

    // 0x1804e353c: sub r9, rax
    r9 = v8549;

    // 0x1804e3546: mov r8, rcx
    r8 = v8586;

    // 0x1804e3553: sub r8, rax
    r8 = v8607;

    // 0x1804e3556: sub r8, r9
    r8 = v8615;

    // 0x1804e3570: add rax, r11
    rax = v8641;

    // 0x1804e3573: add rax, r9
    rax = v8660;

    // 0x1804e35cc: mov r11, r13
    r11 = v8383;

    // 0x1804e35e8: mov r8, rcx
    r8 = v8586;

    // 0x1804e3602: imul rdi, r9
    rdi = v8824;

    // 0x1804e3631: mov r13, r14
    r13 = v8106;

    // 0x1804e3658: add rax, rdi
    rax = v8891;

    // 0x1804e367f: sub rcx, r8
    rcx = v8968;

    // 0x1804e3692: add rax, r8
    rax = v8994;

    // 0x1804e3699: add rax, rdi
    rax = v9002;

    // 0x1804e36b4: mov r9, r12
    r9 = v8477;

    // 0x1804e36b7: xor r9, rdi
    r9 = v9035;

    // 0x1804e36be: mov rcx, r9
    rcx = v9046;

    // 0x1804e36c5: mov r8, r9
    r8 = v9046;

    // 0x1804e36d9: mov rbx, r12
    rbx = v8477;

    // 0x1804e36dc: xor rbx, r11
    rbx = v9075;

    // 0x1804e36e3: mov rcx, rbx
    rcx = v9086;

    // 0x1804e36ea: mov rax, rbx
    rax = v9086;

    // 0x1804e371c: mov r9, r12
    r9 = v8477;

    // 0x1804e371f: xor r9, r8
    r9 = v9154;

    // 0x1804e3726: mov rcx, r9
    rcx = v9165;

    // 0x1804e372d: mov r11, r9
    r11 = v9165;

    // 0x1804e3758: mov r11, r12
    r11 = v8477;

    // 0x1804e375b: xor r11, r9
    r11 = v9221;

    // 0x1804e3762: mov rcx, r11
    rcx = v9232;

    // 0x1804e3769: mov rbx, r11
    rbx = v9232;

    // 0x1804e379c: mov r9, r12
    r9 = v8477;

    // 0x1804e379f: xor r9, r8
    r9 = v9304;

    // 0x1804e37a6: mov rcx, r9
    rcx = v9315;

    // 0x1804e37ad: mov r11, r9
    r11 = v9315;

    // 0x1804e37d8: mov r15, rax
    r15 = v9376;

    // 0x1804e37ec: mov r9, r10
    r9 = v8447;

    // 0x1804e37ef: xor r9, rax
    r9 = t200;

    // 0x1804e37f2: imul r9, rax
    r9 = t201;

    // 0x1804e37f6: mov rcx, r9
    rcx = v9407;

    // 0x1804e37f9: shr rcx, 0x3c
    rcx = t202;

    // 0x1804e37fd: mov r8, r9
    r8 = v9407;

    // 0x1804e3800: shr r8, 0x20
    r8 = t203;

    // 0x1804e3804: shr r8, cl
    r8 = t204;

    // 0x1804e3811: mov rbx, r10
    rbx = v8447;

    // 0x1804e3814: xor rbx, r11
    rbx = t205;

    // 0x1804e3817: imul rbx, r11
    rbx = t206;

    // 0x1804e381b: mov rcx, rbx
    rcx = v9447;

    // 0x1804e381e: shr rcx, 0x3c
    rcx = t207;

    // 0x1804e3822: mov r14, rbx
    r14 = v9447;

    // 0x1804e3825: shr r14, 0x20
    r14 = t208;

    // 0x1804e3829: shr r14, cl
    r14 = t209;

    // 0x1804e382c: xor r8, r9
    r8 = t210;

    // 0x1804e382f: imul r8, rax
    r8 = t211;

    // 0x1804e3833: xor r14, rbx
    r14 = t212;

    // 0x1804e3836: imul r14, r11
    r14 = t213;

    // 0x1804e3851: sub rax, rdi
    rax = v9522;

    // 0x1804e3858: xor r14, r8
    r14 = t214;

    // 0x1804e386b: sete r9b
    r9 = t215;

    // 0x1804e387c: mov r11, r10
    r11 = v8447;

    // 0x1804e387f: xor r11, rdx
    r11 = t216;

    // 0x1804e3882: imul r11, rdx
    r11 = t217;

    // 0x1804e3886: mov rcx, r11
    rcx = v9580;

    // 0x1804e3889: shr rcx, 0x3c
    rcx = t218;

    // 0x1804e388d: mov rbx, r11
    rbx = v9580;

    // 0x1804e3890: shr rbx, 0x20
    rbx = t219;

    // 0x1804e3894: shr rbx, cl
    rbx = t220;

    // 0x1804e3897: xor rbx, r11
    rbx = t221;

    // 0x1804e389a: imul rbx, rdx
    rbx = t222;

    // 0x1804e389e: xor rbx, r8
    rbx = t223;

    // 0x1804e38b0: sete dl
    rdx = t224;

    // 0x1804e38bd: mov rbx, r10
    rbx = v8447;

    // 0x1804e38c0: xor rbx, r11
    rbx = t225;

    // 0x1804e38c3: imul rbx, r11
    rbx = t226;

    // 0x1804e38c7: mov rcx, rbx
    rcx = v9657;

    // 0x1804e38ca: shr rcx, 0x3c
    rcx = t227;

    // 0x1804e38ce: mov r14, rbx
    r14 = v9657;

    // 0x1804e38d1: shr r14, 0x20
    r14 = t228;

    // 0x1804e38d5: shr r14, cl
    r14 = t229;

    // 0x1804e38d8: xor r14, rbx
    r14 = t230;

    // 0x1804e38db: imul r14, r11
    r14 = t231;

    // 0x1804e38df: xor r14, r8
    r14 = t232;

    // 0x1804e38f4: sete cl
    rcx = t233;

    // 0x1804e38f7: and ecx, edx
    rcx = t234;

    // 0x1804e38fc: mov r11, rcx
    r11 = v9726;

    // 0x1804e390d: xor r10, rdx
    r10 = t235;

    // 0x1804e3910: imul r10, rdx
    r10 = t236;

    // 0x1804e3914: mov rcx, r10
    rcx = v9755;

    // 0x1804e3917: shr rcx, 0x3c
    rcx = t237;

    // 0x1804e391b: mov r9, r10
    r9 = v9755;

    // 0x1804e391e: shr r9, 0x20
    r9 = t238;

    // 0x1804e3922: shr r9, cl
    r9 = t239;

    // 0x1804e3925: xor r9, r10
    r9 = t240;

    // 0x1804e3928: imul r9, rdx
    r9 = t241;

    // 0x1804e392c: xor r9, r8
    r9 = t242;

    // 0x1804e3936: add rax, rdi
    rax = v9498;

    // 0x1804e3939: mov rcx, r9
    rcx = v9795;

    // 0x1804e393c: sub rcx, rax
    rcx = v9821;

    // 0x1804e3949: add r9, rcx
    r9 = t243;

    // 0x1804e395a: mov rdi, r12
    rdi = v8477;

    // 0x1804e395d: xor rdi, rdx
    rdi = v9845;

    // 0x1804e3964: mov rcx, rdi
    rcx = v9856;

    // 0x1804e396b: mov r8, rdi
    r8 = v9856;

    // 0x1804e3975: add r9, rax
    r9 = v9813;

    // 0x1804e3989: mov rdx, r12
    rdx = v8477;

    // 0x1804e398c: xor rdx, rax
    rdx = v9904;

    // 0x1804e3993: mov rcx, rdx
    rcx = v9915;

    // 0x1804e399a: mov rdi, rdx
    rdi = v9915;

    // 0x1804e39bf: sub r15, r9
    r15 = v9975;

    // 0x1804e39ec: mov rdi, r12
    rdi = v8477;

    // 0x1804e39ef: xor rdi, rdx
    rdi = v10028;

    // 0x1804e39f6: mov rcx, rdi
    rcx = v10039;

    // 0x1804e39fd: mov r10, rdi
    r10 = v10039;

    // 0x1804e3a2f: mov rdi, r12
    rdi = v8477;

    // 0x1804e3a32: xor rdi, rsi
    rdi = v10112;

    // 0x1804e3a39: mov rcx, rdi
    rcx = v10123;

    // 0x1804e3a40: mov r10, rdi
    r10 = v10123;

    // 0x1804e3a47: shr r10, cl
    r10 = v10138;

    // 0x1804e3a72: mov rdi, r12
    rdi = v8477;

    // 0x1804e3a75: xor rdi, rsi
    rdi = v10189;

    // 0x1804e3a7c: mov rcx, rdi
    rcx = v10200;

    // 0x1804e3a83: mov r10, rdi
    r10 = v10200;

    // 0x1804e3a93: mov rbx, r11
    rbx = v10236;

    // 0x1804e3aab: mov rax, r10
    rax = v10267;

    // 0x1804e3aae: sub rax, r9
    rax = v10285;

    // 0x1804e3ab1: sub rax, r15
    rax = v10287;

    // 0x1804e3ace: mov rax, rsi
    rax = v10313;

    // 0x1804e3ad1: xor rax, r8
    rax = v10315;

    // 0x1804e3ad8: mov rcx, rax
    rcx = v10326;

    // 0x1804e3adf: mov rdx, rax
    rdx = v10326;

    // 0x1804e3af6: mov r11, rsi
    r11 = v10313;

    // 0x1804e3af9: xor r11, r10
    r11 = v10362;

    // 0x1804e3b00: mov rcx, r11
    rcx = v10373;

    // 0x1804e3b07: mov rax, r11
    rax = v10373;

    // 0x1804e3b29: mov r10, rsi
    r10 = v10313;

    // 0x1804e3b2c: xor r10, r8
    r10 = v10424;

    // 0x1804e3b33: mov rcx, r10
    rcx = v10435;

    // 0x1804e3b3a: mov r11, r10
    r11 = v10435;

    // 0x1804e3b6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v8383;

    // 0x1804e3b7a: add r14, r9
    r14 = v9885;

    // 0x1804e3b87: sub rdx, r14
    rdx = v10525;

    // 0x1804e3b96: or r8, rcx
    r8 = v10466;

    // 0x1804e3ba9: mov r10, rsi
    r10 = v10313;

    // 0x1804e3bac: xor r10, r8
    r10 = v10568;

    // 0x1804e3bb3: mov rcx, r10
    rcx = v10579;

    // 0x1804e3bba: mov r11, r10
    r11 = v10579;

    // 0x1804e3beb: mov r11, r8
    r11 = v10642;

    // 0x1804e3bfc: xor rsi, r8
    rsi = v10662;

    // 0x1804e3c03: mov rcx, rsi
    rcx = v10671;

    // 0x1804e3c0a: mov r10, rsi
    r10 = v10671;

    // 0x1804e3c22: mov rax, r10
    rax = v10711;

    // 0x1804e3c25: sub rax, r9
    rax = v10729;

    // 0x1804e3c28: sub rax, r15
    rax = v10731;

    // 0x1804e3c2b: sub rax, rdi
    rax = v10739;

    // 0x1804e3c2e: sub rax, rdx
    rax = v10747;

    // 0x1804e3c3e: add r14, qword ptr [rbp - 0x70]
    r14 = v8326;

    // 0x1804e3c42: add r14, rdx
    r14 = v10773;

    // 0x1804e3c56: add r14, rcx
    r14 = v10795;

    // 0x1804e3c5d: mov r14, r12
    r14 = v8477;

    // 0x1804e3c60: mov rcx, r12
    rcx = v8477;

    // 0x1804e3c63: mov rsi, qword ptr [rbp - 8]
    rsi = v8366;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    r15 = t244;

    // 0x1804e3c72: mov r9d, r15d
    r9 = t244;

    // 0x1804e3c75: sub r15d, ecx
    r15 = t244;

    // 0x1804e3c78: sub r15d, ecx
    r15 = t244;

    // 0x1804e3c7b: mov rdx, rsi
    rdx = v10826;

    // 0x1804e3c7e: shr rdx, 0x16
    rdx = t245;

    // 0x1804e3c82: mov rax, r12
    rax = v8477;

    // 0x1804e3c90: mov edi, esi
    rdi = t246;

    // 0x1804e3c92: and edi, ecx
    rdi = t247;

    // 0x1804e3c94: and r9d, ecx
    r9 = t248;

    // 0x1804e3c97: mov r13d, r15d
    r13 = t244;

    // 0x1804e3c9a: and r13d, ecx
    r13 = t249;

    // 0x1804e3c9d: add r15d, 0x268be2
    r15 = t250;

    // 0x1804e3ca4: and r15d, ecx
    r15 = t251;

    // 0x1804e3ca7: mov r12, rsi
    r12 = v10826;

    // 0x1804e3caa: shr r12, 0x17
    r12 = t252;

    // 0x1804e3cae: mov r11, r14
    r11 = v10822;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    r8 = t253;

    // 0x1804e3cb9: and r12d, ecx
    r12 = t254;

    // 0x1804e3cce: add r8d, ebx
    r8 = t253;

    // 0x1804e3cd1: mov edi, r8d
    rdi = t253;

    // 0x1804e3cd4: and edi, ecx
    rdi = t255;

    // 0x1804e3cd6: sub r8d, edx
    r8 = t253;

    // 0x1804e3cd9: sub r8d, r10d
    r8 = t253;

    // 0x1804e3cdc: mov r9d, r8d
    r9 = t253;

    // 0x1804e3cdf: and r9d, ecx
    r9 = t256;

    // 0x1804e3ce5: adc r8d, 0x75d577
    r8 = t257;

    // 0x1804e3cec: and ecx, r8d
    rcx = t258;

    // 0x1804e3cef: shl r8, 0x17
    r8 = t259;

    // 0x1804e3cf3: or r15, r8
    r15 = t260;

    // 0x1804e3cf6: mov rax, rsi
    rax = v10826;

    // 0x1804e3cf9: shr rsi, 0x2d
    rsi = t261;

    // 0x1804e3cfd: mov r8, r14
    r8 = v10822;

    // 0x1804e3d07: mov r8, rax
    r8 = v11086;

    // 0x1804e3d0a: shr r8, 0x2e
    r8 = t262;

    // 0x1804e3d0e: mov r13, r14
    r13 = v10822;

    // 0x1804e3d1a: seta al
    rax = t263;

    // 0x1804e3d31: or r12d, eax
    r12 = t264;

    // 0x1804e3d54: add r13d, r8d
    r13 = t265;

    // 0x1804e3d5a: adc r13d, r12d
    r13 = t266;

    // 0x1804e3d5d: sub r13d, edi
    r13 = t266;

    // 0x1804e3d6a: and rax, r15
    rax = t267;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    r13 = t268;

    // 0x1804e3d74: shl r13, 0x2e
    r13 = t269;

    // 0x1804e3d78: or rax, r13
    rax = t270;

    // 0x1804e3d7b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8889;

    // 0x1804e3d87: or rcx, qword ptr [rbp - 0x90]
    rcx = v8212;

    // 0x1804e3d8e: mov r12, qword ptr [rbp - 0x30]
    r12 = v10236;

    // 0x1804e3d92: or r12, qword ptr [rbp - 0x28]
    r12 = v10535;

    // 0x1804e3d96: mov r13, qword ptr [rbp - 0x48]
    r13 = v10642;

    // 0x1804e3d9a: or rcx, r13
    rcx = v11335;

    // 0x1804e3d9d: or rcx, r12
    rcx = v11353;

    // 0x1804e3da0: mov r15, qword ptr [rbp - 8]
    r15 = v8366;

    // 0x1804e3da4: mov rdx, r15
    rdx = v11367;

    // 0x1804e3da7: sub rdx, rax
    rdx = t271;

    // 0x1804e3daa: imul rdx, rcx
    rdx = v11371;

    // 0x1804e3dae: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10828;

    // 0x1804e3db2: add rdi, rdi
    rdi = v11383;

    // 0x1804e3db5: lea rcx, [r14 + r15]
    rcx = v11367;

    // 0x1804e3db9: mov rsi, rcx
    rsi = v11393;

    // 0x1804e3dbc: sub rcx, rdi
    rcx = v11393;

    // 0x1804e3dbf: mov r8, r15
    r8 = v11367;

    // 0x1804e3dc2: mov rdi, r15
    rdi = v11367;

    // 0x1804e3dc5: shr r15, 0x25
    r15 = t272;

    // 0x1804e3dc9: mov r9, r14
    r9 = v10822;

    // 0x1804e3dd3: add rdx, rax
    rdx = t273;

    // 0x1804e3de0: and r8, r10
    r8 = t274;

    // 0x1804e3de3: and rsi, r10
    rsi = t275;

    // 0x1804e3de6: mov r11, rcx
    r11 = v11397;

    // 0x1804e3de9: and r11, r10
    r11 = t276;

    // 0x1804e3df6: add rcx, rbx
    rcx = t277;

    // 0x1804e3dfd: shr rdi, 0x26
    rdi = t278;

    // 0x1804e3e07: seta r14b
    r14 = t279;

    // 0x1804e3e0b: add edi, r9d
    rdi = t280;

    // 0x1804e3e0e: and rcx, r10
    rcx = t281;

    // 0x1804e3e14: adc edi, r14d
    rdi = t282;

    // 0x1804e3e1a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10803;

    // 0x1804e3e1e: mov r9, qword ptr [rbp - 0x60]
    r9 = v8067;

    // 0x1804e3e29: sbb edi, r15d
    rdi = t283;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    rdi = t284;

    // 0x1804e3e32: shl rdi, 0x26
    rdi = t285;

    // 0x1804e3e36: or rdi, rcx
    rdi = t286;

    // 0x1804e3e43: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8449;

    // 0x1804e3e47: imul r11, rdx
    r11 = t287;

    // 0x1804e3e4b: sub rdx, rdi
    rdx = t288;

    // 0x1804e3e4e: mov rcx, rdx
    rcx = v11613;

    // 0x1804e3e51: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9504;

    // 0x1804e3e5d: add rdi, rcx
    rdi = v11598;

    // 0x1804e3e60: mov r8, qword ptr [rbp - 0x20]
    r8 = v8393;

    // 0x1804e3e64: sub r8, rdi
    r8 = t289;

    // 0x1804e3e67: mov rcx, r8
    rcx = v11650;

    // 0x1804e3e6a: mov r10, qword ptr [rbp - 0x58]
    r10 = v9726;

    // 0x1804e3e72: sub rax, rdi
    rax = t290;

    // 0x1804e3e75: sub rax, rcx
    rax = v11666;

    // 0x1804e3e78: sub r8, rcx
    r8 = v11650;

    // 0x1804e3e7b: add rcx, rdi
    rcx = v11640;

    // 0x1804e3e7e: mov r14, qword ptr [rbp - 0x50]
    r14 = v9985;

    // 0x1804e3e86: add rcx, rax
    rcx = v11690;

    // 0x1804e3e89: sub r8, rax
    r8 = v11682;

    // 0x1804e3e8c: mov r15, r13
    r15 = v11351;

    // 0x1804e3e8f: or r12, r13
    r12 = v11351;

    // 0x1804e3e9a: add r8, rcx
    r8 = v11704;

    // 0x1804e3eab: mov r13, qword ptr [rbp - 0x40]
    r13 = v8889;

    // 0x1804e3eb2: mov r9, qword ptr [rbp - 0x98]
    r9 = v8874;

    // 0x1804e3ecd: add r9, rax
    r9 = v11767;

    // 0x1804e3ed3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8406;

    // 0x1804e3eda: lea rcx, [r8 + r12]
    rcx = t291;

    // 0x1804e3ef2: mov rsi, r9
    rsi = v11798;

    // 0x1804e3ef5: sub rax, rcx
    rax = v11831;

    // 0x1804e3f09: mov rax, r14
    rax = v11698;

    // 0x1804e3f16: imul r10, r12
    r10 = t292;

    // 0x1804e3f1a: add r10, r8
    r10 = t293;

    // 0x1804e3f1d: sub r10, rcx
    r10 = v11871;

    // 0x1804e3f20: sub r10, r9
    r10 = v11879;

    // 0x1804e3f3c: sub rbx, rcx
    rbx = v11919;

    // 0x1804e3f3f: sub rbx, r9
    rbx = v11927;

    // 0x1804e3f42: sub rbx, r10
    rbx = v11935;

    // 0x1804e3f5c: imul rbx, r12
    rbx = t294;

    // 0x1804e3f60: add rbx, r8
    rbx = t295;

    // 0x1804e3f63: sub rbx, rcx
    rbx = v11967;

    // 0x1804e3f66: add rcx, rsi
    rcx = v11839;

    // 0x1804e3f69: sub rbx, r9
    rbx = v11975;

    // 0x1804e3f6c: add rcx, r9
    rcx = v11983;

    // 0x1804e3f6f: sub rbx, r10
    rbx = v11991;

    // 0x1804e3f72: add rcx, r10
    rcx = v11999;

    // 0x1804e3f7a: sub rbx, r14
    rbx = v12007;

    // 0x1804e3f7d: add rcx, r14
    rcx = v12015;

    // 0x1804e3f91: add r8, rbx
    r8 = v12045;

    // 0x1804e3f94: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8067;

    // 0x1804e3f9c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8419;

    // 0x1804e3fa3: sub r8, qword ptr [rbp - 0xa0]
    r8 = t296;

    // 0x1804e3faa: sub r8, qword ptr [rbp - 0xb8]
    r8 = t297;

    // 0x1804e3fb1: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8509;

    // 0x1804e3fb8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9504;

    // 0x1804e3fc0: sub r8, r9
    r8 = v12088;

    // 0x1804e3fcd: add r8, rcx
    r8 = t298;

    // 0x1804e3fd0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8549;

    // 0x1804e3fd7: sub r10, r9
    r10 = v12122;

    // 0x1804e3fda: add r9, qword ptr [rbp - 0xc0]
    r9 = v8641;

    // 0x1804e3fe1: mov r12, qword ptr [rbp - 0x58]
    r12 = v9726;

    // 0x1804e3fe5: mov rcx, r12
    rcx = v12140;

    // 0x1804e3fec: sub r10, rcx
    r10 = v12124;

    // 0x1804e3fef: sub r8, rcx
    r8 = v12114;

    // 0x1804e3ff2: add r9, rcx
    r9 = v12132;

    // 0x1804e3ff9: sub r8, r10
    r8 = v12156;

    // 0x1804e3ffc: add r9, r10
    r9 = v12164;

    // 0x1804e3fff: mov r15, qword ptr [rbp - 0x18]
    r15 = v11722;

    // 0x1804e4007: add r9, r8
    r9 = v12184;

    // 0x1804e401b: mov r14, r13
    r14 = v11765;

    // 0x1804e4042: add r9, rcx
    r9 = v12221;

    // 0x1804e4045: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8434;

    // 0x1804e404c: sub r8, r9
    r8 = t299;

    // 0x1804e4059: add rcx, r8
    rcx = t300;

    // 0x1804e405c: mov r8, r12
    r8 = v12140;

    // 0x1804e4073: sub r10, r8
    r10 = v12302;

    // 0x1804e4083: sub rcx, r8
    rcx = v12279;

    // 0x1804e4086: add r8, r9
    r8 = v12259;

    // 0x1804e408d: sub rcx, rbx
    rcx = v12328;

    // 0x1804e4090: add r8, rbx
    r8 = v12336;

    // 0x1804e40a4: add r9, rcx
    r9 = v12366;

    // 0x1804e40ae: sub rdx, qword ptr [rbp - 8]
    rdx = v11613;

    // 0x1804e40b2: sub r11, rdi
    r11 = t301;

    // 0x1804e40b9: add rdi, r11
    rdi = v11640;

    // 0x1804e40bc: sub rdx, r11
    rdx = v12397;

    // 0x1804e40bf: mov rcx, r15
    rcx = v12192;

    // 0x1804e40c2: or rcx, rax
    rcx = v11863;

    // 0x1804e40c9: add rdx, rdi
    rdx = v12417;

    // 0x1804e40d3: mov rdx, rsi
    rdx = v12065;

    // 0x1804e40e0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9376;

    // 0x1804e40f5: add r15, rsi
    r15 = v12475;

    // 0x1804e40f8: mov r8, qword ptr [rbp - 0x38]
    r8 = v9504;

    // 0x1804e4100: sub rsi, r15
    rsi = v12471;

    // 0x1804e410d: add rdi, rsi
    rdi = v12499;

    // 0x1804e4114: or r12, r8
    r12 = v12485;

    // 0x1804e412e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8462;

    // 0x1804e4157: add r12, r8
    r12 = v12522;

    // 0x1804e417f: add r9, r10
    r9 = v12604;

    // 0x1804e4182: sub r9, r8
    r9 = v12612;

    // 0x1804e4185: mov r14, qword ptr [rbp - 0x30]
    r14 = v10236;

    // 0x1804e418d: mov rax, qword ptr [rbp - 0x20]
    rax = v11901;

    // 0x1804e4194: sub rax, r8
    rax = v12636;

    // 0x1804e4197: sub rax, r9
    rax = v12644;

    // 0x1804e41b5: add rax, r10
    rax = v12604;

    // 0x1804e41b8: sub rax, r8
    rax = v12676;

    // 0x1804e41bb: add r8, r12
    r8 = v12568;

    // 0x1804e41be: sub rax, r9
    rax = v12684;

    // 0x1804e41c1: add r8, r9
    r8 = v12692;

    // 0x1804e41c4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10535;

    // 0x1804e41cc: sub rax, r11
    rax = v12700;

    // 0x1804e41cf: add r8, r11
    r8 = v12708;

    // 0x1804e41df: mov r12, qword ptr [rbp - 0x48]
    r12 = v10642;

    // 0x1804e41e7: add rcx, rax
    rcx = v12740;

    // 0x1804e41f1: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8104;

    // 0x1804e41f8: mov r9, qword ptr [rbp - 0x70]
    r9 = v8326;

    // 0x1804e4218: mov r11, r14
    r11 = v12628;

    // 0x1804e421b: sub rax, rcx
    rax = v12777;

    // 0x1804e422f: mov rax, qword ptr [rbp - 0x80]
    rax = v10711;

    // 0x1804e4236: sub rax, rcx
    rax = v12827;

    // 0x1804e4239: sub rax, r8
    rax = v12835;

    // 0x1804e423c: mov r14, rax
    r14 = v12843;

    // 0x1804e424c: add r8, rcx
    r8 = v12797;

    // 0x1804e4259: add rcx, r8
    rcx = v12871;

    // 0x1804e4260: add rcx, rax
    rcx = v12873;

    // 0x1804e4288: add rax, qword ptr [rbp - 0xa8]
    rax = t302;

    // 0x1804e42a4: sub rsi, rdi
    rsi = v12491;

    // 0x1804e42b1: add rcx, rsi
    rcx = v12960;

    // 0x1804e42b9: sub rsi, rcx
    rsi = v12952;

    // 0x1804e42c6: add r8, rsi
    r8 = v12982;

    // 0x1804e42cd: sub rsi, r8
    rsi = v12974;

    // 0x1804e42da: add r9, rsi
    r9 = v13004;

    // 0x1804e42e1: sub rsi, r9
    rsi = v12996;

    // 0x1804e42ee: add rsi, r11
    rsi = v13026;

    // 0x1804e42fc: add rax, r10
    rax = v12773;

    // 0x1804e42ff: add rax, r15
    rax = v13048;

    // 0x1804e4302: add rax, rdi
    rax = v13056;

    // 0x1804e4305: add rax, rcx
    rax = v13064;

    // 0x1804e4308: add rax, r8
    rax = v13072;

    // 0x1804e430b: add rax, r9
    rax = v13080;

    // 0x1804e430e: add rax, rsi
    rax = v13088;

    // 0x1804e4322: mov r12, rdx
    r12 = v12465;

    // 0x1804e432c: pop rbp
    rbp = v8077;

    // 0x180394916: mov rsp, r12
    rsp = v13122;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11432;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11744;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12057;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12198;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7246;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12378;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7312;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7376;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12446;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12754;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7669;

    // 0x1801a2ac8: mov rdi, qword ptr [rsp + 0x100]
    rdi = v8447;

    // 0x1801a2b02: mov rdx, rdi
    rdx = v13350;

    // 0x1801a2b05: imul rdx, rax
    rdx = t303;

    // 0x1801a2b09: mov rbp, rdx
    rbp = v13364;

    // 0x1801a2b0c: shr rbp, 0x20
    rbp = t304;

    // 0x1801a2b10: mov rcx, rdx
    rcx = v13364;

    // 0x1801a2b13: shr rcx, 0x3c
    rcx = t305;

    // 0x1801a2b17: shr rbp, cl
    rbp = t306;

    // 0x1801a2b1a: xor rbp, rdx
    rbp = t307;

    // 0x1801a2b1d: imul rbp, rax
    rbp = t308;

    // 0x1801a2b21: xor rbp, rdi
    rbp = t309;

    // 0x1801a2b34: imul r14, rbp
    r14 = t310;

    // 0x1801a2b3f: neg r14
    r14 = t311;

    // 0x1801a2b42: mov rcx, qword ptr [rax + r14]
    rcx = 0x0;

    // 0x1801a2b46: imul rbx, rbp
    rbx = t312;

    // 0x1801a2b51: neg rbx
    rbx = t313;

    // 0x1801a2b54: mov r12, qword ptr [rax + rbx]
    r12 = 0x0;

    // 0x1801a2b58: imul rsi, rbp
    rsi = t314;

    // 0x1801a2b6d: imul rdx, rbp
    rdx = t315;

    // 0x1801a2b7b: xor r8, rdi
    r8 = t316;

    // 0x1801a2b7e: xor r8, rdx
    r8 = t317;

    // 0x1801a2b89: neg rsi
    rsi = t318;

    // 0x1801a2b8c: mov rdx, qword ptr [rax + rsi]
    rdx = 0x0;

    // 0x1801a2b90: imul r10, rbp
    r10 = t319;

    // 0x1801a2ba0: sub rax, r10
    rax = t320;

    // 0x1801a2ba3: movabs r15, 0xe483610821bd85be
    r15 = 0xe483610821bd85be;

    // 0x1801a2bb2: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee7f = t328;
    *(uint8_t*)0x7fff001fee7e = t329;
    *(uint8_t*)0x7fff001fee7d = t330;
    *(uint8_t*)0x7fff001fee7c = t331;
    *(uint8_t*)0x7fff001fee7b = t332;
    *(uint8_t*)0x7fff001fee7a = t333;
    *(uint8_t*)0x7fff001fee79 = t334;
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
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001feebf = t342;
    *(uint8_t*)0x7fff001feebe = t343;
    *(uint8_t*)0x7fff001feebd = t344;
    *(uint8_t*)0x7fff001feebc = t345;
    *(uint8_t*)0x7fff001feebb = t346;
    *(uint8_t*)0x7fff001feeba = t347;
    *(uint8_t*)0x7fff001feeb9 = t348;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t349;
    *(uint8_t*)0x7fff001feec6 = t350;
    *(uint8_t*)0x7fff001feec5 = t351;
    *(uint8_t*)0x7fff001feec4 = t352;
    *(uint8_t*)0x7fff001feec3 = t353;
    *(uint8_t*)0x7fff001feec2 = t354;
    *(uint8_t*)0x7fff001feec1 = t355;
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
    *(uint8_t*)0x7fff001feee7 = t356;
    *(uint8_t*)0x7fff001feee6 = t357;
    *(uint8_t*)0x7fff001feee5 = t358;
    *(uint8_t*)0x7fff001feee4 = t359;
    *(uint8_t*)0x7fff001feee3 = t360;
    *(uint8_t*)0x7fff001feee2 = t361;
    *(uint8_t*)0x7fff001feee1 = t362;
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
    *(uint8_t*)0x7fff001feeff = t363;
    *(uint8_t*)0x7fff001feefe = t364;
    *(uint8_t*)0x7fff001feefd = t365;
    *(uint8_t*)0x7fff001feefc = t366;
    *(uint8_t*)0x7fff001feefb = t367;
    *(uint8_t*)0x7fff001feefa = t368;
    *(uint8_t*)0x7fff001feef9 = t369;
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
    *(uint8_t*)0x7fff001fef0f = t370;
    *(uint8_t*)0x7fff001fef0e = t371;
    *(uint8_t*)0x7fff001fef0d = t372;
    *(uint8_t*)0x7fff001fef0c = t373;
    *(uint8_t*)0x7fff001fef0b = t374;
    *(uint8_t*)0x7fff001fef0a = t375;
    *(uint8_t*)0x7fff001fef09 = t376;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t377;
    *(uint8_t*)0x7fff001fef36 = t378;
    *(uint8_t*)0x7fff001fef35 = t379;
    *(uint8_t*)0x7fff001fef34 = t380;
    *(uint8_t*)0x7fff001fef33 = t381;
    *(uint8_t*)0x7fff001fef32 = t382;
    *(uint8_t*)0x7fff001fef31 = t383;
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
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef7f = t391;
    *(uint8_t*)0x7fff001fef7e = t392;
    *(uint8_t*)0x7fff001fef7d = t393;
    *(uint8_t*)0x7fff001fef7c = t394;
    *(uint8_t*)0x7fff001fef7b = t395;
    *(uint8_t*)0x7fff001fef7a = t396;
    *(uint8_t*)0x7fff001fef79 = t397;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t398;
    *(uint8_t*)0x7fff001fefbe = t399;
    *(uint8_t*)0x7fff001fefbd = t400;
    *(uint8_t*)0x7fff001fefbc = t401;
    *(uint8_t*)0x7fff001fefbb = t402;
    *(uint8_t*)0x7fff001fefba = t403;
    *(uint8_t*)0x7fff001fefb9 = t404;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039fd32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811449b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811449c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180755cc3: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180755cd6: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x180755cef: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xab8095e6b9d25f9d;

    // 0x180755d02: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xab8095e6b9d25f9e;

    // 0x180755d0c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x180755d2f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2866;

    // 0x180755dac: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t405;
    *(uint8_t*)0x7fff001fed76 = t406;
    *(uint8_t*)0x7fff001fed75 = t407;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint8_t*)0x7fff001fed73 = t409;
    *(uint8_t*)0x7fff001fed72 = t410;
    *(uint8_t*)0x7fff001fed71 = t411;
    *(uint64_t*)0x7fff001fed70 = v3013;

    // 0x180755db7: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v3026;

    // 0x180755de5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3072;

    // 0x180755dfa: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2899;

    // 0x180755e23: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2960;

    // 0x180755e36: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3183;

    // 0x180755e3d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3201;

    // 0x180755ed8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t412;
    *(uint8_t*)0x7fff001fed9e = t413;
    *(uint8_t*)0x7fff001fed9d = t414;
    *(uint8_t*)0x7fff001fed9c = t415;
    *(uint8_t*)0x7fff001fed9b = t416;
    *(uint8_t*)0x7fff001fed9a = t417;
    *(uint8_t*)0x7fff001fed99 = t418;
    *(uint64_t*)0x7fff001fed98 = v3256;

    // 0x180755f0e: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t419;
    *(uint8_t*)0x7fff001fedce = t420;
    *(uint8_t*)0x7fff001fedcd = t421;
    *(uint8_t*)0x7fff001fedcc = t422;
    *(uint8_t*)0x7fff001fedcb = t423;
    *(uint8_t*)0x7fff001fedca = t424;
    *(uint8_t*)0x7fff001fedc9 = t425;
    *(uint64_t*)0x7fff001fedc8 = v3314;

    // 0x180755f6a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3569;

    // 0x180755f6e: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2f = t426;

    // 0x180755f80: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180755f86: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3610;

    // 0x180755f8e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3623;

    // 0x180756005: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3763;

    // 0x180756038: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3736;

    // 0x180756051: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3861;

    // 0x180756098: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa13d51edfa0acd4;

    // 0x18075609e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3965;

    // 0x1807560af: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3982;

    // 0x1807560c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdc838e6491141b4e;

    // 0x18075613d: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3638;

    // 0x180756166: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4108;

    // 0x18075617d: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v4009;

    // 0x1807561c7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d19ba3ffdc0ebd;

    // 0x1807561d7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4338;

    // 0x180756251: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t427;
    *(uint8_t*)0x7fff001fecee = t428;
    *(uint8_t*)0x7fff001feced = t429;
    *(uint8_t*)0x7fff001fecec = t430;
    *(uint8_t*)0x7fff001feceb = t431;
    *(uint8_t*)0x7fff001fecea = t432;
    *(uint8_t*)0x7fff001fece9 = t433;
    *(uint64_t*)0x7fff001fece8 = v4411;

    // 0x180756287: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t434;
    *(uint8_t*)0x7fff001fecf6 = t435;
    *(uint8_t*)0x7fff001fecf5 = t436;
    *(uint8_t*)0x7fff001fecf4 = t437;
    *(uint8_t*)0x7fff001fecf3 = t438;
    *(uint8_t*)0x7fff001fecf2 = t439;
    *(uint8_t*)0x7fff001fecf1 = t440;
    *(uint64_t*)0x7fff001fecf0 = v4460;

    // 0x1807562ac: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4582;

    // 0x1807562f2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x180756306: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4690;

    // 0x18075632a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4721;

    // 0x180756342: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4758;

    // 0x180756368: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v4248;

    // 0x180756376: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4819;

    // 0x180756381: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4838;

    // 0x18075639d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4881;

    // 0x1807563df: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t442;
    *(uint8_t*)0x7fff001fed46 = t443;
    *(uint8_t*)0x7fff001fed45 = t444;
    *(uint8_t*)0x7fff001fed44 = t445;
    *(uint8_t*)0x7fff001fed43 = t446;
    *(uint8_t*)0x7fff001fed42 = t447;
    *(uint8_t*)0x7fff001fed41 = t448;
    *(uint64_t*)0x7fff001fed40 = v4943;

    // 0x1807563e9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4962;

    // 0x1807563fb: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t449;
    *(uint8_t*)0x7fff001fed36 = t450;
    *(uint8_t*)0x7fff001fed35 = t451;
    *(uint8_t*)0x7fff001fed34 = t452;
    *(uint8_t*)0x7fff001fed33 = t453;
    *(uint8_t*)0x7fff001fed32 = t454;
    *(uint8_t*)0x7fff001fed31 = t455;
    *(uint64_t*)0x7fff001fed30 = v4989;

    // 0x18075641a: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t456;
    *(uint8_t*)0x7fff001fed16 = t457;
    *(uint8_t*)0x7fff001fed15 = t458;
    *(uint8_t*)0x7fff001fed14 = t459;
    *(uint8_t*)0x7fff001fed13 = t460;
    *(uint8_t*)0x7fff001fed12 = t461;
    *(uint8_t*)0x7fff001fed11 = t462;
    *(uint64_t*)0x7fff001fed10 = v5020;

    // 0x180756429: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t463;
    *(uint8_t*)0x7fff001fed0e = t464;
    *(uint8_t*)0x7fff001fed0d = t465;
    *(uint8_t*)0x7fff001fed0c = t466;
    *(uint8_t*)0x7fff001fed0b = t467;
    *(uint8_t*)0x7fff001fed0a = t468;
    *(uint8_t*)0x7fff001fed09 = t469;
    *(uint64_t*)0x7fff001fed08 = v5039;

    // 0x180756438: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x1f;
    *(uint8_t*)0x7fff001fecfe = 0x6d;
    *(uint8_t*)0x7fff001fecfd = 0x6d;
    *(uint8_t*)0x7fff001fecfc = 0x6;
    *(uint8_t*)0x7fff001fecfb = 0x83;
    *(uint8_t*)0x7fff001fecfa = 0x6d;
    *(uint8_t*)0x7fff001fecf9 = 0x5c;
    *(uint64_t*)0x7fff001fecf8 = v5058;

    // 0x180756448: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5077;

    // 0x180756450: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5092;

    // 0x180756459: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5105;

    // 0x180756465: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t470;
    *(uint8_t*)0x7fff001fed1e = t471;
    *(uint8_t*)0x7fff001fed1d = t472;
    *(uint8_t*)0x7fff001fed1c = t473;
    *(uint8_t*)0x7fff001fed1b = t474;
    *(uint8_t*)0x7fff001fed1a = t475;
    *(uint8_t*)0x7fff001fed19 = t476;
    *(uint64_t*)0x7fff001fed18 = v5118;

    // 0x180756474: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t477;
    *(uint8_t*)0x7fff001fed26 = t478;
    *(uint8_t*)0x7fff001fed25 = t479;
    *(uint8_t*)0x7fff001fed24 = t480;
    *(uint8_t*)0x7fff001fed23 = t481;
    *(uint8_t*)0x7fff001fed22 = t482;
    *(uint8_t*)0x7fff001fed21 = t483;
    *(uint64_t*)0x7fff001fed20 = v5131;

    // 0x180756483: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t484;
    *(uint8_t*)0x7fff001fed06 = t485;
    *(uint8_t*)0x7fff001fed05 = t486;
    *(uint8_t*)0x7fff001fed04 = t487;
    *(uint8_t*)0x7fff001fed03 = t488;
    *(uint8_t*)0x7fff001fed02 = t489;
    *(uint8_t*)0x7fff001fed01 = t490;
    *(uint64_t*)0x7fff001fed00 = v5144;

    // 0x1807564a8: mov ecx, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x1807564ab: and ecx, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x1807564ad: lea r10d, [rax + r11]
    *(bytes<0>*)<sym> = t491;

    // 0x1807564b1: and r10d, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1807564b4: lea r9d, [rax + r11]
    *(bytes<0>*)<sym> = t491;

    // 0x1807564b8: add r9d, 8
    *(bytes<0>*)<sym> = t494;

    // 0x1807564bc: and r9d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1807564d0: mov esi, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x1807564d3: and esi, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1807564d7: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807564df: lea r14d, [rdi + r8]
    *(bytes<0>*)<sym> = t496;

    // 0x1807564e3: and r14d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1807564e6: cmp r9d, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x1807564eb: adc ecx, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x1807564f8: and r10d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x180756503: cmp r10d, r14d
    *(bytes<0>*)<sym> = t502;

    // 0x180756509: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180756510: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180756522: movzx eax, dl
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x180756579: lea edi, [rsi + r13]
    *(bytes<0>*)<sym> = t505;

    // 0x18075657d: and edi, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x18075657f: add r13d, esi
    *(bytes<0>*)<sym> = t505;

    // 0x180756582: add r13d, 8
    *(bytes<0>*)<sym> = t507;

    // 0x180756586: and r13d, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x180756598: cmp eax, edi
    *(bytes<0>*)<sym> = t509;

    // 0x18075659d: add r8d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x1807565a3: and ebx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1807565a7: cmp r13d, 8
    *(bytes<0>*)<sym> = t512;

    // 0x1807565ae: add edx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1807565c1: cmp r14d, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x1807565c7: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t515;

    // 0x1807565d7: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t516;

    // 0x1807565f4: movzx eax, al
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x180756616: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x180756659: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5774;

    // 0x180756668: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180756672: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807566a4: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807566ae: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807566ba: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807566c5: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180756776: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6272;

    // 0x1807567d5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6379;

    // 0x1807567ee: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6417;

    // 0x1807567fc: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6212;

    // 0x180756804: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6445;

    // 0x180756956: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6840;

    // 0x180756997: mov qword ptr [r9], rax
    *(uint64_t*)0x7fff001fee40 = v6848;

    // 0x1807569b1: movzx ecx, cl
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1807569d8: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t521;
    *(uint8_t*)0x7fff001fee7e = t522;
    *(uint8_t*)0x7fff001fee7d = t523;
    *(uint8_t*)0x7fff001fee7c = t524;
    *(uint8_t*)0x7fff001fee7b = t525;
    *(uint8_t*)0x7fff001fee7a = t526;
    *(uint8_t*)0x7fff001fee79 = t527;
    *(uint64_t*)0x7fff001fee78 = v7006;

    // 0x180756a4f: mov qword ptr [r9 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t528;
    *(uint8_t*)0x7fff001feebe = t529;
    *(uint8_t*)0x7fff001feebd = t530;
    *(uint8_t*)0x7fff001feebc = t531;
    *(uint8_t*)0x7fff001feebb = t532;
    *(uint8_t*)0x7fff001feeba = t533;
    *(uint8_t*)0x7fff001feeb9 = t534;
    *(uint64_t*)0x7fff001feeb8 = v7151;

    // 0x180756a6b: mov qword ptr [r9 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t535;
    *(uint8_t*)0x7fff001feec6 = t536;
    *(uint8_t*)0x7fff001feec5 = t537;
    *(uint8_t*)0x7fff001feec4 = t538;
    *(uint8_t*)0x7fff001feec3 = t539;
    *(uint8_t*)0x7fff001feec2 = t540;
    *(uint8_t*)0x7fff001feec1 = t541;
    *(uint64_t*)0x7fff001feec0 = v7186;

    // 0x180756aa0: mov qword ptr [r9 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t542;
    *(uint8_t*)0x7fff001feee6 = t543;
    *(uint8_t*)0x7fff001feee5 = t544;
    *(uint8_t*)0x7fff001feee4 = t545;
    *(uint8_t*)0x7fff001feee3 = t546;
    *(uint8_t*)0x7fff001feee2 = t547;
    *(uint8_t*)0x7fff001feee1 = t548;
    *(uint64_t*)0x7fff001feee0 = v7246;

    // 0x180756ab8: mov qword ptr [r9 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t549;
    *(uint8_t*)0x7fff001fef0e = t550;
    *(uint8_t*)0x7fff001fef0d = t551;
    *(uint8_t*)0x7fff001fef0c = t552;
    *(uint8_t*)0x7fff001fef0b = t553;
    *(uint8_t*)0x7fff001fef0a = t554;
    *(uint8_t*)0x7fff001fef09 = t555;
    *(uint64_t*)0x7fff001fef08 = v7279;

    // 0x180756ad0: mov qword ptr [r9 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t556;
    *(uint8_t*)0x7fff001fef3e = t557;
    *(uint8_t*)0x7fff001fef3d = t558;
    *(uint8_t*)0x7fff001fef3c = t559;
    *(uint8_t*)0x7fff001fef3b = t560;
    *(uint8_t*)0x7fff001fef3a = t561;
    *(uint8_t*)0x7fff001fef39 = t562;
    *(uint64_t*)0x7fff001fef38 = v7312;

    // 0x180756b12: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t563;
    *(uint8_t*)0x7fff001fef66 = t564;
    *(uint8_t*)0x7fff001fef65 = t565;
    *(uint8_t*)0x7fff001fef64 = t566;
    *(uint8_t*)0x7fff001fef63 = t567;
    *(uint8_t*)0x7fff001fef62 = t568;
    *(uint8_t*)0x7fff001fef61 = t569;
    *(uint64_t*)0x7fff001fef60 = v7376;

    // 0x180756b82: mov ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x180756bed: mov qword ptr [r9 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v7650;

    // 0x180756bf8: mov qword ptr [r9 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v7669;

    // 0x180756c99: mov qword ptr [rax + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7860;

    // 0x1804e336a: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v8077;

    // 0x1804e3399: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2f76b06a4709759;

    // 0x1804e33ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2f76b06a470975a;

    // 0x1804e33bf: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v8104;

    // 0x1804e33ea: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xbd9072ddd38444f1;

    // 0x1804e33f1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8212;

    // 0x1804e3404: cmp r14, r10
    *(bytes<0>*)<sym> = 0xbd9072ddd38444f2;

    // 0x1804e343c: cmp r14, r10
    *(bytes<0>*)<sym> = 0x6b80ecef0717ecb8;

    // 0x1804e3450: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xe;
    *(uint8_t*)0x7fff001fedc6 = 0xaa;
    *(uint8_t*)0x7fff001fedc5 = 0x6f;
    *(uint8_t*)0x7fff001fedc4 = 0xec;
    *(uint8_t*)0x7fff001fedc3 = 0xfc;
    *(uint8_t*)0x7fff001fedc2 = 0x6f;
    *(uint8_t*)0x7fff001fedc1 = 0x69;
    *(uint64_t*)0x7fff001fedc0 = v8326;

    // 0x1804e345a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v8067;

    // 0x1804e3463: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t578;
    *(uint8_t*)0x7fff001fee2e = t579;
    *(uint8_t*)0x7fff001fee2d = t580;
    *(uint8_t*)0x7fff001fee2c = t581;
    *(uint8_t*)0x7fff001fee2b = t582;
    *(uint8_t*)0x7fff001fee2a = t583;
    *(uint8_t*)0x7fff001fee29 = t584;
    *(uint64_t*)0x7fff001fee28 = v8366;

    // 0x1804e3476: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t585;
    *(uint8_t*)0x7fff001fee16 = t586;
    *(uint8_t*)0x7fff001fee15 = t587;
    *(uint8_t*)0x7fff001fee14 = t588;
    *(uint8_t*)0x7fff001fee13 = t589;
    *(uint8_t*)0x7fff001fee12 = t590;
    *(uint8_t*)0x7fff001fee11 = t591;
    *(uint64_t*)0x7fff001fee10 = v8393;

    // 0x1804e347f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t592;
    *(uint8_t*)0x7fff001fed6e = t593;
    *(uint8_t*)0x7fff001fed6d = t594;
    *(uint8_t*)0x7fff001fed6c = t595;
    *(uint8_t*)0x7fff001fed6b = t596;
    *(uint8_t*)0x7fff001fed6a = t597;
    *(uint8_t*)0x7fff001fed69 = t598;
    *(uint64_t*)0x7fff001fed68 = v8406;

    // 0x1804e348e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t599;
    *(uint8_t*)0x7fff001fed56 = t600;
    *(uint8_t*)0x7fff001fed55 = t601;
    *(uint8_t*)0x7fff001fed54 = t602;
    *(uint8_t*)0x7fff001fed53 = t603;
    *(uint8_t*)0x7fff001fed52 = t604;
    *(uint8_t*)0x7fff001fed51 = t605;
    *(uint64_t*)0x7fff001fed50 = v8419;

    // 0x1804e34a5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t606;
    *(uint8_t*)0x7fff001fed4e = t607;
    *(uint8_t*)0x7fff001fed4d = t608;
    *(uint8_t*)0x7fff001fed4c = t609;
    *(uint8_t*)0x7fff001fed4b = t610;
    *(uint8_t*)0x7fff001fed4a = t611;
    *(uint8_t*)0x7fff001fed49 = t612;
    *(uint64_t*)0x7fff001fed48 = v8434;

    // 0x1804e34bc: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t613;
    *(uint8_t*)0x7fff001fee1e = t614;
    *(uint8_t*)0x7fff001fee1d = t615;
    *(uint8_t*)0x7fff001fee1c = t616;
    *(uint8_t*)0x7fff001fee1b = t617;
    *(uint8_t*)0x7fff001fee1a = t618;
    *(uint8_t*)0x7fff001fee19 = t619;
    *(uint64_t*)0x7fff001fee18 = v8449;

    // 0x1804e34c8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8462;

    // 0x1804e3507: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xef;
    *(uint8_t*)0x7fff001fed66 = 0x6e;
    *(uint8_t*)0x7fff001fed65 = 0xcd;
    *(uint8_t*)0x7fff001fed64 = 0x67;
    *(uint8_t*)0x7fff001fed63 = 0x1a;
    *(uint8_t*)0x7fff001fed62 = 0x37;
    *(uint8_t*)0x7fff001fed61 = 0x38;
    *(uint64_t*)0x7fff001fed60 = v8509;

    // 0x1804e352e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x82;
    *(uint8_t*)0x7fff001fed5e = 0x62;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x30;
    *(uint8_t*)0x7fff001fed5b = 0x3c;
    *(uint8_t*)0x7fff001fed5a = 0x55;
    *(uint8_t*)0x7fff001fed59 = 0xaf;
    *(uint64_t*)0x7fff001fed58 = v8549;

    // 0x1804e3549: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x9;
    *(uint8_t*)0x7fff001fed7e = 0x27;
    *(uint8_t*)0x7fff001fed7d = 0xc9;
    *(uint8_t*)0x7fff001fed7c = 0x18;
    *(uint8_t*)0x7fff001fed7b = 0xa8;
    *(uint8_t*)0x7fff001fed7a = 0xee;
    *(uint8_t*)0x7fff001fed79 = 0x73;
    *(uint64_t*)0x7fff001fed78 = v8545;

    // 0x1804e3569: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v8641;

    // 0x1804e35cf: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v8383;

    // 0x1804e35d7: mov dword ptr [r8 + rax], ebx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x0;

    // 0x1804e3606: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v8432;

    // 0x1804e3620: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8874;

    // 0x1804e36a6: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff027 = t620;
    *(uint8_t*)0x7fff001ff026 = t621;
    *(uint8_t*)0x7fff001ff025 = t622;
    *(uint8_t*)0x7fff001ff024 = t623;
    *(uint8_t*)0x7fff001ff023 = t624;
    *(uint8_t*)0x7fff001ff022 = t625;
    *(uint8_t*)0x7fff001ff021 = t626;
    *(uint64_t*)0x7fff001ff020 = v8447;

    // 0x1804e37cb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26e2d1771cfef03c;

    // 0x1804e37db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9376;

    // 0x1804e3843: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9504;

    // 0x1804e3868: cmp r14, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x1804e38ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t628;

    // 0x1804e38ec: cmp r14, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x1804e38f7: and ecx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1804e38ff: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9726;

    // 0x1804e392f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t631;
    *(uint8_t*)0x7fff001fed8e = t632;
    *(uint8_t*)0x7fff001fed8d = t633;
    *(uint8_t*)0x7fff001fed8c = t634;
    *(uint8_t*)0x7fff001fed8b = t635;
    *(uint8_t*)0x7fff001fed8a = t636;
    *(uint8_t*)0x7fff001fed89 = t637;
    *(uint64_t*)0x7fff001fed88 = v9795;

    // 0x1804e39ae: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x28;
    *(uint8_t*)0x7fff001fedf6 = 0xa7;
    *(uint8_t*)0x7fff001fedf5 = 0x84;
    *(uint8_t*)0x7fff001fedf4 = 0x20;
    *(uint8_t*)0x7fff001fedf3 = 0xd2;
    *(uint8_t*)0x7fff001fedf2 = 0xb5;
    *(uint8_t*)0x7fff001fedf1 = 0xb7;
    *(uint64_t*)0x7fff001fedf0 = v8889;

    // 0x1804e39c5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9985;

    // 0x1804e39dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xea0eef15487a07d0;

    // 0x1804e3a1f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1ed5c5ead91e8e73;

    // 0x1804e3a61: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x186d40d33b20b214;

    // 0x1804e3a96: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10236;

    // 0x1804e3aa4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x29;
    *(uint8_t*)0x7fff001fedae = 0x96;
    *(uint8_t*)0x7fff001fedad = 0xd8;
    *(uint8_t*)0x7fff001fedac = 0xd3;
    *(uint8_t*)0x7fff001fedab = 0xea;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0xb1;
    *(uint64_t*)0x7fff001feda8 = v10267;

    // 0x1804e3b8e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10535;

    // 0x1804e3bd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3bee: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10642;

    // 0x1804e3c1e: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xb0;
    *(uint8_t*)0x7fff001fedb6 = 0x39;
    *(uint8_t*)0x7fff001fedb5 = 0xdc;
    *(uint8_t*)0x7fff001fedb4 = 0x96;
    *(uint8_t*)0x7fff001fedb3 = 0x45;
    *(uint8_t*)0x7fff001fedb2 = 0x5;
    *(uint8_t*)0x7fff001fedb1 = 0xd6;
    *(uint64_t*)0x7fff001fedb0 = v10711;

    // 0x1804e3c59: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x47;
    *(uint8_t*)0x7fff001fee26 = 0x29;
    *(uint8_t*)0x7fff001fee25 = 0x8b;
    *(uint8_t*)0x7fff001fee24 = 0x32;
    *(uint8_t*)0x7fff001fee23 = 0xe1;
    *(uint8_t*)0x7fff001fee22 = 0xb5;
    *(uint8_t*)0x7fff001fee21 = 0x33;
    *(uint64_t*)0x7fff001fee20 = v10803;

    // 0x1804e3c6a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10828;

    // 0x1804e3c6e: lea r15d, [r12 + rsi]
    *(bytes<0>*)<sym> = t638;

    // 0x1804e3c90: mov edi, esi
    *(bytes<0>*)<sym> = t638;

    // 0x1804e3c92: and edi, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x1804e3c94: and r9d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1804e3c9a: and r13d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1804e3c9d: add r15d, 0x268be2
    *(bytes<0>*)<sym> = t641;

    // 0x1804e3ca4: and r15d, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x1804e3cb5: lea r8d, [r11 + r12]
    *(bytes<0>*)<sym> = t643;

    // 0x1804e3cb9: and r12d, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x1804e3cbe: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cc7: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3cd4: and edi, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1804e3cdf: and r9d, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1804e3ce2: cmp r15d, r13d
    *(bytes<0>*)<sym> = t646;

    // 0x1804e3ce5: adc r8d, 0x75d577
    *(bytes<0>*)<sym> = t647;

    // 0x1804e3cec: and ecx, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x1804e3d17: cmp r12d, edi
    *(bytes<0>*)<sym> = t649;

    // 0x1804e3d23: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d31: or r12d, eax
    *(bytes<0>*)<sym> = t650;

    // 0x1804e3d36: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d43: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804e3d54: add r13d, r8d
    *(bytes<0>*)<sym> = t651;

    // 0x1804e3d57: cmp ecx, r9d
    *(bytes<0>*)<sym> = t652;

    // 0x1804e3d5a: adc r13d, r12d
    *(bytes<0>*)<sym> = t653;

    // 0x1804e3d6d: add r13d, 0x1e2ed
    *(bytes<0>*)<sym> = t654;

    // 0x1804e3e04: cmp r8, rsi
    *(bytes<0>*)<sym> = t655;

    // 0x1804e3e0b: add edi, r9d
    *(bytes<0>*)<sym> = t656;

    // 0x1804e3e11: cmp rcx, rbx
    *(bytes<0>*)<sym> = t657;

    // 0x1804e3e14: adc edi, r14d
    *(bytes<0>*)<sym> = t658;

    // 0x1804e3e17: cmp rsi, r11
    *(bytes<0>*)<sym> = t659;

    // 0x1804e3e22: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = 0x47;
    *(uint8_t*)0x7fff001fee46 = 0x29;
    *(uint8_t*)0x7fff001fee45 = 0x8b;
    *(uint8_t*)0x7fff001fee44 = 0x32;
    *(uint8_t*)0x7fff001fee43 = 0xe1;
    *(uint8_t*)0x7fff001fee42 = 0xb5;
    *(uint8_t*)0x7fff001fee41 = 0x33;
    *(uint64_t*)0x7fff001fee40 = v11547;

    // 0x1804e3e25: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t660;
    *(uint8_t*)0x7fff001fee4e = t661;
    *(uint8_t*)0x7fff001fee4d = t662;
    *(uint8_t*)0x7fff001fee4c = t663;
    *(uint8_t*)0x7fff001fee4b = t664;
    *(uint8_t*)0x7fff001fee4a = t665;
    *(uint8_t*)0x7fff001fee49 = t666;
    *(uint64_t*)0x7fff001fee48 = v11432;

    // 0x1804e3e29: sbb edi, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x1804e3e2c: add edi, 0x1e2edeb
    *(bytes<0>*)<sym> = t668;

    // 0x1804e3e59: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11625;

    // 0x1804e3e92: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11722;

    // 0x1804e3e9d: mov qword ptr [r9 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t669;
    *(uint8_t*)0x7fff001fee7e = t670;
    *(uint8_t*)0x7fff001fee7d = t671;
    *(uint8_t*)0x7fff001fee7c = t672;
    *(uint8_t*)0x7fff001fee7b = t673;
    *(uint8_t*)0x7fff001fee7a = t674;
    *(uint8_t*)0x7fff001fee79 = t675;
    *(uint64_t*)0x7fff001fee78 = v11744;

    // 0x1804e3f35: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x67;
    *(uint8_t*)0x7fff001fee16 = 0xa1;
    *(uint8_t*)0x7fff001fee15 = 0x2b;
    *(uint8_t*)0x7fff001fee14 = 0x3c;
    *(uint8_t*)0x7fff001fee13 = 0x47;
    *(uint8_t*)0x7fff001fee12 = 0xa6;
    *(uint8_t*)0x7fff001fee11 = 0x99;
    *(uint64_t*)0x7fff001fee10 = v11901;

    // 0x1804e3f98: mov qword ptr [rsi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v12057;

    // 0x1804e400a: mov qword ptr [rsi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v12198;

    // 0x1804e40a7: mov qword ptr [rsi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v12378;

    // 0x1804e40cc: mov qword ptr [rsi + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t676;
    *(uint8_t*)0x7fff001fef7e = t677;
    *(uint8_t*)0x7fff001fef7d = t678;
    *(uint8_t*)0x7fff001fef7c = t679;
    *(uint8_t*)0x7fff001fef7b = t680;
    *(uint8_t*)0x7fff001fef7a = t681;
    *(uint8_t*)0x7fff001fef79 = t682;
    *(uint64_t*)0x7fff001fef78 = v12446;

    // 0x1804e41ea: mov qword ptr [rdx + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v12754;

    // 0x1804e4263: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12885;

    // 0x1804e4274: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12904;

    // 0x1804e428f: mov qword ptr [rdx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t683;
    *(uint8_t*)0x7fff001fefee = t684;
    *(uint8_t*)0x7fff001fefed = t685;
    *(uint8_t*)0x7fff001fefec = t686;
    *(uint8_t*)0x7fff001fefeb = t687;
    *(uint8_t*)0x7fff001fefea = t688;
    *(uint8_t*)0x7fff001fefe9 = t689;
    *(uint64_t*)0x7fff001fefe8 = v12927;

    // 0x180394919: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x18039491e;

    // 0x180394926: call 0x1801a2aac
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x18039492b;

    // 0x1801a2aac: push r15
    *(uint8_t*)0x7fff001feff7 = t690;
    *(uint8_t*)0x7fff001feff6 = t691;
    *(uint8_t*)0x7fff001feff5 = t692;
    *(uint8_t*)0x7fff001feff4 = t693;
    *(uint8_t*)0x7fff001feff3 = t694;
    *(uint8_t*)0x7fff001feff2 = t695;
    *(uint8_t*)0x7fff001feff1 = t696;
    *(uint64_t*)0x7fff001feff0 = v13172;

    // 0x1801a2aae: push r14
    *(uint8_t*)0x7fff001fefef = t697;
    *(uint8_t*)0x7fff001fefee = t698;
    *(uint8_t*)0x7fff001fefed = t699;
    *(uint8_t*)0x7fff001fefec = t700;
    *(uint8_t*)0x7fff001fefeb = t701;
    *(uint8_t*)0x7fff001fefea = t702;
    *(uint8_t*)0x7fff001fefe9 = t703;
    *(uint64_t*)0x7fff001fefe8 = v13176;

    // 0x1801a2ab0: push r13
    *(uint8_t*)0x7fff001fefe7 = t704;
    *(uint8_t*)0x7fff001fefe6 = t705;
    *(uint8_t*)0x7fff001fefe5 = t706;
    *(uint8_t*)0x7fff001fefe4 = t707;
    *(uint8_t*)0x7fff001fefe3 = t708;
    *(uint8_t*)0x7fff001fefe2 = t709;
    *(uint8_t*)0x7fff001fefe1 = t710;
    *(uint64_t*)0x7fff001fefe0 = v13196;

    // 0x1801a2ab2: push r12
    *(uint8_t*)0x7fff001fefdf = t711;
    *(uint8_t*)0x7fff001fefde = t712;
    *(uint8_t*)0x7fff001fefdd = t713;
    *(uint8_t*)0x7fff001fefdc = t714;
    *(uint8_t*)0x7fff001fefdb = t715;
    *(uint8_t*)0x7fff001fefda = t716;
    *(uint8_t*)0x7fff001fefd9 = t717;
    *(uint64_t*)0x7fff001fefd8 = v13186;

    // 0x1801a2ab4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t718;
    *(uint8_t*)0x7fff001fefd6 = t719;
    *(uint8_t*)0x7fff001fefd5 = t720;
    *(uint8_t*)0x7fff001fefd4 = t721;
    *(uint8_t*)0x7fff001fefd3 = t722;
    *(uint8_t*)0x7fff001fefd2 = t723;
    *(uint8_t*)0x7fff001fefd1 = t724;
    *(uint64_t*)0x7fff001fefd0 = v13192;

    // 0x1801a2ab5: push rdi
    *(uint8_t*)0x7fff001fefcf = t725;
    *(uint8_t*)0x7fff001fefce = t726;
    *(uint8_t*)0x7fff001fefcd = t727;
    *(uint8_t*)0x7fff001fefcc = t728;
    *(uint8_t*)0x7fff001fefcb = t729;
    *(uint8_t*)0x7fff001fefca = t730;
    *(uint8_t*)0x7fff001fefc9 = t731;
    *(uint64_t*)0x7fff001fefc8 = v13150;

    // 0x1801a2ab6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t732;
    *(uint8_t*)0x7fff001fefc6 = t733;
    *(uint8_t*)0x7fff001fefc5 = t734;
    *(uint8_t*)0x7fff001fefc4 = t735;
    *(uint8_t*)0x7fff001fefc3 = t736;
    *(uint8_t*)0x7fff001fefc2 = t737;
    *(uint8_t*)0x7fff001fefc1 = t738;
    *(uint64_t*)0x7fff001fefc0 = v13206;

    // 0x1801a2ab7: push rbx
    *(uint8_t*)0x7fff001fefbf = t739;
    *(uint8_t*)0x7fff001fefbe = t740;
    *(uint8_t*)0x7fff001fefbd = t741;
    *(uint8_t*)0x7fff001fefbc = t742;
    *(uint8_t*)0x7fff001fefbb = t743;
    *(uint8_t*)0x7fff001fefba = t744;
    *(uint8_t*)0x7fff001fefb9 = t745;
    *(uint64_t*)0x7fff001fefb8 = v13184;

    // 0x1801a2abf: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v13166;

    // 0x1801a2ac4: mov dword ptr [rsp + 0x3c], ecx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x40;
    *(uint32_t*)0x7fff001fef5c = 0x40;

    // 0x1801a2b29: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v13178;

    // 0x1801a2b31: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fef87 = t746;
    *(uint8_t*)0x7fff001fef86 = t747;
    *(uint8_t*)0x7fff001fef85 = t748;
    *(uint8_t*)0x7fff001fef84 = t749;
    *(uint8_t*)0x7fff001fef83 = t750;
    *(uint8_t*)0x7fff001fef82 = t751;
    *(uint8_t*)0x7fff001fef81 = t752;
    *(uint64_t*)0x7fff001fef80 = v13156;

    // 0x1801a2b81: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fefb7 = t753;
    *(uint8_t*)0x7fff001fefb6 = t754;
    *(uint8_t*)0x7fff001fefb5 = t755;
    *(uint8_t*)0x7fff001fefb4 = t756;
    *(uint8_t*)0x7fff001fefb3 = t757;
    *(uint8_t*)0x7fff001fefb2 = t758;
    *(uint8_t*)0x7fff001fefb1 = t759;
    *(uint64_t*)0x7fff001fefb0 = v13469;

    // 0x1801a2b9b: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fef57 = t760;
    *(uint8_t*)0x7fff001fef56 = t761;
    *(uint8_t*)0x7fff001fef55 = t762;
    *(uint8_t*)0x7fff001fef54 = t763;
    *(uint8_t*)0x7fff001fef53 = t764;
    *(uint8_t*)0x7fff001fef52 = t765;
    *(uint8_t*)0x7fff001fef51 = t766;
    *(uint64_t*)0x7fff001fef50 = v13518;

    // 0x1801a2bad: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef4f = t767;
    *(uint8_t*)0x7fff001fef4e = t768;
    *(uint8_t*)0x7fff001fef4d = t769;
    *(uint8_t*)0x7fff001fef4c = t770;
    *(uint8_t*)0x7fff001fef4b = t771;
    *(uint8_t*)0x7fff001fef4a = t772;
    *(uint8_t*)0x7fff001fef49 = t773;
    *(uint64_t*)0x7fff001fef48 = v13490;

    // 0x1801a2bb2: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x2b;
    *(uint64_t*)0x7fff001fef18 = 0x1801a2bb4;

    // 0xb92d03ea3cd44b94: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t774;
    *(uint8_t*)0xb92d03ea3cd44b94 = t774;

    // 0xb92d03ea3cd44b96: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t775;
    *(uint8_t*)0xb92d03ea3cd44b94 = t775;

    // 0xb92d03ea3cd44b98: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t776;
    *(uint8_t*)0xb92d03ea3cd44b94 = t776;

    // 0xb92d03ea3cd44b9a: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t777;
    *(uint8_t*)0xb92d03ea3cd44b94 = t777;

    // 0xb92d03ea3cd44b9c: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t778;
    *(uint8_t*)0xb92d03ea3cd44b94 = t778;

    // 0xb92d03ea3cd44b9e: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t779;
    *(uint8_t*)0xb92d03ea3cd44b94 = t779;

    // 0xb92d03ea3cd44ba0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t780;
    *(uint8_t*)0xb92d03ea3cd44b94 = t780;

    // 0xb92d03ea3cd44ba2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t781;
    *(uint8_t*)0xb92d03ea3cd44b94 = t781;

    // 0xb92d03ea3cd44ba4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t782;
    *(uint8_t*)0xb92d03ea3cd44b94 = t782;

    // 0xb92d03ea3cd44ba6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t783;
    *(uint8_t*)0xb92d03ea3cd44b94 = t783;

    // 0xb92d03ea3cd44ba8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t784;
    *(uint8_t*)0xb92d03ea3cd44b94 = t784;

    // 0xb92d03ea3cd44baa: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t785;
    *(uint8_t*)0xb92d03ea3cd44b94 = t785;

    // 0xb92d03ea3cd44bac: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t786;
    *(uint8_t*)0xb92d03ea3cd44b94 = t786;

    // 0xb92d03ea3cd44bae: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t787;
    *(uint8_t*)0xb92d03ea3cd44b94 = t787;

    // 0xb92d03ea3cd44bb0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t788;
    *(uint8_t*)0xb92d03ea3cd44b94 = t788;

    // 0xb92d03ea3cd44bb2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t789;
    *(uint8_t*)0xb92d03ea3cd44b94 = t789;

    // 0xb92d03ea3cd44bb4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t790;
    *(uint8_t*)0xb92d03ea3cd44b94 = t790;

    // 0xb92d03ea3cd44bb6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t791;
    *(uint8_t*)0xb92d03ea3cd44b94 = t791;

    // 0xb92d03ea3cd44bb8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t792;
    *(uint8_t*)0xb92d03ea3cd44b94 = t792;

    // 0xb92d03ea3cd44bba: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t793;
    *(uint8_t*)0xb92d03ea3cd44b94 = t793;

    // 0xb92d03ea3cd44bbc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t794;
    *(uint8_t*)0xb92d03ea3cd44b94 = t794;

    // 0xb92d03ea3cd44bbe: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t795;
    *(uint8_t*)0xb92d03ea3cd44b94 = t795;

    // 0xb92d03ea3cd44bc0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t796;
    *(uint8_t*)0xb92d03ea3cd44b94 = t796;

    // 0xb92d03ea3cd44bc2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t797;
    *(uint8_t*)0xb92d03ea3cd44b94 = t797;

    // 0xb92d03ea3cd44bc4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t798;
    *(uint8_t*)0xb92d03ea3cd44b94 = t798;

    // 0xb92d03ea3cd44bc6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t799;
    *(uint8_t*)0xb92d03ea3cd44b94 = t799;

    // 0xb92d03ea3cd44bc8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t800;
    *(uint8_t*)0xb92d03ea3cd44b94 = t800;

    // 0xb92d03ea3cd44bca: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t801;
    *(uint8_t*)0xb92d03ea3cd44b94 = t801;

    // 0xb92d03ea3cd44bcc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t802;
    *(uint8_t*)0xb92d03ea3cd44b94 = t802;

    // 0xb92d03ea3cd44bce: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t803;
    *(uint8_t*)0xb92d03ea3cd44b94 = t803;

    // 0xb92d03ea3cd44bd0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t804;
    *(uint8_t*)0xb92d03ea3cd44b94 = t804;

    // 0xb92d03ea3cd44bd2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t805;
    *(uint8_t*)0xb92d03ea3cd44b94 = t805;

    // 0xb92d03ea3cd44bd4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t806;
    *(uint8_t*)0xb92d03ea3cd44b94 = t806;

    // 0xb92d03ea3cd44bd6: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t807;
    *(uint8_t*)0xb92d03ea3cd44b94 = t807;

    // 0xb92d03ea3cd44bd8: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t808;
    *(uint8_t*)0xb92d03ea3cd44b94 = t808;

    // 0xb92d03ea3cd44bda: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t809;
    *(uint8_t*)0xb92d03ea3cd44b94 = t809;

    // 0xb92d03ea3cd44bdc: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t810;
    *(uint8_t*)0xb92d03ea3cd44b94 = t810;

    // 0xb92d03ea3cd44bde: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t811;
    *(uint8_t*)0xb92d03ea3cd44b94 = t811;

    // 0xb92d03ea3cd44be0: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t812;
    *(uint8_t*)0xb92d03ea3cd44b94 = t812;

    // 0xb92d03ea3cd44be2: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t813;
    *(uint8_t*)0xb92d03ea3cd44b94 = t813;

    // 0xb92d03ea3cd44be4: add byte ptr [rax], al
    *(uint8_t*)0xb92d03ea3cd44b94 = t814;
    *(uint8_t*)0xb92d03ea3cd44b94 = t814;
```
