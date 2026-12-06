# Devirtualized pseudocode — chain driver_1403d464e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d464e` |
| seed | `0x858cf133fa37be30` |
| insns_emulated | `4000` |
| expected_insns | `1700` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25744` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1593 |
| raw mem_writes | 6208 |
| stmts after lifting | 3479 |
| constant-only writes before fold | 1961 |
| constant-only writes after fold  | 1961 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1129 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25746
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4033)
    t2 = zext<?>(v4036)
    t3 = zext<?>(v4054)
    t4 = zext<?>(v4078)
    t5 = zext<?>(v4109)
    t6 = zext<?>(v4114)
    t7 = zext<?>(v4133)
    t8 = zext<?>(v4142)
    t9 = (v4162 >> 0x30)
   t10 = zext<?>(v4182)
   t11 = zext<?>(v4210)
   t12 = concat(0x0, (((~(v4227) & ~(v4231)) == 1) ? 0x1 : 0x0))
   t13 = (v4031 >> 0x18)
   t14 = zext<?>(v4242)
   t15 = concat(0x0, ((v4257 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v4261)
   t17 = zext<?>(v4314)
   t18 = concat(0x0, (((~(v4350) & ~(v4354)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4358)
   t20 = zext<?>(v4441)
   t21 = zext<?>(v4469)
   t22 = zext<?>(v4533)
   t23 = concat(0x0, (((~(v4550) & ~(v4554)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4560)
   t25 = zext<?>(v4563)
   t26 = zext<?>(v4580)
   t27 = zext<?>(v4585)
   t28 = zext<?>(v4593)
   t29 = zext<?>(v4602)
   t30 = zext<?>(v4618)
   t31 = zext<?>(v4627)
   t32 = concat(0x0, (((~(v4644) & ~(v4648)) == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4668)
   t35 = zext<?>(v4676)
   t36 = zext<?>(v4723)
   t37 = zext<?>(v4732)
   t38 = concat(extract<63:16>(v4749), (extract<15:0>(v4732) + zext<?>(v4743)))
   t39 = zext<?>(v4760)
   t40 = zext<?>(v4763)
   t41 = concat(0x0, (((~(v4782) & ~(v4786)) == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v4802 == 0) ? 0x1 : 0x0))
   t43 = zext<?>(v4806)
   t44 = zext<?>(v4815)
   t45 = zext<?>(v4818)
   t46 = zext<?>(v4827)
   t47 = zext<?>(v4850)
   t48 = concat(0x0, (((~(v4867) & ~(v4871)) == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v4887 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4891)
   t51 = zext<?>(v4899)
   t52 = concat(0x0, ((v4926 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v4926 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4932)
   t55 = zext<?>(v4940)
   t56 = concat(0x0, (((~(v4959) & ~(v4963)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4967)
   t58 = zext<?>(v4997)
   t59 = concat(0x0, (((~(v5014) & ~(v5018)) == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, ((v5034 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5038)
   t62 = zext<?>(v5046)
   t63 = zext<?>(v5054)
   t64 = zext<?>(v5065)
   t65 = zext<?>(v5074)
   t66 = zext<?>(v5091)
   t67 = zext<?>(v5112)
   t68 = zext<?>(v5115)
   t69 = concat(extract<63:8>(v5123), (extract<7:0>(v5115) & extract<7:0>(v4763)))
   t70 = concat(extract<63:8>(v5123), ((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763)))
   t71 = (v4581 << 0x18)
   t72 = (v4534 | v5139)
   t73 = (v4733 << 0x30)
   t74 = (v5146 & v5160)
   t75 = (v5162 | v5153)
   t76 = (v5178 ^ v5176)
   t77 = (v5180 * v5176)
   t78 = (v5191 >> 0x3c)
   t79 = (v5200 >> 0x20)
   t80 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t81 = (v5209 ^ v5187)
   t82 = (v5225 ^ v5223)
   t83 = (v5227 * v5223)
   t84 = (v5238 >> 0x3c)
   t85 = (v5247 >> 0x20)
   t86 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
   t87 = (v5216 * v5176)
   t88 = (v5256 ^ v5234)
   t89 = (v5267 * v5223)
   t90 = (v5274 ^ v5263)
   t91 = (v5287 ^ v5285)
   t92 = (v5289 * v5285)
   t93 = (v5300 >> 0x3c)
   t94 = (v5309 >> 0x20)
   t95 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t96 = (v5325 ^ v5278)
   t97 = (v5318 ^ v5296)
   t98 = (v5334 * v5285)
   t99 = (v5341 ^ v5263)
  t100 = (v5352 ^ v5345)
  t101 = (v5354 | v5327)
  t102 = (v5169 ^ v5368)
  t103 = (v5370 * v5368)
  t104 = (v5381 >> 0x3c)
  t105 = (v5390 >> 0x20)
  t106 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
  t107 = (v5399 ^ v5377)
  t108 = (v5406 * v5368)
  t109 = (v5413 ^ v5263)
  t110 = (v5424 ^ v5417)
  t111 = (v5426 | v5361)
  t112 = concat(extract<63:8>(v5123), ~(((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763))))
  t113 = concat(extract<63:8>(v5433), ((v5438 == 0) ? 0x1 : 0x0))
  t114 = concat(extract<63:8>(v5433), (((v5438 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763)))))
  t115 = concat(extract<63:8>(v5116), (extract<7:0>(v5115) & (((v5438 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763))))))
  t116 = concat(extract<63:8>(v5116), ((extract<7:0>(v5115) & (((v5438 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763))))) ^ (((v5438 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763))))))
  t117 = zext<?>(v5466)
  t118 = zext<?>(v5471)
  t119 = zext<?>(v5491)
  t120 = zext<?>(v5500)
  t121 = zext<?>(v5522)
  t122 = zext<?>(v5531)
  t123 = zext<?>(v5605)
  t124 = zext<?>(v5610)
  t125 = (v7192 ^ v7188)
  t126 = (v7194 * v7188)
  t127 = (v7205 >> 0x3c)
  t128 = (v7214 >> 0x20)
  t129 = (v7216 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
  t130 = (v7223 ^ v7201)
  t131 = (v7249 * v7188)
  t132 = (v7262 ^ v7260)
  t133 = (v7264 * v7260)
  t134 = (v7275 >> 0x3c)
  t135 = (v7284 >> 0x20)
  t136 = (v7286 >> (zext<64>(extract<7:0>(v7277)) & 0x3f))
  t137 = (v7293 ^ v7271)
  t138 = (v7300 * v7260)
  t139 = (v7256 ^ v7307)
  t140 = (v7318 + v7311)
  t141 = (v7330 ^ v7328)
  t142 = (v7332 * v7328)
  t143 = (v7343 >> 0x3c)
  t144 = (v7352 >> 0x20)
  t145 = (v7354 >> (zext<64>(extract<7:0>(v7345)) & 0x3f))
  t146 = (v7361 ^ v7339)
  t147 = (v7368 * v7328)
  t148 = (v7375 ^ v7307)
  t149 = (v7388 ^ v7386)
  t150 = (v7390 * v7386)
  t151 = (v7401 >> 0x3c)
  t152 = (v7410 >> 0x20)
  t153 = (v7412 >> (zext<64>(extract<7:0>(v7403)) & 0x3f))
  t154 = (v7426 ^ v7379)
  t155 = (v7419 ^ v7397)
  t156 = (v7435 * v7386)
  t157 = (v7442 ^ v7307)
  t158 = (v7453 ^ v7446)
  t159 = (v7455 | v7428)
  t160 = concat(0x0, ((v7501 == 1) ? 0x1 : 0x0))
  t161 = (v7507 ^ v7505)
  t162 = (v7509 * v7505)
  t163 = (v7520 >> 0x3c)
  t164 = (v7529 >> 0x20)
  t165 = (v7531 >> (zext<64>(extract<7:0>(v7522)) & 0x3f))
  t166 = (v7538 ^ v7516)
  t167 = (v7545 * v7505)
  t168 = (v7552 ^ v7307)
  t169 = concat(0x0, ((v7578 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7624)
  t171 = (v7625 * v7320)
  t172 = (v7678 - v7632)
  t173 = (v7688 + v7632)
  t174 = (v7647 - v7692)
  t175 = (v7708 + v7700)
  t176 = (v7853 + v7692)
  t177 = (v8181 - v8173)
  t178 = (v8191 + v8183)
  t179 = (v8348 - v8265)
  t180 = (v8265 + v8371)
  t181 = (v8704 - v8702)
  t182 = (v8714 + v8706)
  t183 = -(v8702)
  t184 = (v8755 + v8747)
  t185 = (v8265 + v3157)
  t186 = (v8765 + v8371)
  t187 = (v8781 + v8806)
  t188 = (v8808 + v8816)
  t189 = (v8896 * v8968)
  t190 = zext<?>(v9079)
  t191 = zext<?>(v9084)
  t192 = zext<?>(v9092)
  t193 = zext<?>(v9095)
  t194 = zext<?>(v9103)
  t195 = zext<?>(v9112)
  t196 = zext<?>(v9115)
  t197 = zext<?>(v9123)
  t198 = zext<?>(v9132)
  t199 = zext<?>(v9135)
  t200 = zext<?>(v9144)
  t201 = (v9152 >> 0x18)
  t202 = zext<?>(v9161)
  t203 = zext<?>(v9164)
  t204 = (v9174 >> 0x17)
  t205 = zext<?>(v9183)
  t206 = concat(0x0, (((~(v9200) & ~(v9204)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v9216)
  t208 = zext<?>(v9227)
  t209 = zext<?>(v9236)
  t210 = (v9237 << 0x18)
  t211 = (v9145 | v9247)
  t212 = zext<?>(v9261)
  t213 = (v9269 >> 0x30)
  t214 = (v9077 >> 0x2f)
  t215 = zext<?>(v9285)
  t216 = zext<?>(v9293)
  t217 = concat(0x0, (((~(v9310) & ~(v9314)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v9318)
  t219 = zext<?>(v9327)
  t220 = concat(0x0, ((v9348 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v9352)
  t222 = zext<?>(v9360)
  t223 = zext<?>(v9368)
  t224 = concat(extract<63:16>(v9271), (extract<15:0>(v9271) + zext<?>(v9379)))
  t225 = zext<?>(v9393)
  t226 = zext<?>(v9402)
  t227 = (v9403 << 0x30)
  t228 = (v9254 & v9418)
  t229 = (v9420 | v9411)
  t230 = (v9434 - v9427)
  t231 = (v9463 - v9427)
  t232 = (v9500 + v9528)
  t233 = (v9492 - v9528)
  t234 = concat(extract<63:8>(v9577), 0x1)
  t235 = zext<?>(v10017)
  t236 = zext<?>(v10025)
  t237 = zext<?>(v10044)
  t238 = zext<?>(v10049)
  t239 = zext<?>(v10057)
  t240 = (v10072 >> 0x17)
  t241 = zext<?>(v10081)
  t242 = zext<?>(v10084)
  t243 = zext<?>(v10103)
  t244 = zext<?>(v10106)
  t245 = concat(0x0, (((~(v10140) & ~(v10144)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v10158)
  t247 = zext<?>(v10174)
  t248 = zext<?>(v10183)
  t249 = (v10175 << 0x17)
  t250 = (v10212 >> 0x2e)
  t251 = zext<?>(v10223)
  t252 = concat(0x0, (((~(v10295) & ~(v10299)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v10320)
  t254 = zext<?>(v10329)
  t255 = concat(0x0, ((v10350 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v10354)
  t257 = zext<?>(v10362)
  t258 = zext<?>(v10370)
  t259 = zext<?>(v10379)
  t260 = zext<?>(v10396)
  t261 = (v10405 & v10198)
  t262 = (v10397 << 0x2e)
  t263 = (v10407 | v10414)
  t264 = (v10430 * v10428)
  t265 = (v10436 * v10428)
  t266 = (v10458 - v10454)
  t267 = (v10466 - v10454)
  t268 = (v10541 << 0x18)
  t269 = (v10550 | v10543)
  t270 = (v10552 & v10559)
  t271 = (v10570 + v10568)
  t272 = (v10589 << 0x30)
  t273 = (v10591 - v10582)
  t274 = (v10572 + v10598)
  t275 = (v10614 * v10606)
  t276 = (v10654 + v10616)
  t277 = (v10632 + v10680)
  t278 = (v10680 + v10670)
  t279 = -(v10684)
  t280 = -(v10714)
  t281 = (v10722 + v10740)
  t282 = (v10772 - v10752)
  t283 = (v10764 - v10784)
  t284 = (v10788 + v10796)
  t285 = (v10752 + v10784)
  t286 = (v10774 - v10784)
  t287 = (v10806 + v10822)
  t288 = (v10814 - v10822)
  t289 = (v10853 + v10826)
  t290 = (v10932 + v9427)
  t291 = (v10015 - v10946)
  t292 = (v10953 + v10961)
  t293 = (v10421 - v10977)
  t294 = (v10985 + v10961)
  t295 = (v11001 - v11009)
  t296 = (v11009 + v10977)
  t297 = (v11031 + v11023)
  t298 = (v11775 + v11282)
  t299 = (v11957 * v11955)
  t300 = (v11963 >> 0x20)
  t301 = (v11972 >> 0x3c)
  t302 = (v11965 >> (zext<64>(extract<7:0>(v11974)) & 0x3f))
  t303 = (v11981 ^ v11959)
  t304 = (v11990 * v11955)
  t305 = (v11997 ^ v11951)
  t306 = (v12022 * v12001)
  t307 = -(v12024)
  t308 = (v12040 * v12001)
  t309 = (v12046 ^ v11951)
  t310 = (v12048 ^ v12042)
  t311 = (v12062 * v12001)
  t312 = (v12068 - v12064)
  t313 = extract<63:56>(v2048)
  t314 = extract<55:48>(v2048)
  t315 = extract<47:40>(v2048)
  t316 = extract<39:32>(v2048)
  t317 = extract<31:24>(v2048)
  t318 = extract<23:16>(v2048)
  t319 = extract<15:8>(v2048)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2056)
  t342 = extract<55:48>(v2056)
  t343 = extract<47:40>(v2056)
  t344 = extract<39:32>(v2056)
  t345 = extract<31:24>(v2056)
  t346 = extract<23:16>(v2056)
  t347 = extract<15:8>(v2056)
  t348 = extract<63:56>(v2051)
  t349 = extract<55:48>(v2051)
  t350 = extract<47:40>(v2051)
  t351 = extract<39:32>(v2051)
  t352 = extract<31:24>(v2051)
  t353 = extract<23:16>(v2051)
  t354 = extract<15:8>(v2051)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2055)
  t363 = extract<55:48>(v2055)
  t364 = extract<47:40>(v2055)
  t365 = extract<39:32>(v2055)
  t366 = extract<31:24>(v2055)
  t367 = extract<23:16>(v2055)
  t368 = extract<15:8>(v2055)
  t369 = extract<63:56>(v2057)
  t370 = extract<55:48>(v2057)
  t371 = extract<47:40>(v2057)
  t372 = extract<39:32>(v2057)
  t373 = extract<31:24>(v2057)
  t374 = extract<23:16>(v2057)
  t375 = extract<15:8>(v2057)
  t376 = extract<63:56>(v2403)
  t377 = extract<55:48>(v2403)
  t378 = extract<47:40>(v2403)
  t379 = extract<39:32>(v2403)
  t380 = extract<31:24>(v2403)
  t381 = extract<23:16>(v2403)
  t382 = extract<15:8>(v2403)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v3170)
  t398 = extract<55:48>(v3170)
  t399 = extract<47:40>(v3170)
  t400 = extract<39:32>(v3170)
  t401 = extract<31:24>(v3170)
  t402 = extract<23:16>(v3170)
  t403 = extract<15:8>(v3170)
  t404 = extract<63:56>(v3183)
  t405 = extract<55:48>(v3183)
  t406 = extract<47:40>(v3183)
  t407 = extract<39:32>(v3183)
  t408 = extract<31:24>(v3183)
  t409 = extract<23:16>(v3183)
  t410 = extract<15:8>(v3183)
  t411 = extract<63:56>(v3196)
  t412 = extract<55:48>(v3196)
  t413 = extract<47:40>(v3196)
  t414 = extract<39:32>(v3196)
  t415 = extract<31:24>(v3196)
  t416 = extract<23:16>(v3196)
  t417 = extract<15:8>(v3196)
  t418 = extract<63:56>(v3209)
  t419 = extract<55:48>(v3209)
  t420 = extract<47:40>(v3209)
  t421 = extract<39:32>(v3209)
  t422 = extract<31:24>(v3209)
  t423 = extract<23:16>(v3209)
  t424 = extract<15:8>(v3209)
  t425 = extract<63:56>(v3248)
  t426 = extract<55:48>(v3248)
  t427 = extract<47:40>(v3248)
  t428 = extract<39:32>(v3248)
  t429 = extract<31:24>(v3248)
  t430 = extract<23:16>(v3248)
  t431 = extract<15:8>(v3248)
  t432 = extract<63:56>(v3261)
  t433 = extract<55:48>(v3261)
  t434 = extract<47:40>(v3261)
  t435 = extract<39:32>(v3261)
  t436 = extract<31:24>(v3261)
  t437 = extract<23:16>(v3261)
  t438 = extract<15:8>(v3261)
  t439 = extract<63:56>(v3274)
  t440 = extract<55:48>(v3274)
  t441 = extract<47:40>(v3274)
  t442 = extract<39:32>(v3274)
  t443 = extract<31:24>(v3274)
  t444 = extract<23:16>(v3274)
  t445 = extract<15:8>(v3274)
  t446 = extract<63:56>(v3287)
  t447 = extract<55:48>(v3287)
  t448 = extract<47:40>(v3287)
  t449 = extract<39:32>(v3287)
  t450 = extract<31:24>(v3287)
  t451 = extract<23:16>(v3287)
  t452 = extract<15:8>(v3287)
  t453 = extract<63:56>(v3326)
  t454 = extract<55:48>(v3326)
  t455 = extract<47:40>(v3326)
  t456 = extract<39:32>(v3326)
  t457 = extract<31:24>(v3326)
  t458 = extract<23:16>(v3326)
  t459 = extract<15:8>(v3326)
  t460 = extract<31:0>(v4031)
  t461 = -(v4033)
  t462 = extract<31:24>(v4036)
  t463 = extract<23:16>(v4036)
  t464 = extract<15:8>(v4036)
  t465 = -(extract<31:0>(v4031))
  t466 = extract<63:56>(v4055)
  t467 = extract<55:48>(v4055)
  t468 = extract<47:40>(v4055)
  t469 = extract<39:32>(v4055)
  t470 = extract<31:24>(v4054)
  t471 = extract<23:16>(v4054)
  t472 = extract<15:8>(v4054)
  t473 = (v4054 & 0xffffff)
  t474 = extract<31:24>(v4078)
  t475 = extract<23:16>(v4078)
  t476 = extract<15:8>(v4078)
  t477 = extract<7:0>(v4078)
  t478 = extract<31:0>((v3934 + v4055))
  t479 = (v4109 & 0xffffff)
  t480 = extract<63:56>(v4115)
  t481 = extract<55:48>(v4115)
  t482 = extract<47:40>(v4115)
  t483 = extract<39:32>(v4115)
  t484 = extract<31:24>(v4114)
  t485 = extract<23:16>(v4114)
  t486 = extract<15:8>(v4114)
  t487 = (v4109 - 0x24546781)
  t488 = (v4133 + 0x5ee7)
  t489 = extract<63:56>(v4143)
  t490 = extract<55:48>(v4143)
  t491 = extract<47:40>(v4143)
  t492 = extract<39:32>(v4143)
  t493 = extract<31:24>(v4142)
  t494 = extract<23:16>(v4142)
  t495 = extract<15:8>(v4142)
  t496 = extract<63:56>(v4164)
  t497 = extract<55:48>(v4164)
  t498 = extract<47:40>(v4164)
  t499 = extract<39:32>(v4164)
  t500 = extract<31:24>(v4164)
  t501 = extract<23:16>(v4164)
  t502 = extract<15:8>(v4164)
  t503 = (v4182 & 0xffffff)
  t504 = -(v4210)
  t505 = extract<31:0>((v4233 + v4235))
  t506 = (v4242 & 0xffffff)
  t507 = (extract<31:0>(v4259) & extract<31:0>(v4233))
  t508 = -(v4314)
  t509 = (extract<31:0>(v4356) | v4261)
  t510 = (v4358 + extract<31:0>(v4164))
  t511 = (v4182 - 0x2)
  t512 = (v4469 & 0xffffff)
  t513 = (v4210 - v4533)
  t514 = extract<31:0>(v4556)
  t515 = (v4560 - 0x1)
  t516 = extract<31:0>((v4564 + v4304))
  t517 = (v4580 & 0xffffff)
  t518 = (v4469 + 0xfffc)
  t519 = (v4593 & 0xffffff)
  t520 = (v4602 - v4533)
  t521 = ((v4242 + v4563) + zext<?>(v4612))
  t522 = (v4618 & 0xffffff)
  t523 = (v4314 - v4585)
  t524 = (v4563 & 0xffffff)
  t525 = (extract<31:0>(v4666) & extract<31:0>(v4556))
  t526 = (v4668 | extract<31:0>(v4650))
  t527 = (v4676 + v4441)
  t528 = (v4723 - 0x1)
  t529 = (v4627 - v4585)
  t530 = (extract<15:0>(v4732) + zext<?>(v4743))
  t531 = zext<?>(v4759)
  t532 = (v4760 >> 0xf)
  t533 = -(v4078)
  t534 = (v4036 & 0xffffff)
  t535 = (extract<31:0>(v4235) + extract<31:0>(v4804))
  t536 = extract<31:0>(v4788)
  t537 = (v4815 - v4806)
  t538 = -(v4806)
  t539 = (v4818 & 0xffffff)
  t540 = -(v4850)
  t541 = (extract<31:0>(v4889) & extract<31:0>(v4788))
  t542 = (v4891 | extract<31:0>(v4873))
  t543 = (v4827 & 0xffffff)
  t544 = (extract<31:0>(v4930) & extract<31:0>(v4804))
  t545 = (v4932 | extract<31:0>(v4928))
  t546 = (0x2 - v4114)
  t547 = (v4818 + extract<31:0>(v4965))
  t548 = extract<63:56>(v4976)
  t549 = extract<55:48>(v4976)
  t550 = extract<47:40>(v4976)
  t551 = extract<39:32>(v4976)
  t552 = extract<31:24>(v4967)
  t553 = extract<23:16>(v4967)
  t554 = extract<15:8>(v4967)
  t555 = (v4967 & 0xffffff)
  t556 = -(v4997)
  t557 = (extract<31:0>(v5036) & extract<31:0>(v4965))
  t558 = (v5038 | extract<31:0>(v5020))
  t559 = (v4940 + extract<31:0>(v4164))
  t560 = -(v5054)
  t561 = (v5065 + v4899)
  t562 = (v5074 + v5046)
  t563 = extract<63:56>(v5092)
  t564 = extract<55:48>(v5092)
  t565 = extract<47:40>(v5092)
  t566 = extract<39:32>(v5092)
  t567 = extract<31:24>(v5091)
  t568 = extract<23:16>(v5091)
  t569 = extract<15:8>(v5091)
  t570 = extract<15:0>(v5091)
  t571 = zext<?>(v5111)
  t572 = (v5112 >> 0xf)
  t573 = ((extract<7:0>(v5115) & (((v5438 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763))))) ^ (((v5438 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5115) & extract<7:0>(v4763)) ^ extract<7:0>(v4763)))))
  t574 = zext<?>(v5465)
  t575 = (v4142 * v5466)
  t576 = extract<63:56>(v5467)
  t577 = extract<55:48>(v5467)
  t578 = extract<47:40>(v5467)
  t579 = extract<39:32>(v5467)
  t580 = extract<31:24>(v5466)
  t581 = extract<23:16>(v5466)
  t582 = extract<15:8>(v5466)
  t583 = (0x24546781 + v5471)
  t584 = (v5491 + 0xffffa119)
  t585 = extract<15:8>(v5500)
  t586 = extract<15:0>(v5500)
  t587 = (v4054 + 0x2)
  t588 = (v5522 + 0x30004)
  t589 = (v5531 * v5466)
  t590 = (v5605 + 0xfffffffe)
  t591 = extract<15:8>(v5610)
  t592 = extract<15:0>(v5610)
  t593 = extract<63:56>(v5679)
  t594 = extract<55:48>(v5679)
  t595 = extract<47:40>(v5679)
  t596 = extract<39:32>(v5679)
  t597 = extract<31:24>(v5679)
  t598 = extract<23:16>(v5679)
  t599 = extract<15:8>(v5679)
  t600 = (v7556 - v7563)
  t601 = (extract<31:0>(v7582) & extract<31:0>(v7503))
  t602 = extract<63:56>(v8826)
  t603 = extract<55:48>(v8826)
  t604 = extract<47:40>(v8826)
  t605 = extract<39:32>(v8826)
  t606 = extract<31:24>(v8826)
  t607 = extract<23:16>(v8826)
  t608 = extract<15:8>(v8826)
  t609 = extract<31:0>(v9077)
  t610 = (v9079 & 0xffffff)
  t611 = (v9092 & 0x17fbf0)
  t612 = (v9095 + v9095)
  t613 = extract<31:0>((0xffffffffff97fbf0 + v9077))
  t614 = (v9112 & 0xffffff)
  t615 = -(v9103)
  t616 = extract<31:0>((v9077 + v9124))
  t617 = (v9132 + 0xff97fbf0)
  t618 = (v9135 & 0xffffff)
  t619 = extract<31:0>(v9154)
  t620 = (v9161 & 0xffffff)
  t621 = (extract<31:0>(v9176) & 0xffce0427)
  t622 = (v9144 - v9115)
  t623 = (v9115 - v9084)
  t624 = ((extract<31:0>(v9154) + 0xffe70213) + zext<?>(v9210))
  t625 = (v9216 - v9183)
  t626 = (v9227 - extract<31:0>(v9206))
  t627 = (v9236 & 0xffffff)
  t628 = (extract<31:0>(v9278) & 0x18d25)
  t629 = (v9216 & 0xffffff)
  t630 = (v9261 - v9293)
  t631 = (v9183 + extract<31:0>(v9206))
  t632 = -(v9318)
  t633 = (v9327 & 0xffffff)
  t634 = (extract<31:0>(v9350) & extract<31:0>(v9206))
  t635 = (v9352 | extract<31:0>(v9316))
  t636 = (v9360 + v9285)
  t637 = (v9293 - v9164)
  t638 = (extract<31:0>(v9385) - v9368)
  t639 = (v9393 + 0xffffc692)
  t640 = extract<63:56>(v9427)
  t641 = extract<55:48>(v9427)
  t642 = extract<47:40>(v9427)
  t643 = extract<39:32>(v9427)
  t644 = extract<31:24>(v9427)
  t645 = extract<23:16>(v9427)
  t646 = extract<15:8>(v9427)
  t647 = extract<63:56>(v9465)
  t648 = extract<55:48>(v9465)
  t649 = extract<47:40>(v9465)
  t650 = extract<39:32>(v9465)
  t651 = extract<31:24>(v9465)
  t652 = extract<23:16>(v9465)
  t653 = extract<15:8>(v9465)
  t654 = extract<63:56>(v9554)
  t655 = extract<55:48>(v9554)
  t656 = extract<47:40>(v9554)
  t657 = extract<39:32>(v9554)
  t658 = extract<31:24>(v9554)
  t659 = extract<23:16>(v9554)
  t660 = extract<15:8>(v9554)
  t661 = extract<31:0>(v10015)
  t662 = (v10044 & 0x7fffff)
  t663 = (v10025 & 0x7fffff)
  t664 = extract<31:0>(v10074)
  t665 = (v10081 & 0x7fffff)
  t666 = -(v10057)
  t667 = (v10103 & 0x7fffff)
  t668 = -(extract<31:0>(v10146))
  t669 = (0x7fffff & v10174)
  t670 = extract<31:0>(v10214)
  t671 = (v10183 - v10158)
  t672 = (v10106 + extract<31:0>(v10146))
  t673 = -(v10320)
  t674 = (v10329 & 0x7fffff)
  t675 = (extract<31:0>(v10352) & extract<31:0>(v10146))
  t676 = (v10354 | extract<31:0>(v10301))
  t677 = (v10362 + v10223)
  t678 = (v10379 - v10370)
  t679 = extract<63:56>(v10516)
  t680 = extract<55:48>(v10516)
  t681 = extract<47:40>(v10516)
  t682 = extract<39:32>(v10516)
  t683 = extract<31:24>(v10516)
  t684 = extract<23:16>(v10516)
  t685 = extract<15:8>(v10516)
  t686 = extract<63:56>(v10857)
  t687 = extract<55:48>(v10857)
  t688 = extract<47:40>(v10857)
  t689 = extract<39:32>(v10857)
  t690 = extract<31:24>(v10857)
  t691 = extract<23:16>(v10857)
  t692 = extract<15:8>(v10857)
  t693 = extract<63:56>(v11282)
  t694 = extract<55:48>(v11282)
  t695 = extract<47:40>(v11282)
  t696 = extract<39:32>(v11282)
  t697 = extract<31:24>(v11282)
  t698 = extract<23:16>(v11282)
  t699 = extract<15:8>(v11282)
  t700 = extract<63:56>(v11308)
  t701 = extract<55:48>(v11308)
  t702 = extract<47:40>(v11308)
  t703 = extract<39:32>(v11308)
  t704 = extract<31:24>(v11308)
  t705 = extract<23:16>(v11308)
  t706 = extract<15:8>(v11308)
  t707 = extract<63:56>(v11347)
  t708 = extract<55:48>(v11347)
  t709 = extract<47:40>(v11347)
  t710 = extract<39:32>(v11347)
  t711 = extract<31:24>(v11347)
  t712 = extract<23:16>(v11347)
  t713 = extract<15:8>(v11347)
  t714 = extract<63:56>(v10744)
  t715 = extract<55:48>(v10744)
  t716 = extract<47:40>(v10744)
  t717 = extract<39:32>(v10744)
  t718 = extract<31:24>(v10744)
  t719 = extract<23:16>(v10744)
  t720 = extract<15:8>(v10744)
  t721 = extract<63:56>(v11371)
  t722 = extract<55:48>(v11371)
  t723 = extract<47:40>(v11371)
  t724 = extract<39:32>(v11371)
  t725 = extract<31:24>(v11371)
  t726 = extract<23:16>(v11371)
  t727 = extract<15:8>(v11371)
  t728 = extract<63:56>(v10936)
  t729 = extract<55:48>(v10936)
  t730 = extract<47:40>(v10936)
  t731 = extract<39:32>(v10936)
  t732 = extract<31:24>(v10936)
  t733 = extract<23:16>(v10936)
  t734 = extract<15:8>(v10936)
  t735 = extract<63:56>(v11045)
  t736 = extract<55:48>(v11045)
  t737 = extract<47:40>(v11045)
  t738 = extract<39:32>(v11045)
  t739 = extract<31:24>(v11045)
  t740 = extract<23:16>(v11045)
  t741 = extract<15:8>(v11045)
  t742 = extract<63:56>(v11837)
  t743 = extract<55:48>(v11837)
  t744 = extract<47:40>(v11837)
  t745 = extract<39:32>(v11837)
  t746 = extract<31:24>(v11837)
  t747 = extract<23:16>(v11837)
  t748 = extract<15:8>(v11837)
  t749 = extract<63:56>(v11869)
  t750 = extract<55:48>(v11869)
  t751 = extract<47:40>(v11869)
  t752 = extract<39:32>(v11869)
  t753 = extract<31:24>(v11869)
  t754 = extract<23:16>(v11869)
  t755 = extract<15:8>(v11869)
  t756 = extract<63:56>(v11867)
  t757 = extract<55:48>(v11867)
  t758 = extract<47:40>(v11867)
  t759 = extract<39:32>(v11867)
  t760 = extract<31:24>(v11867)
  t761 = extract<23:16>(v11867)
  t762 = extract<15:8>(v11867)
  t763 = extract<7:0>(v12015)
  t764 = (0x2 * extract<7:0>(v12015))
  t765 = (0x3 * extract<7:0>(v12015))
  t766 = (0x4 * extract<7:0>(v12015))
  t767 = (0x5 * extract<7:0>(v12015))
  t768 = (0x6 * extract<7:0>(v12015))
  t769 = (0x7 * extract<7:0>(v12015))
  t770 = (0x8 * extract<7:0>(v12015))
  t771 = (0x9 * extract<7:0>(v12015))
  t772 = (0xa * extract<7:0>(v12015))
  t773 = (0xb * extract<7:0>(v12015))
  t774 = (0xc * extract<7:0>(v12015))
  t775 = (0xd * extract<7:0>(v12015))
  t776 = (0xe * extract<7:0>(v12015))
  t777 = (0xf * extract<7:0>(v12015))
  t778 = (0x10 * extract<7:0>(v12015))
  t779 = (0x11 * extract<7:0>(v12015))
  t780 = (0x12 * extract<7:0>(v12015))
  t781 = (0x13 * extract<7:0>(v12015))
  t782 = (0x14 * extract<7:0>(v12015))
  t783 = (0x15 * extract<7:0>(v12015))
  t784 = (0x16 * extract<7:0>(v12015))
  t785 = (0x17 * extract<7:0>(v12015))
  t786 = (0x18 * extract<7:0>(v12015))
  t787 = (0x19 * extract<7:0>(v12015))
  t788 = (0x1a * extract<7:0>(v12015))
  t789 = (0x1b * extract<7:0>(v12015))
  t790 = (0x1c * extract<7:0>(v12015))
  t791 = (0x1d * extract<7:0>(v12015))
  t792 = (0x1e * extract<7:0>(v12015))
  t793 = (0x1f * extract<7:0>(v12015))
  t794 = (0x20 * extract<7:0>(v12015))
  t795 = (0x21 * extract<7:0>(v12015))
  t796 = (0x22 * extract<7:0>(v12015))
  t797 = (0x23 * extract<7:0>(v12015))
  t798 = (0x24 * extract<7:0>(v12015))
  t799 = (0x25 * extract<7:0>(v12015))
  t800 = (0x26 * extract<7:0>(v12015))
  t801 = (0x27 * extract<7:0>(v12015))
  t802 = (0x28 * extract<7:0>(v12015))
  t803 = (0x29 * extract<7:0>(v12015))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428c5d7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14205735e: mov rbp, rsp
    rbp = v2783;

    // 0x142057368: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x142057397: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1420573b8: mov rdi, rcx
    rdi = v2881;

    // 0x1420573d4: mov r10, rcx
    r10 = v2913;

    // 0x142057404: mov rsi, r12
    rsi = v2673;

    // 0x142057407: mov rdx, r9
    rdx = v2932;

    // 0x142057410: mov r12, rdx
    r12 = v2967;

    // 0x142057424: mov rdx, rcx
    rdx = v3009;

    // 0x14205742b: or r8, rdx
    r8 = v2956;

    // 0x14205742e: mov rdx, r9
    rdx = v2932;

    // 0x142057435: mov r11, rdx
    r11 = v3029;

    // 0x142057460: or r8, rdx
    r8 = v3089;

    // 0x142057463: or rdi, r10
    rdi = v2915;

    // 0x14205747b: imul rax, rdi
    rax = v3123;

    // 0x142057486: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x142057490: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x14205749b: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x1420574a3: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x1420574ab: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x1420574b9: mov r10, qword ptr [rsi + 0xa8]
    r10 = v2315;

    // 0x1420574c4: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x1420574d2: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x1420574e0: mov rcx, qword ptr [rsi + 0x100]
    rcx = v2055;

    // 0x1420574ee: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x1420574fc: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x142057526: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x142057534: mov rcx, qword ptr [rsi + 0x198]
    rcx = v2729;

    // 0x142057562: mov rdi, rax
    rdi = v3352;

    // 0x142057565: mov r8, rax
    r8 = v3352;

    // 0x142057568: xor rdi, rsi
    rdi = v3374;

    // 0x14205756f: mov rcx, rdi
    rcx = v3387;

    // 0x142057576: mov rax, rdi
    rax = v3387;

    // 0x14205758d: mov r15, rcx
    r15 = v3418;

    // 0x1420575a5: mov rdi, r8
    rdi = v3378;

    // 0x1420575a8: mov rsi, r8
    rsi = v3378;

    // 0x1420575ab: xor rsi, rdx
    rsi = v3450;

    // 0x1420575b2: mov rcx, rsi
    rcx = v3463;

    // 0x1420575b9: mov r8, rsi
    r8 = v3463;

    // 0x1420575e9: mov r13, rcx
    r13 = v3522;

    // 0x142057616: mov rsi, rdi
    rsi = v3452;

    // 0x142057619: mov r10, rdi
    r10 = v3452;

    // 0x14205761c: xor rsi, rax
    rsi = v3579;

    // 0x142057623: mov rcx, rsi
    rcx = v3592;

    // 0x14205762a: mov rdi, rsi
    rdi = v3592;

    // 0x14205765d: or rcx, rdx
    rcx = v3559;

    // 0x14205766d: mov rsi, r10
    rsi = v3583;

    // 0x142057670: xor rsi, rdx
    rsi = v3695;

    // 0x142057677: mov rcx, rsi
    rcx = v3706;

    // 0x14205767e: mov rdi, rsi
    rdi = v3706;

    // 0x1420576ca: mov rsi, r10
    rsi = v3583;

    // 0x1420576cd: xor rsi, rax
    rsi = v3805;

    // 0x1420576d4: mov rcx, rsi
    rcx = v3827;

    // 0x1420576db: mov rdx, rsi
    rdx = v3827;

    // 0x1420576f2: xor r10, rsi
    r10 = v3863;

    // 0x1420576f9: mov rcx, r10
    rcx = v3872;

    // 0x142057700: mov r8, r10
    r8 = v3872;

    // 0x142057736: imul rax, r11
    rax = v3942;

    // 0x14205774b: mov rcx, r13
    rcx = v3950;

    // 0x14205775b: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3971;

    // 0x142057774: mov r14, qword ptr [rbp - 0x50]
    r14 = v3183;

    // 0x142057778: mov eax, r14d
    rax = t1;

    // 0x14205777b: neg eax
    rax = t2;

    // 0x142057786: sub eax, r14d
    rax = t3;

    // 0x142057790: mov ecx, eax
    rcx = t3;

    // 0x142057797: and ecx, edx
    rcx = t4;

    // 0x1420577a7: lea ecx, [r10 + rax]
    rcx = t5;

    // 0x1420577ab: mov eax, ecx
    rax = t5;

    // 0x1420577ad: and eax, edx
    rax = t6;

    // 0x1420577b6: sub ecx, ebx
    rcx = t7;

    // 0x1420577b8: add ecx, 0x5ee7
    rcx = t8;

    // 0x1420577c5: mov r13, r14
    r13 = v4031;

    // 0x1420577c8: shr r13, 0x30
    r13 = t9;

    // 0x1420577d3: mov ecx, r14d
    rcx = t10;

    // 0x1420577d6: sub ecx, r9d
    rcx = t10;

    // 0x1420577df: mov eax, ecx
    rax = t10;

    // 0x1420577e1: and eax, edx
    rax = t11;

    // 0x1420577e8: seta sil
    rsi = t12;

    // 0x1420577ec: shr r14, 0x18
    r14 = t13;

    // 0x1420577f0: lea edi, [rsi + r14]
    rdi = t14;

    // 0x1420577fc: sete bl
    rbx = t15;

    // 0x1420577ff: and ebx, esi
    rbx = t16;

    // 0x14205780e: sub edi, r12d
    rdi = t14;

    // 0x142057811: sub edi, esi
    rdi = t14;

    // 0x142057813: mov r15d, edi
    r15 = t14;

    // 0x142057816: and r15d, edx
    r15 = t17;

    // 0x14205782f: seta r11b
    r11 = t18;

    // 0x142057833: or r11d, ebx
    r11 = t19;

    // 0x14205784b: mov rdx, r10
    rdx = v3934;

    // 0x142057863: add r11d, r13d
    r11 = t20;

    // 0x142057866: sub r11d, r9d
    r11 = t20;

    // 0x142057870: sub ecx, r10d
    rcx = t21;

    // 0x142057873: mov r13, r10
    r13 = v3934;

    // 0x142057898: mov r9d, ecx
    r9 = t21;

    // 0x1420578a1: and r9d, r10d
    r9 = t22;

    // 0x1420578a9: seta sil
    rsi = t23;

    // 0x1420578b1: mov eax, esi
    rax = t24;

    // 0x1420578b3: sub eax, edx
    rax = t25;

    // 0x1420578b7: lea r12d, [rax + rdi]
    r12 = t26;

    // 0x1420578bb: mov ebx, r12d
    rbx = t26;

    // 0x1420578be: and ebx, r10d
    rbx = t27;

    // 0x1420578c1: add ecx, 0xfffc
    rcx = t28;

    // 0x1420578c7: and ecx, r10d
    rcx = t29;

    // 0x1420578cd: adc edi, eax
    rdi = t30;

    // 0x1420578cf: and edi, r10d
    rdi = t31;

    // 0x1420578d7: seta cl
    rcx = t32;

    // 0x1420578e2: sete r10b
    r10 = t33;

    // 0x1420578e6: and r10d, esi
    r10 = t34;

    // 0x1420578e9: or r10d, ecx
    r10 = t35;

    // 0x142057901: add r10d, r11d
    r10 = t36;

    // 0x142057904: sub r10d, ecx
    r10 = t37;

    // 0x142057909: mov eax, r10d
    rax = t37;

    // 0x14205790c: adc ax, 0
    rax = t38;

    // 0x142057910: movzx ecx, ax
    rcx = t39;

    // 0x142057913: shr ecx, 0xf
    rcx = t40;

    // 0x142057918: mov eax, dword ptr [rbp - 0x24]
    rax = t4;

    // 0x14205791e: seta sil
    rsi = t41;

    // 0x14205792e: setne dil
    rdi = t42;

    // 0x142057932: add r14d, edi
    r14 = t43;

    // 0x142057935: mov eax, esi
    rax = t44;

    // 0x142057937: sub eax, r14d
    rax = t45;

    // 0x14205793a: neg r14d
    r14 = t46;

    // 0x14205793d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2976;

    // 0x142057941: add r8d, eax
    r8 = t45;

    // 0x142057944: mov edx, r8d
    rdx = t45;

    // 0x14205794d: and edx, r11d
    rdx = t47;

    // 0x142057955: seta bl
    rbx = t48;

    // 0x14205795f: sete dl
    rdx = t49;

    // 0x142057962: and edx, esi
    rdx = t50;

    // 0x142057964: or edx, ebx
    rdx = t51;

    // 0x142057971: setne al
    rax = t52;

    // 0x142057974: sete sil
    rsi = t53;

    // 0x142057978: and esi, edi
    rsi = t54;

    // 0x14205797a: or esi, eax
    rsi = t55;

    // 0x14205798a: seta al
    rax = t56;

    // 0x14205798d: add r8d, eax
    r8 = t57;

    // 0x142057990: add r13d, r8d
    r13 = t57;

    // 0x14205799a: mov edi, r13d
    rdi = t57;

    // 0x14205799d: and edi, r11d
    rdi = t58;

    // 0x1420579a8: seta bl
    rbx = t59;

    // 0x1420579b4: sete dil
    rdi = t60;

    // 0x1420579b8: and edi, eax
    rdi = t61;

    // 0x1420579ba: or edi, ebx
    rdi = t62;

    // 0x1420579bc: add esi, dword ptr [rbp - 0xb0]
    rsi = t63;

    // 0x1420579c2: mov rax, qword ptr [rbp - 0x90]
    rax = v3029;

    // 0x1420579c9: sub eax, esi
    rax = t64;

    // 0x1420579cb: add eax, edx
    rax = t65;

    // 0x1420579cd: add eax, dword ptr [rbp - 0xb8]
    rax = t65;

    // 0x1420579d3: add eax, edi
    rax = t66;

    // 0x1420579dc: movzx edx, ax
    rdx = t67;

    // 0x1420579df: shr edx, 0xf
    rdx = t68;

    // 0x1420579e2: mov edi, edx
    rdi = t68;

    // 0x1420579e4: and dil, cl
    rdi = t69;

    // 0x1420579e7: xor dil, cl
    rdi = t70;

    // 0x1420579ea: shl r12, 0x18
    r12 = t71;

    // 0x1420579ee: or r9, r12
    r9 = t72;

    // 0x1420579f1: shl r10, 0x30
    r10 = t73;

    // 0x1420579ff: and r9, rax
    r9 = t74;

    // 0x142057a02: or r9, r10
    r9 = t75;

    // 0x142057a0f: mov r8, r9
    r8 = v5169;

    // 0x142057a12: xor r8, rsi
    r8 = t76;

    // 0x142057a15: imul r8, rsi
    r8 = t77;

    // 0x142057a19: mov rcx, r8
    rcx = v5187;

    // 0x142057a1c: shr rcx, 0x3c
    rcx = t78;

    // 0x142057a20: mov rax, r8
    rax = v5187;

    // 0x142057a23: shr rax, 0x20
    rax = t79;

    // 0x142057a27: shr rax, cl
    rax = t80;

    // 0x142057a2a: xor rax, r8
    rax = t81;

    // 0x142057a37: mov r11, r9
    r11 = v5169;

    // 0x142057a3a: xor r11, r10
    r11 = t82;

    // 0x142057a3d: imul r11, r10
    r11 = t83;

    // 0x142057a41: mov rcx, r11
    rcx = v5234;

    // 0x142057a44: shr rcx, 0x3c
    rcx = t84;

    // 0x142057a48: mov r8, r11
    r8 = v5234;

    // 0x142057a4b: shr r8, 0x20
    r8 = t85;

    // 0x142057a4f: shr r8, cl
    r8 = t86;

    // 0x142057a52: imul rax, rsi
    rax = t87;

    // 0x142057a56: xor r8, r11
    r8 = t88;

    // 0x142057a59: imul r8, r10
    r8 = t89;

    // 0x142057a5d: xor r8, rax
    r8 = t90;

    // 0x142057a6a: mov r10, r9
    r10 = v5169;

    // 0x142057a6d: xor r10, rsi
    r10 = t91;

    // 0x142057a70: imul r10, rsi
    r10 = t92;

    // 0x142057a74: mov rcx, r10
    rcx = v5296;

    // 0x142057a77: shr rcx, 0x3c
    rcx = t93;

    // 0x142057a7b: mov r11, r10
    r11 = v5296;

    // 0x142057a7e: shr r11, 0x20
    r11 = t94;

    // 0x142057a82: shr r11, cl
    r11 = t95;

    // 0x142057a8f: xor rcx, r8
    rcx = t96;

    // 0x142057a92: xor r11, r10
    r11 = t97;

    // 0x142057a95: imul r11, rsi
    r11 = t98;

    // 0x142057a99: xor r11, rax
    r11 = t99;

    // 0x142057aa6: xor rsi, r11
    rsi = t100;

    // 0x142057aa9: or rsi, rcx
    rsi = t101;

    // 0x142057ab6: xor r9, r8
    r9 = t102;

    // 0x142057ab9: imul r9, r8
    r9 = t103;

    // 0x142057abd: mov rcx, r9
    rcx = v5377;

    // 0x142057ac0: shr rcx, 0x3c
    rcx = t104;

    // 0x142057ac4: mov r10, r9
    r10 = v5377;

    // 0x142057ac7: shr r10, 0x20
    r10 = t105;

    // 0x142057acb: shr r10, cl
    r10 = t106;

    // 0x142057ace: xor r10, r9
    r10 = t107;

    // 0x142057ad1: imul r10, r8
    r10 = t108;

    // 0x142057ad5: xor r10, rax
    r10 = t109;

    // 0x142057ae2: xor rax, r10
    rax = t110;

    // 0x142057ae5: or rax, rsi
    rax = t111;

    // 0x142057ae8: not dil
    rdi = t112;

    // 0x142057aeb: setne al
    rax = t113;

    // 0x142057aee: and al, dil
    rax = t114;

    // 0x142057af1: and dl, al
    rdx = t115;

    // 0x142057af3: xor dl, al
    rdx = t116;

    // 0x142057af5: movzx eax, dl
    rax = t117;

    // 0x142057af8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4143;

    // 0x142057aff: imul ecx, eax
    rcx = t118;

    // 0x142057b02: mov rsi, rax
    rsi = v5467;

    // 0x142057b0c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4013;

    // 0x142057b13: add eax, ecx
    rax = t119;

    // 0x142057b15: add eax, 0xffffa119
    rax = t120;

    // 0x142057b1a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3979;

    // 0x142057b21: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3998;

    // 0x142057b2c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4055;

    // 0x142057b33: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3934;

    // 0x142057b3a: add eax, ecx
    rax = t121;

    // 0x142057b3c: add eax, 0x30004
    rax = t122;

    // 0x142057b4b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2805;

    // 0x142057b5f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3522;

    // 0x142057b66: mov r9, qword ptr [rbp - 0x20]
    r9 = v3787;

    // 0x142057b6a: imul rdx, r9
    rdx = v5563;

    // 0x142057b6e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3950;

    // 0x142057b75: mov rcx, r14
    rcx = v5577;

    // 0x142057b85: mov r8, qword ptr [rbp - 0x10]
    r8 = v3103;

    // 0x142057b89: imul rcx, r8
    rcx = v5581;

    // 0x142057b8d: imul eax, esi
    rax = t123;

    // 0x142057b90: add eax, -2
    rax = t124;

    // 0x142057bb4: imul rcx, r9
    rcx = v5643;

    // 0x142057bb8: mov rax, r14
    rax = v5577;

    // 0x142057bc1: mov rdi, r8
    rdi = v5599;

    // 0x142057bc4: imul rax, r8
    rax = v5657;

    // 0x142057bc8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3183;

    // 0x142057bf4: imul rax, r9
    rax = v5722;

    // 0x142057bf8: mov rcx, r14
    rcx = v5577;

    // 0x142057c01: imul rcx, rdi
    rcx = v5736;

    // 0x142057c4e: imul rcx, r9
    rcx = v5818;

    // 0x142057c52: mov rax, r14
    rax = v5577;

    // 0x142057c5b: imul rax, rdi
    rax = v5832;

    // 0x142057c80: imul rcx, r9
    rcx = v5882;

    // 0x142057c84: mov rax, r14
    rax = v5577;

    // 0x142057c8d: imul rax, rdi
    rax = v5896;

    // 0x142057cc0: imul rcx, r9
    rcx = v5959;

    // 0x142057cc4: mov rax, r14
    rax = v5577;

    // 0x142057ccd: imul rax, rdi
    rax = v5973;

    // 0x142057cd1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3418;

    // 0x142057cfd: imul rcx, r9
    rcx = v6033;

    // 0x142057d01: mov rax, r14
    rax = v5577;

    // 0x142057d07: imul rax, rdi
    rax = v6047;

    // 0x142057d0b: mov rdi, rax
    rdi = v6055;

    // 0x142057d66: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3222;

    // 0x142057d88: mov r8, qword ptr [rbp - 0x140]
    r8 = v3235;

    // 0x142057d8f: mov rdx, r8
    rdx = v6211;

    // 0x142057db2: imul rsi, qword ptr [rbp - 0x88]
    rsi = v6203;

    // 0x142057dcb: mov r9, r11
    r9 = v5589;

    // 0x142057dce: mov r12, r11
    r12 = v5589;

    // 0x142057dd8: mov r13, r8
    r13 = v6211;

    // 0x142057de8: mov r14, rax
    r14 = v6254;

    // 0x142057deb: xor r14, rbx
    r14 = v6298;

    // 0x142057df2: mov rcx, r14
    rcx = v6309;

    // 0x142057df9: mov r8, r14
    r8 = v6309;

    // 0x142057e21: mov r14, rax
    r14 = v6254;

    // 0x142057e24: xor r14, rbx
    r14 = v6359;

    // 0x142057e2b: mov rcx, r14
    rcx = v6370;

    // 0x142057e32: mov r9, r14
    r9 = v6370;

    // 0x142057e50: mov r14, rax
    r14 = v6254;

    // 0x142057e53: xor r14, rbx
    r14 = v6417;

    // 0x142057e5a: mov rcx, r14
    rcx = v6428;

    // 0x142057e61: mov r15, r14
    r15 = v6428;

    // 0x142057e9c: mov r14, rax
    r14 = v6254;

    // 0x142057e9f: xor r14, rbx
    r14 = v6500;

    // 0x142057ea6: mov rcx, r14
    rcx = v6511;

    // 0x142057ead: mov r15, r14
    r15 = v6511;

    // 0x142057ed8: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6242;

    // 0x142057ee0: imul rdi, qword ptr [rbp - 0x80]
    rdi = v6581;

    // 0x142057eeb: mov r8, rax
    r8 = v6254;

    // 0x142057ef2: mov r9, rax
    r9 = v6254;

    // 0x142057f5b: mov rbx, rcx
    rbx = v6786;

    // 0x142057f68: add r9, r11
    r9 = v6794;

    // 0x142057f6b: mov rcx, r13
    rcx = v6288;

    // 0x142057fa4: mov r15, r10
    r15 = v5542;

    // 0x142057fa7: mov rax, qword ptr [rbp - 0x30]
    rax = v6269;

    // 0x142057fd0: add rax, r8
    rax = v6919;

    // 0x142057fd3: mov r8, qword ptr [rbp - 0x20]
    r8 = v3787;

    // 0x142057fd7: imul r14, r8
    r14 = v6857;

    // 0x142057fde: mov r11, qword ptr [rbp - 0x80]
    r11 = v2838;

    // 0x142057fe2: imul r14, r11
    r14 = v6935;

    // 0x142057fec: mov rsi, rax
    rsi = v6957;

    // 0x14205800d: imul rcx, r8
    rcx = v6986;

    // 0x142058021: mov rax, qword ptr [rbp - 0x18]
    rax = v3222;

    // 0x142058055: imul rcx, r11
    rcx = v6998;

    // 0x142058074: add rax, r10
    rax = v7108;

    // 0x1420580b4: mov r11, rdx
    r11 = v7172;

    // 0x1420580b7: mov r15, qword ptr [rbp - 0x88]
    r15 = v2913;

    // 0x1420580be: imul rdi, r15
    rdi = v7154;

    // 0x1420580cc: mov r13, qword ptr [rbp - 0x138]
    r13 = v3287;

    // 0x1420580d3: mov r10, r13
    r10 = v7190;

    // 0x1420580d6: xor r10, rdx
    r10 = t125;

    // 0x1420580d9: imul r10, rdx
    r10 = t126;

    // 0x1420580dd: mov rcx, r10
    rcx = v7201;

    // 0x1420580e0: shr rcx, 0x3c
    rcx = t127;

    // 0x1420580e4: mov r8, r10
    r8 = v7201;

    // 0x1420580e7: shr r8, 0x20
    r8 = t128;

    // 0x1420580eb: shr r8, cl
    r8 = t129;

    // 0x1420580f8: xor r8, r10
    r8 = t130;

    // 0x1420580fb: imul r8, rdx
    r8 = t131;

    // 0x142058109: mov r10, r13
    r10 = v7190;

    // 0x14205810c: xor r10, rdi
    r10 = t132;

    // 0x14205810f: imul r10, rdi
    r10 = t133;

    // 0x142058113: mov rcx, r10
    rcx = v7271;

    // 0x142058116: shr rcx, 0x3c
    rcx = t134;

    // 0x14205811a: mov rdx, r10
    rdx = v7271;

    // 0x14205811d: shr rdx, 0x20
    rdx = t135;

    // 0x142058121: shr rdx, cl
    rdx = t136;

    // 0x142058124: xor rdx, r10
    rdx = t137;

    // 0x142058127: imul rdx, rdi
    rdx = t138;

    // 0x14205812b: xor r8, rdx
    r8 = t139;

    // 0x142058138: add rdi, r8
    rdi = t140;

    // 0x142058145: mov r11, r13
    r11 = v7190;

    // 0x142058148: xor r11, r10
    r11 = t141;

    // 0x14205814b: imul r11, r10
    r11 = t142;

    // 0x14205814f: mov rcx, r11
    rcx = v7339;

    // 0x142058152: shr rcx, 0x3c
    rcx = t143;

    // 0x142058156: mov r8, r11
    r8 = v7339;

    // 0x142058159: shr r8, 0x20
    r8 = t144;

    // 0x14205815d: shr r8, cl
    r8 = t145;

    // 0x142058160: xor r8, r11
    r8 = t146;

    // 0x142058163: imul r8, r10
    r8 = t147;

    // 0x142058167: xor r8, rdx
    r8 = t148;

    // 0x142058174: mov r11, r13
    r11 = v7190;

    // 0x142058177: xor r11, r10
    r11 = t149;

    // 0x14205817a: imul r11, r10
    r11 = t150;

    // 0x14205817e: mov rcx, r11
    rcx = v7397;

    // 0x142058181: shr rcx, 0x3c
    rcx = t151;

    // 0x142058185: mov rbx, r11
    rbx = v7397;

    // 0x142058188: shr rbx, 0x20
    rbx = t152;

    // 0x14205818c: shr rbx, cl
    rbx = t153;

    // 0x142058199: xor rcx, r8
    rcx = t154;

    // 0x14205819c: xor rbx, r11
    rbx = t155;

    // 0x14205819f: imul rbx, r10
    rbx = t156;

    // 0x1420581a3: xor rbx, rdx
    rbx = t157;

    // 0x1420581b0: xor r8, rbx
    r8 = t158;

    // 0x1420581b3: mov r10, r15
    r10 = v7182;

    // 0x1420581b6: imul r9, r15
    r9 = v6830;

    // 0x1420581ba: imul rsi, r15
    rsi = v6965;

    // 0x1420581be: mov r15, rsi
    r15 = v7468;

    // 0x1420581c1: imul rax, r10
    rax = v7118;

    // 0x1420581ce: or r8, rcx
    r8 = t159;

    // 0x1420581d1: sete bl
    rbx = t160;

    // 0x1420581de: mov r10, r13
    r10 = v7190;

    // 0x1420581e1: xor r10, r8
    r10 = t161;

    // 0x1420581e4: imul r10, r8
    r10 = t162;

    // 0x1420581e8: mov rcx, r10
    rcx = v7516;

    // 0x1420581eb: shr rcx, 0x3c
    rcx = t163;

    // 0x1420581ef: mov r11, r10
    r11 = v7516;

    // 0x1420581f2: shr r11, 0x20
    r11 = t164;

    // 0x1420581f6: shr r11, cl
    r11 = t165;

    // 0x1420581f9: xor r11, r10
    r11 = t166;

    // 0x1420581fc: imul r11, r8
    r11 = t167;

    // 0x142058200: xor r11, rdx
    r11 = t168;

    // 0x142058216: sete dl
    rdx = t169;

    // 0x142058223: mov r9, qword ptr [rbp - 0x68]
    r9 = v3583;

    // 0x142058227: xor r9, rax
    r9 = v7584;

    // 0x14205822e: mov rcx, r9
    rcx = v7595;

    // 0x142058235: mov r8, r9
    r8 = v7595;

    // 0x14205823f: and edx, ebx
    rdx = t170;

    // 0x142058241: imul rdx, rdi
    rdx = t171;

    // 0x142058250: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x142058256: mov r12, qword ptr [rbp - 0x80]
    r12 = v2838;

    // 0x14205826b: sub rdi, rdx
    rdi = t172;

    // 0x14205826e: imul rdi, rax
    rdi = v7680;

    // 0x142058272: add rdi, rdx
    rdi = t173;

    // 0x142058275: sub r8, rdi
    r8 = t174;

    // 0x142058282: add rax, r8
    rax = t175;

    // 0x14205828f: mov r9, r13
    r9 = v7580;

    // 0x142058292: xor r9, rdx
    r9 = v7718;

    // 0x142058299: mov rcx, r9
    rcx = v7729;

    // 0x1420582a0: mov r8, r9
    r8 = v7729;

    // 0x1420582b7: mov r10, r13
    r10 = v7580;

    // 0x1420582ba: xor r10, r9
    r10 = v7765;

    // 0x1420582c1: mov rcx, r10
    rcx = v7776;

    // 0x1420582c8: mov rbx, r10
    rbx = v7776;

    // 0x1420582e5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3787;

    // 0x1420582f0: imul rax, rcx
    rax = v7710;

    // 0x142058310: mov r11, rcx
    r11 = v7891;

    // 0x142058324: mov r9, r13
    r9 = v7580;

    // 0x142058327: xor r9, rdx
    r9 = v7906;

    // 0x14205832e: mov rcx, r9
    rcx = v7917;

    // 0x142058335: mov r10, r9
    r10 = v7917;

    // 0x14205836d: mov r9, r13
    r9 = v7580;

    // 0x142058370: xor r9, rdx
    r9 = v7990;

    // 0x142058377: mov rcx, r9
    rcx = v8001;

    // 0x14205837e: mov r10, r9
    r10 = v8001;

    // 0x1420583c7: mov rbx, r13
    rbx = v7580;

    // 0x1420583ca: xor rbx, r10
    rbx = v8102;

    // 0x1420583d1: mov rcx, rbx
    rcx = v8113;

    // 0x1420583d8: mov r11, rbx
    r11 = v8113;

    // 0x1420583f7: add rax, rdi
    rax = t176;

    // 0x1420583fa: mov rcx, r11
    rcx = v8155;

    // 0x1420583fd: sub rcx, rax
    rcx = t177;

    // 0x14205840a: add r10, rcx
    r10 = t178;

    // 0x142058426: mov r8, r14
    r8 = v8142;

    // 0x142058429: xor r8, rsi
    r8 = v8225;

    // 0x142058430: mov rcx, r8
    rcx = v8236;

    // 0x142058437: mov rdi, r8
    rdi = v8236;

    // 0x142058441: add r10, rax
    r10 = v8173;

    // 0x142058455: mov r8, r14
    r8 = v8142;

    // 0x142058458: xor r8, rax
    r8 = v8284;

    // 0x14205845f: mov rcx, r8
    rcx = v8295;

    // 0x142058466: mov rsi, r8
    rsi = v8295;

    // 0x142058477: mov r15, qword ptr [rbp - 0x88]
    r15 = v2913;

    // 0x142058481: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x142058491: sub rax, r10
    rax = t179;

    // 0x14205849b: imul rax, rcx
    rax = v8350;

    // 0x1420584bd: mov rbx, r8
    rbx = v8409;

    // 0x1420584d1: mov r8, r14
    r8 = v8142;

    // 0x1420584d4: mov r11, r14
    r11 = v8142;

    // 0x1420584d7: xor r8, rdi
    r8 = v8424;

    // 0x1420584de: mov rcx, r8
    rcx = v8437;

    // 0x1420584e5: mov r9, r8
    r9 = v8437;

    // 0x14205851f: mov r8, r11
    r8 = v8428;

    // 0x142058529: xor r8, rdi
    r8 = v8510;

    // 0x142058530: mov rcx, r8
    rcx = v8532;

    // 0x142058537: mov r9, r8
    r9 = v8532;

    // 0x14205854e: mov r14, r15
    r14 = v8335;

    // 0x142058581: mov r8, r11
    r8 = v8428;

    // 0x142058584: xor r8, rdi
    r8 = v8633;

    // 0x14205858b: mov rcx, r8
    rcx = v8644;

    // 0x142058592: mov r9, r8
    r9 = v8644;

    // 0x1420585ad: lea rcx, [r10 + rax]
    rcx = t180;

    // 0x1420585b1: mov rsi, r9
    rsi = v8684;

    // 0x1420585b4: sub rsi, rcx
    rsi = t181;

    // 0x1420585c1: add rdi, rsi
    rdi = t182;

    // 0x1420585ce: mov r15, rsi
    r15 = v8726;

    // 0x1420585d1: neg rcx
    rcx = t183;

    // 0x1420585d4: sub rcx, rdi
    rcx = v8739;

    // 0x1420585e1: add rsi, rcx
    rsi = t184;

    // 0x1420585e4: add r10, qword ptr [rbp - 0x168]
    r10 = t185;

    // 0x1420585eb: add r10, rax
    r10 = t186;

    // 0x1420585ee: add r10, rdi
    r10 = v8773;

    // 0x1420585f1: mov rax, qword ptr [rbp - 0x78]
    rax = v6792;

    // 0x1420585ff: mov r12, rax
    r12 = v8798;

    // 0x14205860c: add r10, rax
    r10 = t187;

    // 0x142058614: add r10, rax
    r10 = t188;

    // 0x142058617: add r10, rsi
    r10 = v8818;

    // 0x142058629: mov rdi, r13
    rdi = v7580;

    // 0x14205862f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3666;

    // 0x142058636: or rcx, qword ptr [rbp - 0x118]
    rcx = v2881;

    // 0x14205863d: mov r11, qword ptr [rbp - 0x160]
    r11 = v3566;

    // 0x142058644: or r11, qword ptr [rbp - 0x150]
    r11 = v3770;

    // 0x14205864b: or r11, rcx
    r11 = v8873;

    // 0x14205864e: mov r8, qword ptr [rbp - 0x100]
    r8 = v3170;

    // 0x142058655: mov rsi, r8
    rsi = v8896;

    // 0x142058658: sub rsi, rdi
    rsi = v8898;

    // 0x14205865b: mov rax, qword ptr [rbp - 0x10]
    rax = v8203;

    // 0x14205865f: or rax, r11
    rax = v8889;

    // 0x14205866a: add rsi, rdi
    rsi = v8864;

    // 0x142058675: mov rdi, r13
    rdi = v7580;

    // 0x14205867b: mov r9, rdi
    r9 = v8959;

    // 0x14205868c: imul r8, rcx
    r8 = t189;

    // 0x142058690: sub r9, rsi
    r9 = v8966;

    // 0x142058693: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8358;

    // 0x14205869b: sub rdi, rsi
    rdi = v8970;

    // 0x14205869e: sub rdi, r9
    rdi = v8992;

    // 0x1420586a1: sub r8, rsi
    r8 = v8974;

    // 0x1420586a4: sub r8, r9
    r8 = v9008;

    // 0x1420586a7: mov rcx, r8
    rcx = v9016;

    // 0x1420586aa: add r9, rsi
    r9 = v8932;

    // 0x1420586b1: sub rcx, rdi
    rcx = v9024;

    // 0x1420586b4: add r9, rdi
    r9 = v9034;

    // 0x1420586bb: add r9, rcx
    r9 = v9054;

    // 0x1420586c5: mov r14, qword ptr [rbp - 0x110]
    r14 = v3209;

    // 0x1420586cc: mov edi, r14d
    rdi = t190;

    // 0x1420586d5: and edi, r8d
    rdi = t191;

    // 0x1420586d8: mov ecx, r14d
    rcx = t192;

    // 0x1420586db: and ecx, 0x17fbf0
    rcx = t193;

    // 0x1420586e1: add ecx, ecx
    rcx = t194;

    // 0x1420586e3: lea ebx, [r14 - 0x680410]
    rbx = t195;

    // 0x1420586ea: and ebx, r8d
    rbx = t196;

    // 0x1420586ed: neg ecx
    rcx = t197;

    // 0x1420586ef: lea eax, [r14 + rcx]
    rax = t198;

    // 0x1420586f3: add eax, 0xff97fbf0
    rax = t199;

    // 0x1420586f8: and eax, r8d
    rax = t200;

    // 0x1420586fb: mov rcx, r14
    rcx = v9077;

    // 0x1420586fe: shr rcx, 0x18
    rcx = t201;

    // 0x142058702: mov esi, ecx
    rsi = t202;

    // 0x142058704: and esi, r8d
    rsi = t203;

    // 0x14205870d: mov r8, r14
    r8 = v9077;

    // 0x142058710: shr r8, 0x17
    r8 = t204;

    // 0x142058714: and r8d, 0xffce0427
    r8 = t205;

    // 0x142058720: seta r9b
    r9 = t206;

    // 0x142058726: adc ecx, 0xffe70213
    rcx = t207;

    // 0x14205872c: mov edi, ecx
    rdi = t207;

    // 0x14205872e: sub edi, r8d
    rdi = t208;

    // 0x142058731: sub edi, r9d
    rdi = t209;

    // 0x142058734: mov ebx, edi
    rbx = t209;

    // 0x142058736: shl rdi, 0x18
    rdi = t210;

    // 0x14205873a: or rax, rdi
    rax = t211;

    // 0x14205873d: and ebx, r10d
    rbx = t212;

    // 0x142058740: mov rdi, r14
    rdi = v9077;

    // 0x142058743: shr rdi, 0x30
    rdi = t213;

    // 0x142058747: shr r14, 0x2f
    r14 = t214;

    // 0x14205874b: and r14d, 0x18d25
    r14 = t215;

    // 0x142058752: and ecx, r10d
    rcx = t216;

    // 0x14205875a: seta r10b
    r10 = t217;

    // 0x14205875e: add r8d, r9d
    r8 = t218;

    // 0x142058761: neg r8d
    r8 = t219;

    // 0x14205876d: sete bl
    rbx = t220;

    // 0x142058770: and ebx, r9d
    rbx = t221;

    // 0x142058773: or ebx, r10d
    rbx = t222;

    // 0x142058776: add ebx, r14d
    rbx = t223;

    // 0x14205877b: adc di, 0
    rdi = t224;

    // 0x14205877f: sub edi, ebx
    rdi = t225;

    // 0x142058781: add edi, 0xffffc692
    rdi = t226;

    // 0x142058787: shl rdi, 0x30
    rdi = t227;

    // 0x142058795: and rax, r10
    rax = t228;

    // 0x142058798: or rax, rdi
    rax = t229;

    // 0x14205879b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3183;

    // 0x14205879f: sub rdi, rax
    rdi = t230;

    // 0x1420587a9: mov r14, qword ptr [rbp - 0x38]
    r14 = v8910;

    // 0x1420587ad: mov rcx, r14
    rcx = v9455;

    // 0x1420587b4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3274;

    // 0x1420587bb: sub rsi, rax
    rsi = t231;

    // 0x1420587c5: sub rsi, rcx
    rsi = v9465;

    // 0x1420587c8: sub rdi, rcx
    rdi = v9436;

    // 0x1420587cb: add rcx, rax
    rcx = v9427;

    // 0x1420587d2: mov rax, r15
    rax = v8737;

    // 0x1420587d5: or rax, rdx
    rax = v8986;

    // 0x1420587d8: imul rsi, rax
    rsi = v9484;

    // 0x1420587dc: mov r8, rax
    r8 = v9521;

    // 0x1420587df: add rcx, rsi
    rcx = t232;

    // 0x1420587e2: sub rdi, rsi
    rdi = t233;

    // 0x1420587e9: add rdi, rcx
    rdi = v9534;

    // 0x1420587f0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3196;

    // 0x1420587f4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6254;

    // 0x1420587f8: sub rcx, rsi
    rcx = v9573;

    // 0x14205880e: mov rax, r12
    rax = v8804;

    // 0x142058815: or rax, r15
    rax = v8737;

    // 0x14205881c: or rdx, rax
    rdx = v9627;

    // 0x142058823: add rdx, rsi
    rdx = v9575;

    // 0x14205882a: mov rax, qword ptr [rbp - 0x190]
    rax = v8073;

    // 0x14205883f: setne cl
    rcx = t234;

    // 0x142058842: or cl, byte ptr [rbp - 0x118]
    rcx = t234;

    // 0x14205885d: or r8, r12
    r8 = v9532;

    // 0x142058864: or r11, r8
    r11 = v9715;

    // 0x142058867: imul rax, r11
    rax = v9711;

    // 0x142058883: mov rsi, r13
    rsi = v7580;

    // 0x14205888e: mov r15, r13
    r15 = v7580;

    // 0x1420588bf: or rax, r8
    rax = v9844;

    // 0x1420588fd: or rax, r9
    rax = v9970;

    // 0x142058900: mov r11, qword ptr [rbp - 0x98]
    r11 = v3248;

    // 0x142058907: sub r11, rax
    r11 = v9991;

    // 0x14205890e: add r11, rax
    r11 = v9984;

    // 0x142058914: mov r12, qword ptr [rbp - 0x138]
    r12 = v3287;

    // 0x14205891b: or eax, r12d
    rax = t235;

    // 0x14205891e: add r13d, r12d
    r13 = t236;

    // 0x142058921: mov edx, r13d
    rdx = t236;

    // 0x142058927: mov esi, r12d
    rsi = t237;

    // 0x14205892f: and esi, ecx
    rsi = t238;

    // 0x142058931: and edx, ecx
    rdx = t239;

    // 0x142058936: mov rax, r12
    rax = v10015;

    // 0x142058939: shr rax, 0x17
    rax = t240;

    // 0x14205893d: mov r10d, eax
    r10 = t241;

    // 0x142058940: and r10d, ecx
    r10 = t242;

    // 0x142058949: mov r9, r15
    r9 = v9785;

    // 0x142058950: lea ebx, [r9 + rax]
    rbx = t243;

    // 0x142058954: or eax, r9d
    rax = t244;

    // 0x142058965: seta r8b
    r8 = t245;

    // 0x142058969: add ebx, edi
    rbx = t243;

    // 0x14205896b: mov edx, ebx
    rdx = t243;

    // 0x14205896d: and edx, r14d
    rdx = t246;

    // 0x142058972: sub ebx, r8d
    rbx = t247;

    // 0x142058975: and r14d, ebx
    r14 = t248;

    // 0x142058978: shl rbx, 0x17
    rbx = t249;

    // 0x14205897c: or r13, rbx
    r13 = v10191;

    // 0x142058983: mov rsi, r12
    rsi = v10015;

    // 0x142058986: shr rsi, 0x2e
    rsi = t250;

    // 0x14205898d: or ebx, esi
    rbx = t251;

    // 0x1420589b3: seta cl
    rcx = t252;

    // 0x1420589b6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7077;

    // 0x1420589bd: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7230;

    // 0x1420589c4: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v7474;

    // 0x1420589cf: add eax, r8d
    rax = t253;

    // 0x1420589d2: neg eax
    rax = t254;

    // 0x1420589db: sete dl
    rdx = t255;

    // 0x1420589de: and edx, r8d
    rdx = t256;

    // 0x1420589e1: or edx, ecx
    rdx = t257;

    // 0x1420589e3: add edx, ebx
    rdx = t258;

    // 0x1420589e5: add r15d, esi
    r15 = t259;

    // 0x1420589e8: add r15d, r10d
    r15 = t259;

    // 0x1420589eb: sub r15d, edx
    r15 = t260;

    // 0x1420589f8: and rax, r13
    rax = t261;

    // 0x1420589fb: shl r15, 0x2e
    r15 = t262;

    // 0x1420589ff: or rax, r15
    rax = t263;

    // 0x142058a0c: mov rdx, rax
    rdx = v10421;

    // 0x142058a0f: imul rdx, rcx
    rdx = t264;

    // 0x142058a13: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3248;

    // 0x142058a1a: imul rdi, rcx
    rdi = t265;

    // 0x142058a1e: mov rcx, rax
    rcx = v10421;

    // 0x142058a21: sub rcx, r11
    rcx = v10442;

    // 0x142058a24: mov r14, qword ptr [rbp - 0x58]
    r14 = v8358;

    // 0x142058a28: imul rcx, r14
    rcx = v10444;

    // 0x142058a2c: sub rdx, r11
    rdx = v10432;

    // 0x142058a2f: sub rdi, r11
    rdi = v10438;

    // 0x142058a32: lea rsi, [r11 + rcx]
    rsi = v10454;

    // 0x142058a36: sub rdx, rcx
    rdx = t266;

    // 0x142058a39: sub rdi, rcx
    rdi = t267;

    // 0x142058a41: add rsi, rdx
    rsi = v10474;

    // 0x142058a44: sub rdi, rdx
    rdi = v10484;

    // 0x142058a4c: add rdi, rsi
    rdi = v10496;

    // 0x142058a68: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4976;

    // 0x142058a6f: shl rsi, 0x18
    rsi = t268;

    // 0x142058a73: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4115;

    // 0x142058a7a: or rcx, rsi
    rcx = t269;

    // 0x142058a87: and rcx, rsi
    rcx = t270;

    // 0x142058a8a: mov rsi, rcx
    rsi = v10561;

    // 0x142058a97: add rcx, rsi
    rcx = t271;

    // 0x142058aa8: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5092;

    // 0x142058aaf: shl rdi, 0x30
    rdi = t272;

    // 0x142058ab3: sub rdi, rsi
    rdi = t273;

    // 0x142058ab6: add rcx, rdi
    rcx = t274;

    // 0x142058ab9: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5467;

    // 0x142058ac0: imul r9, rcx
    r9 = t275;

    // 0x142058ac4: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v2851;

    // 0x142058acb: sub rdx, rdi
    rdx = v10537;

    // 0x142058ace: mov r8, qword ptr [rbp - 0x70]
    r8 = v7660;

    // 0x142058ad2: imul rdx, r8
    rdx = v10622;

    // 0x142058ad6: sub rsi, rdi
    rsi = v10582;

    // 0x142058ae9: add rcx, r9
    rcx = t276;

    // 0x142058aec: lea rsi, [rdx + rdi]
    rsi = v10632;

    // 0x142058afe: mov r11, qword ptr [rbp - 0x20]
    r11 = v7835;

    // 0x142058b02: imul rcx, r11
    rcx = v10662;

    // 0x142058b06: add rdx, rcx
    rdx = t277;

    // 0x142058b09: add rcx, rsi
    rcx = t278;

    // 0x142058b0c: sub rdi, rdx
    rdi = t279;

    // 0x142058b0f: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8203;

    // 0x142058b17: add rdx, rdi
    rdx = v10684;

    // 0x142058b1a: add rcx, rdi
    rcx = v10692;

    // 0x142058b1d: neg rdx
    rdx = t280;

    // 0x142058b20: mov r15, qword ptr [rbp - 0x18]
    r15 = v9715;

    // 0x142058b24: imul rdx, r15
    rdx = v10730;

    // 0x142058b28: add rcx, rdx
    rcx = t281;

    // 0x142058b2b: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3339;

    // 0x142058b32: mov r9, qword ptr [rbp - 0x128]
    r9 = v3505;

    // 0x142058b43: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3261;

    // 0x142058b4a: sub rdi, rsi
    rdi = t282;

    // 0x142058b4d: mov rdx, r8
    rdx = v10630;

    // 0x142058b50: imul rdx, rdi
    rdx = v10774;

    // 0x142058b54: sub r9, rdx
    r9 = t283;

    // 0x142058b61: add r9, r10
    r9 = t284;

    // 0x142058b64: add rsi, rdx
    rsi = t285;

    // 0x142058b67: sub rdi, rdx
    rdi = t286;

    // 0x142058b6a: imul r9, r11
    r9 = v10798;

    // 0x142058b6e: add rsi, r9
    rsi = t287;

    // 0x142058b71: sub rdi, r9
    rdi = t288;

    // 0x142058b74: mov r8, rbx
    r8 = v10708;

    // 0x142058b77: mov rdx, r15
    rdx = v10738;

    // 0x142058b7a: or rdx, rbx
    rdx = v10844;

    // 0x142058b7d: imul rdx, rdi
    rdx = v10834;

    // 0x142058b81: add rdx, rsi
    rdx = t289;

    // 0x142058b88: mov r9, qword ptr [rbp - 0x118]
    r9 = v2881;

    // 0x142058b8f: mov r13, r9
    r13 = v10876;

    // 0x142058b92: mov r10, r14
    r10 = v10452;

    // 0x142058b95: or r13, r14
    r13 = v10452;

    // 0x142058b98: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3666;

    // 0x142058b9f: or r13, rbx
    r13 = v10882;

    // 0x142058ba2: mov r11, qword ptr [rbp - 0x160]
    r11 = v3566;

    // 0x142058ba9: or r13, r11
    r13 = v10891;

    // 0x142058bac: mov r14, qword ptr [rbp - 0x150]
    r14 = v3770;

    // 0x142058bb3: or r13, r14
    r13 = v10900;

    // 0x142058bb6: or r13, r8
    r13 = v10909;

    // 0x142058bb9: mov r15, qword ptr [rbp - 0x60]
    r15 = v9627;

    // 0x142058bbd: or r13, r15
    r13 = v10916;

    // 0x142058bc0: imul r13, qword ptr [rbp - 0x120]
    r13 = v9465;

    // 0x142058bc8: add r13, qword ptr [rbp - 0x188]
    r13 = t290;

    // 0x142058bdd: sub r12, rdx
    r12 = t291;

    // 0x142058bea: add r12, rsi
    r12 = t292;

    // 0x142058bed: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8910;

    // 0x142058bf5: add rdx, rdi
    rdx = v10946;

    // 0x142058bf8: sub rax, rdx
    rax = t293;

    // 0x142058bfb: add rax, rsi
    rax = t294;

    // 0x142058bfe: sub r12, rdi
    r12 = v10963;

    // 0x142058c01: imul rax, r10
    rax = v10993;

    // 0x142058c05: mov rdi, r10
    rdi = v10880;

    // 0x142058c08: sub r12, rax
    r12 = t295;

    // 0x142058c0b: add rax, rdx
    rax = t296;

    // 0x142058c18: add r8, rax
    r8 = t297;

    // 0x142058c1f: add r8, r12
    r8 = v11033;

    // 0x142058c22: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v3313;

    // 0x142058c3a: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3300;

    // 0x142058c56: mov r15, rdi
    r15 = v11013;

    // 0x142058c5c: mov r10, r14
    r10 = v10907;

    // 0x142058c62: mov r9, rbx
    r9 = v10889;

    // 0x142058c74: mov r9, qword ptr [rbp - 0x88]
    r9 = v2913;

    // 0x142058c81: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v8409;

    // 0x142058c99: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7891;

    // 0x142058ca7: or r11, rax
    r11 = v11185;

    // 0x142058caa: mov rax, qword ptr [rbp - 0x78]
    rax = v6792;

    // 0x142058cb1: or rax, rbx
    rax = v11151;

    // 0x142058cb4: or rax, r11
    rax = v11187;

    // 0x142058cb7: mov r9, rax
    r9 = v11210;

    // 0x142058cba: mul rdx
    rax = v11077;

    // 0x142058cc1: add rdx, rsi
    rdx = v11224;

    // 0x142058cd2: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v8486;

    // 0x142058ce0: mov rsi, qword ptr [rbp - 0x208]
    rsi = v3326;

    // 0x142058ce7: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v8428;

    // 0x142058cee: sub rsi, r10
    rsi = v11261;

    // 0x142058cf8: mov r12, qword ptr [rbp - 0x210]
    r12 = v2963;

    // 0x142058cff: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v8826;

    // 0x142058d0a: mov r11, qword ptr [rbp - 0x100]
    r11 = v9058;

    // 0x142058d16: mov r11, qword ptr [rbp - 0x50]
    r11 = v9554;

    // 0x142058d1f: mov r11, qword ptr [rbp - 0x40]
    r11 = v9656;

    // 0x142058d28: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9744;

    // 0x142058d37: mov r11, qword ptr [rbp - 0x98]
    r11 = v10516;

    // 0x142058d4e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10857;

    // 0x142058d80: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9594;

    // 0x142058d8c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8910;

    // 0x142058d92: mov r11, qword ptr [rbp - 0x30]
    r11 = v8804;

    // 0x142058d96: or rcx, r11
    rcx = v11457;

    // 0x142058d9d: add rcx, r10
    rcx = v11263;

    // 0x142058db2: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3157;

    // 0x142058dd4: mov r8, qword ptr [rbp - 0x10]
    r8 = v8203;

    // 0x142058de9: sub rsi, rax
    rsi = v11491;

    // 0x142058df4: sub rsi, rcx
    rsi = v11535;

    // 0x142058e08: add rcx, rax
    rcx = v11521;

    // 0x142058e15: add rax, rcx
    rax = v11585;

    // 0x142058e18: add rax, rdi
    rax = v11587;

    // 0x142058e3d: mov rax, qword ptr [rbp - 0x70]
    rax = v7660;

    // 0x142058e4b: imul r10, rax
    r10 = v11639;

    // 0x142058e4f: imul rsi, rax
    rsi = v11629;

    // 0x142058e60: imul rax, qword ptr [rbp - 0x20]
    rax = v11651;

    // 0x142058e79: sub rsi, rcx
    rsi = v11663;

    // 0x142058e89: imul rdx, r15
    rdx = v11695;

    // 0x142058e90: mov rdi, rsi
    rdi = v11707;

    // 0x142058ea5: mov rdi, r10
    rdi = v11641;

    // 0x142058eb2: add rdi, rcx
    rdi = v11741;

    // 0x142058eb8: add rdi, rsi
    rdi = v11757;

    // 0x142058ec8: add rax, r9
    rax = t298;

    // 0x142058ed2: pop rbp
    rbp = v2057;

    // 0x14048278a: mov rsp, r12
    rsp = v11280;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11295;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11308;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11321;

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
    r9 = v11347;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10744;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11371;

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
    rbx = v10936;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11045;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11470;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11823;

    // 0x14014ff7b: mov rax, rcx
    rax = v11817;

    // 0x14014ff88: mov r10, rsi
    r10 = v11951;

    // 0x14014ff8b: imul r10, r8
    r10 = t299;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11959;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t300;

    // 0x14014ff96: mov rcx, r10
    rcx = v11959;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t301;

    // 0x14014ff9d: shr rbx, cl
    rbx = t302;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11873;

    // 0x14014ffa3: xor rbx, r10
    rbx = t303;

    // 0x14014ffa6: imul rbx, r8
    rbx = t304;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t305;

    // 0x14014ffb1: or rax, r9
    rax = v11847;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t306;

    // 0x14014ffc9: neg rcx
    rcx = t307;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t308;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t309;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t310;

    // 0x14014fff8: imul rdx, rbx
    rdx = t311;

    // 0x140150003: sub r9, rdx
    r9 = t312;

    // 0x140150006: mov rdx, rax
    rdx = v12015;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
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
    *(uint8_t*)0x7fff001fee77 = t320;
    *(uint8_t*)0x7fff001fee76 = t321;
    *(uint8_t*)0x7fff001fee75 = t322;
    *(uint8_t*)0x7fff001fee74 = t323;
    *(uint8_t*)0x7fff001fee73 = t324;
    *(uint8_t*)0x7fff001fee72 = t325;
    *(uint8_t*)0x7fff001fee71 = t326;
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
    *(uint8_t*)0x7fff001fee97 = t327;
    *(uint8_t*)0x7fff001fee96 = t328;
    *(uint8_t*)0x7fff001fee95 = t329;
    *(uint8_t*)0x7fff001fee94 = t330;
    *(uint8_t*)0x7fff001fee93 = t331;
    *(uint8_t*)0x7fff001fee92 = t332;
    *(uint8_t*)0x7fff001fee91 = t333;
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
    *(uint8_t*)0x7fff001feecf = t334;
    *(uint8_t*)0x7fff001feece = t335;
    *(uint8_t*)0x7fff001feecd = t336;
    *(uint8_t*)0x7fff001feecc = t337;
    *(uint8_t*)0x7fff001feecb = t338;
    *(uint8_t*)0x7fff001feeca = t339;
    *(uint8_t*)0x7fff001feec9 = t340;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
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
    *(uint8_t*)0x7fff001fef2f = t348;
    *(uint8_t*)0x7fff001fef2e = t349;
    *(uint8_t*)0x7fff001fef2d = t350;
    *(uint8_t*)0x7fff001fef2c = t351;
    *(uint8_t*)0x7fff001fef2b = t352;
    *(uint8_t*)0x7fff001fef2a = t353;
    *(uint8_t*)0x7fff001fef29 = t354;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t355;
    *(uint8_t*)0x7fff001fef3e = t356;
    *(uint8_t*)0x7fff001fef3d = t357;
    *(uint8_t*)0x7fff001fef3c = t358;
    *(uint8_t*)0x7fff001fef3b = t359;
    *(uint8_t*)0x7fff001fef3a = t360;
    *(uint8_t*)0x7fff001fef39 = t361;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t362;
    *(uint8_t*)0x7fff001fef46 = t363;
    *(uint8_t*)0x7fff001fef45 = t364;
    *(uint8_t*)0x7fff001fef44 = t365;
    *(uint8_t*)0x7fff001fef43 = t366;
    *(uint8_t*)0x7fff001fef42 = t367;
    *(uint8_t*)0x7fff001fef41 = t368;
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
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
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
    *(uint8_t*)0x7fff001fef97 = t376;
    *(uint8_t*)0x7fff001fef96 = t377;
    *(uint8_t*)0x7fff001fef95 = t378;
    *(uint8_t*)0x7fff001fef94 = t379;
    *(uint8_t*)0x7fff001fef93 = t380;
    *(uint8_t*)0x7fff001fef92 = t381;
    *(uint8_t*)0x7fff001fef91 = t382;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t383;
    *(uint8_t*)0x7fff001fef9e = t384;
    *(uint8_t*)0x7fff001fef9d = t385;
    *(uint8_t*)0x7fff001fef9c = t386;
    *(uint8_t*)0x7fff001fef9b = t387;
    *(uint8_t*)0x7fff001fef9a = t388;
    *(uint8_t*)0x7fff001fef99 = t389;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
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

    // 0x1403d4665: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428c5d8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428c5d9d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1428c5db2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14205735d: push rbp
    *(uint8_t*)0x7fff001fee37 = t369;
    *(uint8_t*)0x7fff001fee36 = t370;
    *(uint8_t*)0x7fff001fee35 = t371;
    *(uint8_t*)0x7fff001fee34 = t372;
    *(uint8_t*)0x7fff001fee33 = t373;
    *(uint8_t*)0x7fff001fee32 = t374;
    *(uint8_t*)0x7fff001fee31 = t375;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14205737a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x84f63f33cf0b8c7;

    // 0x14205737d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14205738d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x17ed1cd0e2e4a646;

    // 0x142057393: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2838;

    // 0x14205739f: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v2851;

    // 0x1420573b2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x17ed1cd0e2e4a645;

    // 0x1420573bb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2881;

    // 0x1420573ce: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x84f63f33cf0b8c8;

    // 0x1420573d7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2913;

    // 0x1420573fa: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142057415: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14205741a: cmp r8d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x142057438: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3029;

    // 0x142057441: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142057466: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3103;

    // 0x142057474: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3096;

    // 0x14205747f: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v2963;

    // 0x142057489: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xcc;
    *(uint8_t*)0x7fff001fecce = 0xdd;
    *(uint8_t*)0x7fff001feccd = 0x24;
    *(uint8_t*)0x7fff001feccc = 0x5;
    *(uint8_t*)0x7fff001feccb = 0x9a;
    *(uint8_t*)0x7fff001fecca = 0xb0;
    *(uint8_t*)0x7fff001fecc9 = 0x79;
    *(uint64_t*)0x7fff001fecc8 = v3157;

    // 0x142057494: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t397;
    *(uint8_t*)0x7fff001fed36 = t398;
    *(uint8_t*)0x7fff001fed35 = t399;
    *(uint8_t*)0x7fff001fed34 = t400;
    *(uint8_t*)0x7fff001fed33 = t401;
    *(uint8_t*)0x7fff001fed32 = t402;
    *(uint8_t*)0x7fff001fed31 = t403;
    *(uint64_t*)0x7fff001fed30 = v3170;

    // 0x14205749f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t404;
    *(uint8_t*)0x7fff001fede6 = t405;
    *(uint8_t*)0x7fff001fede5 = t406;
    *(uint8_t*)0x7fff001fede4 = t407;
    *(uint8_t*)0x7fff001fede3 = t408;
    *(uint8_t*)0x7fff001fede2 = t409;
    *(uint8_t*)0x7fff001fede1 = t410;
    *(uint64_t*)0x7fff001fede0 = v3183;

    // 0x1420574a7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v3196;

    // 0x1420574b2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t418;
    *(uint8_t*)0x7fff001fed26 = t419;
    *(uint8_t*)0x7fff001fed25 = t420;
    *(uint8_t*)0x7fff001fed24 = t421;
    *(uint8_t*)0x7fff001fed23 = t422;
    *(uint8_t*)0x7fff001fed22 = t423;
    *(uint8_t*)0x7fff001fed21 = t424;
    *(uint64_t*)0x7fff001fed20 = v3209;

    // 0x1420574c0: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3222;

    // 0x1420574cb: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3235;

    // 0x1420574d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t425;
    *(uint8_t*)0x7fff001fed9e = t426;
    *(uint8_t*)0x7fff001fed9d = t427;
    *(uint8_t*)0x7fff001fed9c = t428;
    *(uint8_t*)0x7fff001fed9b = t429;
    *(uint8_t*)0x7fff001fed9a = t430;
    *(uint8_t*)0x7fff001fed99 = t431;
    *(uint64_t*)0x7fff001fed98 = v3248;

    // 0x1420574e7: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t432;
    *(uint8_t*)0x7fff001fec4e = t433;
    *(uint8_t*)0x7fff001fec4d = t434;
    *(uint8_t*)0x7fff001fec4c = t435;
    *(uint8_t*)0x7fff001fec4b = t436;
    *(uint8_t*)0x7fff001fec4a = t437;
    *(uint8_t*)0x7fff001fec49 = t438;
    *(uint64_t*)0x7fff001fec48 = v3261;

    // 0x1420574f5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t439;
    *(uint8_t*)0x7fff001fed16 = t440;
    *(uint8_t*)0x7fff001fed15 = t441;
    *(uint8_t*)0x7fff001fed14 = t442;
    *(uint8_t*)0x7fff001fed13 = t443;
    *(uint8_t*)0x7fff001fed12 = t444;
    *(uint8_t*)0x7fff001fed11 = t445;
    *(uint64_t*)0x7fff001fed10 = v3274;

    // 0x142057503: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t446;
    *(uint8_t*)0x7fff001fecfe = t447;
    *(uint8_t*)0x7fff001fecfd = t448;
    *(uint8_t*)0x7fff001fecfc = t449;
    *(uint8_t*)0x7fff001fecfb = t450;
    *(uint8_t*)0x7fff001fecfa = t451;
    *(uint8_t*)0x7fff001fecf9 = t452;
    *(uint64_t*)0x7fff001fecf8 = v3287;

    // 0x142057511: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3300;

    // 0x14205751f: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3313;

    // 0x14205752d: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t453;
    *(uint8_t*)0x7fff001fec2e = t454;
    *(uint8_t*)0x7fff001fec2d = t455;
    *(uint8_t*)0x7fff001fec2c = t456;
    *(uint8_t*)0x7fff001fec2b = t457;
    *(uint8_t*)0x7fff001fec2a = t458;
    *(uint8_t*)0x7fff001fec29 = t459;
    *(uint64_t*)0x7fff001fec28 = v3326;

    // 0x14205753b: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xc3;
    *(uint8_t*)0x7fff001fec56 = 0x16;
    *(uint8_t*)0x7fff001fec55 = 0xa8;
    *(uint8_t*)0x7fff001fec54 = 0xb1;
    *(uint8_t*)0x7fff001fec53 = 0xdb;
    *(uint8_t*)0x7fff001fec52 = 0xa8;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3339;

    // 0x142057554: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xec;
    *(uint8_t*)0x7fff001fedee = 0x74;
    *(uint8_t*)0x7fff001feded = 0x88;
    *(uint8_t*)0x7fff001fedec = 0x6b;
    *(uint8_t*)0x7fff001fedeb = 0x24;
    *(uint8_t*)0x7fff001fedea = 0x54;
    *(uint8_t*)0x7fff001fede9 = 0x39;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x142057590: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3418;

    // 0x1420575d8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x5b;
    *(uint8_t*)0x7fff001fed0e = 0x5;
    *(uint8_t*)0x7fff001fed0d = 0x1f;
    *(uint8_t*)0x7fff001fed0c = 0x98;
    *(uint8_t*)0x7fff001fed0b = 0x23;
    *(uint8_t*)0x7fff001fed0a = 0xcc;
    *(uint8_t*)0x7fff001fed09 = 0x90;
    *(uint64_t*)0x7fff001fed08 = v3505;

    // 0x1420575ec: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3522;

    // 0x142057605: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3566;

    // 0x14205763e: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3499;

    // 0x142057654: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3666;

    // 0x14205769e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420576a4: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3770;

    // 0x1420576b8: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3787;

    // 0x1420576c6: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3583;

    // 0x142057744: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v3950;

    // 0x142057754: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3979;

    // 0x142057760: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3998;

    // 0x14205776d: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v4013;

    // 0x142057778: mov eax, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x14205777b: neg eax
    *(bytes<0>*)<sym> = t461;

    // 0x14205777d: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = t462;
    *(uint8_t*)0x7fff001fed52 = t463;
    *(uint8_t*)0x7fff001fed51 = t464;
    *(uint32_t*)0x7fff001fed50 = v4036;

    // 0x142057786: sub eax, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x142057789: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t466;
    *(uint8_t*)0x7fff001fed3e = t467;
    *(uint8_t*)0x7fff001fed3d = t468;
    *(uint8_t*)0x7fff001fed3c = t469;
    *(uint8_t*)0x7fff001fed3b = t470;
    *(uint8_t*)0x7fff001fed3a = t471;
    *(uint8_t*)0x7fff001fed39 = t472;
    *(uint64_t*)0x7fff001fed38 = v4055;

    // 0x142057797: and ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x142057799: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = t474;
    *(uint8_t*)0x7fff001fee0e = t475;
    *(uint8_t*)0x7fff001fee0d = t476;
    *(uint8_t*)0x7fff001fee0c = t477;
    *(uint32_t*)0x7fff001fee0c = v4078;

    // 0x1420577a1: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x2;

    // 0x1420577a7: lea ecx, [r10 + rax]
    *(bytes<0>*)<sym> = t478;

    // 0x1420577ad: and eax, edx
    *(bytes<0>*)<sym> = t479;

    // 0x1420577af: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t480;
    *(uint8_t*)0x7fff001fecee = t481;
    *(uint8_t*)0x7fff001feced = t482;
    *(uint8_t*)0x7fff001fecec = t483;
    *(uint8_t*)0x7fff001feceb = t484;
    *(uint8_t*)0x7fff001fecea = t485;
    *(uint8_t*)0x7fff001fece9 = t486;
    *(uint64_t*)0x7fff001fece8 = v4115;

    // 0x1420577b6: sub ecx, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x1420577b8: add ecx, 0x5ee7
    *(bytes<0>*)<sym> = t488;

    // 0x1420577be: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t489;
    *(uint8_t*)0x7fff001fed66 = t490;
    *(uint8_t*)0x7fff001fed65 = t491;
    *(uint8_t*)0x7fff001fed64 = t492;
    *(uint8_t*)0x7fff001fed63 = t493;
    *(uint8_t*)0x7fff001fed62 = t494;
    *(uint8_t*)0x7fff001fed61 = t495;
    *(uint64_t*)0x7fff001fed60 = v4143;

    // 0x1420577cc: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t496;
    *(uint8_t*)0x7fff001fed86 = t497;
    *(uint8_t*)0x7fff001fed85 = t498;
    *(uint8_t*)0x7fff001fed84 = t499;
    *(uint8_t*)0x7fff001fed83 = t500;
    *(uint8_t*)0x7fff001fed82 = t501;
    *(uint8_t*)0x7fff001fed81 = t502;
    *(uint64_t*)0x7fff001fed80 = v4164;

    // 0x1420577d3: mov ecx, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x1420577e1: and eax, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1420577e5: cmp r9d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1420577f0: lea edi, [rsi + r14]
    *(bytes<0>*)<sym> = t505;

    // 0x1420577f6: test edi, 0xffffff
    *(bytes<0>*)<sym> = t506;

    // 0x1420577ff: and ebx, esi
    *(bytes<0>*)<sym> = t507;

    // 0x142057803: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205780a: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2976;

    // 0x142057816: and r15d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x14205782c: cmp r8d, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x142057833: or r11d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x14205783b: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142057852: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4407;

    // 0x142057863: add r11d, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x142057869: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3934;

    // 0x142057870: sub ecx, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x142057880: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14205788e: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0xfffffe;

    // 0x1420578a1: and r9d, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x1420578a6: cmp eax, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1420578b1: mov eax, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1420578b3: sub eax, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1420578b7: lea r12d, [rax + rdi]
    *(bytes<0>*)<sym> = t516;

    // 0x1420578be: and ebx, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x1420578c1: add ecx, 0xfffc
    *(bytes<0>*)<sym> = t518;

    // 0x1420578c7: and ecx, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x1420578ca: cmp ecx, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x1420578cd: adc edi, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1420578cf: and edi, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x1420578d4: cmp r15d, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x1420578dd: test eax, 0xffffff
    *(bytes<0>*)<sym> = t524;

    // 0x1420578e6: and r10d, esi
    *(bytes<0>*)<sym> = t525;

    // 0x1420578e9: or r10d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x1420578f0: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0xffffff;

    // 0x142057901: add r10d, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x142057904: sub r10d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x142057907: cmp edi, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x142057910: movzx ecx, ax
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x142057913: shr ecx, 0xf
    *(bytes<0>*)<sym> = t532;

    // 0x14205791b: cmp dword ptr [rbp - 0x58], eax
    *(bytes<0>*)<sym> = t533;

    // 0x142057924: test dword ptr [rbp - 0xe0], 0xffffff
    *(bytes<0>*)<sym> = t534;

    // 0x142057932: add r14d, edi
    *(bytes<0>*)<sym> = t535;

    // 0x142057935: mov eax, esi
    *(bytes<0>*)<sym> = t536;

    // 0x142057937: sub eax, r14d
    *(bytes<0>*)<sym> = t537;

    // 0x14205793a: neg r14d
    *(bytes<0>*)<sym> = t538;

    // 0x14205794d: and edx, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x142057952: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = t540;

    // 0x14205795a: test eax, 0xffffff
    *(bytes<0>*)<sym> = t539;

    // 0x142057962: and edx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x142057964: or edx, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x14205796a: test r14d, 0xffffff
    *(bytes<0>*)<sym> = t543;

    // 0x142057978: and esi, edi
    *(bytes<0>*)<sym> = t544;

    // 0x14205797a: or esi, eax
    *(bytes<0>*)<sym> = t545;

    // 0x142057984: cmp edi, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t546;

    // 0x14205798d: add r8d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x142057993: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t548;
    *(uint8_t*)0x7fff001fed2e = t549;
    *(uint8_t*)0x7fff001fed2d = t550;
    *(uint8_t*)0x7fff001fed2c = t551;
    *(uint8_t*)0x7fff001fed2b = t552;
    *(uint8_t*)0x7fff001fed2a = t553;
    *(uint8_t*)0x7fff001fed29 = t554;
    *(uint64_t*)0x7fff001fed28 = v4976;

    // 0x14205799d: and edi, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x1420579a2: cmp dword ptr [rbp - 0xa8], edi
    *(bytes<0>*)<sym> = t556;

    // 0x1420579ad: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t555;

    // 0x1420579b8: and edi, eax
    *(bytes<0>*)<sym> = t557;

    // 0x1420579ba: or edi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x1420579bc: add esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t559;

    // 0x1420579c9: sub eax, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1420579cb: add eax, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1420579d3: add eax, edi
    *(bytes<0>*)<sym> = t562;

    // 0x1420579d5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t563;
    *(uint8_t*)0x7fff001feda6 = t564;
    *(uint8_t*)0x7fff001feda5 = t565;
    *(uint8_t*)0x7fff001feda4 = t566;
    *(uint8_t*)0x7fff001feda3 = t567;
    *(uint8_t*)0x7fff001feda2 = t568;
    *(uint8_t*)0x7fff001feda1 = t569;
    *(uint64_t*)0x7fff001feda0 = v5092;

    // 0x1420579dc: movzx edx, ax
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x1420579df: shr edx, 0xf
    *(bytes<0>*)<sym> = t572;

    // 0x142057af5: movzx eax, dl
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x142057aff: imul ecx, eax
    *(bytes<0>*)<sym> = t575;

    // 0x142057b05: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t576;
    *(uint8_t*)0x7fff001fed56 = t577;
    *(uint8_t*)0x7fff001fed55 = t578;
    *(uint8_t*)0x7fff001fed54 = t579;
    *(uint8_t*)0x7fff001fed53 = t580;
    *(uint8_t*)0x7fff001fed52 = t581;
    *(uint8_t*)0x7fff001fed51 = t582;
    *(uint64_t*)0x7fff001fed50 = v5467;

    // 0x142057b13: add eax, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x142057b15: add eax, 0xffffa119
    *(bytes<0>*)<sym> = t584;

    // 0x142057b28: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x7fff001fecb1 = t585;
    *(uint16_t*)0x7fff001fecb0 = t586;

    // 0x142057b3a: add eax, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x142057b3c: add eax, 0x30004
    *(bytes<0>*)<sym> = t588;

    // 0x142057b8d: imul eax, esi
    *(bytes<0>*)<sym> = t589;

    // 0x142057b90: add eax, -2
    *(bytes<0>*)<sym> = t590;

    // 0x142057b93: mov word ptr [rcx + rdx], ax
    *(uint8_t*)0x7fff001fecb1 = t591;
    *(uint16_t*)0x7fff001fecb0 = t592;

    // 0x142057bcc: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fecb7 = t593;
    *(uint8_t*)0x7fff001fecb6 = t594;
    *(uint8_t*)0x7fff001fecb5 = t595;
    *(uint8_t*)0x7fff001fecb4 = t596;
    *(uint8_t*)0x7fff001fecb3 = t597;
    *(uint8_t*)0x7fff001fecb2 = t598;
    *(uint8_t*)0x7fff001fecb1 = t599;
    *(uint64_t*)0x7fff001fecb0 = v5679;

    // 0x142057bdd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x4a;
    *(uint8_t*)0x7fff001fed4e = 0x23;
    *(uint8_t*)0x7fff001fed4d = 0xd4;
    *(uint8_t*)0x7fff001fed4c = 0x77;
    *(uint8_t*)0x7fff001fed4b = 0xf;
    *(uint8_t*)0x7fff001fed4a = 0xb1;
    *(uint8_t*)0x7fff001fed49 = 0xeb;
    *(uint64_t*)0x7fff001fed48 = v5694;

    // 0x142057c5f: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fecb0 = v5810;

    // 0x142057ca0: mov dword ptr [rax + rcx], edx
    *(uint32_t*)0x7fff001fecb0 = 0xe95c1ba2;

    // 0x142057cdc: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fecb0 = v5995;

    // 0x142057d1e: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x73;
    *(uint8_t*)0x7fff001fed5e = 0x6;
    *(uint8_t*)0x7fff001fed5d = 0x86;
    *(uint8_t*)0x7fff001fed5c = 0xf2;
    *(uint8_t*)0x7fff001fed5b = 0xcd;
    *(uint8_t*)0x7fff001fed5a = 0x76;
    *(uint8_t*)0x7fff001fed59 = 0xf7;
    *(uint64_t*)0x7fff001fed58 = v6071;

    // 0x142057d34: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xf6;
    *(uint8_t*)0x7fff001fed46 = 0x3;
    *(uint8_t*)0x7fff001fed45 = 0xcb;
    *(uint8_t*)0x7fff001fed44 = 0xf0;
    *(uint8_t*)0x7fff001fed43 = 0xf6;
    *(uint8_t*)0x7fff001fed42 = 0xe4;
    *(uint8_t*)0x7fff001fed41 = 0x28;
    *(uint64_t*)0x7fff001fed40 = v6098;

    // 0x142057d3f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v6117;

    // 0x142057d54: movdqu xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint8_t*)0x7fff001fecb7 = 0xf6;
    *(uint8_t*)0x7fff001fecb6 = 0x3;
    *(uint8_t*)0x7fff001fecb5 = 0xcb;
    *(uint8_t*)0x7fff001fecb4 = 0xf0;
    *(uint8_t*)0x7fff001fecb3 = 0xf6;
    *(uint8_t*)0x7fff001fecb2 = 0xe4;
    *(uint8_t*)0x7fff001fecb1 = 0x28;
    *(uint128_t*)0x7fff001fecb0 = 0xfffffffffffffffff603cbf0f6e428e2;

    // 0x142057d74: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6174;

    // 0x142057dd4: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6269;

    // 0x142057efc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6254;

    // 0x142057f0c: cmp ebx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x142057f18: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142057fc2: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6792;

    // 0x14205805c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x4d;
    *(uint8_t*)0x7fff001fed6e = 0x9;
    *(uint8_t*)0x7fff001fed6d = 0x1a;
    *(uint8_t*)0x7fff001fed6c = 0xeb;
    *(uint8_t*)0x7fff001fed6b = 0x2d;
    *(uint8_t*)0x7fff001fed6a = 0x28;
    *(uint8_t*)0x7fff001fed69 = 0xb8;
    *(uint64_t*)0x7fff001fed68 = v7077;

    // 0x1420580f1: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v7230;

    // 0x1420581c5: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xb2;
    *(uint8_t*)0x7fff001fec6e = 0xf7;
    *(uint8_t*)0x7fff001fec6d = 0x65;
    *(uint8_t*)0x7fff001fec6c = 0x13;
    *(uint8_t*)0x7fff001fec6b = 0xd2;
    *(uint8_t*)0x7fff001fec6a = 0xf7;
    *(uint8_t*)0x7fff001fec69 = 0x37;
    *(uint64_t*)0x7fff001fec68 = v7474;

    // 0x14205820f: cmp r11, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x14205823f: and edx, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x14205825d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7660;

    // 0x1420582e2: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x64;

    // 0x1420582ec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7835;

    // 0x142058306: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7873;

    // 0x142058313: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7891;

    // 0x142058356: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x5f;
    *(uint8_t*)0x7fff001fec9e = 0xc;
    *(uint8_t*)0x7fff001fec9d = 0xa6;
    *(uint8_t*)0x7fff001fec9c = 0x3c;
    *(uint8_t*)0x7fff001fec9b = 0x88;
    *(uint8_t*)0x7fff001fec9a = 0xc8;
    *(uint8_t*)0x7fff001fec99 = 0x94;
    *(uint64_t*)0x7fff001fec98 = v7966;

    // 0x142058360: mov byte ptr [rbp - 0x24], bl
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x1420583aa: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x8c;
    *(uint8_t*)0x7fff001feca6 = 0xa3;
    *(uint8_t*)0x7fff001feca5 = 0x58;
    *(uint8_t*)0x7fff001feca4 = 0x3b;
    *(uint8_t*)0x7fff001feca3 = 0xcf;
    *(uint8_t*)0x7fff001feca2 = 0x73;
    *(uint8_t*)0x7fff001feca1 = 0x9d;
    *(uint64_t*)0x7fff001feca0 = v8073;

    // 0x1420583b7: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1420583f0: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xe2;
    *(uint8_t*)0x7fff001fed66 = 0xf3;
    *(uint8_t*)0x7fff001fed65 = 0xb7;
    *(uint8_t*)0x7fff001fed64 = 0xe1;
    *(uint8_t*)0x7fff001fed63 = 0x3e;
    *(uint8_t*)0x7fff001fed62 = 0x2d;
    *(uint8_t*)0x7fff001fed61 = 0xce;
    *(uint64_t*)0x7fff001fed60 = v8155;

    // 0x142058414: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8203;

    // 0x142058497: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8358;

    // 0x1420584b2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1d;
    *(uint8_t*)0x7fff001fed8e = 0xc7;
    *(uint8_t*)0x7fff001fed8d = 0xe5;
    *(uint8_t*)0x7fff001fed8c = 0xa7;
    *(uint8_t*)0x7fff001fed8b = 0x6b;
    *(uint8_t*)0x7fff001fed8a = 0x43;
    *(uint8_t*)0x7fff001fed89 = 0xc4;
    *(uint64_t*)0x7fff001fed88 = v8391;

    // 0x1420584c0: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8409;

    // 0x142058506: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x30;
    *(uint8_t*)0x7fff001fec66 = 0x86;
    *(uint8_t*)0x7fff001fec65 = 0xa1;
    *(uint8_t*)0x7fff001fec64 = 0xe;
    *(uint8_t*)0x7fff001fec63 = 0x31;
    *(uint8_t*)0x7fff001fec62 = 0x87;
    *(uint8_t*)0x7fff001fec61 = 0x3b;
    *(uint64_t*)0x7fff001fec60 = v8486;

    // 0x142058511: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142058522: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8428;

    // 0x142058563: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x6d;
    *(uint8_t*)0x7fff001fec7e = 0xd9;
    *(uint8_t*)0x7fff001fec7d = 0xd6;
    *(uint8_t*)0x7fff001fec7c = 0xde;
    *(uint8_t*)0x7fff001fec7b = 0xc;
    *(uint8_t*)0x7fff001fec7a = 0x67;
    *(uint8_t*)0x7fff001fec79 = 0x76;
    *(uint64_t*)0x7fff001fec78 = v8604;

    // 0x142058571: mov dword ptr [rbp - 0x12c], edi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1420585a6: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0xf8;
    *(uint8_t*)0x7fff001fec76 = 0xe1;
    *(uint8_t*)0x7fff001fec75 = 0xde;
    *(uint8_t*)0x7fff001fec74 = 0xe5;
    *(uint8_t*)0x7fff001fec73 = 0xf2;
    *(uint8_t*)0x7fff001fec72 = 0xdf;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v8684;

    // 0x14205861a: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t602;
    *(uint8_t*)0x7fff001fec96 = t603;
    *(uint8_t*)0x7fff001fec95 = t604;
    *(uint8_t*)0x7fff001fec94 = t605;
    *(uint8_t*)0x7fff001fec93 = t606;
    *(uint8_t*)0x7fff001fec92 = t607;
    *(uint8_t*)0x7fff001fec91 = t608;
    *(uint64_t*)0x7fff001fec90 = v8826;

    // 0x142058662: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8910;

    // 0x1420586be: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9058;

    // 0x1420586cc: mov edi, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x1420586d5: and edi, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x1420586d8: mov ecx, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x1420586db: and ecx, 0x17fbf0
    *(bytes<0>*)<sym> = t611;

    // 0x1420586e1: add ecx, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1420586e3: lea ebx, [r14 - 0x680410]
    *(bytes<0>*)<sym> = t613;

    // 0x1420586ea: and ebx, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x1420586ed: neg ecx
    *(bytes<0>*)<sym> = t615;

    // 0x1420586ef: lea eax, [r14 + rcx]
    *(bytes<0>*)<sym> = t616;

    // 0x1420586f3: add eax, 0xff97fbf0
    *(bytes<0>*)<sym> = t617;

    // 0x1420586f8: and eax, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x142058702: mov esi, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x142058704: and esi, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x142058714: and r8d, 0xffce0427
    *(bytes<0>*)<sym> = t621;

    // 0x14205871e: cmp eax, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x142058724: cmp ebx, edi
    *(bytes<0>*)<sym> = t623;

    // 0x142058726: adc ecx, 0xffe70213
    *(bytes<0>*)<sym> = t624;

    // 0x14205872e: sub edi, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x142058731: sub edi, r9d
    *(bytes<0>*)<sym> = t626;

    // 0x14205873d: and ebx, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x14205874b: and r14d, 0x18d25
    *(bytes<0>*)<sym> = t628;

    // 0x142058752: and ecx, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x142058758: cmp ebx, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x14205875e: add r8d, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x142058761: neg r8d
    *(bytes<0>*)<sym> = t632;

    // 0x142058766: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t633;

    // 0x142058770: and ebx, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x142058773: or ebx, r10d
    *(bytes<0>*)<sym> = t635;

    // 0x142058776: add ebx, r14d
    *(bytes<0>*)<sym> = t636;

    // 0x142058779: cmp ecx, esi
    *(bytes<0>*)<sym> = t637;

    // 0x14205877f: sub edi, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x142058781: add edi, 0xffffc692
    *(bytes<0>*)<sym> = t639;

    // 0x1420587a2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t640;
    *(uint8_t*)0x7fff001fecae = t641;
    *(uint8_t*)0x7fff001fecad = t642;
    *(uint8_t*)0x7fff001fecac = t643;
    *(uint8_t*)0x7fff001fecab = t644;
    *(uint8_t*)0x7fff001fecaa = t645;
    *(uint8_t*)0x7fff001feca9 = t646;
    *(uint64_t*)0x7fff001feca8 = v9427;

    // 0x1420587be: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t647;
    *(uint8_t*)0x7fff001fed16 = t648;
    *(uint8_t*)0x7fff001fed15 = t649;
    *(uint8_t*)0x7fff001fed14 = t650;
    *(uint8_t*)0x7fff001fed13 = t651;
    *(uint8_t*)0x7fff001fed12 = t652;
    *(uint8_t*)0x7fff001fed11 = t653;
    *(uint64_t*)0x7fff001fed10 = v9465;

    // 0x1420587ce: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8737;

    // 0x1420587ec: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t654;
    *(uint8_t*)0x7fff001fede6 = t655;
    *(uint8_t*)0x7fff001fede5 = t656;
    *(uint8_t*)0x7fff001fede4 = t657;
    *(uint8_t*)0x7fff001fede3 = t658;
    *(uint8_t*)0x7fff001fede2 = t659;
    *(uint8_t*)0x7fff001fede1 = t660;
    *(uint64_t*)0x7fff001fede0 = v9554;

    // 0x142058804: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9594;

    // 0x142058811: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8804;

    // 0x142058818: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9627;

    // 0x142058826: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9656;

    // 0x142058860: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9715;

    // 0x142058872: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v9744;

    // 0x142058895: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420588a2: cmp eax, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1420588cf: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420588d9: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420588e9: cmp edi, esi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14205891b: or eax, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x14205891e: add r13d, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x142058927: mov esi, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x14205892f: and esi, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x142058931: and edx, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x14205893d: mov r10d, eax
    *(bytes<0>*)<sym> = t664;

    // 0x142058940: and r10d, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x142058950: lea ebx, [r9 + rax]
    *(bytes<0>*)<sym> = t664;

    // 0x142058954: or eax, r9d
    *(bytes<0>*)<sym> = t664;

    // 0x142058959: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142058962: cmp r13d, edx
    *(bytes<0>*)<sym> = t666;

    // 0x14205896d: and edx, r14d
    *(bytes<0>*)<sym> = t667;

    // 0x142058972: sub ebx, r8d
    *(bytes<0>*)<sym> = t668;

    // 0x142058975: and r14d, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x14205898d: or ebx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x142058991: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14205899d: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420589b0: cmp r14d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x1420589cb: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10305;

    // 0x1420589cf: add eax, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x1420589d2: neg eax
    *(bytes<0>*)<sym> = t673;

    // 0x1420589d6: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t674;

    // 0x1420589de: and edx, r8d
    *(bytes<0>*)<sym> = t675;

    // 0x1420589e1: or edx, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x1420589e3: add edx, ebx
    *(bytes<0>*)<sym> = t677;

    // 0x1420589e5: add r15d, esi
    *(bytes<0>*)<sym> = t670;

    // 0x1420589eb: sub r15d, edx
    *(bytes<0>*)<sym> = t678;

    // 0x142058a4f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t679;
    *(uint8_t*)0x7fff001fed9e = t680;
    *(uint8_t*)0x7fff001fed9d = t681;
    *(uint8_t*)0x7fff001fed9c = t682;
    *(uint8_t*)0x7fff001fed9b = t683;
    *(uint8_t*)0x7fff001fed9a = t684;
    *(uint8_t*)0x7fff001fed99 = t685;
    *(uint64_t*)0x7fff001fed98 = v10516;

    // 0x142058b84: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t686;
    *(uint8_t*)0x7fff001fee1e = t687;
    *(uint8_t*)0x7fff001fee1d = t688;
    *(uint8_t*)0x7fff001fee1c = t689;
    *(uint8_t*)0x7fff001fee1b = t690;
    *(uint8_t*)0x7fff001fee1a = t691;
    *(uint8_t*)0x7fff001fee19 = t692;
    *(uint64_t*)0x7fff001fee18 = v10857;

    // 0x142058d06: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t693;
    *(uint8_t*)0x7fff001fee46 = t694;
    *(uint8_t*)0x7fff001fee45 = t695;
    *(uint8_t*)0x7fff001fee44 = t696;
    *(uint8_t*)0x7fff001fee43 = t697;
    *(uint8_t*)0x7fff001fee42 = t698;
    *(uint8_t*)0x7fff001fee41 = t699;
    *(uint64_t*)0x7fff001fee40 = v11282;

    // 0x142058d11: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11295;

    // 0x142058d1a: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t700;
    *(uint8_t*)0x7fff001fee76 = t701;
    *(uint8_t*)0x7fff001fee75 = t702;
    *(uint8_t*)0x7fff001fee74 = t703;
    *(uint8_t*)0x7fff001fee73 = t704;
    *(uint8_t*)0x7fff001fee72 = t705;
    *(uint8_t*)0x7fff001fee71 = t706;
    *(uint64_t*)0x7fff001fee70 = v11308;

    // 0x142058d23: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11321;

    // 0x142058d2f: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11334;

    // 0x142058d3e: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t707;
    *(uint8_t*)0x7fff001fef2e = t708;
    *(uint8_t*)0x7fff001fef2d = t709;
    *(uint8_t*)0x7fff001fef2c = t710;
    *(uint8_t*)0x7fff001fef2b = t711;
    *(uint8_t*)0x7fff001fef2a = t712;
    *(uint8_t*)0x7fff001fef29 = t713;
    *(uint64_t*)0x7fff001fef28 = v11347;

    // 0x142058d46: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t714;
    *(uint8_t*)0x7fff001fef36 = t715;
    *(uint8_t*)0x7fff001fef35 = t716;
    *(uint8_t*)0x7fff001fef34 = t717;
    *(uint8_t*)0x7fff001fef33 = t718;
    *(uint8_t*)0x7fff001fef32 = t719;
    *(uint8_t*)0x7fff001fef31 = t720;
    *(uint64_t*)0x7fff001fef30 = v10744;

    // 0x142058d52: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t721;
    *(uint8_t*)0x7fff001fef46 = t722;
    *(uint8_t*)0x7fff001fef45 = t723;
    *(uint8_t*)0x7fff001fef44 = t724;
    *(uint8_t*)0x7fff001fef43 = t725;
    *(uint8_t*)0x7fff001fef42 = t726;
    *(uint8_t*)0x7fff001fef41 = t727;
    *(uint64_t*)0x7fff001fef40 = v11371;

    // 0x142058d5a: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t728;
    *(uint8_t*)0x7fff001fef96 = t729;
    *(uint8_t*)0x7fff001fef95 = t730;
    *(uint8_t*)0x7fff001fef94 = t731;
    *(uint8_t*)0x7fff001fef93 = t732;
    *(uint8_t*)0x7fff001fef92 = t733;
    *(uint8_t*)0x7fff001fef91 = t734;
    *(uint64_t*)0x7fff001fef90 = v10936;

    // 0x142058d62: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t735;
    *(uint8_t*)0x7fff001fef9e = t736;
    *(uint8_t*)0x7fff001fef9d = t737;
    *(uint8_t*)0x7fff001fef9c = t738;
    *(uint8_t*)0x7fff001fef9b = t739;
    *(uint8_t*)0x7fff001fef9a = t740;
    *(uint8_t*)0x7fff001fef99 = t741;
    *(uint64_t*)0x7fff001fef98 = v11045;

    // 0x142058d6a: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11236;

    // 0x142058d72: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11244;

    // 0x142058da0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11470;

    // 0x142058e1b: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11595;

    // 0x142058e23: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11527;

    // 0x14048278d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x140482792;

    // 0x14048279a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x14048279e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v11829;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t742;
    *(uint8_t*)0x7fff001fefee = t743;
    *(uint8_t*)0x7fff001fefed = t744;
    *(uint8_t*)0x7fff001fefec = t745;
    *(uint8_t*)0x7fff001fefeb = t746;
    *(uint8_t*)0x7fff001fefea = t747;
    *(uint8_t*)0x7fff001fefe9 = t748;
    *(uint64_t*)0x7fff001fefe8 = v11837;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t749;
    *(uint8_t*)0x7fff001fefe6 = t750;
    *(uint8_t*)0x7fff001fefe5 = t751;
    *(uint8_t*)0x7fff001fefe4 = t752;
    *(uint8_t*)0x7fff001fefe3 = t753;
    *(uint8_t*)0x7fff001fefe2 = t754;
    *(uint8_t*)0x7fff001fefe1 = t755;
    *(uint64_t*)0x7fff001fefe0 = v11869;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v11867;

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
```
