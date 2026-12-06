# Devirtualized pseudocode — chain driver_140428f18

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140428f18` |
| seed | `0xcb0afb4f20420cc0` |
| insns_emulated | `3765` |
| expected_insns | `1074` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x540a93c084095ee2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1035 |
| raw mem_writes | 6463 |
| stmts after lifting | 2390 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 625 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x540a93c084094a9a
   rcx = 0x86bfd8adfb17d631
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x540a93c084095ee4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3080 + v3027)
    t3 = (v3106 - v3087)
    t4 = (v3066 + v3108)
    t5 = (v3068 + v3108)
    t6 = (v3165 - v2863)
    t7 = (v3223 - v2863)
    t8 = (v3225 + v3216)
    t9 = (v3273 + v3265)
   t10 = (v2863 - v3027)
   t11 = (v3328 - v3310)
   t12 = (v3344 + v3336)
   t13 = (v3310 + v3027)
   t14 = (v4041 ^ v4039)
   t15 = (v4043 * v4039)
   t16 = (v4054 >> 0x3c)
   t17 = (v4063 >> 0x20)
   t18 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t19 = (v4081 ^ v4079)
   t20 = (v4083 * v4079)
   t21 = (v4094 >> 0x3c)
   t22 = (v4103 >> 0x20)
   t23 = (v4105 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
   t24 = (v4072 ^ v4050)
   t25 = (v4119 * v4039)
   t26 = (v4112 ^ v4090)
   t27 = (v4130 * v4079)
   t28 = (v4126 ^ v4137)
   t29 = (v4148 ^ v4141)
   t30 = (v4159 ^ v4157)
   t31 = (v4161 * v4157)
   t32 = (v4172 >> 0x3c)
   t33 = (v4181 >> 0x20)
   t34 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t35 = (v4190 ^ v4168)
   t36 = (v4197 * v4157)
   t37 = (v4204 ^ v4137)
   t38 = (v4215 ^ v4208)
   t39 = (v4226 ^ v4224)
   t40 = (v4239 * v4224)
   t41 = (v4250 >> 0x3c)
   t42 = (v4259 >> 0x20)
   t43 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t44 = (v4217 | v4150)
   t45 = (v4268 ^ v4246)
   t46 = (v4282 * v4224)
   t47 = (v4289 ^ v4137)
   t48 = (v4300 ^ v4293)
   t49 = (v4302 | v4275)
   t50 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t51 = (v3167 ^ v4365)
   t52 = (v4367 * v4365)
   t53 = (v4378 >> 0x3c)
   t54 = (v4387 >> 0x20)
   t55 = (v4389 >> (zext<64>(extract<7:0>(v4380)) & 0x3f))
   t56 = zext<?>(v4403)
   t57 = (v4396 ^ v4374)
   t58 = (v4422 * v4365)
   t59 = (v4429 ^ v4137)
   t60 = (v4433 - v4440)
   t61 = (v4456 + v4448)
   t62 = (v4470 ^ v4466)
   t63 = (v4472 * v4466)
   t64 = (v4483 >> 0x3c)
   t65 = (v4492 >> 0x20)
   t66 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t67 = (v4458 * v4404)
   t68 = (v4508 + v4440)
   t69 = (v4501 ^ v4479)
   t70 = (v4520 * v4466)
   t71 = (v4533 ^ v4531)
   t72 = (v4535 * v4531)
   t73 = (v4546 >> 0x3c)
   t74 = (v4555 >> 0x20)
   t75 = (v4557 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t76 = (v4564 ^ v4542)
   t77 = (v4571 * v4531)
   t78 = (v4578 ^ v4527)
   t79 = (v4591 ^ v4589)
   t80 = (v4595 * v4589)
   t81 = (v4606 >> 0x3c)
   t82 = (v4615 >> 0x20)
   t83 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t84 = (v4631 ^ v4582)
   t85 = (v4624 ^ v4602)
   t86 = (v4640 * v4589)
   t87 = (v4647 ^ v4527)
   t88 = (v4658 ^ v4651)
   t89 = (v4680 - v4512)
   t90 = (v4660 | v4633)
   t91 = concat(0x0, ((v4712 == 1) ? 0x1 : 0x0))
   t92 = (v4725 ^ v4723)
   t93 = (v4727 * v4723)
   t94 = (v4738 >> 0x3c)
   t95 = (v4747 >> 0x20)
   t96 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t97 = (v4756 ^ v4734)
   t98 = (v4763 * v4723)
   t99 = (v4770 ^ v4527)
  t100 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
  t101 = (v4817 ^ v4815)
  t102 = (v4819 * v4815)
  t103 = (v4830 >> 0x3c)
  t104 = (v4839 >> 0x20)
  t105 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
  t106 = (v4848 ^ v4826)
  t107 = (v4855 * v4815)
  t108 = (v4862 ^ v4527)
  t109 = (v4866 - v4512)
  t110 = (v4889 + v4881)
  t111 = (v5109 - v5101)
  t112 = (v5299 - v4512)
  t113 = (v5338 + v5330)
  t114 = (v5101 + v2792)
  t115 = (v5364 + v5356)
  t116 = (v5437 - v5439)
  t117 = (v5973 - v5991)
  t118 = (v6037 - v6016)
  t119 = (v6056 - v5991)
  t120 = (v6058 + v6049)
  t121 = (v6074 * v4404)
  t122 = (v6066 - v6076)
  t123 = (v6080 - v6024)
  t124 = (v6109 + v6101)
  t125 = (v6039 - v6088)
  t126 = (v6666 + v6668)
  t127 = (v6670 + v6672)
  t128 = (v6692 - v6684)
  t129 = (v6702 + v6672)
  t130 = (v6704 + v6666)
  t131 = (v6793 * v6811)
  t132 = (v6819 - v6826)
  t133 = (v6828 - v6813)
  t134 = (v6844 + v6836)
  t135 = (v6854 + v3167)
  t136 = (v6864 + v6826)
  t137 = (v6891 - v6813)
  t138 = (v6856 - v6813)
  t139 = (v6813 + v6866)
  t140 = zext<?>(v6987)
  t141 = zext<?>(v7006)
  t142 = zext<?>(v7016)
  t143 = zext<?>(v7025)
  t144 = zext<?>(v7030)
  t145 = zext<?>(v7038)
  t146 = zext<?>(v7046)
  t147 = (v7054 >> 0x18)
  t148 = zext<?>(v7063)
  t149 = zext<?>(v7066)
  t150 = concat(0x0, (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7112)
  t152 = zext<?>(v7121)
  t153 = concat(0x0, (((~(v7147) & ~(v7151)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7157)
  t155 = zext<?>(v7167)
  t156 = zext<?>(v7178)
  t157 = zext<?>(v7187)
  t158 = (v7188 << 0x18)
  t159 = (v7047 | v7198)
  t160 = zext<?>(v7212)
  t161 = zext<?>(v7220)
  t162 = (v6983 >> 0x30)
  t163 = concat(0x0, (((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v7254)
  t165 = zext<?>(v7263)
  t166 = concat(0x0, ((v7286 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7290)
  t168 = zext<?>(v7298)
  t169 = zext<?>(v7306)
  t170 = zext<?>(v7309)
  t171 = zext<?>(v7319)
  t172 = zext<?>(v7328)
  t173 = concat(0x0, ((v7351 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7355)
  t175 = concat(0x0, (((~(v7372) & ~(v7376)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7386)
  t177 = zext<?>(v7395)
  t178 = zext<?>(v7404)
  t179 = zext<?>(v7412)
  t180 = zext<?>(v7421)
  t181 = zext<?>(v7438)
  t182 = (v7205 & v7447)
  t183 = (v7439 << 0x30)
  t184 = (v7449 | v7456)
  t185 = (v7470 - v7463)
  t186 = (v7480 * v6793)
  t187 = (v7484 + v7463)
  t188 = (v7490 - v7497)
  t189 = (v7507 + v7499)
  t190 = (v7482 - v7521)
  t191 = (v7686 - v7497)
  t192 = (v7799 * v7788)
  t193 = (v7811 - v7807)
  t194 = (v7831 + v7797)
  t195 = (v7876 * v7869)
  t196 = (v7878 + v6866)
  t197 = (v7901 - v7463)
  t198 = (v7903 * v7869)
  t199 = (v7911 + v7463)
  t200 = (v7945 - v7943)
  t201 = (v7955 * v7947)
  t202 = (v7943 + v7957)
  t203 = (v7936 - v7961)
  t204 = (v7979 + v7969)
  t205 = (v7947 - v7993)
  t206 = (v8013 - v7977)
  t207 = (v8158 * v4404)
  t208 = (v8148 - v8166)
  t209 = (v8178 + v8170)
  t210 = (v8200 + v8192)
  t211 = (v8222 + v8214)
  t212 = (v8244 + v8236)
  t213 = (v8266 + v8166)
  t214 = (v8314 + v8306)
  t215 = (v8316 + v5378)
  t216 = (v8498 * v8496)
  t217 = (v8504 >> 0x20)
  t218 = (v8513 >> 0x3c)
  t219 = (v8506 >> (zext<64>(extract<7:0>(v8515)) & 0x3f))
  t220 = (v8522 ^ v8500)
  t221 = (v8531 * v8496)
  t222 = (v8538 ^ v8414)
  t223 = (v8494 << 0x1a)
  t224 = (v8549 | v8388)
  t225 = (v8576 * v8542)
  t226 = (v8582 ^ v8414)
  t227 = (v8584 ^ v8578)
  t228 = (v8542 * v8529)
  t229 = (v8602 - v8598)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v2805)
  t315 = extract<55:48>(v2805)
  t316 = extract<47:40>(v2805)
  t317 = extract<39:32>(v2805)
  t318 = extract<31:24>(v2805)
  t319 = extract<23:16>(v2805)
  t320 = extract<15:8>(v2805)
  t321 = extract<63:56>(v2988)
  t322 = extract<55:48>(v2988)
  t323 = extract<47:40>(v2988)
  t324 = extract<39:32>(v2988)
  t325 = extract<31:24>(v2988)
  t326 = extract<23:16>(v2988)
  t327 = extract<15:8>(v2988)
  t328 = extract<63:56>(v3014)
  t329 = extract<55:48>(v3014)
  t330 = extract<47:40>(v3014)
  t331 = extract<39:32>(v3014)
  t332 = extract<31:24>(v3014)
  t333 = extract<23:16>(v3014)
  t334 = extract<15:8>(v3014)
  t335 = extract<63:56>(v3029)
  t336 = extract<55:48>(v3029)
  t337 = extract<47:40>(v3029)
  t338 = extract<39:32>(v3029)
  t339 = extract<31:24>(v3029)
  t340 = extract<23:16>(v3029)
  t341 = extract<15:8>(v3029)
  t342 = extract<63:56>(v3042)
  t343 = extract<55:48>(v3042)
  t344 = extract<47:40>(v3042)
  t345 = extract<39:32>(v3042)
  t346 = extract<31:24>(v3042)
  t347 = extract<23:16>(v3042)
  t348 = extract<15:8>(v3042)
  t349 = extract<63:56>(v3087)
  t350 = extract<55:48>(v3087)
  t351 = extract<47:40>(v3087)
  t352 = extract<39:32>(v3087)
  t353 = extract<31:24>(v3087)
  t354 = extract<23:16>(v3087)
  t355 = extract<15:8>(v3087)
  t356 = extract<63:56>(v3108)
  t357 = extract<55:48>(v3108)
  t358 = extract<47:40>(v3108)
  t359 = extract<39:32>(v3108)
  t360 = extract<31:24>(v3108)
  t361 = extract<23:16>(v3108)
  t362 = extract<15:8>(v3108)
  t363 = extract<63:56>(v3127)
  t364 = extract<55:48>(v3127)
  t365 = extract<47:40>(v3127)
  t366 = extract<39:32>(v3127)
  t367 = extract<31:24>(v3127)
  t368 = extract<23:16>(v3127)
  t369 = extract<15:8>(v3127)
  t370 = extract<63:56>(v3146)
  t371 = extract<55:48>(v3146)
  t372 = extract<47:40>(v3146)
  t373 = extract<39:32>(v3146)
  t374 = extract<31:24>(v3146)
  t375 = extract<23:16>(v3146)
  t376 = extract<15:8>(v3146)
  t377 = extract<63:56>(v3027)
  t378 = extract<55:48>(v3027)
  t379 = extract<47:40>(v3027)
  t380 = extract<39:32>(v3027)
  t381 = extract<31:24>(v3027)
  t382 = extract<23:16>(v3027)
  t383 = extract<15:8>(v3027)
  t384 = extract<63:56>(v3366)
  t385 = extract<55:48>(v3366)
  t386 = extract<47:40>(v3366)
  t387 = extract<39:32>(v3366)
  t388 = extract<31:24>(v3366)
  t389 = extract<23:16>(v3366)
  t390 = extract<15:8>(v3366)
  t391 = extract<63:56>(v3167)
  t392 = extract<55:48>(v3167)
  t393 = extract<47:40>(v3167)
  t394 = extract<39:32>(v3167)
  t395 = extract<31:24>(v3167)
  t396 = extract<23:16>(v3167)
  t397 = extract<15:8>(v3167)
  t398 = (extract<31:0>(v4363) & 0x1)
  t399 = extract<63:56>(v4404)
  t400 = extract<55:48>(v4404)
  t401 = extract<47:40>(v4404)
  t402 = extract<39:32>(v4404)
  t403 = extract<31:24>(v4403)
  t404 = extract<23:16>(v4403)
  t405 = extract<15:8>(v4403)
  t406 = (v4774 - v4781)
  t407 = extract<63:56>(v5378)
  t408 = extract<55:48>(v5378)
  t409 = extract<47:40>(v5378)
  t410 = extract<39:32>(v5378)
  t411 = extract<31:24>(v5378)
  t412 = extract<23:16>(v5378)
  t413 = extract<15:8>(v5378)
  t414 = extract<63:56>(v5441)
  t415 = extract<55:48>(v5441)
  t416 = extract<47:40>(v5441)
  t417 = extract<39:32>(v5441)
  t418 = extract<31:24>(v5441)
  t419 = extract<23:16>(v5441)
  t420 = extract<15:8>(v5441)
  t421 = extract<63:56>(v5991)
  t422 = extract<55:48>(v5991)
  t423 = extract<47:40>(v5991)
  t424 = extract<39:32>(v5991)
  t425 = extract<31:24>(v5991)
  t426 = extract<23:16>(v5991)
  t427 = extract<15:8>(v5991)
  t428 = extract<63:56>(v6012)
  t429 = extract<55:48>(v6012)
  t430 = extract<47:40>(v6012)
  t431 = extract<39:32>(v6012)
  t432 = extract<31:24>(v6012)
  t433 = extract<23:16>(v6012)
  t434 = extract<15:8>(v6012)
  t435 = extract<63:56>(v6076)
  t436 = extract<55:48>(v6076)
  t437 = extract<47:40>(v6076)
  t438 = extract<39:32>(v6076)
  t439 = extract<31:24>(v6076)
  t440 = extract<23:16>(v6076)
  t441 = extract<15:8>(v6076)
  t442 = extract<63:56>(v6429)
  t443 = extract<55:48>(v6429)
  t444 = extract<47:40>(v6429)
  t445 = extract<39:32>(v6429)
  t446 = extract<31:24>(v6429)
  t447 = extract<23:16>(v6429)
  t448 = extract<15:8>(v6429)
  t449 = extract<63:56>(v6752)
  t450 = extract<55:48>(v6752)
  t451 = extract<47:40>(v6752)
  t452 = extract<39:32>(v6752)
  t453 = extract<31:24>(v6752)
  t454 = extract<23:16>(v6752)
  t455 = extract<15:8>(v6752)
  t456 = extract<63:56>(v6793)
  t457 = extract<55:48>(v6793)
  t458 = extract<47:40>(v6793)
  t459 = extract<39:32>(v6793)
  t460 = extract<63:56>(v6866)
  t461 = extract<55:48>(v6866)
  t462 = extract<47:40>(v6866)
  t463 = extract<39:32>(v6866)
  t464 = extract<31:24>(v6866)
  t465 = extract<23:16>(v6866)
  t466 = extract<15:8>(v6866)
  t467 = (0xff8c87a2 + extract<31:0>(v6983))
  t468 = (0xff8c87a2 | extract<31:0>(v6983))
  t469 = (v6987 - v7006)
  t470 = extract<31:0>(v6983)
  t471 = (v7025 & 0xffffff)
  t472 = (v6987 & 0xffffff)
  t473 = (v7016 & 0xffffff)
  t474 = extract<31:0>(v7056)
  t475 = (v7063 & 0xffffff)
  t476 = (v7030 - v7038)
  t477 = (v7112 + extract<31:0>(v7091))
  t478 = (v7046 - v7038)
  t479 = (0xffbc8397 | extract<31:0>(v7056))
  t480 = (v7121 + 0xffbc8397)
  t481 = (v7167 - extract<31:0>(v7153))
  t482 = (v7178 - v7157)
  t483 = (v7167 & 0xffffff)
  t484 = (v7187 & 0xffffff)
  t485 = (v7066 - v7212)
  t486 = extract<31:0>(v7091)
  t487 = (v7254 & 0xffffff)
  t488 = (v7263 - 0x437c69)
  t489 = (extract<31:0>(v7288) & extract<31:0>(v7091))
  t490 = (v7290 | extract<31:0>(v7250))
  t491 = extract<31:0>(v7228)
  t492 = (v7306 | 0x7e01)
  t493 = (v7157 + extract<31:0>(v7153))
  t494 = -(v7319)
  t495 = (v7328 & 0xffffff)
  t496 = (extract<31:0>(v7353) & extract<31:0>(v7153))
  t497 = (v7220 - v7212)
  t498 = (v7386 + 0x7e01)
  t499 = (extract<31:0>(v7384) | v7355)
  t500 = (v7404 + v7309)
  t501 = (v7395 + v7298)
  t502 = (v7421 - v7412)
  t503 = extract<63:56>(v7645)
  t504 = extract<55:48>(v7645)
  t505 = extract<47:40>(v7645)
  t506 = extract<39:32>(v7645)
  t507 = extract<31:24>(v7645)
  t508 = extract<23:16>(v7645)
  t509 = extract<15:8>(v7645)
  t510 = extract<63:56>(v7660)
  t511 = extract<55:48>(v7660)
  t512 = extract<47:40>(v7660)
  t513 = extract<39:32>(v7660)
  t514 = extract<31:24>(v7660)
  t515 = extract<23:16>(v7660)
  t516 = extract<15:8>(v7660)
  t517 = extract<63:56>(v6965)
  t518 = extract<55:48>(v6965)
  t519 = extract<47:40>(v6965)
  t520 = extract<39:32>(v6965)
  t521 = extract<31:24>(v6965)
  t522 = extract<23:16>(v6965)
  t523 = extract<15:8>(v6965)
  t524 = extract<63:56>(v7754)
  t525 = extract<55:48>(v7754)
  t526 = extract<47:40>(v7754)
  t527 = extract<39:32>(v7754)
  t528 = extract<31:24>(v7754)
  t529 = extract<23:16>(v7754)
  t530 = extract<15:8>(v7754)
  t531 = extract<63:56>(v7839)
  t532 = extract<55:48>(v7839)
  t533 = extract<47:40>(v7839)
  t534 = extract<39:32>(v7839)
  t535 = extract<31:24>(v7839)
  t536 = extract<23:16>(v7839)
  t537 = extract<15:8>(v7839)
  t538 = extract<63:56>(v7882)
  t539 = extract<55:48>(v7882)
  t540 = extract<47:40>(v7882)
  t541 = extract<39:32>(v7882)
  t542 = extract<31:24>(v7882)
  t543 = extract<23:16>(v7882)
  t544 = extract<15:8>(v7882)
  t545 = extract<63:56>(v7915)
  t546 = extract<55:48>(v7915)
  t547 = extract<47:40>(v7915)
  t548 = extract<39:32>(v7915)
  t549 = extract<31:24>(v7915)
  t550 = extract<23:16>(v7915)
  t551 = extract<15:8>(v7915)
  t552 = extract<63:56>(v8059)
  t553 = extract<55:48>(v8059)
  t554 = extract<47:40>(v8059)
  t555 = extract<39:32>(v8059)
  t556 = extract<31:24>(v8059)
  t557 = extract<23:16>(v8059)
  t558 = extract<15:8>(v8059)
  t559 = extract<63:56>(v8370)
  t560 = extract<55:48>(v8370)
  t561 = extract<47:40>(v8370)
  t562 = extract<39:32>(v8370)
  t563 = extract<31:24>(v8370)
  t564 = extract<23:16>(v8370)
  t565 = extract<15:8>(v8370)
  t566 = extract<63:56>(v8378)
  t567 = extract<55:48>(v8378)
  t568 = extract<47:40>(v8378)
  t569 = extract<39:32>(v8378)
  t570 = extract<31:24>(v8378)
  t571 = extract<23:16>(v8378)
  t572 = extract<15:8>(v8378)
  t573 = extract<63:56>(v8410)
  t574 = extract<55:48>(v8410)
  t575 = extract<47:40>(v8410)
  t576 = extract<39:32>(v8410)
  t577 = extract<31:24>(v8410)
  t578 = extract<23:16>(v8410)
  t579 = extract<15:8>(v8410)
  t580 = extract<63:56>(v8408)
  t581 = extract<55:48>(v8408)
  t582 = extract<47:40>(v8408)
  t583 = extract<39:32>(v8408)
  t584 = extract<31:24>(v8408)
  t585 = extract<23:16>(v8408)
  t586 = extract<15:8>(v8408)
  t587 = extract<63:56>(v8556)
  t588 = extract<55:48>(v8556)
  t589 = extract<47:40>(v8556)
  t590 = extract<39:32>(v8556)
  t591 = extract<31:24>(v8556)
  t592 = extract<23:16>(v8556)
  t593 = extract<15:8>(v8556)
  t594 = extract<7:0>(v8604)
  t595 = (0x2 * extract<7:0>(v8604))
  t596 = (0x3 * extract<7:0>(v8604))
  t597 = (0x4 * extract<7:0>(v8604))
  t598 = (0x5 * extract<7:0>(v8604))
  t599 = (0x6 * extract<7:0>(v8604))
  t600 = (0x7 * extract<7:0>(v8604))
  t601 = (0x8 * extract<7:0>(v8604))
  t602 = (0x9 * extract<7:0>(v8604))
  t603 = (0xa * extract<7:0>(v8604))
  t604 = (0xb * extract<7:0>(v8604))
  t605 = (0xc * extract<7:0>(v8604))
  t606 = (0xd * extract<7:0>(v8604))
  t607 = (0xe * extract<7:0>(v8604))
  t608 = (0xf * extract<7:0>(v8604))
  t609 = (0x10 * extract<7:0>(v8604))
  t610 = (0x11 * extract<7:0>(v8604))
  t611 = (0x12 * extract<7:0>(v8604))
  t612 = (0x13 * extract<7:0>(v8604))
  t613 = (0x14 * extract<7:0>(v8604))
  t614 = (0x15 * extract<7:0>(v8604))
  t615 = (0x16 * extract<7:0>(v8604))
  t616 = (0x17 * extract<7:0>(v8604))
  t617 = (0x18 * extract<7:0>(v8604))
  t618 = (0x19 * extract<7:0>(v8604))
  t619 = (0x1a * extract<7:0>(v8604))
  t620 = (0x1b * extract<7:0>(v8604))
  t621 = (0x1c * extract<7:0>(v8604))
  t622 = (0x1d * extract<7:0>(v8604))
  t623 = (0x1e * extract<7:0>(v8604))
  t624 = (0x1f * extract<7:0>(v8604))
  t625 = (0x20 * extract<7:0>(v8604))
  t626 = (0x21 * extract<7:0>(v8604))
  t627 = (0x22 * extract<7:0>(v8604))
  t628 = (0x23 * extract<7:0>(v8604))
  t629 = (0x24 * extract<7:0>(v8604))
  t630 = (0x25 * extract<7:0>(v8604))
  t631 = (0x26 * extract<7:0>(v8604))
  t632 = (0x27 * extract<7:0>(v8604))
  t633 = (0x28 * extract<7:0>(v8604))
  t634 = (0x29 * extract<7:0>(v8604))
  t635 = (0x2a * extract<7:0>(v8604))
  t636 = (0x2b * extract<7:0>(v8604))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cd2345: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14060c607: mov rbp, rsp
    rbp = v2770;

    // 0x14060c611: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14060c61c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14060c62e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14060c63a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14060c659: mov rdx, r8
    rdx = v2863;

    // 0x14060c694: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14060c6a6: setb bl
    rbx = t1;

    // 0x14060c6a9: or bl, r13b
    rbx = t1;

    // 0x14060c6af: imul rsi, r9
    rsi = v2877;

    // 0x14060c6b3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14060c6ce: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14060c6dd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14060c6e9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14060c6f8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14060c700: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14060c70c: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14060c722: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14060c727: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x14060c747: mov r11, r10
    r11 = v2844;

    // 0x14060c74d: add rsi, rdx
    rsi = t2;

    // 0x14060c761: sub rax, rsi
    rax = t3;

    // 0x14060c76b: add rcx, rax
    rcx = t4;

    // 0x14060c775: add r15, rax
    r15 = t5;

    // 0x14060c77f: mov r10, rdi
    r10 = v2923;

    // 0x14060c782: mov r12, rdi
    r12 = v2923;

    // 0x14060c785: sub r10, r8
    r10 = t6;

    // 0x14060c7a8: mov r15, r11
    r15 = v3078;

    // 0x14060c7be: mov r11, rdx
    r11 = v3027;

    // 0x14060c7c1: sub r11, r8
    r11 = t7;

    // 0x14060c7c4: add r11, r9
    r11 = t8;

    // 0x14060c7d6: sub r11, r10
    r11 = v3233;

    // 0x14060c7e3: add rbx, r11
    rbx = t9;

    // 0x14060c7e6: add r10, r8
    r10 = v2863;

    // 0x14060c809: sub r8, rdx
    r8 = t10;

    // 0x14060c80c: sub r8, rax
    r8 = t11;

    // 0x14060c819: add r10, r8
    r10 = t12;

    // 0x14060c820: add rax, rdx
    rax = t13;

    // 0x14060c823: add rax, r10
    rax = v3358;

    // 0x14060c857: imul rax, rsi
    rax = v3413;

    // 0x14060c88f: sub r8, r10
    r8 = v3473;

    // 0x14060c8a3: add rax, r10
    rax = v3499;

    // 0x14060c8aa: add rax, r11
    rax = v3507;

    // 0x14060c8c1: mov r8, rbx
    r8 = v3295;

    // 0x14060c8c4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2950;

    // 0x14060c8ef: mov rdi, r15
    rdi = v3206;

    // 0x14060c8f5: sub r8, r10
    r8 = v3592;

    // 0x14060c908: add rcx, r10
    rcx = v3618;

    // 0x14060c91c: add rax, r9
    rax = v3636;

    // 0x14060c930: mov rax, qword ptr [rbp - 0x38]
    rax = v3001;

    // 0x14060c934: mov r10, rax
    r10 = v3669;

    // 0x14060c937: xor r10, r8
    r10 = v3667;

    // 0x14060c93e: mov rcx, r10
    rcx = v3680;

    // 0x14060c945: mov r9, r10
    r9 = v3680;

    // 0x14060c959: mov rbx, rax
    rbx = v3669;

    // 0x14060c95c: xor rbx, r11
    rbx = v3709;

    // 0x14060c963: mov rcx, rbx
    rcx = v3720;

    // 0x14060c96a: mov r14, rbx
    r14 = v3720;

    // 0x14060c98c: mov r11, rax
    r11 = v3669;

    // 0x14060c98f: xor r11, r10
    r11 = v3771;

    // 0x14060c996: mov rcx, r11
    rcx = v3782;

    // 0x14060c99d: mov r8, r11
    r8 = v3782;

    // 0x14060c9bb: mov r11, rax
    r11 = v3669;

    // 0x14060c9be: xor r11, r10
    r11 = v3829;

    // 0x14060c9c5: mov rcx, r11
    rcx = v3840;

    // 0x14060c9cc: mov rbx, r11
    rbx = v3840;

    // 0x14060ca23: mov r11, rax
    r11 = v3669;

    // 0x14060ca26: xor r11, r10
    r11 = v3949;

    // 0x14060ca2d: mov rcx, r11
    rcx = v3960;

    // 0x14060ca34: mov r14, r11
    r14 = v3960;

    // 0x14060ca70: mov rbx, r12
    rbx = v3167;

    // 0x14060ca73: xor rbx, r10
    rbx = t14;

    // 0x14060ca76: imul rbx, r10
    rbx = t15;

    // 0x14060ca7a: mov rcx, rbx
    rcx = v4050;

    // 0x14060ca7d: shr rcx, 0x3c
    rcx = t16;

    // 0x14060ca81: mov r11, rbx
    r11 = v4050;

    // 0x14060ca84: shr r11, 0x20
    r11 = t17;

    // 0x14060ca88: shr r11, cl
    r11 = t18;

    // 0x14060ca95: mov r15, r12
    r15 = v3167;

    // 0x14060ca98: xor r15, r14
    r15 = t19;

    // 0x14060ca9b: imul r15, r14
    r15 = t20;

    // 0x14060ca9f: mov rcx, r15
    rcx = v4090;

    // 0x14060caa2: shr rcx, 0x3c
    rcx = t21;

    // 0x14060caa6: mov r9, r15
    r9 = v4090;

    // 0x14060caa9: shr r9, 0x20
    r9 = t22;

    // 0x14060caad: shr r9, cl
    r9 = t23;

    // 0x14060cab0: xor r11, rbx
    r11 = t24;

    // 0x14060cab3: imul r11, r10
    r11 = t25;

    // 0x14060cab7: xor r9, r15
    r9 = t26;

    // 0x14060caba: imul r9, r14
    r9 = t27;

    // 0x14060cabe: xor r11, r9
    r11 = t28;

    // 0x14060cacb: xor r10, r11
    r10 = t29;

    // 0x14060cad8: mov rbx, r12
    rbx = v3167;

    // 0x14060cadb: xor rbx, r11
    rbx = t30;

    // 0x14060cade: imul rbx, r11
    rbx = t31;

    // 0x14060cae2: mov rcx, rbx
    rcx = v4168;

    // 0x14060cae5: shr rcx, 0x3c
    rcx = t32;

    // 0x14060cae9: mov r14, rbx
    r14 = v4168;

    // 0x14060caec: shr r14, 0x20
    r14 = t33;

    // 0x14060caf0: shr r14, cl
    r14 = t34;

    // 0x14060caf3: xor r14, rbx
    r14 = t35;

    // 0x14060caf6: imul r14, r11
    r14 = t36;

    // 0x14060cafa: xor r14, r9
    r14 = t37;

    // 0x14060cb07: xor r11, r14
    r11 = t38;

    // 0x14060cb14: mov r14, r12
    r14 = v3167;

    // 0x14060cb1e: xor r14, rbx
    r14 = t39;

    // 0x14060cb21: imul r14, rbx
    r14 = t40;

    // 0x14060cb25: mov rcx, r14
    rcx = v4246;

    // 0x14060cb28: shr rcx, 0x3c
    rcx = t41;

    // 0x14060cb2c: mov r15, r14
    r15 = v4246;

    // 0x14060cb2f: shr r15, 0x20
    r15 = t42;

    // 0x14060cb33: shr r15, cl
    r15 = t43;

    // 0x14060cb36: or r11, r10
    r11 = t44;

    // 0x14060cb39: xor r15, r14
    r15 = t45;

    // 0x14060cb3c: imul r15, rbx
    r15 = t46;

    // 0x14060cb40: xor r15, r9
    r15 = t47;

    // 0x14060cb4d: xor rcx, r15
    rcx = t48;

    // 0x14060cb63: sub r10, r8
    r10 = v4322;

    // 0x14060cb70: imul r10, rax
    r10 = v4324;

    // 0x14060cb76: or rcx, r11
    rcx = t49;

    // 0x14060cb79: sete al
    rax = t50;

    // 0x14060cb86: xor r12, r11
    r12 = t51;

    // 0x14060cb89: imul r12, r11
    r12 = t52;

    // 0x14060cb8d: mov rcx, r12
    rcx = v4374;

    // 0x14060cb90: shr rcx, 0x3c
    rcx = t53;

    // 0x14060cb94: mov r14, r12
    r14 = v4374;

    // 0x14060cb97: shr r14, 0x20
    r14 = t54;

    // 0x14060cb9b: shr r14, cl
    r14 = t55;

    // 0x14060cb9e: and eax, esi
    rax = t56;

    // 0x14060cba4: xor r14, r12
    r14 = t57;

    // 0x14060cba7: imul r14, r11
    r14 = t58;

    // 0x14060cbab: xor r14, r9
    r14 = t59;

    // 0x14060cbae: add r10, r8
    r10 = v4345;

    // 0x14060cbb1: sub r14, r10
    r14 = t60;

    // 0x14060cbbe: add rsi, r14
    rsi = t61;

    // 0x14060cbcb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3029;

    // 0x14060cbcf: mov r11, rbx
    r11 = v4468;

    // 0x14060cbd2: xor r11, r8
    r11 = t62;

    // 0x14060cbd5: imul r11, r8
    r11 = t63;

    // 0x14060cbd9: mov rcx, r11
    rcx = v4479;

    // 0x14060cbdc: shr rcx, 0x3c
    rcx = t64;

    // 0x14060cbe0: mov r9, r11
    r9 = v4479;

    // 0x14060cbe3: shr r9, 0x20
    r9 = t65;

    // 0x14060cbe7: shr r9, cl
    r9 = t66;

    // 0x14060cbea: imul rsi, rax
    rsi = t67;

    // 0x14060cbee: add rsi, r10
    rsi = t68;

    // 0x14060cbf1: xor r9, r11
    r9 = t69;

    // 0x14060cbf4: imul r9, r8
    r9 = t70;

    // 0x14060cc02: mov r11, rbx
    r11 = v4468;

    // 0x14060cc05: xor r11, r10
    r11 = t71;

    // 0x14060cc08: imul r11, r10
    r11 = t72;

    // 0x14060cc0c: mov rcx, r11
    rcx = v4542;

    // 0x14060cc0f: shr rcx, 0x3c
    rcx = t73;

    // 0x14060cc13: mov r8, r11
    r8 = v4542;

    // 0x14060cc16: shr r8, 0x20
    r8 = t74;

    // 0x14060cc1a: shr r8, cl
    r8 = t75;

    // 0x14060cc1d: xor r8, r11
    r8 = t76;

    // 0x14060cc20: imul r8, r10
    r8 = t77;

    // 0x14060cc24: xor r8, r9
    r8 = t78;

    // 0x14060cc31: mov r11, rbx
    r11 = v4468;

    // 0x14060cc34: mov rdx, rbx
    rdx = v4468;

    // 0x14060cc37: xor r11, r10
    r11 = t79;

    // 0x14060cc3a: imul r11, r10
    r11 = t80;

    // 0x14060cc3e: mov rcx, r11
    rcx = v4602;

    // 0x14060cc41: shr rcx, 0x3c
    rcx = t81;

    // 0x14060cc45: mov rbx, r11
    rbx = v4602;

    // 0x14060cc48: shr rbx, 0x20
    rbx = t82;

    // 0x14060cc4c: shr rbx, cl
    rbx = t83;

    // 0x14060cc59: xor rcx, r8
    rcx = t84;

    // 0x14060cc5c: xor rbx, r11
    rbx = t85;

    // 0x14060cc5f: imul rbx, r10
    rbx = t86;

    // 0x14060cc63: xor rbx, r9
    rbx = t87;

    // 0x14060cc70: xor r10, rbx
    r10 = t88;

    // 0x14060cc73: mov r11, qword ptr [rbp - 0x20]
    r11 = v2921;

    // 0x14060cc7d: mov r12, rdi
    r12 = v3590;

    // 0x14060cc8a: sub r8, rsi
    r8 = t89;

    // 0x14060cc98: or r10, rcx
    r10 = t90;

    // 0x14060cc9b: sete bl
    rbx = t91;

    // 0x14060ccab: mov r10, rdx
    r10 = v4593;

    // 0x14060ccae: xor r10, rdi
    r10 = t92;

    // 0x14060ccb1: imul r10, rdi
    r10 = t93;

    // 0x14060ccb5: mov rcx, r10
    rcx = v4734;

    // 0x14060ccb8: shr rcx, 0x3c
    rcx = t94;

    // 0x14060ccbc: mov r11, r10
    r11 = v4734;

    // 0x14060ccbf: shr r11, 0x20
    r11 = t95;

    // 0x14060ccc3: shr r11, cl
    r11 = t96;

    // 0x14060ccc6: xor r11, r10
    r11 = t97;

    // 0x14060ccc9: imul r11, rdi
    r11 = t98;

    // 0x14060cccd: xor r11, r9
    r11 = t99;

    // 0x14060cce2: sete al
    rax = t100;

    // 0x14060ccf8: mov r10, rdx
    r10 = v4593;

    // 0x14060ccfb: xor r10, rdi
    r10 = t101;

    // 0x14060ccfe: imul r10, rdi
    r10 = t102;

    // 0x14060cd02: mov rcx, r10
    rcx = v4826;

    // 0x14060cd05: shr rcx, 0x3c
    rcx = t103;

    // 0x14060cd09: mov r11, r10
    r11 = v4826;

    // 0x14060cd0c: shr r11, 0x20
    r11 = t104;

    // 0x14060cd10: shr r11, cl
    r11 = t105;

    // 0x14060cd13: xor r11, r10
    r11 = t106;

    // 0x14060cd16: imul r11, rdi
    r11 = t107;

    // 0x14060cd1a: xor r11, r9
    r11 = t108;

    // 0x14060cd1d: sub r11, rsi
    r11 = t109;

    // 0x14060cd20: sub r11, r8
    r11 = v4873;

    // 0x14060cd2d: add rdi, r11
    rdi = t110;

    // 0x14060cd3a: mov r15, qword ptr [rbp - 0x90]
    r15 = v3295;

    // 0x14060cd41: mov r11, r15
    r11 = v4901;

    // 0x14060cd4b: mov rcx, r11
    rcx = v4912;

    // 0x14060cd52: mov r9, r11
    r9 = v4912;

    // 0x14060cd69: mov r14, r15
    r14 = v4901;

    // 0x14060cd73: mov rcx, r14
    rcx = v4959;

    // 0x14060cd7a: mov r11, r14
    r11 = v4959;

    // 0x14060cd9c: mov rbx, r15
    rbx = v4901;

    // 0x14060cda6: mov rcx, rbx
    rcx = v5021;

    // 0x14060cdad: mov r14, rbx
    r14 = v5021;

    // 0x14060cde9: add r10, rsi
    r10 = v4512;

    // 0x14060cdf6: sub r11, r10
    r11 = t111;

    // 0x14060ce1b: mov rax, r15
    rax = v4901;

    // 0x14060ce1e: mov r14, r15
    r14 = v4901;

    // 0x14060ce28: mov rcx, r14
    rcx = v5165;

    // 0x14060ce2f: mov r15, r14
    r15 = v5165;

    // 0x14060ce5d: mov r15, rdx
    r15 = v5228;

    // 0x14060ce6e: mov rbx, rax
    rbx = v5154;

    // 0x14060ce78: mov rcx, rbx
    rcx = v5259;

    // 0x14060ce7f: mov r14, rbx
    r14 = v5259;

    // 0x14060ce93: sub r14, rsi
    r14 = t112;

    // 0x14060ce96: sub r14, r8
    r14 = v5306;

    // 0x14060ce99: sub r14, rdi
    r14 = v5314;

    // 0x14060ce9c: sub r14, r11
    r14 = v5322;

    // 0x14060cea9: add rcx, r14
    rcx = t113;

    // 0x14060ceac: add r10, qword ptr [rbp - 0xb0]
    r10 = t114;

    // 0x14060ceb3: add r10, r11
    r10 = v5348;

    // 0x14060cec0: add rax, r10
    rax = t115;

    // 0x14060cec7: add rax, rcx
    rax = v5366;

    // 0x14060cece: mov rax, qword ptr [rbp - 0x38]
    rax = v3001;

    // 0x14060ced2: mov rcx, rax
    rcx = v5397;

    // 0x14060cf02: add r9, rdx
    r9 = v5410;

    // 0x14060cf05: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x14060cf09: mov r13, qword ptr [rbp - 0x48]
    r13 = v3029;

    // 0x14060cf0d: sub rax, r13
    rax = t116;

    // 0x14060cf14: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4021;

    // 0x14060cf5b: mov rdi, r9
    rdi = v5429;

    // 0x14060cf62: mov rdx, r9
    rdx = v5429;

    // 0x14060cf65: mov r10, r9
    r10 = v5429;

    // 0x14060cfb9: mov r8, r9
    r8 = v5678;

    // 0x14060cfc6: mov r8, r10
    r8 = v5576;

    // 0x14060cfd0: mov r12, r10
    r12 = v5576;

    // 0x14060d007: mov r11, rax
    r11 = v5801;

    // 0x14060d061: mov rax, rcx
    rax = v5702;

    // 0x14060d077: lea rdi, [rsi + r13]
    rdi = v5439;

    // 0x14060d07b: sub rax, rdi
    rax = t117;

    // 0x14060d085: imul rax, qword ptr [rbp - 0xa0]
    rax = v5993;

    // 0x14060d08d: add rsi, rax
    rsi = v6012;

    // 0x14060d090: mov r8, rax
    r8 = v6012;

    // 0x14060d09a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5441;

    // 0x14060d09e: sub rdx, rsi
    rdx = t118;

    // 0x14060d0af: mov rax, qword ptr [rbp - 0x18]
    rax = v3027;

    // 0x14060d0b3: sub rax, rdi
    rax = t119;

    // 0x14060d0b6: add rax, rcx
    rax = t120;

    // 0x14060d0b9: mov rcx, rdx
    rcx = v6039;

    // 0x14060d0bc: imul rcx, qword ptr [rbp - 0x28]
    rcx = t121;

    // 0x14060d0c1: sub rax, rcx
    rax = t122;

    // 0x14060d0c4: mov rsi, rcx
    rsi = v6076;

    // 0x14060d0cb: sub rax, r8
    rax = t123;

    // 0x14060d0d8: add rcx, rax
    rcx = t124;

    // 0x14060d0e7: sub rdx, rsi
    rdx = t125;

    // 0x14060d0ea: sub rdx, rcx
    rdx = v6134;

    // 0x14060d0ed: mov r13, rdx
    r13 = v6142;

    // 0x14060d0f5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3001;

    // 0x14060d0f9: mov r10, rdx
    r10 = v6154;

    // 0x14060d0ff: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2818;

    // 0x14060d103: mov r9, rcx
    r9 = v6165;

    // 0x14060d117: mov r11, r10
    r11 = v6158;

    // 0x14060d11e: mov rax, rdx
    rax = v6183;

    // 0x14060d125: mov r8, rax
    r8 = v6212;

    // 0x14060d12c: add r8, r11
    r8 = v6206;

    // 0x14060d12f: mov rdi, r10
    rdi = v6158;

    // 0x14060d136: mov rbx, rdi
    rbx = v6235;

    // 0x14060d13d: add rbx, r8
    rbx = v6225;

    // 0x14060d14a: mov rsi, rbx
    rsi = v6248;

    // 0x14060d150: add rsi, rsi
    rsi = v6260;

    // 0x14060d153: add r14, rbx
    r14 = v6256;

    // 0x14060d156: mov r15, rbx
    r15 = v6248;

    // 0x14060d160: mov r12, r14
    r12 = v6275;

    // 0x14060d163: sub r14, rsi
    r14 = v6275;

    // 0x14060d16f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5228;

    // 0x14060d173: or rsi, qword ptr [rbp - 0x88]
    rsi = v5119;

    // 0x14060d17e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4678;

    // 0x14060d1c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3014;

    // 0x14060d1d0: mov r15, qword ptr [rbp - 0x138]
    r15 = v3366;

    // 0x14060d1df: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3001;

    // 0x14060d1eb: mov r9, qword ptr [rbp - 0x40]
    r9 = v2818;

    // 0x14060d1f7: mov r12, r9
    r12 = v6470;

    // 0x14060d1fa: mov r9, rsi
    r9 = v6369;

    // 0x14060d267: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6012;

    // 0x14060d26e: mov r8, qword ptr [rbp - 0x18]
    r8 = v6076;

    // 0x14060d272: lea rax, [rsi + r8]
    rax = t126;

    // 0x14060d276: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5991;

    // 0x14060d27d: add rax, rdx
    rax = t127;

    // 0x14060d280: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6306;

    // 0x14060d284: add rax, rdi
    rax = v6674;

    // 0x14060d287: mov rcx, r9
    rcx = v6659;

    // 0x14060d28a: sub rcx, rax
    rcx = t128;

    // 0x14060d28d: mov rax, r8
    rax = v6668;

    // 0x14060d290: add rax, rdx
    rax = t129;

    // 0x14060d293: add rax, rsi
    rax = t130;

    // 0x14060d296: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6119;

    // 0x14060d29d: sub rcx, rdx
    rcx = v6694;

    // 0x14060d2a0: add rax, rdx
    rax = v6712;

    // 0x14060d2a3: add rax, rdi
    rax = v6730;

    // 0x14060d2a6: mov r11, qword ptr [rbp - 0x70]
    r11 = v6323;

    // 0x14060d2ae: add rax, rcx
    rax = v6738;

    // 0x14060d2b5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4678;

    // 0x14060d2c6: or rcx, qword ptr [rbp - 0x28]
    rcx = v4404;

    // 0x14060d2ce: mov r8, qword ptr [rbp - 0x150]
    r8 = v3127;

    // 0x14060d2d5: imul rcx, r8
    rcx = t131;

    // 0x14060d2e6: mov r10, qword ptr [rbp - 0x158]
    r10 = v3087;

    // 0x14060d2ed: sub rsi, r10
    rsi = t132;

    // 0x14060d2f0: sub rsi, rcx
    rsi = t133;

    // 0x14060d2fd: add rdx, rsi
    rdx = t134;

    // 0x14060d300: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3108;

    // 0x14060d307: add rdi, qword ptr [rbp - 0x130]
    rdi = t135;

    // 0x14060d318: add rbx, r10
    rbx = t136;

    // 0x14060d31f: mov r14, qword ptr [rbp - 0x50]
    r14 = v4690;

    // 0x14060d327: mov rsi, r8
    rsi = v6811;

    // 0x14060d32a: sub rsi, rcx
    rsi = t137;

    // 0x14060d32d: sub rsi, rdx
    rsi = v6893;

    // 0x14060d330: sub rdi, rcx
    rdi = t138;

    // 0x14060d333: sub rdi, rdx
    rdi = v6909;

    // 0x14060d336: add rcx, rbx
    rcx = t139;

    // 0x14060d339: add rcx, rdx
    rcx = v6925;

    // 0x14060d341: sub rdi, rsi
    rdi = v6917;

    // 0x14060d344: add rcx, rsi
    rcx = v6933;

    // 0x14060d34b: add rcx, rdi
    rcx = v6953;

    // 0x14060d34e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5576;

    // 0x14060d358: mov rax, qword ptr [rbp - 0x48]
    rax = v3029;

    // 0x14060d362: add r13d, eax
    r13 = t140;

    // 0x14060d365: add r13d, edx
    r13 = t140;

    // 0x14060d36b: or edx, eax
    rdx = t141;

    // 0x14060d36d: mov edi, r13d
    rdi = t140;

    // 0x14060d370: sub r13d, edx
    r13 = t142;

    // 0x14060d373: mov edx, eax
    rdx = t143;

    // 0x14060d37a: and edx, esi
    rdx = t144;

    // 0x14060d37c: and edi, esi
    rdi = t145;

    // 0x14060d37e: and r13d, esi
    r13 = t146;

    // 0x14060d381: mov r8, rax
    r8 = v6983;

    // 0x14060d384: shr r8, 0x18
    r8 = t147;

    // 0x14060d388: mov ebx, r8d
    rbx = t148;

    // 0x14060d38b: and ebx, esi
    rbx = t149;

    // 0x14060d397: seta sil
    rsi = t150;

    // 0x14060d3a5: mov r10, qword ptr [rbp - 0x148]
    r10 = v3519;

    // 0x14060d3ac: mov r11, qword ptr [rbp - 0x140]
    r11 = v3648;

    // 0x14060d3b7: mov r11, qword ptr [rbp - 0x110]
    r11 = v5619;

    // 0x14060d3be: add r11d, r8d
    r11 = t151;

    // 0x14060d3c1: add r11d, esi
    r11 = t152;

    // 0x14060d3c4: sub r11d, dword ptr [rbp - 0x58]
    r11 = t152;

    // 0x14060d3cd: seta dl
    rdx = t153;

    // 0x14060d3d0: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5678;

    // 0x14060d3d7: or r12d, r8d
    r12 = t154;

    // 0x14060d3df: add r11d, edi
    r11 = t155;

    // 0x14060d3e2: mov edi, r11d
    rdi = t155;

    // 0x14060d3e5: sub r11d, edx
    r11 = t156;

    // 0x14060d3e8: sub r11d, r12d
    r11 = t157;

    // 0x14060d3eb: mov r10d, r11d
    r10 = t157;

    // 0x14060d3ee: shl r11, 0x18
    r11 = t158;

    // 0x14060d3f2: or r13, r11
    r13 = t159;

    // 0x14060d3f5: and edi, r15d
    rdi = t160;

    // 0x14060d3f8: and r10d, r15d
    r10 = t161;

    // 0x14060d3fb: shr rax, 0x30
    rax = t162;

    // 0x14060d404: seta r11b
    r11 = t163;

    // 0x14060d408: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5657;

    // 0x14060d40f: add ebx, esi
    rbx = t164;

    // 0x14060d411: and ebx, r15d
    rbx = t165;

    // 0x14060d414: mov r15, rbx
    r15 = v7264;

    // 0x14060d420: sete bl
    rbx = t166;

    // 0x14060d423: and ebx, esi
    rbx = t167;

    // 0x14060d425: or ebx, r11d
    rbx = t168;

    // 0x14060d428: mov esi, eax
    rsi = t169;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    rsi = t170;

    // 0x14060d430: mov r11, r12
    r11 = v7158;

    // 0x14060d433: add r11d, edx
    r11 = t171;

    // 0x14060d436: neg r11d
    r11 = t172;

    // 0x14060d439: mov r15, r11
    r15 = v7329;

    // 0x14060d446: sete r11b
    r11 = t173;

    // 0x14060d44a: and r11d, edx
    r11 = t174;

    // 0x14060d452: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5801;

    // 0x14060d459: mov r10, qword ptr [rbp - 0x100]
    r10 = v5898;

    // 0x14060d464: seta dl
    rdx = t175;

    // 0x14060d467: add edi, eax
    rdi = t176;

    // 0x14060d469: add edi, 0x7e01
    rdi = t177;

    // 0x14060d46f: or edx, r11d
    rdx = t178;

    // 0x14060d472: add edx, esi
    rdx = t179;

    // 0x14060d474: add edi, ebx
    rdi = t180;

    // 0x14060d476: sub edi, dword ptr [rbp - 0x64]
    rdi = t180;

    // 0x14060d479: sub edi, edx
    rdi = t181;

    // 0x14060d485: and r13, rdx
    r13 = t182;

    // 0x14060d488: shl rdi, 0x30
    rdi = t183;

    // 0x14060d48c: or r13, rdi
    r13 = t184;

    // 0x14060d48f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2988;

    // 0x14060d496: sub rdx, r13
    rdx = t185;

    // 0x14060d499: mov rdi, rdx
    rdi = v7472;

    // 0x14060d49c: mov r15, rdx
    r15 = v7472;

    // 0x14060d49f: imul rdi, qword ptr [rbp - 0x10]
    rdi = t186;

    // 0x14060d4b2: lea rsi, [rdi + r13]
    rsi = t187;

    // 0x14060d4b6: sub r8, rsi
    r8 = t188;

    // 0x14060d4c3: add rdx, r8
    rdx = t189;

    // 0x14060d4ca: add rdi, rdx
    rdi = v7484;

    // 0x14060d4cd: sub r15, rdi
    r15 = t190;

    // 0x14060d4d0: mov rax, qword ptr [rbp - 0xe0]
    rax = v6248;

    // 0x14060d4de: add rax, rax
    rax = v7541;

    // 0x14060d4e1: sub rdi, rax
    rdi = v7539;

    // 0x14060d4ea: add r10, rdi
    r10 = v7564;

    // 0x14060d503: mov rdi, r10
    rdi = v7566;

    // 0x14060d509: mov rax, qword ptr [rbp - 0x20]
    rax = v4797;

    // 0x14060d511: lea r8, [rsi + rdx]
    r8 = v7497;

    // 0x14060d515: add r8, r15
    r8 = v7609;

    // 0x14060d518: mov rbx, r10
    rbx = v7566;

    // 0x14060d52e: mov r10, qword ptr [rbp - 0x80]
    r10 = v5378;

    // 0x14060d532: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x14060d53d: mov r10, qword ptr [rbp - 0x18]
    r10 = v6752;

    // 0x14060d559: sub rdi, rsi
    rdi = t191;

    // 0x14060d560: add rdi, r14
    rdi = v7709;

    // 0x14060d563: sub rdi, rdx
    rdi = v7724;

    // 0x14060d566: sub rdi, r15
    rdi = v7732;

    // 0x14060d569: mov r14, qword ptr [rbp - 0x70]
    r14 = v6323;

    // 0x14060d571: add rdi, r8
    rdi = v7611;

    // 0x14060d57c: mov r8, qword ptr [rbp - 0x50]
    r8 = v4690;

    // 0x14060d580: mov rcx, r8
    rcx = v7773;

    // 0x14060d583: or rcx, rax
    rcx = v7603;

    // 0x14060d586: mov r10, rax
    r10 = v7603;

    // 0x14060d589: mov r15, qword ptr [rbp - 0x10]
    r15 = v6793;

    // 0x14060d58d: or rcx, r15
    rcx = v7786;

    // 0x14060d590: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3001;

    // 0x14060d594: mov rax, qword ptr [rbp - 0x128]
    rax = v5973;

    // 0x14060d59e: imul rsi, rcx
    rsi = t192;

    // 0x14060d5a5: sub r9, rsi
    r9 = t193;

    // 0x14060d5ac: add r9, rsi
    r9 = v7807;

    // 0x14060d5af: add r9, rax
    r9 = t194;

    // 0x14060d5ba: mov r11, qword ptr [rbp - 0x88]
    r11 = v5119;

    // 0x14060d5c1: or rcx, r11
    rcx = v7788;

    // 0x14060d5c4: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5228;

    // 0x14060d5c8: or rcx, rbx
    rcx = v7860;

    // 0x14060d5cb: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3146;

    // 0x14060d5d2: imul rdx, rcx
    rdx = t195;

    // 0x14060d5d6: add rdx, qword ptr [rbp - 0x40]
    rdx = t196;

    // 0x14060d5e2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3029;

    // 0x14060d5e6: sub rdx, r13
    rdx = t197;

    // 0x14060d5e9: imul rdx, rcx
    rdx = t198;

    // 0x14060d5ed: add rdx, r13
    rdx = t199;

    // 0x14060d606: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3014;

    // 0x14060d60d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3042;

    // 0x14060d614: sub rdi, rdx
    rdi = t200;

    // 0x14060d617: mov rax, r15
    rax = v7786;

    // 0x14060d61a: imul rax, rdi
    rax = t201;

    // 0x14060d61e: add rdx, rax
    rdx = t202;

    // 0x14060d621: sub rcx, rdx
    rcx = t203;

    // 0x14060d624: mov rsi, rdx
    rsi = v7961;

    // 0x14060d631: add rdx, rcx
    rdx = t204;

    // 0x14060d638: add rax, rdx
    rax = v7957;

    // 0x14060d63b: sub rdi, rax
    rdi = t205;

    // 0x14060d642: mov rax, qword ptr [rbp - 0x90]
    rax = v3295;

    // 0x14060d649: sub rax, rsi
    rax = t206;

    // 0x14060d64c: sub rax, rdx
    rax = v8015;

    // 0x14060d64f: sub rax, rdi
    rax = v8023;

    // 0x14060d656: add rdx, rsi
    rdx = v7977;

    // 0x14060d659: add rdx, rdi
    rdx = v8043;

    // 0x14060d65c: add rdx, rax
    rdx = v8051;

    // 0x14060d6a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4021;

    // 0x14060d6c6: add rcx, rdx
    rcx = v8134;

    // 0x14060d6c9: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v8136;

    // 0x14060d6e1: imul rsi, qword ptr [rbp - 0x28]
    rsi = t207;

    // 0x14060d6e6: sub rdx, rsi
    rdx = t208;

    // 0x14060d6f3: add rdi, rdx
    rdi = t209;

    // 0x14060d6fa: sub rdx, rdi
    rdx = v8170;

    // 0x14060d707: add r8, rdx
    r8 = t210;

    // 0x14060d70e: sub rdx, r8
    rdx = v8192;

    // 0x14060d71b: add r9, rdx
    r9 = t211;

    // 0x14060d722: sub rdx, r9
    rdx = v8214;

    // 0x14060d72f: add r10, rdx
    r10 = t212;

    // 0x14060d736: add rax, qword ptr [rbp - 0xa8]
    rax = v2950;

    // 0x14060d740: add rax, rsi
    rax = t213;

    // 0x14060d743: add rax, rdi
    rax = v8274;

    // 0x14060d746: add rax, r8
    rax = v8282;

    // 0x14060d749: add rax, r9
    rax = v8290;

    // 0x14060d74c: add rax, r10
    rax = v8298;

    // 0x14060d759: add rcx, rax
    rcx = t214;

    // 0x14060d75c: add rcx, qword ptr [rbp - 0x80]
    rcx = t215;

    // 0x14060d767: pop rbp
    rbp = v2057;

    // 0x14044483d: mov rsp, r12
    rsp = v7647;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7660;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6965;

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
    r9 = v7754;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7839;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7882;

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
    rdi = v7915;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8059;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v8364;

    // 0x14000b5b6: mov rax, rcx
    rax = v8358;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v8414;

    // 0x14000b5c6: imul r10, r8
    r10 = t216;

    // 0x14000b5ca: mov rbx, r10
    rbx = v8500;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t217;

    // 0x14000b5d1: mov rcx, r10
    rcx = v8500;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t218;

    // 0x14000b5d8: shr rbx, cl
    rbx = t219;

    // 0x14000b5e5: xor rbx, r10
    rbx = t220;

    // 0x14000b5e8: imul rbx, r8
    rbx = t221;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t222;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t223;

    // 0x14000b5f3: or rax, r9
    rax = t224;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t225;

    // 0x14000b61a: xor rdi, rdx
    rdi = t226;

    // 0x14000b61d: xor rdi, rax
    rdi = t227;

    // 0x14000b620: imul rbx, rcx
    rbx = t228;

    // 0x14000b62b: sub rax, rbx
    rax = t229;

    // 0x14000b62e: mov rcx, rdi
    rcx = v8591;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x140428f2f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cd2356: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cd2367: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14060c606: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14060c615: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x1;
    *(uint8_t*)0x7fff001fed86 = 0xdd;
    *(uint8_t*)0x7fff001fed85 = 0x56;
    *(uint8_t*)0x7fff001fed84 = 0x5d;
    *(uint8_t*)0x7fff001fed83 = 0xef;
    *(uint8_t*)0x7fff001fed82 = 0x9f;
    *(uint8_t*)0x7fff001fed81 = 0xeb;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14060c621: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14060c62a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x14060c636: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x14060c679: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x9227539d20524434;

    // 0x14060c68d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xeac4c83ddfa4e700;

    // 0x14060c6a3: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xeac4c83ddfa4e6ff;

    // 0x14060c6bb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2950;

    // 0x14060c6d6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t321;
    *(uint8_t*)0x7fff001fecc6 = t322;
    *(uint8_t*)0x7fff001fecc5 = t323;
    *(uint8_t*)0x7fff001fecc4 = t324;
    *(uint8_t*)0x7fff001fecc3 = t325;
    *(uint8_t*)0x7fff001fecc2 = t326;
    *(uint8_t*)0x7fff001fecc1 = t327;
    *(uint64_t*)0x7fff001fecc0 = v2988;

    // 0x14060c6e5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x14060c6f1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t328;
    *(uint8_t*)0x7fff001fed7e = t329;
    *(uint8_t*)0x7fff001fed7d = t330;
    *(uint8_t*)0x7fff001fed7c = t331;
    *(uint8_t*)0x7fff001fed7b = t332;
    *(uint8_t*)0x7fff001fed7a = t333;
    *(uint8_t*)0x7fff001fed79 = t334;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x14060c708: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t335;
    *(uint8_t*)0x7fff001fedee = t336;
    *(uint8_t*)0x7fff001feded = t337;
    *(uint8_t*)0x7fff001fedec = t338;
    *(uint8_t*)0x7fff001fedeb = t339;
    *(uint8_t*)0x7fff001fedea = t340;
    *(uint8_t*)0x7fff001fede9 = t341;
    *(uint64_t*)0x7fff001fede8 = v3029;

    // 0x14060c714: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t342;
    *(uint8_t*)0x7fff001fecb6 = t343;
    *(uint8_t*)0x7fff001fecb5 = t344;
    *(uint8_t*)0x7fff001fecb4 = t345;
    *(uint8_t*)0x7fff001fecb3 = t346;
    *(uint8_t*)0x7fff001fecb2 = t347;
    *(uint8_t*)0x7fff001fecb1 = t348;
    *(uint64_t*)0x7fff001fecb0 = v3042;

    // 0x14060c71b: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14060c739: mov byte ptr [r9 + rsi], bl
    *(uint8_t*)0x7fff001feca8 = 0xfe;

    // 0x14060c750: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t349;
    *(uint8_t*)0x7fff001fecde = t350;
    *(uint8_t*)0x7fff001fecdd = t351;
    *(uint8_t*)0x7fff001fecdc = t352;
    *(uint8_t*)0x7fff001fecdb = t353;
    *(uint8_t*)0x7fff001fecda = t354;
    *(uint8_t*)0x7fff001fecd9 = t355;
    *(uint64_t*)0x7fff001fecd8 = v3087;

    // 0x14060c764: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t356;
    *(uint8_t*)0x7fff001fecd6 = t357;
    *(uint8_t*)0x7fff001fecd5 = t358;
    *(uint8_t*)0x7fff001fecd4 = t359;
    *(uint8_t*)0x7fff001fecd3 = t360;
    *(uint8_t*)0x7fff001fecd2 = t361;
    *(uint8_t*)0x7fff001fecd1 = t362;
    *(uint64_t*)0x7fff001fecd0 = v3108;

    // 0x14060c76e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t363;
    *(uint8_t*)0x7fff001fece6 = t364;
    *(uint8_t*)0x7fff001fece5 = t365;
    *(uint8_t*)0x7fff001fece4 = t366;
    *(uint8_t*)0x7fff001fece3 = t367;
    *(uint8_t*)0x7fff001fece2 = t368;
    *(uint8_t*)0x7fff001fece1 = t369;
    *(uint64_t*)0x7fff001fece0 = v3127;

    // 0x14060c778: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t370;
    *(uint8_t*)0x7fff001fecbe = t371;
    *(uint8_t*)0x7fff001fecbd = t372;
    *(uint8_t*)0x7fff001fecbc = t373;
    *(uint8_t*)0x7fff001fecbb = t374;
    *(uint8_t*)0x7fff001fecba = t375;
    *(uint8_t*)0x7fff001fecb9 = t376;
    *(uint64_t*)0x7fff001fecb8 = v3146;

    // 0x14060c794: cmp r11, r9
    *(bytes<0>*)<sym> = 0x10d26583b7f267e2;

    // 0x14060c7a5: cmp r11, r9
    *(bytes<0>*)<sym> = 0x10d26583b7f267e1;

    // 0x14060c7ae: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14060c7c7: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2921;

    // 0x14060c7f1: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3295;

    // 0x14060c805: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t377;
    *(uint8_t*)0x7fff001fee1e = t378;
    *(uint8_t*)0x7fff001fee1d = t379;
    *(uint8_t*)0x7fff001fee1c = t380;
    *(uint8_t*)0x7fff001fee1b = t381;
    *(uint8_t*)0x7fff001fee1a = t382;
    *(uint8_t*)0x7fff001fee19 = t383;
    *(uint64_t*)0x7fff001fee18 = v3027;

    // 0x14060c826: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t384;
    *(uint8_t*)0x7fff001fecfe = t385;
    *(uint8_t*)0x7fff001fecfd = t386;
    *(uint8_t*)0x7fff001fecfc = t387;
    *(uint8_t*)0x7fff001fecfb = t388;
    *(uint8_t*)0x7fff001fecfa = t389;
    *(uint8_t*)0x7fff001fecf9 = t390;
    *(uint64_t*)0x7fff001fecf8 = v3366;

    // 0x14060c8ad: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x30;
    *(uint8_t*)0x7fff001fecee = 0x2f;
    *(uint8_t*)0x7fff001feced = 0x86;
    *(uint8_t*)0x7fff001fecec = 0xbc;
    *(uint8_t*)0x7fff001feceb = 0xfa;
    *(uint8_t*)0x7fff001fecea = 0x48;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3519;

    // 0x14060c91f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0xb5;
    *(uint64_t*)0x7fff001fecf0 = v3648;

    // 0x14060c9fd: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x3;
    *(uint8_t*)0x7fff001fecce = 0x34;
    *(uint8_t*)0x7fff001feccd = 0x96;
    *(uint8_t*)0x7fff001feccc = 0x12;
    *(uint8_t*)0x7fff001feccb = 0x63;
    *(uint8_t*)0x7fff001fecca = 0xbc;
    *(uint8_t*)0x7fff001fecc9 = 0x5d;
    *(uint64_t*)0x7fff001fecc8 = v3905;

    // 0x14060ca52: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4916884a6aa2b5e4;

    // 0x14060ca5f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4021;

    // 0x14060cb17: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t391;
    *(uint8_t*)0x7fff001fed06 = t392;
    *(uint8_t*)0x7fff001fed05 = t393;
    *(uint8_t*)0x7fff001fed04 = t394;
    *(uint8_t*)0x7fff001fed03 = t395;
    *(uint8_t*)0x7fff001fed02 = t396;
    *(uint8_t*)0x7fff001fed01 = t397;
    *(uint64_t*)0x7fff001fed00 = v3167;

    // 0x14060cb69: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4332;

    // 0x14060cb9e: and eax, esi
    *(bytes<0>*)<sym> = t398;

    // 0x14060cba0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t399;
    *(uint8_t*)0x7fff001fee0e = t400;
    *(uint8_t*)0x7fff001fee0d = t401;
    *(uint8_t*)0x7fff001fee0c = t402;
    *(uint8_t*)0x7fff001fee0b = t403;
    *(uint8_t*)0x7fff001fee0a = t404;
    *(uint8_t*)0x7fff001fee09 = t405;
    *(uint64_t*)0x7fff001fee08 = v4404;

    // 0x14060cc90: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4690;

    // 0x14060ccda: cmp r11, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x14060ccea: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4797;

    // 0x14060cdfd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5119;

    // 0x14060ce4d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xab096716a338245b;

    // 0x14060ce60: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5228;

    // 0x14060ceca: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t407;
    *(uint8_t*)0x7fff001fedb6 = t408;
    *(uint8_t*)0x7fff001fedb5 = t409;
    *(uint8_t*)0x7fff001fedb4 = t410;
    *(uint8_t*)0x7fff001fedb3 = t411;
    *(uint8_t*)0x7fff001fedb2 = t412;
    *(uint8_t*)0x7fff001fedb1 = t413;
    *(uint64_t*)0x7fff001fedb0 = v5378;

    // 0x14060cf10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v5441;

    // 0x14060cf1f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x72;
    *(uint8_t*)0x7fff001fee06 = 0x70;
    *(uint8_t*)0x7fff001fee05 = 0xc5;
    *(uint8_t*)0x7fff001fee04 = 0x9;
    *(uint8_t*)0x7fff001fee03 = 0x8b;
    *(uint8_t*)0x7fff001fee02 = 0xf7;
    *(uint8_t*)0x7fff001fee01 = 0xe7;
    *(uint64_t*)0x7fff001fee00 = v4678;

    // 0x14060cf3a: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x14060cf53: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0x8c;
    *(uint8_t*)0x7fff001fedd1 = 0x87;
    *(uint8_t*)0x7fff001fedd0 = 0xa2;
    *(uint32_t*)0x7fff001fedd0 = 0xff8c87a2;

    // 0x14060cf74: cmp r8d, 0x8c87a2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060cf86: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5619;

    // 0x14060cf90: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060cf9d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5657;

    // 0x14060cfad: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xbc;
    *(uint8_t*)0x7fff001fed39 = 0x83;
    *(uint64_t*)0x7fff001fed38 = v5678;

    // 0x14060cfc9: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5576;

    // 0x14060cfec: cmp r10d, 0xbc8397
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060cff9: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d00a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5801;

    // 0x14060d011: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14060d01c: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d02b: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d033: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14060d039: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5898;

    // 0x14060d04c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x7e;
    *(uint64_t*)0x7fff001fed40 = v5927;

    // 0x14060d070: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1f;
    *(uint8_t*)0x7fff001fed0b = 0x80;
    *(uint8_t*)0x7fff001fed0a = 0x6f;
    *(uint8_t*)0x7fff001fed09 = 0x20;
    *(uint64_t*)0x7fff001fed08 = v5973;

    // 0x14060d07e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t421;
    *(uint8_t*)0x7fff001fed5e = t422;
    *(uint8_t*)0x7fff001fed5d = t423;
    *(uint8_t*)0x7fff001fed5c = t424;
    *(uint8_t*)0x7fff001fed5b = t425;
    *(uint8_t*)0x7fff001fed5a = t426;
    *(uint8_t*)0x7fff001fed59 = t427;
    *(uint64_t*)0x7fff001fed58 = v5991;

    // 0x14060d093: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t428;
    *(uint8_t*)0x7fff001fed6e = t429;
    *(uint8_t*)0x7fff001fed6d = t430;
    *(uint8_t*)0x7fff001fed6c = t431;
    *(uint8_t*)0x7fff001fed6b = t432;
    *(uint8_t*)0x7fff001fed6a = t433;
    *(uint8_t*)0x7fff001fed69 = t434;
    *(uint64_t*)0x7fff001fed68 = v6012;

    // 0x14060d0c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v6076;

    // 0x14060d0e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6119;

    // 0x14060d159: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6248;

    // 0x14060d16b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6306;

    // 0x14060d17a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6323;

    // 0x14060d1a7: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x3;
    *(uint8_t*)0x7fff001fed73 = 0x97;
    *(uint8_t*)0x7fff001fed72 = 0x8c;
    *(uint8_t*)0x7fff001fed71 = 0x87;
    *(uint64_t*)0x7fff001fed70 = v6378;

    // 0x14060d1b4: cmp r14, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d1bb: mov dword ptr [rbp - 0x54], r15d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x14060d1d7: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0xd7 = t442;
    *(uint8_t*)0xd6 = t443;
    *(uint8_t*)0xd5 = t444;
    *(uint8_t*)0xd4 = t445;
    *(uint8_t*)0xd3 = t446;
    *(uint8_t*)0xd2 = t447;
    *(uint8_t*)0xd1 = t448;
    *(uint64_t*)0xd0 = v6429;

    // 0x14060d20c: cmp r11, r8
    *(bytes<0>*)<sym> = v6206;

    // 0x14060d21d: cmp rsi, r8
    *(bytes<0>*)<sym> = v6369;

    // 0x14060d247: cmp qword ptr [rbp - 0xc0], rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d2b1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t449;
    *(uint8_t*)0x7fff001fee1e = t450;
    *(uint8_t*)0x7fff001fee1d = t451;
    *(uint8_t*)0x7fff001fee1c = t452;
    *(uint8_t*)0x7fff001fee1b = t453;
    *(uint8_t*)0x7fff001fee1a = t454;
    *(uint8_t*)0x7fff001fee19 = t455;
    *(uint64_t*)0x7fff001fee18 = v6752;

    // 0x14060d2ca: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
    *(uint64_t*)0x7fff001fee20 = v6793;

    // 0x14060d31b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t460;
    *(uint8_t*)0x7fff001fedf6 = t461;
    *(uint8_t*)0x7fff001fedf5 = t462;
    *(uint8_t*)0x7fff001fedf4 = t463;
    *(uint8_t*)0x7fff001fedf3 = t464;
    *(uint8_t*)0x7fff001fedf2 = t465;
    *(uint8_t*)0x7fff001fedf1 = t466;
    *(uint64_t*)0x7fff001fedf0 = v6866;

    // 0x14060d362: add r13d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x14060d36b: or edx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x14060d370: sub r13d, edx
    *(bytes<0>*)<sym> = t469;

    // 0x14060d373: mov edx, eax
    *(bytes<0>*)<sym> = t470;

    // 0x14060d37a: and edx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x14060d37c: and edi, esi
    *(bytes<0>*)<sym> = t472;

    // 0x14060d37e: and r13d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x14060d388: mov ebx, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x14060d38b: and ebx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x14060d395: cmp edx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x14060d3b3: mov qword ptr [rdx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v7097;

    // 0x14060d3be: add r11d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x14060d3c1: add r11d, esi
    *(bytes<0>*)<sym> = t477;

    // 0x14060d3ca: cmp r13d, edi
    *(bytes<0>*)<sym> = t478;

    // 0x14060d3d7: or r12d, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x14060d3df: add r11d, edi
    *(bytes<0>*)<sym> = t480;

    // 0x14060d3e5: sub r11d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14060d3e8: sub r11d, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x14060d3f5: and edi, r15d
    *(bytes<0>*)<sym> = t483;

    // 0x14060d3f8: and r10d, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x14060d402: cmp ebx, edi
    *(bytes<0>*)<sym> = t485;

    // 0x14060d40f: add ebx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x14060d411: and ebx, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x14060d419: cmp r15d, 0x437c69
    *(bytes<0>*)<sym> = t488;

    // 0x14060d423: and ebx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x14060d425: or ebx, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x14060d428: mov esi, eax
    *(bytes<0>*)<sym> = t491;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t492;

    // 0x14060d433: add r11d, edx
    *(bytes<0>*)<sym> = t493;

    // 0x14060d436: neg r11d
    *(bytes<0>*)<sym> = t494;

    // 0x14060d43f: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t495;

    // 0x14060d44a: and r11d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x14060d44f: cmp r10d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x14060d467: add edi, eax
    *(bytes<0>*)<sym> = t491;

    // 0x14060d469: add edi, 0x7e01
    *(bytes<0>*)<sym> = t498;

    // 0x14060d46f: or edx, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x14060d472: add edx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x14060d474: add edi, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x14060d479: sub edi, edx
    *(bytes<0>*)<sym> = t502;

    // 0x14060d52b: cmp r10, r12
    *(bytes<0>*)<sym> = 0x978c87a2;

    // 0x14060d539: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v7645;

    // 0x14060d541: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v7660;

    // 0x14060d546: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v6965;

    // 0x14060d552: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x14060d574: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t524;
    *(uint8_t*)0x7fff001fef2e = t525;
    *(uint8_t*)0x7fff001fef2d = t526;
    *(uint8_t*)0x7fff001fef2c = t527;
    *(uint8_t*)0x7fff001fef2b = t528;
    *(uint8_t*)0x7fff001fef2a = t529;
    *(uint8_t*)0x7fff001fef29 = t530;
    *(uint64_t*)0x7fff001fef28 = v7754;

    // 0x14060d5b2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v7839;

    // 0x14060d5da: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t538;
    *(uint8_t*)0x7fff001fef46 = t539;
    *(uint8_t*)0x7fff001fef45 = t540;
    *(uint8_t*)0x7fff001fef44 = t541;
    *(uint8_t*)0x7fff001fef43 = t542;
    *(uint8_t*)0x7fff001fef42 = t543;
    *(uint8_t*)0x7fff001fef41 = t544;
    *(uint64_t*)0x7fff001fef40 = v7882;

    // 0x14060d5f0: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t545;
    *(uint8_t*)0x7fff001fef9e = t546;
    *(uint8_t*)0x7fff001fef9d = t547;
    *(uint8_t*)0x7fff001fef9c = t548;
    *(uint8_t*)0x7fff001fef9b = t549;
    *(uint8_t*)0x7fff001fef9a = t550;
    *(uint8_t*)0x7fff001fef99 = t551;
    *(uint64_t*)0x7fff001fef98 = v7915;

    // 0x14060d65f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t552;
    *(uint8_t*)0x7fff001fefb6 = t553;
    *(uint8_t*)0x7fff001fefb5 = t554;
    *(uint8_t*)0x7fff001fefb4 = t555;
    *(uint8_t*)0x7fff001fefb3 = t556;
    *(uint8_t*)0x7fff001fefb2 = t557;
    *(uint8_t*)0x7fff001fefb1 = t558;
    *(uint64_t*)0x7fff001fefb0 = v8059;

    // 0x14060d671: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8078;

    // 0x14060d691: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8101;

    // 0x140444840: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x140444845;

    // 0x14044484d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x140444851;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t559;
    *(uint8_t*)0x7fff001feff6 = t560;
    *(uint8_t*)0x7fff001feff5 = t561;
    *(uint8_t*)0x7fff001feff4 = t562;
    *(uint8_t*)0x7fff001feff3 = t563;
    *(uint8_t*)0x7fff001feff2 = t564;
    *(uint8_t*)0x7fff001feff1 = t565;
    *(uint64_t*)0x7fff001feff0 = v8370;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t566;
    *(uint8_t*)0x7fff001fefee = t567;
    *(uint8_t*)0x7fff001fefed = t568;
    *(uint8_t*)0x7fff001fefec = t569;
    *(uint8_t*)0x7fff001fefeb = t570;
    *(uint8_t*)0x7fff001fefea = t571;
    *(uint8_t*)0x7fff001fefe9 = t572;
    *(uint64_t*)0x7fff001fefe8 = v8378;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t573;
    *(uint8_t*)0x7fff001fefe6 = t574;
    *(uint8_t*)0x7fff001fefe5 = t575;
    *(uint8_t*)0x7fff001fefe4 = t576;
    *(uint8_t*)0x7fff001fefe3 = t577;
    *(uint8_t*)0x7fff001fefe2 = t578;
    *(uint8_t*)0x7fff001fefe1 = t579;
    *(uint64_t*)0x7fff001fefe0 = v8410;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v8408;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0xffffffffffffffe7 = t587;
    *(uint8_t*)0xffffffffffffffe6 = t588;
    *(uint8_t*)0xffffffffffffffe5 = t589;
    *(uint8_t*)0xffffffffffffffe4 = t590;
    *(uint8_t*)0xffffffffffffffe3 = t591;
    *(uint8_t*)0xffffffffffffffe2 = t592;
    *(uint8_t*)0xffffffffffffffe1 = t593;
    *(uint64_t*)0xffffffffffffffe0 = v8556;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x540a93c084094a9a: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t594;
    *(uint8_t*)0x540a93c084094a9a = t594;

    // 0x540a93c084094a9c: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t595;
    *(uint8_t*)0x540a93c084094a9a = t595;

    // 0x540a93c084094a9e: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t596;
    *(uint8_t*)0x540a93c084094a9a = t596;

    // 0x540a93c084094aa0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t597;
    *(uint8_t*)0x540a93c084094a9a = t597;

    // 0x540a93c084094aa2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t598;
    *(uint8_t*)0x540a93c084094a9a = t598;

    // 0x540a93c084094aa4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t599;
    *(uint8_t*)0x540a93c084094a9a = t599;

    // 0x540a93c084094aa6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t600;
    *(uint8_t*)0x540a93c084094a9a = t600;

    // 0x540a93c084094aa8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t601;
    *(uint8_t*)0x540a93c084094a9a = t601;

    // 0x540a93c084094aaa: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t602;
    *(uint8_t*)0x540a93c084094a9a = t602;

    // 0x540a93c084094aac: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t603;
    *(uint8_t*)0x540a93c084094a9a = t603;

    // 0x540a93c084094aae: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t604;
    *(uint8_t*)0x540a93c084094a9a = t604;

    // 0x540a93c084094ab0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t605;
    *(uint8_t*)0x540a93c084094a9a = t605;

    // 0x540a93c084094ab2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t606;
    *(uint8_t*)0x540a93c084094a9a = t606;

    // 0x540a93c084094ab4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t607;
    *(uint8_t*)0x540a93c084094a9a = t607;

    // 0x540a93c084094ab6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t608;
    *(uint8_t*)0x540a93c084094a9a = t608;

    // 0x540a93c084094ab8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t609;
    *(uint8_t*)0x540a93c084094a9a = t609;

    // 0x540a93c084094aba: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t610;
    *(uint8_t*)0x540a93c084094a9a = t610;

    // 0x540a93c084094abc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t611;
    *(uint8_t*)0x540a93c084094a9a = t611;

    // 0x540a93c084094abe: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t612;
    *(uint8_t*)0x540a93c084094a9a = t612;

    // 0x540a93c084094ac0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t613;
    *(uint8_t*)0x540a93c084094a9a = t613;

    // 0x540a93c084094ac2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t614;
    *(uint8_t*)0x540a93c084094a9a = t614;

    // 0x540a93c084094ac4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t615;
    *(uint8_t*)0x540a93c084094a9a = t615;

    // 0x540a93c084094ac6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t616;
    *(uint8_t*)0x540a93c084094a9a = t616;

    // 0x540a93c084094ac8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t617;
    *(uint8_t*)0x540a93c084094a9a = t617;

    // 0x540a93c084094aca: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t618;
    *(uint8_t*)0x540a93c084094a9a = t618;

    // 0x540a93c084094acc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t619;
    *(uint8_t*)0x540a93c084094a9a = t619;

    // 0x540a93c084094ace: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t620;
    *(uint8_t*)0x540a93c084094a9a = t620;

    // 0x540a93c084094ad0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t621;
    *(uint8_t*)0x540a93c084094a9a = t621;

    // 0x540a93c084094ad2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t622;
    *(uint8_t*)0x540a93c084094a9a = t622;

    // 0x540a93c084094ad4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t623;
    *(uint8_t*)0x540a93c084094a9a = t623;

    // 0x540a93c084094ad6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t624;
    *(uint8_t*)0x540a93c084094a9a = t624;

    // 0x540a93c084094ad8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t625;
    *(uint8_t*)0x540a93c084094a9a = t625;

    // 0x540a93c084094ada: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t626;
    *(uint8_t*)0x540a93c084094a9a = t626;

    // 0x540a93c084094adc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t627;
    *(uint8_t*)0x540a93c084094a9a = t627;

    // 0x540a93c084094ade: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t628;
    *(uint8_t*)0x540a93c084094a9a = t628;

    // 0x540a93c084094ae0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t629;
    *(uint8_t*)0x540a93c084094a9a = t629;

    // 0x540a93c084094ae2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t630;
    *(uint8_t*)0x540a93c084094a9a = t630;

    // 0x540a93c084094ae4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t631;
    *(uint8_t*)0x540a93c084094a9a = t631;

    // 0x540a93c084094ae6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t632;
    *(uint8_t*)0x540a93c084094a9a = t632;

    // 0x540a93c084094ae8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t633;
    *(uint8_t*)0x540a93c084094a9a = t633;

    // 0x540a93c084094aea: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t634;
    *(uint8_t*)0x540a93c084094a9a = t634;

    // 0x540a93c084094aec: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t635;
    *(uint8_t*)0x540a93c084094a9a = t635;

    // 0x540a93c084094aee: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t636;
    *(uint8_t*)0x540a93c084094a9a = t636;
```
