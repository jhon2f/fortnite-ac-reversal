# Devirtualized pseudocode — chain driver_1403cf7c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cf7c3` |
| seed | `0x425538948c0147b4` |
| insns_emulated | `3458` |
| expected_insns | `942` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 928 |
| raw mem_writes | 6027 |
| stmts after lifting | 2205 |
| constant-only writes before fold | 1122 |
| constant-only writes after fold  | 1122 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258f6
```

## CSE common sub-expressions

```
    t1 = (v4113 & v4085)
    t2 = (v4168 >> 0x27)
    t3 = zext<?>(v4194)
    t4 = zext<?>(v4211)
    t5 = (v4220 << 0x27)
    t6 = (v4228 | v4123)
    t7 = (v4244 ^ v4242)
    t8 = (v4246 * v4242)
    t9 = (v4257 >> 0x3c)
   t10 = (v4266 >> 0x20)
   t11 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t12 = (v4275 ^ v4253)
   t13 = (v4291 ^ v4289)
   t14 = (v4293 * v4289)
   t15 = (v4304 >> 0x3c)
   t16 = (v4313 >> 0x20)
   t17 = (v4315 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t18 = (v4282 * v4242)
   t19 = (v4322 ^ v4300)
   t20 = (v4333 * v4289)
   t21 = (v4352 ^ v4340)
   t22 = (v4354 - v4344)
   t23 = (v4382 ^ v4380)
   t24 = (v4384 * v4380)
   t25 = (v4395 >> 0x3c)
   t26 = (v4404 >> 0x20)
   t27 = (v4406 >> (zext<64>(extract<7:0>(v4397)) & 0x3f))
   t28 = (v4420 + v4372)
   t29 = (v4413 ^ v4391)
   t30 = (v4441 * v4380)
   t31 = (v4448 ^ v4340)
   t32 = (v4461 ^ v4459)
   t33 = (v4463 * v4459)
   t34 = (v4474 >> 0x3c)
   t35 = (v4483 >> 0x20)
   t36 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t37 = (v4499 ^ v4452)
   t38 = (v4492 ^ v4470)
   t39 = (v4508 * v4459)
   t40 = (v4515 ^ v4340)
   t41 = (v4526 ^ v4519)
   t42 = (v4528 | v4501)
   t43 = concat(0xffff800240138d, ((v4540 == 1) ? 0x1 : 0x0))
   t44 = (v4235 ^ v4684)
   t45 = (v4686 * v4684)
   t46 = (v4697 >> 0x3c)
   t47 = (v4706 >> 0x20)
   t48 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t49 = (v4715 ^ v4693)
   t50 = (v4737 * v4684)
   t51 = (v4744 ^ v4340)
   t52 = concat(0xffff800240138d, (((v4540 == 1) ? 0x1 : 0x0) & 0x1))
   t53 = concat(0x0, ((v4772 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4779)
   t55 = zext<?>(v4782)
   t56 = (v4988 * v4790)
   t57 = (v5189 + v4344)
   t58 = (v5199 - v5191)
   t59 = (v5211 + v5201)
   t60 = (v5307 - v5305)
   t61 = (v5272 - v5209)
   t62 = (v5342 - v5330)
   t63 = (v5358 + v5350)
   t64 = (v5370 ^ v5368)
   t65 = (v5372 * v5368)
   t66 = (v5383 >> 0x3c)
   t67 = (v5392 >> 0x20)
   t68 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
   t69 = (v5410 ^ v5408)
   t70 = (v5412 * v5408)
   t71 = (v5423 >> 0x3c)
   t72 = (v5432 >> 0x20)
   t73 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
   t74 = (v5401 ^ v5379)
   t75 = (v5448 * v5368)
   t76 = (v5441 ^ v5419)
   t77 = (v5459 * v5408)
   t78 = (v5466 ^ v5455)
   t79 = (v5477 ^ v5470)
   t80 = (v5488 ^ v5486)
   t81 = (v5490 * v5486)
   t82 = (v5501 >> 0x3c)
   t83 = (v5510 >> 0x20)
   t84 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t85 = (v5519 ^ v5497)
   t86 = (v5526 * v5486)
   t87 = (v5533 ^ v5455)
   t88 = (v5544 ^ v5537)
   t89 = (v5555 ^ v5553)
   t90 = (v5557 * v5553)
   t91 = (v5568 >> 0x3c)
   t92 = (v5577 >> 0x20)
   t93 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
   t94 = (v5546 | v5479)
   t95 = (v5586 ^ v5564)
   t96 = (v5600 * v5553)
   t97 = (v5607 ^ v5455)
   t98 = (v5618 ^ v5611)
   t99 = (v5620 | v5593)
  t100 = concat(0x0, ((v5647 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5653)
  t102 = (v4583 ^ v5663)
  t103 = (v5665 * v5663)
  t104 = (v5676 >> 0x3c)
  t105 = (v5685 >> 0x20)
  t106 = (v5687 >> (zext<64>(extract<7:0>(v5678)) & 0x3f))
  t107 = (v5694 ^ v5672)
  t108 = (v5701 * v5663)
  t109 = (v5708 ^ v5455)
  t110 = (v5730 - v5209)
  t111 = (v5740 - v5330)
  t112 = (v5748 - v5636)
  t113 = (v5764 + v5756)
  t114 = (v5305 + v4544)
  t115 = (v5774 + v5330)
  t116 = (v5782 + v5636)
  t117 = (v5798 + v5790)
  t118 = (v5766 * v5661)
  t119 = (v5800 + v5808)
  t120 = (v5893 * v5858)
  t121 = (v5955 | v4136)
  t122 = (v5948 | v5957)
  t123 = (v5984 | v5661)
  t124 = (v5986 | v5640)
  t125 = (v6019 | v5964)
  t126 = (v6042 * v6035)
  t127 = (v6048 + v6044)
  t128 = (v6050 * v4570)
  t129 = (v6066 * v5905)
  t130 = -(v6103)
  t131 = (v6105 * v5957)
  t132 = (v6117 - v6113)
  t133 = (v6147 * v6125)
  t134 = (v6125 + v6139)
  t135 = (v6149 - v6139)
  t136 = (v6153 + v6169)
  t137 = (v6169 + v6139)
  t138 = (v6006 | v5993)
  t139 = -(v6181)
  t140 = (v6207 * v6189)
  t141 = (v6215 + v6173)
  t142 = zext<?>(v6231)
  t143 = zext<?>(v6239)
  t144 = zext<?>(v6254)
  t145 = zext<?>(v6257)
  t146 = zext<?>(v6265)
  t147 = (v6289 >> 0x1f)
  t148 = zext<?>(v6298)
  t149 = zext<?>(v6301)
  t150 = zext<?>(v6309)
  t151 = zext<?>(v6312)
  t152 = concat(0x0, (((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6364)
  t154 = zext<?>(v6380)
  t155 = zext<?>(v6389)
  t156 = (v6381 << 0x1f)
  t157 = (v6229 >> 0x3e)
  t158 = concat(0x0, extract<7:0>(v6411))
  t159 = concat(extract<63:8>(v6302), 0x0)
  t160 = concat(0x7fff001fee, (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6550)
  t162 = zext<?>(v6559)
  t163 = concat(extract<63:8>(v6511), ((v6573 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6573 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, (((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6573 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, ((((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6573 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6411)))
  t167 = concat(0x0, (extract<7:0>(v6411) - ((((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6573 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6411))))
  t168 = (v6623 & v6404)
  t169 = zext<?>(v6633)
  t170 = (v6634 << 0x3e)
  t171 = (v6625 | v6636)
  t172 = (v6650 - v6643)
  t173 = (v6652 * v5858)
  t174 = (v6660 + v6643)
  t175 = (v6826 * v6035)
  t176 = (v6832 + v6828)
  t177 = (v6834 * v4611)
  t178 = (v6879 + v4354)
  t179 = (v6881 + v6931)
  t180 = (v6939 * v6947)
  t181 = (v6961 - v6949)
  t182 = (v6977 + v6969)
  t183 = (v7017 * v6947)
  t184 = (v7007 - v7025)
  t185 = (v7043 + v7035)
  t186 = (v7077 * v7057)
  t187 = (v7069 + v7097)
  t188 = -(v7097)
  t189 = (v7109 * v6189)
  t190 = (v7117 + v7101)
  t191 = (v7146 * v5858)
  t192 = (v6931 - v6949)
  t193 = (v7193 + v7185)
  t194 = (v7207 - v6895)
  t195 = (v7209 - v6925)
  t196 = (v7217 - v6949)
  t197 = (v7233 - v7203)
  t198 = (v7249 + v7241)
  t199 = (v7269 + v6949)
  t200 = (v7285 + v7203)
  t201 = (v7301 + v7293)
  t202 = (v7251 * v7311)
  t203 = (v7303 + v7313)
  t204 = (v7373 + v7365)
  t205 = (v7365 - v7383)
  t206 = (v7395 + v7387)
  t207 = (v7387 - v7405)
  t208 = (v7417 + v7409)
  t209 = (v7425 * v7311)
  t210 = (v7445 + v7025)
  t211 = (v7461 + v7383)
  t212 = (v7469 + v7405)
  t213 = (v7477 + v7433)
  t214 = (v7485 + v5812)
  t215 = (v7501 + v7493)
  t216 = (v7677 * v7675)
  t217 = (v7683 >> 0x20)
  t218 = (v7692 >> 0x3c)
  t219 = (v7685 >> (zext<64>(extract<7:0>(v7694)) & 0x3f))
  t220 = (v7701 ^ v7679)
  t221 = (v7710 * v7675)
  t222 = (v7717 ^ v7671)
  t223 = (v7673 << 0x30)
  t224 = (v7728 | v7567)
  t225 = (v7742 * v7721)
  t226 = -(v7744)
  t227 = (v7760 * v7721)
  t228 = (v7766 ^ v7671)
  t229 = (v7768 ^ v7762)
  t230 = (v7782 * v7721)
  t231 = (v7788 - v7784)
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
  t316 = extract<63:56>(v4096)
  t317 = extract<55:48>(v4096)
  t318 = extract<47:40>(v4096)
  t319 = extract<39:32>(v4096)
  t320 = extract<31:24>(v4096)
  t321 = extract<23:16>(v4096)
  t322 = extract<15:8>(v4096)
  t323 = (extract<31:0>(v4170) + zext<?>(v4188))
  t324 = ((v4194 + 0xffffffff) + 0x1)
  t325 = extract<63:56>(v4354)
  t326 = extract<55:48>(v4354)
  t327 = extract<47:40>(v4354)
  t328 = extract<39:32>(v4354)
  t329 = extract<31:24>(v4354)
  t330 = extract<23:16>(v4354)
  t331 = extract<15:8>(v4354)
  t332 = extract<63:56>(v4422)
  t333 = extract<55:48>(v4422)
  t334 = extract<47:40>(v4422)
  t335 = extract<39:32>(v4422)
  t336 = extract<31:24>(v4422)
  t337 = extract<23:16>(v4422)
  t338 = extract<15:8>(v4422)
  t339 = extract<63:56>(v4557)
  t340 = extract<55:48>(v4557)
  t341 = extract<47:40>(v4557)
  t342 = extract<39:32>(v4557)
  t343 = extract<31:24>(v4557)
  t344 = extract<23:16>(v4557)
  t345 = extract<15:8>(v4557)
  t346 = extract<63:56>(v4585)
  t347 = extract<55:48>(v4585)
  t348 = extract<47:40>(v4585)
  t349 = extract<39:32>(v4585)
  t350 = extract<31:24>(v4585)
  t351 = extract<23:16>(v4585)
  t352 = extract<15:8>(v4585)
  t353 = extract<63:56>(v4598)
  t354 = extract<55:48>(v4598)
  t355 = extract<47:40>(v4598)
  t356 = extract<39:32>(v4598)
  t357 = extract<31:24>(v4598)
  t358 = extract<23:16>(v4598)
  t359 = extract<15:8>(v4598)
  t360 = extract<63:56>(v4611)
  t361 = extract<55:48>(v4611)
  t362 = extract<47:40>(v4611)
  t363 = extract<39:32>(v4611)
  t364 = extract<31:24>(v4611)
  t365 = extract<23:16>(v4611)
  t366 = extract<15:8>(v4611)
  t367 = extract<63:56>(v4624)
  t368 = extract<55:48>(v4624)
  t369 = extract<47:40>(v4624)
  t370 = extract<39:32>(v4624)
  t371 = extract<31:24>(v4624)
  t372 = extract<23:16>(v4624)
  t373 = extract<15:8>(v4624)
  t374 = extract<63:56>(v4637)
  t375 = extract<55:48>(v4637)
  t376 = extract<47:40>(v4637)
  t377 = extract<39:32>(v4637)
  t378 = extract<31:24>(v4637)
  t379 = extract<23:16>(v4637)
  t380 = extract<15:8>(v4637)
  t381 = extract<63:56>(v4650)
  t382 = extract<55:48>(v4650)
  t383 = extract<47:40>(v4650)
  t384 = extract<39:32>(v4650)
  t385 = extract<31:24>(v4650)
  t386 = extract<23:16>(v4650)
  t387 = extract<15:8>(v4650)
  t388 = (v4748 - v4764)
  t389 = (((v4540 == 1) ? 0x1 : 0x0) & 0x1)
  t390 = zext<?>(v4778)
  t391 = (extract<31:0>(v4776) & v4779)
  t392 = extract<63:56>(v4783)
  t393 = extract<55:48>(v4783)
  t394 = extract<47:40>(v4783)
  t395 = extract<39:32>(v4783)
  t396 = extract<31:24>(v4782)
  t397 = extract<23:16>(v4782)
  t398 = extract<15:8>(v4782)
  t399 = extract<63:56>(v5209)
  t400 = extract<55:48>(v5209)
  t401 = extract<47:40>(v5209)
  t402 = extract<39:32>(v5209)
  t403 = extract<31:24>(v5209)
  t404 = extract<23:16>(v5209)
  t405 = extract<15:8>(v5209)
  t406 = (extract<31:0>(v5651) & 0x1)
  t407 = extract<63:56>(v5712)
  t408 = extract<55:48>(v5712)
  t409 = extract<47:40>(v5712)
  t410 = extract<39:32>(v5712)
  t411 = extract<31:24>(v5712)
  t412 = extract<23:16>(v5712)
  t413 = extract<15:8>(v5712)
  t414 = extract<63:56>(v5812)
  t415 = extract<55:48>(v5812)
  t416 = extract<47:40>(v5812)
  t417 = extract<39:32>(v5812)
  t418 = extract<31:24>(v5812)
  t419 = extract<23:16>(v5812)
  t420 = extract<15:8>(v5812)
  t421 = extract<63:56>(v5858)
  t422 = extract<55:48>(v5858)
  t423 = extract<47:40>(v5858)
  t424 = extract<39:32>(v5858)
  t425 = extract<31:24>(v5653)
  t426 = extract<23:16>(v5653)
  t427 = extract<15:8>(v5653)
  t428 = extract<63:56>(v5918)
  t429 = extract<55:48>(v5918)
  t430 = extract<47:40>(v5918)
  t431 = extract<39:32>(v5918)
  t432 = extract<31:24>(v5918)
  t433 = extract<23:16>(v5918)
  t434 = extract<15:8>(v5918)
  t435 = extract<63:56>(v5964)
  t436 = extract<55:48>(v5964)
  t437 = extract<47:40>(v5964)
  t438 = extract<39:32>(v5964)
  t439 = extract<31:24>(v5964)
  t440 = extract<23:16>(v5964)
  t441 = extract<15:8>(v5964)
  t442 = extract<63:56>(v5661)
  t443 = extract<55:48>(v5661)
  t444 = extract<47:40>(v5661)
  t445 = extract<39:32>(v5661)
  t446 = extract<63:56>(v6078)
  t447 = extract<55:48>(v6078)
  t448 = extract<47:40>(v6078)
  t449 = extract<39:32>(v6078)
  t450 = extract<31:24>(v6078)
  t451 = extract<23:16>(v6078)
  t452 = extract<15:8>(v6078)
  t453 = extract<63:56>(v6189)
  t454 = extract<55:48>(v6189)
  t455 = extract<47:40>(v6189)
  t456 = extract<39:32>(v6189)
  t457 = extract<31:24>(v6189)
  t458 = extract<23:16>(v6189)
  t459 = extract<15:8>(v6189)
  t460 = extract<31:0>(v6229)
  t461 = (v6254 & 0x7fffffff)
  t462 = (v6239 & 0x7fffffff)
  t463 = extract<31:0>(v6291)
  t464 = (v6298 & 0x7fffffff)
  t465 = -(v6265)
  t466 = (v6309 & 0x7fffffff)
  t467 = -(extract<31:0>(v6352))
  t468 = (0x7fffffff & v6380)
  t469 = (v6389 - v6364)
  t470 = extract<63:56>(v6485)
  t471 = extract<55:48>(v6485)
  t472 = extract<47:40>(v6485)
  t473 = extract<39:32>(v6485)
  t474 = extract<31:24>(v6485)
  t475 = extract<23:16>(v6485)
  t476 = extract<15:8>(v6485)
  t477 = extract<63:56>(v6498)
  t478 = extract<55:48>(v6498)
  t479 = extract<47:40>(v6498)
  t480 = extract<39:32>(v6498)
  t481 = extract<31:24>(v6498)
  t482 = extract<23:16>(v6498)
  t483 = extract<15:8>(v6498)
  t484 = extract<63:56>(v6511)
  t485 = extract<55:48>(v6511)
  t486 = extract<47:40>(v6511)
  t487 = extract<39:32>(v6511)
  t488 = extract<31:24>(v6511)
  t489 = extract<23:16>(v6511)
  t490 = extract<15:8>(v6511)
  t491 = extract<63:56>(v6058)
  t492 = extract<55:48>(v6058)
  t493 = extract<47:40>(v6058)
  t494 = extract<39:32>(v6058)
  t495 = extract<31:24>(v6058)
  t496 = extract<23:16>(v6058)
  t497 = extract<15:8>(v6058)
  t498 = extract<63:56>(v6219)
  t499 = extract<55:48>(v6219)
  t500 = extract<47:40>(v6219)
  t501 = extract<39:32>(v6219)
  t502 = extract<31:24>(v6219)
  t503 = extract<23:16>(v6219)
  t504 = extract<15:8>(v6219)
  t505 = (v6312 + extract<31:0>(v6352))
  t506 = -(v6550)
  t507 = (v6559 & 0x7fffffff)
  t508 = (extract<7:0>(v6411) - ((((((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0) & ((v6573 == 1) ? 0x1 : 0x0)) | (((~(v6477) & ~(v6481)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6411)))
  t509 = zext<?>(v6632)
  t510 = extract<63:56>(v6664)
  t511 = extract<55:48>(v6664)
  t512 = extract<47:40>(v6664)
  t513 = extract<39:32>(v6664)
  t514 = extract<31:24>(v6664)
  t515 = extract<23:16>(v6664)
  t516 = extract<15:8>(v6664)
  t517 = extract<63:56>(v6842)
  t518 = extract<55:48>(v6842)
  t519 = extract<47:40>(v6842)
  t520 = extract<39:32>(v6842)
  t521 = extract<31:24>(v6842)
  t522 = extract<23:16>(v6842)
  t523 = extract<15:8>(v6842)
  t524 = extract<63:56>(v7121)
  t525 = extract<55:48>(v7121)
  t526 = extract<47:40>(v7121)
  t527 = extract<39:32>(v7121)
  t528 = extract<31:24>(v7121)
  t529 = extract<23:16>(v7121)
  t530 = extract<15:8>(v7121)
  t531 = extract<63:56>(v7158)
  t532 = extract<55:48>(v7158)
  t533 = extract<47:40>(v7158)
  t534 = extract<39:32>(v7158)
  t535 = extract<31:24>(v7158)
  t536 = extract<23:16>(v7158)
  t537 = extract<15:8>(v7158)
  t538 = extract<63:56>(v7317)
  t539 = extract<55:48>(v7317)
  t540 = extract<47:40>(v7317)
  t541 = extract<39:32>(v7317)
  t542 = extract<31:24>(v7317)
  t543 = extract<23:16>(v7317)
  t544 = extract<15:8>(v7317)
  t545 = extract<63:56>(v7549)
  t546 = extract<55:48>(v7549)
  t547 = extract<47:40>(v7549)
  t548 = extract<39:32>(v7549)
  t549 = extract<31:24>(v7549)
  t550 = extract<23:16>(v7549)
  t551 = extract<15:8>(v7549)
  t552 = extract<63:56>(v7557)
  t553 = extract<55:48>(v7557)
  t554 = extract<47:40>(v7557)
  t555 = extract<39:32>(v7557)
  t556 = extract<31:24>(v7557)
  t557 = extract<23:16>(v7557)
  t558 = extract<15:8>(v7557)
  t559 = extract<63:56>(v7589)
  t560 = extract<55:48>(v7589)
  t561 = extract<47:40>(v7589)
  t562 = extract<39:32>(v7589)
  t563 = extract<31:24>(v7589)
  t564 = extract<23:16>(v7589)
  t565 = extract<15:8>(v7589)
  t566 = extract<63:56>(v7587)
  t567 = extract<55:48>(v7587)
  t568 = extract<47:40>(v7587)
  t569 = extract<39:32>(v7587)
  t570 = extract<31:24>(v7587)
  t571 = extract<23:16>(v7587)
  t572 = extract<15:8>(v7587)
  t573 = extract<7:0>(v7735)
  t574 = (0x2 * extract<7:0>(v7735))
  t575 = (0x3 * extract<7:0>(v7735))
  t576 = (0x4 * extract<7:0>(v7735))
  t577 = (0x5 * extract<7:0>(v7735))
  t578 = (0x6 * extract<7:0>(v7735))
  t579 = (0x7 * extract<7:0>(v7735))
  t580 = (0x8 * extract<7:0>(v7735))
  t581 = (0x9 * extract<7:0>(v7735))
  t582 = (0xa * extract<7:0>(v7735))
  t583 = (0xb * extract<7:0>(v7735))
  t584 = (0xc * extract<7:0>(v7735))
  t585 = (0xd * extract<7:0>(v7735))
  t586 = (0xe * extract<7:0>(v7735))
  t587 = (0xf * extract<7:0>(v7735))
  t588 = (0x10 * extract<7:0>(v7735))
  t589 = (0x11 * extract<7:0>(v7735))
  t590 = (0x12 * extract<7:0>(v7735))
  t591 = (0x13 * extract<7:0>(v7735))
  t592 = (0x14 * extract<7:0>(v7735))
  t593 = (0x15 * extract<7:0>(v7735))
  t594 = (0x16 * extract<7:0>(v7735))
  t595 = (0x17 * extract<7:0>(v7735))
  t596 = (0x18 * extract<7:0>(v7735))
  t597 = (0x19 * extract<7:0>(v7735))
  t598 = (0x1a * extract<7:0>(v7735))
  t599 = (0x1b * extract<7:0>(v7735))
  t600 = (0x1c * extract<7:0>(v7735))
  t601 = (0x1d * extract<7:0>(v7735))
  t602 = (0x1e * extract<7:0>(v7735))
  t603 = (0x1f * extract<7:0>(v7735))
  t604 = (0x20 * extract<7:0>(v7735))
  t605 = (0x21 * extract<7:0>(v7735))
  t606 = (0x22 * extract<7:0>(v7735))
  t607 = (0x23 * extract<7:0>(v7735))
  t608 = (0x24 * extract<7:0>(v7735))
  t609 = (0x25 * extract<7:0>(v7735))
  t610 = (0x26 * extract<7:0>(v7735))
  t611 = (0x27 * extract<7:0>(v7735))
  t612 = (0x28 * extract<7:0>(v7735))
  t613 = (0x29 * extract<7:0>(v7735))
  t614 = (0x2a * extract<7:0>(v7735))
  t615 = (0x2b * extract<7:0>(v7735))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ac0d3e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142571612: mov rbp, rsp
    rbp = v2770;

    // 0x14257161c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142571628: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142571637: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142571669: mov rsi, rdx
    rsi = v2818;

    // 0x14257167b: mov rdx, rcx
    rdx = v2792;

    // 0x1425716ac: mov rdi, rcx
    rdi = v2921;

    // 0x1425716af: mov r10, rcx
    r10 = v2921;

    // 0x1425716b2: xor rdi, rsi
    rdi = v2923;

    // 0x1425716b9: mov rcx, rdi
    rcx = v2936;

    // 0x1425716c0: mov r15, rdi
    r15 = v2936;

    // 0x1425716d4: mov r9, r10
    r9 = v2927;

    // 0x1425716d7: mov r13, r10
    r13 = v2927;

    // 0x1425716da: xor r9, r8
    r9 = v2965;

    // 0x1425716e1: mov rcx, r9
    rcx = v2978;

    // 0x1425716e8: mov r10, r9
    r10 = v2978;

    // 0x142571707: mov rdi, rbx
    rdi = v2882;

    // 0x142571737: mov r9, r13
    r9 = v2969;

    // 0x14257173a: xor r9, rsi
    r9 = v3077;

    // 0x142571741: mov rcx, r9
    rcx = v3099;

    // 0x142571748: mov r10, r9
    r10 = v3099;

    // 0x142571779: or rcx, r8
    rcx = v3057;

    // 0x14257178a: mov r9, r13
    r9 = v2969;

    // 0x14257178d: xor r9, r8
    r9 = v3202;

    // 0x142571794: mov rcx, r9
    rcx = v3213;

    // 0x14257179b: mov r10, r9
    r10 = v3213;

    // 0x1425717d4: mov rsi, rcx
    rsi = v3294;

    // 0x1425717e1: mov rbx, qword ptr [rbp - 8]
    rbx = v2818;

    // 0x1425717f8: imul r11, rsi
    r11 = v2913;

    // 0x1425717ff: imul r11, r14
    r11 = v3336;

    // 0x142571807: imul r9, rsi
    r9 = v3324;

    // 0x14257180b: mov r13, rsi
    r13 = v3301;

    // 0x142571811: imul r9, r14
    r9 = v3365;

    // 0x142571827: mov r11, rcx
    r11 = v3394;

    // 0x14257183b: mov rax, rbx
    rax = v3305;

    // 0x14257183e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142571846: mov rsi, r8
    rsi = v3420;

    // 0x142571863: mov rcx, r8
    rcx = v3420;

    // 0x1425718aa: imul rbx, r11
    rbx = v3444;

    // 0x1425718b2: imul r10, r13
    r10 = v3510;

    // 0x1425718bc: imul r15, r13
    r15 = v3483;

    // 0x1425718de: mov r12, r8
    r12 = v3420;

    // 0x1425718e8: mov rcx, r12
    rcx = v3596;

    // 0x1425718ef: mov rdx, r12
    rdx = v3596;

    // 0x14257191f: mov rdi, r8
    rdi = v3420;

    // 0x142571929: mov rcx, rdi
    rcx = v3676;

    // 0x142571930: mov r11, rdi
    r11 = v3676;

    // 0x142571944: mov rax, r8
    rax = v3420;

    // 0x14257194e: mov rcx, rax
    rcx = v3716;

    // 0x142571955: mov r13, rax
    r13 = v3716;

    // 0x14257197b: imul r15, r14
    r15 = v3557;

    // 0x14257197f: imul r10, r14
    r10 = v3537;

    // 0x1425719c0: mov rsi, r8
    rsi = v3420;

    // 0x1425719ca: mov rcx, rsi
    rcx = v3871;

    // 0x1425719d1: mov r13, rsi
    r13 = v3871;

    // 0x142571a18: mov rcx, r8
    rcx = v3972;

    // 0x142571a1f: mov r12, r8
    r12 = v3972;

    // 0x142571a53: mov r8, rax
    r8 = v4053;

    // 0x142571a5d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x142571a64: mov rdx, rsi
    rdx = v4073;

    // 0x142571a77: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x142571a7b: mov r11, qword ptr [rcx + 8]
    r11 = v2048;

    // 0x142571a7f: mov rcx, r11
    rcx = v4096;

    // 0x142571a82: mov r12, r11
    r12 = v4096;

    // 0x142571a89: sub rcx, rsi
    rcx = v4098;

    // 0x142571a8c: mov r14, rsi
    r14 = v4073;

    // 0x142571a8f: and rcx, rax
    rcx = t1;

    // 0x142571a96: mov rax, qword ptr [rbp - 8]
    rax = v2818;

    // 0x142571aae: sub r11, rdi
    r11 = v4154;

    // 0x142571ab1: imul r11, rax
    r11 = v4156;

    // 0x142571ab5: mov rsi, r12
    rsi = v4100;

    // 0x142571ab8: shr rsi, 0x27
    rsi = t2;

    // 0x142571abc: mov r8, r14
    r8 = v4121;

    // 0x142571ac6: adc esi, 0
    rsi = t3;

    // 0x142571acd: adc esi, -1
    rsi = t4;

    // 0x142571ad0: sub esi, r8d
    rsi = t4;

    // 0x142571ad3: shl rsi, 0x27
    rsi = t5;

    // 0x142571ad7: or rsi, rcx
    rsi = t6;

    // 0x142571ae4: mov r8, rsi
    r8 = v4235;

    // 0x142571ae7: xor r8, rdx
    r8 = t7;

    // 0x142571aea: imul r8, rdx
    r8 = t8;

    // 0x142571aee: mov rcx, r8
    rcx = v4253;

    // 0x142571af1: shr rcx, 0x3c
    rcx = t9;

    // 0x142571af5: mov rax, r8
    rax = v4253;

    // 0x142571af8: shr rax, 0x20
    rax = t10;

    // 0x142571afc: shr rax, cl
    rax = t11;

    // 0x142571aff: xor rax, r8
    rax = t12;

    // 0x142571b0c: mov r12, rsi
    r12 = v4235;

    // 0x142571b0f: xor r12, r8
    r12 = t13;

    // 0x142571b12: imul r12, r8
    r12 = t14;

    // 0x142571b16: mov rcx, r12
    rcx = v4300;

    // 0x142571b19: shr rcx, 0x3c
    rcx = t15;

    // 0x142571b1d: mov r13, r12
    r13 = v4300;

    // 0x142571b20: shr r13, 0x20
    r13 = t16;

    // 0x142571b24: shr r13, cl
    r13 = t17;

    // 0x142571b27: imul rax, rdx
    rax = t18;

    // 0x142571b2b: xor r13, r12
    r13 = t19;

    // 0x142571b2e: imul r13, r8
    r13 = t20;

    // 0x142571b32: add r11, rdi
    r11 = v4164;

    // 0x142571b35: mov r8, rax
    r8 = v4329;

    // 0x142571b38: xor r8, r13
    r8 = t21;

    // 0x142571b42: sub r8, r11
    r8 = t22;

    // 0x142571b4f: mov rax, rsi
    rax = v4235;

    // 0x142571b52: xor rax, r12
    rax = t23;

    // 0x142571b55: imul rax, r12
    rax = t24;

    // 0x142571b59: mov rcx, rax
    rcx = v4391;

    // 0x142571b5c: shr rcx, 0x3c
    rcx = t25;

    // 0x142571b60: mov rdx, rax
    rdx = v4391;

    // 0x142571b63: shr rdx, 0x20
    rdx = t26;

    // 0x142571b67: shr rdx, cl
    rdx = t27;

    // 0x142571b74: add rcx, r8
    rcx = t28;

    // 0x142571b7b: xor rdx, rax
    rdx = t29;

    // 0x142571b7e: imul rdx, r12
    rdx = t30;

    // 0x142571b82: xor rdx, r13
    rdx = t31;

    // 0x142571b8f: mov r8, rsi
    r8 = v4235;

    // 0x142571b92: xor r8, rax
    r8 = t32;

    // 0x142571b95: imul r8, rax
    r8 = t33;

    // 0x142571b99: mov rcx, r8
    rcx = v4470;

    // 0x142571b9c: shr rcx, 0x3c
    rcx = t34;

    // 0x142571ba0: mov r12, r8
    r12 = v4470;

    // 0x142571ba3: shr r12, 0x20
    r12 = t35;

    // 0x142571ba7: shr r12, cl
    r12 = t36;

    // 0x142571bb4: xor rcx, rdx
    rcx = t37;

    // 0x142571bb7: xor r12, r8
    r12 = t38;

    // 0x142571bba: imul r12, rax
    r12 = t39;

    // 0x142571bbe: xor r12, r13
    r12 = t40;

    // 0x142571bcb: xor rax, r12
    rax = t41;

    // 0x142571bce: or rax, rcx
    rax = t42;

    // 0x142571bd1: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x142571bd5: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142571bdc: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142571bef: mov rdi, qword ptr [rax + 0x50]
    rdi = v2054;

    // 0x142571bf3: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142571c01: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142571c0f: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x142571c1d: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x142571c2b: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142571c39: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142571c4e: mov rax, qword ptr [rbp - 0x28]
    rax = v3344;

    // 0x142571c61: sete r9b
    r9 = t43;

    // 0x142571c6f: xor rsi, rax
    rsi = t44;

    // 0x142571c72: imul rsi, rax
    rsi = t45;

    // 0x142571c76: mov rcx, rsi
    rcx = v4693;

    // 0x142571c79: shr rcx, 0x3c
    rcx = t46;

    // 0x142571c7d: mov r8, rsi
    r8 = v4693;

    // 0x142571c80: shr r8, 0x20
    r8 = t47;

    // 0x142571c84: shr r8, cl
    r8 = t48;

    // 0x142571c8b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3635;

    // 0x142571c93: xor r8, rsi
    r8 = t49;

    // 0x142571c96: imul r8, rax
    r8 = t50;

    // 0x142571c9a: xor r8, r13
    r8 = t51;

    // 0x142571c9d: mov r14, qword ptr [rbp - 0x18]
    r14 = v3394;

    // 0x142571ca1: and r9b, r14b
    r9 = t52;

    // 0x142571cb6: sete cl
    rcx = t53;

    // 0x142571cb9: movzx eax, r9b
    rax = t54;

    // 0x142571cbd: and ecx, eax
    rcx = t55;

    // 0x142571cbf: mov rdx, rcx
    rdx = v4783;

    // 0x142571cd0: mov r10, rbx
    r10 = v4722;

    // 0x142571cd3: xor r10, r9
    r10 = v4803;

    // 0x142571cda: mov rcx, r10
    rcx = v4814;

    // 0x142571ce1: mov r8, r10
    r8 = v4814;

    // 0x142571cf5: mov r15, rbx
    r15 = v4722;

    // 0x142571cf8: xor rbx, rsi
    rbx = v4843;

    // 0x142571cff: mov rcx, rbx
    rcx = v4854;

    // 0x142571d06: mov rax, rbx
    rax = v4854;

    // 0x142571d38: mov r9, r15
    r9 = v4845;

    // 0x142571d3b: xor r9, r8
    r9 = v4921;

    // 0x142571d42: mov rcx, r9
    rcx = v4932;

    // 0x142571d49: mov r10, r9
    r10 = v4932;

    // 0x142571d6a: mov r10, qword ptr [rbp - 0x10]
    r10 = v4422;

    // 0x142571d6e: imul r10, rdx
    r10 = t56;

    // 0x142571d8c: mov r8, r15
    r8 = v4845;

    // 0x142571d8f: xor r8, rsi
    r8 = v5010;

    // 0x142571d96: mov rcx, r8
    rcx = v5032;

    // 0x142571d9d: mov r9, r8
    r9 = v5032;

    // 0x142571dc3: mov r9, rdx
    r9 = v5096;

    // 0x142571dd0: mov r8, r15
    r8 = v4845;

    // 0x142571dd3: xor r8, rsi
    r8 = v5100;

    // 0x142571dda: mov rcx, r8
    rcx = v5111;

    // 0x142571de1: mov rdx, r8
    rdx = v5111;

    // 0x142571e03: mov rcx, r10
    rcx = v4990;

    // 0x142571e06: add rcx, r11
    rcx = t57;

    // 0x142571e09: mov rax, rdx
    rax = v5171;

    // 0x142571e0c: sub rax, rcx
    rax = t58;

    // 0x142571e0f: mov r8, rcx
    r8 = v5191;

    // 0x142571e1c: add r10, rax
    r10 = t59;

    // 0x142571e29: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2969;

    // 0x142571e2d: xor rdx, rax
    rdx = v5221;

    // 0x142571e34: mov rcx, rdx
    rcx = v5232;

    // 0x142571e3b: mov rsi, rdx
    rsi = v5232;

    // 0x142571e54: mov r15, qword ptr [rbp - 0x40]
    r15 = v2880;

    // 0x142571e62: lea rbx, [r8 + r10]
    rbx = v5209;

    // 0x142571e70: sub r14, rbx
    r14 = t60;

    // 0x142571e7a: imul r14, rax
    r14 = v5309;

    // 0x142571e7e: sub rsi, r8
    rsi = t61;

    // 0x142571e81: sub rsi, r10
    rsi = v5334;

    // 0x142571e84: sub rsi, r14
    rsi = t62;

    // 0x142571e91: add rax, rsi
    rax = t63;

    // 0x142571e9e: mov r8, rdi
    r8 = v4583;

    // 0x142571ea1: xor r8, rsi
    r8 = t64;

    // 0x142571ea4: imul r8, rsi
    r8 = t65;

    // 0x142571ea8: mov rcx, r8
    rcx = v5379;

    // 0x142571eab: shr rcx, 0x3c
    rcx = t66;

    // 0x142571eaf: mov r9, r8
    r9 = v5379;

    // 0x142571eb2: shr r9, 0x20
    r9 = t67;

    // 0x142571eb6: shr r9, cl
    r9 = t68;

    // 0x142571ec3: mov rdx, rdi
    rdx = v4583;

    // 0x142571ec6: xor rdx, r11
    rdx = t69;

    // 0x142571ec9: imul rdx, r11
    rdx = t70;

    // 0x142571ecd: mov rcx, rdx
    rcx = v5419;

    // 0x142571ed0: shr rcx, 0x3c
    rcx = t71;

    // 0x142571ed4: mov r13, rdx
    r13 = v5419;

    // 0x142571ed7: shr r13, 0x20
    r13 = t72;

    // 0x142571edb: shr r13, cl
    r13 = t73;

    // 0x142571ede: xor r9, r8
    r9 = t74;

    // 0x142571ee1: imul r9, rsi
    r9 = t75;

    // 0x142571ee5: xor r13, rdx
    r13 = t76;

    // 0x142571ee8: imul r13, r11
    r13 = t77;

    // 0x142571eec: xor r13, r9
    r13 = t78;

    // 0x142571ef9: xor rsi, r13
    rsi = t79;

    // 0x142571f06: mov r8, rdi
    r8 = v4583;

    // 0x142571f09: xor r8, rdx
    r8 = t80;

    // 0x142571f0c: imul r8, rdx
    r8 = t81;

    // 0x142571f10: mov rcx, r8
    rcx = v5497;

    // 0x142571f13: shr rcx, 0x3c
    rcx = t82;

    // 0x142571f17: mov r11, r8
    r11 = v5497;

    // 0x142571f1a: shr r11, 0x20
    r11 = t83;

    // 0x142571f1e: shr r11, cl
    r11 = t84;

    // 0x142571f21: xor r11, r8
    r11 = t85;

    // 0x142571f24: imul r11, rdx
    r11 = t86;

    // 0x142571f28: xor r11, r9
    r11 = t87;

    // 0x142571f35: xor r8, r11
    r8 = t88;

    // 0x142571f42: mov r11, rdi
    r11 = v4583;

    // 0x142571f45: xor r11, rdx
    r11 = t89;

    // 0x142571f48: imul r11, rdx
    r11 = t90;

    // 0x142571f4c: mov rcx, r11
    rcx = v5564;

    // 0x142571f4f: shr rcx, 0x3c
    rcx = t91;

    // 0x142571f53: mov r13, r11
    r13 = v5564;

    // 0x142571f56: shr r13, 0x20
    r13 = t92;

    // 0x142571f5a: shr r13, cl
    r13 = t93;

    // 0x142571f5d: or r8, rsi
    r8 = t94;

    // 0x142571f60: xor r13, r11
    r13 = t95;

    // 0x142571f63: imul r13, rdx
    r13 = t96;

    // 0x142571f67: xor r13, r9
    r13 = t97;

    // 0x142571f74: xor rcx, r13
    rcx = t98;

    // 0x142571f77: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3363;

    // 0x142571f7e: imul rax, rdx
    rax = v5360;

    // 0x142571f82: mov r11, rdx
    r11 = v5629;

    // 0x142571f85: or rcx, r8
    rcx = t99;

    // 0x142571f8d: sete cl
    rcx = t100;

    // 0x142571f90: and ecx, r15d
    rcx = t101;

    // 0x142571f93: mov rsi, rcx
    rsi = v5654;

    // 0x142571fa0: xor rdi, rdx
    rdi = t102;

    // 0x142571fa3: imul rdi, rdx
    rdi = t103;

    // 0x142571fa7: mov rcx, rdi
    rcx = v5672;

    // 0x142571faa: shr rcx, 0x3c
    rcx = t104;

    // 0x142571fae: mov r8, rdi
    r8 = v5672;

    // 0x142571fb1: shr r8, 0x20
    r8 = t105;

    // 0x142571fb5: shr r8, cl
    r8 = t106;

    // 0x142571fb8: xor r8, rdi
    r8 = t107;

    // 0x142571fbb: imul r8, rdx
    r8 = t108;

    // 0x142571fbf: xor r8, r9
    r8 = t109;

    // 0x142571fc6: mov rcx, r8
    rcx = v5712;

    // 0x142571fc9: sub rcx, qword ptr [rbp - 0x10]
    rcx = t110;

    // 0x142571fcd: sub rcx, r10
    rcx = v5732;

    // 0x142571fd0: sub rcx, r14
    rcx = t111;

    // 0x142571fd3: sub rcx, rax
    rcx = t112;

    // 0x142571fe0: add rdx, rcx
    rdx = t113;

    // 0x142571fe3: add rbx, qword ptr [rbp - 0x78]
    rbx = t114;

    // 0x142571fe7: add rbx, r14
    rbx = t115;

    // 0x142571fea: add rbx, rax
    rbx = t116;

    // 0x142571ff7: add rax, rbx
    rax = t117;

    // 0x142571ffa: imul rdx, rsi
    rdx = t118;

    // 0x142571ffe: add rax, rdx
    rax = t119;

    // 0x142572005: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3277;

    // 0x14257200c: or rcx, qword ptr [rbp - 0x118]
    rcx = v2837;

    // 0x142572013: mov rax, qword ptr [rbp - 0xf8]
    rax = v3064;

    // 0x14257201a: or rax, rcx
    rax = v5833;

    // 0x14257201d: or rax, rsi
    rax = v5661;

    // 0x142572020: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3173;

    // 0x142572024: or rdx, rax
    rdx = v5849;

    // 0x142572027: mov rcx, qword ptr [rbp - 8]
    rcx = v2818;

    // 0x142572031: mov rax, r12
    rax = v4667;

    // 0x142572037: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4096;

    // 0x14257203b: sub rcx, rax
    rcx = v5891;

    // 0x14257203e: imul rcx, rdx
    rcx = t120;

    // 0x142572042: mov rdi, rdx
    rdi = v5858;

    // 0x142572049: add rcx, rax
    rcx = v5901;

    // 0x142572050: mov rax, qword ptr [rbp - 0xc8]
    rax = v3934;

    // 0x14257205e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4036;

    // 0x142572065: mov rax, qword ptr [rbp - 0x28]
    rax = v4783;

    // 0x142572069: or rax, qword ptr [rbp - 0xa0]
    rax = t121;

    // 0x142572070: or rcx, rax
    rcx = t122;

    // 0x142572077: mov r9, qword ptr [rbp - 0x20]
    r9 = v5317;

    // 0x14257207b: mov r8, r9
    r8 = v5982;

    // 0x14257207e: or r8, rsi
    r8 = t123;

    // 0x142572081: mov r10, rsi
    r10 = v5661;

    // 0x142572088: mov rsi, r11
    rsi = v5640;

    // 0x14257208f: or r8, r11
    r8 = t124;

    // 0x142572092: or r8, rcx
    r8 = t125;

    // 0x142572095: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5142;

    // 0x142572099: or r8, rdx
    r8 = v6026;

    // 0x1425720a6: imul rcx, r8
    rcx = t126;

    // 0x1425720b4: add r11, rcx
    r11 = t127;

    // 0x1425720b7: imul r11, qword ptr [rbp - 0xb0]
    r11 = t128;

    // 0x1425720bf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4557;

    // 0x1425720c3: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4845;

    // 0x1425720ca: sub rcx, r15
    rcx = v6062;

    // 0x1425720cd: imul rcx, rdi
    rcx = t129;

    // 0x1425720d1: add rcx, r15
    rcx = v6074;

    // 0x1425720e6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4585;

    // 0x1425720ed: sub r15, rdi
    r15 = t130;

    // 0x1425720f0: imul r15, rax
    r15 = t131;

    // 0x1425720f4: sub rcx, rdi
    rcx = t130;

    // 0x1425720f7: mov rax, rdi
    rax = v6103;

    // 0x1425720fa: sub rcx, r15
    rcx = t132;

    // 0x142572101: add rcx, r15
    rcx = v6113;

    // 0x14257210e: imul rdi, rax
    rdi = t133;

    // 0x142572112: add rax, rcx
    rax = t134;

    // 0x142572115: sub rdi, rcx
    rdi = t135;

    // 0x142572118: imul rdi, r9
    rdi = v6161;

    // 0x14257211c: add rax, rdi
    rax = t136;

    // 0x14257211f: add rdi, rcx
    rdi = t137;

    // 0x142572122: or rsi, r10
    rsi = t138;

    // 0x142572129: neg rdi
    rdi = t139;

    // 0x14257212c: imul rdi, rsi
    rdi = t140;

    // 0x142572130: add rdi, rax
    rdi = t141;

    // 0x142572136: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4637;

    // 0x14257213d: or eax, esi
    rax = t142;

    // 0x14257213f: lea r9d, [r12 + rsi]
    r9 = t143;

    // 0x142572143: mov ecx, r9d
    rcx = t143;

    // 0x14257214f: mov r10d, esi
    r10 = t144;

    // 0x142572152: and r10d, r15d
    r10 = t145;

    // 0x142572155: and ecx, r15d
    rcx = t146;

    // 0x14257215b: mov r13, r12
    r13 = v4667;

    // 0x142572162: mov r14, rsi
    r14 = v6229;

    // 0x142572165: shr r14, 0x1f
    r14 = t147;

    // 0x142572169: mov edx, r14d
    rdx = t148;

    // 0x14257216c: and edx, r15d
    rdx = t149;

    // 0x14257216f: lea eax, [r14 + r13]
    rax = t150;

    // 0x142572173: or r14d, r13d
    r14 = t151;

    // 0x142572184: seta r10b
    r10 = t152;

    // 0x142572188: add eax, ebx
    rax = t150;

    // 0x14257218a: mov ecx, eax
    rcx = t150;

    // 0x14257218c: and ecx, r15d
    rcx = t153;

    // 0x142572192: sub eax, r10d
    rax = t154;

    // 0x142572195: and r15d, eax
    r15 = t155;

    // 0x142572198: shl rax, 0x1f
    rax = t156;

    // 0x14257219c: or r9, rax
    r9 = v6397;

    // 0x14257219f: shr rsi, 0x3e
    rsi = t157;

    // 0x1425721aa: or al, sil
    rax = t158;

    // 0x1425721af: seta dl
    rdx = t159;

    // 0x1425721c8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x1425721cc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5812;

    // 0x1425721d3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5918;

    // 0x1425721db: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6078;

    // 0x1425721ee: mov r11, rcx
    r11 = v6483;

    // 0x1425721f1: seta cl
    rcx = t160;

    // 0x1425721f4: add r14d, r10d
    r14 = t161;

    // 0x1425721f7: neg r14d
    r14 = t162;

    // 0x142572201: sete dl
    rdx = t163;

    // 0x142572204: add r12b, sil
    r12 = t158;

    // 0x142572207: add r12b, bl
    r12 = t158;

    // 0x14257220a: and r10b, dl
    r10 = t164;

    // 0x14257220d: or r10b, cl
    r10 = t165;

    // 0x142572210: add r10b, al
    r10 = t166;

    // 0x142572213: sub r12b, r10b
    r12 = t167;

    // 0x142572220: and rax, r9
    rax = t168;

    // 0x142572223: movzx ecx, r12b
    rcx = t169;

    // 0x142572227: shl rcx, 0x3e
    rcx = t170;

    // 0x14257222b: or rax, rcx
    rax = t171;

    // 0x14257222e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4598;

    // 0x142572235: sub rcx, rax
    rcx = t172;

    // 0x142572238: imul rcx, qword ptr [rbp - 0x38]
    rcx = t173;

    // 0x14257223d: add rcx, rax
    rcx = t174;

    // 0x142572255: mov r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x142572260: mov r10, qword ptr [rbp - 0x68]
    r10 = v5964;

    // 0x142572272: mov rax, r10
    rax = v6695;

    // 0x142572279: add rax, rdx
    rax = v6689;

    // 0x1425722a0: add rcx, r10
    rcx = v6715;

    // 0x1425722a3: mov r12, qword ptr [rbp - 0x18]
    r12 = v5142;

    // 0x1425722ab: sub r10, rcx
    r10 = v6715;

    // 0x1425722ae: add rdx, r10
    rdx = v6749;

    // 0x1425722b1: add r9, r10
    r9 = v6749;

    // 0x1425722b4: add rcx, rax
    rcx = v6707;

    // 0x1425722b7: mov r10, qword ptr [rbp - 0x20]
    r10 = v5317;

    // 0x1425722bf: sub r9, rdx
    r9 = v6765;

    // 0x1425722c2: add rcx, rdx
    rcx = v6783;

    // 0x1425722ca: add rcx, r9
    rcx = v6803;

    // 0x1425722de: imul rax, r8
    rax = t175;

    // 0x1425722ec: add rcx, rax
    rcx = t176;

    // 0x1425722ef: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t177;

    // 0x1425722fe: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x142572302: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3796;

    // 0x142572323: add rdx, qword ptr [rbp - 0xf0]
    rdx = t178;

    // 0x14257232a: mov r8, qword ptr [rbp - 0x98]
    r8 = v4053;

    // 0x142572335: add rax, rcx
    rax = v6857;

    // 0x142572338: mov rcx, rax
    rcx = v6895;

    // 0x14257234b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4136;

    // 0x142572352: imul rdi, r14
    rdi = v6915;

    // 0x142572356: mov rsi, rcx
    rsi = v6905;

    // 0x14257235c: add rdx, rsi
    rdx = t179;

    // 0x14257235f: mov r15, qword ptr [rbp - 0x28]
    r15 = v4783;

    // 0x142572363: imul rdx, r15
    rdx = t180;

    // 0x14257236e: sub rcx, rdx
    rcx = t181;

    // 0x14257237b: add r9, rcx
    r9 = t182;

    // 0x142572396: add rbx, r11
    rbx = v6993;

    // 0x142572399: imul rbx, r14
    rbx = v6995;

    // 0x1425723ad: imul r14, r15
    r14 = t183;

    // 0x1425723b1: mov rcx, r12
    rcx = v6743;

    // 0x1425723b8: sub r11, r14
    r11 = t184;

    // 0x1425723c5: add r15, r11
    r15 = t185;

    // 0x1425723cc: mov r13, qword ptr [rbp - 0x100]
    r13 = v4624;

    // 0x1425723e5: add r8, r13
    r8 = v7057;

    // 0x1425723f2: imul r12, r13
    r12 = t186;

    // 0x142572404: add r12, r13
    r12 = v7079;

    // 0x142572407: imul r12, r10
    r12 = v7089;

    // 0x14257240b: add r8, r12
    r8 = t187;

    // 0x14257240e: sub r13, r12
    r13 = t188;

    // 0x142572411: imul r13, qword ptr [rbp - 8]
    r13 = t189;

    // 0x142572416: add r13, r8
    r13 = t190;

    // 0x142572419: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x142572425: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4650;

    // 0x14257242c: mov r8, qword ptr [rbp - 0x108]
    r8 = v4669;

    // 0x142572433: sub rcx, r8
    rcx = v7142;

    // 0x142572436: imul rcx, qword ptr [rbp - 0x38]
    rcx = t191;

    // 0x14257243b: add rcx, r8
    rcx = v7154;

    // 0x142572446: sub rsi, rdx
    rsi = t192;

    // 0x142572449: sub rsi, r9
    rsi = v7177;

    // 0x142572456: add rcx, rsi
    rcx = t193;

    // 0x142572459: imul rcx, r10
    rcx = v7195;

    // 0x14257245d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5712;

    // 0x142572461: sub rsi, rax
    rsi = t194;

    // 0x142572464: sub rsi, rdi
    rsi = t195;

    // 0x142572467: sub rsi, rdx
    rsi = t196;

    // 0x14257246a: sub rsi, r9
    rsi = v7225;

    // 0x14257246d: sub rsi, rcx
    rsi = t197;

    // 0x14257247a: add r8, rsi
    r8 = t198;

    // 0x14257247d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4544;

    // 0x142572487: add rax, rdx
    rax = t199;

    // 0x14257248a: add rax, r9
    rax = v7277;

    // 0x14257248d: add rax, rcx
    rax = t200;

    // 0x14257249a: add rcx, rax
    rcx = t201;

    // 0x14257249d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5661;

    // 0x1425724a1: imul r8, rdi
    r8 = t202;

    // 0x1425724a5: add rcx, r8
    rcx = t203;

    // 0x1425724c9: sub r11, r15
    r11 = v7035;

    // 0x1425724d6: add rax, r11
    rax = t204;

    // 0x1425724d9: imul rax, r10
    rax = v7375;

    // 0x1425724dd: sub r11, rax
    r11 = t205;

    // 0x1425724ea: add rcx, r11
    rcx = t206;

    // 0x1425724ed: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7397;

    // 0x1425724fc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4053;

    // 0x142572507: sub r11, rcx
    r11 = t207;

    // 0x14257250a: add r11, rdx
    r11 = t208;

    // 0x14257250d: imul r11, rdi
    r11 = t209;

    // 0x142572511: add rsi, qword ptr [rbp - 0x80]
    rsi = v2792;

    // 0x142572518: add rsi, r14
    rsi = t210;

    // 0x14257251b: add rsi, r15
    rsi = v7453;

    // 0x14257251e: add rsi, rax
    rsi = t211;

    // 0x142572521: add rsi, rcx
    rsi = t212;

    // 0x142572524: add rsi, r11
    rsi = t213;

    // 0x142572527: add rsi, qword ptr [rbp - 0x10]
    rsi = t214;

    // 0x142572535: add rax, rsi
    rax = t215;

    // 0x14257253f: pop rbp
    rbp = v2057;

    // 0x1403e0dac: mov rsp, r12
    rsp = v7129;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6498;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6511;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6058;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6219;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6664;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6807;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6842;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7121;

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
    rdx = v7158;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7543;

    // 0x14014ff7b: mov rax, rcx
    rax = v7537;

    // 0x14014ff88: mov r10, rsi
    r10 = v7671;

    // 0x14014ff8b: imul r10, r8
    r10 = t216;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7679;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t217;

    // 0x14014ff96: mov rcx, r10
    rcx = v7679;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t218;

    // 0x14014ff9d: shr rbx, cl
    rbx = t219;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7593;

    // 0x14014ffa3: xor rbx, r10
    rbx = t220;

    // 0x14014ffa6: imul rbx, r8
    rbx = t221;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t222;

    // 0x14014ffad: shl rax, 0x30
    rax = t223;

    // 0x14014ffb1: or rax, r9
    rax = t224;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t225;

    // 0x14014ffc9: neg rcx
    rcx = t226;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t227;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t228;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t229;

    // 0x14014fff8: imul rdx, rbx
    rdx = t230;

    // 0x140150003: sub r9, rdx
    r9 = t231;

    // 0x140150006: mov rdx, rax
    rdx = v7735;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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

    // 0x1403cf7da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ac0d4f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ac0d60: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142571611: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142571624: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x142571630: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14257164b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3c6371e858e004b;

    // 0x142571652: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2837;

    // 0x142571666: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x3c6371e858e004c;

    // 0x14257166c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x142571722: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3064;

    // 0x142571733: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2969;

    // 0x14257175c: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3014;

    // 0x142571773: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3173;

    // 0x1425717bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425717c3: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3277;

    // 0x142571803: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3344;

    // 0x142571821: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7a9ef4a4be19d37a;

    // 0x14257182a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3394;

    // 0x1425718ae: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3363;

    // 0x1425718da: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x14257190a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3635;

    // 0x142571977: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2880;

    // 0x142571986: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0xf0;
    *(uint8_t*)0x7fff001fed16 = 0x9c;
    *(uint8_t*)0x7fff001fed15 = 0xfc;
    *(uint8_t*)0x7fff001fed14 = 0xa7;
    *(uint8_t*)0x7fff001fed13 = 0x8e;
    *(uint8_t*)0x7fff001fed12 = 0x1;
    *(uint8_t*)0x7fff001fed11 = 0xbf;
    *(uint64_t*)0x7fff001fed10 = v3796;

    // 0x1425719af: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3847;

    // 0x1425719f7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3934;

    // 0x142571a3f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8a1fdb6d807f05c9;

    // 0x142571a45: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4036;

    // 0x142571a56: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4053;

    // 0x142571a85: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t316;
    *(uint8_t*)0x7fff001fedd6 = t317;
    *(uint8_t*)0x7fff001fedd5 = t318;
    *(uint8_t*)0x7fff001fedd4 = t319;
    *(uint8_t*)0x7fff001fedd3 = t320;
    *(uint8_t*)0x7fff001fedd2 = t321;
    *(uint8_t*)0x7fff001fedd1 = t322;
    *(uint64_t*)0x7fff001fedd0 = v4096;

    // 0x142571a9d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4136;

    // 0x142571ac3: cmp rcx, rdx
    *(bytes<0>*)<sym> = v4123;

    // 0x142571ac6: adc esi, 0
    *(bytes<0>*)<sym> = t323;

    // 0x142571ac9: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142571acd: adc esi, -1
    *(bytes<0>*)<sym> = t324;

    // 0x142571b3b: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t325;
    *(uint8_t*)0x7fff001fed46 = t326;
    *(uint8_t*)0x7fff001fed45 = t327;
    *(uint8_t*)0x7fff001fed44 = t328;
    *(uint8_t*)0x7fff001fed43 = t329;
    *(uint8_t*)0x7fff001fed42 = t330;
    *(uint8_t*)0x7fff001fed41 = t331;
    *(uint64_t*)0x7fff001fed40 = v4354;

    // 0x142571b77: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v4422;

    // 0x142571bd8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x2f;
    *(uint8_t*)0x7fff001fedbe = 0x42;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x8d;
    *(uint8_t*)0x7fff001fedbb = 0x7c;
    *(uint8_t*)0x7fff001fedba = 0x7c;
    *(uint8_t*)0x7fff001fedb9 = 0x3e;
    *(uint64_t*)0x7fff001fedb8 = v4544;

    // 0x142571be0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t339;
    *(uint8_t*)0x7fff001fedde = t340;
    *(uint8_t*)0x7fff001feddd = t341;
    *(uint8_t*)0x7fff001feddc = t342;
    *(uint8_t*)0x7fff001feddb = t343;
    *(uint8_t*)0x7fff001fedda = t344;
    *(uint8_t*)0x7fff001fedd9 = t345;
    *(uint64_t*)0x7fff001fedd8 = v4557;

    // 0x142571be8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4570;

    // 0x142571bfa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t346;
    *(uint8_t*)0x7fff001fed7e = t347;
    *(uint8_t*)0x7fff001fed7d = t348;
    *(uint8_t*)0x7fff001fed7c = t349;
    *(uint8_t*)0x7fff001fed7b = t350;
    *(uint8_t*)0x7fff001fed7a = t351;
    *(uint8_t*)0x7fff001fed79 = t352;
    *(uint64_t*)0x7fff001fed78 = v4585;

    // 0x142571c08: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t353;
    *(uint8_t*)0x7fff001fed66 = t354;
    *(uint8_t*)0x7fff001fed65 = t355;
    *(uint8_t*)0x7fff001fed64 = t356;
    *(uint8_t*)0x7fff001fed63 = t357;
    *(uint8_t*)0x7fff001fed62 = t358;
    *(uint8_t*)0x7fff001fed61 = t359;
    *(uint64_t*)0x7fff001fed60 = v4598;

    // 0x142571c16: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t360;
    *(uint8_t*)0x7fff001fed56 = t361;
    *(uint8_t*)0x7fff001fed55 = t362;
    *(uint8_t*)0x7fff001fed54 = t363;
    *(uint8_t*)0x7fff001fed53 = t364;
    *(uint8_t*)0x7fff001fed52 = t365;
    *(uint8_t*)0x7fff001fed51 = t366;
    *(uint64_t*)0x7fff001fed50 = v4611;

    // 0x142571c24: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t367;
    *(uint8_t*)0x7fff001fed36 = t368;
    *(uint8_t*)0x7fff001fed35 = t369;
    *(uint8_t*)0x7fff001fed34 = t370;
    *(uint8_t*)0x7fff001fed33 = t371;
    *(uint8_t*)0x7fff001fed32 = t372;
    *(uint8_t*)0x7fff001fed31 = t373;
    *(uint64_t*)0x7fff001fed30 = v4624;

    // 0x142571c32: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t374;
    *(uint8_t*)0x7fff001fed76 = t375;
    *(uint8_t*)0x7fff001fed75 = t376;
    *(uint8_t*)0x7fff001fed74 = t377;
    *(uint8_t*)0x7fff001fed73 = t378;
    *(uint8_t*)0x7fff001fed72 = t379;
    *(uint8_t*)0x7fff001fed71 = t380;
    *(uint64_t*)0x7fff001fed70 = v4637;

    // 0x142571c40: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t381;
    *(uint8_t*)0x7fff001fed26 = t382;
    *(uint8_t*)0x7fff001fed25 = t383;
    *(uint8_t*)0x7fff001fed24 = t384;
    *(uint8_t*)0x7fff001fed23 = t385;
    *(uint8_t*)0x7fff001fed22 = t386;
    *(uint8_t*)0x7fff001fed21 = t387;
    *(uint64_t*)0x7fff001fed20 = v4650;

    // 0x142571c5a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4669;

    // 0x142571c8f: mov qword ptr [r10 + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4724;

    // 0x142571cae: cmp r8, rax
    *(bytes<0>*)<sym> = t388;

    // 0x142571cb9: movzx eax, r9b
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x142571cbd: and ecx, eax
    *(bytes<0>*)<sym> = t391;

    // 0x142571cc2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v4783;

    // 0x142571d85: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4845;

    // 0x142571dbd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb834ab11f6cae12c;

    // 0x142571df1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5142;

    // 0x142571dff: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0x84;
    *(uint8_t*)0x7fff001fede5 = 0x8d;
    *(uint8_t*)0x7fff001fede4 = 0x76;
    *(uint8_t*)0x7fff001fede3 = 0x77;
    *(uint8_t*)0x7fff001fede2 = 0x85;
    *(uint8_t*)0x7fff001fede1 = 0x4f;
    *(uint64_t*)0x7fff001fede0 = v5171;

    // 0x142571e5e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
    *(uint64_t*)0x7fff001fee20 = v5209;

    // 0x142571e76: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5317;

    // 0x142571f90: and ecx, r15d
    *(bytes<0>*)<sym> = t406;

    // 0x142571fc2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v5712;

    // 0x142572001: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v5812;

    // 0x142572045: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t421;
    *(uint8_t*)0x7fff001fedfe = t422;
    *(uint8_t*)0x7fff001fedfd = t423;
    *(uint8_t*)0x7fff001fedfc = t424;
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint64_t*)0x7fff001fedf8 = v5858;

    // 0x14257204c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t428;
    *(uint8_t*)0x7fff001fedd6 = t429;
    *(uint8_t*)0x7fff001fedd5 = t430;
    *(uint8_t*)0x7fff001fedd4 = t431;
    *(uint8_t*)0x7fff001fedd3 = t432;
    *(uint8_t*)0x7fff001fedd2 = t433;
    *(uint8_t*)0x7fff001fedd1 = t434;
    *(uint64_t*)0x7fff001fedd0 = v5918;

    // 0x142572073: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t435;
    *(uint8_t*)0x7fff001fedce = t436;
    *(uint8_t*)0x7fff001fedcd = t437;
    *(uint8_t*)0x7fff001fedcc = t438;
    *(uint8_t*)0x7fff001fedcb = t439;
    *(uint8_t*)0x7fff001fedca = t440;
    *(uint8_t*)0x7fff001fedc9 = t441;
    *(uint64_t*)0x7fff001fedc8 = v5964;

    // 0x142572084: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t442;
    *(uint8_t*)0x7fff001fedf6 = t443;
    *(uint8_t*)0x7fff001fedf5 = t444;
    *(uint8_t*)0x7fff001fedf4 = t445;
    *(uint8_t*)0x7fff001fedf3 = t425;
    *(uint8_t*)0x7fff001fedf2 = t426;
    *(uint8_t*)0x7fff001fedf1 = t427;
    *(uint64_t*)0x7fff001fedf0 = v5661;

    // 0x14257208b: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5640;

    // 0x1425720d4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t446;
    *(uint8_t*)0x7fff001fedde = t447;
    *(uint8_t*)0x7fff001feddd = t448;
    *(uint8_t*)0x7fff001feddc = t449;
    *(uint8_t*)0x7fff001feddb = t450;
    *(uint8_t*)0x7fff001fedda = t451;
    *(uint8_t*)0x7fff001fedd9 = t452;
    *(uint64_t*)0x7fff001fedd8 = v6078;

    // 0x142572125: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t453;
    *(uint8_t*)0x7fff001fee2e = t454;
    *(uint8_t*)0x7fff001fee2d = t455;
    *(uint8_t*)0x7fff001fee2c = t456;
    *(uint8_t*)0x7fff001fee2b = t457;
    *(uint8_t*)0x7fff001fee2a = t458;
    *(uint8_t*)0x7fff001fee29 = t459;
    *(uint64_t*)0x7fff001fee28 = v6189;

    // 0x14257213d: or eax, esi
    *(bytes<0>*)<sym> = t460;

    // 0x14257213f: lea r9d, [r12 + rsi]
    *(bytes<0>*)<sym> = t460;

    // 0x14257214f: mov r10d, esi
    *(bytes<0>*)<sym> = t460;

    // 0x142572152: and r10d, r15d
    *(bytes<0>*)<sym> = t461;

    // 0x142572155: and ecx, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x142572169: mov edx, r14d
    *(bytes<0>*)<sym> = t463;

    // 0x14257216c: and edx, r15d
    *(bytes<0>*)<sym> = t464;

    // 0x14257216f: lea eax, [r14 + r13]
    *(bytes<0>*)<sym> = t463;

    // 0x142572173: or r14d, r13d
    *(bytes<0>*)<sym> = t463;

    // 0x142572178: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142572181: cmp r9d, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x14257218c: and ecx, r15d
    *(bytes<0>*)<sym> = t466;

    // 0x142572192: sub eax, r10d
    *(bytes<0>*)<sym> = t467;

    // 0x142572195: and r15d, eax
    *(bytes<0>*)<sym> = t468;

    // 0x1425721ad: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425721b5: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425721c5: cmp r15d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1425721d0: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t470;
    *(uint8_t*)0x7fff001fee46 = t471;
    *(uint8_t*)0x7fff001fee45 = t472;
    *(uint8_t*)0x7fff001fee44 = t473;
    *(uint8_t*)0x7fff001fee43 = t474;
    *(uint8_t*)0x7fff001fee42 = t475;
    *(uint8_t*)0x7fff001fee41 = t476;
    *(uint64_t*)0x7fff001fee40 = v6485;

    // 0x1425721d7: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
    *(uint64_t*)0x7fff001fee48 = v6498;

    // 0x1425721df: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t484;
    *(uint8_t*)0x7fff001fee76 = t485;
    *(uint8_t*)0x7fff001fee75 = t486;
    *(uint8_t*)0x7fff001fee74 = t487;
    *(uint8_t*)0x7fff001fee73 = t488;
    *(uint8_t*)0x7fff001fee72 = t489;
    *(uint8_t*)0x7fff001fee71 = t490;
    *(uint64_t*)0x7fff001fee70 = v6511;

    // 0x1425721e3: mov qword ptr [rcx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t491;
    *(uint8_t*)0x7fff001fee8e = t492;
    *(uint8_t*)0x7fff001fee8d = t493;
    *(uint8_t*)0x7fff001fee8c = t494;
    *(uint8_t*)0x7fff001fee8b = t495;
    *(uint8_t*)0x7fff001fee8a = t496;
    *(uint8_t*)0x7fff001fee89 = t497;
    *(uint64_t*)0x7fff001fee88 = v6058;

    // 0x1425721e7: mov qword ptr [rcx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t498;
    *(uint8_t*)0x7fff001feece = t499;
    *(uint8_t*)0x7fff001feecd = t500;
    *(uint8_t*)0x7fff001feecc = t501;
    *(uint8_t*)0x7fff001feecb = t502;
    *(uint8_t*)0x7fff001feeca = t503;
    *(uint8_t*)0x7fff001feec9 = t504;
    *(uint64_t*)0x7fff001feec8 = v6219;

    // 0x1425721f4: add r14d, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x1425721f7: neg r14d
    *(bytes<0>*)<sym> = t506;

    // 0x1425721fa: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t507;

    // 0x142572223: movzx ecx, r12b
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x142572240: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t510;
    *(uint8_t*)0x7fff001fef2e = t511;
    *(uint8_t*)0x7fff001fef2d = t512;
    *(uint8_t*)0x7fff001fef2c = t513;
    *(uint8_t*)0x7fff001fef2b = t514;
    *(uint8_t*)0x7fff001fef2a = t515;
    *(uint8_t*)0x7fff001fef29 = t516;
    *(uint64_t*)0x7fff001fef28 = v6664;

    // 0x1425722cd: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6807;

    // 0x1425722f7: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t517;
    *(uint8_t*)0x7fff001fef3e = t518;
    *(uint8_t*)0x7fff001fef3d = t519;
    *(uint8_t*)0x7fff001fef3c = t520;
    *(uint8_t*)0x7fff001fef3b = t521;
    *(uint8_t*)0x7fff001fef3a = t522;
    *(uint8_t*)0x7fff001fef39 = t523;
    *(uint64_t*)0x7fff001fef38 = v6842;

    // 0x14257241d: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v7121;

    // 0x14257243e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t531;
    *(uint8_t*)0x7fff001fefb6 = t532;
    *(uint8_t*)0x7fff001fefb5 = t533;
    *(uint8_t*)0x7fff001fefb4 = t534;
    *(uint8_t*)0x7fff001fefb3 = t535;
    *(uint8_t*)0x7fff001fefb2 = t536;
    *(uint8_t*)0x7fff001fefb1 = t537;
    *(uint64_t*)0x7fff001fefb0 = v7158;

    // 0x1425724a8: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v7317;

    // 0x1425724c1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7346;

    // 0x1403e0daf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1403e0db4;

    // 0x1403e0dbc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1403e0dc0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t545;
    *(uint8_t*)0x7fff001feff6 = t546;
    *(uint8_t*)0x7fff001feff5 = t547;
    *(uint8_t*)0x7fff001feff4 = t548;
    *(uint8_t*)0x7fff001feff3 = t549;
    *(uint8_t*)0x7fff001feff2 = t550;
    *(uint8_t*)0x7fff001feff1 = t551;
    *(uint64_t*)0x7fff001feff0 = v7549;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t552;
    *(uint8_t*)0x7fff001fefee = t553;
    *(uint8_t*)0x7fff001fefed = t554;
    *(uint8_t*)0x7fff001fefec = t555;
    *(uint8_t*)0x7fff001fefeb = t556;
    *(uint8_t*)0x7fff001fefea = t557;
    *(uint8_t*)0x7fff001fefe9 = t558;
    *(uint64_t*)0x7fff001fefe8 = v7557;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v7589;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v7587;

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
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;
```
