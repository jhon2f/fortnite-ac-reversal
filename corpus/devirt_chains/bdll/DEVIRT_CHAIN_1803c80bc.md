# Devirtualized pseudocode — chain bdll_1803c80bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c80bc` |
| seed | `0xd35e2f26165199d5` |
| insns_emulated | `4000` |
| expected_insns | `1660` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa885160234278147` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1595 |
| raw mem_writes | 5985 |
| stmts after lifting | 3184 |
| constant-only writes before fold | 1718 |
| constant-only writes after fold  | 1718 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 1169 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa885160234278149
```

## CSE common sub-expressions

```
    t1 = (v4412 * v2057)
    t2 = (v6972 ^ v6970)
    t3 = (v6974 * v6970)
    t4 = (v6985 >> 0x3c)
    t5 = (v6994 >> 0x20)
    t6 = (v6996 >> (zext<64>(extract<7:0>(v6987)) & 0x3f))
    t7 = (v7003 ^ v6981)
    t8 = (v7018 * v6970)
    t9 = (v7033 ^ v7031)
   t10 = (v7035 * v7031)
   t11 = (v7046 >> 0x3c)
   t12 = (v7055 >> 0x20)
   t13 = (v7057 >> (zext<64>(extract<7:0>(v7048)) & 0x3f))
   t14 = (v7064 ^ v7042)
   t15 = (v7080 ^ v7078)
   t16 = (v7082 * v7078)
   t17 = (v7093 >> 0x3c)
   t18 = (v7102 >> 0x20)
   t19 = (v7104 >> (zext<64>(extract<7:0>(v7095)) & 0x3f))
   t20 = (v7071 * v7031)
   t21 = (v7111 ^ v7089)
   t22 = (v7122 * v7078)
   t23 = (v7129 ^ v7118)
   t24 = (v7142 ^ v7140)
   t25 = (v7144 * v7140)
   t26 = (v7155 >> 0x3c)
   t27 = (v7164 >> 0x20)
   t28 = (v7166 >> (zext<64>(extract<7:0>(v7157)) & 0x3f))
   t29 = (v7180 ^ v7133)
   t30 = (v7173 ^ v7151)
   t31 = (v7189 * v7140)
   t32 = (v7196 ^ v7118)
   t33 = (v7207 ^ v7200)
   t34 = (v7029 ^ v7118)
   t35 = (v7264 + v7246)
   t36 = (v7209 | v7182)
   t37 = concat(0x0, ((v7286 == 1) ? 0x1 : 0x0))
   t38 = (v6741 ^ v7290)
   t39 = (v7292 * v7290)
   t40 = (v7303 >> 0x3c)
   t41 = (v7312 >> 0x20)
   t42 = (v7314 >> (zext<64>(extract<7:0>(v7305)) & 0x3f))
   t43 = (v7321 ^ v7299)
   t44 = (v7328 * v7290)
   t45 = (v7335 ^ v7118)
   t46 = concat(0x0, ((v7354 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v7360)
   t48 = (v7266 * v7361)
   t49 = (v7590 - v7566)
   t50 = (v7600 + v7566)
   t51 = (v7794 - v7786)
   t52 = (v7804 + v7796)
   t53 = (v7830 ^ v7826)
   t54 = (v7832 * v7826)
   t55 = (v7843 >> 0x3c)
   t56 = (v7852 >> 0x20)
   t57 = (v7854 >> (zext<64>(extract<7:0>(v7845)) & 0x3f))
   t58 = (v7861 ^ v7839)
   t59 = (v7877 ^ v7875)
   t60 = (v7879 * v7875)
   t61 = (v7890 >> 0x3c)
   t62 = (v7899 >> 0x20)
   t63 = (v7901 >> (zext<64>(extract<7:0>(v7892)) & 0x3f))
   t64 = (v7868 * v7826)
   t65 = (v7908 ^ v7886)
   t66 = (v7919 * v7875)
   t67 = (v7926 ^ v7915)
   t68 = (v7939 ^ v7937)
   t69 = (v7943 * v7937)
   t70 = (v7954 >> 0x3c)
   t71 = (v7963 >> 0x20)
   t72 = (v7965 >> (zext<64>(extract<7:0>(v7956)) & 0x3f))
   t73 = (v7979 ^ v7930)
   t74 = (v7972 ^ v7950)
   t75 = (v7988 * v7937)
   t76 = (v7995 ^ v7915)
   t77 = (v8006 ^ v7999)
   t78 = (v8026 - v7818)
   t79 = (v8008 | v7981)
   t80 = concat(0x0, ((v8058 == 1) ? 0x1 : 0x0))
   t81 = (v8075 ^ v8073)
   t82 = (v8079 * v8073)
   t83 = (v8090 >> 0x3c)
   t84 = (v8099 >> 0x20)
   t85 = (v8101 >> (zext<64>(extract<7:0>(v8092)) & 0x3f))
   t86 = concat(0x0, (((v8058 == 1) ? 0x1 : 0x0) & 0x1))
   t87 = (v8108 ^ v8086)
   t88 = (v8128 * v8073)
   t89 = (v8135 ^ v7915)
   t90 = (v8146 ^ v8139)
   t91 = concat(0x0, ((v8153 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v8171)
   t93 = zext<?>(v8174)
   t94 = (v8197 ^ v8195)
   t95 = (v8199 * v8195)
   t96 = (v8210 >> 0x3c)
   t97 = (v8219 >> 0x20)
   t98 = (v8221 >> (zext<64>(extract<7:0>(v8212)) & 0x3f))
   t99 = (v8228 ^ v8206)
  t100 = (v8235 * v8195)
  t101 = (v8242 ^ v7915)
  t102 = (v8264 - v7818)
  t103 = (v8266 - v8049)
  t104 = (v8282 + v8274)
  t105 = (v8284 * v8182)
  t106 = (v8049 + v8479)
  t107 = (v8496 + v7818)
  t108 = (v8506 - v8498)
  t109 = (v8701 - v7818)
  t110 = (v8703 - v8049)
  t111 = (v8711 - v8479)
  t112 = (v8735 + v8727)
  t113 = (v8498 + v6651)
  t114 = (v8761 + v8753)
  t115 = zext<?>(v8824)
  t116 = zext<?>(v8827)
  t117 = (v8835 - v8828)
  t118 = (v8931 - v8828)
  t119 = (v8941 + v8965)
  t120 = (v8977 - v8965)
  t121 = (v8979 * v9007)
  t122 = (v9025 + v8969)
  t123 = (v9058 * v9050)
  t124 = zext<?>(v9068)
  t125 = zext<?>(v9071)
  t126 = zext<?>(v9079)
  t127 = zext<?>(v9088)
  t128 = zext<?>(v9093)
  t129 = zext<?>(v9101)
  t130 = zext<?>(v9110)
  t131 = zext<?>(v9119)
  t132 = zext<?>(v9128)
  t133 = (v9136 >> 0x18)
  t134 = (v9145 >> 0x17)
  t135 = zext<?>(v9154)
  t136 = concat(0x0, ((v9171 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((~(v9188) & ~(v9192)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v9196)
  t139 = zext<?>(v9207)
  t140 = zext<?>(v9212)
  t141 = zext<?>(v9221)
  t142 = (v9222 << 0x18)
  t143 = (v9129 | v9232)
  t144 = zext<?>(v9246)
  t145 = zext<?>(v9254)
  t146 = (v9262 >> 0x30)
  t147 = (v9066 >> 0x2f)
  t148 = zext<?>(v9278)
  t149 = concat(0x0, ((v9295 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((v9315 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v9319)
  t152 = zext<?>(v9327)
  t153 = zext<?>(v9335)
  t154 = zext<?>(v9343)
  t155 = concat(0x0, ((v9364 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v9368)
  t157 = concat(0x0, (((~(v9385) & ~(v9389)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v9393)
  t159 = zext<?>(v9401)
  t160 = zext<?>(v9409)
  t161 = zext<?>(v9418)
  t162 = zext<?>(v9427)
  t163 = (v9428 << 0x30)
  t164 = (v9239 & v9443)
  t165 = (v9445 | v9436)
  t166 = (v9050 - v9060)
  t167 = (v9452 - v9469)
  t168 = (v9469 + v9479)
  t169 = (v9459 - v9479)
  t170 = zext<?>(v9516)
  t171 = zext<?>(v9524)
  t172 = zext<?>(v9560)
  t173 = zext<?>(v9563)
  t174 = zext<?>(v9571)
  t175 = (v9595 >> 0x18)
  t176 = zext<?>(v9604)
  t177 = zext<?>(v9607)
  t178 = zext<?>(v9615)
  t179 = zext<?>(v9618)
  t180 = concat(0x0, (((~(v9652) & ~(v9656)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v9670)
  t182 = zext<?>(v9686)
  t183 = zext<?>(v9695)
  t184 = (v9687 << 0x18)
  t185 = (v9724 >> 0x30)
  t186 = zext<?>(v9735)
  t187 = concat(0x0, (((~(v9807) & ~(v9811)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v9815)
  t189 = zext<?>(v9824)
  t190 = concat(0x0, ((v9845 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v9849)
  t192 = zext<?>(v9857)
  t193 = zext<?>(v9865)
  t194 = zext<?>(v9874)
  t195 = zext<?>(v9891)
  t196 = (v9710 & v9900)
  t197 = (v9892 << 0x30)
  t198 = (v9902 | v9909)
  t199 = (v9514 - v9916)
  t200 = (v9971 * v9964)
  t201 = (v9979 + v9916)
  t202 = (v9916 - v10002)
  t203 = (v10002 + v10014)
  t204 = (v10028 - v10014)
  t205 = (v10030 * v10038)
  t206 = (v10040 + v10026)
  t207 = (v10074 - v10067)
  t208 = (v10084 + v10076)
  t209 = (v10094 * v10086)
  t210 = (v10067 + v10096)
  t211 = (v10102 - v10109)
  t212 = (v10125 + v10117)
  t213 = (v10096 + v10135)
  t214 = (v10086 - v10139)
  t215 = (v10165 - v10109)
  t216 = (v10172 - v10135)
  t217 = (v10196 + v10188)
  t218 = (v10135 + v10109)
  t219 = (v10214 - v10230)
  t220 = (v10222 + v10230)
  t221 = (v10250 + v10242)
  t222 = (v10234 * v10038)
  t223 = (v10252 + v10260)
  t224 = (v10300 >> 0x31)
  t225 = (v10309 - v10302)
  t226 = (v10327 * v10329)
  t227 = zext<?>(v10335)
  t228 = (v10336 - v10302)
  t229 = (v10362 + v10372)
  t230 = (v10354 - v10372)
  t231 = (v10384 * v10038)
  t232 = (v10392 + v10376)
  t233 = (v10420 | v8987)
  t234 = (v10298 - v10302)
  t235 = (v10427 * v10434)
  t236 = (v10442 + v10302)
  t237 = (v10580 | v8053)
  t238 = concat(extract<63:8>(v10454), ((v10587 == 0) ? 0x1 : 0x0))
  t239 = concat(extract<63:8>(v10454), (((v10587 == 0) ? 0x1 : 0x0) & 0x76))
  t240 = (v10703 * v10329)
  t241 = zext<?>(v10710)
  t242 = (v10705 * v10713)
  t243 = (v10720 + v10331)
  t244 = (v10771 * v10779)
  t245 = concat(extract<63:8>(v10038), 0x0)
  t246 = -(v10781)
  t247 = (v10950 + v10942)
  t248 = (v10968 + v10960)
  t249 = (v11003 - v11001)
  t250 = (v11013 + v11005)
  t251 = (v11015 * v10779)
  t252 = (v11027 * v11029)
  t253 = (v11031 + v11035)
  t254 = (v11035 - v11001)
  t255 = (v11053 - v11023)
  t256 = (v11063 + v11055)
  t257 = (v11045 + v8683)
  t258 = (v11077 - v11023)
  t259 = (v11101 + v11093)
  t260 = (v11115 + v10745)
  t261 = (v11117 + v11023)
  t262 = (v11141 + v11133)
  t263 = (v11170 * v11029)
  t264 = (v11176 + v11172)
  t265 = (v11172 - v11186)
  t266 = (v11198 + v11190)
  t267 = (v11220 + v11212)
  t268 = (v11212 - v11230)
  t269 = (v11242 + v11234)
  t270 = (v11244 * v10779)
  t271 = (v11234 - v11252)
  t272 = (v11264 + v11256)
  t273 = (v11037 + v11186)
  t274 = (v11286 + v11230)
  t275 = (v11294 + v11252)
  t276 = (v11318 + v11310)
  t277 = (v11320 + v8786)
  t278 = concat(extract<63:8>(v11396), 0x1)
  t279 = (v11368 * v11554)
  t280 = (v11560 >> 0x20)
  t281 = (v11569 >> 0x3c)
  t282 = (v11562 >> (zext<64>(extract<7:0>(v11571)) & 0x3f))
  t283 = (v11578 ^ v11556)
  t284 = (v11585 * v11554)
  t285 = (v11592 ^ v11544)
  t286 = (0x23e0 + v11610)
  t287 = (v11633 * v11596)
  t288 = (v11639 ^ v11544)
  t289 = (v11641 ^ v11635)
  t290 = (v11655 * v11596)
  t291 = (v11661 - v11657)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2056)
  t307 = extract<55:48>(v2056)
  t308 = extract<47:40>(v2056)
  t309 = extract<39:32>(v2056)
  t310 = extract<31:24>(v2056)
  t311 = extract<23:16>(v2056)
  t312 = extract<15:8>(v2056)
  t313 = extract<63:56>(v2048)
  t314 = extract<55:48>(v2048)
  t315 = extract<47:40>(v2048)
  t316 = extract<39:32>(v2048)
  t317 = extract<31:24>(v2048)
  t318 = extract<23:16>(v2048)
  t319 = extract<15:8>(v2048)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v2055)
  t328 = extract<55:48>(v2055)
  t329 = extract<47:40>(v2055)
  t330 = extract<39:32>(v2055)
  t331 = extract<31:24>(v2055)
  t332 = extract<23:16>(v2055)
  t333 = extract<15:8>(v2055)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2051)
  t342 = extract<55:48>(v2051)
  t343 = extract<47:40>(v2051)
  t344 = extract<39:32>(v2051)
  t345 = extract<31:24>(v2051)
  t346 = extract<23:16>(v2051)
  t347 = extract<15:8>(v2051)
  t348 = extract<63:56>(v2247)
  t349 = extract<55:48>(v2247)
  t350 = extract<47:40>(v2247)
  t351 = extract<39:32>(v2247)
  t352 = extract<31:24>(v2247)
  t353 = extract<23:16>(v2247)
  t354 = extract<15:8>(v2247)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2057)
  t370 = extract<55:48>(v2057)
  t371 = extract<47:40>(v2057)
  t372 = extract<39:32>(v2057)
  t373 = extract<31:24>(v2057)
  t374 = extract<23:16>(v2057)
  t375 = extract<15:8>(v2057)
  t376 = extract<63:56>(v4422)
  t377 = extract<55:48>(v4422)
  t378 = extract<47:40>(v4422)
  t379 = extract<39:32>(v4422)
  t380 = extract<31:24>(v4422)
  t381 = extract<23:16>(v4422)
  t382 = extract<15:8>(v4422)
  t383 = extract<63:56>(v5970)
  t384 = extract<55:48>(v5970)
  t385 = extract<47:40>(v5970)
  t386 = extract<39:32>(v5970)
  t387 = extract<31:24>(v5970)
  t388 = extract<23:16>(v5970)
  t389 = extract<15:8>(v5970)
  t390 = extract<63:56>(v6337)
  t391 = extract<55:48>(v6337)
  t392 = extract<47:40>(v6337)
  t393 = extract<39:32>(v6337)
  t394 = extract<31:24>(v6337)
  t395 = extract<23:16>(v6337)
  t396 = extract<15:8>(v6337)
  t397 = extract<63:56>(v6689)
  t398 = extract<55:48>(v6689)
  t399 = extract<47:40>(v6689)
  t400 = extract<39:32>(v6689)
  t401 = extract<31:24>(v6689)
  t402 = extract<23:16>(v6689)
  t403 = extract<15:8>(v6689)
  t404 = extract<63:56>(v6702)
  t405 = extract<55:48>(v6702)
  t406 = extract<47:40>(v6702)
  t407 = extract<39:32>(v6702)
  t408 = extract<31:24>(v6702)
  t409 = extract<23:16>(v6702)
  t410 = extract<15:8>(v6702)
  t411 = extract<63:56>(v6715)
  t412 = extract<55:48>(v6715)
  t413 = extract<47:40>(v6715)
  t414 = extract<39:32>(v6715)
  t415 = extract<31:24>(v6715)
  t416 = extract<23:16>(v6715)
  t417 = extract<15:8>(v6715)
  t418 = extract<63:56>(v6728)
  t419 = extract<55:48>(v6728)
  t420 = extract<47:40>(v6728)
  t421 = extract<39:32>(v6728)
  t422 = extract<31:24>(v6728)
  t423 = extract<23:16>(v6728)
  t424 = extract<15:8>(v6728)
  t425 = extract<63:56>(v6743)
  t426 = extract<55:48>(v6743)
  t427 = extract<47:40>(v6743)
  t428 = extract<39:32>(v6743)
  t429 = extract<31:24>(v6743)
  t430 = extract<23:16>(v6743)
  t431 = extract<15:8>(v6743)
  t432 = extract<63:56>(v6756)
  t433 = extract<55:48>(v6756)
  t434 = extract<47:40>(v6756)
  t435 = extract<39:32>(v6756)
  t436 = extract<31:24>(v6756)
  t437 = extract<23:16>(v6756)
  t438 = extract<15:8>(v6756)
  t439 = extract<63:56>(v6769)
  t440 = extract<55:48>(v6769)
  t441 = extract<47:40>(v6769)
  t442 = extract<39:32>(v6769)
  t443 = extract<31:24>(v6769)
  t444 = extract<23:16>(v6769)
  t445 = extract<15:8>(v6769)
  t446 = extract<63:56>(v6795)
  t447 = extract<55:48>(v6795)
  t448 = extract<47:40>(v6795)
  t449 = extract<39:32>(v6795)
  t450 = extract<31:24>(v6795)
  t451 = extract<23:16>(v6795)
  t452 = extract<15:8>(v6795)
  t453 = extract<63:56>(v7246)
  t454 = extract<55:48>(v7246)
  t455 = extract<47:40>(v7246)
  t456 = extract<39:32>(v7246)
  t457 = extract<31:24>(v7246)
  t458 = extract<23:16>(v7246)
  t459 = extract<15:8>(v7246)
  t460 = (v7339 - v7346)
  t461 = (extract<31:0>(v7358) & extract<31:0>(v7288))
  t462 = extract<63:56>(v7361)
  t463 = extract<55:48>(v7361)
  t464 = extract<47:40>(v7361)
  t465 = extract<39:32>(v7361)
  t466 = extract<31:24>(v7360)
  t467 = extract<23:16>(v7360)
  t468 = extract<15:8>(v7360)
  t469 = extract<63:56>(v8053)
  t470 = extract<55:48>(v8053)
  t471 = extract<47:40>(v8053)
  t472 = extract<39:32>(v8053)
  t473 = extract<31:24>(v8053)
  t474 = extract<23:16>(v8053)
  t475 = extract<15:8>(v8053)
  t476 = extract<63:56>(v8148)
  t477 = extract<55:48>(v8148)
  t478 = extract<47:40>(v8148)
  t479 = extract<39:32>(v8148)
  t480 = extract<31:24>(v8148)
  t481 = extract<23:16>(v8148)
  t482 = extract<15:8>(v8148)
  t483 = (((v8058 == 1) ? 0x1 : 0x0) & 0x1)
  t484 = zext<?>(v8170)
  t485 = (extract<31:0>(v8168) & v8171)
  t486 = extract<63:56>(v8175)
  t487 = extract<55:48>(v8175)
  t488 = extract<47:40>(v8175)
  t489 = extract<39:32>(v8175)
  t490 = extract<31:24>(v8174)
  t491 = extract<23:16>(v8174)
  t492 = extract<15:8>(v8174)
  t493 = extract<63:56>(v8246)
  t494 = extract<55:48>(v8246)
  t495 = extract<47:40>(v8246)
  t496 = extract<39:32>(v8246)
  t497 = extract<31:24>(v8246)
  t498 = extract<23:16>(v8246)
  t499 = extract<15:8>(v8246)
  t500 = extract<63:56>(v8786)
  t501 = extract<55:48>(v8786)
  t502 = extract<47:40>(v8786)
  t503 = extract<39:32>(v8786)
  t504 = extract<31:24>(v8786)
  t505 = extract<23:16>(v8786)
  t506 = extract<15:8>(v8786)
  t507 = extract<31:0>(v8822)
  t508 = (v8824 & 0xde5e297)
  t509 = extract<63:56>(v8987)
  t510 = extract<55:48>(v8987)
  t511 = extract<47:40>(v8987)
  t512 = extract<39:32>(v8987)
  t513 = extract<63:56>(v9007)
  t514 = extract<55:48>(v9007)
  t515 = extract<47:40>(v9007)
  t516 = extract<39:32>(v9007)
  t517 = extract<63:56>(v9029)
  t518 = extract<55:48>(v9029)
  t519 = extract<47:40>(v9029)
  t520 = extract<39:32>(v9029)
  t521 = extract<31:24>(v9029)
  t522 = extract<23:16>(v9029)
  t523 = extract<15:8>(v9029)
  t524 = extract<31:0>(v9066)
  t525 = (v9068 & 0x715064)
  t526 = (v9071 + v9071)
  t527 = extract<31:0>((v9066 + v9064))
  t528 = (v9088 & 0xffffff)
  t529 = -(v9079)
  t530 = (v9101 + extract<31:0>(v9066))
  t531 = (v9110 + 0x715064)
  t532 = (v9119 & 0xffffff)
  t533 = (extract<31:0>(v9147) & 0xfff1da8a)
  t534 = (v9093 - 0x715064)
  t535 = (v9128 - v9093)
  t536 = (extract<31:0>(v9138) + extract<31:0>(v9177))
  t537 = extract<31:0>((v9197 + v9205))
  t538 = (v9207 - v9154)
  t539 = (v9212 - extract<31:0>(v9194))
  t540 = (v9207 & 0xffffff)
  t541 = (v9221 & 0xffffff)
  t542 = (extract<31:0>(v9271) & 0x18a58)
  t543 = (v9246 - 0x78ed45)
  t544 = (v9196 & 0xffffff)
  t545 = (extract<31:0>(v9317) & extract<31:0>(v9177))
  t546 = (v9319 | extract<31:0>(v9301))
  t547 = (v9154 | extract<31:0>(v9194))
  t548 = -(v9335)
  t549 = (v9343 & 0xffffff)
  t550 = (extract<31:0>(v9366) & extract<31:0>(v9194))
  t551 = (v9254 - v9246)
  t552 = (extract<31:0>(v9391) | v9368)
  t553 = (v9393 | v9278)
  t554 = (v9327 + extract<31:0>(v9264))
  t555 = (v9409 - v9401)
  t556 = (v9418 + 0x452c)
  t557 = extract<63:56>(v9493)
  t558 = extract<55:48>(v9493)
  t559 = extract<47:40>(v9493)
  t560 = extract<39:32>(v9493)
  t561 = extract<31:24>(v9493)
  t562 = extract<23:16>(v9493)
  t563 = extract<15:8>(v9493)
  t564 = extract<31:0>(v9514)
  t565 = extract<63:56>(v9541)
  t566 = extract<55:48>(v9541)
  t567 = extract<47:40>(v9541)
  t568 = extract<39:32>(v9541)
  t569 = extract<31:24>(v9541)
  t570 = extract<23:16>(v9541)
  t571 = extract<15:8>(v9541)
  t572 = (v9560 & 0xffffff)
  t573 = (v9524 & 0xffffff)
  t574 = extract<31:0>(v9597)
  t575 = (v9604 & 0xffffff)
  t576 = -(v9571)
  t577 = (v9615 & 0xffffff)
  t578 = -(extract<31:0>(v9658))
  t579 = (0xffffff & v9686)
  t580 = extract<31:0>(v9726)
  t581 = (v9695 - v9670)
  t582 = (v9618 + extract<31:0>(v9658))
  t583 = -(v9815)
  t584 = (v9824 & 0xffffff)
  t585 = (extract<31:0>(v9847) & extract<31:0>(v9658))
  t586 = (v9849 | extract<31:0>(v9813))
  t587 = (v9857 + v9735)
  t588 = (v9874 - v9865)
  t589 = extract<63:56>(v9983)
  t590 = extract<55:48>(v9983)
  t591 = extract<47:40>(v9983)
  t592 = extract<39:32>(v9983)
  t593 = extract<31:24>(v9983)
  t594 = extract<23:16>(v9983)
  t595 = extract<15:8>(v9983)
  t596 = extract<63:56>(v10044)
  t597 = extract<55:48>(v10044)
  t598 = extract<47:40>(v10044)
  t599 = extract<39:32>(v10044)
  t600 = extract<31:24>(v10044)
  t601 = extract<23:16>(v10044)
  t602 = extract<15:8>(v10044)
  t603 = extract<31:0>(v10331)
  t604 = extract<63:56>(v10591)
  t605 = extract<55:48>(v10591)
  t606 = extract<47:40>(v10591)
  t607 = extract<39:32>(v10591)
  t608 = extract<31:24>(v10591)
  t609 = extract<23:16>(v10591)
  t610 = extract<15:8>(v10591)
  t611 = extract<63:56>(v10604)
  t612 = extract<55:48>(v10604)
  t613 = extract<47:40>(v10604)
  t614 = extract<39:32>(v10604)
  t615 = extract<31:24>(v10604)
  t616 = extract<23:16>(v10604)
  t617 = extract<15:8>(v10604)
  t618 = extract<63:56>(v10617)
  t619 = extract<55:48>(v10617)
  t620 = extract<47:40>(v10617)
  t621 = extract<39:32>(v10617)
  t622 = extract<31:24>(v10617)
  t623 = extract<23:16>(v10617)
  t624 = extract<15:8>(v10617)
  t625 = extract<63:56>(v10264)
  t626 = extract<55:48>(v10264)
  t627 = extract<47:40>(v10264)
  t628 = extract<39:32>(v10264)
  t629 = extract<31:24>(v10264)
  t630 = extract<23:16>(v10264)
  t631 = extract<15:8>(v10264)
  t632 = extract<63:56>(v10396)
  t633 = extract<55:48>(v10396)
  t634 = extract<47:40>(v10396)
  t635 = extract<39:32>(v10396)
  t636 = extract<31:24>(v10396)
  t637 = extract<23:16>(v10396)
  t638 = extract<15:8>(v10396)
  t639 = extract<63:56>(v10652)
  t640 = extract<55:48>(v10652)
  t641 = extract<47:40>(v10652)
  t642 = extract<39:32>(v10652)
  t643 = extract<31:24>(v10652)
  t644 = extract<23:16>(v10652)
  t645 = extract<15:8>(v10652)
  t646 = extract<63:56>(v10454)
  t647 = extract<55:48>(v10454)
  t648 = extract<47:40>(v10454)
  t649 = extract<39:32>(v10454)
  t650 = extract<31:24>(v10454)
  t651 = extract<23:16>(v10454)
  t652 = extract<15:8>(v10454)
  t653 = (((v10587 == 0) ? 0x1 : 0x0) & 0x76)
  t654 = zext<?>(v10709)
  t655 = extract<63:56>(v10724)
  t656 = extract<55:48>(v10724)
  t657 = extract<47:40>(v10724)
  t658 = extract<39:32>(v10724)
  t659 = extract<31:24>(v10724)
  t660 = extract<23:16>(v10724)
  t661 = extract<15:8>(v10724)
  t662 = extract<63:56>(v10982)
  t663 = extract<55:48>(v10982)
  t664 = extract<47:40>(v10982)
  t665 = extract<39:32>(v10982)
  t666 = extract<31:24>(v10982)
  t667 = extract<23:16>(v10982)
  t668 = extract<15:8>(v10982)
  t669 = extract<63:56>(v11151)
  t670 = extract<55:48>(v11151)
  t671 = extract<47:40>(v11151)
  t672 = extract<39:32>(v11151)
  t673 = extract<31:24>(v11151)
  t674 = extract<23:16>(v11151)
  t675 = extract<15:8>(v11151)
  t676 = extract<63:56>(v11384)
  t677 = extract<55:48>(v11384)
  t678 = extract<47:40>(v11384)
  t679 = extract<39:32>(v11384)
  t680 = extract<31:24>(v11384)
  t681 = extract<23:16>(v11384)
  t682 = extract<15:8>(v11384)
  t683 = extract<63:56>(v11388)
  t684 = extract<55:48>(v11388)
  t685 = extract<47:40>(v11388)
  t686 = extract<39:32>(v11388)
  t687 = extract<31:24>(v11388)
  t688 = extract<23:16>(v11388)
  t689 = extract<15:8>(v11388)
  t690 = extract<63:56>(v11408)
  t691 = extract<55:48>(v11408)
  t692 = extract<47:40>(v11408)
  t693 = extract<39:32>(v11408)
  t694 = extract<31:24>(v11408)
  t695 = extract<23:16>(v11408)
  t696 = extract<15:8>(v11408)
  t697 = extract<63:56>(v11404)
  t698 = extract<55:48>(v11404)
  t699 = extract<47:40>(v11404)
  t700 = extract<39:32>(v11404)
  t701 = extract<31:24>(v11404)
  t702 = extract<23:16>(v11404)
  t703 = extract<15:8>(v11404)
  t704 = extract<63:56>(v11362)
  t705 = extract<55:48>(v11362)
  t706 = extract<47:40>(v11362)
  t707 = extract<39:32>(v11362)
  t708 = extract<31:24>(v11362)
  t709 = extract<23:16>(v11362)
  t710 = extract<15:8>(v11362)
  t711 = extract<63:56>(v11418)
  t712 = extract<55:48>(v11418)
  t713 = extract<47:40>(v11418)
  t714 = extract<39:32>(v11418)
  t715 = extract<31:24>(v11418)
  t716 = extract<23:16>(v11418)
  t717 = extract<15:8>(v11418)
  t718 = extract<63:56>(v11396)
  t719 = extract<55:48>(v11396)
  t720 = extract<47:40>(v11396)
  t721 = extract<39:32>(v11396)
  t722 = extract<31:24>(v11396)
  t723 = extract<23:16>(v11396)
  t724 = extract<15:8>(v11396)
  t725 = extract<31:24>(v11390)
  t726 = extract<23:16>(v11390)
  t727 = extract<15:8>(v11390)
  t728 = extract<31:0>(v11390)
  t729 = extract<7:0>(v11390)
  t730 = extract<7:0>(v11657)
  t731 = (0x2 * extract<7:0>(v11657))
  t732 = (0x3 * extract<7:0>(v11657))
  t733 = (0x4 * extract<7:0>(v11657))
  t734 = (0x5 * extract<7:0>(v11657))
  t735 = (0x6 * extract<7:0>(v11657))
  t736 = (0x7 * extract<7:0>(v11657))
  t737 = (0x8 * extract<7:0>(v11657))
  t738 = (0x9 * extract<7:0>(v11657))
  t739 = (0xa * extract<7:0>(v11657))
  t740 = (0xb * extract<7:0>(v11657))
  t741 = (0xc * extract<7:0>(v11657))
  t742 = (0xd * extract<7:0>(v11657))
  t743 = (0xe * extract<7:0>(v11657))
  t744 = (0xf * extract<7:0>(v11657))
  t745 = (0x10 * extract<7:0>(v11657))
  t746 = (0x11 * extract<7:0>(v11657))
  t747 = (0x12 * extract<7:0>(v11657))
  t748 = (0x13 * extract<7:0>(v11657))
  t749 = (0x14 * extract<7:0>(v11657))
  t750 = (0x15 * extract<7:0>(v11657))
  t751 = (0x16 * extract<7:0>(v11657))
  t752 = (0x17 * extract<7:0>(v11657))
  t753 = (0x18 * extract<7:0>(v11657))
  t754 = (0x19 * extract<7:0>(v11657))
  t755 = (0x1a * extract<7:0>(v11657))
  t756 = (0x1b * extract<7:0>(v11657))
  t757 = (0x1c * extract<7:0>(v11657))
  t758 = (0x1d * extract<7:0>(v11657))
  t759 = (0x1e * extract<7:0>(v11657))
  t760 = (0x1f * extract<7:0>(v11657))
  t761 = (0x20 * extract<7:0>(v11657))
  t762 = (0x21 * extract<7:0>(v11657))
  t763 = (0x22 * extract<7:0>(v11657))
  t764 = (0x23 * extract<7:0>(v11657))
  t765 = (0x24 * extract<7:0>(v11657))
  t766 = (0x25 * extract<7:0>(v11657))
  t767 = (0x26 * extract<7:0>(v11657))
  t768 = (0x27 * extract<7:0>(v11657))
  t769 = (0x28 * extract<7:0>(v11657))
  t770 = (0x29 * extract<7:0>(v11657))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e91fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bcd407: mov rbp, rsp
    rbp = v2770;

    // 0x180bcd411: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180bcd42b: mov r10, rcx
    r10 = v2811;

    // 0x180bcd432: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180bcd44b: mov rdx, r15
    rdx = v2826;

    // 0x180bcd46a: or r9, rax
    r9 = v2841;

    // 0x180bcd46d: mov rax, r15
    rax = v2826;

    // 0x180bcd48e: or r9, rax
    r9 = v2963;

    // 0x180bcd49b: mov rbx, r15
    rbx = v2826;

    // 0x180bcd49e: xor rbx, rsi
    rbx = v2977;

    // 0x180bcd4a5: mov rcx, rbx
    rcx = v2988;

    // 0x180bcd4ac: mov rdx, rbx
    rdx = v2988;

    // 0x180bcd4c0: mov r8, r15
    r8 = v2826;

    // 0x180bcd4c3: xor r8, rax
    r8 = v3017;

    // 0x180bcd4ca: mov rcx, r8
    rcx = v3028;

    // 0x180bcd4d1: mov rdi, r8
    rdi = v3028;

    // 0x180bcd503: mov rdx, r15
    rdx = v2826;

    // 0x180bcd506: xor rdx, rax
    rdx = v3095;

    // 0x180bcd50d: mov rcx, rdx
    rcx = v3106;

    // 0x180bcd514: mov rsi, rdx
    rsi = v3106;

    // 0x180bcd549: or rax, rbx
    rax = v3088;

    // 0x180bcd55a: mov rdx, r15
    rdx = v2826;

    // 0x180bcd55d: xor rdx, rax
    rdx = v3198;

    // 0x180bcd564: mov rcx, rdx
    rcx = v3209;

    // 0x180bcd56b: mov rbx, rdx
    rbx = v3209;

    // 0x180bcd59b: imul r8, rax
    r8 = v3164;

    // 0x180bcd5e7: mov rsi, rcx
    rsi = v3365;

    // 0x180bcd5f8: mov rdx, r15
    rdx = v2826;

    // 0x180bcd5fb: xor rdx, rax
    rdx = v3380;

    // 0x180bcd602: mov rcx, rdx
    rcx = v3391;

    // 0x180bcd609: mov r9, rdx
    r9 = v3391;

    // 0x180bcd624: mov rdx, r15
    rdx = v2826;

    // 0x180bcd627: xor rdx, rax
    rdx = v3431;

    // 0x180bcd62e: mov rcx, rdx
    rcx = v3442;

    // 0x180bcd635: mov rdi, rdx
    rdi = v3442;

    // 0x180bcd63c: shr rdi, cl
    rdi = v3457;

    // 0x180bcd653: mov rdx, r15
    rdx = v2826;

    // 0x180bcd656: xor rdx, rax
    rdx = v3489;

    // 0x180bcd65d: mov rcx, rdx
    rcx = v3500;

    // 0x180bcd664: mov rbx, rdx
    rbx = v3500;

    // 0x180bcd6a6: mov r9, r15
    r9 = v2826;

    // 0x180bcd6a9: xor r9, rdx
    r9 = v3585;

    // 0x180bcd6b0: mov rcx, r9
    rcx = v3596;

    // 0x180bcd6b7: mov rbx, r9
    rbx = v3596;

    // 0x180bcd706: mov rax, r15
    rax = v2826;

    // 0x180bcd709: xor rax, rsi
    rax = v3696;

    // 0x180bcd710: mov rcx, rax
    rcx = v3707;

    // 0x180bcd717: mov r14, rax
    r14 = v3707;

    // 0x180bcd72b: mov r9, r15
    r9 = v2826;

    // 0x180bcd72e: xor r9, rdx
    r9 = v3736;

    // 0x180bcd735: mov rcx, r9
    rcx = v3747;

    // 0x180bcd740: mov rdi, r9
    rdi = v3747;

    // 0x180bcd772: mov rsi, r15
    rsi = v2826;

    // 0x180bcd775: xor rsi, rdx
    rsi = v3825;

    // 0x180bcd77c: mov rcx, rsi
    rcx = v3836;

    // 0x180bcd783: mov r9, rsi
    r9 = v3836;

    // 0x180bcd7c5: mov rsi, r15
    rsi = v2826;

    // 0x180bcd7c8: xor rsi, rdx
    rsi = v3925;

    // 0x180bcd7cf: mov rcx, rsi
    rcx = v3936;

    // 0x180bcd7d6: mov r9, rsi
    r9 = v3936;

    // 0x180bcd815: mov rdx, r15
    rdx = v2826;

    // 0x180bcd818: xor rdx, r14
    rdx = v4024;

    // 0x180bcd81f: mov rcx, rdx
    rcx = v4035;

    // 0x180bcd826: mov rbx, rdx
    rbx = v4035;

    // 0x180bcd82d: shr rbx, cl
    rbx = v4050;

    // 0x180bcd83a: mov r9, r15
    r9 = v2826;

    // 0x180bcd83d: xor r9, rsi
    r9 = v4064;

    // 0x180bcd844: mov rcx, r9
    rcx = v4075;

    // 0x180bcd84b: mov rax, r9
    rax = v4075;

    // 0x180bcd87d: mov r9, r15
    r9 = v2826;

    // 0x180bcd880: xor r9, rsi
    r9 = v4142;

    // 0x180bcd887: mov rcx, r9
    rcx = v4153;

    // 0x180bcd88e: mov rbx, r9
    rbx = v4153;

    // 0x180bcd8b3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2811;

    // 0x180bcd8d3: mov r9, r15
    r9 = v2826;

    // 0x180bcd8d6: xor r9, rsi
    r9 = v4246;

    // 0x180bcd8dd: mov rcx, r9
    rcx = v4257;

    // 0x180bcd8e4: mov rbx, r9
    rbx = v4257;

    // 0x180bcd916: mov rdx, rsi
    rdx = v4327;

    // 0x180bcd920: mov rsi, r11
    rsi = v2792;

    // 0x180bcd936: or rcx, rdi
    rcx = v4006;

    // 0x180bcd939: or rdx, qword ptr [rbp - 0x38]
    rdx = v3666;

    // 0x180bcd93d: or rdx, rcx
    rdx = v4383;

    // 0x180bcd958: add rax, rcx
    rax = v4410;

    // 0x180bcd95b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x180bcd95f: imul rax, qword ptr [rcx + 0x178]
    rax = t1;

    // 0x180bcd96e: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x180bcd975: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2234;

    // 0x180bcd98d: mov rax, qword ptr [rbp - 0x58]
    rax = v3311;

    // 0x180bcd995: mov rcx, r15
    rcx = v2826;

    // 0x180bcd99f: mov rdx, r14
    rdx = v4497;

    // 0x180bcd9a2: sub rdx, r15
    rdx = v4499;

    // 0x180bcd9a5: mov r11, qword ptr [rbp - 0x60]
    r11 = v3270;

    // 0x180bcd9a9: imul rdx, r11
    rdx = v4501;

    // 0x180bcd9bd: mov r12, rsi
    r12 = v4347;

    // 0x180bcd9ed: mov rax, qword ptr [rbp - 0x70]
    rax = v2850;

    // 0x180bcd9f4: mov r8, rsi
    r8 = v4597;

    // 0x180bcd9fb: or rdx, r8
    rdx = v4571;

    // 0x180bcda0e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2920;

    // 0x180bcda26: or rdx, r8
    rdx = v4657;

    // 0x180bcda29: mov rcx, r14
    rcx = v4497;

    // 0x180bcda32: imul rcx, r11
    rcx = v4673;

    // 0x180bcda46: mov r14, r12
    r14 = v4532;

    // 0x180bcda72: mov r9, r8
    r9 = v4763;

    // 0x180bcda79: or rdx, r9
    rdx = v4739;

    // 0x180bcda90: mov r12, rdi
    r12 = v4638;

    // 0x180bcda9a: or rdx, r9
    rdx = v4821;

    // 0x180bcdaa1: mov rsi, r9
    rsi = v4835;

    // 0x180bcdaaa: imul rsi, r11
    rsi = v4839;

    // 0x180bcdad1: mov r8, rax
    r8 = v4908;

    // 0x180bcdad8: or rdx, r8
    rdx = v4884;

    // 0x180bcdaf4: or rdx, r8
    rdx = v4963;

    // 0x180bcdaf7: mov rax, r9
    rax = v4835;

    // 0x180bcdafd: imul rax, r11
    rax = v4986;

    // 0x180bcdb45: mov rsi, r15
    rsi = v2826;

    // 0x180bcdb48: xor rsi, rdi
    rsi = v5072;

    // 0x180bcdb4f: mov rcx, rsi
    rcx = v5083;

    // 0x180bcdb56: mov rdx, rsi
    rdx = v5083;

    // 0x180bcdb6d: mov r9, r15
    r9 = v2826;

    // 0x180bcdb70: xor r9, r8
    r9 = v5119;

    // 0x180bcdb77: mov rcx, r9
    rcx = v5130;

    // 0x180bcdb7e: mov rsi, r9
    rsi = v5130;

    // 0x180bcdb85: shr rsi, cl
    rsi = v5145;

    // 0x180bcdb9d: mov r8, r15
    r8 = v2826;

    // 0x180bcdba0: xor r8, rdi
    r8 = v5174;

    // 0x180bcdba7: mov rcx, r8
    rcx = v5185;

    // 0x180bcdbae: mov r9, r8
    r9 = v5185;

    // 0x180bcdbd9: mov r9, r15
    r9 = v2826;

    // 0x180bcdbdc: xor r9, rdi
    r9 = v5241;

    // 0x180bcdbe3: mov rcx, r9
    rcx = v5252;

    // 0x180bcdbea: mov r10, r9
    r10 = v5252;

    // 0x180bcdc2e: mov r9, r15
    r9 = v2826;

    // 0x180bcdc31: xor r9, r8
    r9 = v5341;

    // 0x180bcdc38: mov rcx, r9
    rcx = v5352;

    // 0x180bcdc3f: mov r10, r9
    r10 = v5352;

    // 0x180bcdc6a: mov rsi, rcx
    rsi = v5413;

    // 0x180bcdc71: mov r10, qword ptr [rbp - 0x18]
    r10 = v3365;

    // 0x180bcdc86: mov r9, r15
    r9 = v2826;

    // 0x180bcdc89: xor r9, rdi
    r9 = v5453;

    // 0x180bcdc90: mov rcx, r9
    rcx = v5464;

    // 0x180bcdc97: mov r8, r9
    r8 = v5464;

    // 0x180bcdcba: sub rdi, r11
    rdi = v5515;

    // 0x180bcdcbd: imul rdi, r10
    rdi = v5517;

    // 0x180bcdcc1: add rdi, r11
    rdi = v5525;

    // 0x180bcdcce: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4437;

    // 0x180bcdcd8: mov rcx, r8
    rcx = v5504;

    // 0x180bcdceb: mov r14, qword ptr [rbp - 0x38]
    r14 = v3666;

    // 0x180bcdcfd: mov r11, r15
    r11 = v2826;

    // 0x180bcdd00: xor r11, r9
    r11 = v5583;

    // 0x180bcdd07: mov rcx, r11
    rcx = v5594;

    // 0x180bcdd0e: mov rbx, r11
    rbx = v5594;

    // 0x180bcdd18: add r8, rdi
    r8 = v5529;

    // 0x180bcdd41: sub rbx, r9
    rbx = v5665;

    // 0x180bcdd5b: xor r15, r11
    r15 = v5691;

    // 0x180bcdd62: mov rcx, r15
    rcx = v5700;

    // 0x180bcdd69: mov r13, r15
    r13 = v5700;

    // 0x180bcdd9a: sub rdx, rax
    rdx = v5761;

    // 0x180bcdd9d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5763;

    // 0x180bcdda2: add rdx, rax
    rdx = v5771;

    // 0x180bcdda5: mov r11, rdx
    r11 = v5775;

    // 0x180bcddab: mov rax, r11
    rax = v5785;

    // 0x180bcddc7: add rcx, r8
    rcx = v5623;

    // 0x180bcddce: sub r11, rbx
    r11 = v5785;

    // 0x180bcddde: mov rax, r11
    rax = v5831;

    // 0x180bcdde7: sub r13, r9
    r13 = v5859;

    // 0x180bcddea: sub r13, r12
    r13 = v5867;

    // 0x180bcde03: sub r13, r8
    r13 = v5875;

    // 0x180bcde16: add rcx, r8
    rcx = v5917;

    // 0x180bcde26: mov r8, qword ptr [rbp - 0x90]
    r8 = v4327;

    // 0x180bcde31: add r13, r9
    r13 = v5935;

    // 0x180bcde34: mov r9, qword ptr [rbp - 0x30]
    r9 = v2673;

    // 0x180bcde3b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4422;

    // 0x180bcde4d: sub rax, r15
    rax = v5849;

    // 0x180bcde61: sub r11, r15
    r11 = v5851;

    // 0x180bcde64: sub r11, rcx
    r11 = v6009;

    // 0x180bcde77: add rdx, rbx
    rdx = v6035;

    // 0x180bcde7a: add rdx, r15
    rdx = v6043;

    // 0x180bcde7d: add rdx, rcx
    rdx = v6051;

    // 0x180bcde91: mov r11, r8
    r11 = v5943;

    // 0x180bcde94: add rcx, rax
    rcx = v6069;

    // 0x180bcde97: mov rbx, r9
    rbx = v5957;

    // 0x180bcdeb2: mov rax, qword ptr [rbp - 0x10]
    rax = v5413;

    // 0x180bcded2: add rsi, r8
    rsi = v6129;

    // 0x180bcded5: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6131;

    // 0x180bcdeee: sub r8, r9
    r8 = v6143;

    // 0x180bcdf02: sub r8, r10
    r8 = v6165;

    // 0x180bcdf17: sub r8, rax
    r8 = v6187;

    // 0x180bcdf2b: sub r8, rcx
    r8 = v6209;

    // 0x180bcdf3f: add rdx, qword ptr [rbp - 0x20]
    rdx = v4450;

    // 0x180bcdf46: add rdx, r9
    rdx = v6261;

    // 0x180bcdf49: add rdx, r10
    rdx = v6269;

    // 0x180bcdf4c: add rdx, rax
    rdx = v6277;

    // 0x180bcdf4f: add rdx, rcx
    rdx = v6285;

    // 0x180bcdf52: add rdx, rdi
    rdx = v6293;

    // 0x180bcdf65: mov r12, rbx
    r12 = v6091;

    // 0x180bcdf6f: pop rbp
    rbp = v2057;

    // 0x180b8ee1f: mov rbp, rsp
    rbp = v6342;

    // 0x180b8ee29: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180b8ee31: mov r15, qword ptr [r12 + 0x198]
    r15 = v6083;

    // 0x180b8ee7e: mov rdx, rdi
    rdx = v6428;

    // 0x180b8ee91: mov r8, rsi
    r8 = v6448;

    // 0x180b8ee94: imul r8, r9
    r8 = v6456;

    // 0x180b8eeac: mov rbx, r10
    rbx = v6479;

    // 0x180b8eecc: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x180b8eefe: imul r10, rdx
    r10 = v6580;

    // 0x180b8ef23: mov r8, qword ptr [r12]
    r8 = v5949;

    // 0x180b8ef32: mov r11, rdx
    r11 = v6609;

    // 0x180b8ef39: add rcx, rsi
    rcx = v6643;

    // 0x180b8ef3c: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180b8ef45: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180b8ef4e: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180b8ef57: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180b8ef66: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x180b8ef6e: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180b8ef7d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180b8ef89: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180b8ef95: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180b8efa1: mov rdx, qword ptr [r12 + 0x178]
    rdx = v5970;

    // 0x180b8efd2: mov rcx, rdi
    rcx = v6428;

    // 0x180b8efe5: mov r10, rbx
    r10 = v6481;

    // 0x180b8efe8: or r10, r11
    r10 = v6668;

    // 0x180b8eff2: add rsi, r8
    rsi = v6865;

    // 0x180b8f023: mov rdx, r15
    rdx = v6366;

    // 0x180b8f047: mov rdi, r14
    rdi = v6741;

    // 0x180b8f04a: xor rdi, rax
    rdi = t2;

    // 0x180b8f04d: imul rdi, rax
    rdi = t3;

    // 0x180b8f051: mov rcx, rdi
    rcx = v6981;

    // 0x180b8f054: shr rcx, 0x3c
    rcx = t4;

    // 0x180b8f058: mov r10, rdi
    r10 = v6981;

    // 0x180b8f05b: shr r10, 0x20
    r10 = t5;

    // 0x180b8f05f: shr r10, cl
    r10 = t6;

    // 0x180b8f062: add rbx, rsi
    rbx = v6962;

    // 0x180b8f065: xor r10, rdi
    r10 = t7;

    // 0x180b8f068: imul r10, rax
    r10 = t8;

    // 0x180b8f06c: mov r15, r10
    r15 = v7025;

    // 0x180b8f079: mov rsi, r14
    rsi = v6741;

    // 0x180b8f07c: xor rsi, rax
    rsi = t9;

    // 0x180b8f07f: imul rsi, rax
    rsi = t10;

    // 0x180b8f083: mov rcx, rsi
    rcx = v7042;

    // 0x180b8f086: shr rcx, 0x3c
    rcx = t11;

    // 0x180b8f08a: mov rdi, rsi
    rdi = v7042;

    // 0x180b8f08d: shr rdi, 0x20
    rdi = t12;

    // 0x180b8f091: shr rdi, cl
    rdi = t13;

    // 0x180b8f094: xor rdi, rsi
    rdi = t14;

    // 0x180b8f0a1: mov r11, r14
    r11 = v6741;

    // 0x180b8f0a4: xor r11, r10
    r11 = t15;

    // 0x180b8f0a7: imul r11, r10
    r11 = t16;

    // 0x180b8f0ab: mov rcx, r11
    rcx = v7089;

    // 0x180b8f0ae: shr rcx, 0x3c
    rcx = t17;

    // 0x180b8f0b2: mov rsi, r11
    rsi = v7089;

    // 0x180b8f0b5: shr rsi, 0x20
    rsi = t18;

    // 0x180b8f0b9: shr rsi, cl
    rsi = t19;

    // 0x180b8f0bc: imul rdi, rax
    rdi = t20;

    // 0x180b8f0c0: xor rsi, r11
    rsi = t21;

    // 0x180b8f0c3: imul rsi, r10
    rsi = t22;

    // 0x180b8f0c7: xor rsi, rdi
    rsi = t23;

    // 0x180b8f0d4: mov r10, r14
    r10 = v6741;

    // 0x180b8f0d7: xor r10, rax
    r10 = t24;

    // 0x180b8f0da: imul r10, rax
    r10 = t25;

    // 0x180b8f0de: mov rcx, r10
    rcx = v7151;

    // 0x180b8f0e1: shr rcx, 0x3c
    rcx = t26;

    // 0x180b8f0e5: mov r11, r10
    r11 = v7151;

    // 0x180b8f0e8: shr r11, 0x20
    r11 = t27;

    // 0x180b8f0ec: shr r11, cl
    r11 = t28;

    // 0x180b8f0f9: xor rcx, rsi
    rcx = t29;

    // 0x180b8f0fc: xor r11, r10
    r11 = t30;

    // 0x180b8f0ff: imul r11, rax
    r11 = t31;

    // 0x180b8f103: xor r11, rdi
    r11 = t32;

    // 0x180b8f110: xor r10, r11
    r10 = t33;

    // 0x180b8f113: mov rax, rdx
    rax = v6938;

    // 0x180b8f125: xor r15, rdi
    r15 = t34;

    // 0x180b8f139: add r8, r15
    r8 = t35;

    // 0x180b8f13e: or r10, rcx
    r10 = t36;

    // 0x180b8f141: sete sil
    rsi = t37;

    // 0x180b8f14f: xor r14, r10
    r14 = t38;

    // 0x180b8f152: imul r14, r10
    r14 = t39;

    // 0x180b8f156: mov rcx, r14
    rcx = v7299;

    // 0x180b8f159: shr rcx, 0x3c
    rcx = t40;

    // 0x180b8f15d: mov r11, r14
    r11 = v7299;

    // 0x180b8f160: shr r11, 0x20
    r11 = t41;

    // 0x180b8f164: shr r11, cl
    r11 = t42;

    // 0x180b8f167: xor r11, r14
    r11 = t43;

    // 0x180b8f16a: imul r11, r10
    r11 = t44;

    // 0x180b8f16e: xor r11, rdi
    r11 = t45;

    // 0x180b8f183: sete dl
    rdx = t46;

    // 0x180b8f186: and edx, esi
    rdx = t47;

    // 0x180b8f196: mov r15, qword ptr [rbp - 0x40]
    r15 = v6782;

    // 0x180b8f19a: mov rdi, r15
    rdi = v7381;

    // 0x180b8f19d: xor rdi, r10
    rdi = v7379;

    // 0x180b8f1a4: mov rcx, rdi
    rcx = v7392;

    // 0x180b8f1ab: mov rsi, rdi
    rsi = v7392;

    // 0x180b8f1c2: mov r14, r15
    r14 = v7381;

    // 0x180b8f1c5: xor r14, r11
    r14 = v7428;

    // 0x180b8f1cc: mov rcx, r14
    rcx = v7439;

    // 0x180b8f1d3: mov rdi, r14
    rdi = v7439;

    // 0x180b8f1f5: mov r11, r15
    r11 = v7381;

    // 0x180b8f1f8: xor r11, r10
    r11 = v7490;

    // 0x180b8f1ff: mov rcx, r11
    rcx = v7501;

    // 0x180b8f206: mov r14, r11
    r14 = v7501;

    // 0x180b8f234: imul r8, rdx
    r8 = t48;

    // 0x180b8f24b: sub r14, r8
    r14 = t49;

    // 0x180b8f24e: imul r14, rdx
    r14 = v7592;

    // 0x180b8f263: mov r11, r15
    r11 = v7381;

    // 0x180b8f266: mov rax, r15
    rax = v7381;

    // 0x180b8f269: xor r11, r10
    r11 = v7613;

    // 0x180b8f270: mov rcx, r11
    rcx = v7626;

    // 0x180b8f277: mov r15, r11
    r15 = v7626;

    // 0x180b8f2ae: xor rax, r9
    rax = v7701;

    // 0x180b8f2b5: mov rcx, rax
    rcx = v7710;

    // 0x180b8f2bc: mov r11, rax
    r11 = v7710;

    // 0x180b8f2dd: add r14, r8
    r14 = t50;

    // 0x180b8f2e0: mov rax, r11
    rax = v7768;

    // 0x180b8f2e3: sub rax, r14
    rax = t51;

    // 0x180b8f2f0: add r9, rax
    r9 = t52;

    // 0x180b8f2f7: add r9, r14
    r9 = v7786;

    // 0x180b8f304: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6769;

    // 0x180b8f308: mov rsi, rdx
    rsi = v7828;

    // 0x180b8f30b: xor rsi, rax
    rsi = t53;

    // 0x180b8f30e: imul rsi, rax
    rsi = t54;

    // 0x180b8f312: mov rcx, rsi
    rcx = v7839;

    // 0x180b8f315: shr rcx, 0x3c
    rcx = t55;

    // 0x180b8f319: mov r14, rsi
    r14 = v7839;

    // 0x180b8f31c: shr r14, 0x20
    r14 = t56;

    // 0x180b8f320: shr r14, cl
    r14 = t57;

    // 0x180b8f323: xor r14, rsi
    r14 = t58;

    // 0x180b8f330: mov r10, rdx
    r10 = v7828;

    // 0x180b8f333: xor r10, rdi
    r10 = t59;

    // 0x180b8f336: imul r10, rdi
    r10 = t60;

    // 0x180b8f33a: mov rcx, r10
    rcx = v7886;

    // 0x180b8f33d: shr rcx, 0x3c
    rcx = t61;

    // 0x180b8f341: mov rsi, r10
    rsi = v7886;

    // 0x180b8f344: shr rsi, 0x20
    rsi = t62;

    // 0x180b8f348: shr rsi, cl
    rsi = t63;

    // 0x180b8f34b: imul r14, rax
    r14 = t64;

    // 0x180b8f34f: xor rsi, r10
    rsi = t65;

    // 0x180b8f352: imul rsi, rdi
    rsi = t66;

    // 0x180b8f356: xor rsi, r14
    rsi = t67;

    // 0x180b8f363: mov rdi, rdx
    rdi = v7828;

    // 0x180b8f366: mov r11, rdx
    r11 = v7828;

    // 0x180b8f369: xor rdi, rax
    rdi = t68;

    // 0x180b8f36c: imul rdi, rax
    rdi = t69;

    // 0x180b8f370: mov rcx, rdi
    rcx = v7950;

    // 0x180b8f373: shr rcx, 0x3c
    rcx = t70;

    // 0x180b8f377: mov r10, rdi
    r10 = v7950;

    // 0x180b8f37a: shr r10, 0x20
    r10 = t71;

    // 0x180b8f37e: shr r10, cl
    r10 = t72;

    // 0x180b8f38b: xor rcx, rsi
    rcx = t73;

    // 0x180b8f38e: xor r10, rdi
    r10 = t74;

    // 0x180b8f391: imul r10, rax
    r10 = t75;

    // 0x180b8f395: xor r10, r14
    r10 = t76;

    // 0x180b8f3a2: xor rdx, r10
    rdx = t77;

    // 0x180b8f3a5: mov rsi, qword ptr [rbp - 8]
    rsi = v6511;

    // 0x180b8f3b8: sub r15, r9
    r15 = t78;

    // 0x180b8f3c2: imul r15, rax
    r15 = v8028;

    // 0x180b8f3c6: or rdx, rcx
    rdx = t79;

    // 0x180b8f3d0: sete al
    rax = t80;

    // 0x180b8f3dd: mov r10, r11
    r10 = v7941;

    // 0x180b8f3e0: mov rdi, r11
    rdi = v7941;

    // 0x180b8f3e3: xor r10, rdx
    r10 = t81;

    // 0x180b8f3e6: imul r10, rdx
    r10 = t82;

    // 0x180b8f3ea: mov rcx, r10
    rcx = v8086;

    // 0x180b8f3ed: shr rcx, 0x3c
    rcx = t83;

    // 0x180b8f3f1: mov r11, r10
    r11 = v8086;

    // 0x180b8f3f4: shr r11, 0x20
    r11 = t84;

    // 0x180b8f3f8: shr r11, cl
    r11 = t85;

    // 0x180b8f409: and al, sil
    rax = t86;

    // 0x180b8f40c: xor r11, r10
    r11 = t87;

    // 0x180b8f40f: imul r11, rdx
    r11 = t88;

    // 0x180b8f413: xor r11, r14
    r11 = t89;

    // 0x180b8f420: xor rcx, r11
    rcx = t90;

    // 0x180b8f42f: sete cl
    rcx = t91;

    // 0x180b8f432: movzx eax, al
    rax = t92;

    // 0x180b8f435: and ecx, eax
    rcx = t93;

    // 0x180b8f437: mov rsi, rcx
    rsi = v8175;

    // 0x180b8f44b: mov rdx, rdi
    rdx = v8077;

    // 0x180b8f44e: xor rdx, rax
    rdx = t94;

    // 0x180b8f451: imul rdx, rax
    rdx = t95;

    // 0x180b8f455: mov rcx, rdx
    rcx = v8206;

    // 0x180b8f458: shr rcx, 0x3c
    rcx = t96;

    // 0x180b8f45c: mov rdi, rdx
    rdi = v8206;

    // 0x180b8f45f: shr rdi, 0x20
    rdi = t97;

    // 0x180b8f463: shr rdi, cl
    rdi = t98;

    // 0x180b8f466: xor rdi, rdx
    rdi = t99;

    // 0x180b8f469: imul rdi, rax
    rdi = t100;

    // 0x180b8f46d: xor rdi, r14
    rdi = t101;

    // 0x180b8f477: mov rax, rdi
    rax = v8246;

    // 0x180b8f47a: sub rax, r9
    rax = t102;

    // 0x180b8f47d: sub rax, r15
    rax = t103;

    // 0x180b8f48a: add rbx, rax
    rbx = t104;

    // 0x180b8f497: mov r11, qword ptr [rbp - 0x40]
    r11 = v6782;

    // 0x180b8f49b: mov rdx, r11
    rdx = v8294;

    // 0x180b8f49e: xor rdx, rdi
    rdx = v8292;

    // 0x180b8f4a5: mov rcx, rdx
    rcx = v8305;

    // 0x180b8f4ac: mov rax, rdx
    rax = v8305;

    // 0x180b8f4c3: mov r10, r11
    r10 = v8294;

    // 0x180b8f4c6: xor r10, r8
    r10 = v8341;

    // 0x180b8f4cd: mov rcx, r10
    rcx = v8352;

    // 0x180b8f4d4: mov rdx, r10
    rdx = v8352;

    // 0x180b8f4f6: mov r8, r11
    r8 = v8294;

    // 0x180b8f4f9: xor r8, rdi
    r8 = v8403;

    // 0x180b8f500: mov rcx, r8
    rcx = v8414;

    // 0x180b8f507: mov r10, r8
    r10 = v8414;

    // 0x180b8f535: imul rbx, rsi
    rbx = t105;

    // 0x180b8f539: mov r13, qword ptr [rbp - 0x30]
    r13 = v6938;

    // 0x180b8f540: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6609;

    // 0x180b8f547: lea r14, [r15 + rbx]
    r14 = t106;

    // 0x180b8f54b: add r14, r9
    r14 = t107;

    // 0x180b8f558: sub rax, r14
    rax = t108;

    // 0x180b8f57b: mov r10, r11
    r10 = v8294;

    // 0x180b8f57e: mov rsi, r11
    rsi = v8294;

    // 0x180b8f581: xor r10, r8
    r10 = v8549;

    // 0x180b8f588: mov rcx, r10
    rcx = v8562;

    // 0x180b8f58f: mov r11, r10
    r11 = v8562;

    // 0x180b8f5c1: mov r10, r8
    r10 = v8625;

    // 0x180b8f5ce: xor rsi, rdi
    rsi = v8634;

    // 0x180b8f5d5: mov rcx, rsi
    rcx = v8643;

    // 0x180b8f5dc: mov r11, rsi
    r11 = v8643;

    // 0x180b8f5f7: mov rcx, r11
    rcx = v8683;

    // 0x180b8f5fa: sub rcx, r9
    rcx = t109;

    // 0x180b8f5fd: sub rcx, r15
    rcx = t110;

    // 0x180b8f600: sub rcx, rbx
    rcx = t111;

    // 0x180b8f603: sub rcx, rax
    rcx = v8719;

    // 0x180b8f610: add rdx, rcx
    rdx = t112;

    // 0x180b8f613: add r14, qword ptr [rbp - 0xa8]
    r14 = t113;

    // 0x180b8f61a: add r14, rax
    r14 = v8745;

    // 0x180b8f627: add rax, r14
    rax = t114;

    // 0x180b8f632: add rax, rdx
    rax = v8763;

    // 0x180b8f646: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6769;

    // 0x180b8f64a: mov ecx, esi
    rcx = t115;

    // 0x180b8f64c: and ecx, eax
    rcx = t116;

    // 0x180b8f64e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6702;

    // 0x180b8f652: sub rdx, rcx
    rdx = t117;

    // 0x180b8f672: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6394;

    // 0x180b8f679: or rdi, rax
    rdi = v8867;

    // 0x180b8f67c: or rdi, qword ptr [rbp - 0x20]
    rdi = v7739;

    // 0x180b8f687: mov rax, rdx
    rax = v8837;

    // 0x180b8f68a: mov r13, rdx
    r13 = v8837;

    // 0x180b8f691: mov rdx, rsi
    rdx = v8822;

    // 0x180b8f694: sub rdx, rcx
    rdx = t118;

    // 0x180b8f697: add rcx, rax
    rcx = v8828;

    // 0x180b8f69a: sub rdx, rax
    rdx = v8933;

    // 0x180b8f69d: sub r13, rax
    r13 = v8925;

    // 0x180b8f6a0: imul rdx, qword ptr [rbp - 0x50]
    rdx = v8949;

    // 0x180b8f6a5: add rcx, rdx
    rcx = t119;

    // 0x180b8f6a8: mov rax, r13
    rax = v8957;

    // 0x180b8f6ab: sub rax, rdx
    rax = t120;

    // 0x180b8f6ae: or r10, qword ptr [rbp - 0x88]
    r10 = v8175;

    // 0x180b8f6b9: mov rdx, r10
    rdx = v8987;

    // 0x180b8f6bc: or rdx, qword ptr [rbp - 8]
    rdx = v9005;

    // 0x180b8f6c7: imul rax, rdx
    rax = t121;

    // 0x180b8f6cb: add rax, rcx
    rax = t122;

    // 0x180b8f6d2: mov r12, qword ptr [rbp - 0x18]
    r12 = v6715;

    // 0x180b8f6d6: sub r12, qword ptr [rbp - 0x90]
    r12 = v9048;

    // 0x180b8f6dd: mov r8, qword ptr [rbp - 0x58]
    r8 = v7361;

    // 0x180b8f6e1: imul r8, r12
    r8 = t123;

    // 0x180b8f6ea: mov r15, qword ptr [rbp - 0x28]
    r15 = v6689;

    // 0x180b8f6ee: mov ecx, r15d
    rcx = t124;

    // 0x180b8f6f1: and ecx, eax
    rcx = t125;

    // 0x180b8f6f3: add ecx, ecx
    rcx = t126;

    // 0x180b8f6f5: lea edx, [r15 + rax]
    rdx = t127;

    // 0x180b8f6ff: and edx, r9d
    rdx = t128;

    // 0x180b8f702: neg ecx
    rcx = t129;

    // 0x180b8f704: add ecx, r15d
    rcx = t130;

    // 0x180b8f707: add ecx, 0x715064
    rcx = t131;

    // 0x180b8f70d: and ecx, r9d
    rcx = t132;

    // 0x180b8f710: mov r11, r15
    r11 = v9066;

    // 0x180b8f713: shr r11, 0x18
    r11 = t133;

    // 0x180b8f717: mov rsi, r15
    rsi = v9066;

    // 0x180b8f71a: shr rsi, 0x17
    rsi = t134;

    // 0x180b8f71e: and esi, 0xfff1da8a
    rsi = t135;

    // 0x180b8f729: setb r13b
    r13 = t136;

    // 0x180b8f731: seta dil
    rdi = t137;

    // 0x180b8f735: add r11d, r13d
    r11 = t138;

    // 0x180b8f73d: lea r10d, [r11 + rax]
    r10 = t139;

    // 0x180b8f741: mov edx, r10d
    rdx = t139;

    // 0x180b8f744: sub r10d, esi
    r10 = t140;

    // 0x180b8f747: sub r10d, edi
    r10 = t141;

    // 0x180b8f74a: mov ebx, r10d
    rbx = t141;

    // 0x180b8f74d: shl r10, 0x18
    r10 = t142;

    // 0x180b8f751: or rcx, r10
    rcx = t143;

    // 0x180b8f754: and edx, r9d
    rdx = t144;

    // 0x180b8f757: and ebx, r9d
    rbx = t145;

    // 0x180b8f75a: mov r10, r15
    r10 = v9066;

    // 0x180b8f75d: shr r10, 0x30
    r10 = t146;

    // 0x180b8f761: shr r15, 0x2f
    r15 = t147;

    // 0x180b8f765: and r15d, 0x18a58
    r15 = t148;

    // 0x180b8f771: setb r14b
    r14 = t149;

    // 0x180b8f77e: sete al
    rax = t150;

    // 0x180b8f781: and eax, r13d
    rax = t151;

    // 0x180b8f784: or eax, r14d
    rax = t152;

    // 0x180b8f787: or esi, edi
    rsi = t153;

    // 0x180b8f789: neg esi
    rsi = t154;

    // 0x180b8f794: sete r11b
    r11 = t155;

    // 0x180b8f798: and r11d, edi
    r11 = t156;

    // 0x180b8f79f: seta sil
    rsi = t157;

    // 0x180b8f7a3: or esi, r11d
    rsi = t158;

    // 0x180b8f7a6: or esi, r15d
    rsi = t159;

    // 0x180b8f7a9: add eax, r10d
    rax = t160;

    // 0x180b8f7ac: sub eax, esi
    rax = t161;

    // 0x180b8f7ae: add eax, 0x452c
    rax = t162;

    // 0x180b8f7b3: shl rax, 0x30
    rax = t163;

    // 0x180b8f7c1: and rcx, rdx
    rcx = t164;

    // 0x180b8f7c4: or rcx, rax
    rcx = t165;

    // 0x180b8f7c7: sub r12, r8
    r12 = t166;

    // 0x180b8f7ca: mov r14, qword ptr [rbp - 0x90]
    r14 = v6810;

    // 0x180b8f7d1: lea rdx, [r8 + r14]
    rdx = v9060;

    // 0x180b8f7d5: sub rcx, rdx
    rcx = t167;

    // 0x180b8f7d8: imul rcx, qword ptr [rbp - 0x60]
    rcx = v9471;

    // 0x180b8f7dd: add rdx, rcx
    rdx = t168;

    // 0x180b8f7e0: mov rdi, rdx
    rdi = v9483;

    // 0x180b8f7e3: sub r12, rcx
    r12 = t169;

    // 0x180b8f7ed: mov r15, qword ptr [rbp - 0x68]
    r15 = v6756;

    // 0x180b8f7f1: or eax, r15d
    rax = t170;

    // 0x180b8f7f4: lea r10d, [r14 + r15]
    r10 = t171;

    // 0x180b8f7f8: mov ecx, r10d
    rcx = t171;

    // 0x180b8f803: add rdi, r12
    rdi = v9491;

    // 0x180b8f80a: mov eax, r15d
    rax = t172;

    // 0x180b8f80d: and eax, r9d
    rax = t173;

    // 0x180b8f810: and ecx, r9d
    rcx = t174;

    // 0x180b8f816: mov r11, r14
    r11 = v9467;

    // 0x180b8f81d: mov rsi, r15
    rsi = v9514;

    // 0x180b8f820: shr rsi, 0x18
    rsi = t175;

    // 0x180b8f824: mov edx, esi
    rdx = t176;

    // 0x180b8f826: and edx, r9d
    rdx = t177;

    // 0x180b8f829: lea ebx, [r11 + rsi]
    rbx = t178;

    // 0x180b8f82d: or esi, r11d
    rsi = t179;

    // 0x180b8f83e: seta dil
    rdi = t180;

    // 0x180b8f842: add ebx, r8d
    rbx = t178;

    // 0x180b8f845: mov r13d, ebx
    r13 = t178;

    // 0x180b8f848: and r13d, r9d
    r13 = t181;

    // 0x180b8f84d: sub ebx, edi
    rbx = t182;

    // 0x180b8f84f: and r9d, ebx
    r9 = t183;

    // 0x180b8f852: shl rbx, 0x18
    rbx = t184;

    // 0x180b8f856: or r10, rbx
    r10 = v9703;

    // 0x180b8f85d: mov rbx, r15
    rbx = v9514;

    // 0x180b8f860: shr rbx, 0x30
    rbx = t185;

    // 0x180b8f867: or ecx, ebx
    rcx = t186;

    // 0x180b8f88a: seta al
    rax = t187;

    // 0x180b8f88d: add esi, edi
    rsi = t188;

    // 0x180b8f88f: neg esi
    rsi = t189;

    // 0x180b8f89a: sete r8b
    r8 = t190;

    // 0x180b8f89e: and r8d, edi
    r8 = t191;

    // 0x180b8f8a1: or r8d, eax
    r8 = t192;

    // 0x180b8f8a4: add r8d, ecx
    r8 = t193;

    // 0x180b8f8a7: add r14d, ebx
    r14 = t194;

    // 0x180b8f8aa: add r14d, edx
    r14 = t194;

    // 0x180b8f8ad: sub r14d, r8d
    r14 = t195;

    // 0x180b8f8ba: and r10, rcx
    r10 = t196;

    // 0x180b8f8bd: shl r14, 0x30
    r14 = t197;

    // 0x180b8f8c1: or r10, r14
    r10 = t198;

    // 0x180b8f8c4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9493;

    // 0x180b8f8c8: sub rdx, r12
    rdx = v9923;

    // 0x180b8f8cb: mov rax, qword ptr [rbp - 8]
    rax = v8516;

    // 0x180b8f8cf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8867;

    // 0x180b8f8d3: or rcx, rax
    rcx = v9933;

    // 0x180b8f8da: mov rax, qword ptr [rbp - 0x98]
    rax = v6479;

    // 0x180b8f8e1: or rax, rcx
    rax = v9937;

    // 0x180b8f8e4: or rax, qword ptr [rbp - 0x70]
    rax = v8987;

    // 0x180b8f8e8: sub r15, r10
    r15 = t199;

    // 0x180b8f8eb: imul r15, rax
    r15 = t200;

    // 0x180b8f8ef: add r15, r10
    r15 = t201;

    // 0x180b8f8f6: mov rax, qword ptr [rbp - 0x28]
    rax = v9541;

    // 0x180b8f8fa: sub r10, rax
    r10 = t202;

    // 0x180b8f8fd: mov r12, qword ptr [rbp - 0x50]
    r12 = v8036;

    // 0x180b8f901: imul r10, r12
    r10 = v10004;

    // 0x180b8f905: add rax, r10
    rax = t203;

    // 0x180b8f908: mov rcx, rax
    rcx = v10018;

    // 0x180b8f90b: mov rax, rdx
    rax = v9925;

    // 0x180b8f90e: sub rax, r10
    rax = t204;

    // 0x180b8f911: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9007;

    // 0x180b8f918: imul rax, rbx
    rax = t205;

    // 0x180b8f91c: add rax, rcx
    rax = t206;

    // 0x180b8f92d: mov r9, qword ptr [rbp - 0x30]
    r9 = v6938;

    // 0x180b8f934: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6728;

    // 0x180b8f93b: sub rdx, rcx
    rdx = t207;

    // 0x180b8f948: add rax, rdx
    rax = t208;

    // 0x180b8f94b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7361;

    // 0x180b8f94f: imul rdx, rax
    rdx = t209;

    // 0x180b8f960: add rcx, rdx
    rcx = t210;

    // 0x180b8f963: sub rsi, rcx
    rsi = t211;

    // 0x180b8f970: add rdi, rsi
    rdi = t212;

    // 0x180b8f973: imul rdi, qword ptr [rbp - 0x60]
    rdi = v10127;

    // 0x180b8f978: add rdx, rdi
    rdx = t213;

    // 0x180b8f97b: sub rax, rdx
    rax = t214;

    // 0x180b8f97e: mov r14, qword ptr [rbp - 0x20]
    r14 = v7739;

    // 0x180b8f982: mov rdx, r14
    rdx = v10155;

    // 0x180b8f996: sub rsi, rcx
    rsi = t215;

    // 0x180b8f999: sub rsi, rdi
    rsi = t216;

    // 0x180b8f99c: sub rsi, rdx
    rsi = v10180;

    // 0x180b8f9a9: add r8, rsi
    r8 = t217;

    // 0x180b8f9ac: add rdi, rcx
    rdi = t218;

    // 0x180b8f9af: sub rax, rdx
    rax = v10147;

    // 0x180b8f9b2: add rdi, rdx
    rdi = v10206;

    // 0x180b8f9b5: imul r8, r12
    r8 = v10198;

    // 0x180b8f9b9: sub rax, r8
    rax = t219;

    // 0x180b8f9bc: add rdi, r8
    rdi = t220;

    // 0x180b8f9c9: add r10, rdi
    r10 = t221;

    // 0x180b8f9cc: imul rax, rbx
    rax = t222;

    // 0x180b8f9d0: add r10, rax
    r10 = t223;

    // 0x180b8f9e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6769;

    // 0x180b8f9ed: mov rsi, rdx
    rsi = v10298;

    // 0x180b8f9f0: shr rsi, cl
    rsi = t224;

    // 0x180b8f9f3: mov r11, qword ptr [rbp - 0x108]
    r11 = v6743;

    // 0x180b8f9fa: sub r11, rsi
    r11 = t225;

    // 0x180b8f9fd: mov rdi, r11
    rdi = v10311;

    // 0x180b8fa00: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8905;

    // 0x180b8fa15: mov r13, qword ptr [rbp - 0x110]
    r13 = v6795;

    // 0x180b8fa1c: imul r9, r13
    r9 = t226;

    // 0x180b8fa20: mov r8d, r9d
    r8 = t227;

    // 0x180b8fa23: sub r8, rsi
    r8 = t228;

    // 0x180b8fa26: sub r8, rdi
    r8 = v10338;

    // 0x180b8fa29: sub r11, rdi
    r11 = v10311;

    // 0x180b8fa2c: add rdi, rsi
    rdi = v10302;

    // 0x180b8fa2f: mov rcx, r12
    rcx = v10012;

    // 0x180b8fa32: imul r8, r12
    r8 = v10346;

    // 0x180b8fa36: add rdi, r8
    rdi = t229;

    // 0x180b8fa39: sub r11, r8
    r11 = t230;

    // 0x180b8fa3c: imul r11, rbx
    r11 = t231;

    // 0x180b8fa40: add r11, rdi
    r11 = t232;

    // 0x180b8fa43: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6394;

    // 0x180b8fa4a: or r8, r12
    r8 = v10012;

    // 0x180b8fa4d: or r8, qword ptr [rbp - 0x10]
    r8 = v10406;

    // 0x180b8fa51: or r8, r14
    r8 = v10413;

    // 0x180b8fa54: or r8, qword ptr [rbp - 0x70]
    r8 = t233;

    // 0x180b8fa58: sub rdx, rsi
    rdx = t234;

    // 0x180b8fa5b: imul r8, rdx
    r8 = t235;

    // 0x180b8fa5f: add r8, rsi
    r8 = t236;

    // 0x180b8fa62: mov rdx, r8
    rdx = v10446;

    // 0x180b8fa65: mov r8, qword ptr [rbp - 0x40]
    r8 = v6782;

    // 0x180b8fa69: mov rsi, r8
    rsi = v10456;

    // 0x180b8fa80: add rax, r15
    rax = v10274;

    // 0x180b8fa83: mov r12, r15
    r12 = v10478;

    // 0x180b8fa86: mov r15, qword ptr [rbp - 0x100]
    r15 = v6898;

    // 0x180b8fa93: sub rsi, r12
    rsi = v10470;

    // 0x180b8fa96: imul r15, rcx
    r15 = v10502;

    // 0x180b8fab1: add rdi, rsi
    rdi = v10530;

    // 0x180b8fab4: mov r15, qword ptr [rbp - 0x78]
    r15 = v8625;

    // 0x180b8fab8: or r15, qword ptr [rbp - 8]
    r15 = v8516;

    // 0x180b8fabc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6479;

    // 0x180b8fac3: mov rax, qword ptr [rbp - 0xc8]
    rax = v8854;

    // 0x180b8facd: mov r14, qword ptr [rbp - 0xd0]
    r14 = v8148;

    // 0x180b8fad4: or r14, qword ptr [rbp - 0xe0]
    r14 = t237;

    // 0x180b8fadb: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6327;

    // 0x180b8fae2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8786;

    // 0x180b8faea: mov r14, qword ptr [rbp - 0x48]
    r14 = v9029;

    // 0x180b8faf3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10044;

    // 0x180b8fb0c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9983;

    // 0x180b8fb28: setne dl
    rdx = t238;

    // 0x180b8fb2b: or dl, sil
    rdx = t238;

    // 0x180b8fb2e: and dl, al
    rdx = t239;

    // 0x180b8fb3a: imul rsi, r13
    rsi = t240;

    // 0x180b8fb3e: movzx edx, dl
    rdx = t241;

    // 0x180b8fb41: or rdx, r15
    rdx = v10711;

    // 0x180b8fb44: imul rsi, rdx
    rsi = t242;

    // 0x180b8fb48: add rsi, r9
    rsi = t243;

    // 0x180b8fb5d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6651;

    // 0x180b8fb6e: mov rax, qword ptr [rbp - 0x20]
    rax = v7739;

    // 0x180b8fb80: sub rdx, rcx
    rdx = v10769;

    // 0x180b8fb83: mov r14, qword ptr [rbp - 0x88]
    r14 = v8175;

    // 0x180b8fb8a: imul rdx, r14
    rdx = t244;

    // 0x180b8fb8e: mov rdi, r8
    rdi = v10456;

    // 0x180b8fb9b: mov r11, r8
    r11 = v10456;

    // 0x180b8fbb0: mov r9, r8
    r9 = v10837;

    // 0x180b8fbb7: or rsi, r9
    rsi = v10847;

    // 0x180b8fbc5: setne bl
    rbx = t245;

    // 0x180b8fbed: or r8, rsi
    r8 = v10920;

    // 0x180b8fbf0: sub r8, rcx
    r8 = v10927;

    // 0x180b8fbf3: sub r8, rdx
    r8 = t246;

    // 0x180b8fc00: add rsi, r8
    rsi = t247;

    // 0x180b8fc03: add rdx, rcx
    rdx = v10781;

    // 0x180b8fc10: add rcx, rdx
    rcx = t248;

    // 0x180b8fc17: add rcx, rsi
    rcx = v10970;

    // 0x180b8fc22: mov r9, qword ptr [rbp - 0x118]
    r9 = v7246;

    // 0x180b8fc29: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8246;

    // 0x180b8fc30: sub rcx, r9
    rcx = t249;

    // 0x180b8fc3d: add rdx, rcx
    rdx = t250;

    // 0x180b8fc40: imul rdx, r14
    rdx = t251;

    // 0x180b8fc4e: mov r11, qword ptr [rbp - 0x58]
    r11 = v7361;

    // 0x180b8fc52: imul rcx, r11
    rcx = t252;

    // 0x180b8fc56: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6524;

    // 0x180b8fc5d: add rcx, rsi
    rcx = t253;

    // 0x180b8fc60: sub rsi, r9
    rsi = t254;

    // 0x180b8fc63: mov rdi, rsi
    rdi = v11045;

    // 0x180b8fc66: sub rdi, rdx
    rdi = t255;

    // 0x180b8fc73: add r8, rdi
    r8 = t256;

    // 0x180b8fc7b: add rsi, qword ptr [rbp - 0xd8]
    rsi = t257;

    // 0x180b8fc82: sub rsi, rdx
    rsi = t258;

    // 0x180b8fc85: sub rsi, r8
    rsi = v11085;

    // 0x180b8fc92: add rdi, rsi
    rdi = t259;

    // 0x180b8fc9a: mov rsi, r9
    rsi = v11001;

    // 0x180b8fc9d: add rsi, r10
    rsi = t260;

    // 0x180b8fca0: add rsi, rdx
    rsi = t261;

    // 0x180b8fca3: add rsi, r8
    rsi = v11125;

    // 0x180b8fcb0: add rdx, rsi
    rdx = t262;

    // 0x180b8fcb3: add rdx, rdi
    rdx = v11143;

    // 0x180b8fcc8: imul rdx, r11
    rdx = t263;

    // 0x180b8fcd6: add rsi, rdx
    rsi = t264;

    // 0x180b8fcd9: imul rsi, qword ptr [rbp - 0x60]
    rsi = v11178;

    // 0x180b8fcde: sub rdx, rsi
    rdx = t265;

    // 0x180b8fceb: add rdi, rdx
    rdi = t266;

    // 0x180b8fcf2: sub rdx, rdi
    rdx = v11190;

    // 0x180b8fcff: add r8, rdx
    r8 = t267;

    // 0x180b8fd02: imul r8, qword ptr [rbp - 0x50]
    r8 = v11222;

    // 0x180b8fd07: sub rdx, r8
    rdx = t268;

    // 0x180b8fd14: add r9, rdx
    r9 = t269;

    // 0x180b8fd17: imul r9, r14
    r9 = t270;

    // 0x180b8fd1b: sub rdx, r9
    rdx = t271;

    // 0x180b8fd28: add r10, rdx
    r10 = t272;

    // 0x180b8fd2f: add rcx, rsi
    rcx = t273;

    // 0x180b8fd32: add rcx, rdi
    rcx = v11278;

    // 0x180b8fd35: add rcx, r8
    rcx = t274;

    // 0x180b8fd38: add rcx, r9
    rcx = t275;

    // 0x180b8fd3b: add rcx, r10
    rcx = v11302;

    // 0x180b8fd48: add rax, rcx
    rax = t276;

    // 0x180b8fd4b: add rax, qword ptr [rbp - 0x80]
    rax = t277;

    // 0x180b8fd56: pop rbp
    rbp = v6337;

    // 0x1803dca74: mov rsp, r12
    rsp = v10589;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10604;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10617;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10264;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10396;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10652;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10454;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10552;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10724;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v11368;

    // 0x1801ddae2: mov r14, rdx
    r14 = v11378;

    // 0x1801ddae5: mov rax, rcx
    rax = v11376;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t278;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v6898;

    // 0x1801ddb01: imul r8, rdx
    r8 = t279;

    // 0x1801ddb05: mov rdi, r8
    rdi = v11556;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t280;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v11556;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t281;

    // 0x1801ddb13: shr rdi, cl
    rdi = t282;

    // 0x1801ddb16: xor rdi, r8
    rdi = t283;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t284;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t285;

    // 0x1801ddb24: or rsi, rax
    rsi = v11548;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t286;

    // 0x1801ddb42: imul rax, rdi
    rax = t287;

    // 0x1801ddb50: xor rcx, r15
    rcx = t288;

    // 0x1801ddb53: xor rcx, rax
    rcx = t289;

    // 0x1801ddb60: imul rax, rdi
    rax = t290;

    // 0x1801ddb6b: sub r8, rax
    r8 = t291;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v11631;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t299;
    *(uint8_t*)0x7fff001fee7e = t300;
    *(uint8_t*)0x7fff001fee7d = t301;
    *(uint8_t*)0x7fff001fee7c = t302;
    *(uint8_t*)0x7fff001fee7b = t303;
    *(uint8_t*)0x7fff001fee7a = t304;
    *(uint8_t*)0x7fff001fee79 = t305;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t313;
    *(uint8_t*)0x7fff001feebe = t314;
    *(uint8_t*)0x7fff001feebd = t315;
    *(uint8_t*)0x7fff001feebc = t316;
    *(uint8_t*)0x7fff001feebb = t317;
    *(uint8_t*)0x7fff001feeba = t318;
    *(uint8_t*)0x7fff001feeb9 = t319;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t320;
    *(uint8_t*)0x7fff001feec6 = t321;
    *(uint8_t*)0x7fff001feec5 = t322;
    *(uint8_t*)0x7fff001feec4 = t323;
    *(uint8_t*)0x7fff001feec3 = t324;
    *(uint8_t*)0x7fff001feec2 = t325;
    *(uint8_t*)0x7fff001feec1 = t326;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t327;
    *(uint8_t*)0x7fff001feee6 = t328;
    *(uint8_t*)0x7fff001feee5 = t329;
    *(uint8_t*)0x7fff001feee4 = t330;
    *(uint8_t*)0x7fff001feee3 = t331;
    *(uint8_t*)0x7fff001feee2 = t332;
    *(uint8_t*)0x7fff001feee1 = t333;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t334;
    *(uint8_t*)0x7fff001feefe = t335;
    *(uint8_t*)0x7fff001feefd = t336;
    *(uint8_t*)0x7fff001feefc = t337;
    *(uint8_t*)0x7fff001feefb = t338;
    *(uint8_t*)0x7fff001feefa = t339;
    *(uint8_t*)0x7fff001feef9 = t340;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t341;
    *(uint8_t*)0x7fff001fef0e = t342;
    *(uint8_t*)0x7fff001fef0d = t343;
    *(uint8_t*)0x7fff001fef0c = t344;
    *(uint8_t*)0x7fff001fef0b = t345;
    *(uint8_t*)0x7fff001fef0a = t346;
    *(uint8_t*)0x7fff001fef09 = t347;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t348;
    *(uint8_t*)0x7fff001fef36 = t349;
    *(uint8_t*)0x7fff001fef35 = t350;
    *(uint8_t*)0x7fff001fef34 = t351;
    *(uint8_t*)0x7fff001fef33 = t352;
    *(uint8_t*)0x7fff001fef32 = t353;
    *(uint8_t*)0x7fff001fef31 = t354;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t362;
    *(uint8_t*)0x7fff001fef7e = t363;
    *(uint8_t*)0x7fff001fef7d = t364;
    *(uint8_t*)0x7fff001fef7c = t365;
    *(uint8_t*)0x7fff001fef7b = t366;
    *(uint8_t*)0x7fff001fef7a = t367;
    *(uint8_t*)0x7fff001fef79 = t368;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t369;
    *(uint8_t*)0x7fff001fefbe = t370;
    *(uint8_t*)0x7fff001fefbd = t371;
    *(uint8_t*)0x7fff001fefbc = t372;
    *(uint8_t*)0x7fff001fefbb = t373;
    *(uint8_t*)0x7fff001fefba = t374;
    *(uint8_t*)0x7fff001fefb9 = t375;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c80d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e920b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e921c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bcd406: push rbp
    *(uint8_t*)0x7fff001fee37 = t369;
    *(uint8_t*)0x7fff001fee36 = t370;
    *(uint8_t*)0x7fff001fee35 = t371;
    *(uint8_t*)0x7fff001fee34 = t372;
    *(uint8_t*)0x7fff001fee33 = t373;
    *(uint8_t*)0x7fff001fee32 = t374;
    *(uint8_t*)0x7fff001fee31 = t375;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bcd425: cmp r11, rax
    *(bytes<0>*)<sym> = 0xecd24d8cbd01560c;

    // 0x180bcd42e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2811;

    // 0x180bcd452: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2850;

    // 0x180bcd45a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180bcd474: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2920;

    // 0x180bcd478: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcd589: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcd597: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3270;

    // 0x180bcd5bc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3311;

    // 0x180bcd5ce: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2a1833fdd2e4cb7b;

    // 0x180bcd5e1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2a1833fdd2e4cb7c;

    // 0x180bcd5ea: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3365;

    // 0x180bcd685: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3478;

    // 0x180bcd6d8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd6e85f8edd55f32;

    // 0x180bcd6e8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3666;

    // 0x180bcd6f6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf6b3124a869d606e;

    // 0x180bcd73c: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x180bcd794: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3805;

    // 0x180bcd7f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x16895cec8d0160fa;

    // 0x180bcd807: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4006;

    // 0x180bcd8a2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4122;

    // 0x180bcd905: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x98df34087c0d59a9;

    // 0x180bcd919: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4327;

    // 0x180bcd967: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t376;
    *(uint8_t*)0x7fff001fedae = t377;
    *(uint8_t*)0x7fff001fedad = t378;
    *(uint8_t*)0x7fff001fedac = t379;
    *(uint8_t*)0x7fff001fedab = t380;
    *(uint8_t*)0x7fff001fedaa = t381;
    *(uint8_t*)0x7fff001feda9 = t382;
    *(uint64_t*)0x7fff001feda8 = v4422;

    // 0x180bcd971: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4437;

    // 0x180bcd979: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4450;

    // 0x180bcd983: mov dword ptr [rbp - 0x24], eax
    *(uint32_t*)0x7fff001fee0c = 0x400;

    // 0x180bcd991: mov qword ptr [r8 + rbx], rax
    *(uint64_t*)0x7fff001fed90 = v4474;

    // 0x180bcd9d4: mov qword ptr [rdx + rbx], rsi
    *(uint64_t*)0x7fff001fed90 = v4544;

    // 0x180bcd9e7: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda01: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda5a: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fed90 = v4714;

    // 0x180bcda67: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcda7f: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdac8: cmp edx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdade: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bcdb25: mov qword ptr [rax + rbx], rsi
    *(uint64_t*)0x7fff001fed90 = v5029;

    // 0x180bcdb38: mov dword ptr [rcx + rbx], edx
    *(uint32_t*)0x7fff001fed90 = 0xb17c3bd1;

    // 0x180bcdc5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x73c51e1229d31075;

    // 0x180bcdc6d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5413;

    // 0x180bcdc78: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5435;

    // 0x180bcde38: mov qword ptr [r9], r13
    *(uint64_t*)0x7fff001fee40 = v5949;

    // 0x180bcde42: mov qword ptr [r9 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t383;
    *(uint8_t*)0x7fff001fefbe = t384;
    *(uint8_t*)0x7fff001fefbd = t385;
    *(uint8_t*)0x7fff001fefbc = t386;
    *(uint8_t*)0x7fff001fefbb = t387;
    *(uint8_t*)0x7fff001fefba = t388;
    *(uint8_t*)0x7fff001fefb9 = t389;
    *(uint64_t*)0x7fff001fefb8 = v5970;

    // 0x180bcde9a: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6083;

    // 0x180bcdea1: mov qword ptr [r9 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v5549;

    // 0x180b8ee1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v6337;

    // 0x180b8ee52: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x74117de13b9fb051;

    // 0x180b8ee59: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6394;

    // 0x180b8ee6d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x74117de13b9fb052;

    // 0x180b8eea5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa76e1b841fe0961;

    // 0x180b8eeaf: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6479;

    // 0x180b8eec2: cmp r15, r10
    *(bytes<0>*)<sym> = 0xa76e1b841fe0962;

    // 0x180b8eec8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6511;

    // 0x180b8eed1: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v6524;

    // 0x180b8ef0e: cmp r15, r11
    *(bytes<0>*)<sym> = 0xef45b00b72a24484;

    // 0x180b8ef27: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xae;
    *(uint8_t*)0x7fff001fed8e = 0x8e;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xe3;
    *(uint8_t*)0x7fff001fed8b = 0x5b;
    *(uint8_t*)0x7fff001fed8a = 0x8e;
    *(uint8_t*)0x7fff001fed89 = 0x11;
    *(uint64_t*)0x7fff001fed88 = v6651;

    // 0x180b8ef35: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6609;

    // 0x180b8ef41: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t397;
    *(uint8_t*)0x7fff001fee0e = t398;
    *(uint8_t*)0x7fff001fee0d = t399;
    *(uint8_t*)0x7fff001fee0c = t400;
    *(uint8_t*)0x7fff001fee0b = t401;
    *(uint8_t*)0x7fff001fee0a = t402;
    *(uint8_t*)0x7fff001fee09 = t403;
    *(uint64_t*)0x7fff001fee08 = v6689;

    // 0x180b8ef4a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t404;
    *(uint8_t*)0x7fff001fedee = t405;
    *(uint8_t*)0x7fff001feded = t406;
    *(uint8_t*)0x7fff001fedec = t407;
    *(uint8_t*)0x7fff001fedeb = t408;
    *(uint8_t*)0x7fff001fedea = t409;
    *(uint8_t*)0x7fff001fede9 = t410;
    *(uint64_t*)0x7fff001fede8 = v6702;

    // 0x180b8ef53: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t411;
    *(uint8_t*)0x7fff001fee1e = t412;
    *(uint8_t*)0x7fff001fee1d = t413;
    *(uint8_t*)0x7fff001fee1c = t414;
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint64_t*)0x7fff001fee18 = v6715;

    // 0x180b8ef5f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t418;
    *(uint8_t*)0x7fff001fed3e = t419;
    *(uint8_t*)0x7fff001fed3d = t420;
    *(uint8_t*)0x7fff001fed3c = t421;
    *(uint8_t*)0x7fff001fed3b = t422;
    *(uint8_t*)0x7fff001fed3a = t423;
    *(uint8_t*)0x7fff001fed39 = t424;
    *(uint64_t*)0x7fff001fed38 = v6728;

    // 0x180b8ef76: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t425;
    *(uint8_t*)0x7fff001fed2e = t426;
    *(uint8_t*)0x7fff001fed2d = t427;
    *(uint8_t*)0x7fff001fed2c = t428;
    *(uint8_t*)0x7fff001fed2b = t429;
    *(uint8_t*)0x7fff001fed2a = t430;
    *(uint8_t*)0x7fff001fed29 = t431;
    *(uint64_t*)0x7fff001fed28 = v6743;

    // 0x180b8ef85: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t432;
    *(uint8_t*)0x7fff001fedce = t433;
    *(uint8_t*)0x7fff001fedcd = t434;
    *(uint8_t*)0x7fff001fedcc = t435;
    *(uint8_t*)0x7fff001fedcb = t436;
    *(uint8_t*)0x7fff001fedca = t437;
    *(uint8_t*)0x7fff001fedc9 = t438;
    *(uint64_t*)0x7fff001fedc8 = v6756;

    // 0x180b8ef91: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t439;
    *(uint8_t*)0x7fff001fedfe = t440;
    *(uint8_t*)0x7fff001fedfd = t441;
    *(uint8_t*)0x7fff001fedfc = t442;
    *(uint8_t*)0x7fff001fedfb = t443;
    *(uint8_t*)0x7fff001fedfa = t444;
    *(uint8_t*)0x7fff001fedf9 = t445;
    *(uint64_t*)0x7fff001fedf8 = v6769;

    // 0x180b8ef9d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6782;

    // 0x180b8efa9: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t446;
    *(uint8_t*)0x7fff001fed26 = t447;
    *(uint8_t*)0x7fff001fed25 = t448;
    *(uint8_t*)0x7fff001fed24 = t449;
    *(uint8_t*)0x7fff001fed23 = t450;
    *(uint8_t*)0x7fff001fed22 = t451;
    *(uint8_t*)0x7fff001fed21 = t452;
    *(uint64_t*)0x7fff001fed20 = v6795;

    // 0x180b8efbe: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6810;

    // 0x180b8f001: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6898;

    // 0x180b8f012: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6898;

    // 0x180b8f116: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xc2;
    *(uint8_t*)0x7fff001fee06 = 0x29;
    *(uint8_t*)0x7fff001fee05 = 0x95;
    *(uint8_t*)0x7fff001fee04 = 0x9;
    *(uint8_t*)0x7fff001fee03 = 0xe3;
    *(uint8_t*)0x7fff001fee02 = 0xd1;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v6938;

    // 0x180b8f128: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t453;
    *(uint8_t*)0x7fff001fed1e = t454;
    *(uint8_t*)0x7fff001fed1d = t455;
    *(uint8_t*)0x7fff001fed1c = t456;
    *(uint8_t*)0x7fff001fed1b = t457;
    *(uint8_t*)0x7fff001fed1a = t458;
    *(uint8_t*)0x7fff001fed19 = t459;
    *(uint64_t*)0x7fff001fed18 = v7246;

    // 0x180b8f17b: cmp r11, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x180b8f186: and edx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x180b8f188: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t462;
    *(uint8_t*)0x7fff001fedde = t463;
    *(uint8_t*)0x7fff001feddd = t464;
    *(uint8_t*)0x7fff001feddc = t465;
    *(uint8_t*)0x7fff001feddb = t466;
    *(uint8_t*)0x7fff001fedda = t467;
    *(uint8_t*)0x7fff001fedd9 = t468;
    *(uint64_t*)0x7fff001fedd8 = v7361;

    // 0x180b8f23d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7572;

    // 0x180b8f29a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x22f94fbbd01bba46;

    // 0x180b8f2c8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7739;

    // 0x180b8f2d6: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x56;
    *(uint8_t*)0x7fff001fed46 = 0xec;
    *(uint8_t*)0x7fff001fed45 = 0xe7;
    *(uint8_t*)0x7fff001fed44 = 0x26;
    *(uint8_t*)0x7fff001fed43 = 0x2f;
    *(uint8_t*)0x7fff001fed42 = 0xc1;
    *(uint8_t*)0x7fff001fed41 = 0xf7;
    *(uint64_t*)0x7fff001fed40 = v7768;

    // 0x180b8f3be: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8036;

    // 0x180b8f3c9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t469;
    *(uint8_t*)0x7fff001fed56 = t470;
    *(uint8_t*)0x7fff001fed55 = t471;
    *(uint8_t*)0x7fff001fed54 = t472;
    *(uint8_t*)0x7fff001fed53 = t473;
    *(uint8_t*)0x7fff001fed52 = t474;
    *(uint8_t*)0x7fff001fed51 = t475;
    *(uint64_t*)0x7fff001fed50 = v8053;

    // 0x180b8f405: mov byte ptr [rcx + rbx], r13b
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x180b8f423: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t476;
    *(uint8_t*)0x7fff001fed66 = t477;
    *(uint8_t*)0x7fff001fed65 = t478;
    *(uint8_t*)0x7fff001fed64 = t479;
    *(uint8_t*)0x7fff001fed63 = t480;
    *(uint8_t*)0x7fff001fed62 = t481;
    *(uint8_t*)0x7fff001fed61 = t482;
    *(uint64_t*)0x7fff001fed60 = v8148;

    // 0x180b8f432: movzx eax, al
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x180b8f435: and ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x180b8f43a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t486;
    *(uint8_t*)0x7fff001fedae = t487;
    *(uint8_t*)0x7fff001fedad = t488;
    *(uint8_t*)0x7fff001fedac = t489;
    *(uint8_t*)0x7fff001fedab = t490;
    *(uint8_t*)0x7fff001fedaa = t491;
    *(uint8_t*)0x7fff001feda9 = t492;
    *(uint64_t*)0x7fff001feda8 = v8175;

    // 0x180b8f470: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t493;
    *(uint8_t*)0x7fff001fed4e = t494;
    *(uint8_t*)0x7fff001fed4d = t495;
    *(uint8_t*)0x7fff001fed4c = t496;
    *(uint8_t*)0x7fff001fed4b = t497;
    *(uint8_t*)0x7fff001fed4a = t498;
    *(uint8_t*)0x7fff001fed49 = t499;
    *(uint64_t*)0x7fff001fed48 = v8246;

    // 0x180b8f55f: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8516;

    // 0x180b8f5ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5a19f097dda018c4;

    // 0x180b8f5f0: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x60;
    *(uint8_t*)0x7fff001fed5e = 0xe1;
    *(uint8_t*)0x7fff001fed5d = 0x91;
    *(uint8_t*)0x7fff001fed5c = 0xeb;
    *(uint8_t*)0x7fff001fed5b = 0xef;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0x6e;
    *(uint64_t*)0x7fff001fed58 = v8683;

    // 0x180b8f62a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8625;

    // 0x180b8f635: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t500;
    *(uint8_t*)0x7fff001fedb6 = t501;
    *(uint8_t*)0x7fff001fedb5 = t502;
    *(uint8_t*)0x7fff001fedb4 = t503;
    *(uint8_t*)0x7fff001fedb3 = t504;
    *(uint8_t*)0x7fff001fedb2 = t505;
    *(uint8_t*)0x7fff001fedb1 = t506;
    *(uint64_t*)0x7fff001fedb0 = v8786;

    // 0x180b8f64a: mov ecx, esi
    *(bytes<0>*)<sym> = t507;

    // 0x180b8f64c: and ecx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x180b8f65d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8854;

    // 0x180b8f667: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8867;

    // 0x180b8f66b: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v6327;

    // 0x180b8f680: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8905;

    // 0x180b8f6b5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t509;
    *(uint8_t*)0x7fff001fedc6 = t510;
    *(uint8_t*)0x7fff001fedc5 = t511;
    *(uint8_t*)0x7fff001fedc4 = t512;
    *(uint8_t*)0x7fff001fedc3 = t490;
    *(uint8_t*)0x7fff001fedc2 = t491;
    *(uint8_t*)0x7fff001fedc1 = t492;
    *(uint64_t*)0x7fff001fedc0 = v8987;

    // 0x180b8f6c0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t513;
    *(uint8_t*)0x7fff001fed86 = t514;
    *(uint8_t*)0x7fff001fed85 = t515;
    *(uint8_t*)0x7fff001fed84 = t516;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
    *(uint64_t*)0x7fff001fed80 = v9007;

    // 0x180b8f6ce: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t517;
    *(uint8_t*)0x7fff001fedee = t518;
    *(uint8_t*)0x7fff001feded = t519;
    *(uint8_t*)0x7fff001fedec = t520;
    *(uint8_t*)0x7fff001fedeb = t521;
    *(uint8_t*)0x7fff001fedea = t522;
    *(uint8_t*)0x7fff001fede9 = t523;
    *(uint64_t*)0x7fff001fede8 = v9029;

    // 0x180b8f6ee: mov ecx, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x180b8f6f1: and ecx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x180b8f6f3: add ecx, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x180b8f6f5: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t527;

    // 0x180b8f6ff: and edx, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x180b8f702: neg ecx
    *(bytes<0>*)<sym> = t529;

    // 0x180b8f704: add ecx, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x180b8f707: add ecx, 0x715064
    *(bytes<0>*)<sym> = t531;

    // 0x180b8f70d: and ecx, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x180b8f71e: and esi, 0xfff1da8a
    *(bytes<0>*)<sym> = t533;

    // 0x180b8f727: cmp edx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x180b8f72f: cmp ecx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x180b8f735: add r11d, r13d
    *(bytes<0>*)<sym> = t536;

    // 0x180b8f73d: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t537;

    // 0x180b8f744: sub r10d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x180b8f747: sub r10d, edi
    *(bytes<0>*)<sym> = t539;

    // 0x180b8f754: and edx, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x180b8f757: and ebx, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x180b8f765: and r15d, 0x18a58
    *(bytes<0>*)<sym> = t542;

    // 0x180b8f76f: cmp edx, eax
    *(bytes<0>*)<sym> = t543;

    // 0x180b8f777: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t544;

    // 0x180b8f781: and eax, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x180b8f784: or eax, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x180b8f787: or esi, edi
    *(bytes<0>*)<sym> = t547;

    // 0x180b8f789: neg esi
    *(bytes<0>*)<sym> = t548;

    // 0x180b8f78e: test esi, 0xffffff
    *(bytes<0>*)<sym> = t549;

    // 0x180b8f798: and r11d, edi
    *(bytes<0>*)<sym> = t550;

    // 0x180b8f79d: cmp ebx, edx
    *(bytes<0>*)<sym> = t551;

    // 0x180b8f7a3: or esi, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x180b8f7a6: or esi, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x180b8f7a9: add eax, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x180b8f7ac: sub eax, esi
    *(bytes<0>*)<sym> = t555;

    // 0x180b8f7ae: add eax, 0x452c
    *(bytes<0>*)<sym> = t556;

    // 0x180b8f7e6: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t557;
    *(uint8_t*)0x7fff001fee1e = t558;
    *(uint8_t*)0x7fff001fee1d = t559;
    *(uint8_t*)0x7fff001fee1c = t560;
    *(uint8_t*)0x7fff001fee1b = t561;
    *(uint8_t*)0x7fff001fee1a = t562;
    *(uint8_t*)0x7fff001fee19 = t563;
    *(uint64_t*)0x7fff001fee18 = v9493;

    // 0x180b8f7f1: or eax, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x180b8f7f4: lea r10d, [r14 + r15]
    *(bytes<0>*)<sym> = t564;

    // 0x180b8f806: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v9541;

    // 0x180b8f80a: mov eax, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x180b8f80d: and eax, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x180b8f810: and ecx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x180b8f824: mov edx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x180b8f826: and edx, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x180b8f829: lea ebx, [r11 + rsi]
    *(bytes<0>*)<sym> = t574;

    // 0x180b8f82d: or esi, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x180b8f833: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8f83b: cmp r10d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x180b8f848: and r13d, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x180b8f84d: sub ebx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x180b8f84f: and r9d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x180b8f867: or ecx, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x180b8f86b: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8f876: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8f887: cmp r9d, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x180b8f88d: add esi, edi
    *(bytes<0>*)<sym> = t582;

    // 0x180b8f88f: neg esi
    *(bytes<0>*)<sym> = t583;

    // 0x180b8f894: test esi, 0xffffff
    *(bytes<0>*)<sym> = t584;

    // 0x180b8f89e: and r8d, edi
    *(bytes<0>*)<sym> = t585;

    // 0x180b8f8a1: or r8d, eax
    *(bytes<0>*)<sym> = t586;

    // 0x180b8f8a4: add r8d, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x180b8f8a7: add r14d, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x180b8f8ad: sub r14d, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x180b8f8d6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9937;

    // 0x180b8f8f2: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t589;
    *(uint8_t*)0x7fff001fedce = t590;
    *(uint8_t*)0x7fff001fedcd = t591;
    *(uint8_t*)0x7fff001fedcc = t592;
    *(uint8_t*)0x7fff001fedcb = t593;
    *(uint8_t*)0x7fff001fedca = t594;
    *(uint8_t*)0x7fff001fedc9 = t595;
    *(uint64_t*)0x7fff001fedc8 = v9983;

    // 0x180b8f91f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t596;
    *(uint8_t*)0x7fff001fee1e = t597;
    *(uint8_t*)0x7fff001fee1d = t598;
    *(uint8_t*)0x7fff001fee1c = t599;
    *(uint8_t*)0x7fff001fee1b = t600;
    *(uint8_t*)0x7fff001fee1a = t601;
    *(uint8_t*)0x7fff001fee19 = t602;
    *(uint64_t*)0x7fff001fee18 = v10044;

    // 0x180b8fa20: mov r8d, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x180b8fae6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t604;
    *(uint8_t*)0x7fff001fee46 = t605;
    *(uint8_t*)0x7fff001fee45 = t606;
    *(uint8_t*)0x7fff001fee44 = t607;
    *(uint8_t*)0x7fff001fee43 = t608;
    *(uint8_t*)0x7fff001fee42 = t609;
    *(uint8_t*)0x7fff001fee41 = t610;
    *(uint64_t*)0x7fff001fee40 = v10591;

    // 0x180b8faee: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t611;
    *(uint8_t*)0x7fff001fee7e = t612;
    *(uint8_t*)0x7fff001fee7d = t613;
    *(uint8_t*)0x7fff001fee7c = t614;
    *(uint8_t*)0x7fff001fee7b = t615;
    *(uint8_t*)0x7fff001fee7a = t616;
    *(uint8_t*)0x7fff001fee79 = t617;
    *(uint64_t*)0x7fff001fee78 = v10604;

    // 0x180b8faf7: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t618;
    *(uint8_t*)0x7fff001feebe = t619;
    *(uint8_t*)0x7fff001feebd = t620;
    *(uint8_t*)0x7fff001feebc = t621;
    *(uint8_t*)0x7fff001feebb = t622;
    *(uint8_t*)0x7fff001feeba = t623;
    *(uint8_t*)0x7fff001feeb9 = t624;
    *(uint64_t*)0x7fff001feeb8 = v10617;

    // 0x180b8fafc: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t625;
    *(uint8_t*)0x7fff001feec6 = t626;
    *(uint8_t*)0x7fff001feec5 = t627;
    *(uint8_t*)0x7fff001feec4 = t628;
    *(uint8_t*)0x7fff001feec3 = t629;
    *(uint8_t*)0x7fff001feec2 = t630;
    *(uint8_t*)0x7fff001feec1 = t631;
    *(uint64_t*)0x7fff001feec0 = v10264;

    // 0x180b8fb04: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t632;
    *(uint8_t*)0x7fff001fef0e = t633;
    *(uint8_t*)0x7fff001fef0d = t634;
    *(uint8_t*)0x7fff001fef0c = t635;
    *(uint8_t*)0x7fff001fef0b = t636;
    *(uint8_t*)0x7fff001fef0a = t637;
    *(uint8_t*)0x7fff001fef09 = t638;
    *(uint64_t*)0x7fff001fef08 = v10396;

    // 0x180b8fb10: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t639;
    *(uint8_t*)0x7fff001fef36 = t640;
    *(uint8_t*)0x7fff001fef35 = t641;
    *(uint8_t*)0x7fff001fef34 = t642;
    *(uint8_t*)0x7fff001fef33 = t643;
    *(uint8_t*)0x7fff001fef32 = t644;
    *(uint8_t*)0x7fff001fef31 = t645;
    *(uint64_t*)0x7fff001fef30 = v10652;

    // 0x180b8fb18: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t646;
    *(uint8_t*)0x7fff001fef66 = t647;
    *(uint8_t*)0x7fff001fef65 = t648;
    *(uint8_t*)0x7fff001fef64 = t649;
    *(uint8_t*)0x7fff001fef63 = t650;
    *(uint8_t*)0x7fff001fef62 = t651;
    *(uint8_t*)0x7fff001fef61 = t652;
    *(uint64_t*)0x7fff001fef60 = v10454;

    // 0x180b8fb20: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10552;

    // 0x180b8fb3e: movzx edx, dl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x180b8fb4b: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t655;
    *(uint8_t*)0x7fff001fefbe = t656;
    *(uint8_t*)0x7fff001fefbd = t657;
    *(uint8_t*)0x7fff001fefbc = t658;
    *(uint8_t*)0x7fff001fefbb = t659;
    *(uint8_t*)0x7fff001fefba = t660;
    *(uint8_t*)0x7fff001fefb9 = t661;
    *(uint64_t*)0x7fff001fefb8 = v10724;

    // 0x180b8fba4: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8fbbe: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8fc1a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v10982;

    // 0x180b8fcb6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t669;
    *(uint8_t*)0x7fff001fefe6 = t670;
    *(uint8_t*)0x7fff001fefe5 = t671;
    *(uint8_t*)0x7fff001fefe4 = t672;
    *(uint8_t*)0x7fff001fefe3 = t673;
    *(uint8_t*)0x7fff001fefe2 = t674;
    *(uint8_t*)0x7fff001fefe1 = t675;
    *(uint64_t*)0x7fff001fefe0 = v11151;

    // 0x1803dca77: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803dca7c;

    // 0x1803dca84: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1803dca89;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t676;
    *(uint8_t*)0x7fff001feff6 = t677;
    *(uint8_t*)0x7fff001feff5 = t678;
    *(uint8_t*)0x7fff001feff4 = t679;
    *(uint8_t*)0x7fff001feff3 = t680;
    *(uint8_t*)0x7fff001feff2 = t681;
    *(uint8_t*)0x7fff001feff1 = t682;
    *(uint64_t*)0x7fff001feff0 = v11384;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t683;
    *(uint8_t*)0x7fff001fefee = t684;
    *(uint8_t*)0x7fff001fefed = t685;
    *(uint8_t*)0x7fff001fefec = t686;
    *(uint8_t*)0x7fff001fefeb = t687;
    *(uint8_t*)0x7fff001fefea = t688;
    *(uint8_t*)0x7fff001fefe9 = t689;
    *(uint64_t*)0x7fff001fefe8 = v11388;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t690;
    *(uint8_t*)0x7fff001fefe6 = t691;
    *(uint8_t*)0x7fff001fefe5 = t692;
    *(uint8_t*)0x7fff001fefe4 = t693;
    *(uint8_t*)0x7fff001fefe3 = t694;
    *(uint8_t*)0x7fff001fefe2 = t695;
    *(uint8_t*)0x7fff001fefe1 = t696;
    *(uint64_t*)0x7fff001fefe0 = v11408;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11398;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t697;
    *(uint8_t*)0x7fff001fefd6 = t698;
    *(uint8_t*)0x7fff001fefd5 = t699;
    *(uint8_t*)0x7fff001fefd4 = t700;
    *(uint8_t*)0x7fff001fefd3 = t701;
    *(uint8_t*)0x7fff001fefd2 = t702;
    *(uint8_t*)0x7fff001fefd1 = t703;
    *(uint64_t*)0x7fff001fefd0 = v11404;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t704;
    *(uint8_t*)0x7fff001fefce = t705;
    *(uint8_t*)0x7fff001fefcd = t706;
    *(uint8_t*)0x7fff001fefcc = t707;
    *(uint8_t*)0x7fff001fefcb = t708;
    *(uint8_t*)0x7fff001fefca = t709;
    *(uint8_t*)0x7fff001fefc9 = t710;
    *(uint64_t*)0x7fff001fefc8 = v11362;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t711;
    *(uint8_t*)0x7fff001fefc6 = t712;
    *(uint8_t*)0x7fff001fefc5 = t713;
    *(uint8_t*)0x7fff001fefc4 = t714;
    *(uint8_t*)0x7fff001fefc3 = t715;
    *(uint8_t*)0x7fff001fefc2 = t716;
    *(uint8_t*)0x7fff001fefc1 = t717;
    *(uint64_t*)0x7fff001fefc0 = v11418;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t718;
    *(uint8_t*)0x7fff001fefbe = t719;
    *(uint8_t*)0x7fff001fefbd = t720;
    *(uint8_t*)0x7fff001fefbc = t721;
    *(uint8_t*)0x7fff001fefbb = t722;
    *(uint8_t*)0x7fff001fefba = t723;
    *(uint8_t*)0x7fff001fefb9 = t724;
    *(uint64_t*)0x7fff001fefb8 = v11396;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t725;
    *(uint8_t*)0x7fff001fef42 = t726;
    *(uint8_t*)0x7fff001fef41 = t727;
    *(uint32_t*)0x7fff001fef40 = t728;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t725;
    *(uint8_t*)0x7fff001fef7e = t726;
    *(uint8_t*)0x7fff001fef7d = t727;
    *(uint8_t*)0x7fff001fef7c = t729;
    *(uint32_t*)0x7fff001fef7c = t728;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;
```
