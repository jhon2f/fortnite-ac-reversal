# Devirtualized pseudocode — chain driver_1403c67de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c67de` |
| seed | `0x4557a3f64956a63c` |
| insns_emulated | `4000` |
| expected_insns | `1853` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25612` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1720 |
| raw mem_writes | 5937 |
| stmts after lifting | 3641 |
| constant-only writes before fold | 2276 |
| constant-only writes after fold  | 2276 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1378 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff090
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25614
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3789)
    t2 = (v3843 * v3797)
    t3 = (v3906 - v3851)
    t4 = (v3922 + v3851)
    t5 = (v3944 - v3930)
    t6 = (v3967 + v3959)
    t7 = (v4492 >> 0x2)
    t8 = zext<?>(v4527)
    t9 = zext<?>(v4536)
   t10 = zext<?>(v4544)
   t11 = zext<?>(v4573)
   t12 = zext<?>(v4582)
   t13 = zext<?>(v4600)
   t14 = zext<?>(v4608)
   t15 = zext<?>(v4617)
   t16 = zext<?>(v4625)
   t17 = zext<?>(v4667)
   t18 = zext<?>(v4679)
   t19 = zext<?>(v4687)
   t20 = zext<?>(v4698)
   t21 = zext<?>(v4706)
   t22 = zext<?>(v4715)
   t23 = zext<?>(v4725)
   t24 = concat(extract<63:16>(v4626), (extract<15:0>(v4625) + zext<?>(v4736)))
   t25 = zext<?>(v4750)
   t26 = zext<?>(v4753)
   t27 = concat(extract<63:16>(v4626), ((extract<15:0>(v4625) + zext<?>(v4736)) - zext<?>(v4764)))
   t28 = zext<?>(v4788)
   t29 = zext<?>(v4791)
   t30 = zext<?>(v4799)
   t31 = concat(0x0, (((~(v4816) & ~(v4820)) == 1) ? 0x1 : 0x0))
   t32 = concat(extract<63:16>(v4626), (((extract<15:0>(v4625) + zext<?>(v4736)) - zext<?>(v4764)) + zext<?>(v4835)))
   t33 = zext<?>(v4849)
   t34 = zext<?>(v4852)
   t35 = zext<?>(v4923)
   t36 = zext<?>(v5059)
   t37 = (v5197 * v3790)
   t38 = (v5211 - v5205)
   t39 = (v5205 + v5178)
   t40 = (v5243 - v5227)
   t41 = (v5266 + v5258)
   t42 = (v5227 + v5276)
   t43 = (v6251 ^ v6247)
   t44 = (v6253 * v6247)
   t45 = (v6264 >> 0x3c)
   t46 = (v6273 >> 0x20)
   t47 = (v6275 >> (zext<64>(extract<7:0>(v6266)) & 0x3f))
   t48 = (v6291 ^ v6289)
   t49 = (v6295 * v6289)
   t50 = (v6306 >> 0x3c)
   t51 = (v6315 >> 0x20)
   t52 = (v6317 >> (zext<64>(extract<7:0>(v6308)) & 0x3f))
   t53 = (v6282 ^ v6260)
   t54 = (v6331 * v6247)
   t55 = (v6324 ^ v6302)
   t56 = (v6342 * v6289)
   t57 = (v6355 ^ v6353)
   t58 = (v6357 * v6353)
   t59 = (v6368 >> 0x3c)
   t60 = (v6377 >> 0x20)
   t61 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
   t62 = (v6386 ^ v6364)
   t63 = (v6393 * v6353)
   t64 = (v6400 ^ v6349)
   t65 = (v6413 ^ v6411)
   t66 = (v6415 * v6411)
   t67 = (v6426 >> 0x3c)
   t68 = (v6435 >> 0x20)
   t69 = (v6437 >> (zext<64>(extract<7:0>(v6428)) & 0x3f))
   t70 = (v6451 ^ v6404)
   t71 = (v6444 ^ v6422)
   t72 = (v6460 * v6411)
   t73 = (v6467 ^ v6349)
   t74 = (v6478 ^ v6471)
   t75 = (v6480 | v6453)
   t76 = (v6496 ^ v6494)
   t77 = (v6498 * v6494)
   t78 = (v6509 >> 0x3c)
   t79 = (v6518 >> 0x20)
   t80 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
   t81 = (v6527 ^ v6505)
   t82 = (v6534 * v6494)
   t83 = (v6338 ^ v6349)
   t84 = (v6541 ^ v6349)
   t85 = (v6570 ^ v6563)
   t86 = (v6632 + v6545)
   t87 = (v6572 | v6487)
   t88 = concat(0x0, ((v6660 == 1) ? 0x1 : 0x0))
   t89 = (v7881 - v7883)
   t90 = (v7899 - v7883)
   t91 = (v7996 * v7883)
   t92 = zext<?>(v8065)
   t93 = zext<?>(v8073)
   t94 = zext<?>(v8097)
   t95 = (v8114 >> 0x1c)
   t96 = zext<?>(v8141)
   t97 = zext<?>(v8144)
   t98 = concat(0x0, (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((~(v8178) & ~(v8182)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v8186)
  t101 = zext<?>(v8197)
  t102 = zext<?>(v8205)
  t103 = zext<?>(v8214)
  t104 = zext<?>(v8223)
  t105 = (v8215 << 0x1c)
  t106 = (v8063 >> 0x38)
  t107 = concat(0x0, extract<7:0>(v8245))
  t108 = concat(0x0, (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v8278)
  t110 = concat(extract<63:8>(v8279), ((v8292 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0) & ((v8292 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, (((((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0) & ((v8292 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, (((~(v8312) & ~(v8316)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v8320)
  t115 = zext<?>(v8329)
  t116 = concat(extract<63:8>(v8330), ((v8343 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (extract<7:0>(v8245) + (((((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0) & ((v8292 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0))))
  t118 = concat(0x0, ((((~(v8178) & ~(v8182)) == 1) ? 0x1 : 0x0) & ((v8343 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, (((((~(v8178) & ~(v8182)) == 1) ? 0x1 : 0x0) & ((v8343 == 1) ? 0x1 : 0x0)) | (((~(v8312) & ~(v8316)) == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, ((((((~(v8178) & ~(v8182)) == 1) ? 0x1 : 0x0) & ((v8343 == 1) ? 0x1 : 0x0)) | (((~(v8312) & ~(v8316)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245)))
  t121 = concat(0x0, ((extract<7:0>(v8245) + (((((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0) & ((v8292 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0))) - ((((((~(v8178) & ~(v8182)) == 1) ? 0x1 : 0x0) & ((v8343 == 1) ? 0x1 : 0x0)) | (((~(v8312) & ~(v8316)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245))))
  t122 = (v8393 & v8238)
  t123 = zext<?>(v8403)
  t124 = (v8404 << 0x38)
  t125 = (v8395 | v8406)
  t126 = (v8461 - v8413)
  t127 = (v8481 ^ v8477)
  t128 = (v8483 * v8477)
  t129 = (v8494 >> 0x3c)
  t130 = (v8503 >> 0x20)
  t131 = (v8505 >> (zext<64>(extract<7:0>(v8496)) & 0x3f))
  t132 = (v8512 ^ v8490)
  t133 = (v8538 * v8477)
  t134 = (v8551 ^ v8549)
  t135 = (v8553 * v8549)
  t136 = (v8564 >> 0x3c)
  t137 = (v8573 >> 0x20)
  t138 = (v8575 >> (zext<64>(extract<7:0>(v8566)) & 0x3f))
  t139 = (v8582 ^ v8560)
  t140 = (v8589 * v8549)
  t141 = (v8596 ^ v8545)
  t142 = (v8607 ^ v8600)
  t143 = (v8618 ^ v8616)
  t144 = (v8620 * v8616)
  t145 = (v8631 >> 0x3c)
  t146 = (v8640 >> 0x20)
  t147 = (v8642 >> (zext<64>(extract<7:0>(v8633)) & 0x3f))
  t148 = (v8649 ^ v8627)
  t149 = (v8656 * v8616)
  t150 = (v8663 ^ v8545)
  t151 = (v8674 ^ v8667)
  t152 = (v8685 ^ v8683)
  t153 = (v8687 * v8683)
  t154 = (v8698 >> 0x3c)
  t155 = (v8694 >> 0x20)
  t156 = (v8709 >> (zext<64>(extract<7:0>(v8702)) & 0x3f))
  t157 = (v8676 | v8609)
  t158 = (v8716 ^ v8700)
  t159 = (v8730 * v8683)
  t160 = (v8737 ^ v8545)
  t161 = (v8748 ^ v8741)
  t162 = (v8750 | v8723)
  t163 = concat(0x0, ((v8796 == 0) ? 0x1 : 0x0))
  t164 = zext<?>(v8800)
  t165 = (v8808 & v8819)
  t166 = (v8839 >> 0x26)
  t167 = zext<?>(v9581)
  t168 = zext<?>(v9592)
  t169 = zext<?>(v9652)
  t170 = zext<?>(v9725)
  t171 = zext<?>(v9733)
  t172 = zext<?>(v9744)
  t173 = zext<?>(v9747)
  t174 = zext<?>(v9758)
  t175 = zext<?>(v9769)
  t176 = zext<?>(v9777)
  t177 = zext<?>(v9788)
  t178 = zext<?>(v9801)
  t179 = zext<?>(v9811)
  t180 = zext<?>(v9820)
  t181 = zext<?>(v9831)
  t182 = zext<?>(v9907)
  t183 = zext<?>(v10095)
  t184 = zext<?>(v10110)
  t185 = zext<?>(v10125)
  t186 = zext<?>(v10144)
  t187 = zext<?>(v10159)
  t188 = zext<?>(v10174)
  t189 = zext<?>(v10459)
  t190 = zext<?>(v10501)
  t191 = concat(0x0, (((~(v10981) & ~(v10985)) == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((~(v11179) & ~(v11183)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v11327)
  t194 = zext<?>(v11335)
  t195 = zext<?>(v11350)
  t196 = zext<?>(v11386)
  t197 = zext<?>(v11441)
  t198 = zext<?>(v11450)
  t199 = zext<?>(v11453)
  t200 = zext<?>(v11478)
  t201 = zext<?>(v11481)
  t202 = zext<?>(v11490)
  t203 = zext<?>(v11499)
  t204 = zext<?>(v11511)
  t205 = concat(0x0, (((~(v11532) & ~(v11536)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v11552)
  t207 = zext<?>(v11569)
  t208 = zext<?>(v11594)
  t209 = zext<?>(v11643)
  t210 = zext<?>(v11652)
  t211 = zext<?>(v11685)
  t212 = zext<?>(v11694)
  t213 = zext<?>(v11703)
  t214 = zext<?>(v11787)
  t215 = zext<?>(v11796)
  t216 = (v11797 << 0x1d)
  t217 = (v11528 | v11805)
  t218 = (v11828 & v11812)
  t219 = (v11844 * v11837)
  t220 = (v11939 + v3073)
  t221 = (v11986 - v11984)
  t222 = (v11980 - v11984)
  t223 = (v12020 + v12010)
  t224 = (v12085 >> 0x38)
  t225 = (v12113 * v12087)
  t226 = (v12119 * v12087)
  t227 = (v12121 + v12083)
  t228 = (v12182 + v12115)
  t229 = (v12521 + v6545)
  t230 = (v12908 * v12906)
  t231 = (v12914 >> 0x20)
  t232 = (v12923 >> 0x3c)
  t233 = (v12916 >> (zext<64>(extract<7:0>(v12925)) & 0x3f))
  t234 = (v12932 ^ v12910)
  t235 = (v12941 * v12906)
  t236 = (v12948 ^ v12902)
  t237 = (v12973 * v12952)
  t238 = -(v12975)
  t239 = (v12991 * v12952)
  t240 = (v12997 ^ v12902)
  t241 = (v12999 ^ v12993)
  t242 = (v13013 * v12952)
  t243 = (v13019 - v13015)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2989)
  t329 = extract<55:48>(v2989)
  t330 = extract<47:40>(v2989)
  t331 = extract<39:32>(v2989)
  t332 = extract<31:24>(v2989)
  t333 = extract<23:16>(v2989)
  t334 = extract<15:8>(v2989)
  t335 = extract<63:56>(v3008)
  t336 = extract<55:48>(v3008)
  t337 = extract<47:40>(v3008)
  t338 = extract<39:32>(v3008)
  t339 = extract<31:24>(v3008)
  t340 = extract<23:16>(v3008)
  t341 = extract<15:8>(v3008)
  t342 = extract<63:56>(v3021)
  t343 = extract<55:48>(v3021)
  t344 = extract<47:40>(v3021)
  t345 = extract<39:32>(v3021)
  t346 = extract<31:24>(v3021)
  t347 = extract<23:16>(v3021)
  t348 = extract<15:8>(v3021)
  t349 = extract<63:56>(v3034)
  t350 = extract<55:48>(v3034)
  t351 = extract<47:40>(v3034)
  t352 = extract<39:32>(v3034)
  t353 = extract<31:24>(v3034)
  t354 = extract<23:16>(v3034)
  t355 = extract<15:8>(v3034)
  t356 = extract<63:56>(v3047)
  t357 = extract<55:48>(v3047)
  t358 = extract<47:40>(v3047)
  t359 = extract<39:32>(v3047)
  t360 = extract<31:24>(v3047)
  t361 = extract<23:16>(v3047)
  t362 = extract<15:8>(v3047)
  t363 = extract<63:56>(v3073)
  t364 = extract<55:48>(v3073)
  t365 = extract<47:40>(v3073)
  t366 = extract<39:32>(v3073)
  t367 = extract<31:24>(v3073)
  t368 = extract<23:16>(v3073)
  t369 = extract<15:8>(v3073)
  t370 = extract<63:56>(v3086)
  t371 = extract<55:48>(v3086)
  t372 = extract<47:40>(v3086)
  t373 = extract<39:32>(v3086)
  t374 = extract<31:24>(v3086)
  t375 = extract<23:16>(v3086)
  t376 = extract<15:8>(v3086)
  t377 = extract<63:56>(v3099)
  t378 = extract<55:48>(v3099)
  t379 = extract<47:40>(v3099)
  t380 = extract<39:32>(v3099)
  t381 = extract<31:24>(v3099)
  t382 = extract<23:16>(v3099)
  t383 = extract<15:8>(v3099)
  t384 = extract<63:56>(v3112)
  t385 = extract<55:48>(v3112)
  t386 = extract<47:40>(v3112)
  t387 = extract<39:32>(v3112)
  t388 = extract<31:24>(v3112)
  t389 = extract<23:16>(v3112)
  t390 = extract<15:8>(v3112)
  t391 = extract<63:56>(v3125)
  t392 = extract<55:48>(v3125)
  t393 = extract<47:40>(v3125)
  t394 = extract<39:32>(v3125)
  t395 = extract<31:24>(v3125)
  t396 = extract<23:16>(v3125)
  t397 = extract<15:8>(v3125)
  t398 = extract<63:56>(v3138)
  t399 = extract<55:48>(v3138)
  t400 = extract<47:40>(v3138)
  t401 = extract<39:32>(v3138)
  t402 = extract<31:24>(v3138)
  t403 = extract<23:16>(v3138)
  t404 = extract<15:8>(v3138)
  t405 = (extract<31:0>(v3787) >> 0x1f)
  t406 = extract<63:56>(v3790)
  t407 = extract<55:48>(v3790)
  t408 = extract<47:40>(v3790)
  t409 = extract<39:32>(v3790)
  t410 = extract<31:24>(v3789)
  t411 = extract<23:16>(v3789)
  t412 = extract<15:8>(v3789)
  t413 = (extract<31:0>(v4494) * 0x79c2702b)
  t414 = (0xe76f8cca & v4527)
  t415 = extract<31:0>((v4016 + v4528))
  t416 = extract<63:56>(v4528)
  t417 = extract<55:48>(v4528)
  t418 = extract<47:40>(v4528)
  t419 = extract<39:32>(v4528)
  t420 = extract<31:24>(v4527)
  t421 = extract<23:16>(v4527)
  t422 = extract<15:8>(v4527)
  t423 = (v4544 - v4536)
  t424 = (v4573 - v4536)
  t425 = (v4527 >> 0x14)
  t426 = (v4600 + 0xe76)
  t427 = (v4536 >> 0x13)
  t428 = (v4608 - v4617)
  t429 = (v4544 & 0xfffff)
  t430 = (v4582 & 0x6460)
  t431 = (0x6460 + v4582)
  t432 = (v4582 & 0xfffff)
  t433 = (v4679 + v4679)
  t434 = (v4687 & 0xfffff)
  t435 = -(v4706)
  t436 = (v4667 - 0xf8cca)
  t437 = extract<31:0>((v4583 + v4726))
  t438 = (v4750 + 0x6460)
  t439 = (v4667 - v4698)
  t440 = extract<31:0>(v4770)
  t441 = (v4788 & 0xe4)
  t442 = (v4753 & 0xfffff)
  t443 = (v4799 - v4715)
  t444 = (v4715 - v4698)
  t445 = extract<31:0>((v4822 + (v4792 * 0x2)))
  t446 = (extract<31:0>(v4841) - v4849)
  t447 = (v4852 << 0x14)
  t448 = extract<31:0>((0xffffffff8e400000 + (v4924 + v4800)))
  t449 = extract<31:24>((0xffffffff8e400000 + (v4924 + v4800)))
  t450 = extract<23:16>((0xffffffff8e400000 + (v4924 + v4800)))
  t451 = extract<15:8>((0xffffffff8e400000 + (v4924 + v4800)))
  t452 = extract<63:56>(v6545)
  t453 = extract<55:48>(v6545)
  t454 = extract<47:40>(v6545)
  t455 = extract<39:32>(v6545)
  t456 = extract<31:24>(v6545)
  t457 = extract<23:16>(v6545)
  t458 = extract<15:8>(v6545)
  t459 = extract<63:56>(v7957)
  t460 = extract<55:48>(v7957)
  t461 = extract<47:40>(v7957)
  t462 = extract<39:32>(v7957)
  t463 = extract<31:24>(v7957)
  t464 = extract<23:16>(v7957)
  t465 = extract<15:8>(v7957)
  t466 = extract<63:56>(v8040)
  t467 = extract<55:48>(v8040)
  t468 = extract<47:40>(v8040)
  t469 = extract<39:32>(v8040)
  t470 = extract<31:24>(v8040)
  t471 = extract<23:16>(v8040)
  t472 = extract<15:8>(v8040)
  t473 = extract<31:0>(v8063)
  t474 = (v8073 & 0xfffffff)
  t475 = extract<31:0>(v8116)
  t476 = -(v8097)
  t477 = (v8141 + extract<31:0>(v8167))
  t478 = (v8186 & 0xfffffff)
  t479 = (v8186 - v8144)
  t480 = (v8205 - extract<31:0>(v8184))
  t481 = (0xfffffff & v8214)
  t482 = -(v8197)
  t483 = (extract<31:0>(v8116) + extract<31:0>(v8167))
  t484 = (v8278 & 0xfffffff)
  t485 = (v8223 - v8197)
  t486 = (v8144 + extract<31:0>(v8184))
  t487 = -(v8320)
  t488 = (v8329 & 0xfffffff)
  t489 = ((extract<7:0>(v8245) + (((((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0) & ((v8292 == 1) ? 0x1 : 0x0)) | (((~(v8270) & ~(v8274)) == 1) ? 0x1 : 0x0))) - ((((((~(v8178) & ~(v8182)) == 1) ? 0x1 : 0x0) & ((v8343 == 1) ? 0x1 : 0x0)) | (((~(v8312) & ~(v8316)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8245)))
  t490 = zext<?>(v8402)
  t491 = extract<63:56>(v8519)
  t492 = extract<55:48>(v8519)
  t493 = extract<47:40>(v8519)
  t494 = extract<39:32>(v8519)
  t495 = extract<31:24>(v8519)
  t496 = extract<23:16>(v8519)
  t497 = extract<15:8>(v8519)
  t498 = (extract<31:0>(v8798) & v3789)
  t499 = extract<31:0>((v9516 + v9579))
  t500 = (v9581 - 0xcedf1994)
  t501 = (v9592 - 0xcedf1994)
  t502 = (v9725 + v9725)
  t503 = extract<31:0>((v9704 + v9742))
  t504 = (v9744 - v9733)
  t505 = (v9652 - v9733)
  t506 = (v9758 & 0x591874ea)
  t507 = (v9769 + v9769)
  t508 = (v9747 - v9777)
  t509 = (v9788 & 0x37a5ea9)
  t510 = (v9788 + 0x37a5ea9)
  t511 = (v9801 + v9801)
  t512 = (v9811 - v9820)
  t513 = (v4527 & 0x1fffffff)
  t514 = extract<31:24>(v9907)
  t515 = extract<23:16>(v9907)
  t516 = extract<15:8>(v9907)
  t517 = extract<7:0>(v9907)
  t518 = (v9747 & 0x1fffffff)
  t519 = extract<31:24>(v10095)
  t520 = extract<23:16>(v10095)
  t521 = extract<15:8>(v10095)
  t522 = extract<7:0>(v10095)
  t523 = (v9652 & 0x1fffffff)
  t524 = extract<31:24>(v10110)
  t525 = extract<23:16>(v10110)
  t526 = extract<15:8>(v10110)
  t527 = extract<7:0>(v10110)
  t528 = (v9758 & 0x1fffffff)
  t529 = extract<63:56>(v10126)
  t530 = extract<55:48>(v10126)
  t531 = extract<47:40>(v10126)
  t532 = extract<39:32>(v10126)
  t533 = extract<31:24>(v10125)
  t534 = extract<23:16>(v10125)
  t535 = extract<15:8>(v10125)
  t536 = (v9788 & 0x1fffffff)
  t537 = extract<31:24>(v10144)
  t538 = extract<23:16>(v10144)
  t539 = extract<15:8>(v10144)
  t540 = extract<7:0>(v10144)
  t541 = (v9811 & 0x1fffffff)
  t542 = extract<31:24>(v10159)
  t543 = extract<23:16>(v10159)
  t544 = extract<15:8>(v10159)
  t545 = extract<7:0>(v10159)
  t546 = (v9831 & 0x1fffffff)
  t547 = extract<63:56>(v10175)
  t548 = extract<55:48>(v10175)
  t549 = extract<47:40>(v10175)
  t550 = extract<39:32>(v10175)
  t551 = extract<31:24>(v10174)
  t552 = extract<23:16>(v10174)
  t553 = extract<15:8>(v10174)
  t554 = (v4527 >> 0x1d)
  t555 = (v10459 + 0x23)
  t556 = extract<31:24>(v10501)
  t557 = extract<23:16>(v10501)
  t558 = extract<15:8>(v10501)
  t559 = extract<7:0>(v10501)
  t560 = (v9907 - v10110)
  t561 = extract<31:0>(v10987)
  t562 = (v10125 - v10110)
  t563 = extract<31:0>(v11185)
  t564 = (v4527 >> 0x1c)
  t565 = (0xe & v11327)
  t566 = extract<31:24>(v11335)
  t567 = extract<23:16>(v11335)
  t568 = extract<15:8>(v11335)
  t569 = (v10125 >> 0x1c)
  t570 = (v10501 - 0xe)
  t571 = (v11386 - 0xe)
  t572 = (v11441 + v11450)
  t573 = (v11453 - v11478)
  t574 = (v11481 - v11335)
  t575 = extract<31:0>((v11351 + (v11491 * 0x2)))
  t576 = (v11499 & 0x5)
  t577 = (v10174 - v10159)
  t578 = (v10095 - v10144)
  t579 = ((extract<31:0>(v11538) + v11511) + zext<?>(v11546))
  t580 = (0x2 + v10501)
  t581 = (v11569 - 0xe)
  t582 = (v11594 - 0xe)
  t583 = (v11643 + v11450)
  t584 = (v10095 - 0x191874ea)
  t585 = (v11652 + zext<?>(v11679))
  t586 = (v11685 - v11478)
  t587 = (v11694 - v11335)
  t588 = (v10159 - v10144)
  t589 = extract<63:56>(v11748)
  t590 = extract<55:48>(v11748)
  t591 = extract<47:40>(v11748)
  t592 = extract<39:32>(v11748)
  t593 = extract<31:24>(v11748)
  t594 = extract<23:16>(v11748)
  t595 = extract<15:8>(v11748)
  t596 = extract<63:56>(v11761)
  t597 = extract<55:48>(v11761)
  t598 = extract<47:40>(v11761)
  t599 = extract<39:32>(v11761)
  t600 = extract<31:24>(v11761)
  t601 = extract<23:16>(v11761)
  t602 = extract<15:8>(v11761)
  t603 = extract<63:56>(v11774)
  t604 = extract<55:48>(v11774)
  t605 = extract<47:40>(v11774)
  t606 = extract<39:32>(v11774)
  t607 = extract<31:24>(v11774)
  t608 = extract<23:16>(v11774)
  t609 = extract<15:8>(v11774)
  t610 = (v11703 + zext<?>(v11714))
  t611 = (v11787 - v11552)
  t612 = extract<63:56>(v12094)
  t613 = extract<55:48>(v12094)
  t614 = extract<47:40>(v12094)
  t615 = extract<39:32>(v12094)
  t616 = extract<31:24>(v12094)
  t617 = extract<23:16>(v12094)
  t618 = extract<15:8>(v12094)
  t619 = extract<63:56>(v12186)
  t620 = extract<55:48>(v12186)
  t621 = extract<47:40>(v12186)
  t622 = extract<39:32>(v12186)
  t623 = extract<31:24>(v12186)
  t624 = extract<23:16>(v12186)
  t625 = extract<15:8>(v12186)
  t626 = extract<63:56>(v12780)
  t627 = extract<55:48>(v12780)
  t628 = extract<47:40>(v12780)
  t629 = extract<39:32>(v12780)
  t630 = extract<31:24>(v12780)
  t631 = extract<23:16>(v12780)
  t632 = extract<15:8>(v12780)
  t633 = extract<63:56>(v12788)
  t634 = extract<55:48>(v12788)
  t635 = extract<47:40>(v12788)
  t636 = extract<39:32>(v12788)
  t637 = extract<31:24>(v12788)
  t638 = extract<23:16>(v12788)
  t639 = extract<15:8>(v12788)
  t640 = extract<63:56>(v12820)
  t641 = extract<55:48>(v12820)
  t642 = extract<47:40>(v12820)
  t643 = extract<39:32>(v12820)
  t644 = extract<31:24>(v12820)
  t645 = extract<23:16>(v12820)
  t646 = extract<15:8>(v12820)
  t647 = extract<63:56>(v12818)
  t648 = extract<55:48>(v12818)
  t649 = extract<47:40>(v12818)
  t650 = extract<39:32>(v12818)
  t651 = extract<31:24>(v12818)
  t652 = extract<23:16>(v12818)
  t653 = extract<15:8>(v12818)
  t654 = extract<7:0>(v12966)
  t655 = (0x2 * extract<7:0>(v12966))
  t656 = (0x3 * extract<7:0>(v12966))
  t657 = (0x4 * extract<7:0>(v12966))
  t658 = (0x5 * extract<7:0>(v12966))
  t659 = (0x6 * extract<7:0>(v12966))
  t660 = (0x7 * extract<7:0>(v12966))
  t661 = (0x8 * extract<7:0>(v12966))
  t662 = (0x9 * extract<7:0>(v12966))
  t663 = (0xa * extract<7:0>(v12966))
  t664 = (0xb * extract<7:0>(v12966))
  t665 = (0xc * extract<7:0>(v12966))
  t666 = (0xd * extract<7:0>(v12966))
  t667 = (0xe * extract<7:0>(v12966))
  t668 = (0xf * extract<7:0>(v12966))
  t669 = (0x10 * extract<7:0>(v12966))
  t670 = (0x11 * extract<7:0>(v12966))
  t671 = (0x12 * extract<7:0>(v12966))
  t672 = (0x13 * extract<7:0>(v12966))
  t673 = (0x14 * extract<7:0>(v12966))
  t674 = (0x15 * extract<7:0>(v12966))
  t675 = (0x16 * extract<7:0>(v12966))
  t676 = (0x17 * extract<7:0>(v12966))
  t677 = (0x18 * extract<7:0>(v12966))
  t678 = (0x19 * extract<7:0>(v12966))
  t679 = (0x1a * extract<7:0>(v12966))
  t680 = (0x1b * extract<7:0>(v12966))
  t681 = (0x1c * extract<7:0>(v12966))
  t682 = (0x1d * extract<7:0>(v12966))
  t683 = (0x1e * extract<7:0>(v12966))
  t684 = (0x1f * extract<7:0>(v12966))
  t685 = (0x20 * extract<7:0>(v12966))
  t686 = (0x21 * extract<7:0>(v12966))
  t687 = (0x22 * extract<7:0>(v12966))
  t688 = (0x23 * extract<7:0>(v12966))
  t689 = (0x24 * extract<7:0>(v12966))
  t690 = (0x25 * extract<7:0>(v12966))
  t691 = (0x26 * extract<7:0>(v12966))
  t692 = (0x27 * extract<7:0>(v12966))
  t693 = (0x28 * extract<7:0>(v12966))
  t694 = (0x29 * extract<7:0>(v12966))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f411d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e2ca98: mov rbp, rsp
    rbp = v2770;

    // 0x141e2caa2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e2caad: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141e2cabc: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141e2cae8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141e2cb32: mov rdx, rsi
    rdx = v2805;

    // 0x141e2cb6c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141e2cb85: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141e2cb91: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e2cb9a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141e2cba6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141e2cbb5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141e2cbc4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141e2cbd3: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141e2cbe2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141e2cbf1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141e2cc00: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141e2cc0f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141e2cd39: mov rax, qword ptr [rbp - 0xe0]
    rax = v3060;

    // 0x141e2cd67: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2818;

    // 0x141e2cdf5: mov r13, qword ptr [rbp - 0x30]
    r13 = v2851;

    // 0x141e2ce1a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3073;

    // 0x141e2ce21: shr esi, 0x1f
    rsi = t1;

    // 0x141e2ce24: mov rdi, rsi
    rdi = v3790;

    // 0x141e2ce32: mov rax, qword ptr [rbp - 0xb0]
    rax = v2805;

    // 0x141e2ce53: imul rsi, rdi
    rsi = t2;

    // 0x141e2ce82: sub r9, rsi
    r9 = t3;

    // 0x141e2ce88: add rdx, rsi
    rdx = t4;

    // 0x141e2ce9c: sub rsi, rdx
    rsi = t5;

    // 0x141e2ce9f: sub rsi, r9
    rsi = v3951;

    // 0x141e2ceac: add rbx, rsi
    rbx = t6;

    // 0x141e2ceaf: add rdx, r9
    rdx = v3930;

    // 0x141e2ceb6: add rdx, rbx
    rdx = v3977;

    // 0x141e2cef9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2925;

    // 0x141e2cf70: mov r12, r11
    r12 = v3621;

    // 0x141e2cf83: mov rcx, rsi
    rcx = v4014;

    // 0x141e2cf93: mov rbx, rsi
    rbx = v4014;

    // 0x141e2cfb9: mov rdi, r13
    rdi = v3756;

    // 0x141e2d041: mov r9, rcx
    r9 = v4482;

    // 0x141e2d044: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3112;

    // 0x141e2d04b: shr rsi, 2
    rsi = t7;

    // 0x141e2d052: mov r14, r12
    r14 = v4173;

    // 0x141e2d062: imul esi, eax
    rsi = t8;

    // 0x141e2d065: mov rcx, r8
    rcx = v4016;

    // 0x141e2d06a: and edx, esi
    rdx = t9;

    // 0x141e2d06c: lea eax, [r8 + rsi]
    rax = t10;

    // 0x141e2d070: mov r12, rsi
    r12 = v4528;

    // 0x141e2d081: mov ecx, eax
    rcx = t10;

    // 0x141e2d083: sub eax, edx
    rax = t11;

    // 0x141e2d085: sub eax, edx
    rax = t12;

    // 0x141e2d08d: shr r12d, 0x14
    r12 = t13;

    // 0x141e2d091: add r12d, esi
    r12 = t14;

    // 0x141e2d094: shr edx, 0x13
    rdx = t15;

    // 0x141e2d097: sub r12d, edx
    r12 = t16;

    // 0x141e2d0b2: and ecx, r8d
    rcx = t17;

    // 0x141e2d0ba: mov r9d, eax
    r9 = t12;

    // 0x141e2d0bd: and r9d, esi
    r9 = t18;

    // 0x141e2d0c0: add esi, eax
    rsi = t19;

    // 0x141e2d0c2: mov ebx, eax
    rbx = t12;

    // 0x141e2d0c4: and ebx, r8d
    rbx = t20;

    // 0x141e2d0c7: add r9d, r9d
    r9 = t21;

    // 0x141e2d0ca: and esi, r8d
    rsi = t22;

    // 0x141e2d0d2: neg r9d
    r9 = t23;

    // 0x141e2d0d7: adc r12w, 0
    r12 = t24;

    // 0x141e2d0dc: lea r8d, [rax + r9]
    r8 = t25;

    // 0x141e2d0e0: add r8d, 0x6460
    r8 = t26;

    // 0x141e2d0e9: sbb r12w, 0
    r12 = t27;

    // 0x141e2d0f7: mov ecx, r12d
    rcx = t28;

    // 0x141e2d0fa: and ecx, 0xe4
    rcx = t29;

    // 0x141e2d100: and r8d, edi
    r8 = t30;

    // 0x141e2d109: seta r9b
    r9 = t31;

    // 0x141e2d11a: adc r12w, 0
    r12 = t32;

    // 0x141e2d11f: lea eax, [r9 + rcx*2]
    rax = t33;

    // 0x141e2d123: sub r12d, eax
    r12 = t34;

    // 0x141e2d143: mov rax, qword ptr [rbp - 0x50]
    rax = v4018;

    // 0x141e2d149: mov r9, qword ptr [rbp - 0x70]
    r9 = v3999;

    // 0x141e2d154: mov rsi, rax
    rsi = v4888;

    // 0x141e2d15e: shl r12d, 0x14
    r12 = t35;

    // 0x141e2d162: mov r10, qword ptr [rbp - 0x30]
    r10 = v2851;

    // 0x141e2d16c: mov rax, rsi
    rax = v4903;

    // 0x141e2d1b9: lea esi, [r12 + r8 - 0x71c00000]
    rsi = t36;

    // 0x141e2d1e2: mov r8, qword ptr [rbp - 0x20]
    r8 = v4641;

    // 0x141e2d218: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2818;

    // 0x141e2d22f: mov r15, qword ptr [rbp - 0x88]
    r15 = v3814;

    // 0x141e2d239: imul r15, qword ptr [rbp - 0x68]
    r15 = t37;

    // 0x141e2d23e: mov r13, qword ptr [rbp - 0x80]
    r13 = v3887;

    // 0x141e2d245: sub rax, r15
    rax = t38;

    // 0x141e2d248: add r15, rcx
    r15 = t39;

    // 0x141e2d24b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3872;

    // 0x141e2d263: sub rcx, r15
    rcx = t40;

    // 0x141e2d266: sub rcx, rax
    rcx = v5250;

    // 0x141e2d273: add rdx, rcx
    rdx = t41;

    // 0x141e2d276: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x141e2d27d: add r15, rcx
    r15 = t42;

    // 0x141e2d280: add r15, rax
    r15 = v5278;

    // 0x141e2d287: mov r12, r10
    r12 = v4931;

    // 0x141e2d28a: add r15, rdx
    r15 = v5286;

    // 0x141e2d2b2: mov rax, qword ptr [rbp - 0x10]
    rax = v4033;

    // 0x141e2d2bd: mov r8, rdx
    r8 = v5342;

    // 0x141e2d2c7: mov r10, rax
    r10 = v5346;

    // 0x141e2d373: mov rcx, r13
    rcx = v5209;

    // 0x141e2d386: mov r15, r9
    r15 = v5235;

    // 0x141e2d38d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2805;

    // 0x141e2d397: add rax, rdx
    rax = v5696;

    // 0x141e2d3f9: mov r10, qword ptr [rbp - 0x178]
    r10 = v2853;

    // 0x141e2d40a: mov rcx, rdx
    rcx = v5830;

    // 0x141e2d40d: mov r8, rdx
    r8 = v5830;

    // 0x141e2d427: add rax, rdx
    rax = v5864;

    // 0x141e2d460: add rcx, rdx
    rcx = v5926;

    // 0x141e2d485: mov rax, r13
    rax = v5209;

    // 0x141e2d4af: add rcx, rdx
    rcx = v5959;

    // 0x141e2d4e3: sub rdx, rsi
    rdx = v6057;

    // 0x141e2d4f6: add rcx, rsi
    rcx = v6083;

    // 0x141e2d4fd: add rcx, r8
    rcx = v6091;

    // 0x141e2d53b: mov rbx, r14
    rbx = v5176;

    // 0x141e2d544: sub rsi, r8
    rsi = v6170;

    // 0x141e2d557: add rdx, r8
    rdx = v6196;

    // 0x141e2d56b: add rsi, r9
    rsi = v6214;

    // 0x141e2d586: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3008;

    // 0x141e2d58d: mov r8, rdx
    r8 = v6249;

    // 0x141e2d590: xor r8, rsi
    r8 = t43;

    // 0x141e2d593: imul r8, rsi
    r8 = t44;

    // 0x141e2d597: mov rcx, r8
    rcx = v6260;

    // 0x141e2d59a: shr rcx, 0x3c
    rcx = t45;

    // 0x141e2d59e: mov r11, r8
    r11 = v6260;

    // 0x141e2d5a1: shr r11, 0x20
    r11 = t46;

    // 0x141e2d5a5: shr r11, cl
    r11 = t47;

    // 0x141e2d5b2: mov r10, rdx
    r10 = v6249;

    // 0x141e2d5b5: mov r14, rdx
    r14 = v6249;

    // 0x141e2d5b8: xor r10, r9
    r10 = t48;

    // 0x141e2d5bb: imul r10, r9
    r10 = t49;

    // 0x141e2d5bf: mov rcx, r10
    rcx = v6302;

    // 0x141e2d5c2: shr rcx, 0x3c
    rcx = t50;

    // 0x141e2d5c6: mov rdx, r10
    rdx = v6302;

    // 0x141e2d5c9: shr rdx, 0x20
    rdx = t51;

    // 0x141e2d5cd: shr rdx, cl
    rdx = t52;

    // 0x141e2d5d0: xor r11, r8
    r11 = t53;

    // 0x141e2d5d3: imul r11, rsi
    r11 = t54;

    // 0x141e2d5d7: xor rdx, r10
    rdx = t55;

    // 0x141e2d5da: imul rdx, r9
    rdx = t56;

    // 0x141e2d5e8: mov r9, r14
    r9 = v6293;

    // 0x141e2d5eb: xor r9, r8
    r9 = t57;

    // 0x141e2d5ee: imul r9, r8
    r9 = t58;

    // 0x141e2d5f2: mov rcx, r9
    rcx = v6364;

    // 0x141e2d5f5: shr rcx, 0x3c
    rcx = t59;

    // 0x141e2d5f9: mov rsi, r9
    rsi = v6364;

    // 0x141e2d5fc: shr rsi, 0x20
    rsi = t60;

    // 0x141e2d600: shr rsi, cl
    rsi = t61;

    // 0x141e2d603: xor rsi, r9
    rsi = t62;

    // 0x141e2d606: imul rsi, r8
    rsi = t63;

    // 0x141e2d60a: xor rsi, rdx
    rsi = t64;

    // 0x141e2d617: mov r9, r14
    r9 = v6293;

    // 0x141e2d61a: xor r9, r8
    r9 = t65;

    // 0x141e2d61d: imul r9, r8
    r9 = t66;

    // 0x141e2d621: mov rcx, r9
    rcx = v6422;

    // 0x141e2d624: shr rcx, 0x3c
    rcx = t67;

    // 0x141e2d628: mov r10, r9
    r10 = v6422;

    // 0x141e2d62b: shr r10, 0x20
    r10 = t68;

    // 0x141e2d62f: shr r10, cl
    r10 = t69;

    // 0x141e2d63c: xor rcx, rsi
    rcx = t70;

    // 0x141e2d63f: xor r10, r9
    r10 = t71;

    // 0x141e2d642: imul r10, r8
    r10 = t72;

    // 0x141e2d646: xor r10, rdx
    r10 = t73;

    // 0x141e2d653: xor r9, r10
    r9 = t74;

    // 0x141e2d656: or r9, rcx
    r9 = t75;

    // 0x141e2d663: mov r8, r14
    r8 = v6293;

    // 0x141e2d666: xor r8, rsi
    r8 = t76;

    // 0x141e2d669: imul r8, rsi
    r8 = t77;

    // 0x141e2d66d: mov rcx, r8
    rcx = v6505;

    // 0x141e2d670: shr rcx, 0x3c
    rcx = t78;

    // 0x141e2d674: mov r10, r8
    r10 = v6505;

    // 0x141e2d677: shr r10, 0x20
    r10 = t79;

    // 0x141e2d67b: shr r10, cl
    r10 = t80;

    // 0x141e2d67e: xor r10, r8
    r10 = t81;

    // 0x141e2d681: imul r10, rsi
    r10 = t82;

    // 0x141e2d685: xor r11, rdx
    r11 = t83;

    // 0x141e2d68f: xor r10, rdx
    r10 = t84;

    // 0x141e2d69c: xor rcx, r10
    rcx = t85;

    // 0x141e2d69f: mov r13, rbx
    r13 = v6160;

    // 0x141e2d6b6: mov rax, r10
    rax = v6583;

    // 0x141e2d6e3: add r10, rbx
    r10 = v6630;

    // 0x141e2d6e6: add r10, r11
    r10 = t86;

    // 0x141e2d6eb: or rcx, r9
    rcx = t87;

    // 0x141e2d6ee: sete dl
    rdx = t88;

    // 0x141e2d6f1: mov r14, rdx
    r14 = v6662;

    // 0x141e2d6fe: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3060;

    // 0x141e2d705: mov r8, r9
    r8 = v6668;

    // 0x141e2d708: xor r8, rdx
    r8 = v6666;

    // 0x141e2d70f: mov rcx, r8
    rcx = v6679;

    // 0x141e2d716: mov r11, r8
    r11 = v6679;

    // 0x141e2d723: mov rax, r14
    rax = v6708;

    // 0x141e2d73e: mov r8, r9
    r8 = v6668;

    // 0x141e2d741: mov r14, r9
    r14 = v6668;

    // 0x141e2d744: xor r8, rdx
    r8 = v6739;

    // 0x141e2d74b: mov rcx, r8
    rcx = v6752;

    // 0x141e2d752: mov r9, r8
    r9 = v6752;

    // 0x141e2d77d: mov r9, r14
    r9 = v6743;

    // 0x141e2d780: mov r12, r14
    r12 = v6743;

    // 0x141e2d783: xor r9, r8
    r9 = v6808;

    // 0x141e2d78a: mov rcx, r9
    rcx = v6821;

    // 0x141e2d791: mov r14, r9
    r14 = v6821;

    // 0x141e2d7b9: mov rsi, r13
    rsi = v6579;

    // 0x141e2d7bf: sub rbx, r10
    rbx = v6626;

    // 0x141e2d7cc: add r8, rbx
    r8 = v6900;

    // 0x141e2d7f1: mov r9, r12
    r9 = v6812;

    // 0x141e2d7f4: xor r9, rdi
    r9 = v6943;

    // 0x141e2d7fb: mov rcx, r9
    rcx = v6954;

    // 0x141e2d802: mov r14, r9
    r14 = v6954;

    // 0x141e2d829: mov rax, rdi
    rax = v7018;

    // 0x141e2d836: mov r9, r12
    r9 = v6812;

    // 0x141e2d839: xor r9, rdi
    r9 = v7022;

    // 0x141e2d840: mov rcx, r9
    rcx = v7033;

    // 0x141e2d847: mov r14, r9
    r14 = v7033;

    // 0x141e2d86e: lea rcx, [rbx + r14]
    rcx = v7093;

    // 0x141e2d872: sub rcx, r8
    rcx = v7111;

    // 0x141e2d88a: mov rdx, rbx
    rdx = v6892;

    // 0x141e2d88d: sub rdx, rdi
    rdx = v7137;

    // 0x141e2d89a: mov rax, r12
    rax = v6812;

    // 0x141e2d89d: xor r12, r9
    r12 = v7147;

    // 0x141e2d8a4: mov rcx, r12
    rcx = v7158;

    // 0x141e2d8ab: mov r15, r12
    r15 = v7158;

    // 0x141e2d8bf: add r14, rdx
    r14 = v7187;

    // 0x141e2d8d3: mov r12, rax
    r12 = v7149;

    // 0x141e2d8d6: xor r12, r9
    r12 = v7208;

    // 0x141e2d8dd: mov rcx, r12
    rcx = v7219;

    // 0x141e2d8e4: mov rdx, r12
    rdx = v7219;

    // 0x141e2d902: mov r12, rax
    r12 = v7149;

    // 0x141e2d905: xor r12, r9
    r12 = v7266;

    // 0x141e2d90c: mov rcx, r12
    rcx = v7277;

    // 0x141e2d913: mov r13, r12
    r13 = v7277;

    // 0x141e2d944: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2851;

    // 0x141e2d96a: mov r12, rax
    r12 = v7149;

    // 0x141e2d96d: xor r12, r9
    r12 = v7379;

    // 0x141e2d974: mov rcx, r12
    rcx = v7390;

    // 0x141e2d97b: mov r13, r12
    r13 = v7390;

    // 0x141e2d9b0: xor rax, rsi
    rax = v7463;

    // 0x141e2d9b7: mov rcx, rax
    rcx = v7472;

    // 0x141e2d9be: mov r13, rax
    r13 = v7472;

    // 0x141e2d9df: add rbx, r13
    rbx = v7521;

    // 0x141e2d9e2: sub rbx, r8
    rbx = v7539;

    // 0x141e2d9e5: sub rbx, r11
    rbx = v7547;

    // 0x141e2d9e8: sub rbx, r14
    rbx = v7555;

    // 0x141e2d9f8: mov rax, qword ptr [rbp - 0x20]
    rax = v6605;

    // 0x141e2d9fc: add rax, qword ptr [rbp - 0x188]
    rax = v2792;

    // 0x141e2da03: add rax, r10
    rax = v7583;

    // 0x141e2da06: add rax, rdi
    rax = v7591;

    // 0x141e2da09: add rax, r14
    rax = v7599;

    // 0x141e2da0c: mov rdx, rax
    rdx = v7607;

    // 0x141e2da20: add rax, rcx
    rax = v7619;

    // 0x141e2da34: mov rax, qword ptr [rbp - 0xe8]
    rax = v2818;

    // 0x141e2da52: mov r8, rdx
    r8 = v7671;

    // 0x141e2da64: mov r14, qword ptr [rbp - 0x28]
    r14 = v5882;

    // 0x141e2da68: mov rdx, r14
    rdx = v7709;

    // 0x141e2da6e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2989;

    // 0x141e2da75: sub rdi, rdx
    rdi = v7720;

    // 0x141e2da78: mov r13, qword ptr [rbp - 0x168]
    r13 = v6708;

    // 0x141e2da7f: mov rsi, r13
    rsi = v7730;

    // 0x141e2da82: or rsi, qword ptr [rbp - 0x80]
    rsi = v6583;

    // 0x141e2da86: mov rcx, rdi
    rcx = v7722;

    // 0x141e2da8d: mov rax, rsi
    rax = v7734;

    // 0x141e2da97: mov rsi, r8
    rsi = v7679;

    // 0x141e2da9a: sub rsi, rdx
    rsi = v7760;

    // 0x141e2da9d: add rdx, rcx
    rdx = v7743;

    // 0x141e2daa0: sub rsi, rcx
    rsi = v7762;

    // 0x141e2daa3: sub rdi, rcx
    rdi = v7722;

    // 0x141e2daa6: mov r8, qword ptr [rbp - 0x88]
    r8 = v6910;

    // 0x141e2dab1: add rdx, rsi
    rdx = v7796;

    // 0x141e2dab4: sub rdi, rsi
    rdi = v7786;

    // 0x141e2dab7: mov rcx, r9
    rcx = v7503;

    // 0x141e2dac1: mov r11, qword ptr [rbp - 0x150]
    r11 = v7353;

    // 0x141e2dac8: or rcx, r11
    rcx = v7829;

    // 0x141e2dad2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7064;

    // 0x141e2dad9: or rcx, r12
    rcx = v7849;

    // 0x141e2dae0: add rdi, rdx
    rdi = v7800;

    // 0x141e2daea: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3008;

    // 0x141e2daf1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3021;

    // 0x141e2daf5: sub rsi, rdi
    rsi = t89;

    // 0x141e2daf8: mov rdx, rax
    rdx = v7747;

    // 0x141e2daff: mov r10, qword ptr [rbp - 0x90]
    r10 = v3086;

    // 0x141e2db06: sub r10, rdi
    r10 = t90;

    // 0x141e2db09: sub r10, rdx
    r10 = v7901;

    // 0x141e2db0c: sub rsi, rdx
    rsi = v7885;

    // 0x141e2db0f: add rdx, rdi
    rdx = v7883;

    // 0x141e2db16: add rdx, r10
    rdx = v7925;

    // 0x141e2db19: sub rsi, r10
    rsi = v7917;

    // 0x141e2db20: add rsi, rdx
    rsi = v7937;

    // 0x141e2db2a: mov rcx, r12
    rcx = v7849;

    // 0x141e2db3f: add rdx, rdi
    rdx = v7883;

    // 0x141e2db4c: imul rsi, rdi
    rsi = t91;

    // 0x141e2db5e: add rsi, rax
    rsi = v7998;

    // 0x141e2db65: add rdx, rsi
    rdx = v7988;

    // 0x141e2db68: sub rax, rsi
    rax = v8004;

    // 0x141e2db6f: add rax, rdx
    rax = v8020;

    // 0x141e2db79: mov rax, r14
    rax = v7709;

    // 0x141e2db7e: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3112;

    // 0x141e2db85: or edx, r14d
    rdx = t92;

    // 0x141e2db88: lea ecx, [rax + r14]
    rcx = t93;

    // 0x141e2db8c: mov r9d, ecx
    r9 = t93;

    // 0x141e2db9a: and r9d, edx
    r9 = t94;

    // 0x141e2dba5: mov r8, r14
    r8 = v8063;

    // 0x141e2dba8: shr r8, 0x1c
    r8 = t95;

    // 0x141e2dbac: mov rdi, rax
    rdi = v8059;

    // 0x141e2dbb8: lea r10d, [rdi + r8]
    r10 = t96;

    // 0x141e2dbbc: or edi, r8d
    rdi = t97;

    // 0x141e2dbc4: seta dl
    rdx = t98;

    // 0x141e2dbcc: seta sil
    rsi = t99;

    // 0x141e2dbd0: add r10d, edx
    r10 = t100;

    // 0x141e2dbd3: mov r11d, r10d
    r11 = t100;

    // 0x141e2dbd6: and r11d, r15d
    r11 = t101;

    // 0x141e2dbd9: sub r10d, edi
    r10 = t102;

    // 0x141e2dbdc: sub r10d, esi
    r10 = t103;

    // 0x141e2dbdf: and r15d, r10d
    r15 = t104;

    // 0x141e2dbe2: shl r10, 0x1c
    r10 = t105;

    // 0x141e2dbe6: or rcx, r10
    rcx = v8231;

    // 0x141e2dbe9: shr r14, 0x38
    r14 = t106;

    // 0x141e2dbf4: or r10b, r14b
    r10 = t107;

    // 0x141e2dbfa: seta bl
    rbx = t108;

    // 0x141e2dbfd: add r8d, edx
    r8 = t109;

    // 0x141e2dc07: sete r8b
    r8 = t110;

    // 0x141e2dc0b: and dl, r8b
    rdx = t111;

    // 0x141e2dc0e: or dl, bl
    rdx = t112;

    // 0x141e2dc13: seta bl
    rbx = t113;

    // 0x141e2dc16: add edi, esi
    rdi = t114;

    // 0x141e2dc18: neg edi
    rdi = t115;

    // 0x141e2dc20: sete dil
    rdi = t116;

    // 0x141e2dc24: add al, r14b
    rax = t107;

    // 0x141e2dc27: add al, dl
    rax = t117;

    // 0x141e2dc29: and sil, dil
    rsi = t118;

    // 0x141e2dc2c: or sil, bl
    rsi = t119;

    // 0x141e2dc2f: add sil, r10b
    rsi = t120;

    // 0x141e2dc32: sub al, sil
    rax = t121;

    // 0x141e2dc3f: and rdx, rcx
    rdx = t122;

    // 0x141e2dc42: movzx eax, al
    rax = t123;

    // 0x141e2dc45: shl rax, 0x38
    rax = t124;

    // 0x141e2dc49: or rdx, rax
    rdx = t125;

    // 0x141e2dc4c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6583;

    // 0x141e2dc50: or rcx, qword ptr [rbp - 0x88]
    rcx = v6910;

    // 0x141e2dc57: or rcx, r12
    rcx = v7849;

    // 0x141e2dc5a: or rcx, qword ptr [rbp - 0x158]
    rcx = v7831;

    // 0x141e2dc61: or rcx, r13
    rcx = v7730;

    // 0x141e2dc68: mov rax, qword ptr [rbp - 0x108]
    rax = v3047;

    // 0x141e2dc6f: sub rax, rdx
    rax = t126;

    // 0x141e2dc76: mov r8, rax
    r8 = v8471;

    // 0x141e2dc83: mov r9, qword ptr [rbp - 0x48]
    r9 = v3034;

    // 0x141e2dc87: mov rdi, r9
    rdi = v8479;

    // 0x141e2dc8a: xor rdi, rsi
    rdi = t127;

    // 0x141e2dc8d: imul rdi, rsi
    rdi = t128;

    // 0x141e2dc91: mov rcx, rdi
    rcx = v8490;

    // 0x141e2dc94: shr rcx, 0x3c
    rcx = t129;

    // 0x141e2dc98: mov rax, rdi
    rax = v8490;

    // 0x141e2dc9b: shr rax, 0x20
    rax = t130;

    // 0x141e2dc9f: shr rax, cl
    rax = t131;

    // 0x141e2dca2: add r8, rdx
    r8 = v8413;

    // 0x141e2dcac: xor rax, rdi
    rax = t132;

    // 0x141e2dcaf: imul rax, rsi
    rax = t133;

    // 0x141e2dcbd: mov rsi, r9
    rsi = v8479;

    // 0x141e2dcc0: xor rsi, rdx
    rsi = t134;

    // 0x141e2dcc3: imul rsi, rdx
    rsi = t135;

    // 0x141e2dcc7: mov rcx, rsi
    rcx = v8560;

    // 0x141e2dcca: shr rcx, 0x3c
    rcx = t136;

    // 0x141e2dcce: mov rdi, rsi
    rdi = v8560;

    // 0x141e2dcd1: shr rdi, 0x20
    rdi = t137;

    // 0x141e2dcd5: shr rdi, cl
    rdi = t138;

    // 0x141e2dcd8: xor rdi, rsi
    rdi = t139;

    // 0x141e2dcdb: imul rdi, rdx
    rdi = t140;

    // 0x141e2dcdf: xor rdi, rax
    rdi = t141;

    // 0x141e2dcec: xor rdx, rdi
    rdx = t142;

    // 0x141e2dcf9: mov rdi, r9
    rdi = v8479;

    // 0x141e2dcfc: xor rdi, rsi
    rdi = t143;

    // 0x141e2dcff: imul rdi, rsi
    rdi = t144;

    // 0x141e2dd03: mov rcx, rdi
    rcx = v8627;

    // 0x141e2dd06: shr rcx, 0x3c
    rcx = t145;

    // 0x141e2dd0a: mov r8, rdi
    r8 = v8627;

    // 0x141e2dd0d: shr r8, 0x20
    r8 = t146;

    // 0x141e2dd11: shr r8, cl
    r8 = t147;

    // 0x141e2dd14: xor r8, rdi
    r8 = t148;

    // 0x141e2dd17: imul r8, rsi
    r8 = t149;

    // 0x141e2dd1b: xor r8, rax
    r8 = t150;

    // 0x141e2dd28: xor rsi, r8
    rsi = t151;

    // 0x141e2dd35: mov r8, r9
    r8 = v8479;

    // 0x141e2dd38: xor r8, rdi
    r8 = t152;

    // 0x141e2dd3b: imul r8, rdi
    r8 = t153;

    // 0x141e2dd3f: mov rcx, r8
    rcx = v8694;

    // 0x141e2dd42: mov r9, r8
    r9 = v8694;

    // 0x141e2dd45: shr rcx, 0x3c
    rcx = t154;

    // 0x141e2dd49: shr r8, 0x20
    r8 = t155;

    // 0x141e2dd4d: shr r8, cl
    r8 = t156;

    // 0x141e2dd50: or rsi, rdx
    rsi = t157;

    // 0x141e2dd53: xor r8, r9
    r8 = t158;

    // 0x141e2dd56: imul r8, rdi
    r8 = t159;

    // 0x141e2dd5a: xor r8, rax
    r8 = t160;

    // 0x141e2dd67: xor rax, r8
    rax = t161;

    // 0x141e2dd6a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3060;

    // 0x141e2dd71: mov rcx, rdx
    rcx = v8757;

    // 0x141e2dd74: mov r8, qword ptr [rbp - 0x10]
    r8 = v4033;

    // 0x141e2dd78: sub rcx, r8
    rcx = v8759;

    // 0x141e2dd7b: mov r10, rcx
    r10 = v8763;

    // 0x141e2dd88: or rax, rsi
    rax = t162;

    // 0x141e2dd8b: setne r9b
    r9 = t163;

    // 0x141e2dd8f: and r9d, dword ptr [rbp - 0x68]
    r9 = t164;

    // 0x141e2dd9d: mov rsi, rdx
    rsi = v8757;

    // 0x141e2dda3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3125;

    // 0x141e2ddaa: and rax, rdi
    rax = t165;

    // 0x141e2ddad: mov rcx, rsi
    rcx = v8810;

    // 0x141e2ddb0: mov r11, rsi
    r11 = v8810;

    // 0x141e2ddb7: mov rsi, rdi
    rsi = v8819;

    // 0x141e2ddbe: shr rsi, 0x26
    rsi = t166;

    // 0x141e2ddc6: mov r13, r11
    r13 = v8830;

    // 0x141e2ddc9: add rcx, rsi
    rcx = v8852;

    // 0x141e2ddcc: or r9, qword ptr [rbp - 0x160]
    r9 = v8801;

    // 0x141e2ddde: mov rsi, r8
    rsi = v8761;

    // 0x141e2dde1: mov r12, r8
    r12 = v8761;

    // 0x141e2dde4: add rsi, r9
    rsi = v8873;

    // 0x141e2ddee: mov rsi, rcx
    rsi = v8858;

    // 0x141e2ddf9: add rcx, rax
    rcx = v8911;

    // 0x141e2de26: mov r8, rcx
    r8 = v8932;

    // 0x141e2de2d: mov rdx, rcx
    rdx = v8932;

    // 0x141e2de72: mov r10, rcx
    r10 = v8932;

    // 0x141e2def6: or rax, rcx
    rax = v9293;

    // 0x141e2df0e: mov rcx, r12
    rcx = v8890;

    // 0x141e2df13: mov r14, qword ptr [rbp - 0x60]
    r14 = v4014;

    // 0x141e2df20: mov r8, qword ptr [rbp - 0x78]
    r8 = v4012;

    // 0x141e2df35: mov r13, qword ptr [rbp - 0x70]
    r13 = v3999;

    // 0x141e2df3d: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4016;

    // 0x141e2df64: mov r10, qword ptr [rbp - 0x50]
    r10 = v4018;

    // 0x141e2df87: mov r14, qword ptr [rbp - 0x100]
    r14 = v4528;

    // 0x141e2df8e: lea edi, [rdx + r14]
    rdi = t167;

    // 0x141e2df94: sub edi, esi
    rdi = t168;

    // 0x141e2dfab: sub edi, ecx
    rdi = t169;

    // 0x141e2dfc3: sub edi, eax
    rdi = t169;

    // 0x141e2dfcb: and edx, r14d
    rdx = t170;

    // 0x141e2dfce: add edx, edx
    rdx = t171;

    // 0x141e2dfd0: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5342;

    // 0x141e2dfd7: lea ecx, [rdi + r10]
    rcx = t172;

    // 0x141e2dfdb: sub ecx, edx
    rcx = t173;

    // 0x141e2dfdd: mov r11d, edi
    r11 = t169;

    // 0x141e2dfe0: sub edi, edx
    rdi = t174;

    // 0x141e2dfe2: mov esi, edi
    rsi = t174;

    // 0x141e2dfe4: and edi, r10d
    rdi = t175;

    // 0x141e2dfe7: add edi, edi
    rdi = t176;

    // 0x141e2dfe9: mov edx, ecx
    rdx = t173;

    // 0x141e2dfeb: sub ecx, edi
    rcx = t177;

    // 0x141e2dff2: mov rdi, rcx
    rdi = v9789;

    // 0x141e2dff5: and ecx, eax
    rcx = t178;

    // 0x141e2dff7: mov r9d, edi
    r9 = t177;

    // 0x141e2dffa: add edi, eax
    rdi = t179;

    // 0x141e2dffc: add ecx, ecx
    rcx = t180;

    // 0x141e2dffe: mov r15d, edi
    r15 = t179;

    // 0x141e2e001: sub edi, ecx
    rdi = t181;

    // 0x141e2e008: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4033;

    // 0x141e2e010: mov rcx, r13
    rcx = v9429;

    // 0x141e2e020: mov r13, r12
    r13 = v9433;

    // 0x141e2e02a: mov r8, qword ptr [rbp - 0x78]
    r8 = v4012;

    // 0x141e2e038: and r14d, eax
    r14 = t182;

    // 0x141e2e056: mov r10, qword ptr [rbp - 0x40]
    r10 = v9469;

    // 0x141e2e064: mov r10, qword ptr [rbp - 0x28]
    r10 = v9526;

    // 0x141e2e075: mov r10, qword ptr [rbp - 0x20]
    r10 = v9601;

    // 0x141e2e086: mov r10, qword ptr [rbp - 0x90]
    r10 = v9661;

    // 0x141e2e09d: mov r10, qword ptr [rbp - 0x30]
    r10 = v9712;

    // 0x141e2e0a8: and edx, eax
    rdx = t183;

    // 0x141e2e0b0: and r11d, eax
    r11 = t184;

    // 0x141e2e0ba: and esi, eax
    rsi = t185;

    // 0x141e2e0c3: and r9d, eax
    r9 = t186;

    // 0x141e2e0cd: and r15d, eax
    r15 = t187;

    // 0x141e2e0d7: and edi, eax
    rdi = t188;

    // 0x141e2e0e0: mov r9, qword ptr [rbp - 0x148]
    r9 = v9315;

    // 0x141e2e0e7: mov rax, qword ptr [rbp - 0x68]
    rax = v8892;

    // 0x141e2e0eb: sub r9, rax
    r9 = v10193;

    // 0x141e2e0fd: add rax, r9
    rax = v10205;

    // 0x141e2e100: mov r9, qword ptr [rbp - 0x98]
    r9 = v9351;

    // 0x141e2e107: sub r9, rax
    r9 = v10228;

    // 0x141e2e119: add rax, r9
    rax = v10238;

    // 0x141e2e120: mov r14, qword ptr [rbp - 0x60]
    r14 = v4014;

    // 0x141e2e132: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4018;

    // 0x141e2e139: mov r11, qword ptr [rbp - 0x10]
    r11 = v4033;

    // 0x141e2e14d: mov rdi, rdx
    rdi = v10327;

    // 0x141e2e16d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9372;

    // 0x141e2e181: mov r12, r11
    r12 = v10309;

    // 0x141e2e194: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4528;

    // 0x141e2e19b: shr edx, 0x1d
    rdx = t189;

    // 0x141e2e1af: add edx, edi
    rdx = t189;

    // 0x141e2e1b1: add edx, ecx
    rdx = t190;

    // 0x141e2e1b6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5342;

    // 0x141e2e1c2: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9949;

    // 0x141e2e1e3: mov r9, qword ptr [rbp - 0x28]
    r9 = v9981;

    // 0x141e2e205: mov r13, qword ptr [rbp - 0x78]
    r13 = v4012;

    // 0x141e2e22b: mov r11, qword ptr [rbp - 0x20]
    r11 = v10013;

    // 0x141e2e240: mov rsi, r9
    rsi = v10580;

    // 0x141e2e267: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3999;

    // 0x141e2e274: mov r12, qword ptr [rbp - 0x90]
    r12 = v10045;

    // 0x141e2e29e: mov rsi, r11
    rsi = v10686;

    // 0x141e2e2d5: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4016;

    // 0x141e2e2e8: mov ebx, dword ptr [rbp - 0xb8]
    rbx = t184;

    // 0x141e2e2f4: seta sil
    rsi = t191;

    // 0x141e2e354: mov rax, qword ptr [rbp - 0x50]
    rax = v4018;

    // 0x141e2e364: mov r12, qword ptr [rbp - 0x198]
    r12 = v10126;

    // 0x141e2e372: seta al
    rax = t192;

    // 0x141e2e37a: mov rax, qword ptr [rbp - 0x30]
    rax = v10077;

    // 0x141e2e3bf: mov rax, qword ptr [rbp - 0x100]
    rax = v4528;

    // 0x141e2e3c6: shr eax, 0x1c
    rax = t193;

    // 0x141e2e3c9: and ecx, eax
    rcx = t194;

    // 0x141e2e3ce: shr r12d, 0x1c
    r12 = t195;

    // 0x141e2e3d2: mov eax, dword ptr [rbp - 0x38]
    rax = t190;

    // 0x141e2e3d5: mov edi, eax
    rdi = t190;

    // 0x141e2e3d7: sub edi, r10d
    rdi = t190;

    // 0x141e2e3da: add edi, r13d
    rdi = t190;

    // 0x141e2e3dd: sub edi, ebx
    rdi = t190;

    // 0x141e2e3df: sub edi, r14d
    rdi = t196;

    // 0x141e2e3e2: add edi, r15d
    rdi = t196;

    // 0x141e2e3e9: sub edi, r14d
    rdi = t196;

    // 0x141e2e3ec: sub edi, esi
    rdi = t196;

    // 0x141e2e3ee: add edi, r9d
    rdi = t196;

    // 0x141e2e3f5: sub edi, r9d
    rdi = t196;

    // 0x141e2e3fb: sub edi, esi
    rdi = t197;

    // 0x141e2e3fd: mov r10d, dword ptr [rbp - 0xd0]
    r10 = t198;

    // 0x141e2e404: add edi, r10d
    rdi = t199;

    // 0x141e2e407: sub edi, r8d
    rdi = t199;

    // 0x141e2e40a: sub edi, r11d
    rdi = t199;

    // 0x141e2e40d: mov r8d, dword ptr [rbp - 0x48]
    r8 = t200;

    // 0x141e2e411: sub edi, r8d
    rdi = t201;

    // 0x141e2e414: sub edi, ecx
    rdi = t202;

    // 0x141e2e416: lea eax, [r12 + rdi*2]
    rax = t203;

    // 0x141e2e41a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5342;

    // 0x141e2e424: and eax, edi
    rax = t204;

    // 0x141e2e428: mov ebx, dword ptr [rbp - 0x118]
    rbx = t187;

    // 0x141e2e42e: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v10175;

    // 0x141e2e438: seta dil
    rdi = t205;

    // 0x141e2e43c: mov r12d, dword ptr [rbp - 0x120]
    r12 = t183;

    // 0x141e2e443: mov ecx, dword ptr [rbp - 0x11c]
    rcx = t186;

    // 0x141e2e44c: adc edi, eax
    rdi = t206;

    // 0x141e2e454: add edx, dword ptr [rbp - 0x38]
    rdx = t207;

    // 0x141e2e457: add edx, r13d
    rdx = t207;

    // 0x141e2e45a: sub edx, dword ptr [rbp - 0x60]
    rdx = t207;

    // 0x141e2e45d: sub edx, dword ptr [rbp - 0x14]
    rdx = t208;

    // 0x141e2e460: add edx, r15d
    rdx = t208;

    // 0x141e2e463: sub edx, r14d
    rdx = t208;

    // 0x141e2e466: sub edx, dword ptr [rbp - 0x28]
    rdx = t208;

    // 0x141e2e469: add edx, dword ptr [rbp - 0x78]
    rdx = t208;

    // 0x141e2e46c: sub edx, r9d
    rdx = t208;

    // 0x141e2e46f: sub edx, esi
    rdx = t209;

    // 0x141e2e471: add edx, r10d
    rdx = t210;

    // 0x141e2e474: sub edx, dword ptr [rbp - 0x10]
    rdx = t210;

    // 0x141e2e477: sub edx, dword ptr [rbp - 0x50]
    rdx = t210;

    // 0x141e2e481: adc edx, 0
    rdx = t211;

    // 0x141e2e484: sub edx, r8d
    rdx = t212;

    // 0x141e2e487: sub edx, dword ptr [rbp - 0x30]
    rdx = t213;

    // 0x141e2e48c: mov r12, qword ptr [rbp - 0x208]
    r12 = v2673;

    // 0x141e2e493: mov rax, qword ptr [rbp - 0x170]
    rax = v7631;

    // 0x141e2e49e: mov rax, qword ptr [rbp - 0xf0]
    rax = v7862;

    // 0x141e2e4aa: mov rax, qword ptr [rbp - 0xd8]
    rax = v7957;

    // 0x141e2e4b6: mov rax, qword ptr [rbp - 0x1c0]
    rax = v8040;

    // 0x141e2e4c2: mov rax, qword ptr [rbp - 0x108]
    rax = v8519;

    // 0x141e2e4d1: adc edx, 0
    rdx = t214;

    // 0x141e2e4d4: sub edx, edi
    rdx = t215;

    // 0x141e2e4d6: shl rdx, 0x1d
    rdx = t216;

    // 0x141e2e4da: or r11, rdx
    r11 = t217;

    // 0x141e2e4f8: and rcx, r11
    rcx = t218;

    // 0x141e2e4fb: or rcx, rax
    rcx = v11830;

    // 0x141e2e508: imul rax, rcx
    rax = t219;

    // 0x141e2e50c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10238;

    // 0x141e2e513: add rdx, qword ptr [rbp - 0x1a8]
    rdx = v10205;

    // 0x141e2e51a: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v8763;

    // 0x141e2e521: sub rcx, rdx
    rcx = v11860;

    // 0x141e2e524: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = v11862;

    // 0x141e2e52b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10253;

    // 0x141e2e52f: sub rax, rdx
    rax = v11846;

    // 0x141e2e532: mov r14, qword ptr [rbp - 0x150]
    r14 = v7353;

    // 0x141e2e53d: sub rcx, rax
    rcx = v11870;

    // 0x141e2e540: add rax, rdx
    rax = v11878;

    // 0x141e2e543: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v7503;

    // 0x141e2e54e: add rax, rcx
    rax = v11912;

    // 0x141e2e559: mov rax, qword ptr [rbp - 0x1f0]
    rax = v5744;

    // 0x141e2e560: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x141e2e56a: add rax, qword ptr [rbp - 0x180]
    rax = t220;

    // 0x141e2e576: add rax, qword ptr [rbp - 0x1f8]
    rax = v5773;

    // 0x141e2e593: mov rdi, qword ptr [rbp - 0x210]
    rdi = v3099;

    // 0x141e2e59a: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v7671;

    // 0x141e2e5a1: sub rdx, rdi
    rdx = t221;

    // 0x141e2e5a4: mov r13, qword ptr [rbp - 0x88]
    r13 = v6910;

    // 0x141e2e5af: sub rax, rdi
    rax = t222;

    // 0x141e2e5b2: sub rax, rdx
    rax = v12002;

    // 0x141e2e5b5: mov rcx, rdx
    rcx = v11998;

    // 0x141e2e5c2: add rdx, rax
    rdx = t223;

    // 0x141e2e5c5: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7064;

    // 0x141e2e5d0: add rdx, rcx
    rdx = v12018;

    // 0x141e2e5d3: add rdi, rdx
    rdi = v11984;

    // 0x141e2e5e1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2818;

    // 0x141e2e5f1: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3112;

    // 0x141e2e5f8: mov rsi, rbx
    rsi = v12083;

    // 0x141e2e5fb: shr rsi, cl
    rsi = t224;

    // 0x141e2e5fe: add rdx, rdi
    rdx = v12044;

    // 0x141e2e613: imul rax, rsi
    rax = t225;

    // 0x141e2e621: imul rcx, rsi
    rcx = t226;

    // 0x141e2e625: add rcx, rbx
    rcx = t227;

    // 0x141e2e632: mov rdi, r8
    rdi = v12064;

    // 0x141e2e652: mov rbx, r9
    rbx = v11910;

    // 0x141e2e655: or rdi, r9
    rdi = v12166;

    // 0x141e2e658: imul rdi, rcx
    rdi = v12125;

    // 0x141e2e65c: add rdi, rax
    rdi = t228;

    // 0x141e2e667: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3138;

    // 0x141e2e66e: mov r8, qword ptr [rbp - 0x200]
    r8 = v5944;

    // 0x141e2e675: sub rcx, r8
    rcx = v12205;

    // 0x141e2e678: mov rax, rcx
    rax = v12209;

    // 0x141e2e67b: mov r9, rcx
    r9 = v12209;

    // 0x141e2e67e: mov r15, qword ptr [rbp - 0x160]
    r15 = v7734;

    // 0x141e2e689: add r8, rax
    r8 = v12223;

    // 0x141e2e696: mov rdi, qword ptr [rbp - 0x148]
    rdi = v9315;

    // 0x141e2e6a1: sub rdi, r8
    rdi = v12237;

    // 0x141e2e6a8: sub rcx, r8
    rcx = v12239;

    // 0x141e2e6ab: sub rcx, rdi
    rcx = v12255;

    // 0x141e2e6b2: sub rsi, r8
    rsi = v12137;

    // 0x141e2e6b5: mov r10, r8
    r10 = v12227;

    // 0x141e2e6b8: sub rsi, rdi
    rsi = v12275;

    // 0x141e2e6bb: sub rsi, rcx
    rsi = v12285;

    // 0x141e2e6cf: add rdi, rax
    rdi = v12223;

    // 0x141e2e6d2: mov rax, r9
    rax = v12219;

    // 0x141e2e6d5: sub rax, rdi
    rax = v12321;

    // 0x141e2e6d8: add rsi, rcx
    rsi = v12271;

    // 0x141e2e6db: sub rax, rcx
    rax = v12323;

    // 0x141e2e6e2: add rsi, r8
    rsi = v12347;

    // 0x141e2e6e5: sub rax, r8
    rax = v12339;

    // 0x141e2e6ec: add rax, rsi
    rax = v12351;

    // 0x141e2e6f7: mov r8, qword ptr [rbp - 0x188]
    r8 = v2792;

    // 0x141e2e6fe: mov rcx, r8
    rcx = v12390;

    // 0x141e2e71c: sub rcx, rax
    rcx = v12394;

    // 0x141e2e737: sub rcx, rsi
    rcx = v12442;

    // 0x141e2e747: add rax, rdx
    rax = v12146;

    // 0x141e2e74a: add rax, rsi
    rax = v12472;

    // 0x141e2e75e: add rcx, rdi
    rcx = v12490;

    // 0x141e2e773: add rax, qword ptr [rbp - 0x1e8]
    rax = t229;

    // 0x141e2e782: mov rdx, r8
    rdx = v12390;

    // 0x141e2e785: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2853;

    // 0x141e2e79c: add rcx, rax
    rcx = v12549;

    // 0x141e2e7d5: add rax, rsi
    rax = v12598;

    // 0x141e2e7dc: sub rsi, rax
    rsi = v12594;

    // 0x141e2e7e9: add rcx, rsi
    rcx = v12620;

    // 0x141e2e7f0: sub rsi, rcx
    rsi = v12612;

    // 0x141e2e7fd: add rdx, rsi
    rdx = v12642;

    // 0x141e2e804: sub rsi, rdx
    rsi = v12634;

    // 0x141e2e807: mov r9, rsi
    r9 = v12656;

    // 0x141e2e814: add rsi, r9
    rsi = v12666;

    // 0x141e2e81b: add r8, rdi
    r8 = v12537;

    // 0x141e2e81e: add r8, rax
    r8 = v12680;

    // 0x141e2e821: add r8, rcx
    r8 = v12688;

    // 0x141e2e824: mov rax, r8
    rax = v12696;

    // 0x141e2e827: add rax, rdx
    rax = v12704;

    // 0x141e2e82a: add rax, rsi
    rax = v12706;

    // 0x141e2e82d: mov rcx, rax
    rcx = v12714;

    // 0x141e2e84b: pop rbp
    rbp = v2057;

    // 0x14038f98d: mov rsp, r12
    rsp = v11720;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11748;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11761;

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
    r9 = v11774;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11916;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11959;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12094;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12186;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12371;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12774;

    // 0x14014ff7b: mov rax, rcx
    rax = v12768;

    // 0x14014ff88: mov r10, rsi
    r10 = v12902;

    // 0x14014ff8b: imul r10, r8
    r10 = t230;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12910;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t231;

    // 0x14014ff96: mov rcx, r10
    rcx = v12910;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t232;

    // 0x14014ff9d: shr rbx, cl
    rbx = t233;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12824;

    // 0x14014ffa3: xor rbx, r10
    rbx = t234;

    // 0x14014ffa6: imul rbx, r8
    rbx = t235;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t236;

    // 0x14014ffb1: or rax, r9
    rax = v12798;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t237;

    // 0x14014ffc9: neg rcx
    rcx = t238;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t239;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t240;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t241;

    // 0x14014fff8: imul rdx, rbx
    rdx = t242;

    // 0x140150003: sub r9, rdx
    r9 = t243;

    // 0x140150006: mov rdx, rax
    rdx = v12966;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x1403c67f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f411e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f411f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e2ca97: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e2caa6: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xf5;
    *(uint8_t*)0x7fff001fecae = 0xb7;
    *(uint8_t*)0x7fff001fecad = 0x58;
    *(uint8_t*)0x7fff001fecac = 0x5a;
    *(uint8_t*)0x7fff001fecab = 0xf6;
    *(uint8_t*)0x7fff001fecaa = 0x4;
    *(uint8_t*)0x7fff001feca9 = 0xe0;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x141e2cab5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141e2cace: cmp r9, rax
    *(bytes<0>*)<sym> = 0x78cf2836232f0d31;

    // 0x141e2cad1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e2cae1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x78cf2836232f0d32;

    // 0x141e2caf0: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v2853;

    // 0x141e2cb04: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x2c;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x4b;
    *(uint8_t*)0x7fff001fed4b = 0x7;
    *(uint8_t*)0x7fff001fed4a = 0xee;
    *(uint8_t*)0x7fff001fed49 = 0x94;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x141e2cb3b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2925;

    // 0x141e2cb71: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t328;
    *(uint8_t*)0x7fff001fed46 = t329;
    *(uint8_t*)0x7fff001fed45 = t330;
    *(uint8_t*)0x7fff001fed44 = t331;
    *(uint8_t*)0x7fff001fed43 = t332;
    *(uint8_t*)0x7fff001fed42 = t333;
    *(uint8_t*)0x7fff001fed41 = t334;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x141e2cb8a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t335;
    *(uint8_t*)0x7fff001fed5e = t336;
    *(uint8_t*)0x7fff001fed5d = t337;
    *(uint8_t*)0x7fff001fed5c = t338;
    *(uint8_t*)0x7fff001fed5b = t339;
    *(uint8_t*)0x7fff001fed5a = t340;
    *(uint8_t*)0x7fff001fed59 = t341;
    *(uint64_t*)0x7fff001fed58 = v3008;

    // 0x141e2cb96: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t342;
    *(uint8_t*)0x7fff001fedf6 = t343;
    *(uint8_t*)0x7fff001fedf5 = t344;
    *(uint8_t*)0x7fff001fedf4 = t345;
    *(uint8_t*)0x7fff001fedf3 = t346;
    *(uint8_t*)0x7fff001fedf2 = t347;
    *(uint8_t*)0x7fff001fedf1 = t348;
    *(uint64_t*)0x7fff001fedf0 = v3021;

    // 0x141e2cba2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t349;
    *(uint8_t*)0x7fff001fedee = t350;
    *(uint8_t*)0x7fff001feded = t351;
    *(uint8_t*)0x7fff001fedec = t352;
    *(uint8_t*)0x7fff001fedeb = t353;
    *(uint8_t*)0x7fff001fedea = t354;
    *(uint8_t*)0x7fff001fede9 = t355;
    *(uint64_t*)0x7fff001fede8 = v3034;

    // 0x141e2cbae: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t356;
    *(uint8_t*)0x7fff001fed2e = t357;
    *(uint8_t*)0x7fff001fed2d = t358;
    *(uint8_t*)0x7fff001fed2c = t359;
    *(uint8_t*)0x7fff001fed2b = t360;
    *(uint8_t*)0x7fff001fed2a = t361;
    *(uint8_t*)0x7fff001fed29 = t362;
    *(uint64_t*)0x7fff001fed28 = v3047;

    // 0x141e2cbbd: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3060;

    // 0x141e2cbcc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t363;
    *(uint8_t*)0x7fff001fecb6 = t364;
    *(uint8_t*)0x7fff001fecb5 = t365;
    *(uint8_t*)0x7fff001fecb4 = t366;
    *(uint8_t*)0x7fff001fecb3 = t367;
    *(uint8_t*)0x7fff001fecb2 = t368;
    *(uint8_t*)0x7fff001fecb1 = t369;
    *(uint64_t*)0x7fff001fecb0 = v3073;

    // 0x141e2cbdb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v3086;

    // 0x141e2cbea: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t377;
    *(uint8_t*)0x7fff001fec26 = t378;
    *(uint8_t*)0x7fff001fec25 = t379;
    *(uint8_t*)0x7fff001fec24 = t380;
    *(uint8_t*)0x7fff001fec23 = t381;
    *(uint8_t*)0x7fff001fec22 = t382;
    *(uint8_t*)0x7fff001fec21 = t383;
    *(uint64_t*)0x7fff001fec20 = v3099;

    // 0x141e2cbf9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t384;
    *(uint8_t*)0x7fff001fed3e = t385;
    *(uint8_t*)0x7fff001fed3d = t386;
    *(uint8_t*)0x7fff001fed3c = t387;
    *(uint8_t*)0x7fff001fed3b = t388;
    *(uint8_t*)0x7fff001fed3a = t389;
    *(uint8_t*)0x7fff001fed39 = t390;
    *(uint64_t*)0x7fff001fed38 = v3112;

    // 0x141e2cc08: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t391;
    *(uint8_t*)0x7fff001fed9e = t392;
    *(uint8_t*)0x7fff001fed9d = t393;
    *(uint8_t*)0x7fff001fed9c = t394;
    *(uint8_t*)0x7fff001fed9b = t395;
    *(uint8_t*)0x7fff001fed9a = t396;
    *(uint8_t*)0x7fff001fed99 = t397;
    *(uint64_t*)0x7fff001fed98 = v3125;

    // 0x141e2cc17: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t398;
    *(uint8_t*)0x7fff001fec1e = t399;
    *(uint8_t*)0x7fff001fec1d = t400;
    *(uint8_t*)0x7fff001fec1c = t401;
    *(uint8_t*)0x7fff001fec1b = t402;
    *(uint8_t*)0x7fff001fec1a = t403;
    *(uint8_t*)0x7fff001fec19 = t404;
    *(uint64_t*)0x7fff001fec18 = v3138;

    // 0x141e2cc47: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xee;
    *(uint64_t*)0x7fff001fec28 = v2673;

    // 0x141e2cc8b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2851;

    // 0x141e2ccb4: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfff7bd41;

    // 0x141e2ccf7: cmp dword ptr [rbp - 0x10], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2cd03: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2cd1b: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xf7b96;

    // 0x141e2cd33: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfff7ce75;

    // 0x141e2ce21: shr esi, 0x1f
    *(bytes<0>*)<sym> = t405;

    // 0x141e2ce27: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t406;
    *(uint8_t*)0x7fff001fedce = t407;
    *(uint8_t*)0x7fff001fedcd = t408;
    *(uint8_t*)0x7fff001fedcc = t409;
    *(uint8_t*)0x7fff001fedcb = t410;
    *(uint8_t*)0x7fff001fedca = t411;
    *(uint8_t*)0x7fff001fedc9 = t412;
    *(uint64_t*)0x7fff001fedc8 = v3790;

    // 0x141e2ce3c: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3814;

    // 0x141e2ce63: cmp r11, r8
    *(bytes<0>*)<sym> = 0xda475d8802e3d9a8;

    // 0x141e2ce6a: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3872;

    // 0x141e2ce7b: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3887;

    // 0x141e2cec4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3999;

    // 0x141e2ced7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4018;

    // 0x141e2cee8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4033;

    // 0x141e2cf2e: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xef;
    *(uint8_t*)0x7fff001fecf6 = 0x92;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x12;
    *(uint64_t*)0x7fff001fecf0 = v4086;

    // 0x141e2cf8f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4012;

    // 0x141e2cf96: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4014;

    // 0x141e2cfe9: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffff8cca;

    // 0x141e2cff5: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xf1994;

    // 0x141e2d013: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d01a: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xaa738;

    // 0x141e2d062: imul esi, eax
    *(bytes<0>*)<sym> = t413;

    // 0x141e2d06a: and edx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x141e2d06c: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t415;

    // 0x141e2d073: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v4528;

    // 0x141e2d07a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4016;

    // 0x141e2d083: sub eax, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141e2d085: sub eax, edx
    *(bytes<0>*)<sym> = t424;

    // 0x141e2d08d: shr r12d, 0x14
    *(bytes<0>*)<sym> = t425;

    // 0x141e2d091: add r12d, esi
    *(bytes<0>*)<sym> = t426;

    // 0x141e2d094: shr edx, 0x13
    *(bytes<0>*)<sym> = t427;

    // 0x141e2d097: sub r12d, edx
    *(bytes<0>*)<sym> = t428;

    // 0x141e2d0a2: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4641;

    // 0x141e2d0b2: and ecx, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x141e2d0bd: and r9d, esi
    *(bytes<0>*)<sym> = t430;

    // 0x141e2d0c0: add esi, eax
    *(bytes<0>*)<sym> = t431;

    // 0x141e2d0c4: and ebx, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x141e2d0c7: add r9d, r9d
    *(bytes<0>*)<sym> = t433;

    // 0x141e2d0ca: and esi, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x141e2d0d2: neg r9d
    *(bytes<0>*)<sym> = t435;

    // 0x141e2d0d5: cmp ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x141e2d0dc: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t437;

    // 0x141e2d0e0: add r8d, 0x6460
    *(bytes<0>*)<sym> = t438;

    // 0x141e2d0e7: cmp ecx, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x141e2d0f7: mov ecx, r12d
    *(bytes<0>*)<sym> = t440;

    // 0x141e2d0fa: and ecx, 0xe4
    *(bytes<0>*)<sym> = t441;

    // 0x141e2d100: and r8d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x141e2d106: cmp r8d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x141e2d118: cmp esi, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x141e2d11f: lea eax, [r9 + rcx*2]
    *(bytes<0>*)<sym> = t445;

    // 0x141e2d123: sub r12d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x141e2d15e: shl r12d, 0x14
    *(bytes<0>*)<sym> = t447;

    // 0x141e2d1a8: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xf1994;

    // 0x141e2d1af: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xffff8cca;

    // 0x141e2d1b9: lea esi, [r12 + r8 - 0x71c00000]
    *(bytes<0>*)<sym> = t448;

    // 0x141e2d1d5: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d1e6: mov dword ptr [r8 + rdi], esi
    *(uint8_t*)0x7fff001fecf3 = t449;
    *(uint8_t*)0x7fff001fecf2 = t450;
    *(uint8_t*)0x7fff001fecf1 = t451;
    *(uint32_t*)0x7fff001fecf0 = v5059;

    // 0x141e2d1ef: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d20a: mov dword ptr [r11 + rdi], eax
    *(uint8_t*)0x7fff001fecf3 = 0xce;
    *(uint8_t*)0x7fff001fecf2 = 0x26;
    *(uint8_t*)0x7fff001fecf1 = 0x75;
    *(uint32_t*)0x7fff001fecf0 = 0xce267501;

    // 0x141e2d2c0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x59;
    *(uint8_t*)0x7fff001fed8a = 0x18;
    *(uint8_t*)0x7fff001fed89 = 0x74;
    *(uint64_t*)0x7fff001fed88 = v5342;

    // 0x141e2d310: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d31b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d336: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x6850;

    // 0x141e2d33c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffebe39;

    // 0x141e2d362: mov dword ptr [rcx + r15], eax
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint32_t*)0x7fff001ff036 = 0x0;

    // 0x141e2d3a4: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x141e2d3c2: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0xff;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xff;
    *(uint64_t*)0x7fff001fec40 = v5744;

    // 0x141e2d3d9: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xf0;
    *(uint64_t*)0x7fff001fec38 = v5773;

    // 0x141e2d3e8: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x141e2d438: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5882;

    // 0x141e2d471: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5944;

    // 0x141e2d4a8: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xc5132aa59f9e694a;

    // 0x141e2d578: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6226;

    // 0x141e2d688: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t452;
    *(uint8_t*)0x7fff001fec4e = t453;
    *(uint8_t*)0x7fff001fec4d = t454;
    *(uint8_t*)0x7fff001fec4c = t455;
    *(uint8_t*)0x7fff001fec4b = t456;
    *(uint8_t*)0x7fff001fec4a = t457;
    *(uint8_t*)0x7fff001fec49 = t458;
    *(uint64_t*)0x7fff001fec48 = v6545;

    // 0x141e2d6a8: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v6583;

    // 0x141e2d6bd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6605;

    // 0x141e2d726: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6708;

    // 0x141e2d7d3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6910;

    // 0x141e2d822: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa5392a328b6b5e52;

    // 0x141e2d856: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7064;

    // 0x141e2d867: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = 0x53;
    *(uint8_t*)0x7fff001fec56 = 0x89;
    *(uint8_t*)0x7fff001fec55 = 0x7d;
    *(uint8_t*)0x7fff001fec54 = 0xb9;
    *(uint8_t*)0x7fff001fec53 = 0xfd;
    *(uint8_t*)0x7fff001fec52 = 0x3b;
    *(uint8_t*)0x7fff001fec51 = 0xc7;
    *(uint64_t*)0x7fff001fec50 = v7093;

    // 0x141e2d94f: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7353;

    // 0x141e2d99f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x84c38b108accde93;

    // 0x141e2d9d8: mov qword ptr [rbp - 0x1d8], r13
    *(uint8_t*)0x7fff001fec5f = 0x39;
    *(uint8_t*)0x7fff001fec5e = 0xa3;
    *(uint8_t*)0x7fff001fec5d = 0x2d;
    *(uint8_t*)0x7fff001fec5c = 0x5;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0xfe;
    *(uint8_t*)0x7fff001fec59 = 0xbf;
    *(uint64_t*)0x7fff001fec58 = v7521;

    // 0x141e2da23: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x52;
    *(uint8_t*)0x7fff001fecc6 = 0xf2;
    *(uint8_t*)0x7fff001fecc5 = 0x9d;
    *(uint8_t*)0x7fff001fecc4 = 0x2e;
    *(uint8_t*)0x7fff001fecc3 = 0xfe;
    *(uint8_t*)0x7fff001fecc2 = 0x12;
    *(uint8_t*)0x7fff001fecc1 = 0xa7;
    *(uint64_t*)0x7fff001fecc0 = v7631;

    // 0x141e2da55: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0xaf;
    *(uint8_t*)0x7fff001fec66 = 0x77;
    *(uint8_t*)0x7fff001fec65 = 0x70;
    *(uint8_t*)0x7fff001fec64 = 0xed;
    *(uint8_t*)0x7fff001fec63 = 0x7a;
    *(uint8_t*)0x7fff001fec62 = 0xa8;
    *(uint8_t*)0x7fff001fec61 = 0x5d;
    *(uint64_t*)0x7fff001fec60 = v7671;

    // 0x141e2da90: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7734;

    // 0x141e2daba: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7503;

    // 0x141e2dacb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7831;

    // 0x141e2dae3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7862;

    // 0x141e2db23: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t459;
    *(uint8_t*)0x7fff001fed5e = t460;
    *(uint8_t*)0x7fff001fed5d = t461;
    *(uint8_t*)0x7fff001fed5c = t462;
    *(uint8_t*)0x7fff001fed5b = t463;
    *(uint8_t*)0x7fff001fed5a = t464;
    *(uint8_t*)0x7fff001fed59 = t465;
    *(uint64_t*)0x7fff001fed58 = v7957;

    // 0x141e2db72: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t466;
    *(uint8_t*)0x7fff001fec76 = t467;
    *(uint8_t*)0x7fff001fec75 = t468;
    *(uint8_t*)0x7fff001fec74 = t469;
    *(uint8_t*)0x7fff001fec73 = t470;
    *(uint8_t*)0x7fff001fec72 = t471;
    *(uint8_t*)0x7fff001fec71 = t472;
    *(uint64_t*)0x7fff001fec70 = v8040;

    // 0x141e2db85: or edx, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x141e2db88: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t473;

    // 0x141e2db9a: and r9d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x141e2dbb8: lea r10d, [rdi + r8]
    *(bytes<0>*)<sym> = t475;

    // 0x141e2dbbc: or edi, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x141e2dbc1: cmp esi, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x141e2dbc9: cmp ecx, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x141e2dbd0: add r10d, edx
    *(bytes<0>*)<sym> = t477;

    // 0x141e2dbd6: and r11d, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x141e2dbd9: sub r10d, edi
    *(bytes<0>*)<sym> = t479;

    // 0x141e2dbdc: sub r10d, esi
    *(bytes<0>*)<sym> = t480;

    // 0x141e2dbdf: and r15d, r10d
    *(bytes<0>*)<sym> = t481;

    // 0x141e2dbf7: cmp ebx, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x141e2dbfd: add r8d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x141e2dc00: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t484;

    // 0x141e2dc10: cmp r15d, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x141e2dc16: add edi, esi
    *(bytes<0>*)<sym> = t486;

    // 0x141e2dc18: neg edi
    *(bytes<0>*)<sym> = t487;

    // 0x141e2dc1a: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t488;

    // 0x141e2dc42: movzx eax, al
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x141e2dc64: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8443;

    // 0x141e2dca5: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t491;
    *(uint8_t*)0x7fff001fed2e = t492;
    *(uint8_t*)0x7fff001fed2d = t493;
    *(uint8_t*)0x7fff001fed2c = t494;
    *(uint8_t*)0x7fff001fed2b = t495;
    *(uint8_t*)0x7fff001fed2a = t496;
    *(uint8_t*)0x7fff001fed29 = t497;
    *(uint64_t*)0x7fff001fed28 = v8519;

    // 0x141e2dd7e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8763;

    // 0x141e2dd8f: and r9d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t498;

    // 0x141e2ddd7: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8873;

    // 0x141e2dde7: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v8892;

    // 0x141e2de3c: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2de44: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2de88: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2de92: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2dea9: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2deb7: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2dee2: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x99;
    *(uint8_t*)0x7fff001fecee = 0x5e;
    *(uint8_t*)0x7fff001feced = 0xc9;
    *(uint8_t*)0x7fff001fecec = 0x3b;
    *(uint8_t*)0x7fff001feceb = 0xe2;
    *(uint8_t*)0x7fff001fecea = 0xf7;
    *(uint8_t*)0x7fff001fece9 = 0x25;
    *(uint64_t*)0x7fff001fece8 = v9315;

    // 0x141e2df07: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9351;

    // 0x141e2df1a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9372;

    // 0x141e2df53: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9469;

    // 0x141e2df71: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9526;

    // 0x141e2df8e: lea edi, [rdx + r14]
    *(bytes<0>*)<sym> = t499;

    // 0x141e2df94: sub edi, esi
    *(bytes<0>*)<sym> = t500;

    // 0x141e2df98: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9601;

    // 0x141e2dfab: sub edi, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x141e2dfaf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9661;

    // 0x141e2dfc7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9712;

    // 0x141e2dfcb: and edx, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x141e2dfce: add edx, edx
    *(bytes<0>*)<sym> = t502;

    // 0x141e2dfd7: lea ecx, [rdi + r10]
    *(bytes<0>*)<sym> = t503;

    // 0x141e2dfdb: sub ecx, edx
    *(bytes<0>*)<sym> = t504;

    // 0x141e2dfe0: sub edi, edx
    *(bytes<0>*)<sym> = t505;

    // 0x141e2dfe4: and edi, r10d
    *(bytes<0>*)<sym> = t506;

    // 0x141e2dfe7: add edi, edi
    *(bytes<0>*)<sym> = t507;

    // 0x141e2dfeb: sub ecx, edi
    *(bytes<0>*)<sym> = t508;

    // 0x141e2dff5: and ecx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x141e2dffa: add edi, eax
    *(bytes<0>*)<sym> = t510;

    // 0x141e2dffc: add ecx, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x141e2e001: sub edi, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x141e2e038: and r14d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x141e2e03b: mov dword ptr [rbp - 0x114], r14d
    *(uint8_t*)0x7fff001fed1f = t514;
    *(uint8_t*)0x7fff001fed1e = t515;
    *(uint8_t*)0x7fff001fed1d = t516;
    *(uint8_t*)0x7fff001fed1c = t517;
    *(uint32_t*)0x7fff001fed1c = v9907;

    // 0x141e2e048: mov dword ptr [rbp - 0x124], r12d
    *(uint8_t*)0x7fff001fed0f = 0x19;
    *(uint8_t*)0x7fff001fed0e = 0x18;
    *(uint8_t*)0x7fff001fed0d = 0x74;
    *(uint8_t*)0x7fff001fed0c = 0xea;
    *(uint32_t*)0x7fff001fed0c = 0x191874ea;

    // 0x141e2e05d: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9949;

    // 0x141e2e06b: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9981;

    // 0x141e2e06f: and dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x7;
    *(uint8_t*)0x7fff001fed72 = 0x6f;
    *(uint8_t*)0x7fff001fed71 = 0x8c;
    *(uint8_t*)0x7fff001fed70 = 0xca;
    *(uint32_t*)0x7fff001fed70 = 0x76f8cca;

    // 0x141e2e07c: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10013;

    // 0x141e2e080: and dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0xe;
    *(uint8_t*)0x7fff001fed76 = 0xdf;
    *(uint8_t*)0x7fff001fed75 = 0x19;
    *(uint8_t*)0x7fff001fed74 = 0x94;
    *(uint32_t*)0x7fff001fed74 = 0xedf1994;

    // 0x141e2e090: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10045;

    // 0x141e2e097: and dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x7;
    *(uint8_t*)0x7fff001fed6e = 0x6f;
    *(uint8_t*)0x7fff001fed6d = 0x8c;
    *(uint8_t*)0x7fff001fed6c = 0xca;
    *(uint32_t*)0x7fff001fed6c = 0x76f8cca;

    // 0x141e2e0a4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10077;

    // 0x141e2e0a8: and edx, eax
    *(bytes<0>*)<sym> = t518;

    // 0x141e2e0aa: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = t519;
    *(uint8_t*)0x7fff001fed12 = t520;
    *(uint8_t*)0x7fff001fed11 = t521;
    *(uint8_t*)0x7fff001fed10 = t522;
    *(uint32_t*)0x7fff001fed10 = v10095;

    // 0x141e2e0b0: and r11d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x141e2e0b3: mov dword ptr [rbp - 0xb8], r11d
    *(uint8_t*)0x7fff001fed7b = t524;
    *(uint8_t*)0x7fff001fed7a = t525;
    *(uint8_t*)0x7fff001fed79 = t526;
    *(uint8_t*)0x7fff001fed78 = t527;
    *(uint32_t*)0x7fff001fed78 = v10110;

    // 0x141e2e0ba: and esi, eax
    *(bytes<0>*)<sym> = t528;

    // 0x141e2e0bc: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t529;
    *(uint8_t*)0x7fff001fec9e = t530;
    *(uint8_t*)0x7fff001fec9d = t531;
    *(uint8_t*)0x7fff001fec9c = t532;
    *(uint8_t*)0x7fff001fec9b = t533;
    *(uint8_t*)0x7fff001fec9a = t534;
    *(uint8_t*)0x7fff001fec99 = t535;
    *(uint64_t*)0x7fff001fec98 = v10126;

    // 0x141e2e0c3: and r9d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x141e2e0c6: mov dword ptr [rbp - 0x11c], r9d
    *(uint8_t*)0x7fff001fed17 = t537;
    *(uint8_t*)0x7fff001fed16 = t538;
    *(uint8_t*)0x7fff001fed15 = t539;
    *(uint8_t*)0x7fff001fed14 = t540;
    *(uint32_t*)0x7fff001fed14 = v10144;

    // 0x141e2e0cd: and r15d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141e2e0d0: mov dword ptr [rbp - 0x118], r15d
    *(uint8_t*)0x7fff001fed1b = t542;
    *(uint8_t*)0x7fff001fed1a = t543;
    *(uint8_t*)0x7fff001fed19 = t544;
    *(uint8_t*)0x7fff001fed18 = t545;
    *(uint32_t*)0x7fff001fed18 = v10159;

    // 0x141e2e0d7: and edi, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141e2e0d9: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t547;
    *(uint8_t*)0x7fff001fec96 = t548;
    *(uint8_t*)0x7fff001fec95 = t549;
    *(uint8_t*)0x7fff001fec94 = t550;
    *(uint8_t*)0x7fff001fec93 = t551;
    *(uint8_t*)0x7fff001fec92 = t552;
    *(uint8_t*)0x7fff001fec91 = t553;
    *(uint64_t*)0x7fff001fec90 = v10175;

    // 0x141e2e0f6: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10205;

    // 0x141e2e112: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10238;

    // 0x141e2e11c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10253;

    // 0x141e2e150: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10327;

    // 0x141e2e159: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xf8907336;

    // 0x141e2e162: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141e2e174: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10391;

    // 0x141e2e184: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10309;

    // 0x141e2e18c: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x7;
    *(uint32_t*)0x7fff001fed24 = 0x7;

    // 0x141e2e19b: shr edx, 0x1d
    *(bytes<0>*)<sym> = t554;

    // 0x141e2e1a4: cmp dword ptr [rbp - 0x34], r11d
    *(bytes<0>*)<sym> = 0xf8907336;

    // 0x141e2e1ac: mov dword ptr [rbp - 0x34], edi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x141e2e1b1: add edx, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x141e2e1b3: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint8_t*)0x7fff001fedf8 = t559;
    *(uint32_t*)0x7fff001fedf8 = v10501;

    // 0x141e2e1c6: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e1d7: cmp dword ptr [rbp - 0x54], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e1de: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141e2e1e7: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xf120e66c;

    // 0x141e2e1ee: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141e2e212: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0xe;
    *(uint32_t*)0x7fff001fee1c = 0xe;

    // 0x141e2e21e: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0xf8907336;

    // 0x141e2e226: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141e2e22f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e236: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141e2e24f: mov dword ptr [rbp - 0xb4], r12d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141e2e282: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xf8907336;

    // 0x141e2e289: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141e2e28e: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0xf120e66c;

    // 0x141e2e295: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141e2e2cb: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141e2e2e2: mov dword ptr [rbp - 0x20], r9d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0xe;

    // 0x141e2e2ee: cmp dword ptr [rbp - 0x114], ebx
    *(bytes<0>*)<sym> = t560;

    // 0x141e2e2f8: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = t561;

    // 0x141e2e300: cmp dword ptr [rbp - 0x30], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e308: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141e2e35e: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141e2e36b: cmp r12d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t562;

    // 0x141e2e375: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t563;

    // 0x141e2e3c6: shr eax, 0x1c
    *(bytes<0>*)<sym> = t564;

    // 0x141e2e3c9: and ecx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x141e2e3cb: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t566;
    *(uint8_t*)0x7fff001fee02 = t567;
    *(uint8_t*)0x7fff001fee01 = t568;
    *(uint32_t*)0x7fff001fee00 = v11335;

    // 0x141e2e3ce: shr r12d, 0x1c
    *(bytes<0>*)<sym> = t569;

    // 0x141e2e3df: sub edi, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x141e2e3fb: sub edi, esi
    *(bytes<0>*)<sym> = t571;

    // 0x141e2e3fd: mov r10d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t561;

    // 0x141e2e404: add edi, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x141e2e40d: mov r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t563;

    // 0x141e2e411: sub edi, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x141e2e414: sub edi, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x141e2e416: lea eax, [r12 + rdi*2]
    *(bytes<0>*)<sym> = t575;

    // 0x141e2e424: and eax, edi
    *(bytes<0>*)<sym> = t576;

    // 0x141e2e435: cmp r11d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x141e2e449: cmp r12d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x141e2e44c: adc edi, eax
    *(bytes<0>*)<sym> = t579;

    // 0x141e2e454: add edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t580;

    // 0x141e2e45d: sub edx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t581;

    // 0x141e2e46f: sub edx, esi
    *(bytes<0>*)<sym> = t582;

    // 0x141e2e471: add edx, r10d
    *(bytes<0>*)<sym> = t583;

    // 0x141e2e47a: cmp r12d, dword ptr [rbp - 0x124]
    *(bytes<0>*)<sym> = t584;

    // 0x141e2e481: adc edx, 0
    *(bytes<0>*)<sym> = t585;

    // 0x141e2e484: sub edx, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x141e2e487: sub edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t587;

    // 0x141e2e48a: cmp ebx, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x141e2e49a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x52;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x9d;
    *(uint8_t*)0x7fff001fee44 = 0x2e;
    *(uint8_t*)0x7fff001fee43 = 0xfe;
    *(uint8_t*)0x7fff001fee42 = 0x12;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v11722;

    // 0x141e2e4a5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11735;

    // 0x141e2e4b1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t589;
    *(uint8_t*)0x7fff001fee76 = t590;
    *(uint8_t*)0x7fff001fee75 = t591;
    *(uint8_t*)0x7fff001fee74 = t592;
    *(uint8_t*)0x7fff001fee73 = t593;
    *(uint8_t*)0x7fff001fee72 = t594;
    *(uint8_t*)0x7fff001fee71 = t595;
    *(uint64_t*)0x7fff001fee70 = v11748;

    // 0x141e2e4bd: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t596;
    *(uint8_t*)0x7fff001fee96 = t597;
    *(uint8_t*)0x7fff001fee95 = t598;
    *(uint8_t*)0x7fff001fee94 = t599;
    *(uint8_t*)0x7fff001fee93 = t600;
    *(uint8_t*)0x7fff001fee92 = t601;
    *(uint8_t*)0x7fff001fee91 = t602;
    *(uint64_t*)0x7fff001fee90 = v11761;

    // 0x141e2e4c9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t603;
    *(uint8_t*)0x7fff001fef2e = t604;
    *(uint8_t*)0x7fff001fef2d = t605;
    *(uint8_t*)0x7fff001fef2c = t606;
    *(uint8_t*)0x7fff001fef2b = t607;
    *(uint8_t*)0x7fff001fef2a = t608;
    *(uint8_t*)0x7fff001fef29 = t609;
    *(uint64_t*)0x7fff001fef28 = v11774;

    // 0x141e2e4d1: adc edx, 0
    *(bytes<0>*)<sym> = t610;

    // 0x141e2e4d4: sub edx, edi
    *(bytes<0>*)<sym> = t611;

    // 0x141e2e551: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11916;

    // 0x141e2e57d: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v11959;

    // 0x141e2e601: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t612;
    *(uint8_t*)0x7fff001fef66 = t613;
    *(uint8_t*)0x7fff001fef65 = t614;
    *(uint8_t*)0x7fff001fef64 = t615;
    *(uint8_t*)0x7fff001fef63 = t616;
    *(uint8_t*)0x7fff001fef62 = t617;
    *(uint8_t*)0x7fff001fef61 = t618;
    *(uint64_t*)0x7fff001fef60 = v12094;

    // 0x141e2e65f: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t619;
    *(uint8_t*)0x7fff001fef96 = t620;
    *(uint8_t*)0x7fff001fef95 = t621;
    *(uint8_t*)0x7fff001fef94 = t622;
    *(uint8_t*)0x7fff001fef93 = t623;
    *(uint8_t*)0x7fff001fef92 = t624;
    *(uint8_t*)0x7fff001fef91 = t625;
    *(uint64_t*)0x7fff001fef90 = v12186;

    // 0x141e2e6ef: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12371;

    // 0x141e2e761: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12502;

    // 0x141e2e79f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12557;

    // 0x14038f990: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x14038f995;

    // 0x14038f99d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14038f9a1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t626;
    *(uint8_t*)0x7fff001feff6 = t627;
    *(uint8_t*)0x7fff001feff5 = t628;
    *(uint8_t*)0x7fff001feff4 = t629;
    *(uint8_t*)0x7fff001feff3 = t630;
    *(uint8_t*)0x7fff001feff2 = t631;
    *(uint8_t*)0x7fff001feff1 = t632;
    *(uint64_t*)0x7fff001feff0 = v12780;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t633;
    *(uint8_t*)0x7fff001fefee = t634;
    *(uint8_t*)0x7fff001fefed = t635;
    *(uint8_t*)0x7fff001fefec = t636;
    *(uint8_t*)0x7fff001fefeb = t637;
    *(uint8_t*)0x7fff001fefea = t638;
    *(uint8_t*)0x7fff001fefe9 = t639;
    *(uint64_t*)0x7fff001fefe8 = v12788;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t640;
    *(uint8_t*)0x7fff001fefe6 = t641;
    *(uint8_t*)0x7fff001fefe5 = t642;
    *(uint8_t*)0x7fff001fefe4 = t643;
    *(uint8_t*)0x7fff001fefe3 = t644;
    *(uint8_t*)0x7fff001fefe2 = t645;
    *(uint8_t*)0x7fff001fefe1 = t646;
    *(uint64_t*)0x7fff001fefe0 = v12820;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t647;
    *(uint8_t*)0x7fff001fefde = t648;
    *(uint8_t*)0x7fff001fefdd = t649;
    *(uint8_t*)0x7fff001fefdc = t650;
    *(uint8_t*)0x7fff001fefdb = t651;
    *(uint8_t*)0x7fff001fefda = t652;
    *(uint8_t*)0x7fff001fefd9 = t653;
    *(uint64_t*)0x7fff001fefd8 = v12818;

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
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;
```
