# Devirtualized pseudocode — chain driver_1403ad6c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ad6c2` |
| seed | `0x9e4128a23820e0c7` |
| insns_emulated | `4000` |
| expected_insns | `2476` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25134` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2367 |
| raw mem_writes | 4716 |
| stmts after lifting | 4313 |
| constant-only writes before fold | 2391 |
| constant-only writes after fold  | 2391 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1699 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25136
```

## CSE common sub-expressions

```
    t1 = (v3990 ^ v3988)
    t2 = (v3992 * v3988)
    t3 = (v4003 >> 0x3c)
    t4 = (v4012 >> 0x20)
    t5 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
    t6 = (v4021 ^ v3999)
    t7 = (v4050 * v3988)
    t8 = (v4063 ^ v4061)
    t9 = (v4065 * v4061)
   t10 = (v4076 >> 0x3c)
   t11 = (v4085 >> 0x20)
   t12 = (v4087 >> (zext<64>(extract<7:0>(v4078)) & 0x3f))
   t13 = (v4094 ^ v4072)
   t14 = (v4101 * v4061)
   t15 = (v4057 ^ v4108)
   t16 = (v4119 ^ v4112)
   t17 = (v4130 ^ v4128)
   t18 = (v4143 * v4128)
   t19 = (v4154 >> 0x3c)
   t20 = (v4163 >> 0x20)
   t21 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t22 = (v4172 ^ v4150)
   t23 = (v4179 * v4128)
   t24 = (v4186 ^ v4108)
   t25 = (v3986 ^ v4208)
   t26 = (v4210 * v4208)
   t27 = (v4221 >> 0x3c)
   t28 = (v4230 >> 0x20)
   t29 = (v4232 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t30 = (v4246 ^ v4190)
   t31 = (v4248 | v4121)
   t32 = (v4239 ^ v4217)
   t33 = (v4262 * v4208)
   t34 = (v4269 ^ v4108)
   t35 = (v4280 ^ v4273)
   t36 = (v4282 | v4255)
   t37 = concat(0x0, ((v4307 == 1) ? 0x1 : 0x0))
   t38 = (v4442 * v2057)
   t39 = (v5746 ^ v5744)
   t40 = (v5748 * v5744)
   t41 = (v5759 >> 0x3c)
   t42 = (v5768 >> 0x20)
   t43 = (v5770 >> (zext<64>(extract<7:0>(v5761)) & 0x3f))
   t44 = (v5777 ^ v5755)
   t45 = (v5784 * v5744)
   t46 = (v5791 ^ v4108)
   t47 = (v5795 - v5678)
   t48 = (v5864 + v5856)
   t49 = (v6094 - v6053)
   t50 = (v6104 + v6053)
   t51 = (v6142 * v6149)
   t52 = (v6157 + v6151)
   t53 = (v6172 + v6164)
   t54 = (v6204 * v6210)
   t55 = (v6174 + v6214)
   t56 = (v6414 * v6208)
   t57 = (v6212 * v6427)
   t58 = (v6429 + v6423)
   t59 = (v6421 * v6427)
   t60 = (v6441 + v6214)
   t61 = (v6724 - v6722)
   t62 = (v6726 - v6715)
   t63 = (v6744 + v6742)
   t64 = (v6768 + v6754)
   t65 = (v7721 + v7708)
   t66 = zext<?>(v7866)
   t67 = (v8835 ^ v8831)
   t68 = (v8837 * v8831)
   t69 = (v8848 >> 0x3c)
   t70 = (v8857 >> 0x20)
   t71 = (v8859 >> (zext<64>(extract<7:0>(v8850)) & 0x3f))
   t72 = (v8875 ^ v8873)
   t73 = (v8879 * v8873)
   t74 = (v8890 >> 0x3c)
   t75 = (v8899 >> 0x20)
   t76 = (v8901 >> (zext<64>(extract<7:0>(v8892)) & 0x3f))
   t77 = (v8866 ^ v8844)
   t78 = (v8915 * v8831)
   t79 = (v8908 ^ v8886)
   t80 = (v8926 * v8873)
   t81 = (v8933 ^ v8922)
   t82 = (v8944 ^ v8937)
   t83 = (v8955 ^ v8953)
   t84 = (v8957 * v8953)
   t85 = (v8968 >> 0x3c)
   t86 = (v8977 >> 0x20)
   t87 = (v8979 >> (zext<64>(extract<7:0>(v8970)) & 0x3f))
   t88 = (v8986 ^ v8964)
   t89 = (v8993 * v8953)
   t90 = (v9000 ^ v8922)
   t91 = (v9011 ^ v9004)
   t92 = (v9013 | v8946)
   t93 = concat(0x0, ((v9032 == 1) ? 0x1 : 0x0))
   t94 = (v9038 ^ v9036)
   t95 = (v9040 * v9036)
   t96 = (v9051 >> 0x3c)
   t97 = (v9060 >> 0x20)
   t98 = (v9062 >> (zext<64>(extract<7:0>(v9053)) & 0x3f))
   t99 = (v9069 ^ v9047)
  t100 = (v9076 * v9036)
  t101 = (v9083 ^ v8922)
  t102 = concat(0x0, ((v9102 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v9108)
  t104 = (v9129 ^ v9125)
  t105 = (v9131 * v9125)
  t106 = (v9142 >> 0x3c)
  t107 = (v9151 >> 0x20)
  t108 = (v9153 >> (zext<64>(extract<7:0>(v9144)) & 0x3f))
  t109 = (v9160 ^ v9138)
  t110 = (v9176 ^ v9174)
  t111 = (v9178 * v9174)
  t112 = (v9189 >> 0x3c)
  t113 = (v9198 >> 0x20)
  t114 = (v9200 >> (zext<64>(extract<7:0>(v9191)) & 0x3f))
  t115 = (v9167 * v9125)
  t116 = (v9207 ^ v9185)
  t117 = (v9218 * v9174)
  t118 = (v9225 ^ v9214)
  t119 = (v9238 ^ v9236)
  t120 = (v9240 * v9236)
  t121 = (v9251 >> 0x3c)
  t122 = (v9260 >> 0x20)
  t123 = (v9262 >> (zext<64>(extract<7:0>(v9253)) & 0x3f))
  t124 = (v9276 ^ v9229)
  t125 = (v9269 ^ v9247)
  t126 = (v9285 * v9236)
  t127 = (v9292 ^ v9214)
  t128 = (v9303 ^ v9296)
  t129 = zext<?>(v9314)
  t130 = (v9305 | v9278)
  t131 = concat(0x0, ((v9334 == 1) ? 0x1 : 0x0))
  t132 = (v9340 ^ v9338)
  t133 = (v9342 * v9338)
  t134 = (v9353 >> 0x3c)
  t135 = (v9362 >> 0x20)
  t136 = (v9364 >> (zext<64>(extract<7:0>(v9355)) & 0x3f))
  t137 = (v9371 ^ v9349)
  t138 = (v9378 * v9338)
  t139 = (v9385 ^ v9214)
  t140 = concat(0x0, ((v9411 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v9415)
  t142 = (v9430 | v9315)
  t143 = (v8544 * v9437)
  t144 = (v9467 - v9463)
  t145 = (v9483 + v9475)
  t146 = (v9493 + v9463)
  t147 = (v9501 + v9511)
  t148 = zext<?>(v9529)
  t149 = zext<?>(v9534)
  t150 = (v9542 >> 0x1a)
  t151 = concat(0x0, ((v9562 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v9570)
  t153 = (v9579 << 0x1a)
  t154 = (v9535 | v9581)
  t155 = (v9544 >> 0x34)
  t156 = concat(0x0, ((v9614 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v9618)
  t158 = zext<?>(v9626)
  t159 = (v9627 << 0x34)
  t160 = (v9588 & v9642)
  t161 = (v9644 | v9635)
  t162 = (v9858 - v9651)
  t163 = (v9963 | v9437)
  t164 = (v9967 * v9860)
  t165 = (v9978 - v9651)
  t166 = (v9974 + v9651)
  t167 = (v9980 - v9974)
  t168 = (v11036 << 0x20)
  t169 = (v11054 ^ v11052)
  t170 = (v11056 * v11052)
  t171 = (v11067 >> 0x3c)
  t172 = (v11076 >> 0x20)
  t173 = (v11078 >> (zext<64>(extract<7:0>(v11069)) & 0x3f))
  t174 = zext<?>(v11092)
  t175 = (v11085 ^ v11063)
  t176 = (v11100 * v11052)
  t177 = (v11113 ^ v11111)
  t178 = (v11115 * v11111)
  t179 = (v11126 >> 0x3c)
  t180 = (v11135 >> 0x20)
  t181 = (v11137 >> (zext<64>(extract<7:0>(v11128)) & 0x3f))
  t182 = (v11144 ^ v11122)
  t183 = (v11151 * v11111)
  t184 = (v11107 ^ v11158)
  t185 = (v11169 ^ v11162)
  t186 = (v11180 ^ v11178)
  t187 = (v11182 * v11178)
  t188 = (v11193 >> 0x3c)
  t189 = (v11202 >> 0x20)
  t190 = (v11204 >> (zext<64>(extract<7:0>(v11195)) & 0x3f))
  t191 = (v11211 ^ v11189)
  t192 = (v11218 * v11178)
  t193 = (v11225 ^ v11158)
  t194 = (v11236 ^ v11229)
  t195 = zext<?>(v11253)
  t196 = (v11312 * v11254)
  t197 = (v11238 | v11171)
  t198 = concat(0x0, ((v11336 == 1) ? 0x1 : 0x0))
  t199 = (v11342 ^ v11340)
  t200 = (v11344 * v11340)
  t201 = (v11355 >> 0x3c)
  t202 = (v11364 >> 0x20)
  t203 = (v11366 >> (zext<64>(extract<7:0>(v11357)) & 0x3f))
  t204 = (v11373 ^ v11351)
  t205 = (v11380 * v11340)
  t206 = (v11387 ^ v11158)
  t207 = concat(0x0, ((v11406 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v11412)
  t209 = (v11045 ^ v11433)
  t210 = (v11435 * v11433)
  t211 = (v11446 >> 0x3c)
  t212 = (v11455 >> 0x20)
  t213 = (v11457 >> (zext<64>(extract<7:0>(v11448)) & 0x3f))
  t214 = (v11464 ^ v11442)
  t215 = (v11471 * v11433)
  t216 = (v11478 ^ v11158)
  t217 = (v11272 + v11320)
  t218 = (v11502 - v11500)
  t219 = (v11512 + v11504)
  t220 = (v11514 * v11420)
  t221 = (v11645 - v11320)
  t222 = (v11664 - v11633)
  t223 = (v11680 + v11672)
  t224 = (v11320 + v11633)
  t225 = (v11291 - v11734)
  t226 = (v11747 - v11730)
  t227 = (v11755 + v11763)
  t228 = (v11500 + v11633)
  t229 = (v11788 + v11730)
  t230 = (v11812 - v11804)
  t231 = (v12295 - v11320)
  t232 = (v12303 - v11633)
  t233 = (v12311 - v11730)
  t234 = (v12329 - v12031)
  t235 = (v12345 + v12337)
  t236 = (v12373 + v11734)
  t237 = (v12381 + v11730)
  t238 = (v12397 + v12031)
  t239 = (v12415 + v12413)
  t240 = (v12450 - v12457)
  t241 = (v12467 + v12459)
  t242 = (v12603 + v12457)
  t243 = (v12597 - v12607)
  t244 = (v12628 + v12620)
  t245 = -(v12751)
  t246 = (v12771 ^ v12767)
  t247 = (v12773 * v12767)
  t248 = (v12784 >> 0x3c)
  t249 = (v12793 >> 0x20)
  t250 = (v12795 >> (zext<64>(extract<7:0>(v12786)) & 0x3f))
  t251 = (v12809 - v12457)
  t252 = (v12769 ^ v12819)
  t253 = (v12821 * v12819)
  t254 = (v12832 >> 0x3c)
  t255 = (v12841 >> 0x20)
  t256 = (v12843 >> (zext<64>(extract<7:0>(v12834)) & 0x3f))
  t257 = (v12802 ^ v12780)
  t258 = (v12857 * v12767)
  t259 = (v12850 ^ v12828)
  t260 = (v12868 * v12819)
  t261 = (v12875 ^ v12864)
  t262 = (v12886 ^ v12879)
  t263 = (v12469 + v12928)
  t264 = (v12936 * v12944)
  t265 = (v12888 * v12950)
  t266 = (v12952 + v12811)
  t267 = (v12964 - v12946)
  t268 = (v12980 + v12972)
  t269 = (v12982 * v12994)
  t270 = (v12990 + v12811)
  t271 = (v13008 - v12946)
  t272 = (v13016 - v12996)
  t273 = (v13032 + v13024)
  t274 = (v12928 - v12946)
  t275 = (v13086 - v12946)
  t276 = (v13094 + v12946)
  t277 = (v13102 - v12996)
  t278 = (v13110 - v12996)
  t279 = (v13118 + v12996)
  t280 = (v13126 - v13152)
  t281 = (v13134 - v13152)
  t282 = (v13142 + v13152)
  t283 = (v13196 - v13214)
  t284 = (v13204 + v13214)
  t285 = (v12944 | v12994)
  t286 = (v13322 * v13305)
  t287 = (v13334 - v13330)
  t288 = (v13350 + v13342)
  t289 = (v13364 + v13360)
  t290 = -(v13372)
  t291 = (v13396 - v13330)
  t292 = (v13404 - v13360)
  t293 = (v13428 + v13420)
  t294 = (v13330 + v13312)
  t295 = (v13438 + v13360)
  t296 = (v13462 + v13454)
  t297 = (v13464 + v13490)
  t298 = concat(extract<63:8>(v13454), 0x0)
  t299 = concat(extract<63:8>(v13513), 0x0)
  t300 = (v13529 * v13527)
  t301 = (v13553 - v13543)
  t302 = (v13571 * v13517)
  t303 = (v13577 * v13517)
  t304 = (v13588 * v13517)
  t305 = (v13619 - v13621)
  t306 = (v13573 + v13543)
  t307 = (v13584 - v13666)
  t308 = (v13305 | v11712)
  t309 = (v13590 - v13704)
  t310 = (v13706 * v13686)
  t311 = -(v13704)
  t312 = (v13718 - v13714)
  t313 = (v13531 - v13666)
  t314 = (v13818 + v7840)
  t315 = (v13865 - v13714)
  t316 = (v13873 - v13714)
  t317 = (v13881 + v13714)
  t318 = (v13921 - v13937)
  t319 = (v13929 + v13937)
  t320 = (v14171 * v14153)
  t321 = (v14179 + v14134)
  t322 = -(v14183)
  t323 = (v14243 + v14227)
  t324 = (v14467 * v14469)
  t325 = (v14475 + v14469)
  t326 = (v14496 - v14489)
  t327 = (v14506 + v14498)
  t328 = zext<?>(v14542)
  t329 = zext<?>(v14551)
  t330 = zext<?>(v14556)
  t331 = zext<?>(v14564)
  t332 = (v14574 >> 0x1a)
  t333 = zext<?>(v14583)
  t334 = zext<?>(v14586)
  t335 = zext<?>(v14602)
  t336 = zext<?>(v14611)
  t337 = (v14603 << 0x1a)
  t338 = (v14565 | v14619)
  t339 = (v14538 >> 0x34)
  t340 = (v14626 & v14778)
  t341 = zext<?>(v14788)
  t342 = (v14789 << 0x34)
  t343 = (v14780 | v14791)
  t344 = (v14805 * v14798)
  t345 = (v14811 * v14798)
  t346 = (v14821 | v11712)
  t347 = (v14828 | v11254)
  t348 = (v14842 + v14813)
  t349 = (v14880 * v14844)
  t350 = (v14807 + v14887)
  t351 = (v14852 - v14887)
  t352 = (v14844 - v14887)
  t353 = (v14891 + v14917)
  t354 = (v14915 - v14917)
  t355 = (v15042 * v15060)
  t356 = (v15066 - v15062)
  t357 = (v15074 + v15082)
  t358 = (v15108 + v15062)
  t359 = (v15124 + v15116)
  t360 = (v15159 - v14962)
  t361 = (v15169 + v15161)
  t362 = (v15171 * v14819)
  t363 = (v15193 - v15179)
  t364 = (v15211 + v15209)
  t365 = (v15225 + v15179)
  t366 = (v15241 + v15233)
  t367 = (v15243 + v15221)
  t368 = (v15326 * v15060)
  t369 = (v15316 - v15334)
  t370 = (v15358 + v15350)
  t371 = (v15350 - v15368)
  t372 = (v15380 + v15372)
  t373 = (v15410 + v15334)
  t374 = (v15426 + v15368)
  t375 = (v15450 + v15442)
  t376 = (v15452 + v12429)
  t377 = (v15634 * v15632)
  t378 = (v15640 >> 0x20)
  t379 = (v15649 >> 0x3c)
  t380 = (v15642 >> (zext<64>(extract<7:0>(v15651)) & 0x3f))
  t381 = (v15658 ^ v15636)
  t382 = (v15667 * v15632)
  t383 = (v15674 ^ v15628)
  t384 = (v15630 << 0x30)
  t385 = (v15685 | v15524)
  t386 = (v15699 * v15678)
  t387 = -(v15701)
  t388 = (v15717 * v15678)
  t389 = (v15723 ^ v15628)
  t390 = (v15725 ^ v15719)
  t391 = (v15739 * v15678)
  t392 = (v15745 - v15741)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v3986)
  t478 = extract<55:48>(v3986)
  t479 = extract<47:40>(v3986)
  t480 = extract<39:32>(v3986)
  t481 = extract<31:24>(v3986)
  t482 = extract<23:16>(v3986)
  t483 = extract<15:8>(v3986)
  t484 = extract<63:56>(v4108)
  t485 = extract<55:48>(v4108)
  t486 = extract<47:40>(v4108)
  t487 = extract<39:32>(v4108)
  t488 = extract<31:24>(v4108)
  t489 = extract<23:16>(v4108)
  t490 = extract<15:8>(v4108)
  t491 = extract<63:56>(v4452)
  t492 = extract<55:48>(v4452)
  t493 = extract<47:40>(v4452)
  t494 = extract<39:32>(v4452)
  t495 = extract<31:24>(v4452)
  t496 = extract<23:16>(v4452)
  t497 = extract<15:8>(v4452)
  t498 = extract<63:56>(v4480)
  t499 = extract<55:48>(v4480)
  t500 = extract<47:40>(v4480)
  t501 = extract<39:32>(v4480)
  t502 = extract<31:24>(v4480)
  t503 = extract<23:16>(v4480)
  t504 = extract<15:8>(v4480)
  t505 = extract<63:56>(v4506)
  t506 = extract<55:48>(v4506)
  t507 = extract<47:40>(v4506)
  t508 = extract<39:32>(v4506)
  t509 = extract<31:24>(v4506)
  t510 = extract<23:16>(v4506)
  t511 = extract<15:8>(v4506)
  t512 = extract<63:56>(v4532)
  t513 = extract<55:48>(v4532)
  t514 = extract<47:40>(v4532)
  t515 = extract<39:32>(v4532)
  t516 = extract<31:24>(v4532)
  t517 = extract<23:16>(v4532)
  t518 = extract<15:8>(v4532)
  t519 = extract<63:56>(v4545)
  t520 = extract<55:48>(v4545)
  t521 = extract<47:40>(v4545)
  t522 = extract<39:32>(v4545)
  t523 = extract<31:24>(v4545)
  t524 = extract<23:16>(v4545)
  t525 = extract<15:8>(v4545)
  t526 = extract<63:56>(v4558)
  t527 = extract<55:48>(v4558)
  t528 = extract<47:40>(v4558)
  t529 = extract<39:32>(v4558)
  t530 = extract<31:24>(v4558)
  t531 = extract<23:16>(v4558)
  t532 = extract<15:8>(v4558)
  t533 = extract<63:56>(v6108)
  t534 = extract<55:48>(v6108)
  t535 = extract<47:40>(v6108)
  t536 = extract<39:32>(v6108)
  t537 = extract<31:24>(v6108)
  t538 = extract<23:16>(v6108)
  t539 = extract<15:8>(v6108)
  t540 = extract<63:56>(v6494)
  t541 = extract<55:48>(v6494)
  t542 = extract<47:40>(v6494)
  t543 = extract<39:32>(v6494)
  t544 = extract<31:24>(v6494)
  t545 = extract<23:16>(v6494)
  t546 = extract<15:8>(v6494)
  t547 = extract<63:56>(v6547)
  t548 = extract<55:48>(v6547)
  t549 = extract<47:40>(v6547)
  t550 = extract<39:32>(v6547)
  t551 = extract<31:24>(v6547)
  t552 = extract<23:16>(v6547)
  t553 = extract<15:8>(v6547)
  t554 = extract<63:56>(v6685)
  t555 = extract<55:48>(v6685)
  t556 = extract<47:40>(v6685)
  t557 = extract<39:32>(v6685)
  t558 = extract<31:24>(v6685)
  t559 = extract<23:16>(v6685)
  t560 = extract<15:8>(v6685)
  t561 = extract<63:56>(v6700)
  t562 = extract<55:48>(v6700)
  t563 = extract<47:40>(v6700)
  t564 = extract<39:32>(v6700)
  t565 = extract<31:24>(v6700)
  t566 = extract<23:16>(v6700)
  t567 = extract<15:8>(v6700)
  t568 = extract<63:56>(v6776)
  t569 = extract<55:48>(v6776)
  t570 = extract<47:40>(v6776)
  t571 = extract<39:32>(v6776)
  t572 = extract<31:24>(v6776)
  t573 = extract<23:16>(v6776)
  t574 = extract<15:8>(v6776)
  t575 = extract<63:56>(v7052)
  t576 = extract<55:48>(v7052)
  t577 = extract<47:40>(v7052)
  t578 = extract<39:32>(v7052)
  t579 = extract<31:24>(v7052)
  t580 = extract<23:16>(v7052)
  t581 = extract<15:8>(v7052)
  t582 = extract<63:56>(v7708)
  t583 = extract<55:48>(v7708)
  t584 = extract<47:40>(v7708)
  t585 = extract<39:32>(v7708)
  t586 = extract<31:24>(v7708)
  t587 = extract<23:16>(v7708)
  t588 = extract<15:8>(v7708)
  t589 = extract<63:56>(v7723)
  t590 = extract<55:48>(v7723)
  t591 = extract<47:40>(v7723)
  t592 = extract<39:32>(v7723)
  t593 = extract<31:24>(v7723)
  t594 = extract<23:16>(v7723)
  t595 = extract<15:8>(v7723)
  t596 = extract<63:56>(v7775)
  t597 = extract<55:48>(v7775)
  t598 = extract<47:40>(v7775)
  t599 = extract<39:32>(v7775)
  t600 = extract<31:24>(v7775)
  t601 = extract<23:16>(v7775)
  t602 = extract<15:8>(v7775)
  t603 = extract<63:56>(v7788)
  t604 = extract<55:48>(v7788)
  t605 = extract<47:40>(v7788)
  t606 = extract<39:32>(v7788)
  t607 = extract<31:24>(v7788)
  t608 = extract<23:16>(v7788)
  t609 = extract<15:8>(v7788)
  t610 = extract<63:56>(v7814)
  t611 = extract<55:48>(v7814)
  t612 = extract<47:40>(v7814)
  t613 = extract<39:32>(v7814)
  t614 = extract<31:24>(v7814)
  t615 = extract<23:16>(v7814)
  t616 = extract<15:8>(v7814)
  t617 = extract<63:56>(v7840)
  t618 = extract<55:48>(v7840)
  t619 = extract<47:40>(v7840)
  t620 = extract<39:32>(v7840)
  t621 = extract<31:24>(v7840)
  t622 = extract<23:16>(v7840)
  t623 = extract<15:8>(v7840)
  t624 = extract<63:56>(v7853)
  t625 = extract<55:48>(v7853)
  t626 = extract<47:40>(v7853)
  t627 = extract<39:32>(v7853)
  t628 = extract<31:24>(v7853)
  t629 = extract<23:16>(v7853)
  t630 = extract<15:8>(v7853)
  t631 = extract<31:0>(v6685)
  t632 = extract<63:56>(v7867)
  t633 = extract<55:48>(v7867)
  t634 = extract<47:40>(v7867)
  t635 = extract<39:32>(v7867)
  t636 = extract<63:56>(v7880)
  t637 = extract<55:48>(v7880)
  t638 = extract<47:40>(v7880)
  t639 = extract<39:32>(v7880)
  t640 = extract<31:24>(v7880)
  t641 = extract<23:16>(v7880)
  t642 = extract<15:8>(v7880)
  t643 = extract<63:56>(v7893)
  t644 = extract<55:48>(v7893)
  t645 = extract<47:40>(v7893)
  t646 = extract<39:32>(v7893)
  t647 = extract<31:24>(v7893)
  t648 = extract<23:16>(v7893)
  t649 = extract<15:8>(v7893)
  t650 = extract<63:56>(v7906)
  t651 = extract<55:48>(v7906)
  t652 = extract<47:40>(v7906)
  t653 = extract<39:32>(v7906)
  t654 = extract<31:24>(v7906)
  t655 = extract<23:16>(v7906)
  t656 = extract<15:8>(v7906)
  t657 = (v9087 - v9094)
  t658 = (extract<31:0>(v9106) & extract<31:0>(v9034))
  t659 = extract<31:24>(v9108)
  t660 = extract<23:16>(v9108)
  t661 = extract<15:8>(v9108)
  t662 = (0x1 | v9108)
  t663 = (v9389 - v9396)
  t664 = (extract<31:0>(v9413) & extract<31:0>(v9336))
  t665 = extract<31:0>((0x26 + v9527))
  t666 = (v9529 & 0x3ffffff)
  t667 = (v9534 - 0x26)
  t668 = (extract<31:0>(v9546) + extract<31:0>(v9568))
  t669 = (v9570 & 0x3ffffff)
  t670 = (extract<31:0>(v9616) & extract<31:0>(v9568))
  t671 = (v9618 + extract<31:0>(v9595))
  t672 = (v11092 & 0x1)
  t673 = extract<63:56>(v11254)
  t674 = extract<55:48>(v11254)
  t675 = extract<47:40>(v11254)
  t676 = extract<39:32>(v11254)
  t677 = extract<31:24>(v11253)
  t678 = extract<23:16>(v11253)
  t679 = extract<15:8>(v11253)
  t680 = (v11391 - v11398)
  t681 = (extract<31:0>(v11410) & extract<31:0>(v11338))
  t682 = extract<63:56>(v11413)
  t683 = extract<55:48>(v11413)
  t684 = extract<47:40>(v11413)
  t685 = extract<39:32>(v11413)
  t686 = extract<31:24>(v11412)
  t687 = extract<23:16>(v11412)
  t688 = extract<15:8>(v11412)
  t689 = extract<63:56>(v11482)
  t690 = extract<55:48>(v11482)
  t691 = extract<47:40>(v11482)
  t692 = extract<39:32>(v11482)
  t693 = extract<31:24>(v11482)
  t694 = extract<23:16>(v11482)
  t695 = extract<15:8>(v11482)
  t696 = extract<63:56>(v11320)
  t697 = extract<55:48>(v11320)
  t698 = extract<47:40>(v11320)
  t699 = extract<39:32>(v11320)
  t700 = extract<31:24>(v11320)
  t701 = extract<23:16>(v11320)
  t702 = extract<15:8>(v11320)
  t703 = extract<63:56>(v11734)
  t704 = extract<55:48>(v11734)
  t705 = extract<47:40>(v11734)
  t706 = extract<39:32>(v11734)
  t707 = extract<31:24>(v11734)
  t708 = extract<23:16>(v11734)
  t709 = extract<15:8>(v11734)
  t710 = extract<63:56>(v12429)
  t711 = extract<55:48>(v12429)
  t712 = extract<47:40>(v12429)
  t713 = extract<39:32>(v12429)
  t714 = extract<31:24>(v12429)
  t715 = extract<23:16>(v12429)
  t716 = extract<15:8>(v12429)
  t717 = extract<63:56>(v12607)
  t718 = extract<55:48>(v12607)
  t719 = extract<47:40>(v12607)
  t720 = extract<39:32>(v12607)
  t721 = extract<31:24>(v12607)
  t722 = extract<23:16>(v12607)
  t723 = extract<15:8>(v12607)
  t724 = extract<63:56>(v13240)
  t725 = extract<55:48>(v13240)
  t726 = extract<47:40>(v13240)
  t727 = extract<39:32>(v13240)
  t728 = extract<31:24>(v13240)
  t729 = extract<23:16>(v13240)
  t730 = extract<15:8>(v13240)
  t731 = extract<63:56>(v13494)
  t732 = extract<55:48>(v13494)
  t733 = extract<47:40>(v13494)
  t734 = extract<39:32>(v13494)
  t735 = extract<31:24>(v13494)
  t736 = extract<23:16>(v13494)
  t737 = extract<15:8>(v13494)
  t738 = extract<63:56>(v13635)
  t739 = extract<55:48>(v13635)
  t740 = extract<47:40>(v13635)
  t741 = extract<39:32>(v13635)
  t742 = extract<31:24>(v13635)
  t743 = extract<23:16>(v13635)
  t744 = extract<15:8>(v13635)
  t745 = extract<63:56>(v13686)
  t746 = extract<55:48>(v13686)
  t747 = extract<47:40>(v13686)
  t748 = extract<39:32>(v13686)
  t749 = extract<31:24>(v13686)
  t750 = extract<23:16>(v13686)
  t751 = extract<15:8>(v13686)
  t752 = extract<31:0>(v14538)
  t753 = (v14551 & 0x3ffffff)
  t754 = (v14542 & 0x3ffffff)
  t755 = extract<31:0>(v14576)
  t756 = (v14583 & 0x3ffffff)
  t757 = (0x3ffffff & v14602)
  t758 = extract<63:56>(v14650)
  t759 = extract<55:48>(v14650)
  t760 = extract<47:40>(v14650)
  t761 = extract<39:32>(v14650)
  t762 = extract<31:24>(v14650)
  t763 = extract<23:16>(v14650)
  t764 = extract<15:8>(v14650)
  t765 = extract<63:56>(v14663)
  t766 = extract<55:48>(v14663)
  t767 = extract<47:40>(v14663)
  t768 = extract<39:32>(v14663)
  t769 = extract<31:24>(v14663)
  t770 = extract<23:16>(v14663)
  t771 = extract<15:8>(v14663)
  t772 = extract<63:56>(v14676)
  t773 = extract<55:48>(v14676)
  t774 = extract<47:40>(v14676)
  t775 = extract<39:32>(v14676)
  t776 = extract<31:24>(v14676)
  t777 = extract<23:16>(v14676)
  t778 = extract<15:8>(v14676)
  t779 = extract<63:56>(v14689)
  t780 = extract<55:48>(v14689)
  t781 = extract<47:40>(v14689)
  t782 = extract<39:32>(v14689)
  t783 = extract<31:24>(v14689)
  t784 = extract<23:16>(v14689)
  t785 = extract<15:8>(v14689)
  t786 = extract<63:56>(v13961)
  t787 = extract<55:48>(v13961)
  t788 = extract<47:40>(v13961)
  t789 = extract<39:32>(v13961)
  t790 = extract<31:24>(v13961)
  t791 = extract<23:16>(v13961)
  t792 = extract<15:8>(v13961)
  t793 = extract<63:56>(v14247)
  t794 = extract<55:48>(v14247)
  t795 = extract<47:40>(v14247)
  t796 = extract<39:32>(v14247)
  t797 = extract<31:24>(v14247)
  t798 = extract<23:16>(v14247)
  t799 = extract<15:8>(v14247)
  t800 = extract<63:56>(v14459)
  t801 = extract<55:48>(v14459)
  t802 = extract<47:40>(v14459)
  t803 = extract<39:32>(v14459)
  t804 = extract<31:24>(v14459)
  t805 = extract<23:16>(v14459)
  t806 = extract<15:8>(v14459)
  t807 = extract<63:56>(v14479)
  t808 = extract<55:48>(v14479)
  t809 = extract<47:40>(v14479)
  t810 = extract<39:32>(v14479)
  t811 = extract<31:24>(v14479)
  t812 = extract<23:16>(v14479)
  t813 = extract<15:8>(v14479)
  t814 = extract<15:0>(v14770)
  t815 = zext<?>(v14787)
  t816 = extract<63:56>(v14941)
  t817 = extract<55:48>(v14941)
  t818 = extract<47:40>(v14941)
  t819 = extract<39:32>(v14941)
  t820 = extract<31:24>(v14941)
  t821 = extract<23:16>(v14941)
  t822 = extract<15:8>(v14941)
  t823 = extract<63:56>(v15138)
  t824 = extract<55:48>(v15138)
  t825 = extract<47:40>(v15138)
  t826 = extract<39:32>(v15138)
  t827 = extract<31:24>(v15138)
  t828 = extract<23:16>(v15138)
  t829 = extract<15:8>(v15138)
  t830 = extract<63:56>(v15251)
  t831 = extract<55:48>(v15251)
  t832 = extract<47:40>(v15251)
  t833 = extract<39:32>(v15251)
  t834 = extract<31:24>(v15251)
  t835 = extract<23:16>(v15251)
  t836 = extract<15:8>(v15251)
  t837 = extract<63:56>(v15506)
  t838 = extract<55:48>(v15506)
  t839 = extract<47:40>(v15506)
  t840 = extract<39:32>(v15506)
  t841 = extract<31:24>(v15506)
  t842 = extract<23:16>(v15506)
  t843 = extract<15:8>(v15506)
  t844 = extract<63:56>(v15546)
  t845 = extract<55:48>(v15546)
  t846 = extract<47:40>(v15546)
  t847 = extract<39:32>(v15546)
  t848 = extract<31:24>(v15546)
  t849 = extract<23:16>(v15546)
  t850 = extract<15:8>(v15546)
  t851 = extract<7:0>(v15692)
  t852 = (0x2 * extract<7:0>(v15692))
  t853 = (0x3 * extract<7:0>(v15692))
  t854 = (0x4 * extract<7:0>(v15692))
  t855 = (0x5 * extract<7:0>(v15692))
  t856 = (0x6 * extract<7:0>(v15692))
  t857 = (0x7 * extract<7:0>(v15692))
  t858 = (0x8 * extract<7:0>(v15692))
  t859 = (0x9 * extract<7:0>(v15692))
  t860 = (0xa * extract<7:0>(v15692))
  t861 = (0xb * extract<7:0>(v15692))
  t862 = (0xc * extract<7:0>(v15692))
  t863 = (0xd * extract<7:0>(v15692))
  t864 = (0xe * extract<7:0>(v15692))
  t865 = (0xf * extract<7:0>(v15692))
  t866 = (0x10 * extract<7:0>(v15692))
  t867 = (0x11 * extract<7:0>(v15692))
  t868 = (0x12 * extract<7:0>(v15692))
  t869 = (0x13 * extract<7:0>(v15692))
  t870 = (0x14 * extract<7:0>(v15692))
  t871 = (0x15 * extract<7:0>(v15692))
  t872 = (0x16 * extract<7:0>(v15692))
  t873 = (0x17 * extract<7:0>(v15692))
  t874 = (0x18 * extract<7:0>(v15692))
  t875 = (0x19 * extract<7:0>(v15692))
  t876 = (0x1a * extract<7:0>(v15692))
  t877 = (0x1b * extract<7:0>(v15692))
  t878 = (0x1c * extract<7:0>(v15692))
  t879 = (0x1d * extract<7:0>(v15692))
  t880 = (0x1e * extract<7:0>(v15692))
  t881 = (0x1f * extract<7:0>(v15692))
  t882 = (0x20 * extract<7:0>(v15692))
  t883 = (0x21 * extract<7:0>(v15692))
  t884 = (0x22 * extract<7:0>(v15692))
  t885 = (0x23 * extract<7:0>(v15692))
  t886 = (0x24 * extract<7:0>(v15692))
  t887 = (0x25 * extract<7:0>(v15692))
  t888 = (0x26 * extract<7:0>(v15692))
  t889 = (0x27 * extract<7:0>(v15692))
  t890 = (0x28 * extract<7:0>(v15692))
  t891 = (0x29 * extract<7:0>(v15692))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427f1d54: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a193f9: mov rbp, rsp
    rbp = v2770;

    // 0x140a19403: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140a1940b: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140a19413: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140a1944d: mov r9, r13
    r9 = v2794;

    // 0x140a19450: xor r9, r8
    r9 = v2838;

    // 0x140a19457: mov rcx, r9
    rcx = v2849;

    // 0x140a1945e: mov rdx, r9
    rdx = v2849;

    // 0x140a1947c: mov r9, r13
    r9 = v2794;

    // 0x140a1947f: xor r9, r8
    r9 = v2897;

    // 0x140a19486: mov rcx, r9
    rcx = v2908;

    // 0x140a1948d: mov r10, r9
    r10 = v2908;

    // 0x140a194b8: mov r10, r13
    r10 = v2794;

    // 0x140a194bb: xor r10, r8
    r10 = v2964;

    // 0x140a194c2: mov rcx, r10
    rcx = v2975;

    // 0x140a194c9: mov r11, r10
    r11 = v2975;

    // 0x140a194ed: or rcx, r9
    rcx = v2957;

    // 0x140a194fe: mov r10, r13
    r10 = v2794;

    // 0x140a19501: xor r10, r9
    r10 = v3047;

    // 0x140a19508: mov rcx, r10
    rcx = v3058;

    // 0x140a1950f: mov r11, r10
    r11 = v3058;

    // 0x140a1954a: imul r15, rdx
    r15 = v2878;

    // 0x140a1958b: mov rbx, rdx
    rbx = v3194;

    // 0x140a19597: mov rcx, rbx
    rcx = v3242;

    // 0x140a1959a: imul rcx, r8
    rcx = v3258;

    // 0x140a195a2: mov rax, r8
    rax = v3190;

    // 0x140a195be: mov rsi, rdx
    rsi = v3313;

    // 0x140a195e8: mov r9, r13
    r9 = v2794;

    // 0x140a195eb: xor r9, r8
    r9 = v3358;

    // 0x140a195f2: mov rcx, r9
    rcx = v3369;

    // 0x140a195f9: mov rdx, r9
    rdx = v3369;

    // 0x140a19600: shr rdx, cl
    rdx = v3384;

    // 0x140a19614: mov r10, r13
    r10 = v2794;

    // 0x140a19617: xor r10, r9
    r10 = v3409;

    // 0x140a1961e: mov rcx, r10
    rcx = v3420;

    // 0x140a19625: mov r8, r10
    r8 = v3420;

    // 0x140a19643: mov r10, r13
    r10 = v2794;

    // 0x140a19646: xor r10, r9
    r10 = v3467;

    // 0x140a1964d: mov rcx, r10
    rcx = v3478;

    // 0x140a19654: mov r14, r10
    r14 = v3478;

    // 0x140a19697: mov r10, r13
    r10 = v2794;

    // 0x140a1969a: xor r10, r9
    r10 = v3563;

    // 0x140a196a1: mov rcx, r10
    rcx = v3574;

    // 0x140a196a8: mov r14, r10
    r14 = v3574;

    // 0x140a196ec: mov rax, r13
    rax = v2794;

    // 0x140a196ef: mov r14, r13
    r14 = v2794;

    // 0x140a196f2: xor r14, r9
    r14 = v3664;

    // 0x140a196f9: mov rcx, r14
    rcx = v3677;

    // 0x140a19700: mov r8, r14
    r8 = v3677;

    // 0x140a1970a: mov rdx, r12
    rdx = v2673;

    // 0x140a1971b: xor r13, r12
    r13 = v3719;

    // 0x140a19722: mov rcx, r13
    rcx = v3728;

    // 0x140a19729: mov r10, r13
    r10 = v3728;

    // 0x140a19730: shr r10, cl
    r10 = v3743;

    // 0x140a1975f: mov r9, rax
    r9 = v3666;

    // 0x140a19762: xor r9, r8
    r9 = v3795;

    // 0x140a19769: mov rcx, r9
    rcx = v3817;

    // 0x140a19770: mov r12, r9
    r12 = v3817;

    // 0x140a197af: mov r12, rax
    r12 = v3666;

    // 0x140a197b2: xor r12, r14
    r12 = v3902;

    // 0x140a197b9: mov rcx, r12
    rcx = v3913;

    // 0x140a197c0: mov r13, r12
    r13 = v3913;

    // 0x140a197e9: mov rdx, qword ptr [rdx + 0x50]
    rdx = v2054;

    // 0x140a197f7: mov r14, rdx
    r14 = v3986;

    // 0x140a197fa: xor r14, r12
    r14 = t1;

    // 0x140a197fd: imul r14, r12
    r14 = t2;

    // 0x140a19801: mov rcx, r14
    rcx = v3999;

    // 0x140a19804: shr rcx, 0x3c
    rcx = t3;

    // 0x140a19808: mov r13, r14
    r13 = v3999;

    // 0x140a1980b: shr r13, 0x20
    r13 = t4;

    // 0x140a1980f: shr r13, cl
    r13 = t5;

    // 0x140a19818: mov r8, rax
    r8 = v4030;

    // 0x140a19822: xor r13, r14
    r13 = t6;

    // 0x140a19825: imul r13, r12
    r13 = t7;

    // 0x140a19833: mov r12, rdx
    r12 = v3986;

    // 0x140a19836: xor r12, r14
    r12 = t8;

    // 0x140a19839: imul r12, r14
    r12 = t9;

    // 0x140a1983d: mov rcx, r12
    rcx = v4072;

    // 0x140a19840: shr rcx, 0x3c
    rcx = t10;

    // 0x140a19844: mov rsi, r12
    rsi = v4072;

    // 0x140a19847: shr rsi, 0x20
    rsi = t11;

    // 0x140a1984b: shr rsi, cl
    rsi = t12;

    // 0x140a1984e: xor rsi, r12
    rsi = t13;

    // 0x140a19851: imul rsi, r14
    rsi = t14;

    // 0x140a19855: xor r13, rsi
    r13 = t15;

    // 0x140a19862: xor r12, r13
    r12 = t16;

    // 0x140a1986f: mov rax, rdx
    rax = v3986;

    // 0x140a19876: xor rax, r14
    rax = t17;

    // 0x140a19879: imul rax, r14
    rax = t18;

    // 0x140a1987d: mov rcx, rax
    rcx = v4150;

    // 0x140a19880: shr rcx, 0x3c
    rcx = t19;

    // 0x140a19884: mov r13, rax
    r13 = v4150;

    // 0x140a19887: shr r13, 0x20
    r13 = t20;

    // 0x140a1988b: shr r13, cl
    r13 = t21;

    // 0x140a1988e: xor r13, rax
    r13 = t22;

    // 0x140a19891: imul r13, r14
    r13 = t23;

    // 0x140a19895: xor r13, rsi
    r13 = t24;

    // 0x140a198a9: xor rdx, rdi
    rdx = t25;

    // 0x140a198ac: imul rdx, rdi
    rdx = t26;

    // 0x140a198b0: mov rcx, rdx
    rcx = v4217;

    // 0x140a198b3: shr rcx, 0x3c
    rcx = t27;

    // 0x140a198b7: mov r14, rdx
    r14 = v4217;

    // 0x140a198ba: shr r14, 0x20
    r14 = t28;

    // 0x140a198be: shr r14, cl
    r14 = t29;

    // 0x140a198cb: xor rcx, r13
    rcx = t30;

    // 0x140a198ce: or rcx, r12
    rcx = t31;

    // 0x140a198d1: xor r14, rdx
    r14 = t32;

    // 0x140a198d4: imul r14, rdi
    r14 = t33;

    // 0x140a198d8: xor r14, rsi
    r14 = t34;

    // 0x140a198e5: xor rax, r14
    rax = t35;

    // 0x140a198e8: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3345;

    // 0x140a198f2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2796;

    // 0x140a198f9: or rax, rcx
    rax = t36;

    // 0x140a19905: sete cl
    rcx = t37;

    // 0x140a1991c: or r8, rcx
    r8 = v4317;

    // 0x140a19926: or r11, rax
    r11 = v4337;

    // 0x140a19930: or r11, rax
    r11 = v4380;

    // 0x140a1993e: or r11, rax
    r11 = v4400;

    // 0x140a19941: or r11, qword ptr [rbp - 0x90]
    r11 = v3646;

    // 0x140a19948: or r11, r8
    r11 = v4355;

    // 0x140a19963: add rcx, rax
    rcx = v4440;

    // 0x140a19966: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x140a1996a: imul rcx, qword ptr [rax + 0x120]
    rcx = t38;

    // 0x140a19979: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140a19983: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140a19993: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140a199a1: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x140a199af: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140a199bd: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x140a199cb: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x140a19a0e: mov r11, rdi
    r11 = v4293;

    // 0x140a19a15: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3260;

    // 0x140a19a2c: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3315;

    // 0x140a19a37: sub rbx, rcx
    rbx = v4646;

    // 0x140a19a3e: add rcx, r9
    rcx = v4573;

    // 0x140a19a4b: mov r9, qword ptr [rbp - 0x60]
    r9 = v3666;

    // 0x140a19a4f: mov rax, r9
    rax = v4682;

    // 0x140a19a5c: mov rdi, rsi
    rdi = v4575;

    // 0x140a19a71: or r9, rdx
    r9 = v4695;

    // 0x140a19a84: sub rax, r9
    rax = v4757;

    // 0x140a19a98: add rdx, r9
    rdx = v4741;

    // 0x140a19ab9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2809;

    // 0x140a19ac0: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4827;

    // 0x140a19ad6: mov r15, qword ptr [rbp - 8]
    r15 = v3190;

    // 0x140a19ada: imul rax, r15
    rax = v4847;

    // 0x140a19b60: mov r11, rsi
    r11 = v4575;

    // 0x140a19b63: xor r11, r9
    r11 = v5067;

    // 0x140a19b6a: mov rcx, r11
    rcx = v5078;

    // 0x140a19b71: mov rdx, r11
    rdx = v5078;

    // 0x140a19b8e: mov r9, rsi
    r9 = v4575;

    // 0x140a19b91: xor r9, rdi
    r9 = v5125;

    // 0x140a19b98: mov rcx, r9
    rcx = v5136;

    // 0x140a19b9f: mov r11, r9
    r11 = v5136;

    // 0x140a19bb6: mov r13, rsi
    r13 = v4575;

    // 0x140a19bb9: xor r13, r9
    r13 = v5172;

    // 0x140a19bc0: mov rcx, r13
    rcx = v5183;

    // 0x140a19bc7: mov r14, r13
    r14 = v5183;

    // 0x140a19c13: mov rbx, rsi
    rbx = v4575;

    // 0x140a19c16: xor rbx, rdi
    rbx = v5291;

    // 0x140a19c1d: mov rcx, rbx
    rcx = v5302;

    // 0x140a19c24: mov r14, rbx
    r14 = v5302;

    // 0x140a19c62: xor rsi, r9
    rsi = v5394;

    // 0x140a19c69: mov rcx, rsi
    rcx = v5403;

    // 0x140a19c70: mov r14, rsi
    r14 = v5403;

    // 0x140a19ca4: mov rdi, rcx
    rdi = v5484;

    // 0x140a19cb1: mov r14, qword ptr [rbp - 0x60]
    r14 = v3666;

    // 0x140a19cb5: mov rsi, r14
    rsi = v5495;

    // 0x140a19cb8: xor rsi, rdx
    rsi = v5493;

    // 0x140a19cbf: mov rcx, rsi
    rcx = v5506;

    // 0x140a19cc6: mov r9, rsi
    r9 = v5506;

    // 0x140a19ce3: mov r12, rdi
    r12 = v5491;

    // 0x140a19ce6: mov rcx, r15
    rcx = v4871;

    // 0x140a19ce9: mov r11, qword ptr [rbp - 0x58]
    r11 = v2796;

    // 0x140a19cfe: sub r15, r13
    r15 = v5592;

    // 0x140a19d01: imul r15, rcx
    r15 = v5594;

    // 0x140a19d05: add r15, r13
    r15 = v5602;

    // 0x140a19d08: mov rcx, r9
    rcx = v5546;

    // 0x140a19d25: xor r14, rsi
    r14 = v5634;

    // 0x140a19d2c: mov rcx, r14
    rcx = v5643;

    // 0x140a19d33: mov r13, r14
    r13 = v5643;

    // 0x140a19d3d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3646;

    // 0x140a19d48: add rdx, r15
    rdx = v5606;

    // 0x140a19d6d: sub r13, r10
    r13 = v5718;

    // 0x140a19d87: mov r9, qword ptr [rbp - 0x20]
    r9 = v3986;

    // 0x140a19d8b: xor r9, rsi
    r9 = t39;

    // 0x140a19d8e: imul r9, rsi
    r9 = t40;

    // 0x140a19d92: mov rcx, r9
    rcx = v5755;

    // 0x140a19d95: shr rcx, 0x3c
    rcx = t41;

    // 0x140a19d99: mov r14, r9
    r14 = v5755;

    // 0x140a19d9c: shr r14, 0x20
    r14 = t42;

    // 0x140a19da0: shr r14, cl
    r14 = t43;

    // 0x140a19da3: xor r14, r9
    r14 = t44;

    // 0x140a19da6: imul r14, rsi
    r14 = t45;

    // 0x140a19daa: xor r14, qword ptr [rbp - 0xd0]
    r14 = t46;

    // 0x140a19dbd: add rcx, rdx
    rcx = v5678;

    // 0x140a19dc0: sub r14, rdx
    r14 = t47;

    // 0x140a19dc3: sub r14, r10
    r14 = v5816;

    // 0x140a19dc6: sub r14, r15
    r14 = v5824;

    // 0x140a19dd6: mov r9, qword ptr [rbp - 0x78]
    r9 = v4380;

    // 0x140a19dde: sub r14, rdx
    r14 = v5832;

    // 0x140a19deb: add rsi, r14
    rsi = t48;

    // 0x140a19df5: add rcx, rdx
    rcx = v5874;

    // 0x140a19e0d: add rdx, rsi
    rdx = v5892;

    // 0x140a19e10: mov r13, rdx
    r13 = v5904;

    // 0x140a19e21: mov r15, qword ptr [rbp - 0x80]
    r15 = v4493;

    // 0x140a19e28: add rcx, rcx
    rcx = v5929;

    // 0x140a19e39: mov r10, rdx
    r10 = v5946;

    // 0x140a19e3c: sub rdx, rcx
    rdx = v5946;

    // 0x140a19e4c: mov rcx, r15
    rcx = v5927;

    // 0x140a19e88: mov rax, qword ptr [rbp - 0x68]
    rax = v4594;

    // 0x140a19e8c: or rax, qword ptr [rbp - 0x40]
    rax = v6060;

    // 0x140a19e90: or rax, r9
    rax = v6062;

    // 0x140a19e93: or rax, qword ptr [rbp - 0x98]
    rax = v6069;

    // 0x140a19e9e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4480;

    // 0x140a19ea2: sub rdx, rcx
    rdx = t49;

    // 0x140a19ea5: imul rdx, rax
    rdx = v6096;

    // 0x140a19ea9: add rdx, rcx
    rdx = t50;

    // 0x140a19eac: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x140a19ec4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4506;

    // 0x140a19ecb: imul rax, rdx
    rax = t51;

    // 0x140a19edc: add rcx, rax
    rcx = t52;

    // 0x140a19ee9: add rbx, rcx
    rbx = t53;

    // 0x140a19eec: mov r10, rdi
    r10 = v5672;

    // 0x140a19eef: mov r14, rdi
    r14 = v5672;

    // 0x140a19ef2: mov rax, qword ptr [rbp - 8]
    rax = v5574;

    // 0x140a19ef6: or r10, rax
    r10 = v6186;

    // 0x140a19ef9: mov rdi, r12
    rdi = v5568;

    // 0x140a19efc: or r10, r12
    r10 = v6188;

    // 0x140a19eff: imul r10, rdx
    r10 = v6149;

    // 0x140a19f03: mov r11, rdx
    r11 = v6149;

    // 0x140a19f10: mov r12, r10
    r12 = v6204;

    // 0x140a19f13: imul r10, rcx
    r10 = t54;

    // 0x140a19f17: add rbx, r10
    rbx = t55;

    // 0x140a19f1a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4400;

    // 0x140a19f41: add r8, rcx
    r8 = v6249;

    // 0x140a19f44: imul r8, rax
    r8 = v6251;

    // 0x140a19f64: sub rcx, r8
    rcx = v6274;

    // 0x140a19f78: mov r8, r9
    r8 = v5850;

    // 0x140a19f7b: or rdx, r9
    rdx = v5850;

    // 0x140a19f7e: mov r13, rdx
    r13 = v6331;

    // 0x140a19f81: or r13, rax
    r13 = v6186;

    // 0x140a19f84: or r13, r14
    r13 = v6340;

    // 0x140a19f87: mov r9, qword ptr [rbp - 0x98]
    r9 = v4355;

    // 0x140a19f8e: or r13, r9
    r13 = v6347;

    // 0x140a19f91: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5467;

    // 0x140a19f98: or r13, rdi
    r13 = v6356;

    // 0x140a19fa5: imul rax, r13
    rax = v6379;

    // 0x140a19fb6: imul r13, qword ptr [rbp - 0x80]
    r13 = v4493;

    // 0x140a19fbb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x140a19fd0: mov r13, r11
    r13 = v6208;

    // 0x140a19fd3: imul rax, r11
    rax = t56;

    // 0x140a19fe1: imul r12, r11
    r12 = t57;

    // 0x140a19fe5: add r12, rax
    r12 = t58;

    // 0x140a19fe8: imul r13, r11
    r13 = t59;

    // 0x140a19fec: add r13, r10
    r13 = t60;

    // 0x140a19fef: add r12, rbx
    r12 = v6433;

    // 0x140a19ff2: sub r13, rbx
    r13 = v6445;

    // 0x140a19ff5: or rdx, r14
    rdx = v6184;

    // 0x140a19ff8: or rdx, r9
    rdx = v6354;

    // 0x140a19ffb: or r9, r8
    r9 = v6329;

    // 0x140a1a002: add r13, r12
    r13 = v6453;

    // 0x140a1a00c: mov rax, qword ptr [rbp - 0x50]
    rax = v5278;

    // 0x140a1a014: or rsi, rax
    rsi = v6365;

    // 0x140a1a021: imul rax, rsi
    rax = v6529;

    // 0x140a1a025: mov r13, rsi
    r13 = v6522;

    // 0x140a1a035: imul rsi, qword ptr [rbp - 0xe0]
    rsi = v4532;

    // 0x140a1a052: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6195;

    // 0x140a1a068: mov r11, qword ptr [rbp - 0x60]
    r11 = v3666;

    // 0x140a1a07e: add rax, r11
    rax = v6584;

    // 0x140a1a09d: add r10, r12
    r10 = v6612;

    // 0x140a1a0a0: mov r9, qword ptr [rbp - 8]
    r9 = v5574;

    // 0x140a1a0a8: add rax, r10
    rax = v6626;

    // 0x140a1a0ab: sub r12, r10
    r12 = v6612;

    // 0x140a1a0b2: add r12, rax
    r12 = v6630;

    // 0x140a1a0c6: imul rax, r13
    rax = v6669;

    // 0x140a1a0d7: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v4545;

    // 0x140a1a0e6: mov rax, qword ptr [rbp - 0x100]
    rax = v4452;

    // 0x140a1a102: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2792;

    // 0x140a1a109: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4558;

    // 0x140a1a110: sub rdx, r10
    rdx = t61;

    // 0x140a1a113: sub rdx, rax
    rdx = t62;

    // 0x140a1a116: mov r11, rdx
    r11 = v6734;

    // 0x140a1a123: add rdx, r11
    rdx = t63;

    // 0x140a1a126: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6746;

    // 0x140a1a13b: add r10, rdx
    r10 = t64;

    // 0x140a1a14f: sub rax, r8
    rax = v6795;

    // 0x140a1a152: imul rax, r9
    rax = v6797;

    // 0x140a1a156: add rax, r8
    rax = v6805;

    // 0x140a1a159: mov r8, qword ptr [rbp - 0x48]
    r8 = v5546;

    // 0x140a1a171: add rdx, rax
    rdx = v6809;

    // 0x140a1a195: mov r10, qword ptr [rbp - 0x78]
    r10 = v4380;

    // 0x140a1a19d: add r8, rax
    r8 = v6869;

    // 0x140a1a1a7: sub rcx, r15
    rcx = v6307;

    // 0x140a1a1bf: sub rcx, rax
    rcx = v6902;

    // 0x140a1a1d3: sub rcx, rdx
    rcx = v6924;

    // 0x140a1a1eb: add rsi, qword ptr [rbp - 0xe8]
    rsi = v4519;

    // 0x140a1a1f6: add rsi, qword ptr [rbp - 0x30]
    rsi = v6976;

    // 0x140a1a1fa: add rsi, r15
    rsi = v6984;

    // 0x140a1a1fd: add rsi, rax
    rsi = v6992;

    // 0x140a1a200: add rsi, rdx
    rsi = v7000;

    // 0x140a1a203: add rsi, r8
    rsi = v7008;

    // 0x140a1a217: mov r12, rdi
    r12 = v6399;

    // 0x140a1a221: pop rbp
    rbp = v2057;

    // 0x142694351: mov rbp, rsp
    rbp = v7057;

    // 0x14269435b: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142694363: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6650;

    // 0x142694372: mov r9, qword ptr [r12 + 0x198]
    r9 = v6883;

    // 0x14269438e: mov rcx, r13
    rcx = v7079;

    // 0x1426943b0: mov rsi, rcx
    rsi = v7135;

    // 0x1426943b3: mov r11, rcx
    r11 = v7135;

    // 0x1426943b6: xor rsi, rax
    rsi = v7137;

    // 0x1426943bd: mov rcx, rsi
    rcx = v7150;

    // 0x1426943c4: mov rbx, rsi
    rbx = v7150;

    // 0x1426943d8: mov r8, r11
    r8 = v7141;

    // 0x1426943db: xor r8, rdi
    r8 = v7179;

    // 0x1426943e2: mov rcx, r8
    rcx = v7190;

    // 0x1426943e9: mov r10, r8
    r10 = v7190;

    // 0x1426943f0: shr r10, cl
    r10 = v7205;

    // 0x142694422: mov rsi, r11
    rsi = v7141;

    // 0x142694425: xor rsi, rax
    rsi = v7257;

    // 0x14269442c: mov rcx, rsi
    rcx = v7279;

    // 0x142694433: mov rdi, rsi
    rdi = v7279;

    // 0x14269445a: mov rax, r15
    rax = v7339;

    // 0x14269445d: or rax, r14
    rax = v7250;

    // 0x14269446e: mov rdi, r11
    rdi = v7141;

    // 0x142694471: xor rdi, rax
    rdi = v7364;

    // 0x142694478: mov rcx, rdi
    rcx = v7375;

    // 0x14269447f: mov r8, rdi
    r8 = v7375;

    // 0x1426944ae: imul rdx, rcx
    rdx = v7127;

    // 0x1426944d6: mov rbx, rsi
    rbx = v7488;

    // 0x1426944ed: mov rcx, rsi
    rcx = v7501;

    // 0x1426944f0: mov rdi, rsi
    rdi = v7501;

    // 0x142694506: imul rsi, rbx
    rsi = v7525;

    // 0x14269451a: mov rsi, r9
    rsi = v7094;

    // 0x142694524: mov r8, r13
    r8 = v7079;

    // 0x142694556: mov r10, rsi
    r10 = v7634;

    // 0x14269455c: mov rcx, r10
    rcx = v7638;

    // 0x14269456f: or rax, r14
    rax = v7250;

    // 0x142694572: mov rcx, rdi
    rcx = v7505;

    // 0x142694578: mov r14, rsi
    r14 = v7634;

    // 0x142694582: imul rcx, rbx
    rcx = v7685;

    // 0x142694586: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142694595: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14269459a: add rsi, rdi
    rsi = t65;

    // 0x1426945a4: imul r9, rbx
    r9 = v7617;

    // 0x1426945aa: or rax, r15
    rax = v7339;

    // 0x1426945b1: mov rdx, qword ptr [r12]
    rdx = v5912;

    // 0x1426945bc: mov rdx, qword ptr [r12 + 8]
    rdx = v6108;

    // 0x1426945c8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1426945d4: mov rdx, qword ptr [r12 + 0x48]
    rdx = v6395;

    // 0x1426945e0: mov rdx, qword ptr [r12 + 0x88]
    rdx = v6494;

    // 0x1426945ec: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1426945fb: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v6547;

    // 0x14269460a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142694619: mov edx, dword ptr [r12 + 0x100]
    rdx = t66;

    // 0x142694625: mov rdx, qword ptr [r12 + 0x120]
    rdx = v6700;

    // 0x142694634: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142694640: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6776;

    // 0x1426946a1: mov r14, rdi
    r14 = v7919;

    // 0x1426946a4: xor r14, r12
    r14 = v8036;

    // 0x1426946ab: mov rcx, r14
    rcx = v8047;

    // 0x1426946b2: mov rax, r14
    rax = v8047;

    // 0x1426946cf: mov r14, rdi
    r14 = v7919;

    // 0x1426946d2: xor r14, rdx
    r14 = v8094;

    // 0x1426946d9: mov rcx, r14
    rcx = v8105;

    // 0x1426946e0: mov r12, r14
    r12 = v8105;

    // 0x14269470b: mov rsi, rdi
    rsi = v7919;

    // 0x14269470e: xor rsi, rax
    rsi = v8161;

    // 0x142694715: mov rcx, rsi
    rcx = v8172;

    // 0x14269471c: mov r14, rsi
    r14 = v8172;

    // 0x142694747: xor rdi, rsi
    rdi = v8228;

    // 0x14269474e: mov rcx, rdi
    rcx = v8237;

    // 0x142694755: mov r14, rdi
    r14 = v8237;

    // 0x1426947a1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7921;

    // 0x1426947a8: mov rax, r12
    rax = v8351;

    // 0x1426947ab: or rax, rcx
    rax = v8349;

    // 0x1426947ae: mov rbx, rcx
    rbx = v8349;

    // 0x1426947c3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7094;

    // 0x1426947ca: mov r11, qword ptr [rbp - 0x98]
    r11 = v7827;

    // 0x1426947d1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7079;

    // 0x1426947de: sub rcx, rax
    rcx = v8410;

    // 0x1426947f1: add r8, rax
    r8 = v8436;

    // 0x1426947f4: imul rdx, qword ptr [rbp - 8]
    rdx = v8428;

    // 0x142694833: mov rsi, rax
    rsi = v8481;

    // 0x142694836: mov rdi, rax
    rdi = v8481;

    // 0x142694839: xor rsi, rdx
    rsi = v8500;

    // 0x142694840: mov rcx, rsi
    rcx = v8513;

    // 0x142694847: mov rax, rsi
    rax = v8513;

    // 0x14269486f: mov rsi, rdi
    rsi = v8504;

    // 0x142694872: xor rsi, rdx
    rsi = v8563;

    // 0x142694879: mov rcx, rsi
    rcx = v8574;

    // 0x142694880: mov r8, rsi
    r8 = v8574;

    // 0x142694894: mov r9, r8
    r9 = v8610;

    // 0x1426948ae: mov rsi, rdi
    rsi = v8504;

    // 0x1426948b1: mov r8, rdi
    r8 = v8504;

    // 0x1426948bb: xor rsi, rax
    rsi = v8632;

    // 0x1426948c2: mov rcx, rsi
    rcx = v8656;

    // 0x1426948c9: mov rdi, rsi
    rdi = v8656;

    // 0x1426948f0: or rcx, rdx
    rcx = v8625;

    // 0x142694900: mov rsi, r8
    rsi = v8636;

    // 0x142694903: xor rsi, rdx
    rsi = v8739;

    // 0x14269490a: mov rcx, rsi
    rcx = v8750;

    // 0x142694911: mov rdi, rsi
    rdi = v8750;

    // 0x14269493c: mov r13, rcx
    r13 = v8811;

    // 0x14269494d: mov r9, qword ptr [rbp - 0x80]
    r9 = v7814;

    // 0x142694951: mov rsi, r9
    rsi = v8833;

    // 0x142694954: xor rsi, rdx
    rsi = t67;

    // 0x142694957: imul rsi, rdx
    rsi = t68;

    // 0x14269495b: mov rcx, rsi
    rcx = v8844;

    // 0x14269495e: shr rcx, 0x3c
    rcx = t69;

    // 0x142694962: mov rax, rsi
    rax = v8844;

    // 0x142694965: shr rax, 0x20
    rax = t70;

    // 0x142694969: shr rax, cl
    rax = t71;

    // 0x142694976: mov r8, r9
    r8 = v8833;

    // 0x142694979: mov r10, r9
    r10 = v8833;

    // 0x14269497c: xor r8, rdi
    r8 = t72;

    // 0x14269497f: imul r8, rdi
    r8 = t73;

    // 0x142694983: mov rcx, r8
    rcx = v8886;

    // 0x142694986: shr rcx, 0x3c
    rcx = t74;

    // 0x14269498a: mov r9, r8
    r9 = v8886;

    // 0x14269498d: shr r9, 0x20
    r9 = t75;

    // 0x142694991: shr r9, cl
    r9 = t76;

    // 0x142694994: xor rax, rsi
    rax = t77;

    // 0x142694997: imul rax, rdx
    rax = t78;

    // 0x14269499b: xor r9, r8
    r9 = t79;

    // 0x14269499e: imul r9, rdi
    r9 = t80;

    // 0x1426949a2: xor r9, rax
    r9 = t81;

    // 0x1426949af: xor rsi, r9
    rsi = t82;

    // 0x1426949bc: mov rdi, r10
    rdi = v8877;

    // 0x1426949bf: xor rdi, rdx
    rdi = t83;

    // 0x1426949c2: imul rdi, rdx
    rdi = t84;

    // 0x1426949c6: mov rcx, rdi
    rcx = v8964;

    // 0x1426949c9: shr rcx, 0x3c
    rcx = t85;

    // 0x1426949cd: mov r8, rdi
    r8 = v8964;

    // 0x1426949d0: shr r8, 0x20
    r8 = t86;

    // 0x1426949d4: shr r8, cl
    r8 = t87;

    // 0x1426949d7: xor r8, rdi
    r8 = t88;

    // 0x1426949da: imul r8, rdx
    r8 = t89;

    // 0x1426949de: xor r8, rax
    r8 = t90;

    // 0x1426949eb: xor rcx, r8
    rcx = t91;

    // 0x1426949f0: or rcx, rsi
    rcx = t92;

    // 0x1426949f3: sete dl
    rdx = t93;

    // 0x142694a00: mov rdi, r10
    rdi = v8877;

    // 0x142694a03: xor rdi, rsi
    rdi = t94;

    // 0x142694a06: imul rdi, rsi
    rdi = t95;

    // 0x142694a0a: mov rcx, rdi
    rcx = v9047;

    // 0x142694a0d: shr rcx, 0x3c
    rcx = t96;

    // 0x142694a11: mov r8, rdi
    r8 = v9047;

    // 0x142694a14: shr r8, 0x20
    r8 = t97;

    // 0x142694a18: shr r8, cl
    r8 = t98;

    // 0x142694a1b: xor r8, rdi
    r8 = t99;

    // 0x142694a1e: imul r8, rsi
    r8 = t100;

    // 0x142694a22: xor r8, rax
    r8 = t101;

    // 0x142694a37: sete al
    rax = t102;

    // 0x142694a3a: and eax, edx
    rax = t103;

    // 0x142694a3c: mov r10d, eax
    r10 = t103;

    // 0x142694a4c: mov r9, qword ptr [rbp - 0x20]
    r9 = v7867;

    // 0x142694a50: mov rsi, r9
    rsi = v9127;

    // 0x142694a53: xor rsi, rdx
    rsi = t104;

    // 0x142694a56: imul rsi, rdx
    rsi = t105;

    // 0x142694a5a: mov rcx, rsi
    rcx = v9138;

    // 0x142694a5d: shr rcx, 0x3c
    rcx = t106;

    // 0x142694a61: mov rax, rsi
    rax = v9138;

    // 0x142694a64: shr rax, 0x20
    rax = t107;

    // 0x142694a68: shr rax, cl
    rax = t108;

    // 0x142694a6b: xor rax, rsi
    rax = t109;

    // 0x142694a78: mov r8, r9
    r8 = v9127;

    // 0x142694a7b: xor r8, rdi
    r8 = t110;

    // 0x142694a7e: imul r8, rdi
    r8 = t111;

    // 0x142694a82: mov rcx, r8
    rcx = v9185;

    // 0x142694a85: shr rcx, 0x3c
    rcx = t112;

    // 0x142694a89: mov rsi, r8
    rsi = v9185;

    // 0x142694a8c: shr rsi, 0x20
    rsi = t113;

    // 0x142694a90: shr rsi, cl
    rsi = t114;

    // 0x142694a93: imul rax, rdx
    rax = t115;

    // 0x142694a97: xor rsi, r8
    rsi = t116;

    // 0x142694a9a: imul rsi, rdi
    rsi = t117;

    // 0x142694a9e: xor rsi, rax
    rsi = t118;

    // 0x142694aab: mov rdi, r9
    rdi = v9127;

    // 0x142694aae: xor rdi, rdx
    rdi = t119;

    // 0x142694ab1: imul rdi, rdx
    rdi = t120;

    // 0x142694ab5: mov rcx, rdi
    rcx = v9247;

    // 0x142694ab8: shr rcx, 0x3c
    rcx = t121;

    // 0x142694abc: mov r8, rdi
    r8 = v9247;

    // 0x142694abf: shr r8, 0x20
    r8 = t122;

    // 0x142694ac3: shr r8, cl
    r8 = t123;

    // 0x142694ad0: xor rcx, rsi
    rcx = t124;

    // 0x142694ad3: xor r8, rdi
    r8 = t125;

    // 0x142694ad6: imul r8, rdx
    r8 = t126;

    // 0x142694ada: xor r8, rax
    r8 = t127;

    // 0x142694ae7: xor rdi, r8
    rdi = t128;

    // 0x142694aed: or esi, r10d
    rsi = t129;

    // 0x142694af2: or rdi, rcx
    rdi = t130;

    // 0x142694af5: sete dl
    rdx = t131;

    // 0x142694b02: mov r8, r9
    r8 = v9127;

    // 0x142694b05: xor r8, rdi
    r8 = t132;

    // 0x142694b08: imul r8, rdi
    r8 = t133;

    // 0x142694b0c: mov rcx, r8
    rcx = v9349;

    // 0x142694b0f: shr rcx, 0x3c
    rcx = t134;

    // 0x142694b13: mov r9, r8
    r9 = v9349;

    // 0x142694b16: shr r9, 0x20
    r9 = t135;

    // 0x142694b1a: shr r9, cl
    r9 = t136;

    // 0x142694b1d: xor r9, r8
    r9 = t137;

    // 0x142694b20: imul r9, rdi
    r9 = t138;

    // 0x142694b24: xor r9, rax
    r9 = t139;

    // 0x142694b36: sete al
    rax = t140;

    // 0x142694b39: and eax, edx
    rax = t141;

    // 0x142694b3b: or rax, r12
    rax = v9416;

    // 0x142694b3e: or rax, rbx
    rax = v9423;

    // 0x142694b41: or rax, rsi
    rax = t142;

    // 0x142694b4e: mov r12, qword ptr [rbp - 0x50]
    r12 = v7094;

    // 0x142694b58: imul r15, rax
    r15 = t143;

    // 0x142694b5f: sub rcx, r15
    rcx = t144;

    // 0x142694b6c: add rdx, rcx
    rdx = t145;

    // 0x142694b73: add r14, r15
    r14 = t146;

    // 0x142694b76: mov rbx, qword ptr [rbp - 8]
    rbx = v7490;

    // 0x142694b7a: imul rdx, rbx
    rdx = v9485;

    // 0x142694b7e: add r14, rdx
    r14 = t147;

    // 0x142694b8f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7893;

    // 0x142694b93: lea edi, [rdx + 0x26]
    rdi = t148;

    // 0x142694b9b: and edi, ecx
    rdi = t149;

    // 0x142694b9d: mov rcx, rdx
    rcx = v9527;

    // 0x142694ba0: mov r8, rdx
    r8 = v9527;

    // 0x142694ba3: shr rcx, 0x1a
    rcx = t150;

    // 0x142694bac: setb dl
    rdx = t151;

    // 0x142694baf: add ecx, edx
    rcx = t152;

    // 0x142694bb1: mov rsi, rcx
    rsi = v9571;

    // 0x142694bb4: shl rsi, 0x1a
    rsi = t153;

    // 0x142694bb8: or rdi, rsi
    rdi = t154;

    // 0x142694bbb: shr r8, 0x34
    r8 = t155;

    // 0x142694bc7: sete sil
    rsi = t156;

    // 0x142694bcb: and esi, edx
    rsi = t157;

    // 0x142694bcd: add esi, r8d
    rsi = t158;

    // 0x142694bd0: shl rsi, 0x34
    rsi = t159;

    // 0x142694bde: and rdi, rcx
    rdi = t160;

    // 0x142694be1: or rdi, rsi
    rdi = t161;

    // 0x142694bee: mov rdx, r9
    rdx = v9525;

    // 0x142694bf1: mov r11, r9
    r11 = v9525;

    // 0x142694bf4: xor r11, r8
    r11 = v9658;

    // 0x142694bfb: mov rcx, r11
    rcx = v9671;

    // 0x142694c02: mov rsi, r11
    rsi = v9671;

    // 0x142694c16: mov r14, rdx
    r14 = v9660;

    // 0x142694c19: mov r15, rdx
    r15 = v9660;

    // 0x142694c1c: xor r14, r9
    r14 = v9700;

    // 0x142694c23: mov rcx, r14
    rcx = v9713;

    // 0x142694c2a: mov rdx, r14
    rdx = v9713;

    // 0x142694c63: mov r9, r15
    r9 = v9704;

    // 0x142694c66: xor r9, rsi
    r9 = v9780;

    // 0x142694c6d: mov rcx, r9
    rcx = v9802;

    // 0x142694c74: mov r11, r9
    r11 = v9802;

    // 0x142694c9c: sub r10, rdi
    r10 = t162;

    // 0x142694ca1: or rcx, r8
    rcx = v9773;

    // 0x142694cb2: mov r9, r15
    r9 = v9704;

    // 0x142694cb5: xor r9, r8
    r9 = v9884;

    // 0x142694cbc: mov rcx, r9
    rcx = v9895;

    // 0x142694cc3: mov r11, r9
    r11 = v9895;

    // 0x142694cee: mov rcx, rdx
    rcx = v9956;

    // 0x142694cf1: mov r15, rdx
    r15 = v9956;

    // 0x142694cf4: or rcx, rax
    rcx = t163;

    // 0x142694cf7: imul rcx, r10
    rcx = t164;

    // 0x142694d02: sub rax, rdi
    rax = t165;

    // 0x142694d05: lea rdx, [rcx + rdi]
    rdx = t166;

    // 0x142694d09: sub rax, rcx
    rax = t167;

    // 0x142694d0c: imul rax, rbx
    rax = v9990;

    // 0x142694d33: mov r10, rdx
    r10 = v10023;

    // 0x142694d54: mov r8, rcx
    r8 = v10044;

    // 0x142694d61: mov r14, qword ptr [rbp - 0xb8]
    r14 = v7141;

    // 0x142694d68: mov rsi, r14
    rsi = v10056;

    // 0x142694d6b: xor rsi, rdx
    rsi = v10054;

    // 0x142694d72: mov rcx, rsi
    rcx = v10067;

    // 0x142694d79: mov rdi, rsi
    rdi = v10067;

    // 0x142694d94: mov r8, rdi
    r8 = v10122;

    // 0x142694d97: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7081;

    // 0x142694da2: or rcx, r13
    rcx = v10002;

    // 0x142694dbc: mov rsi, rax
    rsi = v10146;

    // 0x142694dbf: xor rsi, rdx
    rsi = v10153;

    // 0x142694dc6: mov rcx, rsi
    rcx = v10164;

    // 0x142694dcd: mov rdi, rsi
    rdi = v10164;

    // 0x142694ddb: mov r11, r8
    r11 = v10193;

    // 0x142694df6: mov rsi, rax
    rsi = v10146;

    // 0x142694df9: xor rsi, rdx
    rsi = v10224;

    // 0x142694e00: mov rcx, rsi
    rcx = v10235;

    // 0x142694e07: mov r9, rsi
    r9 = v10235;

    // 0x142694e32: mov rsi, rax
    rsi = v10146;

    // 0x142694e35: xor rsi, rdx
    rsi = v10291;

    // 0x142694e3c: mov rcx, rsi
    rcx = v10302;

    // 0x142694e43: mov r9, rsi
    r9 = v10302;

    // 0x142694e64: imul r10, rbx
    r10 = v10031;

    // 0x142694e7c: mov r12, qword ptr [rbp - 0x58]
    r12 = v7435;

    // 0x142694e80: imul rdx, r12
    rdx = v10375;

    // 0x142694e97: mov r9, rax
    r9 = v10146;

    // 0x142694e9a: xor r9, r8
    r9 = v10405;

    // 0x142694ea1: mov rcx, r9
    rcx = v10416;

    // 0x142694ea8: mov r11, r9
    r11 = v10416;

    // 0x142694eda: xor rax, r8
    rax = v10482;

    // 0x142694ee1: mov rcx, rax
    rcx = v10491;

    // 0x142694ee8: mov r9, rax
    r9 = v10491;

    // 0x142694f0a: mov rax, r9
    rax = v10549;

    // 0x142694f10: mov rbx, rdx
    rbx = v10385;

    // 0x142694f31: mov rdi, r13
    rdi = v10002;

    // 0x142694f34: xor rdi, rsi
    rdi = v10600;

    // 0x142694f3b: mov rcx, rdi
    rcx = v10611;

    // 0x142694f42: mov rax, rdi
    rax = v10611;

    // 0x142694f56: mov r9, r13
    r9 = v10002;

    // 0x142694f59: xor r9, r8
    r9 = v10640;

    // 0x142694f60: mov rcx, r9
    rcx = v10651;

    // 0x142694f67: mov r11, r9
    r11 = v10651;

    // 0x142694f99: mov r8, r13
    r8 = v10002;

    // 0x142694f9c: xor r8, rsi
    r8 = v10718;

    // 0x142694fa3: mov rcx, r8
    rcx = v10729;

    // 0x142694faa: mov r9, r8
    r9 = v10729;

    // 0x142694fcf: mov r10, rdx
    r10 = v10785;

    // 0x142694fec: mov r8, r13
    r8 = v10002;

    // 0x142694ff3: xor r8, rdi
    r8 = v10818;

    // 0x142694ffa: mov rcx, r8
    rcx = v10840;

    // 0x142695001: mov r9, r8
    r9 = v10840;

    // 0x142695028: mov r9, rdi
    r9 = v10904;

    // 0x142695035: mov r8, r13
    r8 = v10002;

    // 0x142695038: xor r8, rdi
    r8 = v10908;

    // 0x14269503f: mov rcx, r8
    rcx = v10919;

    // 0x142695046: mov r11, r8
    r11 = v10919;

    // 0x142695053: mov rdx, r9
    rdx = v10948;

    // 0x14269506b: add rbx, r10
    rbx = v10577;

    // 0x14269506e: mov rcx, r11
    rcx = v10979;

    // 0x142695085: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7867;

    // 0x142695089: shl rdi, 0x20
    rdi = t168;

    // 0x14269508d: or rdi, r14
    rdi = v11038;

    // 0x14269509a: mov r9, rdi
    r9 = v11045;

    // 0x14269509d: xor r9, r8
    r9 = t169;

    // 0x1426950a0: imul r9, r8
    r9 = t170;

    // 0x1426950a4: mov rcx, r9
    rcx = v11063;

    // 0x1426950a7: shr rcx, 0x3c
    rcx = t171;

    // 0x1426950ab: mov rsi, r9
    rsi = v11063;

    // 0x1426950ae: shr rsi, 0x20
    rsi = t172;

    // 0x1426950b2: shr rsi, cl
    rsi = t173;

    // 0x1426950b5: or r15d, dword ptr [rbp - 0x78]
    r15 = t174;

    // 0x1426950b9: xor rsi, r9
    rsi = t175;

    // 0x1426950bc: imul rsi, r8
    rsi = t176;

    // 0x1426950ca: mov r10, rdi
    r10 = v11045;

    // 0x1426950cd: xor r10, r8
    r10 = t177;

    // 0x1426950d0: imul r10, r8
    r10 = t178;

    // 0x1426950d4: mov rcx, r10
    rcx = v11122;

    // 0x1426950d7: shr rcx, 0x3c
    rcx = t179;

    // 0x1426950db: mov r9, r10
    r9 = v11122;

    // 0x1426950de: shr r9, 0x20
    r9 = t180;

    // 0x1426950e2: shr r9, cl
    r9 = t181;

    // 0x1426950e5: xor r9, r10
    r9 = t182;

    // 0x1426950e8: imul r9, r8
    r9 = t183;

    // 0x1426950ec: xor rsi, r9
    rsi = t184;

    // 0x1426950f9: xor r8, rsi
    r8 = t185;

    // 0x142695106: mov r10, rdi
    r10 = v11045;

    // 0x142695109: xor r10, rsi
    r10 = t186;

    // 0x14269510c: imul r10, rsi
    r10 = t187;

    // 0x142695110: mov rcx, r10
    rcx = v11189;

    // 0x142695113: shr rcx, 0x3c
    rcx = t188;

    // 0x142695117: mov r11, r10
    r11 = v11189;

    // 0x14269511a: shr r11, 0x20
    r11 = t189;

    // 0x14269511e: shr r11, cl
    r11 = t190;

    // 0x142695121: xor r11, r10
    r11 = t191;

    // 0x142695124: imul r11, rsi
    r11 = t192;

    // 0x142695128: xor r11, r9
    r11 = t193;

    // 0x142695135: xor rcx, r11
    rcx = t194;

    // 0x142695138: mov rsi, rax
    rsi = v11028;

    // 0x14269513f: mov r13, r12
    r13 = v10383;

    // 0x142695142: and r15d, r13d
    r15 = t195;

    // 0x142695149: lea rdx, [rbx + rsi]
    rdx = v10997;

    // 0x14269514d: mov rbx, rsi
    rbx = v11247;

    // 0x142695157: mov rax, qword ptr [rbp - 0xc0]
    rax = v10193;

    // 0x14269515e: mov r12, rax
    r12 = v11287;

    // 0x142695178: imul r10, r15
    r10 = t196;

    // 0x14269517f: or rcx, r8
    rcx = t197;

    // 0x142695182: sete r11b
    r11 = t198;

    // 0x142695190: mov r14, rdi
    r14 = v11045;

    // 0x142695193: xor r14, r8
    r14 = t199;

    // 0x142695196: imul r14, r8
    r14 = t200;

    // 0x14269519a: mov rcx, r14
    rcx = v11351;

    // 0x14269519d: shr rcx, 0x3c
    rcx = t201;

    // 0x1426951a1: mov r15, r14
    r15 = v11351;

    // 0x1426951a4: shr r15, 0x20
    r15 = t202;

    // 0x1426951a8: shr r15, cl
    r15 = t203;

    // 0x1426951ab: xor r15, r14
    r15 = t204;

    // 0x1426951ae: imul r15, r8
    r15 = t205;

    // 0x1426951b2: xor r15, r9
    r15 = t206;

    // 0x1426951c7: sete cl
    rcx = t207;

    // 0x1426951ca: and ecx, r11d
    rcx = t208;

    // 0x1426951cd: mov r15, rcx
    r15 = v11413;

    // 0x1426951e1: xor rdi, r8
    rdi = t209;

    // 0x1426951e4: imul rdi, r8
    rdi = t210;

    // 0x1426951e8: mov rcx, rdi
    rcx = v11442;

    // 0x1426951eb: shr rcx, 0x3c
    rcx = t211;

    // 0x1426951ef: mov r14, rdi
    r14 = v11442;

    // 0x1426951f2: shr r14, 0x20
    r14 = t212;

    // 0x1426951f6: shr r14, cl
    r14 = t213;

    // 0x1426951f9: xor r14, rdi
    r14 = t214;

    // 0x1426951fc: imul r14, r8
    r14 = t215;

    // 0x142695200: xor r14, r9
    r14 = t216;

    // 0x14269520a: lea r11, [rdx + r10]
    r11 = t217;

    // 0x14269520e: mov rcx, r14
    rcx = v11482;

    // 0x142695211: sub rcx, r11
    rcx = t218;

    // 0x14269521e: add r9, rcx
    r9 = t219;

    // 0x14269522b: mov r8, qword ptr [rbp - 0x88]
    r8 = v8504;

    // 0x142695232: xor r8, rdi
    r8 = v11522;

    // 0x142695239: mov rcx, r8
    rcx = v11533;

    // 0x142695240: mov r14, r8
    r14 = v11533;

    // 0x142695247: shr r14, cl
    r14 = v11548;

    // 0x14269525c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7094;

    // 0x142695279: imul r9, r15
    r9 = t220;

    // 0x142695280: sub rax, rbx
    rax = v11637;

    // 0x14269528a: sub rax, r10
    rax = t221;

    // 0x14269528d: sub rax, r9
    rax = t222;

    // 0x14269529a: add rdi, rax
    rdi = t223;

    // 0x1426952a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8811;

    // 0x1426952b2: imul rdi, rdx
    rdi = v11682;

    // 0x1426952b6: lea rax, [r10 + r9]
    rax = t224;

    // 0x1426952c1: sub r12, rax
    r12 = t225;

    // 0x1426952c4: sub r12, rdi
    r12 = t226;

    // 0x1426952d1: add r12, rax
    r12 = t227;

    // 0x1426952df: add r11, r9
    r11 = t228;

    // 0x1426952e2: add r11, rdi
    r11 = t229;

    // 0x1426952e5: add r11, r12
    r11 = v11796;

    // 0x1426952f2: sub rdx, r11
    rdx = t230;

    // 0x1426952ff: mov r12, qword ptr [rbp - 0x48]
    r12 = v8466;

    // 0x142695303: mov rax, r12
    rax = v11824;

    // 0x142695306: xor rax, r8
    rax = v11822;

    // 0x14269530d: mov rcx, rax
    rcx = v11835;

    // 0x142695314: mov r11, rax
    r11 = v11835;

    // 0x14269532b: mov r15, r12
    r15 = v11824;

    // 0x14269532e: xor r15, r14
    r15 = v11871;

    // 0x142695335: mov rcx, r15
    rcx = v11882;

    // 0x14269533c: mov rax, r15
    rax = v11882;

    // 0x14269535e: mov r14, r12
    r14 = v11824;

    // 0x142695361: xor r14, r8
    r14 = v11933;

    // 0x142695368: mov rcx, r14
    rcx = v11944;

    // 0x14269536f: mov r15, r14
    r15 = v11944;

    // 0x1426953a0: mov r13, qword ptr [rbp - 8]
    r13 = v7490;

    // 0x1426953ab: imul rdx, r11
    rdx = v11814;

    // 0x1426953c0: mov r14, r12
    r14 = v11824;

    // 0x1426953c3: xor r14, r11
    r14 = v12044;

    // 0x1426953ca: mov rcx, r14
    rcx = v12055;

    // 0x1426953d1: mov r15, r14
    r15 = v12055;

    // 0x1426953e2: mov rbx, qword ptr [rbp - 0x120]
    rbx = v10096;

    // 0x1426953e9: mov r10, qword ptr [rbp - 0x100]
    r10 = v10358;

    // 0x1426953fb: mov r11, r13
    r11 = v12011;

    // 0x142695422: mov r10, r8
    r10 = v12144;

    // 0x14269542f: mov r13, qword ptr [rbp - 0x80]
    r13 = v7814;

    // 0x142695433: sub r13, r12
    r13 = v12164;

    // 0x142695440: mov r14, r12
    r14 = v11824;

    // 0x142695443: xor r14, r8
    r14 = v12174;

    // 0x14269544a: mov rcx, r14
    rcx = v12185;

    // 0x142695451: mov r15, r14
    r15 = v12185;

    // 0x142695466: or rbx, r10
    rbx = v12151;

    // 0x14269546d: mov rcx, r13
    rcx = v12166;

    // 0x142695474: add rcx, r12
    rcx = v11824;

    // 0x14269548c: sub r15, qword ptr [rbp - 0x108]
    r15 = t231;

    // 0x142695493: sub r15, r9
    r15 = t232;

    // 0x142695496: sub r15, rdi
    r15 = t233;

    // 0x142695499: mov r8, qword ptr [rbp - 0xf8]
    r8 = v11773;

    // 0x1426954a0: sub r15, r8
    r15 = v12319;

    // 0x1426954a3: sub r15, rdx
    r15 = t234;

    // 0x1426954b0: add rax, r15
    rax = t235;

    // 0x1426954b3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10385;

    // 0x1426954c1: add rcx, qword ptr [rbp - 0x138]
    rcx = v12357;

    // 0x1426954c8: add rcx, qword ptr [rbp - 0x118]
    rcx = v12365;

    // 0x1426954cf: add rcx, qword ptr [rbp - 0x110]
    rcx = t236;

    // 0x1426954d6: add rcx, rdi
    rcx = t237;

    // 0x1426954d9: add rcx, r8
    rcx = v12389;

    // 0x1426954dc: add rcx, rdx
    rcx = t238;

    // 0x1426954df: mov rdx, rcx
    rdx = v12405;

    // 0x1426954ec: add rcx, rdx
    rcx = t239;

    // 0x1426954f3: add rcx, rax
    rcx = v12417;

    // 0x142695507: mov r14, qword ptr [rbp - 0x90]
    r14 = v7775;

    // 0x14269550e: sub rcx, r14
    rcx = t240;

    // 0x14269551b: add rax, rcx
    rax = t241;

    // 0x142695528: mov r9, qword ptr [rbp - 0x38]
    r9 = v10002;

    // 0x14269552c: mov rsi, r9
    rsi = v12479;

    // 0x14269552f: xor rsi, rdx
    rsi = v12477;

    // 0x142695536: mov rcx, rsi
    rcx = v12490;

    // 0x14269553d: mov rdi, rsi
    rdi = v12490;

    // 0x142695551: xor r9, r8
    r9 = v12519;

    // 0x142695558: mov rcx, r9
    rcx = v12528;

    // 0x14269555f: mov r10, r9
    r10 = v12528;

    // 0x142695566: shr r10, cl
    r10 = v12543;

    // 0x142695595: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7435;

    // 0x142695599: imul rdx, rax
    rdx = v12469;

    // 0x14269559d: lea rcx, [rdx + r14]
    rcx = t242;

    // 0x1426955a5: sub rsi, rcx
    rsi = t243;

    // 0x1426955b2: add rdi, rsi
    rdi = t244;

    // 0x1426955bf: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8504;

    // 0x1426955c6: mov rsi, rbx
    rsi = v12640;

    // 0x1426955c9: xor rsi, r8
    rsi = v12638;

    // 0x1426955d0: mov rcx, rsi
    rcx = v12651;

    // 0x1426955d7: mov r9, rsi
    r9 = v12651;

    // 0x1426955ee: xor rbx, r10
    rbx = v12687;

    // 0x1426955f5: mov rcx, rbx
    rcx = v12696;

    // 0x1426955fc: mov rsi, rbx
    rsi = v12696;

    // 0x142695619: add rdx, rdi
    rdx = v12603;

    // 0x14269561c: neg rdx
    rdx = t245;

    // 0x142695629: mov r11, qword ptr [rbp - 0x20]
    r11 = v7867;

    // 0x14269562d: mov r9, r11
    r9 = v12769;

    // 0x142695630: xor r9, r8
    r9 = t246;

    // 0x142695633: imul r9, r8
    r9 = t247;

    // 0x142695637: mov rcx, r9
    rcx = v12780;

    // 0x14269563a: shr rcx, 0x3c
    rcx = t248;

    // 0x14269563e: mov rbx, r9
    rbx = v12780;

    // 0x142695641: shr rbx, 0x20
    rbx = t249;

    // 0x142695645: shr rbx, cl
    rbx = t250;

    // 0x142695648: mov r10, rdx
    r10 = v12759;

    // 0x14269564b: sub r10, r14
    r10 = t251;

    // 0x142695658: xor r11, r14
    r11 = t252;

    // 0x14269565b: imul r11, r14
    r11 = t253;

    // 0x14269565f: mov rcx, r11
    rcx = v12828;

    // 0x142695662: shr rcx, 0x3c
    rcx = t254;

    // 0x142695666: mov r15, r11
    r15 = v12828;

    // 0x142695669: shr r15, 0x20
    r15 = t255;

    // 0x14269566d: shr r15, cl
    r15 = t256;

    // 0x142695670: xor rbx, r9
    rbx = t257;

    // 0x142695673: imul rbx, r8
    rbx = t258;

    // 0x142695677: xor r15, r11
    r15 = t259;

    // 0x14269567a: imul r15, r14
    r15 = t260;

    // 0x14269567e: xor r15, rbx
    r15 = t261;

    // 0x14269568b: xor rcx, r15
    rcx = t262;

    // 0x1426956a8: add r8, r10
    r8 = v12811;

    // 0x1426956ab: mov r13, qword ptr [rbp - 0x30]
    r13 = v10948;

    // 0x1426956b3: sub rdx, r8
    rdx = v12759;

    // 0x1426956b6: add rax, rdx
    rax = t263;

    // 0x1426956b9: mov r15, qword ptr [rbp - 0x78]
    r15 = v11254;

    // 0x1426956bd: imul rax, r15
    rax = t264;

    // 0x1426956cb: imul rcx, rbx
    rcx = t265;

    // 0x1426956cf: add rcx, r10
    rcx = t266;

    // 0x1426956d2: sub rcx, r8
    rcx = v12956;

    // 0x1426956d5: sub rcx, rax
    rcx = t267;

    // 0x1426956e2: add r14, rcx
    r14 = t268;

    // 0x1426956e9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v11413;

    // 0x1426956f0: imul r14, r12
    r14 = t269;

    // 0x1426956f4: add r9, r10
    r9 = t270;

    // 0x1426956f7: sub r9, r8
    r9 = v13000;

    // 0x1426956fa: sub r9, rax
    r9 = t271;

    // 0x1426956fd: sub r9, r14
    r9 = t272;

    // 0x14269570a: add rbx, r9
    rbx = t273;

    // 0x14269570d: mov r11, qword ptr [rbp - 0x50]
    r11 = v7094;

    // 0x14269571a: mov r9, qword ptr [rbp - 0x88]
    r9 = v8504;

    // 0x142695724: add r9, r10
    r9 = v12811;

    // 0x142695727: add rdi, qword ptr [rbp - 0x48]
    rdi = v12607;

    // 0x14269572b: sub r9, r8
    r9 = v13070;

    // 0x14269572e: add rdi, r8
    rdi = v13078;

    // 0x142695731: sub rdx, rax
    rdx = t274;

    // 0x142695734: sub r9, rax
    r9 = t275;

    // 0x142695737: add rdi, rax
    rdi = t276;

    // 0x14269573a: sub rdx, r14
    rdx = t277;

    // 0x14269573d: sub r9, r14
    r9 = t278;

    // 0x142695740: add rdi, r14
    rdi = t279;

    // 0x142695743: mov r10, qword ptr [rbp - 0x40]
    r10 = v11712;

    // 0x142695747: imul rbx, r10
    rbx = v13034;

    // 0x14269574b: sub rdx, rbx
    rdx = t280;

    // 0x14269574e: sub r9, rbx
    r9 = t281;

    // 0x142695751: add rdi, rbx
    rdi = t282;

    // 0x142695754: mov rax, rdx
    rax = v13156;

    // 0x142695757: mov r8, qword ptr [rbp - 0x18]
    r8 = v11692;

    // 0x14269575f: sub r9, rax
    r9 = v13164;

    // 0x142695762: sub rdx, rax
    rdx = v13156;

    // 0x142695765: add rdi, rax
    rdi = v13172;

    // 0x142695768: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12013;

    // 0x14269576c: imul r9, rbx
    r9 = v13188;

    // 0x142695770: sub rdx, r9
    rdx = t283;

    // 0x142695773: add rdi, r9
    rdi = t284;

    // 0x142695776: mov r9, qword ptr [rbp - 8]
    r9 = v12151;

    // 0x14269577e: add rdi, rdx
    rdi = v13226;

    // 0x1426957c4: or r15, r12
    r15 = t285;

    // 0x1426957c7: add rax, rsi
    rax = v13270;

    // 0x1426957d7: imul rcx, r15
    rcx = t286;

    // 0x1426957de: sub rdx, rcx
    rdx = t287;

    // 0x1426957eb: add rdi, rdx
    rdi = t288;

    // 0x1426957ee: imul rdi, r10
    rdi = v13352;

    // 0x1426957f2: add rsi, rcx
    rsi = v13330;

    // 0x1426957f5: add rsi, rdi
    rsi = t289;

    // 0x1426957f8: neg rsi
    rsi = t290;

    // 0x1426957ff: mov r11, qword ptr [rbp - 0x170]
    r11 = v7801;

    // 0x142695806: mov rdx, r11
    rdx = v13392;

    // 0x14269580c: sub rdx, rcx
    rdx = t291;

    // 0x14269580f: sub rdx, rdi
    rdx = t292;

    // 0x142695812: sub rdx, rsi
    rdx = v13412;

    // 0x14269581f: add r8, rdx
    r8 = t293;

    // 0x142695822: add rcx, rax
    rcx = t294;

    // 0x142695825: add rcx, rdi
    rcx = t295;

    // 0x142695828: add rcx, rsi
    rcx = v13446;

    // 0x142695835: add rax, rcx
    rax = t296;

    // 0x142695838: or r9, rbx
    r9 = v13212;

    // 0x14269583f: imul r8, r9
    r8 = v13430;

    // 0x142695843: add rax, r8
    rax = t297;

    // 0x14269584a: mov rax, qword ptr [rbp - 0xd8]
    rax = v7840;

    // 0x142695851: mov cl, byte ptr [rbp - 0x60]
    rcx = t298;

    // 0x142695854: mov al, cl
    rax = t299;

    // 0x142695860: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10002;

    // 0x142695872: mov r10, rax
    r10 = v13517;

    // 0x142695875: imul r10, rbx
    r10 = t300;

    // 0x142695879: add rsi, r10
    rsi = v13531;

    // 0x14269587c: imul rsi, qword ptr [rbp - 0x58]
    rsi = v13535;

    // 0x14269588f: mov r14, r10
    r14 = v13531;

    // 0x142695892: sub r14, rsi
    r14 = t301;

    // 0x142695895: add r14, rcx
    r14 = v13555;

    // 0x1426958a2: imul r12, rax
    r12 = t302;

    // 0x1426958a9: imul rbx, rax
    rbx = t303;

    // 0x1426958b7: imul r9, rax
    r9 = t304;

    // 0x1426958bb: mov r13, qword ptr [rbp - 0x88]
    r13 = v8504;

    // 0x1426958c2: mov rax, r13
    rax = v13594;

    // 0x1426958c5: mov r8, r11
    r8 = v13392;

    // 0x1426958c8: or rax, r11
    rax = v13392;

    // 0x1426958cb: lea rdi, [r11 + r13]
    rdi = v13392;

    // 0x1426958cf: mov r11, rdi
    r11 = v13607;

    // 0x1426958d5: mov rax, qword ptr [rbp - 0xa0]
    rax = v7788;

    // 0x1426958dc: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7853;

    // 0x1426958e3: sub rax, rcx
    rax = t305;

    // 0x1426958eb: add rax, rcx
    rax = v13621;

    // 0x1426958f5: add r12, rsi
    r12 = t306;

    // 0x1426958fd: add rsi, r14
    rsi = v13543;

    // 0x142695900: sub rbx, rsi
    rbx = t307;

    // 0x142695908: or r15, qword ptr [rbp - 0x40]
    r15 = t308;

    // 0x142695910: lea rcx, [rsi + rbx]
    rcx = v13666;

    // 0x142695914: sub r9, rcx
    r9 = t309;

    // 0x142695917: imul r9, r15
    r9 = t310;

    // 0x14269591b: neg rcx
    rcx = t311;

    // 0x14269591e: sub rcx, r9
    rcx = t312;

    // 0x142695930: mov rdx, r13
    rdx = v13594;

    // 0x142695956: sub r10, rsi
    r10 = t313;

    // 0x14269595d: add r13, rdi
    r13 = v13795;

    // 0x142695960: add r13, r10
    r13 = v13818;

    // 0x142695963: add r10, qword ptr [rbp - 0xd8]
    r10 = t314;

    // 0x14269596a: add r14, r12
    r14 = v13654;

    // 0x14269596d: sub r13, rbx
    r13 = v13841;

    // 0x142695970: sub r10, rbx
    r10 = v13849;

    // 0x142695973: add r14, rbx
    r14 = v13857;

    // 0x142695976: sub r13, r9
    r13 = t315;

    // 0x142695979: sub r10, r9
    r10 = t316;

    // 0x14269597c: add r14, r9
    r14 = t317;

    // 0x14269597f: sub r13, rcx
    r13 = v13889;

    // 0x142695982: sub r10, rcx
    r10 = v13897;

    // 0x142695985: add r14, rcx
    r14 = v13905;

    // 0x142695988: imul r13, qword ptr [rbp - 0x28]
    r13 = v13913;

    // 0x14269598d: sub r10, r13
    r10 = t318;

    // 0x142695990: add r14, r13
    r14 = t319;

    // 0x142695998: add r14, r10
    r14 = v13949;

    // 0x1426959a5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7081;

    // 0x1426959ba: mov rdx, rsi
    rdx = v13971;

    // 0x1426959bd: mov r11, rsi
    r11 = v13971;

    // 0x1426959c9: mov r8, qword ptr [rbp - 0x38]
    r8 = v10002;

    // 0x1426959eb: mov r10, r8
    r10 = v14036;

    // 0x1426959fb: or rsi, r10
    rsi = v14055;

    // 0x142695a20: or rsi, r8
    rsi = v14104;

    // 0x142695a31: add rdi, rdx
    rdi = v14120;

    // 0x142695a34: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7435;

    // 0x142695a38: imul rdi, rsi
    rdi = v14124;

    // 0x142695a3c: mov r15, qword ptr [rbp - 0x60]
    r15 = v13686;

    // 0x142695a40: mov rdx, r15
    rdx = v14138;

    // 0x142695a43: mov r9, qword ptr [rbp - 0x30]
    r9 = v10948;

    // 0x142695a47: or rdx, r9
    rdx = v14140;

    // 0x142695a4a: mov r12, qword ptr [rbp - 0x10]
    r12 = v10520;

    // 0x142695a4e: or rdx, r12
    rdx = v14144;

    // 0x142695a5b: imul rcx, rdx
    rcx = t320;

    // 0x142695a5f: add rcx, rdi
    rcx = t321;

    // 0x142695a70: add rax, rcx
    rax = v14183;

    // 0x142695a73: sub r8, rcx
    r8 = t322;

    // 0x142695a76: neg rcx
    rcx = t322;

    // 0x142695a79: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11692;

    // 0x142695a81: add rax, rcx
    rax = v14197;

    // 0x142695a84: sub r8, rcx
    r8 = v14205;

    // 0x142695a87: imul r8, qword ptr [rbp - 0x20]
    r8 = v14235;

    // 0x142695a8c: add r8, rax
    r8 = t323;

    // 0x142695a99: mov r11, qword ptr [rbp - 0xb8]
    r11 = v7141;

    // 0x142695aa4: mov rdx, rsi
    rdx = v14132;

    // 0x142695ab9: add rax, rcx
    rax = v14259;

    // 0x142695afc: add r11, qword ptr [rbp - 0xd0]
    r11 = v7853;

    // 0x142695b03: add r10, rcx
    r10 = v14285;

    // 0x142695b0a: sub rcx, r10
    rcx = v14285;

    // 0x142695b0d: add r10, rax
    r10 = v14275;

    // 0x142695b10: add rdx, rcx
    rdx = v14333;

    // 0x142695b17: add r11, rcx
    r11 = v14313;

    // 0x142695b1a: sub rcx, rdx
    rcx = v14333;

    // 0x142695b1d: sub r11, rdx
    r11 = v14361;

    // 0x142695b20: add r10, rdx
    r10 = v14357;

    // 0x142695b23: add rsi, rcx
    rsi = v14369;

    // 0x142695b2a: sub rcx, rsi
    rcx = v14369;

    // 0x142695b2d: mov rax, r11
    rax = v14377;

    // 0x142695b30: sub rax, rsi
    rax = v14413;

    // 0x142695b33: add r10, rsi
    r10 = v14401;

    // 0x142695b3a: mov r15, rbx
    r15 = v14221;

    // 0x142695b3d: sub rax, rcx
    rax = v14415;

    // 0x142695b40: add r10, rcx
    r10 = v14431;

    // 0x142695b43: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13472;

    // 0x142695b47: imul rax, rdx
    rax = v14437;

    // 0x142695b4b: add r10, rax
    r10 = v14455;

    // 0x142695b58: mov rcx, qword ptr [rbp - 0x178]
    rcx = v7880;

    // 0x142695b5f: imul rax, rcx
    rax = t324;

    // 0x142695b63: imul rax, rdx
    rax = v14471;

    // 0x142695b67: add rax, rcx
    rax = t325;

    // 0x142695b78: mov rdx, qword ptr [rbp - 0x188]
    rdx = v7708;

    // 0x142695b7f: sub rdx, rcx
    rdx = t326;

    // 0x142695b8c: add rsi, rdx
    rsi = t327;

    // 0x142695ba1: add rdx, rsi
    rdx = v14522;

    // 0x142695ba4: mov r11, qword ptr [rbp - 0x190]
    r11 = v7723;

    // 0x142695bab: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10002;

    // 0x142695baf: add ecx, r11d
    rcx = t328;

    // 0x142695bb2: mov esi, r11d
    rsi = t329;

    // 0x142695bba: and esi, edi
    rsi = t330;

    // 0x142695bbc: and ecx, edi
    rcx = t331;

    // 0x142695bc4: mov rdi, r11
    rdi = v14538;

    // 0x142695bc7: shr rdi, 0x1a
    rdi = t332;

    // 0x142695bcb: mov ebx, edi
    rbx = t333;

    // 0x142695bcd: and ebx, r9d
    rbx = t334;

    // 0x142695bd2: adc edi, 0
    rdi = t335;

    // 0x142695bd5: and r9d, edi
    r9 = t336;

    // 0x142695bd8: shl rdi, 0x1a
    rdi = t337;

    // 0x142695bdc: or rcx, rdi
    rcx = t338;

    // 0x142695bdf: shr r11, 0x34
    r11 = t339;

    // 0x142695be6: mov r12, qword ptr [rbp - 0x180]
    r12 = v7042;

    // 0x142695bed: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12429;

    // 0x142695bf5: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13240;

    // 0x142695c01: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v13635;

    // 0x142695c0d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13494;

    // 0x142695c16: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12258;

    // 0x142695c4a: adc r11w, 0
    r11 = v14633;

    // 0x142695c59: and rcx, rax
    rcx = t340;

    // 0x142695c5c: movzx eax, r11w
    rax = t341;

    // 0x142695c60: shl rax, 0x34
    rax = t342;

    // 0x142695c64: or rcx, rax
    rcx = t343;

    // 0x142695c71: imul rax, rcx
    rax = t344;

    // 0x142695c7f: imul rdx, rcx
    rdx = t345;

    // 0x142695c83: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7921;

    // 0x142695c8a: mov r13, qword ptr [rbp - 0xb0]
    r13 = v11413;

    // 0x142695c91: or rcx, r13
    rcx = v14819;

    // 0x142695c94: or rcx, qword ptr [rbp - 0x40]
    rcx = t346;

    // 0x142695c98: or rcx, qword ptr [rbp - 0x78]
    rcx = t347;

    // 0x142695c9c: mov rsi, qword ptr [rbp - 0x198]
    rsi = v7906;

    // 0x142695ca3: add rsi, rdx
    rsi = t348;

    // 0x142695ca6: add rdx, qword ptr [rbp - 0x168]
    rdx = v14813;

    // 0x142695cad: mov r14, r15
    r14 = v14435;

    // 0x142695cb0: or rcx, r15
    rcx = v14835;

    // 0x142695cb3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10948;

    // 0x142695cb7: or rcx, rbx
    rcx = v14862;

    // 0x142695cba: mov r8, qword ptr [rbp - 0x10]
    r8 = v10520;

    // 0x142695cbe: or rcx, r8
    rcx = v14871;

    // 0x142695cc1: imul rcx, rsi
    rcx = t349;

    // 0x142695cc5: add rax, rcx
    rax = t350;

    // 0x142695cc8: sub rdx, rcx
    rdx = t351;

    // 0x142695ccb: sub rsi, rcx
    rsi = t352;

    // 0x142695cce: mov rcx, rsi
    rcx = v14907;

    // 0x142695cd1: imul rdx, qword ptr [rbp - 0x28]
    rdx = v14899;

    // 0x142695cd6: add rax, rdx
    rax = t353;

    // 0x142695cd9: sub rcx, rdx
    rcx = t354;

    // 0x142695ce1: add rcx, rax
    rcx = v14921;

    // 0x142695cf6: mov r10, qword ptr [rbp - 0xc0]
    r10 = v10193;

    // 0x142695d00: mov r15, qword ptr [rbp - 0x58]
    r15 = v7435;

    // 0x142695d04: imul rax, r15
    rax = v14964;

    // 0x142695d08: mov rdx, qword ptr [rbp - 0x160]
    rdx = v10549;

    // 0x142695d23: lea rsi, [rax + rcx]
    rsi = v14974;

    // 0x142695d27: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10979;

    // 0x142695d42: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7762;

    // 0x142695d4d: add rdi, rdx
    rdi = v15030;

    // 0x142695d5d: mov rdi, r10
    rdi = v14962;

    // 0x142695d63: mov r11, qword ptr [rbp - 0x60]
    r11 = v13686;

    // 0x142695d67: imul r8, r11
    r8 = t355;

    // 0x142695d6b: sub rdi, rdx
    rdi = v15052;

    // 0x142695d6e: sub rdi, r8
    rdi = t356;

    // 0x142695d7b: add rdi, rsi
    rdi = t357;

    // 0x142695d81: add rax, rcx
    rax = v15092;

    // 0x142695d84: add rax, rdx
    rax = v15100;

    // 0x142695d87: add rax, r8
    rax = t358;

    // 0x142695d94: add rcx, rax
    rcx = t359;

    // 0x142695d9b: add rcx, rdi
    rcx = v15126;

    // 0x142695da6: mov rdx, r10
    rdx = v14962;

    // 0x142695da9: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11482;

    // 0x142695db0: sub rcx, r10
    rcx = t360;

    // 0x142695dbd: add rax, rcx
    rax = t361;

    // 0x142695dc0: imul rax, r13
    rax = t362;

    // 0x142695dc4: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11610;

    // 0x142695dd5: sub rcx, rax
    rcx = t363;

    // 0x142695dd8: mov rdi, rcx
    rdi = v15201;

    // 0x142695de5: add rcx, rdi
    rcx = t364;

    // 0x142695de8: imul rcx, qword ptr [rbp - 0x40]
    rcx = v15213;

    // 0x142695df0: add rdx, rax
    rdx = t365;

    // 0x142695dfd: add rax, rdx
    rax = t366;

    // 0x142695e00: add rax, rcx
    rax = t367;

    // 0x142695e15: imul rdx, r15
    rdx = v15270;

    // 0x142695e35: imul r15, rsi
    r15 = v15290;

    // 0x142695e39: sub rdx, rcx
    rdx = v15272;

    // 0x142695e43: sub rdx, rsi
    rdx = v15296;

    // 0x142695e53: imul rdi, r11
    rdi = t368;

    // 0x142695e57: sub rdx, rdi
    rdx = t369;

    // 0x142695e5e: sub rdx, r14
    rdx = v15338;

    // 0x142695e6b: add r8, rdx
    r8 = t370;

    // 0x142695e6e: imul r8, qword ptr [rbp - 0x28]
    r8 = v15360;

    // 0x142695e73: sub rdx, r8
    rdx = t371;

    // 0x142695e80: add r9, rdx
    r9 = t372;

    // 0x142695e8f: add r15, rcx
    r15 = v15394;

    // 0x142695e92: add r15, rsi
    r15 = v15402;

    // 0x142695e95: add r15, rdi
    r15 = t373;

    // 0x142695e98: add r15, r14
    r15 = v15418;

    // 0x142695e9b: add r15, r8
    r15 = t374;

    // 0x142695e9e: add r15, r9
    r15 = v15434;

    // 0x142695eab: add rcx, r15
    rcx = t375;

    // 0x142695eae: add rcx, qword ptr [rbp - 0x70]
    rcx = t376;

    // 0x142695eb9: pop rbp
    rbp = v7052;

    // 0x1404694c9: mov rsp, r12
    rsp = v14648;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14663;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14676;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14689;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14702;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13961;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14247;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14459;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6685;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14479;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14530;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14941;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15500;

    // 0x14014ff7b: mov rax, rcx
    rax = v15494;

    // 0x14014ff88: mov r10, rsi
    r10 = v15628;

    // 0x14014ff8b: imul r10, r8
    r10 = t377;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15636;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t378;

    // 0x14014ff96: mov rcx, r10
    rcx = v15636;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t379;

    // 0x14014ff9d: shr rbx, cl
    rbx = t380;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15550;

    // 0x14014ffa3: xor rbx, r10
    rbx = t381;

    // 0x14014ffa6: imul rbx, r8
    rbx = t382;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t383;

    // 0x14014ffad: shl rax, 0x30
    rax = t384;

    // 0x14014ffb1: or rax, r9
    rax = t385;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t386;

    // 0x14014ffc9: neg rcx
    rcx = t387;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t388;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t389;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t390;

    // 0x14014fff8: imul rdx, rbx
    rdx = t391;

    // 0x140150003: sub r9, rdx
    r9 = t392;

    // 0x140150006: mov rdx, rax
    rdx = v15692;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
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
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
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
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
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
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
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
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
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
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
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
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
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
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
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

    // 0x1403ad6d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427f1d65: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427f1d76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a193f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a19432: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x140a1951c: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x140a19538: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a19546: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3132;

    // 0x140a1955b: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf1ce81de3bb3337;

    // 0x140a1956f: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf1ce81de3bb3338;

    // 0x140a19580: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3194;

    // 0x140a19587: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3213;

    // 0x140a1959e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3260;

    // 0x140a195a5: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3190;

    // 0x140a195b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe39300900e254f18;

    // 0x140a195cd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x803d2b92c5e8e34c;

    // 0x140a195d0: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x140a195d7: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3345;

    // 0x140a19675: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3405;

    // 0x140a196cb: cmp r14, r8
    *(bytes<0>*)<sym> = 0x9263fdb202e13e34;

    // 0x140a196db: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3646;

    // 0x140a1970d: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x140a1975b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3666;

    // 0x140a19794: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3315;

    // 0x140a197e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x86436263035865d1;

    // 0x140a1981b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4030;

    // 0x140a19872: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t477;
    *(uint8_t*)0x7fff001fee16 = t478;
    *(uint8_t*)0x7fff001fee15 = t479;
    *(uint8_t*)0x7fff001fee14 = t480;
    *(uint8_t*)0x7fff001fee13 = t481;
    *(uint8_t*)0x7fff001fee12 = t482;
    *(uint8_t*)0x7fff001fee11 = t483;
    *(uint64_t*)0x7fff001fee10 = v3986;

    // 0x140a19898: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t484;
    *(uint8_t*)0x7fff001fed66 = t485;
    *(uint8_t*)0x7fff001fed65 = t486;
    *(uint8_t*)0x7fff001fed64 = t487;
    *(uint8_t*)0x7fff001fed63 = t488;
    *(uint8_t*)0x7fff001fed62 = t489;
    *(uint8_t*)0x7fff001fed61 = t490;
    *(uint64_t*)0x7fff001fed60 = v4108;

    // 0x140a1990b: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4317;

    // 0x140a19918: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4337;

    // 0x140a1991f: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4355;

    // 0x140a1992c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4380;

    // 0x140a19937: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4400;

    // 0x140a19972: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t491;
    *(uint8_t*)0x7fff001fed36 = t492;
    *(uint8_t*)0x7fff001fed35 = t493;
    *(uint8_t*)0x7fff001fed34 = t494;
    *(uint8_t*)0x7fff001fed33 = t495;
    *(uint8_t*)0x7fff001fed32 = t496;
    *(uint8_t*)0x7fff001fed31 = t497;
    *(uint64_t*)0x7fff001fed30 = v4452;

    // 0x140a1997c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4467;

    // 0x140a19987: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t498;
    *(uint8_t*)0x7fff001fee06 = t499;
    *(uint8_t*)0x7fff001fee05 = t500;
    *(uint8_t*)0x7fff001fee04 = t501;
    *(uint8_t*)0x7fff001fee03 = t502;
    *(uint8_t*)0x7fff001fee02 = t503;
    *(uint8_t*)0x7fff001fee01 = t504;
    *(uint64_t*)0x7fff001fee00 = v4480;

    // 0x140a1998f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4493;

    // 0x140a1999a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t505;
    *(uint8_t*)0x7fff001fed5e = t506;
    *(uint8_t*)0x7fff001fed5d = t507;
    *(uint8_t*)0x7fff001fed5c = t508;
    *(uint8_t*)0x7fff001fed5b = t509;
    *(uint8_t*)0x7fff001fed5a = t510;
    *(uint8_t*)0x7fff001fed59 = t511;
    *(uint64_t*)0x7fff001fed58 = v4506;

    // 0x140a199a8: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4519;

    // 0x140a199b6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t512;
    *(uint8_t*)0x7fff001fed56 = t513;
    *(uint8_t*)0x7fff001fed55 = t514;
    *(uint8_t*)0x7fff001fed54 = t515;
    *(uint8_t*)0x7fff001fed53 = t516;
    *(uint8_t*)0x7fff001fed52 = t517;
    *(uint8_t*)0x7fff001fed51 = t518;
    *(uint64_t*)0x7fff001fed50 = v4532;

    // 0x140a199c4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t519;
    *(uint8_t*)0x7fff001fed46 = t520;
    *(uint8_t*)0x7fff001fed45 = t521;
    *(uint8_t*)0x7fff001fed44 = t522;
    *(uint8_t*)0x7fff001fed43 = t523;
    *(uint8_t*)0x7fff001fed42 = t524;
    *(uint8_t*)0x7fff001fed41 = t525;
    *(uint64_t*)0x7fff001fed40 = v4545;

    // 0x140a199d2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t526;
    *(uint8_t*)0x7fff001fed3e = t527;
    *(uint8_t*)0x7fff001fed3d = t528;
    *(uint8_t*)0x7fff001fed3c = t529;
    *(uint8_t*)0x7fff001fed3b = t530;
    *(uint8_t*)0x7fff001fed3a = t531;
    *(uint8_t*)0x7fff001fed39 = t532;
    *(uint64_t*)0x7fff001fed38 = v4558;

    // 0x140a199f7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe39300900e254f17;

    // 0x140a199fd: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4594;

    // 0x140a19a67: cmp rdx, rax
    *(bytes<0>*)<sym> = v4695;

    // 0x140a19a9b: mov qword ptr [rbx + rcx], rdx
    *(uint64_t*)0x7fff001fed20 = v4787;

    // 0x140a19b0a: cmp r9w, di
    *(bytes<0>*)<sym> = 0x1;

    // 0x140a19b29: cmp di, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a19b44: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a19bdf: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5227;

    // 0x140a19c05: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5278;

    // 0x140a19c4b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5365;

    // 0x140a19c90: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x39c1cb60fc89eb9f;

    // 0x140a19c96: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5467;

    // 0x140a19cdb: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5546;

    // 0x140a19cf0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5574;

    // 0x140a19e13: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5904;

    // 0x140a19e5e: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x400;

    // 0x140a19e67: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a19e77: mov dword ptr [rsi + r8], eax
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x140a19e9a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6076;

    // 0x140a19eb0: mov qword ptr [rax], r13
    *(uint64_t*)0x7fff001fee40 = v5912;

    // 0x140a19eb3: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t533;
    *(uint8_t*)0x7fff001fee4e = t534;
    *(uint8_t*)0x7fff001fee4d = t535;
    *(uint8_t*)0x7fff001fee4c = t536;
    *(uint8_t*)0x7fff001fee4b = t537;
    *(uint8_t*)0x7fff001fee4a = t538;
    *(uint8_t*)0x7fff001fee49 = t539;
    *(uint64_t*)0x7fff001fee48 = v6108;

    // 0x140a19f2f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6195;

    // 0x140a19f48: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6259;

    // 0x140a19f60: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6292;

    // 0x140a19fbf: mov qword ptr [rdi + 0x48], r13
    *(uint64_t*)0x7fff001fee88 = v6395;

    // 0x140a1a005: mov qword ptr [rdi + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t540;
    *(uint8_t*)0x7fff001feece = t541;
    *(uint8_t*)0x7fff001feecd = t542;
    *(uint8_t*)0x7fff001feecc = t543;
    *(uint8_t*)0x7fff001feecb = t544;
    *(uint8_t*)0x7fff001feeca = t545;
    *(uint8_t*)0x7fff001feec9 = t546;
    *(uint64_t*)0x7fff001feec8 = v6494;

    // 0x140a1a03d: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t547;
    *(uint8_t*)0x7fff001fef2e = t548;
    *(uint8_t*)0x7fff001fef2d = t549;
    *(uint8_t*)0x7fff001fef2c = t550;
    *(uint8_t*)0x7fff001fef2b = t551;
    *(uint8_t*)0x7fff001fef2a = t552;
    *(uint8_t*)0x7fff001fef29 = t553;
    *(uint64_t*)0x7fff001fef28 = v6547;

    // 0x140a1a0b5: mov qword ptr [rdi + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v6650;

    // 0x140a1a0df: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t554;
    *(uint8_t*)0x7fff001fef46 = t555;
    *(uint8_t*)0x7fff001fef45 = t556;
    *(uint8_t*)0x7fff001fef44 = t557;
    *(uint8_t*)0x7fff001fef43 = t558;
    *(uint8_t*)0x7fff001fef42 = t559;
    *(uint8_t*)0x7fff001fef41 = t560;
    *(uint64_t*)0x7fff001fef40 = v6685;

    // 0x140a1a0ed: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v6700;

    // 0x140a1a13e: mov qword ptr [rdi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v6776;

    // 0x140a1a1a0: mov qword ptr [rdi + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v6883;

    // 0x142694350: push rbp
    *(uint8_t*)0x7fff001fee37 = t575;
    *(uint8_t*)0x7fff001fee36 = t576;
    *(uint8_t*)0x7fff001fee35 = t577;
    *(uint8_t*)0x7fff001fee34 = t578;
    *(uint8_t*)0x7fff001fee33 = t579;
    *(uint8_t*)0x7fff001fee32 = t580;
    *(uint8_t*)0x7fff001fee31 = t581;
    *(uint64_t*)0x7fff001fee30 = v7052;

    // 0x14269436b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7081;

    // 0x14269441b: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7141;

    // 0x142694444: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v7226;

    // 0x1426944aa: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7435;

    // 0x1426944bc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2ba2c14838bb16b;

    // 0x1426944cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2ba2c14838bb16c;

    // 0x14269451d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xc6;
    *(uint8_t*)0x7fff001fede6 = 0x16;
    *(uint8_t*)0x7fff001fede5 = 0xed;
    *(uint8_t*)0x7fff001fede4 = 0xd4;
    *(uint8_t*)0x7fff001fede3 = 0xf3;
    *(uint8_t*)0x7fff001fede2 = 0x64;
    *(uint8_t*)0x7fff001fede1 = 0x65;
    *(uint64_t*)0x7fff001fede0 = v7094;

    // 0x142694527: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v7079;

    // 0x14269452e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7588;

    // 0x14269457e: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v7490;

    // 0x14269458e: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t582;
    *(uint8_t*)0x7fff001fecae = t583;
    *(uint8_t*)0x7fff001fecad = t584;
    *(uint8_t*)0x7fff001fecac = t585;
    *(uint8_t*)0x7fff001fecab = t586;
    *(uint8_t*)0x7fff001fecaa = t587;
    *(uint8_t*)0x7fff001feca9 = t588;
    *(uint64_t*)0x7fff001feca8 = v7708;

    // 0x14269459d: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t589;
    *(uint8_t*)0x7fff001feca6 = t590;
    *(uint8_t*)0x7fff001feca5 = t591;
    *(uint8_t*)0x7fff001feca4 = t592;
    *(uint8_t*)0x7fff001feca3 = t593;
    *(uint8_t*)0x7fff001feca2 = t594;
    *(uint8_t*)0x7fff001feca1 = t595;
    *(uint64_t*)0x7fff001feca0 = v7723;

    // 0x1426945b5: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x9d;
    *(uint8_t*)0x7fff001fed4e = 0x49;
    *(uint8_t*)0x7fff001fed4d = 0x92;
    *(uint8_t*)0x7fff001fed4c = 0x91;
    *(uint8_t*)0x7fff001fed4b = 0x89;
    *(uint8_t*)0x7fff001fed4a = 0x3;
    *(uint8_t*)0x7fff001fed49 = 0x2f;
    *(uint64_t*)0x7fff001fed48 = v7762;

    // 0x1426945c1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t596;
    *(uint8_t*)0x7fff001feda6 = t597;
    *(uint8_t*)0x7fff001feda5 = t598;
    *(uint8_t*)0x7fff001feda4 = t599;
    *(uint8_t*)0x7fff001feda3 = t600;
    *(uint8_t*)0x7fff001feda2 = t601;
    *(uint8_t*)0x7fff001feda1 = t602;
    *(uint64_t*)0x7fff001feda0 = v7775;

    // 0x1426945cd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t603;
    *(uint8_t*)0x7fff001fed96 = t604;
    *(uint8_t*)0x7fff001fed95 = t605;
    *(uint8_t*)0x7fff001fed94 = t606;
    *(uint8_t*)0x7fff001fed93 = t607;
    *(uint8_t*)0x7fff001fed92 = t608;
    *(uint8_t*)0x7fff001fed91 = t609;
    *(uint64_t*)0x7fff001fed90 = v7788;

    // 0x1426945d9: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v7801;

    // 0x1426945e8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t610;
    *(uint8_t*)0x7fff001fedb6 = t611;
    *(uint8_t*)0x7fff001fedb5 = t612;
    *(uint8_t*)0x7fff001fedb4 = t613;
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint64_t*)0x7fff001fedb0 = v7814;

    // 0x1426945f4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v7827;

    // 0x142694603: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t617;
    *(uint8_t*)0x7fff001fed5e = t618;
    *(uint8_t*)0x7fff001fed5d = t619;
    *(uint8_t*)0x7fff001fed5c = t620;
    *(uint8_t*)0x7fff001fed5b = t621;
    *(uint8_t*)0x7fff001fed5a = t622;
    *(uint8_t*)0x7fff001fed59 = t623;
    *(uint64_t*)0x7fff001fed58 = v7840;

    // 0x142694612: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t624;
    *(uint8_t*)0x7fff001fed66 = t625;
    *(uint8_t*)0x7fff001fed65 = t626;
    *(uint8_t*)0x7fff001fed64 = t627;
    *(uint8_t*)0x7fff001fed63 = t628;
    *(uint8_t*)0x7fff001fed62 = t629;
    *(uint8_t*)0x7fff001fed61 = t630;
    *(uint64_t*)0x7fff001fed60 = v7853;

    // 0x142694619: mov edx, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t631;

    // 0x142694621: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t632;
    *(uint8_t*)0x7fff001fee16 = t633;
    *(uint8_t*)0x7fff001fee15 = t634;
    *(uint8_t*)0x7fff001fee14 = t635;
    *(uint8_t*)0x7fff001fee13 = t558;
    *(uint8_t*)0x7fff001fee12 = t559;
    *(uint8_t*)0x7fff001fee11 = t560;
    *(uint64_t*)0x7fff001fee10 = v7867;

    // 0x14269462d: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t636;
    *(uint8_t*)0x7fff001fecbe = t637;
    *(uint8_t*)0x7fff001fecbd = t638;
    *(uint8_t*)0x7fff001fecbc = t639;
    *(uint8_t*)0x7fff001fecbb = t640;
    *(uint8_t*)0x7fff001fecba = t641;
    *(uint8_t*)0x7fff001fecb9 = t642;
    *(uint64_t*)0x7fff001fecb8 = v7880;

    // 0x14269463c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t643;
    *(uint8_t*)0x7fff001fedfe = t644;
    *(uint8_t*)0x7fff001fedfd = t645;
    *(uint8_t*)0x7fff001fedfc = t646;
    *(uint8_t*)0x7fff001fedfb = t647;
    *(uint8_t*)0x7fff001fedfa = t648;
    *(uint8_t*)0x7fff001fedf9 = t649;
    *(uint64_t*)0x7fff001fedf8 = v7893;

    // 0x142694648: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t650;
    *(uint8_t*)0x7fff001fec9e = t651;
    *(uint8_t*)0x7fff001fec9d = t652;
    *(uint8_t*)0x7fff001fec9c = t653;
    *(uint8_t*)0x7fff001fec9b = t654;
    *(uint8_t*)0x7fff001fec9a = t655;
    *(uint8_t*)0x7fff001fec99 = t656;
    *(uint64_t*)0x7fff001fec98 = v7906;

    // 0x142694656: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7921;

    // 0x142694673: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x1ffff7;

    // 0x142694690: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v7042;

    // 0x1426947b1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8349;

    // 0x142694807: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8466;

    // 0x1426948b4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8504;

    // 0x1426948dd: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v8621;

    // 0x14269492f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269493f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8811;

    // 0x142694a2f: cmp r8, rax
    *(bytes<0>*)<sym> = t657;

    // 0x142694a3a: and eax, edx
    *(bytes<0>*)<sym> = t658;

    // 0x142694a3f: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t659;
    *(uint8_t*)0x7fff001fedba = t660;
    *(uint8_t*)0x7fff001fedb9 = t661;
    *(uint32_t*)0x7fff001fedb8 = v9108;

    // 0x142694aed: or esi, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x142694b33: cmp r9, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x142694b39: and eax, edx
    *(bytes<0>*)<sym> = t664;

    // 0x142694b93: lea edi, [rdx + 0x26]
    *(bytes<0>*)<sym> = t665;

    // 0x142694b9b: and edi, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x142694ba9: cmp edi, 0x26
    *(bytes<0>*)<sym> = t667;

    // 0x142694baf: add ecx, edx
    *(bytes<0>*)<sym> = t668;

    // 0x142694bc1: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t669;

    // 0x142694bcb: and esi, edx
    *(bytes<0>*)<sym> = t670;

    // 0x142694bcd: add esi, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x142694c5c: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9704;

    // 0x142694ce1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142694d86: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v10096;

    // 0x142694dde: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xe8;
    *(uint8_t*)0x7fff001fed76 = 0x8d;
    *(uint8_t*)0x7fff001fed75 = 0xb6;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0x87;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v10193;

    // 0x142694e68: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x2;
    *(uint64_t*)0x7fff001fed30 = v10358;

    // 0x142694ec9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x599657da6c144035;

    // 0x142694ef5: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10520;

    // 0x142694f03: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x32;
    *(uint8_t*)0x7fff001fecd6 = 0xe4;
    *(uint8_t*)0x7fff001fecd5 = 0x72;
    *(uint8_t*)0x7fff001fecd4 = 0xc7;
    *(uint8_t*)0x7fff001fecd3 = 0x63;
    *(uint8_t*)0x7fff001fecd2 = 0x1a;
    *(uint8_t*)0x7fff001fecd1 = 0xd7;
    *(uint64_t*)0x7fff001fecd0 = v10549;

    // 0x142694f13: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x18;
    *(uint8_t*)0x7fff001fed06 = 0xa4;
    *(uint8_t*)0x7fff001fed05 = 0x4;
    *(uint8_t*)0x7fff001fed04 = 0xac;
    *(uint8_t*)0x7fff001fed03 = 0x1c;
    *(uint8_t*)0x7fff001fed02 = 0x13;
    *(uint8_t*)0x7fff001fed01 = 0x33;
    *(uint64_t*)0x7fff001fed00 = v10385;

    // 0x142694fd2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10785;

    // 0x142694fef: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10002;

    // 0x142695021: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9b9d09dfacb0dcfb;

    // 0x142695056: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10948;

    // 0x142695064: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x3a;
    *(uint8_t*)0x7fff001fecde = 0x4e;
    *(uint8_t*)0x7fff001fecdd = 0x71;
    *(uint8_t*)0x7fff001fecdc = 0xb1;
    *(uint8_t*)0x7fff001fecdb = 0x7d;
    *(uint8_t*)0x7fff001fecda = 0x7;
    *(uint8_t*)0x7fff001fecd9 = 0x90;
    *(uint64_t*)0x7fff001fecd8 = v10979;

    // 0x142695074: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v10997;

    // 0x1426950b5: or r15d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t662;

    // 0x142695142: and r15d, r13d
    *(bytes<0>*)<sym> = t672;

    // 0x142695145: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t673;
    *(uint8_t*)0x7fff001fedbe = t674;
    *(uint8_t*)0x7fff001fedbd = t675;
    *(uint8_t*)0x7fff001fedbc = t676;
    *(uint8_t*)0x7fff001fedbb = t677;
    *(uint8_t*)0x7fff001fedba = t678;
    *(uint8_t*)0x7fff001fedb9 = t679;
    *(uint64_t*)0x7fff001fedb8 = v11254;

    // 0x142695150: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11247;

    // 0x142695164: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x18;
    *(uint8_t*)0x7fff001fed0e = 0xa4;
    *(uint8_t*)0x7fff001fed0d = 0x4;
    *(uint8_t*)0x7fff001fed0c = 0xac;
    *(uint8_t*)0x7fff001fed0b = 0x1c;
    *(uint8_t*)0x7fff001fed0a = 0x13;
    *(uint8_t*)0x7fff001fed09 = 0x33;
    *(uint64_t*)0x7fff001fed08 = v11272;

    // 0x1426951bf: cmp r15, rcx
    *(bytes<0>*)<sym> = t680;

    // 0x1426951ca: and ecx, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x1426951d0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t682;
    *(uint8_t*)0x7fff001fed86 = t683;
    *(uint8_t*)0x7fff001fed85 = t684;
    *(uint8_t*)0x7fff001fed84 = t685;
    *(uint8_t*)0x7fff001fed83 = t686;
    *(uint8_t*)0x7fff001fed82 = t687;
    *(uint8_t*)0x7fff001fed81 = t688;
    *(uint64_t*)0x7fff001fed80 = v11413;

    // 0x142695203: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t689;
    *(uint8_t*)0x7fff001fece6 = t690;
    *(uint8_t*)0x7fff001fece5 = t691;
    *(uint8_t*)0x7fff001fece4 = t692;
    *(uint8_t*)0x7fff001fece3 = t693;
    *(uint8_t*)0x7fff001fece2 = t694;
    *(uint8_t*)0x7fff001fece1 = t695;
    *(uint64_t*)0x7fff001fece0 = v11482;

    // 0x142695255: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x8d;
    *(uint8_t*)0x7fff001fecf6 = 0x86;
    *(uint8_t*)0x7fff001fecf5 = 0x9a;
    *(uint8_t*)0x7fff001fecf4 = 0xf8;
    *(uint8_t*)0x7fff001fecf3 = 0xa6;
    *(uint8_t*)0x7fff001fecf2 = 0x4f;
    *(uint8_t*)0x7fff001fecf1 = 0x87;
    *(uint64_t*)0x7fff001fecf0 = v11573;

    // 0x14269526e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xe;
    *(uint8_t*)0x7fff001fecee = 0x23;
    *(uint8_t*)0x7fff001feced = 0x13;
    *(uint8_t*)0x7fff001fecec = 0xd1;
    *(uint8_t*)0x7fff001feceb = 0x1b;
    *(uint8_t*)0x7fff001fecea = 0x6c;
    *(uint8_t*)0x7fff001fece9 = 0xc8;
    *(uint64_t*)0x7fff001fece8 = v11610;

    // 0x142695283: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t696;
    *(uint8_t*)0x7fff001fed2e = t697;
    *(uint8_t*)0x7fff001fed2d = t698;
    *(uint8_t*)0x7fff001fed2c = t699;
    *(uint8_t*)0x7fff001fed2b = t700;
    *(uint8_t*)0x7fff001fed2a = t701;
    *(uint8_t*)0x7fff001fed29 = t702;
    *(uint64_t*)0x7fff001fed28 = v11320;

    // 0x1426952a3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11692;

    // 0x1426952ae: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11712;

    // 0x1426952ba: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t703;
    *(uint8_t*)0x7fff001fed26 = t704;
    *(uint8_t*)0x7fff001fed25 = t705;
    *(uint8_t*)0x7fff001fed24 = t706;
    *(uint8_t*)0x7fff001fed23 = t707;
    *(uint8_t*)0x7fff001fed22 = t708;
    *(uint8_t*)0x7fff001fed21 = t709;
    *(uint64_t*)0x7fff001fed20 = v11734;

    // 0x1426952d8: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11773;

    // 0x1426953a7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12013;

    // 0x1426953f0: mov qword ptr [r10 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12086;

    // 0x14269540e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7cdaee4f35623b31;

    // 0x142695462: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12151;

    // 0x142695469: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12234;

    // 0x142695477: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12258;

    // 0x1426954f6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t710;
    *(uint8_t*)0x7fff001fedc6 = t711;
    *(uint8_t*)0x7fff001fedc5 = t712;
    *(uint8_t*)0x7fff001fedc4 = t713;
    *(uint8_t*)0x7fff001fedc3 = t714;
    *(uint8_t*)0x7fff001fedc2 = t715;
    *(uint8_t*)0x7fff001fedc1 = t716;
    *(uint64_t*)0x7fff001fedc0 = v12429;

    // 0x1426955a1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t717;
    *(uint8_t*)0x7fff001fedee = t718;
    *(uint8_t*)0x7fff001feded = t719;
    *(uint8_t*)0x7fff001fedec = t720;
    *(uint8_t*)0x7fff001fedeb = t721;
    *(uint8_t*)0x7fff001fedea = t722;
    *(uint8_t*)0x7fff001fede9 = t723;
    *(uint64_t*)0x7fff001fede8 = v12607;

    // 0x142695781: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t724;
    *(uint8_t*)0x7fff001feda6 = t725;
    *(uint8_t*)0x7fff001feda5 = t726;
    *(uint8_t*)0x7fff001feda4 = t727;
    *(uint8_t*)0x7fff001feda3 = t728;
    *(uint8_t*)0x7fff001feda2 = t729;
    *(uint8_t*)0x7fff001feda1 = t730;
    *(uint64_t*)0x7fff001feda0 = v13240;

    // 0x14269583b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13472;

    // 0x142695846: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t731;
    *(uint8_t*)0x7fff001fedee = t732;
    *(uint8_t*)0x7fff001feded = t733;
    *(uint8_t*)0x7fff001fedec = t734;
    *(uint8_t*)0x7fff001fedeb = t735;
    *(uint8_t*)0x7fff001fedea = t736;
    *(uint8_t*)0x7fff001fede9 = t737;
    *(uint64_t*)0x7fff001fede8 = v13494;

    // 0x1426958ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t738;
    *(uint8_t*)0x7fff001fed96 = t739;
    *(uint8_t*)0x7fff001fed95 = t740;
    *(uint8_t*)0x7fff001fed94 = t741;
    *(uint8_t*)0x7fff001fed93 = t742;
    *(uint8_t*)0x7fff001fed92 = t743;
    *(uint8_t*)0x7fff001fed91 = t744;
    *(uint64_t*)0x7fff001fed90 = v13635;

    // 0x14269590c: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t745;
    *(uint8_t*)0x7fff001fedd6 = t746;
    *(uint8_t*)0x7fff001fedd5 = t747;
    *(uint8_t*)0x7fff001fedd4 = t748;
    *(uint8_t*)0x7fff001fedd3 = t749;
    *(uint8_t*)0x7fff001fedd2 = t750;
    *(uint8_t*)0x7fff001fedd1 = t751;
    *(uint64_t*)0x7fff001fedd0 = v13686;

    // 0x142695947: cmp r11, rdx
    *(bytes<0>*)<sym> = v13749;

    // 0x142695950: cmp r11, rdi
    *(bytes<0>*)<sym> = v13749;

    // 0x1426959d7: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426959de: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426959fe: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142695baf: add ecx, r11d
    *(bytes<0>*)<sym> = t752;

    // 0x142695bb2: mov esi, r11d
    *(bytes<0>*)<sym> = t752;

    // 0x142695bba: and esi, edi
    *(bytes<0>*)<sym> = t753;

    // 0x142695bbc: and ecx, edi
    *(bytes<0>*)<sym> = t754;

    // 0x142695bcb: mov ebx, edi
    *(bytes<0>*)<sym> = t755;

    // 0x142695bcd: and ebx, r9d
    *(bytes<0>*)<sym> = t756;

    // 0x142695bd0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142695bd2: adc edi, 0
    *(bytes<0>*)<sym> = t755;

    // 0x142695bd5: and r9d, edi
    *(bytes<0>*)<sym> = t757;

    // 0x142695be3: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142695bf1: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t758;
    *(uint8_t*)0x7fff001fee46 = t759;
    *(uint8_t*)0x7fff001fee45 = t760;
    *(uint8_t*)0x7fff001fee44 = t761;
    *(uint8_t*)0x7fff001fee43 = t762;
    *(uint8_t*)0x7fff001fee42 = t763;
    *(uint8_t*)0x7fff001fee41 = t764;
    *(uint64_t*)0x7fff001fee40 = v14650;

    // 0x142695bfc: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t765;
    *(uint8_t*)0x7fff001fee4e = t766;
    *(uint8_t*)0x7fff001fee4d = t767;
    *(uint8_t*)0x7fff001fee4c = t768;
    *(uint8_t*)0x7fff001fee4b = t769;
    *(uint8_t*)0x7fff001fee4a = t770;
    *(uint8_t*)0x7fff001fee49 = t771;
    *(uint64_t*)0x7fff001fee48 = v14663;

    // 0x142695c08: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t772;
    *(uint8_t*)0x7fff001fee76 = t773;
    *(uint8_t*)0x7fff001fee75 = t774;
    *(uint8_t*)0x7fff001fee74 = t775;
    *(uint8_t*)0x7fff001fee73 = t776;
    *(uint8_t*)0x7fff001fee72 = t777;
    *(uint8_t*)0x7fff001fee71 = t778;
    *(uint64_t*)0x7fff001fee70 = v14676;

    // 0x142695c11: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t779;
    *(uint8_t*)0x7fff001fee8e = t780;
    *(uint8_t*)0x7fff001fee8d = t781;
    *(uint8_t*)0x7fff001fee8c = t782;
    *(uint8_t*)0x7fff001fee8b = t783;
    *(uint8_t*)0x7fff001fee8a = t784;
    *(uint8_t*)0x7fff001fee89 = t785;
    *(uint64_t*)0x7fff001fee88 = v14689;

    // 0x142695c1a: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14702;

    // 0x142695c22: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t786;
    *(uint8_t*)0x7fff001fef2e = t787;
    *(uint8_t*)0x7fff001fef2d = t788;
    *(uint8_t*)0x7fff001fef2c = t789;
    *(uint8_t*)0x7fff001fef2b = t790;
    *(uint8_t*)0x7fff001fef2a = t791;
    *(uint8_t*)0x7fff001fef29 = t792;
    *(uint64_t*)0x7fff001fef28 = v13961;

    // 0x142695c2a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t793;
    *(uint8_t*)0x7fff001fef36 = t794;
    *(uint8_t*)0x7fff001fef35 = t795;
    *(uint8_t*)0x7fff001fef34 = t796;
    *(uint8_t*)0x7fff001fef33 = t797;
    *(uint8_t*)0x7fff001fef32 = t798;
    *(uint8_t*)0x7fff001fef31 = t799;
    *(uint64_t*)0x7fff001fef30 = v14247;

    // 0x142695c32: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t800;
    *(uint8_t*)0x7fff001fef3e = t801;
    *(uint8_t*)0x7fff001fef3d = t802;
    *(uint8_t*)0x7fff001fef3c = t803;
    *(uint8_t*)0x7fff001fef3b = t804;
    *(uint8_t*)0x7fff001fef3a = t805;
    *(uint8_t*)0x7fff001fef39 = t806;
    *(uint64_t*)0x7fff001fef38 = v14459;

    // 0x142695c3a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t807;
    *(uint8_t*)0x7fff001fef66 = t808;
    *(uint8_t*)0x7fff001fef65 = t809;
    *(uint8_t*)0x7fff001fef64 = t810;
    *(uint8_t*)0x7fff001fef63 = t811;
    *(uint8_t*)0x7fff001fef62 = t812;
    *(uint8_t*)0x7fff001fef61 = t813;
    *(uint64_t*)0x7fff001fef60 = v14479;

    // 0x142695c42: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0xff;
    *(uint8_t*)0x7fff001fef96 = 0xff;
    *(uint8_t*)0x7fff001fef95 = 0xf7;
    *(uint8_t*)0x7fff001fef94 = 0x80;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14530;

    // 0x142695c5c: movzx eax, r11w
    *(bytes<0>*)<sym> = t814;
    *(bytes<0>*)<sym> = t815;

    // 0x142695ce4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v14941;

    // 0x142695d9e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t823;
    *(uint8_t*)0x7fff001fefde = t824;
    *(uint8_t*)0x7fff001fefdd = t825;
    *(uint8_t*)0x7fff001fefdc = t826;
    *(uint8_t*)0x7fff001fefdb = t827;
    *(uint8_t*)0x7fff001fefda = t828;
    *(uint8_t*)0x7fff001fefd9 = t829;
    *(uint64_t*)0x7fff001fefd8 = v15138;

    // 0x142695e03: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t830;
    *(uint8_t*)0x7fff001fefe6 = t831;
    *(uint8_t*)0x7fff001fefe5 = t832;
    *(uint8_t*)0x7fff001fefe4 = t833;
    *(uint8_t*)0x7fff001fefe3 = t834;
    *(uint8_t*)0x7fff001fefe2 = t835;
    *(uint8_t*)0x7fff001fefe1 = t836;
    *(uint64_t*)0x7fff001fefe0 = v15251;

    // 0x1404694cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1404694d1;

    // 0x1404694d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x1404694dd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t837;
    *(uint8_t*)0x7fff001feff6 = t838;
    *(uint8_t*)0x7fff001feff5 = t839;
    *(uint8_t*)0x7fff001feff4 = t840;
    *(uint8_t*)0x7fff001feff3 = t841;
    *(uint8_t*)0x7fff001feff2 = t842;
    *(uint8_t*)0x7fff001feff1 = t843;
    *(uint64_t*)0x7fff001feff0 = v15506;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v15514;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t844;
    *(uint8_t*)0x7fff001fefe6 = t845;
    *(uint8_t*)0x7fff001fefe5 = t846;
    *(uint8_t*)0x7fff001fefe4 = t847;
    *(uint8_t*)0x7fff001fefe3 = t848;
    *(uint8_t*)0x7fff001fefe2 = t849;
    *(uint8_t*)0x7fff001fefe1 = t850;
    *(uint64_t*)0x7fff001fefe0 = v15546;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0xff;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0xf7;
    *(uint8_t*)0x7fff001fefdc = 0x80;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15544;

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
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;
```
