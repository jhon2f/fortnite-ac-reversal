# Devirtualized pseudocode — chain driver_140463517

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463517` |
| seed | `0xf8908ff28ad85c8b` |
| insns_emulated | `4000` |
| expected_insns | `2773` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1446 |
| raw mem_writes | 6391 |
| stmts after lifting | 3141 |
| constant-only writes before fold | 1817 |
| constant-only writes after fold  | 1817 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1128 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258bc
```

## CSE common sub-expressions

```
    t1 = (v3607 >> 0x2a)
    t2 = (0x10 + v2931)
    t3 = (v3627 & v3420)
    t4 = zext<?>(v3644)
    t5 = (v3645 << 0x2a)
    t6 = (v3653 | v3629)
    t7 = (v3667 - v3592)
    t8 = (v3835 * v2805)
    t9 = zext<?>(v3852)
   t10 = zext<?>(v3897)
   t11 = zext<?>(v3905)
   t12 = zext<?>(v3947)
   t13 = zext<?>(v3950)
   t14 = concat(extract<63:16>(v3951), (extract<15:0>(v3950) + zext<?>(v3983)))
   t15 = zext<?>(v3997)
   t16 = zext<?>(v4006)
   t17 = zext<?>(v4014)
   t18 = (v6640 ^ v6636)
   t19 = (v6642 * v6636)
   t20 = (v6653 >> 0x3c)
   t21 = (v6662 >> 0x20)
   t22 = zext<?>(v6675)
   t23 = (v6668 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
   t24 = (v6678 ^ v6649)
   t25 = (v6697 * v6636)
   t26 = (v6710 ^ v6708)
   t27 = (v6712 * v6708)
   t28 = (v6723 >> 0x3c)
   t29 = (v6732 >> 0x20)
   t30 = zext<?>(v6743)
   t31 = (v6736 >> (zext<64>(extract<7:0>(v6725)) & 0x3f))
   t32 = (v6746 ^ v6719)
   t33 = (v6753 * v6708)
   t34 = (v6704 ^ v6760)
   t35 = (v6856 ^ v6849)
   t36 = concat(0x0, ((v6870 == 0) ? 0x1 : 0x0))
   t37 = (v6887 ^ v6885)
   t38 = (v6889 * v6885)
   t39 = (v6900 >> 0x3c)
   t40 = (v6909 >> 0x20)
   t41 = zext<?>(v6920)
   t42 = (v6913 >> (zext<64>(extract<7:0>(v6902)) & 0x3f))
   t43 = (v6923 ^ v6896)
   t44 = (v6964 * v6885)
   t45 = (v6971 ^ v6760)
   t46 = (v6982 ^ v6975)
   t47 = concat(0x0, ((v6996 == 0) ? 0x1 : 0x0))
   t48 = (v6991 | v6865)
   t49 = concat(0x89c5a74b4c5494, ((v7016 == 1) ? 0x1 : 0x0))
   t50 = concat(0x89c5a74b4c5494, (((v7016 == 1) ? 0x1 : 0x0) & 0x1))
   t51 = (v7029 ^ v7027)
   t52 = (v7031 * v7027)
   t53 = (v7042 >> 0x3c)
   t54 = (v7051 >> 0x20)
   t55 = zext<?>(v7064)
   t56 = (v7057 >> (zext<64>(extract<7:0>(v7044)) & 0x3f))
   t57 = (v7067 ^ v7038)
   t58 = (v7074 * v7027)
   t59 = (v7081 ^ v6760)
   t60 = concat(0x0, ((v7114 == 0) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v7114 == 1) ? 0x1 : 0x0))
   t62 = (v6638 ^ v7177)
   t63 = (v7179 * v7177)
   t64 = (v7190 >> 0x3c)
   t65 = (v7199 >> 0x20)
   t66 = zext<?>(v7210)
   t67 = (v7203 >> (zext<64>(extract<7:0>(v7192)) & 0x3f))
   t68 = zext<?>(v7221)
   t69 = zext<?>(v7224)
   t70 = (v7213 ^ v7186)
   t71 = (v7243 * v7177)
   t72 = (v7250 ^ v6760)
   t73 = (v7274 - v6796)
   t74 = (v7298 + v7290)
   t75 = (v7300 * v7225)
   t76 = concat(extract<63:8>(v7254), 0x1)
   t77 = concat(extract<63:8>(v7225), 0x1)
   t78 = zext<?>(v7602)
   t79 = concat(extract<63:8>(v7603), 0x1)
   t80 = (v7628 + v7435)
   t81 = (v7673 - v7636)
   t82 = -(v7706)
   t83 = (v7708 & v7716)
   t84 = -(v7704)
   t85 = (v7750 & v7716)
   t86 = concat(0x0, (((~(v7768) & ~(v7772)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v7829)
   t88 = zext<?>(v7840)
   t89 = (v7797 & v7716)
   t90 = zext<?>(v7864)
   t91 = (v7873 & v7716)
   t92 = zext<?>(v7895)
   t93 = zext<?>(v7903)
   t94 = zext<?>(v7926)
   t95 = zext<?>(v7948)
   t96 = zext<?>(v7956)
   t97 = concat(extract<63:8>(v7957), extract<7:0>(v7956))
   t98 = concat(0x0, extract<7:0>(v7903))
   t99 = concat(0x0, (extract<7:0>(v7903) & extract<7:0>(v7956)))
  t100 = concat(0x0, ((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903)))
  t101 = (v7865 << 0x2a)
  t102 = (v7994 | v7849)
  t103 = (v8010 ^ v8008)
  t104 = (v8012 * v8008)
  t105 = (v8023 >> 0x3c)
  t106 = (v8032 >> 0x6)
  t107 = zext<?>(v8043)
  t108 = (v8036 >> (zext<64>(extract<7:0>(v8025)) & 0x3f))
  t109 = (v8046 ^ v8019)
  t110 = (v8053 * v8008)
  t111 = (v8066 ^ v8064)
  t112 = (v8068 * v8064)
  t113 = (v8079 >> 0x3c)
  t114 = (v8088 >> 0x6)
  t115 = zext<?>(v8099)
  t116 = (v8092 >> (zext<64>(extract<7:0>(v8081)) & 0x3f))
  t117 = (v8102 ^ v8075)
  t118 = (v8109 * v8064)
  t119 = (v8116 ^ v8060)
  t120 = (v8127 ^ v8120)
  t121 = (v8138 ^ v8136)
  t122 = (v8140 * v8136)
  t123 = (v8151 >> 0x3c)
  t124 = (v8160 >> 0x6)
  t125 = zext<?>(v8171)
  t126 = (v8164 >> (zext<64>(extract<7:0>(v8153)) & 0x3f))
  t127 = (v8174 ^ v8147)
  t128 = (v8181 * v8136)
  t129 = (v8188 ^ v8060)
  t130 = (v8199 ^ v8192)
  t131 = (v8201 | v8129)
  t132 = (v8001 ^ v8215)
  t133 = (v8217 * v8215)
  t134 = (v8228 >> 0x3c)
  t135 = (v8237 >> 0x6)
  t136 = zext<?>(v8248)
  t137 = (v8241 >> (zext<64>(extract<7:0>(v8230)) & 0x3f))
  t138 = (v8251 ^ v8224)
  t139 = (v8258 * v8215)
  t140 = (v8265 ^ v8060)
  t141 = (v8276 ^ v8269)
  t142 = (v8278 | v8208)
  t143 = concat(0x0, ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903))))
  t144 = concat(extract<63:8>(v8285), ((v8290 == 0) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v8285), (((v8290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903)))))
  t146 = concat(0x0, (((v8290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903)))))
  t147 = concat(0x0, ((((v8290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903)))) & extract<7:0>(v7956)))
  t148 = concat(0x0, (((((v8290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903)))) & extract<7:0>(v7956)) ^ (((v8290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903))))))
  t149 = (v8324 - v7687)
  t150 = (v7687 + v8334)
  t151 = zext<?>(v8339)
  t152 = zext<?>(v8413)
  t153 = zext<?>(v8418)
  t154 = zext<?>(v8421)
  t155 = zext<?>(v8432)
  t156 = zext<?>(v8464)
  t157 = (v8472 * v8465)
  t158 = (v8478 * v8465)
  t159 = (v8495 + v8480)
  t160 = (v8411 + v8523)
  t161 = (v8581 * v8583)
  t162 = (v8585 + v8523)
  t163 = (v8597 * v8583)
  t164 = (v8523 + v8583)
  t165 = (v8599 + v8523)
  t166 = (v8619 + v8669)
  t167 = (v8635 - v8669)
  t168 = (v8643 - v8669)
  t169 = (v8651 - v8669)
  t170 = (v8659 - v8669)
  t171 = (v8727 * v8751)
  t172 = (v8719 + v8753)
  t173 = (v8735 - v8753)
  t174 = (v8743 - v8753)
  t175 = (v8934 * v8927)
  t176 = -(v8961)
  t177 = (v8975 * v8961)
  t178 = (v8961 + v8971)
  t179 = -(v8981)
  t180 = (v8977 - v9003)
  t181 = (v9019 * v8911)
  t182 = (v9003 + v9027)
  t183 = (v9011 + v9027)
  t184 = -(v9031)
  t185 = (v9078 << 0x2a)
  t186 = (v9080 + v7875)
  t187 = (v9095 * v9087)
  t188 = (v9103 * v9101)
  t189 = (v9097 - v9109)
  t190 = (v9105 - v9109)
  t191 = (v9194 * v9174)
  t192 = -(v9297)
  t193 = (v9390 * v9297)
  t194 = (v9386 + v9297)
  t195 = -(v9396)
  t196 = (v9392 - v9410)
  t197 = (v9426 * v8911)
  t198 = (v9410 + v9434)
  t199 = (v9418 + v9434)
  t200 = -(v9438)
  t201 = (v9631 * v8911)
  t202 = (v9639 - v9655)
  t203 = (v9647 + v9655)
  t204 = (v9675 + v9667)
  t205 = (v9710 | v6998)
  t206 = (v9719 | v9712)
  t207 = (v9735 * v9728)
  t208 = (v9741 + v9737)
  t209 = (v9779 * v9728)
  t210 = (v9785 + v9781)
  t211 = (v9810 - v9812)
  t212 = (v9822 + v9814)
  t213 = (v9824 * v8927)
  t214 = (v9865 * v9867)
  t215 = concat(extract<63:8>(v9901), (v8338 | 0x1))
  t216 = zext<?>(v9911)
  t217 = -(v10017)
  t218 = (v10017 + v10031)
  t219 = -(v10035)
  t220 = -(v10065)
  t221 = (v10081 * v10073)
  t222 = (v10088 + v10057)
  t223 = (v10153 + v10145)
  t224 = (v10155 * v8911)
  t225 = (v10177 - v10169)
  t226 = (v10201 - v10193)
  t227 = (v10219 + v10163)
  t228 = (v10243 + v10235)
  t229 = (v10356 * v10167)
  t230 = (v10346 - v10364)
  t231 = (v10376 + v10368)
  t232 = (v10398 + v10390)
  t233 = (v10436 + v10364)
  t234 = (v10460 + v8362)
  t235 = (v10476 + v10468)
  t236 = (v10652 * v10650)
  t237 = (v10658 >> 0x20)
  t238 = (v10667 >> 0x3c)
  t239 = (v10660 >> (zext<64>(extract<7:0>(v10669)) & 0x3f))
  t240 = (v10676 ^ v10654)
  t241 = (v10685 * v10650)
  t242 = (v10692 ^ v10646)
  t243 = (v10648 << 0x30)
  t244 = (v10703 | v10542)
  t245 = (v10717 * v10696)
  t246 = -(v10719)
  t247 = (v10735 * v10696)
  t248 = (v10741 ^ v10646)
  t249 = (v10743 ^ v10737)
  t250 = (v10757 * v10696)
  t251 = (v10763 - v10759)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2805)
  t337 = extract<55:48>(v2805)
  t338 = extract<47:40>(v2805)
  t339 = extract<39:32>(v2805)
  t340 = extract<31:24>(v2805)
  t341 = extract<23:16>(v2805)
  t342 = extract<15:8>(v2805)
  t343 = extract<63:56>(v2818)
  t344 = extract<55:48>(v2818)
  t345 = extract<47:40>(v2818)
  t346 = extract<39:32>(v2818)
  t347 = extract<31:24>(v2818)
  t348 = extract<23:16>(v2818)
  t349 = extract<15:8>(v2818)
  t350 = extract<63:56>(v2966)
  t351 = extract<55:48>(v2966)
  t352 = extract<47:40>(v2966)
  t353 = extract<39:32>(v2966)
  t354 = extract<31:24>(v2966)
  t355 = extract<23:16>(v2966)
  t356 = extract<15:8>(v2966)
  t357 = extract<63:56>(v2994)
  t358 = extract<55:48>(v2994)
  t359 = extract<47:40>(v2994)
  t360 = extract<39:32>(v2994)
  t361 = extract<31:24>(v2994)
  t362 = extract<23:16>(v2994)
  t363 = extract<15:8>(v2994)
  t364 = extract<63:56>(v3022)
  t365 = extract<55:48>(v3022)
  t366 = extract<47:40>(v3022)
  t367 = extract<39:32>(v3022)
  t368 = extract<31:24>(v3022)
  t369 = extract<23:16>(v3022)
  t370 = extract<15:8>(v3022)
  t371 = extract<63:56>(v3048)
  t372 = extract<55:48>(v3048)
  t373 = extract<47:40>(v3048)
  t374 = extract<39:32>(v3048)
  t375 = extract<31:24>(v3048)
  t376 = extract<23:16>(v3048)
  t377 = extract<15:8>(v3048)
  t378 = extract<63:56>(v3061)
  t379 = extract<55:48>(v3061)
  t380 = extract<47:40>(v3061)
  t381 = extract<39:32>(v3061)
  t382 = extract<31:24>(v3061)
  t383 = extract<23:16>(v3061)
  t384 = extract<15:8>(v3061)
  t385 = extract<63:56>(v3100)
  t386 = extract<55:48>(v3100)
  t387 = extract<47:40>(v3100)
  t388 = extract<39:32>(v3100)
  t389 = extract<31:24>(v3100)
  t390 = extract<23:16>(v3100)
  t391 = extract<15:8>(v3100)
  t392 = extract<63:56>(v2931)
  t393 = extract<55:48>(v2931)
  t394 = extract<47:40>(v2931)
  t395 = extract<39:32>(v2931)
  t396 = extract<31:24>(v2931)
  t397 = extract<23:16>(v2931)
  t398 = extract<15:8>(v2931)
  t399 = extract<63:56>(v3609)
  t400 = extract<55:48>(v3609)
  t401 = extract<47:40>(v3609)
  t402 = extract<39:32>(v3609)
  t403 = extract<31:24>(v3609)
  t404 = extract<23:16>(v3609)
  t405 = extract<15:8>(v3609)
  t406 = (v3629 - 0x10)
  t407 = (extract<31:0>(v3609) + zext<?>(v3638))
  t408 = extract<31:0>(v3837)
  t409 = extract<63:56>(v3837)
  t410 = extract<55:48>(v3837)
  t411 = extract<47:40>(v3837)
  t412 = extract<39:32>(v3837)
  t413 = extract<31:24>(v3837)
  t414 = extract<23:16>(v3837)
  t415 = extract<15:8>(v3837)
  t416 = (v3852 & 0x7ffff)
  t417 = extract<31:0>(v3855)
  t418 = (v3947 >> 0x13)
  t419 = extract<31:0>(v3989)
  t420 = (v3997 << 0x13)
  t421 = (v4006 | v3905)
  t422 = extract<31:24>(v4014)
  t423 = extract<23:16>(v4014)
  t424 = extract<15:8>(v4014)
  t425 = extract<7:0>(v4014)
  t426 = extract<31:0>(v6655)
  t427 = extract<31:0>(v6725)
  t428 = extract<31:0>(v6902)
  t429 = extract<31:0>(v7044)
  t430 = (v7085 - v7092)
  t431 = extract<31:0>(v7192)
  t432 = (((v7016 == 1) ? 0x1 : 0x0) & 0x1)
  t433 = zext<?>(v7220)
  t434 = (extract<31:0>(v7175) & v7221)
  t435 = extract<63:56>(v7225)
  t436 = extract<55:48>(v7225)
  t437 = extract<47:40>(v7225)
  t438 = extract<39:32>(v7225)
  t439 = extract<31:24>(v7224)
  t440 = extract<23:16>(v7224)
  t441 = extract<15:8>(v7224)
  t442 = extract<63:56>(v7254)
  t443 = extract<55:48>(v7254)
  t444 = extract<47:40>(v7254)
  t445 = extract<39:32>(v7254)
  t446 = extract<31:24>(v7254)
  t447 = extract<23:16>(v7254)
  t448 = extract<15:8>(v7254)
  t449 = extract<31:0>(v7534)
  t450 = (v7718 - v7752)
  t451 = (v7718 - 0x1)
  t452 = (0xffffffff + zext<?>(v7823))
  t453 = (v7829 - extract<31:0>(v7838))
  t454 = ((v7840 + extract<31:0>(v7774)) + zext<?>(v7858))
  t455 = extract<63:56>(v7875)
  t456 = extract<55:48>(v7875)
  t457 = extract<47:40>(v7875)
  t458 = extract<39:32>(v7875)
  t459 = extract<31:24>(v7875)
  t460 = extract<23:16>(v7875)
  t461 = extract<15:8>(v7875)
  t462 = (v7864 >> 0x15)
  t463 = (v7895 & 0x1)
  t464 = (extract<31:0>(v7838) + zext<?>(v7920))
  t465 = extract<63:56>(v7927)
  t466 = extract<55:48>(v7927)
  t467 = extract<47:40>(v7927)
  t468 = extract<39:32>(v7927)
  t469 = extract<31:24>(v7926)
  t470 = extract<23:16>(v7926)
  t471 = extract<15:8>(v7926)
  t472 = (v7926 >> 0x15)
  t473 = (v7948 & 0x1)
  t474 = extract<31:0>(v8025)
  t475 = extract<31:0>(v8081)
  t476 = extract<31:0>(v8153)
  t477 = extract<31:0>(v8230)
  t478 = (((((v8290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903)))) & extract<7:0>(v7956)) ^ (((v8290 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v7903) & extract<7:0>(v7956)) ^ extract<7:0>(v7903)))))
  t479 = zext<?>(v8338)
  t480 = extract<31:24>(v8339)
  t481 = extract<23:16>(v8339)
  t482 = extract<15:8>(v8339)
  t483 = extract<63:56>(v8362)
  t484 = extract<55:48>(v8362)
  t485 = extract<47:40>(v8362)
  t486 = extract<39:32>(v8362)
  t487 = extract<31:24>(v8362)
  t488 = extract<23:16>(v8362)
  t489 = extract<15:8>(v8362)
  t490 = (0x39e4ef21 * extract<31:0>(v8411))
  t491 = extract<31:0>((v8387 + v8414))
  t492 = (v8418 + 0xc662f909)
  t493 = (v8421 >> 0x1c)
  t494 = (v8421 | v8432)
  t495 = extract<63:56>(v8370)
  t496 = extract<55:48>(v8370)
  t497 = extract<47:40>(v8370)
  t498 = extract<39:32>(v8370)
  t499 = extract<31:24>(v8370)
  t500 = extract<23:16>(v8370)
  t501 = extract<15:8>(v8370)
  t502 = extract<63:56>(v8818)
  t503 = extract<55:48>(v8818)
  t504 = extract<47:40>(v8818)
  t505 = extract<39:32>(v8818)
  t506 = extract<31:24>(v8818)
  t507 = extract<23:16>(v8818)
  t508 = extract<15:8>(v8818)
  t509 = extract<63:56>(v8942)
  t510 = extract<55:48>(v8942)
  t511 = extract<47:40>(v8942)
  t512 = extract<39:32>(v8942)
  t513 = extract<31:24>(v8942)
  t514 = extract<23:16>(v8942)
  t515 = extract<15:8>(v8942)
  t516 = extract<63:56>(v9059)
  t517 = extract<55:48>(v9059)
  t518 = extract<47:40>(v9059)
  t519 = extract<39:32>(v9059)
  t520 = extract<31:24>(v9059)
  t521 = extract<23:16>(v9059)
  t522 = extract<15:8>(v9059)
  t523 = extract<63:56>(v9153)
  t524 = extract<55:48>(v9153)
  t525 = extract<47:40>(v9153)
  t526 = extract<39:32>(v9153)
  t527 = extract<31:24>(v9153)
  t528 = extract<23:16>(v9153)
  t529 = extract<15:8>(v9153)
  t530 = extract<63:56>(v9218)
  t531 = extract<55:48>(v9218)
  t532 = extract<47:40>(v9218)
  t533 = extract<39:32>(v9218)
  t534 = extract<31:24>(v9218)
  t535 = extract<23:16>(v9218)
  t536 = extract<15:8>(v9218)
  t537 = extract<63:56>(v9468)
  t538 = extract<55:48>(v9468)
  t539 = extract<47:40>(v9468)
  t540 = extract<39:32>(v9468)
  t541 = extract<31:24>(v9468)
  t542 = extract<23:16>(v9468)
  t543 = extract<15:8>(v9468)
  t544 = extract<63:56>(v9691)
  t545 = extract<55:48>(v9691)
  t546 = extract<47:40>(v9691)
  t547 = extract<39:32>(v9691)
  t548 = extract<31:24>(v9691)
  t549 = extract<23:16>(v9691)
  t550 = extract<15:8>(v9691)
  t551 = extract<63:56>(v9766)
  t552 = extract<55:48>(v9766)
  t553 = extract<47:40>(v9766)
  t554 = extract<39:32>(v9766)
  t555 = extract<31:24>(v9766)
  t556 = extract<23:16>(v9766)
  t557 = extract<15:8>(v9766)
  t558 = extract<63:56>(v9846)
  t559 = extract<55:48>(v9846)
  t560 = extract<47:40>(v9846)
  t561 = extract<39:32>(v9846)
  t562 = extract<31:24>(v9846)
  t563 = extract<23:16>(v9846)
  t564 = extract<15:8>(v9846)
  t565 = (v8338 | 0x1)
  t566 = zext<?>(v9910)
  t567 = extract<63:56>(v9877)
  t568 = extract<55:48>(v9877)
  t569 = extract<47:40>(v9877)
  t570 = extract<39:32>(v9877)
  t571 = extract<31:24>(v9877)
  t572 = extract<23:16>(v9877)
  t573 = extract<15:8>(v9877)
  t574 = extract<63:56>(v10092)
  t575 = extract<55:48>(v10092)
  t576 = extract<47:40>(v10092)
  t577 = extract<39:32>(v10092)
  t578 = extract<31:24>(v10092)
  t579 = extract<23:16>(v10092)
  t580 = extract<15:8>(v10092)
  t581 = extract<63:56>(v10257)
  t582 = extract<55:48>(v10257)
  t583 = extract<47:40>(v10257)
  t584 = extract<39:32>(v10257)
  t585 = extract<31:24>(v10257)
  t586 = extract<23:16>(v10257)
  t587 = extract<15:8>(v10257)
  t588 = extract<63:56>(v10524)
  t589 = extract<55:48>(v10524)
  t590 = extract<47:40>(v10524)
  t591 = extract<39:32>(v10524)
  t592 = extract<31:24>(v10524)
  t593 = extract<23:16>(v10524)
  t594 = extract<15:8>(v10524)
  t595 = extract<63:56>(v10532)
  t596 = extract<55:48>(v10532)
  t597 = extract<47:40>(v10532)
  t598 = extract<39:32>(v10532)
  t599 = extract<31:24>(v10532)
  t600 = extract<23:16>(v10532)
  t601 = extract<15:8>(v10532)
  t602 = extract<63:56>(v10564)
  t603 = extract<55:48>(v10564)
  t604 = extract<47:40>(v10564)
  t605 = extract<39:32>(v10564)
  t606 = extract<31:24>(v10564)
  t607 = extract<23:16>(v10564)
  t608 = extract<15:8>(v10564)
  t609 = extract<63:56>(v10562)
  t610 = extract<55:48>(v10562)
  t611 = extract<47:40>(v10562)
  t612 = extract<39:32>(v10562)
  t613 = extract<31:24>(v10562)
  t614 = extract<23:16>(v10562)
  t615 = extract<15:8>(v10562)
  t616 = extract<7:0>(v10710)
  t617 = (0x2 * extract<7:0>(v10710))
  t618 = (0x3 * extract<7:0>(v10710))
  t619 = (0x4 * extract<7:0>(v10710))
  t620 = (0x5 * extract<7:0>(v10710))
  t621 = (0x6 * extract<7:0>(v10710))
  t622 = (0x7 * extract<7:0>(v10710))
  t623 = (0x8 * extract<7:0>(v10710))
  t624 = (0x9 * extract<7:0>(v10710))
  t625 = (0xa * extract<7:0>(v10710))
  t626 = (0xb * extract<7:0>(v10710))
  t627 = (0xc * extract<7:0>(v10710))
  t628 = (0xd * extract<7:0>(v10710))
  t629 = (0xe * extract<7:0>(v10710))
  t630 = (0xf * extract<7:0>(v10710))
  t631 = (0x10 * extract<7:0>(v10710))
  t632 = (0x11 * extract<7:0>(v10710))
  t633 = (0x12 * extract<7:0>(v10710))
  t634 = (0x13 * extract<7:0>(v10710))
  t635 = (0x14 * extract<7:0>(v10710))
  t636 = (0x15 * extract<7:0>(v10710))
  t637 = (0x16 * extract<7:0>(v10710))
  t638 = (0x17 * extract<7:0>(v10710))
  t639 = (0x18 * extract<7:0>(v10710))
  t640 = (0x19 * extract<7:0>(v10710))
  t641 = (0x1a * extract<7:0>(v10710))
  t642 = (0x1b * extract<7:0>(v10710))
  t643 = (0x1c * extract<7:0>(v10710))
  t644 = (0x1d * extract<7:0>(v10710))
  t645 = (0x1e * extract<7:0>(v10710))
  t646 = (0x1f * extract<7:0>(v10710))
  t647 = (0x20 * extract<7:0>(v10710))
  t648 = (0x21 * extract<7:0>(v10710))
  t649 = (0x22 * extract<7:0>(v10710))
  t650 = (0x23 * extract<7:0>(v10710))
  t651 = (0x24 * extract<7:0>(v10710))
  t652 = (0x25 * extract<7:0>(v10710))
  t653 = (0x26 * extract<7:0>(v10710))
  t654 = (0x27 * extract<7:0>(v10710))
  t655 = (0x28 * extract<7:0>(v10710))
  t656 = (0x29 * extract<7:0>(v10710))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14266791a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142882287: mov rbp, rsp
    rbp = v2770;

    // 0x142882291: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14288229c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1428822a8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1428822b4: mov rsi, r12
    rsi = v2673;

    // 0x1428822b7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1428822bf: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1428822e6: mov rdi, rdx
    rdi = v2863;

    // 0x142882302: mov r8, rdx
    r8 = v2895;

    // 0x14288230f: mov rcx, rdx
    rcx = v2901;

    // 0x142882312: mov r12, rdx
    r12 = v2901;

    // 0x142882325: mov r10, qword ptr [rsi + 0x50]
    r10 = v2054;

    // 0x142882329: imul rdx, r8
    rdx = v2923;

    // 0x14288232d: mov rbx, r8
    rbx = v2897;

    // 0x14288233d: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x142882352: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x142882360: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x14288236e: mov r9, qword ptr [rsi + 0xf0]
    r9 = v2406;

    // 0x142882383: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2057;

    // 0x14288239f: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x1428823ad: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x1428823d7: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x142882434: or rdi, rdx
    rdi = v3143;

    // 0x142882454: mov rcx, r12
    rcx = v2911;

    // 0x142882472: add rax, rdx
    rax = v3265;

    // 0x142882490: mov rcx, r12
    rcx = v2911;

    // 0x142882493: mov r13, r12
    r13 = v2911;

    // 0x1428824b1: mov r12, r15
    r12 = v2833;

    // 0x1428824b4: add rax, rdx
    rax = v3348;

    // 0x1428824ef: mov rdx, r8
    rdx = v3115;

    // 0x14288250b: mov rcx, rax
    rcx = v3392;

    // 0x14288251b: or rdx, rdi
    rdx = v3422;

    // 0x142882564: add rsi, r8
    rsi = v3558;

    // 0x142882567: sub rsi, rdx
    rsi = v3566;

    // 0x142882577: imul rdi, rbx
    rdi = v3584;

    // 0x142882582: mov r8, r10
    r8 = v2931;

    // 0x142882585: shr r8, 0x2a
    r8 = t1;

    // 0x142882590: lea rsi, [r10 + 0x10]
    rsi = t2;

    // 0x142882594: and rsi, r15
    rsi = t3;

    // 0x14288259b: adc r8d, 0
    r8 = t4;

    // 0x14288259f: shl r8, 0x2a
    r8 = t5;

    // 0x1428825a3: or r8, rsi
    r8 = t6;

    // 0x1428825a6: sub r8, rdx
    r8 = v3660;

    // 0x1428825a9: add rdx, rdi
    rdx = v3592;

    // 0x1428825ac: sub r8, rdi
    r8 = t7;

    // 0x1428825c5: mov rsi, r13
    rsi = v3313;

    // 0x1428825d8: imul rdi, rbx
    rdi = v3718;

    // 0x1428825dc: mov r13, rbx
    r13 = v2937;

    // 0x1428825fe: mov rdx, rbx
    rdx = v3772;

    // 0x142882604: add rax, rbx
    rax = v3772;

    // 0x142882617: or rbx, rax
    rbx = v3791;

    // 0x142882624: imul rdx, qword ptr [rbp - 0x110]
    rdx = t8;

    // 0x14288262c: mov r15, r10
    r15 = v3695;

    // 0x142882634: lea eax, [r10 + rdx]
    rax = t9;

    // 0x142882638: mov r8, rdx
    r8 = v3837;

    // 0x142882642: mov edx, eax
    rdx = t9;

    // 0x142882644: sub eax, ecx
    rax = t9;

    // 0x142882646: sub eax, ecx
    rax = t9;

    // 0x142882652: and edx, esi
    rdx = t10;

    // 0x142882654: and eax, esi
    rax = t11;

    // 0x14288265d: sub rsi, rbx
    rsi = v3913;

    // 0x142882660: imul rsi, r13
    rsi = v3915;

    // 0x14288266e: mov r13d, r8d
    r13 = t12;

    // 0x142882671: shr r13d, 0x13
    r13 = t13;

    // 0x142882680: adc r13w, si
    r13 = t14;

    // 0x142882684: sub r13d, ecx
    r13 = t15;

    // 0x142882687: shl r13d, 0x13
    r13 = t16;

    // 0x14288268b: or r13d, eax
    r13 = t17;

    // 0x1428826d8: mov rdi, rax
    rdi = v4090;

    // 0x1428826db: mov rdx, rax
    rdx = v4090;

    // 0x1428826de: xor rdi, r9
    rdi = v4094;

    // 0x1428826e5: mov rax, rdi
    rax = v4107;

    // 0x1428826ef: mov r12, r11
    r12 = v2835;

    // 0x1428826fc: mov rsi, rdi
    rsi = v4107;

    // 0x142882717: mov r10, rdx
    r10 = v4098;

    // 0x14288271a: mov rax, rdx
    rax = v4098;

    // 0x14288271d: xor rax, rdi
    rax = v4177;

    // 0x142882724: mov rdx, rax
    rdx = v4190;

    // 0x14288272b: mov r8, rax
    r8 = v4190;

    // 0x14288273d: xor r8, rax
    r8 = v4190;

    // 0x142882751: mov rdi, r10
    rdi = v4179;

    // 0x14288275b: xor rdi, rdx
    rdi = v4245;

    // 0x142882762: mov rax, rdi
    rax = v4267;

    // 0x142882769: mov r9, rdi
    r9 = v4267;

    // 0x1428827b8: mov rdi, r10
    rdi = v4179;

    // 0x1428827bb: xor rdi, rsi
    rdi = v4367;

    // 0x1428827c2: mov rax, rdi
    rax = v4378;

    // 0x1428827c9: mov r9, rdi
    r9 = v4378;

    // 0x142882806: mov rdi, r15
    rdi = v3841;

    // 0x142882809: xor rdi, rax
    rdi = v4461;

    // 0x142882810: mov rsi, rdi
    rsi = v4472;

    // 0x142882822: mov rdx, rdi
    rdx = v4472;

    // 0x142882841: mov r9, r15
    r9 = v3841;

    // 0x142882844: xor r9, rdi
    r9 = v4533;

    // 0x14288284b: mov rsi, r9
    rsi = v4544;

    // 0x142882852: mov rax, r9
    rax = v4544;

    // 0x142882881: mov rsi, r15
    rsi = v3841;

    // 0x142882884: xor rsi, r8
    rsi = v4604;

    // 0x14288288b: mov rdx, rsi
    rdx = v4615;

    // 0x142882892: mov r9, rsi
    r9 = v4615;

    // 0x1428828c5: mov rsi, r15
    rsi = v3841;

    // 0x1428828c8: xor rsi, r11
    rsi = v4679;

    // 0x1428828cf: mov r8, rsi
    r8 = v4690;

    // 0x1428828d6: mov r9, rsi
    r9 = v4690;

    // 0x1428828ff: mov r10, qword ptr [rbp - 0x48]
    r10 = v4062;

    // 0x142882908: mov r11, qword ptr [rbp - 0x20]
    r11 = v3158;

    // 0x142882916: mov r12, r15
    r12 = v3841;

    // 0x14288291f: mov r15, qword ptr [rbp - 0x70]
    r15 = v2835;

    // 0x14288296a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3923;

    // 0x1428829ac: mov rax, r11
    rax = v4765;

    // 0x1428829b7: sub r14, r10
    r14 = v5025;

    // 0x1428829ba: add r14, rax
    r14 = v5033;

    // 0x1428829c4: mov rax, r8
    rax = v5049;

    // 0x1428829d5: mov rcx, rax
    rcx = v5055;

    // 0x1428829d8: sub rcx, r10
    rcx = v5074;

    // 0x1428829db: lea rax, [r10 + r9]
    rax = v5053;

    // 0x1428829df: mov r12, qword ptr [rbp - 0x58]
    r12 = v2937;

    // 0x1428829e3: imul r14, r12
    r14 = v5041;

    // 0x142882a16: mov rbx, r15
    rbx = v4793;

    // 0x142882a19: mov rcx, rdx
    rcx = v5141;

    // 0x142882a1c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2981;

    // 0x142882a46: imul rsi, r12
    rsi = v5183;

    // 0x142882a5e: mov rcx, r9
    rcx = v5053;

    // 0x142882a7f: sub rsi, rdi
    rsi = v5275;

    // 0x142882a85: add r11, rdi
    r11 = v5291;

    // 0x142882a88: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3187;

    // 0x142882a90: add r11, rsi
    r11 = v5299;

    // 0x142882abe: sub rsi, rcx
    rsi = v5359;

    // 0x142882ac4: add rax, rcx
    rax = v5379;

    // 0x142882acb: add rax, rsi
    rax = v5387;

    // 0x142882aef: mov r8, qword ptr [rbp - 0x18]
    r8 = v3486;

    // 0x142882b09: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3356;

    // 0x142882b23: mov rax, qword ptr [rbp - 0x10]
    rax = v4024;

    // 0x142882b47: mov r9, r8
    r9 = v5518;

    // 0x142882b5f: sub rsi, rcx
    rsi = v5538;

    // 0x142882b73: add r9, r8
    r9 = v5560;

    // 0x142882b76: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5055;

    // 0x142882b7a: mov rax, rdi
    rax = v5580;

    // 0x142882b7d: sub rax, rcx
    rax = v5582;

    // 0x142882b87: add rcx, r11
    rcx = v5592;

    // 0x142882b8a: imul r9, r12
    r9 = v5572;

    // 0x142882bac: mov rax, rdx
    rax = v5163;

    // 0x142882baf: mov rsi, rdx
    rsi = v5163;

    // 0x142882be5: imul r8, r12
    r8 = v5692;

    // 0x142882c00: mov rsi, rax
    rsi = v5653;

    // 0x142882c37: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5441;

    // 0x142882c3b: sub rdx, r15
    rdx = v5809;

    // 0x142882c3e: mov rax, qword ptr [rbp - 0x30]
    rax = v3187;

    // 0x142882c4e: mov rdx, rdi
    rdx = v5580;

    // 0x142882c51: sub rdx, r8
    rdx = v5840;

    // 0x142882c6a: sub rdi, rsi
    rdi = v5580;

    // 0x142882c75: add r15, r10
    r15 = v5472;

    // 0x142882c7c: add r8, r11
    r8 = v5592;

    // 0x142882c86: add rsi, r11
    rsi = v5592;

    // 0x142882ca1: add r10, r11
    r10 = v5970;

    // 0x142882ca4: mov rdx, r14
    rdx = v5462;

    // 0x142882cba: imul r10, r12
    r10 = v5982;

    // 0x142882ce3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4179;

    // 0x142882cea: xor rcx, r8
    rcx = v6061;

    // 0x142882cf1: mov rsi, rcx
    rsi = v6072;

    // 0x142882cf8: mov rdi, rcx
    rdi = v6072;

    // 0x142882cfb: mov r9, rcx
    r9 = v6072;

    // 0x142882d10: xor rdi, r9
    rdi = v6087;

    // 0x142882d1d: mov r15, qword ptr [rbp - 0x60]
    r15 = v3115;

    // 0x142882d21: mov rbx, r15
    rbx = v6118;

    // 0x142882d24: xor rbx, r9
    rbx = v6116;

    // 0x142882d2b: mov rsi, rbx
    rsi = v6129;

    // 0x142882d32: mov r14, rbx
    r14 = v6129;

    // 0x142882d4f: xor r14, rbx
    r14 = v6129;

    // 0x142882d60: mov r9, r15
    r9 = v6118;

    // 0x142882d63: xor r9, r8
    r9 = v6195;

    // 0x142882d6a: mov rsi, r9
    rsi = v6206;

    // 0x142882d71: mov rbx, r9
    rbx = v6206;

    // 0x142882da0: mov r9, r15
    r9 = v6118;

    // 0x142882da3: xor r9, r8
    r9 = v6266;

    // 0x142882daa: mov rsi, r9
    rsi = v6277;

    // 0x142882db1: mov rbx, r9
    rbx = v6277;

    // 0x142882dd6: mov rax, qword ptr [rbp - 0x78]
    rax = v3143;

    // 0x142882dda: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5111;

    // 0x142882de2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5625;

    // 0x142882dee: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6042;

    // 0x142882e20: mov rsi, r15
    rsi = v6118;

    // 0x142882e23: xor rsi, rbx
    rsi = v6409;

    // 0x142882e2a: mov rax, rsi
    rax = v6420;

    // 0x142882e31: mov r12, rsi
    r12 = v6420;

    // 0x142882e3f: mov rax, qword ptr [rbp - 0x50]
    rax = v5092;

    // 0x142882e43: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5213;

    // 0x142882e6c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5313;

    // 0x142882e85: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5399;

    // 0x142882ea2: mov r11, rax
    r11 = v6534;

    // 0x142882eb3: mov rcx, r15
    rcx = v6118;

    // 0x142882eb6: xor rcx, rax
    rcx = v6554;

    // 0x142882ebd: mov rsi, rcx
    rsi = v6565;

    // 0x142882ec4: mov rdx, rcx
    rdx = v6565;

    // 0x142882ec7: mov rdi, rcx
    rdi = v6565;

    // 0x142882edf: sub rdx, r9
    rdx = v6611;

    // 0x142882ef9: mov r15, qword ptr [rbp - 0x100]
    r15 = v2966;

    // 0x142882f00: mov rdi, r15
    rdi = v6638;

    // 0x142882f03: xor rdi, rsi
    rdi = t18;

    // 0x142882f06: imul rdi, rsi
    rdi = t19;

    // 0x142882f0a: mov rdx, rdi
    rdx = v6649;

    // 0x142882f0d: shr rdx, 0x3c
    rdx = t20;

    // 0x142882f11: mov r8, rdi
    r8 = v6649;

    // 0x142882f1b: shr r8, cl
    r8 = t21;

    // 0x142882f1e: mov ecx, edx
    rcx = t22;

    // 0x142882f20: shr r8, cl
    r8 = t23;

    // 0x142882f27: add rax, r9
    rax = v6389;

    // 0x142882f2a: xor r8, rdi
    r8 = t24;

    // 0x142882f2d: imul r8, rsi
    r8 = t25;

    // 0x142882f3b: mov rdi, r15
    rdi = v6638;

    // 0x142882f3e: xor rdi, rsi
    rdi = t26;

    // 0x142882f41: imul rdi, rsi
    rdi = t27;

    // 0x142882f45: mov rdx, rdi
    rdx = v6719;

    // 0x142882f48: shr rdx, 0x3c
    rdx = t28;

    // 0x142882f4c: mov r14, rdi
    r14 = v6719;

    // 0x142882f52: shr r14, cl
    r14 = t29;

    // 0x142882f55: mov ecx, edx
    rcx = t30;

    // 0x142882f57: shr r14, cl
    r14 = t31;

    // 0x142882f5a: xor r14, rdi
    r14 = t32;

    // 0x142882f5d: imul r14, rsi
    r14 = t33;

    // 0x142882f61: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2835;

    // 0x142882f65: mov r11, qword ptr [rbp - 0x58]
    r11 = v2937;

    // 0x142882f7a: sub rbx, rax
    rbx = v6786;

    // 0x142882f7d: imul rbx, rcx
    rbx = v6788;

    // 0x142882f81: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5017;

    // 0x142882f95: lea rdx, [rax + rbx]
    rdx = v6796;

    // 0x142882fae: xor r8, r14
    r8 = t34;

    // 0x142882fbd: xor r9, r8
    r9 = t35;

    // 0x142882fc0: setne cl
    rcx = t36;

    // 0x142882fd4: mov rdx, r15
    rdx = v6638;

    // 0x142882fd7: xor rdx, r8
    rdx = t37;

    // 0x142882fda: imul rdx, r8
    rdx = t38;

    // 0x142882fde: mov rsi, rdx
    rsi = v6896;

    // 0x142882fe1: shr rsi, 0x3c
    rsi = t39;

    // 0x142882fe5: mov r12, rdx
    r12 = v6896;

    // 0x142882feb: shr r12, cl
    r12 = t40;

    // 0x142882fee: mov ecx, esi
    rcx = t41;

    // 0x142882ff0: shr r12, cl
    r12 = t42;

    // 0x142882ff3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5821;

    // 0x142882ff7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5903;

    // 0x142883003: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5606;

    // 0x14288300a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6347;

    // 0x14288300e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5722;

    // 0x142883019: xor r12, rdx
    r12 = t43;

    // 0x14288301c: imul r12, r8
    r12 = t44;

    // 0x142883020: xor r12, r14
    r12 = t45;

    // 0x14288302f: xor rcx, r12
    rcx = t46;

    // 0x142883032: setne dl
    rdx = t47;

    // 0x142883039: or rcx, r9
    rcx = t48;

    // 0x14288303c: sete r8b
    r8 = t49;

    // 0x142883040: and r8b, r11b
    r8 = t50;

    // 0x14288304d: mov r9, r15
    r9 = v6638;

    // 0x142883050: xor r9, rsi
    r9 = t51;

    // 0x142883053: imul r9, rsi
    r9 = t52;

    // 0x142883057: mov rdx, r9
    rdx = v7038;

    // 0x14288305a: shr rdx, 0x3c
    rdx = t53;

    // 0x14288305e: mov r11, r9
    r11 = v7038;

    // 0x142883067: shr r11, cl
    r11 = t54;

    // 0x14288306a: mov ecx, edx
    rcx = t55;

    // 0x14288306c: shr r11, cl
    r11 = t56;

    // 0x14288306f: xor r11, r9
    r11 = t57;

    // 0x142883072: imul r11, rsi
    r11 = t58;

    // 0x142883076: xor r11, r14
    r11 = t59;

    // 0x142883092: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6017;

    // 0x14288309d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5850;

    // 0x1428830a4: mov r10, qword ptr [rbp - 0x88]
    r10 = v5922;

    // 0x1428830b3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5888;

    // 0x1428830b7: mov r10, qword ptr [rbp - 0x98]
    r10 = v5941;

    // 0x1428830c6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6364;

    // 0x1428830ce: setne r9b
    r9 = t60;

    // 0x1428830d6: sete dl
    rdx = t61;

    // 0x1428830d9: mov r11, rdx
    r11 = v7173;

    // 0x1428830e6: xor r15, rsi
    r15 = t62;

    // 0x1428830e9: imul r15, rsi
    r15 = t63;

    // 0x1428830ed: mov rdx, r15
    rdx = v7186;

    // 0x1428830f0: shr rdx, 0x3c
    rdx = t64;

    // 0x1428830f4: mov r9, r15
    r9 = v7186;

    // 0x1428830fa: shr r9, cl
    r9 = t65;

    // 0x1428830fd: mov ecx, edx
    rcx = t66;

    // 0x1428830ff: shr r9, cl
    r9 = t67;

    // 0x142883102: movzx ecx, r8b
    rcx = t68;

    // 0x142883106: and r11d, ecx
    r11 = t69;

    // 0x142883110: xor r9, r15
    r9 = t70;

    // 0x142883113: imul r9, rsi
    r9 = t71;

    // 0x142883117: xor r9, r14
    r9 = t72;

    // 0x14288311e: mov rcx, r9
    rcx = v7254;

    // 0x142883121: sub rcx, rax
    rcx = v7272;

    // 0x142883124: sub rcx, rbx
    rcx = t73;

    // 0x142883127: sub rcx, rdi
    rcx = v7282;

    // 0x142883134: add r10, rcx
    r10 = t74;

    // 0x142883141: mov rsi, r13
    rsi = v7158;

    // 0x142883144: xor rsi, r8
    rsi = v7308;

    // 0x14288314b: mov rdx, rsi
    rdx = v7319;

    // 0x142883152: mov rax, qword ptr [rbp - 0x70]
    rax = v2835;

    // 0x14288315a: mov rbx, rsi
    rbx = v7319;

    // 0x142883174: mov r14, r13
    r14 = v7158;

    // 0x142883177: xor r14, rsi
    r14 = v7376;

    // 0x14288317e: mov rdx, r14
    rdx = v7387;

    // 0x142883185: mov r12, r14
    r12 = v7387;

    // 0x14288319d: imul r10, r11
    r10 = t75;

    // 0x1428831b1: setne r9b
    r9 = t76;

    // 0x1428831c6: mov r8, r13
    r8 = v7158;

    // 0x1428831c9: xor r8, rsi
    r8 = v7462;

    // 0x1428831d0: mov rdx, r8
    rdx = v7473;

    // 0x1428831d7: mov r14, r8
    r14 = v7473;

    // 0x1428831fb: setne r11b
    r11 = t77;

    // 0x14288320d: mov r8, r13
    r8 = v7158;

    // 0x142883210: xor r8, rsi
    r8 = v7540;

    // 0x142883217: mov rdx, r8
    rdx = v7551;

    // 0x14288321e: mov r14, r8
    r14 = v7551;

    // 0x142883235: mov ecx, r11d
    rcx = t78;

    // 0x142883238: or cl, r9b
    rcx = t79;

    // 0x142883251: add rdi, qword ptr [rbp - 0x40]
    rdi = v6822;

    // 0x142883255: add rdi, r10
    rdi = t80;

    // 0x142883258: or cl, dl
    rcx = t79;

    // 0x14288325d: mov r14, qword ptr [rbp - 0x78]
    r14 = v3143;

    // 0x142883272: sub r8, rdi
    r8 = t81;

    // 0x142883279: add r8, rdi
    r8 = v7636;

    // 0x14288327c: mov r15, r13
    r15 = v7158;

    // 0x142883283: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2931;

    // 0x14288328a: mov rdx, rsi
    rdx = v7704;

    // 0x14288328d: neg rdx
    rdx = t82;

    // 0x14288329a: and rdx, rdi
    rdx = t83;

    // 0x14288329d: mov rcx, r13
    rcx = v7158;

    // 0x1428832a0: mov r12, r13
    r12 = v7158;

    // 0x1428832aa: sub rcx, rsi
    rcx = t84;

    // 0x1428832ad: mov r11, rsi
    r11 = v7704;

    // 0x1428832b0: mov rsi, rcx
    rsi = v7740;

    // 0x1428832b3: and rsi, rdi
    rsi = t85;

    // 0x1428832bb: seta bl
    rbx = t86;

    // 0x1428832be: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4782;

    // 0x1428832c5: mov rsi, r9
    rsi = v7776;

    // 0x1428832cb: mov r10, rsi
    r10 = v7780;

    // 0x1428832d1: sub rcx, r9
    rcx = v7740;

    // 0x1428832e0: adc r15d, -1
    r15 = t87;

    // 0x1428832e4: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3609;

    // 0x1428832eb: sub r15d, esi
    r15 = t88;

    // 0x1428832ee: and rcx, rdi
    rcx = t89;

    // 0x1428832f4: adc r15d, ebx
    r15 = t90;

    // 0x1428832f7: lea r10, [r9 + r11]
    r10 = v7748;

    // 0x1428832fb: and r10, rdi
    r10 = t91;

    // 0x142883305: mov edx, r15d
    rdx = t90;

    // 0x142883308: shr edx, 0x15
    rdx = t92;

    // 0x14288330b: and edx, 1
    rdx = t93;

    // 0x142883315: adc esi, 0
    rsi = t94;

    // 0x14288331f: mov ebx, esi
    rbx = t94;

    // 0x142883321: shr ebx, 0x15
    rbx = t95;

    // 0x142883324: and ebx, 1
    rbx = t96;

    // 0x142883327: xor bl, r12b
    rbx = t97;

    // 0x14288332d: xor r10b, dl
    r10 = t98;

    // 0x142883330: and r10b, bl
    r10 = t99;

    // 0x142883333: xor r10b, dl
    r10 = t100;

    // 0x142883336: shl r15, 0x2a
    r15 = t101;

    // 0x14288333a: or r15, rcx
    r15 = t102;

    // 0x142883347: mov rdi, r15
    rdi = v8001;

    // 0x14288334a: xor rdi, r13
    rdi = t103;

    // 0x14288334d: imul rdi, r13
    rdi = t104;

    // 0x142883351: mov rdx, rdi
    rdx = v8019;

    // 0x142883354: shr rdx, 0x3c
    rdx = t105;

    // 0x142883358: mov rsi, rdi
    rsi = v8019;

    // 0x14288335d: shr rsi, cl
    rsi = t106;

    // 0x142883360: mov ecx, edx
    rcx = t107;

    // 0x142883362: shr rsi, cl
    rsi = t108;

    // 0x142883365: xor rsi, rdi
    rsi = t109;

    // 0x142883368: imul rsi, r13
    rsi = t110;

    // 0x142883376: mov r9, r15
    r9 = v8001;

    // 0x142883379: xor r9, rdi
    r9 = t111;

    // 0x14288337c: imul r9, rdi
    r9 = t112;

    // 0x142883380: mov rdx, r9
    rdx = v8075;

    // 0x142883383: shr rdx, 0x3c
    rdx = t113;

    // 0x142883387: mov r13, r9
    r13 = v8075;

    // 0x14288338c: shr r13, cl
    r13 = t114;

    // 0x14288338f: mov ecx, edx
    rcx = t115;

    // 0x142883391: shr r13, cl
    r13 = t116;

    // 0x142883394: xor r13, r9
    r13 = t117;

    // 0x142883397: imul r13, rdi
    r13 = t118;

    // 0x14288339b: xor r13, rsi
    r13 = t119;

    // 0x1428833a8: xor rdi, r13
    rdi = t120;

    // 0x1428833b5: mov r11, r15
    r11 = v8001;

    // 0x1428833b8: xor r11, r9
    r11 = t121;

    // 0x1428833bb: imul r11, r9
    r11 = t122;

    // 0x1428833bf: mov rdx, r11
    rdx = v8147;

    // 0x1428833c2: shr rdx, 0x3c
    rdx = t123;

    // 0x1428833c6: mov r13, r11
    r13 = v8147;

    // 0x1428833cb: shr r13, cl
    r13 = t124;

    // 0x1428833ce: mov ecx, edx
    rcx = t125;

    // 0x1428833d0: shr r13, cl
    r13 = t126;

    // 0x1428833d3: xor r13, r11
    r13 = t127;

    // 0x1428833d6: imul r13, r9
    r13 = t128;

    // 0x1428833da: xor r13, rsi
    r13 = t129;

    // 0x1428833e7: xor r9, r13
    r9 = t130;

    // 0x1428833ea: or r9, rdi
    r9 = t131;

    // 0x1428833f7: xor r15, rdi
    r15 = t132;

    // 0x1428833fa: imul r15, rdi
    r15 = t133;

    // 0x1428833fe: mov rdx, r15
    rdx = v8224;

    // 0x142883401: shr rdx, 0x3c
    rdx = t134;

    // 0x142883405: mov r11, r15
    r11 = v8224;

    // 0x14288340a: shr r11, cl
    r11 = t135;

    // 0x14288340d: mov ecx, edx
    rcx = t136;

    // 0x14288340f: shr r11, cl
    r11 = t137;

    // 0x142883412: xor r11, r15
    r11 = t138;

    // 0x142883415: imul r11, rdi
    r11 = t139;

    // 0x142883419: xor r11, rsi
    r11 = t140;

    // 0x142883426: xor rax, r11
    rax = t141;

    // 0x142883429: or rax, r9
    rax = t142;

    // 0x14288342c: not r10b
    r10 = t143;

    // 0x14288342f: setne al
    rax = t144;

    // 0x142883432: and al, r10b
    rax = t145;

    // 0x142883435: xor r12b, al
    r12 = t146;

    // 0x142883438: and r12b, bl
    r12 = t147;

    // 0x14288343b: xor r12b, al
    r12 = t148;

    // 0x142883448: sub rdx, r8
    rdx = t149;

    // 0x14288344b: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x142883452: lea rcx, [r8 + rax]
    rcx = t150;

    // 0x142883456: movzx eax, r12b
    rax = t151;

    // 0x14288345d: mov r15d, eax
    r15 = t151;

    // 0x142883467: add rdx, rcx
    rdx = v8336;

    // 0x14288346a: mov r10, rdx
    r10 = v8362;

    // 0x142883474: mov rax, qword ptr [rbp - 0x70]
    rax = v2835;

    // 0x14288348e: mov r11, qword ptr [rbp - 0x150]
    r11 = v3837;

    // 0x142883495: imul edx, r11d
    rdx = t152;

    // 0x142883499: lea edi, [rcx + rdx]
    rdi = t153;

    // 0x14288349c: add edi, 0xc662f909
    rdi = t154;

    // 0x1428834a2: mov edx, edi
    rdx = t154;

    // 0x1428834a4: shr edx, 0x1c
    rdx = t155;

    // 0x1428834af: shl edi, cl
    rdi = t154;

    // 0x1428834b1: or edi, edx
    rdi = t156;

    // 0x1428834bd: imul rdx, rdi
    rdx = t157;

    // 0x1428834cb: imul rsi, rdi
    rsi = t158;

    // 0x1428834e9: add rdi, rsi
    rdi = t159;

    // 0x1428834f1: add rdx, rdi
    rdx = v8474;

    // 0x1428834f4: sub rsi, rdi
    rsi = v8480;

    // 0x1428834fa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6500;

    // 0x142883501: mov r8, qword ptr [rbp - 0x10]
    r8 = v7126;

    // 0x142883516: add r11, rsi
    r11 = t160;

    // 0x142883519: add rdi, rsi
    rdi = v8523;

    // 0x14288351c: add rcx, rsi
    rcx = v8523;

    // 0x142883529: mov r9, qword ptr [rbp - 0x110]
    r9 = v2805;

    // 0x142883530: imul r8, r9
    r8 = t161;

    // 0x142883534: add r8, rsi
    r8 = t162;

    // 0x142883541: imul r12, r9
    r12 = t163;

    // 0x142883545: lea r13, [rsi + r9]
    r13 = t164;

    // 0x142883549: add r12, rsi
    r12 = t165;

    // 0x14288354c: mov rsi, r11
    rsi = v8557;

    // 0x142883554: add rdx, rsi
    rdx = v8515;

    // 0x142883557: sub rdi, rsi
    rdi = v8565;

    // 0x14288355a: sub rcx, rsi
    rcx = v8573;

    // 0x14288355d: sub r8, rsi
    r8 = v8589;

    // 0x142883560: sub r13, rsi
    r13 = v8603;

    // 0x142883563: sub r12, rsi
    r12 = v8605;

    // 0x142883566: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6768;

    // 0x14288356a: imul rdi, rbx
    rdi = v8627;

    // 0x14288356e: add rdx, rdi
    rdx = t166;

    // 0x142883571: sub rcx, rdi
    rcx = t167;

    // 0x142883574: sub r8, rdi
    r8 = t168;

    // 0x142883577: sub r13, rdi
    r13 = t169;

    // 0x14288357a: sub r12, rdi
    r12 = t170;

    // 0x14288357d: mov r14, qword ptr [rbp - 0x90]
    r14 = v6809;

    // 0x142883588: add rdx, rcx
    rdx = v8673;

    // 0x14288358b: sub r8, rcx
    r8 = v8689;

    // 0x14288358e: sub r13, rcx
    r13 = v8697;

    // 0x142883591: sub r12, rcx
    r12 = v8705;

    // 0x142883594: mov r9, qword ptr [rbp - 0x88]
    r9 = v7225;

    // 0x14288359b: imul r8, r9
    r8 = t171;

    // 0x14288359f: add rdx, r8
    rdx = t172;

    // 0x1428835a2: sub r13, r8
    r13 = t173;

    // 0x1428835a5: sub r12, r8
    r12 = t174;

    // 0x1428835a8: mov r11, qword ptr [rbp - 0x20]
    r11 = v7655;

    // 0x1428835b0: add rdx, r13
    rdx = v8757;

    // 0x1428835b3: sub r12, r13
    r12 = v8773;

    // 0x1428835be: add r12, rdx
    r12 = v8787;

    // 0x1428835c1: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2831;

    // 0x1428835cf: mov r12, rcx
    r12 = v8826;

    // 0x1428835d2: or r15, r11
    r15 = v8781;

    // 0x1428835e2: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2863;

    // 0x1428835e9: or r8, r15
    r8 = v8852;

    // 0x1428835f3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3022;

    // 0x1428835fa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6934;

    // 0x1428835fe: sub rsi, rcx
    rsi = v8888;

    // 0x142883609: mov r10, r9
    r10 = v8751;

    // 0x14288360c: or rdi, r9
    rdi = v8751;

    // 0x14288360f: or rdi, r14
    rdi = v8913;

    // 0x142883612: or rdi, r8
    rdi = v8920;

    // 0x142883615: mov rax, rsi
    rax = v8892;

    // 0x142883618: imul rax, rdi
    rax = t175;

    // 0x14288361c: mov rsi, rcx
    rsi = v8890;

    // 0x14288361f: add rax, rcx
    rax = v8936;

    // 0x142883629: mov r9, qword ptr [rbp - 0x168]
    r9 = v2818;

    // 0x142883630: sub rsi, r9
    rsi = t176;

    // 0x142883633: imul rsi, rbx
    rsi = v8963;

    // 0x142883641: imul r8, r9
    r8 = t177;

    // 0x142883645: add r9, rsi
    r9 = t178;

    // 0x142883648: mov rax, qword ptr [rbp - 0x98]
    rax = v7158;

    // 0x14288364f: sub rax, r9
    rax = t179;

    // 0x142883656: add rsi, rax
    rsi = v8971;

    // 0x142883659: add rax, r9
    rax = v8981;

    // 0x14288365c: sub r8, rsi
    r8 = t180;

    // 0x14288365f: imul r8, r10
    r8 = t181;

    // 0x142883663: add rsi, r8
    rsi = t182;

    // 0x142883666: add rax, r8
    rax = t183;

    // 0x142883669: neg rsi
    rsi = t184;

    // 0x142883670: add rax, rsi
    rax = v9039;

    // 0x142883678: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7927;

    // 0x14288367f: shl r8, 0x2a
    r8 = t185;

    // 0x142883683: add r8, qword ptr [rbp - 0xa0]
    r8 = t186;

    // 0x142883694: imul rsi, r8
    rsi = t187;

    // 0x142883698: mov r9, r8
    r9 = v9087;

    // 0x1428836a5: imul r8, r9
    r8 = t188;

    // 0x1428836a9: mov r9, qword ptr [rbp - 0x108]
    r9 = v2931;

    // 0x1428836b0: sub rsi, r9
    rsi = t189;

    // 0x1428836b7: sub r8, r9
    r8 = t190;

    // 0x1428836ba: add r9, rsi
    r9 = v9109;

    // 0x1428836bd: sub r8, rsi
    r8 = v9123;

    // 0x1428836c0: mov r13, qword ptr [rbp - 0x80]
    r13 = v8351;

    // 0x1428836c8: add r8, r9
    r8 = v9131;

    // 0x1428836d0: mov rsi, r11
    rsi = v8781;

    // 0x1428836d3: mov r11, qword ptr [rbp - 0x100]
    r11 = v2966;

    // 0x1428836ec: add r8, r11
    r8 = v9174;

    // 0x1428836f9: imul r9, r11
    r9 = t191;

    // 0x14288370b: add r11, r9
    r11 = v9196;

    // 0x142883712: add r11, r8
    r11 = v9186;

    // 0x14288371d: mov rax, qword ptr [rbp - 0x68]
    rax = v6500;

    // 0x142883721: mov rsi, rax
    rsi = v9237;

    // 0x142883749: mov r11, qword ptr [rbp - 0x170]
    r11 = v2994;

    // 0x142883750: sub rax, r11
    rax = t192;

    // 0x142883753: add rax, rsi
    rax = v9299;

    // 0x142883756: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7126;

    // 0x14288375a: mov rsi, rcx
    rsi = v9315;

    // 0x142883778: or rcx, rsi
    rcx = v9366;

    // 0x142883789: imul rax, rbx
    rax = v9307;

    // 0x142883797: imul r8, r11
    r8 = t193;

    // 0x14288379b: lea r9, [rax + r11]
    r9 = t194;

    // 0x14288379f: sub rsi, r9
    rsi = t195;

    // 0x1428837a6: add rax, rsi
    rax = v9386;

    // 0x1428837a9: add rsi, r9
    rsi = v9396;

    // 0x1428837ac: sub r8, rax
    r8 = t196;

    // 0x1428837af: imul r8, r10
    r8 = t197;

    // 0x1428837b3: add rax, r8
    rax = t198;

    // 0x1428837b6: add rsi, r8
    rsi = t199;

    // 0x1428837b9: neg rax
    rax = t200;

    // 0x1428837bc: mov rcx, r15
    rcx = v8852;

    // 0x1428837c3: add rsi, rax
    rsi = v9446;

    // 0x1428837d8: mov r11, qword ptr [rbp - 0x160]
    r11 = v3007;

    // 0x1428837df: sub rsi, r11
    rsi = v9487;

    // 0x1428837ff: sub r8, rsi
    r8 = v9509;

    // 0x142883802: add r9, r8
    r9 = v9511;

    // 0x14288380a: add rsi, r11
    rsi = v9489;

    // 0x14288380d: add rsi, r9
    rsi = v9527;

    // 0x142883810: mov r15, r9
    r15 = v9527;

    // 0x142883813: sub rdx, rsi
    rdx = v8861;

    // 0x142883823: sub r8, r15
    r8 = v9511;

    // 0x142883834: mov r15, r11
    r15 = v9489;

    // 0x142883845: imul r9, rbx
    r9 = v9559;

    // 0x14288384c: mov r15, r14
    r15 = v8713;

    // 0x142883853: add rdx, r8
    rdx = v9593;

    // 0x142883856: add r11, r8
    r11 = v9593;

    // 0x142883859: add r9, rsi
    r9 = v9589;

    // 0x14288385c: sub rdx, r15
    rdx = v9607;

    // 0x14288385f: sub r11, r15
    r11 = v9615;

    // 0x142883862: add r9, r15
    r9 = v9623;

    // 0x142883865: imul rdx, r10
    rdx = t201;

    // 0x142883869: sub r11, rdx
    r11 = t202;

    // 0x14288386c: add r9, rdx
    r9 = t203;

    // 0x142883879: add rdx, r9
    rdx = t204;

    // 0x142883880: mov rbx, rcx
    rbx = v9462;

    // 0x142883883: add rdx, r11
    rdx = v9677;

    // 0x14288388e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7160;

    // 0x142883892: or rdx, qword ptr [rbp - 0x50]
    rdx = t205;

    // 0x142883896: mov rax, qword ptr [rbp - 0xc0]
    rax = v6872;

    // 0x14288389d: or rax, rdx
    rax = t206;

    // 0x1428838a0: or rax, qword ptr [rbp - 0xe8]
    rax = v9721;

    // 0x1428838b1: imul rdx, rax
    rdx = t207;

    // 0x1428838bf: add rsi, rdx
    rsi = t208;

    // 0x1428838d2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8942;

    // 0x1428838eb: imul rdx, rax
    rdx = t209;

    // 0x1428838f9: add rsi, rdx
    rsi = t210;

    // 0x14288390c: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3048;

    // 0x142883913: mov rax, qword ptr [rbp - 0xd8]
    rax = v5141;

    // 0x14288391a: sub rsi, rax
    rsi = t211;

    // 0x142883927: add rdx, rsi
    rdx = t212;

    // 0x14288392a: imul rdx, rdi
    rdx = t213;

    // 0x14288393b: add rsi, rdx
    rsi = v9832;

    // 0x142883950: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3061;

    // 0x142883957: imul rsi, rdx
    rsi = t214;

    // 0x14288395f: add rsi, rdx
    rsi = v9867;

    // 0x142883971: mov ecx, dword ptr [rbp - 0x40]
    rcx = t151;

    // 0x142883974: or cl, al
    rcx = t215;

    // 0x142883976: movzx edi, cl
    rdi = t216;

    // 0x14288397c: mov r15, qword ptr [rbp - 0x198]
    r15 = v3074;

    // 0x142883983: mov rax, r15
    rax = v9921;

    // 0x1428839a5: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v3087;

    // 0x1428839b4: add r9, rdx
    r9 = v9938;

    // 0x1428839b7: add r9, r8
    r9 = v9931;

    // 0x1428839ba: add rax, r15
    rax = v9921;

    // 0x1428839d8: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3100;

    // 0x1428839df: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6517;

    // 0x1428839e6: sub rdx, rax
    rdx = t217;

    // 0x1428839e9: mov r15, qword ptr [rbp - 0x60]
    r15 = v6768;

    // 0x1428839ed: imul rdx, r15
    rdx = v10021;

    // 0x1428839f1: add rax, rdx
    rax = t218;

    // 0x1428839f4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7143;

    // 0x1428839f8: sub rsi, rax
    rsi = t219;

    // 0x1428839ff: add rax, rsi
    rax = v10035;

    // 0x142883a02: add rsi, rdx
    rsi = v10031;

    // 0x142883a05: neg rsi
    rsi = t220;

    // 0x142883a08: or rbx, r10
    rbx = v8911;

    // 0x142883a0b: imul rbx, rsi
    rbx = t221;

    // 0x142883a0f: add rbx, rax
    rbx = t222;

    // 0x142883a2b: mov r9, qword ptr [rbp - 0x38]
    r9 = v4443;

    // 0x142883a3d: sub rcx, rax
    rcx = v10127;

    // 0x142883a48: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7254;

    // 0x142883a4c: sub rdi, rdx
    rdi = v10143;

    // 0x142883a59: add rsi, rdi
    rsi = t223;

    // 0x142883a5c: imul rsi, r10
    rsi = t224;

    // 0x142883a60: mov r11, r10
    r11 = v8911;

    // 0x142883a63: add rdx, rsi
    rdx = v10163;

    // 0x142883a70: sub rdi, rdx
    rdi = t225;

    // 0x142883a73: mov r10, qword ptr [rbp - 0x20]
    r10 = v7655;

    // 0x142883a7b: add rdx, rdi
    rdx = v10169;

    // 0x142883a88: sub r8, rdx
    r8 = t226;

    // 0x142883a8b: add rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x142883a92: add rax, rcx
    rax = v10211;

    // 0x142883a95: add rax, rsi
    rax = t227;

    // 0x142883a98: add rax, rdi
    rax = v10227;

    // 0x142883aa5: add rcx, rax
    rcx = t228;

    // 0x142883aac: add rcx, r8
    rcx = v10245;

    // 0x142883add: add rcx, rdx
    rcx = v10288;

    // 0x142883ae5: sub rdx, rcx
    rdx = v10284;

    // 0x142883af2: add rsi, rdx
    rsi = v10310;

    // 0x142883af5: imul rsi, r15
    rsi = v10312;

    // 0x142883b0d: sub rdx, rdi
    rdx = v10324;

    // 0x142883b1d: imul r8, r11
    r8 = t229;

    // 0x142883b21: sub rdx, r8
    rdx = t230;

    // 0x142883b2e: add r9, rdx
    r9 = t231;

    // 0x142883b35: sub rdx, r9
    rdx = v10368;

    // 0x142883b42: add r11, rdx
    r11 = t232;

    // 0x142883b49: add rax, qword ptr [rbp - 0x118]
    rax = v2981;

    // 0x142883b50: add rax, rcx
    rax = v10412;

    // 0x142883b56: add rax, rdi
    rax = v10428;

    // 0x142883b59: add rax, r8
    rax = t233;

    // 0x142883b5c: add rax, r9
    rax = v10444;

    // 0x142883b5f: add rax, r11
    rax = v10452;

    // 0x142883b62: add rax, qword ptr [rbp - 0xb0]
    rax = t234;

    // 0x142883b73: add rcx, rax
    rcx = t235;

    // 0x142883b7d: pop rbp
    rbp = v2057;

    // 0x1403a4e19: mov rsp, r12
    rsp = v8850;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8818;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9059;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9153;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9218;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9468;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9691;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9751;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9766;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9795;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9846;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9877;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10092;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10518;

    // 0x14014ff7b: mov rax, rcx
    rax = v10512;

    // 0x14014ff88: mov r10, rsi
    r10 = v10646;

    // 0x14014ff8b: imul r10, r8
    r10 = t236;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10654;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t237;

    // 0x14014ff96: mov rcx, r10
    rcx = v10654;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t238;

    // 0x14014ff9d: shr rbx, cl
    rbx = t239;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10568;

    // 0x14014ffa3: xor rbx, r10
    rbx = t240;

    // 0x14014ffa6: imul rbx, r8
    rbx = t241;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t242;

    // 0x14014ffad: shl rax, 0x30
    rax = t243;

    // 0x14014ffb1: or rax, r9
    rax = t244;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t245;

    // 0x14014ffc9: neg rcx
    rcx = t246;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t247;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t248;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t249;

    // 0x14014fff8: imul rdx, rbx
    rdx = t250;

    // 0x140150003: sub r9, rdx
    r9 = t251;

    // 0x140150006: mov rdx, rax
    rdx = v10710;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x14046352e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14266792b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14266793c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142882286: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142882295: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x6c;
    *(uint8_t*)0x7fff001fed16 = 0x21;
    *(uint8_t*)0x7fff001fed15 = 0xd6;
    *(uint8_t*)0x7fff001fed14 = 0x2c;
    *(uint8_t*)0x7fff001fed13 = 0x6a;
    *(uint8_t*)0x7fff001fed12 = 0x5;
    *(uint8_t*)0x7fff001fed11 = 0x23;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x1428822a1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t336;
    *(uint8_t*)0x7fff001fed26 = t337;
    *(uint8_t*)0x7fff001fed25 = t338;
    *(uint8_t*)0x7fff001fed24 = t339;
    *(uint8_t*)0x7fff001fed23 = t340;
    *(uint8_t*)0x7fff001fed22 = t341;
    *(uint8_t*)0x7fff001fed21 = t342;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x1428822ad: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t343;
    *(uint8_t*)0x7fff001fecce = t344;
    *(uint8_t*)0x7fff001feccd = t345;
    *(uint8_t*)0x7fff001feccc = t346;
    *(uint8_t*)0x7fff001feccb = t347;
    *(uint8_t*)0x7fff001fecca = t348;
    *(uint8_t*)0x7fff001fecc9 = t349;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x1428822e0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xed67ed4b73c5761;

    // 0x1428822e9: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v2863;

    // 0x1428822fc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xed67ed4b73c5762;

    // 0x142882336: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x142882344: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v2966;

    // 0x142882359: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2981;

    // 0x142882367: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t357;
    *(uint8_t*)0x7fff001fecc6 = t358;
    *(uint8_t*)0x7fff001fecc5 = t359;
    *(uint8_t*)0x7fff001fecc4 = t360;
    *(uint8_t*)0x7fff001fecc3 = t361;
    *(uint8_t*)0x7fff001fecc2 = t362;
    *(uint8_t*)0x7fff001fecc1 = t363;
    *(uint64_t*)0x7fff001fecc0 = v2994;

    // 0x14288237c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3009;

    // 0x14288238a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t364;
    *(uint8_t*)0x7fff001fed46 = t365;
    *(uint8_t*)0x7fff001fed45 = t366;
    *(uint8_t*)0x7fff001fed44 = t367;
    *(uint8_t*)0x7fff001fed43 = t368;
    *(uint8_t*)0x7fff001fed42 = t369;
    *(uint8_t*)0x7fff001fed41 = t370;
    *(uint64_t*)0x7fff001fed40 = v3022;

    // 0x142882398: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3035;

    // 0x1428823a6: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t371;
    *(uint8_t*)0x7fff001fecae = t372;
    *(uint8_t*)0x7fff001fecad = t373;
    *(uint8_t*)0x7fff001fecac = t374;
    *(uint8_t*)0x7fff001fecab = t375;
    *(uint8_t*)0x7fff001fecaa = t376;
    *(uint8_t*)0x7fff001feca9 = t377;
    *(uint64_t*)0x7fff001feca8 = v3048;

    // 0x1428823b4: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t378;
    *(uint8_t*)0x7fff001feca6 = t379;
    *(uint8_t*)0x7fff001feca5 = t380;
    *(uint8_t*)0x7fff001feca4 = t381;
    *(uint8_t*)0x7fff001feca3 = t382;
    *(uint8_t*)0x7fff001feca2 = t383;
    *(uint8_t*)0x7fff001feca1 = t384;
    *(uint64_t*)0x7fff001feca0 = v3061;

    // 0x1428823c2: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3074;

    // 0x1428823d0: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3087;

    // 0x1428823de: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t385;
    *(uint8_t*)0x7fff001fec8e = t386;
    *(uint8_t*)0x7fff001fec8d = t387;
    *(uint8_t*)0x7fff001fec8c = t388;
    *(uint8_t*)0x7fff001fec8b = t389;
    *(uint8_t*)0x7fff001fec8a = t390;
    *(uint8_t*)0x7fff001fec89 = t391;
    *(uint64_t*)0x7fff001fec88 = v3100;

    // 0x14288240c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xab87911ab9090eca;

    // 0x142882412: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3143;

    // 0x142882423: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3158;

    // 0x142882443: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint8_t*)0x7fff001ff308 = 0x0;
    *(uint128_t*)0x7fff001ff300 = 0x0;

    // 0x14288246b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3187;

    // 0x14288247f: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint8_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint128_t*)0x7fff001ff310 = 0x0;

    // 0x142882496: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2911;

    // 0x1428824d0: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint16_t*)0x7fff001ff320 = 0x0;

    // 0x1428824f2: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3115;

    // 0x142882512: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3422;

    // 0x142882535: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3486;

    // 0x14288254c: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3007;

    // 0x142882556: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3536;

    // 0x14288257b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t392;
    *(uint8_t*)0x7fff001fed2e = t393;
    *(uint8_t*)0x7fff001fed2d = t394;
    *(uint8_t*)0x7fff001fed2c = t395;
    *(uint8_t*)0x7fff001fed2b = t396;
    *(uint8_t*)0x7fff001fed2a = t397;
    *(uint8_t*)0x7fff001fed29 = t398;
    *(uint64_t*)0x7fff001fed28 = v2931;

    // 0x142882589: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t399;
    *(uint8_t*)0x7fff001fed56 = t400;
    *(uint8_t*)0x7fff001fed55 = t401;
    *(uint8_t*)0x7fff001fed54 = t402;
    *(uint8_t*)0x7fff001fed53 = t403;
    *(uint8_t*)0x7fff001fed52 = t404;
    *(uint8_t*)0x7fff001fed51 = t405;
    *(uint64_t*)0x7fff001fed50 = v3609;

    // 0x142882597: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t406;

    // 0x14288259b: adc r8d, 0
    *(bytes<0>*)<sym> = t407;

    // 0x1428825df: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2937;

    // 0x1428825e6: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v3356;

    // 0x14288260e: cmp rax, rdx
    *(bytes<0>*)<sym> = v3791;

    // 0x142882634: lea eax, [r10 + rdx]
    *(bytes<0>*)<sym> = t408;

    // 0x14288263b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t409;
    *(uint8_t*)0x7fff001fece6 = t410;
    *(uint8_t*)0x7fff001fece5 = t411;
    *(uint8_t*)0x7fff001fece4 = t412;
    *(uint8_t*)0x7fff001fece3 = t413;
    *(uint8_t*)0x7fff001fece2 = t414;
    *(uint8_t*)0x7fff001fece1 = t415;
    *(uint64_t*)0x7fff001fece0 = v3837;

    // 0x142882652: and edx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x142882654: and eax, esi
    *(bytes<0>*)<sym> = t416;

    // 0x142882664: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3923;

    // 0x14288266e: mov r13d, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x142882671: shr r13d, 0x13
    *(bytes<0>*)<sym> = t418;

    // 0x142882678: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14288267e: cmp edx, edi
    *(bytes<0>*)<sym> = v3897;

    // 0x142882684: sub r13d, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x142882687: shl r13d, 0x13
    *(bytes<0>*)<sym> = t420;

    // 0x14288268b: or r13d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x142882698: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4024;

    // 0x1428826b9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4062;

    // 0x1428826f2: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x73;
    *(uint8_t*)0x7fff001fedc6 = 0x37;
    *(uint8_t*)0x7fff001fedc5 = 0x5b;
    *(uint8_t*)0x7fff001fedc4 = 0x55;
    *(uint8_t*)0x7fff001fedc3 = 0x37;
    *(uint8_t*)0x7fff001fedc2 = 0x59;
    *(uint8_t*)0x7fff001fedc1 = 0x67;
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x142882754: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4179;

    // 0x142882792: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4234;

    // 0x1428827eb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc5e0f73705c9c9cb;

    // 0x1428827f8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4443;

    // 0x142882941: cmp di, r8w
    *(bytes<0>*)<sym> = 0xf040;

    // 0x14288294c: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v4782;

    // 0x142882962: cmp di, r8w
    *(bytes<0>*)<sym> = 0xf001;

    // 0x14288296e: mov dword ptr [rdi + rbx], r13d
    *(uint8_t*)0x7fff001fed03 = t422;
    *(uint8_t*)0x7fff001fed02 = t423;
    *(uint8_t*)0x7fff001fed01 = t424;
    *(uint8_t*)0x7fff001fed00 = t425;
    *(uint32_t*)0x7fff001fed00 = v4014;

    // 0x1428829d1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5055;

    // 0x1428829ea: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5092;

    // 0x1428829f1: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5111;

    // 0x142882a0f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x3b;
    *(uint8_t*)0x7fff001fed5e = 0x11;
    *(uint8_t*)0x7fff001fed5d = 0xf5;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0xac;
    *(uint8_t*)0x7fff001fed5a = 0x5e;
    *(uint8_t*)0x7fff001fed59 = 0x97;
    *(uint64_t*)0x7fff001fed58 = v5141;

    // 0x142882a4d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5213;

    // 0x142882a93: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v5313;

    // 0x142882ace: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x51;
    *(uint8_t*)0x7fff001fecf6 = 0xd1;
    *(uint8_t*)0x7fff001fecf5 = 0xd9;
    *(uint8_t*)0x7fff001fecf4 = 0xf1;
    *(uint8_t*)0x7fff001fecf3 = 0xaa;
    *(uint8_t*)0x7fff001fecf2 = 0x30;
    *(uint8_t*)0x7fff001fecf1 = 0x93;
    *(uint64_t*)0x7fff001fecf0 = v5399;

    // 0x142882afb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5441;

    // 0x142882b91: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v5606;

    // 0x142882b9b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5625;

    // 0x142882bec: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5722;

    // 0x142882c46: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5821;

    // 0x142882c58: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5850;

    // 0x142882c63: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5017;

    // 0x142882c71: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5888;

    // 0x142882c78: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v5903;

    // 0x142882c7f: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5922;

    // 0x142882c89: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5941;

    // 0x142882cbe: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6017;

    // 0x142882cd5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6042;

    // 0x142882d48: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xdd;
    *(uint8_t*)0x7fff001fed66 = 0x97;
    *(uint8_t*)0x7fff001fed65 = 0xc5;
    *(uint8_t*)0x7fff001fed64 = 0x41;
    *(uint8_t*)0x7fff001fed63 = 0x7d;
    *(uint8_t*)0x7fff001fed62 = 0xe7;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v6166;

    // 0x142882dea: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6347;

    // 0x142882df6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6364;

    // 0x142882e47: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint64_t*)0x7fff001ff300 = v6455;

    // 0x142882e5f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x453920757352ff1f;

    // 0x142882e77: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6500;

    // 0x142882e90: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6517;

    // 0x142882ea5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6534;

    // 0x142882f1e: mov ecx, edx
    *(bytes<0>*)<sym> = t426;

    // 0x142882f55: mov ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x142882f6c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6768;

    // 0x142882f8e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6809;

    // 0x142882f99: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xfb;
    *(uint8_t*)0x7fff001fedf6 = 0x7a;
    *(uint8_t*)0x7fff001fedf5 = 0xf8;
    *(uint8_t*)0x7fff001fedf4 = 0xe1;
    *(uint64_t*)0x7fff001fedf0 = v6822;

    // 0x142882fc3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6872;

    // 0x142882fee: mov ecx, esi
    *(bytes<0>*)<sym> = t428;

    // 0x142882fff: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6934;

    // 0x142883015: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6951;

    // 0x142883035: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6998;

    // 0x14288306a: mov ecx, edx
    *(bytes<0>*)<sym> = t429;

    // 0x142883088: cmp r11, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1428830af: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7126;

    // 0x1428830c2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7143;

    // 0x1428830d2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7160;

    // 0x1428830fd: mov ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x142883102: movzx ecx, r8b
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x142883106: and r11d, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x142883109: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t435;
    *(uint8_t*)0x7fff001fedae = t436;
    *(uint8_t*)0x7fff001fedad = t437;
    *(uint8_t*)0x7fff001fedac = t438;
    *(uint8_t*)0x7fff001fedab = t439;
    *(uint8_t*)0x7fff001fedaa = t440;
    *(uint8_t*)0x7fff001feda9 = t441;
    *(uint64_t*)0x7fff001feda8 = v7225;

    // 0x14288311a: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v7254;

    // 0x1428831ae: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa8007bf572789562;

    // 0x1428831f8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x299e24001d3ae5f;

    // 0x1428831ff: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142883235: mov ecx, r11d
    *(bytes<0>*)<sym> = t449;

    // 0x142883245: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfb4af76c03caaf09;

    // 0x142883264: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7655;

    // 0x1428832a3: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7158;

    // 0x1428832b8: cmp rdx, rsi
    *(bytes<0>*)<sym> = t450;

    // 0x1428832d4: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1428832dc: cmp rdx, 1
    *(bytes<0>*)<sym> = t451;

    // 0x1428832e0: adc r15d, -1
    *(bytes<0>*)<sym> = t452;

    // 0x1428832eb: sub r15d, esi
    *(bytes<0>*)<sym> = t453;

    // 0x1428832f1: cmp rcx, r10
    *(bytes<0>*)<sym> = v7849;

    // 0x1428832f4: adc r15d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x1428832fe: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t455;
    *(uint8_t*)0x7fff001fed96 = t456;
    *(uint8_t*)0x7fff001fed95 = t457;
    *(uint8_t*)0x7fff001fed94 = t458;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v7875;

    // 0x142883308: shr edx, 0x15
    *(bytes<0>*)<sym> = t462;

    // 0x14288330b: and edx, 1
    *(bytes<0>*)<sym> = t463;

    // 0x142883312: cmp r10, r9
    *(bytes<0>*)<sym> = v7875;

    // 0x142883315: adc esi, 0
    *(bytes<0>*)<sym> = t464;

    // 0x142883318: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v7927;

    // 0x142883321: shr ebx, 0x15
    *(bytes<0>*)<sym> = t472;

    // 0x142883324: and ebx, 1
    *(bytes<0>*)<sym> = t473;

    // 0x142883360: mov ecx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x14288338f: mov ecx, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1428833ce: mov ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x14288340d: mov ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x142883456: movzx eax, r12b
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x14288345a: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t480;
    *(uint8_t*)0x7fff001fedf2 = t481;
    *(uint8_t*)0x7fff001fedf1 = t482;
    *(uint32_t*)0x7fff001fedf0 = v8339;

    // 0x14288346d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t483;
    *(uint8_t*)0x7fff001fed86 = t484;
    *(uint8_t*)0x7fff001fed85 = t485;
    *(uint8_t*)0x7fff001fed84 = t486;
    *(uint8_t*)0x7fff001fed83 = t487;
    *(uint8_t*)0x7fff001fed82 = t488;
    *(uint8_t*)0x7fff001fed81 = t489;
    *(uint64_t*)0x7fff001fed80 = v8362;

    // 0x142883495: imul edx, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x142883499: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t491;

    // 0x14288349c: add edi, 0xc662f909
    *(bytes<0>*)<sym> = t492;

    // 0x1428834a4: shr edx, 0x1c
    *(bytes<0>*)<sym> = t493;

    // 0x1428834b1: or edi, edx
    *(bytes<0>*)<sym> = t494;

    // 0x1428835b6: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8351;

    // 0x1428835c8: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v8370;

    // 0x1428835cb: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v8818;

    // 0x1428835ec: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8870;

    // 0x142883622: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t509;
    *(uint8_t*)0x7fff001fed46 = t510;
    *(uint8_t*)0x7fff001fed45 = t511;
    *(uint8_t*)0x7fff001fed44 = t512;
    *(uint8_t*)0x7fff001fed43 = t513;
    *(uint8_t*)0x7fff001fed42 = t514;
    *(uint8_t*)0x7fff001fed41 = t515;
    *(uint64_t*)0x7fff001fed40 = v8942;

    // 0x142883673: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t516;
    *(uint8_t*)0x7fff001fee76 = t517;
    *(uint8_t*)0x7fff001fee75 = t518;
    *(uint8_t*)0x7fff001fee74 = t519;
    *(uint8_t*)0x7fff001fee73 = t520;
    *(uint8_t*)0x7fff001fee72 = t521;
    *(uint8_t*)0x7fff001fee71 = t522;
    *(uint64_t*)0x7fff001fee70 = v9059;

    // 0x1428836cb: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t523;
    *(uint8_t*)0x7fff001fee96 = t524;
    *(uint8_t*)0x7fff001fee95 = t525;
    *(uint8_t*)0x7fff001fee94 = t526;
    *(uint8_t*)0x7fff001fee93 = t527;
    *(uint8_t*)0x7fff001fee92 = t528;
    *(uint8_t*)0x7fff001fee91 = t529;
    *(uint64_t*)0x7fff001fee90 = v9153;

    // 0x142883715: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t530;
    *(uint8_t*)0x7fff001feece = t531;
    *(uint8_t*)0x7fff001feecd = t532;
    *(uint8_t*)0x7fff001feecc = t533;
    *(uint8_t*)0x7fff001feecb = t534;
    *(uint8_t*)0x7fff001feeca = t535;
    *(uint8_t*)0x7fff001feec9 = t536;
    *(uint64_t*)0x7fff001feec8 = v9218;

    // 0x1428837c6: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t537;
    *(uint8_t*)0x7fff001fef2e = t538;
    *(uint8_t*)0x7fff001fef2d = t539;
    *(uint8_t*)0x7fff001fef2c = t540;
    *(uint8_t*)0x7fff001fef2b = t541;
    *(uint8_t*)0x7fff001fef2a = t542;
    *(uint8_t*)0x7fff001fef29 = t543;
    *(uint64_t*)0x7fff001fef28 = v9468;

    // 0x142883886: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t544;
    *(uint8_t*)0x7fff001fef36 = t545;
    *(uint8_t*)0x7fff001fef35 = t546;
    *(uint8_t*)0x7fff001fef34 = t547;
    *(uint8_t*)0x7fff001fef33 = t548;
    *(uint8_t*)0x7fff001fef32 = t549;
    *(uint8_t*)0x7fff001fef31 = t550;
    *(uint64_t*)0x7fff001fef30 = v9691;

    // 0x1428838ca: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9751;

    // 0x1428838d9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v9766;

    // 0x142883904: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9795;

    // 0x14288393e: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t558;
    *(uint8_t*)0x7fff001fef96 = t559;
    *(uint8_t*)0x7fff001fef95 = t560;
    *(uint8_t*)0x7fff001fef94 = t561;
    *(uint8_t*)0x7fff001fef93 = t562;
    *(uint8_t*)0x7fff001fef92 = t563;
    *(uint8_t*)0x7fff001fef91 = t564;
    *(uint64_t*)0x7fff001fef90 = v9846;

    // 0x142883976: movzx edi, cl
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x1428839c0: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v9877;

    // 0x1428839c8: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9968;

    // 0x1428839d0: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v9976;

    // 0x142883a12: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v10092;

    // 0x142883aaf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v10257;

    // 0x1403a4e1c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4e21;

    // 0x1403a4e29: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1403a4e2d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t588;
    *(uint8_t*)0x7fff001feff6 = t589;
    *(uint8_t*)0x7fff001feff5 = t590;
    *(uint8_t*)0x7fff001feff4 = t591;
    *(uint8_t*)0x7fff001feff3 = t592;
    *(uint8_t*)0x7fff001feff2 = t593;
    *(uint8_t*)0x7fff001feff1 = t594;
    *(uint64_t*)0x7fff001feff0 = v10524;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t595;
    *(uint8_t*)0x7fff001fefee = t596;
    *(uint8_t*)0x7fff001fefed = t597;
    *(uint8_t*)0x7fff001fefec = t598;
    *(uint8_t*)0x7fff001fefeb = t599;
    *(uint8_t*)0x7fff001fefea = t600;
    *(uint8_t*)0x7fff001fefe9 = t601;
    *(uint64_t*)0x7fff001fefe8 = v10532;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t602;
    *(uint8_t*)0x7fff001fefe6 = t603;
    *(uint8_t*)0x7fff001fefe5 = t604;
    *(uint8_t*)0x7fff001fefe4 = t605;
    *(uint8_t*)0x7fff001fefe3 = t606;
    *(uint8_t*)0x7fff001fefe2 = t607;
    *(uint8_t*)0x7fff001fefe1 = t608;
    *(uint64_t*)0x7fff001fefe0 = v10564;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t609;
    *(uint8_t*)0x7fff001fefde = t610;
    *(uint8_t*)0x7fff001fefdd = t611;
    *(uint8_t*)0x7fff001fefdc = t612;
    *(uint8_t*)0x7fff001fefdb = t613;
    *(uint8_t*)0x7fff001fefda = t614;
    *(uint8_t*)0x7fff001fefd9 = t615;
    *(uint64_t*)0x7fff001fefd8 = v10562;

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
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;
```
