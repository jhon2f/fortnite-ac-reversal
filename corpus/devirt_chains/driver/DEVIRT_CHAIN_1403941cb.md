# Devirtualized pseudocode — chain driver_1403941cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403941cb` |
| seed | `0xf0d305a15f9d4da` |
| insns_emulated | `10000` |
| expected_insns | `1025` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51dfb721` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 941 |
| raw mem_writes | 19081 |
| stmts after lifting | 20022 |
| constant-only writes before fold | 19192 |
| constant-only writes after fold  | 19192 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 18489 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.52 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x1403375d0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51dfb723
```

## CSE common sub-expressions

```
    t1 = (v3630 & v3628)
    t2 = (0x8 + v3615)
    t3 = (v3639 & v3628)
    t4 = (v3615 >> 0x24)
    t5 = zext<?>(v3688)
    t6 = (v3689 << 0x24)
    t7 = (v3697 | v3641)
    t8 = (v3769 - v3704)
    t9 = (v4801 ^ v4799)
   t10 = (v4805 * v4799)
   t11 = (v4816 >> 0x3c)
   t12 = (v4825 >> 0x20)
   t13 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
   t14 = (v4834 ^ v4812)
   t15 = (v4859 * v4799)
   t16 = (v4872 ^ v4870)
   t17 = (v4874 * v4870)
   t18 = (v4885 >> 0x3c)
   t19 = (v4894 >> 0x20)
   t20 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t21 = (v4912 ^ v4910)
   t22 = (v4914 * v4910)
   t23 = (v4925 >> 0x3c)
   t24 = (v4934 >> 0x20)
   t25 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t26 = (v4903 ^ v4881)
   t27 = (v4950 * v4870)
   t28 = (v4943 ^ v4921)
   t29 = (v4961 * v4910)
   t30 = (v4968 ^ v4866)
   t31 = (v4979 ^ v4972)
   t32 = (v5001 ^ v4988)
   t33 = (v5003 * v4988)
   t34 = (v5014 >> 0x3c)
   t35 = (v5023 >> 0x20)
   t36 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
   t37 = (v5032 ^ v5010)
   t38 = (v5039 * v4988)
   t39 = (v5046 ^ v4866)
   t40 = (v5057 ^ v5050)
   t41 = (v4957 ^ v4866)
   t42 = (v5099 + v5081)
   t43 = (v5059 | v4981)
   t44 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
   t45 = (v5127 ^ v5125)
   t46 = (v5129 * v5125)
   t47 = (v5140 >> 0x3c)
   t48 = (v5149 >> 0x20)
   t49 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t50 = (v5158 ^ v5136)
   t51 = (v5165 * v5125)
   t52 = (v5172 ^ v4866)
   t53 = concat(0x0, ((v5191 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5197)
   t55 = (v5222 ^ v5220)
   t56 = (v5224 * v5220)
   t57 = (v5235 >> 0x3c)
   t58 = (v5244 >> 0x20)
   t59 = (v5246 >> (zext<64>(extract<7:0>(v5237)) & 0x3f))
   t60 = (v5262 ^ v5260)
   t61 = (v5264 * v5260)
   t62 = (v5275 >> 0x3c)
   t63 = (v5284 >> 0x20)
   t64 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
   t65 = (v5253 ^ v5231)
   t66 = (v5300 * v5220)
   t67 = (v5293 ^ v5271)
   t68 = (v5311 * v5260)
   t69 = (v5307 ^ v5318)
   t70 = (v5329 ^ v5322)
   t71 = (v5340 ^ v5338)
   t72 = (v5342 * v5338)
   t73 = (v5353 >> 0x3c)
   t74 = (v5362 >> 0x20)
   t75 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
   t76 = (v5371 ^ v5349)
   t77 = (v5378 * v5338)
   t78 = (v5385 ^ v5318)
   t79 = (v5396 ^ v5389)
   t80 = (v5101 * v5205)
   t81 = (v5433 - v5405)
   t82 = (v5398 | v5331)
   t83 = concat(extract<63:8>(v5205), ((v5452 == 1) ? 0x1 : 0x0))
   t84 = (v5458 ^ v5456)
   t85 = (v5460 * v5456)
   t86 = (v5471 >> 0x3c)
   t87 = (v5480 >> 0x20)
   t88 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
   t89 = (v5489 ^ v5467)
   t90 = (v5496 * v5456)
   t91 = (v5503 ^ v5318)
   t92 = concat(0x0, ((v5536 == 1) ? 0x1 : 0x0))
   t93 = (v5218 ^ v5542)
   t94 = (v5544 * v5542)
   t95 = (v5555 >> 0x3c)
   t96 = (v5564 >> 0x20)
   t97 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
   t98 = (v5573 ^ v5551)
   t99 = (v5600 * v5542)
  t100 = (v5607 ^ v5318)
  t101 = (v5637 - v5629)
  t102 = (v5647 + v5639)
  t103 = (v5886 - v5669)
  t104 = (v6088 - v5669)
  t105 = (v6145 * v6132)
  t106 = (v6153 ^ v6151)
  t107 = (v6155 * v6151)
  t108 = (v6166 >> 0x3c)
  t109 = (v6175 >> 0x20)
  t110 = (v6177 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
  t111 = (v6191 + v6124)
  t112 = (v6184 ^ v6162)
  t113 = (v6201 * v6151)
  t114 = (v6214 ^ v6212)
  t115 = (v6216 * v6212)
  t116 = (v6227 >> 0x3c)
  t117 = (v6236 >> 0x20)
  t118 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
  t119 = (v6245 ^ v6223)
  t120 = (v6252 * v6212)
  t121 = (v6297 - v6278)
  t122 = (v6259 ^ v6208)
  t123 = (v6349 ^ v6347)
  t124 = (v6351 * v6347)
  t125 = (v6362 >> 0x3c)
  t126 = (v6371 >> 0x20)
  t127 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
  t128 = (v6380 ^ v6358)
  t129 = (v6510 * v6347)
  t130 = (v6517 ^ v6208)
  t131 = (v6544 ^ v6542)
  t132 = (v6546 * v6542)
  t133 = (v6557 >> 0x3c)
  t134 = (v6566 >> 0x20)
  t135 = (v6568 >> (zext<64>(extract<7:0>(v6559)) & 0x3f))
  t136 = (v6575 ^ v6553)
  t137 = (v6605 * v6542)
  t138 = (v6612 ^ v6208)
  t139 = concat(extract<63:8>(v6584), ((v6631 == 1) ? 0x1 : 0x0))
  t140 = (v6753 + v6745)
  t141 = (v6745 + v6147)
  t142 = (v6147 ^ v6771)
  t143 = (v6773 * v6771)
  t144 = (v6784 >> 0x3c)
  t145 = (v6793 >> 0x20)
  t146 = (v6795 >> (zext<64>(extract<7:0>(v6786)) & 0x3f))
  t147 = (v6802 ^ v6780)
  t148 = (v6809 * v6771)
  t149 = (v6816 ^ v6208)
  t150 = (v6827 - v5669)
  t151 = (v6861 + v6853)
  t152 = (v6871 + v6387)
  t153 = concat(extract<63:8>(v6853), ((v6536 == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v6853), (((v6536 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v6853), ((((v6536 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)) & ((v6631 == 1) ? 0x1 : 0x0)))
  t156 = zext<?>(v6906)
  t157 = (v6881 + v6931)
  t158 = (v6755 - v6966)
  t159 = (v6763 - v6966)
  t160 = -(v7141)
  t161 = -(v7174)
  t162 = concat(extract<63:8>(v7155), ((v6631 == 1) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v7155), (((v6631 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)))
  t164 = concat(extract<63:8>(v7155), ((((v6631 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)) & ((v6536 == 1) ? 0x1 : 0x0)))
  t165 = zext<?>(v7285)
  t166 = zext<?>(v7290)
  t167 = -(v7420)
  t168 = -(v7455)
  t169 = -(v7490)
  t170 = -(v7525)
  t171 = (v7573 + v7571)
  t172 = (v7562 - v7575)
  t173 = (v7585 + v7577)
  t174 = (v7607 - v7599)
  t175 = -(v7617)
  t176 = (v7651 - v7641)
  t177 = (v7675 + v7667)
  t178 = (v7693 + v7685)
  t179 = (v7726 + v5611)
  t180 = (v7868 + v6820)
  t181 = (v7909 * v7917)
  t182 = (v7923 * v7917)
  t183 = (v7929 + v7925)
  t184 = (v7951 + v7943)
  t185 = (v7973 + v7965)
  t186 = (v7995 + v7987)
  t187 = (v7919 + v7740)
  t188 = (v8049 + v8041)
  t189 = (v8051 + v6941)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3615)
  t275 = extract<55:48>(v3615)
  t276 = extract<47:40>(v3615)
  t277 = extract<39:32>(v3615)
  t278 = extract<31:24>(v3615)
  t279 = extract<23:16>(v3615)
  t280 = extract<15:8>(v3615)
  t281 = (v3641 - v3632)
  t282 = (extract<31:0>(v3673) + zext<?>(v3682))
  t283 = extract<63:56>(v3704)
  t284 = extract<55:48>(v3704)
  t285 = extract<47:40>(v3704)
  t286 = extract<39:32>(v3704)
  t287 = extract<31:24>(v3704)
  t288 = extract<23:16>(v3704)
  t289 = extract<15:8>(v3704)
  t290 = extract<63:56>(v3781)
  t291 = extract<55:48>(v3781)
  t292 = extract<47:40>(v3781)
  t293 = extract<39:32>(v3781)
  t294 = extract<31:24>(v3781)
  t295 = extract<23:16>(v3781)
  t296 = extract<15:8>(v3781)
  t297 = extract<63:56>(v4803)
  t298 = extract<55:48>(v4803)
  t299 = extract<47:40>(v4803)
  t300 = extract<39:32>(v4803)
  t301 = extract<31:24>(v4803)
  t302 = extract<23:16>(v4803)
  t303 = extract<15:8>(v4803)
  t304 = extract<63:56>(v5081)
  t305 = extract<55:48>(v5081)
  t306 = extract<47:40>(v5081)
  t307 = extract<39:32>(v5081)
  t308 = extract<31:24>(v5081)
  t309 = extract<23:16>(v5081)
  t310 = extract<15:8>(v5081)
  t311 = (v5176 - v5183)
  t312 = (extract<31:0>(v5195) & extract<31:0>(v5123))
  t313 = extract<63:56>(v5198)
  t314 = extract<55:48>(v5198)
  t315 = extract<47:40>(v5198)
  t316 = extract<39:32>(v5198)
  t317 = extract<31:24>(v5197)
  t318 = extract<23:16>(v5197)
  t319 = extract<15:8>(v5197)
  t320 = (v5514 - v5521)
  t321 = extract<63:56>(v5611)
  t322 = extract<55:48>(v5611)
  t323 = extract<47:40>(v5611)
  t324 = extract<39:32>(v5611)
  t325 = extract<31:24>(v5611)
  t326 = extract<23:16>(v5611)
  t327 = extract<15:8>(v5611)
  t328 = extract<63:56>(v5669)
  t329 = extract<55:48>(v5669)
  t330 = extract<47:40>(v5669)
  t331 = extract<39:32>(v5669)
  t332 = extract<31:24>(v5669)
  t333 = extract<23:16>(v5669)
  t334 = extract<15:8>(v5669)
  t335 = extract<63:56>(v6132)
  t336 = extract<55:48>(v6132)
  t337 = extract<47:40>(v6132)
  t338 = extract<39:32>(v6132)
  t339 = extract<31:24>(v6132)
  t340 = extract<23:16>(v6132)
  t341 = extract<15:8>(v6132)
  t342 = extract<63:56>(v6278)
  t343 = extract<55:48>(v6278)
  t344 = extract<47:40>(v6278)
  t345 = extract<39:32>(v6278)
  t346 = extract<31:24>(v6278)
  t347 = extract<23:16>(v6278)
  t348 = extract<15:8>(v6278)
  t349 = (v6324 - v6331)
  t350 = ((v6339 == 1) ? 0x1 : 0x0)
  t351 = extract<63:56>(v6413)
  t352 = extract<55:48>(v6413)
  t353 = extract<47:40>(v6413)
  t354 = extract<39:32>(v6413)
  t355 = extract<31:24>(v6413)
  t356 = extract<23:16>(v6413)
  t357 = extract<15:8>(v6413)
  t358 = extract<63:56>(v6454)
  t359 = extract<55:48>(v6454)
  t360 = extract<47:40>(v6454)
  t361 = extract<39:32>(v6454)
  t362 = extract<31:24>(v6454)
  t363 = extract<23:16>(v6454)
  t364 = extract<15:8>(v6454)
  t365 = extract<63:56>(v6467)
  t366 = extract<55:48>(v6467)
  t367 = extract<47:40>(v6467)
  t368 = extract<39:32>(v6467)
  t369 = extract<31:24>(v6467)
  t370 = extract<23:16>(v6467)
  t371 = extract<15:8>(v6467)
  t372 = extract<63:56>(v6480)
  t373 = extract<55:48>(v6480)
  t374 = extract<47:40>(v6480)
  t375 = extract<39:32>(v6480)
  t376 = extract<31:24>(v6480)
  t377 = extract<23:16>(v6480)
  t378 = extract<15:8>(v6480)
  t379 = (v6521 - v6528)
  t380 = (v6616 - v6623)
  t381 = ((((v6536 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)) & ((v6631 == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v6905)
  t383 = extract<63:56>(v6941)
  t384 = extract<55:48>(v6941)
  t385 = extract<47:40>(v6941)
  t386 = extract<39:32>(v6941)
  t387 = extract<31:24>(v6941)
  t388 = extract<23:16>(v6941)
  t389 = extract<15:8>(v6941)
  t390 = extract<63:56>(v6949)
  t391 = extract<55:48>(v6949)
  t392 = extract<47:40>(v6949)
  t393 = extract<39:32>(v6949)
  t394 = extract<31:24>(v6949)
  t395 = extract<23:16>(v6949)
  t396 = extract<15:8>(v6949)
  t397 = extract<63:56>(v7155)
  t398 = extract<55:48>(v7155)
  t399 = extract<47:40>(v7155)
  t400 = extract<39:32>(v7155)
  t401 = extract<31:24>(v7155)
  t402 = extract<23:16>(v7155)
  t403 = extract<15:8>(v7155)
  t404 = extract<63:56>(v7188)
  t405 = extract<55:48>(v7188)
  t406 = extract<47:40>(v7188)
  t407 = extract<39:32>(v7188)
  t408 = extract<31:24>(v7188)
  t409 = extract<23:16>(v7188)
  t410 = extract<15:8>(v7188)
  t411 = ((((v6631 == 1) ? 0x1 : 0x0) & ((v6339 == 1) ? 0x1 : 0x0)) & ((v6536 == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v7284)
  t413 = (v7285 | 0x1432b1c9)
  t414 = extract<63:56>(v7436)
  t415 = extract<55:48>(v7436)
  t416 = extract<47:40>(v7436)
  t417 = extract<39:32>(v7436)
  t418 = extract<31:24>(v7436)
  t419 = extract<23:16>(v7436)
  t420 = extract<15:8>(v7436)
  t421 = extract<63:56>(v7471)
  t422 = extract<55:48>(v7471)
  t423 = extract<47:40>(v7471)
  t424 = extract<39:32>(v7471)
  t425 = extract<31:24>(v7471)
  t426 = extract<23:16>(v7471)
  t427 = extract<15:8>(v7471)
  t428 = extract<63:56>(v7506)
  t429 = extract<55:48>(v7506)
  t430 = extract<47:40>(v7506)
  t431 = extract<39:32>(v7506)
  t432 = extract<31:24>(v7506)
  t433 = extract<23:16>(v7506)
  t434 = extract<15:8>(v7506)
  t435 = extract<63:56>(v7541)
  t436 = extract<55:48>(v7541)
  t437 = extract<47:40>(v7541)
  t438 = extract<39:32>(v7541)
  t439 = extract<31:24>(v7541)
  t440 = extract<23:16>(v7541)
  t441 = extract<15:8>(v7541)
  t442 = extract<63:56>(v7707)
  t443 = extract<55:48>(v7707)
  t444 = extract<47:40>(v7707)
  t445 = extract<39:32>(v7707)
  t446 = extract<31:24>(v7707)
  t447 = extract<23:16>(v7707)
  t448 = extract<15:8>(v7707)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426f80c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd9b42: mov rbp, rsp
    rbp = v2770;

    // 0x141cd9b4c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141cd9b77: mov rsi, rcx
    rsi = v2831;

    // 0x141cd9b7e: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141cd9bb7: mov r13, rsi
    r13 = v2897;

    // 0x141cd9bef: mov r15, r9
    r15 = v2916;

    // 0x141cd9c17: mov r8, r9
    r8 = v2916;

    // 0x141cd9c41: sub r11, rax
    r11 = v3087;

    // 0x141cd9c47: add rbx, rax
    rbx = v3103;

    // 0x141cd9c4e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141cd9c56: mov rcx, rax
    rcx = v3123;

    // 0x141cd9c59: mov rdi, rax
    rdi = v3123;

    // 0x141cd9c71: mov rax, rcx
    rax = v3140;

    // 0x141cd9c77: mov rsi, rax
    rsi = v3151;

    // 0x141cd9c7a: add rbx, r11
    rbx = v3111;

    // 0x141cd9ca3: add rax, rsi
    rax = v3156;

    // 0x141cd9cd5: mov rcx, rax
    rcx = v3205;

    // 0x141cd9ce5: mov r12, rax
    r12 = v3205;

    // 0x141cd9d19: mov rsi, rax
    rsi = v3205;

    // 0x141cd9d86: mov r14, qword ptr [rbp - 0x80]
    r14 = v2792;

    // 0x141cd9d90: mov rdi, rcx
    rdi = v3564;

    // 0x141cd9da7: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x141cd9dab: mov r11, qword ptr [rax + 0x50]
    r11 = v2054;

    // 0x141cd9dc0: mov rcx, r11
    rcx = v3615;

    // 0x141cd9dc3: and rcx, rax
    rcx = t1;

    // 0x141cd9dc6: lea rdx, [r11 + 8]
    rdx = t2;

    // 0x141cd9dca: and rdx, rax
    rdx = t3;

    // 0x141cd9dcd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2897;

    // 0x141cd9dd5: add rbx, rdi
    rbx = v3590;

    // 0x141cd9ddc: shr r11, 0x24
    r11 = t4;

    // 0x141cd9de3: adc r11d, 0
    r11 = t5;

    // 0x141cd9de7: shl r11, 0x24
    r11 = t6;

    // 0x141cd9deb: or r11, rdx
    r11 = t7;

    // 0x141cd9e21: mov rcx, r13
    rcx = v3767;

    // 0x141cd9e24: sub rcx, r11
    rcx = t8;

    // 0x141cd9e2a: imul rcx, rax
    rcx = v3771;

    // 0x141cd9fc3: mov rdx, rax
    rdx = v4508;

    // 0x141cda03b: mov rbx, rsi
    rbx = v3648;

    // 0x141cda044: mov r9, rax
    r9 = v4719;

    // 0x141cda063: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x141cda067: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141cda079: mov rsi, rcx
    rsi = v4797;

    // 0x141cda07c: mov r10, rcx
    r10 = v4797;

    // 0x141cda07f: xor rsi, rax
    rsi = t9;

    // 0x141cda082: imul rsi, rax
    rsi = t10;

    // 0x141cda086: mov rcx, rsi
    rcx = v4812;

    // 0x141cda089: shr rcx, 0x3c
    rcx = t11;

    // 0x141cda08d: mov rdx, rsi
    rdx = v4812;

    // 0x141cda090: shr rdx, 0x20
    rdx = t12;

    // 0x141cda094: shr rdx, cl
    rdx = t13;

    // 0x141cda09d: mov r14, r9
    r14 = v4849;

    // 0x141cda0a0: xor rdx, rsi
    rdx = t14;

    // 0x141cda0a3: imul rdx, rax
    rdx = t15;

    // 0x141cda0b1: mov rsi, r10
    rsi = v4803;

    // 0x141cda0b4: xor rsi, rax
    rsi = t16;

    // 0x141cda0b7: imul rsi, rax
    rsi = t17;

    // 0x141cda0bb: mov rcx, rsi
    rcx = v4881;

    // 0x141cda0be: shr rcx, 0x3c
    rcx = t18;

    // 0x141cda0c2: mov r11, rsi
    r11 = v4881;

    // 0x141cda0c5: shr r11, 0x20
    r11 = t19;

    // 0x141cda0c9: shr r11, cl
    r11 = t20;

    // 0x141cda0d6: mov r8, r10
    r8 = v4803;

    // 0x141cda0d9: xor r8, rdi
    r8 = t21;

    // 0x141cda0dc: imul r8, rdi
    r8 = t22;

    // 0x141cda0e0: mov rcx, r8
    rcx = v4921;

    // 0x141cda0e3: shr rcx, 0x3c
    rcx = t23;

    // 0x141cda0e7: mov r9, r8
    r9 = v4921;

    // 0x141cda0ea: shr r9, 0x20
    r9 = t24;

    // 0x141cda0ee: shr r9, cl
    r9 = t25;

    // 0x141cda0f1: xor r11, rsi
    r11 = t26;

    // 0x141cda0f4: imul r11, rax
    r11 = t27;

    // 0x141cda0f8: xor r9, r8
    r9 = t28;

    // 0x141cda0fb: imul r9, rdi
    r9 = t29;

    // 0x141cda0ff: xor r9, rdx
    r9 = t30;

    // 0x141cda10c: xor rdi, r9
    rdi = t31;

    // 0x141cda120: mov rsi, r10
    rsi = v4803;

    // 0x141cda123: xor rsi, rax
    rsi = t32;

    // 0x141cda126: imul rsi, rax
    rsi = t33;

    // 0x141cda12a: mov rcx, rsi
    rcx = v5010;

    // 0x141cda12d: shr rcx, 0x3c
    rcx = t34;

    // 0x141cda131: mov r8, rsi
    r8 = v5010;

    // 0x141cda134: shr r8, 0x20
    r8 = t35;

    // 0x141cda138: shr r8, cl
    r8 = t36;

    // 0x141cda13b: xor r8, rsi
    r8 = t37;

    // 0x141cda13e: imul r8, rax
    r8 = t38;

    // 0x141cda142: xor r8, rdx
    r8 = t39;

    // 0x141cda14f: xor rcx, r8
    rcx = t40;

    // 0x141cda15d: xor r11, rdx
    r11 = t41;

    // 0x141cda171: add rax, r11
    rax = t42;

    // 0x141cda176: or rcx, rdi
    rcx = t43;

    // 0x141cda179: sete sil
    rsi = t44;

    // 0x141cda187: mov r8, r10
    r8 = v4803;

    // 0x141cda18a: xor r8, rdi
    r8 = t45;

    // 0x141cda18d: imul r8, rdi
    r8 = t46;

    // 0x141cda191: mov rcx, r8
    rcx = v5136;

    // 0x141cda194: shr rcx, 0x3c
    rcx = t47;

    // 0x141cda198: mov r9, r8
    r9 = v5136;

    // 0x141cda19b: shr r9, 0x20
    r9 = t48;

    // 0x141cda19f: shr r9, cl
    r9 = t49;

    // 0x141cda1a2: xor r9, r8
    r9 = t50;

    // 0x141cda1a5: imul r9, rdi
    r9 = t51;

    // 0x141cda1a9: xor r9, rdx
    r9 = t52;

    // 0x141cda1be: sete cl
    rcx = t53;

    // 0x141cda1c1: and ecx, esi
    rcx = t54;

    // 0x141cda1c3: mov rbx, rcx
    rbx = v5198;

    // 0x141cda1cd: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141cda1df: mov r9, rdx
    r9 = v5218;

    // 0x141cda1e2: xor r9, r8
    r9 = t55;

    // 0x141cda1e5: imul r9, r8
    r9 = t56;

    // 0x141cda1e9: mov rcx, r9
    rcx = v5231;

    // 0x141cda1ec: shr rcx, 0x3c
    rcx = t57;

    // 0x141cda1f0: mov rdi, r9
    rdi = v5231;

    // 0x141cda1f3: shr rdi, 0x20
    rdi = t58;

    // 0x141cda1f7: shr rdi, cl
    rdi = t59;

    // 0x141cda204: mov r11, rdx
    r11 = v5218;

    // 0x141cda207: xor r11, r10
    r11 = t60;

    // 0x141cda20a: imul r11, r10
    r11 = t61;

    // 0x141cda20e: mov rcx, r11
    rcx = v5271;

    // 0x141cda211: shr rcx, 0x3c
    rcx = t62;

    // 0x141cda215: mov rsi, r11
    rsi = v5271;

    // 0x141cda218: shr rsi, 0x20
    rsi = t63;

    // 0x141cda21c: shr rsi, cl
    rsi = t64;

    // 0x141cda21f: xor rdi, r9
    rdi = t65;

    // 0x141cda222: imul rdi, r8
    rdi = t66;

    // 0x141cda226: xor rsi, r11
    rsi = t67;

    // 0x141cda229: imul rsi, r10
    rsi = t68;

    // 0x141cda22d: xor rdi, rsi
    rdi = t69;

    // 0x141cda23a: xor r8, rdi
    r8 = t70;

    // 0x141cda247: mov r9, rdx
    r9 = v5218;

    // 0x141cda24a: xor r9, rdi
    r9 = t71;

    // 0x141cda24d: imul r9, rdi
    r9 = t72;

    // 0x141cda251: mov rcx, r9
    rcx = v5349;

    // 0x141cda254: shr rcx, 0x3c
    rcx = t73;

    // 0x141cda258: mov r10, r9
    r10 = v5349;

    // 0x141cda25b: shr r10, 0x20
    r10 = t74;

    // 0x141cda25f: shr r10, cl
    r10 = t75;

    // 0x141cda262: xor r10, r9
    r10 = t76;

    // 0x141cda265: imul r10, rdi
    r10 = t77;

    // 0x141cda269: xor r10, rsi
    r10 = t78;

    // 0x141cda276: xor rcx, r10
    rcx = t79;

    // 0x141cda279: imul rax, rbx
    rax = t80;

    // 0x141cda27d: mov r15, qword ptr [rbp - 0x80]
    r15 = v2792;

    // 0x141cda284: mov r11, qword ptr [rbp - 0x18]
    r11 = v2831;

    // 0x141cda299: sub rdi, rax
    rdi = t81;

    // 0x141cda2a0: or rcx, r8
    rcx = t82;

    // 0x141cda2a3: sete bl
    rbx = t83;

    // 0x141cda2b0: mov r9, rdx
    r9 = v5218;

    // 0x141cda2b3: xor r9, r8
    r9 = t84;

    // 0x141cda2b6: imul r9, r8
    r9 = t85;

    // 0x141cda2ba: mov rcx, r9
    rcx = v5467;

    // 0x141cda2bd: shr rcx, 0x3c
    rcx = t86;

    // 0x141cda2c1: mov r10, r9
    r10 = v5467;

    // 0x141cda2c4: shr r10, 0x20
    r10 = t87;

    // 0x141cda2c8: shr r10, cl
    r10 = t88;

    // 0x141cda2cb: xor r10, r9
    r10 = t89;

    // 0x141cda2ce: imul r10, r8
    r10 = t90;

    // 0x141cda2d5: xor r10, rsi
    r10 = t91;

    // 0x141cda2e8: sete r8b
    r8 = t92;

    // 0x141cda2ec: mov r9, r8
    r9 = v5538;

    // 0x141cda2f9: xor rdx, r8
    rdx = t93;

    // 0x141cda2fc: imul rdx, r8
    rdx = t94;

    // 0x141cda300: mov rcx, rdx
    rcx = v5551;

    // 0x141cda303: shr rcx, 0x3c
    rcx = t95;

    // 0x141cda307: mov r10, rdx
    r10 = v5551;

    // 0x141cda30a: shr r10, 0x20
    r10 = t96;

    // 0x141cda30e: shr r10, cl
    r10 = t97;

    // 0x141cda31c: xor r10, rdx
    r10 = t98;

    // 0x141cda31f: imul r10, r8
    r10 = t99;

    // 0x141cda323: xor r10, rsi
    r10 = t100;

    // 0x141cda32d: add rdi, rax
    rdi = v5405;

    // 0x141cda330: mov rax, r10
    rax = v5611;

    // 0x141cda333: sub rax, rdi
    rax = t101;

    // 0x141cda340: add rcx, rax
    rcx = t102;

    // 0x141cda347: add rcx, rdi
    rcx = v5629;

    // 0x141cda34a: mov r11, rcx
    r11 = v5661;

    // 0x141cda357: mov rax, qword ptr [rbp - 0x98]
    rax = v3123;

    // 0x141cda35e: mov rdi, rax
    rdi = v5673;

    // 0x141cda361: xor rdi, rsi
    rdi = v5671;

    // 0x141cda368: mov rcx, rdi
    rcx = v5684;

    // 0x141cda36f: mov rdx, rdi
    rdx = v5684;

    // 0x141cda383: mov r9, rax
    r9 = v5673;

    // 0x141cda386: mov r10, rax
    r10 = v5673;

    // 0x141cda389: xor r9, r8
    r9 = v5713;

    // 0x141cda390: mov rcx, r9
    rcx = v5726;

    // 0x141cda397: mov rax, r9
    rax = v5726;

    // 0x141cda39e: shr rax, cl
    rax = v5741;

    // 0x141cda3c9: mov rdi, r10
    rdi = v5717;

    // 0x141cda3cc: xor rdi, rdx
    rdi = v5793;

    // 0x141cda3d3: mov rcx, rdi
    rcx = v5804;

    // 0x141cda3da: mov r8, rdi
    r8 = v5804;

    // 0x141cda3e1: shr r8, cl
    r8 = v5819;

    // 0x141cda3fb: mov r9, r15
    r9 = v5409;

    // 0x141cda41a: sub rdi, r11
    rdi = t103;

    // 0x141cda421: mov r14, rdi
    r14 = v5896;

    // 0x141cda434: mov rdi, r10
    rdi = v5717;

    // 0x141cda437: xor rdi, rsi
    rdi = v5911;

    // 0x141cda43e: mov rcx, rdi
    rcx = v5922;

    // 0x141cda445: mov r8, rdi
    r8 = v5922;

    // 0x141cda46d: mov rdi, rdx
    rdi = v5993;

    // 0x141cda47a: mov rsi, r10
    rsi = v5717;

    // 0x141cda47d: xor rsi, rdx
    rsi = v5997;

    // 0x141cda484: mov rcx, rsi
    rcx = v6008;

    // 0x141cda48b: mov r8, rsi
    r8 = v6008;

    // 0x141cda49a: mov r10, rdi
    r10 = v6039;

    // 0x141cda4b2: mov rax, r8
    rax = v6070;

    // 0x141cda4b5: mov r8, r11
    r8 = v5669;

    // 0x141cda4bf: sub rax, r11
    rax = t104;

    // 0x141cda4c2: mov rbx, r14
    rbx = v5900;

    // 0x141cda4cc: sub rax, r14
    rax = v6103;

    // 0x141cda4cf: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141cda4e5: imul r11, rcx
    r11 = t105;

    // 0x141cda4f3: mov rdi, r11
    rdi = v6147;

    // 0x141cda4f6: xor rdi, rsi
    rdi = t106;

    // 0x141cda4f9: imul rdi, rsi
    rdi = t107;

    // 0x141cda4fd: mov rcx, rdi
    rcx = v6162;

    // 0x141cda500: shr rcx, 0x3c
    rcx = t108;

    // 0x141cda504: mov rdx, rdi
    rdx = v6162;

    // 0x141cda507: shr rdx, 0x20
    rdx = t109;

    // 0x141cda50b: shr rdx, cl
    rdx = t110;

    // 0x141cda518: add r14, rax
    r14 = t111;

    // 0x141cda51b: xor rdx, rdi
    rdx = t112;

    // 0x141cda51e: imul rdx, rsi
    rdx = t113;

    // 0x141cda52c: mov rsi, r11
    rsi = v6147;

    // 0x141cda52f: xor rsi, rax
    rsi = t114;

    // 0x141cda532: imul rsi, rax
    rsi = t115;

    // 0x141cda536: mov rcx, rsi
    rcx = v6223;

    // 0x141cda539: shr rcx, 0x3c
    rcx = t116;

    // 0x141cda53d: mov rdi, rsi
    rdi = v6223;

    // 0x141cda540: shr rdi, 0x20
    rdi = t117;

    // 0x141cda544: shr rdi, cl
    rdi = t118;

    // 0x141cda547: xor rdi, rsi
    rdi = t119;

    // 0x141cda54a: imul rdi, rax
    rdi = t120;

    // 0x141cda55c: add rcx, r8
    rcx = v6090;

    // 0x141cda56d: sub r8, rcx
    r8 = t121;

    // 0x141cda57e: xor rdi, rdx
    rdi = t122;

    // 0x141cda5a5: mov rsi, r11
    rsi = v6147;

    // 0x141cda5a8: xor rsi, rax
    rsi = t123;

    // 0x141cda5ab: imul rsi, rax
    rsi = t124;

    // 0x141cda5af: mov rcx, rsi
    rcx = v6358;

    // 0x141cda5b2: shr rcx, 0x3c
    rcx = t125;

    // 0x141cda5b6: mov rdi, rsi
    rdi = v6358;

    // 0x141cda5b9: shr rdi, 0x20
    rdi = t126;

    // 0x141cda5bd: shr rdi, cl
    rdi = t127;

    // 0x141cda5c0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141cda5d7: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141cda5e6: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141cda60c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141cda61b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141cda62a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141cda643: mov r9, qword ptr [rbp - 0x20]
    r9 = v3158;

    // 0x141cda647: mov r10, qword ptr [rbp - 0x70]
    r10 = v3654;

    // 0x141cda64f: xor rdi, rsi
    rdi = t128;

    // 0x141cda652: imul rdi, rax
    rdi = t129;

    // 0x141cda656: xor rdi, rdx
    rdi = t130;

    // 0x141cda674: mov rsi, r11
    rsi = v6147;

    // 0x141cda677: xor rsi, rax
    rsi = t131;

    // 0x141cda67a: imul rsi, rax
    rsi = t132;

    // 0x141cda67e: mov rcx, rsi
    rcx = v6553;

    // 0x141cda681: shr rcx, 0x3c
    rcx = t133;

    // 0x141cda685: mov rdi, rsi
    rdi = v6553;

    // 0x141cda688: shr rdi, 0x20
    rdi = t134;

    // 0x141cda68c: shr rdi, cl
    rdi = t135;

    // 0x141cda68f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3704;

    // 0x141cda693: mov r9, qword ptr [rbp - 0x60]
    r9 = v3781;

    // 0x141cda69c: xor rdi, rsi
    rdi = t136;

    // 0x141cda69f: imul rdi, rax
    rdi = t137;

    // 0x141cda6a3: xor rdi, rdx
    rdi = t138;

    // 0x141cda6ba: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3900;

    // 0x141cda6c3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4013;

    // 0x141cda6cf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4126;

    // 0x141cda6db: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4239;

    // 0x141cda6e7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4352;

    // 0x141cda6f2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4465;

    // 0x141cda6fd: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4587;

    // 0x141cda70c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4702;

    // 0x141cda717: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5066;

    // 0x141cda726: sete r9b
    r9 = t139;

    // 0x141cda742: mov rax, qword ptr [rbp - 0xb8]
    rax = v6132;

    // 0x141cda749: add rax, rdi
    rax = t140;

    // 0x141cda74c: add rdi, r11
    rdi = t141;

    // 0x141cda759: xor r11, rsi
    r11 = t142;

    // 0x141cda75c: imul r11, rsi
    r11 = t143;

    // 0x141cda760: mov rcx, r11
    rcx = v6780;

    // 0x141cda763: shr rcx, 0x3c
    rcx = t144;

    // 0x141cda767: mov r12, r11
    r12 = v6780;

    // 0x141cda76a: shr r12, 0x20
    r12 = t145;

    // 0x141cda76e: shr r12, cl
    r12 = t146;

    // 0x141cda771: xor r12, r11
    r12 = t147;

    // 0x141cda774: imul r12, rsi
    r12 = t148;

    // 0x141cda778: xor r12, rdx
    r12 = t149;

    // 0x141cda77b: mov rcx, r12
    rcx = v6820;

    // 0x141cda77e: sub rcx, qword ptr [rbp - 0xa0]
    rcx = t150;

    // 0x141cda785: sub rcx, qword ptr [rbp - 0xa8]
    rcx = v6829;

    // 0x141cda78c: sub rcx, r14
    rcx = v6837;

    // 0x141cda78f: sub rcx, r8
    rcx = v6845;

    // 0x141cda79c: add rdx, rcx
    rdx = t151;

    // 0x141cda79f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6278;

    // 0x141cda7a3: add rsi, qword ptr [rbp - 0x88]
    rsi = t152;

    // 0x141cda7aa: add rsi, r8
    rsi = v6873;

    // 0x141cda7ad: mov cl, byte ptr [rbp - 0x20]
    rcx = t153;

    // 0x141cda7b0: and cl, byte ptr [rbp - 1]
    rcx = t154;

    // 0x141cda7b3: and cl, r9b
    rcx = t155;

    // 0x141cda7b6: movzx ecx, cl
    rcx = t156;

    // 0x141cda7ce: add rsi, r14
    rsi = t157;

    // 0x141cda7d1: add rsi, rdx
    rsi = v6933;

    // 0x141cda7d4: mov r9, rsi
    r9 = v6941;

    // 0x141cda7e5: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x141cda7ec: sub rax, rdx
    rax = t158;

    // 0x141cda7ef: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5415;

    // 0x141cda7f3: or rsi, qword ptr [rbp - 0x30]
    rsi = v5582;

    // 0x141cda7fb: mov r8, qword ptr [rbp - 0x90]
    r8 = v5873;

    // 0x141cda802: or r8, qword ptr [rbp - 0x28]
    r8 = v6039;

    // 0x141cda806: or r8, rsi
    r8 = v6983;

    // 0x141cda80d: sub rdi, rdx
    rdi = t159;

    // 0x141cda810: sub rdi, rax
    rdi = v7021;

    // 0x141cda816: add rdx, rax
    rdx = v7037;

    // 0x141cda826: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6307;

    // 0x141cda82d: or r15, rcx
    r15 = v6909;

    // 0x141cda834: add rsi, rdi
    rsi = v7055;

    // 0x141cda837: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x141cda842: mov rax, qword ptr [rbp - 0xc0]
    rax = v6400;

    // 0x141cda850: add r10, rax
    r10 = v7108;

    // 0x141cda857: mov rax, qword ptr [rbp - 0x150]
    rax = v3615;

    // 0x141cda85e: sub rbx, rax
    rbx = t160;

    // 0x141cda865: add rbx, rax
    rbx = v7141;

    // 0x141cda86c: mov rax, qword ptr [rbp - 0xc8]
    rax = v6413;

    // 0x141cda873: sub r13, rax
    r13 = t161;

    // 0x141cda87a: add r13, rax
    r13 = v7174;

    // 0x141cda884: mov rax, qword ptr [rbp - 0x160]
    rax = v2846;

    // 0x141cda89d: mov r10, r15
    r10 = v7065;

    // 0x141cda8a0: add rdx, rax
    rdx = v7207;

    // 0x141cda8aa: mov r13, rcx
    r13 = v7084;

    // 0x141cda8b7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6428;

    // 0x141cda8be: sub rax, r9
    rax = v7244;

    // 0x141cda8c6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6441;

    // 0x141cda8cd: sbb rdx, rcx
    rdx = v7256;

    // 0x141cda8d0: mov bl, byte ptr [rbp - 0x40]
    rbx = t162;

    // 0x141cda8d3: and bl, byte ptr [rbp - 1]
    rbx = t163;

    // 0x141cda8d6: and bl, byte ptr [rbp - 0x20]
    rbx = t164;

    // 0x141cda8d9: movzx esi, bl
    rsi = t165;

    // 0x141cda8dc: mov rdi, r11
    rdi = v6964;

    // 0x141cda8df: or esi, edi
    rsi = t166;

    // 0x141cda8ec: add rax, r9
    rax = v7246;

    // 0x141cda90a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3123;

    // 0x141cda915: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3564;

    // 0x141cda926: add rsi, rdx
    rsi = v7359;

    // 0x141cda929: sub rax, rdx
    rax = v7373;

    // 0x141cda930: add rax, rsi
    rax = v7381;

    // 0x141cda93a: mov rax, qword ptr [rbp - 0xe8]
    rax = v6454;

    // 0x141cda941: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6694;

    // 0x141cda945: sub rcx, rax
    rcx = t167;

    // 0x141cda94c: add rcx, rax
    rcx = v7420;

    // 0x141cda956: mov rax, qword ptr [rbp - 0xf0]
    rax = v6467;

    // 0x141cda95d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6656;

    // 0x141cda961: sub rcx, rax
    rcx = t168;

    // 0x141cda968: add rcx, rax
    rcx = v7455;

    // 0x141cda972: mov rax, qword ptr [rbp - 0xf8]
    rax = v6480;

    // 0x141cda979: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6641;

    // 0x141cda97d: sub rcx, rax
    rcx = t169;

    // 0x141cda984: add rcx, rax
    rcx = v7490;

    // 0x141cda98e: mov rax, qword ptr [rbp - 0x130]
    rax = v4803;

    // 0x141cda995: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6671;

    // 0x141cda999: sub rcx, rax
    rcx = t170;

    // 0x141cda9a0: add rcx, rax
    rcx = v7525;

    // 0x141cda9b7: mov r8, r11
    r8 = v6964;

    // 0x141cda9ba: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5081;

    // 0x141cda9c1: mov r15, qword ptr [rbp - 0x88]
    r15 = v6387;

    // 0x141cda9c8: lea rdx, [r15 + rdi]
    rdx = t171;

    // 0x141cda9cc: sub rax, rdx
    rax = t172;

    // 0x141cda9d9: add rsi, rax
    rsi = t173;

    // 0x141cda9e1: add rdi, rsi
    rdi = v7571;

    // 0x141cda9ee: sub rax, rdi
    rax = t174;

    // 0x141cda9f1: add rsi, rdx
    rsi = v7575;

    // 0x141cda9f4: mov r9, qword ptr [rbp - 0x90]
    r9 = v5873;

    // 0x141cda9ff: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6713;

    // 0x141cdaa03: sub rcx, rsi
    rcx = t175;

    // 0x141cdaa06: lea rdx, [rsi + rax]
    rdx = v7617;

    // 0x141cdaa0a: sub rcx, rax
    rcx = v7633;

    // 0x141cdaa17: sub rax, rdx
    rax = t176;

    // 0x141cdaa1a: mov r11, qword ptr [rbp - 0x28]
    r11 = v6039;

    // 0x141cdaa22: sub rcx, rax
    rcx = v7643;

    // 0x141cdaa2f: add rsi, rcx
    rsi = t177;

    // 0x141cdaa32: add rax, rdx
    rax = v7641;

    // 0x141cdaa3f: add rdx, rax
    rdx = t178;

    // 0x141cdaa46: add rdx, rsi
    rdx = v7695;

    // 0x141cdaa5a: add rax, qword ptr [rbp - 0x110]
    rax = t179;

    // 0x141cdaa66: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v6426;

    // 0x141cdaa6d: lea rdx, [rbx + rax]
    rdx = v7740;

    // 0x141cdaa71: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6070;

    // 0x141cdaa9f: sub rdi, rsi
    rdi = v7781;

    // 0x141cdaabf: add rax, r8
    rax = v7821;

    // 0x141cdaac2: add rax, rsi
    rax = v7829;

    // 0x141cdaac9: add rax, rdx
    rax = v7837;

    // 0x141cdaadd: add rax, r12
    rax = t180;

    // 0x141cdaae5: add rax, r8
    rax = v7821;

    // 0x141cdaafc: mov rax, qword ptr [rbp - 0x140]
    rax = v5198;

    // 0x141cdab03: imul r14, rax
    r14 = t181;

    // 0x141cdab11: imul rcx, rax
    rcx = t182;

    // 0x141cdab1f: add rax, rcx
    rax = t183;

    // 0x141cdab27: sub rcx, rax
    rcx = v7925;

    // 0x141cdab34: add rdx, rcx
    rdx = t184;

    // 0x141cdab3b: sub rcx, rdx
    rcx = v7943;

    // 0x141cdab48: add rsi, rcx
    rsi = t185;

    // 0x141cdab4f: sub rcx, rsi
    rcx = v7965;

    // 0x141cdab5c: add rdi, rcx
    rdi = t186;

    // 0x141cdab63: add r14, rbx
    r14 = t187;

    // 0x141cdab66: add r14, rax
    r14 = v8009;

    // 0x141cdab69: add r14, rdx
    r14 = v8017;

    // 0x141cdab6c: add r14, rsi
    r14 = v8025;

    // 0x141cdab6f: add r14, rdi
    r14 = v8033;

    // 0x141cdab7c: add rax, r14
    rax = t188;

    // 0x141cdab7f: add rax, qword ptr [rbp - 0x18]
    rax = t189;

    // 0x141cdab83: mov r12, r13
    r12 = v7240;

    // 0x141cdab8d: pop rbp
    rbp = v2057;

    // 0x1403a594c: mov rsp, r12
    rsp = v8067;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7076;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7122;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7155;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7188;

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
    rax = v7401;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7436;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7471;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7506;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7541;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a595c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x1403941e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426f80d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426f80e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd9b41: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd9b6d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xffa6b2d2fa7ab172;

    // 0x141cd9b70: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x48;
    *(uint8_t*)0x7fff001fedb6 = 0x5e;
    *(uint8_t*)0x7fff001fedb5 = 0xa7;
    *(uint8_t*)0x7fff001fedb4 = 0x65;
    *(uint8_t*)0x7fff001fedb3 = 0x14;
    *(uint8_t*)0x7fff001fedb2 = 0x32;
    *(uint8_t*)0x7fff001fedb1 = 0xb1;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141cd9b7a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x141cd9bb0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x64ca9417cf9acf04;

    // 0x141cd9bba: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x141cd9bd0: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v2846;

    // 0x141cd9be5: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x675000;

    // 0x141cd9bff: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x3916a;

    // 0x141cd9c02: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x48;

    // 0x141cd9c1e: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9c5c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3123;

    // 0x141cd9c7d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0xc1;
    *(uint8_t*)0x7fff001fee16 = 0x6d;
    *(uint8_t*)0x7fff001fee15 = 0x4d;
    *(uint8_t*)0x7fff001fee14 = 0x7b;
    *(uint8_t*)0x7fff001fee13 = 0x9e;
    *(uint8_t*)0x7fff001fee12 = 0x30;
    *(uint8_t*)0x7fff001fee11 = 0x88;
    *(uint64_t*)0x7fff001fee10 = v3158;

    // 0x141cd9ce1: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141cd9cf6: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9cfd: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x1df717f;

    // 0x141cd9d3c: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9d4d: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9d59: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xb99fa8;

    // 0x141cd9d93: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xfe;
    *(uint8_t*)0x7fff001fecde = 0x35;
    *(uint8_t*)0x7fff001fecdd = 0x73;
    *(uint8_t*)0x7fff001fecdc = 0x3f;
    *(uint8_t*)0x7fff001fecdb = 0x51;
    *(uint8_t*)0x7fff001fecda = 0xdf;
    *(uint8_t*)0x7fff001fecd9 = 0x71;
    *(uint64_t*)0x7fff001fecd8 = v3564;

    // 0x141cd9daf: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t274;
    *(uint8_t*)0x7fff001fece6 = t275;
    *(uint8_t*)0x7fff001fece5 = t276;
    *(uint8_t*)0x7fff001fece4 = t277;
    *(uint8_t*)0x7fff001fece3 = t278;
    *(uint8_t*)0x7fff001fece2 = t279;
    *(uint8_t*)0x7fff001fece1 = t280;
    *(uint64_t*)0x7fff001fece0 = v3615;

    // 0x141cd9dd8: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3654;

    // 0x141cd9de0: cmp rdx, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x141cd9de3: adc r11d, 0
    *(bytes<0>*)<sym> = t282;

    // 0x141cd9dee: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t283;
    *(uint8_t*)0x7fff001fedce = t284;
    *(uint8_t*)0x7fff001fedcd = t285;
    *(uint8_t*)0x7fff001fedcc = t286;
    *(uint8_t*)0x7fff001fedcb = t287;
    *(uint8_t*)0x7fff001fedca = t288;
    *(uint8_t*)0x7fff001fedc9 = t289;
    *(uint64_t*)0x7fff001fedc8 = v3704;

    // 0x141cd9dfe: cmp r14, rax
    *(bytes<0>*)<sym> = 0xab372ab626e5e69c;

    // 0x141cd9e04: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141cd9e11: cmp r14, rax
    *(bytes<0>*)<sym> = 0xab372ab626e5e69b;

    // 0x141cd9e2e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t290;
    *(uint8_t*)0x7fff001fedd6 = t291;
    *(uint8_t*)0x7fff001fedd5 = t292;
    *(uint8_t*)0x7fff001fedd4 = t293;
    *(uint8_t*)0x7fff001fedd3 = t294;
    *(uint8_t*)0x7fff001fedd2 = t295;
    *(uint8_t*)0x7fff001fedd1 = t296;
    *(uint64_t*)0x7fff001fedd0 = v3781;

    // 0x141cd9e3d: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x50;

    // 0x141cd9e56: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9e7a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3900;

    // 0x141cd9e85: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x68;

    // 0x141cd9e9a: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9eb4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4013;

    // 0x141cd9ebf: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x70;

    // 0x141cd9ed4: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9eee: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4126;

    // 0x141cd9ef9: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x78;

    // 0x141cd9f0e: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9f28: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4239;

    // 0x141cd9f36: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x80;

    // 0x141cd9f4b: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9f65: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4352;

    // 0x141cd9f76: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x88;

    // 0x141cd9f8b: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd9fa5: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4465;

    // 0x141cd9fba: cmp edi, eax
    *(bytes<0>*)<sym> = 0x675000;

    // 0x141cd9fcf: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x3916a;

    // 0x141cd9fed: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4587;

    // 0x141cd9ffe: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x98;

    // 0x141cda013: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cda034: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4702;

    // 0x141cda041: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xa0;

    // 0x141cda055: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cda119: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t297;
    *(uint8_t*)0x7fff001fed06 = t298;
    *(uint8_t*)0x7fff001fed05 = t299;
    *(uint8_t*)0x7fff001fed04 = t300;
    *(uint8_t*)0x7fff001fed03 = t301;
    *(uint8_t*)0x7fff001fed02 = t302;
    *(uint8_t*)0x7fff001fed01 = t303;
    *(uint64_t*)0x7fff001fed00 = v4803;

    // 0x141cda156: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5066;

    // 0x141cda160: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t304;
    *(uint8_t*)0x7fff001fecee = t305;
    *(uint8_t*)0x7fff001feced = t306;
    *(uint8_t*)0x7fff001fecec = t307;
    *(uint8_t*)0x7fff001feceb = t308;
    *(uint8_t*)0x7fff001fecea = t309;
    *(uint8_t*)0x7fff001fece9 = t310;
    *(uint64_t*)0x7fff001fece8 = v5081;

    // 0x141cda1b6: cmp r9, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x141cda1c1: and ecx, esi
    *(bytes<0>*)<sym> = t312;

    // 0x141cda1c6: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t313;
    *(uint8_t*)0x7fff001fecf6 = t314;
    *(uint8_t*)0x7fff001fecf5 = t315;
    *(uint8_t*)0x7fff001fecf4 = t316;
    *(uint8_t*)0x7fff001fecf3 = t317;
    *(uint8_t*)0x7fff001fecf2 = t318;
    *(uint8_t*)0x7fff001fecf1 = t319;
    *(uint64_t*)0x7fff001fecf0 = v5198;

    // 0x141cda28b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5415;

    // 0x141cda2e5: cmp r10, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x141cda318: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5582;

    // 0x141cda326: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t321;
    *(uint8_t*)0x7fff001fed26 = t322;
    *(uint8_t*)0x7fff001fed25 = t323;
    *(uint8_t*)0x7fff001fed24 = t324;
    *(uint8_t*)0x7fff001fed23 = t325;
    *(uint8_t*)0x7fff001fed22 = t326;
    *(uint8_t*)0x7fff001fed21 = t327;
    *(uint64_t*)0x7fff001fed20 = v5611;

    // 0x141cda409: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5873;

    // 0x141cda467: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3a713866b9172322;

    // 0x141cda49d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6039;

    // 0x141cda4ab: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x28;
    *(uint8_t*)0x7fff001fed2e = 0x39;
    *(uint8_t*)0x7fff001fed2d = 0x49;
    *(uint8_t*)0x7fff001fed2c = 0x48;
    *(uint8_t*)0x7fff001fed2b = 0x7d;
    *(uint8_t*)0x7fff001fed2a = 0xc4;
    *(uint8_t*)0x7fff001fed29 = 0x63;
    *(uint64_t*)0x7fff001fed28 = v6070;

    // 0x141cda4b8: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t328;
    *(uint8_t*)0x7fff001fed96 = t329;
    *(uint8_t*)0x7fff001fed95 = t330;
    *(uint8_t*)0x7fff001fed94 = t331;
    *(uint8_t*)0x7fff001fed93 = t332;
    *(uint8_t*)0x7fff001fed92 = t333;
    *(uint8_t*)0x7fff001fed91 = t334;
    *(uint64_t*)0x7fff001fed90 = v5669;

    // 0x141cda4c5: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5900;

    // 0x141cda4d4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t335;
    *(uint8_t*)0x7fff001fed7e = t336;
    *(uint8_t*)0x7fff001fed7d = t337;
    *(uint8_t*)0x7fff001fed7c = t338;
    *(uint8_t*)0x7fff001fed7b = t339;
    *(uint8_t*)0x7fff001fed7a = t340;
    *(uint8_t*)0x7fff001fed79 = t341;
    *(uint64_t*)0x7fff001fed78 = v6132;

    // 0x141cda55f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t342;
    *(uint8_t*)0x7fff001fee1e = t343;
    *(uint8_t*)0x7fff001fee1d = t344;
    *(uint8_t*)0x7fff001fee1c = t345;
    *(uint8_t*)0x7fff001fee1b = t346;
    *(uint8_t*)0x7fff001fee1a = t347;
    *(uint8_t*)0x7fff001fee19 = t348;
    *(uint64_t*)0x7fff001fee18 = v6278;

    // 0x141cda573: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6307;

    // 0x141cda58b: cmp rdi, rax
    *(bytes<0>*)<sym> = t349;

    // 0x141cda597: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t350;
    *(uint8_t*)0x7fff001fee2f = t350;

    // 0x141cda5c4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xfd;
    *(uint8_t*)0x7fff001fedae = 0xb9;
    *(uint8_t*)0x7fff001fedad = 0xe;
    *(uint8_t*)0x7fff001fedac = 0x51;
    *(uint8_t*)0x7fff001fedab = 0x8;
    *(uint8_t*)0x7fff001fedaa = 0x25;
    *(uint8_t*)0x7fff001feda9 = 0x6d;
    *(uint64_t*)0x7fff001feda8 = v6387;

    // 0x141cda5d0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v6400;

    // 0x141cda5df: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v6413;

    // 0x141cda5f6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6428;

    // 0x141cda605: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6441;

    // 0x141cda614: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t358;
    *(uint8_t*)0x7fff001fed4e = t359;
    *(uint8_t*)0x7fff001fed4d = t360;
    *(uint8_t*)0x7fff001fed4c = t361;
    *(uint8_t*)0x7fff001fed4b = t362;
    *(uint8_t*)0x7fff001fed4a = t363;
    *(uint8_t*)0x7fff001fed49 = t364;
    *(uint64_t*)0x7fff001fed48 = v6454;

    // 0x141cda623: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t365;
    *(uint8_t*)0x7fff001fed46 = t366;
    *(uint8_t*)0x7fff001fed45 = t367;
    *(uint8_t*)0x7fff001fed44 = t368;
    *(uint8_t*)0x7fff001fed43 = t369;
    *(uint8_t*)0x7fff001fed42 = t370;
    *(uint8_t*)0x7fff001fed41 = t371;
    *(uint64_t*)0x7fff001fed40 = v6467;

    // 0x141cda632: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t372;
    *(uint8_t*)0x7fff001fed3e = t373;
    *(uint8_t*)0x7fff001fed3d = t374;
    *(uint8_t*)0x7fff001fed3c = t375;
    *(uint8_t*)0x7fff001fed3b = t376;
    *(uint8_t*)0x7fff001fed3a = t377;
    *(uint8_t*)0x7fff001fed39 = t378;
    *(uint64_t*)0x7fff001fed38 = v6480;

    // 0x141cda64b: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v6497;

    // 0x141cda663: cmp rdi, rax
    *(bytes<0>*)<sym> = t379;

    // 0x141cda697: movups xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x141cda6b0: cmp rdi, rax
    *(bytes<0>*)<sym> = t380;

    // 0x141cda6cb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6641;

    // 0x141cda6d7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6656;

    // 0x141cda6e3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6671;

    // 0x141cda708: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6694;

    // 0x141cda722: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6713;

    // 0x141cda738: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v6426;

    // 0x141cda7b6: movzx ecx, cl
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x141cda7c0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6909;

    // 0x141cda7d7: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v6941;

    // 0x141cda7f7: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6983;

    // 0x141cda83b: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t390;
    *(uint8_t*)0x7fff001fee46 = t391;
    *(uint8_t*)0x7fff001fee45 = t392;
    *(uint8_t*)0x7fff001fee44 = t393;
    *(uint8_t*)0x7fff001fee43 = t394;
    *(uint8_t*)0x7fff001fee42 = t395;
    *(uint8_t*)0x7fff001fee41 = t396;
    *(uint64_t*)0x7fff001fee40 = v6949;

    // 0x141cda83e: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x33;
    *(uint8_t*)0x7fff001fee49 = 0x75;
    *(uint64_t*)0x7fff001fee48 = v7076;

    // 0x141cda853: mov qword ptr [rcx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7122;

    // 0x141cda868: mov qword ptr [rcx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t397;
    *(uint8_t*)0x7fff001fee96 = t398;
    *(uint8_t*)0x7fff001fee95 = t399;
    *(uint8_t*)0x7fff001fee94 = t400;
    *(uint8_t*)0x7fff001fee93 = t401;
    *(uint8_t*)0x7fff001fee92 = t402;
    *(uint8_t*)0x7fff001fee91 = t403;
    *(uint64_t*)0x7fff001fee90 = v7155;

    // 0x141cda87d: mov qword ptr [rcx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t404;
    *(uint8_t*)0x7fff001feece = t405;
    *(uint8_t*)0x7fff001feecd = t406;
    *(uint8_t*)0x7fff001feecc = t407;
    *(uint8_t*)0x7fff001feecb = t408;
    *(uint8_t*)0x7fff001feeca = t409;
    *(uint8_t*)0x7fff001feec9 = t410;
    *(uint64_t*)0x7fff001feec8 = v7188;

    // 0x141cda8a3: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7221;

    // 0x141cda8d9: movzx esi, bl
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x141cda8df: or esi, edi
    *(bytes<0>*)<sym> = t413;

    // 0x141cda8f2: mov qword ptr [r13 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7321;

    // 0x141cda8f9: mov qword ptr [r13 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7313;

    // 0x141cda933: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xfe;
    *(uint8_t*)0x7fff001fef36 = 0x35;
    *(uint8_t*)0x7fff001fef35 = 0x73;
    *(uint8_t*)0x7fff001fef34 = 0x3f;
    *(uint8_t*)0x7fff001fef33 = 0x51;
    *(uint8_t*)0x7fff001fef32 = 0xdf;
    *(uint8_t*)0x7fff001fef31 = 0x71;
    *(uint64_t*)0x7fff001fef30 = v7401;

    // 0x141cda94f: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v7436;

    // 0x141cda96b: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
    *(uint64_t*)0x7fff001fef60 = v7471;

    // 0x141cda987: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v7506;

    // 0x141cda9a3: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v7541;

    // 0x141cdaa49: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t442;
    *(uint8_t*)0x7fff001fefde = t443;
    *(uint8_t*)0x7fff001fefdd = t444;
    *(uint8_t*)0x7fff001fefdc = t445;
    *(uint8_t*)0x7fff001fefdb = t446;
    *(uint8_t*)0x7fff001fefda = t447;
    *(uint8_t*)0x7fff001fefd9 = t448;
    *(uint64_t*)0x7fff001fefd8 = v7707;

    // 0x141cdaacc: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x39;
    *(uint8_t*)0x7fff001fefe1 = 0x5;
    *(uint64_t*)0x7fff001fefe0 = v7849;

    // 0x141cdaaee: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0x20;
    *(uint64_t*)0x7fff001fefe8 = v7890;

    // 0x1403a594f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1403a5954;

    // 0x1403a595c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1403a5960;

    // 0xfe35733f51dfb721: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = 0x2e;
```
