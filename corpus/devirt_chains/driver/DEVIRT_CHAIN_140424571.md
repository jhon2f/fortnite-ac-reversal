# Devirtualized pseudocode — chain driver_140424571

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140424571` |
| seed | `0x4e64a502b0158b85` |
| insns_emulated | `3763` |
| expected_insns | `1092` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4fb3c0e1d22a5f7c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1043 |
| raw mem_writes | 6518 |
| stmts after lifting | 2481 |
| constant-only writes before fold | 1389 |
| constant-only writes after fold  | 1389 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 705 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x72871e7c774d2a90
   rcx = 0x602c860bc5233678
   rdx = 0x4fb3c0e1d22a4b50
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4fb3c0e1d22a5f7e
```

## CSE common sub-expressions

```
    t1 = (v3072 - v2963)
    t2 = (v3155 + v3074)
    t3 = (v3170 + v3162)
    t4 = (v4782 ^ v4778)
    t5 = (v4784 * v4778)
    t6 = (v4795 >> 0x3c)
    t7 = (v4804 >> 0x20)
    t8 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
    t9 = (v4813 ^ v4791)
   t10 = (v4840 * v4778)
   t11 = (v4853 ^ v4851)
   t12 = (v4855 * v4851)
   t13 = (v4866 >> 0x3c)
   t14 = (v4875 >> 0x20)
   t15 = (v4877 >> (zext<64>(extract<7:0>(v4868)) & 0x3f))
   t16 = (v4884 ^ v4862)
   t17 = (v4891 * v4851)
   t18 = (v4847 ^ v4898)
   t19 = (v4911 ^ v4909)
   t20 = (v4913 * v4909)
   t21 = (v4924 >> 0x3c)
   t22 = (v4933 >> 0x20)
   t23 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
   t24 = (v4949 ^ v4902)
   t25 = (v4942 ^ v4920)
   t26 = (v4971 * v4909)
   t27 = (v4978 ^ v4898)
   t28 = (v4991 ^ v4989)
   t29 = (v4993 * v4989)
   t30 = (v5004 >> 0x3c)
   t31 = (v5013 >> 0x20)
   t32 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t33 = (v5029 ^ v4982)
   t34 = (v5022 ^ v5000)
   t35 = (v5051 * v4989)
   t36 = (v5058 ^ v4898)
   t37 = (v5069 ^ v5062)
   t38 = (v5144 | v4958)
   t39 = (v5146 | v5078)
   t40 = concat(0x0, ((v5165 == 1) ? 0x1 : 0x0))
   t41 = (v4780 ^ v5169)
   t42 = (v5171 * v5169)
   t43 = (v5182 >> 0x3c)
   t44 = (v5191 >> 0x20)
   t45 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
   t46 = (v5200 ^ v5178)
   t47 = (v5214 * v5169)
   t48 = (v5221 ^ v4898)
   t49 = (v5248 + v5240)
   t50 = (v5274 ^ v5270)
   t51 = (v5276 * v5270)
   t52 = (v5287 >> 0x3c)
   t53 = (v5296 >> 0x20)
   t54 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t55 = (v5305 ^ v5283)
   t56 = (v5321 ^ v5319)
   t57 = (v5323 * v5319)
   t58 = (v5334 >> 0x3c)
   t59 = (v5343 >> 0x20)
   t60 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t61 = (v5312 * v5270)
   t62 = (v5352 ^ v5330)
   t63 = (v5363 * v5319)
   t64 = (v5359 ^ v5370)
   t65 = (v5383 ^ v5381)
   t66 = (v5385 * v5381)
   t67 = (v5396 >> 0x3c)
   t68 = (v5405 >> 0x20)
   t69 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
   t70 = (v5421 ^ v5374)
   t71 = (v5414 ^ v5392)
   t72 = (v5430 * v5381)
   t73 = (v5437 ^ v5370)
   t74 = (v5448 ^ v5441)
   t75 = (v5450 | v5423)
   t76 = concat(extract<63:8>(v5495), ((v5500 == 1) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v5495), 0x0)
   t78 = (v5515 ^ v5511)
   t79 = (v5517 * v5511)
   t80 = (v5528 >> 0x3c)
   t81 = (v5537 >> 0x20)
   t82 = (v5539 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
   t83 = (v5546 ^ v5524)
   t84 = (v5553 * v5511)
   t85 = (v5560 ^ v5370)
   t86 = concat(0x0, ((v5586 == 1) ? 0x1 : 0x0))
   t87 = (v5598 ^ v5596)
   t88 = (v5600 * v5596)
   t89 = (v5611 >> 0x3c)
   t90 = (v5620 >> 0x20)
   t91 = (v5622 >> (zext<64>(extract<7:0>(v5613)) & 0x3f))
   t92 = (v5629 ^ v5607)
   t93 = (v5658 * v5596)
   t94 = (v5665 ^ v5370)
   t95 = (v5747 + v5697)
   t96 = (v6231 ^ v3641)
   t97 = (v6264 - v6257)
   t98 = (v6305 - v6278)
   t99 = (v6345 - v6278)
  t100 = (v6482 - v6484)
  t101 = (v6569 + v6484)
  t102 = (v6630 | v6632)
  t103 = (v6341 + v6632)
  t104 = (v6641 - v6634)
  t105 = (v6643 & v6672)
  t106 = (v6690 >> 0x28)
  t107 = zext<?>(v6710)
  t108 = zext<?>(v6726)
  t109 = (v6645 & v6672)
  t110 = zext<?>(v6750)
  t111 = (v6751 << 0x28)
  t112 = (v6776 | v6735)
  t113 = zext<?>(v6790)
  t114 = zext<?>(v6793)
  t115 = zext<?>(v6801)
  t116 = zext<?>(v6812)
  t117 = (v6821 - v6783)
  t118 = (v6869 + v6783)
  t119 = (v6892 - v6783)
  t120 = zext<?>(v6930)
  t121 = zext<?>(v6933)
  t122 = zext<?>(v6941)
  t123 = zext<?>(v6949)
  t124 = (v6966 >> 0x1e)
  t125 = zext<?>(v6975)
  t126 = zext<?>(v6978)
  t127 = zext<?>(v6986)
  t128 = zext<?>(v6989)
  t129 = concat(0x0, (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v7048)
  t132 = zext<?>(v7059)
  t133 = zext<?>(v7067)
  t134 = zext<?>(v7076)
  t135 = zext<?>(v7085)
  t136 = (v7077 << 0x1e)
  t137 = (v6950 | v7093)
  t138 = (v6632 >> 0x3c)
  t139 = concat(0x0, (0xa | extract<7:0>(v7107)))
  t140 = concat(extract<63:8>(v6979), (((~(v7132) & ~(v7136)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7140)
  t142 = concat(extract<63:8>(v7141), ((v7154 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, ((((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0) & ((v7154 == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, (((((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0) & ((v7154 == 1) ? 0x1 : 0x0)) | (((~(v7132) & ~(v7136)) == 1) ? 0x1 : 0x0)))
  t145 = concat(extract<63:8>(v7086), (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7182)
  t147 = zext<?>(v7191)
  t148 = concat(extract<63:8>(v7192), ((v7205 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (0xa + extract<7:0>(v7107)))
  t150 = concat(0x0, ((0xa + extract<7:0>(v7107)) + (((((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0) & ((v7154 == 1) ? 0x1 : 0x0)) | (((~(v7132) & ~(v7136)) == 1) ? 0x1 : 0x0))))
  t151 = concat(0x0, ((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) & ((v7205 == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, (((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) & ((v7205 == 1) ? 0x1 : 0x0)) | (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) & ((v7205 == 1) ? 0x1 : 0x0)) | (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)) + (0xa | extract<7:0>(v7107))))
  t154 = concat(0x0, (((0xa + extract<7:0>(v7107)) + (((((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0) & ((v7154 == 1) ? 0x1 : 0x0)) | (((~(v7132) & ~(v7136)) == 1) ? 0x1 : 0x0))) - ((((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) & ((v7205 == 1) ? 0x1 : 0x0)) | (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)) + (0xa | extract<7:0>(v7107)))))
  t155 = (v7255 & v7100)
  t156 = zext<?>(v7265)
  t157 = (v7266 << 0x3c)
  t158 = (v7257 - v6783)
  t159 = (v7275 - v7283)
  t160 = (v7285 + v7268)
  t161 = (v7283 + v6783)
  t162 = (v7303 - v7283)
  t163 = (v7347 | v4951)
  t164 = (v7356 - v7358)
  t165 = concat(extract<63:8>(v7319), 0x1)
  t166 = (v7349 | v5031)
  t167 = concat(extract<63:8>(v7440), ((v7384 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v7440), (((v7384 == 0) ? 0x1 : 0x0) | 0x1))
  t169 = concat(extract<63:8>(v7440), ((((v7384 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b))
  t170 = zext<?>(v7470)
  t171 = (v7487 * v7360)
  t172 = (v7494 + v7358)
  t173 = (v7913 - v7911)
  t174 = (v8100 - v8098)
  t175 = (v8110 + v8102)
  t176 = (v8503 * v8501)
  t177 = (v8509 >> 0x20)
  t178 = (v8518 >> 0x3c)
  t179 = (v8511 >> (zext<64>(extract<7:0>(v8520)) & 0x3f))
  t180 = (v8527 ^ v8505)
  t181 = (v8534 * v8501)
  t182 = (v8541 ^ v8499)
  t183 = concat(extract<63:8>(v8439), vip_ctx_208)
  t184 = (v8556 * v8545)
  t185 = (v8562 ^ v8499)
  t186 = (v8564 ^ v8558)
  t187 = (v8578 * v8545)
  t188 = (v8584 - v8580)
  t189 = extract<63:56>(v2048)
  t190 = extract<55:48>(v2048)
  t191 = extract<47:40>(v2048)
  t192 = extract<39:32>(v2048)
  t193 = extract<31:24>(v2048)
  t194 = extract<23:16>(v2048)
  t195 = extract<15:8>(v2048)
  t196 = extract<63:56>(v2050)
  t197 = extract<55:48>(v2050)
  t198 = extract<47:40>(v2050)
  t199 = extract<39:32>(v2050)
  t200 = extract<31:24>(v2050)
  t201 = extract<23:16>(v2050)
  t202 = extract<15:8>(v2050)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2056)
  t218 = extract<55:48>(v2056)
  t219 = extract<47:40>(v2056)
  t220 = extract<39:32>(v2056)
  t221 = extract<31:24>(v2056)
  t222 = extract<23:16>(v2056)
  t223 = extract<15:8>(v2056)
  t224 = extract<63:56>(v2051)
  t225 = extract<55:48>(v2051)
  t226 = extract<47:40>(v2051)
  t227 = extract<39:32>(v2051)
  t228 = extract<31:24>(v2051)
  t229 = extract<23:16>(v2051)
  t230 = extract<15:8>(v2051)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2055)
  t239 = extract<55:48>(v2055)
  t240 = extract<47:40>(v2055)
  t241 = extract<39:32>(v2055)
  t242 = extract<31:24>(v2055)
  t243 = extract<23:16>(v2055)
  t244 = extract<15:8>(v2055)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v2403)
  t253 = extract<55:48>(v2403)
  t254 = extract<47:40>(v2403)
  t255 = extract<39:32>(v2403)
  t256 = extract<31:24>(v2403)
  t257 = extract<23:16>(v2403)
  t258 = extract<15:8>(v2403)
  t259 = extract<63:56>(v2059)
  t260 = extract<55:48>(v2059)
  t261 = extract<47:40>(v2059)
  t262 = extract<39:32>(v2059)
  t263 = extract<31:24>(v2059)
  t264 = extract<23:16>(v2059)
  t265 = extract<15:8>(v2059)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = extract<63:56>(v3043)
  t274 = extract<55:48>(v3043)
  t275 = extract<47:40>(v3043)
  t276 = extract<39:32>(v3043)
  t277 = extract<31:24>(v3043)
  t278 = extract<23:16>(v3043)
  t279 = extract<15:8>(v3043)
  t280 = extract<63:56>(v3563)
  t281 = extract<55:48>(v3563)
  t282 = extract<47:40>(v3563)
  t283 = extract<39:32>(v3563)
  t284 = extract<31:24>(v3563)
  t285 = extract<23:16>(v3563)
  t286 = extract<15:8>(v3563)
  t287 = extract<63:56>(v3576)
  t288 = extract<55:48>(v3576)
  t289 = extract<47:40>(v3576)
  t290 = extract<39:32>(v3576)
  t291 = extract<31:24>(v3576)
  t292 = extract<23:16>(v3576)
  t293 = extract<15:8>(v3576)
  t294 = extract<63:56>(v3602)
  t295 = extract<55:48>(v3602)
  t296 = extract<47:40>(v3602)
  t297 = extract<39:32>(v3602)
  t298 = extract<31:24>(v3602)
  t299 = extract<23:16>(v3602)
  t300 = extract<15:8>(v3602)
  t301 = extract<63:56>(v3615)
  t302 = extract<55:48>(v3615)
  t303 = extract<47:40>(v3615)
  t304 = extract<39:32>(v3615)
  t305 = extract<31:24>(v3615)
  t306 = extract<23:16>(v3615)
  t307 = extract<15:8>(v3615)
  t308 = extract<63:56>(v3628)
  t309 = extract<55:48>(v3628)
  t310 = extract<47:40>(v3628)
  t311 = extract<39:32>(v3628)
  t312 = extract<31:24>(v3628)
  t313 = extract<23:16>(v3628)
  t314 = extract<15:8>(v3628)
  t315 = extract<63:56>(v3641)
  t316 = extract<55:48>(v3641)
  t317 = extract<47:40>(v3641)
  t318 = extract<39:32>(v3641)
  t319 = extract<31:24>(v3641)
  t320 = extract<23:16>(v3641)
  t321 = extract<15:8>(v3641)
  t322 = extract<63:56>(v3654)
  t323 = extract<55:48>(v3654)
  t324 = extract<47:40>(v3654)
  t325 = extract<39:32>(v3654)
  t326 = extract<31:24>(v3654)
  t327 = extract<23:16>(v3654)
  t328 = extract<15:8>(v3654)
  t329 = extract<63:56>(v3693)
  t330 = extract<55:48>(v3693)
  t331 = extract<47:40>(v3693)
  t332 = extract<39:32>(v3693)
  t333 = extract<31:24>(v3693)
  t334 = extract<23:16>(v3693)
  t335 = extract<15:8>(v3693)
  t336 = extract<63:56>(v4951)
  t337 = extract<55:48>(v4951)
  t338 = extract<47:40>(v4951)
  t339 = extract<39:32>(v4951)
  t340 = extract<31:24>(v4951)
  t341 = extract<23:16>(v4951)
  t342 = extract<15:8>(v4951)
  t343 = extract<63:56>(v5031)
  t344 = extract<55:48>(v5031)
  t345 = extract<47:40>(v5031)
  t346 = extract<39:32>(v5031)
  t347 = extract<31:24>(v5031)
  t348 = extract<23:16>(v5031)
  t349 = extract<15:8>(v5031)
  t350 = extract<63:56>(v5071)
  t351 = extract<55:48>(v5071)
  t352 = extract<47:40>(v5071)
  t353 = extract<39:32>(v5071)
  t354 = extract<31:24>(v5071)
  t355 = extract<23:16>(v5071)
  t356 = extract<15:8>(v5071)
  t357 = (v5564 - v5571)
  t358 = extract<63:56>(v5669)
  t359 = extract<55:48>(v5669)
  t360 = extract<47:40>(v5669)
  t361 = extract<39:32>(v5669)
  t362 = extract<31:24>(v5669)
  t363 = extract<23:16>(v5669)
  t364 = extract<15:8>(v5669)
  t365 = extract<63:56>(v6463)
  t366 = extract<55:48>(v6463)
  t367 = extract<47:40>(v6463)
  t368 = extract<39:32>(v6463)
  t369 = extract<31:24>(v6463)
  t370 = extract<23:16>(v6463)
  t371 = extract<15:8>(v6463)
  t372 = extract<63:56>(v6573)
  t373 = extract<55:48>(v6573)
  t374 = extract<47:40>(v6573)
  t375 = extract<39:32>(v6573)
  t376 = extract<31:24>(v6573)
  t377 = extract<23:16>(v6573)
  t378 = extract<15:8>(v6573)
  t379 = extract<63:56>(v6653)
  t380 = extract<55:48>(v6653)
  t381 = extract<47:40>(v6653)
  t382 = extract<39:32>(v6653)
  t383 = extract<31:24>(v6653)
  t384 = extract<23:16>(v6653)
  t385 = extract<15:8>(v6653)
  t386 = (0xa44769 | extract<31:0>(v6692))
  t387 = (v6683 - v6676)
  t388 = ((0xa44769 + extract<31:0>(v6692)) + zext<?>(v6720))
  t389 = (v6683 - v6735)
  t390 = (v6726 - (v6710 + zext<?>(v6744)))
  t391 = extract<31:0>(v6632)
  t392 = (v6790 | 0xe2e10c64)
  t393 = (0xe2e10c64 + extract<31:0>(v6632))
  t394 = (v6801 - v6793)
  t395 = extract<63:56>(v6873)
  t396 = extract<55:48>(v6873)
  t397 = extract<47:40>(v6873)
  t398 = extract<39:32>(v6873)
  t399 = extract<31:24>(v6873)
  t400 = extract<23:16>(v6873)
  t401 = extract<15:8>(v6873)
  t402 = extract<63:56>(v6894)
  t403 = extract<55:48>(v6894)
  t404 = extract<47:40>(v6894)
  t405 = extract<39:32>(v6894)
  t406 = extract<31:24>(v6894)
  t407 = extract<23:16>(v6894)
  t408 = extract<15:8>(v6894)
  t409 = extract<63:56>(v6913)
  t410 = extract<55:48>(v6913)
  t411 = extract<47:40>(v6913)
  t412 = extract<39:32>(v6913)
  t413 = extract<31:24>(v6913)
  t414 = extract<23:16>(v6913)
  t415 = extract<15:8>(v6913)
  t416 = (v6930 & 0x3fffffff)
  t417 = (v6801 & 0x3fffffff)
  t418 = (v6812 & 0x3fffffff)
  t419 = extract<31:0>(v6968)
  t420 = (v6975 & 0x3fffffff)
  t421 = extract<31:0>((v6959 + v6968))
  t422 = (extract<31:0>(v6968) | 0x911da4fb)
  t423 = (v6933 - v6941)
  t424 = (v6949 - v6941)
  t425 = (v6986 + extract<31:0>(v7012))
  t426 = (v7048 & 0x3fffffff)
  t427 = (v7048 - v6989)
  t428 = (v7067 - extract<31:0>(v7029))
  t429 = (0x3fffffff & v7076)
  t430 = (v6978 - v7059)
  t431 = (0x911da4fb + extract<31:0>(v7012))
  t432 = (v7140 & 0x3fffffff)
  t433 = (v7085 - v7059)
  t434 = (v6989 + extract<31:0>(v7029))
  t435 = -(v7182)
  t436 = (v7191 & 0x3fffffff)
  t437 = (((0xa + extract<7:0>(v7107)) + (((((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0) & ((v7154 == 1) ? 0x1 : 0x0)) | (((~(v7132) & ~(v7136)) == 1) ? 0x1 : 0x0))) - ((((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) & ((v7205 == 1) ? 0x1 : 0x0)) | (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)) + (0xa | extract<7:0>(v7107))))
  t438 = zext<?>(v7264)
  t439 = extract<63:56>(v7401)
  t440 = extract<55:48>(v7401)
  t441 = extract<47:40>(v7401)
  t442 = extract<39:32>(v7401)
  t443 = extract<31:24>(v7401)
  t444 = extract<23:16>(v7401)
  t445 = extract<15:8>(v7401)
  t446 = extract<63:56>(v7414)
  t447 = extract<55:48>(v7414)
  t448 = extract<47:40>(v7414)
  t449 = extract<39:32>(v7414)
  t450 = extract<31:24>(v7414)
  t451 = extract<23:16>(v7414)
  t452 = extract<15:8>(v7414)
  t453 = extract<63:56>(v7427)
  t454 = extract<55:48>(v7427)
  t455 = extract<47:40>(v7427)
  t456 = extract<39:32>(v7427)
  t457 = extract<31:24>(v7427)
  t458 = extract<23:16>(v7427)
  t459 = extract<15:8>(v7427)
  t460 = extract<63:56>(v7440)
  t461 = extract<55:48>(v7440)
  t462 = extract<47:40>(v7440)
  t463 = extract<39:32>(v7440)
  t464 = extract<31:24>(v7440)
  t465 = extract<23:16>(v7440)
  t466 = extract<15:8>(v7440)
  t467 = ((((v7384 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b)
  t468 = zext<?>(v7469)
  t469 = extract<63:56>(v7522)
  t470 = extract<55:48>(v7522)
  t471 = extract<47:40>(v7522)
  t472 = extract<39:32>(v7522)
  t473 = extract<31:24>(v7522)
  t474 = extract<23:16>(v7522)
  t475 = extract<15:8>(v7522)
  t476 = extract<63:56>(v7339)
  t477 = extract<55:48>(v7339)
  t478 = extract<47:40>(v7339)
  t479 = extract<39:32>(v7339)
  t480 = extract<31:24>(v7339)
  t481 = extract<23:16>(v7339)
  t482 = extract<15:8>(v7339)
  t483 = extract<63:56>(v7498)
  t484 = extract<55:48>(v7498)
  t485 = extract<47:40>(v7498)
  t486 = extract<39:32>(v7498)
  t487 = extract<31:24>(v7498)
  t488 = extract<23:16>(v7498)
  t489 = extract<15:8>(v7498)
  t490 = extract<63:56>(v7832)
  t491 = extract<55:48>(v7832)
  t492 = extract<47:40>(v7832)
  t493 = extract<39:32>(v7832)
  t494 = extract<31:24>(v7832)
  t495 = extract<23:16>(v7832)
  t496 = extract<15:8>(v7832)
  t497 = extract<63:56>(v8409)
  t498 = extract<55:48>(v8409)
  t499 = extract<47:40>(v8409)
  t500 = extract<39:32>(v8409)
  t501 = extract<31:24>(v8409)
  t502 = extract<23:16>(v8409)
  t503 = extract<15:8>(v8409)
  t504 = extract<63:56>(v8439)
  t505 = extract<55:48>(v8439)
  t506 = extract<47:40>(v8439)
  t507 = extract<39:32>(v8439)
  t508 = extract<31:24>(v8439)
  t509 = extract<23:16>(v8439)
  t510 = extract<15:8>(v8439)
  t511 = extract<7:0>(v8580)
  t512 = (0x2 * extract<7:0>(v8580))
  t513 = (0x3 * extract<7:0>(v8580))
  t514 = (0x4 * extract<7:0>(v8580))
  t515 = (0x5 * extract<7:0>(v8580))
  t516 = (0x6 * extract<7:0>(v8580))
  t517 = (0x7 * extract<7:0>(v8580))
  t518 = (0x8 * extract<7:0>(v8580))
  t519 = (0x9 * extract<7:0>(v8580))
  t520 = (0xa * extract<7:0>(v8580))
  t521 = (0xb * extract<7:0>(v8580))
  t522 = (0xc * extract<7:0>(v8580))
  t523 = (0xd * extract<7:0>(v8580))
  t524 = (0xe * extract<7:0>(v8580))
  t525 = (0xf * extract<7:0>(v8580))
  t526 = (0x10 * extract<7:0>(v8580))
  t527 = (0x11 * extract<7:0>(v8580))
  t528 = (0x12 * extract<7:0>(v8580))
  t529 = (0x13 * extract<7:0>(v8580))
  t530 = (0x14 * extract<7:0>(v8580))
  t531 = (0x15 * extract<7:0>(v8580))
  t532 = (0x16 * extract<7:0>(v8580))
  t533 = (0x17 * extract<7:0>(v8580))
  t534 = (0x18 * extract<7:0>(v8580))
  t535 = (0x19 * extract<7:0>(v8580))
  t536 = (0x1a * extract<7:0>(v8580))
  t537 = (0x1b * extract<7:0>(v8580))
  t538 = (0x1c * extract<7:0>(v8580))
  t539 = (0x1d * extract<7:0>(v8580))
  t540 = (0x1e * extract<7:0>(v8580))
  t541 = (0x1f * extract<7:0>(v8580))
  t542 = (0x20 * extract<7:0>(v8580))
  t543 = (0x21 * extract<7:0>(v8580))
  t544 = (0x22 * extract<7:0>(v8580))
  t545 = (0x23 * extract<7:0>(v8580))
  t546 = (0x24 * extract<7:0>(v8580))
  t547 = (0x25 * extract<7:0>(v8580))
  t548 = (0x26 * extract<7:0>(v8580))
  t549 = (0x27 * extract<7:0>(v8580))
  t550 = (0x28 * extract<7:0>(v8580))
  t551 = (0x29 * extract<7:0>(v8580))
  t552 = (0x2a * extract<7:0>(v8580))
  t553 = (0x2b * extract<7:0>(v8580))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ee71aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14244d419: mov rbp, rsp
    rbp = v2783;

    // 0x14244d423: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x14244d4a9: mov r8, rcx
    r8 = v2944;

    // 0x14244d4ac: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14244d4c8: mov rcx, rsi
    rcx = v2959;

    // 0x14244d4cb: mov r9, rsi
    r9 = v2959;

    // 0x14244d4d5: mov rsi, rax
    rsi = v2948;

    // 0x14244d4dc: mov rax, rcx
    rax = v2965;

    // 0x14244d4fb: imul rax, rcx
    rax = v3009;

    // 0x14244d4ff: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14244d514: mov rax, rcx
    rax = v3043;

    // 0x14244d517: sub rax, r9
    rax = t1;

    // 0x14244d55a: add rcx, rax
    rcx = t2;

    // 0x14244d567: add r13, rcx
    r13 = t3;

    // 0x14244d56a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14244d572: mov rdx, rax
    rdx = v3180;

    // 0x14244d575: mov rcx, rax
    rcx = v3180;

    // 0x14244d5a3: mov r10, rdx
    r10 = v3235;

    // 0x14244d5bd: mov rax, r14
    rax = v3256;

    // 0x14244d5d0: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14244d5e9: mov r12, rsi
    r12 = v3284;

    // 0x14244d5ec: xor r12, r9
    r12 = v3286;

    // 0x14244d5f3: mov rcx, r12
    rcx = v3308;

    // 0x14244d5fa: mov r11, r12
    r11 = v3308;

    // 0x14244d611: mov rdx, rsi
    rdx = v3284;

    // 0x14244d614: xor rdx, r12
    rdx = v3344;

    // 0x14244d61b: mov rcx, rdx
    rcx = v3355;

    // 0x14244d622: mov rax, rdx
    rax = v3355;

    // 0x14244d675: mov r9, rsi
    r9 = v3284;

    // 0x14244d678: mov r10, rsi
    r10 = v3284;

    // 0x14244d67f: xor r9, rax
    r9 = v3456;

    // 0x14244d686: mov rcx, r9
    rcx = v3480;

    // 0x14244d68d: mov r12, r9
    r12 = v3480;

    // 0x14244d6b2: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x14244d6b9: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14244d6c3: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14244d6ce: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14244d6e4: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x14244d6ec: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14244d6fa: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14244d708: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14244d713: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14244d73a: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14244d748: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x14244d782: mov rax, qword ptr [rbp - 0x20]
    rax = v3082;

    // 0x14244d7a5: xor r10, rax
    r10 = v3778;

    // 0x14244d7ac: mov rcx, r10
    rcx = v3787;

    // 0x14244d7b3: mov r9, r10
    r9 = v3787;

    // 0x14244d7ea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3197;

    // 0x14244d7f1: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3420;

    // 0x14244d7f8: sub r8, r9
    r8 = v3878;

    // 0x14244d80d: imul rbx, rax
    rbx = v3276;

    // 0x14244d811: mov rdi, rax
    rdi = v3908;

    // 0x14244d827: mov r8, rcx
    r8 = v3876;

    // 0x14244d857: lea r8, [r9 + rsi]
    r8 = v3740;

    // 0x14244d85f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2898;

    // 0x14244d867: add rsi, rcx
    rsi = v3740;

    // 0x14244d86e: sub rax, rcx
    rax = v3985;

    // 0x14244d882: imul rdx, rdi
    rdx = v3977;

    // 0x14244d889: mov r11, rcx
    r11 = v4064;

    // 0x14244d899: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2965;

    // 0x14244d8ad: mov r12, qword ptr [rbp - 0x28]
    r12 = v2868;

    // 0x14244d8b5: add rdx, rax
    rdx = v4076;

    // 0x14244d8c8: mov rsi, rdx
    rsi = v4109;

    // 0x14244d8e5: mov r8, qword ptr [rbp - 0x50]
    r8 = v2948;

    // 0x14244d8f6: mov r9, rdx
    r9 = v4167;

    // 0x14244d906: imul rdx, rdi
    rdx = v4179;

    // 0x14244d914: mov rdi, r14
    rdi = v4006;

    // 0x14244d917: sub rcx, rax
    rcx = v4199;

    // 0x14244d92a: add rsi, rax
    rsi = v4231;

    // 0x14244d92d: mov r14, qword ptr [rbp - 0x58]
    r14 = v2946;

    // 0x14244d935: add rsi, rdx
    rsi = v4239;

    // 0x14244d97d: sub rcx, rsi
    rcx = v4321;

    // 0x14244d994: add rax, rsi
    rax = v4347;

    // 0x14244d9a4: mov r9, rcx
    r9 = v4365;

    // 0x14244d9b1: mov r8, qword ptr [rbp - 0x60]
    r8 = v3284;

    // 0x14244d9b5: mov rdi, r8
    rdi = v4377;

    // 0x14244d9b8: xor rdi, rsi
    rdi = v4375;

    // 0x14244d9bf: mov rcx, rdi
    rcx = v4388;

    // 0x14244d9c6: mov rax, rdi
    rax = v4388;

    // 0x14244d9d4: add r9, rdx
    r9 = v4373;

    // 0x14244d9ef: mov rsi, r8
    rsi = v4377;

    // 0x14244d9f2: mov rbx, r8
    rbx = v4377;

    // 0x14244d9f5: xor rsi, rdx
    rsi = v4451;

    // 0x14244d9fc: mov rcx, rsi
    rcx = v4464;

    // 0x14244da03: mov r10, rsi
    r10 = v4464;

    // 0x14244da17: xor r8, rdi
    r8 = v4493;

    // 0x14244da1e: mov rcx, r8
    rcx = v4502;

    // 0x14244da25: mov r9, r8
    r9 = v4502;

    // 0x14244da57: mov rsi, rbx
    rsi = v4455;

    // 0x14244da5a: xor rsi, rdx
    rsi = v4569;

    // 0x14244da61: mov rcx, rsi
    rcx = v4580;

    // 0x14244da68: mov r8, rsi
    r8 = v4580;

    // 0x14244dac2: mov r8, rbx
    r8 = v4455;

    // 0x14244dac5: xor r8, rdi
    r8 = v4699;

    // 0x14244dacc: mov rcx, r8
    rcx = v4710;

    // 0x14244dad3: mov r9, r8
    r9 = v4710;

    // 0x14244daf9: mov r9, rcx
    r9 = v4774;

    // 0x14244db06: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3602;

    // 0x14244db0a: mov r8, rdx
    r8 = v4780;

    // 0x14244db0d: xor r8, rax
    r8 = t4;

    // 0x14244db10: imul r8, rax
    r8 = t5;

    // 0x14244db14: mov rcx, r8
    rcx = v4791;

    // 0x14244db17: shr rcx, 0x3c
    rcx = t6;

    // 0x14244db1b: mov rdi, r8
    rdi = v4791;

    // 0x14244db1e: shr rdi, 0x20
    rdi = t7;

    // 0x14244db22: shr rdi, cl
    rdi = t8;

    // 0x14244db28: mov r10, r9
    r10 = v4820;

    // 0x14244db32: xor rdi, r8
    rdi = t9;

    // 0x14244db35: imul rdi, rax
    rdi = t10;

    // 0x14244db43: mov r8, rdx
    r8 = v4780;

    // 0x14244db46: xor r8, rsi
    r8 = t11;

    // 0x14244db49: imul r8, rsi
    r8 = t12;

    // 0x14244db4d: mov rcx, r8
    rcx = v4862;

    // 0x14244db50: shr rcx, 0x3c
    rcx = t13;

    // 0x14244db54: mov rax, r8
    rax = v4862;

    // 0x14244db57: shr rax, 0x20
    rax = t14;

    // 0x14244db5b: shr rax, cl
    rax = t15;

    // 0x14244db5e: xor rax, r8
    rax = t16;

    // 0x14244db61: imul rax, rsi
    rax = t17;

    // 0x14244db65: xor rdi, rax
    rdi = t18;

    // 0x14244db72: mov r9, rdx
    r9 = v4780;

    // 0x14244db75: xor r9, r8
    r9 = t19;

    // 0x14244db78: imul r9, r8
    r9 = t20;

    // 0x14244db7c: mov rcx, r9
    rcx = v4920;

    // 0x14244db7f: shr rcx, 0x3c
    rcx = t21;

    // 0x14244db83: mov rsi, r9
    rsi = v4920;

    // 0x14244db86: shr rsi, 0x20
    rsi = t22;

    // 0x14244db8a: shr rsi, cl
    rsi = t23;

    // 0x14244db97: xor rcx, rdi
    rcx = t24;

    // 0x14244db9a: mov r11, rcx
    r11 = v4951;

    // 0x14244dba4: xor rsi, r9
    rsi = t25;

    // 0x14244dba7: imul rsi, r8
    rsi = t26;

    // 0x14244dbab: xor rsi, rax
    rsi = t27;

    // 0x14244dbb8: mov r8, rdx
    r8 = v4780;

    // 0x14244dbbb: xor r8, rdi
    r8 = t28;

    // 0x14244dbbe: imul r8, rdi
    r8 = t29;

    // 0x14244dbc2: mov rcx, r8
    rcx = v5000;

    // 0x14244dbc5: shr rcx, 0x3c
    rcx = t30;

    // 0x14244dbc9: mov r9, r8
    r9 = v5000;

    // 0x14244dbcc: shr r9, 0x20
    r9 = t31;

    // 0x14244dbd0: shr r9, cl
    r9 = t32;

    // 0x14244dbdd: xor rcx, rsi
    rcx = t33;

    // 0x14244dbe0: mov rbx, rcx
    rbx = v5031;

    // 0x14244dbea: xor r9, r8
    r9 = t34;

    // 0x14244dbed: imul r9, rdi
    r9 = t35;

    // 0x14244dbf1: xor r9, rax
    r9 = t36;

    // 0x14244dbfe: xor rcx, r9
    rcx = t37;

    // 0x14244dc01: mov rdi, rcx
    rdi = v5071;

    // 0x14244dc1b: mov r10, r12
    r10 = v4103;

    // 0x14244dc2f: sub rsi, r14
    rsi = v5130;

    // 0x14244dc36: mov rcx, rbx
    rcx = v5038;

    // 0x14244dc39: or rcx, r11
    rcx = t38;

    // 0x14244dc3f: or rcx, rdi
    rcx = t39;

    // 0x14244dc42: sete r12b
    r12 = t40;

    // 0x14244dc50: xor rdx, rdi
    rdx = t41;

    // 0x14244dc53: imul rdx, rdi
    rdx = t42;

    // 0x14244dc57: mov rcx, rdx
    rcx = v5178;

    // 0x14244dc5a: shr rcx, 0x3c
    rcx = t43;

    // 0x14244dc5e: mov r9, rdx
    r9 = v5178;

    // 0x14244dc61: shr r9, 0x20
    r9 = t44;

    // 0x14244dc65: shr r9, cl
    r9 = t45;

    // 0x14244dc6b: xor r9, rdx
    r9 = t46;

    // 0x14244dc6e: imul r9, rdi
    r9 = t47;

    // 0x14244dc72: xor r9, rax
    r9 = t48;

    // 0x14244dc75: add rsi, r14
    rsi = v5091;

    // 0x14244dc78: sub r9, rsi
    r9 = v5225;

    // 0x14244dc85: add rdx, r9
    rdx = t49;

    // 0x14244dc8c: add rdx, rsi
    rdx = v5232;

    // 0x14244dc99: mov r10, qword ptr [rbp - 0x40]
    r10 = v3654;

    // 0x14244dc9d: mov rax, r10
    rax = v5272;

    // 0x14244dca0: xor rax, rdi
    rax = t50;

    // 0x14244dca3: imul rax, rdi
    rax = t51;

    // 0x14244dca7: mov rcx, rax
    rcx = v5283;

    // 0x14244dcaa: shr rcx, 0x3c
    rcx = t52;

    // 0x14244dcae: mov rsi, rax
    rsi = v5283;

    // 0x14244dcb1: shr rsi, 0x20
    rsi = t53;

    // 0x14244dcb5: shr rsi, cl
    rsi = t54;

    // 0x14244dcb8: xor rsi, rax
    rsi = t55;

    // 0x14244dcc5: mov r9, r10
    r9 = v5272;

    // 0x14244dcc8: xor r9, r8
    r9 = t56;

    // 0x14244dccb: imul r9, r8
    r9 = t57;

    // 0x14244dccf: mov rcx, r9
    rcx = v5330;

    // 0x14244dcd2: shr rcx, 0x3c
    rcx = t58;

    // 0x14244dcd6: mov rax, r9
    rax = v5330;

    // 0x14244dcd9: shr rax, 0x20
    rax = t59;

    // 0x14244dcdd: shr rax, cl
    rax = t60;

    // 0x14244dce0: imul rsi, rdi
    rsi = t61;

    // 0x14244dce4: xor rax, r9
    rax = t62;

    // 0x14244dce7: imul rax, r8
    rax = t63;

    // 0x14244dceb: xor rsi, rax
    rsi = t64;

    // 0x14244dcf8: mov r8, r10
    r8 = v5272;

    // 0x14244dcfb: xor r8, rdi
    r8 = t65;

    // 0x14244dcfe: imul r8, rdi
    r8 = t66;

    // 0x14244dd02: mov rcx, r8
    rcx = v5392;

    // 0x14244dd05: shr rcx, 0x3c
    rcx = t67;

    // 0x14244dd09: mov r9, r8
    r9 = v5392;

    // 0x14244dd0c: shr r9, 0x20
    r9 = t68;

    // 0x14244dd10: shr r9, cl
    r9 = t69;

    // 0x14244dd1d: xor rcx, rsi
    rcx = t70;

    // 0x14244dd20: xor r9, r8
    r9 = t71;

    // 0x14244dd23: imul r9, rdi
    r9 = t72;

    // 0x14244dd27: xor r9, rax
    r9 = t73;

    // 0x14244dd34: xor rdi, r9
    rdi = t74;

    // 0x14244dd3a: mov r9, qword ptr [rbp - 0x18]
    r9 = v2898;

    // 0x14244dd4b: sub rsi, rdx
    rsi = v5468;

    // 0x14244dd5a: or rdi, rcx
    rdi = t75;

    // 0x14244dd5d: sete dil
    rdi = t76;

    // 0x14244dd61: and dil, r9b
    rdi = t77;

    // 0x14244dd6e: mov r11, r10
    r11 = v5272;

    // 0x14244dd71: mov r9, r10
    r9 = v5272;

    // 0x14244dd74: xor r9, r8
    r9 = t78;

    // 0x14244dd77: imul r9, r8
    r9 = t79;

    // 0x14244dd7b: mov rcx, r9
    rcx = v5524;

    // 0x14244dd7e: shr rcx, 0x3c
    rcx = t80;

    // 0x14244dd82: mov r10, r9
    r10 = v5524;

    // 0x14244dd85: shr r10, 0x20
    r10 = t81;

    // 0x14244dd89: shr r10, cl
    r10 = t82;

    // 0x14244dd8c: xor r10, r9
    r10 = t83;

    // 0x14244dd8f: imul r10, r8
    r10 = t84;

    // 0x14244dd93: xor r10, rax
    r10 = t85;

    // 0x14244dda6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3993;

    // 0x14244ddaf: sete r8b
    r8 = t86;

    // 0x14244ddb3: mov r10, r8
    r10 = v5592;

    // 0x14244ddc0: mov r9, r11
    r9 = v5513;

    // 0x14244ddc3: xor r9, r8
    r9 = t87;

    // 0x14244ddc6: imul r9, r8
    r9 = t88;

    // 0x14244ddca: mov rcx, r9
    rcx = v5607;

    // 0x14244ddcd: shr rcx, 0x3c
    rcx = t89;

    // 0x14244ddd1: mov rbx, r9
    rbx = v5607;

    // 0x14244ddd4: shr rbx, 0x20
    rbx = t90;

    // 0x14244ddd8: shr rbx, cl
    rbx = t91;

    // 0x14244dde2: mov r13, r10
    r13 = v5638;

    // 0x14244dde9: xor rbx, r9
    rbx = t92;

    // 0x14244ddec: imul rbx, r8
    rbx = t93;

    // 0x14244ddf0: xor rbx, rax
    rbx = t94;

    // 0x14244ddfa: mov rdi, rbx
    rdi = v5669;

    // 0x14244ddfd: sub rdi, rdx
    rdi = v5687;

    // 0x14244de00: sub rdi, rsi
    rdi = v5689;

    // 0x14244de0d: mov r11, r14
    r11 = v5590;

    // 0x14244de10: mov r10, r14
    r10 = v5590;

    // 0x14244de1a: mov rcx, r10
    rcx = v5718;

    // 0x14244de21: mov r8, r10
    r8 = v5718;

    // 0x14244de28: shr r8, cl
    r8 = v5733;

    // 0x14244de35: add rax, rdi
    rax = t95;

    // 0x14244de49: mov r10, r14
    r10 = v5590;

    // 0x14244de53: mov rcx, r10
    rcx = v5779;

    // 0x14244de5a: mov rdi, r10
    rdi = v5779;

    // 0x14244de92: mov r9, r14
    r9 = v5590;

    // 0x14244de9c: mov rcx, r9
    rcx = v5870;

    // 0x14244dea3: mov rbx, r9
    rbx = v5870;

    // 0x14244dece: mov rbx, r14
    rbx = v5590;

    // 0x14244ded8: mov rcx, rbx
    rcx = v5937;

    // 0x14244dedf: mov r14, rbx
    r14 = v5937;

    // 0x14244df15: mov r10, qword ptr [rbp - 0x60]
    r10 = v3284;

    // 0x14244df19: xor r10, r9
    r10 = v6016;

    // 0x14244df20: mov rcx, r10
    rcx = v6027;

    // 0x14244df27: mov r14, r10
    r14 = v6027;

    // 0x14244df47: add rcx, rdx
    rcx = v5262;

    // 0x14244df4a: mov r9, r14
    r9 = v6067;

    // 0x14244df4d: sub r9, rdx
    r9 = v6095;

    // 0x14244df50: sub r9, rsi
    r9 = v6097;

    // 0x14244df53: sub r9, rax
    r9 = v6105;

    // 0x14244df60: sub rax, rcx
    rax = v6121;

    // 0x14244df63: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2946;

    // 0x14244df6d: sub r9, rax
    r9 = v6113;

    // 0x14244df7d: add rcx, qword ptr [rbp - 0xd0]
    rcx = v3550;

    // 0x14244df84: add rcx, rax
    rcx = v6162;

    // 0x14244df94: mov r13, qword ptr [rbp - 0x20]
    r13 = v3919;

    // 0x14244df9f: add rax, rdx
    rax = v6180;

    // 0x14244dfc0: or r12, qword ptr [rbp - 0x78]
    r12 = v5112;

    // 0x14244dfc8: xor rax, qword ptr [rbp - 0x68]
    rax = t96;

    // 0x14244dfcc: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3563;

    // 0x14244dfd3: sub r10, rax
    r10 = t97;

    // 0x14244dfda: add rax, r12
    rax = v6257;

    // 0x14244dfe6: mov rsi, r11
    rsi = v5707;

    // 0x14244dfec: sub rsi, rax
    rsi = t98;

    // 0x14244dffc: mov r9, r11
    r9 = v5707;

    // 0x14244dfff: mov r14, r11
    r14 = v5707;

    // 0x14244e008: add r12, rsi
    r12 = v6320;

    // 0x14244e00b: sub r10, r12
    r10 = v6266;

    // 0x14244e00e: sub r9, rax
    r9 = t99;

    // 0x14244e011: add rax, rsi
    rax = v6278;

    // 0x14244e014: sub r9, rsi
    r9 = v6368;

    // 0x14244e017: mov rcx, r10
    rcx = v6360;

    // 0x14244e01a: mov r12, qword ptr [rbp - 0x18]
    r12 = v5638;

    // 0x14244e022: add rax, rcx
    rax = v6376;

    // 0x14244e025: sub r9, rcx
    r9 = v6384;

    // 0x14244e028: sub r10, rcx
    r10 = v6360;

    // 0x14244e02f: mov r11, rbx
    r11 = v6133;

    // 0x14244e036: add rax, r9
    rax = v6400;

    // 0x14244e039: mov rcx, r10
    rcx = v6416;

    // 0x14244e03c: sub rcx, r9
    rcx = v6449;

    // 0x14244e043: add rcx, rax
    rcx = v6441;

    // 0x14244e04d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3576;

    // 0x14244e054: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3654;

    // 0x14244e058: sub rcx, rsi
    rcx = t100;

    // 0x14244e063: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5846;

    // 0x14244e069: or rdx, qword ptr [rbp - 0x98]
    rdx = v2838;

    // 0x14244e07f: or rdi, r12
    rdi = v6537;

    // 0x14244e084: mov r15, rdi
    r15 = v6544;

    // 0x14244e08c: imul rax, rcx
    rax = v6486;

    // 0x14244e090: add rax, rsi
    rax = t101;

    // 0x14244e09a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3284;

    // 0x14244e09e: mov rax, qword ptr [rbp - 0x38]
    rax = v3602;

    // 0x14244e0a2: sub rax, rsi
    rax = v6594;

    // 0x14244e0a5: or rdx, r13
    rdx = v6519;

    // 0x14244e0ac: imul rdx, rax
    rdx = v6596;

    // 0x14244e0b0: mov rdi, rdx
    rdi = v6622;

    // 0x14244e0b3: mov r9, r14
    r9 = v6341;

    // 0x14244e0b6: mov rcx, r14
    rcx = v6341;

    // 0x14244e0b9: mov r10, qword ptr [rbp - 0x128]
    r10 = v3615;

    // 0x14244e0c0: or rcx, r10
    rcx = t102;

    // 0x14244e0c3: lea rax, [r14 + r10]
    rax = t103;

    // 0x14244e0c7: mov rdx, rax
    rdx = v6641;

    // 0x14244e0ca: sub rax, rcx
    rax = t104;

    // 0x14244e0cd: add rdi, rsi
    rdi = v6626;

    // 0x14244e0de: mov rsi, r14
    rsi = v6341;

    // 0x14244e0e4: and rdx, rcx
    rdx = t105;

    // 0x14244e0e7: mov rdi, r10
    rdi = v6632;

    // 0x14244e0ea: shr rdi, 0x28
    rdi = t106;

    // 0x14244e0ee: mov r8, r14
    r8 = v6341;

    // 0x14244e0f8: or ebx, edi
    rbx = t107;

    // 0x14244e0fd: adc r8d, edi
    r8 = t108;

    // 0x14244e100: and rax, rcx
    rax = t109;

    // 0x14244e106: sbb r8d, ebx
    r8 = t110;

    // 0x14244e109: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4012;

    // 0x14244e10d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4640;

    // 0x14244e11c: shl r8, 0x28
    r8 = t111;

    // 0x14244e120: or r8, rax
    r8 = t112;

    // 0x14244e123: mov eax, r10d
    rax = t113;

    // 0x14244e126: or eax, r9d
    rax = t114;

    // 0x14244e129: add r14d, r10d
    r14 = t115;

    // 0x14244e12c: mov edi, r14d
    rdi = t115;

    // 0x14244e12f: sub r14d, eax
    r14 = t116;

    // 0x14244e132: mov rcx, r10
    rcx = v6632;

    // 0x14244e135: sub rcx, r8
    rcx = t117;

    // 0x14244e138: mov rax, r11
    rax = v6428;

    // 0x14244e13b: or rax, r13
    rax = v6190;

    // 0x14244e145: or rax, r15
    rax = v6553;

    // 0x14244e14c: imul rcx, rax
    rcx = v6823;

    // 0x14244e150: add rcx, r8
    rcx = t118;

    // 0x14244e15a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3628;

    // 0x14244e161: sub rax, r8
    rax = t119;

    // 0x14244e16b: imul r15, rax
    r15 = v6894;

    // 0x14244e178: mov ecx, r10d
    rcx = t120;

    // 0x14244e17b: and ecx, esi
    rcx = t121;

    // 0x14244e17d: and edi, esi
    rdi = t122;

    // 0x14244e17f: and r14d, esi
    r14 = t123;

    // 0x14244e182: mov r11, r9
    r11 = v6628;

    // 0x14244e189: mov rax, r10
    rax = v6632;

    // 0x14244e18c: shr rax, 0x1e
    rax = t124;

    // 0x14244e190: mov r15d, eax
    r15 = t125;

    // 0x14244e193: and r15d, esi
    r15 = t126;

    // 0x14244e196: lea ebx, [r11 + rax]
    rbx = t127;

    // 0x14244e19a: or eax, r11d
    rax = t128;

    // 0x14244e1a1: seta dl
    rdx = t129;

    // 0x14244e1a9: seta cl
    rcx = t130;

    // 0x14244e1b6: mov r12, qword ptr [rbp - 0x118]
    r12 = v4253;

    // 0x14244e1bd: mov r13, qword ptr [rbp - 0x110]
    r13 = v4421;

    // 0x14244e1c8: add ebx, edx
    rbx = t131;

    // 0x14244e1ca: mov edi, ebx
    rdi = t131;

    // 0x14244e1cc: and edi, esi
    rdi = t132;

    // 0x14244e1ce: sub ebx, eax
    rbx = t133;

    // 0x14244e1d0: sub ebx, ecx
    rbx = t134;

    // 0x14244e1d2: and esi, ebx
    rsi = t135;

    // 0x14244e1d4: shl rbx, 0x1e
    rbx = t136;

    // 0x14244e1d8: or r14, rbx
    r14 = t137;

    // 0x14244e1db: shr r10, 0x3c
    r10 = t138;

    // 0x14244e1e6: or bl, r10b
    rbx = t139;

    // 0x14244e1ec: seta r15b
    r15 = t140;

    // 0x14244e1f0: add r11d, edx
    r11 = t141;

    // 0x14244e1fa: sete r11b
    r11 = t142;

    // 0x14244e1fe: and dl, r11b
    rdx = t143;

    // 0x14244e201: or dl, r15b
    rdx = t144;

    // 0x14244e206: seta sil
    rsi = t145;

    // 0x14244e20a: add eax, ecx
    rax = t146;

    // 0x14244e20c: neg eax
    rax = t147;

    // 0x14244e213: sete al
    rax = t148;

    // 0x14244e216: add r9b, r10b
    r9 = t149;

    // 0x14244e219: add r9b, dl
    r9 = t150;

    // 0x14244e21c: and cl, al
    rcx = t151;

    // 0x14244e21e: or cl, sil
    rcx = t152;

    // 0x14244e221: add cl, bl
    rcx = t153;

    // 0x14244e223: sub r9b, cl
    r9 = t154;

    // 0x14244e230: and rax, r14
    rax = t155;

    // 0x14244e233: movzx ecx, r9b
    rcx = t156;

    // 0x14244e237: shl rcx, 0x3c
    rcx = t157;

    // 0x14244e23b: sub rax, r8
    rax = t158;

    // 0x14244e23e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6913;

    // 0x14244e242: sub rax, rdx
    rax = t159;

    // 0x14244e245: add rax, rcx
    rax = t160;

    // 0x14244e248: lea rcx, [rdx + r8]
    rcx = t161;

    // 0x14244e24c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6894;

    // 0x14244e253: sub rdi, rdx
    rdi = t162;

    // 0x14244e256: mov r9, qword ptr [rbp - 0x30]
    r9 = v6133;

    // 0x14244e25e: add rcx, rax
    rcx = v7301;

    // 0x14244e261: sub rdi, rax
    rdi = v7305;

    // 0x14244e269: add rdi, rcx
    rdi = v7319;

    // 0x14244e26c: mov rax, qword ptr [rbp - 0xf0]
    rax = v5071;

    // 0x14244e273: or rax, qword ptr [rbp - 0xf8]
    rax = t163;

    // 0x14244e27a: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3043;

    // 0x14244e281: mov r8, qword ptr [rbp - 0x130]
    r8 = v3706;

    // 0x14244e288: sub rdx, r8
    rdx = t164;

    // 0x14244e28b: mov cl, byte ptr [rbp - 2]
    rcx = t165;

    // 0x14244e293: or rax, qword ptr [rbp - 0x100]
    rax = t166;

    // 0x14244e29a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x14244e2a1: mov rax, qword ptr [rbp - 0x48]
    rax = v6201;

    // 0x14244e2a9: mov rax, qword ptr [rbp - 0xa8]
    rax = v6463;

    // 0x14244e2b5: mov rax, qword ptr [rbp - 0x98]
    rax = v6573;

    // 0x14244e2c1: mov rax, qword ptr [rbp - 0x10]
    rax = v6653;

    // 0x14244e2ca: mov rax, qword ptr [rbp - 0x88]
    rax = v6873;

    // 0x14244e2d9: setne al
    rax = t167;

    // 0x14244e2dc: or al, cl
    rax = t168;

    // 0x14244e2de: and al, bl
    rax = t169;

    // 0x14244e2e0: movzx esi, al
    rsi = t170;

    // 0x14244e2e3: or rsi, qword ptr [rbp - 0x28]
    rsi = v7471;

    // 0x14244e2e7: or rsi, qword ptr [rbp - 0x18]
    rsi = v7473;

    // 0x14244e2eb: or rsi, qword ptr [rbp - 0x90]
    rsi = v7480;

    // 0x14244e2f2: imul rsi, rdx
    rsi = t171;

    // 0x14244e2f6: add rsi, r8
    rsi = t172;

    // 0x14244e2f9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3641;

    // 0x14244e2fd: mov rax, qword ptr [rbp - 0x138]
    rax = v3721;

    // 0x14244e304: sub rcx, rax
    rcx = v7506;

    // 0x14244e307: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7510;

    // 0x14244e30c: add rcx, rax
    rcx = v7518;

    // 0x14244e313: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3115;

    // 0x14244e317: mov r11, qword ptr [rbp - 0x148]
    r11 = v3680;

    // 0x14244e31e: sub rbx, r11
    rbx = v7541;

    // 0x14244e321: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3134;

    // 0x14244e328: mov r13, qword ptr [rbp - 0x150]
    r13 = v3667;

    // 0x14244e32f: sbb r15, r13
    r15 = v7553;

    // 0x14244e346: add rbx, r11
    rbx = v7543;

    // 0x14244e349: mov r8, r15
    r8 = v7576;

    // 0x14244e35e: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3765;

    // 0x14244e371: mov r14, qword ptr [rbp - 0x60]
    r14 = v3284;

    // 0x14244e375: mov r9, r14
    r9 = v7642;

    // 0x14244e378: xor r9, rax
    r9 = v7640;

    // 0x14244e37f: mov rcx, r9
    rcx = v7653;

    // 0x14244e386: mov rdx, r9
    rdx = v7653;

    // 0x14244e39d: xor r14, r9
    r14 = v7689;

    // 0x14244e3a4: mov rcx, r14
    rcx = v7698;

    // 0x14244e3ab: mov r10, r14
    r10 = v7698;

    // 0x14244e3fb: sub rax, r11
    rax = v7766;

    // 0x14244e3fe: sbb r9, r13
    r9 = v7781;

    // 0x14244e409: sub rax, qword ptr [rbp - 0x70]
    rax = v7789;

    // 0x14244e40d: sbb r9, r15
    r9 = v7797;

    // 0x14244e410: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7522;

    // 0x14244e43e: add rcx, rbx
    rcx = v7595;

    // 0x14244e454: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3589;

    // 0x14244e45b: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3693;

    // 0x14244e462: sub rdi, rsi
    rdi = t173;

    // 0x14244e46f: mov r8, qword ptr [rbp - 0x120]
    r8 = v4820;

    // 0x14244e484: add rax, rcx
    rax = v7931;

    // 0x14244e487: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6239;

    // 0x14244e493: mov r11, qword ptr [rbp - 0x40]
    r11 = v6763;

    // 0x14244e49a: add rsi, rdx
    rsi = v7911;

    // 0x14244e49d: sub r11, rdx
    r11 = v7953;

    // 0x14244e4a0: sub rdi, rdx
    rdi = v7915;

    // 0x14244e4a3: mov rdx, r11
    rdx = v7969;

    // 0x14244e4a6: mov r9, qword ptr [rbp - 0x28]
    r9 = v5478;

    // 0x14244e4ae: add rsi, rdx
    rsi = v7961;

    // 0x14244e4b1: sub rdi, rdx
    rdi = v7977;

    // 0x14244e4b4: sub r11, rdx
    r11 = v7969;

    // 0x14244e4b7: mov rdx, rdi
    rdx = v8001;

    // 0x14244e4ba: mov r10, qword ptr [rbp - 0x18]
    r10 = v5638;

    // 0x14244e4c2: add rsi, rdx
    rsi = v7993;

    // 0x14244e4c5: sub r11, rdx
    r11 = v8009;

    // 0x14244e4c8: sub rdi, rdx
    rdi = v8001;

    // 0x14244e4cb: mov rdx, rdi
    rdx = v8041;

    // 0x14244e4ce: mov r14, qword ptr [rbp - 0x30]
    r14 = v6133;

    // 0x14244e4d6: add rsi, r11
    rsi = v8025;

    // 0x14244e4d9: sub rdx, r11
    rdx = v8049;

    // 0x14244e4dc: mov r11, qword ptr [rbp - 0x20]
    r11 = v6190;

    // 0x14244e4e4: add rdx, rsi
    rdx = v8057;

    // 0x14244e4ef: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4655;

    // 0x14244e4f6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5669;

    // 0x14244e4fd: sub rsi, rdi
    rsi = t174;

    // 0x14244e50a: add rdx, rsi
    rdx = t175;

    // 0x14244e511: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6067;

    // 0x14244e51b: sub rsi, rdx
    rsi = v8126;

    // 0x14244e51e: mov rbx, rsi
    rbx = v8134;

    // 0x14244e535: add rdi, rdx
    rdi = v8154;

    // 0x14244e549: add rdx, rsi
    rdx = v8172;

    // 0x14244e562: sub rcx, rax
    rcx = v7927;

    // 0x14244e56f: add rsi, rcx
    rsi = v8217;

    // 0x14244e576: sub rcx, rsi
    rcx = v8209;

    // 0x14244e583: add rdi, rcx
    rdi = v8239;

    // 0x14244e58a: sub rcx, rdi
    rcx = v8231;

    // 0x14244e597: add r8, rcx
    r8 = v8261;

    // 0x14244e59e: sub rcx, r8
    rcx = v8253;

    // 0x14244e5ab: add r9, rcx
    r9 = v8283;

    // 0x14244e5b2: add rdx, qword ptr [rbp - 0xd8]
    rdx = v3180;

    // 0x14244e5b9: add rdx, rax
    rdx = v8297;

    // 0x14244e5bc: add rdx, rsi
    rdx = v8305;

    // 0x14244e5bf: add rdx, rdi
    rdx = v8313;

    // 0x14244e5c2: add rdx, r8
    rdx = v8321;

    // 0x14244e5c5: add rdx, r9
    rdx = v8329;

    // 0x14244e5e0: pop rbp
    rbp = v2057;

    // 0x14048ca2e: mov rsp, r12
    rsp = v7386;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7401;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7414;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7427;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7440;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7339;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7498;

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
    rbx = v7832;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8079;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8389;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8389;

    // 0x140016112: imul r9, r8
    r9 = t176;

    // 0x140016116: mov r10, r9
    r10 = v8505;

    // 0x140016119: shr r10, 0x20
    r10 = t177;

    // 0x14001611d: mov rcx, r9
    rcx = v8505;

    // 0x140016120: shr rcx, 0x3c
    rcx = t178;

    // 0x140016124: shr r10, cl
    r10 = t179;

    // 0x140016127: xor r10, r9
    r10 = t180;

    // 0x14001612a: imul r10, r8
    r10 = t181;

    // 0x14001612e: xor r10, rax
    r10 = t182;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t183;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t184;

    // 0x140016155: xor rcx, rax
    rcx = t185;

    // 0x140016158: xor rcx, rdx
    rcx = t186;

    // 0x140016165: imul rax, r10
    rax = t187;

    // 0x140016170: sub rdx, rax
    rdx = t188;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t189;
    *(uint8_t*)0x7fff001fee4e = t190;
    *(uint8_t*)0x7fff001fee4d = t191;
    *(uint8_t*)0x7fff001fee4c = t192;
    *(uint8_t*)0x7fff001fee4b = t193;
    *(uint8_t*)0x7fff001fee4a = t194;
    *(uint8_t*)0x7fff001fee49 = t195;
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
    *(uint8_t*)0x7fff001fee77 = t196;
    *(uint8_t*)0x7fff001fee76 = t197;
    *(uint8_t*)0x7fff001fee75 = t198;
    *(uint8_t*)0x7fff001fee74 = t199;
    *(uint8_t*)0x7fff001fee73 = t200;
    *(uint8_t*)0x7fff001fee72 = t201;
    *(uint8_t*)0x7fff001fee71 = t202;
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
    *(uint8_t*)0x7fff001fee97 = t203;
    *(uint8_t*)0x7fff001fee96 = t204;
    *(uint8_t*)0x7fff001fee95 = t205;
    *(uint8_t*)0x7fff001fee94 = t206;
    *(uint8_t*)0x7fff001fee93 = t207;
    *(uint8_t*)0x7fff001fee92 = t208;
    *(uint8_t*)0x7fff001fee91 = t209;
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
    *(uint8_t*)0x7fff001feecf = t210;
    *(uint8_t*)0x7fff001feece = t211;
    *(uint8_t*)0x7fff001feecd = t212;
    *(uint8_t*)0x7fff001feecc = t213;
    *(uint8_t*)0x7fff001feecb = t214;
    *(uint8_t*)0x7fff001feeca = t215;
    *(uint8_t*)0x7fff001feec9 = t216;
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
    *(uint8_t*)0x7fff001fee27 = t217;
    *(uint8_t*)0x7fff001fee26 = t218;
    *(uint8_t*)0x7fff001fee25 = t219;
    *(uint8_t*)0x7fff001fee24 = t220;
    *(uint8_t*)0x7fff001fee23 = t221;
    *(uint8_t*)0x7fff001fee22 = t222;
    *(uint8_t*)0x7fff001fee21 = t223;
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
    *(uint8_t*)0x7fff001fef2f = t224;
    *(uint8_t*)0x7fff001fef2e = t225;
    *(uint8_t*)0x7fff001fef2d = t226;
    *(uint8_t*)0x7fff001fef2c = t227;
    *(uint8_t*)0x7fff001fef2b = t228;
    *(uint8_t*)0x7fff001fef2a = t229;
    *(uint8_t*)0x7fff001fef29 = t230;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t231;
    *(uint8_t*)0x7fff001fef3e = t232;
    *(uint8_t*)0x7fff001fef3d = t233;
    *(uint8_t*)0x7fff001fef3c = t234;
    *(uint8_t*)0x7fff001fef3b = t235;
    *(uint8_t*)0x7fff001fef3a = t236;
    *(uint8_t*)0x7fff001fef39 = t237;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t238;
    *(uint8_t*)0x7fff001fef46 = t239;
    *(uint8_t*)0x7fff001fef45 = t240;
    *(uint8_t*)0x7fff001fef44 = t241;
    *(uint8_t*)0x7fff001fef43 = t242;
    *(uint8_t*)0x7fff001fef42 = t243;
    *(uint8_t*)0x7fff001fef41 = t244;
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
    *(uint8_t*)0x7fff001fef67 = t245;
    *(uint8_t*)0x7fff001fef66 = t246;
    *(uint8_t*)0x7fff001fef65 = t247;
    *(uint8_t*)0x7fff001fef64 = t248;
    *(uint8_t*)0x7fff001fef63 = t249;
    *(uint8_t*)0x7fff001fef62 = t250;
    *(uint8_t*)0x7fff001fef61 = t251;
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
    *(uint8_t*)0x7fff001fef97 = t252;
    *(uint8_t*)0x7fff001fef96 = t253;
    *(uint8_t*)0x7fff001fef95 = t254;
    *(uint8_t*)0x7fff001fef94 = t255;
    *(uint8_t*)0x7fff001fef93 = t256;
    *(uint8_t*)0x7fff001fef92 = t257;
    *(uint8_t*)0x7fff001fef91 = t258;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t259;
    *(uint8_t*)0x7fff001fef9e = t260;
    *(uint8_t*)0x7fff001fef9d = t261;
    *(uint8_t*)0x7fff001fef9c = t262;
    *(uint8_t*)0x7fff001fef9b = t263;
    *(uint8_t*)0x7fff001fef9a = t264;
    *(uint8_t*)0x7fff001fef99 = t265;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t266;
    *(uint8_t*)0x7fff001fefb6 = t267;
    *(uint8_t*)0x7fff001fefb5 = t268;
    *(uint8_t*)0x7fff001fefb4 = t269;
    *(uint8_t*)0x7fff001fefb3 = t270;
    *(uint8_t*)0x7fff001fefb2 = t271;
    *(uint8_t*)0x7fff001fefb1 = t272;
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

    // 0x140424588: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ee71bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ee71c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140ee71de: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x1b;
    *(uint8_t*)0x7fff001fefe6 = 0x52;
    *(uint8_t*)0x7fff001fefe5 = 0x35;
    *(uint8_t*)0x7fff001fefe4 = 0xd2;
    *(uint8_t*)0x7fff001fefe3 = 0xa3;
    *(uint8_t*)0x7fff001fefe2 = 0xbd;
    *(uint8_t*)0x7fff001fefe1 = 0x34;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14244d418: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14244d435: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf4a0d0173664346d;

    // 0x14244d438: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14244d448: cmp r15, rax
    *(bytes<0>*)<sym> = 0x662668a85c5c1ebb;

    // 0x14244d44e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2838;

    // 0x14244d461: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf4a0d0173664346e;

    // 0x14244d467: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2868;

    // 0x14244d477: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa1637d267b8ccac4;

    // 0x14244d47d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x14244d48b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa1637d267b8ccac3;

    // 0x14244d4a3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x662668a85c5c1ebc;

    // 0x14244d4d1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2965;

    // 0x14244d4d8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2948;

    // 0x14244d4f1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2946;

    // 0x14244d507: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t273;
    *(uint8_t*)0x7fff001fecde = t274;
    *(uint8_t*)0x7fff001fecdd = t275;
    *(uint8_t*)0x7fff001fecdc = t276;
    *(uint8_t*)0x7fff001fecdb = t277;
    *(uint8_t*)0x7fff001fecda = t278;
    *(uint8_t*)0x7fff001fecd9 = t279;
    *(uint64_t*)0x7fff001fecd8 = v3043;

    // 0x14244d51e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3082;

    // 0x14244d53e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3115;

    // 0x14244d546: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3134;

    // 0x14244d578: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3180;

    // 0x14244d582: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3197;

    // 0x14244d5e2: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14244d650: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3420;

    // 0x14244d664: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14244d667: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14244d67b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3284;

    // 0x14244d6a1: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3384;

    // 0x14244d6af: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14244d6bc: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xb5;
    *(uint8_t*)0x7fff001fed66 = 0xf;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0x18;
    *(uint8_t*)0x7fff001fed63 = 0x63;
    *(uint8_t*)0x7fff001fed62 = 0xcb;
    *(uint8_t*)0x7fff001fed61 = 0xe5;
    *(uint64_t*)0x7fff001fed60 = v3550;

    // 0x14244d6c7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t280;
    *(uint8_t*)0x7fff001fed8e = t281;
    *(uint8_t*)0x7fff001fed8d = t282;
    *(uint8_t*)0x7fff001fed8c = t283;
    *(uint8_t*)0x7fff001fed8b = t284;
    *(uint8_t*)0x7fff001fed8a = t285;
    *(uint8_t*)0x7fff001fed89 = t286;
    *(uint64_t*)0x7fff001fed88 = v3563;

    // 0x14244d6d2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t287;
    *(uint8_t*)0x7fff001fedae = t288;
    *(uint8_t*)0x7fff001fedad = t289;
    *(uint8_t*)0x7fff001fedac = t290;
    *(uint8_t*)0x7fff001fedab = t291;
    *(uint8_t*)0x7fff001fedaa = t292;
    *(uint8_t*)0x7fff001feda9 = t293;
    *(uint64_t*)0x7fff001feda8 = v3576;

    // 0x14244d6dd: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v3589;

    // 0x14244d6e8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t294;
    *(uint8_t*)0x7fff001fedfe = t295;
    *(uint8_t*)0x7fff001fedfd = t296;
    *(uint8_t*)0x7fff001fedfc = t297;
    *(uint8_t*)0x7fff001fedfb = t298;
    *(uint8_t*)0x7fff001fedfa = t299;
    *(uint8_t*)0x7fff001fedf9 = t300;
    *(uint64_t*)0x7fff001fedf8 = v3602;

    // 0x14244d6f3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t301;
    *(uint8_t*)0x7fff001fed0e = t302;
    *(uint8_t*)0x7fff001fed0d = t303;
    *(uint8_t*)0x7fff001fed0c = t304;
    *(uint8_t*)0x7fff001fed0b = t305;
    *(uint8_t*)0x7fff001fed0a = t306;
    *(uint8_t*)0x7fff001fed09 = t307;
    *(uint64_t*)0x7fff001fed08 = v3615;

    // 0x14244d701: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t308;
    *(uint8_t*)0x7fff001fed86 = t309;
    *(uint8_t*)0x7fff001fed85 = t310;
    *(uint8_t*)0x7fff001fed84 = t311;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v3628;

    // 0x14244d70f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t315;
    *(uint8_t*)0x7fff001fedce = t316;
    *(uint8_t*)0x7fff001fedcd = t317;
    *(uint8_t*)0x7fff001fedcc = t318;
    *(uint8_t*)0x7fff001fedcb = t319;
    *(uint8_t*)0x7fff001fedca = t320;
    *(uint8_t*)0x7fff001fedc9 = t321;
    *(uint64_t*)0x7fff001fedc8 = v3641;

    // 0x14244d71a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t322;
    *(uint8_t*)0x7fff001fedf6 = t323;
    *(uint8_t*)0x7fff001fedf5 = t324;
    *(uint8_t*)0x7fff001fedf4 = t325;
    *(uint8_t*)0x7fff001fedf3 = t326;
    *(uint8_t*)0x7fff001fedf2 = t327;
    *(uint8_t*)0x7fff001fedf1 = t328;
    *(uint64_t*)0x7fff001fedf0 = v3654;

    // 0x14244d725: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3667;

    // 0x14244d733: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3680;

    // 0x14244d741: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t329;
    *(uint8_t*)0x7fff001fecd6 = t330;
    *(uint8_t*)0x7fff001fecd5 = t331;
    *(uint8_t*)0x7fff001fecd4 = t332;
    *(uint8_t*)0x7fff001fecd3 = t333;
    *(uint8_t*)0x7fff001fecd2 = t334;
    *(uint8_t*)0x7fff001fecd1 = t335;
    *(uint64_t*)0x7fff001fecd0 = v3693;

    // 0x14244d74f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x34;
    *(uint8_t*)0x7fff001fed06 = 0xc9;
    *(uint8_t*)0x7fff001fed05 = 0x38;
    *(uint8_t*)0x7fff001fed04 = 0xcf;
    *(uint8_t*)0x7fff001fed03 = 0x12;
    *(uint8_t*)0x7fff001fed02 = 0xad;
    *(uint8_t*)0x7fff001fed01 = 0xa3;
    *(uint64_t*)0x7fff001fed00 = v3706;

    // 0x14244d764: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3721;

    // 0x14244d786: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0xa4;
    *(uint8_t*)0x7fff001fecb6 = 0x47;
    *(uint8_t*)0x7fff001fecb5 = 0x69;
    *(uint8_t*)0x7fff001fecb4 = 0x3e;
    *(uint128_t*)0x7fff001fecb0 = 0xa447693ea6df1424;

    // 0x14244d794: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3765;

    // 0x14244d7bd: mov dword ptr [r13 + rsi], edx
    *(uint8_t*)0x7fff001fecb3 = 0xe2;
    *(uint8_t*)0x7fff001fecb2 = 0xe1;
    *(uint8_t*)0x7fff001fecb1 = 0xc;
    *(uint32_t*)0x7fff001fecb0 = 0xe2e10c64;

    // 0x14244d7de: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14244d7e4: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x14244d85b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3993;

    // 0x14244d86a: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4012;

    // 0x14244d87e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3919;

    // 0x14244d938: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x8f;
    *(uint8_t*)0x7fff001fed1e = 0xbf;
    *(uint8_t*)0x7fff001fed1d = 0x63;
    *(uint8_t*)0x7fff001fed1c = 0x4d;
    *(uint8_t*)0x7fff001fed1b = 0xde;
    *(uint8_t*)0x7fff001fed1a = 0xd8;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v4253;

    // 0x14244d9d7: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x60;
    *(uint64_t*)0x7fff001fed20 = v4421;

    // 0x14244da91: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4640;

    // 0x14244da9b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x55;
    *(uint8_t*)0x7fff001fed96 = 0x96;
    *(uint8_t*)0x7fff001fed95 = 0x2c;
    *(uint8_t*)0x7fff001fed94 = 0x1a;
    *(uint8_t*)0x7fff001fed93 = 0x55;
    *(uint8_t*)0x7fff001fed92 = 0x49;
    *(uint8_t*)0x7fff001fed91 = 0x2c;
    *(uint64_t*)0x7fff001fed90 = v4655;

    // 0x14244daf3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaae46311392afa5f;

    // 0x14244db2b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4820;

    // 0x14244db9d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t336;
    *(uint8_t*)0x7fff001fed3e = t337;
    *(uint8_t*)0x7fff001fed3d = t338;
    *(uint8_t*)0x7fff001fed3c = t339;
    *(uint8_t*)0x7fff001fed3b = t340;
    *(uint8_t*)0x7fff001fed3a = t341;
    *(uint8_t*)0x7fff001fed39 = t342;
    *(uint64_t*)0x7fff001fed38 = v4951;

    // 0x14244dbe3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t343;
    *(uint8_t*)0x7fff001fed36 = t344;
    *(uint8_t*)0x7fff001fed35 = t345;
    *(uint8_t*)0x7fff001fed34 = t346;
    *(uint8_t*)0x7fff001fed33 = t347;
    *(uint8_t*)0x7fff001fed32 = t348;
    *(uint8_t*)0x7fff001fed31 = t349;
    *(uint64_t*)0x7fff001fed30 = v5031;

    // 0x14244dc04: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t350;
    *(uint8_t*)0x7fff001fed46 = t351;
    *(uint8_t*)0x7fff001fed45 = t352;
    *(uint8_t*)0x7fff001fed44 = t353;
    *(uint8_t*)0x7fff001fed43 = t354;
    *(uint8_t*)0x7fff001fed42 = t355;
    *(uint8_t*)0x7fff001fed41 = t356;
    *(uint64_t*)0x7fff001fed40 = v5071;

    // 0x14244dc21: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5112;

    // 0x14244dd52: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5478;

    // 0x14244dda3: cmp r10, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x14244dde5: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5638;

    // 0x14244ddf3: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t358;
    *(uint8_t*)0x7fff001fed2e = t359;
    *(uint8_t*)0x7fff001fed2d = t360;
    *(uint8_t*)0x7fff001fed2c = t361;
    *(uint8_t*)0x7fff001fed2b = t362;
    *(uint8_t*)0x7fff001fed2a = t363;
    *(uint8_t*)0x7fff001fed29 = t364;
    *(uint64_t*)0x7fff001fed28 = v5669;

    // 0x14244de84: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5846;

    // 0x14244df3c: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xd2;
    *(uint8_t*)0x7fff001fed56 = 0xf4;
    *(uint8_t*)0x7fff001fed55 = 0x42;
    *(uint8_t*)0x7fff001fed54 = 0xc6;
    *(uint8_t*)0x7fff001fed53 = 0x99;
    *(uint8_t*)0x7fff001fed52 = 0xb0;
    *(uint8_t*)0x7fff001fed51 = 0xc6;
    *(uint64_t*)0x7fff001fed50 = v6067;

    // 0x14244dfa2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x64;
    *(uint8_t*)0x7fff001fedee = 0xfb;
    *(uint8_t*)0x7fff001feded = 0x54;
    *(uint8_t*)0x7fff001fedec = 0x3c;
    *(uint8_t*)0x7fff001fedeb = 0x9f;
    *(uint8_t*)0x7fff001fedea = 0xb7;
    *(uint8_t*)0x7fff001fede9 = 0xea;
    *(uint64_t*)0x7fff001fede8 = v6201;

    // 0x14244dfc4: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6239;

    // 0x14244e032: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6133;

    // 0x14244e046: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t365;
    *(uint8_t*)0x7fff001fed8e = t366;
    *(uint8_t*)0x7fff001fed8d = t367;
    *(uint8_t*)0x7fff001fed8c = t368;
    *(uint8_t*)0x7fff001fed8b = t369;
    *(uint8_t*)0x7fff001fed8a = t370;
    *(uint8_t*)0x7fff001fed89 = t371;
    *(uint64_t*)0x7fff001fed88 = v6463;

    // 0x14244e093: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t372;
    *(uint8_t*)0x7fff001fed9e = t373;
    *(uint8_t*)0x7fff001fed9d = t374;
    *(uint8_t*)0x7fff001fed9c = t375;
    *(uint8_t*)0x7fff001fed9b = t376;
    *(uint8_t*)0x7fff001fed9a = t377;
    *(uint8_t*)0x7fff001fed99 = t378;
    *(uint64_t*)0x7fff001fed98 = v6573;

    // 0x14244e0a8: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6190;

    // 0x14244e0d0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v6653;

    // 0x14244e0f8: or ebx, edi
    *(bytes<0>*)<sym> = t386;

    // 0x14244e0fa: cmp rdx, rsi
    *(bytes<0>*)<sym> = t387;

    // 0x14244e0fd: adc r8d, edi
    *(bytes<0>*)<sym> = t388;

    // 0x14244e103: cmp rdx, rax
    *(bytes<0>*)<sym> = t389;

    // 0x14244e106: sbb r8d, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x14244e118: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xa4;
    *(uint8_t*)0x7fff001fedf6 = 0x47;
    *(uint8_t*)0x7fff001fedf5 = 0x69;
    *(uint8_t*)0x7fff001fedf4 = 0x3e;
    *(uint8_t*)0x7fff001fedf3 = 0xe2;
    *(uint8_t*)0x7fff001fedf2 = 0xe1;
    *(uint8_t*)0x7fff001fedf1 = 0xc;
    *(uint64_t*)0x7fff001fedf0 = v6763;

    // 0x14244e123: mov eax, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x14244e126: or eax, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x14244e129: add r14d, r10d
    *(bytes<0>*)<sym> = t393;

    // 0x14244e12f: sub r14d, eax
    *(bytes<0>*)<sym> = t394;

    // 0x14244e13e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6833;

    // 0x14244e148: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6851;

    // 0x14244e153: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t395;
    *(uint8_t*)0x7fff001fedae = t396;
    *(uint8_t*)0x7fff001fedad = t397;
    *(uint8_t*)0x7fff001fedac = t398;
    *(uint8_t*)0x7fff001fedab = t399;
    *(uint8_t*)0x7fff001fedaa = t400;
    *(uint8_t*)0x7fff001feda9 = t401;
    *(uint64_t*)0x7fff001feda8 = v6873;

    // 0x14244e164: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t402;
    *(uint8_t*)0x7fff001fed86 = t403;
    *(uint8_t*)0x7fff001fed85 = t404;
    *(uint8_t*)0x7fff001fed84 = t405;
    *(uint8_t*)0x7fff001fed83 = t406;
    *(uint8_t*)0x7fff001fed82 = t407;
    *(uint8_t*)0x7fff001fed81 = t408;
    *(uint64_t*)0x7fff001fed80 = v6894;

    // 0x14244e16f: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t409;
    *(uint8_t*)0x7fff001fedb6 = t410;
    *(uint8_t*)0x7fff001fedb5 = t411;
    *(uint8_t*)0x7fff001fedb4 = t412;
    *(uint8_t*)0x7fff001fedb3 = t413;
    *(uint8_t*)0x7fff001fedb2 = t414;
    *(uint8_t*)0x7fff001fedb1 = t415;
    *(uint64_t*)0x7fff001fedb0 = v6913;

    // 0x14244e178: mov ecx, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x14244e17b: and ecx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x14244e17d: and edi, esi
    *(bytes<0>*)<sym> = t417;

    // 0x14244e17f: and r14d, esi
    *(bytes<0>*)<sym> = t418;

    // 0x14244e190: mov r15d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x14244e193: and r15d, esi
    *(bytes<0>*)<sym> = t420;

    // 0x14244e196: lea ebx, [r11 + rax]
    *(bytes<0>*)<sym> = t421;

    // 0x14244e19a: or eax, r11d
    *(bytes<0>*)<sym> = t422;

    // 0x14244e19f: cmp ecx, edi
    *(bytes<0>*)<sym> = t423;

    // 0x14244e1a6: cmp r14d, edi
    *(bytes<0>*)<sym> = t424;

    // 0x14244e1c4: mov qword ptr [rdi + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7035;

    // 0x14244e1c8: add ebx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x14244e1cc: and edi, esi
    *(bytes<0>*)<sym> = t426;

    // 0x14244e1ce: sub ebx, eax
    *(bytes<0>*)<sym> = t427;

    // 0x14244e1d0: sub ebx, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x14244e1d2: and esi, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x14244e1e9: cmp r15d, edi
    *(bytes<0>*)<sym> = t430;

    // 0x14244e1f0: add r11d, edx
    *(bytes<0>*)<sym> = t431;

    // 0x14244e1f3: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t432;

    // 0x14244e204: cmp esi, edi
    *(bytes<0>*)<sym> = t433;

    // 0x14244e20a: add eax, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14244e20c: neg eax
    *(bytes<0>*)<sym> = t435;

    // 0x14244e20e: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t436;

    // 0x14244e233: movzx ecx, r9b
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x14244e2a5: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0xfb;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x3c;
    *(uint8_t*)0x7fff001fee43 = 0x9f;
    *(uint8_t*)0x7fff001fee42 = 0xb7;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v7388;

    // 0x14244e2b0: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v7401;

    // 0x14244e2bc: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
    *(uint64_t*)0x7fff001fee70 = v7414;

    // 0x14244e2c5: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
    *(uint64_t*)0x7fff001fee90 = v7427;

    // 0x14244e2d1: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t460;
    *(uint8_t*)0x7fff001feece = t461;
    *(uint8_t*)0x7fff001feecd = t462;
    *(uint8_t*)0x7fff001feecc = t463;
    *(uint8_t*)0x7fff001feecb = t464;
    *(uint8_t*)0x7fff001feeca = t465;
    *(uint8_t*)0x7fff001feec9 = t466;
    *(uint64_t*)0x7fff001feec8 = v7440;

    // 0x14244e2e0: movzx esi, al
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x14244e30f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t469;
    *(uint8_t*)0x7fff001fedce = t470;
    *(uint8_t*)0x7fff001fedcd = t471;
    *(uint8_t*)0x7fff001fedcc = t472;
    *(uint8_t*)0x7fff001fedcb = t473;
    *(uint8_t*)0x7fff001fedca = t474;
    *(uint8_t*)0x7fff001fedc9 = t475;
    *(uint64_t*)0x7fff001fedc8 = v7522;

    // 0x14244e332: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t476;
    *(uint8_t*)0x7fff001fef2e = t477;
    *(uint8_t*)0x7fff001fef2d = t478;
    *(uint8_t*)0x7fff001fef2c = t479;
    *(uint8_t*)0x7fff001fef2b = t480;
    *(uint8_t*)0x7fff001fef2a = t481;
    *(uint8_t*)0x7fff001fef29 = t482;
    *(uint64_t*)0x7fff001fef28 = v7339;

    // 0x14244e342: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7580;

    // 0x14244e401: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t483;
    *(uint8_t*)0x7fff001fef46 = t484;
    *(uint8_t*)0x7fff001fef45 = t485;
    *(uint8_t*)0x7fff001fef44 = t486;
    *(uint8_t*)0x7fff001fef43 = t487;
    *(uint8_t*)0x7fff001fef42 = t488;
    *(uint8_t*)0x7fff001fef41 = t489;
    *(uint64_t*)0x7fff001fef40 = v7498;

    // 0x14244e414: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t490;
    *(uint8_t*)0x7fff001fef96 = t491;
    *(uint8_t*)0x7fff001fef95 = t492;
    *(uint8_t*)0x7fff001fef94 = t493;
    *(uint8_t*)0x7fff001fef93 = t494;
    *(uint8_t*)0x7fff001fef92 = t495;
    *(uint8_t*)0x7fff001fef91 = t496;
    *(uint64_t*)0x7fff001fef90 = v7832;

    // 0x14244e444: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7873;

    // 0x14244e44c: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7881;

    // 0x14244e4e7: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v8079;

    // 0x14244e54c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x33;
    *(uint8_t*)0x7fff001fefde = 0x55;
    *(uint8_t*)0x7fff001fefdd = 0xed;
    *(uint8_t*)0x7fff001fefdc = 0x3;
    *(uint8_t*)0x7fff001fefdb = 0x9e;
    *(uint8_t*)0x7fff001fefda = 0xd5;
    *(uint8_t*)0x7fff001fefd9 = 0x45;
    *(uint64_t*)0x7fff001fefd8 = v8184;

    // 0x14048ca31: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x14048ca36;

    // 0x14048ca3e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x14048ca42;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t497;
    *(uint8_t*)0x7fff001feff6 = t498;
    *(uint8_t*)0x7fff001feff5 = t499;
    *(uint8_t*)0x7fff001feff4 = t500;
    *(uint8_t*)0x7fff001feff3 = t501;
    *(uint8_t*)0x7fff001feff2 = t502;
    *(uint8_t*)0x7fff001feff1 = t503;
    *(uint64_t*)0x7fff001feff0 = v8409;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t504;
    *(uint8_t*)0x7fff001fefee = t505;
    *(uint8_t*)0x7fff001fefed = t506;
    *(uint8_t*)0x7fff001fefec = t507;
    *(uint8_t*)0x7fff001fefeb = t508;
    *(uint8_t*)0x7fff001fefea = t509;
    *(uint8_t*)0x7fff001fefe9 = t510;
    *(uint64_t*)0x7fff001fefe8 = v8439;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x4fb3c0e1d22a4b50: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t511;
    *(uint8_t*)0x72871e7c774d2a90 = t511;

    // 0x4fb3c0e1d22a4b52: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t512;
    *(uint8_t*)0x72871e7c774d2a90 = t512;

    // 0x4fb3c0e1d22a4b54: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t513;
    *(uint8_t*)0x72871e7c774d2a90 = t513;

    // 0x4fb3c0e1d22a4b56: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t514;
    *(uint8_t*)0x72871e7c774d2a90 = t514;

    // 0x4fb3c0e1d22a4b58: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t515;
    *(uint8_t*)0x72871e7c774d2a90 = t515;

    // 0x4fb3c0e1d22a4b5a: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t516;
    *(uint8_t*)0x72871e7c774d2a90 = t516;

    // 0x4fb3c0e1d22a4b5c: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t517;
    *(uint8_t*)0x72871e7c774d2a90 = t517;

    // 0x4fb3c0e1d22a4b5e: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t518;
    *(uint8_t*)0x72871e7c774d2a90 = t518;

    // 0x4fb3c0e1d22a4b60: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t519;
    *(uint8_t*)0x72871e7c774d2a90 = t519;

    // 0x4fb3c0e1d22a4b62: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t520;
    *(uint8_t*)0x72871e7c774d2a90 = t520;

    // 0x4fb3c0e1d22a4b64: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t521;
    *(uint8_t*)0x72871e7c774d2a90 = t521;

    // 0x4fb3c0e1d22a4b66: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t522;
    *(uint8_t*)0x72871e7c774d2a90 = t522;

    // 0x4fb3c0e1d22a4b68: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t523;
    *(uint8_t*)0x72871e7c774d2a90 = t523;

    // 0x4fb3c0e1d22a4b6a: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t524;
    *(uint8_t*)0x72871e7c774d2a90 = t524;

    // 0x4fb3c0e1d22a4b6c: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t525;
    *(uint8_t*)0x72871e7c774d2a90 = t525;

    // 0x4fb3c0e1d22a4b6e: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t526;
    *(uint8_t*)0x72871e7c774d2a90 = t526;

    // 0x4fb3c0e1d22a4b70: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t527;
    *(uint8_t*)0x72871e7c774d2a90 = t527;

    // 0x4fb3c0e1d22a4b72: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t528;
    *(uint8_t*)0x72871e7c774d2a90 = t528;

    // 0x4fb3c0e1d22a4b74: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t529;
    *(uint8_t*)0x72871e7c774d2a90 = t529;

    // 0x4fb3c0e1d22a4b76: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t530;
    *(uint8_t*)0x72871e7c774d2a90 = t530;

    // 0x4fb3c0e1d22a4b78: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t531;
    *(uint8_t*)0x72871e7c774d2a90 = t531;

    // 0x4fb3c0e1d22a4b7a: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t532;
    *(uint8_t*)0x72871e7c774d2a90 = t532;

    // 0x4fb3c0e1d22a4b7c: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t533;
    *(uint8_t*)0x72871e7c774d2a90 = t533;

    // 0x4fb3c0e1d22a4b7e: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t534;
    *(uint8_t*)0x72871e7c774d2a90 = t534;

    // 0x4fb3c0e1d22a4b80: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t535;
    *(uint8_t*)0x72871e7c774d2a90 = t535;

    // 0x4fb3c0e1d22a4b82: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t536;
    *(uint8_t*)0x72871e7c774d2a90 = t536;

    // 0x4fb3c0e1d22a4b84: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t537;
    *(uint8_t*)0x72871e7c774d2a90 = t537;

    // 0x4fb3c0e1d22a4b86: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t538;
    *(uint8_t*)0x72871e7c774d2a90 = t538;

    // 0x4fb3c0e1d22a4b88: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t539;
    *(uint8_t*)0x72871e7c774d2a90 = t539;

    // 0x4fb3c0e1d22a4b8a: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t540;
    *(uint8_t*)0x72871e7c774d2a90 = t540;

    // 0x4fb3c0e1d22a4b8c: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t541;
    *(uint8_t*)0x72871e7c774d2a90 = t541;

    // 0x4fb3c0e1d22a4b8e: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t542;
    *(uint8_t*)0x72871e7c774d2a90 = t542;

    // 0x4fb3c0e1d22a4b90: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t543;
    *(uint8_t*)0x72871e7c774d2a90 = t543;

    // 0x4fb3c0e1d22a4b92: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t544;
    *(uint8_t*)0x72871e7c774d2a90 = t544;

    // 0x4fb3c0e1d22a4b94: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t545;
    *(uint8_t*)0x72871e7c774d2a90 = t545;

    // 0x4fb3c0e1d22a4b96: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t546;
    *(uint8_t*)0x72871e7c774d2a90 = t546;

    // 0x4fb3c0e1d22a4b98: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t547;
    *(uint8_t*)0x72871e7c774d2a90 = t547;

    // 0x4fb3c0e1d22a4b9a: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t548;
    *(uint8_t*)0x72871e7c774d2a90 = t548;

    // 0x4fb3c0e1d22a4b9c: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t549;
    *(uint8_t*)0x72871e7c774d2a90 = t549;

    // 0x4fb3c0e1d22a4b9e: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t550;
    *(uint8_t*)0x72871e7c774d2a90 = t550;

    // 0x4fb3c0e1d22a4ba0: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t551;
    *(uint8_t*)0x72871e7c774d2a90 = t551;

    // 0x4fb3c0e1d22a4ba2: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t552;
    *(uint8_t*)0x72871e7c774d2a90 = t552;

    // 0x4fb3c0e1d22a4ba4: add byte ptr [rax], al
    *(uint8_t*)0x72871e7c774d2a90 = t553;
    *(uint8_t*)0x72871e7c774d2a90 = t553;
```
