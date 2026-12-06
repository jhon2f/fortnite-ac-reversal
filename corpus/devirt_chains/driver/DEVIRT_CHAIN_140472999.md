# Devirtualized pseudocode — chain driver_140472999

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140472999` |
| seed | `0xc60bc1ed17bb0ba5` |
| insns_emulated | `3750` |
| expected_insns | `1038` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a7c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1011 |
| raw mem_writes | 6475 |
| stmts after lifting | 2344 |
| constant-only writes before fold | 1088 |
| constant-only writes after fold  | 1088 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 558 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a7e
```

## CSE common sub-expressions

```
    t1 = (v3858 ^ v3856)
    t2 = (v3862 * v3856)
    t3 = (v3873 >> 0x3c)
    t4 = (v3882 >> 0x20)
    t5 = (v3884 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
    t6 = (v3891 ^ v3869)
    t7 = (v3917 * v3856)
    t8 = (v3930 ^ v3928)
    t9 = (v3932 * v3928)
   t10 = (v3943 >> 0x3c)
   t11 = (v3952 >> 0x20)
   t12 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t13 = (v3961 ^ v3939)
   t14 = (v3968 * v3928)
   t15 = (v3975 ^ v3924)
   t16 = (v3986 + v3979)
   t17 = (v3998 ^ v3996)
   t18 = (v4000 * v3996)
   t19 = (v4011 >> 0x3c)
   t20 = (v4020 >> 0x20)
   t21 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t22 = (v4029 ^ v4007)
   t23 = (v4036 * v3996)
   t24 = (v4043 ^ v3924)
   t25 = (v4056 ^ v4054)
   t26 = (v4058 * v4054)
   t27 = (v4069 >> 0x3c)
   t28 = (v4078 >> 0x20)
   t29 = (v4080 >> (zext<64>(extract<7:0>(v4071)) & 0x3f))
   t30 = (v4094 ^ v4047)
   t31 = (v4087 ^ v4065)
   t32 = (v4103 * v4054)
   t33 = (v4110 ^ v3924)
   t34 = (v4121 ^ v4114)
   t35 = (v4123 | v4096)
   t36 = concat(0x0, ((v4175 == 1) ? 0x1 : 0x0))
   t37 = (v4181 ^ v4179)
   t38 = (v4183 * v4179)
   t39 = (v4194 >> 0x3c)
   t40 = (v4203 >> 0x20)
   t41 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
   t42 = (v4212 ^ v4190)
   t43 = (v4219 * v4179)
   t44 = (v4226 ^ v3924)
   t45 = concat(0x0, ((v4245 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4417)
   t47 = (v4440 ^ v4438)
   t48 = (v4442 * v4438)
   t49 = (v4453 >> 0x3c)
   t50 = (v4462 >> 0x20)
   t51 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t52 = (v4480 ^ v4478)
   t53 = (v4482 * v4478)
   t54 = (v4493 >> 0x3c)
   t55 = (v4502 >> 0x20)
   t56 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
   t57 = (v4471 ^ v4449)
   t58 = (v4518 * v4438)
   t59 = (v4511 ^ v4489)
   t60 = (v4529 * v4478)
   t61 = (v4525 ^ v4536)
   t62 = (v4547 ^ v4540)
   t63 = (v4571 ^ v4569)
   t64 = (v4573 * v4569)
   t65 = (v4584 >> 0x3c)
   t66 = (v4593 >> 0x20)
   t67 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t68 = (v4602 ^ v4580)
   t69 = (v4609 * v4569)
   t70 = (v4616 ^ v4536)
   t71 = (v4627 ^ v4620)
   t72 = (v4651 ^ v4649)
   t73 = (v4664 * v4649)
   t74 = (v4675 >> 0x3c)
   t75 = (v4684 >> 0x20)
   t76 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t77 = (v4693 ^ v4671)
   t78 = (v4700 * v4649)
   t79 = (v4707 ^ v4536)
   t80 = (v4718 ^ v4711)
   t81 = (v3988 * v4425)
   t82 = (v4768 - v4740)
   t83 = (v4782 | v4556)
   t84 = (v4784 | v4727)
   t85 = concat(0x0, ((v4803 == 1) ? 0x1 : 0x0))
   t86 = (v4811 ^ v4809)
   t87 = (v4813 * v4809)
   t88 = (v4824 >> 0x3c)
   t89 = (v4833 >> 0x20)
   t90 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
   t91 = zext<?>(v4853)
   t92 = (v4842 ^ v4820)
   t93 = (v4872 * v4809)
   t94 = (v4879 ^ v4536)
   t95 = (v4778 + v4740)
   t96 = (v4883 - v4890)
   t97 = (v4906 + v4898)
   t98 = (v4908 * v4854)
   t99 = (v4916 + v4890)
  t100 = (v5128 - v4920)
  t101 = (v5352 - v4920)
  t102 = (v5372 ^ v5370)
  t103 = (v5374 * v5370)
  t104 = (v5385 >> 0x3c)
  t105 = (v5394 >> 0x20)
  t106 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t107 = (v5410 + v5362)
  t108 = (v5403 ^ v5381)
  t109 = (v5420 * v5370)
  t110 = (v5433 ^ v5431)
  t111 = (v5435 * v5431)
  t112 = (v5446 >> 0x3c)
  t113 = (v5455 >> 0x20)
  t114 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
  t115 = (v5464 ^ v5442)
  t116 = (v5471 * v5431)
  t117 = (v5478 ^ v5427)
  t118 = (v5489 ^ v5482)
  t119 = (v5500 ^ v5498)
  t120 = (v5502 * v5498)
  t121 = (v5513 >> 0x3c)
  t122 = (v5522 >> 0x20)
  t123 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
  t124 = (v5531 ^ v5509)
  t125 = (v5538 * v5498)
  t126 = (v5545 ^ v5427)
  t127 = (v5556 ^ v5549)
  t128 = (v5590 - v5582)
  t129 = (v5558 | v5491)
  t130 = concat(0xd1232, ((v5622 == 1) ? 0x1 : 0x0))
  t131 = (v5628 ^ v5626)
  t132 = (v5630 * v5626)
  t133 = (v5641 >> 0x3c)
  t134 = (v5650 >> 0x20)
  t135 = (v5652 >> (zext<64>(extract<7:0>(v5643)) & 0x3f))
  t136 = (v5659 ^ v5637)
  t137 = (v5673 * v5626)
  t138 = (v5680 ^ v5427)
  t139 = concat(0x0, ((v5706 == 1) ? 0x1 : 0x0))
  t140 = (v5712 ^ v5710)
  t141 = (v5714 * v5710)
  t142 = (v5725 >> 0x3c)
  t143 = (v5734 >> 0x20)
  t144 = (v5736 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
  t145 = (v5743 ^ v5721)
  t146 = (v5759 * v5710)
  t147 = (v5766 ^ v5427)
  t148 = (v5770 - v4920)
  t149 = (v5809 + v5801)
  t150 = (v5582 + v4249)
  t151 = (v5835 + v5827)
  t152 = zext<?>(v5917)
  t153 = -(v5918)
  t154 = (v5933 | v4750)
  t155 = (v5925 * v5935)
  t156 = (v5942 + v5918)
  t157 = -(v5948)
  t158 = (v5994 * v5996)
  t159 = (v5998 - v5948)
  t160 = (v5996 - v5948)
  t161 = (v6117 >> 0x30)
  t162 = (v4353 - v6119)
  t163 = (v6126 * v5946)
  t164 = (v6187 - v6119)
  t165 = (v6189 - v6134)
  t166 = (v6134 + v6119)
  t167 = (v6236 | v4629)
  t168 = (v6238 | v4549)
  t169 = concat(extract<63:8>(v6270), ((v6275 == 0) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v6270), (((v6275 == 0) ? 0x1 : 0x0) & 0x68))
  t171 = zext<?>(v6294)
  t172 = (v6315 * v6297)
  t173 = (v6340 - v6119)
  t174 = (v6357 * v6342)
  t175 = (v6364 + v6119)
  t176 = zext<?>(v6391)
  t177 = zext<?>(v6399)
  t178 = zext<?>(v6412)
  t179 = zext<?>(v6417)
  t180 = zext<?>(v6425)
  t181 = (v6451 >> 0x18)
  t182 = zext<?>(v6460)
  t183 = zext<?>(v6463)
  t184 = zext<?>(v6471)
  t185 = zext<?>(v6474)
  t186 = concat(0x0, (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6526)
  t188 = zext<?>(v6542)
  t189 = zext<?>(v6551)
  t190 = (v6543 << 0x18)
  t191 = (v6389 >> 0x30)
  t192 = zext<?>(v6589)
  t193 = concat(0x0, (((~(v6678) & ~(v6682)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6686)
  t195 = zext<?>(v6695)
  t196 = concat(0x0, ((v6716 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6720)
  t198 = zext<?>(v6728)
  t199 = zext<?>(v6736)
  t200 = zext<?>(v6745)
  t201 = zext<?>(v6750)
  t202 = zext<?>(v6767)
  t203 = (v6566 & v6776)
  t204 = (v6768 << 0x30)
  t205 = (v6778 | v6785)
  t206 = (v6799 - v6792)
  t207 = (v6801 * v6809)
  t208 = (v6811 + v6792)
  t209 = (v6847 * v5946)
  t210 = (v6859 - v6855)
  t211 = (v6875 + v6867)
  t212 = -(v6889)
  t213 = (v6929 * v6809)
  t214 = zext<?>(v6964)
  t215 = zext<?>(v6967)
  t216 = zext<?>(v6977)
  t217 = zext<?>(v6980)
  t218 = zext<?>(v6988)
  t219 = zext<?>(v6997)
  t220 = zext<?>(v7006)
  t221 = zext<?>(v7014)
  t222 = zext<?>(v7023)
  t223 = zext<?>(v7026)
  t224 = zext<?>(v7035)
  t225 = (v7043 >> 0x19)
  t226 = zext<?>(v7052)
  t227 = zext<?>(v7055)
  t228 = (v7063 >> 0x18)
  t229 = zext<?>(v7072)
  t230 = zext<?>(v7075)
  t231 = concat(0x0, (((~(v7092) & ~(v7096)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7108)
  t233 = zext<?>(v7111)
  t234 = zext<?>(v7122)
  t235 = zext<?>(v7131)
  t236 = (v7132 << 0x19)
  t237 = (v7036 | v7142)
  t238 = zext<?>(v7156)
  t239 = (v7164 >> 0x32)
  t240 = (v7173 >> 0x31)
  t241 = zext<?>(v7193)
  t242 = zext<?>(v7196)
  t243 = zext<?>(v7204)
  t244 = concat(0x0, (((~(v7221) & ~(v7225)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v7229)
  t246 = zext<?>(v7237)
  t247 = concat(0x0, ((v7258 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7262)
  t249 = zext<?>(v7270)
  t250 = zext<?>(v7278)
  t251 = zext<?>(v7294)
  t252 = concat(extract<63:16>(v7295), (extract<15:0>(v7166) + zext<?>(v7288)))
  t253 = zext<?>(v7305)
  t254 = zext<?>(v7314)
  t255 = (v7315 << 0x32)
  t256 = (v7149 & v7330)
  t257 = (v7332 | v7323)
  t258 = -(v7339)
  t259 = (v7348 * v5946)
  t260 = (v7356 + v7339)
  t261 = zext<?>(v7370)
  t262 = zext<?>(v7373)
  t263 = zext<?>(v7381)
  t264 = zext<?>(v7390)
  t265 = zext<?>(v7399)
  t266 = zext<?>(v7408)
  t267 = zext<?>(v7417)
  t268 = zext<?>(v7420)
  t269 = zext<?>(v7428)
  t270 = zext<?>(v7436)
  t271 = concat(0x0, ((v7453 == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7478)
  t274 = zext<?>(v7489)
  t275 = zext<?>(v7494)
  t276 = zext<?>(v7502)
  t277 = zext<?>(v7511)
  t278 = zext<?>(v7520)
  t279 = (v7512 << 0x19)
  t280 = (v7429 | v7528)
  t281 = zext<?>(v7544)
  t282 = concat(0x0, ((v7564 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v7568)
  t284 = concat(0x0, ((v7585 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v7593)
  t286 = zext<?>(v7601)
  t287 = zext<?>(v7609)
  t288 = concat(0x0, ((v7630 == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v7634)
  t290 = concat(0x0, (((~(v7651) & ~(v7655)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v7763)
  t292 = zext<?>(v7771)
  t293 = zext<?>(v7779)
  t294 = zext<?>(v7788)
  t295 = (v7535 & v7330)
  t296 = zext<?>(v7804)
  t297 = (v7805 << 0x32)
  t298 = (v7797 - v7360)
  t299 = (v7820 + v7813)
  t300 = (v7840 * v7842)
  t301 = (v7844 - v7360)
  t302 = (v7842 - v7360)
  t303 = (v7984 * v7986)
  t304 = (v7992 * v7986)
  t305 = (v7998 + v7994)
  t306 = (v7994 - v8008)
  t307 = (v8020 + v8012)
  t308 = (v8022 * v4854)
  t309 = (v8012 - v8030)
  t310 = (v8042 + v8034)
  t311 = (v8064 + v8056)
  t312 = (v8086 + v8078)
  t313 = (v8108 + v8100)
  t314 = (v7988 + v3373)
  t315 = (v8122 + v8008)
  t316 = (v8130 + v8030)
  t317 = (v8178 + v8170)
  t318 = (v8180 + v7659)
  t319 = (v8364 * v8362)
  t320 = (v8370 >> 0x20)
  t321 = (v8379 >> 0x3c)
  t322 = (v8372 >> (zext<64>(extract<7:0>(v8381)) & 0x3f))
  t323 = (v8388 ^ v8366)
  t324 = (v8397 * v8362)
  t325 = (v8404 ^ v8358)
  t326 = (v8360 << 0x30)
  t327 = (v8415 | v8254)
  t328 = (v8429 * v8408)
  t329 = -(v8431)
  t330 = (v8447 * v8408)
  t331 = (v8453 ^ v8358)
  t332 = (v8455 ^ v8449)
  t333 = (v8469 * v8408)
  t334 = (v8475 - v8471)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2050)
  t343 = extract<55:48>(v2050)
  t344 = extract<47:40>(v2050)
  t345 = extract<39:32>(v2050)
  t346 = extract<31:24>(v2050)
  t347 = extract<23:16>(v2050)
  t348 = extract<15:8>(v2050)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2403)
  t399 = extract<55:48>(v2403)
  t400 = extract<47:40>(v2403)
  t401 = extract<39:32>(v2403)
  t402 = extract<31:24>(v2403)
  t403 = extract<23:16>(v2403)
  t404 = extract<15:8>(v2403)
  t405 = extract<63:56>(v2059)
  t406 = extract<55:48>(v2059)
  t407 = extract<47:40>(v2059)
  t408 = extract<39:32>(v2059)
  t409 = extract<31:24>(v2059)
  t410 = extract<23:16>(v2059)
  t411 = extract<15:8>(v2059)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = (v4230 - v4237)
  t420 = extract<63:56>(v4262)
  t421 = extract<55:48>(v4262)
  t422 = extract<47:40>(v4262)
  t423 = extract<39:32>(v4262)
  t424 = extract<31:24>(v4262)
  t425 = extract<23:16>(v4262)
  t426 = extract<15:8>(v4262)
  t427 = extract<63:56>(v4275)
  t428 = extract<55:48>(v4275)
  t429 = extract<47:40>(v4275)
  t430 = extract<39:32>(v4275)
  t431 = extract<31:24>(v4275)
  t432 = extract<23:16>(v4275)
  t433 = extract<15:8>(v4275)
  t434 = extract<63:56>(v4301)
  t435 = extract<55:48>(v4301)
  t436 = extract<47:40>(v4301)
  t437 = extract<39:32>(v4301)
  t438 = extract<31:24>(v4301)
  t439 = extract<23:16>(v4301)
  t440 = extract<15:8>(v4301)
  t441 = extract<63:56>(v4314)
  t442 = extract<55:48>(v4314)
  t443 = extract<47:40>(v4314)
  t444 = extract<39:32>(v4314)
  t445 = extract<31:24>(v4314)
  t446 = extract<23:16>(v4314)
  t447 = extract<15:8>(v4314)
  t448 = extract<63:56>(v4327)
  t449 = extract<55:48>(v4327)
  t450 = extract<47:40>(v4327)
  t451 = extract<39:32>(v4327)
  t452 = extract<31:24>(v4327)
  t453 = extract<23:16>(v4327)
  t454 = extract<15:8>(v4327)
  t455 = extract<63:56>(v4340)
  t456 = extract<55:48>(v4340)
  t457 = extract<47:40>(v4340)
  t458 = extract<39:32>(v4340)
  t459 = extract<31:24>(v4340)
  t460 = extract<23:16>(v4340)
  t461 = extract<15:8>(v4340)
  t462 = extract<63:56>(v4355)
  t463 = extract<55:48>(v4355)
  t464 = extract<47:40>(v4355)
  t465 = extract<39:32>(v4355)
  t466 = extract<31:24>(v4355)
  t467 = extract<23:16>(v4355)
  t468 = extract<15:8>(v4355)
  t469 = (extract<31:0>(v4415) & extract<31:0>(v4177))
  t470 = extract<63:56>(v4418)
  t471 = extract<55:48>(v4418)
  t472 = extract<47:40>(v4418)
  t473 = extract<39:32>(v4418)
  t474 = extract<31:24>(v4417)
  t475 = extract<23:16>(v4417)
  t476 = extract<15:8>(v4417)
  t477 = extract<63:56>(v4549)
  t478 = extract<55:48>(v4549)
  t479 = extract<47:40>(v4549)
  t480 = extract<39:32>(v4549)
  t481 = extract<31:24>(v4549)
  t482 = extract<23:16>(v4549)
  t483 = extract<15:8>(v4549)
  t484 = extract<63:56>(v4629)
  t485 = extract<55:48>(v4629)
  t486 = extract<47:40>(v4629)
  t487 = extract<39:32>(v4629)
  t488 = extract<31:24>(v4629)
  t489 = extract<23:16>(v4629)
  t490 = extract<15:8>(v4629)
  t491 = extract<63:56>(v3860)
  t492 = extract<55:48>(v3860)
  t493 = extract<47:40>(v3860)
  t494 = extract<39:32>(v3860)
  t495 = extract<31:24>(v3860)
  t496 = extract<23:16>(v3860)
  t497 = extract<15:8>(v3860)
  t498 = extract<63:56>(v4720)
  t499 = extract<55:48>(v4720)
  t500 = extract<47:40>(v4720)
  t501 = extract<39:32>(v4720)
  t502 = extract<31:24>(v4720)
  t503 = extract<23:16>(v4720)
  t504 = extract<15:8>(v4720)
  t505 = (extract<31:0>(v4807) & 0x1)
  t506 = extract<63:56>(v4854)
  t507 = extract<55:48>(v4854)
  t508 = extract<47:40>(v4854)
  t509 = extract<39:32>(v4854)
  t510 = extract<31:24>(v4853)
  t511 = extract<23:16>(v4853)
  t512 = extract<15:8>(v4853)
  t513 = (v5684 - v5691)
  t514 = extract<63:56>(v5849)
  t515 = extract<55:48>(v5849)
  t516 = extract<47:40>(v5849)
  t517 = extract<39:32>(v5849)
  t518 = extract<31:24>(v5849)
  t519 = extract<23:16>(v5849)
  t520 = extract<15:8>(v5849)
  t521 = (0x5847dfdb & extract<31:0>(v5915))
  t522 = extract<63:56>(v6079)
  t523 = extract<55:48>(v6079)
  t524 = extract<47:40>(v6079)
  t525 = extract<39:32>(v6079)
  t526 = extract<31:24>(v6079)
  t527 = extract<23:16>(v6079)
  t528 = extract<15:8>(v6079)
  t529 = extract<63:56>(v5946)
  t530 = extract<55:48>(v5946)
  t531 = extract<47:40>(v5946)
  t532 = extract<39:32>(v5946)
  t533 = extract<31:24>(v5946)
  t534 = extract<23:16>(v5946)
  t535 = extract<15:8>(v5946)
  t536 = extract<63:56>(v6217)
  t537 = extract<55:48>(v6217)
  t538 = extract<47:40>(v6217)
  t539 = extract<39:32>(v6217)
  t540 = extract<31:24>(v6217)
  t541 = extract<23:16>(v6217)
  t542 = extract<15:8>(v6217)
  t543 = (((v6275 == 0) ? 0x1 : 0x0) & 0x68)
  t544 = zext<?>(v6293)
  t545 = extract<63:56>(v6297)
  t546 = extract<55:48>(v6297)
  t547 = extract<47:40>(v6297)
  t548 = extract<39:32>(v6297)
  t549 = extract<31:24>(v6294)
  t550 = extract<23:16>(v6294)
  t551 = extract<15:8>(v6294)
  t552 = extract<63:56>(v6321)
  t553 = extract<55:48>(v6321)
  t554 = extract<47:40>(v6321)
  t555 = extract<39:32>(v6321)
  t556 = extract<31:24>(v6321)
  t557 = extract<23:16>(v6321)
  t558 = extract<15:8>(v6321)
  t559 = extract<63:56>(v6368)
  t560 = extract<55:48>(v6368)
  t561 = extract<47:40>(v6368)
  t562 = extract<39:32>(v6368)
  t563 = extract<31:24>(v6368)
  t564 = extract<23:16>(v6368)
  t565 = extract<15:8>(v6368)
  t566 = extract<31:0>(v6389)
  t567 = (v6412 & 0xffffff)
  t568 = (v6399 & 0xffffff)
  t569 = extract<31:0>(v6453)
  t570 = (v6460 & 0xffffff)
  t571 = -(v6425)
  t572 = (v6471 & 0xffffff)
  t573 = -(extract<31:0>(v6514))
  t574 = (0xffffff & v6542)
  t575 = extract<31:0>(v6580)
  t576 = (v6551 - v6526)
  t577 = (v6474 + extract<31:0>(v6514))
  t578 = -(v6686)
  t579 = (v6695 & 0xffffff)
  t580 = (extract<31:0>(v6718) & extract<31:0>(v6514))
  t581 = (v6720 | extract<31:0>(v6684))
  t582 = (v6728 + v6589)
  t583 = (v6736 * 0xd11ffff)
  t584 = (v6750 + v6745)
  t585 = extract<63:56>(v6815)
  t586 = extract<55:48>(v6815)
  t587 = extract<47:40>(v6815)
  t588 = extract<39:32>(v6815)
  t589 = extract<31:24>(v6815)
  t590 = extract<23:16>(v6815)
  t591 = extract<15:8>(v6815)
  t592 = extract<63:56>(v6941)
  t593 = extract<55:48>(v6941)
  t594 = extract<47:40>(v6941)
  t595 = extract<39:32>(v6941)
  t596 = extract<31:24>(v6941)
  t597 = extract<23:16>(v6941)
  t598 = extract<15:8>(v6941)
  t599 = extract<31:0>(v6962)
  t600 = (v6964 & 0x1ffffff)
  t601 = (v6977 & 0xf1e256)
  t602 = (v6980 + v6980)
  t603 = (0xf1e256 + extract<31:0>(v6962))
  t604 = (v6997 & 0x1ffffff)
  t605 = -(v6988)
  t606 = extract<31:0>((v6962 + v7015))
  t607 = (v7023 + 0xf1e256)
  t608 = (v7026 & 0x1ffffff)
  t609 = extract<31:0>(v7045)
  t610 = (v7052 & 0x1ffffff)
  t611 = extract<31:0>(v7065)
  t612 = (v7072 & 0x1de54cc)
  t613 = (v7035 - v7006)
  t614 = (v7006 - v6967)
  t615 = ((v7108 + 0xef2a66) + zext<?>(v7102))
  t616 = (v7111 - v7075)
  t617 = (v7122 - extract<31:0>(v7098))
  t618 = (v7131 & 0x1ffffff)
  t619 = extract<63:56>(v7175)
  t620 = extract<55:48>(v7175)
  t621 = extract<47:40>(v7175)
  t622 = extract<39:32>(v7175)
  t623 = extract<31:24>(v7175)
  t624 = extract<23:16>(v7175)
  t625 = extract<15:8>(v7175)
  t626 = extract<31:0>(v7175)
  t627 = (v7193 & 0x1af4)
  t628 = (v7111 & 0x1ffffff)
  t629 = (v7156 - v7204)
  t630 = (v7075 | extract<31:0>(v7098))
  t631 = -(v7229)
  t632 = (v7237 & 0x1ffffff)
  t633 = (extract<31:0>(v7260) & extract<31:0>(v7098))
  t634 = (v7262 | extract<31:0>(v7227))
  t635 = (v7270 | v7196)
  t636 = (v7204 - v7055)
  t637 = extract<31:0>(v7166)
  t638 = (extract<31:0>(v7297) - v7278)
  t639 = (v7305 + 0xd7a)
  t640 = (v7370 & 0x74fdc2)
  t641 = (v7373 + v7373)
  t642 = -(v7381)
  t643 = (v7390 + extract<31:0>(v6962))
  t644 = (v7399 + 0x74fdc2)
  t645 = extract<31:0>((v6962 + v7368))
  t646 = (v7417 & 0x1ffffff)
  t647 = (v7408 & 0x1ffffff)
  t648 = (extract<31:0>(v7065) & 0x153c522)
  t649 = (v7420 - 0x74fdc2)
  t650 = (v7428 - v7420)
  t651 = (extract<31:0>(v7045) + extract<31:0>(v7459))
  t652 = extract<31:0>((v7479 + v7487))
  t653 = (v7489 & 0x1ffffff)
  t654 = (v7489 - v7436)
  t655 = (v7502 - extract<31:0>(v7476))
  t656 = (0x1ffffff & v7511)
  t657 = (extract<31:0>(v7542) & 0x3150)
  t658 = (v7478 & 0x1ffffff)
  t659 = (extract<31:0>(v7566) & extract<31:0>(v7459))
  t660 = (v7494 - 0xa9e291)
  t661 = (extract<31:0>(v7591) | v7568)
  t662 = (v7436 | extract<31:0>(v7476))
  t663 = -(v7601)
  t664 = (v7609 & 0x1ffffff)
  t665 = (extract<31:0>(v7632) & extract<31:0>(v7476))
  t666 = (v7520 - v7494)
  t667 = extract<63:56>(v7659)
  t668 = extract<55:48>(v7659)
  t669 = extract<47:40>(v7659)
  t670 = extract<39:32>(v7659)
  t671 = extract<31:24>(v7659)
  t672 = extract<23:16>(v7659)
  t673 = extract<15:8>(v7659)
  t674 = extract<63:56>(v7672)
  t675 = extract<55:48>(v7672)
  t676 = extract<47:40>(v7672)
  t677 = extract<39:32>(v7672)
  t678 = extract<31:24>(v7672)
  t679 = extract<23:16>(v7672)
  t680 = extract<15:8>(v7672)
  t681 = extract<63:56>(v7685)
  t682 = extract<55:48>(v7685)
  t683 = extract<47:40>(v7685)
  t684 = extract<39:32>(v7685)
  t685 = extract<31:24>(v7685)
  t686 = extract<23:16>(v7685)
  t687 = extract<15:8>(v7685)
  t688 = extract<63:56>(v7698)
  t689 = extract<55:48>(v7698)
  t690 = extract<47:40>(v7698)
  t691 = extract<39:32>(v7698)
  t692 = extract<31:24>(v7698)
  t693 = extract<23:16>(v7698)
  t694 = extract<15:8>(v7698)
  t695 = extract<63:56>(v7711)
  t696 = extract<55:48>(v7711)
  t697 = extract<47:40>(v7711)
  t698 = extract<39:32>(v7711)
  t699 = extract<31:24>(v7711)
  t700 = extract<23:16>(v7711)
  t701 = extract<15:8>(v7711)
  t702 = extract<63:56>(v7724)
  t703 = extract<55:48>(v7724)
  t704 = extract<47:40>(v7724)
  t705 = extract<39:32>(v7724)
  t706 = extract<31:24>(v7724)
  t707 = extract<23:16>(v7724)
  t708 = extract<15:8>(v7724)
  t709 = extract<63:56>(v6917)
  t710 = extract<55:48>(v6917)
  t711 = extract<47:40>(v6917)
  t712 = extract<39:32>(v6917)
  t713 = extract<31:24>(v6917)
  t714 = extract<23:16>(v6917)
  t715 = extract<15:8>(v6917)
  t716 = extract<63:56>(v7748)
  t717 = extract<55:48>(v7748)
  t718 = extract<47:40>(v7748)
  t719 = extract<39:32>(v7748)
  t720 = extract<31:24>(v7748)
  t721 = extract<23:16>(v7748)
  t722 = extract<15:8>(v7748)
  t723 = (extract<31:0>(v7761) | v7634)
  t724 = (v7763 | v7544)
  t725 = (v7593 + extract<31:0>(v7166))
  t726 = (v7779 - v7771)
  t727 = (v7788 + 0x38a8)
  t728 = extract<63:56>(v7910)
  t729 = extract<55:48>(v7910)
  t730 = extract<47:40>(v7910)
  t731 = extract<39:32>(v7910)
  t732 = extract<31:24>(v7910)
  t733 = extract<23:16>(v7910)
  t734 = extract<15:8>(v7910)
  t735 = extract<63:56>(v8236)
  t736 = extract<55:48>(v8236)
  t737 = extract<47:40>(v8236)
  t738 = extract<39:32>(v8236)
  t739 = extract<31:24>(v8236)
  t740 = extract<23:16>(v8236)
  t741 = extract<15:8>(v8236)
  t742 = extract<63:56>(v8244)
  t743 = extract<55:48>(v8244)
  t744 = extract<47:40>(v8244)
  t745 = extract<39:32>(v8244)
  t746 = extract<31:24>(v8244)
  t747 = extract<23:16>(v8244)
  t748 = extract<15:8>(v8244)
  t749 = extract<63:56>(v8276)
  t750 = extract<55:48>(v8276)
  t751 = extract<47:40>(v8276)
  t752 = extract<39:32>(v8276)
  t753 = extract<31:24>(v8276)
  t754 = extract<23:16>(v8276)
  t755 = extract<15:8>(v8276)
  t756 = extract<63:56>(v8274)
  t757 = extract<55:48>(v8274)
  t758 = extract<47:40>(v8274)
  t759 = extract<39:32>(v8274)
  t760 = extract<31:24>(v8274)
  t761 = extract<23:16>(v8274)
  t762 = extract<15:8>(v8274)
  t763 = extract<7:0>(v8422)
  t764 = (0x2 * extract<7:0>(v8422))
  t765 = (0x3 * extract<7:0>(v8422))
  t766 = (0x4 * extract<7:0>(v8422))
  t767 = (0x5 * extract<7:0>(v8422))
  t768 = (0x6 * extract<7:0>(v8422))
  t769 = (0x7 * extract<7:0>(v8422))
  t770 = (0x8 * extract<7:0>(v8422))
  t771 = (0x9 * extract<7:0>(v8422))
  t772 = (0xa * extract<7:0>(v8422))
  t773 = (0xb * extract<7:0>(v8422))
  t774 = (0xc * extract<7:0>(v8422))
  t775 = (0xd * extract<7:0>(v8422))
  t776 = (0xe * extract<7:0>(v8422))
  t777 = (0xf * extract<7:0>(v8422))
  t778 = (0x10 * extract<7:0>(v8422))
  t779 = (0x11 * extract<7:0>(v8422))
  t780 = (0x12 * extract<7:0>(v8422))
  t781 = (0x13 * extract<7:0>(v8422))
  t782 = (0x14 * extract<7:0>(v8422))
  t783 = (0x15 * extract<7:0>(v8422))
  t784 = (0x16 * extract<7:0>(v8422))
  t785 = (0x17 * extract<7:0>(v8422))
  t786 = (0x18 * extract<7:0>(v8422))
  t787 = (0x19 * extract<7:0>(v8422))
  t788 = (0x1a * extract<7:0>(v8422))
  t789 = (0x1b * extract<7:0>(v8422))
  t790 = (0x1c * extract<7:0>(v8422))
  t791 = (0x1d * extract<7:0>(v8422))
  t792 = (0x1e * extract<7:0>(v8422))
  t793 = (0x1f * extract<7:0>(v8422))
  t794 = (0x20 * extract<7:0>(v8422))
  t795 = (0x21 * extract<7:0>(v8422))
  t796 = (0x22 * extract<7:0>(v8422))
  t797 = (0x23 * extract<7:0>(v8422))
  t798 = (0x24 * extract<7:0>(v8422))
  t799 = (0x25 * extract<7:0>(v8422))
  t800 = (0x26 * extract<7:0>(v8422))
  t801 = (0x27 * extract<7:0>(v8422))
  t802 = (0x28 * extract<7:0>(v8422))
  t803 = (0x29 * extract<7:0>(v8422))
  t804 = (0x2a * extract<7:0>(v8422))
  t805 = (0x2b * extract<7:0>(v8422))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b7caf7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141404bdc: mov rbp, rsp
    rbp = v2770;

    // 0x141404be6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141404c22: add rax, rdx
    rax = v2823;

    // 0x141404c4c: mov rsi, rax
    rsi = v2833;

    // 0x141404c53: mov rcx, rax
    rcx = v2833;

    // 0x141404c95: mov r8, rax
    r8 = v2833;

    // 0x141404c9c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141404d35: mov r9, r12
    r9 = v2673;

    // 0x141404d3f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141404d82: mov rcx, r11
    rcx = v3292;

    // 0x141404d88: mov rsi, rcx
    rsi = v3305;

    // 0x141404dab: add rdx, rdi
    rdx = v3348;

    // 0x141404dbb: mov rbx, qword ptr [r9 + 0xc0]
    rbx = v2390;

    // 0x141404dc5: mov r9, r11
    r9 = v3292;

    // 0x141404dd8: mov r9, rbx
    r9 = v3373;

    // 0x141404de5: mov r10, rax
    r10 = v3255;

    // 0x141404df6: add rdi, r8
    rdi = v3375;

    // 0x141404e26: imul rsi, r12
    rsi = v3477;

    // 0x141404e3e: add r9, rsi
    r9 = v3502;

    // 0x141404e55: mov r14, r8
    r14 = v3553;

    // 0x141404e86: imul r10, r12
    r10 = v3596;

    // 0x141404eb9: sub rcx, r8
    rcx = v3669;

    // 0x141404ecc: add r10, r8
    r10 = v3695;

    // 0x141404ed3: add r10, rsi
    r10 = v3703;

    // 0x141404f0b: imul rsi, r12
    rsi = v3773;

    // 0x141404f42: mov r14, rsi
    r14 = v3838;

    // 0x141404f49: mov r15, qword ptr [rbp - 0x98]
    r15 = v2673;

    // 0x141404f50: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x141404f61: mov r10, rcx
    r10 = v3854;

    // 0x141404f64: mov rbx, rcx
    rbx = v3854;

    // 0x141404f67: xor r10, r8
    r10 = t1;

    // 0x141404f6a: imul r10, r8
    r10 = t2;

    // 0x141404f6e: mov rcx, r10
    rcx = v3869;

    // 0x141404f71: shr rcx, 0x3c
    rcx = t3;

    // 0x141404f75: mov rsi, r10
    rsi = v3869;

    // 0x141404f78: shr rsi, 0x20
    rsi = t4;

    // 0x141404f7c: shr rsi, cl
    rsi = t5;

    // 0x141404f7f: add r14, rax
    r14 = v3846;

    // 0x141404f89: xor rsi, r10
    rsi = t6;

    // 0x141404f8c: imul rsi, r8
    rsi = t7;

    // 0x141404f9a: mov r8, rbx
    r8 = v3860;

    // 0x141404f9d: xor r8, rax
    r8 = t8;

    // 0x141404fa0: imul r8, rax
    r8 = t9;

    // 0x141404fa4: mov rcx, r8
    rcx = v3939;

    // 0x141404fa7: shr rcx, 0x3c
    rcx = t10;

    // 0x141404fab: mov r10, r8
    r10 = v3939;

    // 0x141404fae: shr r10, 0x20
    r10 = t11;

    // 0x141404fb2: shr r10, cl
    r10 = t12;

    // 0x141404fb5: xor r10, r8
    r10 = t13;

    // 0x141404fb8: imul r10, rax
    r10 = t14;

    // 0x141404fbc: xor r10, rsi
    r10 = t15;

    // 0x141404fc9: add rax, r10
    rax = t16;

    // 0x141404fd6: mov r14, rbx
    r14 = v3860;

    // 0x141404fd9: xor r14, r10
    r14 = t17;

    // 0x141404fdc: imul r14, r10
    r14 = t18;

    // 0x141404fe0: mov rcx, r14
    rcx = v4007;

    // 0x141404fe3: shr rcx, 0x3c
    rcx = t19;

    // 0x141404fe7: mov r8, r14
    r8 = v4007;

    // 0x141404fea: shr r8, 0x20
    r8 = t20;

    // 0x141404fee: shr r8, cl
    r8 = t21;

    // 0x141404ff1: xor r8, r14
    r8 = t22;

    // 0x141404ff4: imul r8, r10
    r8 = t23;

    // 0x141404ff8: xor r8, rsi
    r8 = t24;

    // 0x141405005: mov r14, rbx
    r14 = v3860;

    // 0x141405008: xor r14, r10
    r14 = t25;

    // 0x14140500b: imul r14, r10
    r14 = t26;

    // 0x14140500f: mov rcx, r14
    rcx = v4065;

    // 0x141405012: shr rcx, 0x3c
    rcx = t27;

    // 0x141405016: mov r12, r14
    r12 = v4065;

    // 0x141405019: shr r12, 0x20
    r12 = t28;

    // 0x14140501d: shr r12, cl
    r12 = t29;

    // 0x14140502a: xor rcx, r8
    rcx = t30;

    // 0x14140502d: xor r12, r14
    r12 = t31;

    // 0x141405030: imul r12, r10
    r12 = t32;

    // 0x141405034: xor r12, rsi
    r12 = t33;

    // 0x141405041: xor r8, r12
    r8 = t34;

    // 0x14140505e: or r8, rcx
    r8 = t35;

    // 0x141405061: sete r12b
    r12 = t36;

    // 0x14140506f: mov r10, rbx
    r10 = v3860;

    // 0x141405072: xor r10, r8
    r10 = t37;

    // 0x141405075: imul r10, r8
    r10 = t38;

    // 0x141405079: mov rcx, r10
    rcx = v4190;

    // 0x14140507c: shr rcx, 0x3c
    rcx = t39;

    // 0x141405080: mov r14, r10
    r14 = v4190;

    // 0x141405083: shr r14, 0x20
    r14 = t40;

    // 0x141405087: shr r14, cl
    r14 = t41;

    // 0x14140508a: xor r14, r10
    r14 = t42;

    // 0x14140508d: imul r14, r8
    r14 = t43;

    // 0x141405091: xor r14, rsi
    r14 = t44;

    // 0x1414050a1: mov rcx, r15
    rcx = v3852;

    // 0x1414050a4: mov rsi, qword ptr [r15]
    rsi = v2710;

    // 0x1414050ae: mov rsi, qword ptr [r15 + 8]
    rsi = v2048;

    // 0x1414050b6: mov rsi, qword ptr [r15 + 0x30]
    rsi = v2050;

    // 0x1414050c6: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2054;

    // 0x1414050d1: mov rsi, qword ptr [r15 + 0xe8]
    rsi = v2051;

    // 0x1414050dc: mov rsi, qword ptr [r15 + 0xf8]
    rsi = v2053;

    // 0x1414050ea: mov rsi, qword ptr [r15 + 0x100]
    rsi = v2055;

    // 0x1414050f5: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x1414050fc: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x14140510a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3205;

    // 0x141405148: sete cl
    rcx = t45;

    // 0x14140514b: and ecx, r12d
    rcx = t46;

    // 0x14140514e: mov r10, rcx
    r10 = v4418;

    // 0x141405162: mov r8, rbx
    r8 = v3860;

    // 0x141405165: xor r8, rsi
    r8 = t47;

    // 0x141405168: imul r8, rsi
    r8 = t48;

    // 0x14140516c: mov rcx, r8
    rcx = v4449;

    // 0x14140516f: shr rcx, 0x3c
    rcx = t49;

    // 0x141405173: mov rdx, r8
    rdx = v4449;

    // 0x141405176: shr rdx, 0x20
    rdx = t50;

    // 0x14140517a: shr rdx, cl
    rdx = t51;

    // 0x141405187: mov r12, rbx
    r12 = v3860;

    // 0x14140518a: xor r12, r11
    r12 = t52;

    // 0x14140518d: imul r12, r11
    r12 = t53;

    // 0x141405191: mov rcx, r12
    rcx = v4489;

    // 0x141405194: shr rcx, 0x3c
    rcx = t54;

    // 0x141405198: mov rdi, r12
    rdi = v4489;

    // 0x14140519b: shr rdi, 0x20
    rdi = t55;

    // 0x14140519f: shr rdi, cl
    rdi = t56;

    // 0x1414051a2: xor rdx, r8
    rdx = t57;

    // 0x1414051a5: imul rdx, rsi
    rdx = t58;

    // 0x1414051a9: xor rdi, r12
    rdi = t59;

    // 0x1414051ac: imul rdi, r11
    rdi = t60;

    // 0x1414051b0: xor rdx, rdi
    rdx = t61;

    // 0x1414051bd: xor rcx, rdx
    rcx = t62;

    // 0x1414051c0: mov r14, rcx
    r14 = v4549;

    // 0x1414051d1: mov rsi, rbx
    rsi = v3860;

    // 0x1414051d4: xor rsi, rdx
    rsi = t63;

    // 0x1414051d7: imul rsi, rdx
    rsi = t64;

    // 0x1414051db: mov rcx, rsi
    rcx = v4580;

    // 0x1414051de: shr rcx, 0x3c
    rcx = t65;

    // 0x1414051e2: mov r8, rsi
    r8 = v4580;

    // 0x1414051e5: shr r8, 0x20
    r8 = t66;

    // 0x1414051e9: shr r8, cl
    r8 = t67;

    // 0x1414051ec: xor r8, rsi
    r8 = t68;

    // 0x1414051ef: imul r8, rdx
    r8 = t69;

    // 0x1414051f3: xor r8, rdi
    r8 = t70;

    // 0x141405200: xor rcx, r8
    rcx = t71;

    // 0x141405203: mov r12, rcx
    r12 = v4629;

    // 0x141405217: mov rsi, rbx
    rsi = v3860;

    // 0x141405221: xor rsi, rdx
    rsi = t72;

    // 0x141405224: imul rsi, rdx
    rsi = t73;

    // 0x141405228: mov rcx, rsi
    rcx = v4671;

    // 0x14140522b: shr rcx, 0x3c
    rcx = t74;

    // 0x14140522f: mov r8, rsi
    r8 = v4671;

    // 0x141405232: shr r8, 0x20
    r8 = t75;

    // 0x141405236: shr r8, cl
    r8 = t76;

    // 0x141405239: xor r8, rsi
    r8 = t77;

    // 0x14140523c: imul r8, rdx
    r8 = t78;

    // 0x141405240: xor r8, rdi
    r8 = t79;

    // 0x14140524d: xor rcx, r8
    rcx = t80;

    // 0x141405250: mov r8, rcx
    r8 = v4720;

    // 0x14140525a: imul rax, r10
    rax = t81;

    // 0x14140525e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3024;

    // 0x141405265: mov r13, qword ptr [rbp - 0x20]
    r13 = v3274;

    // 0x14140527d: sub rdx, rax
    rdx = t82;

    // 0x141405280: imul rdx, rcx
    rdx = v4770;

    // 0x141405284: mov rcx, r12
    rcx = v4636;

    // 0x141405287: or rcx, r14
    rcx = t83;

    // 0x14140528c: or rcx, r8
    rcx = t84;

    // 0x14140528f: sete sil
    rsi = t85;

    // 0x141405293: mov r10, rsi
    r10 = v4805;

    // 0x1414052a0: mov r8, rbx
    r8 = v3860;

    // 0x1414052a3: xor r8, rsi
    r8 = t86;

    // 0x1414052a6: imul r8, rsi
    r8 = t87;

    // 0x1414052aa: mov rcx, r8
    rcx = v4820;

    // 0x1414052ad: shr rcx, 0x3c
    rcx = t88;

    // 0x1414052b1: mov r12, r8
    r12 = v4820;

    // 0x1414052b4: shr r12, 0x20
    r12 = t89;

    // 0x1414052b8: shr r12, cl
    r12 = t90;

    // 0x1414052bb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4132;

    // 0x1414052c3: and r10d, r13d
    r10 = t91;

    // 0x1414052ca: xor r12, r8
    r12 = t92;

    // 0x1414052cd: imul r12, rsi
    r12 = t93;

    // 0x1414052d1: xor r12, rdi
    r12 = t94;

    // 0x1414052d4: add rdx, rax
    rdx = t95;

    // 0x1414052d7: sub r12, rdx
    r12 = t96;

    // 0x1414052e4: add rdi, r12
    rdi = t97;

    // 0x1414052e7: imul rdi, r10
    rdi = t98;

    // 0x1414052eb: add rdi, rdx
    rdi = t99;

    // 0x1414052f8: mov r10, rcx
    r10 = v4851;

    // 0x1414052fb: mov rsi, rcx
    rsi = v4851;

    // 0x1414052fe: xor rsi, rdx
    rsi = v4928;

    // 0x141405305: mov rcx, rsi
    rcx = v4941;

    // 0x14140530c: mov rax, rsi
    rax = v4941;

    // 0x141405323: mov r9, r10
    r9 = v4930;

    // 0x141405326: xor r9, r8
    r9 = v4977;

    // 0x14140532d: mov rcx, r9
    rcx = v4988;

    // 0x141405334: mov rsi, r9
    rsi = v4988;

    // 0x141405356: mov r8, r10
    r8 = v4930;

    // 0x141405359: xor r8, rdx
    r8 = v5039;

    // 0x141405360: mov rcx, r8
    rcx = v5050;

    // 0x141405367: mov r9, r8
    r9 = v5050;

    // 0x141405398: mov r12, r11
    r12 = v4744;

    // 0x14140539b: mov r8, qword ptr [rbp - 0x10]
    r8 = v3240;

    // 0x1414053ac: sub r11, rdi
    r11 = t100;

    // 0x1414053d0: mov r9, r10
    r9 = v4930;

    // 0x1414053d3: mov r8, r10
    r8 = v4930;

    // 0x1414053da: xor r9, rsi
    r9 = v5171;

    // 0x1414053e1: mov rcx, r9
    rcx = v5195;

    // 0x1414053e8: mov rbx, r9
    rbx = v5195;

    // 0x14140540f: mov r10, rsi
    r10 = v5259;

    // 0x14140541c: mov r9, r8
    r9 = v5175;

    // 0x14140541f: xor r9, rsi
    r9 = v5263;

    // 0x141405426: mov rcx, r9
    rcx = v5274;

    // 0x14140542d: mov rbx, r9
    rbx = v5274;

    // 0x141405452: mov rax, rbx
    rax = v5334;

    // 0x141405455: sub rax, rdi
    rax = t101;

    // 0x141405458: sub rax, r11
    rax = v5354;

    // 0x141405465: mov r9, r15
    r9 = v4353;

    // 0x141405468: xor r9, rdx
    r9 = t102;

    // 0x14140546b: imul r9, rdx
    r9 = t103;

    // 0x14140546f: mov rcx, r9
    rcx = v5381;

    // 0x141405472: shr rcx, 0x3c
    rcx = t104;

    // 0x141405476: mov r13, r9
    r13 = v5381;

    // 0x141405479: shr r13, 0x20
    r13 = t105;

    // 0x14140547d: shr r13, cl
    r13 = t106;

    // 0x14140548a: add rsi, rax
    rsi = t107;

    // 0x14140548d: xor r13, r9
    r13 = t108;

    // 0x141405490: imul r13, rdx
    r13 = t109;

    // 0x14140549e: mov rdx, r15
    rdx = v4353;

    // 0x1414054a1: xor rdx, rax
    rdx = t110;

    // 0x1414054a4: imul rdx, rax
    rdx = t111;

    // 0x1414054a8: mov rcx, rdx
    rcx = v5442;

    // 0x1414054ab: shr rcx, 0x3c
    rcx = t112;

    // 0x1414054af: mov rbx, rdx
    rbx = v5442;

    // 0x1414054b2: shr rbx, 0x20
    rbx = t113;

    // 0x1414054b6: shr rbx, cl
    rbx = t114;

    // 0x1414054b9: xor rbx, rdx
    rbx = t115;

    // 0x1414054bc: imul rbx, rax
    rbx = t116;

    // 0x1414054c0: xor rbx, r13
    rbx = t117;

    // 0x1414054cd: xor r9, rbx
    r9 = t118;

    // 0x1414054da: mov rdx, r15
    rdx = v4353;

    // 0x1414054dd: xor rdx, rax
    rdx = t119;

    // 0x1414054e0: imul rdx, rax
    rdx = t120;

    // 0x1414054e4: mov rcx, rdx
    rcx = v5509;

    // 0x1414054e7: shr rcx, 0x3c
    rcx = t121;

    // 0x1414054eb: mov rbx, rdx
    rbx = v5509;

    // 0x1414054ee: shr rbx, 0x20
    rbx = t122;

    // 0x1414054f2: shr rbx, cl
    rbx = t123;

    // 0x1414054f5: xor rbx, rdx
    rbx = t124;

    // 0x1414054f8: imul rbx, rax
    rbx = t125;

    // 0x1414054fc: xor rbx, r13
    rbx = t126;

    // 0x141405509: xor rcx, rbx
    rcx = t127;

    // 0x141405513: mov r8, qword ptr [rbp - 8]
    r8 = v3553;

    // 0x14140551e: add rax, rdi
    rax = v4920;

    // 0x14140552b: sub rdx, rax
    rdx = t128;

    // 0x14140553a: or rcx, r9
    rcx = t129;

    // 0x14140553d: sete bl
    rbx = t130;

    // 0x14140554a: mov r14, r15
    r14 = v4353;

    // 0x14140554d: xor r14, r9
    r14 = t131;

    // 0x141405550: imul r14, r9
    r14 = t132;

    // 0x141405554: mov rcx, r14
    rcx = v5637;

    // 0x141405557: shr rcx, 0x3c
    rcx = t133;

    // 0x14140555b: mov r10, r14
    r10 = v5637;

    // 0x14140555e: shr r10, 0x20
    r10 = t134;

    // 0x141405562: shr r10, cl
    r10 = t135;

    // 0x141405568: xor r10, r14
    r10 = t136;

    // 0x14140556b: imul r10, r9
    r10 = t137;

    // 0x14140556f: xor r10, r13
    r10 = t138;

    // 0x141405582: sete r8b
    r8 = t139;

    // 0x141405590: mov r10, r15
    r10 = v4353;

    // 0x141405593: xor r10, r9
    r10 = t140;

    // 0x141405596: imul r10, r9
    r10 = t141;

    // 0x14140559a: mov rcx, r10
    rcx = v5721;

    // 0x14140559d: shr rcx, 0x3c
    rcx = t142;

    // 0x1414055a1: mov r14, r10
    r14 = v5721;

    // 0x1414055a4: shr r14, 0x20
    r14 = t143;

    // 0x1414055a8: shr r14, cl
    r14 = t144;

    // 0x1414055b1: xor r14, r10
    r14 = t145;

    // 0x1414055b4: imul r14, r9
    r14 = t146;

    // 0x1414055b8: xor r14, r13
    r14 = t147;

    // 0x1414055bb: sub r14, rdi
    r14 = t148;

    // 0x1414055be: sub r14, r11
    r14 = v5777;

    // 0x1414055c1: sub r14, rsi
    r14 = v5785;

    // 0x1414055c4: sub r14, rdx
    r14 = v5793;

    // 0x1414055d1: add rcx, r14
    rcx = t149;

    // 0x1414055d4: add rax, qword ptr [rbp - 0xa0]
    rax = t150;

    // 0x1414055db: add rax, rdx
    rax = v5819;

    // 0x1414055e8: add rdx, rax
    rdx = t151;

    // 0x1414055ef: add rdx, rcx
    rdx = v5837;

    // 0x14140560b: mov r14, r12
    r14 = v5117;

    // 0x141405614: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4400;

    // 0x14140561b: mov rax, rbx
    rax = v5904;

    // 0x141405621: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4301;

    // 0x141405628: and edx, r10d
    rdx = t152;

    // 0x14140562b: sub rax, rdx
    rax = t153;

    // 0x14140562e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4854;

    // 0x141405632: or rcx, qword ptr [rbp - 0x90]
    rcx = t154;

    // 0x141405639: imul rax, rcx
    rax = t155;

    // 0x14140563d: mov r11, rcx
    r11 = v5935;

    // 0x141405640: add rax, rdx
    rax = t156;

    // 0x141405643: mov r12, qword ptr [rbp - 0x10]
    r12 = v5305;

    // 0x141405647: mov rdx, r12
    rdx = v5956;

    // 0x14140564a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5138;

    // 0x141405651: or rdx, rdi
    rdx = v5960;

    // 0x141405658: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4930;

    // 0x14140565c: sub rcx, rax
    rcx = t157;

    // 0x14140566d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4262;

    // 0x141405671: imul rdx, rsi
    rdx = t158;

    // 0x141405675: sub rdx, rax
    rdx = t159;

    // 0x141405678: sub rsi, rax
    rsi = t160;

    // 0x14140567b: add rax, rcx
    rax = v5948;

    // 0x14140567e: sub rdx, rcx
    rdx = v6002;

    // 0x141405681: sub rsi, rcx
    rsi = v6010;

    // 0x141405684: mov r9, qword ptr [rbp - 0x80]
    r9 = v5600;

    // 0x14140568c: add rax, rdx
    rax = v6018;

    // 0x14140568f: sub rsi, rdx
    rsi = v6034;

    // 0x14140569d: add rsi, rax
    rsi = v6048;

    // 0x1414056a7: mov r13, r14
    r13 = v5887;

    // 0x1414056b0: mov rax, r10
    rax = v5915;

    // 0x1414056b3: shr rax, cl
    rax = t161;

    // 0x1414056b6: sub r15, rax
    r15 = t162;

    // 0x1414056b9: imul r15, r11
    r15 = t163;

    // 0x1414056bd: mov r14, r11
    r14 = v5946;

    // 0x1414056c4: or r8, r9
    r8 = v6042;

    // 0x1414056ce: mov r11, r8
    r11 = v6151;

    // 0x1414056d1: or r11, rdi
    r11 = v5960;

    // 0x1414056d4: mov rcx, r11
    rcx = v6171;

    // 0x1414056d7: or rcx, r12
    rcx = v5956;

    // 0x1414056da: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4275;

    // 0x1414056de: sub rdx, rax
    rdx = t164;

    // 0x1414056e1: sub rdx, r15
    rdx = t165;

    // 0x1414056e4: add r15, rax
    r15 = t166;

    // 0x1414056eb: add rdx, r15
    rdx = v6205;

    // 0x1414056f2: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4720;

    // 0x1414056f9: or rsi, qword ptr [rbp - 0xb8]
    rsi = t167;

    // 0x141405705: mov r8, qword ptr [rbp - 0x50]
    r8 = v4288;

    // 0x141405709: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4385;

    // 0x141405710: sub r8, r9
    r8 = v6249;

    // 0x14140571a: or rsi, qword ptr [rbp - 0x30]
    rsi = t168;

    // 0x14140571e: setne sil
    rsi = t169;

    // 0x141405722: or sil, dil
    rsi = t169;

    // 0x141405725: and sil, dl
    rsi = t170;

    // 0x141405728: movzx edx, sil
    rdx = t171;

    // 0x14140572c: or rdx, rcx
    rdx = v6295;

    // 0x141405733: mov rcx, r8
    rcx = v6253;

    // 0x141405736: imul rcx, rdx
    rcx = t172;

    // 0x14140573a: add rcx, r9
    rcx = v6317;

    // 0x141405741: mov rcx, r10
    rcx = v5915;

    // 0x141405744: sub rcx, rax
    rcx = t173;

    // 0x141405747: or r11, r14
    r11 = v6138;

    // 0x14140574a: or r11, r12
    r11 = v6350;

    // 0x14140574d: imul r11, rcx
    r11 = t174;

    // 0x141405751: add r11, rax
    r11 = t175;

    // 0x14140575a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4327;

    // 0x141405761: or ecx, edi
    rcx = t176;

    // 0x141405763: lea eax, [rbx + rdi]
    rax = t177;

    // 0x141405766: mov r10d, eax
    r10 = t177;

    // 0x14140576b: mov ecx, edi
    rcx = t178;

    // 0x141405772: and ecx, edx
    rcx = t179;

    // 0x141405774: and r10d, edx
    r10 = t180;

    // 0x14140577f: mov r11, rbx
    r11 = v5904;

    // 0x141405786: mov rdx, rdi
    rdx = v6389;

    // 0x141405789: shr rdx, 0x18
    rdx = t181;

    // 0x14140578d: mov esi, edx
    rsi = t182;

    // 0x14140578f: and esi, r9d
    rsi = t183;

    // 0x141405792: lea r14d, [r11 + rdx]
    r14 = t184;

    // 0x141405796: or edx, r11d
    rdx = t185;

    // 0x1414057a9: seta r8b
    r8 = t186;

    // 0x1414057ad: add r14d, r13d
    r14 = t184;

    // 0x1414057b0: mov r10d, r14d
    r10 = t184;

    // 0x1414057b3: and r10d, r9d
    r10 = t187;

    // 0x1414057b9: sub r14d, r8d
    r14 = t188;

    // 0x1414057bc: and r9d, r14d
    r9 = t189;

    // 0x1414057bf: shl r14, 0x18
    r14 = t190;

    // 0x1414057c3: or rax, r14
    rax = v6559;

    // 0x1414057ca: shr rdi, 0x30
    rdi = t191;

    // 0x1414057d0: or ecx, edi
    rcx = t192;

    // 0x1414057e6: mov r15, qword ptr [rbp - 0x110]
    r15 = v3715;

    // 0x1414057ed: mov r12, qword ptr [rbp - 0x108]
    r12 = v3898;

    // 0x141405814: seta r11b
    r11 = t193;

    // 0x141405818: add edx, r8d
    rdx = t194;

    // 0x14140581b: neg edx
    rdx = t195;

    // 0x141405826: sete r10b
    r10 = t196;

    // 0x14140582a: and r10d, r8d
    r10 = t197;

    // 0x14140582d: or r10d, r11d
    r10 = t198;

    // 0x141405830: add r10d, ecx
    r10 = t199;

    // 0x141405833: imul r10d, dword ptr [rbp - 0x64]
    r10 = t200;

    // 0x141405838: add ebx, edi
    rbx = t201;

    // 0x14140583a: add ebx, esi
    rbx = t201;

    // 0x14140583c: add ebx, r10d
    rbx = t202;

    // 0x141405849: and rax, rcx
    rax = t203;

    // 0x14140584c: shl rbx, 0x30
    rbx = t204;

    // 0x141405850: or rax, rbx
    rax = t205;

    // 0x141405853: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4314;

    // 0x141405857: sub rcx, rax
    rcx = t206;

    // 0x14140585a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6297;

    // 0x14140585e: imul rcx, rsi
    rcx = t207;

    // 0x141405862: add rcx, rax
    rcx = t208;

    // 0x141405877: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2792;

    // 0x14140587e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3205;

    // 0x141405882: sub rdx, rcx
    rdx = v6845;

    // 0x141405885: imul rdx, qword ptr [rbp - 0x78]
    rdx = t209;

    // 0x14140588a: sub rax, rcx
    rax = v6836;

    // 0x14140588d: sub rax, rdx
    rax = t210;

    // 0x14140589a: add r9, rax
    r9 = t211;

    // 0x1414058a2: add r9, rdx
    r9 = v6855;

    // 0x1414058a5: add rcx, r9
    rcx = v6889;

    // 0x1414058a8: neg r9
    r9 = t212;

    // 0x1414058b3: add r9, rcx
    r9 = v6897;

    // 0x1414058b6: mov rax, qword ptr [rbp - 0x60]
    rax = v4340;

    // 0x1414058ba: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4370;

    // 0x1414058c1: sub rax, rcx
    rax = v6925;

    // 0x1414058c4: imul rax, rsi
    rax = t213;

    // 0x1414058c8: add rax, rcx
    rax = v6937;

    // 0x1414058d5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3860;

    // 0x1414058dc: mov edi, r15d
    rdi = t214;

    // 0x1414058df: and edi, r11d
    rdi = t215;

    // 0x1414058e8: mov eax, r15d
    rax = t216;

    // 0x1414058eb: and eax, r10d
    rax = t217;

    // 0x1414058ee: add eax, eax
    rax = t218;

    // 0x1414058f0: add r10d, r15d
    r10 = t219;

    // 0x1414058f3: and r10d, r11d
    r10 = t220;

    // 0x1414058f6: neg eax
    rax = t221;

    // 0x1414058f8: lea ecx, [r15 + rax]
    rcx = t222;

    // 0x1414058fc: add ecx, 0xf1e256
    rcx = t223;

    // 0x141405902: and ecx, r11d
    rcx = t224;

    // 0x141405905: mov rbx, r15
    rbx = v6962;

    // 0x141405908: shr rbx, 0x19
    rbx = t225;

    // 0x14140590c: mov r12d, ebx
    r12 = t226;

    // 0x14140590f: and r12d, r11d
    r12 = t227;

    // 0x141405912: mov r8, r15
    r8 = v6962;

    // 0x141405915: shr r8, 0x18
    r8 = t228;

    // 0x141405919: mov eax, r8d
    rax = t229;

    // 0x14140591c: and eax, 0x1de54cc
    rax = t230;

    // 0x141405927: seta r13b
    r13 = t231;

    // 0x14140592e: mov r14d, ebx
    r14 = t232;

    // 0x141405931: adc r14d, 0xef2a66
    r14 = t233;

    // 0x141405938: mov edi, r14d
    rdi = t233;

    // 0x14140593b: sub edi, eax
    rdi = t234;

    // 0x14140593d: sub edi, r13d
    rdi = t235;

    // 0x141405940: mov esi, edi
    rsi = t235;

    // 0x141405942: shl rdi, 0x19
    rdi = t236;

    // 0x141405946: or rcx, rdi
    rcx = t237;

    // 0x141405949: and esi, r11d
    rsi = t238;

    // 0x14140594c: mov r10, r15
    r10 = v6962;

    // 0x14140594f: shr r10, 0x32
    r10 = t239;

    // 0x141405953: mov rdx, r15
    rdx = v6962;

    // 0x141405956: shr rdx, 0x31
    rdx = t240;

    // 0x14140595e: mov edi, edx
    rdi = t241;

    // 0x141405960: and edi, 0x1af4
    rdi = t242;

    // 0x141405966: and r14d, r11d
    r14 = t243;

    // 0x14140596e: seta dl
    rdx = t244;

    // 0x141405971: or eax, r13d
    rax = t245;

    // 0x141405974: neg eax
    rax = t246;

    // 0x14140597d: sete sil
    rsi = t247;

    // 0x141405981: and esi, r13d
    rsi = t248;

    // 0x141405984: or esi, edx
    rsi = t249;

    // 0x141405986: or esi, edi
    rsi = t250;

    // 0x14140598b: mov eax, r10d
    rax = t251;

    // 0x14140598e: adc ax, 0
    rax = t252;

    // 0x141405992: sub eax, esi
    rax = t253;

    // 0x141405994: add eax, 0xd7a
    rax = t254;

    // 0x141405999: shl rax, 0x32
    rax = t255;

    // 0x1414059a7: and rcx, r13
    rcx = t256;

    // 0x1414059aa: or rcx, rax
    rcx = t257;

    // 0x1414059ad: mov r12, qword ptr [rbp - 0x18]
    r12 = v4930;

    // 0x1414059b1: sub r12, rcx
    r12 = t258;

    // 0x1414059b4: imul r12, qword ptr [rbp - 0x78]
    r12 = t259;

    // 0x1414059b9: add r12, rcx
    r12 = t260;

    // 0x1414059c1: mov eax, r15d
    rax = t261;

    // 0x1414059c4: and eax, ecx
    rax = t262;

    // 0x1414059c6: add eax, eax
    rax = t263;

    // 0x1414059c8: neg eax
    rax = t264;

    // 0x1414059ca: add eax, r15d
    rax = t265;

    // 0x1414059cd: add eax, 0x74fdc2
    rax = t266;

    // 0x1414059d2: lea edx, [r15 + rcx]
    rdx = t267;

    // 0x1414059d6: and edx, r11d
    rdx = t268;

    // 0x1414059d9: and eax, r11d
    rax = t269;

    // 0x1414059dc: and r8d, 0x153c522
    r8 = t270;

    // 0x1414059e8: setb r14b
    r14 = t271;

    // 0x1414059f0: seta dil
    rdi = t272;

    // 0x1414059f4: add ebx, r14d
    rbx = t273;

    // 0x1414059fc: lea esi, [rbx + rdx]
    rsi = t274;

    // 0x1414059ff: mov ecx, esi
    rcx = t274;

    // 0x141405a01: and ecx, r11d
    rcx = t275;

    // 0x141405a04: sub esi, r8d
    rsi = t276;

    // 0x141405a07: sub esi, edi
    rsi = t277;

    // 0x141405a09: and r11d, esi
    r11 = t278;

    // 0x141405a0c: shl rsi, 0x19
    rsi = t279;

    // 0x141405a10: or rax, rsi
    rax = t280;

    // 0x141405a13: mov r15, qword ptr [rbp - 0x28]
    r15 = v7175;

    // 0x141405a17: and r15d, 0x3150
    r15 = t281;

    // 0x141405a26: sete sil
    rsi = t282;

    // 0x141405a2a: and esi, r14d
    rsi = t283;

    // 0x141405a31: setb bl
    rbx = t284;

    // 0x141405a34: or ebx, esi
    rbx = t285;

    // 0x141405a36: or r8d, edi
    r8 = t286;

    // 0x141405a39: neg r8d
    r8 = t287;

    // 0x141405a45: sete dl
    rdx = t288;

    // 0x141405a48: and edx, edi
    rdx = t289;

    // 0x141405a4f: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x141405a56: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5849;

    // 0x141405a60: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6079;

    // 0x141405a68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6217;

    // 0x141405a70: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6321;

    // 0x141405a78: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6368;

    // 0x141405a80: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6815;

    // 0x141405a92: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6941;

    // 0x141405a9d: seta sil
    rsi = t290;

    // 0x141405aa1: or esi, edx
    rsi = t291;

    // 0x141405aa3: or esi, r15d
    rsi = t292;

    // 0x141405aa6: add ebx, r10d
    rbx = t293;

    // 0x141405aa9: sub ebx, esi
    rbx = t294;

    // 0x141405aab: and rax, r13
    rax = t295;

    // 0x141405aae: add ebx, 0x38a8
    rbx = t296;

    // 0x141405ab4: shl rbx, 0x32
    rbx = t297;

    // 0x141405ab8: sub rax, r12
    rax = t298;

    // 0x141405abb: add rax, rbx
    rax = t299;

    // 0x141405acd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4355;

    // 0x141405ad4: imul rcx, rsi
    rcx = t300;

    // 0x141405ad8: sub rcx, r12
    rcx = t301;

    // 0x141405adb: sub rsi, r12
    rsi = t302;

    // 0x141405ade: lea rdx, [r12 + rax]
    rdx = v7360;

    // 0x141405ae2: sub rcx, rax
    rcx = v7848;

    // 0x141405ae5: sub rsi, rax
    rsi = v7856;

    // 0x141405ae8: mov r10, qword ptr [rbp - 0x80]
    r10 = v5600;

    // 0x141405af0: add rdx, rcx
    rdx = v7864;

    // 0x141405af3: sub rsi, rcx
    rsi = v7874;

    // 0x141405af6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5752;

    // 0x141405b01: add rsi, rdx
    rsi = v7888;

    // 0x141405b15: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5334;

    // 0x141405b26: mov rdx, rcx
    rdx = v7941;

    // 0x141405b3a: add rcx, rax
    rcx = v7953;

    // 0x141405b4e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4418;

    // 0x141405b55: imul rax, rcx
    rax = t303;

    // 0x141405b63: imul rdx, rcx
    rdx = t304;

    // 0x141405b71: add rcx, rdx
    rcx = t305;

    // 0x141405b74: imul rcx, qword ptr [rbp - 0x90]
    rcx = v8000;

    // 0x141405b7c: sub rdx, rcx
    rdx = t306;

    // 0x141405b89: add rsi, rdx
    rsi = t307;

    // 0x141405b8c: imul rsi, qword ptr [rbp - 0x20]
    rsi = t308;

    // 0x141405b91: sub rdx, rsi
    rdx = t309;

    // 0x141405b9e: add rdi, rdx
    rdi = t310;

    // 0x141405ba9: sub rdx, rdi
    rdx = v8034;

    // 0x141405bb6: add r8, rdx
    r8 = t311;

    // 0x141405bbe: sub rdx, r8
    rdx = v8056;

    // 0x141405bcb: add r9, rdx
    r9 = t312;

    // 0x141405bd2: sub rdx, r9
    rdx = v8078;

    // 0x141405bdf: add r10, rdx
    r10 = t313;

    // 0x141405be6: add rax, qword ptr [rbp - 0x130]
    rax = t314;

    // 0x141405bed: add rax, rcx
    rax = t315;

    // 0x141405bf0: add rax, rsi
    rax = t316;

    // 0x141405bf3: add rax, rdi
    rax = v8138;

    // 0x141405bf6: add rax, r8
    rax = v8146;

    // 0x141405bf9: add rax, r9
    rax = v8154;

    // 0x141405bfc: add rax, r10
    rax = v8162;

    // 0x141405c09: add rcx, rax
    rcx = t317;

    // 0x141405c0c: add rcx, r14
    rcx = t318;

    // 0x141405c0f: mov r12, r11
    r12 = v7657;

    // 0x141405c19: pop rbp
    rbp = v2057;

    // 0x14049dd65: mov rsp, r12
    rsp = v8196;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7672;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7685;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7698;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7711;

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
    r9 = v7724;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6917;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7748;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7910;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8230;

    // 0x14014ff7b: mov rax, rcx
    rax = v8224;

    // 0x14014ff88: mov r10, rsi
    r10 = v8358;

    // 0x14014ff8b: imul r10, r8
    r10 = t319;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8366;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t320;

    // 0x14014ff96: mov rcx, r10
    rcx = v8366;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t321;

    // 0x14014ff9d: shr rbx, cl
    rbx = t322;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8280;

    // 0x14014ffa3: xor rbx, r10
    rbx = t323;

    // 0x14014ffa6: imul rbx, r8
    rbx = t324;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t325;

    // 0x14014ffad: shl rax, 0x30
    rax = t326;

    // 0x14014ffb1: or rax, r9
    rax = t327;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t328;

    // 0x14014ffc9: neg rcx
    rcx = t329;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t330;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t331;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t332;

    // 0x14014fff8: imul rdx, rbx
    rdx = t333;

    // 0x140150003: sub r9, rdx
    r9 = t334;

    // 0x140150006: mov rdx, rax
    rdx = v8422;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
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
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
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
    *(uint8_t*)0x7fff001fee97 = t349;
    *(uint8_t*)0x7fff001fee96 = t350;
    *(uint8_t*)0x7fff001fee95 = t351;
    *(uint8_t*)0x7fff001fee94 = t352;
    *(uint8_t*)0x7fff001fee93 = t353;
    *(uint8_t*)0x7fff001fee92 = t354;
    *(uint8_t*)0x7fff001fee91 = t355;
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
    *(uint8_t*)0x7fff001feecf = t356;
    *(uint8_t*)0x7fff001feece = t357;
    *(uint8_t*)0x7fff001feecd = t358;
    *(uint8_t*)0x7fff001feecc = t359;
    *(uint8_t*)0x7fff001feecb = t360;
    *(uint8_t*)0x7fff001feeca = t361;
    *(uint8_t*)0x7fff001feec9 = t362;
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
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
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
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t377;
    *(uint8_t*)0x7fff001fef3e = t378;
    *(uint8_t*)0x7fff001fef3d = t379;
    *(uint8_t*)0x7fff001fef3c = t380;
    *(uint8_t*)0x7fff001fef3b = t381;
    *(uint8_t*)0x7fff001fef3a = t382;
    *(uint8_t*)0x7fff001fef39 = t383;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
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
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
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
    *(uint8_t*)0x7fff001fef97 = t398;
    *(uint8_t*)0x7fff001fef96 = t399;
    *(uint8_t*)0x7fff001fef95 = t400;
    *(uint8_t*)0x7fff001fef94 = t401;
    *(uint8_t*)0x7fff001fef93 = t402;
    *(uint8_t*)0x7fff001fef92 = t403;
    *(uint8_t*)0x7fff001fef91 = t404;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t405;
    *(uint8_t*)0x7fff001fef9e = t406;
    *(uint8_t*)0x7fff001fef9d = t407;
    *(uint8_t*)0x7fff001fef9c = t408;
    *(uint8_t*)0x7fff001fef9b = t409;
    *(uint8_t*)0x7fff001fef9a = t410;
    *(uint8_t*)0x7fff001fef99 = t411;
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
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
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

    // 0x1404729b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b7cb08: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b7cb19: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141404bdb: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141404bee: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141404c62: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404c6a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404cb8: mov dword ptr [rbp - 0x64], r11d
    *(uint8_t*)0x7fff001fedcf = 0xd;
    *(uint8_t*)0x7fff001fedce = 0x11;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint32_t*)0x7fff001fedcc = 0xd11ffff;

    // 0x141404cc8: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404cd2: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404ce4: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404d1d: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3205;

    // 0x141404d2e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe38a02ee6ade9992;

    // 0x141404d38: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141404d54: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1867b49dfecbee70;

    // 0x141404d65: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1867b49dfecbee6f;

    // 0x141404ddb: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3373;

    // 0x141404e4e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xba3fcb1799602efe;

    // 0x141404e58: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3553;

    // 0x141404e8a: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3274;

    // 0x141404eb2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3240;

    // 0x141404ed6: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xd6;
    *(uint8_t*)0x7fff001fed26 = 0x25;
    *(uint8_t*)0x7fff001fed25 = 0x68;
    *(uint8_t*)0x7fff001fed24 = 0xe1;
    *(uint8_t*)0x7fff001fed23 = 0x3d;
    *(uint8_t*)0x7fff001fed22 = 0xb8;
    *(uint8_t*)0x7fff001fed21 = 0x9e;
    *(uint64_t*)0x7fff001fed20 = v3715;

    // 0x141404ef7: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x7b;
    *(uint8_t*)0x7fff001fedc6 = 0xc9;
    *(uint8_t*)0x7fff001fedc5 = 0x6e;
    *(uint8_t*)0x7fff001fedc4 = 0x3d;
    *(uint8_t*)0x7fff001fedc3 = 0xd;
    *(uint8_t*)0x7fff001fedc2 = 0x12;
    *(uint8_t*)0x7fff001fedc1 = 0x32;
    *(uint64_t*)0x7fff001fedc0 = v3024;

    // 0x141404f82: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v3898;

    // 0x14140504f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4132;

    // 0x14140509e: cmp r14, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x1414050a7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x1a;
    *(uint8_t*)0x7fff001fed96 = 0x78;
    *(uint8_t*)0x7fff001fed95 = 0x50;
    *(uint8_t*)0x7fff001fed94 = 0xdd;
    *(uint8_t*)0x7fff001fed93 = 0xa8;
    *(uint8_t*)0x7fff001fed92 = 0x48;
    *(uint8_t*)0x7fff001fed91 = 0x9c;
    *(uint64_t*)0x7fff001fed90 = v4249;

    // 0x1414050b2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v4262;

    // 0x1414050ba: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t427;
    *(uint8_t*)0x7fff001fedee = t428;
    *(uint8_t*)0x7fff001feded = t429;
    *(uint8_t*)0x7fff001fedec = t430;
    *(uint8_t*)0x7fff001fedeb = t431;
    *(uint8_t*)0x7fff001fedea = t432;
    *(uint8_t*)0x7fff001fede9 = t433;
    *(uint64_t*)0x7fff001fede8 = v4275;

    // 0x1414050c2: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4288;

    // 0x1414050ca: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t434;
    *(uint8_t*)0x7fff001fed5e = t435;
    *(uint8_t*)0x7fff001fed5d = t436;
    *(uint8_t*)0x7fff001fed5c = t437;
    *(uint8_t*)0x7fff001fed5b = t438;
    *(uint8_t*)0x7fff001fed5a = t439;
    *(uint8_t*)0x7fff001fed59 = t440;
    *(uint64_t*)0x7fff001fed58 = v4301;

    // 0x1414050d8: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t441;
    *(uint8_t*)0x7fff001fedde = t442;
    *(uint8_t*)0x7fff001feddd = t443;
    *(uint8_t*)0x7fff001feddc = t444;
    *(uint8_t*)0x7fff001feddb = t445;
    *(uint8_t*)0x7fff001fedda = t446;
    *(uint8_t*)0x7fff001fedd9 = t447;
    *(uint64_t*)0x7fff001fedd8 = v4314;

    // 0x1414050e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t448;
    *(uint8_t*)0x7fff001fed4e = t449;
    *(uint8_t*)0x7fff001fed4d = t450;
    *(uint8_t*)0x7fff001fed4c = t451;
    *(uint8_t*)0x7fff001fed4b = t452;
    *(uint8_t*)0x7fff001fed4a = t453;
    *(uint8_t*)0x7fff001fed49 = t454;
    *(uint64_t*)0x7fff001fed48 = v4327;

    // 0x1414050f1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v4340;

    // 0x141405103: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t462;
    *(uint8_t*)0x7fff001fed16 = t463;
    *(uint8_t*)0x7fff001fed15 = t464;
    *(uint8_t*)0x7fff001fed14 = t465;
    *(uint8_t*)0x7fff001fed13 = t466;
    *(uint8_t*)0x7fff001fed12 = t467;
    *(uint8_t*)0x7fff001fed11 = t468;
    *(uint64_t*)0x7fff001fed10 = v4355;

    // 0x141405112: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4370;

    // 0x141405127: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4385;

    // 0x14140513c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4400;

    // 0x14140514b: and ecx, r12d
    *(bytes<0>*)<sym> = t469;

    // 0x141405151: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t470;
    *(uint8_t*)0x7fff001fed1e = t471;
    *(uint8_t*)0x7fff001fed1d = t472;
    *(uint8_t*)0x7fff001fed1c = t473;
    *(uint8_t*)0x7fff001fed1b = t474;
    *(uint8_t*)0x7fff001fed1a = t475;
    *(uint8_t*)0x7fff001fed19 = t476;
    *(uint64_t*)0x7fff001fed18 = v4418;

    // 0x1414051c3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t477;
    *(uint8_t*)0x7fff001fee06 = t478;
    *(uint8_t*)0x7fff001fee05 = t479;
    *(uint8_t*)0x7fff001fee04 = t480;
    *(uint8_t*)0x7fff001fee03 = t481;
    *(uint8_t*)0x7fff001fee02 = t482;
    *(uint8_t*)0x7fff001fee01 = t483;
    *(uint64_t*)0x7fff001fee00 = v4549;

    // 0x141405206: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t484;
    *(uint8_t*)0x7fff001fed7e = t485;
    *(uint8_t*)0x7fff001fed7d = t486;
    *(uint8_t*)0x7fff001fed7c = t487;
    *(uint8_t*)0x7fff001fed7b = t488;
    *(uint8_t*)0x7fff001fed7a = t489;
    *(uint8_t*)0x7fff001fed79 = t490;
    *(uint64_t*)0x7fff001fed78 = v4629;

    // 0x14140521a: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t491;
    *(uint8_t*)0x7fff001fed46 = t492;
    *(uint8_t*)0x7fff001fed45 = t493;
    *(uint8_t*)0x7fff001fed44 = t494;
    *(uint8_t*)0x7fff001fed43 = t495;
    *(uint8_t*)0x7fff001fed42 = t496;
    *(uint8_t*)0x7fff001fed41 = t497;
    *(uint64_t*)0x7fff001fed40 = v3860;

    // 0x141405253: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t498;
    *(uint8_t*)0x7fff001fed86 = t499;
    *(uint8_t*)0x7fff001fed85 = t500;
    *(uint8_t*)0x7fff001fed84 = t501;
    *(uint8_t*)0x7fff001fed83 = t502;
    *(uint8_t*)0x7fff001fed82 = t503;
    *(uint8_t*)0x7fff001fed81 = t504;
    *(uint64_t*)0x7fff001fed80 = v4720;

    // 0x14140526c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4750;

    // 0x1414052c3: and r10d, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x1414052c6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t506;
    *(uint8_t*)0x7fff001fee16 = t507;
    *(uint8_t*)0x7fff001fee15 = t508;
    *(uint8_t*)0x7fff001fee14 = t509;
    *(uint8_t*)0x7fff001fee13 = t510;
    *(uint8_t*)0x7fff001fee12 = t511;
    *(uint8_t*)0x7fff001fee11 = t512;
    *(uint64_t*)0x7fff001fee10 = v4854;

    // 0x1414053b2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5138;

    // 0x1414053d6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4930;

    // 0x141405408: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeecb2e49f57cd427;

    // 0x14140543d: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5305;

    // 0x14140544b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x54;
    *(uint8_t*)0x7fff001fed3e = 0x7e;
    *(uint8_t*)0x7fff001fed3d = 0x72;
    *(uint8_t*)0x7fff001fed3c = 0xf1;
    *(uint8_t*)0x7fff001fed3b = 0xa1;
    *(uint8_t*)0x7fff001fed3a = 0x6e;
    *(uint8_t*)0x7fff001fed39 = 0x37;
    *(uint64_t*)0x7fff001fed38 = v5334;

    // 0x141405532: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5600;

    // 0x14140557f: cmp r10, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1414055f2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t514;
    *(uint8_t*)0x7fff001fed6e = t515;
    *(uint8_t*)0x7fff001fed6d = t516;
    *(uint8_t*)0x7fff001fed6c = t517;
    *(uint8_t*)0x7fff001fed6b = t518;
    *(uint8_t*)0x7fff001fed6a = t519;
    *(uint8_t*)0x7fff001fed69 = t520;
    *(uint64_t*)0x7fff001fed68 = v5849;

    // 0x141405628: and edx, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x141405654: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5962;

    // 0x141405692: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5752;

    // 0x1414056a0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t522;
    *(uint8_t*)0x7fff001fedf6 = t523;
    *(uint8_t*)0x7fff001fedf5 = t524;
    *(uint8_t*)0x7fff001fedf4 = t525;
    *(uint8_t*)0x7fff001fedf3 = t526;
    *(uint8_t*)0x7fff001fedf2 = t527;
    *(uint8_t*)0x7fff001fedf1 = t528;
    *(uint64_t*)0x7fff001fedf0 = v6079;

    // 0x1414056c0: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t529;
    *(uint8_t*)0x7fff001fedbe = t530;
    *(uint8_t*)0x7fff001fedbd = t531;
    *(uint8_t*)0x7fff001fedbc = t532;
    *(uint8_t*)0x7fff001fedbb = t533;
    *(uint8_t*)0x7fff001fedba = t534;
    *(uint8_t*)0x7fff001fedb9 = t535;
    *(uint64_t*)0x7fff001fedb8 = v5946;

    // 0x1414056c7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6151;

    // 0x1414056ee: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v6217;

    // 0x141405728: movzx edx, sil
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x14140572f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t545;
    *(uint8_t*)0x7fff001fee06 = t546;
    *(uint8_t*)0x7fff001fee05 = t547;
    *(uint8_t*)0x7fff001fee04 = t548;
    *(uint8_t*)0x7fff001fee03 = t549;
    *(uint8_t*)0x7fff001fee02 = t550;
    *(uint8_t*)0x7fff001fee01 = t551;
    *(uint64_t*)0x7fff001fee00 = v6297;

    // 0x14140573d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t552;
    *(uint8_t*)0x7fff001fede6 = t553;
    *(uint8_t*)0x7fff001fede5 = t554;
    *(uint8_t*)0x7fff001fede4 = t555;
    *(uint8_t*)0x7fff001fede3 = t556;
    *(uint8_t*)0x7fff001fede2 = t557;
    *(uint8_t*)0x7fff001fede1 = t558;
    *(uint64_t*)0x7fff001fede0 = v6321;

    // 0x141405754: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t559;
    *(uint8_t*)0x7fff001fedfe = t560;
    *(uint8_t*)0x7fff001fedfd = t561;
    *(uint8_t*)0x7fff001fedfc = t562;
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
    *(uint64_t*)0x7fff001fedf8 = v6368;

    // 0x141405761: or ecx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x141405763: lea eax, [rbx + rdi]
    *(bytes<0>*)<sym> = t566;

    // 0x14140576b: mov ecx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x141405772: and ecx, edx
    *(bytes<0>*)<sym> = t567;

    // 0x141405774: and r10d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x14140578d: mov esi, edx
    *(bytes<0>*)<sym> = t569;

    // 0x14140578f: and esi, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x141405792: lea r14d, [r11 + rdx]
    *(bytes<0>*)<sym> = t569;

    // 0x141405796: or edx, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x14140579c: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414057a6: cmp eax, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x1414057b3: and r10d, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x1414057b9: sub r14d, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x1414057bc: and r9d, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1414057d0: or ecx, edi
    *(bytes<0>*)<sym> = t575;

    // 0x1414057d5: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414057f4: mov qword ptr [rsi + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6618;

    // 0x1414057fd: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405811: cmp r9d, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x141405818: add edx, r8d
    *(bytes<0>*)<sym> = t577;

    // 0x14140581b: neg edx
    *(bytes<0>*)<sym> = t578;

    // 0x141405820: test edx, 0xffffff
    *(bytes<0>*)<sym> = t579;

    // 0x14140582a: and r10d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x14140582d: or r10d, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x141405830: add r10d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x141405833: imul r10d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t583;

    // 0x141405838: add ebx, edi
    *(bytes<0>*)<sym> = t575;

    // 0x14140583c: add ebx, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x141405865: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t585;
    *(uint8_t*)0x7fff001fedde = t586;
    *(uint8_t*)0x7fff001feddd = t587;
    *(uint8_t*)0x7fff001feddc = t588;
    *(uint8_t*)0x7fff001feddb = t589;
    *(uint8_t*)0x7fff001fedda = t590;
    *(uint8_t*)0x7fff001fedd9 = t591;
    *(uint64_t*)0x7fff001fedd8 = v6815;

    // 0x1414058cb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t592;
    *(uint8_t*)0x7fff001fedd6 = t593;
    *(uint8_t*)0x7fff001fedd5 = t594;
    *(uint8_t*)0x7fff001fedd4 = t595;
    *(uint8_t*)0x7fff001fedd3 = t596;
    *(uint8_t*)0x7fff001fedd2 = t597;
    *(uint8_t*)0x7fff001fedd1 = t598;
    *(uint64_t*)0x7fff001fedd0 = v6941;

    // 0x1414058dc: mov edi, r15d
    *(bytes<0>*)<sym> = t599;

    // 0x1414058df: and edi, r11d
    *(bytes<0>*)<sym> = t600;

    // 0x1414058e8: mov eax, r15d
    *(bytes<0>*)<sym> = t599;

    // 0x1414058eb: and eax, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x1414058ee: add eax, eax
    *(bytes<0>*)<sym> = t602;

    // 0x1414058f0: add r10d, r15d
    *(bytes<0>*)<sym> = t603;

    // 0x1414058f3: and r10d, r11d
    *(bytes<0>*)<sym> = t604;

    // 0x1414058f6: neg eax
    *(bytes<0>*)<sym> = t605;

    // 0x1414058f8: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t606;

    // 0x1414058fc: add ecx, 0xf1e256
    *(bytes<0>*)<sym> = t607;

    // 0x141405902: and ecx, r11d
    *(bytes<0>*)<sym> = t608;

    // 0x14140590c: mov r12d, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x14140590f: and r12d, r11d
    *(bytes<0>*)<sym> = t610;

    // 0x141405919: mov eax, r8d
    *(bytes<0>*)<sym> = t611;

    // 0x14140591c: and eax, 0x1de54cc
    *(bytes<0>*)<sym> = t612;

    // 0x141405924: cmp ecx, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x14140592b: cmp r10d, edi
    *(bytes<0>*)<sym> = t614;

    // 0x14140592e: mov r14d, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x141405931: adc r14d, 0xef2a66
    *(bytes<0>*)<sym> = t615;

    // 0x14140593b: sub edi, eax
    *(bytes<0>*)<sym> = t616;

    // 0x14140593d: sub edi, r13d
    *(bytes<0>*)<sym> = t617;

    // 0x141405949: and esi, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x14140595a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t619;
    *(uint8_t*)0x7fff001fee0e = t620;
    *(uint8_t*)0x7fff001fee0d = t621;
    *(uint8_t*)0x7fff001fee0c = t622;
    *(uint8_t*)0x7fff001fee0b = t623;
    *(uint8_t*)0x7fff001fee0a = t624;
    *(uint8_t*)0x7fff001fee09 = t625;
    *(uint64_t*)0x7fff001fee08 = v7175;

    // 0x14140595e: mov edi, edx
    *(bytes<0>*)<sym> = t626;

    // 0x141405960: and edi, 0x1af4
    *(bytes<0>*)<sym> = t627;

    // 0x141405966: and r14d, r11d
    *(bytes<0>*)<sym> = t628;

    // 0x14140596b: cmp esi, r14d
    *(bytes<0>*)<sym> = t629;

    // 0x141405971: or eax, r13d
    *(bytes<0>*)<sym> = t630;

    // 0x141405974: neg eax
    *(bytes<0>*)<sym> = t631;

    // 0x141405978: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t632;

    // 0x141405981: and esi, r13d
    *(bytes<0>*)<sym> = t633;

    // 0x141405984: or esi, edx
    *(bytes<0>*)<sym> = t634;

    // 0x141405986: or esi, edi
    *(bytes<0>*)<sym> = t635;

    // 0x141405988: cmp r14d, r12d
    *(bytes<0>*)<sym> = t636;

    // 0x14140598b: mov eax, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x141405992: sub eax, esi
    *(bytes<0>*)<sym> = t638;

    // 0x141405994: add eax, 0xd7a
    *(bytes<0>*)<sym> = t639;

    // 0x1414059c1: mov eax, r15d
    *(bytes<0>*)<sym> = t599;

    // 0x1414059c4: and eax, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1414059c6: add eax, eax
    *(bytes<0>*)<sym> = t641;

    // 0x1414059c8: neg eax
    *(bytes<0>*)<sym> = t642;

    // 0x1414059ca: add eax, r15d
    *(bytes<0>*)<sym> = t643;

    // 0x1414059cd: add eax, 0x74fdc2
    *(bytes<0>*)<sym> = t644;

    // 0x1414059d2: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t645;

    // 0x1414059d6: and edx, r11d
    *(bytes<0>*)<sym> = t646;

    // 0x1414059d9: and eax, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x1414059dc: and r8d, 0x153c522
    *(bytes<0>*)<sym> = t648;

    // 0x1414059e6: cmp edx, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1414059ee: cmp eax, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1414059f4: add ebx, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x1414059fc: lea esi, [rbx + rdx]
    *(bytes<0>*)<sym> = t652;

    // 0x141405a01: and ecx, r11d
    *(bytes<0>*)<sym> = t653;

    // 0x141405a04: sub esi, r8d
    *(bytes<0>*)<sym> = t654;

    // 0x141405a07: sub esi, edi
    *(bytes<0>*)<sym> = t655;

    // 0x141405a09: and r11d, esi
    *(bytes<0>*)<sym> = t656;

    // 0x141405a17: and r15d, 0x3150
    *(bytes<0>*)<sym> = t657;

    // 0x141405a20: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t658;

    // 0x141405a2a: and esi, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x141405a2f: cmp ecx, edx
    *(bytes<0>*)<sym> = t660;

    // 0x141405a34: or ebx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x141405a36: or r8d, edi
    *(bytes<0>*)<sym> = t662;

    // 0x141405a39: neg r8d
    *(bytes<0>*)<sym> = t663;

    // 0x141405a3e: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t664;

    // 0x141405a48: and edx, edi
    *(bytes<0>*)<sym> = t665;

    // 0x141405a4c: cmp r11d, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x141405a5d: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t667;
    *(uint8_t*)0x7fff001fee46 = t668;
    *(uint8_t*)0x7fff001fee45 = t669;
    *(uint8_t*)0x7fff001fee44 = t670;
    *(uint8_t*)0x7fff001fee43 = t671;
    *(uint8_t*)0x7fff001fee42 = t672;
    *(uint8_t*)0x7fff001fee41 = t673;
    *(uint64_t*)0x7fff001fee40 = v7659;

    // 0x141405a64: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t674;
    *(uint8_t*)0x7fff001fee4e = t675;
    *(uint8_t*)0x7fff001fee4d = t676;
    *(uint8_t*)0x7fff001fee4c = t677;
    *(uint8_t*)0x7fff001fee4b = t678;
    *(uint8_t*)0x7fff001fee4a = t679;
    *(uint8_t*)0x7fff001fee49 = t680;
    *(uint64_t*)0x7fff001fee48 = v7672;

    // 0x141405a6c: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t681;
    *(uint8_t*)0x7fff001fee76 = t682;
    *(uint8_t*)0x7fff001fee75 = t683;
    *(uint8_t*)0x7fff001fee74 = t684;
    *(uint8_t*)0x7fff001fee73 = t685;
    *(uint8_t*)0x7fff001fee72 = t686;
    *(uint8_t*)0x7fff001fee71 = t687;
    *(uint64_t*)0x7fff001fee70 = v7685;

    // 0x141405a74: mov qword ptr [r11 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t688;
    *(uint8_t*)0x7fff001fee8e = t689;
    *(uint8_t*)0x7fff001fee8d = t690;
    *(uint8_t*)0x7fff001fee8c = t691;
    *(uint8_t*)0x7fff001fee8b = t692;
    *(uint8_t*)0x7fff001fee8a = t693;
    *(uint8_t*)0x7fff001fee89 = t694;
    *(uint64_t*)0x7fff001fee88 = v7698;

    // 0x141405a7c: mov qword ptr [r11 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t695;
    *(uint8_t*)0x7fff001fee96 = t696;
    *(uint8_t*)0x7fff001fee95 = t697;
    *(uint8_t*)0x7fff001fee94 = t698;
    *(uint8_t*)0x7fff001fee93 = t699;
    *(uint8_t*)0x7fff001fee92 = t700;
    *(uint8_t*)0x7fff001fee91 = t701;
    *(uint64_t*)0x7fff001fee90 = v7711;

    // 0x141405a84: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t702;
    *(uint8_t*)0x7fff001fef2e = t703;
    *(uint8_t*)0x7fff001fef2d = t704;
    *(uint8_t*)0x7fff001fef2c = t705;
    *(uint8_t*)0x7fff001fef2b = t706;
    *(uint8_t*)0x7fff001fef2a = t707;
    *(uint8_t*)0x7fff001fef29 = t708;
    *(uint64_t*)0x7fff001fef28 = v7724;

    // 0x141405a8b: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t709;
    *(uint8_t*)0x7fff001fef36 = t710;
    *(uint8_t*)0x7fff001fef35 = t711;
    *(uint8_t*)0x7fff001fef34 = t712;
    *(uint8_t*)0x7fff001fef33 = t713;
    *(uint8_t*)0x7fff001fef32 = t714;
    *(uint8_t*)0x7fff001fef31 = t715;
    *(uint64_t*)0x7fff001fef30 = v6917;

    // 0x141405a96: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t716;
    *(uint8_t*)0x7fff001fef46 = t717;
    *(uint8_t*)0x7fff001fef45 = t718;
    *(uint8_t*)0x7fff001fef44 = t719;
    *(uint8_t*)0x7fff001fef43 = t720;
    *(uint8_t*)0x7fff001fef42 = t721;
    *(uint8_t*)0x7fff001fef41 = t722;
    *(uint64_t*)0x7fff001fef40 = v7748;

    // 0x141405aa1: or esi, edx
    *(bytes<0>*)<sym> = t723;

    // 0x141405aa3: or esi, r15d
    *(bytes<0>*)<sym> = t724;

    // 0x141405aa6: add ebx, r10d
    *(bytes<0>*)<sym> = t725;

    // 0x141405aa9: sub ebx, esi
    *(bytes<0>*)<sym> = t726;

    // 0x141405aae: add ebx, 0x38a8
    *(bytes<0>*)<sym> = t727;

    // 0x141405b04: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t728;
    *(uint8_t*)0x7fff001fefb6 = t729;
    *(uint8_t*)0x7fff001fefb5 = t730;
    *(uint8_t*)0x7fff001fefb4 = t731;
    *(uint8_t*)0x7fff001fefb3 = t732;
    *(uint8_t*)0x7fff001fefb2 = t733;
    *(uint8_t*)0x7fff001fefb1 = t734;
    *(uint64_t*)0x7fff001fefb0 = v7910;

    // 0x141405b3d: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7965;

    // 0x14049dd68: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14049dd6d;

    // 0x14049dd75: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14049dd79;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t735;
    *(uint8_t*)0x7fff001feff6 = t736;
    *(uint8_t*)0x7fff001feff5 = t737;
    *(uint8_t*)0x7fff001feff4 = t738;
    *(uint8_t*)0x7fff001feff3 = t739;
    *(uint8_t*)0x7fff001feff2 = t740;
    *(uint8_t*)0x7fff001feff1 = t741;
    *(uint64_t*)0x7fff001feff0 = v8236;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t742;
    *(uint8_t*)0x7fff001fefee = t743;
    *(uint8_t*)0x7fff001fefed = t744;
    *(uint8_t*)0x7fff001fefec = t745;
    *(uint8_t*)0x7fff001fefeb = t746;
    *(uint8_t*)0x7fff001fefea = t747;
    *(uint8_t*)0x7fff001fefe9 = t748;
    *(uint64_t*)0x7fff001fefe8 = v8244;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t749;
    *(uint8_t*)0x7fff001fefe6 = t750;
    *(uint8_t*)0x7fff001fefe5 = t751;
    *(uint8_t*)0x7fff001fefe4 = t752;
    *(uint8_t*)0x7fff001fefe3 = t753;
    *(uint8_t*)0x7fff001fefe2 = t754;
    *(uint8_t*)0x7fff001fefe1 = t755;
    *(uint64_t*)0x7fff001fefe0 = v8276;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v8274;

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
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;
```
