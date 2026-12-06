# Devirtualized pseudocode — chain driver_1403c1788

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1788` |
| seed | `0x98ff75667344b4e3` |
| insns_emulated | `3417` |
| expected_insns | `977` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d47af` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 912 |
| raw mem_writes | 5987 |
| stmts after lifting | 2227 |
| constant-only writes before fold | 1219 |
| constant-only writes after fold  | 1219 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 638 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d47b1
```

## CSE common sub-expressions

```
    t1 = (v3764 ^ v3762)
    t2 = (v3766 * v3762)
    t3 = (v3777 >> 0x3c)
    t4 = (v3786 >> 0x20)
    t5 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
    t6 = (v3795 ^ v3773)
    t7 = (v3802 * v3762)
    t8 = (v3815 ^ v3813)
    t9 = (v3817 * v3813)
   t10 = (v3828 >> 0x3c)
   t11 = (v3837 >> 0x20)
   t12 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t13 = (v3846 ^ v3824)
   t14 = (v3853 * v3813)
   t15 = (v3809 ^ v3860)
   t16 = concat(extract<63:8>(v3893), ((v3908 == 1) ? 0x1 : 0x0))
   t17 = (v3925 ^ v3912)
   t18 = (v3927 * v3912)
   t19 = (v3938 >> 0x3c)
   t20 = (v3947 >> 0x20)
   t21 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t22 = (v3956 ^ v3934)
   t23 = (v3963 * v3912)
   t24 = (v3970 ^ v3860)
   t25 = concat(0xd5ad339b492299, ((v4000 == 1) ? 0x1 : 0x0))
   t26 = (v3760 ^ v4004)
   t27 = (v4006 * v4004)
   t28 = (v4017 >> 0x3c)
   t29 = (v4026 >> 0x20)
   t30 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t31 = (v4035 ^ v4013)
   t32 = (v4042 * v4004)
   t33 = (v4049 ^ v3860)
   t34 = concat(0x514c56d6c62244, ((v4068 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4072)
   t36 = concat(extract<63:8>(v4073), (((v4000 == 1) ? 0x1 : 0x0) & ((v3908 == 1) ? 0x1 : 0x0)))
   t37 = concat(extract<63:8>(v4073), ((((v4000 == 1) ? 0x1 : 0x0) & ((v3908 == 1) ? 0x1 : 0x0)) & ((v4068 == 1) ? 0x1 : 0x0)))
   t38 = concat(0x514c56d6c62244, (((v4068 == 1) ? 0x1 : 0x0) & ((v4000 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x514c56d6c62244, ((((v4068 == 1) ? 0x1 : 0x0) & ((v4000 == 1) ? 0x1 : 0x0)) & ((v3908 == 1) ? 0x1 : 0x0)))
   t40 = zext<?>(v4131)
   t41 = zext<?>(v4134)
   t42 = zext<?>(v4153)
   t43 = (v4202 * v4195)
   t44 = (v4195 * v4208)
   t45 = extract<127:64>((zext<?>(v4195) * 0x4c4286e0277b1338))
   t46 = (v4211 + v4204)
   t47 = zext<?>(v4224)
   t48 = zext<?>(v4227)
   t49 = (v4259 | v4246)
   t50 = (v4210 + v4279)
   t51 = ((v4300 + v4215) + zext<?>(v4283))
   t52 = concat(extract<63:8>(v4281), 0x2)
   t53 = concat(extract<63:8>(v4215), 0x0)
   t54 = (v4390 * v4383)
   t55 = (v4396 + v4392)
   t56 = (v4777 * v2059)
   t57 = (v5348 ^ v5346)
   t58 = (v5352 * v5346)
   t59 = (v5363 >> 0x3c)
   t60 = (v5372 >> 0x20)
   t61 = (v5374 >> (zext<64>(extract<7:0>(v5365)) & 0x3f))
   t62 = (v5381 ^ v5359)
   t63 = (v5397 ^ v5395)
   t64 = (v5399 * v5395)
   t65 = (v5410 >> 0x3c)
   t66 = (v5419 >> 0x20)
   t67 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t68 = (v5388 * v5346)
   t69 = (v5428 ^ v5406)
   t70 = (v5439 * v5395)
   t71 = (v5454 ^ v5452)
   t72 = (v5456 * v5452)
   t73 = (v5467 >> 0x3c)
   t74 = (v5476 >> 0x20)
   t75 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
   t76 = (v5485 ^ v5463)
   t77 = (v5492 * v5452)
   t78 = (v5499 ^ v5435)
   t79 = (v5510 ^ v5503)
   t80 = (v5521 ^ v5519)
   t81 = (v5534 * v5519)
   t82 = (v5545 >> 0x3c)
   t83 = (v5554 >> 0x20)
   t84 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
   t85 = (v5563 ^ v5541)
   t86 = (v5570 * v5519)
   t87 = (v5577 ^ v5435)
   t88 = (v5588 ^ v5581)
   t89 = (v5450 ^ v5435)
   t90 = (v5615 + v5597)
   t91 = (v5590 | v5512)
   t92 = concat(0x0, ((v5637 == 1) ? 0x1 : 0x0))
   t93 = (v5742 ^ v5740)
   t94 = (v5744 * v5740)
   t95 = (v5755 >> 0x3c)
   t96 = (v5764 >> 0x20)
   t97 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
   t98 = (v5773 ^ v5751)
   t99 = (v5795 * v5740)
  t100 = (v5802 ^ v5435)
  t101 = concat(0x0, ((v5821 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5827)
  t103 = (v5617 * v5828)
  t104 = (v5948 - v5935)
  t105 = (v5960 + v5935)
  t106 = (v5926 - v5975)
  t107 = (v5991 + v5983)
  t108 = (v6104 - v6056)
  t109 = (v6118 - v6056)
  t110 = (v6120 - v6114)
  t111 = (v6138 ^ v6136)
  t112 = (v6140 * v6136)
  t113 = (v6151 >> 0x3c)
  t114 = (v6160 >> 0x20)
  t115 = (v6162 >> (zext<64>(extract<7:0>(v6153)) & 0x3f))
  t116 = (v6176 + v6128)
  t117 = (v6169 ^ v6147)
  t118 = (v6186 * v6136)
  t119 = (v6193 ^ v3860)
  t120 = (v6221 + v6056)
  t121 = (v6231 - v6056)
  t122 = (v6233 - v6114)
  t123 = (v6257 - v6223)
  t124 = (v6249 - v6269)
  t125 = (v6281 + v6273)
  t126 = (v6223 + v5639)
  t127 = (v6291 + v6269)
  t128 = (v6307 + v6299)
  t129 = (v6283 * v6317)
  t130 = (v6309 + v6319)
  t131 = (v6346 - v5652)
  t132 = -(v5652)
  t133 = (v6391 - v6376)
  t134 = (v6407 + v6376)
  t135 = (v5652 + v6411)
  t136 = (v6348 - v6411)
  t137 = (v6419 + v6435)
  t138 = (v6435 + v6411)
  t139 = -(v6447)
  t140 = (v6455 * v6317)
  t141 = (v6463 + v6439)
  t142 = concat(extract<63:8>(v6376), 0x2)
  t143 = (v6554 | v6380)
  t144 = (v6484 * v6565)
  t145 = (v6599 ^ v6595)
  t146 = (v6601 * v6595)
  t147 = (v6612 >> 0x3c)
  t148 = (v6621 >> 0x20)
  t149 = (v6623 >> (zext<64>(extract<7:0>(v6614)) & 0x3f))
  t150 = (v6597 ^ v6637)
  t151 = (v6639 * v6637)
  t152 = (v6650 >> 0x3c)
  t153 = (v6659 >> 0x20)
  t154 = (v6661 >> (zext<64>(extract<7:0>(v6652)) & 0x3f))
  t155 = (v6630 ^ v6608)
  t156 = (v6675 * v6595)
  t157 = (v6668 ^ v6646)
  t158 = (v6686 * v6637)
  t159 = (v6693 ^ v6682)
  t160 = (v6715 ^ v6697)
  t161 = (v6724 * v6717)
  t162 = (v6730 * v6344)
  t163 = (v6738 + v6732)
  t164 = (v6740 + v6726)
  t165 = (v6756 * v6758)
  t166 = (v6764 + v6760)
  t167 = (v6760 - v6776)
  t168 = (v6799 + v6791)
  t169 = (v6834 + v6826)
  t170 = (v6857 * v6736)
  t171 = (v6863 * v6736)
  t172 = (v6748 * v6758)
  t173 = (v6865 - v6869)
  t174 = (v6883 + v6875)
  t175 = (v6869 + v6859)
  t176 = (v6901 + v6893)
  t177 = (v6920 - v6922)
  t178 = (v6924 + v6913)
  t179 = (v6940 + v6932)
  t180 = (v6954 - v6922)
  t181 = (v6956 - v6950)
  t182 = (v6972 + v6950)
  t183 = (v6922 + v6976)
  t184 = -(v6976)
  t185 = (v7003 * v7011)
  t186 = (v7011 | v7017)
  t187 = (v6885 * v7031)
  t188 = (v6903 + v7038)
  t189 = (v7118 - v7120)
  t190 = (v7122 * v6565)
  t191 = (v7130 + v7120)
  t192 = (v7270 * v7278)
  t193 = (v7280 + v7262)
  t194 = (v7303 ^ v6697)
  t195 = (v7312 * v7305)
  t196 = (v7318 * v7320)
  t197 = (v7326 + v7322)
  t198 = (v7328 + v7314)
  t199 = (v7336 * v6873)
  t200 = (v7350 * v7320)
  t201 = (v7352 - v7344)
  t202 = (v7356 + v7348)
  t203 = (v7364 * v7031)
  t204 = (v7376 * v7378)
  t205 = (v7344 + v7380)
  t206 = (v7384 + v7378)
  t207 = (v7392 + v7372)
  t208 = (v7013 + v6984)
  t209 = (v7457 + v5597)
  t210 = (v7465 * v6873)
  t211 = (v7455 - v7483)
  t212 = (v7475 + v7497)
  t213 = (v7497 + v6197)
  t214 = (v7535 + v7527)
  t215 = (v7553 + v7545)
  t216 = (v7537 * v7278)
  t217 = (v7555 + v7563)
  t218 = (v6826 - v6844)
  t219 = (v7605 + v7597)
  t220 = (v7627 + v7619)
  t221 = (v6873 * v7641)
  t222 = (v7619 - v7637)
  t223 = (v7647 + v7641)
  t224 = (v7655 * v7278)
  t225 = (v7643 + v5273)
  t226 = (v7667 + v6776)
  t227 = (v7683 + v6844)
  t228 = (v7699 + v7637)
  t229 = (v7707 + v7663)
  t230 = (v7723 + v7715)
  t231 = (v7725 + v6323)
  t232 = extract<63:56>(v2048)
  t233 = extract<55:48>(v2048)
  t234 = extract<47:40>(v2048)
  t235 = extract<39:32>(v2048)
  t236 = extract<31:24>(v2048)
  t237 = extract<23:16>(v2048)
  t238 = extract<15:8>(v2048)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2054)
  t247 = extract<55:48>(v2054)
  t248 = extract<47:40>(v2054)
  t249 = extract<39:32>(v2054)
  t250 = extract<31:24>(v2054)
  t251 = extract<23:16>(v2054)
  t252 = extract<15:8>(v2054)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2053)
  t275 = extract<55:48>(v2053)
  t276 = extract<47:40>(v2053)
  t277 = extract<39:32>(v2053)
  t278 = extract<31:24>(v2053)
  t279 = extract<23:16>(v2053)
  t280 = extract<15:8>(v2053)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2057)
  t289 = extract<55:48>(v2057)
  t290 = extract<47:40>(v2057)
  t291 = extract<39:32>(v2057)
  t292 = extract<31:24>(v2057)
  t293 = extract<23:16>(v2057)
  t294 = extract<15:8>(v2057)
  t295 = extract<63:56>(v2403)
  t296 = extract<55:48>(v2403)
  t297 = extract<47:40>(v2403)
  t298 = extract<39:32>(v2403)
  t299 = extract<31:24>(v2403)
  t300 = extract<23:16>(v2403)
  t301 = extract<15:8>(v2403)
  t302 = extract<63:56>(v2059)
  t303 = extract<55:48>(v2059)
  t304 = extract<47:40>(v2059)
  t305 = extract<39:32>(v2059)
  t306 = extract<31:24>(v2059)
  t307 = extract<23:16>(v2059)
  t308 = extract<15:8>(v2059)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = (v3893 - v3900)
  t317 = extract<63:56>(v3760)
  t318 = extract<55:48>(v3760)
  t319 = extract<47:40>(v3760)
  t320 = extract<39:32>(v3760)
  t321 = extract<31:24>(v3760)
  t322 = extract<23:16>(v3760)
  t323 = extract<15:8>(v3760)
  t324 = extract<63:56>(v3860)
  t325 = extract<55:48>(v3860)
  t326 = extract<47:40>(v3860)
  t327 = extract<39:32>(v3860)
  t328 = extract<31:24>(v3860)
  t329 = extract<23:16>(v3860)
  t330 = extract<15:8>(v3860)
  t331 = (v3985 - v3992)
  t332 = (v4053 - v4060)
  t333 = extract<31:0>(v4002)
  t334 = ((((v4068 == 1) ? 0x1 : 0x0) & ((v4000 == 1) ? 0x1 : 0x0)) & ((v3908 == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v4130)
  t336 = (v4131 & 0x1)
  t337 = (v4134 | 0x1)
  t338 = ((((v4000 == 1) ? 0x1 : 0x0) & ((v3908 == 1) ? 0x1 : 0x0)) & ((v4068 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v4223)
  t340 = (v4224 & 0x1)
  t341 = extract<63:56>(v4228)
  t342 = extract<55:48>(v4228)
  t343 = extract<47:40>(v4228)
  t344 = extract<39:32>(v4228)
  t345 = extract<31:24>(v4227)
  t346 = extract<23:16>(v4227)
  t347 = extract<15:8>(v4227)
  t348 = extract<63:56>(v4261)
  t349 = extract<55:48>(v4261)
  t350 = extract<47:40>(v4261)
  t351 = extract<39:32>(v4261)
  t352 = extract<31:24>(v4261)
  t353 = extract<23:16>(v4261)
  t354 = extract<15:8>(v4261)
  t355 = extract<63:56>(v4281)
  t356 = extract<55:48>(v4281)
  t357 = extract<47:40>(v4281)
  t358 = extract<39:32>(v4281)
  t359 = extract<31:24>(v4281)
  t360 = extract<23:16>(v4281)
  t361 = extract<15:8>(v4281)
  t362 = extract<63:56>(v4302)
  t363 = extract<55:48>(v4302)
  t364 = extract<47:40>(v4302)
  t365 = extract<39:32>(v4302)
  t366 = extract<31:24>(v4302)
  t367 = extract<23:16>(v4302)
  t368 = extract<15:8>(v4302)
  t369 = extract<63:56>(v4398)
  t370 = extract<55:48>(v4398)
  t371 = extract<47:40>(v4398)
  t372 = extract<39:32>(v4398)
  t373 = extract<31:24>(v4398)
  t374 = extract<23:16>(v4398)
  t375 = extract<15:8>(v4398)
  t376 = extract<63:56>(v4781)
  t377 = extract<55:48>(v4781)
  t378 = extract<47:40>(v4781)
  t379 = extract<39:32>(v4781)
  t380 = extract<31:24>(v4781)
  t381 = extract<23:16>(v4781)
  t382 = extract<15:8>(v4781)
  t383 = extract<63:56>(v5350)
  t384 = extract<55:48>(v5350)
  t385 = extract<47:40>(v5350)
  t386 = extract<39:32>(v5350)
  t387 = extract<31:24>(v5350)
  t388 = extract<23:16>(v5350)
  t389 = extract<15:8>(v5350)
  t390 = extract<63:56>(v5597)
  t391 = extract<55:48>(v5597)
  t392 = extract<47:40>(v5597)
  t393 = extract<39:32>(v5597)
  t394 = extract<31:24>(v5597)
  t395 = extract<23:16>(v5597)
  t396 = extract<15:8>(v5597)
  t397 = extract<63:56>(v5656)
  t398 = extract<55:48>(v5656)
  t399 = extract<47:40>(v5656)
  t400 = extract<39:32>(v5656)
  t401 = extract<31:24>(v5656)
  t402 = extract<23:16>(v5656)
  t403 = extract<15:8>(v5656)
  t404 = extract<63:56>(v5682)
  t405 = extract<55:48>(v5682)
  t406 = extract<47:40>(v5682)
  t407 = extract<39:32>(v5682)
  t408 = extract<31:24>(v5682)
  t409 = extract<23:16>(v5682)
  t410 = extract<15:8>(v5682)
  t411 = extract<63:56>(v5695)
  t412 = extract<55:48>(v5695)
  t413 = extract<47:40>(v5695)
  t414 = extract<39:32>(v5695)
  t415 = extract<31:24>(v5695)
  t416 = extract<23:16>(v5695)
  t417 = extract<15:8>(v5695)
  t418 = extract<63:56>(v5708)
  t419 = extract<55:48>(v5708)
  t420 = extract<47:40>(v5708)
  t421 = extract<39:32>(v5708)
  t422 = extract<31:24>(v5708)
  t423 = extract<23:16>(v5708)
  t424 = extract<15:8>(v5708)
  t425 = (v5806 - v5813)
  t426 = (extract<31:0>(v5825) & extract<31:0>(v5738))
  t427 = extract<63:56>(v5828)
  t428 = extract<55:48>(v5828)
  t429 = extract<47:40>(v5828)
  t430 = extract<39:32>(v5828)
  t431 = extract<31:24>(v5827)
  t432 = extract<23:16>(v5827)
  t433 = extract<15:8>(v5827)
  t434 = extract<63:56>(v6197)
  t435 = extract<55:48>(v6197)
  t436 = extract<47:40>(v6197)
  t437 = extract<39:32>(v6197)
  t438 = extract<31:24>(v6197)
  t439 = extract<23:16>(v6197)
  t440 = extract<15:8>(v6197)
  t441 = extract<63:56>(v6323)
  t442 = extract<55:48>(v6323)
  t443 = extract<47:40>(v6323)
  t444 = extract<39:32>(v6323)
  t445 = extract<31:24>(v6323)
  t446 = extract<23:16>(v6323)
  t447 = extract<15:8>(v6323)
  t448 = extract<63:56>(v6331)
  t449 = extract<55:48>(v6331)
  t450 = extract<47:40>(v6331)
  t451 = extract<39:32>(v6331)
  t452 = extract<31:24>(v6331)
  t453 = extract<23:16>(v6331)
  t454 = extract<15:8>(v6331)
  t455 = extract<63:56>(v6467)
  t456 = extract<55:48>(v6467)
  t457 = extract<47:40>(v6467)
  t458 = extract<39:32>(v6467)
  t459 = extract<31:24>(v6467)
  t460 = extract<23:16>(v6467)
  t461 = extract<15:8>(v6467)
  t462 = extract<63:56>(v6576)
  t463 = extract<55:48>(v6576)
  t464 = extract<47:40>(v6576)
  t465 = extract<39:32>(v6576)
  t466 = extract<31:24>(v6576)
  t467 = extract<23:16>(v6576)
  t468 = extract<15:8>(v6576)
  t469 = extract<63:56>(v6697)
  t470 = extract<55:48>(v6697)
  t471 = extract<47:40>(v6697)
  t472 = extract<39:32>(v6697)
  t473 = extract<31:24>(v6697)
  t474 = extract<23:16>(v6697)
  t475 = extract<15:8>(v6697)
  t476 = extract<63:56>(v6776)
  t477 = extract<55:48>(v6776)
  t478 = extract<47:40>(v6776)
  t479 = extract<39:32>(v6776)
  t480 = extract<31:24>(v6776)
  t481 = extract<23:16>(v6776)
  t482 = extract<15:8>(v6776)
  t483 = extract<63:56>(v6984)
  t484 = extract<55:48>(v6984)
  t485 = extract<47:40>(v6984)
  t486 = extract<39:32>(v6984)
  t487 = extract<31:24>(v6984)
  t488 = extract<23:16>(v6984)
  t489 = extract<15:8>(v6984)
  t490 = extract<63:56>(v7042)
  t491 = extract<55:48>(v7042)
  t492 = extract<47:40>(v7042)
  t493 = extract<39:32>(v7042)
  t494 = extract<31:24>(v7042)
  t495 = extract<23:16>(v7042)
  t496 = extract<15:8>(v7042)
  t497 = extract<63:56>(v7134)
  t498 = extract<55:48>(v7134)
  t499 = extract<47:40>(v7134)
  t500 = extract<39:32>(v7134)
  t501 = extract<31:24>(v7134)
  t502 = extract<23:16>(v7134)
  t503 = extract<15:8>(v7134)
  t504 = extract<63:56>(v7284)
  t505 = extract<55:48>(v7284)
  t506 = extract<47:40>(v7284)
  t507 = extract<39:32>(v7284)
  t508 = extract<31:24>(v7284)
  t509 = extract<23:16>(v7284)
  t510 = extract<15:8>(v7284)
  t511 = extract<63:56>(v7400)
  t512 = extract<55:48>(v7400)
  t513 = extract<47:40>(v7400)
  t514 = extract<39:32>(v7400)
  t515 = extract<31:24>(v7400)
  t516 = extract<23:16>(v7400)
  t517 = extract<15:8>(v7400)
  t518 = extract<63:56>(v7419)
  t519 = extract<55:48>(v7419)
  t520 = extract<47:40>(v7419)
  t521 = extract<39:32>(v7419)
  t522 = extract<31:24>(v7419)
  t523 = extract<23:16>(v7419)
  t524 = extract<15:8>(v7419)
  t525 = extract<63:56>(v7432)
  t526 = extract<55:48>(v7432)
  t527 = extract<47:40>(v7432)
  t528 = extract<39:32>(v7432)
  t529 = extract<31:24>(v7432)
  t530 = extract<23:16>(v7432)
  t531 = extract<15:8>(v7432)
  t532 = extract<63:56>(v7567)
  t533 = extract<55:48>(v7567)
  t534 = extract<47:40>(v7567)
  t535 = extract<39:32>(v7567)
  t536 = extract<31:24>(v7567)
  t537 = extract<23:16>(v7567)
  t538 = extract<15:8>(v7567)
  t539 = extract<7:0>(v7799)
  t540 = (0x2 * extract<7:0>(v7799))
  t541 = (0x3 * extract<7:0>(v7799))
  t542 = (0x4 * extract<7:0>(v7799))
  t543 = (0x5 * extract<7:0>(v7799))
  t544 = (0x6 * extract<7:0>(v7799))
  t545 = (0x7 * extract<7:0>(v7799))
  t546 = (0x8 * extract<7:0>(v7799))
  t547 = (0x9 * extract<7:0>(v7799))
  t548 = (0xa * extract<7:0>(v7799))
  t549 = (0xb * extract<7:0>(v7799))
  t550 = (0xc * extract<7:0>(v7799))
  t551 = (0xd * extract<7:0>(v7799))
  t552 = (0xe * extract<7:0>(v7799))
  t553 = (0xf * extract<7:0>(v7799))
  t554 = (0x10 * extract<7:0>(v7799))
  t555 = (0x11 * extract<7:0>(v7799))
  t556 = (0x12 * extract<7:0>(v7799))
  t557 = (0x13 * extract<7:0>(v7799))
  t558 = (0x14 * extract<7:0>(v7799))
  t559 = (0x15 * extract<7:0>(v7799))
  t560 = (0x16 * extract<7:0>(v7799))
  t561 = (0x17 * extract<7:0>(v7799))
  t562 = (0x18 * extract<7:0>(v7799))
  t563 = (0x19 * extract<7:0>(v7799))
  t564 = (0x1a * extract<7:0>(v7799))
  t565 = (0x1b * extract<7:0>(v7799))
  t566 = (0x1c * extract<7:0>(v7799))
  t567 = (0x1d * extract<7:0>(v7799))
  t568 = (0x1e * extract<7:0>(v7799))
  t569 = (0x1f * extract<7:0>(v7799))
  t570 = (0x20 * extract<7:0>(v7799))
  t571 = (0x21 * extract<7:0>(v7799))
  t572 = (0x22 * extract<7:0>(v7799))
  t573 = (0x23 * extract<7:0>(v7799))
  t574 = (0x24 * extract<7:0>(v7799))
  t575 = (0x25 * extract<7:0>(v7799))
  t576 = (0x26 * extract<7:0>(v7799))
  t577 = (0x27 * extract<7:0>(v7799))
  t578 = (0x28 * extract<7:0>(v7799))
  t579 = (0x29 * extract<7:0>(v7799))
  t580 = (0x2a * extract<7:0>(v7799))
  t581 = (0x2b * extract<7:0>(v7799))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fef379: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d01ea: mov rbp, rsp
    rbp = v2770;

    // 0x1428d01f4: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1428d0203: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1428d020b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1428d0239: mov rdx, rcx
    rdx = v2840;

    // 0x1428d026b: imul rcx, rdx
    rcx = v2895;

    // 0x1428d02b2: imul r8, rbx
    r8 = v2967;

    // 0x1428d02d7: mov rsi, rdi
    rsi = v2805;

    // 0x1428d02da: xor rsi, rdx
    rsi = v3006;

    // 0x1428d02e1: mov rcx, rsi
    rcx = v3017;

    // 0x1428d02e8: mov rax, rsi
    rax = v3017;

    // 0x1428d02ef: shr rax, cl
    rax = v3032;

    // 0x1428d0303: mov rsi, rdi
    rsi = v2805;

    // 0x1428d0306: mov r9, rdi
    r9 = v2805;

    // 0x1428d0309: xor rsi, rdx
    rsi = v3057;

    // 0x1428d0310: mov rcx, rsi
    rcx = v3070;

    // 0x1428d0317: mov rdi, rsi
    rdi = v3070;

    // 0x1428d033a: imul r8, r14
    r8 = v3131;

    // 0x1428d0368: mov rdx, r9
    rdx = v3061;

    // 0x1428d036b: xor rdx, rax
    rdx = v3185;

    // 0x1428d0372: mov rcx, rdx
    rcx = v3207;

    // 0x1428d0379: mov rsi, rdx
    rsi = v3207;

    // 0x1428d03b7: mov rdx, r9
    rdx = v3061;

    // 0x1428d03ba: xor rdx, rax
    rdx = v3301;

    // 0x1428d03c1: mov rcx, rdx
    rcx = v3312;

    // 0x1428d03c8: mov rsi, rdx
    rsi = v3312;

    // 0x1428d040c: mov rsi, rax
    rsi = v3410;

    // 0x1428d040f: mov r8, rax
    r8 = v3410;

    // 0x1428d0419: mov rcx, rsi
    rcx = v3425;

    // 0x1428d0420: mov rax, rsi
    rax = v3425;

    // 0x1428d0437: mov rdi, r8
    rdi = v3416;

    // 0x1428d0441: mov rcx, rdi
    rcx = v3472;

    // 0x1428d0448: mov r9, rdi
    r9 = v3472;

    // 0x1428d0460: mov rdi, r9
    rdi = v3512;

    // 0x1428d046d: mov rsi, r8
    rsi = v3416;

    // 0x1428d0470: mov r9, r8
    r9 = v3416;

    // 0x1428d0481: mov rcx, rsi
    rcx = v3549;

    // 0x1428d0488: mov r8, rsi
    r8 = v3549;

    // 0x1428d049f: mov r10, rcx
    r10 = v3580;

    // 0x1428d04ad: mov rsi, rdi
    rsi = v3523;

    // 0x1428d04c7: mov rdi, rax
    rdi = v3633;

    // 0x1428d04d8: mov rdx, r9
    rdx = v3529;

    // 0x1428d04e2: mov rcx, rdx
    rcx = v3664;

    // 0x1428d04e9: mov r8, rdx
    r8 = v3664;

    // 0x1428d0512: mov rax, rdi
    rax = v3640;

    // 0x1428d0520: mov r9, rcx
    r9 = v3756;

    // 0x1428d0523: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1428d0532: mov r8, rdi
    r8 = v3760;

    // 0x1428d0535: xor r8, rdx
    r8 = t1;

    // 0x1428d0538: imul r8, rdx
    r8 = t2;

    // 0x1428d053c: mov rcx, r8
    rcx = v3773;

    // 0x1428d053f: shr rcx, 0x3c
    rcx = t3;

    // 0x1428d0543: mov rax, r8
    rax = v3773;

    // 0x1428d0546: shr rax, 0x20
    rax = t4;

    // 0x1428d054a: shr rax, cl
    rax = t5;

    // 0x1428d054d: xor rax, r8
    rax = t6;

    // 0x1428d0550: imul rax, rdx
    rax = t7;

    // 0x1428d055e: mov r8, rdi
    r8 = v3760;

    // 0x1428d0561: xor r8, rdx
    r8 = t8;

    // 0x1428d0564: imul r8, rdx
    r8 = t9;

    // 0x1428d0568: mov rcx, r8
    rcx = v3824;

    // 0x1428d056b: shr rcx, 0x3c
    rcx = t10;

    // 0x1428d056f: mov rsi, r8
    rsi = v3824;

    // 0x1428d0572: shr rsi, 0x20
    rsi = t11;

    // 0x1428d0576: shr rsi, cl
    rsi = t12;

    // 0x1428d0579: xor rsi, r8
    rsi = t13;

    // 0x1428d057c: imul rsi, rdx
    rsi = t14;

    // 0x1428d0583: mov r12, r9
    r12 = v3864;

    // 0x1428d0593: xor rax, rsi
    rax = t15;

    // 0x1428d05a3: sete al
    rax = t16;

    // 0x1428d05b7: mov r8, rdi
    r8 = v3760;

    // 0x1428d05ba: xor r8, rdx
    r8 = t17;

    // 0x1428d05bd: imul r8, rdx
    r8 = t18;

    // 0x1428d05c1: mov rcx, r8
    rcx = v3934;

    // 0x1428d05c4: shr rcx, 0x3c
    rcx = t19;

    // 0x1428d05c8: mov r9, r8
    r9 = v3934;

    // 0x1428d05cb: shr r9, 0x20
    r9 = t20;

    // 0x1428d05cf: shr r9, cl
    r9 = t21;

    // 0x1428d05d2: xor r9, r8
    r9 = t22;

    // 0x1428d05d5: imul r9, rdx
    r9 = t23;

    // 0x1428d05e0: xor r9, rsi
    r9 = t24;

    // 0x1428d05f0: sete dl
    rdx = t25;

    // 0x1428d05fd: xor rdi, r8
    rdi = t26;

    // 0x1428d0600: imul rdi, r8
    rdi = t27;

    // 0x1428d0604: mov rcx, rdi
    rcx = v4013;

    // 0x1428d0607: shr rcx, 0x3c
    rcx = t28;

    // 0x1428d060b: mov r10, rdi
    r10 = v4013;

    // 0x1428d060e: shr r10, 0x20
    r10 = t29;

    // 0x1428d0612: shr r10, cl
    r10 = t30;

    // 0x1428d0615: xor r10, rdi
    r10 = t31;

    // 0x1428d0618: imul r10, r8
    r10 = t32;

    // 0x1428d061c: xor r10, rsi
    r10 = t33;

    // 0x1428d062c: sete r8b
    r8 = t34;

    // 0x1428d0630: mov ecx, edx
    rcx = t35;

    // 0x1428d0632: and cl, al
    rcx = t36;

    // 0x1428d0634: and cl, r8b
    rcx = t37;

    // 0x1428d0637: and r8b, dl
    r8 = t38;

    // 0x1428d063a: and r8b, al
    r8 = t39;

    // 0x1428d063f: mov r9, qword ptr [rbp - 0x30]
    r9 = v2840;

    // 0x1428d064f: movzx edx, r8b
    rdx = t40;

    // 0x1428d0653: and edx, r14d
    rdx = t41;

    // 0x1428d065a: or edx, eax
    rdx = t42;

    // 0x1428d065c: mov rax, qword ptr [rbp - 0x50]
    rax = v3386;

    // 0x1428d0666: mov r10, r9
    r10 = v4105;

    // 0x1428d0672: or eax, edx
    rax = t42;

    // 0x1428d067e: imul r8, rax
    r8 = t43;

    // 0x1428d068c: mul rdx
    rax = t44;
    rdx = t45;

    // 0x1428d068f: add rdx, r8
    rdx = t46;

    // 0x1428d0692: movzx esi, cl
    rsi = t47;

    // 0x1428d0695: and esi, r14d
    rsi = t48;

    // 0x1428d06aa: mov r9, rsi
    r9 = v4228;

    // 0x1428d06ad: or r9, rcx
    r9 = t49;

    // 0x1428d06c1: add rax, rcx
    rax = t50;

    // 0x1428d06d5: adc rcx, rdx
    rcx = t51;

    // 0x1428d06e3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x1428d06f6: mov al, byte ptr [rbp - 0x38]
    rax = t52;

    // 0x1428d06f9: mov dl, byte ptr [rbp - 0x20]
    rdx = t53;

    // 0x1428d06fc: or al, dl
    rax = t52;

    // 0x1428d070c: or rax, r9
    rax = v4261;

    // 0x1428d0719: imul rcx, rax
    rcx = t54;

    // 0x1428d0727: add rax, rcx
    rax = t55;

    // 0x1428d073b: mov rsi, qword ptr [rbp - 8]
    rsi = v2857;

    // 0x1428d074f: imul rcx, r10
    rcx = v4438;

    // 0x1428d0797: imul rdx, rbx
    rdx = v4477;

    // 0x1428d07ef: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3061;

    // 0x1428d07f3: mov r15, rdi
    r15 = v4632;

    // 0x1428d0807: mov r8, r10
    r8 = v4657;

    // 0x1428d0819: add r8, rax
    r8 = v4670;

    // 0x1428d0823: mov rcx, rax
    rcx = v4693;

    // 0x1428d082a: add rcx, r8
    rcx = v4685;

    // 0x1428d083a: mov r13, rcx
    r13 = v4706;

    // 0x1428d085d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4398;

    // 0x1428d0861: mov r11, qword ptr [rbp - 0x28]
    r11 = v2673;

    // 0x1428d0865: imul rdx, qword ptr [r11 + 0x158]
    rdx = t56;

    // 0x1428d0871: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4564;

    // 0x1428d087d: mov rdx, qword ptr [rbp - 8]
    rdx = v4611;

    // 0x1428d0881: imul rdx, rbx
    rdx = v4811;

    // 0x1428d08a3: mov r9, r13
    r9 = v4725;

    // 0x1428d08aa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3061;

    // 0x1428d098c: or rsi, rax
    rsi = v5229;

    // 0x1428d0996: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2673;

    // 0x1428d099a: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x1428d09ac: mov rax, rsi
    rax = v5253;

    // 0x1428d09bf: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5314;

    // 0x1428d09d4: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x1428d09e5: mov rdx, rcx
    rdx = v5344;

    // 0x1428d09e8: mov r11, rcx
    r11 = v5344;

    // 0x1428d09eb: xor rdx, rax
    rdx = t57;

    // 0x1428d09ee: imul rdx, rax
    rdx = t58;

    // 0x1428d09f2: mov rcx, rdx
    rcx = v5359;

    // 0x1428d09f5: shr rcx, 0x3c
    rcx = t59;

    // 0x1428d09f9: mov r10, rdx
    r10 = v5359;

    // 0x1428d09fc: shr r10, 0x20
    r10 = t60;

    // 0x1428d0a00: shr r10, cl
    r10 = t61;

    // 0x1428d0a03: xor r10, rdx
    r10 = t62;

    // 0x1428d0a10: mov rsi, r11
    rsi = v5350;

    // 0x1428d0a13: xor rsi, rdx
    rsi = t63;

    // 0x1428d0a16: imul rsi, rdx
    rsi = t64;

    // 0x1428d0a1a: mov rcx, rsi
    rcx = v5406;

    // 0x1428d0a1d: shr rcx, 0x3c
    rcx = t65;

    // 0x1428d0a21: mov r8, rsi
    r8 = v5406;

    // 0x1428d0a24: shr r8, 0x20
    r8 = t66;

    // 0x1428d0a28: shr r8, cl
    r8 = t67;

    // 0x1428d0a2b: imul r10, rax
    r10 = t68;

    // 0x1428d0a2f: xor r8, rsi
    r8 = t69;

    // 0x1428d0a32: imul r8, rdx
    r8 = t70;

    // 0x1428d0a36: mov r9, r8
    r9 = v5446;

    // 0x1428d0a43: mov rdx, r11
    rdx = v5350;

    // 0x1428d0a46: xor rdx, rax
    rdx = t71;

    // 0x1428d0a49: imul rdx, rax
    rdx = t72;

    // 0x1428d0a4d: mov rcx, rdx
    rcx = v5463;

    // 0x1428d0a50: shr rcx, 0x3c
    rcx = t73;

    // 0x1428d0a54: mov rsi, rdx
    rsi = v5463;

    // 0x1428d0a57: shr rsi, 0x20
    rsi = t74;

    // 0x1428d0a5b: shr rsi, cl
    rsi = t75;

    // 0x1428d0a5e: xor rsi, rdx
    rsi = t76;

    // 0x1428d0a61: imul rsi, rax
    rsi = t77;

    // 0x1428d0a65: xor rsi, r10
    rsi = t78;

    // 0x1428d0a72: xor rax, rsi
    rax = t79;

    // 0x1428d0a7f: mov rsi, r11
    rsi = v5350;

    // 0x1428d0a86: xor rsi, rdx
    rsi = t80;

    // 0x1428d0a89: imul rsi, rdx
    rsi = t81;

    // 0x1428d0a8d: mov rcx, rsi
    rcx = v5541;

    // 0x1428d0a90: shr rcx, 0x3c
    rcx = t82;

    // 0x1428d0a94: mov r8, rsi
    r8 = v5541;

    // 0x1428d0a97: shr r8, 0x20
    r8 = t83;

    // 0x1428d0a9b: shr r8, cl
    r8 = t84;

    // 0x1428d0a9e: xor r8, rsi
    r8 = t85;

    // 0x1428d0aa1: imul r8, rdx
    r8 = t86;

    // 0x1428d0aa5: xor r8, r10
    r8 = t87;

    // 0x1428d0ab2: xor rcx, r8
    rcx = t88;

    // 0x1428d0ab5: xor r9, r10
    r9 = t89;

    // 0x1428d0ac9: add r13, r9
    r13 = t90;

    // 0x1428d0ace: or rcx, rax
    rcx = t91;

    // 0x1428d0ad1: mov r14, qword ptr [rbx]
    r14 = v2710;

    // 0x1428d0adb: mov rdx, qword ptr [rbx + 8]
    rdx = v2048;

    // 0x1428d0adf: mov r12, qword ptr [rbx + 0x30]
    r12 = v2050;

    // 0x1428d0ae3: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x1428d0aff: mov r8, qword ptr [rbx + 0xe8]
    r8 = v2051;

    // 0x1428d0b0d: mov r8, qword ptr [rbx + 0x100]
    r8 = v2055;

    // 0x1428d0b1b: mov r8, qword ptr [rbx + 0x170]
    r8 = v2049;

    // 0x1428d0b26: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3112;

    // 0x1428d0b2a: mov r8, qword ptr [rbp - 0x60]
    r8 = v3139;

    // 0x1428d0b39: sete sil
    rsi = t92;

    // 0x1428d0b47: mov r9, r11
    r9 = v5350;

    // 0x1428d0b4a: xor r9, r8
    r9 = t93;

    // 0x1428d0b4d: imul r9, r8
    r9 = t94;

    // 0x1428d0b51: mov rcx, r9
    rcx = v5751;

    // 0x1428d0b54: shr rcx, 0x3c
    rcx = t95;

    // 0x1428d0b58: mov r11, r9
    r11 = v5751;

    // 0x1428d0b5b: shr r11, 0x20
    r11 = t96;

    // 0x1428d0b5f: shr r11, cl
    r11 = t97;

    // 0x1428d0b62: mov rax, qword ptr [rbp - 0xe0]
    rax = v4535;

    // 0x1428d0b69: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4796;

    // 0x1428d0b74: xor r11, r9
    r11 = t98;

    // 0x1428d0b77: imul r11, r8
    r11 = t99;

    // 0x1428d0b7b: xor r11, r10
    r11 = t100;

    // 0x1428d0b90: sete al
    rax = t101;

    // 0x1428d0b93: and eax, esi
    rax = t102;

    // 0x1428d0b9f: mov r11, qword ptr [rbp - 0x30]
    r11 = v2840;

    // 0x1428d0bb3: mov r8, qword ptr [rbp - 0x58]
    r8 = v3061;

    // 0x1428d0bb7: xor r8, rdi
    r8 = v5866;

    // 0x1428d0bbe: mov rcx, r8
    rcx = v5877;

    // 0x1428d0bc5: mov r9, r8
    r9 = v5877;

    // 0x1428d0bcf: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3386;

    // 0x1428d0be3: imul r13, rax
    r13 = t103;

    // 0x1428d0be7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2807;

    // 0x1428d0bfb: sub rdi, r13
    rdi = t104;

    // 0x1428d0c02: imul rdi, r15
    rdi = v5950;

    // 0x1428d0c0a: add rdi, r13
    rdi = t105;

    // 0x1428d0c0d: sub r9, rdi
    r9 = t106;

    // 0x1428d0c1a: add rsi, r9
    rsi = t107;

    // 0x1428d0c2f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3416;

    // 0x1428d0c3d: mov rcx, r9
    rcx = v6027;

    // 0x1428d0c44: mov r10, r9
    r10 = v6027;

    // 0x1428d0c4e: add rsi, rdi
    rsi = v5975;

    // 0x1428d0c63: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2938;

    // 0x1428d0c7b: sub rdi, rsi
    rdi = t108;

    // 0x1428d0c7e: imul rdi, r11
    rdi = v6106;

    // 0x1428d0c82: mov r8, r10
    r8 = v6075;

    // 0x1428d0c85: sub r8, rsi
    r8 = t109;

    // 0x1428d0c88: sub r8, rdi
    r8 = t110;

    // 0x1428d0c95: mov r10, qword ptr [rbp - 0x110]
    r10 = v3760;

    // 0x1428d0c9c: xor r10, r9
    r10 = t111;

    // 0x1428d0c9f: imul r10, r9
    r10 = t112;

    // 0x1428d0ca3: mov rcx, r10
    rcx = v6147;

    // 0x1428d0ca6: shr rcx, 0x3c
    rcx = t113;

    // 0x1428d0caa: mov rax, r10
    rax = v6147;

    // 0x1428d0cad: shr rax, 0x20
    rax = t114;

    // 0x1428d0cb1: shr rax, cl
    rax = t115;

    // 0x1428d0cbe: add rcx, r8
    rcx = t116;

    // 0x1428d0cc1: xor rax, r10
    rax = t117;

    // 0x1428d0cc4: imul rax, r9
    rax = t118;

    // 0x1428d0cc8: xor rax, qword ptr [rbp - 0x118]
    rax = t119;

    // 0x1428d0cd3: mov r13, qword ptr [rbp - 0x98]
    r13 = v3864;

    // 0x1428d0cde: lea r8, [rdi + rcx]
    r8 = v6114;

    // 0x1428d0ce2: add r8, rsi
    r8 = t120;

    // 0x1428d0ce5: mov r9, rax
    r9 = v6197;

    // 0x1428d0ce8: sub r9, rsi
    r9 = t121;

    // 0x1428d0ceb: sub r9, rdi
    r9 = t122;

    // 0x1428d0cee: sub r9, rcx
    r9 = v6241;

    // 0x1428d0cfb: sub rcx, r8
    rcx = t123;

    // 0x1428d0cfe: mov rax, qword ptr [rbp - 0x90]
    rax = v4246;

    // 0x1428d0d05: imul rcx, rax
    rcx = v6259;

    // 0x1428d0d09: sub r9, rcx
    r9 = t124;

    // 0x1428d0d16: add rsi, r9
    rsi = t125;

    // 0x1428d0d19: add r8, r14
    r8 = t126;

    // 0x1428d0d1c: add r8, rcx
    r8 = t127;

    // 0x1428d0d29: add rcx, r8
    rcx = t128;

    // 0x1428d0d2c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4228;

    // 0x1428d0d33: imul rsi, r8
    rsi = t129;

    // 0x1428d0d37: add rcx, rsi
    rcx = t130;

    // 0x1428d0d3a: mov r9, rcx
    r9 = v6323;

    // 0x1428d0d41: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5656;

    // 0x1428d0d48: mov rcx, r10
    rcx = v6344;

    // 0x1428d0d4b: sub rcx, rdx
    rcx = t131;

    // 0x1428d0d4e: or rbx, r15
    rbx = v5958;

    // 0x1428d0d55: mov rsi, rbx
    rsi = v6356;

    // 0x1428d0d58: imul rsi, rcx
    rsi = v6348;

    // 0x1428d0d5c: or r13, r11
    r13 = v6102;

    // 0x1428d0d5f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5725;

    // 0x1428d0d66: mov rdi, rbx
    rdi = v6387;

    // 0x1428d0d69: sub rdi, rdx
    rdi = t132;

    // 0x1428d0d6c: sub rdi, rsi
    rdi = t133;

    // 0x1428d0d6f: imul rdi, r13
    rdi = v6399;

    // 0x1428d0d73: add rdi, rsi
    rdi = t134;

    // 0x1428d0d76: add rdx, rdi
    rdx = t135;

    // 0x1428d0d79: sub rcx, rdi
    rcx = t136;

    // 0x1428d0d7c: imul rcx, rax
    rcx = v6427;

    // 0x1428d0d80: add rdx, rcx
    rdx = t137;

    // 0x1428d0d83: add rcx, rdi
    rcx = t138;

    // 0x1428d0d86: neg rcx
    rcx = t139;

    // 0x1428d0d89: imul rcx, r8
    rcx = t140;

    // 0x1428d0d8d: add rcx, rdx
    rcx = t141;

    // 0x1428d0d90: mov rax, qword ptr [rbp - 0x138]
    rax = v3368;

    // 0x1428d0d9b: sub r12, rbx
    r12 = v5654;

    // 0x1428d0d9e: mov rdx, rbx
    rdx = v6387;

    // 0x1428d0da7: mov sil, byte ptr [rbp - 0x38]
    rsi = t142;

    // 0x1428d0dab: or sil, bl
    rsi = t142;

    // 0x1428d0db5: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x1428d0dc0: mov rcx, r15
    rcx = v6512;

    // 0x1428d0dcb: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4261;

    // 0x1428d0dd2: or r15, r13
    r15 = t143;

    // 0x1428d0dd8: or r15, rax
    r15 = v6556;

    // 0x1428d0ddb: imul r12, r15
    r12 = t144;

    // 0x1428d0ddf: add r12, rdx
    r12 = v6572;

    // 0x1428d0df0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5350;

    // 0x1428d0df4: mov rdx, rdi
    rdx = v6597;

    // 0x1428d0df7: xor rdx, rax
    rdx = t145;

    // 0x1428d0dfa: imul rdx, rax
    rdx = t146;

    // 0x1428d0dfe: mov rcx, rdx
    rcx = v6608;

    // 0x1428d0e01: shr rcx, 0x3c
    rcx = t147;

    // 0x1428d0e05: mov rsi, rdx
    rsi = v6608;

    // 0x1428d0e08: shr rsi, 0x20
    rsi = t148;

    // 0x1428d0e0c: shr rsi, cl
    rsi = t149;

    // 0x1428d0e19: xor rdi, r9
    rdi = t150;

    // 0x1428d0e1c: imul rdi, r9
    rdi = t151;

    // 0x1428d0e20: mov rcx, rdi
    rcx = v6646;

    // 0x1428d0e23: shr rcx, 0x3c
    rcx = t152;

    // 0x1428d0e27: mov r8, rdi
    r8 = v6646;

    // 0x1428d0e2a: shr r8, 0x20
    r8 = t153;

    // 0x1428d0e2e: shr r8, cl
    r8 = t154;

    // 0x1428d0e31: xor rsi, rdx
    rsi = t155;

    // 0x1428d0e34: imul rsi, rax
    rsi = t156;

    // 0x1428d0e38: xor r8, rdi
    r8 = t157;

    // 0x1428d0e3b: imul r8, r9
    r8 = t158;

    // 0x1428d0e3f: xor r8, rsi
    r8 = t159;

    // 0x1428d0e50: xor rax, r8
    rax = t160;

    // 0x1428d0e5d: imul rcx, rax
    rcx = t161;

    // 0x1428d0e6b: imul rdx, r10
    rdx = t162;

    // 0x1428d0e6f: mov r8, r10
    r8 = v6344;

    // 0x1428d0e7c: add rdi, rdx
    rdi = t163;

    // 0x1428d0e7f: add rdi, rcx
    rdi = t164;

    // 0x1428d0e8c: mov rax, qword ptr [rbp - 0x68]
    rax = v5828;

    // 0x1428d0e90: imul rsi, rax
    rsi = t165;

    // 0x1428d0e9e: add rcx, rsi
    rcx = t166;

    // 0x1428d0ea1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5958;

    // 0x1428d0ea5: imul rcx, rdx
    rcx = v6766;

    // 0x1428d0ead: sub rsi, rcx
    rsi = t167;

    // 0x1428d0eba: add rcx, rsi
    rcx = t168;

    // 0x1428d0ebd: mov r10, qword ptr [rbp - 0x50]
    r10 = v5908;

    // 0x1428d0ecc: sub rsi, rcx
    rsi = v6791;

    // 0x1428d0ed9: add r14, rsi
    r14 = t169;

    // 0x1428d0edc: imul r14, r11
    r14 = v6836;

    // 0x1428d0ee0: mov rcx, r11
    rcx = v6102;

    // 0x1428d0ee3: or rcx, rdx
    rcx = v6848;

    // 0x1428d0ef0: imul rdx, r8
    rdx = t170;

    // 0x1428d0efe: imul r12, r8
    r12 = t171;

    // 0x1428d0f02: imul rdi, rax
    rdi = t172;

    // 0x1428d0f06: mov r11, rax
    r11 = v6758;

    // 0x1428d0f09: sub r12, rdi
    r12 = t173;

    // 0x1428d0f16: add rax, r12
    rax = t174;

    // 0x1428d0f19: add rdi, rdx
    rdi = t175;

    // 0x1428d0f26: add rdx, rdi
    rdx = t176;

    // 0x1428d0f3a: mov r12, qword ptr [rbp - 0x158]
    r12 = v2792;

    // 0x1428d0f41: mov r9, qword ptr [rbp - 8]
    r9 = v5708;

    // 0x1428d0f45: sub r12, r9
    r12 = t177;

    // 0x1428d0f48: add r12, rdi
    r12 = t178;

    // 0x1428d0f55: add rdi, r12
    rdi = t179;

    // 0x1428d0f58: imul rdi, qword ptr [rbp - 0x70]
    rdi = v6942;

    // 0x1428d0f5d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3416;

    // 0x1428d0f64: sub rbx, r9
    rbx = t180;

    // 0x1428d0f67: sub rbx, rdi
    rbx = t181;

    // 0x1428d0f6a: imul rbx, r13
    rbx = v6964;

    // 0x1428d0f6e: add rbx, rdi
    rbx = t182;

    // 0x1428d0f71: add r9, rbx
    r9 = t183;

    // 0x1428d0f78: neg rbx
    rbx = t184;

    // 0x1428d0f7b: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4261;

    // 0x1428d0f82: imul rbx, r13
    rbx = t185;

    // 0x1428d0f86: or rcx, qword ptr [rbp - 0x98]
    rcx = v6850;

    // 0x1428d0f8d: or r13, rcx
    r13 = t186;

    // 0x1428d0f90: or r13, r10
    r13 = v7024;

    // 0x1428d0f93: imul rax, r13
    rax = t187;

    // 0x1428d0f97: add rdx, rax
    rdx = t188;

    // 0x1428d0f9a: mov r9, qword ptr [rbp - 0x28]
    r9 = v2673;

    // 0x1428d0fa5: mov rax, qword ptr [rbp - 0x148]
    rax = v4281;

    // 0x1428d0fac: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5669;

    // 0x1428d0fb6: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4302;

    // 0x1428d0fc1: add rdx, rdi
    rdx = v7074;

    // 0x1428d0fc4: add rdx, qword ptr [rbp - 0x80]
    rdx = v4332;

    // 0x1428d0fc8: mov r8, r9
    r8 = v7050;

    // 0x1428d0fd9: mov rax, qword ptr [rbp - 0x108]
    rax = v5682;

    // 0x1428d0fe0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5695;

    // 0x1428d0fe7: sub rax, rdx
    rax = t189;

    // 0x1428d0fea: imul rax, r15
    rax = t190;

    // 0x1428d0fee: add rax, rdx
    rax = t191;

    // 0x1428d1002: mov r12, qword ptr [rbp - 0x58]
    r12 = v3061;

    // 0x1428d100a: mov rdx, r11
    rdx = v6873;

    // 0x1428d101f: add rdi, rax
    rdi = v7157;

    // 0x1428d1030: or rcx, r10
    rcx = v7017;

    // 0x1428d1049: add r15, rax
    r15 = v7183;

    // 0x1428d104c: add r12, rax
    r12 = v7183;

    // 0x1428d1053: sub r12, rcx
    r12 = v7214;

    // 0x1428d1056: add r12, qword ptr [rbp - 0x130]
    r12 = v5253;

    // 0x1428d105d: add rdi, rcx
    rdi = v7222;

    // 0x1428d1060: sub r15, rcx
    r15 = v7206;

    // 0x1428d1063: imul r12, qword ptr [rbp - 0x90]
    r12 = v7234;

    // 0x1428d106b: add rdi, r12
    rdi = v7258;

    // 0x1428d1071: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4228;

    // 0x1428d1078: imul r15, r9
    r15 = t192;

    // 0x1428d107c: add r15, rdi
    r15 = t193;

    // 0x1428d1090: xor rax, qword ptr [rbp - 0x78]
    rax = t194;

    // 0x1428d109e: imul rcx, rax
    rcx = t195;

    // 0x1428d10ac: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5350;

    // 0x1428d10b0: imul rax, rdi
    rax = t196;

    // 0x1428d10be: add rdx, rax
    rdx = t197;

    // 0x1428d10c1: add rdx, rcx
    rdx = t198;

    // 0x1428d10c4: imul rdx, r11
    rdx = t199;

    // 0x1428d10d6: imul rcx, rdi
    rcx = t200;

    // 0x1428d10da: sub rcx, rdx
    rcx = t201;

    // 0x1428d10dd: add rcx, rax
    rcx = t202;

    // 0x1428d10e0: imul rcx, r13
    rcx = t203;

    // 0x1428d10e4: mov rax, rdi
    rax = v7320;

    // 0x1428d10f1: imul rax, rdi
    rax = t204;

    // 0x1428d10f5: add rdx, rax
    rdx = t205;

    // 0x1428d10f8: add rdx, rdi
    rdx = t206;

    // 0x1428d10fb: add rdx, rcx
    rdx = t207;

    // 0x1428d1105: mov rax, qword ptr [rbp - 0x20]
    rax = v4781;

    // 0x1428d1110: add rbx, qword ptr [rbp - 8]
    rbx = t208;

    // 0x1428d111b: mov r12, r8
    r12 = v7094;

    // 0x1428d1128: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5639;

    // 0x1428d1132: add rax, qword ptr [rbp - 0x120]
    rax = t209;

    // 0x1428d1147: imul rax, r11
    rax = t210;

    // 0x1428d1158: sub rdi, rax
    rdi = t211;

    // 0x1428d115b: add rcx, rdi
    rcx = t212;

    // 0x1428d115e: add rdi, qword ptr [rbp - 0x40]
    rdi = t213;

    // 0x1428d1162: mov r8, qword ptr [rbp - 0x98]
    r8 = v3864;

    // 0x1428d116d: sub rdi, rcx
    rdi = v7513;

    // 0x1428d117a: add r10, rdi
    r10 = t214;

    // 0x1428d117d: add rcx, rax
    rcx = v7483;

    // 0x1428d118a: add rax, rcx
    rax = t215;

    // 0x1428d118d: imul r10, r9
    r10 = t216;

    // 0x1428d1191: add rax, r10
    rax = t217;

    // 0x1428d11a4: sub rsi, r14
    rsi = t218;

    // 0x1428d11b1: add rax, rsi
    rax = t219;

    // 0x1428d11b8: sub rsi, rax
    rsi = v7597;

    // 0x1428d11c5: add rcx, rsi
    rcx = t220;

    // 0x1428d11c8: imul rcx, qword ptr [rbp - 0x90]
    rcx = v7629;

    // 0x1428d11da: imul r11, rdx
    r11 = t221;

    // 0x1428d11de: sub rsi, rcx
    rsi = t222;

    // 0x1428d11e1: add rsi, rdx
    rsi = t223;

    // 0x1428d11e4: imul rsi, r9
    rsi = t224;

    // 0x1428d11e8: add r11, qword ptr [rbp - 0x10]
    r11 = t225;

    // 0x1428d11ec: add r11, qword ptr [rbp - 0x38]
    r11 = t226;

    // 0x1428d11f0: add r11, qword ptr [rbp - 0x88]
    r11 = v7675;

    // 0x1428d11f7: add r11, r14
    r11 = t227;

    // 0x1428d11fa: add r11, rax
    r11 = v7691;

    // 0x1428d11fd: add r11, rcx
    r11 = t228;

    // 0x1428d1200: add r11, rsi
    r11 = t229;

    // 0x1428d120d: add rax, r11
    rax = t230;

    // 0x1428d1210: add rax, qword ptr [rbp - 0x30]
    rax = t231;

    // 0x1428d121b: pop rbp
    rbp = v2057;

    // 0x140469df8: mov rsp, r12
    rsp = v7451;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6467;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6576;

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
    rsi = v7042;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7134;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7284;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7400;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7419;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7432;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140469e08: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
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
    *(uint8_t*)0x7fff001fee77 = t239;
    *(uint8_t*)0x7fff001fee76 = t240;
    *(uint8_t*)0x7fff001fee75 = t241;
    *(uint8_t*)0x7fff001fee74 = t242;
    *(uint8_t*)0x7fff001fee73 = t243;
    *(uint8_t*)0x7fff001fee72 = t244;
    *(uint8_t*)0x7fff001fee71 = t245;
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
    *(uint8_t*)0x7fff001fee97 = t246;
    *(uint8_t*)0x7fff001fee96 = t247;
    *(uint8_t*)0x7fff001fee95 = t248;
    *(uint8_t*)0x7fff001fee94 = t249;
    *(uint8_t*)0x7fff001fee93 = t250;
    *(uint8_t*)0x7fff001fee92 = t251;
    *(uint8_t*)0x7fff001fee91 = t252;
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
    *(uint8_t*)0x7fff001feecf = t253;
    *(uint8_t*)0x7fff001feece = t254;
    *(uint8_t*)0x7fff001feecd = t255;
    *(uint8_t*)0x7fff001feecc = t256;
    *(uint8_t*)0x7fff001feecb = t257;
    *(uint8_t*)0x7fff001feeca = t258;
    *(uint8_t*)0x7fff001feec9 = t259;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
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
    *(uint8_t*)0x7fff001fef2f = t267;
    *(uint8_t*)0x7fff001fef2e = t268;
    *(uint8_t*)0x7fff001fef2d = t269;
    *(uint8_t*)0x7fff001fef2c = t270;
    *(uint8_t*)0x7fff001fef2b = t271;
    *(uint8_t*)0x7fff001fef2a = t272;
    *(uint8_t*)0x7fff001fef29 = t273;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t274;
    *(uint8_t*)0x7fff001fef3e = t275;
    *(uint8_t*)0x7fff001fef3d = t276;
    *(uint8_t*)0x7fff001fef3c = t277;
    *(uint8_t*)0x7fff001fef3b = t278;
    *(uint8_t*)0x7fff001fef3a = t279;
    *(uint8_t*)0x7fff001fef39 = t280;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t281;
    *(uint8_t*)0x7fff001fef46 = t282;
    *(uint8_t*)0x7fff001fef45 = t283;
    *(uint8_t*)0x7fff001fef44 = t284;
    *(uint8_t*)0x7fff001fef43 = t285;
    *(uint8_t*)0x7fff001fef42 = t286;
    *(uint8_t*)0x7fff001fef41 = t287;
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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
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
    *(uint8_t*)0x7fff001fef97 = t295;
    *(uint8_t*)0x7fff001fef96 = t296;
    *(uint8_t*)0x7fff001fef95 = t297;
    *(uint8_t*)0x7fff001fef94 = t298;
    *(uint8_t*)0x7fff001fef93 = t299;
    *(uint8_t*)0x7fff001fef92 = t300;
    *(uint8_t*)0x7fff001fef91 = t301;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t302;
    *(uint8_t*)0x7fff001fef9e = t303;
    *(uint8_t*)0x7fff001fef9d = t304;
    *(uint8_t*)0x7fff001fef9c = t305;
    *(uint8_t*)0x7fff001fef9b = t306;
    *(uint8_t*)0x7fff001fef9a = t307;
    *(uint8_t*)0x7fff001fef99 = t308;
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
    *(uint8_t*)0x7fff001fefb7 = t309;
    *(uint8_t*)0x7fff001fefb6 = t310;
    *(uint8_t*)0x7fff001fefb5 = t311;
    *(uint8_t*)0x7fff001fefb4 = t312;
    *(uint8_t*)0x7fff001fefb3 = t313;
    *(uint8_t*)0x7fff001fefb2 = t314;
    *(uint8_t*)0x7fff001fefb1 = t315;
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

    // 0x1403c179f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fef38a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fef39b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d01e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d01fc: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x1428d021d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xac41d267339293cd;

    // 0x1428d0233: cmp r13, rax
    *(bytes<0>*)<sym> = 0xac41d267339293ce;

    // 0x1428d023c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2840;

    // 0x1428d025a: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2857;

    // 0x1428d0279: cmp r13, rax
    *(bytes<0>*)<sym> = 0x59fa68c9d1e53cdf;

    // 0x1428d028c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x59fa68c9d1e53ce0;

    // 0x1428d02c6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x462784ca13b86634;

    // 0x1428d0333: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3112;

    // 0x1428d033e: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3139;

    // 0x1428d0352: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3163;

    // 0x1428d0364: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3061;

    // 0x1428d038d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3106;

    // 0x1428d03a0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x9a;
    *(uint8_t*)0x7fff001fecf6 = 0xa7;
    *(uint8_t*)0x7fff001fecf5 = 0xe2;
    *(uint8_t*)0x7fff001fecf4 = 0x47;
    *(uint8_t*)0x7fff001fecf3 = 0x6f;
    *(uint8_t*)0x7fff001fecf2 = 0xe8;
    *(uint8_t*)0x7fff001fecf1 = 0x25;
    *(uint64_t*)0x7fff001fecf0 = v3274;

    // 0x1428d03aa: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1428d03eb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x9c;
    *(uint8_t*)0x7fff001fecfe = 0x3e;
    *(uint8_t*)0x7fff001fecfd = 0x91;
    *(uint8_t*)0x7fff001fecfc = 0x9f;
    *(uint8_t*)0x7fff001fecfb = 0x63;
    *(uint8_t*)0x7fff001fecfa = 0xcd;
    *(uint8_t*)0x7fff001fecf9 = 0xfc;
    *(uint64_t*)0x7fff001fecf8 = v3368;

    // 0x1428d03f5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3386;

    // 0x1428d03f9: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1428d0473: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3416;

    // 0x1428d04a2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3580;

    // 0x1428d04b0: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xb0;
    *(uint8_t*)0x7fff001fed0e = 0x8f;
    *(uint8_t*)0x7fff001fed0d = 0x3;
    *(uint8_t*)0x7fff001fed0c = 0xc4;
    *(uint8_t*)0x7fff001fed0b = 0xbd;
    *(uint8_t*)0x7fff001fed0a = 0x3;
    *(uint8_t*)0x7fff001fed09 = 0x7e;
    *(uint64_t*)0x7fff001fed08 = v3523;

    // 0x1428d04ca: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3633;

    // 0x1428d0586: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3864;

    // 0x1428d05a0: cmp rax, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x1428d05b0: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t317;
    *(uint8_t*)0x7fff001fed26 = t318;
    *(uint8_t*)0x7fff001fed25 = t319;
    *(uint8_t*)0x7fff001fed24 = t320;
    *(uint8_t*)0x7fff001fed23 = t321;
    *(uint8_t*)0x7fff001fed22 = t322;
    *(uint8_t*)0x7fff001fed21 = t323;
    *(uint64_t*)0x7fff001fed20 = v3760;

    // 0x1428d05d9: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t324;
    *(uint8_t*)0x7fff001fed1e = t325;
    *(uint8_t*)0x7fff001fed1d = t326;
    *(uint8_t*)0x7fff001fed1c = t327;
    *(uint8_t*)0x7fff001fed1b = t328;
    *(uint8_t*)0x7fff001fed1a = t329;
    *(uint8_t*)0x7fff001fed19 = t330;
    *(uint64_t*)0x7fff001fed18 = v3860;

    // 0x1428d05ed: cmp r9, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x1428d0629: cmp r10, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x1428d0630: mov ecx, edx
    *(bytes<0>*)<sym> = t333;

    // 0x1428d064f: movzx edx, r8b
    *(bytes<0>*)<sym> = t334;
    *(bytes<0>*)<sym> = t335;

    // 0x1428d0653: and edx, r14d
    *(bytes<0>*)<sym> = t336;

    // 0x1428d0656: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3004;

    // 0x1428d065a: or edx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x1428d0692: movzx esi, cl
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x1428d0695: and esi, r14d
    *(bytes<0>*)<sym> = t340;

    // 0x1428d0698: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t341;
    *(uint8_t*)0x7fff001fed8e = t342;
    *(uint8_t*)0x7fff001fed8d = t343;
    *(uint8_t*)0x7fff001fed8c = t344;
    *(uint8_t*)0x7fff001fed8b = t345;
    *(uint8_t*)0x7fff001fed8a = t346;
    *(uint8_t*)0x7fff001fed89 = t347;
    *(uint64_t*)0x7fff001fed88 = v4228;

    // 0x1428d06a3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4246;

    // 0x1428d06b0: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t348;
    *(uint8_t*)0x7fff001fed86 = t349;
    *(uint8_t*)0x7fff001fed85 = t350;
    *(uint8_t*)0x7fff001fed84 = t351;
    *(uint8_t*)0x7fff001fed83 = t352;
    *(uint8_t*)0x7fff001fed82 = t353;
    *(uint8_t*)0x7fff001fed81 = t354;
    *(uint64_t*)0x7fff001fed80 = v4261;

    // 0x1428d06c4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t355;
    *(uint8_t*)0x7fff001fecee = t356;
    *(uint8_t*)0x7fff001feced = t357;
    *(uint8_t*)0x7fff001fecec = t358;
    *(uint8_t*)0x7fff001feceb = t359;
    *(uint8_t*)0x7fff001fecea = t360;
    *(uint8_t*)0x7fff001fece9 = t361;
    *(uint64_t*)0x7fff001fece8 = v4281;

    // 0x1428d06d8: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t362;
    *(uint8_t*)0x7fff001fece6 = t363;
    *(uint8_t*)0x7fff001fece5 = t364;
    *(uint8_t*)0x7fff001fece4 = t365;
    *(uint8_t*)0x7fff001fece3 = t366;
    *(uint8_t*)0x7fff001fece2 = t367;
    *(uint8_t*)0x7fff001fece1 = t368;
    *(uint64_t*)0x7fff001fece0 = v4302;

    // 0x1428d06f2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4332;

    // 0x1428d072a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t369;
    *(uint8_t*)0x7fff001fee16 = t370;
    *(uint8_t*)0x7fff001fee15 = t371;
    *(uint8_t*)0x7fff001fee14 = t372;
    *(uint8_t*)0x7fff001fee13 = t373;
    *(uint8_t*)0x7fff001fee12 = t374;
    *(uint8_t*)0x7fff001fee11 = t375;
    *(uint64_t*)0x7fff001fee10 = v4398;

    // 0x1428d0790: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2938;

    // 0x1428d079e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x37;
    *(uint8_t*)0x7fff001fed56 = 0x73;
    *(uint8_t*)0x7fff001fed55 = 0xe5;
    *(uint8_t*)0x7fff001fed54 = 0xe;
    *(uint8_t*)0x7fff001fed53 = 0xf;
    *(uint8_t*)0x7fff001fed52 = 0xbc;
    *(uint8_t*)0x7fff001fed51 = 0x3c;
    *(uint64_t*)0x7fff001fed50 = v4535;

    // 0x1428d07bf: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xea;
    *(uint8_t*)0x7fff001fed96 = 0xb8;
    *(uint8_t*)0x7fff001fed95 = 0x30;
    *(uint8_t*)0x7fff001fed94 = 0x43;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0xf7;
    *(uint8_t*)0x7fff001fed91 = 0x32;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x1428d07e6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4611;

    // 0x1428d0815: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4670;

    // 0x1428d086d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t376;
    *(uint8_t*)0x7fff001fee16 = t377;
    *(uint8_t*)0x7fff001fee15 = t378;
    *(uint8_t*)0x7fff001fee14 = t379;
    *(uint8_t*)0x7fff001fee13 = t380;
    *(uint8_t*)0x7fff001fee12 = t381;
    *(uint8_t*)0x7fff001fee11 = t382;
    *(uint64_t*)0x7fff001fee10 = v4781;

    // 0x1428d0876: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xc8;
    *(uint8_t*)0x7fff001fed5e = 0x8c;
    *(uint8_t*)0x7fff001fed5d = 0x9a;
    *(uint8_t*)0x7fff001fed5c = 0xf0;
    *(uint8_t*)0x7fff001fed5b = 0xf0;
    *(uint8_t*)0x7fff001fed5a = 0x63;
    *(uint8_t*)0x7fff001fed59 = 0xb4;
    *(uint64_t*)0x7fff001fed58 = v4796;

    // 0x1428d0885: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4813;

    // 0x1428d0895: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d089d: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d08ce: cmp qword ptr [rbp - 0x10], r8
    *(bytes<0>*)<sym> = v4670;

    // 0x1428d08f5: cmp r13, r8
    *(bytes<0>*)<sym> = v4725;

    // 0x1428d0949: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d0950: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d0963: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d096e: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d098f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x7;
    *(uint8_t*)0x7fff001fed06 = 0x4e;
    *(uint8_t*)0x7fff001fed05 = 0xd7;
    *(uint8_t*)0x7fff001fed04 = 0x7e;
    *(uint8_t*)0x7fff001fed03 = 0xd1;
    *(uint8_t*)0x7fff001fed02 = 0x9d;
    *(uint8_t*)0x7fff001fed01 = 0x35;
    *(uint64_t*)0x7fff001fed00 = v5253;

    // 0x1428d09a1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v5273;

    // 0x1428d0a82: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v5350;

    // 0x1428d0ab8: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t390;
    *(uint8_t*)0x7fff001fed16 = t391;
    *(uint8_t*)0x7fff001fed15 = t392;
    *(uint8_t*)0x7fff001fed14 = t393;
    *(uint8_t*)0x7fff001fed13 = t394;
    *(uint8_t*)0x7fff001fed12 = t395;
    *(uint8_t*)0x7fff001fed11 = t396;
    *(uint64_t*)0x7fff001fed10 = v5597;

    // 0x1428d0ad4: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xcf;
    *(uint8_t*)0x7fff001fed46 = 0x75;
    *(uint8_t*)0x7fff001fed45 = 0xcd;
    *(uint8_t*)0x7fff001fed44 = 0x6d;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xde;
    *(uint8_t*)0x7fff001fed41 = 0x10;
    *(uint64_t*)0x7fff001fed40 = v5639;

    // 0x1428d0aea: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t397;
    *(uint8_t*)0x7fff001fed6e = t398;
    *(uint8_t*)0x7fff001fed6d = t399;
    *(uint8_t*)0x7fff001fed6c = t400;
    *(uint8_t*)0x7fff001fed6b = t401;
    *(uint8_t*)0x7fff001fed6a = t402;
    *(uint8_t*)0x7fff001fed69 = t403;
    *(uint64_t*)0x7fff001fed68 = v5656;

    // 0x1428d0af8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5669;

    // 0x1428d0b06: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v5682;

    // 0x1428d0b14: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t411;
    *(uint8_t*)0x7fff001fed36 = t412;
    *(uint8_t*)0x7fff001fed35 = t413;
    *(uint8_t*)0x7fff001fed34 = t414;
    *(uint8_t*)0x7fff001fed33 = t415;
    *(uint8_t*)0x7fff001fed32 = t416;
    *(uint8_t*)0x7fff001fed31 = t417;
    *(uint64_t*)0x7fff001fed30 = v5695;

    // 0x1428d0b22: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t418;
    *(uint8_t*)0x7fff001fee2e = t419;
    *(uint8_t*)0x7fff001fee2d = t420;
    *(uint8_t*)0x7fff001fee2c = t421;
    *(uint8_t*)0x7fff001fee2b = t422;
    *(uint8_t*)0x7fff001fee2a = t423;
    *(uint8_t*)0x7fff001fee29 = t424;
    *(uint64_t*)0x7fff001fee28 = v5708;

    // 0x1428d0b32: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5725;

    // 0x1428d0b70: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x7;
    *(uint8_t*)0x7fff001ff00e = 0x4e;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v5336;

    // 0x1428d0b88: cmp r11, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x1428d0b93: and eax, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1428d0b95: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t427;
    *(uint8_t*)0x7fff001fedce = t428;
    *(uint8_t*)0x7fff001fedcd = t429;
    *(uint8_t*)0x7fff001fedcc = t430;
    *(uint8_t*)0x7fff001fedcb = t431;
    *(uint8_t*)0x7fff001fedca = t432;
    *(uint8_t*)0x7fff001fedc9 = t433;
    *(uint64_t*)0x7fff001fedc8 = v5828;

    // 0x1428d0c06: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5958;

    // 0x1428d0c21: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5908;

    // 0x1428d0c5f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xc7;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0xe5;
    *(uint8_t*)0x7fff001fedec = 0xb1;
    *(uint8_t*)0x7fff001fedeb = 0x16;
    *(uint8_t*)0x7fff001fedea = 0x43;
    *(uint8_t*)0x7fff001fede9 = 0x24;
    *(uint64_t*)0x7fff001fede8 = v6075;

    // 0x1428d0ccf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v6197;

    // 0x1428d0d3d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t441;
    *(uint8_t*)0x7fff001fee06 = t442;
    *(uint8_t*)0x7fff001fee05 = t443;
    *(uint8_t*)0x7fff001fee04 = t444;
    *(uint8_t*)0x7fff001fee03 = t445;
    *(uint8_t*)0x7fff001fee02 = t446;
    *(uint8_t*)0x7fff001fee01 = t447;
    *(uint64_t*)0x7fff001fee00 = v6323;

    // 0x1428d0d51: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6356;

    // 0x1428d0db9: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t448;
    *(uint8_t*)0x7fff001fee46 = t449;
    *(uint8_t*)0x7fff001fee45 = t450;
    *(uint8_t*)0x7fff001fee44 = t451;
    *(uint8_t*)0x7fff001fee43 = t452;
    *(uint8_t*)0x7fff001fee42 = t453;
    *(uint8_t*)0x7fff001fee41 = t454;
    *(uint64_t*)0x7fff001fee40 = v6331;

    // 0x1428d0dbc: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t455;
    *(uint8_t*)0x7fff001fee4e = t456;
    *(uint8_t*)0x7fff001fee4d = t457;
    *(uint8_t*)0x7fff001fee4c = t458;
    *(uint8_t*)0x7fff001fee4b = t459;
    *(uint8_t*)0x7fff001fee4a = t460;
    *(uint8_t*)0x7fff001fee49 = t461;
    *(uint64_t*)0x7fff001fee48 = v6467;

    // 0x1428d0de2: mov qword ptr [rcx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t462;
    *(uint8_t*)0x7fff001fee76 = t463;
    *(uint8_t*)0x7fff001fee75 = t464;
    *(uint8_t*)0x7fff001fee74 = t465;
    *(uint8_t*)0x7fff001fee73 = t466;
    *(uint8_t*)0x7fff001fee72 = t467;
    *(uint8_t*)0x7fff001fee71 = t468;
    *(uint64_t*)0x7fff001fee70 = v6576;

    // 0x1428d0e42: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t469;
    *(uint8_t*)0x7fff001fedbe = t470;
    *(uint8_t*)0x7fff001fedbd = t471;
    *(uint8_t*)0x7fff001fedbc = t472;
    *(uint8_t*)0x7fff001fedbb = t473;
    *(uint8_t*)0x7fff001fedba = t474;
    *(uint8_t*)0x7fff001fedb9 = t475;
    *(uint64_t*)0x7fff001fedb8 = v6697;

    // 0x1428d0ea9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t476;
    *(uint8_t*)0x7fff001fedfe = t477;
    *(uint8_t*)0x7fff001fedfd = t478;
    *(uint8_t*)0x7fff001fedfc = t479;
    *(uint8_t*)0x7fff001fedfb = t480;
    *(uint8_t*)0x7fff001fedfa = t481;
    *(uint8_t*)0x7fff001fedf9 = t482;
    *(uint64_t*)0x7fff001fedf8 = v6776;

    // 0x1428d0ec5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6811;

    // 0x1428d0f74: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t483;
    *(uint8_t*)0x7fff001fee2e = t484;
    *(uint8_t*)0x7fff001fee2d = t485;
    *(uint8_t*)0x7fff001fee2c = t486;
    *(uint8_t*)0x7fff001fee2b = t487;
    *(uint8_t*)0x7fff001fee2a = t488;
    *(uint8_t*)0x7fff001fee29 = t489;
    *(uint64_t*)0x7fff001fee28 = v6984;

    // 0x1428d0f9e: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t490;
    *(uint8_t*)0x7fff001feece = t491;
    *(uint8_t*)0x7fff001feecd = t492;
    *(uint8_t*)0x7fff001feecc = t493;
    *(uint8_t*)0x7fff001feecb = t494;
    *(uint8_t*)0x7fff001feeca = t495;
    *(uint8_t*)0x7fff001feec9 = t496;
    *(uint64_t*)0x7fff001feec8 = v7042;

    // 0x1428d0fcb: mov qword ptr [r9 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7086;

    // 0x1428d0fd2: mov qword ptr [r9 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v7067;

    // 0x1428d0ff1: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t497;
    *(uint8_t*)0x7fff001fef2e = t498;
    *(uint8_t*)0x7fff001fef2d = t499;
    *(uint8_t*)0x7fff001fef2c = t500;
    *(uint8_t*)0x7fff001fef2b = t501;
    *(uint8_t*)0x7fff001fef2a = t502;
    *(uint8_t*)0x7fff001fef29 = t503;
    *(uint64_t*)0x7fff001fef28 = v7134;

    // 0x1428d107f: mov qword ptr [r8 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t504;
    *(uint8_t*)0x7fff001fef36 = t505;
    *(uint8_t*)0x7fff001fef35 = t506;
    *(uint8_t*)0x7fff001fef34 = t507;
    *(uint8_t*)0x7fff001fef33 = t508;
    *(uint8_t*)0x7fff001fef32 = t509;
    *(uint8_t*)0x7fff001fef31 = t510;
    *(uint64_t*)0x7fff001fef30 = v7284;

    // 0x1428d10fe: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t511;
    *(uint8_t*)0x7fff001fef66 = t512;
    *(uint8_t*)0x7fff001fef65 = t513;
    *(uint8_t*)0x7fff001fef64 = t514;
    *(uint8_t*)0x7fff001fef63 = t515;
    *(uint8_t*)0x7fff001fef62 = t516;
    *(uint8_t*)0x7fff001fef61 = t517;
    *(uint64_t*)0x7fff001fef60 = v7400;

    // 0x1428d1109: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
    *(uint64_t*)0x7fff001fef98 = v7419;

    // 0x1428d1114: mov qword ptr [r8 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v7432;

    // 0x1428d1194: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v7567;

    // 0x1428d119c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xd1;
    *(uint8_t*)0x7fff001fefe6 = 0xa4;
    *(uint8_t*)0x7fff001fefe5 = 0xbf;
    *(uint8_t*)0x7fff001fefe4 = 0xbd;
    *(uint8_t*)0x7fff001fefe3 = 0x16;
    *(uint8_t*)0x7fff001fefe2 = 0xf8;
    *(uint8_t*)0x7fff001fefe1 = 0xe;
    *(uint64_t*)0x7fff001fefe0 = v7489;

    // 0x140469dfb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140469e00;

    // 0x140469e08: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140469e0c;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t539;
    *(uint8_t*)0x74ed77ed19d351b = t539;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t540;
    *(uint8_t*)0x74ed77ed19d351b = t540;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t541;
    *(uint8_t*)0x74ed77ed19d351b = t541;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t542;
    *(uint8_t*)0x74ed77ed19d351b = t542;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t543;
    *(uint8_t*)0x74ed77ed19d351b = t543;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t544;
    *(uint8_t*)0x74ed77ed19d351b = t544;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t545;
    *(uint8_t*)0x74ed77ed19d351b = t545;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t546;
    *(uint8_t*)0x74ed77ed19d351b = t546;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t547;
    *(uint8_t*)0x74ed77ed19d351b = t547;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t548;
    *(uint8_t*)0x74ed77ed19d351b = t548;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t549;
    *(uint8_t*)0x74ed77ed19d351b = t549;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t550;
    *(uint8_t*)0x74ed77ed19d351b = t550;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t551;
    *(uint8_t*)0x74ed77ed19d351b = t551;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t552;
    *(uint8_t*)0x74ed77ed19d351b = t552;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t553;
    *(uint8_t*)0x74ed77ed19d351b = t553;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t554;
    *(uint8_t*)0x74ed77ed19d351b = t554;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t555;
    *(uint8_t*)0x74ed77ed19d351b = t555;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t556;
    *(uint8_t*)0x74ed77ed19d351b = t556;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t557;
    *(uint8_t*)0x74ed77ed19d351b = t557;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t558;
    *(uint8_t*)0x74ed77ed19d351b = t558;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t559;
    *(uint8_t*)0x74ed77ed19d351b = t559;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t560;
    *(uint8_t*)0x74ed77ed19d351b = t560;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t561;
    *(uint8_t*)0x74ed77ed19d351b = t561;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t562;
    *(uint8_t*)0x74ed77ed19d351b = t562;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t563;
    *(uint8_t*)0x74ed77ed19d351b = t563;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t564;
    *(uint8_t*)0x74ed77ed19d351b = t564;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t565;
    *(uint8_t*)0x74ed77ed19d351b = t565;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t566;
    *(uint8_t*)0x74ed77ed19d351b = t566;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t567;
    *(uint8_t*)0x74ed77ed19d351b = t567;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t568;
    *(uint8_t*)0x74ed77ed19d351b = t568;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t569;
    *(uint8_t*)0x74ed77ed19d351b = t569;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t570;
    *(uint8_t*)0x74ed77ed19d351b = t570;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t571;
    *(uint8_t*)0x74ed77ed19d351b = t571;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t572;
    *(uint8_t*)0x74ed77ed19d351b = t572;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t573;
    *(uint8_t*)0x74ed77ed19d351b = t573;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t574;
    *(uint8_t*)0x74ed77ed19d351b = t574;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t575;
    *(uint8_t*)0x74ed77ed19d351b = t575;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t576;
    *(uint8_t*)0x74ed77ed19d351b = t576;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t577;
    *(uint8_t*)0x74ed77ed19d351b = t577;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t578;
    *(uint8_t*)0x74ed77ed19d351b = t578;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t579;
    *(uint8_t*)0x74ed77ed19d351b = t579;

    // 0x74ed77ed19d356d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t580;
    *(uint8_t*)0x74ed77ed19d351b = t580;

    // 0x74ed77ed19d356f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t581;
    *(uint8_t*)0x74ed77ed19d351b = t581;
```
