# Devirtualized pseudocode — chain driver_14048d4da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d4da` |
| seed | `0x8064a0ed871ae602` |
| insns_emulated | `4000` |
| expected_insns | `998` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 918 |
| raw mem_writes | 7206 |
| stmts after lifting | 8124 |
| constant-only writes before fold | 7189 |
| constant-only writes after fold  | 7189 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6431 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff030
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16fa
```

## CSE common sub-expressions

```
    t1 = (v2957 + v2949)
    t2 = (v2949 + v2051)
    t3 = (v3222 - v3146)
    t4 = (v3224 + v3204)
    t5 = (v3240 + v3232)
    t6 = (v2869 - v3146)
    t7 = (v3832 * v3133)
    t8 = -(v3849)
    t9 = (v3851 & v3808)
   t10 = -(v3834)
   t11 = (v3834 >> 0x27)
   t12 = zext<?>(v3898)
   t13 = zext<?>(v3907)
   t14 = (v3868 & v3808)
   t15 = zext<?>(v3931)
   t16 = (v3932 << 0x27)
   t17 = (v3940 | v3916)
   t18 = (v3956 ^ v3954)
   t19 = (v3958 * v3954)
   t20 = (v3969 >> 0x3c)
   t21 = (v3978 >> 0x20)
   t22 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
   t23 = (v3996 ^ v3994)
   t24 = (v3998 * v3994)
   t25 = (v4009 >> 0x3c)
   t26 = (v4018 >> 0x20)
   t27 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t28 = (v3987 ^ v3965)
   t29 = (v4034 * v3954)
   t30 = (v4027 ^ v4005)
   t31 = (v4045 * v3994)
   t32 = (v4041 ^ v4052)
   t33 = (v4094 ^ v4092)
   t34 = (v4096 * v4092)
   t35 = (v4107 >> 0x3c)
   t36 = (v4116 >> 0x20)
   t37 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t38 = (v4132 + v4084)
   t39 = (v4125 ^ v4103)
   t40 = (v4142 * v4092)
   t41 = (v4155 ^ v4153)
   t42 = (v4157 * v4153)
   t43 = (v4168 >> 0x3c)
   t44 = (v4177 >> 0x20)
   t45 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t46 = (v4186 ^ v4164)
   t47 = (v4193 * v4153)
   t48 = (v4200 ^ v4149)
   t49 = (v4213 ^ v4211)
   t50 = (v4228 * v4211)
   t51 = (v4239 >> 0x3c)
   t52 = (v4248 >> 0x20)
   t53 = (v4250 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
   t54 = (v4264 ^ v4204)
   t55 = (v4257 ^ v4235)
   t56 = (v4286 * v4211)
   t57 = (v4293 ^ v4149)
   t58 = (v4304 ^ v4297)
   t59 = concat(0x0, ((v4318 == 1) ? 0x1 : 0x0))
   t60 = (v4331 ^ v4329)
   t61 = (v4333 * v4329)
   t62 = (v4344 >> 0x3c)
   t63 = (v4353 >> 0x20)
   t64 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t65 = (v4362 ^ v4340)
   t66 = (v4369 * v4329)
   t67 = (v4376 ^ v4149)
   t68 = (v4387 ^ v4380)
   t69 = (v4313 | v4389)
   t70 = (v4407 | v4273)
   t71 = concat(extract<63:8>(v4149), ((v4419 == 0) ? 0x1 : 0x0))
   t72 = (v4425 ^ v4423)
   t73 = (v4427 * v4423)
   t74 = (v4438 >> 0x3c)
   t75 = (v4447 >> 0x20)
   t76 = (v4449 >> (zext<64>(extract<7:0>(v4440)) & 0x3f))
   t77 = (v4456 ^ v4434)
   t78 = (v4463 * v4423)
   t79 = (v4470 ^ v4052)
   t80 = concat(0x0, ((v4514 == 0) ? 0x1 : 0x0))
   t81 = concat(0x0, ((v4514 == 1) ? 0x1 : 0x0))
   t82 = (v4533 ^ v4531)
   t83 = (v4535 * v4531)
   t84 = (v4546 >> 0x3c)
   t85 = (v4555 >> 0x20)
   t86 = (v4557 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t87 = (v4564 ^ v4542)
   t88 = (v4571 * v4531)
   t89 = (v4578 ^ v4052)
   t90 = concat(0x0, ((v4613 == 0) ? 0x1 : 0x0))
   t91 = concat(0x0, ((v4613 == 1) ? 0x1 : 0x0))
   t92 = (v3947 ^ v4630)
   t93 = (v4632 * v4630)
   t94 = (v4643 >> 0x3c)
   t95 = (v4652 >> 0x20)
   t96 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t97 = (v4661 ^ v4639)
   t98 = (v4668 * v4630)
   t99 = (v4675 ^ v4052)
  t100 = concat(0x0, ((v4708 == 0) ? 0x1 : 0x0))
  t101 = concat(0x0, ((v4708 == 1) ? 0x1 : 0x0))
  t102 = (v4756 ^ v4752)
  t103 = (v4758 * v4752)
  t104 = (v4769 >> 0x3c)
  t105 = (v4778 >> 0x20)
  t106 = (v4780 >> (zext<64>(extract<7:0>(v4771)) & 0x3f))
  t107 = (v4787 ^ v4765)
  t108 = (v4806 * v4752)
  t109 = (v4819 ^ v4817)
  t110 = (v4821 * v4817)
  t111 = (v4832 >> 0x3c)
  t112 = (v4841 >> 0x20)
  t113 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
  t114 = (v4850 ^ v4828)
  t115 = (v4857 * v4817)
  t116 = (v4813 ^ v4864)
  t117 = concat(0x0, ((v4934 == 1) ? 0x1 : 0x0))
  t118 = (v4944 ^ v4942)
  t119 = (v4946 * v4942)
  t120 = (v4957 >> 0x3c)
  t121 = (v4966 >> 0x20)
  t122 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
  t123 = (v4975 ^ v4953)
  t124 = (v4982 * v4942)
  t125 = (v4989 ^ v4864)
  t126 = concat(extract<63:8>(v4492), ((v5008 == 1) ? 0x1 : 0x0))
  t127 = (v5018 ^ v5016)
  t128 = (v5020 * v5016)
  t129 = (v5031 >> 0x3c)
  t130 = (v5040 >> 0x20)
  t131 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
  t132 = (v5049 ^ v5027)
  t133 = (v5056 * v5016)
  t134 = (v5063 ^ v4864)
  t135 = concat(extract<63:8>(v4380), ((v5082 == 1) ? 0x1 : 0x0))
  t136 = (v5092 ^ v5090)
  t137 = (v5094 * v5090)
  t138 = (v5105 >> 0x3c)
  t139 = (v5114 >> 0x20)
  t140 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t141 = (v5123 ^ v5101)
  t142 = (v5130 * v5090)
  t143 = (v5137 ^ v4864)
  t144 = (v5188 + v5180)
  t145 = zext<?>(v5198)
  t146 = concat(extract<63:8>(v5199), (((v5008 == 1) ? 0x1 : 0x0) & ((v4934 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v5199), ((((v5008 == 1) ? 0x1 : 0x0) & ((v4934 == 1) ? 0x1 : 0x0)) & ((v5082 == 1) ? 0x1 : 0x0)))
  t148 = zext<?>(v5216)
  t149 = concat(extract<63:8>(v4754), 0x0)
  t150 = (v5820 - v5818)
  t151 = (v5822 - v5811)
  t152 = (v5840 + v5838)
  t153 = (v5966 & v5962)
  t154 = (v5968 + v5968)
  t155 = (v5964 + v5962)
  t156 = (v5983 - v5975)
  t157 = (v5987 & v5997)
  t158 = (v5989 & v5997)
  t159 = (v6013 - v6015)
  t160 = (v6070 - v6063)
  t161 = (v6122 >> 0x27)
  t162 = (v6131 >> 0x26)
  t163 = zext<?>(v6140)
  t164 = concat(0x0, (((~(v6157) & ~(v6161)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v6165)
  t166 = zext<?>(v6181)
  t167 = zext<?>(v6190)
  t168 = zext<?>(v6199)
  t169 = (v6200 << 0x27)
  t170 = (v6208 | v6006)
  t171 = (v6222 * v6215)
  t172 = (v6228 * v6215)
  t173 = (v6230 + v5985)
  t174 = (v6292 + v6224)
  t175 = concat(0x67ade5008c2d23, ((v4934 == 1) ? 0x1 : 0x0))
  t176 = concat(0x67ade5008c2d23, (((v4934 == 1) ? 0x1 : 0x0) & ((v5082 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x67ade5008c2d23, ((((v4934 == 1) ? 0x1 : 0x0) & ((v5082 == 1) ? 0x1 : 0x0)) & ((v5008 == 1) ? 0x1 : 0x0)))
  t178 = zext<?>(v6382)
  t179 = zext<?>(v6410)
  t180 = (v6635 - v6063)
  t181 = (v6719 * v6721)
  t182 = (v6727 * v6721)
  t183 = (v6721 - v6733)
  t184 = (v6723 - v6751)
  t185 = (v6783 - v6751)
  t186 = (v6869 - v6867)
  t187 = (v6871 + v6879)
  t188 = (v6895 - v6867)
  t189 = (v6903 + v6879)
  t190 = concat(0x0, ((v7018 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7174)
  t192 = zext<?>(v7177)
  t193 = zext<?>(v7185)
  t194 = zext<?>(v7193)
  t195 = zext<?>(v7196)
  t196 = zext<?>(v7204)
  t197 = zext<?>(v7207)
  t198 = zext<?>(v7215)
  t199 = zext<?>(v7223)
  t200 = (v7238 * v7231)
  t201 = (v7246 * v7244)
  t202 = extract<127:64>((zext<?>(v7246) * 0xb7d7f78d77195120))
  t203 = (v7249 + v7240)
  t204 = (v7248 + v7261)
  t205 = ((v7271 + v7253) + zext<?>(v7265))
  t206 = (v7338 - v7336)
  t207 = (v7397 - v7389)
  t208 = (v7407 + v7399)
  t209 = (v7624 + v5141)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v2959)
  t295 = extract<55:48>(v2959)
  t296 = extract<47:40>(v2959)
  t297 = extract<39:32>(v2959)
  t298 = extract<31:24>(v2959)
  t299 = extract<23:16>(v2959)
  t300 = extract<15:8>(v2959)
  t301 = extract<63:56>(v2989)
  t302 = extract<55:48>(v2989)
  t303 = extract<47:40>(v2989)
  t304 = extract<39:32>(v2989)
  t305 = extract<31:24>(v2989)
  t306 = extract<23:16>(v2989)
  t307 = extract<15:8>(v2989)
  t308 = extract<63:56>(v3029)
  t309 = extract<55:48>(v3029)
  t310 = extract<47:40>(v3029)
  t311 = extract<39:32>(v3029)
  t312 = extract<31:24>(v3029)
  t313 = extract<23:16>(v3029)
  t314 = extract<15:8>(v3029)
  t315 = extract<63:56>(v3042)
  t316 = extract<55:48>(v3042)
  t317 = extract<47:40>(v3042)
  t318 = extract<39:32>(v3042)
  t319 = extract<31:24>(v3042)
  t320 = extract<23:16>(v3042)
  t321 = extract<15:8>(v3042)
  t322 = extract<63:56>(v3068)
  t323 = extract<55:48>(v3068)
  t324 = extract<47:40>(v3068)
  t325 = extract<39:32>(v3068)
  t326 = extract<31:24>(v3068)
  t327 = extract<23:16>(v3068)
  t328 = extract<15:8>(v3068)
  t329 = extract<63:56>(v3133)
  t330 = extract<55:48>(v3133)
  t331 = extract<47:40>(v3133)
  t332 = extract<39:32>(v3133)
  t333 = extract<31:24>(v3133)
  t334 = extract<23:16>(v3133)
  t335 = extract<15:8>(v3133)
  t336 = extract<63:56>(v3148)
  t337 = extract<55:48>(v3148)
  t338 = extract<47:40>(v3148)
  t339 = extract<39:32>(v3148)
  t340 = extract<31:24>(v3148)
  t341 = extract<23:16>(v3148)
  t342 = extract<15:8>(v3148)
  t343 = extract<63:56>(v3146)
  t344 = extract<55:48>(v3146)
  t345 = extract<47:40>(v3146)
  t346 = extract<39:32>(v3146)
  t347 = extract<31:24>(v3146)
  t348 = extract<23:16>(v3146)
  t349 = extract<15:8>(v3146)
  t350 = extract<63:56>(v3834)
  t351 = extract<55:48>(v3834)
  t352 = extract<47:40>(v3834)
  t353 = extract<39:32>(v3834)
  t354 = extract<31:24>(v3834)
  t355 = extract<23:16>(v3834)
  t356 = extract<15:8>(v3834)
  t357 = (v3859 - 0x1)
  t358 = (0xffffffff + zext<?>(v3892))
  t359 = (v3898 - extract<31:0>(v3883))
  t360 = (v3907 + zext<?>(v3925))
  t361 = extract<63:56>(v4064)
  t362 = extract<55:48>(v4064)
  t363 = extract<47:40>(v4064)
  t364 = extract<39:32>(v4064)
  t365 = extract<31:24>(v4064)
  t366 = extract<23:16>(v4064)
  t367 = extract<15:8>(v4064)
  t368 = extract<63:56>(v3187)
  t369 = extract<55:48>(v3187)
  t370 = extract<47:40>(v3187)
  t371 = extract<39:32>(v3187)
  t372 = extract<31:24>(v3187)
  t373 = extract<23:16>(v3187)
  t374 = extract<15:8>(v3187)
  t375 = extract<63:56>(v4266)
  t376 = extract<55:48>(v4266)
  t377 = extract<47:40>(v4266)
  t378 = extract<39:32>(v4266)
  t379 = extract<31:24>(v4266)
  t380 = extract<23:16>(v4266)
  t381 = extract<15:8>(v4266)
  t382 = ((v4318 == 1) ? 0x1 : 0x0)
  t383 = extract<31:0>(v4320)
  t384 = extract<63:56>(v4389)
  t385 = extract<55:48>(v4389)
  t386 = extract<47:40>(v4389)
  t387 = extract<39:32>(v4389)
  t388 = extract<31:24>(v4389)
  t389 = extract<23:16>(v4389)
  t390 = extract<15:8>(v4389)
  t391 = (v4492 - v4499)
  t392 = ((v4514 == 0) ? 0x1 : 0x0)
  t393 = extract<31:0>(v4516)
  t394 = (v4591 - v4598)
  t395 = ((v4613 == 0) ? 0x1 : 0x0)
  t396 = extract<31:0>(v4615)
  t397 = ((v4613 == 1) ? 0x1 : 0x0)
  t398 = (v4679 - v4693)
  t399 = ((v4708 == 0) ? 0x1 : 0x0)
  t400 = extract<31:0>(v4710)
  t401 = ((v4708 == 1) ? 0x1 : 0x0)
  t402 = extract<31:0>(v4721)
  t403 = (v4919 - v4926)
  t404 = ((v4934 == 1) ? 0x1 : 0x0)
  t405 = (v4993 - v5000)
  t406 = ((v5008 == 1) ? 0x1 : 0x0)
  t407 = (v5067 - v5074)
  t408 = ((v5082 == 1) ? 0x1 : 0x0)
  t409 = extract<63:56>(v5141)
  t410 = extract<55:48>(v5141)
  t411 = extract<47:40>(v5141)
  t412 = extract<39:32>(v5141)
  t413 = extract<31:24>(v5141)
  t414 = extract<23:16>(v5141)
  t415 = extract<15:8>(v5141)
  t416 = extract<31:0>(v5010)
  t417 = ((((v5008 == 1) ? 0x1 : 0x0) & ((v4934 == 1) ? 0x1 : 0x0)) & ((v5082 == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v5215)
  t419 = extract<63:56>(v6042)
  t420 = extract<55:48>(v6042)
  t421 = extract<47:40>(v6042)
  t422 = extract<39:32>(v6042)
  t423 = extract<31:24>(v6042)
  t424 = extract<23:16>(v6042)
  t425 = extract<15:8>(v6042)
  t426 = (extract<31:0>(v6133) & 0x28ff18)
  t427 = (v6006 - v5999)
  t428 = (extract<31:0>(v6163) | v6140)
  t429 = (v5999 - v5962)
  t430 = (extract<31:0>(v6124) + zext<?>(v6175))
  t431 = (v6181 - v6165)
  t432 = (v6190 + 0x1147f8c)
  t433 = extract<63:56>(v6296)
  t434 = extract<55:48>(v6296)
  t435 = extract<47:40>(v6296)
  t436 = extract<39:32>(v6296)
  t437 = extract<31:24>(v6296)
  t438 = extract<23:16>(v6296)
  t439 = extract<15:8>(v6296)
  t440 = extract<31:0>(v6375)
  t441 = ((((v4934 == 1) ? 0x1 : 0x0) & ((v5082 == 1) ? 0x1 : 0x0)) & ((v5008 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v6409)
  t443 = extract<63:56>((v4389 | v7002))
  t444 = extract<55:48>((v4389 | v7002))
  t445 = extract<47:40>((v4389 | v7002))
  t446 = extract<39:32>((v4389 | v7002))
  t447 = extract<31:24>((v4389 | v7002))
  t448 = extract<23:16>((v4389 | v7002))
  t449 = extract<15:8>((v4389 | v7002))
  t450 = (v4389 | v7002)
  t451 = extract<63:56>(v7048)
  t452 = extract<55:48>(v7048)
  t453 = extract<47:40>(v7048)
  t454 = extract<39:32>(v7048)
  t455 = extract<31:24>(v7048)
  t456 = extract<23:16>(v7048)
  t457 = extract<15:8>(v7048)
  t458 = extract<63:56>(v7074)
  t459 = extract<55:48>(v7074)
  t460 = extract<47:40>(v7074)
  t461 = extract<39:32>(v7074)
  t462 = extract<31:24>(v7074)
  t463 = extract<23:16>(v7074)
  t464 = extract<15:8>(v7074)
  t465 = extract<63:56>(v6837)
  t466 = extract<55:48>(v6837)
  t467 = extract<47:40>(v6837)
  t468 = extract<39:32>(v6837)
  t469 = extract<31:24>(v6837)
  t470 = extract<23:16>(v6837)
  t471 = extract<15:8>(v6837)
  t472 = extract<63:56>(v6859)
  t473 = extract<55:48>(v6859)
  t474 = extract<47:40>(v6859)
  t475 = extract<39:32>(v6859)
  t476 = extract<31:24>(v6859)
  t477 = extract<23:16>(v6859)
  t478 = extract<15:8>(v6859)
  t479 = (v7174 & extract<31:0>(v7172))
  t480 = (v7177 | 0x1)
  t481 = (v7193 | v7185)
  t482 = (v7204 | extract<31:0>(v4516))
  t483 = (v7207 | v7196)
  t484 = (0x1 & v7215)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412eeed5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cafeb7: mov rbp, rsp
    rbp = v2770;

    // 0x140cafec1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140cafecc: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140caff0e: mov r8, rsi
    r8 = v2863;

    // 0x140caff11: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140caff20: mov rax, rcx
    rax = v2869;

    // 0x140caff26: mov rsi, rax
    rsi = v2873;

    // 0x140caff3d: mov r13, r8
    r13 = v2865;

    // 0x140caff43: add rdx, rdi
    rdx = v2907;

    // 0x140caff53: mov rdi, rsi
    rdi = v2925;

    // 0x140caff74: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x140caff79: add r9, r8
    r9 = t1;

    // 0x140caff87: add r8, qword ptr [r12 + 0xe8]
    r8 = t2;

    // 0x140caff99: mov rdi, rsi
    rdi = v3008;

    // 0x140caffa3: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140caffac: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140caffc1: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140caffcd: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140cafff4: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140cb0003: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x140cb0012: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x140cb001a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140cb0047: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x140cb006e: mov rsi, r10
    rsi = v2867;

    // 0x140cb0071: sub rsi, r8
    rsi = t3;

    // 0x140cb0074: add rsi, rdx
    rsi = t4;

    // 0x140cb0081: add rdx, rsi
    rdx = t5;

    // 0x140cb00a2: sub rcx, r8
    rcx = t6;

    // 0x140cb00a5: sub rcx, rdx
    rcx = v3284;

    // 0x140cb00a8: add rdx, r8
    rdx = v3146;

    // 0x140cb00af: mov rsi, rdi
    rsi = v3271;

    // 0x140cb00da: add rdx, rcx
    rdx = v3347;

    // 0x140cb00eb: mov rdi, r14
    rdi = v3314;

    // 0x140cb00ee: xor rdi, rdx
    rdi = v3374;

    // 0x140cb00f5: mov rcx, rdi
    rcx = v3385;

    // 0x140cb00fc: mov rax, rdi
    rax = v3385;

    // 0x140cb0113: mov r8, r14
    r8 = v3314;

    // 0x140cb0116: xor r8, rdi
    r8 = v3421;

    // 0x140cb011d: mov rcx, r8
    rcx = v3432;

    // 0x140cb0124: mov r9, r8
    r9 = v3432;

    // 0x140cb0139: mov r10, r9
    r10 = v3472;

    // 0x140cb0146: mov rdi, r14
    rdi = v3314;

    // 0x140cb0149: xor rdi, rdx
    rdi = v3478;

    // 0x140cb0150: mov rcx, rdi
    rcx = v3489;

    // 0x140cb0157: mov r8, rdi
    r8 = v3489;

    // 0x140cb0182: mov r8, r14
    r8 = v3314;

    // 0x140cb0185: xor r8, rdx
    r8 = v3545;

    // 0x140cb018c: mov rcx, r8
    rcx = v3556;

    // 0x140cb0193: mov r9, r8
    r9 = v3556;

    // 0x140cb01dd: mov r9, r14
    r9 = v3314;

    // 0x140cb01e0: xor r9, rdi
    r9 = v3656;

    // 0x140cb01e7: mov rcx, r9
    rcx = v3667;

    // 0x140cb01ee: mov r10, r9
    r10 = v3667;

    // 0x140cb0247: sub rax, r8
    rax = v3794;

    // 0x140cb0258: mov rdx, r14
    rdx = v3314;

    // 0x140cb0262: mov rcx, r14
    rcx = v3314;

    // 0x140cb0272: imul r10, rbx
    r10 = t7;

    // 0x140cb027d: mov rdi, r10
    rdi = v3834;

    // 0x140cb0280: neg rdi
    rdi = t8;

    // 0x140cb0283: and rdi, r11
    rdi = t9;

    // 0x140cb0286: mov r9, r14
    r9 = v3314;

    // 0x140cb0289: sub r9, r10
    r9 = t10;

    // 0x140cb0290: shr r10, 0x27
    r10 = t11;

    // 0x140cb0298: adc edx, -1
    rdx = t12;

    // 0x140cb029b: sub edx, r10d
    rdx = t13;

    // 0x140cb029e: and r9, r11
    r9 = t14;

    // 0x140cb02a4: adc edx, 0
    rdx = t15;

    // 0x140cb02a7: shl rdx, 0x27
    rdx = t16;

    // 0x140cb02ab: or rdx, r9
    rdx = t17;

    // 0x140cb02b8: mov r10, rdx
    r10 = v3947;

    // 0x140cb02bb: xor r10, r9
    r10 = t18;

    // 0x140cb02be: imul r10, r9
    r10 = t19;

    // 0x140cb02c2: mov rcx, r10
    rcx = v3965;

    // 0x140cb02c5: shr rcx, 0x3c
    rcx = t20;

    // 0x140cb02c9: mov r12, r10
    r12 = v3965;

    // 0x140cb02cc: shr r12, 0x20
    r12 = t21;

    // 0x140cb02d0: shr r12, cl
    r12 = t22;

    // 0x140cb02dd: mov r14, rdx
    r14 = v3947;

    // 0x140cb02e0: xor r14, r11
    r14 = t23;

    // 0x140cb02e3: imul r14, r11
    r14 = t24;

    // 0x140cb02e7: mov rcx, r14
    rcx = v4005;

    // 0x140cb02ea: shr rcx, 0x3c
    rcx = t25;

    // 0x140cb02ee: mov rdi, r14
    rdi = v4005;

    // 0x140cb02f1: shr rdi, 0x20
    rdi = t26;

    // 0x140cb02f5: shr rdi, cl
    rdi = t27;

    // 0x140cb02f8: xor r12, r10
    r12 = t28;

    // 0x140cb02fb: imul r12, r9
    r12 = t29;

    // 0x140cb02ff: xor rdi, r14
    rdi = t30;

    // 0x140cb0302: imul rdi, r11
    rdi = t31;

    // 0x140cb0306: add rax, r8
    rax = v3746;

    // 0x140cb0309: xor r12, rdi
    r12 = t32;

    // 0x140cb0313: mov r9, r12
    r9 = v4064;

    // 0x140cb0316: sub r9, rax
    r9 = v4082;

    // 0x140cb0323: mov r14, r15
    r14 = v3187;

    // 0x140cb0326: xor r14, r11
    r14 = t33;

    // 0x140cb0329: imul r14, r11
    r14 = t34;

    // 0x140cb032d: mov rcx, r14
    rcx = v4103;

    // 0x140cb0330: shr rcx, 0x3c
    rcx = t35;

    // 0x140cb0334: mov r8, r14
    r8 = v4103;

    // 0x140cb0337: shr r8, 0x20
    r8 = t36;

    // 0x140cb033b: shr r8, cl
    r8 = t37;

    // 0x140cb0348: add r10, r9
    r10 = t38;

    // 0x140cb034b: xor r8, r14
    r8 = t39;

    // 0x140cb034e: imul r8, r11
    r8 = t40;

    // 0x140cb035c: mov r14, r15
    r14 = v3187;

    // 0x140cb035f: xor r14, r11
    r14 = t41;

    // 0x140cb0362: imul r14, r11
    r14 = t42;

    // 0x140cb0366: mov rcx, r14
    rcx = v4164;

    // 0x140cb0369: shr rcx, 0x3c
    rcx = t43;

    // 0x140cb036d: mov r9, r14
    r9 = v4164;

    // 0x140cb0370: shr r9, 0x20
    r9 = t44;

    // 0x140cb0374: shr r9, cl
    r9 = t45;

    // 0x140cb0377: xor r9, r14
    r9 = t46;

    // 0x140cb037a: imul r9, r11
    r9 = t47;

    // 0x140cb037e: xor r9, r8
    r9 = t48;

    // 0x140cb038b: mov r14, r15
    r14 = v3187;

    // 0x140cb038e: mov r12, r15
    r12 = v3187;

    // 0x140cb0398: xor r14, r11
    r14 = t49;

    // 0x140cb039b: imul r14, r11
    r14 = t50;

    // 0x140cb039f: mov rcx, r14
    rcx = v4235;

    // 0x140cb03a2: shr rcx, 0x3c
    rcx = t51;

    // 0x140cb03a6: mov r15, r14
    r15 = v4235;

    // 0x140cb03a9: shr r15, 0x20
    r15 = t52;

    // 0x140cb03ad: shr r15, cl
    r15 = t53;

    // 0x140cb03ba: xor rcx, r9
    rcx = t54;

    // 0x140cb03bd: mov rbx, rcx
    rbx = v4266;

    // 0x140cb03c7: xor r15, r14
    r15 = t55;

    // 0x140cb03ca: imul r15, r11
    r15 = t56;

    // 0x140cb03ce: xor r15, r8
    r15 = t57;

    // 0x140cb03dd: xor r9, r15
    r9 = t58;

    // 0x140cb03e0: sete cl
    rcx = t59;

    // 0x140cb03f3: mov r14, r12
    r14 = v4215;

    // 0x140cb03f6: xor r14, r11
    r14 = t60;

    // 0x140cb03f9: imul r14, r11
    r14 = t61;

    // 0x140cb03fd: mov rcx, r14
    rcx = v4340;

    // 0x140cb0400: shr rcx, 0x3c
    rcx = t62;

    // 0x140cb0404: mov r15, r14
    r15 = v4340;

    // 0x140cb0407: shr r15, 0x20
    r15 = t63;

    // 0x140cb040b: shr r15, cl
    r15 = t64;

    // 0x140cb040e: xor r15, r14
    r15 = t65;

    // 0x140cb0411: imul r15, r11
    r15 = t66;

    // 0x140cb0415: xor r15, r8
    r15 = t67;

    // 0x140cb0422: xor rcx, r15
    rcx = t68;

    // 0x140cb042c: or r9, rcx
    r9 = t69;

    // 0x140cb042f: or r9, rbx
    r9 = t70;

    // 0x140cb0432: setne r8b
    r8 = t71;

    // 0x140cb0440: mov r11, rdx
    r11 = v3947;

    // 0x140cb0443: xor r11, r9
    r11 = t72;

    // 0x140cb0446: imul r11, r9
    r11 = t73;

    // 0x140cb044a: mov rcx, r11
    rcx = v4434;

    // 0x140cb044d: shr rcx, 0x3c
    rcx = t74;

    // 0x140cb0451: mov r14, r11
    r14 = v4434;

    // 0x140cb0454: shr r14, 0x20
    r14 = t75;

    // 0x140cb0458: shr r14, cl
    r14 = t76;

    // 0x140cb045b: xor r14, r11
    r14 = t77;

    // 0x140cb045e: imul r14, r9
    r14 = t78;

    // 0x140cb046c: xor r14, rdi
    r14 = t79;

    // 0x140cb047e: setne bl
    rbx = t80;

    // 0x140cb0487: sete bl
    rbx = t81;

    // 0x140cb0497: mov r9, rdx
    r9 = v3947;

    // 0x140cb049a: xor r9, r8
    r9 = t82;

    // 0x140cb049d: imul r9, r8
    r9 = t83;

    // 0x140cb04a1: mov rcx, r9
    rcx = v4542;

    // 0x140cb04a4: shr rcx, 0x3c
    rcx = t84;

    // 0x140cb04a8: mov r11, r9
    r11 = v4542;

    // 0x140cb04ab: shr r11, 0x20
    r11 = t85;

    // 0x140cb04af: shr r11, cl
    r11 = t86;

    // 0x140cb04b2: xor r11, r9
    r11 = t87;

    // 0x140cb04b5: imul r11, r8
    r11 = t88;

    // 0x140cb04bf: xor r11, rdi
    r11 = t89;

    // 0x140cb04d1: setne bl
    rbx = t90;

    // 0x140cb04da: sete bl
    rbx = t91;

    // 0x140cb04ea: xor rdx, r9
    rdx = t92;

    // 0x140cb04ed: imul rdx, r9
    rdx = t93;

    // 0x140cb04f1: mov rcx, rdx
    rcx = v4639;

    // 0x140cb04f4: shr rcx, 0x3c
    rcx = t94;

    // 0x140cb04f8: mov r11, rdx
    r11 = v4639;

    // 0x140cb04fb: shr r11, 0x20
    r11 = t95;

    // 0x140cb04ff: shr r11, cl
    r11 = t96;

    // 0x140cb0502: xor r11, rdx
    r11 = t97;

    // 0x140cb0505: imul r11, r9
    r11 = t98;

    // 0x140cb0509: xor r11, rdi
    r11 = t99;

    // 0x140cb051e: setne dl
    rdx = t100;

    // 0x140cb052c: sete dl
    rdx = t101;

    // 0x140cb053b: mov r9, rcx
    r9 = v4732;

    // 0x140cb054c: mov r12, qword ptr [rbp - 0x10]
    r12 = v3029;

    // 0x140cb0550: mov r8, r12
    r8 = v4754;

    // 0x140cb0553: xor r8, rdi
    r8 = t102;

    // 0x140cb0556: imul r8, rdi
    r8 = t103;

    // 0x140cb055a: mov rcx, r8
    rcx = v4765;

    // 0x140cb055d: shr rcx, 0x3c
    rcx = t104;

    // 0x140cb0561: mov rdx, r8
    rdx = v4765;

    // 0x140cb0564: shr rdx, 0x20
    rdx = t105;

    // 0x140cb0568: shr rdx, cl
    rdx = t106;

    // 0x140cb056f: add r10, rax
    r10 = v4056;

    // 0x140cb0572: xor rdx, r8
    rdx = t107;

    // 0x140cb0575: imul rdx, rdi
    rdx = t108;

    // 0x140cb0583: mov r8, r12
    r8 = v4754;

    // 0x140cb0586: xor r8, rdi
    r8 = t109;

    // 0x140cb0589: imul r8, rdi
    r8 = t110;

    // 0x140cb058d: mov rcx, r8
    rcx = v4828;

    // 0x140cb0590: shr rcx, 0x3c
    rcx = t111;

    // 0x140cb0594: mov rax, r8
    rax = v4828;

    // 0x140cb0597: shr rax, 0x20
    rax = t112;

    // 0x140cb059b: shr rax, cl
    rax = t113;

    // 0x140cb059e: xor rax, r8
    rax = t114;

    // 0x140cb05a1: imul rax, rdi
    rax = t115;

    // 0x140cb05a5: mov rbx, rsi
    rbx = v3312;

    // 0x140cb05b1: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x140cb05c2: sub r8, r10
    r8 = v4892;

    // 0x140cb05d3: xor rdx, rax
    rdx = t116;

    // 0x140cb05e3: sete sil
    rsi = t117;

    // 0x140cb05f5: mov rdi, r12
    rdi = v4754;

    // 0x140cb05f8: xor rdi, rdx
    rdi = t118;

    // 0x140cb05fb: imul rdi, rdx
    rdi = t119;

    // 0x140cb05ff: mov rcx, rdi
    rcx = v4953;

    // 0x140cb0602: shr rcx, 0x3c
    rcx = t120;

    // 0x140cb0606: mov r9, rdi
    r9 = v4953;

    // 0x140cb0609: shr r9, 0x20
    r9 = t121;

    // 0x140cb060d: shr r9, cl
    r9 = t122;

    // 0x140cb0610: xor r9, rdi
    r9 = t123;

    // 0x140cb0613: imul r9, rdx
    r9 = t124;

    // 0x140cb0617: xor r9, rax
    r9 = t125;

    // 0x140cb0627: sete r14b
    r14 = t126;

    // 0x140cb0639: mov rdi, r12
    rdi = v4754;

    // 0x140cb063c: xor rdi, rdx
    rdi = t127;

    // 0x140cb063f: imul rdi, rdx
    rdi = t128;

    // 0x140cb0643: mov rcx, rdi
    rcx = v5027;

    // 0x140cb0646: shr rcx, 0x3c
    rcx = t129;

    // 0x140cb064a: mov r9, rdi
    r9 = v5027;

    // 0x140cb064d: shr r9, 0x20
    r9 = t130;

    // 0x140cb0651: shr r9, cl
    r9 = t131;

    // 0x140cb0654: xor r9, rdi
    r9 = t132;

    // 0x140cb0657: imul r9, rdx
    r9 = t133;

    // 0x140cb065b: xor r9, rax
    r9 = t134;

    // 0x140cb066b: sete r15b
    r15 = t135;

    // 0x140cb067d: mov rdi, r12
    rdi = v4754;

    // 0x140cb0680: xor rdi, rdx
    rdi = t136;

    // 0x140cb0683: imul rdi, rdx
    rdi = t137;

    // 0x140cb0687: mov rcx, rdi
    rcx = v5101;

    // 0x140cb068a: shr rcx, 0x3c
    rcx = t138;

    // 0x140cb068e: mov r9, rdi
    r9 = v5101;

    // 0x140cb0691: shr r9, 0x20
    r9 = t139;

    // 0x140cb0695: shr r9, cl
    r9 = t140;

    // 0x140cb0698: xor r9, rdi
    r9 = t141;

    // 0x140cb069b: imul r9, rdx
    r9 = t142;

    // 0x140cb069f: xor r9, rax
    r9 = t143;

    // 0x140cb06a9: mov rax, r9
    rax = v5141;

    // 0x140cb06b0: sub rax, r10
    rax = v5159;

    // 0x140cb06b3: sub rax, r8
    rax = v5172;

    // 0x140cb06c0: add r9, rax
    r9 = t144;

    // 0x140cb06c3: mov eax, r14d
    rax = t145;

    // 0x140cb06c6: and al, sil
    rax = t146;

    // 0x140cb06c9: and al, r15b
    rax = t147;

    // 0x140cb06cc: movzx eax, al
    rax = t148;

    // 0x140cb06fd: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3055;

    // 0x140cb0704: mov rdi, rbx
    rdi = v5271;

    // 0x140cb070e: mov rcx, rdi
    rcx = v5282;

    // 0x140cb0715: mov rax, rdi
    rax = v5282;

    // 0x140cb0729: mov r15, rbx
    r15 = v5271;

    // 0x140cb0733: mov rcx, r15
    rcx = v5322;

    // 0x140cb073a: mov r13, r15
    r13 = v5322;

    // 0x140cb075c: add r14, r10
    r14 = v4798;

    // 0x140cb0769: sub r15, r14
    r15 = v5392;

    // 0x140cb0787: sete r12b
    r12 = t149;

    // 0x140cb0799: mov rdx, rbx
    rdx = v5271;

    // 0x140cb079c: mov rsi, rbx
    rsi = v5271;

    // 0x140cb07a6: mov rcx, rdx
    rcx = v5455;

    // 0x140cb07ad: mov rdi, rdx
    rdi = v5455;

    // 0x140cb07e0: mov rdx, rbx
    rdx = v5271;

    // 0x140cb07ea: mov rcx, rdx
    rcx = v5529;

    // 0x140cb07f1: mov rdi, rdx
    rdi = v5529;

    // 0x140cb0805: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3314;

    // 0x140cb080c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3355;

    // 0x140cb083b: mov rdx, rsi
    rdx = v5446;

    // 0x140cb0845: mov rcx, rdx
    rcx = v5620;

    // 0x140cb084c: mov rsi, rdx
    rsi = v5620;

    // 0x140cb0867: mov rax, rsi
    rax = v5660;

    // 0x140cb086a: sub rax, qword ptr [rbp - 0x28]
    rax = v5678;

    // 0x140cb086e: sub rax, r8
    rax = v5680;

    // 0x140cb0871: sub rax, r9
    rax = v5688;

    // 0x140cb0874: sub rax, r15
    rax = v5696;

    // 0x140cb0884: add r14, qword ptr [rbp - 0xe8]
    r14 = v2792;

    // 0x140cb088b: add r14, r15
    r14 = v5722;

    // 0x140cb08ac: mov rdi, rax
    rdi = v5764;

    // 0x140cb08b3: add rdx, rcx
    rdx = v5740;

    // 0x140cb08c4: mov r11, qword ptr [rbp - 0x60]
    r11 = v2805;

    // 0x140cb08cb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2867;

    // 0x140cb08cf: mov rax, qword ptr [rbp - 0x10]
    rax = v3029;

    // 0x140cb08d3: sub rax, rdx
    rax = t150;

    // 0x140cb08d6: sub rax, rcx
    rax = t151;

    // 0x140cb08d9: mov rsi, rax
    rsi = v5830;

    // 0x140cb08e6: add rax, rsi
    rax = t152;

    // 0x140cb08f9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5402;

    // 0x140cb08fd: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4902;

    // 0x140cb0904: or rcx, r12
    rcx = v5870;

    // 0x140cb0907: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5219;

    // 0x140cb090e: or rbx, rdi
    rbx = v5775;

    // 0x140cb0911: or rcx, rbx
    rcx = v5881;

    // 0x140cb091b: or rcx, qword ptr [rbp - 0xd8]
    rcx = v3776;

    // 0x140cb0922: or rcx, qword ptr [rbp - 0x88]
    rcx = v3728;

    // 0x140cb0929: or rcx, qword ptr [rbp - 0x70]
    rcx = v4732;

    // 0x140cb0931: mov r9, rcx
    r9 = v5920;

    // 0x140cb0934: add rsi, rax
    rsi = v5860;

    // 0x140cb0955: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3068;

    // 0x140cb0959: mov r8, rdx
    r8 = v5964;

    // 0x140cb095c: and r8, rcx
    r8 = t153;

    // 0x140cb095f: add r8, r8
    r8 = t154;

    // 0x140cb0962: lea rax, [rdx + rcx]
    rax = t155;

    // 0x140cb0966: mov r14, rdx
    r14 = v5964;

    // 0x140cb0969: mov rdx, rax
    rdx = v5983;

    // 0x140cb096c: sub rax, r8
    rax = t156;

    // 0x140cb0979: and rdx, rsi
    rdx = t157;

    // 0x140cb097c: and rax, rsi
    rax = t158;

    // 0x140cb097f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3042;

    // 0x140cb0983: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3133;

    // 0x140cb098a: sub rsi, rdi
    rsi = t159;

    // 0x140cb098d: mov r8, r9
    r8 = v5931;

    // 0x140cb0998: add rsi, rdi
    rsi = v6015;

    // 0x140cb09ac: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2959;

    // 0x140cb09b0: sub rsi, r9
    rsi = t160;

    // 0x140cb09be: add rsi, r10
    rsi = v6084;

    // 0x140cb09c5: mov r15, r14
    r15 = v5985;

    // 0x140cb09c8: shr r15, 0x27
    r15 = t161;

    // 0x140cb09cc: mov r8, r14
    r8 = v5985;

    // 0x140cb09cf: shr r8, 0x26
    r8 = t162;

    // 0x140cb09d3: and r8d, 0x28ff18
    r8 = t163;

    // 0x140cb09e0: seta r13b
    r13 = t164;

    // 0x140cb09e4: or r13d, r8d
    r13 = t165;

    // 0x140cb09ea: adc r15d, 0
    r15 = t166;

    // 0x140cb09ee: sub r15d, r13d
    r15 = t167;

    // 0x140cb09f1: add r15d, 0x1147f8c
    r15 = t168;

    // 0x140cb09f8: shl r15, 0x27
    r15 = t169;

    // 0x140cb09fc: or r15, rax
    r15 = t170;

    // 0x140cb0a09: imul rdx, r15
    rdx = t171;

    // 0x140cb0a17: imul rax, r15
    rax = t172;

    // 0x140cb0a1b: add rax, r14
    rax = t173;

    // 0x140cb0a1e: mov rcx, rax
    rcx = v6234;

    // 0x140cb0a2a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2833;

    // 0x140cb0a31: or rdi, r8
    rdi = v6255;

    // 0x140cb0a34: or rdi, r12
    rdi = v6257;

    // 0x140cb0a37: or rdi, qword ptr [rbp - 0x68]
    rdi = v6264;

    // 0x140cb0a3b: or rdi, rbx
    rdi = v6271;

    // 0x140cb0a3e: or rdi, qword ptr [rbp - 0x70]
    rdi = v6278;

    // 0x140cb0a42: imul rcx, rdi
    rcx = v6242;

    // 0x140cb0a46: add rcx, rdx
    rcx = t174;

    // 0x140cb0a57: mov rcx, r11
    rcx = v5809;

    // 0x140cb0a5d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3107;

    // 0x140cb0a6e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3094;

    // 0x140cb0a85: mov bl, byte ptr [rbp - 5]
    rbx = t175;

    // 0x140cb0a88: and bl, byte ptr [rbp - 4]
    rbx = t176;

    // 0x140cb0a8b: and bl, byte ptr [rbp - 6]
    rbx = t177;

    // 0x140cb0a8e: mov r11d, ebx
    r11 = t178;

    // 0x140cb0a94: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3312;

    // 0x140cb0a9e: mov r15, r14
    r15 = v6389;

    // 0x140cb0aa5: movzx r11d, r11b
    r11 = t179;

    // 0x140cb0abc: mov r10, rcx
    r10 = v6317;

    // 0x140cb0ace: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4474;

    // 0x140cb0aef: mov rax, r12
    rax = v6514;

    // 0x140cb0af2: or rax, r15
    rax = v6521;

    // 0x140cb0af5: or rax, r14
    rax = v6523;

    // 0x140cb0af8: or rax, r11
    rax = v6530;

    // 0x140cb0afb: or rax, rbx
    rax = v6537;

    // 0x140cb0afe: or rax, rcx
    rax = v6544;

    // 0x140cb0b01: imul rsi, rax
    rsi = v6358;

    // 0x140cb0b05: mul rdx
    rax = v6350;

    // 0x140cb0b08: add rdx, rsi
    rdx = v6558;

    // 0x140cb0b3d: mov rax, qword ptr [rbp - 0x90]
    rax = v2989;

    // 0x140cb0b44: sub rax, r9
    rax = t180;

    // 0x140cb0b4c: add rax, qword ptr [rbp - 0x40]
    rax = v6084;

    // 0x140cb0b64: mov rax, qword ptr [rbp - 0x150]
    rax = v3120;

    // 0x140cb0b88: imul r9, rdi
    r9 = v6689;

    // 0x140cb0b99: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3133;

    // 0x140cb0ba0: imul r9, rcx
    r9 = t181;

    // 0x140cb0bae: imul r10, rcx
    r10 = t182;

    // 0x140cb0bb2: mov r15, qword ptr [rbp - 0x158]
    r15 = v3146;

    // 0x140cb0bb9: sub rcx, r15
    rcx = t183;

    // 0x140cb0bbc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3728;

    // 0x140cb0bc3: mov rax, rsi
    rax = v6743;

    // 0x140cb0bca: lea rdx, [r15 + rax]
    rdx = v6733;

    // 0x140cb0bce: sub r9, rdx
    r9 = t184;

    // 0x140cb0bd1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3776;

    // 0x140cb0bdc: add rax, r9
    rax = v6763;

    // 0x140cb0bdf: sub rcx, rax
    rcx = v6735;

    // 0x140cb0be2: mov rax, qword ptr [rbp - 0x140]
    rax = v3834;

    // 0x140cb0be9: sub rax, rdx
    rax = t185;

    // 0x140cb0bec: sub rax, r9
    rax = v6785;

    // 0x140cb0bef: add r9, rdx
    r9 = v6751;

    // 0x140cb0bf2: mov r11, qword ptr [rbp - 0x70]
    r11 = v4732;

    // 0x140cb0bfa: sub rcx, rax
    rcx = v6775;

    // 0x140cb0bfd: add r9, rax
    r9 = v6801;

    // 0x140cb0c00: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5888;

    // 0x140cb0c0b: add r9, rcx
    r9 = v6823;

    // 0x140cb0c0e: mov rax, qword ptr [rbp - 0xd0]
    rax = v3314;

    // 0x140cb0c15: sub r15, rax
    r15 = v6733;

    // 0x140cb0c18: imul r15, rdi
    r15 = v6847;

    // 0x140cb0c1c: add r15, rax
    r15 = v6855;

    // 0x140cb0c1f: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2925;

    // 0x140cb0c26: mov rax, qword ptr [rbp - 0x168]
    rax = v3148;

    // 0x140cb0c2d: sub rax, rdi
    rax = t186;

    // 0x140cb0c3a: add rax, rdx
    rax = t187;

    // 0x140cb0c3d: mov rcx, rsi
    rcx = v6743;

    // 0x140cb0c44: sub r10, rcx
    r10 = v6729;

    // 0x140cb0c47: sub r10, rdi
    r10 = t188;

    // 0x140cb0c4a: add r10, rdx
    r10 = t189;

    // 0x140cb0c51: sub rax, r10
    rax = v6881;

    // 0x140cb0c54: sub rax, rcx
    rax = v6923;

    // 0x140cb0c57: or rbx, r11
    rbx = v6809;

    // 0x140cb0c5e: add rcx, qword ptr [rbp - 0x178]
    rcx = v3008;

    // 0x140cb0c65: add rcx, r10
    rcx = v6919;

    // 0x140cb0c68: add rcx, rbx
    rcx = v6946;

    // 0x140cb0c6b: or r14, qword ptr [rbp - 0x58]
    r14 = v6389;

    // 0x140cb0c6f: or r14, qword ptr [rbp - 0x50]
    r14 = v6413;

    // 0x140cb0c73: or r14, qword ptr [rbp - 0x18]
    r14 = v6462;

    // 0x140cb0c79: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4266;

    // 0x140cb0c87: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5788;

    // 0x140cb0c8b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2673;

    // 0x140cb0c95: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5933;

    // 0x140cb0ca0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6042;

    // 0x140cb0ca8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6103;

    // 0x140cb0cb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6296;

    // 0x140cb0cbb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6595;

    // 0x140cb0cc6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6616;

    // 0x140cb0cd1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6649;

    // 0x140cb0cfb: mov r15, rsi
    r15 = v7022;

    // 0x140cb0cfe: sete al
    rax = t190;

    // 0x140cb0d01: mov ecx, dword ptr [rbp - 0xa4]
    rcx = t191;

    // 0x140cb0d07: and ecx, eax
    rcx = t192;

    // 0x140cb0d09: or ecx, dword ptr [rbp - 0xe0]
    rcx = t193;

    // 0x140cb0d0f: mov edx, dword ptr [rbp - 0x98]
    rdx = t194;

    // 0x140cb0d15: or edx, ecx
    rdx = t195;

    // 0x140cb0d17: mov eax, dword ptr [rbp - 0x9c]
    rax = t196;

    // 0x140cb0d1d: or eax, dword ptr [rbp - 0xa0]
    rax = t197;

    // 0x140cb0d23: or eax, edx
    rax = t198;

    // 0x140cb0d25: and r12d, eax
    r12 = t199;

    // 0x140cb0d28: or r12, r14
    r12 = v7224;

    // 0x140cb0d35: imul rcx, r12
    rcx = t200;

    // 0x140cb0d43: mov rax, r12
    rax = v7231;

    // 0x140cb0d46: mul rdx
    rax = t201;
    rdx = t202;

    // 0x140cb0d49: add rdx, rcx
    rdx = t203;

    // 0x140cb0d56: add rax, rcx
    rax = t204;

    // 0x140cb0d63: adc rcx, rdx
    rcx = t205;

    // 0x140cb0d66: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3174;

    // 0x140cb0d71: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3161;

    // 0x140cb0d7f: add rdx, rsi
    rdx = v7289;

    // 0x140cb0d82: add rdx, rcx
    rdx = v7283;

    // 0x140cb0d93: mov rax, qword ptr [rbp - 0xb8]
    rax = v3055;

    // 0x140cb0d9a: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3187;

    // 0x140cb0da1: sub rcx, rax
    rcx = t206;

    // 0x140cb0da9: add rcx, rax
    rcx = v7336;

    // 0x140cb0dbd: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3612;

    // 0x140cb0dc7: mov r12, r8
    r12 = v6761;

    // 0x140cb0dce: add rax, rcx
    rax = v7373;

    // 0x140cb0dd1: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4064;

    // 0x140cb0dd8: sub rdx, rax
    rdx = t207;

    // 0x140cb0de5: add rcx, rdx
    rcx = t208;

    // 0x140cb0df6: mov rsi, rax
    rsi = v7389;

    // 0x140cb0dfc: mov rdi, rsi
    rdi = v7428;

    // 0x140cb0dff: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2792;

    // 0x140cb0e0c: mov r13, r11
    r13 = v6809;

    // 0x140cb0e13: sub rdi, rcx
    rdi = v7448;

    // 0x140cb0e23: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4902;

    // 0x140cb0e2a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5219;

    // 0x140cb0e31: or r10, r11
    r10 = v7482;

    // 0x140cb0e3c: sub rsi, rdi
    rsi = v7428;

    // 0x140cb0e4c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5660;

    // 0x140cb0e56: sub rsi, rcx
    rsi = v7517;

    // 0x140cb0e59: sub rsi, rdx
    rsi = v7525;

    // 0x140cb0e5c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5402;

    // 0x140cb0e64: sub rsi, r8
    rsi = v7533;

    // 0x140cb0e77: add rax, rdi
    rax = v7565;

    // 0x140cb0e7a: add rax, r8
    rax = v7573;

    // 0x140cb0e8a: mov r14, qword ptr [rbp - 0x28]
    r14 = v5764;

    // 0x140cb0e92: add rdx, rcx
    rdx = v7591;

    // 0x140cb0ea6: add rax, qword ptr [rbp - 0x118]
    rax = t209;

    // 0x140cb0eb1: mov rdx, r9
    rdx = v7438;

    // 0x140cb0eb4: mov r9, qword ptr [rbp - 0x190]
    r9 = v3081;

    // 0x140cb0ecb: add rcx, rax
    rcx = v7652;

    // 0x140cb0edf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3728;

    // 0x140cb0f02: add rdx, rcx
    rdx = v7693;

    // 0x140cb0f09: sub rcx, rdx
    rcx = v7689;

    // 0x140cb0f16: lea rdi, [rcx + rsi]
    rdi = v7715;

    // 0x140cb0f1e: sub rcx, rdi
    rcx = v7707;

    // 0x140cb0f2b: add r8, rcx
    r8 = v7731;

    // 0x140cb0f32: or r14, rbx
    r14 = v7541;

    // 0x140cb0f35: sub rcx, r8
    rcx = v7723;

    // 0x140cb0f38: add rcx, rsi
    rcx = v7715;

    // 0x140cb0f3f: add rax, r9
    rax = v7640;

    // 0x140cb0f42: add rax, rdx
    rax = v7772;

    // 0x140cb0f45: add rax, rdi
    rax = v7780;

    // 0x140cb0f48: add rax, r8
    rax = v7788;

    // 0x140cb0f4b: add rax, rcx
    rax = v7796;

    // 0x140cb0f5f: mov r12, r15
    r12 = v7170;

    // 0x140cb0f69: pop rbp
    rbp = v2057;

    // 0x140496f4a: mov rsp, r12
    rsp = v7830;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7035;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7048;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7061;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7074;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7113;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6711;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6837;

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
    rbx = v6859;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6966;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7352;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140496f5a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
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

    // 0x14048d4f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412eeee6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412eeef7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cafeb6: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cafec5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x38;
    *(uint8_t*)0x7fff001fed4e = 0xc9;
    *(uint8_t*)0x7fff001fed4d = 0x9a;
    *(uint8_t*)0x7fff001fed4c = 0xd4;
    *(uint8_t*)0x7fff001fed4b = 0x1e;
    *(uint8_t*)0x7fff001fed4a = 0x32;
    *(uint8_t*)0x7fff001fed49 = 0x8b;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x140cafeed: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd1a88b06453dc059;

    // 0x140cafef4: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2833;

    // 0x140caff07: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd1a88b06453dc05a;

    // 0x140caff56: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xc;
    *(uint8_t*)0x7fff001fecc6 = 0xdd;
    *(uint8_t*)0x7fff001fecc5 = 0x78;
    *(uint8_t*)0x7fff001fecc4 = 0x77;
    *(uint8_t*)0x7fff001fecc3 = 0xfd;
    *(uint8_t*)0x7fff001fecc2 = 0x18;
    *(uint8_t*)0x7fff001fecc1 = 0x41;
    *(uint64_t*)0x7fff001fecc0 = v2925;

    // 0x140caff7c: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t294;
    *(uint8_t*)0x7fff001fedb6 = t295;
    *(uint8_t*)0x7fff001fedb5 = t296;
    *(uint8_t*)0x7fff001fedb4 = t297;
    *(uint8_t*)0x7fff001fedb3 = t298;
    *(uint8_t*)0x7fff001fedb2 = t299;
    *(uint8_t*)0x7fff001fedb1 = t300;
    *(uint64_t*)0x7fff001fedb0 = v2959;

    // 0x140caff80: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x140caff8f: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v2989;

    // 0x140caff9c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3008;

    // 0x140caffa8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x140caffb1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t315;
    *(uint8_t*)0x7fff001fedbe = t316;
    *(uint8_t*)0x7fff001fedbd = t317;
    *(uint8_t*)0x7fff001fedbc = t318;
    *(uint8_t*)0x7fff001fedbb = t319;
    *(uint8_t*)0x7fff001fedba = t320;
    *(uint8_t*)0x7fff001fedb9 = t321;
    *(uint64_t*)0x7fff001fedb8 = v3042;

    // 0x140caffba: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3055;

    // 0x140caffc9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t322;
    *(uint8_t*)0x7fff001fedee = t323;
    *(uint8_t*)0x7fff001feded = t324;
    *(uint8_t*)0x7fff001fedec = t325;
    *(uint8_t*)0x7fff001fedeb = t326;
    *(uint8_t*)0x7fff001fedea = t327;
    *(uint8_t*)0x7fff001fede9 = t328;
    *(uint64_t*)0x7fff001fede8 = v3068;

    // 0x140caffd5: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v3081;

    // 0x140caffe4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3094;

    // 0x140cafff0: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3107;

    // 0x140cafffc: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3120;

    // 0x140cb000b: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t329;
    *(uint8_t*)0x7fff001fed6e = t330;
    *(uint8_t*)0x7fff001fed6d = t331;
    *(uint8_t*)0x7fff001fed6c = t332;
    *(uint8_t*)0x7fff001fed6b = t333;
    *(uint8_t*)0x7fff001fed6a = t334;
    *(uint8_t*)0x7fff001fed69 = t335;
    *(uint64_t*)0x7fff001fed68 = v3133;

    // 0x140cb0022: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t336;
    *(uint8_t*)0x7fff001fecce = t337;
    *(uint8_t*)0x7fff001feccd = t338;
    *(uint8_t*)0x7fff001feccc = t339;
    *(uint8_t*)0x7fff001feccb = t340;
    *(uint8_t*)0x7fff001fecca = t341;
    *(uint8_t*)0x7fff001fecc9 = t342;
    *(uint64_t*)0x7fff001fecc8 = v3148;

    // 0x140cb0031: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3161;

    // 0x140cb0040: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3174;

    // 0x140cb0059: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3016;

    // 0x140cb006a: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2867;

    // 0x140cb0094: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6be107c1c6edb334;

    // 0x140cb009b: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t343;
    *(uint8_t*)0x7fff001fecde = t344;
    *(uint8_t*)0x7fff001fecdd = t345;
    *(uint8_t*)0x7fff001fecdc = t346;
    *(uint8_t*)0x7fff001fecdb = t347;
    *(uint8_t*)0x7fff001fecda = t348;
    *(uint8_t*)0x7fff001fecd9 = t349;
    *(uint64_t*)0x7fff001fecd8 = v3146;

    // 0x140cb00dd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3355;

    // 0x140cb01b7: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0xe;
    *(uint8_t*)0x7fff001fecd6 = 0xfc;
    *(uint8_t*)0x7fff001fecd5 = 0x84;
    *(uint8_t*)0x7fff001fecd4 = 0xdc;
    *(uint8_t*)0x7fff001fecd3 = 0x9f;
    *(uint8_t*)0x7fff001fecd2 = 0xda;
    *(uint8_t*)0x7fff001fecd1 = 0xa8;
    *(uint64_t*)0x7fff001fecd0 = v3612;

    // 0x140cb020c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5f1c46ecef70d9d9;

    // 0x140cb0219: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3728;

    // 0x140cb0224: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x11;
    *(uint8_t*)0x7fff001fedd6 = 0xf2;
    *(uint8_t*)0x7fff001fedd5 = 0x91;
    *(uint8_t*)0x7fff001fedd4 = 0xbf;
    *(uint8_t*)0x7fff001fedd3 = 0xc9;
    *(uint8_t*)0x7fff001fedd2 = 0xc2;
    *(uint8_t*)0x7fff001fedd1 = 0x10;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140cb0236: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3776;

    // 0x140cb025b: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3314;

    // 0x140cb0276: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t350;
    *(uint8_t*)0x7fff001fecf6 = t351;
    *(uint8_t*)0x7fff001fecf5 = t352;
    *(uint8_t*)0x7fff001fecf4 = t353;
    *(uint8_t*)0x7fff001fecf3 = t354;
    *(uint8_t*)0x7fff001fecf2 = t355;
    *(uint8_t*)0x7fff001fecf1 = t356;
    *(uint64_t*)0x7fff001fecf0 = v3834;

    // 0x140cb0294: cmp rdi, 1
    *(bytes<0>*)<sym> = t357;

    // 0x140cb0298: adc edx, -1
    *(bytes<0>*)<sym> = t358;

    // 0x140cb029b: sub edx, r10d
    *(bytes<0>*)<sym> = t359;

    // 0x140cb02a1: cmp r9, rcx
    *(bytes<0>*)<sym> = v3916;

    // 0x140cb02a4: adc edx, 0
    *(bytes<0>*)<sym> = t360;

    // 0x140cb030c: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t361;
    *(uint8_t*)0x7fff001fecee = t362;
    *(uint8_t*)0x7fff001feced = t363;
    *(uint8_t*)0x7fff001fecec = t364;
    *(uint8_t*)0x7fff001feceb = t365;
    *(uint8_t*)0x7fff001fecea = t366;
    *(uint8_t*)0x7fff001fece9 = t367;
    *(uint64_t*)0x7fff001fece8 = v4064;

    // 0x140cb0391: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t368;
    *(uint8_t*)0x7fff001fecfe = t369;
    *(uint8_t*)0x7fff001fecfd = t370;
    *(uint8_t*)0x7fff001fecfc = t371;
    *(uint8_t*)0x7fff001fecfb = t372;
    *(uint8_t*)0x7fff001fecfa = t373;
    *(uint8_t*)0x7fff001fecf9 = t374;
    *(uint64_t*)0x7fff001fecf8 = v3187;

    // 0x140cb03c0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t375;
    *(uint8_t*)0x7fff001fed16 = t376;
    *(uint8_t*)0x7fff001fed15 = t377;
    *(uint8_t*)0x7fff001fed14 = t378;
    *(uint8_t*)0x7fff001fed13 = t379;
    *(uint8_t*)0x7fff001fed12 = t380;
    *(uint8_t*)0x7fff001fed11 = t381;
    *(uint64_t*)0x7fff001fed10 = v4266;

    // 0x140cb03e3: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t382;
    *(uint32_t*)0x7fff001fed8c = t383;

    // 0x140cb0425: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t384;
    *(uint8_t*)0x7fff001fed0e = t385;
    *(uint8_t*)0x7fff001fed0d = t386;
    *(uint8_t*)0x7fff001fed0c = t387;
    *(uint8_t*)0x7fff001fed0b = t388;
    *(uint8_t*)0x7fff001fed0a = t389;
    *(uint8_t*)0x7fff001fed09 = t390;
    *(uint64_t*)0x7fff001fed08 = v4389;

    // 0x140cb0465: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4474;

    // 0x140cb047b: cmp r14, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x140cb0481: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t392;
    *(uint32_t*)0x7fff001fed90 = t393;

    // 0x140cb04ce: cmp r11, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x140cb04d4: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint32_t*)0x7fff001fed94 = t396;

    // 0x140cb04dd: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = t397;
    *(uint8_t*)0x7fff001fee29 = t397;

    // 0x140cb051b: cmp r11, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x140cb0521: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t399;
    *(uint32_t*)0x7fff001fed98 = t400;

    // 0x140cb052f: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t401;
    *(uint32_t*)0x7fff001fed9c = t402;

    // 0x140cb053e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4732;

    // 0x140cb05a8: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3312;

    // 0x140cb05c8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4902;

    // 0x140cb05e0: cmp rdx, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x140cb05e7: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = t404;
    *(uint8_t*)0x7fff001fee2b = t404;

    // 0x140cb0624: cmp r9, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x140cb062b: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = t406;
    *(uint8_t*)0x7fff001fee2a = t406;

    // 0x140cb0668: cmp r9, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x140cb066f: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = t408;
    *(uint8_t*)0x7fff001fee2c = t408;

    // 0x140cb06a2: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t409;
    *(uint8_t*)0x7fff001fed1e = t410;
    *(uint8_t*)0x7fff001fed1d = t411;
    *(uint8_t*)0x7fff001fed1c = t412;
    *(uint8_t*)0x7fff001fed1b = t413;
    *(uint8_t*)0x7fff001fed1a = t414;
    *(uint8_t*)0x7fff001fed19 = t415;
    *(uint64_t*)0x7fff001fed18 = v5141;

    // 0x140cb06ac: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4798;

    // 0x140cb06c3: mov eax, r14d
    *(bytes<0>*)<sym> = t416;

    // 0x140cb06cc: movzx eax, al
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x140cb06d1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5219;

    // 0x140cb06e8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4f1e8e28f58dca6a;

    // 0x140cb06f0: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140cb076f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5402;

    // 0x140cb0784: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe6fea7bf918c081c;

    // 0x140cb078b: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140cb07cb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x82c5ef99c3a75737;

    // 0x140cb07d2: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140cb0810: mov qword ptr [rcx + r11], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5560;

    // 0x140cb0828: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa76c8aaed620cf56;

    // 0x140cb082e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140cb0860: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x2c;
    *(uint8_t*)0x7fff001fed2e = 0xc1;
    *(uint8_t*)0x7fff001fed2d = 0xa7;
    *(uint8_t*)0x7fff001fed2c = 0x18;
    *(uint8_t*)0x7fff001fed2b = 0xac;
    *(uint8_t*)0x7fff001fed2a = 0x1b;
    *(uint8_t*)0x7fff001fed29 = 0x74;
    *(uint64_t*)0x7fff001fed28 = v5660;

    // 0x140cb08af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5764;

    // 0x140cb08b6: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x96;
    *(uint8_t*)0x7fff001fee16 = 0x23;
    *(uint8_t*)0x7fff001fee15 = 0xf3;
    *(uint8_t*)0x7fff001fee14 = 0x56;
    *(uint8_t*)0x7fff001fee13 = 0x56;
    *(uint8_t*)0x7fff001fee12 = 0x1c;
    *(uint8_t*)0x7fff001fee11 = 0x70;
    *(uint64_t*)0x7fff001fee10 = v5788;

    // 0x140cb0914: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5888;

    // 0x140cb0937: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v5933;

    // 0x140cb0990: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5931;

    // 0x140cb099b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t419;
    *(uint8_t*)0x7fff001fedbe = t420;
    *(uint8_t*)0x7fff001fedbd = t421;
    *(uint8_t*)0x7fff001fedbc = t422;
    *(uint8_t*)0x7fff001fedbb = t423;
    *(uint8_t*)0x7fff001fedba = t424;
    *(uint8_t*)0x7fff001fedb9 = t425;
    *(uint64_t*)0x7fff001fedb8 = v6042;

    // 0x140cb09ba: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6084;

    // 0x140cb09c1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v6103;

    // 0x140cb09d3: and r8d, 0x28ff18
    *(bytes<0>*)<sym> = t426;

    // 0x140cb09dd: cmp rax, rdx
    *(bytes<0>*)<sym> = t427;

    // 0x140cb09e4: or r13d, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x140cb09e7: cmp rdx, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x140cb09ea: adc r15d, 0
    *(bytes<0>*)<sym> = t430;

    // 0x140cb09ee: sub r15d, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x140cb09f1: add r15d, 0x1147f8c
    *(bytes<0>*)<sym> = t432;

    // 0x140cb0a49: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t433;
    *(uint8_t*)0x7fff001fedee = t434;
    *(uint8_t*)0x7fff001feded = t435;
    *(uint8_t*)0x7fff001fedec = t436;
    *(uint8_t*)0x7fff001fedeb = t437;
    *(uint8_t*)0x7fff001fedea = t438;
    *(uint8_t*)0x7fff001fede9 = t439;
    *(uint64_t*)0x7fff001fede8 = v6296;

    // 0x140cb0a8e: mov r11d, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x140cb0aa1: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6389;

    // 0x140cb0aa5: movzx r11d, r11b
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x140cb0aac: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6413;

    // 0x140cb0aca: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6462;

    // 0x140cb0b28: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6595;

    // 0x140cb0b39: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6616;

    // 0x140cb0b50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v6649;

    // 0x140cb0c80: or qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t443;
    *(uint8_t*)0x7fff001fed0e = t444;
    *(uint8_t*)0x7fff001fed0d = t445;
    *(uint8_t*)0x7fff001fed0c = t446;
    *(uint8_t*)0x7fff001fed0b = t447;
    *(uint8_t*)0x7fff001fed0a = t448;
    *(uint8_t*)0x7fff001fed09 = t449;
    *(uint64_t*)0x7fff001fed08 = t450;

    // 0x140cb0c92: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = 0x96;
    *(uint8_t*)0x7fff001fee46 = 0x23;
    *(uint8_t*)0x7fff001fee45 = 0xf3;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0x56;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0x70;
    *(uint64_t*)0x7fff001fee40 = v7020;

    // 0x140cb0c9c: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7035;

    // 0x140cb0ca4: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
    *(uint64_t*)0x7fff001fee70 = v7048;

    // 0x140cb0cac: mov qword ptr [rsi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v7061;

    // 0x140cb0cb4: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t458;
    *(uint8_t*)0x7fff001feece = t459;
    *(uint8_t*)0x7fff001feecd = t460;
    *(uint8_t*)0x7fff001feecc = t461;
    *(uint8_t*)0x7fff001feecb = t462;
    *(uint8_t*)0x7fff001feeca = t463;
    *(uint8_t*)0x7fff001feec9 = t464;
    *(uint64_t*)0x7fff001feec8 = v7074;

    // 0x140cb0cbf: mov qword ptr [rsi + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7087;

    // 0x140cb0cca: mov qword ptr [rsi + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7100;

    // 0x140cb0cd8: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v7113;

    // 0x140cb0cdf: mov qword ptr [rsi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6711;

    // 0x140cb0ce6: mov qword ptr [rsi + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t465;
    *(uint8_t*)0x7fff001fef46 = t466;
    *(uint8_t*)0x7fff001fef45 = t467;
    *(uint8_t*)0x7fff001fef44 = t468;
    *(uint8_t*)0x7fff001fef43 = t469;
    *(uint8_t*)0x7fff001fef42 = t470;
    *(uint8_t*)0x7fff001fef41 = t471;
    *(uint64_t*)0x7fff001fef40 = v6837;

    // 0x140cb0ced: mov qword ptr [rsi + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v6859;

    // 0x140cb0cf4: mov qword ptr [rsi + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6966;

    // 0x140cb0d01: mov ecx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t383;

    // 0x140cb0d07: and ecx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x140cb0d09: or ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t480;

    // 0x140cb0d0f: mov edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t400;

    // 0x140cb0d15: or edx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x140cb0d17: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t396;

    // 0x140cb0d1d: or eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t482;

    // 0x140cb0d23: or eax, edx
    *(bytes<0>*)<sym> = t483;

    // 0x140cb0d25: and r12d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x140cb0d85: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7293;

    // 0x140cb0d8c: mov qword ptr [r15 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7306;

    // 0x140cb0dac: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v7352;

    // 0x140cb0e95: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd5;
    *(uint8_t*)0x7fff001fefde = 0x87;
    *(uint8_t*)0x7fff001fefdd = 0xba;
    *(uint8_t*)0x7fff001fefdc = 0x72;
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0x16;
    *(uint64_t*)0x7fff001fefd8 = v7605;

    // 0x140cb0ece: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x46;
    *(uint8_t*)0x7fff001fefe1 = 0xd9;
    *(uint64_t*)0x7fff001fefe0 = v7660;

    // 0x140496f4d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x140496f52;

    // 0x140496f5a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x140496f5e;

    // 0x16f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
