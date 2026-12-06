# Devirtualized pseudocode — chain driver_1403a9187

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a9187` |
| seed | `0xa20452890758e077` |
| insns_emulated | `3742` |
| expected_insns | `1220` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x82d64af29ae08394` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1174 |
| raw mem_writes | 6223 |
| stmts after lifting | 2621 |
| constant-only writes before fold | 1391 |
| constant-only writes after fold  | 1391 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 754 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.84 |

## Final register state (meta.final_regs)

```
   rax = 0x82d64af29ae07098
   rcx = 0xf41b50660d318485
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x82d64af29ae08396
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2818)
    t2 = zext<?>(v2821)
    t3 = (v2849 * v2822)
    t4 = (v2947 - v2862)
    t5 = (v2963 + v2862)
    t6 = (v2971 + v3034)
    t7 = (v3309 * v2822)
    t8 = (v3311 - v3319)
    t9 = (v3331 + v3319)
   t10 = (v3341 + v3349)
   t11 = (v3740 * v3271)
   t12 = (v3808 + v3742)
   t13 = (v4008 ^ v4006)
   t14 = (v4010 * v4006)
   t15 = (v4021 >> 0x3c)
   t16 = (v4030 >> 0x20)
   t17 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t18 = (v4048 ^ v4046)
   t19 = (v4050 * v4046)
   t20 = (v4061 >> 0x3c)
   t21 = (v4070 >> 0x20)
   t22 = (v4072 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
   t23 = (v4039 ^ v4017)
   t24 = (v4086 * v4006)
   t25 = (v4079 ^ v4057)
   t26 = (v4097 * v4046)
   t27 = (v4104 ^ v4093)
   t28 = (v4117 ^ v4108)
   t29 = (v4128 ^ v4126)
   t30 = (v4130 * v4126)
   t31 = (v4141 >> 0x3c)
   t32 = (v4150 >> 0x20)
   t33 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t34 = (v4159 ^ v4137)
   t35 = (v4166 * v4126)
   t36 = (v4173 ^ v4115)
   t37 = (v4195 ^ v4177)
   t38 = (v4197 | v4119)
   t39 = concat(0x0, ((v4237 == 1) ? 0x1 : 0x0))
   t40 = (v4243 ^ v4241)
   t41 = (v4245 * v4241)
   t42 = (v4256 >> 0x3c)
   t43 = (v4265 >> 0x20)
   t44 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t45 = (v4274 ^ v4252)
   t46 = (v4285 * v4241)
   t47 = (v4292 ^ v4115)
   t48 = concat(0x0, ((v4318 == 1) ? 0x1 : 0x0))
   t49 = (v4337 ^ v4324)
   t50 = (v4339 * v4324)
   t51 = (v4350 >> 0x3c)
   t52 = (v4359 >> 0x20)
   t53 = (v4361 >> (zext<64>(extract<7:0>(v4352)) & 0x3f))
   t54 = zext<?>(v4375)
   t55 = (v4368 ^ v4346)
   t56 = (v4385 * v4324)
   t57 = (v3824 ^ v4396)
   t58 = (v4398 * v4396)
   t59 = (v4409 >> 0x3c)
   t60 = (v4418 >> 0x20)
   t61 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
   t62 = (v4427 ^ v4405)
   t63 = (v4434 * v4396)
   t64 = zext<?>(v4445)
   t65 = zext<?>(v4448)
   t66 = (v4441 ^ v4392)
   t67 = (v4463 ^ v4456)
   t68 = (v4472 + v4465)
   t69 = (v4482 & v4484)
   t70 = (v4497 >> 0x14)
   t71 = (v4499 & v4484)
   t72 = (v3967 * v4383)
   t73 = (v4544 + v4548)
   t74 = zext<?>(v4562)
   t75 = zext<?>(v4576)
   t76 = zext<?>(v4587)
   t77 = zext<?>(v4590)
   t78 = zext<?>(v4598)
   t79 = zext<?>(v4609)
   t80 = zext<?>(v4629)
   t81 = zext<?>(v4641)
   t82 = zext<?>(v4649)
   t83 = zext<?>(v4666)
   t84 = concat(0x0, (((~(v4690) & ~(v4694)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4706)
   t86 = zext<?>(v4714)
   t87 = zext<?>(v4717)
   t88 = zext<?>(v4734)
   t89 = concat(0x0, zext<?>(v4744))
   t90 = concat(extract<63:16>(v4698), (extract<15:0>(v4666) + zext<?>(v4760)))
   t91 = zext<?>(v4774)
   t92 = zext<?>(v4783)
   t93 = zext<?>(v4792)
   t94 = zext<?>(v4800)
   t95 = (v4840 * v4383)
   t96 = (v4859 + v4548)
   t97 = concat(0xb29dfde8c8c222, v4814)
   t98 = zext<?>(v4890)
   t99 = concat(extract<63:8>(v4891), (v4814 & 0x1))
  t100 = concat(extract<63:8>(v4891), ((v4814 & 0x1) + (v4814 & 0x1)))
  t101 = zext<?>(v4908)
  t102 = concat(extract<63:8>(v4909), (extract<7:0>((0x11 + v4888)) - ((v4814 & 0x1) + (v4814 & 0x1))))
  t103 = concat(extract<63:8>(v4911), (extract<7:0>((0x11 + v4888)) & 0x1f))
  t104 = zext<?>(v4928)
  t105 = concat(extract<63:8>(v4929), (v4814 >> 0x5))
  t106 = concat(0xb29dfde8c8c222, (v4814 >> 0x4))
  t107 = concat(0xb29dfde8c8c222, ((v4814 >> 0x4) & 0x3))
  t108 = concat(extract<63:8>(v4929), ((v4814 >> 0x5) + zext<?>(v4954)))
  t109 = concat(extract<63:8>(v4909), ((extract<7:0>((0x11 + v4888)) - ((v4814 & 0x1) + (v4814 & 0x1))) & 0x1f))
  t110 = concat(extract<63:8>(v4929), (((v4814 >> 0x5) + zext<?>(v4954)) - (((v4814 >> 0x4) & 0x3) + zext<?>(v4977))))
  t111 = concat(extract<63:8>(v4929), ((((v4814 >> 0x5) + zext<?>(v4954)) - (((v4814 >> 0x4) & 0x3) + zext<?>(v4977))) << 0x5))
  t112 = concat(extract<63:8>(v4929), (((((v4814 >> 0x5) + zext<?>(v4954)) - (((v4814 >> 0x4) & 0x3) + zext<?>(v4977))) << 0x5) | ((extract<7:0>((0x11 + v4888)) - ((v4814 & 0x1) + (v4814 & 0x1))) & 0x1f)))
  t113 = zext<?>(v5005)
  t114 = (v5063 * v4383)
  t115 = (v5099 + v5107)
  t116 = concat(extract<63:8>(v5006), ((((((v4814 >> 0x5) + zext<?>(v4954)) - (((v4814 >> 0x4) & 0x3) + zext<?>(v4977))) << 0x5) | ((extract<7:0>((0x11 + v4888)) - ((v4814 & 0x1) + (v4814 & 0x1))) & 0x1f)) + 0x20))
  t117 = (v5486 | v2822)
  t118 = (v5698 | v5488)
  t119 = (v5376 * v5712)
  t120 = (v5957 - v5944)
  t121 = (v5967 + v5959)
  t122 = (v5944 + v5990)
  t123 = (v6122 - v6109)
  t124 = (v6132 + v6124)
  t125 = (v5959 - v6146)
  t126 = (v6162 + v6154)
  t127 = (v6554 - v6556)
  t128 = (v6582 + v6574)
  t129 = (v6603 ^ v6601)
  t130 = (v6605 * v6601)
  t131 = (v6616 >> 0x3c)
  t132 = (v6625 >> 0x20)
  t133 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t134 = (v6634 ^ v6612)
  t135 = (v6650 * v6601)
  t136 = (v6657 ^ v4115)
  t137 = (v6088 + v6556)
  t138 = (v6661 - v6668)
  t139 = (v6725 + v6717)
  t140 = (v5944 + v3456)
  t141 = (v6735 + v6146)
  t142 = (v6767 + v6759)
  t143 = (v6806 & v6802)
  t144 = (v6808 + v6808)
  t145 = (v6804 + v6802)
  t146 = (v6825 - v6815)
  t147 = (v6835 >> 0x25)
  t148 = (v6844 >> 0x24)
  t149 = zext<?>(v6853)
  t150 = zext<?>(v6861)
  t151 = (v6872 & v6870)
  t152 = (v6823 & v6870)
  t153 = zext<?>(v6896)
  t154 = (v6827 - 0x1)
  t155 = (v6905 & v6870)
  t156 = concat(0x0, ((v6932 == 0) ? 0x1 : 0x0))
  t157 = zext<?>(v6944)
  t158 = zext<?>(v6953)
  t159 = zext<?>(v6967)
  t160 = zext<?>(v6976)
  t161 = zext<?>(v7003)
  t162 = concat(0x0, ((((((v4814 >> 0x5) + zext<?>(v4954)) - (((v4814 >> 0x4) & 0x3) + zext<?>(v4977))) << 0x5) | ((extract<7:0>((0x11 + v4888)) - ((v4814 & 0x1) + (v4814 & 0x1))) & 0x1f)) + 0x20))
  t163 = zext<?>(v7022)
  t164 = (v7023 << 0x25)
  t165 = (v7038 - v7040)
  t166 = (v7042 + v7031)
  t167 = (v7050 * v5705)
  t168 = (v7102 - v7040)
  t169 = (v7040 + v7098)
  t170 = (v7104 - v7098)
  t171 = (v7136 - v7112)
  t172 = (v7112 + v7130)
  t173 = (v7098 + v7130)
  t174 = (v7143 - v7130)
  t175 = -(v7159)
  t176 = (v7234 + v7226)
  t177 = (v7291 & v7289)
  t178 = (v7293 + v7293)
  t179 = (v6804 + v7289)
  t180 = (v7308 - v7300)
  t181 = (v7310 & v7320)
  t182 = (v7312 & v7320)
  t183 = (v7336 - v7338)
  t184 = (v7390 >> 0x28)
  t185 = (v7399 >> 0x27)
  t186 = zext<?>(v7408)
  t187 = concat(0x0, (((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7433)
  t189 = zext<?>(v7449)
  t190 = zext<?>(v7475)
  t191 = zext<?>(v7484)
  t192 = (v7485 << 0x28)
  t193 = (v7493 | v7329)
  t194 = (v7507 - v7338)
  t195 = (v7543 | v7128)
  t196 = (v7545 | v5420)
  t197 = (v7552 | v5539)
  t198 = (v7559 | v5639)
  t199 = (v7575 * v7577)
  t200 = (v7590 * v7577)
  t201 = (v7601 * v7597)
  t202 = (v7603 + v7579)
  t203 = (v7615 * v7577)
  t204 = (v7597 * v7573)
  t205 = (v7621 + v7617)
  t206 = (v7500 - v6804)
  t207 = (v7680 - v7687)
  t208 = (v7697 + v7689)
  t209 = (v7541 * v7809)
  t210 = (v7830 - v7817)
  t211 = (v7846 + v7838)
  t212 = (v7817 + v7864)
  t213 = (v7809 - v7868)
  t214 = (v7868 + v7801)
  t215 = (v7892 - v7817)
  t216 = (v7900 - v7864)
  t217 = (v7955 - v7817)
  t218 = (v7963 - v7864)
  t219 = (v8015 + v8007)
  t220 = (v8039 * v8041)
  t221 = (v8061 * v8063)
  t222 = (v8069 * v8063)
  t223 = (v8077 * v8075)
  t224 = (v8079 + v8065)
  t225 = (v8071 * v8059)
  t226 = (v8095 * v8063)
  t227 = (v8097 + v7079)
  t228 = (v8063 * v8075)
  t229 = (v8101 + v8091)
  t230 = (v8109 + v8091)
  t231 = (v8083 + v8129)
  t232 = (v8121 - v8129)
  t233 = (v8185 & v8187)
  t234 = (v8207 >> 0x25)
  t235 = (v8552 - v8534)
  t236 = (v8585 << 0x25)
  t237 = (v8587 + v6874)
  t238 = (v8616 * v8612)
  t239 = (v8594 >> 0x36)
  t240 = (v8646 + v8618)
  t241 = (v8648 * v8656)
  t242 = (v8604 + v8618)
  t243 = (v8672 - v8662)
  t244 = (v8674 + v8534)
  t245 = (v8690 * v8614)
  t246 = (v8696 * v8614)
  t247 = (v8703 - v8662)
  t248 = (v8713 - v8709)
  t249 = (v8692 + v8662)
  t250 = (v8664 - v8662)
  t251 = (v8779 + v8753)
  t252 = (v8827 - v8709)
  t253 = (v8811 + v8709)
  t254 = (v8999 * v8656)
  t255 = (v9005 * v8656)
  t256 = (v9011 + v9007)
  t257 = (v9007 - v9021)
  t258 = (v9033 + v9025)
  t259 = (v9055 + v9047)
  t260 = (v9077 + v9069)
  t261 = (v9001 + v3206)
  t262 = (v9091 + v9021)
  t263 = (v9131 + v9123)
  t264 = (v9133 + v6783)
  t265 = (v9315 * v9313)
  t266 = (v9321 >> 0x20)
  t267 = (v9330 >> 0x3c)
  t268 = (v9323 >> (zext<64>(extract<7:0>(v9332)) & 0x3f))
  t269 = (v9339 ^ v9317)
  t270 = (v9346 * v9313)
  t271 = (v9353 ^ v9181)
  t272 = (v9377 * v9357)
  t273 = (v9383 ^ v9181)
  t274 = (v9385 ^ v9379)
  t275 = (v9357 * v9311)
  t276 = (v9403 - v9399)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2794)
  t362 = extract<55:48>(v2794)
  t363 = extract<47:40>(v2794)
  t364 = extract<39:32>(v2794)
  t365 = extract<31:24>(v2794)
  t366 = extract<23:16>(v2794)
  t367 = extract<15:8>(v2794)
  t368 = extract<31:0>(v2794)
  t369 = (v2818 >> 0x1f)
  t370 = extract<63:56>(v2822)
  t371 = extract<55:48>(v2822)
  t372 = extract<47:40>(v2822)
  t373 = extract<39:32>(v2822)
  t374 = extract<31:24>(v2821)
  t375 = extract<23:16>(v2821)
  t376 = extract<15:8>(v2821)
  t377 = extract<63:56>(v3141)
  t378 = extract<55:48>(v3141)
  t379 = extract<47:40>(v3141)
  t380 = extract<39:32>(v3141)
  t381 = extract<31:24>(v3141)
  t382 = extract<23:16>(v3141)
  t383 = extract<15:8>(v3141)
  t384 = extract<63:56>(v3154)
  t385 = extract<55:48>(v3154)
  t386 = extract<47:40>(v3154)
  t387 = extract<39:32>(v3154)
  t388 = extract<31:24>(v3154)
  t389 = extract<23:16>(v3154)
  t390 = extract<15:8>(v3154)
  t391 = extract<63:56>(v3180)
  t392 = extract<55:48>(v3180)
  t393 = extract<47:40>(v3180)
  t394 = extract<39:32>(v3180)
  t395 = extract<31:24>(v3180)
  t396 = extract<23:16>(v3180)
  t397 = extract<15:8>(v3180)
  t398 = extract<63:56>(v3193)
  t399 = extract<55:48>(v3193)
  t400 = extract<47:40>(v3193)
  t401 = extract<39:32>(v3193)
  t402 = extract<31:24>(v3193)
  t403 = extract<23:16>(v3193)
  t404 = extract<15:8>(v3193)
  t405 = extract<63:56>(v3219)
  t406 = extract<55:48>(v3219)
  t407 = extract<47:40>(v3219)
  t408 = extract<39:32>(v3219)
  t409 = extract<31:24>(v3219)
  t410 = extract<23:16>(v3219)
  t411 = extract<15:8>(v3219)
  t412 = extract<63:56>(v3232)
  t413 = extract<55:48>(v3232)
  t414 = extract<47:40>(v3232)
  t415 = extract<39:32>(v3232)
  t416 = extract<31:24>(v3232)
  t417 = extract<23:16>(v3232)
  t418 = extract<15:8>(v3232)
  t419 = extract<63:56>(v3245)
  t420 = extract<55:48>(v3245)
  t421 = extract<47:40>(v3245)
  t422 = extract<39:32>(v3245)
  t423 = extract<31:24>(v3245)
  t424 = extract<23:16>(v3245)
  t425 = extract<15:8>(v3245)
  t426 = extract<63:56>(v3258)
  t427 = extract<55:48>(v3258)
  t428 = extract<47:40>(v3258)
  t429 = extract<39:32>(v3258)
  t430 = extract<31:24>(v3258)
  t431 = extract<23:16>(v3258)
  t432 = extract<15:8>(v3258)
  t433 = extract<63:56>(v3271)
  t434 = extract<55:48>(v3271)
  t435 = extract<47:40>(v3271)
  t436 = extract<39:32>(v3271)
  t437 = extract<31:24>(v3271)
  t438 = extract<23:16>(v3271)
  t439 = extract<15:8>(v3271)
  t440 = extract<63:56>(v4115)
  t441 = extract<55:48>(v4115)
  t442 = extract<47:40>(v4115)
  t443 = extract<39:32>(v4115)
  t444 = extract<31:24>(v4115)
  t445 = extract<23:16>(v4115)
  t446 = extract<15:8>(v4115)
  t447 = (v4296 - v4303)
  t448 = extract<63:56>(v3824)
  t449 = extract<55:48>(v3824)
  t450 = extract<47:40>(v3824)
  t451 = extract<39:32>(v3824)
  t452 = extract<31:24>(v3824)
  t453 = extract<23:16>(v3824)
  t454 = extract<15:8>(v3824)
  t455 = (extract<31:0>(v4322) & extract<31:0>(v4239))
  t456 = extract<31:0>(v4441)
  t457 = (v4445 ^ extract<31:0>(v4392))
  t458 = (v4448 ^ 0xadff674)
  t459 = (v4562 + 0x7d71bb05)
  t460 = extract<31:0>((v4577 + v4572))
  t461 = (v4576 & 0x45)
  t462 = (v4590 + v4590)
  t463 = (v4587 - v4598)
  t464 = extract<31:0>((0x7d71bb05 + v4563))
  t465 = (v4576 & 0x1fffff)
  t466 = (v4587 & 0x1fffff)
  t467 = (v4629 >> 0x15)
  t468 = -(v4641)
  t469 = (v4641 >> 0x14)
  t470 = extract<31:0>((v4698 + v4696))
  t471 = extract<31:0>((v4707 + (v4715 * 0x2)))
  t472 = (v4609 & 0x1fffff)
  t473 = (v4649 - v4734)
  t474 = (v4649 - 0x45)
  t475 = (extract<31:0>(v4766) + extract<31:0>(v4696))
  t476 = (v4774 - extract<31:0>(v4750))
  t477 = (v4783 << 0x15)
  t478 = (v4792 | v4734)
  t479 = extract<31:24>(v4800)
  t480 = extract<23:16>(v4800)
  t481 = extract<15:8>(v4800)
  t482 = extract<63:56>(v4383)
  t483 = extract<55:48>(v4383)
  t484 = extract<47:40>(v4383)
  t485 = extract<39:32>(v4383)
  t486 = extract<31:24>(v4375)
  t487 = extract<23:16>(v4375)
  t488 = extract<15:8>(v4375)
  t489 = extract<31:0>(v4888)
  t490 = extract<31:0>((0x11 + v4888))
  t491 = ((extract<7:0>((0x11 + v4888)) & 0x1f) - 0x11)
  t492 = ((extract<7:0>((0x11 + v4888)) & 0x1f) - ((extract<7:0>((0x11 + v4888)) - ((v4814 & 0x1) + (v4814 & 0x1))) & 0x1f))
  t493 = extract<31:0>(v4998)
  t494 = ((((((v4814 >> 0x5) + zext<?>(v4954)) - (((v4814 >> 0x4) & 0x3) + zext<?>(v4977))) << 0x5) | ((extract<7:0>((0x11 + v4888)) - ((v4814 & 0x1) + (v4814 & 0x1))) & 0x1f)) + 0x20)
  t495 = extract<63:56>(v5705)
  t496 = extract<55:48>(v5705)
  t497 = extract<47:40>(v5705)
  t498 = extract<39:32>(v5705)
  t499 = extract<31:24>(v5705)
  t500 = extract<23:16>(v5705)
  t501 = extract<15:8>(v5705)
  t502 = extract<63:56>(v6109)
  t503 = extract<55:48>(v6109)
  t504 = extract<47:40>(v6109)
  t505 = extract<39:32>(v6109)
  t506 = extract<31:24>(v6109)
  t507 = extract<23:16>(v6109)
  t508 = extract<15:8>(v6109)
  t509 = extract<63:56>(v6783)
  t510 = extract<55:48>(v6783)
  t511 = extract<47:40>(v6783)
  t512 = extract<39:32>(v6783)
  t513 = extract<31:24>(v6783)
  t514 = extract<23:16>(v6783)
  t515 = extract<15:8>(v6783)
  t516 = (extract<31:0>(v6846) & 0x55730e2)
  t517 = (extract<31:0>(v6837) - v6853)
  t518 = (v6881 - v6802)
  t519 = (v6861 + zext<?>(v6890))
  t520 = (v6912 - v6870)
  t521 = (v6881 - v6874)
  t522 = (v6896 - zext<?>(v6938))
  t523 = extract<31:0>((0x2ab9871 + v6945))
  t524 = extract<63:56>(v6954)
  t525 = extract<55:48>(v6954)
  t526 = extract<47:40>(v6954)
  t527 = extract<39:32>(v6954)
  t528 = extract<31:24>((0x2ab9871 + v6945))
  t529 = extract<23:16>((0x2ab9871 + v6945))
  t530 = extract<15:8>((0x2ab9871 + v6945))
  t531 = (v6944 + extract<31:0>(v6934))
  t532 = (v6953 | 0x1ffffff)
  t533 = extract<63:56>(v6874)
  t534 = extract<55:48>(v6874)
  t535 = extract<47:40>(v6874)
  t536 = extract<39:32>(v6874)
  t537 = extract<31:24>(v6874)
  t538 = extract<23:16>(v6874)
  t539 = extract<15:8>(v6874)
  t540 = (v6912 - v6874)
  t541 = (v6967 - (v6976 + zext<?>(v6997)))
  t542 = (v7003 + 0x4ab9870)
  t543 = extract<63:56>(v7248)
  t544 = extract<55:48>(v7248)
  t545 = extract<47:40>(v7248)
  t546 = extract<39:32>(v7248)
  t547 = extract<31:24>(v7248)
  t548 = extract<23:16>(v7248)
  t549 = extract<15:8>(v7248)
  t550 = (extract<31:0>(v7401) & 0x46147e)
  t551 = (v7329 - v7322)
  t552 = (extract<31:0>(v7431) | v7408)
  t553 = (v7322 - v7289)
  t554 = (extract<31:0>(v7392) + zext<?>(v7443))
  t555 = (v7449 - v7433)
  t556 = (v7475 + 0x230a3f)
  t557 = extract<63:56>(v8164)
  t558 = extract<55:48>(v8164)
  t559 = extract<47:40>(v8164)
  t560 = extract<39:32>(v8164)
  t561 = extract<31:24>(v8164)
  t562 = extract<23:16>(v8164)
  t563 = extract<15:8>(v8164)
  t564 = extract<63:56>(v8396)
  t565 = extract<55:48>(v8396)
  t566 = extract<47:40>(v8396)
  t567 = extract<39:32>(v8396)
  t568 = extract<31:24>(v8396)
  t569 = extract<23:16>(v8396)
  t570 = extract<15:8>(v8396)
  t571 = extract<63:56>(v8409)
  t572 = extract<55:48>(v8409)
  t573 = extract<47:40>(v8409)
  t574 = extract<39:32>(v8409)
  t575 = extract<31:24>(v8409)
  t576 = extract<23:16>(v8409)
  t577 = extract<15:8>(v8409)
  t578 = extract<63:56>(v7533)
  t579 = extract<55:48>(v7533)
  t580 = extract<47:40>(v7533)
  t581 = extract<39:32>(v7533)
  t582 = extract<31:24>(v7533)
  t583 = extract<23:16>(v7533)
  t584 = extract<15:8>(v7533)
  t585 = extract<63:56>(v7637)
  t586 = extract<55:48>(v7637)
  t587 = extract<47:40>(v7637)
  t588 = extract<39:32>(v7637)
  t589 = extract<31:24>(v7637)
  t590 = extract<23:16>(v7637)
  t591 = extract<15:8>(v7637)
  t592 = extract<63:56>(v7668)
  t593 = extract<55:48>(v7668)
  t594 = extract<47:40>(v7668)
  t595 = extract<39:32>(v7668)
  t596 = extract<31:24>(v7668)
  t597 = extract<23:16>(v7668)
  t598 = extract<15:8>(v7668)
  t599 = extract<63:56>(v7711)
  t600 = extract<55:48>(v7711)
  t601 = extract<47:40>(v7711)
  t602 = extract<39:32>(v7711)
  t603 = extract<31:24>(v7711)
  t604 = extract<23:16>(v7711)
  t605 = extract<15:8>(v7711)
  t606 = extract<63:56>(v8031)
  t607 = extract<55:48>(v8031)
  t608 = extract<47:40>(v8031)
  t609 = extract<39:32>(v8031)
  t610 = extract<31:24>(v8031)
  t611 = extract<23:16>(v8031)
  t612 = extract<15:8>(v8031)
  t613 = extract<63:56>(v8051)
  t614 = extract<55:48>(v8051)
  t615 = extract<47:40>(v8051)
  t616 = extract<39:32>(v8051)
  t617 = extract<31:24>(v8051)
  t618 = extract<23:16>(v8051)
  t619 = extract<15:8>(v8051)
  t620 = extract<63:56>(v8488)
  t621 = extract<55:48>(v8488)
  t622 = extract<47:40>(v8488)
  t623 = extract<39:32>(v8488)
  t624 = extract<31:24>(v8488)
  t625 = extract<23:16>(v8488)
  t626 = extract<15:8>(v8488)
  t627 = extract<63:56>(v8863)
  t628 = extract<55:48>(v8863)
  t629 = extract<47:40>(v8863)
  t630 = extract<39:32>(v8863)
  t631 = extract<31:24>(v8863)
  t632 = extract<23:16>(v8863)
  t633 = extract<15:8>(v8863)
  t634 = extract<63:56>(v9187)
  t635 = extract<55:48>(v9187)
  t636 = extract<47:40>(v9187)
  t637 = extract<39:32>(v9187)
  t638 = extract<31:24>(v9187)
  t639 = extract<23:16>(v9187)
  t640 = extract<15:8>(v9187)
  t641 = extract<63:56>(v9195)
  t642 = extract<55:48>(v9195)
  t643 = extract<47:40>(v9195)
  t644 = extract<39:32>(v9195)
  t645 = extract<31:24>(v9195)
  t646 = extract<23:16>(v9195)
  t647 = extract<15:8>(v9195)
  t648 = extract<63:56>(v9225)
  t649 = extract<55:48>(v9225)
  t650 = extract<47:40>(v9225)
  t651 = extract<39:32>(v9225)
  t652 = extract<31:24>(v9225)
  t653 = extract<23:16>(v9225)
  t654 = extract<15:8>(v9225)
  t655 = extract<63:56>(v9231)
  t656 = extract<55:48>(v9231)
  t657 = extract<47:40>(v9231)
  t658 = extract<39:32>(v9231)
  t659 = extract<31:24>(v9231)
  t660 = extract<23:16>(v9231)
  t661 = extract<15:8>(v9231)
  t662 = extract<7:0>(v9405)
  t663 = (0x2 * extract<7:0>(v9405))
  t664 = (0x3 * extract<7:0>(v9405))
  t665 = (0x4 * extract<7:0>(v9405))
  t666 = (0x5 * extract<7:0>(v9405))
  t667 = (0x6 * extract<7:0>(v9405))
  t668 = (0x7 * extract<7:0>(v9405))
  t669 = (0x8 * extract<7:0>(v9405))
  t670 = (0x9 * extract<7:0>(v9405))
  t671 = (0xa * extract<7:0>(v9405))
  t672 = (0xb * extract<7:0>(v9405))
  t673 = (0xc * extract<7:0>(v9405))
  t674 = (0xd * extract<7:0>(v9405))
  t675 = (0xe * extract<7:0>(v9405))
  t676 = (0xf * extract<7:0>(v9405))
  t677 = (0x10 * extract<7:0>(v9405))
  t678 = (0x11 * extract<7:0>(v9405))
  t679 = (0x12 * extract<7:0>(v9405))
  t680 = (0x13 * extract<7:0>(v9405))
  t681 = (0x14 * extract<7:0>(v9405))
  t682 = (0x15 * extract<7:0>(v9405))
  t683 = (0x16 * extract<7:0>(v9405))
  t684 = (0x17 * extract<7:0>(v9405))
  t685 = (0x18 * extract<7:0>(v9405))
  t686 = (0x19 * extract<7:0>(v9405))
  t687 = (0x1a * extract<7:0>(v9405))
  t688 = (0x1b * extract<7:0>(v9405))
  t689 = (0x1c * extract<7:0>(v9405))
  t690 = (0x1d * extract<7:0>(v9405))
  t691 = (0x1e * extract<7:0>(v9405))
  t692 = (0x1f * extract<7:0>(v9405))
  t693 = (0x20 * extract<7:0>(v9405))
  t694 = (0x21 * extract<7:0>(v9405))
  t695 = (0x22 * extract<7:0>(v9405))
  t696 = (0x23 * extract<7:0>(v9405))
  t697 = (0x24 * extract<7:0>(v9405))
  t698 = (0x25 * extract<7:0>(v9405))
  t699 = (0x26 * extract<7:0>(v9405))
  t700 = (0x27 * extract<7:0>(v9405))
  t701 = (0x28 * extract<7:0>(v9405))
  t702 = (0x29 * extract<7:0>(v9405))
  t703 = (0x2a * extract<7:0>(v9405))
  t704 = (0x2b * extract<7:0>(v9405))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14264ef1c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b5a9ae: mov rbp, rsp
    rbp = v2770;

    // 0x141b5a9b8: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141b5a9c0: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141b5a9cf: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141b5a9e4: mov r13d, ecx
    r13 = t1;

    // 0x141b5a9e7: shr r13d, 0x1f
    r13 = t2;

    // 0x141b5aa0a: imul rcx, r13
    rcx = t3;

    // 0x141b5aa51: sub rsi, rcx
    rsi = t4;

    // 0x141b5aa57: add rax, rcx
    rax = t5;

    // 0x141b5aa5a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141b5aa6c: mov r8, rcx
    r8 = v2979;

    // 0x141b5aa6f: mov r9, rcx
    r9 = v2979;

    // 0x141b5aa76: xor r8, rdi
    r8 = v2981;

    // 0x141b5aa7d: mov rcx, r8
    rcx = v3005;

    // 0x141b5aa84: mov r10, r8
    r10 = v3005;

    // 0x141b5aa8e: imul rsi, r11
    rsi = v2955;

    // 0x141b5aa96: add rax, rsi
    rax = t6;

    // 0x141b5aaae: mov rdi, r9
    rdi = v2985;

    // 0x141b5aab1: xor rdi, rsi
    rdi = v3079;

    // 0x141b5aab8: mov rcx, rdi
    rcx = v3090;

    // 0x141b5aabf: mov r8, rdi
    r8 = v3090;

    // 0x141b5aad4: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141b5aae0: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141b5aaf5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141b5ab01: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141b5ab10: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141b5ab1f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141b5ab2e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141b5ab3d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141b5ab4c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141b5ab5b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141b5ab6a: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x141b5ab9d: imul rdi, r13
    rdi = t7;

    // 0x141b5aba1: sub rsi, rdi
    rsi = t8;

    // 0x141b5aba7: mov r15, rbx
    r15 = v2792;

    // 0x141b5abaa: add rax, rdi
    rax = t9;

    // 0x141b5abad: imul rsi, r11
    rsi = v3323;

    // 0x141b5abb1: add rax, rsi
    rax = t10;

    // 0x141b5abe3: mov r13, qword ptr [rbp - 0x10]
    r13 = v3064;

    // 0x141b5ac60: mov r11, qword ptr [rbp - 0x18]
    r11 = v2807;

    // 0x141b5ac7f: mov rbx, r13
    rbx = v3689;

    // 0x141b5ac9e: add rdi, rcx
    rdi = v3724;

    // 0x141b5acab: imul r9, qword ptr [rbp - 0xb8]
    r9 = t11;

    // 0x141b5ace9: add rsi, r9
    rsi = t12;

    // 0x141b5acec: mov r8, r9
    r8 = v3742;

    // 0x141b5acf3: mov r9, rdi
    r9 = v3732;

    // 0x141b5ad81: mov r14, r8
    r14 = v3824;

    // 0x141b5ad84: xor r14, rdx
    r14 = t13;

    // 0x141b5ad87: imul r14, rdx
    r14 = t14;

    // 0x141b5ad8b: mov rcx, r14
    rcx = v4017;

    // 0x141b5ad8e: shr rcx, 0x3c
    rcx = t15;

    // 0x141b5ad92: mov rax, r14
    rax = v4017;

    // 0x141b5ad95: shr rax, 0x20
    rax = t16;

    // 0x141b5ad99: shr rax, cl
    rax = t17;

    // 0x141b5ada6: mov r10, r8
    r10 = v3824;

    // 0x141b5ada9: xor r10, r15
    r10 = t18;

    // 0x141b5adac: imul r10, r15
    r10 = t19;

    // 0x141b5adb0: mov rcx, r10
    rcx = v4057;

    // 0x141b5adb3: shr rcx, 0x3c
    rcx = t20;

    // 0x141b5adb7: mov r9, r10
    r9 = v4057;

    // 0x141b5adba: shr r9, 0x20
    r9 = t21;

    // 0x141b5adbe: shr r9, cl
    r9 = t22;

    // 0x141b5adc1: xor rax, r14
    rax = t23;

    // 0x141b5adc4: imul rax, rdx
    rax = t24;

    // 0x141b5adc8: xor r9, r10
    r9 = t25;

    // 0x141b5adcb: imul r9, r15
    r9 = t26;

    // 0x141b5adcf: xor r9, rax
    r9 = t27;

    // 0x141b5add2: mov rdx, rax
    rdx = v4093;

    // 0x141b5addf: xor r10, r9
    r10 = t28;

    // 0x141b5adec: mov r9, r8
    r9 = v3824;

    // 0x141b5adef: xor r9, rax
    r9 = t29;

    // 0x141b5adf2: imul r9, rax
    r9 = t30;

    // 0x141b5adf6: mov rcx, r9
    rcx = v4137;

    // 0x141b5adf9: shr rcx, 0x3c
    rcx = t31;

    // 0x141b5adfd: mov r14, r9
    r14 = v4137;

    // 0x141b5ae00: shr r14, 0x20
    r14 = t32;

    // 0x141b5ae04: shr r14, cl
    r14 = t33;

    // 0x141b5ae07: xor r14, r9
    r14 = t34;

    // 0x141b5ae0a: imul r14, rax
    r14 = t35;

    // 0x141b5ae0e: xor r14, rdx
    r14 = t36;

    // 0x141b5ae1f: xor rcx, r14
    rcx = t37;

    // 0x141b5ae2f: or rcx, r10
    rcx = t38;

    // 0x141b5ae32: sete al
    rax = t39;

    // 0x141b5ae3f: mov r10, r8
    r10 = v3824;

    // 0x141b5ae42: xor r10, r9
    r10 = t40;

    // 0x141b5ae45: imul r10, r9
    r10 = t41;

    // 0x141b5ae49: mov rcx, r10
    rcx = v4252;

    // 0x141b5ae4c: shr rcx, 0x3c
    rcx = t42;

    // 0x141b5ae50: mov r14, r10
    r14 = v4252;

    // 0x141b5ae53: shr r14, 0x20
    r14 = t43;

    // 0x141b5ae57: shr r14, cl
    r14 = t44;

    // 0x141b5ae5e: xor r14, r10
    r14 = t45;

    // 0x141b5ae61: imul r14, r9
    r14 = t46;

    // 0x141b5ae65: xor r14, rdx
    r14 = t47;

    // 0x141b5ae77: sete sil
    rsi = t48;

    // 0x141b5ae7b: mov rdx, rsi
    rdx = v4320;

    // 0x141b5ae8c: mov r9, r8
    r9 = v3824;

    // 0x141b5ae8f: xor r9, rsi
    r9 = t49;

    // 0x141b5ae92: imul r9, rsi
    r9 = t50;

    // 0x141b5ae96: mov rcx, r9
    rcx = v4346;

    // 0x141b5ae99: shr rcx, 0x3c
    rcx = t51;

    // 0x141b5ae9d: mov r11, r9
    r11 = v4346;

    // 0x141b5aea0: shr r11, 0x20
    r11 = t52;

    // 0x141b5aea4: shr r11, cl
    r11 = t53;

    // 0x141b5aea7: and edx, eax
    rdx = t54;

    // 0x141b5aea9: mov r15, rdx
    r15 = v4376;

    // 0x141b5aeac: xor r11, r9
    r11 = t55;

    // 0x141b5aeaf: imul r11, rsi
    r11 = t56;

    // 0x141b5aebd: xor r8, rax
    r8 = t57;

    // 0x141b5aec0: imul r8, rax
    r8 = t58;

    // 0x141b5aec4: mov rcx, r8
    rcx = v4405;

    // 0x141b5aec7: shr rcx, 0x3c
    rcx = t59;

    // 0x141b5aecb: mov r9, r8
    r9 = v4405;

    // 0x141b5aece: shr r9, 0x20
    r9 = t60;

    // 0x141b5aed2: shr r9, cl
    r9 = t61;

    // 0x141b5aed5: xor r9, r8
    r9 = t62;

    // 0x141b5aed8: imul r9, rax
    r9 = t63;

    // 0x141b5aedc: mov esi, r9d
    rsi = t64;

    // 0x141b5aedf: xor esi, r11d
    rsi = t65;

    // 0x141b5aee2: xor r9, r11
    r9 = t66;

    // 0x141b5aeef: xor rax, r9
    rax = t67;

    // 0x141b5aefc: add rcx, rax
    rcx = t68;

    // 0x141b5aeff: mov rax, rcx
    rax = v4474;

    // 0x141b5af07: and rax, rdi
    rax = t69;

    // 0x141b5af0e: mov rdx, rcx
    rdx = v4474;

    // 0x141b5af11: shr rdx, 0x14
    rdx = t70;

    // 0x141b5af15: and rdx, rdi
    rdx = t71;

    // 0x141b5af21: add rcx, rdx
    rcx = v4513;

    // 0x141b5af28: add rcx, rax
    rcx = v4493;

    // 0x141b5af2b: imul r12, r15
    r12 = t72;

    // 0x141b5af2f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4206;

    // 0x141b5af33: add r12, rdi
    r12 = t73;

    // 0x141b5af3b: xor esi, 0xadff674
    rsi = t74;

    // 0x141b5af49: lea r9d, [rcx + rsi]
    r9 = t74;

    // 0x141b5af4d: add r9d, 0x7d71bb05
    r9 = t75;

    // 0x141b5af54: mov r11d, r9d
    r11 = t75;

    // 0x141b5af57: lea edx, [r9 + rax]
    rdx = t76;

    // 0x141b5af5b: and r9d, eax
    r9 = t77;

    // 0x141b5af5e: add r9d, r9d
    r9 = t78;

    // 0x141b5af61: mov ebx, edx
    rbx = t76;

    // 0x141b5af63: sub edx, r9d
    rdx = t79;

    // 0x141b5af72: lea r9d, [rsi + 0x7d71bb05]
    r9 = t80;

    // 0x141b5af7f: and r11d, r8d
    r11 = t81;

    // 0x141b5af82: and ebx, r8d
    rbx = t82;

    // 0x141b5af8a: shr r9d, 0x15
    r9 = t83;

    // 0x141b5af98: seta r13b
    r13 = t84;

    // 0x141b5af9c: add ecx, r9d
    rcx = t83;

    // 0x141b5af9f: shr r11d, 0x14
    r11 = t85;

    // 0x141b5afa3: lea r9d, [rcx + r13]
    r9 = t86;

    // 0x141b5afa7: lea r9d, [r11 + r9*2]
    r9 = t87;

    // 0x141b5afb1: and edx, r8d
    rdx = t88;

    // 0x141b5afb6: adc r9w, 0
    r9 = t89;

    // 0x141b5afbe: adc cx, si
    rcx = t90;

    // 0x141b5afc1: add ecx, r13d
    rcx = t91;

    // 0x141b5afc4: sub ecx, r9d
    rcx = t92;

    // 0x141b5afc7: shl ecx, 0x15
    rcx = t93;

    // 0x141b5afca: or ecx, edx
    rcx = t94;

    // 0x141b5afde: mov r8, qword ptr [rbp - 0x18]
    r8 = v2807;

    // 0x141b5afe5: mov r10, qword ptr [rbp - 0x20]
    r10 = v3918;

    // 0x141b5b000: imul rcx, r15
    rcx = t95;

    // 0x141b5b004: add rcx, rdi
    rcx = t96;

    // 0x141b5b007: mov r9, qword ptr [rbp - 0x28]
    r9 = v3676;

    // 0x141b5b016: mov al, byte ptr [rcx + rdx]
    rax = t97;

    // 0x141b5b019: mov ecx, eax
    rcx = t98;

    // 0x141b5b01b: and cl, 1
    rcx = t99;

    // 0x141b5b01e: add cl, cl
    rcx = t100;

    // 0x141b5b020: lea edx, [rax + 0x11]
    rdx = t101;

    // 0x141b5b023: mov esi, edx
    rsi = t101;

    // 0x141b5b025: sub dl, cl
    rdx = t102;

    // 0x141b5b027: and sil, 0x1f
    rsi = t103;

    // 0x141b5b02b: mov ecx, eax
    rcx = t104;

    // 0x141b5b02d: shr cl, 5
    rcx = t105;

    // 0x141b5b030: shr al, 4
    rax = t106;

    // 0x141b5b033: and al, 3
    rax = t107;

    // 0x141b5b039: adc cl, 0
    rcx = t108;

    // 0x141b5b03c: and dl, 0x1f
    rdx = t109;

    // 0x141b5b042: sbb cl, al
    rcx = t110;

    // 0x141b5b044: shl cl, 5
    rcx = t111;

    // 0x141b5b047: or cl, dl
    rcx = t112;

    // 0x141b5b049: mov ebx, ecx
    rbx = t113;

    // 0x141b5b092: mov r14, qword ptr [rbp - 0x38]
    r14 = v2935;

    // 0x141b5b096: imul rax, r14
    rax = v5036;

    // 0x141b5b09a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x141b5b0a4: mov r10, rcx
    r10 = v5087;

    // 0x141b5b0b4: imul rdx, r15
    rdx = t114;

    // 0x141b5b0b8: add rcx, rdx
    rcx = t115;

    // 0x141b5b0c6: add rdi, rcx
    rdi = v5127;

    // 0x141b5b0fa: imul rdx, r14
    rdx = v5186;

    // 0x141b5b10b: mov r15, r8
    r15 = v4819;

    // 0x141b5b13c: add rcx, rsi
    rcx = v5253;

    // 0x141b5b150: mov r9, qword ptr [rbp - 0x58]
    r9 = v2979;

    // 0x141b5b154: mov rdx, r9
    rdx = v5286;

    // 0x141b5b157: xor rdx, rax
    rdx = v5284;

    // 0x141b5b15e: mov rcx, rdx
    rcx = v5297;

    // 0x141b5b165: mov rsi, rdx
    rsi = v5297;

    // 0x141b5b176: add bl, 0x20
    rbx = t116;

    // 0x141b5b17c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3438;

    // 0x141b5b180: mov rax, rcx
    rax = v5349;

    // 0x141b5b186: mov rdi, rax
    rdi = v5353;

    // 0x141b5b19a: mov r8, qword ptr [rbp - 0x30]
    r8 = v3126;

    // 0x141b5b1ba: mov r10, rcx
    r10 = v5420;

    // 0x141b5b1ce: mov rdx, r9
    rdx = v5286;

    // 0x141b5b1d1: xor rdx, rax
    rdx = v5435;

    // 0x141b5b1d8: mov rcx, rdx
    rcx = v5446;

    // 0x141b5b1df: mov rsi, rdx
    rsi = v5446;

    // 0x141b5b1f0: mov rdx, r10
    rdx = v5422;

    // 0x141b5b1f3: or rdx, qword ptr [rbp - 0xb0]
    rdx = t117;

    // 0x141b5b21d: mov r11, r10
    r11 = v5539;

    // 0x141b5b231: mov rsi, r9
    rsi = v5286;

    // 0x141b5b234: xor rsi, rax
    rsi = v5554;

    // 0x141b5b23b: mov rcx, rsi
    rcx = v5565;

    // 0x141b5b242: mov r9, rsi
    r9 = v5565;

    // 0x141b5b26f: mov r9, rcx
    r9 = v5639;

    // 0x141b5b283: mov r10, qword ptr [rbp - 0x48]
    r10 = v3167;

    // 0x141b5b287: mov r8, r10
    r8 = v5656;

    // 0x141b5b291: mov rcx, r8
    rcx = v5667;

    // 0x141b5b298: mov rax, r8
    rax = v5667;

    // 0x141b5b2a2: mov rcx, r11
    rcx = v5541;

    // 0x141b5b2a8: or rcx, rdx
    rcx = t118;

    // 0x141b5b2ab: mov r11, rcx
    r11 = v5705;

    // 0x141b5b2c3: mov r8, r10
    r8 = v5656;

    // 0x141b5b2cd: mov rcx, r8
    rcx = v5747;

    // 0x141b5b2d4: mov rdx, r8
    rdx = v5747;

    // 0x141b5b2f2: mov r8, r10
    r8 = v5656;

    // 0x141b5b2fc: mov rcx, r8
    rcx = v5805;

    // 0x141b5b303: mov r9, r8
    r9 = v5805;

    // 0x141b5b33e: mov r8, r10
    r8 = v5656;

    // 0x141b5b348: mov rcx, r8
    rcx = v5888;

    // 0x141b5b34f: mov r9, r8
    r9 = v5888;

    // 0x141b5b370: imul r12, r11
    r12 = t119;

    // 0x141b5b37a: mov r11, rdi
    r11 = v5361;

    // 0x141b5b37d: sub r11, r12
    r11 = t120;

    // 0x141b5b38a: add r13, r11
    r13 = t121;

    // 0x141b5b395: imul r13, rsi
    r13 = v5969;

    // 0x141b5b3a2: mov rdi, rsi
    rdi = v6008;

    // 0x141b5b3af: mov rsi, r10
    rsi = v5656;

    // 0x141b5b3b9: mov rcx, rsi
    rcx = v6023;

    // 0x141b5b3c0: mov r9, rsi
    r9 = v6023;

    // 0x141b5b3db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3438;

    // 0x141b5b3e6: lea rcx, [r12 + r13]
    rcx = t122;

    // 0x141b5b3ee: mov rax, r9
    rax = v6090;

    // 0x141b5b3f1: sub rax, rcx
    rax = t123;

    // 0x141b5b3fe: add r8, rax
    r8 = t124;

    // 0x141b5b405: add r13, r8
    r13 = v5990;

    // 0x141b5b408: sub r11, r13
    r11 = t125;

    // 0x141b5b415: add rbx, r11
    rbx = t126;

    // 0x141b5b422: mov rdi, r10
    rdi = v5656;

    // 0x141b5b425: mov r15, r10
    r15 = v5656;

    // 0x141b5b42f: mov rcx, r15
    rcx = v6185;

    // 0x141b5b436: mov r14, r15
    r14 = v6185;

    // 0x141b5b451: mov rcx, r10
    rcx = v6223;

    // 0x141b5b458: mov rax, r10
    rax = v6223;

    // 0x141b5b48a: mov r10, rdi
    r10 = v6174;

    // 0x141b5b494: mov rcx, r10
    rcx = v6301;

    // 0x141b5b49b: mov r15, r10
    r15 = v6301;

    // 0x141b5b4c6: mov r10, rdi
    r10 = v6174;

    // 0x141b5b4d0: mov rcx, r10
    rcx = v6368;

    // 0x141b5b4d7: mov r15, r10
    r15 = v6368;

    // 0x141b5b4fb: mov r11, qword ptr [rbp - 0x28]
    r11 = v3676;

    // 0x141b5b51c: mov r14, r9
    r14 = v6473;

    // 0x141b5b529: mov r10, rdi
    r10 = v6174;

    // 0x141b5b533: mov rcx, r10
    rcx = v6488;

    // 0x141b5b53a: mov rdi, r10
    rdi = v6488;

    // 0x141b5b541: shr rdi, cl
    rdi = v6503;

    // 0x141b5b558: mov rcx, rdi
    rcx = v6535;

    // 0x141b5b55b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6109;

    // 0x141b5b55f: sub rcx, rdx
    rcx = t127;

    // 0x141b5b562: sub rcx, r8
    rcx = v6558;

    // 0x141b5b565: sub rcx, rbx
    rcx = v6566;

    // 0x141b5b572: add rax, rcx
    rax = t128;

    // 0x141b5b578: mov r15, r14
    r15 = v6592;

    // 0x141b5b585: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3824;

    // 0x141b5b589: xor rdi, r9
    rdi = t129;

    // 0x141b5b58c: imul rdi, r9
    rdi = t130;

    // 0x141b5b590: mov rcx, rdi
    rcx = v6612;

    // 0x141b5b593: shr rcx, 0x3c
    rcx = t131;

    // 0x141b5b597: mov r10, rdi
    r10 = v6612;

    // 0x141b5b59a: shr r10, 0x20
    r10 = t132;

    // 0x141b5b59e: shr r10, cl
    r10 = t133;

    // 0x141b5b5a1: mov r14, qword ptr [rbp - 0x90]
    r14 = v4383;

    // 0x141b5b5ab: xor r10, rdi
    r10 = t134;

    // 0x141b5b5ae: imul r10, r9
    r10 = t135;

    // 0x141b5b5b2: xor r10, qword ptr [rbp - 0x70]
    r10 = t136;

    // 0x141b5b5b6: add rsi, rdx
    rsi = t137;

    // 0x141b5b5b9: sub r10, rsi
    r10 = t138;

    // 0x141b5b5bc: sub r10, r8
    r10 = v6676;

    // 0x141b5b5c3: mov r9, r15
    r9 = v6599;

    // 0x141b5b5ca: sub r10, rbx
    r10 = v6684;

    // 0x141b5b5cd: sub r10, rax
    r10 = v6709;

    // 0x141b5b5da: add rcx, r10
    rcx = t139;

    // 0x141b5b5dd: add r12, qword ptr [rbp - 0xc8]
    r12 = t140;

    // 0x141b5b5e4: add r12, r13
    r12 = t141;

    // 0x141b5b5e7: add r12, rbx
    r12 = v6743;

    // 0x141b5b5ea: add r12, rax
    r12 = v6751;

    // 0x141b5b5f7: add rax, r12
    rax = t142;

    // 0x141b5b5fe: mov r13, r14
    r13 = v6643;

    // 0x141b5b601: add rax, rcx
    rax = v6769;

    // 0x141b5b612: mov r10, qword ptr [rbp - 0x128]
    r10 = v3193;

    // 0x141b5b619: mov rax, r10
    rax = v6804;

    // 0x141b5b61c: and rax, rsi
    rax = t143;

    // 0x141b5b61f: add rax, rax
    rax = t144;

    // 0x141b5b622: lea rdx, [r10 + rsi]
    rdx = t145;

    // 0x141b5b626: mov rcx, rdx
    rcx = v6823;

    // 0x141b5b629: sub rcx, rax
    rcx = t146;

    // 0x141b5b62c: mov rax, r10
    rax = v6804;

    // 0x141b5b62f: shr rax, 0x25
    rax = t147;

    // 0x141b5b633: mov rdi, r10
    rdi = v6804;

    // 0x141b5b636: shr rdi, 0x24
    rdi = t148;

    // 0x141b5b63a: and edi, 0x55730e2
    rdi = t149;

    // 0x141b5b640: sub eax, edi
    rax = t150;

    // 0x141b5b64c: mov rdi, rcx
    rdi = v6827;

    // 0x141b5b64f: and rdi, r8
    rdi = t151;

    // 0x141b5b652: and rdx, r8
    rdx = t152;

    // 0x141b5b658: adc eax, 0
    rax = t153;

    // 0x141b5b65b: dec rcx
    rcx = t154;

    // 0x141b5b65e: and rcx, r8
    rcx = t155;

    // 0x141b5b666: setne sil
    rsi = t156;

    // 0x141b5b66d: sbb eax, 0
    rax = t157;

    // 0x141b5b670: lea edx, [rax + 0x2ab9871]
    rdx = t158;

    // 0x141b5b67a: add eax, esi
    rax = t159;

    // 0x141b5b67c: or edx, 0x1ffffff
    rdx = t160;

    // 0x141b5b689: sbb eax, edx
    rax = t161;

    // 0x141b5b68b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4873;

    // 0x141b5b696: mov bl, byte ptr [rbp - 1]
    rbx = t162;

    // 0x141b5b69c: add eax, 0x4ab9870
    rax = t163;

    // 0x141b5b6a1: shl rax, 0x25
    rax = t164;

    // 0x141b5b6a5: mov rcx, rdi
    rcx = v6874;

    // 0x141b5b6a8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3141;

    // 0x141b5b6af: sub rcx, rdx
    rcx = t165;

    // 0x141b5b6b2: add rcx, rax
    rcx = t166;

    // 0x141b5b6cd: mov r14, qword ptr [rbp - 0x18]
    r14 = v2807;

    // 0x141b5b6db: imul rcx, qword ptr [rbp - 0x40]
    rcx = t167;

    // 0x141b5b6e0: mov rax, rsi
    rax = v7079;

    // 0x141b5b6e3: sub rax, rdx
    rax = t168;

    // 0x141b5b6e6: add rdx, rcx
    rdx = t169;

    // 0x141b5b6e9: sub rax, rcx
    rax = t170;

    // 0x141b5b6ec: mov r15, qword ptr [rbp - 0x20]
    r15 = v5977;

    // 0x141b5b6f0: imul rax, r15
    rax = v7120;

    // 0x141b5b701: sub rsi, rdx
    rsi = t171;

    // 0x141b5b704: add rdx, rax
    rdx = t172;

    // 0x141b5b707: add rcx, rax
    rcx = t173;

    // 0x141b5b70a: sub rsi, rax
    rsi = t174;

    // 0x141b5b70d: mov r8, r9
    r8 = v6696;

    // 0x141b5b710: or r8, qword ptr [rbp - 0x38]
    r8 = v6442;

    // 0x141b5b714: mov rdi, r8
    rdi = v7177;

    // 0x141b5b717: mov r11, qword ptr [rbp - 0x30]
    r11 = v6052;

    // 0x141b5b71b: or rdi, r11
    rdi = v7186;

    // 0x141b5b722: neg rcx
    rcx = t175;

    // 0x141b5b729: add rdx, rcx
    rdx = v7151;

    // 0x141b5b72c: sub rsi, rcx
    rsi = v7167;

    // 0x141b5b739: add rax, rsi
    rax = t176;

    // 0x141b5b740: add rax, rdx
    rax = v7218;

    // 0x141b5b755: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2894;

    // 0x141b5b75c: or rdi, rax
    rdi = v7273;

    // 0x141b5b769: mov rdx, r10
    rdx = v6804;

    // 0x141b5b76c: and rdx, rax
    rdx = t177;

    // 0x141b5b76f: add rdx, rdx
    rdx = t178;

    // 0x141b5b772: lea rsi, [r10 + rax]
    rsi = t179;

    // 0x141b5b776: mov rcx, rsi
    rcx = v7308;

    // 0x141b5b779: sub rsi, rdx
    rsi = t180;

    // 0x141b5b786: and rcx, rdx
    rcx = t181;

    // 0x141b5b789: and rsi, rdx
    rsi = t182;

    // 0x141b5b78c: mov r9, qword ptr [rbp - 0x140]
    r9 = v3154;

    // 0x141b5b793: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3232;

    // 0x141b5b79a: sub r9, rbx
    r9 = t183;

    // 0x141b5b79d: mov rdx, rdi
    rdx = v7282;

    // 0x141b5b7a0: or rdx, r11
    rdx = v7186;

    // 0x141b5b7a3: or rdx, r8
    rdx = v7177;

    // 0x141b5b7b5: mov r12, r10
    r12 = v6804;

    // 0x141b5b7b8: shr r12, 0x28
    r12 = t184;

    // 0x141b5b7bc: mov rdx, r10
    rdx = v6804;

    // 0x141b5b7bf: shr rdx, 0x27
    rdx = t185;

    // 0x141b5b7c3: and edx, 0x46147e
    rdx = t186;

    // 0x141b5b7ce: seta dil
    rdi = t187;

    // 0x141b5b7d2: or edi, edx
    rdi = t188;

    // 0x141b5b7d7: adc r12d, 0
    r12 = t189;

    // 0x141b5b7e5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5139;

    // 0x141b5b7ec: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5265;

    // 0x141b5b7f7: sub r12d, edi
    r12 = t190;

    // 0x141b5b7fa: add r12d, 0x230a3f
    r12 = t191;

    // 0x141b5b801: shl r12, 0x28
    r12 = t192;

    // 0x141b5b805: or r12, rsi
    r12 = t193;

    // 0x141b5b808: mov r14, r12
    r14 = v7500;

    // 0x141b5b80b: sub r14, rbx
    r14 = t194;

    // 0x141b5b80e: lea rax, [r9 + rbx]
    rax = v7338;

    // 0x141b5b812: sub r14, r9
    r14 = v7509;

    // 0x141b5b815: mov r9, r13
    r9 = v6781;

    // 0x141b5b81c: add r14, rax
    r14 = v7517;

    // 0x141b5b81f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2822;

    // 0x141b5b826: mov r13, rdi
    r13 = v7541;

    // 0x141b5b829: or r13, r15
    r13 = t195;

    // 0x141b5b82c: or r13, qword ptr [rbp - 0xe8]
    r13 = t196;

    // 0x141b5b833: or r13, qword ptr [rbp - 0xd8]
    r13 = t197;

    // 0x141b5b83a: or r13, qword ptr [rbp - 0xe0]
    r13 = t198;

    // 0x141b5b84f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3180;

    // 0x141b5b856: imul rcx, rsi
    rcx = t199;

    // 0x141b5b85a: or r13, r11
    r13 = v7566;

    // 0x141b5b85d: or r13, r8
    r13 = v7583;

    // 0x141b5b860: imul r13, rsi
    r13 = t200;

    // 0x141b5b86e: imul rdx, r13
    rdx = t201;

    // 0x141b5b872: add rdx, rcx
    rdx = t202;

    // 0x141b5b87f: imul rcx, rsi
    rcx = t203;

    // 0x141b5b883: imul r13, rax
    r13 = t204;

    // 0x141b5b887: add r13, rcx
    r13 = t205;

    // 0x141b5b88e: add r13, rdx
    r13 = v7607;

    // 0x141b5b891: sub r12, r10
    r12 = t206;

    // 0x141b5b89f: add r12, r10
    r12 = v6804;

    // 0x141b5b8ac: mov r10, qword ptr [rbp - 0x18]
    r10 = v2807;

    // 0x141b5b8b3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3219;

    // 0x141b5b8ba: sub rax, rcx
    rax = t207;

    // 0x141b5b8c7: add r15, rax
    r15 = t208;

    // 0x141b5b8ce: add r15, rcx
    r15 = v7687;

    // 0x141b5b8e9: or rcx, rax
    rcx = v7728;

    // 0x141b5b8fb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5621;

    // 0x141b5b90c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5526;

    // 0x141b5b91f: mov r8, qword ptr [rbp - 0x58]
    r8 = v2979;

    // 0x141b5b92e: add r9, rax
    r9 = v7746;

    // 0x141b5b934: imul rdi, r8
    rdi = t209;

    // 0x141b5b948: sub rax, rdi
    rax = t210;

    // 0x141b5b955: add rbx, rax
    rbx = t211;

    // 0x141b5b96a: mov r11, qword ptr [rbp - 0x20]
    r11 = v5977;

    // 0x141b5b96e: imul rbx, r11
    rbx = v7848;

    // 0x141b5b972: lea rcx, [rdi + rbx]
    rcx = t212;

    // 0x141b5b976: sub r8, rcx
    r8 = t213;

    // 0x141b5b979: add rcx, r9
    rcx = t214;

    // 0x141b5b97c: mov rdx, r8
    rdx = v7870;

    // 0x141b5b987: sub rax, rdi
    rax = t215;

    // 0x141b5b98a: sub rax, rbx
    rax = t216;

    // 0x141b5b98d: sub rax, rdx
    rax = v7908;

    // 0x141b5b999: add rcx, rsi
    rcx = v7878;

    // 0x141b5b99c: sub r8, rsi
    r8 = v7870;

    // 0x141b5b9af: sub rsi, rdi
    rsi = t217;

    // 0x141b5b9b2: sub rsi, rbx
    rsi = t218;

    // 0x141b5b9b5: sub rsi, rdx
    rsi = v7971;

    // 0x141b5b9b8: sub rsi, rax
    rsi = v7979;

    // 0x141b5b9c0: add rcx, r8
    rcx = v7930;

    // 0x141b5b9c3: sub rsi, r8
    rsi = v7987;

    // 0x141b5b9d0: add r8, rsi
    r8 = t219;

    // 0x141b5b9d3: mov r10, qword ptr [rbp - 0x90]
    r10 = v7527;

    // 0x141b5b9de: add r8, rcx
    r8 = v7999;

    // 0x141b5b9eb: mov rax, qword ptr [rbp - 0x160]
    rax = v3245;

    // 0x141b5b9f2: imul r9, rax
    r9 = t220;

    // 0x141b5b9fa: add r9, rax
    r9 = v8041;

    // 0x141b5ba0b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3258;

    // 0x141b5ba12: imul rdx, rdi
    rdx = t221;

    // 0x141b5ba16: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5705;

    // 0x141b5ba1a: imul rsi, rdi
    rsi = t222;

    // 0x141b5ba28: mov rax, rsi
    rax = v8071;

    // 0x141b5ba2b: imul rax, rbx
    rax = t223;

    // 0x141b5ba2f: add rax, rdx
    rax = t224;

    // 0x141b5ba32: imul rsi, rcx
    rsi = t225;

    // 0x141b5ba3a: imul rcx, rdi
    rcx = t226;

    // 0x141b5ba3e: add rcx, qword ptr [rbp - 0x70]
    rcx = t227;

    // 0x141b5ba42: imul rdi, rbx
    rdi = t228;

    // 0x141b5ba46: add rcx, rsi
    rcx = t229;

    // 0x141b5ba49: add rdi, rsi
    rdi = t230;

    // 0x141b5ba4c: imul rcx, r11
    rcx = v8113;

    // 0x141b5ba50: add rax, rcx
    rax = t231;

    // 0x141b5ba53: sub rdi, rcx
    rdi = t232;

    // 0x141b5ba56: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7188;

    // 0x141b5ba5a: or rcx, r10
    rcx = v8025;

    // 0x141b5ba5d: mov r11, r10
    r11 = v8025;

    // 0x141b5ba64: add rdi, rax
    rdi = v8133;

    // 0x141b5ba6e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2794;

    // 0x141b5ba75: mov rax, rdx
    rax = v8183;

    // 0x141b5ba82: and rax, rcx
    rax = t233;

    // 0x141b5ba85: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2979;

    // 0x141b5ba8c: mov rdi, rcx
    rdi = v8198;

    // 0x141b5ba8f: mov rcx, rdx
    rcx = v8183;

    // 0x141b5ba92: shr rcx, 0x25
    rcx = t234;

    // 0x141b5baa2: add rsi, rcx
    rsi = v8216;

    // 0x141b5baa8: mov r10, rsi
    r10 = v8231;

    // 0x141b5bab3: add rsi, rax
    rsi = v8239;

    // 0x141b5bab6: mov rcx, rsi
    rcx = v8260;

    // 0x141b5bac6: mov rax, rsi
    rax = v8260;

    // 0x141b5bacc: add rax, rax
    rax = v8282;

    // 0x141b5bacf: lea rdx, [rsi + rdi]
    rdx = v8278;

    // 0x141b5bad3: mov rbx, rdx
    rbx = v8297;

    // 0x141b5bad6: sub rdx, rax
    rdx = v8297;

    // 0x141b5badd: mov rax, rsi
    rax = v8260;

    // 0x141b5bb0f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2673;

    // 0x141b5bb16: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6783;

    // 0x141b5bb1d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7248;

    // 0x141b5bb4c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8164;

    // 0x141b5bb5a: mov r12, rcx
    r12 = v8394;

    // 0x141b5bb6e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7357;

    // 0x141b5bb75: or rdx, r11
    rdx = v8158;

    // 0x141b5bb78: mov r14, r11
    r14 = v8158;

    // 0x141b5bb7b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2794;

    // 0x141b5bb82: sub rcx, rax
    rcx = t235;

    // 0x141b5bb89: add rcx, rax
    rcx = v8534;

    // 0x141b5bb94: mov r9, qword ptr [rbp - 0x60]
    r9 = v6954;

    // 0x141b5bb98: shl r9, 0x25
    r9 = t236;

    // 0x141b5bb9c: add r9, qword ptr [rbp - 0x28]
    r9 = t237;

    // 0x141b5bba0: mov r8, qword ptr [rbp - 0x170]
    r8 = v3779;

    // 0x141b5bbb8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3271;

    // 0x141b5bbbf: mov rsi, rdi
    rsi = v8614;

    // 0x141b5bbc2: imul rsi, rdx
    rsi = t238;

    // 0x141b5bbc6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2807;

    // 0x141b5bbd0: shr r9, cl
    r9 = t239;

    // 0x141b5bbd3: mov rcx, r9
    rcx = v8639;

    // 0x141b5bbd6: add rcx, rsi
    rcx = t240;

    // 0x141b5bbd9: mov r10, qword ptr [rbp - 0x40]
    r10 = v5705;

    // 0x141b5bbdd: imul rcx, r10
    rcx = t241;

    // 0x141b5bbe1: mov r11, rcx
    r11 = v8658;

    // 0x141b5bbe4: add r8, rsi
    r8 = t242;

    // 0x141b5bbe7: mov rcx, rsi
    rcx = v8618;

    // 0x141b5bbea: sub rcx, r11
    rcx = t243;

    // 0x141b5bbed: add rcx, rax
    rcx = t244;

    // 0x141b5bbfa: imul rsi, rdi
    rsi = t245;

    // 0x141b5bc01: imul rdx, rdi
    rdx = t246;

    // 0x141b5bc05: mov r9, qword ptr [rbp - 0x20]
    r9 = v5977;

    // 0x141b5bc09: imul rcx, r9
    rcx = v8682;

    // 0x141b5bc0d: sub rdx, r11
    rdx = t247;

    // 0x141b5bc10: sub rdx, rcx
    rdx = t248;

    // 0x141b5bc13: add rsi, r11
    rsi = t249;

    // 0x141b5bc16: sub r8, r11
    r8 = t250;

    // 0x141b5bc19: mov rax, rdx
    rax = v8721;

    // 0x141b5bc1c: mov r11, qword ptr [rbp - 0x30]
    r11 = v6052;

    // 0x141b5bc24: sub rdx, rax
    rdx = v8721;

    // 0x141b5bc27: sub r8, rax
    r8 = v8737;

    // 0x141b5bc2a: mov rdi, r8
    rdi = v8761;

    // 0x141b5bc2d: add rax, rsi
    rax = v8729;

    // 0x141b5bc3a: add rsi, rdx
    rsi = t251;

    // 0x141b5bc3d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6442;

    // 0x141b5bc45: sub rdx, rsi
    rdx = v8753;

    // 0x141b5bc48: sub rdi, rsi
    rdi = v8769;

    // 0x141b5bc4b: add rax, rsi
    rax = v8771;

    // 0x141b5bc4e: mov r8, qword ptr [rbp - 0x48]
    r8 = v6599;

    // 0x141b5bc56: mov rsi, rdi
    rsi = v8803;

    // 0x141b5bc59: sub rsi, rdx
    rsi = v8825;

    // 0x141b5bc5c: sub rsi, rcx
    rsi = t252;

    // 0x141b5bc5f: add rax, rcx
    rax = t253;

    // 0x141b5bc62: add rax, rdx
    rax = v8843;

    // 0x141b5bc69: add rax, rsi
    rax = v8851;

    // 0x141b5bc86: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5353;

    // 0x141b5bc8a: sub rdx, rax
    rdx = v8896;

    // 0x141b5bc9e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6535;

    // 0x141b5bca5: sub rdx, rax
    rdx = v8920;

    // 0x141b5bca8: sub rdx, rcx
    rdx = v8922;

    // 0x141b5bcab: mov rsi, rdx
    rsi = v8930;

    // 0x141b5bcbf: add rax, qword ptr [rbp - 0xc8]
    rax = v3456;

    // 0x141b5bcc6: add rax, rcx
    rax = v8954;

    // 0x141b5bcd6: add rcx, rdx
    rcx = v8972;

    // 0x141b5bceb: imul rax, r10
    rax = t254;

    // 0x141b5bcf9: imul rdx, r10
    rdx = t255;

    // 0x141b5bd07: add rcx, rdx
    rcx = t256;

    // 0x141b5bd0a: imul rcx, r9
    rcx = v9013;

    // 0x141b5bd0e: sub rdx, rcx
    rdx = t257;

    // 0x141b5bd1b: add rsi, rdx
    rsi = t258;

    // 0x141b5bd22: sub rdx, rsi
    rdx = v9025;

    // 0x141b5bd2f: add rdi, rdx
    rdi = t259;

    // 0x141b5bd37: sub rdx, rdi
    rdx = v9047;

    // 0x141b5bd44: add r8, rdx
    r8 = t260;

    // 0x141b5bd4b: add rax, qword ptr [rbp - 0xd0]
    rax = t261;

    // 0x141b5bd52: add rax, rcx
    rax = t262;

    // 0x141b5bd55: add rax, rsi
    rax = v9099;

    // 0x141b5bd58: add rax, rdi
    rax = v9107;

    // 0x141b5bd5b: add rax, r8
    rax = v9115;

    // 0x141b5bd68: add rcx, rax
    rcx = t263;

    // 0x141b5bd6b: add rcx, qword ptr [rbp - 0x10]
    rcx = t264;

    // 0x141b5bd76: pop rbp
    rbp = v2057;

    // 0x1403e68fe: mov rsp, r12
    rsp = v8501;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8409;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7533;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7637;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7668;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7711;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8031;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8051;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8488;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8566;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8863;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v9175;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v9181;

    // 0x14000fb9f: imul r10, r9
    r10 = t265;

    // 0x14000fba3: mov rbx, r10
    rbx = v9317;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t266;

    // 0x14000fbaa: mov rcx, r10
    rcx = v9317;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t267;

    // 0x14000fbb1: shr rbx, cl
    rbx = t268;

    // 0x14000fbb4: xor rbx, r10
    rbx = t269;

    // 0x14000fbb7: imul rbx, r9
    rbx = t270;

    // 0x14000fbbb: xor rbx, r8
    rbx = t271;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t272;

    // 0x14000fbe2: xor rdi, r8
    rdi = t273;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t274;

    // 0x14000fbe8: imul rbx, rax
    rbx = t275;

    // 0x14000fbf3: sub rax, rbx
    rax = t276;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v9392;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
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

    // 0x1403a919e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14264ef2d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14264ef3e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b5a9ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b5a9c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t361;
    *(uint8_t*)0x7fff001fed76 = t362;
    *(uint8_t*)0x7fff001fed75 = t363;
    *(uint8_t*)0x7fff001fed74 = t364;
    *(uint8_t*)0x7fff001fed73 = t365;
    *(uint8_t*)0x7fff001fed72 = t366;
    *(uint8_t*)0x7fff001fed71 = t367;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x141b5a9e4: mov r13d, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x141b5a9e7: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t369;

    // 0x141b5aa06: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x141b5aa0e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t370;
    *(uint8_t*)0x7fff001fed86 = t371;
    *(uint8_t*)0x7fff001fed85 = t372;
    *(uint8_t*)0x7fff001fed84 = t373;
    *(uint8_t*)0x7fff001fed83 = t374;
    *(uint8_t*)0x7fff001fed82 = t375;
    *(uint8_t*)0x7fff001fed81 = t376;
    *(uint64_t*)0x7fff001fed80 = v2822;

    // 0x141b5aa21: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x91224519286f567;

    // 0x141b5aa28: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2894;

    // 0x141b5aa3c: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x91224519286f568;

    // 0x141b5aa3f: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x43;
    *(uint8_t*)0x7fff001fee1e = 0x6f;
    *(uint8_t*)0x7fff001fee1d = 0x86;
    *(uint8_t*)0x7fff001fee1c = 0xf2;
    *(uint8_t*)0x7fff001fee1b = 0xde;
    *(uint8_t*)0x7fff001fee1a = 0xe4;
    *(uint8_t*)0x7fff001fee19 = 0x72;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x141b5aa72: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2979;

    // 0x141b5aa92: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2935;

    // 0x141b5aaa0: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3064;

    // 0x141b5aad0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3126;

    // 0x141b5aad9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t377;
    *(uint8_t*)0x7fff001fedae = t378;
    *(uint8_t*)0x7fff001fedad = t379;
    *(uint8_t*)0x7fff001fedac = t380;
    *(uint8_t*)0x7fff001fedab = t381;
    *(uint8_t*)0x7fff001fedaa = t382;
    *(uint8_t*)0x7fff001feda9 = t383;
    *(uint64_t*)0x7fff001feda8 = v3141;

    // 0x141b5aae5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t384;
    *(uint8_t*)0x7fff001fecf6 = t385;
    *(uint8_t*)0x7fff001fecf5 = t386;
    *(uint8_t*)0x7fff001fecf4 = t387;
    *(uint8_t*)0x7fff001fecf3 = t388;
    *(uint8_t*)0x7fff001fecf2 = t389;
    *(uint8_t*)0x7fff001fecf1 = t390;
    *(uint64_t*)0x7fff001fecf0 = v3154;

    // 0x141b5aaf1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3167;

    // 0x141b5aafa: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t391;
    *(uint8_t*)0x7fff001fecee = t392;
    *(uint8_t*)0x7fff001feced = t393;
    *(uint8_t*)0x7fff001fecec = t394;
    *(uint8_t*)0x7fff001feceb = t395;
    *(uint8_t*)0x7fff001fecea = t396;
    *(uint8_t*)0x7fff001fece9 = t397;
    *(uint64_t*)0x7fff001fece8 = v3180;

    // 0x141b5ab09: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t398;
    *(uint8_t*)0x7fff001fed0e = t399;
    *(uint8_t*)0x7fff001fed0d = t400;
    *(uint8_t*)0x7fff001fed0c = t401;
    *(uint8_t*)0x7fff001fed0b = t402;
    *(uint8_t*)0x7fff001fed0a = t403;
    *(uint8_t*)0x7fff001fed09 = t404;
    *(uint64_t*)0x7fff001fed08 = v3193;

    // 0x141b5ab18: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3206;

    // 0x141b5ab27: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t405;
    *(uint8_t*)0x7fff001fece6 = t406;
    *(uint8_t*)0x7fff001fece5 = t407;
    *(uint8_t*)0x7fff001fece4 = t408;
    *(uint8_t*)0x7fff001fece3 = t409;
    *(uint8_t*)0x7fff001fece2 = t410;
    *(uint8_t*)0x7fff001fece1 = t411;
    *(uint64_t*)0x7fff001fece0 = v3219;

    // 0x141b5ab36: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t412;
    *(uint8_t*)0x7fff001fecfe = t413;
    *(uint8_t*)0x7fff001fecfd = t414;
    *(uint8_t*)0x7fff001fecfc = t415;
    *(uint8_t*)0x7fff001fecfb = t416;
    *(uint8_t*)0x7fff001fecfa = t417;
    *(uint8_t*)0x7fff001fecf9 = t418;
    *(uint64_t*)0x7fff001fecf8 = v3232;

    // 0x141b5ab45: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t419;
    *(uint8_t*)0x7fff001fecd6 = t420;
    *(uint8_t*)0x7fff001fecd5 = t421;
    *(uint8_t*)0x7fff001fecd4 = t422;
    *(uint8_t*)0x7fff001fecd3 = t423;
    *(uint8_t*)0x7fff001fecd2 = t424;
    *(uint8_t*)0x7fff001fecd1 = t425;
    *(uint64_t*)0x7fff001fecd0 = v3245;

    // 0x141b5ab54: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t426;
    *(uint8_t*)0x7fff001fed96 = t427;
    *(uint8_t*)0x7fff001fed95 = t428;
    *(uint8_t*)0x7fff001fed94 = t429;
    *(uint8_t*)0x7fff001fed93 = t430;
    *(uint8_t*)0x7fff001fed92 = t431;
    *(uint8_t*)0x7fff001fed91 = t432;
    *(uint64_t*)0x7fff001fed90 = v3258;

    // 0x141b5ab63: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t433;
    *(uint8_t*)0x7fff001fed7e = t434;
    *(uint8_t*)0x7fff001fed7d = t435;
    *(uint8_t*)0x7fff001fed7c = t436;
    *(uint8_t*)0x7fff001fed7b = t437;
    *(uint8_t*)0x7fff001fed7a = t438;
    *(uint8_t*)0x7fff001fed79 = t439;
    *(uint64_t*)0x7fff001fed78 = v3271;

    // 0x141b5abea: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3438;

    // 0x141b5abf1: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xad;
    *(uint8_t*)0x7fff001fed6d = 0xf6;
    *(uint8_t*)0x7fff001fed6c = 0x1e;
    *(uint8_t*)0x7fff001fed6b = 0x13;
    *(uint8_t*)0x7fff001fed6a = 0x28;
    *(uint8_t*)0x7fff001fed69 = 0x1e;
    *(uint64_t*)0x7fff001fed68 = v3456;

    // 0x141b5ac10: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5ac38: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5ac4d: mov dword ptr [rbp - 0xa4], r14d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141b5ac64: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf950aedf3eaca09a;

    // 0x141b5ac6a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3676;

    // 0x141b5ac76: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3689;

    // 0x141b5acc0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xb8;
    *(uint8_t*)0x7fff001fecce = 0x70;
    *(uint8_t*)0x7fff001feccd = 0xdf;
    *(uint8_t*)0x7fff001feccc = 0x12;
    *(uint8_t*)0x7fff001feccb = 0x80;
    *(uint8_t*)0x7fff001fecca = 0xd2;
    *(uint8_t*)0x7fff001fecc9 = 0xd7;
    *(uint64_t*)0x7fff001fecc8 = v3748;

    // 0x141b5acd1: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3339;

    // 0x141b5acd8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x76;
    *(uint8_t*)0x7fff001fecc6 = 0xb5;
    *(uint8_t*)0x7fff001fecc5 = 0x14;
    *(uint8_t*)0x7fff001fecc4 = 0x76;
    *(uint8_t*)0x7fff001fecc3 = 0x5a;
    *(uint8_t*)0x7fff001fecc2 = 0xf0;
    *(uint8_t*)0x7fff001fecc1 = 0xe5;
    *(uint64_t*)0x7fff001fecc0 = v3779;

    // 0x141b5ad08: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5ad19: mov word ptr [rcx + rax], r14w
    *(uint16_t*)0x7fff001fee28 = 0x0;

    // 0x141b5ad2f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xea;
    *(uint8_t*)0x7fff001fed02 = 0x2b;
    *(uint8_t*)0x7fff001fed01 = 0x5;
    *(uint64_t*)0x7fff001fed00 = v3898;

    // 0x141b5ad40: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3918;

    // 0x141b5ad54: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x141b5ae11: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t440;
    *(uint8_t*)0x7fff001fedc6 = t441;
    *(uint8_t*)0x7fff001fedc5 = t442;
    *(uint8_t*)0x7fff001fedc4 = t443;
    *(uint8_t*)0x7fff001fedc3 = t444;
    *(uint8_t*)0x7fff001fedc2 = t445;
    *(uint8_t*)0x7fff001fedc1 = t446;
    *(uint64_t*)0x7fff001fedc0 = v4115;

    // 0x141b5ae29: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4206;

    // 0x141b5ae74: cmp r14, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x141b5ae88: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t448;
    *(uint8_t*)0x7fff001fedce = t449;
    *(uint8_t*)0x7fff001fedcd = t450;
    *(uint8_t*)0x7fff001fedcc = t451;
    *(uint8_t*)0x7fff001fedcb = t452;
    *(uint8_t*)0x7fff001fedca = t453;
    *(uint8_t*)0x7fff001fedc9 = t454;
    *(uint64_t*)0x7fff001fedc8 = v3824;

    // 0x141b5aea7: and edx, eax
    *(bytes<0>*)<sym> = t455;

    // 0x141b5aedc: mov esi, r9d
    *(bytes<0>*)<sym> = t456;

    // 0x141b5aedf: xor esi, r11d
    *(bytes<0>*)<sym> = t457;

    // 0x141b5af3b: xor esi, 0xadff674
    *(bytes<0>*)<sym> = t458;

    // 0x141b5af4d: add r9d, 0x7d71bb05
    *(bytes<0>*)<sym> = t459;

    // 0x141b5af57: lea edx, [r9 + rax]
    *(bytes<0>*)<sym> = t460;

    // 0x141b5af5b: and r9d, eax
    *(bytes<0>*)<sym> = t461;

    // 0x141b5af5e: add r9d, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x141b5af63: sub edx, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x141b5af72: lea r9d, [rsi + 0x7d71bb05]
    *(bytes<0>*)<sym> = t464;

    // 0x141b5af7f: and r11d, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x141b5af82: and ebx, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x141b5af8a: shr r9d, 0x15
    *(bytes<0>*)<sym> = t467;

    // 0x141b5af95: cmp r10d, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x141b5af9f: shr r11d, 0x14
    *(bytes<0>*)<sym> = t469;

    // 0x141b5afa3: lea r9d, [rcx + r13]
    *(bytes<0>*)<sym> = t470;

    // 0x141b5afa7: lea r9d, [r11 + r9*2]
    *(bytes<0>*)<sym> = t471;

    // 0x141b5afb1: and edx, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x141b5afb4: cmp ebx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x141b5afbb: cmp ebx, r14d
    *(bytes<0>*)<sym> = t474;

    // 0x141b5afc1: add ecx, r13d
    *(bytes<0>*)<sym> = t475;

    // 0x141b5afc4: sub ecx, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x141b5afc7: shl ecx, 0x15
    *(bytes<0>*)<sym> = t477;

    // 0x141b5afca: or ecx, edx
    *(bytes<0>*)<sym> = t478;

    // 0x141b5afd0: mov dword ptr [r12 + rdx], ecx
    *(uint8_t*)0x7fff001fee2b = t479;
    *(uint8_t*)0x7fff001fee2a = t480;
    *(uint8_t*)0x7fff001fee29 = t481;
    *(uint32_t*)0x7fff001fee28 = v4800;

    // 0x141b5aff9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t482;
    *(uint8_t*)0x7fff001feda6 = t483;
    *(uint8_t*)0x7fff001feda5 = t484;
    *(uint8_t*)0x7fff001feda4 = t485;
    *(uint8_t*)0x7fff001feda3 = t486;
    *(uint8_t*)0x7fff001feda2 = t487;
    *(uint8_t*)0x7fff001feda1 = t488;
    *(uint64_t*)0x7fff001feda0 = v4383;

    // 0x141b5b00f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4873;

    // 0x141b5b019: mov ecx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x141b5b020: lea edx, [rax + 0x11]
    *(bytes<0>*)<sym> = t490;

    // 0x141b5b02b: mov ecx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x141b5b035: cmp sil, 0x11
    *(bytes<0>*)<sym> = t491;

    // 0x141b5b03f: cmp sil, dl
    *(bytes<0>*)<sym> = t492;

    // 0x141b5b049: mov ebx, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x141b5b0c9: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xe7;
    *(uint8_t*)0x7fff001fed26 = 0x4d;
    *(uint8_t*)0x7fff001fed25 = 0x7;
    *(uint8_t*)0x7fff001fed24 = 0x7e;
    *(uint8_t*)0x7fff001fed23 = 0x62;
    *(uint8_t*)0x7fff001fed22 = 0x78;
    *(uint8_t*)0x7fff001fed21 = 0x5;
    *(uint64_t*)0x7fff001fed20 = v5139;

    // 0x141b5b13f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0xfb;
    *(uint64_t*)0x7fff001fed30 = v5265;

    // 0x141b5b179: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t494;
    *(uint8_t*)0x7fff001fee2f = t494;

    // 0x141b5b189: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x6e;
    *(uint8_t*)0x7fff001fedb6 = 0x54;
    *(uint8_t*)0x7fff001fedb5 = 0x64;
    *(uint8_t*)0x7fff001fedb4 = 0x53;
    *(uint8_t*)0x7fff001fedb3 = 0x9;
    *(uint8_t*)0x7fff001fedb2 = 0xd6;
    *(uint8_t*)0x7fff001fedb1 = 0x99;
    *(uint64_t*)0x7fff001fedb0 = v5353;

    // 0x141b5b1b0: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x60;
    *(uint8_t*)0x7fff001fed1e = 0x28;
    *(uint8_t*)0x7fff001fed1d = 0x3b;
    *(uint8_t*)0x7fff001fed1c = 0x32;
    *(uint8_t*)0x7fff001fed1b = 0x38;
    *(uint8_t*)0x7fff001fed1a = 0x7d;
    *(uint8_t*)0x7fff001fed19 = 0x62;
    *(uint64_t*)0x7fff001fed18 = v5402;

    // 0x141b5b1bd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5420;

    // 0x141b5b20c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x38f530d62f67f4c0;

    // 0x141b5b212: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5526;

    // 0x141b5b220: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5539;

    // 0x141b5b265: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x6f;
    *(uint8_t*)0x7fff001fed3e = 0xb1;
    *(uint8_t*)0x7fff001fed3d = 0x54;
    *(uint8_t*)0x7fff001fed3c = 0xa;
    *(uint8_t*)0x7fff001fed3b = 0xfd;
    *(uint8_t*)0x7fff001fed3a = 0xb6;
    *(uint8_t*)0x7fff001fed39 = 0x8c;
    *(uint64_t*)0x7fff001fed38 = v5621;

    // 0x141b5b272: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5639;

    // 0x141b5b2ae: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t495;
    *(uint8_t*)0x7fff001fedf6 = t496;
    *(uint8_t*)0x7fff001fedf5 = t497;
    *(uint8_t*)0x7fff001fedf4 = t498;
    *(uint8_t*)0x7fff001fedf3 = t499;
    *(uint8_t*)0x7fff001fedf2 = t500;
    *(uint8_t*)0x7fff001fedf1 = t501;
    *(uint64_t*)0x7fff001fedf0 = v5705;

    // 0x141b5b391: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5977;

    // 0x141b5b3cd: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6052;

    // 0x141b5b3e2: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x94;
    *(uint8_t*)0x7fff001fedbe = 0x57;
    *(uint8_t*)0x7fff001fedbd = 0xe0;
    *(uint8_t*)0x7fff001fedbc = 0xdb;
    *(uint8_t*)0x7fff001fedbb = 0xa0;
    *(uint8_t*)0x7fff001fedba = 0xbf;
    *(uint8_t*)0x7fff001fedb9 = 0x22;
    *(uint64_t*)0x7fff001fedb8 = v6090;

    // 0x141b5b3ea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t502;
    *(uint8_t*)0x7fff001fedd6 = t503;
    *(uint8_t*)0x7fff001fedd5 = t504;
    *(uint8_t*)0x7fff001fedd4 = t505;
    *(uint8_t*)0x7fff001fedd3 = t506;
    *(uint8_t*)0x7fff001fedd2 = t507;
    *(uint8_t*)0x7fff001fedd1 = t508;
    *(uint64_t*)0x7fff001fedd0 = v6109;

    // 0x141b5b50a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6442;

    // 0x141b5b551: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xc2;
    *(uint8_t*)0x7fff001fed16 = 0xbe;
    *(uint8_t*)0x7fff001fed15 = 0xa3;
    *(uint8_t*)0x7fff001fed14 = 0xe4;
    *(uint8_t*)0x7fff001fed13 = 0x48;
    *(uint8_t*)0x7fff001fed12 = 0x75;
    *(uint8_t*)0x7fff001fed11 = 0x1b;
    *(uint64_t*)0x7fff001fed10 = v6535;

    // 0x141b5b5c6: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6599;

    // 0x141b5b604: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
    *(uint64_t*)0x7fff001fee20 = v6783;

    // 0x141b5b63a: and edi, 0x55730e2
    *(bytes<0>*)<sym> = t516;

    // 0x141b5b640: sub eax, edi
    *(bytes<0>*)<sym> = t517;

    // 0x141b5b655: cmp rdx, rsi
    *(bytes<0>*)<sym> = t518;

    // 0x141b5b658: adc eax, 0
    *(bytes<0>*)<sym> = t519;

    // 0x141b5b663: cmp rcx, r8
    *(bytes<0>*)<sym> = t520;

    // 0x141b5b66a: cmp rdx, rdi
    *(bytes<0>*)<sym> = t521;

    // 0x141b5b66d: sbb eax, 0
    *(bytes<0>*)<sym> = t522;

    // 0x141b5b670: lea edx, [rax + 0x2ab9871]
    *(bytes<0>*)<sym> = t523;

    // 0x141b5b676: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t524;
    *(uint8_t*)0x7fff001fedd6 = t525;
    *(uint8_t*)0x7fff001fedd5 = t526;
    *(uint8_t*)0x7fff001fedd4 = t527;
    *(uint8_t*)0x7fff001fedd3 = t528;
    *(uint8_t*)0x7fff001fedd2 = t529;
    *(uint8_t*)0x7fff001fedd1 = t530;
    *(uint64_t*)0x7fff001fedd0 = v6954;

    // 0x141b5b67a: add eax, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141b5b67c: or edx, 0x1ffffff
    *(bytes<0>*)<sym> = t532;

    // 0x141b5b682: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t533;
    *(uint8_t*)0x7fff001fee0e = t534;
    *(uint8_t*)0x7fff001fee0d = t535;
    *(uint8_t*)0x7fff001fee0c = t536;
    *(uint8_t*)0x7fff001fee0b = t537;
    *(uint8_t*)0x7fff001fee0a = t538;
    *(uint8_t*)0x7fff001fee09 = t539;
    *(uint64_t*)0x7fff001fee08 = v6874;

    // 0x141b5b686: cmp rcx, rdi
    *(bytes<0>*)<sym> = t540;

    // 0x141b5b689: sbb eax, edx
    *(bytes<0>*)<sym> = t541;

    // 0x141b5b69c: add eax, 0x4ab9870
    *(bytes<0>*)<sym> = t542;

    // 0x141b5b6d7: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v7079;

    // 0x141b5b71e: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7188;

    // 0x141b5b743: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t543;
    *(uint8_t*)0x7fff001fedae = t544;
    *(uint8_t*)0x7fff001fedad = t545;
    *(uint8_t*)0x7fff001fedac = t546;
    *(uint8_t*)0x7fff001fedab = t547;
    *(uint8_t*)0x7fff001fedaa = t548;
    *(uint8_t*)0x7fff001feda9 = t549;
    *(uint64_t*)0x7fff001feda8 = v7248;

    // 0x141b5b7a6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7357;

    // 0x141b5b7ad: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7177;

    // 0x141b5b7c3: and edx, 0x46147e
    *(bytes<0>*)<sym> = t550;

    // 0x141b5b7cb: cmp rsi, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x141b5b7d2: or edi, edx
    *(bytes<0>*)<sym> = t552;

    // 0x141b5b7d4: cmp rcx, rax
    *(bytes<0>*)<sym> = t553;

    // 0x141b5b7d7: adc r12d, 0
    *(bytes<0>*)<sym> = t554;

    // 0x141b5b7f3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v7462;

    // 0x141b5b7f7: sub r12d, edi
    *(bytes<0>*)<sym> = t555;

    // 0x141b5b7fa: add r12d, 0x230a3f
    *(bytes<0>*)<sym> = t556;

    // 0x141b5b898: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7527;

    // 0x141b5ba67: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t557;
    *(uint8_t*)0x7fff001fed96 = t558;
    *(uint8_t*)0x7fff001fed95 = t559;
    *(uint8_t*)0x7fff001fed94 = t560;
    *(uint8_t*)0x7fff001fed93 = t561;
    *(uint8_t*)0x7fff001fed92 = t562;
    *(uint8_t*)0x7fff001fed91 = t563;
    *(uint64_t*)0x7fff001fed90 = v8164;

    // 0x141b5bb03: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5bb0c: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5bb1a: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v8396;

    // 0x141b5bb24: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v8409;

    // 0x141b5bb28: mov qword ptr [rcx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
    *(uint64_t*)0x7fff001fee70 = v7533;

    // 0x141b5bb2c: mov qword ptr [rcx + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t585;
    *(uint8_t*)0x7fff001fee96 = t586;
    *(uint8_t*)0x7fff001fee95 = t587;
    *(uint8_t*)0x7fff001fee94 = t588;
    *(uint8_t*)0x7fff001fee93 = t589;
    *(uint8_t*)0x7fff001fee92 = t590;
    *(uint8_t*)0x7fff001fee91 = t591;
    *(uint64_t*)0x7fff001fee90 = v7637;

    // 0x141b5bb30: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t592;
    *(uint8_t*)0x7fff001feece = t593;
    *(uint8_t*)0x7fff001feecd = t594;
    *(uint8_t*)0x7fff001feecc = t595;
    *(uint8_t*)0x7fff001feecb = t596;
    *(uint8_t*)0x7fff001feeca = t597;
    *(uint8_t*)0x7fff001feec9 = t598;
    *(uint64_t*)0x7fff001feec8 = v7668;

    // 0x141b5bb37: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t599;
    *(uint8_t*)0x7fff001fef2e = t600;
    *(uint8_t*)0x7fff001fef2d = t601;
    *(uint8_t*)0x7fff001fef2c = t602;
    *(uint8_t*)0x7fff001fef2b = t603;
    *(uint8_t*)0x7fff001fef2a = t604;
    *(uint8_t*)0x7fff001fef29 = t605;
    *(uint64_t*)0x7fff001fef28 = v7711;

    // 0x141b5bb3e: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t606;
    *(uint8_t*)0x7fff001fef36 = t607;
    *(uint8_t*)0x7fff001fef35 = t608;
    *(uint8_t*)0x7fff001fef34 = t609;
    *(uint8_t*)0x7fff001fef33 = t610;
    *(uint8_t*)0x7fff001fef32 = t611;
    *(uint8_t*)0x7fff001fef31 = t612;
    *(uint64_t*)0x7fff001fef30 = v8031;

    // 0x141b5bb45: mov qword ptr [rcx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t613;
    *(uint8_t*)0x7fff001fef66 = t614;
    *(uint8_t*)0x7fff001fef65 = t615;
    *(uint8_t*)0x7fff001fef64 = t616;
    *(uint8_t*)0x7fff001fef63 = t617;
    *(uint8_t*)0x7fff001fef62 = t618;
    *(uint8_t*)0x7fff001fef61 = t619;
    *(uint64_t*)0x7fff001fef60 = v8051;

    // 0x141b5bb53: mov qword ptr [rcx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t620;
    *(uint8_t*)0x7fff001fef96 = t621;
    *(uint8_t*)0x7fff001fef95 = t622;
    *(uint8_t*)0x7fff001fef94 = t623;
    *(uint8_t*)0x7fff001fef93 = t624;
    *(uint8_t*)0x7fff001fef92 = t625;
    *(uint8_t*)0x7fff001fef91 = t626;
    *(uint64_t*)0x7fff001fef90 = v8488;

    // 0x141b5bb8c: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x99;
    *(uint8_t*)0x7fff001fef9e = 0x5e;
    *(uint8_t*)0x7fff001fef9d = 0xc9;
    *(uint8_t*)0x7fff001fef9c = 0x3b;
    *(uint8_t*)0x7fff001fef9b = 0xe2;
    *(uint8_t*)0x7fff001fef9a = 0xf7;
    *(uint8_t*)0x7fff001fef99 = 0x25;
    *(uint64_t*)0x7fff001fef98 = v8566;

    // 0x141b5bc6c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t627;
    *(uint8_t*)0x7fff001fefb6 = t628;
    *(uint8_t*)0x7fff001fefb5 = t629;
    *(uint8_t*)0x7fff001fefb4 = t630;
    *(uint8_t*)0x7fff001fefb3 = t631;
    *(uint8_t*)0x7fff001fefb2 = t632;
    *(uint8_t*)0x7fff001fefb1 = t633;
    *(uint64_t*)0x7fff001fefb0 = v8863;

    // 0x141b5bcd9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8980;

    // 0x1403e6901: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1403e6906;

    // 0x1403e690e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1403e6912;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t634;
    *(uint8_t*)0x7fff001feff6 = t635;
    *(uint8_t*)0x7fff001feff5 = t636;
    *(uint8_t*)0x7fff001feff4 = t637;
    *(uint8_t*)0x7fff001feff3 = t638;
    *(uint8_t*)0x7fff001feff2 = t639;
    *(uint8_t*)0x7fff001feff1 = t640;
    *(uint64_t*)0x7fff001feff0 = v9187;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v9195;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x99;
    *(uint8_t*)0x7fff001fefe6 = 0x5e;
    *(uint8_t*)0x7fff001fefe5 = 0xc9;
    *(uint8_t*)0x7fff001fefe4 = 0x3b;
    *(uint8_t*)0x7fff001fefe3 = 0xe2;
    *(uint8_t*)0x7fff001fefe2 = 0xf7;
    *(uint8_t*)0x7fff001fefe1 = 0x25;
    *(uint64_t*)0x7fff001fefe0 = v9227;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t648;
    *(uint8_t*)0x7fff001fefde = t649;
    *(uint8_t*)0x7fff001fefdd = t650;
    *(uint8_t*)0x7fff001fefdc = t651;
    *(uint8_t*)0x7fff001fefdb = t652;
    *(uint8_t*)0x7fff001fefda = t653;
    *(uint8_t*)0x7fff001fefd9 = t654;
    *(uint64_t*)0x7fff001fefd8 = v9225;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0b7 = t655;
    *(uint8_t*)0x7fff001ff0b6 = t656;
    *(uint8_t*)0x7fff001ff0b5 = t657;
    *(uint8_t*)0x7fff001ff0b4 = t658;
    *(uint8_t*)0x7fff001ff0b3 = t659;
    *(uint8_t*)0x7fff001ff0b2 = t660;
    *(uint8_t*)0x7fff001ff0b1 = t661;
    *(uint64_t*)0x7fff001ff0b0 = v9231;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x82d64af29ae07098: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t662;
    *(uint8_t*)0x82d64af29ae07098 = t662;

    // 0x82d64af29ae0709a: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t663;
    *(uint8_t*)0x82d64af29ae07098 = t663;

    // 0x82d64af29ae0709c: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t664;
    *(uint8_t*)0x82d64af29ae07098 = t664;

    // 0x82d64af29ae0709e: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t665;
    *(uint8_t*)0x82d64af29ae07098 = t665;

    // 0x82d64af29ae070a0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t666;
    *(uint8_t*)0x82d64af29ae07098 = t666;

    // 0x82d64af29ae070a2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t667;
    *(uint8_t*)0x82d64af29ae07098 = t667;

    // 0x82d64af29ae070a4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t668;
    *(uint8_t*)0x82d64af29ae07098 = t668;

    // 0x82d64af29ae070a6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t669;
    *(uint8_t*)0x82d64af29ae07098 = t669;

    // 0x82d64af29ae070a8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t670;
    *(uint8_t*)0x82d64af29ae07098 = t670;

    // 0x82d64af29ae070aa: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t671;
    *(uint8_t*)0x82d64af29ae07098 = t671;

    // 0x82d64af29ae070ac: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t672;
    *(uint8_t*)0x82d64af29ae07098 = t672;

    // 0x82d64af29ae070ae: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t673;
    *(uint8_t*)0x82d64af29ae07098 = t673;

    // 0x82d64af29ae070b0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t674;
    *(uint8_t*)0x82d64af29ae07098 = t674;

    // 0x82d64af29ae070b2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t675;
    *(uint8_t*)0x82d64af29ae07098 = t675;

    // 0x82d64af29ae070b4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t676;
    *(uint8_t*)0x82d64af29ae07098 = t676;

    // 0x82d64af29ae070b6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t677;
    *(uint8_t*)0x82d64af29ae07098 = t677;

    // 0x82d64af29ae070b8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t678;
    *(uint8_t*)0x82d64af29ae07098 = t678;

    // 0x82d64af29ae070ba: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t679;
    *(uint8_t*)0x82d64af29ae07098 = t679;

    // 0x82d64af29ae070bc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t680;
    *(uint8_t*)0x82d64af29ae07098 = t680;

    // 0x82d64af29ae070be: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t681;
    *(uint8_t*)0x82d64af29ae07098 = t681;

    // 0x82d64af29ae070c0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t682;
    *(uint8_t*)0x82d64af29ae07098 = t682;

    // 0x82d64af29ae070c2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t683;
    *(uint8_t*)0x82d64af29ae07098 = t683;

    // 0x82d64af29ae070c4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t684;
    *(uint8_t*)0x82d64af29ae07098 = t684;

    // 0x82d64af29ae070c6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t685;
    *(uint8_t*)0x82d64af29ae07098 = t685;

    // 0x82d64af29ae070c8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t686;
    *(uint8_t*)0x82d64af29ae07098 = t686;

    // 0x82d64af29ae070ca: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t687;
    *(uint8_t*)0x82d64af29ae07098 = t687;

    // 0x82d64af29ae070cc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t688;
    *(uint8_t*)0x82d64af29ae07098 = t688;

    // 0x82d64af29ae070ce: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t689;
    *(uint8_t*)0x82d64af29ae07098 = t689;

    // 0x82d64af29ae070d0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t690;
    *(uint8_t*)0x82d64af29ae07098 = t690;

    // 0x82d64af29ae070d2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t691;
    *(uint8_t*)0x82d64af29ae07098 = t691;

    // 0x82d64af29ae070d4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t692;
    *(uint8_t*)0x82d64af29ae07098 = t692;

    // 0x82d64af29ae070d6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t693;
    *(uint8_t*)0x82d64af29ae07098 = t693;

    // 0x82d64af29ae070d8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t694;
    *(uint8_t*)0x82d64af29ae07098 = t694;

    // 0x82d64af29ae070da: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t695;
    *(uint8_t*)0x82d64af29ae07098 = t695;

    // 0x82d64af29ae070dc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t696;
    *(uint8_t*)0x82d64af29ae07098 = t696;

    // 0x82d64af29ae070de: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t697;
    *(uint8_t*)0x82d64af29ae07098 = t697;

    // 0x82d64af29ae070e0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t698;
    *(uint8_t*)0x82d64af29ae07098 = t698;

    // 0x82d64af29ae070e2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t699;
    *(uint8_t*)0x82d64af29ae07098 = t699;

    // 0x82d64af29ae070e4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t700;
    *(uint8_t*)0x82d64af29ae07098 = t700;

    // 0x82d64af29ae070e6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t701;
    *(uint8_t*)0x82d64af29ae07098 = t701;

    // 0x82d64af29ae070e8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t702;
    *(uint8_t*)0x82d64af29ae07098 = t702;

    // 0x82d64af29ae070ea: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t703;
    *(uint8_t*)0x82d64af29ae07098 = t703;

    // 0x82d64af29ae070ec: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t704;
    *(uint8_t*)0x82d64af29ae07098 = t704;
```
