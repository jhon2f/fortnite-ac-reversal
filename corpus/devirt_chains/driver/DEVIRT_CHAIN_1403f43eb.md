# Devirtualized pseudocode — chain driver_1403f43eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f43eb` |
| seed | `0x3b63d08e29323dec` |
| insns_emulated | `4000` |
| expected_insns | `3578` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cddc2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3330 |
| raw mem_writes | 2751 |
| stmts after lifting | 5505 |
| constant-only writes before fold | 3776 |
| constant-only writes after fold  | 3776 |
| byte-stores coalesced | 305 |
| stmts killed by DCE | 2818 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cddc4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3984)
    t2 = zext<?>(v3990)
    t3 = (v3995 ^ v3993)
    t4 = (v3999 * v3993)
    t5 = (v4010 >> 0x3c)
    t6 = (v4019 >> 0x20)
    t7 = (v4021 >> (zext<64>(extract<7:0>(v4012)) & 0x3f))
    t8 = (v4028 ^ v4006)
    t9 = (v4058 * v3993)
   t10 = (v4071 ^ v4069)
   t11 = (v4073 * v4069)
   t12 = (v4084 >> 0x3c)
   t13 = (v4093 >> 0x20)
   t14 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t15 = (v4102 ^ v4080)
   t16 = (v4109 * v4069)
   t17 = (v4065 ^ v4120)
   t18 = concat(0x0, ((v4342 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4346)
   t20 = (v4362 ^ v4349)
   t21 = (v4364 * v4349)
   t22 = (v4375 >> 0x3c)
   t23 = (v4384 >> 0x20)
   t24 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t25 = (v4393 ^ v4371)
   t26 = (v4400 * v4349)
   t27 = (v4407 ^ v4318)
   t28 = concat(0x0, ((v4444 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4448)
   t30 = (v4465 ^ v4463)
   t31 = (v4467 * v4463)
   t32 = (v4478 >> 0x3c)
   t33 = (v4487 >> 0x20)
   t34 = (v4489 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t35 = (v4496 ^ v4474)
   t36 = (v4503 * v4463)
   t37 = (v4510 ^ v4318)
   t38 = concat(0x0, ((v4529 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4544)
   t40 = (v4563 * v4545)
   t41 = (v4595 - v4565)
   t42 = (v4611 + v4565)
   t43 = concat(extract<63:8>(v4565), 0x1)
   t44 = (v4619 + v4638)
   t45 = (v5288 * v5290)
   t46 = (v5298 - v5292)
   t47 = (v5316 + v5292)
   t48 = (v5324 + v5332)
   t49 = (v5374 * v5290)
   t50 = (v5380 - v5376)
   t51 = (v5396 + v5376)
   t52 = (v5404 + v5412)
   t53 = (v5454 * v5290)
   t54 = (v5460 - v5456)
   t55 = (v5476 + v5456)
   t56 = (v5484 + v5492)
   t57 = (v5534 * v5290)
   t58 = (v5540 - v5536)
   t59 = (v5556 + v5536)
   t60 = (v5564 + v5572)
   t61 = (v5614 * v5290)
   t62 = (v5620 - v5616)
   t63 = (v5636 + v5616)
   t64 = (v5644 + v5652)
   t65 = (v5694 * v5290)
   t66 = (v5700 - v5696)
   t67 = (v5716 + v5696)
   t68 = (v5724 + v5732)
   t69 = (v5774 * v5290)
   t70 = (v5780 - v5776)
   t71 = (v5796 + v5776)
   t72 = (v5804 + v5812)
   t73 = (v5854 * v5290)
   t74 = (v5860 - v5856)
   t75 = (v5876 + v5856)
   t76 = (v5884 + v5892)
   t77 = (v5934 * v5290)
   t78 = (v5940 - v5936)
   t79 = (v5956 + v5936)
   t80 = (v5964 + v5972)
   t81 = (v6014 * v5290)
   t82 = (v6020 - v6016)
   t83 = (v6036 + v6016)
   t84 = (v6044 + v6052)
   t85 = (v6094 * v5290)
   t86 = (v6100 - v6096)
   t87 = (v6116 + v6096)
   t88 = (v6124 + v6132)
   t89 = (v6174 * v5290)
   t90 = (v6180 - v6176)
   t91 = (v6196 + v6176)
   t92 = (v6204 + v6212)
   t93 = (v6254 * v5290)
   t94 = (v6260 - v6256)
   t95 = (v6276 + v6256)
   t96 = (v6284 + v6292)
   t97 = (v6336 * v5290)
   t98 = (v6344 - v6352)
   t99 = (v6368 + v6352)
  t100 = (v6376 + v6364)
  t101 = (v5069 ^ v6471)
  t102 = (v6475 * v6471)
  t103 = (v6486 >> 0x3c)
  t104 = (v6495 >> 0x20)
  t105 = (v6497 >> (zext<64>(extract<7:0>(v6488)) & 0x3f))
  t106 = (v6513 ^ v6511)
  t107 = (v6517 * v6511)
  t108 = (v6528 >> 0x3c)
  t109 = (v6537 >> 0x20)
  t110 = (v6539 >> (zext<64>(extract<7:0>(v6530)) & 0x3f))
  t111 = (v6504 ^ v6482)
  t112 = (v6553 * v6471)
  t113 = (v6546 ^ v6524)
  t114 = (v6564 * v6511)
  t115 = (v6571 ^ v6560)
  t116 = (v6582 ^ v6575)
  t117 = (v6593 ^ v6591)
  t118 = (v6595 * v6591)
  t119 = (v6606 >> 0x3c)
  t120 = (v6615 >> 0x20)
  t121 = (v6617 >> (zext<64>(extract<7:0>(v6608)) & 0x3f))
  t122 = (v6624 ^ v6602)
  t123 = (v6631 * v6591)
  t124 = (v6638 ^ v6560)
  t125 = (v6649 ^ v6642)
  t126 = (v6662 ^ v6660)
  t127 = (v6664 * v6660)
  t128 = (v6675 >> 0x3c)
  t129 = (v6684 >> 0x20)
  t130 = (v6686 >> (zext<64>(extract<7:0>(v6677)) & 0x3f))
  t131 = (v6658 | v6584)
  t132 = (v6693 ^ v6671)
  t133 = (v6718 * v6660)
  t134 = (v6725 ^ v6560)
  t135 = (v6736 ^ v6729)
  t136 = concat(0x0, ((v6750 == 1) ? 0x1 : 0x0))
  t137 = (v6745 | v6700)
  t138 = concat(0x0, ((v6770 == 0) ? 0x1 : 0x0))
  t139 = (v6798 ^ v6796)
  t140 = (v6800 * v6796)
  t141 = (v6811 >> 0x3c)
  t142 = (v6820 >> 0x20)
  t143 = (v6822 >> (zext<64>(extract<7:0>(v6813)) & 0x3f))
  t144 = (v6838 ^ v6836)
  t145 = (v6840 * v6836)
  t146 = (v6851 >> 0x3c)
  t147 = (v6860 >> 0x20)
  t148 = (v6862 >> (zext<64>(extract<7:0>(v6853)) & 0x3f))
  t149 = (v6829 ^ v6807)
  t150 = (v6876 * v6796)
  t151 = (v6869 ^ v6847)
  t152 = (v6887 * v6836)
  t153 = (v6894 ^ v6883)
  t154 = (v6905 ^ v6898)
  t155 = (v6916 ^ v6914)
  t156 = (v6918 * v6914)
  t157 = (v6929 >> 0x3c)
  t158 = (v6938 >> 0x20)
  t159 = (v6940 >> (zext<64>(extract<7:0>(v6931)) & 0x3f))
  t160 = (v6947 ^ v6925)
  t161 = (v6954 * v6914)
  t162 = (v6961 ^ v6883)
  t163 = (v6972 ^ v6965)
  t164 = (v6983 ^ v6981)
  t165 = (v6985 * v6981)
  t166 = (v6996 >> 0x3c)
  t167 = (v7005 >> 0x20)
  t168 = (v7007 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
  t169 = (v6974 | v6907)
  t170 = (v7014 ^ v6992)
  t171 = (v7028 * v6981)
  t172 = (v7035 ^ v6883)
  t173 = (v7046 ^ v7039)
  t174 = (v7048 | v7021)
  t175 = concat(0x0, ((v7102 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7108)
  t177 = (v7131 ^ v7129)
  t178 = (v7133 * v7129)
  t179 = (v7144 >> 0x3c)
  t180 = (v7153 >> 0x20)
  t181 = (v7155 >> (zext<64>(extract<7:0>(v7146)) & 0x3f))
  t182 = (v7162 ^ v7140)
  t183 = (v7169 * v7129)
  t184 = (v7176 ^ v6883)
  t185 = (v7180 - v7187)
  t186 = (v7203 + v7195)
  t187 = (v7205 * v7116)
  t188 = (v7213 + v7187)
  t189 = (v7227 ^ v7225)
  t190 = (v7229 * v7225)
  t191 = (v7240 >> 0x3c)
  t192 = (v7249 >> 0x20)
  t193 = (v7251 >> (zext<64>(extract<7:0>(v7242)) & 0x3f))
  t194 = (v7258 ^ v7236)
  t195 = (v7265 * v7225)
  t196 = (v7272 ^ v4318)
  t197 = (v7309 - v7217)
  t198 = (v7283 - v7217)
  t199 = (v7354 ^ v7352)
  t200 = (v7356 * v7352)
  t201 = (v7367 >> 0x3c)
  t202 = (v7376 >> 0x20)
  t203 = (v7378 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
  t204 = (v7392 + v7344)
  t205 = (v7385 ^ v7363)
  t206 = (v7402 * v7352)
  t207 = (v7415 ^ v7413)
  t208 = (v7417 * v7413)
  t209 = (v7428 >> 0x3c)
  t210 = (v7437 >> 0x20)
  t211 = (v7439 >> (zext<64>(extract<7:0>(v7430)) & 0x3f))
  t212 = (v7446 ^ v7424)
  t213 = (v7453 * v7413)
  t214 = (v7507 - v7499)
  t215 = (v7460 ^ v7409)
  t216 = (v7568 ^ v7555)
  t217 = (v7570 * v7555)
  t218 = (v7581 >> 0x3c)
  t219 = (v7590 >> 0x20)
  t220 = (v7592 >> (zext<64>(extract<7:0>(v7583)) & 0x3f))
  t221 = (v7599 ^ v7577)
  t222 = (v7638 * v7555)
  t223 = (v7645 ^ v7409)
  t224 = concat(0x7fff001feb, ((v7664 == 1) ? 0x1 : 0x0))
  t225 = (v7674 ^ v7672)
  t226 = (v7676 * v7672)
  t227 = (v7687 >> 0x3c)
  t228 = (v7696 >> 0x20)
  t229 = (v7698 >> (zext<64>(extract<7:0>(v7689)) & 0x3f))
  t230 = (v7705 ^ v7683)
  t231 = (v7729 * v7672)
  t232 = (v7736 ^ v7409)
  t233 = concat(0x0, ((v7755 == 1) ? 0x1 : 0x0))
  t234 = (v7978 ^ v7976)
  t235 = (v7980 * v7976)
  t236 = (v7991 >> 0x3c)
  t237 = (v8000 >> 0x20)
  t238 = (v8002 >> (zext<64>(extract<7:0>(v7993)) & 0x3f))
  t239 = (v8009 ^ v7987)
  t240 = (v8016 * v7976)
  t241 = (v8023 ^ v7409)
  t242 = (v8045 - v7217)
  t243 = (v8079 + v8071)
  t244 = (v7499 + v5028)
  t245 = (v8105 + v8097)
  t246 = concat(0x7fff001feb, (((v7664 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))
  t247 = concat(0x7fff001feb, ((((v7664 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)) & ((v7755 == 1) ? 0x1 : 0x0)))
  t248 = zext<?>(v8130)
  t249 = (v8176 - v8183)
  t250 = (v8193 + v8185)
  t251 = -(v8207)
  t252 = (v8225 + v8207)
  t253 = -(v8229)
  t254 = (v8245 * v7109)
  t255 = (v8237 + v8264)
  t256 = (v18968 ^ v18964)
  t257 = (v18970 * v18964)
  t258 = (v18981 >> 0x3c)
  t259 = (v18990 >> 0x20)
  t260 = (v18992 >> (zext<64>(extract<7:0>(v18983)) & 0x3f))
  t261 = (v18966 ^ v19012)
  t262 = (v19014 * v19012)
  t263 = (v19025 >> 0x3c)
  t264 = (v19034 >> 0x20)
  t265 = (v19036 >> (zext<64>(extract<7:0>(v19027)) & 0x3f))
  t266 = (v18999 ^ v18977)
  t267 = (v19050 * v18964)
  t268 = (v19043 ^ v19021)
  t269 = (v19061 * v19012)
  t270 = (v19068 ^ v19057)
  t271 = (v19079 ^ v19072)
  t272 = (v19088 + v19081)
  t273 = -(v19098)
  t274 = zext<?>(v19116)
  t275 = zext<?>(v19119)
  t276 = zext<?>(v19129)
  t277 = zext<?>(v19132)
  t278 = (v19149 >> 0x1d)
  t279 = zext<?>(v19158)
  t280 = zext<?>(v19161)
  t281 = concat(0x0, (((~(v19178) & ~(v19182)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v19186)
  t283 = zext<?>(v19195)
  t284 = zext<?>(v19204)
  t285 = (v19196 << 0x1d)
  t286 = (v19133 | v19212)
  t287 = (v19090 >> 0x3a)
  t288 = concat(extract<63:8>(v19120), (((~(v19252) & ~(v19256)) == 1) ? 0x1 : 0x0))
  t289 = concat(extract<63:8>(v19205), ((v19265 == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, ((((~(v19178) & ~(v19182)) == 1) ? 0x1 : 0x0) & ((v19265 == 1) ? 0x1 : 0x0)))
  t291 = concat(0x0, (((((~(v19178) & ~(v19182)) == 1) ? 0x1 : 0x0) & ((v19265 == 1) ? 0x1 : 0x0)) | (((~(v19252) & ~(v19256)) == 1) ? 0x1 : 0x0)))
  t292 = concat(0x0, ((((((~(v19178) & ~(v19182)) == 1) ? 0x1 : 0x0) & ((v19265 == 1) ? 0x1 : 0x0)) | (((~(v19252) & ~(v19256)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v19242)))
  t293 = (v19219 & v19291)
  t294 = zext<?>(v19301)
  t295 = (v19302 << 0x3a)
  t296 = (v19293 | v19304)
  t297 = (v19318 * v19311)
  t298 = (v19324 - v8264)
  t299 = (v19320 - v19098)
  t300 = (v19448 + v19450)
  t301 = (v19452 - v19127)
  t302 = concat(0x0, ((v19493 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v19499)
  t304 = (v19507 * v19450)
  t305 = (v19509 + v19448)
  t306 = zext<?>(v19521)
  t307 = (v19551 | v19522)
  t308 = (v19456 * v19565)
  t309 = (v19513 - v19454)
  t310 = (v19578 - v19572)
  t311 = (v19572 + v3742)
  t312 = (v19629 + v19637)
  t313 = (v19639 - v19641)
  t314 = (v19643 * v19565)
  t315 = (v19655 * v19637)
  t316 = (v19657 + v19629)
  t317 = (v19661 - v19641)
  t318 = (v19669 - v19651)
  t319 = (v19687 + v19651)
  t320 = (v19742 | v19522)
  t321 = (v19893 - v3430)
  t322 = (v19903 + v19895)
  t323 = (v19473 | v7109)
  t324 = (v19938 * v19905)
  t325 = (v19945 + v4158)
  t326 = zext<?>(v20092)
  t327 = concat(extract<63:8>(v20093), 0x0)
  t328 = concat(0x0, ((v7664 == 1) ? 0x1 : 0x0))
  t329 = concat(0x0, (((v7664 == 1) ? 0x1 : 0x0) & ((v7755 == 1) ? 0x1 : 0x0)))
  t330 = concat(0x0, ((((v7664 == 1) ? 0x1 : 0x0) & ((v7755 == 1) ? 0x1 : 0x0)) & ((v7549 == 1) ? 0x1 : 0x0)))
  t331 = zext<?>(v20235)
  t332 = zext<?>(v20238)
  t333 = (v20326 - v20328)
  t334 = (v20330 + v20319)
  t335 = (v20348 + v20346)
  t336 = (v20360 - v20328)
  t337 = (v20387 + v20379)
  t338 = (v20411 * v20328)
  t339 = (v20417 * v20328)
  t340 = (v20423 * v20328)
  t341 = (v20328 + v20403)
  t342 = -(v20437)
  t343 = (v20439 * v20447)
  t344 = (v20413 - v20403)
  t345 = (v20453 - v20449)
  t346 = (v20429 + v20475)
  t347 = (v20419 - v20403)
  t348 = (v20475 + v20403)
  t349 = (v20425 - v20403)
  t350 = (v20485 - v20449)
  t351 = (v20501 - v20449)
  t352 = -(v20555)
  t353 = (v20634 + v7276)
  t354 = (v20704 + v20696)
  t355 = (v20836 * v20447)
  t356 = (v20826 - v20844)
  t357 = (v20856 + v20848)
  t358 = (v20878 + v20870)
  t359 = (v20900 + v20892)
  t360 = (v20922 + v20914)
  t361 = (v20944 + v20844)
  t362 = (v20992 + v20984)
  t363 = (v20994 + v8155)
  t364 = (v21164 * v21162)
  t365 = (v21170 >> 0x20)
  t366 = (v21179 >> 0x3c)
  t367 = (v21172 >> (zext<64>(extract<7:0>(v21181)) & 0x3f))
  t368 = (v21188 ^ v21166)
  t369 = (v21195 * v21162)
  t370 = (v21202 ^ v21160)
  t371 = (v21213 * v21206)
  t372 = (v21219 ^ v21160)
  t373 = (v21221 ^ v21215)
  t374 = (v21235 * v21206)
  t375 = (v21241 ^ v21237)
  t376 = (v21250 * v21206)
  t377 = (v21256 - v21252)
  t378 = extract<63:56>(v2048)
  t379 = extract<55:48>(v2048)
  t380 = extract<47:40>(v2048)
  t381 = extract<39:32>(v2048)
  t382 = extract<31:24>(v2048)
  t383 = extract<23:16>(v2048)
  t384 = extract<15:8>(v2048)
  t385 = extract<63:56>(v2050)
  t386 = extract<55:48>(v2050)
  t387 = extract<47:40>(v2050)
  t388 = extract<39:32>(v2050)
  t389 = extract<31:24>(v2050)
  t390 = extract<23:16>(v2050)
  t391 = extract<15:8>(v2050)
  t392 = extract<63:56>(v2054)
  t393 = extract<55:48>(v2054)
  t394 = extract<47:40>(v2054)
  t395 = extract<39:32>(v2054)
  t396 = extract<31:24>(v2054)
  t397 = extract<23:16>(v2054)
  t398 = extract<15:8>(v2054)
  t399 = extract<63:56>(v2058)
  t400 = extract<55:48>(v2058)
  t401 = extract<47:40>(v2058)
  t402 = extract<39:32>(v2058)
  t403 = extract<31:24>(v2058)
  t404 = extract<23:16>(v2058)
  t405 = extract<15:8>(v2058)
  t406 = extract<63:56>(v2056)
  t407 = extract<55:48>(v2056)
  t408 = extract<47:40>(v2056)
  t409 = extract<39:32>(v2056)
  t410 = extract<31:24>(v2056)
  t411 = extract<23:16>(v2056)
  t412 = extract<15:8>(v2056)
  t413 = extract<63:56>(v2051)
  t414 = extract<55:48>(v2051)
  t415 = extract<47:40>(v2051)
  t416 = extract<39:32>(v2051)
  t417 = extract<31:24>(v2051)
  t418 = extract<23:16>(v2051)
  t419 = extract<15:8>(v2051)
  t420 = extract<63:56>(v2053)
  t421 = extract<55:48>(v2053)
  t422 = extract<47:40>(v2053)
  t423 = extract<39:32>(v2053)
  t424 = extract<31:24>(v2053)
  t425 = extract<23:16>(v2053)
  t426 = extract<15:8>(v2053)
  t427 = extract<63:56>(v2055)
  t428 = extract<55:48>(v2055)
  t429 = extract<47:40>(v2055)
  t430 = extract<39:32>(v2055)
  t431 = extract<31:24>(v2055)
  t432 = extract<23:16>(v2055)
  t433 = extract<15:8>(v2055)
  t434 = extract<63:56>(v2057)
  t435 = extract<55:48>(v2057)
  t436 = extract<47:40>(v2057)
  t437 = extract<39:32>(v2057)
  t438 = extract<31:24>(v2057)
  t439 = extract<23:16>(v2057)
  t440 = extract<15:8>(v2057)
  t441 = extract<63:56>(v2403)
  t442 = extract<55:48>(v2403)
  t443 = extract<47:40>(v2403)
  t444 = extract<39:32>(v2403)
  t445 = extract<31:24>(v2403)
  t446 = extract<23:16>(v2403)
  t447 = extract<15:8>(v2403)
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2049)
  t456 = extract<55:48>(v2049)
  t457 = extract<47:40>(v2049)
  t458 = extract<39:32>(v2049)
  t459 = extract<31:24>(v2049)
  t460 = extract<23:16>(v2049)
  t461 = extract<15:8>(v2049)
  t462 = extract<63:56>(v3971)
  t463 = extract<55:48>(v3971)
  t464 = extract<47:40>(v3971)
  t465 = extract<39:32>(v3971)
  t466 = extract<31:24>(v3971)
  t467 = extract<23:16>(v3971)
  t468 = extract<15:8>(v3971)
  t469 = (extract<31:0>(v3971) * 0x4c2b9ef7)
  t470 = extract<15:0>(v3984)
  t471 = zext<?>(v3989)
  t472 = (v4320 - v4327)
  t473 = extract<31:0>(v4344)
  t474 = extract<63:56>(v3997)
  t475 = extract<55:48>(v3997)
  t476 = extract<47:40>(v3997)
  t477 = extract<39:32>(v3997)
  t478 = extract<31:24>(v3990)
  t479 = extract<23:16>(v3990)
  t480 = extract<15:8>(v3984)
  t481 = extract<63:56>(v4318)
  t482 = extract<55:48>(v4318)
  t483 = extract<47:40>(v4318)
  t484 = extract<39:32>(v4318)
  t485 = extract<31:24>(v4318)
  t486 = extract<23:16>(v4318)
  t487 = extract<15:8>(v4318)
  t488 = (v4411 - v4429)
  t489 = (v4346 & extract<31:0>(v4446))
  t490 = extract<31:24>(v4448)
  t491 = extract<23:16>(v4448)
  t492 = extract<15:8>(v4448)
  t493 = extract<7:0>(v4448)
  t494 = (v4514 - v4521)
  t495 = ((v4529 == 1) ? 0x1 : 0x0)
  t496 = extract<31:0>(v4533)
  t497 = (v4448 & extract<31:0>(v4533))
  t498 = extract<63:56>(v4545)
  t499 = extract<55:48>(v4545)
  t500 = extract<47:40>(v4545)
  t501 = extract<39:32>(v4545)
  t502 = extract<31:24>(v4544)
  t503 = extract<23:16>(v4544)
  t504 = extract<15:8>(v4544)
  t505 = extract<63:56>(v4642)
  t506 = extract<55:48>(v4642)
  t507 = extract<47:40>(v4642)
  t508 = extract<39:32>(v4642)
  t509 = extract<31:24>(v4642)
  t510 = extract<23:16>(v4642)
  t511 = extract<15:8>(v4642)
  t512 = extract<63:56>(v5041)
  t513 = extract<55:48>(v5041)
  t514 = extract<47:40>(v5041)
  t515 = extract<39:32>(v5041)
  t516 = extract<31:24>(v5041)
  t517 = extract<23:16>(v5041)
  t518 = extract<15:8>(v5041)
  t519 = extract<63:56>(v5054)
  t520 = extract<55:48>(v5054)
  t521 = extract<47:40>(v5054)
  t522 = extract<39:32>(v5054)
  t523 = extract<31:24>(v5054)
  t524 = extract<23:16>(v5054)
  t525 = extract<15:8>(v5054)
  t526 = extract<63:56>(v5071)
  t527 = extract<55:48>(v5071)
  t528 = extract<47:40>(v5071)
  t529 = extract<39:32>(v5071)
  t530 = extract<31:24>(v5071)
  t531 = extract<23:16>(v5071)
  t532 = extract<15:8>(v5071)
  t533 = extract<63:56>(v5110)
  t534 = extract<55:48>(v5110)
  t535 = extract<47:40>(v5110)
  t536 = extract<39:32>(v5110)
  t537 = extract<31:24>(v5110)
  t538 = extract<23:16>(v5110)
  t539 = extract<15:8>(v5110)
  t540 = extract<63:56>(v5336)
  t541 = extract<55:48>(v5336)
  t542 = extract<47:40>(v5336)
  t543 = extract<39:32>(v5336)
  t544 = extract<31:24>(v5336)
  t545 = extract<23:16>(v5336)
  t546 = extract<15:8>(v5336)
  t547 = extract<63:56>(v5416)
  t548 = extract<55:48>(v5416)
  t549 = extract<47:40>(v5416)
  t550 = extract<39:32>(v5416)
  t551 = extract<31:24>(v5416)
  t552 = extract<23:16>(v5416)
  t553 = extract<15:8>(v5416)
  t554 = extract<63:56>(v5496)
  t555 = extract<55:48>(v5496)
  t556 = extract<47:40>(v5496)
  t557 = extract<39:32>(v5496)
  t558 = extract<31:24>(v5496)
  t559 = extract<23:16>(v5496)
  t560 = extract<15:8>(v5496)
  t561 = extract<63:56>(v5576)
  t562 = extract<55:48>(v5576)
  t563 = extract<47:40>(v5576)
  t564 = extract<39:32>(v5576)
  t565 = extract<31:24>(v5576)
  t566 = extract<23:16>(v5576)
  t567 = extract<15:8>(v5576)
  t568 = extract<63:56>(v5656)
  t569 = extract<55:48>(v5656)
  t570 = extract<47:40>(v5656)
  t571 = extract<39:32>(v5656)
  t572 = extract<31:24>(v5656)
  t573 = extract<23:16>(v5656)
  t574 = extract<15:8>(v5656)
  t575 = extract<63:56>(v5736)
  t576 = extract<55:48>(v5736)
  t577 = extract<47:40>(v5736)
  t578 = extract<39:32>(v5736)
  t579 = extract<31:24>(v5736)
  t580 = extract<23:16>(v5736)
  t581 = extract<15:8>(v5736)
  t582 = extract<63:56>(v5816)
  t583 = extract<55:48>(v5816)
  t584 = extract<47:40>(v5816)
  t585 = extract<39:32>(v5816)
  t586 = extract<31:24>(v5816)
  t587 = extract<23:16>(v5816)
  t588 = extract<15:8>(v5816)
  t589 = extract<63:56>(v5896)
  t590 = extract<55:48>(v5896)
  t591 = extract<47:40>(v5896)
  t592 = extract<39:32>(v5896)
  t593 = extract<31:24>(v5896)
  t594 = extract<23:16>(v5896)
  t595 = extract<15:8>(v5896)
  t596 = extract<63:56>(v5976)
  t597 = extract<55:48>(v5976)
  t598 = extract<47:40>(v5976)
  t599 = extract<39:32>(v5976)
  t600 = extract<31:24>(v5976)
  t601 = extract<23:16>(v5976)
  t602 = extract<15:8>(v5976)
  t603 = extract<63:56>(v6056)
  t604 = extract<55:48>(v6056)
  t605 = extract<47:40>(v6056)
  t606 = extract<39:32>(v6056)
  t607 = extract<31:24>(v6056)
  t608 = extract<23:16>(v6056)
  t609 = extract<15:8>(v6056)
  t610 = extract<63:56>(v6136)
  t611 = extract<55:48>(v6136)
  t612 = extract<47:40>(v6136)
  t613 = extract<39:32>(v6136)
  t614 = extract<31:24>(v6136)
  t615 = extract<23:16>(v6136)
  t616 = extract<15:8>(v6136)
  t617 = extract<63:56>(v6216)
  t618 = extract<55:48>(v6216)
  t619 = extract<47:40>(v6216)
  t620 = extract<39:32>(v6216)
  t621 = extract<31:24>(v6216)
  t622 = extract<23:16>(v6216)
  t623 = extract<15:8>(v6216)
  t624 = extract<63:56>(v6296)
  t625 = extract<55:48>(v6296)
  t626 = extract<47:40>(v6296)
  t627 = extract<39:32>(v6296)
  t628 = extract<31:24>(v6296)
  t629 = extract<23:16>(v6296)
  t630 = extract<15:8>(v6296)
  t631 = extract<63:56>(v6384)
  t632 = extract<55:48>(v6384)
  t633 = extract<47:40>(v6384)
  t634 = extract<39:32>(v6384)
  t635 = extract<31:24>(v6384)
  t636 = extract<23:16>(v6384)
  t637 = extract<15:8>(v6384)
  t638 = extract<63:56>(v6700)
  t639 = extract<55:48>(v6700)
  t640 = extract<47:40>(v6700)
  t641 = extract<39:32>(v6700)
  t642 = extract<31:24>(v6700)
  t643 = extract<23:16>(v6700)
  t644 = extract<15:8>(v6700)
  t645 = (extract<31:0>(v7106) & 0x1)
  t646 = extract<63:56>(v7109)
  t647 = extract<55:48>(v7109)
  t648 = extract<47:40>(v7109)
  t649 = extract<39:32>(v7109)
  t650 = extract<31:24>(v7108)
  t651 = extract<23:16>(v7108)
  t652 = extract<15:8>(v7108)
  t653 = extract<63:56>(v7276)
  t654 = extract<55:48>(v7276)
  t655 = extract<47:40>(v7276)
  t656 = extract<39:32>(v7276)
  t657 = extract<31:24>(v7276)
  t658 = extract<23:16>(v7276)
  t659 = extract<15:8>(v7276)
  t660 = (v7534 - v7541)
  t661 = extract<63:56>(v6515)
  t662 = extract<55:48>(v6515)
  t663 = extract<47:40>(v6515)
  t664 = extract<39:32>(v6515)
  t665 = extract<31:24>(v6515)
  t666 = extract<23:16>(v6515)
  t667 = extract<15:8>(v6515)
  t668 = (v7649 - v7656)
  t669 = ((v7664 == 1) ? 0x1 : 0x0)
  t670 = (v7740 - v7747)
  t671 = extract<63:56>(v8027)
  t672 = extract<55:48>(v8027)
  t673 = extract<47:40>(v8027)
  t674 = extract<39:32>(v8027)
  t675 = extract<31:24>(v8027)
  t676 = extract<23:16>(v8027)
  t677 = extract<15:8>(v8027)
  t678 = ((((v7664 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)) & ((v7755 == 1) ? 0x1 : 0x0))
  t679 = zext<?>(v8129)
  t680 = extract<63:56>(v8155)
  t681 = extract<55:48>(v8155)
  t682 = extract<47:40>(v8155)
  t683 = extract<39:32>(v8155)
  t684 = extract<31:24>(v8155)
  t685 = extract<23:16>(v8155)
  t686 = extract<15:8>(v8155)
  t687 = extract<63:56>(v8245)
  t688 = extract<55:48>(v8245)
  t689 = extract<47:40>(v8245)
  t690 = extract<39:32>(v8245)
  t691 = extract<31:24>(v8245)
  t692 = extract<23:16>(v8245)
  t693 = extract<15:8>(v8245)
  t694 = extract<63:56>(v8264)
  t695 = extract<55:48>(v8264)
  t696 = extract<47:40>(v8264)
  t697 = extract<39:32>(v8264)
  t698 = extract<31:24>(v8264)
  t699 = extract<23:16>(v8264)
  t700 = extract<15:8>(v8264)
  t701 = extract<63:56>(v8279)
  t702 = extract<55:48>(v8279)
  t703 = extract<47:40>(v8279)
  t704 = extract<39:32>(v8279)
  t705 = extract<31:24>(v8279)
  t706 = extract<23:16>(v8279)
  t707 = extract<15:8>(v8279)
  t708 = extract<31:0>(v19090)
  t709 = (v19116 & 0x1fffffff)
  t710 = extract<31:0>((v19127 + v19090))
  t711 = (v19129 & 0x1fffffff)
  t712 = extract<31:0>(v19151)
  t713 = (v19158 & 0x1fffffff)
  t714 = (v19119 - v19132)
  t715 = (0x3fff8 + extract<31:0>(v19184))
  t716 = (extract<31:0>(v19151) + v19186)
  t717 = (0x1fffffff & v19195)
  t718 = (v19161 - v19204)
  t719 = (v19186 & 0x1fffffff)
  t720 = ((((((~(v19178) & ~(v19182)) == 1) ? 0x1 : 0x0) & ((v19265 == 1) ? 0x1 : 0x0)) | (((~(v19252) & ~(v19256)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v19242))
  t721 = zext<?>(v19300)
  t722 = extract<63:56>(v19424)
  t723 = extract<55:48>(v19424)
  t724 = extract<47:40>(v19424)
  t725 = extract<39:32>(v19424)
  t726 = extract<31:24>(v19424)
  t727 = extract<23:16>(v19424)
  t728 = extract<15:8>(v19424)
  t729 = extract<63:56>(v19414)
  t730 = extract<55:48>(v19414)
  t731 = extract<47:40>(v19414)
  t732 = extract<39:32>(v19414)
  t733 = extract<31:24>(v19414)
  t734 = extract<23:16>(v19414)
  t735 = extract<15:8>(v19414)
  t736 = (extract<31:0>(v19497) & extract<31:0>(v19495))
  t737 = (v19499 | v7108)
  t738 = extract<63:56>(v19608)
  t739 = extract<55:48>(v19608)
  t740 = extract<47:40>(v19608)
  t741 = extract<39:32>(v19608)
  t742 = extract<31:24>(v19608)
  t743 = extract<23:16>(v19608)
  t744 = extract<15:8>(v19608)
  t745 = extract<63:56>(v19709)
  t746 = extract<55:48>(v19709)
  t747 = extract<47:40>(v19709)
  t748 = extract<39:32>(v19709)
  t749 = extract<31:24>(v19709)
  t750 = extract<23:16>(v19709)
  t751 = extract<15:8>(v19709)
  t752 = extract<63:56>(v19949)
  t753 = extract<55:48>(v19949)
  t754 = extract<47:40>(v19949)
  t755 = extract<39:32>(v19949)
  t756 = extract<31:24>(v19949)
  t757 = extract<23:16>(v19949)
  t758 = extract<15:8>(v19949)
  t759 = ((((v7664 == 1) ? 0x1 : 0x0) & ((v7755 == 1) ? 0x1 : 0x0)) & ((v7549 == 1) ? 0x1 : 0x0))
  t760 = zext<?>(v20234)
  t761 = (v20235 | 0xd895bc6f)
  t762 = extract<63:56>(v20607)
  t763 = extract<55:48>(v20607)
  t764 = extract<47:40>(v20607)
  t765 = extract<39:32>(v20607)
  t766 = extract<31:24>(v20607)
  t767 = extract<23:16>(v20607)
  t768 = extract<15:8>(v20607)
  t769 = extract<63:56>(v21056)
  t770 = extract<55:48>(v21056)
  t771 = extract<47:40>(v21056)
  t772 = extract<39:32>(v21056)
  t773 = extract<31:24>(v21056)
  t774 = extract<23:16>(v21056)
  t775 = extract<15:8>(v21056)
  t776 = extract<63:56>(v21088)
  t777 = extract<55:48>(v21088)
  t778 = extract<47:40>(v21088)
  t779 = extract<39:32>(v21088)
  t780 = extract<31:24>(v21088)
  t781 = extract<23:16>(v21088)
  t782 = extract<15:8>(v21088)
  t783 = extract<63:56>(v21086)
  t784 = extract<55:48>(v21086)
  t785 = extract<47:40>(v21086)
  t786 = extract<39:32>(v21086)
  t787 = extract<31:24>(v21086)
  t788 = extract<23:16>(v21086)
  t789 = extract<15:8>(v21086)
  t790 = extract<7:0>(v21252)
  t791 = (0x2 * extract<7:0>(v21252))
  t792 = (0x3 * extract<7:0>(v21252))
  t793 = (0x4 * extract<7:0>(v21252))
  t794 = (0x5 * extract<7:0>(v21252))
  t795 = (0x6 * extract<7:0>(v21252))
  t796 = (0x7 * extract<7:0>(v21252))
  t797 = (0x8 * extract<7:0>(v21252))
  t798 = (0x9 * extract<7:0>(v21252))
  t799 = (0xa * extract<7:0>(v21252))
  t800 = (0xb * extract<7:0>(v21252))
  t801 = (0xc * extract<7:0>(v21252))
  t802 = (0xd * extract<7:0>(v21252))
  t803 = (0xe * extract<7:0>(v21252))
  t804 = (0xf * extract<7:0>(v21252))
  t805 = (0x10 * extract<7:0>(v21252))
  t806 = (0x11 * extract<7:0>(v21252))
  t807 = (0x12 * extract<7:0>(v21252))
  t808 = (0x13 * extract<7:0>(v21252))
  t809 = (0x14 * extract<7:0>(v21252))
  t810 = (0x15 * extract<7:0>(v21252))
  t811 = (0x16 * extract<7:0>(v21252))
  t812 = (0x17 * extract<7:0>(v21252))
  t813 = (0x18 * extract<7:0>(v21252))
  t814 = (0x19 * extract<7:0>(v21252))
  t815 = (0x1a * extract<7:0>(v21252))
  t816 = (0x1b * extract<7:0>(v21252))
  t817 = (0x1c * extract<7:0>(v21252))
  t818 = (0x1d * extract<7:0>(v21252))
  t819 = (0x1e * extract<7:0>(v21252))
  t820 = (0x1f * extract<7:0>(v21252))
  t821 = (0x20 * extract<7:0>(v21252))
  t822 = (0x21 * extract<7:0>(v21252))
  t823 = (0x22 * extract<7:0>(v21252))
  t824 = (0x23 * extract<7:0>(v21252))
  t825 = (0x24 * extract<7:0>(v21252))
  t826 = (0x25 * extract<7:0>(v21252))
  t827 = (0x26 * extract<7:0>(v21252))
  t828 = (0x27 * extract<7:0>(v21252))
  t829 = (0x28 * extract<7:0>(v21252))
  t830 = (0x29 * extract<7:0>(v21252))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14226e260: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dec246: mov rbp, rsp
    rbp = v2783;

    // 0x140dec250: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140dec26f: mov rdx, rbx
    rdx = v2805;

    // 0x140dec275: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x140dec29e: mov r10, rax
    r10 = v2856;

    // 0x140dec2b2: mov rsi, rdi
    rsi = v2807;

    // 0x140dec2b5: mov r14, rdi
    r14 = v2807;

    // 0x140dec2bf: mov rcx, rsi
    rcx = v2890;

    // 0x140dec2c6: mov rdi, rsi
    rdi = v2890;

    // 0x140dec2d3: mov r11, rdi
    r11 = v2919;

    // 0x140dec2e0: mov rdi, r14
    rdi = v2881;

    // 0x140dec2ea: mov rcx, rdi
    rcx = v2939;

    // 0x140dec2f1: mov r8, rdi
    r8 = v2939;

    // 0x140dec333: mov rdi, r14
    rdi = v2881;

    // 0x140dec33d: mov rcx, rdi
    rcx = v3041;

    // 0x140dec344: mov r8, rdi
    r8 = v3041;

    // 0x140dec38a: mov rdi, r14
    rdi = v2881;

    // 0x140dec394: mov rcx, rdi
    rcx = v3155;

    // 0x140dec39b: mov r8, rdi
    r8 = v3155;

    // 0x140dec3dc: mov r10, rsi
    r10 = v3236;

    // 0x140dec403: sub rax, rcx
    rax = v3279;

    // 0x140dec413: imul rsi, r11
    rsi = v3297;

    // 0x140dec417: lea rax, [rcx + r15]
    rax = v2820;

    // 0x140dec453: mov rdi, r14
    rdi = v3374;

    // 0x140dec459: mov rax, rdi
    rax = v3378;

    // 0x140dec45c: mov r8, rdi
    r8 = v3378;

    // 0x140dec463: sub rax, rcx
    rax = v3386;

    // 0x140dec4be: mov rax, r10
    rax = v3249;

    // 0x140dec4d5: sub rcx, rsi
    rcx = v3517;

    // 0x140dec4e5: mov rcx, r8
    rcx = v3388;

    // 0x140dec4e8: sub rcx, rsi
    rcx = v3543;

    // 0x140dec4eb: add rsi, r15
    rsi = v2820;

    // 0x140dec4ee: imul rdi, r11
    rdi = v3535;

    // 0x140dec4fc: mov r15, rcx
    r15 = v3584;

    // 0x140dec509: mov r8, r9
    r8 = v2832;

    // 0x140dec55d: sub rsi, r10
    rsi = v3672;

    // 0x140dec57a: mov rdi, rsi
    rdi = v3700;

    // 0x140dec5a2: imul rdx, r11
    rdx = v3690;

    // 0x140dec5a6: mov rcx, r14
    rcx = v3374;

    // 0x140dec5b7: sub r14, r10
    r14 = v3788;

    // 0x140dec5ba: add r10, rsi
    r10 = v3742;

    // 0x140dec5f5: mov r9, qword ptr [rbp - 0x180]
    r9 = v2673;

    // 0x140dec5fc: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x140dec624: mov rbx, rax
    rbx = v3502;

    // 0x140dec62e: sub rdi, rcx
    rdi = v3910;

    // 0x140dec63e: add rcx, rsi
    rcx = v3852;

    // 0x140dec64e: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x140dec65c: imul ecx, ecx, 0x4c2b9ef7
    rcx = t1;

    // 0x140dec662: movzx ecx, cx
    rcx = t2;

    // 0x140dec66f: mov rdi, rcx
    rdi = v3991;

    // 0x140dec672: mov r9, rcx
    r9 = v3991;

    // 0x140dec675: xor rdi, rax
    rdi = t3;

    // 0x140dec678: imul rdi, rax
    rdi = t4;

    // 0x140dec67c: mov rcx, rdi
    rcx = v4006;

    // 0x140dec67f: shr rcx, 0x3c
    rcx = t5;

    // 0x140dec683: mov r10, rdi
    r10 = v4006;

    // 0x140dec686: shr r10, 0x20
    r10 = t6;

    // 0x140dec68a: shr r10, cl
    r10 = t7;

    // 0x140dec68d: imul rdx, r11
    rdx = v3945;

    // 0x140dec69b: xor r10, rdi
    r10 = t8;

    // 0x140dec69e: imul r10, rax
    r10 = t9;

    // 0x140dec6ac: mov rsi, r9
    rsi = v3997;

    // 0x140dec6af: xor rsi, rdx
    rsi = t10;

    // 0x140dec6b2: imul rsi, rdx
    rsi = t11;

    // 0x140dec6b6: mov rcx, rsi
    rcx = v4080;

    // 0x140dec6b9: shr rcx, 0x3c
    rcx = t12;

    // 0x140dec6bd: mov rax, rsi
    rax = v4080;

    // 0x140dec6c0: shr rax, 0x20
    rax = t13;

    // 0x140dec6c4: shr rax, cl
    rax = t14;

    // 0x140dec6c7: xor rax, rsi
    rax = t15;

    // 0x140dec6ca: imul rax, rdx
    rax = t16;

    // 0x140dec6ce: mov rsi, rax
    rsi = v4116;

    // 0x140dec6d1: mov r8, qword ptr [rbp - 0x178]
    r8 = v3361;

    // 0x140dec6d8: mov rax, qword ptr [rbp - 0x90]
    rax = v3409;

    // 0x140dec6ee: imul r12, r11
    r12 = v3467;

    // 0x140dec720: mov rax, qword ptr [rbp - 0x40]
    rax = v3378;

    // 0x140dec724: sub rax, r13
    rax = v4215;

    // 0x140dec72e: add r13, r12
    r13 = v4225;

    // 0x140dec735: imul rax, r11
    rax = v4217;

    // 0x140dec752: mov r15, qword ptr [rbp - 0x100]
    r15 = v2832;

    // 0x140dec75c: mov r14, qword ptr [rbp - 0x108]
    r14 = v2805;

    // 0x140dec77a: mov r11, rsi
    r11 = v4120;

    // 0x140dec77d: xor r10, rsi
    r10 = t17;

    // 0x140dec78f: sete sil
    rsi = t18;

    // 0x140dec793: mov ebx, esi
    rbx = t19;

    // 0x140dec7a6: mov rdi, r9
    rdi = v3997;

    // 0x140dec7a9: xor rdi, rsi
    rdi = t20;

    // 0x140dec7ac: imul rdi, rsi
    rdi = t21;

    // 0x140dec7b0: mov rcx, rdi
    rcx = v4371;

    // 0x140dec7b3: shr rcx, 0x3c
    rcx = t22;

    // 0x140dec7b7: mov r8, rdi
    r8 = v4371;

    // 0x140dec7ba: shr r8, 0x20
    r8 = t23;

    // 0x140dec7be: shr r8, cl
    r8 = t24;

    // 0x140dec7c1: xor r8, rdi
    r8 = t25;

    // 0x140dec7c4: imul r8, rsi
    r8 = t26;

    // 0x140dec7c8: xor r8, r11
    r8 = t27;

    // 0x140dec7e1: sete sil
    rsi = t28;

    // 0x140dec7e5: and ebx, esi
    rbx = t29;

    // 0x140dec7f7: mov rdi, r9
    rdi = v3997;

    // 0x140dec7fa: xor rdi, rsi
    rdi = t30;

    // 0x140dec7fd: imul rdi, rsi
    rdi = t31;

    // 0x140dec801: mov rcx, rdi
    rcx = v4474;

    // 0x140dec804: shr rcx, 0x3c
    rcx = t32;

    // 0x140dec808: mov r8, rdi
    r8 = v4474;

    // 0x140dec80b: shr r8, 0x20
    r8 = t33;

    // 0x140dec80f: shr r8, cl
    r8 = t34;

    // 0x140dec812: xor r8, rdi
    r8 = t35;

    // 0x140dec815: imul r8, rsi
    r8 = t36;

    // 0x140dec819: xor r8, r11
    r8 = t37;

    // 0x140dec82e: sete cl
    rcx = t38;

    // 0x140dec837: mov esi, ebx
    rsi = t29;

    // 0x140dec839: and esi, ecx
    rsi = t39;

    // 0x140dec846: imul rcx, rsi
    rcx = t40;

    // 0x140dec867: sub rdx, rcx
    rdx = t41;

    // 0x140dec86d: add rax, rcx
    rax = t42;

    // 0x140dec870: mov cl, byte ptr [rbp - 0x28]
    rcx = t43;

    // 0x140dec873: or cl, dil
    rcx = t43;

    // 0x140dec87a: imul rdx, r9
    rdx = v4603;

    // 0x140dec87e: add rax, rdx
    rax = t44;

    // 0x140dec885: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x140dec8a5: mov rax, rsi
    rax = v4663;

    // 0x140dec8c0: add rdx, rcx
    rdx = v4687;

    // 0x140dec8d6: add r11, rdx
    r11 = v4702;

    // 0x140dec8d9: mov r10, r11
    r10 = v4727;

    // 0x140dec8ed: or rax, rdx
    rax = v4744;

    // 0x140dec8f0: mov rcx, r13
    rcx = v4746;

    // 0x140dec8f3: sub r13, rax
    r13 = v4746;

    // 0x140dec900: mov rsi, rdx
    rsi = v4744;

    // 0x140dec916: mov rax, rdx
    rax = v4785;

    // 0x140dec920: or rdx, r10
    rdx = v4737;

    // 0x140dec938: mov rcx, rdi
    rcx = v4801;

    // 0x140dec93b: add rcx, r15
    rcx = v4825;

    // 0x140dec93e: mov rsi, rcx
    rsi = v4853;

    // 0x140dec941: sub rcx, rdx
    rcx = v4853;

    // 0x140dec944: sub rcx, rbx
    rcx = v4863;

    // 0x140dec947: mov rdi, rcx
    rdi = v4871;

    // 0x140dec94a: mov r14, rcx
    r14 = v4871;

    // 0x140dec951: or rcx, r13
    rcx = v4827;

    // 0x140dec985: add r10, r15
    r10 = v4825;

    // 0x140dec9a0: mov rcx, r12
    rcx = v4661;

    // 0x140dec9a3: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x140dec9ae: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140dec9b7: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140dec9c3: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x140dec9c8: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x140dec9cf: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x140dec9dd: mov rsi, qword ptr [rcx + 0xf0]
    rsi = v2406;

    // 0x140dec9f9: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2057;

    // 0x140deca15: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3311;

    // 0x140deca19: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4126;

    // 0x140deca20: mov r15, qword ptr [rbp - 0x10]
    r15 = v4177;

    // 0x140deca28: add rdx, rbx
    rdx = v4849;

    // 0x140deca59: or rax, r11
    rax = v5240;

    // 0x140deca6d: mov r10, qword ptr [rbp - 0x100]
    r10 = v2832;

    // 0x140deca84: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4289;

    // 0x140deca8f: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4545;

    // 0x140deca96: imul rcx, r15
    rcx = t45;

    // 0x140deca9a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3767;

    // 0x140decaa1: sub rax, rcx
    rax = t46;

    // 0x140decaa4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2805;

    // 0x140decaae: add r8, rcx
    r8 = t47;

    // 0x140decab1: imul rax, r9
    rax = v5306;

    // 0x140decab5: add r8, rax
    r8 = t48;

    // 0x140decada: imul rcx, r15
    rcx = t49;

    // 0x140decae1: sub rax, rcx
    rax = t50;

    // 0x140decae7: add r8, rcx
    r8 = t51;

    // 0x140decaea: imul rax, r9
    rax = v5388;

    // 0x140decaee: add r8, rax
    r8 = t52;

    // 0x140decb13: imul rcx, r15
    rcx = t53;

    // 0x140decb1a: sub rax, rcx
    rax = t54;

    // 0x140decb20: add r8, rcx
    r8 = t55;

    // 0x140decb23: imul rax, r9
    rax = v5468;

    // 0x140decb27: add r8, rax
    r8 = t56;

    // 0x140decb4c: imul rcx, r15
    rcx = t57;

    // 0x140decb53: sub rax, rcx
    rax = t58;

    // 0x140decb59: add r8, rcx
    r8 = t59;

    // 0x140decb5c: imul rax, r9
    rax = v5548;

    // 0x140decb60: add r8, rax
    r8 = t60;

    // 0x140decb88: imul rcx, r15
    rcx = t61;

    // 0x140decb8f: sub rax, rcx
    rax = t62;

    // 0x140decb95: add r8, rcx
    r8 = t63;

    // 0x140decb98: imul rax, r9
    rax = v5628;

    // 0x140decb9c: add r8, rax
    r8 = t64;

    // 0x140decbc4: imul rcx, r15
    rcx = t65;

    // 0x140decbcb: sub rax, rcx
    rax = t66;

    // 0x140decbd1: add r8, rcx
    r8 = t67;

    // 0x140decbd4: imul rax, r9
    rax = v5708;

    // 0x140decbd8: add r8, rax
    r8 = t68;

    // 0x140decc00: imul rcx, r15
    rcx = t69;

    // 0x140decc07: sub rax, rcx
    rax = t70;

    // 0x140decc0d: add r8, rcx
    r8 = t71;

    // 0x140decc10: imul rax, r9
    rax = v5788;

    // 0x140decc14: add r8, rax
    r8 = t72;

    // 0x140decc3c: imul rcx, r15
    rcx = t73;

    // 0x140decc43: sub rax, rcx
    rax = t74;

    // 0x140decc49: add r8, rcx
    r8 = t75;

    // 0x140decc4c: imul rax, r9
    rax = v5868;

    // 0x140decc50: add r8, rax
    r8 = t76;

    // 0x140decc78: imul rcx, r15
    rcx = t77;

    // 0x140decc7f: sub rax, rcx
    rax = t78;

    // 0x140decc85: add r8, rcx
    r8 = t79;

    // 0x140decc88: imul rax, r9
    rax = v5948;

    // 0x140decc8c: add r8, rax
    r8 = t80;

    // 0x140deccb4: imul rcx, r15
    rcx = t81;

    // 0x140deccbb: sub rax, rcx
    rax = t82;

    // 0x140deccc1: add r8, rcx
    r8 = t83;

    // 0x140deccc4: imul rax, r9
    rax = v6028;

    // 0x140deccc8: add r8, rax
    r8 = t84;

    // 0x140deccf0: imul rcx, r15
    rcx = t85;

    // 0x140deccf7: sub rax, rcx
    rax = t86;

    // 0x140deccfd: add r8, rcx
    r8 = t87;

    // 0x140decd00: imul rax, r9
    rax = v6108;

    // 0x140decd04: add r8, rax
    r8 = t88;

    // 0x140decd2c: imul rcx, r15
    rcx = t89;

    // 0x140decd33: sub rax, rcx
    rax = t90;

    // 0x140decd39: add r8, rcx
    r8 = t91;

    // 0x140decd3c: imul rax, r9
    rax = v6188;

    // 0x140decd40: add r8, rax
    r8 = t92;

    // 0x140decd68: imul rcx, r15
    rcx = t93;

    // 0x140decd6f: sub rax, rcx
    rax = t94;

    // 0x140decd75: add r8, rcx
    r8 = t95;

    // 0x140decd78: imul rax, r9
    rax = v6268;

    // 0x140decd7c: add r8, rax
    r8 = t96;

    // 0x140decda0: mov rcx, rbx
    rcx = v5286;

    // 0x140decda9: imul rcx, r15
    rcx = t97;

    // 0x140decdad: sub rax, rcx
    rax = t98;

    // 0x140decdb0: imul rax, r9
    rax = v6356;

    // 0x140decdb7: add r8, rcx
    r8 = t99;

    // 0x140decdba: add r8, rax
    r8 = t100;

    // 0x140decdce: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2881;

    // 0x140decddc: mov rcx, rsi
    rcx = v6414;

    // 0x140decde3: mov rdx, rsi
    rdx = v6414;

    // 0x140dece12: mov r11, rdi
    r11 = v5069;

    // 0x140dece15: xor rdi, rsi
    rdi = t101;

    // 0x140dece18: imul rdi, rsi
    rdi = t102;

    // 0x140dece1c: mov rcx, rdi
    rcx = v6482;

    // 0x140dece1f: shr rcx, 0x3c
    rcx = t103;

    // 0x140dece23: mov rdx, rdi
    rdx = v6482;

    // 0x140dece26: shr rdx, 0x20
    rdx = t104;

    // 0x140dece2a: shr rdx, cl
    rdx = t105;

    // 0x140dece37: mov r9, r11
    r9 = v6473;

    // 0x140dece3a: mov r13, r11
    r13 = v6473;

    // 0x140dece3d: xor r9, r8
    r9 = t106;

    // 0x140dece40: imul r9, r8
    r9 = t107;

    // 0x140dece44: mov rcx, r9
    rcx = v6524;

    // 0x140dece47: shr rcx, 0x3c
    rcx = t108;

    // 0x140dece4b: mov r14, r9
    r14 = v6524;

    // 0x140dece4e: shr r14, 0x20
    r14 = t109;

    // 0x140dece52: shr r14, cl
    r14 = t110;

    // 0x140dece55: xor rdx, rdi
    rdx = t111;

    // 0x140dece58: imul rdx, rsi
    rdx = t112;

    // 0x140dece5c: xor r14, r9
    r14 = t113;

    // 0x140dece5f: imul r14, r8
    r14 = t114;

    // 0x140dece63: xor r14, rdx
    r14 = t115;

    // 0x140dece70: xor rsi, r14
    rsi = t116;

    // 0x140dece7d: mov r8, r11
    r8 = v6473;

    // 0x140dece80: xor r8, rdi
    r8 = t117;

    // 0x140dece83: imul r8, rdi
    r8 = t118;

    // 0x140dece87: mov rcx, r8
    rcx = v6602;

    // 0x140dece8a: shr rcx, 0x3c
    rcx = t119;

    // 0x140dece8e: mov r9, r8
    r9 = v6602;

    // 0x140dece91: shr r9, 0x20
    r9 = t120;

    // 0x140dece95: shr r9, cl
    r9 = t121;

    // 0x140dece98: xor r9, r8
    r9 = t122;

    // 0x140dece9b: imul r9, rdi
    r9 = t123;

    // 0x140dece9f: xor r9, rdx
    r9 = t124;

    // 0x140deceac: xor rcx, r9
    rcx = t125;

    // 0x140deceaf: mov rbx, rcx
    rbx = v6651;

    // 0x140decebc: mov r8, r11
    r8 = v6473;

    // 0x140decebf: xor r8, rdi
    r8 = t126;

    // 0x140decec2: imul r8, rdi
    r8 = t127;

    // 0x140decec6: mov rcx, r8
    rcx = v6671;

    // 0x140decec9: shr rcx, 0x3c
    rcx = t128;

    // 0x140dececd: mov r9, r8
    r9 = v6671;

    // 0x140deced0: shr r9, 0x20
    r9 = t129;

    // 0x140deced4: shr r9, cl
    r9 = t130;

    // 0x140deced7: or rbx, rsi
    rbx = t131;

    // 0x140decee1: xor r9, r8
    r9 = t132;

    // 0x140decee4: imul r9, rdi
    r9 = t133;

    // 0x140decee8: xor r9, rdx
    r9 = t134;

    // 0x140decef7: xor rcx, r9
    rcx = t135;

    // 0x140decefa: sete dl
    rdx = t136;

    // 0x140decf04: or rcx, rbx
    rcx = t137;

    // 0x140decf0c: setne cl
    rcx = t138;

    // 0x140decf15: mov rbx, rcx
    rbx = v6776;

    // 0x140decf29: mov rdi, r12
    rdi = v5067;

    // 0x140decf2c: xor rdi, rsi
    rdi = t139;

    // 0x140decf2f: imul rdi, rsi
    rdi = t140;

    // 0x140decf33: mov rcx, rdi
    rcx = v6807;

    // 0x140decf36: shr rcx, 0x3c
    rcx = t141;

    // 0x140decf3a: mov rdx, rdi
    rdx = v6807;

    // 0x140decf3d: shr rdx, 0x20
    rdx = t142;

    // 0x140decf41: shr rdx, cl
    rdx = t143;

    // 0x140decf4e: mov r9, r12
    r9 = v5067;

    // 0x140decf51: xor r9, r8
    r9 = t144;

    // 0x140decf54: imul r9, r8
    r9 = t145;

    // 0x140decf58: mov rcx, r9
    rcx = v6847;

    // 0x140decf5b: shr rcx, 0x3c
    rcx = t146;

    // 0x140decf5f: mov r14, r9
    r14 = v6847;

    // 0x140decf62: shr r14, 0x20
    r14 = t147;

    // 0x140decf66: shr r14, cl
    r14 = t148;

    // 0x140decf69: xor rdx, rdi
    rdx = t149;

    // 0x140decf6c: imul rdx, rsi
    rdx = t150;

    // 0x140decf70: xor r14, r9
    r14 = t151;

    // 0x140decf73: imul r14, r8
    r14 = t152;

    // 0x140decf77: xor r14, rdx
    r14 = t153;

    // 0x140decf84: xor rsi, r14
    rsi = t154;

    // 0x140decf91: mov r8, r12
    r8 = v5067;

    // 0x140decf94: xor r8, rdi
    r8 = t155;

    // 0x140decf97: imul r8, rdi
    r8 = t156;

    // 0x140decf9b: mov rcx, r8
    rcx = v6925;

    // 0x140decf9e: shr rcx, 0x3c
    rcx = t157;

    // 0x140decfa2: mov r9, r8
    r9 = v6925;

    // 0x140decfa5: shr r9, 0x20
    r9 = t158;

    // 0x140decfa9: shr r9, cl
    r9 = t159;

    // 0x140decfac: xor r9, r8
    r9 = t160;

    // 0x140decfaf: imul r9, rdi
    r9 = t161;

    // 0x140decfb3: xor r9, rdx
    r9 = t162;

    // 0x140decfc0: xor rdi, r9
    rdi = t163;

    // 0x140decfcd: mov r9, r12
    r9 = v5067;

    // 0x140decfd0: xor r9, r8
    r9 = t164;

    // 0x140decfd3: imul r9, r8
    r9 = t165;

    // 0x140decfd7: mov rcx, r9
    rcx = v6992;

    // 0x140decfda: shr rcx, 0x3c
    rcx = t166;

    // 0x140decfde: mov r14, r9
    r14 = v6992;

    // 0x140decfe1: shr r14, 0x20
    r14 = t167;

    // 0x140decfe5: shr r14, cl
    r14 = t168;

    // 0x140decfe8: or rdi, rsi
    rdi = t169;

    // 0x140decfeb: xor r14, r9
    r14 = t170;

    // 0x140decfee: imul r14, r8
    r14 = t171;

    // 0x140decff2: xor r14, rdx
    r14 = t172;

    // 0x140decfff: xor rcx, r14
    rcx = t173;

    // 0x140ded006: mov r9, r10
    r9 = v5267;

    // 0x140ded00c: mov r10, qword ptr [rbp - 0x38]
    r10 = v3268;

    // 0x140ded024: sub rsi, rax
    rsi = v7083;

    // 0x140ded027: imul rsi, r8
    rsi = v7085;

    // 0x140ded02b: or rcx, rdi
    rcx = t174;

    // 0x140ded033: sete cl
    rcx = t175;

    // 0x140ded036: and ecx, r10d
    rcx = t176;

    // 0x140ded039: mov r11, rcx
    r11 = v7109;

    // 0x140ded04d: mov r10, r12
    r10 = v5067;

    // 0x140ded050: xor r10, rdi
    r10 = t177;

    // 0x140ded053: imul r10, rdi
    r10 = t178;

    // 0x140ded057: mov rcx, r10
    rcx = v7140;

    // 0x140ded05a: shr rcx, 0x3c
    rcx = t179;

    // 0x140ded05e: mov r8, r10
    r8 = v7140;

    // 0x140ded061: shr r8, 0x20
    r8 = t180;

    // 0x140ded065: shr r8, cl
    r8 = t181;

    // 0x140ded068: xor r8, r10
    r8 = t182;

    // 0x140ded06b: imul r8, rdi
    r8 = t183;

    // 0x140ded06f: xor r8, rdx
    r8 = t184;

    // 0x140ded072: add rsi, rax
    rsi = v7093;

    // 0x140ded075: sub r8, rsi
    r8 = t185;

    // 0x140ded082: add r10, r8
    r10 = t186;

    // 0x140ded085: imul r10, r11
    r10 = t187;

    // 0x140ded089: add r10, rsi
    r10 = t188;

    // 0x140ded096: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3997;

    // 0x140ded09d: xor rdx, rax
    rdx = t189;

    // 0x140ded0a0: imul rdx, rax
    rdx = t190;

    // 0x140ded0a4: mov rcx, rdx
    rcx = v7236;

    // 0x140ded0a7: shr rcx, 0x3c
    rcx = t191;

    // 0x140ded0ab: mov rsi, rdx
    rsi = v7236;

    // 0x140ded0ae: shr rsi, 0x20
    rsi = t192;

    // 0x140ded0b2: shr rsi, cl
    rsi = t193;

    // 0x140ded0b5: xor rsi, rdx
    rsi = t194;

    // 0x140ded0b8: imul rsi, rax
    rsi = t195;

    // 0x140ded0bc: xor rsi, qword ptr [rbp - 0xd0]
    rsi = t196;

    // 0x140ded0c3: mov rdx, rsi
    rdx = v7276;

    // 0x140ded0d0: mov r8, r9
    r8 = v7059;

    // 0x140ded0d3: mov r11, qword ptr [rbp - 0x178]
    r11 = v3361;

    // 0x140ded0e7: sub r12, r10
    r12 = t197;

    // 0x140ded0f8: sub rdx, r10
    rdx = t198;

    // 0x140ded0fb: sub rdx, r12
    rdx = v7336;

    // 0x140ded108: mov r9, r13
    r9 = v6515;

    // 0x140ded10b: xor r9, rsi
    r9 = t199;

    // 0x140ded10e: imul r9, rsi
    r9 = t200;

    // 0x140ded112: mov rcx, r9
    rcx = v7363;

    // 0x140ded115: shr rcx, 0x3c
    rcx = t201;

    // 0x140ded119: mov rdi, r9
    rdi = v7363;

    // 0x140ded11c: shr rdi, 0x20
    rdi = t202;

    // 0x140ded120: shr rdi, cl
    rdi = t203;

    // 0x140ded12d: add rbx, rdx
    rbx = t204;

    // 0x140ded130: xor rdi, r9
    rdi = t205;

    // 0x140ded133: imul rdi, rsi
    rdi = t206;

    // 0x140ded141: mov rsi, r13
    rsi = v6515;

    // 0x140ded144: xor rsi, rdx
    rsi = t207;

    // 0x140ded147: imul rsi, rdx
    rsi = t208;

    // 0x140ded14b: mov rcx, rsi
    rcx = v7424;

    // 0x140ded14e: shr rcx, 0x3c
    rcx = t209;

    // 0x140ded152: mov r9, rsi
    r9 = v7424;

    // 0x140ded155: shr r9, 0x20
    r9 = t210;

    // 0x140ded159: shr r9, cl
    r9 = t211;

    // 0x140ded15c: xor r9, rsi
    r9 = t212;

    // 0x140ded15f: imul r9, rdx
    r9 = t213;

    // 0x140ded163: mov rax, r15
    rax = v5290;

    // 0x140ded181: add rdx, r10
    rdx = v7217;

    // 0x140ded18e: sub r8, rdx
    r8 = t214;

    // 0x140ded19f: xor r9, rdi
    r9 = t215;

    // 0x140ded1c7: mov rax, r13
    rax = v6515;

    // 0x140ded1ca: xor rax, r9
    rax = t216;

    // 0x140ded1cd: imul rax, r9
    rax = t217;

    // 0x140ded1d1: mov rcx, rax
    rcx = v7577;

    // 0x140ded1d4: shr rcx, 0x3c
    rcx = t218;

    // 0x140ded1d8: mov r14, rax
    r14 = v7577;

    // 0x140ded1db: shr r14, 0x20
    r14 = t219;

    // 0x140ded1df: shr r14, cl
    r14 = t220;

    // 0x140ded1e2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3565;

    // 0x140ded1e6: mov r11, qword ptr [rbp - 0x88]
    r11 = v4196;

    // 0x140ded1f8: mov r11, qword ptr [rbp - 0x48]
    r11 = v4227;

    // 0x140ded1fc: mov r15, qword ptr [rbp - 0x40]
    r15 = v4246;

    // 0x140ded204: xor r14, rax
    r14 = t221;

    // 0x140ded207: imul r14, r9
    r14 = t222;

    // 0x140ded20b: xor r14, rdi
    r14 = t223;

    // 0x140ded21b: sete r11b
    r11 = t224;

    // 0x140ded22d: mov r9, r13
    r9 = v6515;

    // 0x140ded230: xor r9, rax
    r9 = t225;

    // 0x140ded233: imul r9, rax
    r9 = t226;

    // 0x140ded237: mov rcx, r9
    rcx = v7683;

    // 0x140ded23a: shr rcx, 0x3c
    rcx = t227;

    // 0x140ded23e: mov r14, r9
    r14 = v7683;

    // 0x140ded241: shr r14, 0x20
    r14 = t228;

    // 0x140ded245: shr r14, cl
    r14 = t229;

    // 0x140ded248: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3812;

    // 0x140ded24f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4039;

    // 0x140ded256: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4261;

    // 0x140ded261: xor r14, r9
    r14 = t230;

    // 0x140ded264: imul r14, rax
    r14 = t231;

    // 0x140ded268: xor r14, rdi
    r14 = t232;

    // 0x140ded295: mov r9, qword ptr [rbp - 0x28]
    r9 = v4642;

    // 0x140ded2a8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5336;

    // 0x140ded2c1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5416;

    // 0x140ded2d6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5496;

    // 0x140ded2ea: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5576;

    // 0x140ded302: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5656;

    // 0x140ded31a: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5736;

    // 0x140ded332: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5816;

    // 0x140ded34a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5896;

    // 0x140ded361: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5976;

    // 0x140ded379: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6056;

    // 0x140ded394: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6136;

    // 0x140ded3ac: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6216;

    // 0x140ded3c6: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6296;

    // 0x140ded3e1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6384;

    // 0x140ded3f4: sete r15b
    r15 = t233;

    // 0x140ded409: mov rax, qword ptr [rbp - 0x118]
    rax = v6515;

    // 0x140ded410: xor rax, rsi
    rax = t234;

    // 0x140ded413: imul rax, rsi
    rax = t235;

    // 0x140ded417: mov rcx, rax
    rcx = v7987;

    // 0x140ded41a: shr rcx, 0x3c
    rcx = t236;

    // 0x140ded41e: mov r9, rax
    r9 = v7987;

    // 0x140ded421: shr r9, 0x20
    r9 = t237;

    // 0x140ded425: shr r9, cl
    r9 = t238;

    // 0x140ded428: xor r9, rax
    r9 = t239;

    // 0x140ded42b: imul r9, rsi
    r9 = t240;

    // 0x140ded42f: xor r9, rdi
    r9 = t241;

    // 0x140ded439: mov rax, r9
    rax = v8027;

    // 0x140ded43c: sub rax, r10
    rax = t242;

    // 0x140ded43f: sub rax, r12
    rax = v8047;

    // 0x140ded442: sub rax, rbx
    rax = v8055;

    // 0x140ded445: sub rax, r8
    rax = v8063;

    // 0x140ded452: add rcx, rax
    rcx = t243;

    // 0x140ded455: add rdx, qword ptr [rbp - 0x1c8]
    rdx = t244;

    // 0x140ded45c: add rdx, r8
    rdx = v8089;

    // 0x140ded469: add rsi, rdx
    rsi = t245;

    // 0x140ded46c: and r11b, byte ptr [rbp - 0xf0]
    r11 = t246;

    // 0x140ded473: and r11b, r15b
    r11 = t247;

    // 0x140ded476: movzx eax, r11b
    rax = t248;

    // 0x140ded48b: add rsi, rcx
    rsi = v8107;

    // 0x140ded4a6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5041;

    // 0x140ded4aa: sub rax, rdx
    rax = t249;

    // 0x140ded4b7: add rcx, rax
    rcx = t250;

    // 0x140ded4c2: add rdx, rcx
    rdx = v8183;

    // 0x140ded4c5: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7610;

    // 0x140ded4cc: sub rax, rdx
    rax = t251;

    // 0x140ded4cf: imul rax, qword ptr [rbp - 0xd8]
    rax = v8217;

    // 0x140ded4d7: add rcx, rax
    rcx = v8225;

    // 0x140ded4da: add rax, rdx
    rax = t252;

    // 0x140ded4dd: neg rcx
    rcx = t253;

    // 0x140ded4e7: imul rcx, qword ptr [rbp - 0x90]
    rcx = t254;

    // 0x140ded4f6: add rax, rcx
    rax = t255;

    // 0x140ded5d5: mov r15, rax
    r15 = v8612;

    // 0x140ded66e: mov rsi, r11
    rsi = v8861;

    // 0x140ded671: xor rsi, rdx
    rsi = v8863;

    // 0x140ded678: mov rcx, rsi
    rcx = v8874;

    // 0x140ded67f: mov rbx, rsi
    rbx = v8874;

    // 0x140ded69a: mov r12, r11
    r12 = v8861;

    // 0x140ded69d: xor r12, rdx
    r12 = v8914;

    // 0x140ded6a4: mov rcx, r12
    rcx = v8925;

    // 0x140ded6ab: mov rsi, r12
    rsi = v8925;

    // 0x140ded6c9: mov r13, r11
    r13 = v8861;

    // 0x140ded6cc: xor r13, r12
    r13 = v8972;

    // 0x140ded6d3: mov rcx, r13
    rcx = v8983;

    // 0x140ded6da: mov rdx, r13
    rdx = v8983;

    // 0x140ded705: xor r11, rsi
    r11 = v9039;

    // 0x140ded70c: mov rcx, r11
    rcx = v9048;

    // 0x140ded713: mov r12, r11
    r12 = v9048;

    // 0x140ded72a: or rcx, rax
    rcx = v9014;

    // 0x140ded766: or rax, rcx
    rax = v9086;

    // 0x140ded7fd: mov r8, qword ptr [rbp - 0x110]
    r8 = v8612;

    // 0x140ded82c: mov rsi, r8
    rsi = v9396;

    // 0x140ded872: mov rdi, rdx
    rdi = v9580;

    // 0x140ded875: xor rdi, rsi
    rdi = v9582;

    // 0x140ded87c: mov rcx, rdi
    rcx = v9593;

    // 0x140ded883: mov r8, rdi
    r8 = v9593;

    // 0x140ded8a4: mov r9, rdx
    r9 = v9580;

    // 0x140ded8a7: xor r9, rdi
    r9 = v9640;

    // 0x140ded8ae: mov rcx, r9
    rcx = v9651;

    // 0x140ded8b5: mov rsi, r9
    rsi = v9651;

    // 0x140ded8e0: mov r9, rdx
    r9 = v9580;

    // 0x140ded8e3: xor r9, r8
    r9 = v9707;

    // 0x140ded8ea: mov rcx, r9
    rcx = v9718;

    // 0x140ded8f1: mov r10, r9
    r10 = v9718;

    // 0x140ded91c: xor rdx, r9
    rdx = v9774;

    // 0x140ded923: mov rcx, rdx
    rcx = v9783;

    // 0x140ded92a: mov r10, rdx
    r10 = v9783;

    // 0x140ded934: or r8, rdi
    r8 = v9700;

    // 0x140ded96f: or rcx, r8
    rcx = v9812;

    // 0x140ded9c6: mov r15, rsi
    r15 = v10015;

    // 0x140deda90: mov r9, rsi
    r9 = v10346;

    // 0x140deda93: xor r9, rdi
    r9 = v10348;

    // 0x140deda9a: mov rcx, r9
    rcx = v10359;

    // 0x140dedaa1: mov r8, r9
    r8 = v10359;

    // 0x140dedac2: mov r9, rsi
    r9 = v10346;

    // 0x140dedac5: xor r9, rdi
    r9 = v10406;

    // 0x140dedacc: mov rcx, r9
    rcx = v10417;

    // 0x140dedad3: mov r10, r9
    r10 = v10417;

    // 0x140dedafe: mov r10, rsi
    r10 = v10346;

    // 0x140dedb01: xor r10, r9
    r10 = v10473;

    // 0x140dedb08: mov rcx, r10
    rcx = v10484;

    // 0x140dedb0f: mov r14, r10
    r14 = v10484;

    // 0x140dedb3a: xor rsi, r10
    rsi = v10540;

    // 0x140dedb41: mov rcx, rsi
    rcx = v10549;

    // 0x140dedb48: mov r14, rsi
    r14 = v10549;

    // 0x140dedb52: or r9, rdi
    r9 = v10466;

    // 0x140dedb8f: or rcx, r9
    rcx = v10578;

    // 0x140dedc25: mov rax, qword ptr [rbp - 0xb8]
    rax = v10015;

    // 0x140dedca7: mov rsi, r8
    rsi = v11108;

    // 0x140dedcaa: xor rsi, rdx
    rsi = v11110;

    // 0x140dedcb1: mov rcx, rsi
    rcx = v11121;

    // 0x140dedcb8: mov rdi, rsi
    rdi = v11121;

    // 0x140dedcd7: mov r10, r8
    r10 = v11108;

    // 0x140dedcda: xor r10, rsi
    r10 = v11168;

    // 0x140dedce1: mov rcx, r10
    rcx = v11179;

    // 0x140dedce8: mov rdx, r10
    rdx = v11179;

    // 0x140dedd13: mov r10, r8
    r10 = v11108;

    // 0x140dedd16: xor r10, rdi
    r10 = v11235;

    // 0x140dedd1d: mov rcx, r10
    rcx = v11246;

    // 0x140dedd24: mov rbx, r10
    rbx = v11246;

    // 0x140dedd4f: xor r8, r10
    r8 = v11302;

    // 0x140dedd56: mov rcx, r8
    rcx = v11311;

    // 0x140dedd5d: mov rbx, r8
    rbx = v11311;

    // 0x140dedd67: or rdi, rsi
    rdi = v11228;

    // 0x140dedda8: or rcx, rdi
    rcx = v11340;

    // 0x140dede31: mov r12, qword ptr [rbp - 0x98]
    r12 = v10779;

    // 0x140dedebb: mov r9, r8
    r9 = v11881;

    // 0x140dedebe: xor r9, rdx
    r9 = v11883;

    // 0x140dedec5: mov rcx, r9
    rcx = v11894;

    // 0x140dedecc: mov rsi, r9
    rsi = v11894;

    // 0x140dedef2: mov r11, r8
    r11 = v11881;

    // 0x140dedef5: xor r11, r9
    r11 = v11948;

    // 0x140dedefc: mov rcx, r11
    rcx = v11959;

    // 0x140dedf03: mov rdx, r11
    rdx = v11959;

    // 0x140dedf21: mov r14, r8
    r14 = v11881;

    // 0x140dedf24: xor r14, r11
    r14 = v12006;

    // 0x140dedf2b: mov rcx, r14
    rcx = v12017;

    // 0x140dedf32: mov r9, r14
    r9 = v12017;

    // 0x140dedf39: shr r9, cl
    r9 = v12032;

    // 0x140dedf5d: xor r8, rsi
    r8 = v12073;

    // 0x140dedf64: mov rcx, r8
    rcx = v12082;

    // 0x140dedf6b: mov r11, r8
    r11 = v12082;

    // 0x140dedf82: or rcx, r12
    rcx = v12048;

    // 0x140dedfba: or rdx, rcx
    rdx = v12120;

    // 0x140dee04b: mov r10, qword ptr [rbp - 0x60]
    r10 = v11548;

    // 0x140dee079: mov rax, r10
    rax = v12422;

    // 0x140dee0cc: mov rdi, rsi
    rdi = v12640;

    // 0x140dee0cf: xor rdi, rdx
    rdi = v12642;

    // 0x140dee0d6: mov rcx, rdi
    rcx = v12653;

    // 0x140dee0dd: mov r8, rdi
    r8 = v12653;

    // 0x140dee0ff: mov r9, rsi
    r9 = v12640;

    // 0x140dee102: xor r9, rdi
    r9 = v12700;

    // 0x140dee109: mov rcx, r9
    rcx = v12711;

    // 0x140dee110: mov rdx, r9
    rdx = v12711;

    // 0x140dee117: shr rdx, cl
    rdx = v12726;

    // 0x140dee12e: mov r10, rsi
    r10 = v12640;

    // 0x140dee131: xor r10, rdi
    r10 = v12758;

    // 0x140dee138: mov rcx, r10
    rcx = v12769;

    // 0x140dee13f: mov r9, r10
    r9 = v12769;

    // 0x140dee16a: xor rsi, rdi
    rsi = v12825;

    // 0x140dee171: mov rcx, rsi
    rcx = v12834;

    // 0x140dee178: mov r8, rsi
    r8 = v12834;

    // 0x140dee18f: or rcx, rbx
    rcx = v12800;

    // 0x140dee1c6: or rsi, rcx
    rsi = v12872;

    // 0x140dee260: mov r11, qword ptr [rbp - 0x20]
    r11 = v12309;

    // 0x140dee28e: mov r8, r11
    r8 = v13184;

    // 0x140dee2d5: mov r9, rdi
    r9 = v13366;

    // 0x140dee2d8: xor r9, r8
    r9 = v13368;

    // 0x140dee2df: mov rcx, r9
    rcx = v13379;

    // 0x140dee2e6: mov rsi, r9
    rsi = v13379;

    // 0x140dee307: mov r11, rdi
    r11 = v13366;

    // 0x140dee30a: xor r11, r9
    r11 = v13426;

    // 0x140dee311: mov rcx, r11
    rcx = v13437;

    // 0x140dee318: mov r8, r11
    r8 = v13437;

    // 0x140dee336: mov rbx, rdi
    rbx = v13366;

    // 0x140dee339: xor rbx, r11
    rbx = v13484;

    // 0x140dee340: mov rcx, rbx
    rcx = v13495;

    // 0x140dee347: mov r9, rbx
    r9 = v13495;

    // 0x140dee372: xor rdi, rsi
    rdi = v13551;

    // 0x140dee379: mov rcx, rdi
    rcx = v13560;

    // 0x140dee380: mov r11, rdi
    r11 = v13560;

    // 0x140dee397: or rcx, r14
    rcx = v13526;

    // 0x140dee3d3: or rsi, rcx
    rsi = v13598;

    // 0x140dee4e1: mov r9, rsi
    r9 = v14113;

    // 0x140dee4e4: xor r9, r8
    r9 = v14115;

    // 0x140dee4eb: mov rcx, r9
    rcx = v14126;

    // 0x140dee4f2: mov rdi, r9
    rdi = v14126;

    // 0x140dee511: mov r8, rsi
    r8 = v14113;

    // 0x140dee514: xor r8, rdx
    r8 = v14173;

    // 0x140dee51b: mov rcx, r8
    rcx = v14184;

    // 0x140dee522: mov r9, r8
    r9 = v14184;

    // 0x140dee54d: mov r9, rsi
    r9 = v14113;

    // 0x140dee550: xor r9, r8
    r9 = v14240;

    // 0x140dee557: mov rcx, r9
    rcx = v14251;

    // 0x140dee55e: mov r10, r9
    r10 = v14251;

    // 0x140dee589: xor rsi, r9
    rsi = v14307;

    // 0x140dee590: mov rcx, rsi
    rcx = v14316;

    // 0x140dee597: mov r10, rsi
    r10 = v14316;

    // 0x140dee5a1: or r8, rdx
    r8 = v14233;

    // 0x140dee5dd: or rcx, r8
    rcx = v14345;

    // 0x140dee66e: mov r11, qword ptr [rbp - 0x20]
    r11 = v13804;

    // 0x140dee6fb: mov r8, rdi
    r8 = v14884;

    // 0x140dee6fe: xor r8, r9
    r8 = v14886;

    // 0x140dee705: mov rcx, r8
    rcx = v14897;

    // 0x140dee70c: mov rsi, r8
    rsi = v14897;

    // 0x140dee723: mov r11, rdi
    r11 = v14884;

    // 0x140dee726: xor r11, r10
    r11 = v14933;

    // 0x140dee72d: mov rcx, r11
    rcx = v14944;

    // 0x140dee734: mov r8, r11
    r8 = v14944;

    // 0x140dee756: mov r10, rdi
    r10 = v14884;

    // 0x140dee759: xor r10, r9
    r10 = v14995;

    // 0x140dee760: mov rcx, r10
    rcx = v15006;

    // 0x140dee767: mov r11, r10
    r11 = v15006;

    // 0x140dee795: or rsi, rcx
    rsi = v15037;

    // 0x140dee7a2: xor rdi, r9
    rdi = v15078;

    // 0x140dee7a9: mov rcx, rdi
    rcx = v15087;

    // 0x140dee7b0: mov r10, rdi
    r10 = v15087;

    // 0x140dee7ef: or rcx, rsi
    rcx = v15071;

    // 0x140dee8f0: mov r9, rsi
    r9 = v15596;

    // 0x140dee8f3: xor r9, rdx
    r9 = v15598;

    // 0x140dee8fa: mov rcx, r9
    rcx = v15609;

    // 0x140dee901: mov r8, r9
    r8 = v15609;

    // 0x140dee920: mov r9, rsi
    r9 = v15596;

    // 0x140dee923: xor r9, rdi
    r9 = v15656;

    // 0x140dee92a: mov rcx, r9
    rcx = v15667;

    // 0x140dee931: mov rdx, r9
    rdx = v15667;

    // 0x140dee95c: mov r9, rsi
    r9 = v15596;

    // 0x140dee95f: xor r9, r8
    r9 = v15723;

    // 0x140dee966: mov rcx, r9
    rcx = v15734;

    // 0x140dee96d: mov r10, r9
    r10 = v15734;

    // 0x140dee998: xor rsi, r9
    rsi = v15790;

    // 0x140dee99f: mov rcx, rsi
    rcx = v15799;

    // 0x140dee9a6: mov r10, rsi
    r10 = v15799;

    // 0x140dee9b0: or r8, rdi
    r8 = v15716;

    // 0x140dee9f1: or rcx, r8
    rcx = v15828;

    // 0x140deeb01: mov rdi, r8
    rdi = v16352;

    // 0x140deeb04: xor rdi, rsi
    rdi = v16354;

    // 0x140deeb0b: mov rcx, rdi
    rcx = v16365;

    // 0x140deeb12: mov r9, rdi
    r9 = v16365;

    // 0x140deeb30: mov r11, r8
    r11 = v16352;

    // 0x140deeb33: xor r11, rsi
    r11 = v16412;

    // 0x140deeb3a: mov rcx, r11
    rcx = v16423;

    // 0x140deeb41: mov rdi, r11
    rdi = v16423;

    // 0x140deeb5f: mov r14, r8
    r14 = v16352;

    // 0x140deeb62: xor r14, r11
    r14 = v16470;

    // 0x140deeb69: mov rcx, r14
    rcx = v16481;

    // 0x140deeb70: mov rsi, r14
    rsi = v16481;

    // 0x140deeb77: shr rsi, cl
    rsi = v16496;

    // 0x140deeb9b: xor r8, rdi
    r8 = v16537;

    // 0x140deeba2: mov rcx, r8
    rcx = v16546;

    // 0x140deeba9: mov r11, r8
    r11 = v16546;

    // 0x140deebc0: or rcx, r12
    rcx = v16512;

    // 0x140deebfd: or rsi, rcx
    rsi = v16584;

    // 0x140deec48: mov rdi, rcx
    rdi = v16783;

    // 0x140deec5b: mov rbx, rdi
    rbx = v16790;

    // 0x140deeca0: mov r8, qword ptr [rbp - 0x18]
    r8 = v16033;

    // 0x140deed09: mov rdi, rsi
    rdi = v17098;

    // 0x140deed0c: xor rdi, rdx
    rdi = v17100;

    // 0x140deed13: mov rcx, rdi
    rcx = v17111;

    // 0x140deed1a: mov r8, rdi
    r8 = v17111;

    // 0x140deed39: mov r9, rsi
    r9 = v17098;

    // 0x140deed3c: xor r9, rdi
    r9 = v17158;

    // 0x140deed43: mov rcx, r9
    rcx = v17169;

    // 0x140deed4a: mov rdx, r9
    rdx = v17169;

    // 0x140deed75: mov r9, rsi
    r9 = v17098;

    // 0x140deed78: xor r9, r8
    r9 = v17225;

    // 0x140deed7f: mov rcx, r9
    rcx = v17236;

    // 0x140deed86: mov r10, r9
    r10 = v17236;

    // 0x140deedb1: xor rsi, r9
    rsi = v17292;

    // 0x140deedb8: mov rcx, rsi
    rcx = v17301;

    // 0x140deedbf: mov r10, rsi
    r10 = v17301;

    // 0x140deedc9: or r8, rdi
    r8 = v17218;

    // 0x140deee09: or rcx, r8
    rcx = v17330;

    // 0x140deee9c: mov r10, qword ptr [rbp - 0x38]
    r10 = v16790;

    // 0x140deef27: mov rsi, r8
    rsi = v17865;

    // 0x140deef2a: xor rsi, rdx
    rsi = v17867;

    // 0x140deef31: mov rcx, rsi
    rcx = v17878;

    // 0x140deef38: mov r9, rsi
    r9 = v17878;

    // 0x140deef59: mov r10, r8
    r10 = v17865;

    // 0x140deef5c: xor r10, rdx
    r10 = v17932;

    // 0x140deef63: mov rcx, r10
    rcx = v17943;

    // 0x140deef6a: mov rsi, r10
    rsi = v17943;

    // 0x140deef88: mov r12, r8
    r12 = v17865;

    // 0x140deef8b: xor r12, r10
    r12 = v17990;

    // 0x140deef92: mov rcx, r12
    rcx = v18001;

    // 0x140deef99: mov rdx, r12
    rdx = v18001;

    // 0x140deefc4: xor r8, rsi
    r8 = v18057;

    // 0x140deefcb: mov rcx, r8
    rcx = v18066;

    // 0x140deefd2: mov r10, r8
    r10 = v18066;

    // 0x140deefe9: or rcx, r13
    rcx = v18032;

    // 0x140def02a: or rdx, rcx
    rdx = v18104;

    // 0x140def0bf: mov r10, qword ptr [rbp - 0x18]
    r10 = v17534;

    // 0x140def119: mov rdi, rsi
    rdi = v18578;

    // 0x140def11c: xor rdi, rdx
    rdi = v18580;

    // 0x140def123: mov rcx, rdi
    rcx = v18591;

    // 0x140def12a: mov r8, rdi
    r8 = v18591;

    // 0x140def131: shr r8, cl
    r8 = v18606;

    // 0x140def149: mov r10, rsi
    r10 = v18578;

    // 0x140def14c: xor r10, rdx
    r10 = v18638;

    // 0x140def153: mov rcx, r10
    rcx = v18649;

    // 0x140def15a: mov rdi, r10
    rdi = v18649;

    // 0x140def185: mov r10, rsi
    r10 = v18578;

    // 0x140def188: xor r10, r8
    r10 = v18705;

    // 0x140def18f: mov rcx, r10
    rcx = v18716;

    // 0x140def196: mov r11, r10
    r11 = v18716;

    // 0x140def1c1: xor rsi, r10
    rsi = v18772;

    // 0x140def1c8: mov rcx, rsi
    rcx = v18781;

    // 0x140def1cf: mov r11, rsi
    r11 = v18781;

    // 0x140def1d9: or r8, rdx
    r8 = v18698;

    // 0x140def210: or rcx, r8
    rcx = v18810;

    // 0x140def23d: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3997;

    // 0x140def244: mov rdi, r10
    rdi = v18966;

    // 0x140def247: xor rdi, rdx
    rdi = t256;

    // 0x140def24a: imul rdi, rdx
    rdi = t257;

    // 0x140def24e: mov rcx, rdi
    rcx = v18977;

    // 0x140def251: shr rcx, 0x3c
    rcx = t258;

    // 0x140def255: mov rsi, rdi
    rsi = v18977;

    // 0x140def258: shr rsi, 0x20
    rsi = t259;

    // 0x140def25c: shr rsi, cl
    rsi = t260;

    // 0x140def277: xor r10, r8
    r10 = t261;

    // 0x140def27a: imul r10, r8
    r10 = t262;

    // 0x140def27e: mov rcx, r10
    rcx = v19021;

    // 0x140def281: shr rcx, 0x3c
    rcx = t263;

    // 0x140def285: mov r9, r10
    r9 = v19021;

    // 0x140def288: shr r9, 0x20
    r9 = t264;

    // 0x140def28c: shr r9, cl
    r9 = t265;

    // 0x140def28f: xor rsi, rdi
    rsi = t266;

    // 0x140def292: imul rsi, rdx
    rsi = t267;

    // 0x140def296: xor r9, r10
    r9 = t268;

    // 0x140def299: imul r9, r8
    r9 = t269;

    // 0x140def29d: xor r9, rsi
    r9 = t270;

    // 0x140def2aa: xor rcx, r9
    rcx = t271;

    // 0x140def2b7: add rdx, rcx
    rdx = t272;

    // 0x140def2ba: mov r11, qword ptr [rbp - 0x150]
    r11 = v8279;

    // 0x140def2c1: sub rax, r11
    rax = t273;

    // 0x140def2c4: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7319;

    // 0x140def2d4: mov ebx, edx
    rbx = t274;

    // 0x140def2d6: and ebx, edi
    rbx = t275;

    // 0x140def2d8: mov r14, qword ptr [rbp - 0x108]
    r14 = v2805;

    // 0x140def2df: lea ecx, [r14 + rdx]
    rcx = t276;

    // 0x140def2e3: and ecx, edi
    rcx = t277;

    // 0x140def2e5: mov r8, r14
    r8 = v19127;

    // 0x140def2ec: mov r9, rdx
    r9 = v19090;

    // 0x140def2ef: shr r9, 0x1d
    r9 = t278;

    // 0x140def2f3: mov r10d, r9d
    r10 = t279;

    // 0x140def2f6: and r10d, edi
    r10 = t280;

    // 0x140def2fd: seta sil
    rsi = t281;

    // 0x140def301: add r8d, esi
    r8 = t282;

    // 0x140def304: add r9d, r8d
    r9 = t283;

    // 0x140def307: and edi, r9d
    rdi = t284;

    // 0x140def30a: shl r9, 0x1d
    r9 = t285;

    // 0x140def30e: or rcx, r9
    rcx = t286;

    // 0x140def311: mov r9, r14
    r9 = v19127;

    // 0x140def318: shr rdx, 0x3a
    rdx = t287;

    // 0x140def31c: add dl, r9b
    rdx = v19235;

    // 0x140def322: seta bl
    rbx = t288;

    // 0x140def32c: sete dil
    rdi = t289;

    // 0x140def330: and sil, dil
    rsi = t290;

    // 0x140def333: or sil, bl
    rsi = t291;

    // 0x140def336: add sil, dl
    rsi = t292;

    // 0x140def343: and rcx, rdx
    rcx = t293;

    // 0x140def346: movzx edx, sil
    rdx = t294;

    // 0x140def34a: shl rdx, 0x3a
    rdx = t295;

    // 0x140def34e: or rcx, rdx
    rcx = t296;

    // 0x140def35b: imul rdx, rcx
    rdx = t297;

    // 0x140def35f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8245;

    // 0x140def366: sub rcx, qword ptr [rbp - 0x158]
    rcx = t298;

    // 0x140def36d: sub rdx, r11
    rdx = t299;

    // 0x140def370: sub rdx, rax
    rdx = v19334;

    // 0x140def373: sub rcx, rax
    rcx = v19326;

    // 0x140def376: add rax, r11
    rax = v19098;

    // 0x140def379: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7466;

    // 0x140def384: sub rcx, rdx
    rcx = v19350;

    // 0x140def387: add rax, rdx
    rax = v19358;

    // 0x140def38a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8133;

    // 0x140def391: mov r11, qword ptr [rbp - 0x198]
    r11 = v7517;

    // 0x140def398: or rdx, r11
    rdx = v19390;

    // 0x140def3a3: add rax, rcx
    rax = v19380;

    // 0x140def3a6: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2673;

    // 0x140def3ad: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8155;

    // 0x140def3bb: mov rdi, qword ptr [rbp - 0x230]
    rdi = v3700;

    // 0x140def3c2: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v5054;

    // 0x140def3c9: lea rdx, [rdi + r8]
    rdx = t300;

    // 0x140def3cd: mov rax, r14
    rax = v19127;

    // 0x140def3d0: sub rdx, r14
    rdx = t301;

    // 0x140def3d3: or r11, r15
    r11 = v19108;

    // 0x140def3d6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7065;

    // 0x140def3dd: or r11, r13
    r11 = v19471;

    // 0x140def3ea: sete sil
    rsi = t302;

    // 0x140def3ee: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v6752;

    // 0x140def3f5: and r14d, esi
    r14 = t303;

    // 0x140def402: imul rsi, r8
    rsi = t304;

    // 0x140def406: add rsi, rdi
    rsi = t305;

    // 0x140def409: or r14d, dword ptr [rbp - 0x90]
    r14 = t306;

    // 0x140def410: mov rdi, r11
    rdi = v19473;

    // 0x140def413: mov r10, qword ptr [rbp - 0x268]
    r10 = v3006;

    // 0x140def41d: mov r15, qword ptr [rbp - 0x258]
    r15 = v3115;

    // 0x140def427: mov r12, qword ptr [rbp - 0x250]
    r12 = v3219;

    // 0x140def431: or rdi, r14
    rdi = t307;

    // 0x140def434: or rdi, r9
    rdi = v19558;

    // 0x140def437: imul rdx, rdi
    rdx = t308;

    // 0x140def43b: mov r9, rax
    r9 = v19454;

    // 0x140def43e: sub rsi, rax
    rsi = t309;

    // 0x140def441: sub rsi, rdx
    rsi = t310;

    // 0x140def444: add rdx, qword ptr [rbp - 0x240]
    rdx = t311;

    // 0x140def44b: mov rax, qword ptr [rbp - 0xc8]
    rax = v8133;

    // 0x140def456: add rdx, rsi
    rdx = v19594;

    // 0x140def46a: mov rbx, qword ptr [rbp - 0x1f0]
    rbx = v5071;

    // 0x140def471: lea rsi, [rdx + rbx]
    rsi = t312;

    // 0x140def475: mov r8, qword ptr [rbp - 0x270]
    r8 = v2836;

    // 0x140def47c: sub rsi, r8
    rsi = t313;

    // 0x140def47f: imul rsi, rdi
    rsi = t314;

    // 0x140def48d: imul rdi, rbx
    rdi = t315;

    // 0x140def491: add rdi, rdx
    rdi = t316;

    // 0x140def494: sub rdi, r8
    rdi = t317;

    // 0x140def497: sub rdi, rsi
    rdi = t318;

    // 0x140def49a: mov rdx, qword ptr [rbp - 0x260]
    rdx = v2856;

    // 0x140def4a4: add rdx, rsi
    rdx = t319;

    // 0x140def4ab: mov rbx, rax
    rbx = v19602;

    // 0x140def4ae: add rdx, rdi
    rdx = v19695;

    // 0x140def4b8: or r10, r13
    r10 = v19531;

    // 0x140def4c1: or r10, r14
    r10 = t320;

    // 0x140def4c4: mov r8, r10
    r8 = v19749;

    // 0x140def4d1: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v5084;

    // 0x140def4dc: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v7610;

    // 0x140def4e3: sub rsi, r10
    rsi = v19760;

    // 0x140def4ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v7466;

    // 0x140def4f1: mov rdi, rax
    rdi = v19780;

    // 0x140def4f4: or rdi, qword ptr [rbp - 0xd0]
    rdi = v7319;

    // 0x140def4fb: sub rdx, r10
    rdx = v19762;

    // 0x140def4fe: sub rdx, r8
    rdx = v19791;

    // 0x140def509: sub rsi, r8
    rsi = v19768;

    // 0x140def50c: add rdi, rdx
    rdi = v19807;

    // 0x140def50f: sub rsi, rdx
    rsi = v19813;

    // 0x140def517: add rsi, rdi
    rsi = v19821;

    // 0x140def51a: mov r15, rcx
    r15 = v19422;

    // 0x140def52e: mov rdx, qword ptr [rbp - 0x200]
    rdx = v5097;

    // 0x140def53d: add rcx, rdx
    rcx = v19864;

    // 0x140def547: mov rdx, qword ptr [rbp - 0x208]
    rdx = v5110;

    // 0x140def54e: sub rdx, qword ptr [rbp - 0x1c0]
    rdx = t321;

    // 0x140def55f: add rcx, rdx
    rcx = t322;

    // 0x140def562: or r11, qword ptr [rbp - 0x90]
    r11 = t323;

    // 0x140def569: mov r8, rbx
    r8 = v19707;

    // 0x140def56c: mov r13, qword ptr [rbp - 0xe0]
    r13 = v6776;

    // 0x140def573: or r8, r13
    r8 = v19922;

    // 0x140def576: or r8, r11
    r8 = v19913;

    // 0x140def579: or r8, rax
    r8 = v19931;

    // 0x140def57c: imul r8, rcx
    r8 = t324;

    // 0x140def580: add r8, qword ptr [rbp - 0x238]
    r8 = t325;

    // 0x140def591: mov rax, qword ptr [rbp - 0x210]
    rax = v5123;

    // 0x140def5a0: add rsi, rax
    rsi = v19959;

    // 0x140def5ad: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v5247;

    // 0x140def5c2: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4890;

    // 0x140def5d0: mov rdi, rax
    rdi = v19993;

    // 0x140def5d3: mov rcx, rdx
    rcx = v19994;

    // 0x140def5d6: add rcx, r9
    rcx = v19989;

    // 0x140def5d9: add rcx, r10
    rcx = v19981;

    // 0x140def5dc: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3361;

    // 0x140def5e5: mov r14, qword ptr [rbp - 0x100]
    r14 = v2832;

    // 0x140def5ef: mov r9, qword ptr [rbp - 0x220]
    r9 = v4663;

    // 0x140def5f6: sub rdi, r9
    rdi = v19998;

    // 0x140def5f9: mov rbx, qword ptr [rbp - 0x218]
    rbx = v4710;

    // 0x140def600: sbb rcx, rbx
    rcx = v20010;

    // 0x140def612: mov r8, rdi
    r8 = v20066;

    // 0x140def615: add r8, r9
    r8 = v20031;

    // 0x140def618: mov rax, r9
    rax = v20031;

    // 0x140def61b: mov r9, rcx
    r9 = v20062;

    // 0x140def621: mov r10d, dword ptr [rbp - 0x188]
    r10 = t326;

    // 0x140def628: and r10b, dl
    r10 = t327;

    // 0x140def643: add rdx, qword ptr [rbp - 0x228]
    rdx = v4687;

    // 0x140def64e: add rbx, rdx
    rbx = v20118;

    // 0x140def654: mov rdx, rdi
    rdx = v20066;

    // 0x140def65a: sbb r10, rcx
    r10 = v20138;

    // 0x140def65d: sub rax, rdi
    rax = v20113;

    // 0x140def660: sbb rbx, rcx
    rbx = v20130;

    // 0x140def66a: mov rcx, rbx
    rcx = v20171;

    // 0x140def675: add r8, rax
    r8 = v20196;

    // 0x140def67b: mov rdi, rcx
    rdi = v20192;

    // 0x140def67e: mov cl, byte ptr [rbp - 0x55]
    rcx = t328;

    // 0x140def681: and cl, byte ptr [rbp - 0x168]
    rcx = t329;

    // 0x140def687: and cl, byte ptr [rbp - 0xf0]
    rcx = t330;

    // 0x140def68d: movzx ecx, cl
    rcx = t331;

    // 0x140def690: or ecx, r14d
    rcx = t332;

    // 0x140def699: sub rdx, rax
    rdx = v20147;

    // 0x140def69c: sbb r10, rdi
    r10 = v20155;

    // 0x140def6a7: add rdx, r8
    rdx = v20200;

    // 0x140def6bb: mov r12, r15
    r12 = v19849;

    // 0x140def6cb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2805;

    // 0x140def6d2: mov rdi, qword ptr [rbp - 0x248]
    rdi = v3971;

    // 0x140def6d9: sub rcx, rdi
    rcx = t333;

    // 0x140def6dc: add rcx, rax
    rcx = t334;

    // 0x140def6df: mov rax, rcx
    rax = v20338;

    // 0x140def6ec: add rcx, rax
    rcx = t335;

    // 0x140def700: sub rdx, rdi
    rdx = t336;

    // 0x140def703: sub rdx, rcx
    rdx = v20371;

    // 0x140def710: add rax, rdx
    rax = t337;

    // 0x140def713: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7065;

    // 0x140def71a: imul rax, r15
    rax = v20389;

    // 0x140def71e: add rax, rcx
    rax = v20399;

    // 0x140def72b: imul rcx, rdi
    rcx = t338;

    // 0x140def739: imul rdx, rdi
    rdx = t339;

    // 0x140def747: imul rsi, rdi
    rsi = t340;

    // 0x140def74b: add rdi, rax
    rdi = t341;

    // 0x140def74e: mov r8, rax
    r8 = v20403;

    // 0x140def751: neg r8
    r8 = t342;

    // 0x140def754: mov r10, qword ptr [rbp - 0x90]
    r10 = v7109;

    // 0x140def75b: imul r8, r10
    r8 = t343;

    // 0x140def75f: sub rcx, rax
    rcx = t344;

    // 0x140def762: sub rcx, r8
    rcx = t345;

    // 0x140def765: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7319;

    // 0x140def770: lea r9, [r8 + rcx]
    r9 = v20449;

    // 0x140def774: add rdi, r9
    rdi = t346;

    // 0x140def777: sub rdx, rax
    rdx = t347;

    // 0x140def77a: add r9, rax
    r9 = t348;

    // 0x140def77d: sub rsi, rax
    rsi = t349;

    // 0x140def780: sub rdx, r8
    rdx = t350;

    // 0x140def783: sub rsi, r8
    rsi = t351;

    // 0x140def786: sub rdx, rcx
    rdx = v20509;

    // 0x140def789: sub rsi, rcx
    rsi = v20517;

    // 0x140def78c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7466;

    // 0x140def797: add rdi, rdx
    rdi = v20477;

    // 0x140def79a: add r9, rdx
    r9 = v20493;

    // 0x140def79d: sub rsi, rdx
    rsi = v20533;

    // 0x140def7a0: neg r9
    r9 = t352;

    // 0x140def7a3: mov r14, qword ptr [rbp - 0x198]
    r14 = v7517;

    // 0x140def7ae: add rdi, r9
    rdi = v20547;

    // 0x140def7b1: sub rsi, r9
    rsi = v20563;

    // 0x140def7b4: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8133;

    // 0x140def7bf: add rsi, rdi
    rsi = v20585;

    // 0x140def7e2: add rax, rcx
    rax = v20632;

    // 0x140def7e5: add rax, qword ptr [rbp - 0x1e0]
    rax = t353;

    // 0x140def7f0: sub rcx, rax
    rcx = v20628;

    // 0x140def7f3: mov rdx, rcx
    rdx = v20654;

    // 0x140def7f6: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v5028;

    // 0x140def80d: add rcx, qword ptr [rbp - 0x170]
    rcx = v8027;

    // 0x140def818: sub rcx, rsi
    rcx = v20684;

    // 0x140def825: add rdx, rcx
    rdx = t354;

    // 0x140def836: add rcx, rdi
    rcx = v20664;

    // 0x140def839: add rcx, rax
    rcx = v20720;

    // 0x140def83c: add rcx, rsi
    rcx = v20728;

    // 0x140def850: add rax, rdx
    rax = v20746;

    // 0x140def87a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6776;

    // 0x140def89d: add rcx, rdx
    rcx = v20812;

    // 0x140def8a0: imul rcx, r15
    rcx = v20814;

    // 0x140def8b4: imul rsi, r10
    rsi = t355;

    // 0x140def8b8: sub rdx, rsi
    rdx = t356;

    // 0x140def8c5: add rdi, rdx
    rdi = t357;

    // 0x140def8cc: sub rdx, rdi
    rdx = v20848;

    // 0x140def8d9: add r8, rdx
    r8 = t358;

    // 0x140def8e0: sub rdx, r8
    rdx = v20870;

    // 0x140def8ed: add r9, rdx
    r9 = t359;

    // 0x140def8f4: sub rdx, r9
    rdx = v20892;

    // 0x140def901: add r10, rdx
    r10 = t360;

    // 0x140def908: add rax, qword ptr [rbp - 0x278]
    rax = v3872;

    // 0x140def912: add rax, rsi
    rax = t361;

    // 0x140def915: add rax, rdi
    rax = v20952;

    // 0x140def918: add rax, r8
    rax = v20960;

    // 0x140def91b: add rax, r9
    rax = v20968;

    // 0x140def91e: add rax, r10
    rax = v20976;

    // 0x140def92b: add rcx, rax
    rcx = t362;

    // 0x140def92e: add rcx, qword ptr [rbp - 0xf8]
    rcx = t363;

    // 0x140def93c: pop rbp
    rbp = v2057;

    // 0x14040688e: mov rsp, r12
    rsp = v20315;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19414;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19608;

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
    r9 = v19709;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19841;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v19874;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19949;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v19969;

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
    rdx = v20607;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v21092;

    // 0x1401b0888: mov rdi, rcx
    rdi = v21036;

    // 0x1401b0895: mov rdx, rcx
    rdx = v21036;

    // 0x1401b0898: imul rdx, rax
    rdx = t364;

    // 0x1401b089c: mov rbx, rdx
    rbx = v21166;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t365;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v21166;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t366;

    // 0x1401b08aa: shr rbx, cl
    rbx = t367;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t368;

    // 0x1401b08b0: imul rbx, rax
    rbx = t369;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t370;

    // 0x1401b08c1: imul rax, rbx
    rax = t371;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t372;

    // 0x1401b08d2: xor rcx, rax
    rcx = t373;

    // 0x1401b08df: imul rax, rbx
    rax = t374;

    // 0x1401b08ed: xor r8, rax
    r8 = t375;

    // 0x1401b08fa: imul rax, rbx
    rax = t376;

    // 0x1401b0905: sub r9, rax
    r9 = t377;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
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
    *(uint8_t*)0x7fff001fee77 = t385;
    *(uint8_t*)0x7fff001fee76 = t386;
    *(uint8_t*)0x7fff001fee75 = t387;
    *(uint8_t*)0x7fff001fee74 = t388;
    *(uint8_t*)0x7fff001fee73 = t389;
    *(uint8_t*)0x7fff001fee72 = t390;
    *(uint8_t*)0x7fff001fee71 = t391;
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
    *(uint8_t*)0x7fff001fee97 = t392;
    *(uint8_t*)0x7fff001fee96 = t393;
    *(uint8_t*)0x7fff001fee95 = t394;
    *(uint8_t*)0x7fff001fee94 = t395;
    *(uint8_t*)0x7fff001fee93 = t396;
    *(uint8_t*)0x7fff001fee92 = t397;
    *(uint8_t*)0x7fff001fee91 = t398;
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
    *(uint8_t*)0x7fff001feecf = t399;
    *(uint8_t*)0x7fff001feece = t400;
    *(uint8_t*)0x7fff001feecd = t401;
    *(uint8_t*)0x7fff001feecc = t402;
    *(uint8_t*)0x7fff001feecb = t403;
    *(uint8_t*)0x7fff001feeca = t404;
    *(uint8_t*)0x7fff001feec9 = t405;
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
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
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
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t427;
    *(uint8_t*)0x7fff001fef46 = t428;
    *(uint8_t*)0x7fff001fef45 = t429;
    *(uint8_t*)0x7fff001fef44 = t430;
    *(uint8_t*)0x7fff001fef43 = t431;
    *(uint8_t*)0x7fff001fef42 = t432;
    *(uint8_t*)0x7fff001fef41 = t433;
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
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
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
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t448;
    *(uint8_t*)0x7fff001fef9e = t449;
    *(uint8_t*)0x7fff001fef9d = t450;
    *(uint8_t*)0x7fff001fef9c = t451;
    *(uint8_t*)0x7fff001fef9b = t452;
    *(uint8_t*)0x7fff001fef9a = t453;
    *(uint8_t*)0x7fff001fef99 = t454;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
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

    // 0x1403f4402: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14226e271: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14226e27f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14226e294: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140dec245: push rbp
    *(uint8_t*)0x7fff001fee37 = t434;
    *(uint8_t*)0x7fff001fee36 = t435;
    *(uint8_t*)0x7fff001fee35 = t436;
    *(uint8_t*)0x7fff001fee34 = t437;
    *(uint8_t*)0x7fff001fee33 = t438;
    *(uint8_t*)0x7fff001fee32 = t439;
    *(uint8_t*)0x7fff001fee31 = t440;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dec261: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x140dec28a: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x2a;
    *(uint8_t*)0x7fff001febc6 = 0xe3;
    *(uint8_t*)0x7fff001febc5 = 0x74;
    *(uint8_t*)0x7fff001febc4 = 0xb7;
    *(uint8_t*)0x7fff001febc3 = 0x98;
    *(uint8_t*)0x7fff001febc2 = 0x73;
    *(uint8_t*)0x7fff001febc1 = 0xde;
    *(uint64_t*)0x7fff001febc0 = v2836;

    // 0x140dec2a1: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0xe8;
    *(uint8_t*)0x7fff001febd6 = 0xf6;
    *(uint8_t*)0x7fff001febd5 = 0x29;
    *(uint8_t*)0x7fff001febd4 = 0x62;
    *(uint8_t*)0x7fff001febd3 = 0xe7;
    *(uint8_t*)0x7fff001febd2 = 0x4d;
    *(uint8_t*)0x7fff001febd1 = 0xc8;
    *(uint64_t*)0x7fff001febd0 = v2856;

    // 0x140dec31b: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3006;

    // 0x140dec32c: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v2881;

    // 0x140dec358: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v2968;

    // 0x140dec371: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3115;

    // 0x140dec3bb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x924d0c37037bf398;

    // 0x140dec3c2: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3219;

    // 0x140dec3ec: cmp r9, rax
    *(bytes<0>*)<sym> = 0x12410a83ea567448;

    // 0x140dec41e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3311;

    // 0x140dec42c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa64d3ea97c1ad633;

    // 0x140dec43f: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xa64d3ea97c1ad634;

    // 0x140dec445: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3361;

    // 0x140dec45f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3378;

    // 0x140dec469: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3409;

    // 0x140dec47d: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0xd8;
    *(uint8_t*)0x7fff001fec76 = 0xc8;
    *(uint8_t*)0x7fff001fec75 = 0x16;
    *(uint8_t*)0x7fff001fec74 = 0xa9;
    *(uint8_t*)0x7fff001fec73 = 0xd7;
    *(uint8_t*)0x7fff001fec72 = 0x85;
    *(uint8_t*)0x7fff001fec71 = 0x40;
    *(uint64_t*)0x7fff001fec70 = v3430;

    // 0x140dec4f5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3565;

    // 0x140dec57d: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0xe8;
    *(uint8_t*)0x7fff001fec06 = 0xf1;
    *(uint8_t*)0x7fff001fec05 = 0xe5;
    *(uint8_t*)0x7fff001fec04 = 0xe3;
    *(uint8_t*)0x7fff001fec03 = 0x27;
    *(uint8_t*)0x7fff001fec02 = 0x55;
    *(uint8_t*)0x7fff001fec01 = 0xc6;
    *(uint64_t*)0x7fff001fec00 = v3700;

    // 0x140dec58e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x140dec59b: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x17;
    *(uint8_t*)0x7fff001febf6 = 0xe;
    *(uint8_t*)0x7fff001febf5 = 0x9a;
    *(uint8_t*)0x7fff001febf4 = 0x1b;
    *(uint8_t*)0x7fff001febf3 = 0xd8;
    *(uint8_t*)0x7fff001febf2 = 0xca;
    *(uint8_t*)0x7fff001febf1 = 0x29;
    *(uint64_t*)0x7fff001febf0 = v3742;

    // 0x140dec5ac: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v3767;

    // 0x140dec5c0: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3812;

    // 0x140dec5ee: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0xd8;
    *(uint8_t*)0x7fff001fed35 = 0x14;
    *(uint8_t*)0x7fff001fed34 = 0xc0;
    *(uint8_t*)0x7fff001fed33 = 0xd8;
    *(uint8_t*)0x7fff001fed32 = 0x95;
    *(uint8_t*)0x7fff001fed31 = 0xbc;
    *(uint64_t*)0x7fff001fed30 = v2832;

    // 0x140dec603: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint8_t*)0x7fff001febbb = 0x40;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x3d;
    *(uint64_t*)0x7fff001febb8 = v3872;

    // 0x140dec627: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3502;

    // 0x140dec655: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t462;
    *(uint8_t*)0x7fff001febee = t463;
    *(uint8_t*)0x7fff001febed = t464;
    *(uint8_t*)0x7fff001febec = t465;
    *(uint8_t*)0x7fff001febeb = t466;
    *(uint8_t*)0x7fff001febea = t467;
    *(uint8_t*)0x7fff001febe9 = t468;
    *(uint64_t*)0x7fff001febe8 = v3971;

    // 0x140dec65c: imul ecx, ecx, 0x4c2b9ef7
    *(bytes<0>*)<sym> = t469;

    // 0x140dec662: movzx ecx, cx
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x140dec694: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint64_t*)0x7fff001fed70 = v4039;

    // 0x140dec6e3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4126;

    // 0x140dec6ea: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3268;

    // 0x140dec703: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x25;
    *(uint8_t*)0x7fff001febfe = 0x1;
    *(uint8_t*)0x7fff001febfd = 0xed;
    *(uint8_t*)0x7fff001febfc = 0x5e;
    *(uint8_t*)0x7fff001febfb = 0xd8;
    *(uint8_t*)0x7fff001febfa = 0xb4;
    *(uint8_t*)0x7fff001febf9 = 0xb8;
    *(uint64_t*)0x7fff001febf8 = v4158;

    // 0x140dec70d: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4177;

    // 0x140dec715: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4196;

    // 0x140dec731: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint64_t*)0x7fff001fede8 = v4227;

    // 0x140dec739: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4246;

    // 0x140dec741: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4261;

    // 0x140dec766: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xfb;
    *(uint64_t*)0x7fff001fed40 = v4289;

    // 0x140dec78c: cmp r10, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x140dec793: mov ebx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x140dec79f: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t474;
    *(uint8_t*)0x7fff001fec8e = t475;
    *(uint8_t*)0x7fff001fec8d = t476;
    *(uint8_t*)0x7fff001fec8c = t477;
    *(uint8_t*)0x7fff001fec8b = t478;
    *(uint8_t*)0x7fff001fec8a = t479;
    *(uint8_t*)0x7fff001fec89 = t480;
    *(uint64_t*)0x7fff001fec88 = v3997;

    // 0x140dec7cb: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t481;
    *(uint8_t*)0x7fff001fed66 = t482;
    *(uint8_t*)0x7fff001fed65 = t483;
    *(uint8_t*)0x7fff001fed64 = t484;
    *(uint8_t*)0x7fff001fed63 = t485;
    *(uint8_t*)0x7fff001fed62 = t486;
    *(uint8_t*)0x7fff001fed61 = t487;
    *(uint64_t*)0x7fff001fed60 = v4318;

    // 0x140dec7de: cmp r8, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x140dec7e5: and ebx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x140dec7e7: mov dword ptr [rbp - 0x18c], ebx
    *(uint8_t*)0x7fff001feca7 = t490;
    *(uint8_t*)0x7fff001feca6 = t491;
    *(uint8_t*)0x7fff001feca5 = t492;
    *(uint8_t*)0x7fff001feca4 = t493;
    *(uint32_t*)0x7fff001feca4 = v4448;

    // 0x140dec826: cmp r8, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x140dec831: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = t495;
    *(uint32_t*)0x7fff001feca8 = t496;

    // 0x140dec839: and esi, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x140dec83b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t498;
    *(uint8_t*)0x7fff001fed4e = t499;
    *(uint8_t*)0x7fff001fed4d = t500;
    *(uint8_t*)0x7fff001fed4c = t501;
    *(uint8_t*)0x7fff001fed4b = t502;
    *(uint8_t*)0x7fff001fed4a = t503;
    *(uint8_t*)0x7fff001fed49 = t504;
    *(uint64_t*)0x7fff001fed48 = v4545;

    // 0x140dec856: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x510c9f15b6177bb4;

    // 0x140dec85d: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140dec881: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t505;
    *(uint8_t*)0x7fff001fee0e = t506;
    *(uint8_t*)0x7fff001fee0d = t507;
    *(uint8_t*)0x7fff001fee0c = t508;
    *(uint8_t*)0x7fff001fee0b = t509;
    *(uint8_t*)0x7fff001fee0a = t510;
    *(uint8_t*)0x7fff001fee09 = t511;
    *(uint64_t*)0x7fff001fee08 = v4642;

    // 0x140dec894: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4663;

    // 0x140dec8b9: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4687;

    // 0x140dec8cb: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4710;

    // 0x140dec926: cmp rsi, rcx
    *(bytes<0>*)<sym> = v4769;

    // 0x140dec932: cmp r13, rcx
    *(bytes<0>*)<sym> = v4827;

    // 0x140dec954: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4890;

    // 0x140dec97f: cmp rax, rsi
    *(bytes<0>*)<sym> = v4794;

    // 0x140dec999: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4917;

    // 0x140dec9a7: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0xad;
    *(uint8_t*)0x7fff001fec6e = 0x1a;
    *(uint8_t*)0x7fff001fec6d = 0xe0;
    *(uint8_t*)0x7fff001fec6c = 0x1b;
    *(uint8_t*)0x7fff001fec6b = 0xe9;
    *(uint8_t*)0x7fff001fec6a = 0x5f;
    *(uint8_t*)0x7fff001fec69 = 0x9e;
    *(uint64_t*)0x7fff001fec68 = v5028;

    // 0x140dec9b3: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t512;
    *(uint8_t*)0x7fff001fee16 = t513;
    *(uint8_t*)0x7fff001fee15 = t514;
    *(uint8_t*)0x7fff001fee14 = t515;
    *(uint8_t*)0x7fff001fee13 = t516;
    *(uint8_t*)0x7fff001fee12 = t517;
    *(uint8_t*)0x7fff001fee11 = t518;
    *(uint64_t*)0x7fff001fee10 = v5041;

    // 0x140dec9bc: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t519;
    *(uint8_t*)0x7fff001fec4e = t520;
    *(uint8_t*)0x7fff001fec4d = t521;
    *(uint8_t*)0x7fff001fec4c = t522;
    *(uint8_t*)0x7fff001fec4b = t523;
    *(uint8_t*)0x7fff001fec4a = t524;
    *(uint8_t*)0x7fff001fec49 = t525;
    *(uint64_t*)0x7fff001fec48 = v5054;

    // 0x140dec9d6: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t526;
    *(uint8_t*)0x7fff001fec46 = t527;
    *(uint8_t*)0x7fff001fec45 = t528;
    *(uint8_t*)0x7fff001fec44 = t529;
    *(uint8_t*)0x7fff001fec43 = t530;
    *(uint8_t*)0x7fff001fec42 = t531;
    *(uint8_t*)0x7fff001fec41 = t532;
    *(uint64_t*)0x7fff001fec40 = v5071;

    // 0x140dec9e4: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5084;

    // 0x140dec9f2: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5097;

    // 0x140deca00: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t533;
    *(uint8_t*)0x7fff001fec2e = t534;
    *(uint8_t*)0x7fff001fec2d = t535;
    *(uint8_t*)0x7fff001fec2c = t536;
    *(uint8_t*)0x7fff001fec2b = t537;
    *(uint8_t*)0x7fff001fec2a = t538;
    *(uint8_t*)0x7fff001fec29 = t539;
    *(uint64_t*)0x7fff001fec28 = v5110;

    // 0x140deca0e: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v5123;

    // 0x140deca24: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint64_t*)0x7fff001ff1b0 = v5140;

    // 0x140deca5c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5247;

    // 0x140decab8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t540;
    *(uint8_t*)0x7fff001fee06 = t541;
    *(uint8_t*)0x7fff001fee05 = t542;
    *(uint8_t*)0x7fff001fee04 = t543;
    *(uint8_t*)0x7fff001fee03 = t544;
    *(uint8_t*)0x7fff001fee02 = t545;
    *(uint8_t*)0x7fff001fee01 = t546;
    *(uint64_t*)0x7fff001fee00 = v5336;

    // 0x140decaf1: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v5416;

    // 0x140decb2a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t554;
    *(uint8_t*)0x7fff001fedce = t555;
    *(uint8_t*)0x7fff001fedcd = t556;
    *(uint8_t*)0x7fff001fedcc = t557;
    *(uint8_t*)0x7fff001fedcb = t558;
    *(uint8_t*)0x7fff001fedca = t559;
    *(uint8_t*)0x7fff001fedc9 = t560;
    *(uint64_t*)0x7fff001fedc8 = v5496;

    // 0x140decb63: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t561;
    *(uint8_t*)0x7fff001fecc6 = t562;
    *(uint8_t*)0x7fff001fecc5 = t563;
    *(uint8_t*)0x7fff001fecc4 = t564;
    *(uint8_t*)0x7fff001fecc3 = t565;
    *(uint8_t*)0x7fff001fecc2 = t566;
    *(uint8_t*)0x7fff001fecc1 = t567;
    *(uint64_t*)0x7fff001fecc0 = v5576;

    // 0x140decb9f: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t568;
    *(uint8_t*)0x7fff001fecce = t569;
    *(uint8_t*)0x7fff001feccd = t570;
    *(uint8_t*)0x7fff001feccc = t571;
    *(uint8_t*)0x7fff001feccb = t572;
    *(uint8_t*)0x7fff001fecca = t573;
    *(uint8_t*)0x7fff001fecc9 = t574;
    *(uint64_t*)0x7fff001fecc8 = v5656;

    // 0x140decbdb: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t575;
    *(uint8_t*)0x7fff001fecd6 = t576;
    *(uint8_t*)0x7fff001fecd5 = t577;
    *(uint8_t*)0x7fff001fecd4 = t578;
    *(uint8_t*)0x7fff001fecd3 = t579;
    *(uint8_t*)0x7fff001fecd2 = t580;
    *(uint8_t*)0x7fff001fecd1 = t581;
    *(uint64_t*)0x7fff001fecd0 = v5736;

    // 0x140decc17: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t582;
    *(uint8_t*)0x7fff001fecde = t583;
    *(uint8_t*)0x7fff001fecdd = t584;
    *(uint8_t*)0x7fff001fecdc = t585;
    *(uint8_t*)0x7fff001fecdb = t586;
    *(uint8_t*)0x7fff001fecda = t587;
    *(uint8_t*)0x7fff001fecd9 = t588;
    *(uint64_t*)0x7fff001fecd8 = v5816;

    // 0x140decc53: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t589;
    *(uint8_t*)0x7fff001fece6 = t590;
    *(uint8_t*)0x7fff001fece5 = t591;
    *(uint8_t*)0x7fff001fece4 = t592;
    *(uint8_t*)0x7fff001fece3 = t593;
    *(uint8_t*)0x7fff001fece2 = t594;
    *(uint8_t*)0x7fff001fece1 = t595;
    *(uint64_t*)0x7fff001fece0 = v5896;

    // 0x140decc8f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t596;
    *(uint8_t*)0x7fff001fecee = t597;
    *(uint8_t*)0x7fff001feced = t598;
    *(uint8_t*)0x7fff001fecec = t599;
    *(uint8_t*)0x7fff001feceb = t600;
    *(uint8_t*)0x7fff001fecea = t601;
    *(uint8_t*)0x7fff001fece9 = t602;
    *(uint64_t*)0x7fff001fece8 = v5976;

    // 0x140decccb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t603;
    *(uint8_t*)0x7fff001fecf6 = t604;
    *(uint8_t*)0x7fff001fecf5 = t605;
    *(uint8_t*)0x7fff001fecf4 = t606;
    *(uint8_t*)0x7fff001fecf3 = t607;
    *(uint8_t*)0x7fff001fecf2 = t608;
    *(uint8_t*)0x7fff001fecf1 = t609;
    *(uint64_t*)0x7fff001fecf0 = v6056;

    // 0x140decd07: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t610;
    *(uint8_t*)0x7fff001fecfe = t611;
    *(uint8_t*)0x7fff001fecfd = t612;
    *(uint8_t*)0x7fff001fecfc = t613;
    *(uint8_t*)0x7fff001fecfb = t614;
    *(uint8_t*)0x7fff001fecfa = t615;
    *(uint8_t*)0x7fff001fecf9 = t616;
    *(uint64_t*)0x7fff001fecf8 = v6136;

    // 0x140decd43: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t617;
    *(uint8_t*)0x7fff001fed06 = t618;
    *(uint8_t*)0x7fff001fed05 = t619;
    *(uint8_t*)0x7fff001fed04 = t620;
    *(uint8_t*)0x7fff001fed03 = t621;
    *(uint8_t*)0x7fff001fed02 = t622;
    *(uint8_t*)0x7fff001fed01 = t623;
    *(uint64_t*)0x7fff001fed00 = v6216;

    // 0x140decd7f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t624;
    *(uint8_t*)0x7fff001fed0e = t625;
    *(uint8_t*)0x7fff001fed0d = t626;
    *(uint8_t*)0x7fff001fed0c = t627;
    *(uint8_t*)0x7fff001fed0b = t628;
    *(uint8_t*)0x7fff001fed0a = t629;
    *(uint8_t*)0x7fff001fed09 = t630;
    *(uint64_t*)0x7fff001fed08 = v6296;

    // 0x140decdbd: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t631;
    *(uint8_t*)0x7fff001fed16 = t632;
    *(uint8_t*)0x7fff001fed15 = t633;
    *(uint8_t*)0x7fff001fed14 = t634;
    *(uint8_t*)0x7fff001fed13 = t635;
    *(uint8_t*)0x7fff001fed12 = t636;
    *(uint8_t*)0x7fff001fed11 = t637;
    *(uint64_t*)0x7fff001fed10 = v6384;

    // 0x140deceda: mov qword ptr [rbp - 0x1d0], rbx
    *(uint8_t*)0x7fff001fec67 = t638;
    *(uint8_t*)0x7fff001fec66 = t639;
    *(uint8_t*)0x7fff001fec65 = t640;
    *(uint8_t*)0x7fff001fec64 = t641;
    *(uint8_t*)0x7fff001fec63 = t642;
    *(uint8_t*)0x7fff001fec62 = t643;
    *(uint8_t*)0x7fff001fec61 = t644;
    *(uint64_t*)0x7fff001fec60 = v6700;

    // 0x140decefd: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6752;

    // 0x140decf18: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6776;

    // 0x140ded013: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7065;

    // 0x140ded036: and ecx, r10d
    *(bytes<0>*)<sym> = t645;

    // 0x140ded03c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t646;
    *(uint8_t*)0x7fff001feda6 = t647;
    *(uint8_t*)0x7fff001feda5 = t648;
    *(uint8_t*)0x7fff001feda4 = t649;
    *(uint8_t*)0x7fff001feda3 = t650;
    *(uint8_t*)0x7fff001feda2 = t651;
    *(uint8_t*)0x7fff001feda1 = t652;
    *(uint64_t*)0x7fff001feda0 = v7109;

    // 0x140ded0c6: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t653;
    *(uint8_t*)0x7fff001fec56 = t654;
    *(uint8_t*)0x7fff001fec55 = t655;
    *(uint8_t*)0x7fff001fec54 = t656;
    *(uint8_t*)0x7fff001fec53 = t657;
    *(uint8_t*)0x7fff001fec52 = t658;
    *(uint8_t*)0x7fff001fec51 = t659;
    *(uint64_t*)0x7fff001fec50 = v7276;

    // 0x140ded0ed: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7319;

    // 0x140ded169: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7466;

    // 0x140ded194: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7517;

    // 0x140ded1ac: cmp r9, rcx
    *(bytes<0>*)<sym> = t660;

    // 0x140ded1c0: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t661;
    *(uint8_t*)0x7fff001fed1e = t662;
    *(uint8_t*)0x7fff001fed1d = t663;
    *(uint8_t*)0x7fff001fed1c = t664;
    *(uint8_t*)0x7fff001fed1b = t665;
    *(uint8_t*)0x7fff001fed1a = t666;
    *(uint8_t*)0x7fff001fed19 = t667;
    *(uint64_t*)0x7fff001fed18 = v6515;

    // 0x140ded1f1: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7610;

    // 0x140ded200: mov qword ptr [r15 + r11], rcx
    *(uint64_t*)0x7fff001feb90 = v7610;

    // 0x140ded218: cmp r14, rax
    *(bytes<0>*)<sym> = t668;

    // 0x140ded21f: mov byte ptr [rbp - 0x55], r11b
    *(uint8_t*)0x7fff001feddb = t669;
    *(uint8_t*)0x7fff001feddb = t669;

    // 0x140ded25d: mov qword ptr [r15 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7714;

    // 0x140ded275: cmp r14, rax
    *(bytes<0>*)<sym> = t670;

    // 0x140ded299: movups xmmword ptr [rax + r9], xmm1
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint128_t*)0x7fff001feb90 = 0x0;

    // 0x140ded2dd: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140ded30d: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140ded36c: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140ded39f: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140ded3b6: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140ded3d1: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140ded3ed: mov dword ptr [rbp - 0x148], r13d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x140ded432: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t671;
    *(uint8_t*)0x7fff001fecc6 = t672;
    *(uint8_t*)0x7fff001fecc5 = t673;
    *(uint8_t*)0x7fff001fecc4 = t674;
    *(uint8_t*)0x7fff001fecc3 = t675;
    *(uint8_t*)0x7fff001fecc2 = t676;
    *(uint8_t*)0x7fff001fecc1 = t677;
    *(uint64_t*)0x7fff001fecc0 = v8027;

    // 0x140ded476: movzx eax, r11b
    *(bytes<0>*)<sym> = t678;
    *(bytes<0>*)<sym> = t679;

    // 0x140ded480: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8133;

    // 0x140ded48e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t680;
    *(uint8_t*)0x7fff001fed3e = t681;
    *(uint8_t*)0x7fff001fed3d = t682;
    *(uint8_t*)0x7fff001fed3c = t683;
    *(uint8_t*)0x7fff001fed3b = t684;
    *(uint8_t*)0x7fff001fed3a = t685;
    *(uint8_t*)0x7fff001fed39 = t686;
    *(uint64_t*)0x7fff001fed38 = v8155;

    // 0x140ded4e0: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t687;
    *(uint8_t*)0x7fff001fecd6 = t688;
    *(uint8_t*)0x7fff001fecd5 = t689;
    *(uint8_t*)0x7fff001fecd4 = t690;
    *(uint8_t*)0x7fff001fecd3 = t691;
    *(uint8_t*)0x7fff001fecd2 = t692;
    *(uint8_t*)0x7fff001fecd1 = t693;
    *(uint64_t*)0x7fff001fecd0 = v8245;

    // 0x140ded4ef: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t694;
    *(uint8_t*)0x7fff001fecde = t695;
    *(uint8_t*)0x7fff001fecdd = t696;
    *(uint8_t*)0x7fff001fecdc = t697;
    *(uint8_t*)0x7fff001fecdb = t698;
    *(uint8_t*)0x7fff001fecda = t699;
    *(uint8_t*)0x7fff001fecd9 = t700;
    *(uint64_t*)0x7fff001fecd8 = v8264;

    // 0x140ded4f9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t701;
    *(uint8_t*)0x7fff001fece6 = t702;
    *(uint8_t*)0x7fff001fece5 = t703;
    *(uint8_t*)0x7fff001fece4 = t704;
    *(uint8_t*)0x7fff001fece3 = t705;
    *(uint8_t*)0x7fff001fece2 = t706;
    *(uint8_t*)0x7fff001fece1 = t707;
    *(uint64_t*)0x7fff001fece0 = v8279;

    // 0x140ded510: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140ded51b: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140ded52b: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140ded53b: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140ded548: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x140ded552: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140ded562: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140ded576: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140ded59d: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x140ded5d8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8612;

    // 0x140ded5e3: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded607: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded618: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded62c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded63b: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded780: mov dword ptr [rbp - 0x184], r8d
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x140ded80c: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded826: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded835: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded986: mov dword ptr [rbp - 0x110], ebx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140ded9bc: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ded9c9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10015;

    // 0x140ded9d5: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deda1d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deda2a: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140deda42: cmp r13b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deda4f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedbaa: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140dedbc7: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140dedbdd: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedbe7: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10779;

    // 0x140dedbf3: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedc45: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedc62: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedc6d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dedd92: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140deddc1: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140deddce: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x140deddee: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deddf8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11548;

    // 0x140dede01: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dede55: cmp r8b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dede5e: mov byte ptr [rbp - 0x54], dl
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x140dede73: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dede7f: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee00c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee015: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12309;

    // 0x140dee01e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee068: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee071: mov byte ptr [rbp - 0x78], cl
    *(uint8_t*)0x7fff001fedb8 = 0x0;

    // 0x140dee088: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee092: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee1e2: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140dee26c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee274: mov byte ptr [rbp - 0xa4], dil
    *(uint8_t*)0x7fff001fed8c = 0x0;

    // 0x140dee288: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee297: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee3eb: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140dee3fc: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140dee42c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13804;

    // 0x140dee47c: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee49a: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee4a7: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee61b: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140dee62c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee63b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee687: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee6a9: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee6b5: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee88c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee8a5: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dee8b2: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deea1f: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140deea3e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deea48: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v16033;

    // 0x140deea51: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deea95: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeab6: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeac3: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deec36: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140deec5e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16790;

    // 0x140deecac: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deecc4: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deecd0: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deee22: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140deee32: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140deee59: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deee63: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17534;

    // 0x140deee6c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeeb8: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeedc: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deeee8: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def044: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140def054: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140def0b9: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def0d3: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def0df: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140def2d4: mov ebx, edx
    *(bytes<0>*)<sym> = t708;

    // 0x140def2d6: and ebx, edi
    *(bytes<0>*)<sym> = t709;

    // 0x140def2df: lea ecx, [r14 + rdx]
    *(bytes<0>*)<sym> = t710;

    // 0x140def2e3: and ecx, edi
    *(bytes<0>*)<sym> = t711;

    // 0x140def2f3: mov r10d, r9d
    *(bytes<0>*)<sym> = t712;

    // 0x140def2f6: and r10d, edi
    *(bytes<0>*)<sym> = t713;

    // 0x140def2fb: cmp ebx, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x140def301: add r8d, esi
    *(bytes<0>*)<sym> = t715;

    // 0x140def304: add r9d, r8d
    *(bytes<0>*)<sym> = t716;

    // 0x140def307: and edi, r9d
    *(bytes<0>*)<sym> = t717;

    // 0x140def31f: cmp r10d, edi
    *(bytes<0>*)<sym> = t718;

    // 0x140def325: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t719;

    // 0x140def346: movzx edx, sil
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x140def39b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19392;

    // 0x140def3b4: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v19424;

    // 0x140def3b7: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v19414;

    // 0x140def3e2: cmp qword ptr [rbp - 0x1d0], 0
    *(bytes<0>*)<sym> = v6700;

    // 0x140def3f5: and r14d, esi
    *(bytes<0>*)<sym> = t736;

    // 0x140def409: or r14d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t737;

    // 0x140def459: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t738;
    *(uint8_t*)0x7fff001fee76 = t739;
    *(uint8_t*)0x7fff001fee75 = t740;
    *(uint8_t*)0x7fff001fee74 = t741;
    *(uint8_t*)0x7fff001fee73 = t742;
    *(uint8_t*)0x7fff001fee72 = t743;
    *(uint8_t*)0x7fff001fee71 = t744;
    *(uint64_t*)0x7fff001fee70 = v19608;

    // 0x140def4b1: mov qword ptr [rcx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t745;
    *(uint8_t*)0x7fff001fef2e = t746;
    *(uint8_t*)0x7fff001fef2d = t747;
    *(uint8_t*)0x7fff001fef2c = t748;
    *(uint8_t*)0x7fff001fef2b = t749;
    *(uint8_t*)0x7fff001fef2a = t750;
    *(uint8_t*)0x7fff001fef29 = t751;
    *(uint64_t*)0x7fff001fef28 = v19709;

    // 0x140def51d: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19841;

    // 0x140def540: mov qword ptr [r15 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19874;

    // 0x140def603: mov qword ptr [r15 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t752;
    *(uint8_t*)0x7fff001fef66 = t753;
    *(uint8_t*)0x7fff001fef65 = t754;
    *(uint8_t*)0x7fff001fef64 = t755;
    *(uint8_t*)0x7fff001fef63 = t756;
    *(uint8_t*)0x7fff001fef62 = t757;
    *(uint8_t*)0x7fff001fef61 = t758;
    *(uint64_t*)0x7fff001fef60 = v19949;

    // 0x140def621: mov r10d, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t496;

    // 0x140def663: mov qword ptr [r15 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v19969;

    // 0x140def68d: movzx ecx, cl
    *(bytes<0>*)<sym> = t759;
    *(bytes<0>*)<sym> = t760;

    // 0x140def690: or ecx, r14d
    *(bytes<0>*)<sym> = t761;

    // 0x140def6ad: mov qword ptr [r15 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v20285;

    // 0x140def6b4: mov qword ptr [r15 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v20277;

    // 0x140def7c2: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t762;
    *(uint8_t*)0x7fff001fefb6 = t763;
    *(uint8_t*)0x7fff001fefb5 = t764;
    *(uint8_t*)0x7fff001fefb4 = t765;
    *(uint8_t*)0x7fff001fefb3 = t766;
    *(uint8_t*)0x7fff001fefb2 = t767;
    *(uint8_t*)0x7fff001fefb1 = t768;
    *(uint64_t*)0x7fff001fefb0 = v20607;

    // 0x140def853: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc9;
    *(uint8_t*)0x7fff001fefde = 0x62;
    *(uint8_t*)0x7fff001fefdd = 0x1d;
    *(uint8_t*)0x7fff001fefdc = 0xb6;
    *(uint8_t*)0x7fff001fefdb = 0xd;
    *(uint8_t*)0x7fff001fefda = 0xa;
    *(uint8_t*)0x7fff001fefd9 = 0x2a;
    *(uint64_t*)0x7fff001fefd8 = v20758;

    // 0x140def868: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v20779;

    // 0x140406891: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x140406896;

    // 0x14040689e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1404068a2;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t769;
    *(uint8_t*)0x7fff001feff6 = t770;
    *(uint8_t*)0x7fff001feff5 = t771;
    *(uint8_t*)0x7fff001feff4 = t772;
    *(uint8_t*)0x7fff001feff3 = t773;
    *(uint8_t*)0x7fff001feff2 = t774;
    *(uint8_t*)0x7fff001feff1 = t775;
    *(uint64_t*)0x7fff001feff0 = v21056;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t776;
    *(uint8_t*)0x7fff001fefee = t777;
    *(uint8_t*)0x7fff001fefed = t778;
    *(uint8_t*)0x7fff001fefec = t779;
    *(uint8_t*)0x7fff001fefeb = t780;
    *(uint8_t*)0x7fff001fefea = t781;
    *(uint8_t*)0x7fff001fefe9 = t782;
    *(uint64_t*)0x7fff001fefe8 = v21088;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t783;
    *(uint8_t*)0x7fff001fefe6 = t784;
    *(uint8_t*)0x7fff001fefe5 = t785;
    *(uint8_t*)0x7fff001fefe4 = t786;
    *(uint8_t*)0x7fff001fefe3 = t787;
    *(uint8_t*)0x7fff001fefe2 = t788;
    *(uint8_t*)0x7fff001fefe1 = t789;
    *(uint64_t*)0x7fff001fefe0 = v21086;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;
```
