# Devirtualized pseudocode — chain driver_1403c4712

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4712` |
| seed | `0xf91b53b85cec4873` |
| insns_emulated | `4000` |
| expected_insns | `1878` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1778 |
| raw mem_writes | 5584 |
| stmts after lifting | 3396 |
| constant-only writes before fold | 1991 |
| constant-only writes after fold  | 1991 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 1304 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255e2
```

## CSE common sub-expressions

```
    t1 = (v6715 * v2818)
    t2 = concat(0xa49f3d, (0xe1 & extract<7:0>(v6717)))
    t3 = concat(0xa49f3d, (0x2 * (0xe1 & extract<7:0>(v6717))))
    t4 = zext<?>(v6825)
    t5 = concat(extract<63:8>(v6826), (extract<7:0>((v6790 + v6717)) - (0x2 * (0xe1 & extract<7:0>(v6717)))))
    t6 = concat(extract<63:8>(v6830), (extract<7:0>((v6790 + v6717)) & 0x1f))
    t7 = zext<?>(v6856)
    t8 = concat(extract<63:8>(v6857), (extract<7:0>(v6828) >> 0x5))
    t9 = zext<?>(v6877)
   t10 = concat(extract<63:8>(v6878), (extract<7:0>(v6877) >> 0x4))
   t11 = concat(0xa49f3d, ((0x7 + (extract<7:0>(v6828) >> 0x5)) + zext<?>(v6905)))
   t12 = concat(extract<63:8>(v6826), ((extract<7:0>((v6790 + v6717)) - (0x2 * (0xe1 & extract<7:0>(v6717)))) & 0x1f))
   t13 = concat(0xa49f3d, (((0x7 + (extract<7:0>(v6828) >> 0x5)) + zext<?>(v6905)) - ((extract<7:0>(v6877) >> 0x4) + zext<?>(v6928))))
   t14 = concat(0xa49f3d, ((((0x7 + (extract<7:0>(v6828) >> 0x5)) + zext<?>(v6905)) - ((extract<7:0>(v6877) >> 0x4) + zext<?>(v6928))) << 0x5))
   t15 = concat(0xa49f3d, (((((0x7 + (extract<7:0>(v6828) >> 0x5)) + zext<?>(v6905)) - ((extract<7:0>(v6877) >> 0x4) + zext<?>(v6928))) << 0x5) | ((extract<7:0>((v6790 + v6717)) - (0x2 * (0xe1 & extract<7:0>(v6717)))) & 0x1f)))
   t16 = zext<?>(v6972)
   t17 = zext<?>(v6978)
   t18 = zext<?>(v6983)
   t19 = zext<?>(v6991)
   t20 = zext<?>(v7000)
   t21 = zext<?>(v7005)
   t22 = zext<?>(v7016)
   t23 = zext<?>(v7024)
   t24 = zext<?>(v7036)
   t25 = concat(0x0, (((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v7061)
   t27 = zext<?>(v7072)
   t28 = concat(extract<63:16>(v7062), (extract<15:0>(v7061) - zext<?>(v7082)))
   t29 = zext<?>(v7096)
   t30 = zext<?>(v7099)
   t31 = zext<?>(v7107)
   t32 = zext<?>(v7115)
   t33 = zext<?>(v7123)
   t34 = concat(extract<63:8>(v7025), ((v7136 == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, ((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7136 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, (((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7136 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7123)))
   t37 = concat(0x0, ((((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7136 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7123)) - zext<?>(v7157)))
   t38 = zext<?>(v7172)
   t39 = zext<?>(v7175)
   t40 = zext<?>(v7185)
   t41 = zext<?>(v7193)
   t42 = zext<?>(v7251)
   t43 = zext<?>(v7256)
   t44 = zext<?>(v7266)
   t45 = concat(extract<63:16>(v7267), (extract<15:0>(v7266) + zext<?>(v7276)))
   t46 = zext<?>(v7290)
   t47 = zext<?>(v7298)
   t48 = zext<?>(v7306)
   t49 = zext<?>(v7314)
   t50 = zext<?>(v7322)
   t51 = concat(extract<63:8>(v7323), (extract<7:0>(v7322) + zext<?>(v7332)))
   t52 = zext<?>(v7346)
   t53 = zext<?>(v7355)
   t54 = zext<?>(v7358)
   t55 = zext<?>(v7366)
   t56 = zext<?>(v8334)
   t57 = (v8339 ^ v8337)
   t58 = (v8343 * v8337)
   t59 = (v8354 >> 0x3c)
   t60 = (v8363 >> 0x20)
   t61 = (v8365 >> (zext<64>(extract<7:0>(v8356)) & 0x3f))
   t62 = (v8372 ^ v8350)
   t63 = (v8397 * v8337)
   t64 = (v8410 ^ v8408)
   t65 = (v8412 * v8408)
   t66 = (v8423 >> 0x3c)
   t67 = (v8432 >> 0x20)
   t68 = (v8434 >> (zext<64>(extract<7:0>(v8425)) & 0x3f))
   t69 = (v8441 ^ v8419)
   t70 = (v8448 * v8408)
   t71 = (v8404 ^ v8455)
   t72 = (v8466 ^ v8459)
   t73 = (v8477 ^ v8475)
   t74 = (v8479 * v8475)
   t75 = (v8490 >> 0x3c)
   t76 = (v8499 >> 0x20)
   t77 = (v8501 >> (zext<64>(extract<7:0>(v8492)) & 0x3f))
   t78 = (v8508 ^ v8486)
   t79 = (v8515 * v8475)
   t80 = (v8522 ^ v8455)
   t81 = (v8533 ^ v8526)
   t82 = (v8535 | v8468)
   t83 = concat(0x0, ((v8554 == 1) ? 0x1 : 0x0))
   t84 = (v8560 ^ v8558)
   t85 = (v8575 * v8558)
   t86 = (v8586 >> 0x3c)
   t87 = (v8595 >> 0x20)
   t88 = (v8597 >> (zext<64>(extract<7:0>(v8588)) & 0x3f))
   t89 = (v8604 ^ v8582)
   t90 = (v8611 * v8558)
   t91 = (v8618 ^ v8455)
   t92 = concat(0x0, ((v8637 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v8643)
   t94 = (v8379 | v8644)
   t95 = (v8684 * v8651)
   t96 = (v8706 ^ v8704)
   t97 = (v8708 * v8704)
   t98 = (v8719 >> 0x3c)
   t99 = (v8728 >> 0x20)
  t100 = (v8730 >> (zext<64>(extract<7:0>(v8721)) & 0x3f))
  t101 = (v8737 ^ v8715)
  t102 = (v8744 * v8704)
  t103 = (v8751 ^ v8455)
  t104 = -(v8773)
  t105 = (v8791 - v8696)
  t106 = (v8809 + v8801)
  t107 = (v8912 - v8696)
  t108 = (v8938 + v8930)
  t109 = (v8965 - v8948)
  t110 = (v8985 ^ v8981)
  t111 = (v8987 * v8981)
  t112 = (v8998 >> 0x3c)
  t113 = (v9007 >> 0x20)
  t114 = (v9009 >> (zext<64>(extract<7:0>(v9000)) & 0x3f))
  t115 = (v9023 + v8973)
  t116 = (v9016 ^ v8994)
  t117 = (v9033 * v8981)
  t118 = (v9046 ^ v9044)
  t119 = (v9048 * v9044)
  t120 = (v9059 >> 0x3c)
  t121 = (v9068 >> 0x20)
  t122 = (v9070 >> (zext<64>(extract<7:0>(v9061)) & 0x3f))
  t123 = (v9077 ^ v9055)
  t124 = (v9084 * v9044)
  t125 = (v9040 ^ v9091)
  t126 = (v9104 ^ v9102)
  t127 = (v9106 * v9102)
  t128 = (v9117 >> 0x3c)
  t129 = (v9126 >> 0x20)
  t130 = (v9128 >> (zext<64>(extract<7:0>(v9119)) & 0x3f))
  t131 = (v9142 ^ v9095)
  t132 = (v9135 ^ v9113)
  t133 = (v9151 * v9102)
  t134 = (v9158 ^ v9091)
  t135 = (v9169 ^ v9162)
  t136 = (v9171 | v9144)
  t137 = concat(extract<63:8>(v9206), ((v9211 == 1) ? 0x1 : 0x0))
  t138 = (v9217 ^ v9215)
  t139 = (v9219 * v9215)
  t140 = (v9230 >> 0x3c)
  t141 = (v9239 >> 0x20)
  t142 = (v9241 >> (zext<64>(extract<7:0>(v9232)) & 0x3f))
  t143 = (v9248 ^ v9226)
  t144 = (v9255 * v9215)
  t145 = concat(0x0, (0x1 & ((v9211 == 1) ? 0x1 : 0x0)))
  t146 = (v9262 ^ v9091)
  t147 = concat(0x0, ((v9288 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v9295)
  t149 = zext<?>(v9298)
  t150 = (v9321 ^ v9319)
  t151 = (v9323 * v9319)
  t152 = (v9334 >> 0x3c)
  t153 = (v9343 >> 0x20)
  t154 = (v9345 >> (zext<64>(extract<7:0>(v9336)) & 0x3f))
  t155 = (v9352 ^ v9330)
  t156 = (v9359 * v9319)
  t157 = (v9366 ^ v9091)
  t158 = (v9388 - v8696)
  t159 = (v9406 - v8948)
  t160 = (v9414 - v9202)
  t161 = (v9430 + v9422)
  t162 = (v8696 + v2792)
  t163 = (v9448 + v8948)
  t164 = (v9456 + v9202)
  t165 = (v9472 + v9464)
  t166 = (v9432 * v9306)
  t167 = (v9474 + v9482)
  t168 = (v9530 * v9532)
  t169 = (v9538 & 0xffffffffffffff00)
  t170 = (v9571 | v9540)
  t171 = (v9580 * v9547)
  t172 = (v9586 * v9547)
  t173 = (v9592 * v9594)
  t174 = (v9534 + v9582)
  t175 = (v9594 * v9573)
  t176 = (v9642 * v9573)
  t177 = (v9648 * v9532)
  t178 = (v9656 * v9650)
  t179 = (v9638 + v9630)
  t180 = (v9644 + v9630)
  t181 = (v9652 + v9630)
  t182 = (v9777 + v9630)
  t183 = (v9622 * v9787)
  t184 = (v9614 + v9789)
  t185 = (v9706 - v9789)
  t186 = (v9714 - v9789)
  t187 = (v9722 - v9789)
  t188 = (v9769 - v9789)
  t189 = (v9779 - v9789)
  t190 = (v9893 + v9927)
  t191 = (v9909 - v9927)
  t192 = (v9917 - v9927)
  t193 = (v9931 + v9955)
  t194 = (v9947 - v9955)
  t195 = (v9967 * v9299)
  t196 = (v9975 + v9959)
  t197 = (v9998 * v10000)
  t198 = (v10006 * v10000)
  t199 = (v10012 + v10008)
  t200 = (v10034 * v10036)
  t201 = (v10038 + v10042)
  t202 = (v10058 * v10050)
  t203 = -(v10064)
  t204 = (v10026 + v10084)
  t205 = (v10050 - v10084)
  t206 = (v10102 * v10036)
  t207 = (v10108 + v10042)
  t208 = (v10104 + v10042)
  t209 = (v10110 - v10060)
  t210 = (v10118 - v10060)
  t211 = (v10086 + v10165)
  t212 = (v10142 - v10165)
  t213 = (v10150 - v10165)
  t214 = (v10171 + v10197)
  t215 = (v10187 - v10197)
  t216 = (v10209 * v10217)
  t217 = (v10219 + v10201)
  t218 = (v10231 * v10233)
  t219 = (v10235 + v10245)
  t220 = (v10293 * v10233)
  t221 = (v10295 + v10245)
  t222 = (v10317 * v10285)
  t223 = (v10285 - v10319)
  t224 = (v10323 - v10319)
  t225 = (v10331 - v10319)
  t226 = (v10319 + v10283)
  t227 = -(v10339)
  t228 = (v10401 - v10425)
  t229 = (v10409 - v10425)
  t230 = (v10417 + v10425)
  t231 = (v10437 - v10453)
  t232 = (v10445 + v10453)
  t233 = (v10475 + v10467)
  t234 = (v10459 * v10217)
  t235 = (v10477 + v10487)
  t236 = (v10724 | v8644)
  t237 = (v10726 | v7968)
  t238 = (v10733 | v10717)
  t239 = (v10747 | v8379)
  t240 = (v10763 * v10765)
  t241 = (v10754 * v10765)
  t242 = (v10777 * v10775)
  t243 = (v10779 + v10767)
  t244 = (v10791 * v10765)
  t245 = (v10793 + v9686)
  t246 = (v10771 * v10761)
  t247 = (v10809 + v10797)
  t248 = (v10765 * v10775)
  t249 = (v10811 + v10805)
  t250 = (v10819 + v10805)
  t251 = (v10783 + v10839)
  t252 = (v10831 - v10839)
  t253 = (v10851 * v10485)
  t254 = (v10859 + v10843)
  t255 = concat(extract<63:8>(v11323), 0x0)
  t256 = zext<?>(v11660)
  t257 = (v11661 | v11652)
  t258 = (v11670 * v11663)
  t259 = (v11676 * v11663)
  t260 = (v11682 * v11663)
  t261 = (v11716 * v11489)
  t262 = (v11708 + v11786)
  t263 = (v11740 - v11786)
  t264 = (v11756 - v11786)
  t265 = (v11770 - v11786)
  t266 = (v11778 - v11786)
  t267 = (v11834 + v11866)
  t268 = (v11850 - v11866)
  t269 = (v11858 - v11866)
  t270 = (v11870 + v11894)
  t271 = (v11886 - v11894)
  t272 = (v11906 * v11625)
  t273 = (v11914 + v11898)
  t274 = (v11939 * v11941)
  t275 = (v11943 + v11947)
  t276 = (v11957 * v11941)
  t277 = (v11963 * v11489)
  t278 = (v11941 * v11983)
  t279 = (v11947 * v11995)
  t280 = -(v11975)
  t281 = (v12005 + v11943)
  t282 = (v12021 + v11943)
  t283 = (v12001 - v11975)
  t284 = (v12037 + v11943)
  t285 = (v12057 + v11943)
  t286 = (v11985 + v11975)
  t287 = (v11949 - v11975)
  t288 = (v12143 + v12179)
  t289 = (v12161 - v12179)
  t290 = (v12169 - v12179)
  t291 = (v12183 + v12207)
  t292 = (v12199 - v12207)
  t293 = (v12219 * v11918)
  t294 = (v12227 + v12211)
  t295 = (v12266 * v11489)
  t296 = -(v12286)
  t297 = (v12300 - v12278)
  t298 = (v12320 + v12318)
  t299 = (v12334 - v12278)
  t300 = (v12362 + v12360)
  t301 = (v12376 - v12278)
  t302 = (v12394 - v12372)
  t303 = (v12412 + v12410)
  t304 = (v12278 + v2792)
  t305 = (v12414 * v11918)
  t306 = (v12438 + v12372)
  t307 = (v12458 + v12450)
  t308 = (v12460 + v12446)
  t309 = (v12501 * v11489)
  t310 = -(v12503)
  t311 = (v12499 + v12521)
  t312 = (v12521 - v12537)
  t313 = (v12549 + v12541)
  t314 = (v12541 - v12559)
  t315 = (v12563 * v11918)
  t316 = (v12575 + v12503)
  t317 = (v12591 + v12537)
  t318 = (v12599 + v12559)
  t319 = (v12607 + v12571)
  t320 = (v12623 + v12615)
  t321 = (v12625 + v9486)
  t322 = (v12807 * v12805)
  t323 = (v12813 >> 0x20)
  t324 = (v12822 >> 0x3c)
  t325 = (v12815 >> (zext<64>(extract<7:0>(v12824)) & 0x3f))
  t326 = (v12831 ^ v12809)
  t327 = (v12840 * v12805)
  t328 = (v12847 ^ v12801)
  t329 = (v12803 << 0x30)
  t330 = (v12858 | v12697)
  t331 = (v12872 * v12851)
  t332 = -(v12874)
  t333 = (v12890 * v12851)
  t334 = (v12896 ^ v12801)
  t335 = (v12898 ^ v12892)
  t336 = (v12912 * v12851)
  t337 = (v12918 - v12914)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2058)
  t360 = extract<55:48>(v2058)
  t361 = extract<47:40>(v2058)
  t362 = extract<39:32>(v2058)
  t363 = extract<31:24>(v2058)
  t364 = extract<23:16>(v2058)
  t365 = extract<15:8>(v2058)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2403)
  t402 = extract<55:48>(v2403)
  t403 = extract<47:40>(v2403)
  t404 = extract<39:32>(v2403)
  t405 = extract<31:24>(v2403)
  t406 = extract<23:16>(v2403)
  t407 = extract<15:8>(v2403)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2049)
  t416 = extract<55:48>(v2049)
  t417 = extract<47:40>(v2049)
  t418 = extract<39:32>(v2049)
  t419 = extract<31:24>(v2049)
  t420 = extract<23:16>(v2049)
  t421 = extract<15:8>(v2049)
  t422 = extract<63:56>(v2805)
  t423 = extract<55:48>(v2805)
  t424 = extract<47:40>(v2805)
  t425 = extract<39:32>(v2805)
  t426 = extract<31:24>(v2805)
  t427 = extract<23:16>(v2805)
  t428 = extract<15:8>(v2805)
  t429 = extract<63:56>(v2818)
  t430 = extract<55:48>(v2818)
  t431 = extract<47:40>(v2818)
  t432 = extract<39:32>(v2818)
  t433 = extract<31:24>(v2818)
  t434 = extract<23:16>(v2818)
  t435 = extract<15:8>(v2818)
  t436 = extract<63:56>(v2846)
  t437 = extract<55:48>(v2846)
  t438 = extract<47:40>(v2846)
  t439 = extract<39:32>(v2846)
  t440 = extract<31:24>(v2846)
  t441 = extract<23:16>(v2846)
  t442 = extract<15:8>(v2846)
  t443 = extract<63:56>(v3013)
  t444 = extract<55:48>(v3013)
  t445 = extract<47:40>(v3013)
  t446 = extract<39:32>(v3013)
  t447 = extract<31:24>(v3013)
  t448 = extract<23:16>(v3013)
  t449 = extract<15:8>(v3013)
  t450 = extract<63:56>(v3052)
  t451 = extract<55:48>(v3052)
  t452 = extract<47:40>(v3052)
  t453 = extract<39:32>(v3052)
  t454 = extract<31:24>(v3052)
  t455 = extract<23:16>(v3052)
  t456 = extract<15:8>(v3052)
  t457 = extract<63:56>(v3065)
  t458 = extract<55:48>(v3065)
  t459 = extract<47:40>(v3065)
  t460 = extract<39:32>(v3065)
  t461 = extract<31:24>(v3065)
  t462 = extract<23:16>(v3065)
  t463 = extract<15:8>(v3065)
  t464 = extract<63:56>(v3078)
  t465 = extract<55:48>(v3078)
  t466 = extract<47:40>(v3078)
  t467 = extract<39:32>(v3078)
  t468 = extract<31:24>(v3078)
  t469 = extract<23:16>(v3078)
  t470 = extract<15:8>(v3078)
  t471 = extract<31:0>((v6790 + v6717))
  t472 = extract<31:0>(v6828)
  t473 = (0xa49f3de1 & extract<31:0>(v6828))
  t474 = extract<63:56>(v6828)
  t475 = extract<55:48>(v6828)
  t476 = extract<47:40>(v6828)
  t477 = extract<39:32>(v6828)
  t478 = extract<31:24>(v6828)
  t479 = extract<23:16>(v6828)
  t480 = extract<15:8>(v6828)
  t481 = ((extract<7:0>((v6790 + v6717)) & 0x1f) - 0x1)
  t482 = ((extract<7:0>((v6790 + v6717)) & 0x1f) - ((extract<7:0>((v6790 + v6717)) - (0x2 * (0xe1 & extract<7:0>(v6717)))) & 0x1f))
  t483 = (((((0x7 + (extract<7:0>(v6828) >> 0x5)) + zext<?>(v6905)) - ((extract<7:0>(v6877) >> 0x4) + zext<?>(v6928))) << 0x5) | ((extract<7:0>((v6790 + v6717)) - (0x2 * (0xe1 & extract<7:0>(v6717)))) & 0x1f))
  t484 = concat(v6784, v6785, v6786, v6969)
  t485 = extract<7:0>(v6828)
  t486 = zext<?>(v6977)
  t487 = (v6978 & v6972)
  t488 = (v6983 + v6983)
  t489 = extract<31:0>((v6973 + v6979))
  t490 = (v7000 - v6991)
  t491 = (v7000 & 0x3fff)
  t492 = (v7005 & 0x3fff)
  t493 = (v6972 >> 0xe)
  t494 = (extract<15:0>(v6978) - extract<15:0>(v7016))
  t495 = (v7036 + extract<31:0>(v7059))
  t496 = (v7061 & 0x3fff)
  t497 = (extract<15:0>(v7016) - extract<15:0>(v7024))
  t498 = extract<31:0>(v7088)
  t499 = (extract<31:0>(v7088) << 0xe)
  t500 = (v7099 | v7024)
  t501 = (v7096 & 0x3fff)
  t502 = (v6972 >> 0x1c)
  t503 = (extract<15:0>(v7072) - extract<15:0>(v7115))
  t504 = ((((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7136 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7123)) - zext<?>(v7157))
  t505 = zext<?>(v7171)
  t506 = (v7172 << 0x1c)
  t507 = (v7107 & 0xfffffff)
  t508 = (v7185 | v7175)
  t509 = extract<31:24>(v7193)
  t510 = extract<23:16>(v7193)
  t511 = extract<15:8>(v7193)
  t512 = extract<7:0>(v7193)
  t513 = extract<31:0>((0x1 + v7249))
  t514 = (v7251 & 0x3fff)
  t515 = (v7193 >> 0xe)
  t516 = (extract<15:0>(v7256) - 0x1)
  t517 = (v7251 | extract<31:0>(v7282))
  t518 = (extract<31:0>(v7282) << 0xe)
  t519 = (v7298 | v7256)
  t520 = (v7290 & 0x3fff)
  t521 = (v7193 >> 0x1c)
  t522 = (extract<15:0>(v7314) - 0x1)
  t523 = (v7306 & 0xfffffff)
  t524 = (extract<7:0>(v7322) + zext<?>(v7332))
  t525 = zext<?>(v7354)
  t526 = (v7355 << 0x1c)
  t527 = (v7346 | v7358)
  t528 = extract<63:56>(v7367)
  t529 = extract<55:48>(v7367)
  t530 = extract<47:40>(v7367)
  t531 = extract<39:32>(v7367)
  t532 = extract<31:24>(v7366)
  t533 = extract<23:16>(v7366)
  t534 = extract<15:8>(v7366)
  t535 = extract<7:0>(v7366)
  t536 = zext<?>(v6893)
  t537 = extract<63:56>(v8341)
  t538 = extract<55:48>(v8341)
  t539 = extract<47:40>(v8341)
  t540 = extract<39:32>(v8341)
  t541 = extract<31:24>(v8334)
  t542 = extract<23:16>(v8334)
  t543 = extract<15:8>(v8334)
  t544 = (v8622 - v8629)
  t545 = (extract<31:0>(v8641) & extract<31:0>(v8556))
  t546 = extract<63:56>(v8651)
  t547 = extract<55:48>(v8651)
  t548 = extract<47:40>(v8651)
  t549 = extract<39:32>(v8651)
  t550 = extract<31:24>(v8651)
  t551 = extract<23:16>(v8651)
  t552 = extract<15:8>(v8651)
  t553 = extract<63:56>(v8644)
  t554 = extract<55:48>(v8644)
  t555 = extract<47:40>(v8644)
  t556 = extract<39:32>(v8644)
  t557 = extract<31:24>(v8643)
  t558 = extract<23:16>(v8643)
  t559 = extract<15:8>(v8643)
  t560 = extract<63:56>(v8755)
  t561 = extract<55:48>(v8755)
  t562 = extract<47:40>(v8755)
  t563 = extract<39:32>(v8755)
  t564 = extract<31:24>(v8755)
  t565 = extract<23:16>(v8755)
  t566 = extract<15:8>(v8755)
  t567 = (v9273 - v9280)
  t568 = (0x1 & ((v9211 == 1) ? 0x1 : 0x0))
  t569 = zext<?>(v9294)
  t570 = (extract<31:0>(v9292) & v9295)
  t571 = extract<63:56>(v9299)
  t572 = extract<55:48>(v9299)
  t573 = extract<47:40>(v9299)
  t574 = extract<39:32>(v9299)
  t575 = extract<31:24>(v9298)
  t576 = extract<23:16>(v9298)
  t577 = extract<15:8>(v9298)
  t578 = extract<63:56>(v9370)
  t579 = extract<55:48>(v9370)
  t580 = extract<47:40>(v9370)
  t581 = extract<39:32>(v9370)
  t582 = extract<31:24>(v9370)
  t583 = extract<23:16>(v9370)
  t584 = extract<15:8>(v9370)
  t585 = extract<63:56>(v9486)
  t586 = extract<55:48>(v9486)
  t587 = extract<47:40>(v9486)
  t588 = extract<39:32>(v9486)
  t589 = extract<31:24>(v9486)
  t590 = extract<23:16>(v9486)
  t591 = extract<15:8>(v9486)
  t592 = extract<63:56>(v9979)
  t593 = extract<55:48>(v9979)
  t594 = extract<47:40>(v9979)
  t595 = extract<39:32>(v9979)
  t596 = extract<31:24>(v9979)
  t597 = extract<23:16>(v9979)
  t598 = extract<15:8>(v9979)
  t599 = extract<63:56>(v10491)
  t600 = extract<55:48>(v10491)
  t601 = extract<47:40>(v10491)
  t602 = extract<39:32>(v10491)
  t603 = extract<31:24>(v10491)
  t604 = extract<23:16>(v10491)
  t605 = extract<15:8>(v10491)
  t606 = extract<63:56>(v10863)
  t607 = extract<55:48>(v10863)
  t608 = extract<47:40>(v10863)
  t609 = extract<39:32>(v10863)
  t610 = extract<31:24>(v10863)
  t611 = extract<23:16>(v10863)
  t612 = extract<15:8>(v10863)
  t613 = extract<63:56>(v11262)
  t614 = extract<55:48>(v11262)
  t615 = extract<47:40>(v11262)
  t616 = extract<39:32>(v11262)
  t617 = extract<31:24>(v11262)
  t618 = extract<23:16>(v11262)
  t619 = extract<15:8>(v11262)
  t620 = extract<63:56>(v11275)
  t621 = extract<55:48>(v11275)
  t622 = extract<47:40>(v11275)
  t623 = extract<39:32>(v11275)
  t624 = extract<31:24>(v11275)
  t625 = extract<23:16>(v11275)
  t626 = extract<15:8>(v11275)
  t627 = extract<63:56>(v10223)
  t628 = extract<55:48>(v10223)
  t629 = extract<47:40>(v10223)
  t630 = extract<39:32>(v10223)
  t631 = extract<31:24>(v10223)
  t632 = extract<23:16>(v10223)
  t633 = extract<15:8>(v10223)
  t634 = extract<63:56>(v11299)
  t635 = extract<55:48>(v11299)
  t636 = extract<47:40>(v11299)
  t637 = extract<39:32>(v11299)
  t638 = extract<31:24>(v11299)
  t639 = extract<23:16>(v11299)
  t640 = extract<15:8>(v11299)
  t641 = extract<63:56>(v11323)
  t642 = extract<55:48>(v11323)
  t643 = extract<47:40>(v11323)
  t644 = extract<39:32>(v11323)
  t645 = extract<31:24>(v11323)
  t646 = extract<23:16>(v11323)
  t647 = extract<15:8>(v11323)
  t648 = zext<?>(v11659)
  t649 = extract<63:56>(v11920)
  t650 = extract<55:48>(v11920)
  t651 = extract<47:40>(v11920)
  t652 = extract<39:32>(v11920)
  t653 = extract<31:24>(v11920)
  t654 = extract<23:16>(v11920)
  t655 = extract<15:8>(v11920)
  t656 = extract<63:56>(v12231)
  t657 = extract<55:48>(v12231)
  t658 = extract<47:40>(v12231)
  t659 = extract<39:32>(v12231)
  t660 = extract<31:24>(v12231)
  t661 = extract<23:16>(v12231)
  t662 = extract<15:8>(v12231)
  t663 = extract<63:56>(v12468)
  t664 = extract<55:48>(v12468)
  t665 = extract<47:40>(v12468)
  t666 = extract<39:32>(v12468)
  t667 = extract<31:24>(v12468)
  t668 = extract<23:16>(v12468)
  t669 = extract<15:8>(v12468)
  t670 = extract<63:56>(v12679)
  t671 = extract<55:48>(v12679)
  t672 = extract<47:40>(v12679)
  t673 = extract<39:32>(v12679)
  t674 = extract<31:24>(v12679)
  t675 = extract<23:16>(v12679)
  t676 = extract<15:8>(v12679)
  t677 = extract<63:56>(v12687)
  t678 = extract<55:48>(v12687)
  t679 = extract<47:40>(v12687)
  t680 = extract<39:32>(v12687)
  t681 = extract<31:24>(v12687)
  t682 = extract<23:16>(v12687)
  t683 = extract<15:8>(v12687)
  t684 = extract<63:56>(v12719)
  t685 = extract<55:48>(v12719)
  t686 = extract<47:40>(v12719)
  t687 = extract<39:32>(v12719)
  t688 = extract<31:24>(v12719)
  t689 = extract<23:16>(v12719)
  t690 = extract<15:8>(v12719)
  t691 = extract<63:56>(v12717)
  t692 = extract<55:48>(v12717)
  t693 = extract<47:40>(v12717)
  t694 = extract<39:32>(v12717)
  t695 = extract<31:24>(v12717)
  t696 = extract<23:16>(v12717)
  t697 = extract<15:8>(v12717)
  t698 = extract<7:0>(v12865)
  t699 = (0x2 * extract<7:0>(v12865))
  t700 = (0x3 * extract<7:0>(v12865))
  t701 = (0x4 * extract<7:0>(v12865))
  t702 = (0x5 * extract<7:0>(v12865))
  t703 = (0x6 * extract<7:0>(v12865))
  t704 = (0x7 * extract<7:0>(v12865))
  t705 = (0x8 * extract<7:0>(v12865))
  t706 = (0x9 * extract<7:0>(v12865))
  t707 = (0xa * extract<7:0>(v12865))
  t708 = (0xb * extract<7:0>(v12865))
  t709 = (0xc * extract<7:0>(v12865))
  t710 = (0xd * extract<7:0>(v12865))
  t711 = (0xe * extract<7:0>(v12865))
  t712 = (0xf * extract<7:0>(v12865))
  t713 = (0x10 * extract<7:0>(v12865))
  t714 = (0x11 * extract<7:0>(v12865))
  t715 = (0x12 * extract<7:0>(v12865))
  t716 = (0x13 * extract<7:0>(v12865))
  t717 = (0x14 * extract<7:0>(v12865))
  t718 = (0x15 * extract<7:0>(v12865))
  t719 = (0x16 * extract<7:0>(v12865))
  t720 = (0x17 * extract<7:0>(v12865))
  t721 = (0x18 * extract<7:0>(v12865))
  t722 = (0x19 * extract<7:0>(v12865))
  t723 = (0x1a * extract<7:0>(v12865))
  t724 = (0x1b * extract<7:0>(v12865))
  t725 = (0x1c * extract<7:0>(v12865))
  t726 = (0x1d * extract<7:0>(v12865))
  t727 = (0x1e * extract<7:0>(v12865))
  t728 = (0x1f * extract<7:0>(v12865))
  t729 = (0x20 * extract<7:0>(v12865))
  t730 = (0x21 * extract<7:0>(v12865))
  t731 = (0x22 * extract<7:0>(v12865))
  t732 = (0x23 * extract<7:0>(v12865))
  t733 = (0x24 * extract<7:0>(v12865))
  t734 = (0x25 * extract<7:0>(v12865))
  t735 = (0x26 * extract<7:0>(v12865))
  t736 = (0x27 * extract<7:0>(v12865))
  t737 = (0x28 * extract<7:0>(v12865))
  t738 = (0x29 * extract<7:0>(v12865))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140132c66: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c983f8: mov rbp, rsp
    rbp = v2770;

    // 0x140c98402: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c9840d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c98419: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c98422: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140c9842a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140c98439: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c98448: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c9845d: mov rdi, rax
    rdi = v2863;

    // 0x140c984a2: imul rcx, r14
    rcx = v2948;

    // 0x140c984c1: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c984d0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140c984fd: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140c9850c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140c9851b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140c98538: mov rsi, rax
    rsi = v3091;

    // 0x140c9853b: mov r8, rax
    r8 = v3091;

    // 0x140c9853e: xor rsi, rdx
    rsi = v3093;

    // 0x140c98545: mov rcx, rsi
    rcx = v3106;

    // 0x140c9854c: mov rax, rsi
    rax = v3106;

    // 0x140c98563: mov rdi, r8
    rdi = v3097;

    // 0x140c98566: mov r9, r8
    r9 = v3097;

    // 0x140c98569: xor rdi, rsi
    rdi = v3142;

    // 0x140c98570: mov rcx, rdi
    rcx = v3155;

    // 0x140c98577: mov r8, rdi
    r8 = v3155;

    // 0x140c98599: mov rsi, r9
    rsi = v3146;

    // 0x140c985a0: xor rsi, rdx
    rsi = v3206;

    // 0x140c985a7: mov rcx, rsi
    rcx = v3228;

    // 0x140c985ae: mov rdi, rsi
    rdi = v3228;

    // 0x140c985cf: mov r10, r8
    r10 = v3195;

    // 0x140c98611: mov rbx, rax
    rbx = v3346;

    // 0x140c9861d: or r8, rcx
    r8 = v3259;

    // 0x140c9862d: mov r8, r9
    r8 = v3146;

    // 0x140c98630: xor r8, rdi
    r8 = v3383;

    // 0x140c98637: mov rcx, r8
    rcx = v3394;

    // 0x140c9863e: mov r9, r8
    r9 = v3394;

    // 0x140c9867a: mov rcx, rax
    rcx = v3475;

    // 0x140c98683: mov rsi, rcx
    rsi = v3493;

    // 0x140c9869a: mov r8, rcx
    r8 = v3524;

    // 0x140c986a4: mov rcx, r13
    rcx = v3455;

    // 0x140c986ae: imul rcx, rbx
    rcx = v3354;

    // 0x140c986b2: mov rdx, rsi
    rdx = v3501;

    // 0x140c986b8: imul rdx, r14
    rdx = v3564;

    // 0x140c986cd: mov rdi, r10
    rdi = v3584;

    // 0x140c986d0: xor rdi, rsi
    rdi = v3586;

    // 0x140c986d7: mov rcx, rdi
    rcx = v3597;

    // 0x140c986de: mov rdx, rdi
    rdx = v3597;

    // 0x140c986e5: shr rdx, cl
    rdx = v3612;

    // 0x140c986f5: mov r9, r10
    r9 = v3584;

    // 0x140c986f8: xor r9, r8
    r9 = v3633;

    // 0x140c986ff: mov rcx, r9
    rcx = v3644;

    // 0x140c98706: mov rdi, r9
    rdi = v3644;

    // 0x140c98728: mov r8, r10
    r8 = v3584;

    // 0x140c9872b: xor r8, rsi
    r8 = v3695;

    // 0x140c98732: mov rcx, r8
    rcx = v3706;

    // 0x140c98739: mov r9, r8
    r9 = v3706;

    // 0x140c98774: mov r8, r10
    r8 = v3584;

    // 0x140c98777: xor r8, rdi
    r8 = v3778;

    // 0x140c9877e: mov rcx, r8
    rcx = v3789;

    // 0x140c98785: mov r9, r8
    r9 = v3789;

    // 0x140c987ec: mov r9, rdi
    r9 = v3921;

    // 0x140c98849: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3317;

    // 0x140c98853: or rsi, r13
    rsi = v3455;

    // 0x140c9885a: imul rdx, rsi
    rdx = v4098;

    // 0x140c98868: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4136;

    // 0x140c988a9: mov r10, rdx
    r10 = v4185;

    // 0x140c988b3: mov r8, rcx
    r8 = v4238;

    // 0x140c988cf: mov r9, rsi
    r9 = v4229;

    // 0x140c989f2: mov rax, qword ptr [rbp - 0x60]
    rax = v4185;

    // 0x140c989fd: mov rax, qword ptr [rbp - 0x70]
    rax = v4229;

    // 0x140c98a04: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4238;

    // 0x140c98abd: mov rax, qword ptr [rbp - 0xb8]
    rax = v4660;

    // 0x140c98b08: mov r11, qword ptr [rbp - 0x48]
    r11 = v4640;

    // 0x140c98b5d: mov rsi, r11
    rsi = v5155;

    // 0x140c98b92: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2859;

    // 0x140c98dc6: mov r15, r8
    r15 = v6276;

    // 0x140c98dfb: mov r10, qword ptr [rbp - 0x30]
    r10 = v3146;

    // 0x140c98e09: mov r14, qword ptr [rbp - 0x130]
    r14 = v3584;

    // 0x140c98e16: mov rsi, r10
    rsi = v6375;

    // 0x140c98e2e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3925;

    // 0x140c98e39: mov r11, rdx
    r11 = v6438;

    // 0x140c98e42: or rax, rsi
    rax = v6458;

    // 0x140c98e48: mov r9, r10
    r9 = v6375;

    // 0x140c98e8c: or rax, r11
    rax = v6560;

    // 0x140c98eb9: btr rax, 0x3f
    rax = v6576;

    // 0x140c98ebe: or rax, rcx
    rax = v6660;

    // 0x140c98ec8: sub r12, rax
    r12 = v6677;

    // 0x140c98ecb: imul r12, qword ptr [rbp - 0x50]
    r12 = v6679;

    // 0x140c98ed7: sub rdx, rax
    rdx = v6691;

    // 0x140c98edd: mov r13, qword ptr [rbp - 0x18]
    r13 = v2889;

    // 0x140c98ee1: imul rdx, r13
    rdx = v6701;

    // 0x140c98eef: imul r8, qword ptr [rbp - 0x78]
    r8 = t1;

    // 0x140c98f24: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4164;

    // 0x140c98f3c: and bl, r8b
    rbx = t2;

    // 0x140c98f3f: add bl, bl
    rbx = t3;

    // 0x140c98f41: lea ecx, [r15 + r8]
    rcx = t4;

    // 0x140c98f45: mov r10, r8
    r10 = v6717;

    // 0x140c98f48: mov esi, ecx
    rsi = t4;

    // 0x140c98f4a: sub cl, bl
    rcx = t5;

    // 0x140c98f52: and sil, 0x1f
    rsi = t6;

    // 0x140c98f56: mov edi, r10d
    rdi = t7;

    // 0x140c98f59: shr dil, 5
    rdi = t8;

    // 0x140c98f67: and r8d, r10d
    r8 = t9;

    // 0x140c98f6e: shr r8b, 4
    r8 = t10;

    // 0x140c98f75: adc r11b, dil
    r11 = t11;

    // 0x140c98f78: and cl, 0x1f
    rcx = t12;

    // 0x140c98f7e: sbb r11b, r8b
    r11 = t13;

    // 0x140c98f81: add rax, r12
    rax = v6687;

    // 0x140c98f84: shl r11b, 5
    r11 = t14;

    // 0x140c98f88: or r11b, cl
    r11 = t15;

    // 0x140c98f93: mov eax, dword ptr [r14 + r9]
    rax = t16;

    // 0x140c98f97: mov r11, r9
    r11 = v6781;

    // 0x140c98f9a: movzx edi, r10b
    rdi = t17;

    // 0x140c98f9e: mov ecx, edi
    rcx = t17;

    // 0x140c98fa0: and ecx, eax
    rcx = t18;

    // 0x140c98fa2: add ecx, ecx
    rcx = t19;

    // 0x140c98fa4: lea esi, [rax + rdi]
    rsi = t20;

    // 0x140c98fa7: mov ebx, esi
    rbx = t20;

    // 0x140c98fa9: sub esi, ecx
    rsi = t21;

    // 0x140c98fb0: and ebx, ecx
    rbx = t22;

    // 0x140c98fb2: and esi, ecx
    rsi = t23;

    // 0x140c98fba: mov ecx, eax
    rcx = t16;

    // 0x140c98fbc: shr ecx, 0xe
    rcx = t24;

    // 0x140c98fc4: seta dl
    rdx = t25;

    // 0x140c98fc7: add ecx, edx
    rcx = t26;

    // 0x140c98fc9: mov edi, ecx
    rdi = t26;

    // 0x140c98fcb: and edi, r9d
    rdi = t27;

    // 0x140c98fd1: sbb cx, 0
    rcx = t28;

    // 0x140c98fd5: mov ebx, ecx
    rbx = t29;

    // 0x140c98fd7: shl ecx, 0xe
    rcx = t30;

    // 0x140c98fda: or ecx, esi
    rcx = t31;

    // 0x140c98fdc: and ebx, r9d
    rbx = t32;

    // 0x140c98fdf: shr eax, 0x1c
    rax = t33;

    // 0x140c98fe4: sete sil
    rsi = t34;

    // 0x140c98fe8: and dl, sil
    rdx = t35;

    // 0x140c98feb: add dl, al
    rdx = t36;

    // 0x140c98ff0: sbb dl, 0
    rdx = t37;

    // 0x140c98ff3: movzx eax, dl
    rax = t38;

    // 0x140c98ff6: shl eax, 0x1c
    rax = t39;

    // 0x140c98ffe: and ecx, ebx
    rcx = t40;

    // 0x140c99000: or ecx, eax
    rcx = t41;

    // 0x140c99006: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3346;

    // 0x140c9900d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4114;

    // 0x140c99011: imul r12, rdi
    r12 = v7208;

    // 0x140c99015: mov rax, qword ptr [rbp - 0x20]
    rax = v3493;

    // 0x140c99023: imul rax, r13
    rax = v7218;

    // 0x140c9902b: mov eax, dword ptr [rax + r12]
    rax = t41;

    // 0x140c9902f: lea ecx, [rax + 1]
    rcx = t42;

    // 0x140c99032: mov edx, ecx
    rdx = t42;

    // 0x140c99034: and edx, r9d
    rdx = t43;

    // 0x140c99037: mov esi, eax
    rsi = t41;

    // 0x140c99039: shr esi, 0xe
    rsi = t44;

    // 0x140c99040: adc si, 0
    rsi = t45;

    // 0x140c99044: or ecx, esi
    rcx = t46;

    // 0x140c99046: shl esi, 0xe
    rsi = t47;

    // 0x140c99049: or esi, edx
    rsi = t48;

    // 0x140c9904b: and ecx, r9d
    rcx = t49;

    // 0x140c9904e: shr eax, 0x1c
    rax = t50;

    // 0x140c99055: adc al, 0
    rax = t51;

    // 0x140c99057: and esi, ebx
    rsi = t52;

    // 0x140c99059: movzx eax, al
    rax = t53;

    // 0x140c9905c: shl eax, 0x1c
    rax = t54;

    // 0x140c9905f: or esi, eax
    rsi = t55;

    // 0x140c99061: mov rbx, rsi
    rbx = v7367;

    // 0x140c9906b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2870;

    // 0x140c99072: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3317;

    // 0x140c99086: imul r14, rdi
    r14 = v7401;

    // 0x140c99094: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2859;

    // 0x140c990c6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2831;

    // 0x140c99116: mov rax, qword ptr [rbp - 0x60]
    rax = v4185;

    // 0x140c9911a: mov r8, rax
    r8 = v7545;

    // 0x140c9911d: xor r8, rsi
    r8 = v7543;

    // 0x140c99124: mov rcx, r8
    rcx = v7556;

    // 0x140c9912b: mov r11, r8
    r11 = v7556;

    // 0x140c9913f: mov r10, rax
    r10 = v7545;

    // 0x140c99142: xor r10, r9
    r10 = v7585;

    // 0x140c99149: mov rcx, r10
    rcx = v7596;

    // 0x140c99150: mov rdi, r10
    rdi = v7596;

    // 0x140c99172: mov r8, rax
    r8 = v7545;

    // 0x140c99175: xor r8, rsi
    r8 = v7647;

    // 0x140c9917c: mov rcx, r8
    rcx = v7658;

    // 0x140c99183: mov r9, r8
    r9 = v7658;

    // 0x140c99194: imul r15, r13
    r15 = v7450;

    // 0x140c99198: imul rdx, r13
    rdx = v7497;

    // 0x140c991dd: mov r10, rax
    r10 = v7545;

    // 0x140c991e0: xor r10, r9
    r10 = v7781;

    // 0x140c991e7: mov rcx, r10
    rcx = v7792;

    // 0x140c991ee: mov r11, r10
    r11 = v7792;

    // 0x140c991f8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7234;

    // 0x140c99235: xor rax, r8
    rax = v7893;

    // 0x140c9923c: mov rcx, rax
    rcx = v7902;

    // 0x140c99243: mov r10, rax
    r10 = v7902;

    // 0x140c9927e: mov r10, rax
    r10 = v7985;

    // 0x140c9928f: mov rdi, rcx
    rdi = v7966;

    // 0x140c99292: mov rsi, rcx
    rsi = v7966;

    // 0x140c99295: xor rdi, rdx
    rdi = v8005;

    // 0x140c9929c: mov rcx, rdi
    rcx = v8018;

    // 0x140c992a3: mov rax, rdi
    rax = v8018;

    // 0x140c992ba: mov r9, rsi
    r9 = v8009;

    // 0x140c992bd: xor r9, r8
    r9 = v8054;

    // 0x140c992c4: mov rcx, r9
    rcx = v8065;

    // 0x140c992cb: mov rdi, r9
    rdi = v8065;

    // 0x140c992ed: mov r8, rsi
    r8 = v8009;

    // 0x140c992f7: xor r8, rdx
    r8 = v8116;

    // 0x140c992fe: mov rcx, r8
    rcx = v8138;

    // 0x140c99305: mov r9, r8
    r9 = v8138;

    // 0x140c9931c: mov rdi, rcx
    rdi = v8169;

    // 0x140c99347: or rcx, rdi
    rcx = v8176;

    // 0x140c99357: mov r8, rsi
    r8 = v8009;

    // 0x140c9935a: xor r8, rdi
    r8 = v8247;

    // 0x140c99361: mov rcx, r8
    rcx = v8258;

    // 0x140c99368: mov r9, r8
    r9 = v8258;

    // 0x140c99392: movzx ecx, byte ptr [rbp - 8]
    rcx = t56;

    // 0x140c993a0: mov r9, rcx
    r9 = v8335;

    // 0x140c993a3: mov rsi, rcx
    rsi = v8335;

    // 0x140c993a6: xor r9, rdi
    r9 = t57;

    // 0x140c993a9: imul r9, rdi
    r9 = t58;

    // 0x140c993ad: mov rcx, r9
    rcx = v8350;

    // 0x140c993b0: shr rcx, 0x3c
    rcx = t59;

    // 0x140c993b4: mov r8, r9
    r8 = v8350;

    // 0x140c993b7: shr r8, 0x20
    r8 = t60;

    // 0x140c993bb: shr r8, cl
    r8 = t61;

    // 0x140c993c7: xor r8, r9
    r8 = t62;

    // 0x140c993ca: imul r8, rdi
    r8 = t63;

    // 0x140c993d8: mov r9, rsi
    r9 = v8341;

    // 0x140c993db: xor r9, rdx
    r9 = t64;

    // 0x140c993de: imul r9, rdx
    r9 = t65;

    // 0x140c993e2: mov rcx, r9
    rcx = v8419;

    // 0x140c993e5: shr rcx, 0x3c
    rcx = t66;

    // 0x140c993e9: mov rdi, r9
    rdi = v8419;

    // 0x140c993ec: shr rdi, 0x20
    rdi = t67;

    // 0x140c993f0: shr rdi, cl
    rdi = t68;

    // 0x140c993f3: xor rdi, r9
    rdi = t69;

    // 0x140c993f6: imul rdi, rdx
    rdi = t70;

    // 0x140c993fa: xor r8, rdi
    r8 = t71;

    // 0x140c99407: xor r9, r8
    r9 = t72;

    // 0x140c99414: mov r8, rsi
    r8 = v8341;

    // 0x140c99417: xor r8, rdx
    r8 = t73;

    // 0x140c9941a: imul r8, rdx
    r8 = t74;

    // 0x140c9941e: mov rcx, r8
    rcx = v8486;

    // 0x140c99421: shr rcx, 0x3c
    rcx = t75;

    // 0x140c99425: mov rbx, r8
    rbx = v8486;

    // 0x140c99428: shr rbx, 0x20
    rbx = t76;

    // 0x140c9942c: shr rbx, cl
    rbx = t77;

    // 0x140c9942f: xor rbx, r8
    rbx = t78;

    // 0x140c99432: imul rbx, rdx
    rbx = t79;

    // 0x140c99436: xor rbx, rdi
    rbx = t80;

    // 0x140c99443: xor rcx, rbx
    rcx = t81;

    // 0x140c99448: or rcx, r9
    rcx = t82;

    // 0x140c9944b: sete dl
    rdx = t83;

    // 0x140c99458: mov r9, rsi
    r9 = v8341;

    // 0x140c9945b: mov r10, rsi
    r10 = v8341;

    // 0x140c99465: xor r9, r8
    r9 = t84;

    // 0x140c99468: imul r9, r8
    r9 = t85;

    // 0x140c9946c: mov rcx, r9
    rcx = v8582;

    // 0x140c9946f: shr rcx, 0x3c
    rcx = t86;

    // 0x140c99473: mov rbx, r9
    rbx = v8582;

    // 0x140c99476: shr rbx, 0x20
    rbx = t87;

    // 0x140c9947a: shr rbx, cl
    rbx = t88;

    // 0x140c9947d: xor rbx, r9
    rbx = t89;

    // 0x140c99480: imul rbx, r8
    rbx = t90;

    // 0x140c99484: xor rbx, rdi
    rbx = t91;

    // 0x140c99499: sete cl
    rcx = t92;

    // 0x140c9949c: and ecx, edx
    rcx = t93;

    // 0x140c9949e: or rax, rcx
    rax = t94;

    // 0x140c994a5: mov rbx, rcx
    rbx = v8644;

    // 0x140c994b9: sub rsi, r13
    rsi = v8682;

    // 0x140c994bc: imul rsi, rax
    rsi = t95;

    // 0x140c994c0: add rsi, r13
    rsi = v8692;

    // 0x140c994cd: mov r8, r10
    r8 = v8562;

    // 0x140c994d0: xor r8, rax
    r8 = t96;

    // 0x140c994d3: imul r8, rax
    r8 = t97;

    // 0x140c994d7: mov rcx, r8
    rcx = v8715;

    // 0x140c994da: shr rcx, 0x3c
    rcx = t98;

    // 0x140c994de: mov rdx, r8
    rdx = v8715;

    // 0x140c994e1: shr rdx, 0x20
    rdx = t99;

    // 0x140c994e5: shr rdx, cl
    rdx = t100;

    // 0x140c994e8: xor rdx, r8
    rdx = t101;

    // 0x140c994eb: imul rdx, rax
    rdx = t102;

    // 0x140c994ef: xor rdx, rdi
    rdx = t103;

    // 0x140c994f9: mov r14, rsi
    r14 = v8696;

    // 0x140c994fc: neg r14
    r14 = t104;

    // 0x140c994ff: mov r11, r14
    r11 = v8775;

    // 0x140c99502: mov rax, qword ptr [rbp - 0x108]
    rax = v4078;

    // 0x140c9950d: mov rcx, rdx
    rcx = v8755;

    // 0x140c99510: sub rcx, rsi
    rcx = t105;

    // 0x140c99513: sub rcx, r11
    rcx = v8793;

    // 0x140c99520: add r10, rcx
    r10 = t106;

    // 0x140c9952d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3146;

    // 0x140c99531: xor r9, r8
    r9 = v8819;

    // 0x140c99538: mov rcx, r9
    rcx = v8830;

    // 0x140c9953f: mov rdx, r9
    rdx = v8830;

    // 0x140c9955e: mov ecx, ebx
    rcx = t93;

    // 0x140c9956a: mov rcx, rdx
    rcx = v8870;

    // 0x140c9956d: sub rcx, rsi
    rcx = t107;

    // 0x140c99570: sub rcx, r11
    rcx = v8914;

    // 0x140c99573: sub rcx, r10
    rcx = v8922;

    // 0x140c99580: add r8, rcx
    r8 = t108;

    // 0x140c99583: imul r8, qword ptr [rbp - 0x110]
    r8 = v8940;

    // 0x140c99593: sub r14, rax
    r14 = v8775;

    // 0x140c99596: sub r14, r8
    r14 = t109;

    // 0x140c995a3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3065;

    // 0x140c995aa: mov r15, r9
    r15 = v8983;

    // 0x140c995ad: xor r15, r13
    r15 = t110;

    // 0x140c995b0: imul r15, r13
    r15 = t111;

    // 0x140c995b4: mov rcx, r15
    rcx = v8994;

    // 0x140c995b7: shr rcx, 0x3c
    rcx = t112;

    // 0x140c995bb: mov rdx, r15
    rdx = v8994;

    // 0x140c995be: shr rdx, 0x20
    rdx = t113;

    // 0x140c995c2: shr rdx, cl
    rdx = t114;

    // 0x140c995cf: add rbx, r14
    rbx = t115;

    // 0x140c995d2: xor rdx, r15
    rdx = t116;

    // 0x140c995d5: imul rdx, r13
    rdx = t117;

    // 0x140c995e3: mov r13, r9
    r13 = v8983;

    // 0x140c995e6: xor r13, r15
    r13 = t118;

    // 0x140c995e9: imul r13, r15
    r13 = t119;

    // 0x140c995ed: mov rcx, r13
    rcx = v9055;

    // 0x140c995f0: shr rcx, 0x3c
    rcx = t120;

    // 0x140c995f4: mov r14, r13
    r14 = v9055;

    // 0x140c995f7: shr r14, 0x20
    r14 = t121;

    // 0x140c995fb: shr r14, cl
    r14 = t122;

    // 0x140c995fe: xor r14, r13
    r14 = t123;

    // 0x140c99601: imul r14, r15
    r14 = t124;

    // 0x140c99605: xor rdx, r14
    rdx = t125;

    // 0x140c99612: mov rax, r9
    rax = v8983;

    // 0x140c99615: xor rax, r15
    rax = t126;

    // 0x140c99618: imul rax, r15
    rax = t127;

    // 0x140c9961c: mov rcx, rax
    rcx = v9113;

    // 0x140c9961f: shr rcx, 0x3c
    rcx = t128;

    // 0x140c99623: mov r13, rax
    r13 = v9113;

    // 0x140c99626: shr r13, 0x20
    r13 = t129;

    // 0x140c9962a: shr r13, cl
    r13 = t130;

    // 0x140c99637: xor rcx, rdx
    rcx = t131;

    // 0x140c9963a: xor r13, rax
    r13 = t132;

    // 0x140c9963d: imul r13, r15
    r13 = t133;

    // 0x140c99641: xor r13, r14
    r13 = t134;

    // 0x140c9964e: xor rax, r13
    rax = t135;

    // 0x140c99651: mov r12, qword ptr [rbp - 0x58]
    r12 = v2859;

    // 0x140c99658: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2889;

    // 0x140c99662: imul rbx, rdx
    rbx = v9025;

    // 0x140c99666: or rax, rcx
    rax = t136;

    // 0x140c99669: sete al
    rax = t137;

    // 0x140c99676: mov r15, r9
    r15 = v8983;

    // 0x140c99679: xor r15, rdx
    r15 = t138;

    // 0x140c9967c: imul r15, rdx
    r15 = t139;

    // 0x140c99680: mov rcx, r15
    rcx = v9226;

    // 0x140c99683: shr rcx, 0x3c
    rcx = t140;

    // 0x140c99687: mov r13, r15
    r13 = v9226;

    // 0x140c9968a: shr r13, 0x20
    r13 = t141;

    // 0x140c9968e: shr r13, cl
    r13 = t142;

    // 0x140c99691: xor r13, r15
    r13 = t143;

    // 0x140c99694: imul r13, rdx
    r13 = t144;

    // 0x140c99698: and dil, al
    rdi = t145;

    // 0x140c9969b: xor r13, r14
    r13 = t146;

    // 0x140c996b0: sete cl
    rcx = t147;

    // 0x140c996b3: movzx eax, dil
    rax = t148;

    // 0x140c996b7: and ecx, eax
    rcx = t149;

    // 0x140c996b9: mov r15, rcx
    r15 = v9299;

    // 0x140c996ca: mov rdx, r9
    rdx = v8983;

    // 0x140c996cd: xor rdx, rax
    rdx = t150;

    // 0x140c996d0: imul rdx, rax
    rdx = t151;

    // 0x140c996d4: mov rcx, rdx
    rcx = v9330;

    // 0x140c996d7: shr rcx, 0x3c
    rcx = t152;

    // 0x140c996db: mov r9, rdx
    r9 = v9330;

    // 0x140c996de: shr r9, 0x20
    r9 = t153;

    // 0x140c996e2: shr r9, cl
    r9 = t154;

    // 0x140c996e5: xor r9, rdx
    r9 = t155;

    // 0x140c996e8: imul r9, rax
    r9 = t156;

    // 0x140c996ec: xor r9, r14
    r9 = t157;

    // 0x140c996f6: mov rax, r9
    rax = v9370;

    // 0x140c996f9: sub rax, rsi
    rax = t158;

    // 0x140c996fc: sub rax, r11
    rax = v9390;

    // 0x140c996ff: sub rax, r10
    rax = v9398;

    // 0x140c99702: sub rax, r8
    rax = t159;

    // 0x140c99705: sub rax, rbx
    rax = t160;

    // 0x140c99712: add rcx, rax
    rcx = t161;

    // 0x140c99715: add rsi, qword ptr [rbp - 0x140]
    rsi = t162;

    // 0x140c9971c: add rsi, qword ptr [rbp - 0x10]
    rsi = v9440;

    // 0x140c99720: add rsi, r8
    rsi = t163;

    // 0x140c99723: add rsi, rbx
    rsi = t164;

    // 0x140c99730: add rax, rsi
    rax = t165;

    // 0x140c99733: imul rcx, r15
    rcx = t166;

    // 0x140c99737: add rax, rcx
    rax = t167;

    // 0x140c9973e: mov rax, qword ptr [rbp - 0x80]
    rax = v8314;

    // 0x140c99742: or rax, qword ptr [rbp - 0x88]
    rax = v8169;

    // 0x140c9974b: or rax, qword ptr [rbp - 0x38]
    rax = v8209;

    // 0x140c9975c: mov r9, qword ptr [rbp - 0x100]
    r9 = v2805;

    // 0x140c99763: imul rax, r9
    rax = t168;

    // 0x140c99767: mov rdx, rax
    rdx = v9534;

    // 0x140c9976a: and rdx, 0xffffffffffffff00
    rdx = t169;

    // 0x140c99771: or rcx, rdx
    rcx = v9540;

    // 0x140c99780: or rsi, rdx
    rsi = t170;

    // 0x140c9978d: imul rbx, rcx
    rbx = t171;

    // 0x140c9979b: imul r8, rcx
    r8 = t172;

    // 0x140c9979f: mov r10, rcx
    r10 = v9547;

    // 0x140c997ac: imul r10, r11
    r10 = t173;

    // 0x140c997b0: add rax, rbx
    rax = t174;

    // 0x140c997b3: mov r14, qword ptr [rbp - 0x68]
    r14 = v7985;

    // 0x140c997bb: add r10, rax
    r10 = v9596;

    // 0x140c997be: sub r8, rax
    r8 = v9588;

    // 0x140c997c1: sub rbx, rax
    rbx = v9582;

    // 0x140c997c4: imul r11, rsi
    r11 = t175;

    // 0x140c997d2: imul rdi, rsi
    rdi = t176;

    // 0x140c997e0: mov rax, r9
    rax = v9532;

    // 0x140c997e3: imul rsi, r9
    rsi = t177;

    // 0x140c997f1: imul r9, rax
    r9 = t178;

    // 0x140c99813: mov rax, r12
    rax = v9178;

    // 0x140c9981f: add r11, rbx
    r11 = t179;

    // 0x140c99822: add rdi, rbx
    rdi = t180;

    // 0x140c99825: add rsi, rbx
    rsi = t181;

    // 0x140c99838: mov r13, qword ptr [rbp - 0x30]
    r13 = v3146;

    // 0x140c99850: add r13, rbx
    r13 = v9630;

    // 0x140c99853: mov rcx, r9
    rcx = v9658;

    // 0x140c99856: add rcx, rbx
    rcx = t182;

    // 0x140c99859: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8651;

    // 0x140c9985d: imul r8, rbx
    r8 = t183;

    // 0x140c99861: add r10, r8
    r10 = t184;

    // 0x140c99864: sub r11, r8
    r11 = t185;

    // 0x140c99867: sub rdi, r8
    rdi = t186;

    // 0x140c9986a: sub rsi, r8
    rsi = t187;

    // 0x140c9986d: sub r13, r8
    r13 = t188;

    // 0x140c99870: sub rcx, r8
    rcx = t189;

    // 0x140c99873: mov r12, qword ptr [rbp - 0x108]
    r12 = v4078;

    // 0x140c9987e: add r10, r11
    r10 = v9793;

    // 0x140c99881: sub rdi, r11
    rdi = v9809;

    // 0x140c99884: sub rsi, r11
    rsi = v9817;

    // 0x140c99887: sub r13, r11
    r13 = v9825;

    // 0x140c9988a: sub rcx, r11
    rcx = v9833;

    // 0x140c9988d: mov r9, qword ptr [rbp - 0x50]
    r9 = v8890;

    // 0x140c99895: add r10, rdi
    r10 = v9847;

    // 0x140c99898: sub rsi, rdi
    rsi = v9863;

    // 0x140c9989b: sub r13, rdi
    r13 = v9871;

    // 0x140c9989e: sub rcx, rdi
    rcx = v9879;

    // 0x140c998a1: mov r11, qword ptr [rbp - 0x110]
    r11 = v3455;

    // 0x140c998a8: imul rsi, r11
    rsi = v9901;

    // 0x140c998ac: add r10, rsi
    r10 = t190;

    // 0x140c998af: sub r13, rsi
    r13 = t191;

    // 0x140c998b2: sub rcx, rsi
    rcx = t192;

    // 0x140c998b5: imul r13, qword ptr [rbp - 0x28]
    r13 = v9939;

    // 0x140c998ba: add r10, r13
    r10 = t193;

    // 0x140c998bd: sub rcx, r13
    rcx = t194;

    // 0x140c998c0: imul rcx, qword ptr [rbp - 0x18]
    rcx = t195;

    // 0x140c998c5: add rcx, r10
    rcx = t196;

    // 0x140c998d6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8341;

    // 0x140c998dd: imul rcx, rdi
    rcx = t197;

    // 0x140c998eb: imul rsi, rdi
    rsi = t198;

    // 0x140c998ef: mov r13, qword ptr [rbp - 8]
    r13 = v6828;

    // 0x140c998f3: add r13, rsi
    r13 = t199;

    // 0x140c998fa: add rcx, r13
    rcx = v10002;

    // 0x140c99907: mov r15, qword ptr [rbp - 0x78]
    r15 = v2818;

    // 0x140c9990b: imul r8, r15
    r8 = t200;

    // 0x140c9990f: sub rsi, r13
    rsi = v10008;

    // 0x140c99912: add r8, rsi
    r8 = t201;

    // 0x140c99915: mov r10, rbx
    r10 = v9787;

    // 0x140c99918: imul r10, r8
    r10 = t202;

    // 0x140c9991c: add r13, r10
    r13 = v10060;

    // 0x140c9991f: neg r13
    r13 = t203;

    // 0x140c99926: lea rdi, [r10 + r13]
    rdi = v10060;

    // 0x140c9992a: add rcx, rdi
    rcx = t204;

    // 0x140c9992d: sub r8, rdi
    r8 = t205;

    // 0x140c9993a: imul rbx, r15
    rbx = t206;

    // 0x140c9993e: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3052;

    // 0x140c99945: add rdi, rsi
    rdi = t207;

    // 0x140c99948: add rbx, rsi
    rbx = t208;

    // 0x140c9994b: sub rdi, r10
    rdi = t209;

    // 0x140c9994e: sub rbx, r10
    rbx = t210;

    // 0x140c99951: sub rdi, r13
    rdi = v10126;

    // 0x140c99954: sub rbx, r13
    rbx = v10134;

    // 0x140c99957: or r9, r11
    r9 = v9925;

    // 0x140c9995a: imul r8, r9
    r8 = v10094;

    // 0x140c9995e: mov r13, r9
    r13 = v10158;

    // 0x140c99961: add rcx, r8
    rcx = t211;

    // 0x140c99964: sub rdi, r8
    rdi = t212;

    // 0x140c99967: sub rbx, r8
    rbx = t213;

    // 0x140c9996a: mov r11, qword ptr [rbp - 0x28]
    r11 = v9184;

    // 0x140c9996e: imul rdi, r11
    rdi = v10179;

    // 0x140c99972: add rcx, rdi
    rcx = t214;

    // 0x140c99975: sub rbx, rdi
    rbx = t215;

    // 0x140c99978: mov r9, qword ptr [rbp - 0x18]
    r9 = v9299;

    // 0x140c9997c: imul rbx, r9
    rbx = t216;

    // 0x140c99980: add rbx, rcx
    rbx = t217;

    // 0x140c9998d: mov rdi, qword ptr [rbp - 0x168]
    rdi = v2846;

    // 0x140c99994: imul rsi, rdi
    rsi = t218;

    // 0x140c999a2: mov r8, rcx
    r8 = v10239;

    // 0x140c999a5: mov r15, qword ptr [rbp - 0x100]
    r15 = v9664;

    // 0x140c999af: add rsi, r8
    rsi = t219;

    // 0x140c999b2: mov r10, r14
    r10 = v9608;

    // 0x140c999b9: add r15, rsi
    r15 = v10243;

    // 0x140c999bf: mov r14, r15
    r14 = v10267;

    // 0x140c999cf: imul rcx, rdi
    rcx = t220;

    // 0x140c999d3: add rdx, r8
    rdx = v10245;

    // 0x140c999d6: add rcx, r8
    rcx = t221;

    // 0x140c999d9: mov r15, qword ptr [rbp - 0x20]
    r15 = v8651;

    // 0x140c999dd: mov r8, r15
    r8 = v10315;

    // 0x140c999e0: imul r8, rax
    r8 = t222;

    // 0x140c999e4: sub rdx, rsi
    rdx = v10299;

    // 0x140c999e7: sub rcx, rsi
    rcx = v10307;

    // 0x140c999ea: add rsi, r8
    rsi = v10319;

    // 0x140c999ed: sub rax, r8
    rax = t223;

    // 0x140c999f0: sub rdx, r8
    rdx = t224;

    // 0x140c999f3: sub rcx, r8
    rcx = t225;

    // 0x140c999f6: add r8, r14
    r8 = t226;

    // 0x140c999f9: neg rsi
    rsi = t227;

    // 0x140c999fc: mov r14, r12
    r14 = v9841;

    // 0x140c99a03: sub rax, rsi
    rax = v10347;

    // 0x140c99a06: sub rdx, rsi
    rdx = v10355;

    // 0x140c99a09: sub rcx, rsi
    rcx = v10363;

    // 0x140c99a0c: add r8, rsi
    r8 = v10371;

    // 0x140c99a0f: imul rax, r13
    rax = v10393;

    // 0x140c99a13: sub rdx, rax
    rdx = t228;

    // 0x140c99a16: sub rcx, rax
    rcx = t229;

    // 0x140c99a19: add r8, rax
    r8 = t230;

    // 0x140c99a1c: imul rdx, r11
    rdx = v10429;

    // 0x140c99a20: mov r12, r11
    r12 = v10195;

    // 0x140c99a23: sub rcx, rdx
    rcx = t231;

    // 0x140c99a26: add r8, rdx
    r8 = t232;

    // 0x140c99a33: add rax, r8
    rax = t233;

    // 0x140c99a36: mov r11, r9
    r11 = v10217;

    // 0x140c99a39: imul rcx, r9
    rcx = t234;

    // 0x140c99a3d: add rax, rcx
    rax = t235;

    // 0x140c99a4e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3000;

    // 0x140c99a59: mov rdx, r10
    rdx = v10261;

    // 0x140c99a6e: add rax, rcx
    rax = v10514;

    // 0x140c99aa9: add rdx, rcx
    rdx = v10540;

    // 0x140c99aac: mov r9, r15
    r9 = v10315;

    // 0x140c99ab3: sub rcx, r9
    rcx = v10540;

    // 0x140c99ab6: add r8, rcx
    r8 = v10576;

    // 0x140c99ab9: add rdi, rcx
    rdi = v10576;

    // 0x140c99ac0: add r9, rcx
    r9 = v10600;

    // 0x140c99ac3: add rax, r9
    rax = v10604;

    // 0x140c99ac6: sub rdx, r9
    rdx = v10562;

    // 0x140c99ac9: sub r8, rcx
    r8 = v10584;

    // 0x140c99acc: sub rdi, rcx
    rdi = v10592;

    // 0x140c99ad7: add rax, rdx
    rax = v10655;

    // 0x140c99ada: sub r8, rdx
    r8 = v10628;

    // 0x140c99add: sub rdi, rdx
    rdi = v10636;

    // 0x140c99ae4: add rax, r8
    rax = v10683;

    // 0x140c99ae7: sub rdi, r8
    rdi = v10675;

    // 0x140c99aee: add rdi, rax
    rdi = v10687;

    // 0x140c99af1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7864;

    // 0x140c99aff: mov rax, r13
    rax = v10169;

    // 0x140c99b02: or rax, qword ptr [rbp - 0x98]
    rax = t236;

    // 0x140c99b09: or rax, qword ptr [rbp - 0xa8]
    rax = t237;

    // 0x140c99b10: or rax, rcx
    rax = t238;

    // 0x140c99b13: or rax, r14
    rax = v10740;

    // 0x140c99b16: or rax, qword ptr [rbp - 0xa0]
    rax = t239;

    // 0x140c99b2b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3013;

    // 0x140c99b32: imul r8, rsi
    r8 = t240;

    // 0x140c99b36: imul rax, rsi
    rax = t241;

    // 0x140c99b44: mov rcx, rax
    rcx = v10771;

    // 0x140c99b47: imul rcx, r9
    rcx = t242;

    // 0x140c99b4b: add rcx, r8
    rcx = t243;

    // 0x140c99b52: imul r8, rsi
    r8 = t244;

    // 0x140c99b56: add r8, qword ptr [rbp - 0x38]
    r8 = t245;

    // 0x140c99b5a: imul rax, rdx
    rax = t246;

    // 0x140c99b68: add rdx, r8
    rdx = t247;

    // 0x140c99b6b: imul rsi, r9
    rsi = t248;

    // 0x140c99b6f: add rdx, rax
    rdx = t249;

    // 0x140c99b72: add rsi, rax
    rsi = t250;

    // 0x140c99b75: imul rdx, r12
    rdx = v10823;

    // 0x140c99b79: add rcx, rdx
    rcx = t251;

    // 0x140c99b7c: sub rsi, rdx
    rsi = t252;

    // 0x140c99b7f: imul rsi, r11
    rsi = t253;

    // 0x140c99b83: add rsi, rcx
    rsi = t254;

    // 0x140c99b8d: mov r11, qword ptr [rbp - 0x60]
    r11 = v4185;

    // 0x140c99ba3: mov r9, qword ptr [rbp - 0x150]
    r9 = v4284;

    // 0x140c99bb1: mov r10, qword ptr [rbp - 0x70]
    r10 = v4229;

    // 0x140c99bc5: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4238;

    // 0x140c99be4: mov rdx, rcx
    rdx = v10992;

    // 0x140c99beb: or r9, rdx
    r9 = v11002;

    // 0x140c99bff: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7524;

    // 0x140c99c06: mov r14, qword ptr [rbp - 0x40]
    r14 = v7702;

    // 0x140c99c58: mov rcx, rdx
    rcx = v11145;

    // 0x140c99c5f: or r9, rcx
    r9 = v11164;

    // 0x140c99c8a: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x140c99c91: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9486;

    // 0x140c99c99: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9979;

    // 0x140c99ca7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10491;

    // 0x140c99cbb: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10863;

    // 0x140c99cca: seta dl
    rdx = t255;

    // 0x140c99ccd: or dl, al
    rdx = t255;

    // 0x140c99ccf: xor dl, cl
    rdx = t255;

    // 0x140c99cd8: btr r9, 0x3f
    r9 = v11171;

    // 0x140c99cdd: or r9, rax
    r9 = v11354;

    // 0x140c99d14: mov r8, qword ptr [rbp - 0x178]
    r8 = v3026;

    // 0x140c99d1f: add rcx, rdx
    rcx = v11379;

    // 0x140c99d22: mov r11, qword ptr [rbp - 0x68]
    r11 = v7985;

    // 0x140c99d2a: add rax, rcx
    rax = v11407;

    // 0x140c99d2d: sub rsi, rcx
    rsi = v11385;

    // 0x140c99d30: sub rdx, rcx
    rdx = v11379;

    // 0x140c99d3d: mov rcx, r8
    rcx = v11391;

    // 0x140c99d44: add rdi, rdx
    rdi = v11427;

    // 0x140c99d55: mov r9, rcx
    r9 = v11437;

    // 0x140c99d58: add r8, rdx
    r8 = v11427;

    // 0x140c99d69: add r9, rdx
    r9 = v11427;

    // 0x140c99d6c: add rcx, rdx
    rcx = v11427;

    // 0x140c99d6f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8651;

    // 0x140c99d77: add rax, rsi
    rax = v11491;

    // 0x140c99d7a: sub rdi, rsi
    rdi = v11443;

    // 0x140c99d7d: sub r8, rsi
    r8 = v11459;

    // 0x140c99d80: sub r9, rsi
    r9 = v11473;

    // 0x140c99d83: sub rcx, rsi
    rcx = v11481;

    // 0x140c99d86: mov r15, qword ptr [rbp - 0x108]
    r15 = v4078;

    // 0x140c99d91: add rax, rdi
    rax = v11537;

    // 0x140c99d94: sub r8, rdi
    r8 = v11511;

    // 0x140c99d97: sub r9, rdi
    r9 = v11519;

    // 0x140c99d9a: sub rcx, rdi
    rcx = v11527;

    // 0x140c99d9d: mov r14, qword ptr [rbp - 0x30]
    r14 = v10169;

    // 0x140c99da5: add rax, r8
    rax = v11575;

    // 0x140c99da8: sub r9, r8
    r9 = v11557;

    // 0x140c99dab: sub rcx, r8
    rcx = v11565;

    // 0x140c99dae: mov r13, qword ptr [rbp - 0x28]
    r13 = v9184;

    // 0x140c99db6: add rax, r9
    rax = v11605;

    // 0x140c99db9: sub rcx, r9
    rcx = v11595;

    // 0x140c99dbc: mov r10, qword ptr [rbp - 0x18]
    r10 = v9299;

    // 0x140c99dc4: add rcx, rax
    rcx = v11609;

    // 0x140c99dcf: mov rax, qword ptr [rbp - 0xe8]
    rax = v6790;

    // 0x140c99ddb: movzx ecx, byte ptr [rbp - 0x48]
    rcx = t256;

    // 0x140c99ddf: or rcx, rax
    rcx = t257;

    // 0x140c99dec: imul rax, rcx
    rax = t258;

    // 0x140c99dfa: imul rdx, rcx
    rdx = t259;

    // 0x140c99e08: imul rsi, rcx
    rsi = t260;

    // 0x140c99e16: mov r8, qword ptr [rbp - 0x180]
    r8 = v3039;

    // 0x140c99e21: add rcx, rdx
    rcx = v11678;

    // 0x140c99e28: add rax, rcx
    rax = v11672;

    // 0x140c99e2b: sub rsi, rcx
    rsi = v11684;

    // 0x140c99e2e: sub rdx, rcx
    rdx = v11678;

    // 0x140c99e3b: mov rcx, r8
    rcx = v11690;

    // 0x140c99e42: add rdi, rdx
    rdi = v11724;

    // 0x140c99e53: mov r9, rcx
    r9 = v11734;

    // 0x140c99e56: add r8, rdx
    r8 = v11724;

    // 0x140c99e67: add r9, rdx
    r9 = v11724;

    // 0x140c99e6a: add rcx, rdx
    rcx = v11724;

    // 0x140c99e6d: imul rsi, rbx
    rsi = t261;

    // 0x140c99e71: add rax, rsi
    rax = t262;

    // 0x140c99e74: sub rdi, rsi
    rdi = t263;

    // 0x140c99e77: sub r8, rsi
    r8 = t264;

    // 0x140c99e7a: sub r9, rsi
    r9 = t265;

    // 0x140c99e7d: sub rcx, rsi
    rcx = t266;

    // 0x140c99e84: add rax, rdi
    rax = v11790;

    // 0x140c99e87: sub r8, rdi
    r8 = v11806;

    // 0x140c99e8a: sub r9, rdi
    r9 = v11814;

    // 0x140c99e8d: sub rcx, rdi
    rcx = v11822;

    // 0x140c99e90: imul r8, r14
    r8 = v11842;

    // 0x140c99e94: add rax, r8
    rax = t267;

    // 0x140c99e97: sub r9, r8
    r9 = t268;

    // 0x140c99e9a: sub rcx, r8
    rcx = t269;

    // 0x140c99e9d: imul r9, r13
    r9 = v11878;

    // 0x140c99ea1: add rax, r9
    rax = t270;

    // 0x140c99ea4: sub rcx, r9
    rcx = t271;

    // 0x140c99ea7: imul rcx, r10
    rcx = t272;

    // 0x140c99eab: mov r14, r10
    r14 = v11625;

    // 0x140c99eae: add rcx, rax
    rcx = t273;

    // 0x140c99ec3: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7367;

    // 0x140c99eca: imul r8, rdx
    r8 = t274;

    // 0x140c99ece: mov r9, qword ptr [rbp - 0x188]
    r9 = v3078;

    // 0x140c99ed5: lea rax, [r8 + r9]
    rax = t275;

    // 0x140c99ed9: mov rcx, rax
    rcx = v11949;

    // 0x140c99eea: imul rsi, rdx
    rsi = t276;

    // 0x140c99eee: sub rsi, rcx
    rsi = v11959;

    // 0x140c99ef1: imul rsi, rbx
    rsi = t277;

    // 0x140c99ef5: add rsi, rcx
    rsi = v11971;

    // 0x140c99f02: imul rdx, rdi
    rdx = t278;

    // 0x140c99f06: mov r10, qword ptr [rbp - 0x130]
    r10 = v3584;

    // 0x140c99f1f: imul r9, rcx
    r9 = t279;

    // 0x140c99f23: sub rdi, rsi
    rdi = t280;

    // 0x140c99f26: add rdi, r8
    rdi = t281;

    // 0x140c99f29: sub r10, rsi
    r10 = t280;

    // 0x140c99f2c: add r10, r8
    r10 = t282;

    // 0x140c99f2f: sub r9, rsi
    r9 = t283;

    // 0x140c99f32: add r9, r8
    r9 = t284;

    // 0x140c99f35: mov rcx, r9
    rcx = v12045;

    // 0x140c99f38: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8009;

    // 0x140c99f3f: sub r9, rsi
    r9 = t280;

    // 0x140c99f42: add r9, r8
    r9 = t285;

    // 0x140c99f45: mov r8, r9
    r8 = v12065;

    // 0x140c99f48: add rdx, rsi
    rdx = t286;

    // 0x140c99f4b: sub rax, rsi
    rax = t287;

    // 0x140c99f52: add rdx, rdi
    rdx = v12075;

    // 0x140c99f55: mov rsi, r10
    rsi = v12029;

    // 0x140c99f58: sub rsi, rdi
    rsi = v12103;

    // 0x140c99f5b: sub rcx, rdi
    rcx = v12053;

    // 0x140c99f5e: sub r8, rdi
    r8 = v12073;

    // 0x140c99f61: sub rax, rdi
    rax = v12083;

    // 0x140c99f64: mov r9, qword ptr [rbp - 0x50]
    r9 = v8890;

    // 0x140c99f6c: add rdx, rsi
    rdx = v12095;

    // 0x140c99f6f: sub rcx, rsi
    rcx = v12113;

    // 0x140c99f72: mov rdi, r8
    rdi = v12121;

    // 0x140c99f75: sub rdi, rsi
    rdi = v12159;

    // 0x140c99f78: sub rax, rsi
    rax = v12129;

    // 0x140c99f7b: mov r8, qword ptr [rbp - 0x110]
    r8 = v3455;

    // 0x140c99f82: imul rcx, r8
    rcx = v12151;

    // 0x140c99f86: add rdx, rcx
    rdx = t288;

    // 0x140c99f89: sub rdi, rcx
    rdi = t289;

    // 0x140c99f8c: sub rax, rcx
    rax = t290;

    // 0x140c99f8f: imul rdi, r13
    rdi = v12191;

    // 0x140c99f93: add rdx, rdi
    rdx = t291;

    // 0x140c99f96: sub rax, rdi
    rax = t292;

    // 0x140c99f99: imul rax, r14
    rax = t293;

    // 0x140c99f9d: add rax, rdx
    rax = t294;

    // 0x140c99fc7: sub rax, rcx
    rax = v12264;

    // 0x140c99fca: imul rax, rbx
    rax = t295;

    // 0x140c99fce: add rax, rcx
    rax = v12274;

    // 0x140c99fd1: mov rcx, rax
    rcx = v12278;

    // 0x140c99fd4: neg rcx
    rcx = t296;

    // 0x140c99fdb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8755;

    // 0x140c99fe2: sub rdx, rax
    rdx = t297;

    // 0x140c99fe5: sub rdx, rcx
    rdx = v12302;

    // 0x140c99fe8: mov rsi, rdx
    rsi = v12310;

    // 0x140c99ff5: add rdx, rsi
    rdx = t298;

    // 0x140c99ffc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8870;

    // 0x140c9a003: sub rsi, rax
    rsi = t299;

    // 0x140c9a006: sub rsi, rcx
    rsi = v12336;

    // 0x140c9a009: sub rsi, rdx
    rsi = v12344;

    // 0x140c9a00c: mov rdi, rsi
    rdi = v12352;

    // 0x140c9a019: add rsi, rdi
    rsi = t300;

    // 0x140c9a01c: imul rsi, r8
    rsi = v12364;

    // 0x140c9a020: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9370;

    // 0x140c9a027: sub rdi, rax
    rdi = t301;

    // 0x140c9a02a: sub rdi, rcx
    rdi = v12378;

    // 0x140c9a02d: sub rdi, rdx
    rdi = v12386;

    // 0x140c9a030: sub rdi, rsi
    rdi = t302;

    // 0x140c9a033: mov r8, rdi
    r8 = v12402;

    // 0x140c9a040: add rdi, r8
    rdi = t303;

    // 0x140c9a043: add rax, qword ptr [rbp - 0x140]
    rax = t304;

    // 0x140c9a04a: add rax, rcx
    rax = v12422;

    // 0x140c9a04d: add rax, rdx
    rax = v12430;

    // 0x140c9a050: imul rdi, r14
    rdi = t305;

    // 0x140c9a054: add rax, rsi
    rax = t306;

    // 0x140c9a061: add rcx, rax
    rcx = t307;

    // 0x140c9a064: add rcx, rdi
    rcx = t308;

    // 0x140c9a095: lea rsi, [rcx + rdx]
    rsi = v12499;

    // 0x140c9a099: imul rsi, rbx
    rsi = t309;

    // 0x140c9a09d: sub rcx, rsi
    rcx = t310;

    // 0x140c9a0a0: mov rdi, rcx
    rdi = v12507;

    // 0x140c9a0a7: sub rcx, rdi
    rcx = v12507;

    // 0x140c9a0aa: add rdx, rcx
    rdx = t311;

    // 0x140c9a0ad: imul rdx, qword ptr [rbp - 0x30]
    rdx = v12529;

    // 0x140c9a0b2: sub rcx, rdx
    rcx = t312;

    // 0x140c9a0bf: add r8, rcx
    r8 = t313;

    // 0x140c9a0c2: imul r8, r13
    r8 = v12551;

    // 0x140c9a0c6: sub rcx, r8
    rcx = t314;

    // 0x140c9a0c9: imul rcx, r14
    rcx = t315;

    // 0x140c9a0cd: add rax, qword ptr [rbp - 0x148]
    rax = v2833;

    // 0x140c9a0d4: add rax, rsi
    rax = t316;

    // 0x140c9a0d7: add rax, rdi
    rax = v12583;

    // 0x140c9a0da: add rax, rdx
    rax = t317;

    // 0x140c9a0dd: add rax, r8
    rax = t318;

    // 0x140c9a0e0: add rax, rcx
    rax = t319;

    // 0x140c9a0ed: add rcx, rax
    rcx = t320;

    // 0x140c9a0f0: add rcx, qword ptr [rbp - 0x10]
    rcx = t321;

    // 0x140c9a0fb: pop rbp
    rbp = v2057;

    // 0x14043d218: mov rsp, r12
    rsp = v11260;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11275;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10223;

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
    r9 = v11299;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10707;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11323;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11631;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11920;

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
    rdx = v12231;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12673;

    // 0x14014ff7b: mov rax, rcx
    rax = v12667;

    // 0x14014ff88: mov r10, rsi
    r10 = v12801;

    // 0x14014ff8b: imul r10, r8
    r10 = t322;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12809;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t323;

    // 0x14014ff96: mov rcx, r10
    rcx = v12809;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t324;

    // 0x14014ff9d: shr rbx, cl
    rbx = t325;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12723;

    // 0x14014ffa3: xor rbx, r10
    rbx = t326;

    // 0x14014ffa6: imul rbx, r8
    rbx = t327;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t328;

    // 0x14014ffad: shl rax, 0x30
    rax = t329;

    // 0x14014ffb1: or rax, r9
    rax = t330;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t331;

    // 0x14014ffc9: neg rcx
    rcx = t332;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t333;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t334;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t335;

    // 0x14014fff8: imul rdx, rbx
    rdx = t336;

    // 0x140150003: sub r9, rdx
    r9 = t337;

    // 0x140150006: mov rdx, rax
    rdx = v12865;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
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
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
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
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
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
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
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
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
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
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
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
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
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

    // 0x1403c4729: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140132c77: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140132c88: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c983f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c98406: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xc8;
    *(uint8_t*)0x7fff001fecf6 = 0x37;
    *(uint8_t*)0x7fff001fecf5 = 0xbc;
    *(uint8_t*)0x7fff001fecf4 = 0xbd;
    *(uint8_t*)0x7fff001fecf3 = 0xeb;
    *(uint8_t*)0x7fff001fecf2 = 0xa6;
    *(uint8_t*)0x7fff001fecf1 = 0x4a;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x140c98412: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t422;
    *(uint8_t*)0x7fff001fed36 = t423;
    *(uint8_t*)0x7fff001fed35 = t424;
    *(uint8_t*)0x7fff001fed34 = t425;
    *(uint8_t*)0x7fff001fed33 = t426;
    *(uint8_t*)0x7fff001fed32 = t427;
    *(uint8_t*)0x7fff001fed31 = t428;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x140c9841e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t429;
    *(uint8_t*)0x7fff001fedbe = t430;
    *(uint8_t*)0x7fff001fedbd = t431;
    *(uint8_t*)0x7fff001fedbc = t432;
    *(uint8_t*)0x7fff001fedbb = t433;
    *(uint8_t*)0x7fff001fedba = t434;
    *(uint8_t*)0x7fff001fedb9 = t435;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x140c98432: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v2833;

    // 0x140c98441: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t436;
    *(uint8_t*)0x7fff001fecce = t437;
    *(uint8_t*)0x7fff001feccd = t438;
    *(uint8_t*)0x7fff001feccc = t439;
    *(uint8_t*)0x7fff001feccb = t440;
    *(uint8_t*)0x7fff001fecca = t441;
    *(uint8_t*)0x7fff001fecc9 = t442;
    *(uint64_t*)0x7fff001fecc8 = v2846;

    // 0x140c9846d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x224afc357117de80;

    // 0x140c98477: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2891;

    // 0x140c9848b: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v2870;

    // 0x140c984a6: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2889;

    // 0x140c984ba: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x140c984c9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3000;

    // 0x140c984d8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t443;
    *(uint8_t*)0x7fff001fed1e = t444;
    *(uint8_t*)0x7fff001fed1d = t445;
    *(uint8_t*)0x7fff001fed1c = t446;
    *(uint8_t*)0x7fff001fed1b = t447;
    *(uint8_t*)0x7fff001fed1a = t448;
    *(uint8_t*)0x7fff001fed19 = t449;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x140c984e7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3026;

    // 0x140c984f6: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3039;

    // 0x140c98505: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t450;
    *(uint8_t*)0x7fff001fecd6 = t451;
    *(uint8_t*)0x7fff001fecd5 = t452;
    *(uint8_t*)0x7fff001fecd4 = t453;
    *(uint8_t*)0x7fff001fecd3 = t454;
    *(uint8_t*)0x7fff001fecd2 = t455;
    *(uint8_t*)0x7fff001fecd1 = t456;
    *(uint64_t*)0x7fff001fecd0 = v3052;

    // 0x140c98514: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t457;
    *(uint8_t*)0x7fff001fed3e = t458;
    *(uint8_t*)0x7fff001fed3d = t459;
    *(uint8_t*)0x7fff001fed3c = t460;
    *(uint8_t*)0x7fff001fed3b = t461;
    *(uint8_t*)0x7fff001fed3a = t462;
    *(uint8_t*)0x7fff001fed39 = t463;
    *(uint64_t*)0x7fff001fed38 = v3065;

    // 0x140c98523: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t464;
    *(uint8_t*)0x7fff001fecae = t465;
    *(uint8_t*)0x7fff001fecad = t466;
    *(uint8_t*)0x7fff001fecac = t467;
    *(uint8_t*)0x7fff001fecab = t468;
    *(uint8_t*)0x7fff001fecaa = t469;
    *(uint8_t*)0x7fff001feca9 = t470;
    *(uint64_t*)0x7fff001feca8 = v3078;

    // 0x140c9859c: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3146;

    // 0x140c985d2: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v3195;

    // 0x140c985fd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3317;

    // 0x140c98614: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3346;

    // 0x140c9865c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98673: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x140c98686: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3493;

    // 0x140c9869d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3524;

    // 0x140c986a7: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3455;

    // 0x140c987cd: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3584;

    // 0x140c987e3: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c987f3: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3925;

    // 0x140c98816: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98834: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2859;

    // 0x140c98842: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4078;

    // 0x140c98856: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4114;

    // 0x140c98870: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v4164;

    // 0x140c988a3: mov dword ptr [rbp - 0x124], edi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x140c988ac: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4185;

    // 0x140c988b6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4238;

    // 0x140c988c1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4284;

    // 0x140c988d2: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4229;

    // 0x140c988f1: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140c98900: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x140c9890a: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98913: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98931: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c98965: mov dword ptr [rbp - 0x98], r8d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140c98989: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140c98992: mov dword ptr [rbp - 0xa0], r8d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140c989a3: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x2b05;

    // 0x140c989a8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4640;

    // 0x140c989b1: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v4660;

    // 0x140c989ba: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c989c0: mov dword ptr [rbp - 0xa8], ebx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140c989d5: mov dword ptr [rbp - 0x88], r14d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140c989de: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c989e5: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140c98a13: cmp word ptr [rbp - 0xb0], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98a21: test r11d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98a32: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98a3e: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98a9b: cmp dword ptr [rbp - 0xa0], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98b0c: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x1a8e;

    // 0x140c98b1c: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98b29: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98b3d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5225;

    // 0x140c98b8a: cmp ax, r14w
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x140c98c07: cmp word ptr [rbp - 8], di
    *(bytes<0>*)<sym> = 0xffce;

    // 0x140c98c0f: test bx, bx
    *(bytes<0>*)<sym> = 0x32;

    // 0x140c98c1f: test dx, dx
    *(bytes<0>*)<sym> = 0x21;

    // 0x140c98c28: cmp r13w, di
    *(bytes<0>*)<sym> = 0xffdf;

    // 0x140c98c6b: cmp r10w, r13w
    *(bytes<0>*)<sym> = 0xf800;

    // 0x140c98c72: cmp r10w, si
    *(bytes<0>*)<sym> = 0xf0ca;

    // 0x140c98ca4: cmp si, bx
    *(bytes<0>*)<sym> = 0xf189;

    // 0x140c98cc0: cmp bx, dx
    *(bytes<0>*)<sym> = 0xa;

    // 0x140c98ce9: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x2;
    *(uint32_t*)0x7fff001fede8 = 0x233;

    // 0x140c98d00: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x1a70a;

    // 0x140c98d2e: cmp esi, edi
    *(bytes<0>*)<sym> = 0x230a;

    // 0x140c98d4d: cmp r9d, 0x26a4
    *(bytes<0>*)<sym> = 0xffffe0a3;

    // 0x140c98d5e: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98d9b: cmp r15d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x1dc00;

    // 0x140c98da4: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x92000;

    // 0x140c98dd3: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffd4b2;

    // 0x140c98dd8: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x14b2;

    // 0x140c98e29: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98e57: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98e63: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98e9f: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98ea7: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98f03: cmp dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c98f0e: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140c98f32: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xa4;
    *(uint8_t*)0x7fff001fed4a = 0x9f;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v6790;

    // 0x140c98f41: lea ecx, [r15 + r8]
    *(bytes<0>*)<sym> = t471;

    // 0x140c98f56: mov edi, r10d
    *(bytes<0>*)<sym> = t472;

    // 0x140c98f67: and r8d, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x140c98f6a: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t474;
    *(uint8_t*)0x7fff001fee2e = t475;
    *(uint8_t*)0x7fff001fee2d = t476;
    *(uint8_t*)0x7fff001fee2c = t477;
    *(uint8_t*)0x7fff001fee2b = t478;
    *(uint8_t*)0x7fff001fee2a = t479;
    *(uint8_t*)0x7fff001fee29 = t480;
    *(uint64_t*)0x7fff001fee28 = v6828;

    // 0x140c98f72: cmp sil, bl
    *(bytes<0>*)<sym> = t481;

    // 0x140c98f7b: cmp sil, cl
    *(bytes<0>*)<sym> = t482;

    // 0x140c98f8f: mov byte ptr [rdx + rax], r11b
    *(uint8_t*)0x7fff001fed10 = t483;
    *(uint8_t*)0x7fff001fed10 = t483;

    // 0x140c98f93: mov eax, dword ptr [r14 + r9]
    *(bytes<0>*)<sym> = t484;

    // 0x140c98f9a: movzx edi, r10b
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x140c98fa0: and ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x140c98fa2: add ecx, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x140c98fa4: lea esi, [rax + rdi]
    *(bytes<0>*)<sym> = t489;

    // 0x140c98fa9: sub esi, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x140c98fb0: and ebx, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x140c98fb2: and esi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x140c98fbc: shr ecx, 0xe
    *(bytes<0>*)<sym> = t493;

    // 0x140c98fc1: cmp di, bx
    *(bytes<0>*)<sym> = t494;

    // 0x140c98fc7: add ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x140c98fcb: and edi, r9d
    *(bytes<0>*)<sym> = t496;

    // 0x140c98fce: cmp bx, si
    *(bytes<0>*)<sym> = t497;

    // 0x140c98fd5: mov ebx, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x140c98fd7: shl ecx, 0xe
    *(bytes<0>*)<sym> = t499;

    // 0x140c98fda: or ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x140c98fdc: and ebx, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x140c98fdf: shr eax, 0x1c
    *(bytes<0>*)<sym> = t502;

    // 0x140c98fe2: test edi, edi
    *(bytes<0>*)<sym> = v7072;

    // 0x140c98fed: cmp di, bx
    *(bytes<0>*)<sym> = t503;

    // 0x140c98ff3: movzx eax, dl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x140c98ff6: shl eax, 0x1c
    *(bytes<0>*)<sym> = t506;

    // 0x140c98ffe: and ecx, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x140c99000: or ecx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x140c99002: mov dword ptr [r14 + r11], ecx
    *(uint8_t*)0x7fff001fed13 = t509;
    *(uint8_t*)0x7fff001fed12 = t510;
    *(uint8_t*)0x7fff001fed11 = t511;
    *(uint8_t*)0x7fff001fed10 = t512;
    *(uint32_t*)0x7fff001fed10 = v7193;

    // 0x140c99027: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7234;

    // 0x140c9902f: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t513;

    // 0x140c99034: and edx, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x140c99039: shr esi, 0xe
    *(bytes<0>*)<sym> = t515;

    // 0x140c9903c: cmp dx, 1
    *(bytes<0>*)<sym> = t516;

    // 0x140c99044: or ecx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x140c99046: shl esi, 0xe
    *(bytes<0>*)<sym> = t518;

    // 0x140c99049: or esi, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140c9904b: and ecx, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x140c9904e: shr eax, 0x1c
    *(bytes<0>*)<sym> = t521;

    // 0x140c99051: cmp cx, 1
    *(bytes<0>*)<sym> = t522;

    // 0x140c99057: and esi, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x140c99059: movzx eax, al
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x140c9905c: shl eax, 0x1c
    *(bytes<0>*)<sym> = t526;

    // 0x140c9905f: or esi, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140c99064: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t528;
    *(uint8_t*)0x7fff001fed5e = t529;
    *(uint8_t*)0x7fff001fed5d = t530;
    *(uint8_t*)0x7fff001fed5c = t531;
    *(uint8_t*)0x7fff001fed5b = t532;
    *(uint8_t*)0x7fff001fed5a = t533;
    *(uint8_t*)0x7fff001fed59 = t534;
    *(uint64_t*)0x7fff001fed58 = v7367;

    // 0x140c99105: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v7524;

    // 0x140c9919c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x2;
    *(uint64_t*)0x7fff001fedf0 = v7702;

    // 0x140c991a3: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x2c;
    *(uint8_t*)0x7fff001fed56 = 0x83;
    *(uint8_t*)0x7fff001fed55 = 0x8a;
    *(uint8_t*)0x7fff001fed54 = 0xb2;
    *(uint8_t*)0x7fff001fed53 = 0x25;
    *(uint8_t*)0x7fff001fed52 = 0xe7;
    *(uint8_t*)0x7fff001fed51 = 0x60;
    *(uint64_t*)0x7fff001fed50 = v7717;

    // 0x140c991cc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7768;

    // 0x140c991fc: mov dword ptr [rcx + r12], ebx
    *(uint8_t*)0x7fff001fed13 = t532;
    *(uint8_t*)0x7fff001fed12 = t533;
    *(uint8_t*)0x7fff001fed11 = t534;
    *(uint8_t*)0x7fff001fed10 = t535;
    *(uint32_t*)0x7fff001fed10 = v7366;

    // 0x140c9921c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7864;

    // 0x140c99263: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x23032e4d79532970;

    // 0x140c9926d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7968;

    // 0x140c99281: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7985;

    // 0x140c992f0: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8009;

    // 0x140c9931f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8169;

    // 0x140c9933d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8209;

    // 0x140c9938b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8314;

    // 0x140c99392: movzx ecx, byte ptr [rbp - 8]
    *(bytes<0>*)<sym> = t536;

    // 0x140c993c0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8379;

    // 0x140c9945e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t537;
    *(uint8_t*)0x7fff001feda6 = t538;
    *(uint8_t*)0x7fff001feda5 = t539;
    *(uint8_t*)0x7fff001feda4 = t540;
    *(uint8_t*)0x7fff001feda3 = t541;
    *(uint8_t*)0x7fff001feda2 = t542;
    *(uint8_t*)0x7fff001feda1 = t543;
    *(uint64_t*)0x7fff001feda0 = v8341;

    // 0x140c99491: cmp rbx, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x140c9949c: and ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x140c994a1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t546;
    *(uint8_t*)0x7fff001fee16 = t547;
    *(uint8_t*)0x7fff001fee15 = t548;
    *(uint8_t*)0x7fff001fee14 = t549;
    *(uint8_t*)0x7fff001fee13 = t550;
    *(uint8_t*)0x7fff001fee12 = t551;
    *(uint8_t*)0x7fff001fee11 = t552;
    *(uint64_t*)0x7fff001fee10 = v8651;

    // 0x140c994a8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t553;
    *(uint8_t*)0x7fff001fed9e = t554;
    *(uint8_t*)0x7fff001fed9d = t555;
    *(uint8_t*)0x7fff001fed9c = t556;
    *(uint8_t*)0x7fff001fed9b = t557;
    *(uint8_t*)0x7fff001fed9a = t558;
    *(uint8_t*)0x7fff001fed99 = t559;
    *(uint64_t*)0x7fff001fed98 = v8644;

    // 0x140c994f2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t560;
    *(uint8_t*)0x7fff001fed6e = t561;
    *(uint8_t*)0x7fff001fed6d = t562;
    *(uint8_t*)0x7fff001fed6c = t563;
    *(uint8_t*)0x7fff001fed6b = t564;
    *(uint8_t*)0x7fff001fed6a = t565;
    *(uint8_t*)0x7fff001fed69 = t566;
    *(uint64_t*)0x7fff001fed68 = v8755;

    // 0x140c99557: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x75;
    *(uint8_t*)0x7fff001fed46 = 0x61;
    *(uint8_t*)0x7fff001fed45 = 0xab;
    *(uint8_t*)0x7fff001fed44 = 0xf1;
    *(uint8_t*)0x7fff001fed43 = 0xd2;
    *(uint8_t*)0x7fff001fed42 = 0x6c;
    *(uint8_t*)0x7fff001fed41 = 0xca;
    *(uint64_t*)0x7fff001fed40 = v8870;

    // 0x140c99562: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8890;

    // 0x140c9958f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8952;

    // 0x140c9965e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9184;

    // 0x140c996a8: cmp r13, rax
    *(bytes<0>*)<sym> = t567;

    // 0x140c996b3: movzx eax, dil
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x140c996b7: and ecx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x140c996bc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t571;
    *(uint8_t*)0x7fff001fee1e = t572;
    *(uint8_t*)0x7fff001fee1d = t573;
    *(uint8_t*)0x7fff001fee1c = t574;
    *(uint8_t*)0x7fff001fee1b = t575;
    *(uint8_t*)0x7fff001fee1a = t576;
    *(uint8_t*)0x7fff001fee19 = t577;
    *(uint64_t*)0x7fff001fee18 = v9299;

    // 0x140c996ef: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t578;
    *(uint8_t*)0x7fff001fed3e = t579;
    *(uint8_t*)0x7fff001fed3d = t580;
    *(uint8_t*)0x7fff001fed3c = t581;
    *(uint8_t*)0x7fff001fed3b = t582;
    *(uint8_t*)0x7fff001fed3a = t583;
    *(uint8_t*)0x7fff001fed39 = t584;
    *(uint64_t*)0x7fff001fed38 = v9370;

    // 0x140c9973a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v9486;

    // 0x140c99802: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x32;
    *(uint8_t*)0x7fff001fed36 = 0x89;
    *(uint8_t*)0x7fff001fed35 = 0x3c;
    *(uint8_t*)0x7fff001fed34 = 0xae;
    *(uint8_t*)0x7fff001fed33 = 0x8b;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0x63;
    *(uint64_t*)0x7fff001fed30 = v9664;

    // 0x140c99819: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x5;
    *(uint8_t*)0x7fff001fedfe = 0xa9;
    *(uint8_t*)0x7fff001fedfd = 0xaa;
    *(uint8_t*)0x7fff001fedfc = 0x10;
    *(uint8_t*)0x7fff001fedfb = 0x88;
    *(uint8_t*)0x7fff001fedfa = 0x79;
    *(uint8_t*)0x7fff001fedf9 = 0x92;
    *(uint64_t*)0x7fff001fedf8 = v9686;

    // 0x140c998c8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t592;
    *(uint8_t*)0x7fff001fedde = t593;
    *(uint8_t*)0x7fff001feddd = t594;
    *(uint8_t*)0x7fff001feddc = t595;
    *(uint8_t*)0x7fff001feddb = t596;
    *(uint8_t*)0x7fff001fedda = t597;
    *(uint8_t*)0x7fff001fedd9 = t598;
    *(uint64_t*)0x7fff001fedd8 = v9979;

    // 0x140c99a40: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t599;
    *(uint8_t*)0x7fff001fedbe = t600;
    *(uint8_t*)0x7fff001fedbd = t601;
    *(uint8_t*)0x7fff001fedbc = t602;
    *(uint8_t*)0x7fff001fedbb = t603;
    *(uint8_t*)0x7fff001fedba = t604;
    *(uint8_t*)0x7fff001fedb9 = t605;
    *(uint64_t*)0x7fff001fedb8 = v10491;

    // 0x140c99acf: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10169;

    // 0x140c99b86: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t606;
    *(uint8_t*)0x7fff001fed1e = t607;
    *(uint8_t*)0x7fff001fed1d = t608;
    *(uint8_t*)0x7fff001fed1c = t609;
    *(uint8_t*)0x7fff001fed1b = t610;
    *(uint8_t*)0x7fff001fed1a = t611;
    *(uint8_t*)0x7fff001fed19 = t612;
    *(uint64_t*)0x7fff001fed18 = v10863;

    // 0x140c99bbc: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99bd2: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99bf1: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99c0a: mov qword ptr [r14 + rdx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11035;

    // 0x140c99c15: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99c2b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99c37: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99c6c: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99c7f: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99c87: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c99c95: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v11262;

    // 0x140c99c9d: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v11275;

    // 0x140c99ca2: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t627;
    *(uint8_t*)0x7fff001fee76 = t628;
    *(uint8_t*)0x7fff001fee75 = t629;
    *(uint8_t*)0x7fff001fee74 = t630;
    *(uint8_t*)0x7fff001fee73 = t631;
    *(uint8_t*)0x7fff001fee72 = t632;
    *(uint8_t*)0x7fff001fee71 = t633;
    *(uint64_t*)0x7fff001fee70 = v10223;

    // 0x140c99cab: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v11299;

    // 0x140c99cb3: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10707;

    // 0x140c99cc2: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t641;
    *(uint8_t*)0x7fff001fef46 = t642;
    *(uint8_t*)0x7fff001fef45 = t643;
    *(uint8_t*)0x7fff001fef44 = t644;
    *(uint8_t*)0x7fff001fef43 = t645;
    *(uint8_t*)0x7fff001fef42 = t646;
    *(uint8_t*)0x7fff001fef41 = t647;
    *(uint64_t*)0x7fff001fef40 = v11323;

    // 0x140c99dc7: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11631;

    // 0x140c99ddb: movzx ecx, byte ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t648;

    // 0x140c99eb1: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t649;
    *(uint8_t*)0x7fff001fef6e = t650;
    *(uint8_t*)0x7fff001fef6d = t651;
    *(uint8_t*)0x7fff001fef6c = t652;
    *(uint8_t*)0x7fff001fef6b = t653;
    *(uint8_t*)0x7fff001fef6a = t654;
    *(uint8_t*)0x7fff001fef69 = t655;
    *(uint64_t*)0x7fff001fef68 = v11920;

    // 0x140c99fa0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t656;
    *(uint8_t*)0x7fff001fefb6 = t657;
    *(uint8_t*)0x7fff001fefb5 = t658;
    *(uint8_t*)0x7fff001fefb4 = t659;
    *(uint8_t*)0x7fff001fefb3 = t660;
    *(uint8_t*)0x7fff001fefb2 = t661;
    *(uint8_t*)0x7fff001fefb1 = t662;
    *(uint64_t*)0x7fff001fefb0 = v12231;

    // 0x140c9a067: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t663;
    *(uint8_t*)0x7fff001fefde = t664;
    *(uint8_t*)0x7fff001fefdd = t665;
    *(uint8_t*)0x7fff001fefdc = t666;
    *(uint8_t*)0x7fff001fefdb = t667;
    *(uint8_t*)0x7fff001fefda = t668;
    *(uint8_t*)0x7fff001fefd9 = t669;
    *(uint64_t*)0x7fff001fefd8 = v12468;

    // 0x14043d21b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14043d220;

    // 0x14043d228: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14043d22c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t670;
    *(uint8_t*)0x7fff001feff6 = t671;
    *(uint8_t*)0x7fff001feff5 = t672;
    *(uint8_t*)0x7fff001feff4 = t673;
    *(uint8_t*)0x7fff001feff3 = t674;
    *(uint8_t*)0x7fff001feff2 = t675;
    *(uint8_t*)0x7fff001feff1 = t676;
    *(uint64_t*)0x7fff001feff0 = v12679;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t677;
    *(uint8_t*)0x7fff001fefee = t678;
    *(uint8_t*)0x7fff001fefed = t679;
    *(uint8_t*)0x7fff001fefec = t680;
    *(uint8_t*)0x7fff001fefeb = t681;
    *(uint8_t*)0x7fff001fefea = t682;
    *(uint8_t*)0x7fff001fefe9 = t683;
    *(uint64_t*)0x7fff001fefe8 = v12687;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t684;
    *(uint8_t*)0x7fff001fefe6 = t685;
    *(uint8_t*)0x7fff001fefe5 = t686;
    *(uint8_t*)0x7fff001fefe4 = t687;
    *(uint8_t*)0x7fff001fefe3 = t688;
    *(uint8_t*)0x7fff001fefe2 = t689;
    *(uint8_t*)0x7fff001fefe1 = t690;
    *(uint64_t*)0x7fff001fefe0 = v12719;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t691;
    *(uint8_t*)0x7fff001fefde = t692;
    *(uint8_t*)0x7fff001fefdd = t693;
    *(uint8_t*)0x7fff001fefdc = t694;
    *(uint8_t*)0x7fff001fefdb = t695;
    *(uint8_t*)0x7fff001fefda = t696;
    *(uint8_t*)0x7fff001fefd9 = t697;
    *(uint64_t*)0x7fff001fefd8 = v12717;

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
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;
```
