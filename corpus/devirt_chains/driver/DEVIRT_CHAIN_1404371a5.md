# Devirtualized pseudocode — chain driver_1404371a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404371a5` |
| seed | `0x39984ee6729e8213` |
| insns_emulated | `3899` |
| expected_insns | `1252` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b79e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1172 |
| raw mem_writes | 6509 |
| stmts after lifting | 2595 |
| constant-only writes before fold | 1154 |
| constant-only writes after fold  | 1154 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 630 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x14032df90
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b7a0
```

## CSE common sub-expressions

```
    t1 = (v3126 * v3134)
    t2 = (v3147 ^ v3107)
    t3 = (v3207 + v3151)
    t4 = (v3329 + v3189)
    t5 = (v3445 - v3437)
    t6 = (v3455 + v3447)
    t7 = (v3465 + v3437)
    t8 = (v3467 + v3477)
    t9 = zext<?>(v3814)
   t10 = zext<?>(v3817)
   t11 = zext<?>(v3855)
   t12 = zext<?>(v3863)
   t13 = zext<?>(v3866)
   t14 = zext<?>(v3875)
   t15 = zext<?>(v3884)
   t16 = zext<?>(v3893)
   t17 = zext<?>(v3904)
   t18 = zext<?>(v3915)
   t19 = zext<?>(v3936)
   t20 = zext<?>(v3945)
   t21 = zext<?>(v3958)
   t22 = zext<?>(v3966)
   t23 = zext<?>(v3975)
   t24 = zext<?>(v3984)
   t25 = zext<?>(v3987)
   t26 = zext<?>(v3998)
   t27 = zext<?>(v4058)
   t28 = zext<?>(v4091)
   t29 = zext<?>(v4099)
   t30 = zext<?>(v4114)
   t31 = zext<?>(v4129)
   t32 = zext<?>(v4144)
   t33 = zext<?>(v4147)
   t34 = zext<?>(v4157)
   t35 = zext<?>(v4171)
   t36 = zext<?>(v4186)
   t37 = zext<?>(v4274)
   t38 = concat(0x0, (((~(v4332) & ~(v4336)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4359)
   t40 = zext<?>(v4370)
   t41 = concat(0x0, (((~(v4389) & ~(v4393)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4431)
   t43 = zext<?>(v4439)
   t44 = zext<?>(v4448)
   t45 = zext<?>(v4457)
   t46 = zext<?>(v4474)
   t47 = concat(extract<63:16>(v4458), (extract<15:0>(v4457) + zext<?>(v4468)))
   t48 = zext<?>(v4485)
   t49 = zext<?>(v4494)
   t50 = zext<?>(v4503)
   t51 = zext<?>(v4512)
   t52 = zext<?>(v4521)
   t53 = zext<?>(v4530)
   t54 = zext<?>(v4539)
   t55 = zext<?>(v4551)
   t56 = concat(extract<63:16>(v4513), (extract<15:0>(v4512) - (extract<15:0>(v4431) + zext<?>(v4561))))
   t57 = zext<?>(v4577)
   t58 = zext<?>(v4580)
   t59 = zext<?>(v4589)
   t60 = zext<?>(v4592)
   t61 = zext<?>(v4603)
   t62 = zext<?>(v4613)
   t63 = concat(extract<63:16>(v4604), (extract<15:0>(v4603) + zext<?>(v4625)))
   t64 = concat(extract<63:16>(v4513), ((extract<15:0>(v4512) - (extract<15:0>(v4431) + zext<?>(v4561))) + zext<?>(v4641)))
   t65 = zext<?>(v4655)
   t66 = zext<?>(v4664)
   t67 = zext<?>(v4673)
   t68 = zext<?>(v4684)
   t69 = zext<?>(v4692)
   t70 = zext<?>(v4700)
   t71 = zext<?>(v4708)
   t72 = zext<?>(v4716)
   t73 = zext<?>(v4721)
   t74 = zext<?>(v4726)
   t75 = zext<?>(v4729)
   t76 = zext<?>(v4738)
   t77 = zext<?>(v4751)
   t78 = zext<?>(v4759)
   t79 = zext<?>(v4778)
   t80 = concat(extract<63:16>(v4779), (extract<15:0>(v4778) + zext<?>(v4788)))
   t81 = (v4804 * v3595)
   t82 = (v4812 ^ v4810)
   t83 = (v4816 * v4810)
   t84 = (v4827 >> 0x3c)
   t85 = (v4836 >> 0x20)
   t86 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t87 = (v4845 ^ v4823)
   t88 = (v4852 * v4810)
   t89 = (v4865 ^ v4863)
   t90 = (v4869 * v4863)
   t91 = (v4880 >> 0x3c)
   t92 = (v4889 >> 0x20)
   t93 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t94 = (v4907 ^ v4905)
   t95 = (v4909 * v4905)
   t96 = (v4920 >> 0x3c)
   t97 = (v4929 >> 0x20)
   t98 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t99 = (v4898 ^ v4876)
  t100 = (v4945 * v4863)
  t101 = (v4938 ^ v4916)
  t102 = (v4956 * v4905)
  t103 = (v4963 ^ v4859)
  t104 = (v4974 ^ v4967)
  t105 = (v4996 ^ v4983)
  t106 = (v4998 * v4983)
  t107 = (v5009 >> 0x3c)
  t108 = (v5018 >> 0x20)
  t109 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
  t110 = (v5027 ^ v5005)
  t111 = (v5034 * v4983)
  t112 = (v5041 ^ v4859)
  t113 = (v5052 ^ v5045)
  t114 = zext<?>(v5061)
  t115 = (v4952 ^ v4859)
  t116 = (v5098 + v5080)
  t117 = (v5054 | v4976)
  t118 = concat(0x0, ((v5120 == 1) ? 0x1 : 0x0))
  t119 = (v5126 ^ v5124)
  t120 = (v5128 * v5124)
  t121 = (v5139 >> 0x3c)
  t122 = (v5148 >> 0x20)
  t123 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
  t124 = (v5157 ^ v5135)
  t125 = (v5164 * v5124)
  t126 = (v5171 ^ v4859)
  t127 = concat(0x0, ((v5190 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5196)
  t129 = (v5100 * v5204)
  t130 = (v5338 - v5321)
  t131 = concat(extract<63:8>(v4148), 0x0)
  t132 = (v5361 + v5321)
  t133 = (v5657 - v5649)
  t134 = (v5667 + v5659)
  t135 = (v5713 ^ v5709)
  t136 = (v5715 * v5709)
  t137 = (v5726 >> 0x3c)
  t138 = (v5735 >> 0x20)
  t139 = (v5737 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t140 = (v5753 ^ v5751)
  t141 = (v5757 * v5751)
  t142 = (v5768 >> 0x3c)
  t143 = (v5777 >> 0x20)
  t144 = (v5779 >> (zext<64>(extract<7:0>(v5770)) & 0x3f))
  t145 = (v5744 ^ v5722)
  t146 = (v5793 * v5709)
  t147 = (v5786 ^ v5764)
  t148 = (v5804 * v5751)
  t149 = (v5800 ^ v5811)
  t150 = (v5822 ^ v5815)
  t151 = (v5833 ^ v5831)
  t152 = (v5835 * v5831)
  t153 = (v5846 >> 0x3c)
  t154 = (v5855 >> 0x20)
  t155 = (v5857 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
  t156 = (v5864 ^ v5842)
  t157 = (v5871 * v5831)
  t158 = (v5878 ^ v5811)
  t159 = (v5889 ^ v5882)
  t160 = (v5911 - v5701)
  t161 = (v5891 | v5824)
  t162 = concat(0x0, ((v5943 == 1) ? 0x1 : 0x0))
  t163 = (v5949 ^ v5947)
  t164 = (v5951 * v5947)
  t165 = (v5962 >> 0x3c)
  t166 = (v5971 >> 0x20)
  t167 = (v5973 >> (zext<64>(extract<7:0>(v5964)) & 0x3f))
  t168 = (v5980 ^ v5958)
  t169 = (v5987 * v5947)
  t170 = concat(0x0, (((v5943 == 1) ? 0x1 : 0x0) & 0x1))
  t171 = (v5994 ^ v5811)
  t172 = concat(0x0, ((v6027 == 1) ? 0x1 : 0x0))
  t173 = (v6033 ^ v6031)
  t174 = (v6035 * v6031)
  t175 = (v6046 >> 0x3c)
  t176 = (v6055 >> 0x20)
  t177 = (v6057 >> (zext<64>(extract<7:0>(v6048)) & 0x3f))
  t178 = (v6064 ^ v6042)
  t179 = (v6071 * v6031)
  t180 = (v6078 ^ v5811)
  t181 = (v6082 - v5701)
  t182 = (v6089 - v5934)
  t183 = (v6105 + v6097)
  t184 = zext<?>(v6116)
  t185 = zext<?>(v6119)
  t186 = (v6107 * v6120)
  t187 = (v5934 + v6314)
  t188 = (v6344 + v5701)
  t189 = (v6354 - v6346)
  t190 = zext<?>(v6493)
  t191 = (v6560 - v5701)
  t192 = (v6567 - v5934)
  t193 = (v6575 - v6314)
  t194 = (v6599 + v6591)
  t195 = (v6346 + v3489)
  t196 = (v6628 + v6651)
  t197 = (v6653 + v6661)
  t198 = (v6690 | v6692)
  t199 = (v3621 + v4022)
  t200 = (v6714 * v6721)
  t201 = (v6748 - v6723)
  t202 = (v6764 + v6756)
  t203 = (v6721 - v6723)
  t204 = (v6723 + v6778)
  t205 = (v6790 + v6800)
  t206 = (v6782 - v6800)
  t207 = (v6812 * v6842)
  t208 = (v6849 + v6804)
  t209 = (v6883 ^ v3580)
  t210 = (v6898 * v6891)
  t211 = (v6900 + v6746)
  t212 = (v6778 + v6935)
  t213 = (v6927 - v6935)
  t214 = (v6931 - v6935)
  t215 = (v6963 | v6798)
  t216 = (v6994 * v6947)
  t217 = (v6939 + v7009)
  t218 = (v6955 - v7009)
  t219 = (v6947 - v7009)
  t220 = (v7090 * v7086)
  t221 = (v7098 + v7092)
  t222 = (v7110 + v7102)
  t223 = (v7120 * v7088)
  t224 = (v7126 * v7088)
  t225 = (v7137 * v7088)
  t226 = (v7122 + v7143)
  t227 = (v7133 - v7143)
  t228 = (v7139 - v7143)
  t229 = (v7171 * v7155)
  t230 = (v7147 + v7173)
  t231 = (v7163 - v7173)
  t232 = (v7155 - v7173)
  t233 = (v7233 - v7235)
  t234 = (v7281 | v6120)
  t235 = (v7237 * v7288)
  t236 = (v7297 + v7235)
  t237 = (v7466 | v7446)
  t238 = (v7473 * v7355)
  t239 = extract<127:64>((zext<?>(v7473) * 0x598e9d747fd4594c))
  t240 = (v7363 * v7480)
  t241 = (v7483 + v7487)
  t242 = (v7482 + v7324)
  t243 = ((v7491 + v7341) + zext<?>(v7501))
  t244 = (v7515 + v7499)
  t245 = ((v7536 + v7507) + zext<?>(v7519))
  t246 = (v7575 * v6494)
  t247 = -(v7591)
  t248 = -(v7628)
  t249 = (v7636 + v3419)
  t250 = (v7595 + v7656)
  t251 = (v7614 - v7656)
  t252 = (v7686 - v7652)
  t253 = (v7702 * v7295)
  t254 = (v7664 + v7704)
  t255 = (v7694 - v7704)
  t256 = (v7672 - v7704)
  t257 = (v7781 ^ v7789)
  t258 = (v7798 * v7791)
  t259 = (v7808 * v7804)
  t260 = (v7800 + v7810)
  t261 = (v7822 * v7806)
  t262 = (v7828 * v7806)
  t263 = (v7839 * v7806)
  t264 = (v7824 + v7845)
  t265 = (v7835 - v7845)
  t266 = (v7841 - v7845)
  t267 = (v7875 * v7857)
  t268 = (v7849 + v7877)
  t269 = (v7865 - v7877)
  t270 = (v7857 - v7877)
  t271 = (v7946 - v7939)
  t272 = (v7956 + v7948)
  t273 = (v7958 * v7288)
  t274 = (v7972 + v7966)
  t275 = (v8009 * v8005)
  t276 = (v8011 + v8001)
  t277 = (v8023 + v8015)
  t278 = (v8033 * v8007)
  t279 = (v8035 + v8039)
  t280 = (v8051 * v8007)
  t281 = (v8058 - v8039)
  t282 = (v8070 * v8007)
  t283 = (v8072 - v8039)
  t284 = (v8084 * v8062)
  t285 = (v8043 + v8086)
  t286 = (v8076 - v8086)
  t287 = (v8062 - v8086)
  t288 = (v8190 | v8192)
  t289 = zext<?>(v8201)
  t290 = (v8202 + v8192)
  t291 = (v8204 + v8180)
  t292 = (v8206 - v8194)
  t293 = (v8180 + v8192)
  t294 = (v8222 + 0x3717ce75)
  t295 = (v8238 - v8194)
  t296 = zext<?>(v8248)
  t297 = zext<?>(v8251)
  t298 = (v8214 + v8188)
  t299 = (v8259 - v8252)
  t300 = (v8279 * v8277)
  t301 = (v8267 & v8285)
  t302 = concat(0x0, (((~(v8303) & ~(v8307)) == 1) ? 0x1 : 0x0))
  t303 = (v8269 & v8285)
  t304 = concat(0x0, (((~(v8327) & ~(v8331)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v8343)
  t306 = zext<?>(v8510)
  t307 = (v8511 << 0x25)
  t308 = (v8519 | v8311)
  t309 = (v8533 * v8526)
  t310 = (v8535 + v8281)
  t311 = (v8547 * v8554)
  t312 = (v8560 * v8554)
  t313 = (v8572 + v8568)
  t314 = (v8556 - v8568)
  t315 = (v8562 - v8568)
  t316 = (v8598 * v8600)
  t317 = (v8574 + v8602)
  t318 = (v8590 - v8602)
  t319 = (v8582 - v8602)
  t320 = (v8677 * v8679)
  t321 = (v8687 * v8685)
  t322 = (v8710 * v8679)
  t323 = (v8721 * v8679)
  t324 = (v8679 >> 0x2c)
  t325 = (v8734 * v8727)
  t326 = (v8736 + v8689)
  t327 = (v8681 + v8748)
  t328 = (v8717 - v8748)
  t329 = (v8723 - v8748)
  t330 = (v8776 * v8760)
  t331 = (v8752 + v8778)
  t332 = (v8768 - v8778)
  t333 = (v8760 - v8778)
  t334 = (v8871 | v5197)
  t335 = (v8878 | v7295)
  t336 = (v8894 - v8892)
  t337 = (v8885 * v8896)
  t338 = (v8904 + v8892)
  t339 = (v8927 - v8929)
  t340 = (v8929 + v8939)
  t341 = (v8953 - v8943)
  t342 = (v8965 + v8955)
  t343 = (v8931 - v8951)
  t344 = (v8963 + v3489)
  t345 = (v9013 + v9005)
  t346 = (v9050 * v9058)
  t347 = (v9064 + v9060)
  t348 = (v9078 + v9086)
  t349 = (v9088 * v6965)
  t350 = (v9094 * v9096)
  t351 = (v9078 - v9090)
  t352 = (v9096 + v9102)
  t353 = (v9122 + v9086)
  t354 = (v9098 + v2805)
  t355 = (v9150 + v9090)
  t356 = (v9182 + v9174)
  t357 = (v9184 + v6671)
  t358 = zext<?>(v9256)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<63:56>(v3134)
  t444 = extract<55:48>(v3134)
  t445 = extract<47:40>(v3134)
  t446 = extract<39:32>(v3134)
  t447 = extract<31:24>(v3134)
  t448 = extract<23:16>(v3134)
  t449 = extract<15:8>(v3134)
  t450 = extract<63:56>(v3515)
  t451 = extract<55:48>(v3515)
  t452 = extract<47:40>(v3515)
  t453 = extract<39:32>(v3515)
  t454 = extract<31:24>(v3515)
  t455 = extract<23:16>(v3515)
  t456 = extract<15:8>(v3515)
  t457 = extract<63:56>(v3528)
  t458 = extract<55:48>(v3528)
  t459 = extract<47:40>(v3528)
  t460 = extract<39:32>(v3528)
  t461 = extract<31:24>(v3528)
  t462 = extract<23:16>(v3528)
  t463 = extract<15:8>(v3528)
  t464 = extract<63:56>(v3567)
  t465 = extract<55:48>(v3567)
  t466 = extract<47:40>(v3567)
  t467 = extract<39:32>(v3567)
  t468 = extract<31:24>(v3567)
  t469 = extract<23:16>(v3567)
  t470 = extract<15:8>(v3567)
  t471 = extract<63:56>(v3580)
  t472 = extract<55:48>(v3580)
  t473 = extract<47:40>(v3580)
  t474 = extract<39:32>(v3580)
  t475 = extract<31:24>(v3580)
  t476 = extract<23:16>(v3580)
  t477 = extract<15:8>(v3580)
  t478 = extract<63:56>(v3595)
  t479 = extract<55:48>(v3595)
  t480 = extract<47:40>(v3595)
  t481 = extract<39:32>(v3595)
  t482 = extract<31:24>(v3595)
  t483 = extract<23:16>(v3595)
  t484 = extract<15:8>(v3595)
  t485 = extract<63:56>(v3608)
  t486 = extract<55:48>(v3608)
  t487 = extract<47:40>(v3608)
  t488 = extract<39:32>(v3608)
  t489 = extract<31:24>(v3608)
  t490 = extract<23:16>(v3608)
  t491 = extract<15:8>(v3608)
  t492 = extract<63:56>(v3621)
  t493 = extract<55:48>(v3621)
  t494 = extract<47:40>(v3621)
  t495 = extract<39:32>(v3621)
  t496 = extract<31:24>(v3621)
  t497 = extract<23:16>(v3621)
  t498 = extract<15:8>(v3621)
  t499 = extract<63:56>(v3481)
  t500 = extract<55:48>(v3481)
  t501 = extract<47:40>(v3481)
  t502 = extract<39:32>(v3481)
  t503 = extract<31:24>(v3481)
  t504 = extract<23:16>(v3481)
  t505 = extract<15:8>(v3481)
  t506 = extract<31:0>(v3595)
  t507 = (v3814 ^ 0x1ffff)
  t508 = (0xffff8cca | v3817)
  t509 = extract<31:0>((v3593 + v3818))
  t510 = (v3863 + 0xffff7b96)
  t511 = (v3866 - v3855)
  t512 = (0xffff7b96 + v3817)
  t513 = (v3884 + 0x1134)
  t514 = (v3893 - v3855)
  t515 = (v3904 & extract<31:0>(v3593))
  t516 = extract<63:56>(v3593)
  t517 = extract<55:48>(v3593)
  t518 = extract<47:40>(v3593)
  t519 = extract<39:32>(v3593)
  t520 = extract<31:24>(v3593)
  t521 = extract<23:16>(v3593)
  t522 = extract<15:8>(v3593)
  t523 = (v3875 - v3915)
  t524 = (v3936 + 0x1134)
  t525 = (v3945 & 0x7fffce75)
  t526 = (v3958 + v3958)
  t527 = -(v3915)
  t528 = extract<31:0>((v3876 + v3976))
  t529 = (v3984 + 0x1dfa9)
  t530 = (v3987 - v3966)
  t531 = extract<31:24>(v3998)
  t532 = extract<23:16>(v3998)
  t533 = extract<15:8>(v3998)
  t534 = extract<63:56>((v3621 + v4022))
  t535 = extract<55:48>((v3621 + v4022))
  t536 = extract<47:40>((v3621 + v4022))
  t537 = extract<39:32>((v3621 + v4022))
  t538 = extract<31:24>((v3621 + v4022))
  t539 = extract<23:16>((v3621 + v4022))
  t540 = extract<15:8>((v3621 + v4022))
  t541 = (v3817 & 0x1ffff)
  t542 = (v3893 & 0x1ffff)
  t543 = (v3904 & 0x1ffff)
  t544 = extract<31:24>(v4099)
  t545 = extract<23:16>(v4099)
  t546 = extract<15:8>(v4099)
  t547 = (v3945 & 0x1ffff)
  t548 = extract<31:24>(v4114)
  t549 = extract<23:16>(v4114)
  t550 = extract<15:8>(v4114)
  t551 = (v3987 & 0x1ffff)
  t552 = extract<31:24>(v4129)
  t553 = extract<23:16>(v4129)
  t554 = extract<15:8>(v4129)
  t555 = extract<31:0>(v3593)
  t556 = (v4144 >> 0x11)
  t557 = ~(extract<31:0>(v4155))
  t558 = extract<63:56>(v4158)
  t559 = extract<55:48>(v4158)
  t560 = extract<47:40>(v4158)
  t561 = extract<39:32>(v4158)
  t562 = extract<31:24>(v4157)
  t563 = extract<23:16>(v4157)
  t564 = extract<15:8>(v4157)
  t565 = (v4157 >> 0x11)
  t566 = extract<31:0>((v4172 + v4148))
  t567 = (v4186 + 0x1)
  t568 = (v4058 - v4091)
  t569 = (v3875 + 0x1134)
  t570 = (v4359 & 0x1ffff)
  t571 = (v4099 - v4091)
  t572 = (0xfffff3b7 | v4171)
  t573 = (v4274 + extract<31:0>(v4338))
  t574 = (v4439 - 0x1010)
  t575 = (v4448 - 0x1)
  t576 = (v4370 - v4099)
  t577 = extract<31:0>((0x3c7 + (v4172 + 0x1)))
  t578 = (v4474 + extract<31:0>(v4338))
  t579 = (v4485 - 0x1010)
  t580 = (v4494 - 0x1)
  t581 = (extract<31:0>(v4477) - extract<31:0>(v4395))
  t582 = (v4503 - extract<31:0>(v4395))
  t583 = (v4521 - v4431)
  t584 = (v4530 & v4147)
  t585 = (v4114 >> 0x10)
  t586 = (v4370 - v4114)
  t587 = extract<31:0>(v4569)
  t588 = (v4577 - v4539)
  t589 = extract<31:0>((v4552 + (v4581 * 0x2)))
  t590 = (v4589 + 0x78e)
  t591 = (v4592 & 0x3717)
  t592 = (v3998 & 0x1ffff)
  t593 = (v4129 - v4613)
  t594 = (v4129 - v4114)
  t595 = (extract<31:0>(v4647) - v4539)
  t596 = (v4655 - extract<31:0>(v4631))
  t597 = (v4664 + 0x1f52)
  t598 = (v4673 << 0x11)
  t599 = (v4684 | v4613)
  t600 = (v4692 & 0x3ffff)
  t601 = (v4673 >> 0x1)
  t602 = (v4708 * 0xd0ec0000)
  t603 = (v4700 * 0x4d52f43b)
  t604 = extract<31:0>((v4722 + v4717))
  t605 = (v4716 + v4721)
  t606 = (v4729 + 0x91fb)
  t607 = (v4726 & 0x1ffff)
  t608 = (v4738 & 0x1ffff)
  t609 = extract<63:56>(v4760)
  t610 = extract<55:48>(v4760)
  t611 = extract<47:40>(v4760)
  t612 = extract<39:32>(v4760)
  t613 = extract<31:24>(v4759)
  t614 = extract<23:16>(v4759)
  t615 = extract<15:8>(v4759)
  t616 = (v4726 >> 0x11)
  t617 = (v4759 - v4751)
  t618 = extract<63:56>(v4867)
  t619 = extract<55:48>(v4867)
  t620 = extract<47:40>(v4867)
  t621 = extract<39:32>(v4867)
  t622 = extract<31:24>(v4867)
  t623 = extract<23:16>(v4867)
  t624 = extract<15:8>(v4867)
  t625 = (extract<31:0>(v4802) << 0x11)
  t626 = extract<63:56>(v5062)
  t627 = extract<55:48>(v5062)
  t628 = extract<47:40>(v5062)
  t629 = extract<39:32>(v5062)
  t630 = extract<31:24>(v5061)
  t631 = extract<23:16>(v5061)
  t632 = extract<15:8>(v5061)
  t633 = extract<63:56>(v5080)
  t634 = extract<55:48>(v5080)
  t635 = extract<47:40>(v5080)
  t636 = extract<39:32>(v5080)
  t637 = extract<31:24>(v5080)
  t638 = extract<23:16>(v5080)
  t639 = extract<15:8>(v5080)
  t640 = (v5175 - v5182)
  t641 = (extract<31:0>(v5194) & extract<31:0>(v5122))
  t642 = extract<63:56>(v5197)
  t643 = extract<55:48>(v5197)
  t644 = extract<47:40>(v5197)
  t645 = extract<39:32>(v5197)
  t646 = extract<31:24>(v5196)
  t647 = extract<23:16>(v5196)
  t648 = extract<15:8>(v5196)
  t649 = (v6005 - v6012)
  t650 = (((v5943 == 1) ? 0x1 : 0x0) & 0x1)
  t651 = zext<?>(v6115)
  t652 = (extract<31:0>(v6029) & v6116)
  t653 = extract<31:0>((0xffffffff807c0000 + (v6491 + v6489)))
  t654 = extract<63:56>(v6494)
  t655 = extract<55:48>(v6494)
  t656 = extract<47:40>(v6494)
  t657 = extract<39:32>(v6494)
  t658 = extract<31:24>((0xffffffff807c0000 + (v6491 + v6489)))
  t659 = extract<23:16>((0xffffffff807c0000 + (v6491 + v6489)))
  t660 = extract<15:8>((0xffffffff807c0000 + (v6491 + v6489)))
  t661 = extract<63:56>(v6671)
  t662 = extract<55:48>(v6671)
  t663 = extract<47:40>(v6671)
  t664 = extract<39:32>(v6671)
  t665 = extract<31:24>(v6671)
  t666 = extract<23:16>(v6671)
  t667 = extract<15:8>(v6671)
  t668 = extract<63:56>(v6694)
  t669 = extract<55:48>(v6694)
  t670 = extract<47:40>(v6694)
  t671 = extract<39:32>(v6694)
  t672 = extract<31:24>(v6694)
  t673 = extract<23:16>(v6694)
  t674 = extract<15:8>(v6694)
  t675 = extract<63:56>(v6853)
  t676 = extract<55:48>(v6853)
  t677 = extract<47:40>(v6853)
  t678 = extract<39:32>(v6853)
  t679 = extract<31:24>(v6853)
  t680 = extract<23:16>(v6853)
  t681 = extract<15:8>(v6853)
  t682 = extract<63:56>(v6965)
  t683 = extract<55:48>(v6965)
  t684 = extract<47:40>(v6965)
  t685 = extract<39:32>(v6965)
  t686 = extract<31:24>(v6965)
  t687 = extract<23:16>(v6965)
  t688 = extract<15:8>(v6965)
  t689 = extract<63:56>(v6987)
  t690 = extract<55:48>(v6987)
  t691 = extract<47:40>(v6987)
  t692 = extract<39:32>(v6987)
  t693 = extract<31:24>(v6987)
  t694 = extract<23:16>(v6987)
  t695 = extract<15:8>(v6987)
  t696 = extract<63:56>(v7067)
  t697 = extract<55:48>(v7067)
  t698 = extract<47:40>(v7067)
  t699 = extract<39:32>(v7067)
  t700 = extract<31:24>(v7067)
  t701 = extract<23:16>(v7067)
  t702 = extract<15:8>(v7067)
  t703 = extract<63:56>(v7301)
  t704 = extract<55:48>(v7301)
  t705 = extract<47:40>(v7301)
  t706 = extract<39:32>(v7301)
  t707 = extract<31:24>(v7301)
  t708 = extract<23:16>(v7301)
  t709 = extract<15:8>(v7301)
  t710 = extract<63:56>(v7295)
  t711 = extract<55:48>(v7295)
  t712 = extract<47:40>(v7295)
  t713 = extract<39:32>(v7295)
  t714 = extract<31:24>(v6119)
  t715 = extract<23:16>(v6119)
  t716 = extract<15:8>(v6119)
  t717 = extract<63:56>(v7517)
  t718 = extract<55:48>(v7517)
  t719 = extract<47:40>(v7517)
  t720 = extract<39:32>(v7517)
  t721 = extract<31:24>(v7517)
  t722 = extract<23:16>(v7517)
  t723 = extract<15:8>(v7517)
  t724 = extract<63:56>(v7538)
  t725 = extract<55:48>(v7538)
  t726 = extract<47:40>(v7538)
  t727 = extract<39:32>(v7538)
  t728 = extract<31:24>(v7538)
  t729 = extract<23:16>(v7538)
  t730 = extract<15:8>(v7538)
  t731 = extract<63:56>(v7980)
  t732 = extract<55:48>(v7980)
  t733 = extract<47:40>(v7980)
  t734 = extract<39:32>(v7980)
  t735 = extract<31:24>(v7980)
  t736 = extract<23:16>(v7980)
  t737 = extract<15:8>(v7980)
  t738 = extract<31:0>(v8007)
  t739 = extract<31:0>(v8240)
  t740 = (v8248 & extract<31:0>(v8007))
  t741 = (v8202 - v8287)
  t742 = (v8311 - v8287)
  t743 = (v8230 - v8192)
  t744 = (extract<31:0>(v8309) + zext<?>(v8337))
  t745 = extract<7:0>((0xffffffff807c0000 + (v6491 + v6489)))
  t746 = (v8230 - v8240)
  t747 = extract<63:56>(v8375)
  t748 = extract<55:48>(v8375)
  t749 = extract<47:40>(v8375)
  t750 = extract<39:32>(v8375)
  t751 = extract<31:24>(v8375)
  t752 = extract<23:16>(v8375)
  t753 = extract<15:8>(v8375)
  t754 = extract<63:56>(v8388)
  t755 = extract<55:48>(v8388)
  t756 = extract<47:40>(v8388)
  t757 = extract<39:32>(v8388)
  t758 = extract<31:24>(v8388)
  t759 = extract<23:16>(v8388)
  t760 = extract<15:8>(v8388)
  t761 = extract<63:56>(v8401)
  t762 = extract<55:48>(v8401)
  t763 = extract<47:40>(v8401)
  t764 = extract<39:32>(v8401)
  t765 = extract<31:24>(v8401)
  t766 = extract<23:16>(v8401)
  t767 = extract<15:8>(v8401)
  t768 = extract<63:56>(v7225)
  t769 = extract<55:48>(v7225)
  t770 = extract<47:40>(v7225)
  t771 = extract<39:32>(v7225)
  t772 = extract<31:24>(v7225)
  t773 = extract<23:16>(v7225)
  t774 = extract<15:8>(v7225)
  t775 = extract<63:56>(v8425)
  t776 = extract<55:48>(v8425)
  t777 = extract<47:40>(v8425)
  t778 = extract<39:32>(v8425)
  t779 = extract<31:24>(v8425)
  t780 = extract<23:16>(v8425)
  t781 = extract<15:8>(v8425)
  t782 = extract<63:56>(v8438)
  t783 = extract<55:48>(v8438)
  t784 = extract<47:40>(v8438)
  t785 = extract<39:32>(v8438)
  t786 = extract<31:24>(v8438)
  t787 = extract<23:16>(v8438)
  t788 = extract<15:8>(v8438)
  t789 = extract<63:56>(v8451)
  t790 = extract<55:48>(v8451)
  t791 = extract<47:40>(v8451)
  t792 = extract<39:32>(v8451)
  t793 = extract<31:24>(v8451)
  t794 = extract<23:16>(v8451)
  t795 = extract<15:8>(v8451)
  t796 = extract<63:56>(v7760)
  t797 = extract<55:48>(v7760)
  t798 = extract<47:40>(v7760)
  t799 = extract<39:32>(v7760)
  t800 = extract<31:24>(v7760)
  t801 = extract<23:16>(v7760)
  t802 = extract<15:8>(v7760)
  t803 = extract<63:56>(v7929)
  t804 = extract<55:48>(v7929)
  t805 = extract<47:40>(v7929)
  t806 = extract<39:32>(v7929)
  t807 = extract<31:24>(v7929)
  t808 = extract<23:16>(v7929)
  t809 = extract<15:8>(v7929)
  t810 = extract<63:56>(v8486)
  t811 = extract<55:48>(v8486)
  t812 = extract<47:40>(v8486)
  t813 = extract<39:32>(v8486)
  t814 = extract<31:24>(v8486)
  t815 = extract<23:16>(v8486)
  t816 = extract<15:8>(v8486)
  t817 = extract<63:56>(v8138)
  t818 = extract<55:48>(v8138)
  t819 = extract<47:40>(v8138)
  t820 = extract<39:32>(v8138)
  t821 = extract<31:24>(v8138)
  t822 = extract<23:16>(v8138)
  t823 = extract<15:8>(v8138)
  t824 = (v8343 - (extract<31:0>(v8333) + zext<?>(v8367)))
  t825 = extract<63:56>(v8658)
  t826 = extract<55:48>(v8658)
  t827 = extract<47:40>(v8658)
  t828 = extract<39:32>(v8658)
  t829 = extract<31:24>(v8658)
  t830 = extract<23:16>(v8658)
  t831 = extract<15:8>(v8658)
  t832 = extract<63:56>(v8832)
  t833 = extract<55:48>(v8832)
  t834 = extract<47:40>(v8832)
  t835 = extract<39:32>(v8832)
  t836 = extract<31:24>(v8832)
  t837 = extract<23:16>(v8832)
  t838 = extract<15:8>(v8832)
  t839 = extract<63:56>(v8908)
  t840 = extract<55:48>(v8908)
  t841 = extract<47:40>(v8908)
  t842 = extract<39:32>(v8908)
  t843 = extract<31:24>(v8908)
  t844 = extract<23:16>(v8908)
  t845 = extract<15:8>(v8908)
  t846 = extract<63:56>(v9027)
  t847 = extract<55:48>(v9027)
  t848 = extract<47:40>(v9027)
  t849 = extract<39:32>(v9027)
  t850 = extract<31:24>(v9027)
  t851 = extract<23:16>(v9027)
  t852 = extract<15:8>(v9027)
  t853 = concat(v8441, v8442, v8443, v8444, v8445, v8446, v8447, v8448, v8454, v8455, v8456, v8457, v8458, v8459, v8460, v8461)
  t854 = extract<7:0>(v9261)
  t855 = (0x2 * extract<7:0>(v9261))
  t856 = (0x3 * extract<7:0>(v9261))
  t857 = (0x4 * extract<7:0>(v9261))
  t858 = (0x5 * extract<7:0>(v9261))
  t859 = (0x6 * extract<7:0>(v9261))
  t860 = (0x7 * extract<7:0>(v9261))
  t861 = (0x8 * extract<7:0>(v9261))
  t862 = (0x9 * extract<7:0>(v9261))
  t863 = (0xa * extract<7:0>(v9261))
  t864 = (0xb * extract<7:0>(v9261))
  t865 = (0xc * extract<7:0>(v9261))
  t866 = (0xd * extract<7:0>(v9261))
  t867 = (0xe * extract<7:0>(v9261))
  t868 = (0xf * extract<7:0>(v9261))
  t869 = (0x10 * extract<7:0>(v9261))
  t870 = (0x11 * extract<7:0>(v9261))
  t871 = (0x12 * extract<7:0>(v9261))
  t872 = (0x13 * extract<7:0>(v9261))
  t873 = (0x14 * extract<7:0>(v9261))
  t874 = (0x15 * extract<7:0>(v9261))
  t875 = (0x16 * extract<7:0>(v9261))
  t876 = (0x17 * extract<7:0>(v9261))
  t877 = (0x18 * extract<7:0>(v9261))
  t878 = (0x19 * extract<7:0>(v9261))
  t879 = (0x1a * extract<7:0>(v9261))
  t880 = (0x1b * extract<7:0>(v9261))
  t881 = (0x1c * extract<7:0>(v9261))
  t882 = (0x1d * extract<7:0>(v9261))
  t883 = (0x1e * extract<7:0>(v9261))
  t884 = (0x1f * extract<7:0>(v9261))
  t885 = (0x20 * extract<7:0>(v9261))
  t886 = (0x21 * extract<7:0>(v9261))
  t887 = (0x22 * extract<7:0>(v9261))
  t888 = (0x23 * extract<7:0>(v9261))
  t889 = (0x24 * extract<7:0>(v9261))
  t890 = (0x25 * extract<7:0>(v9261))
  t891 = (0x26 * extract<7:0>(v9261))
  t892 = (0x27 * extract<7:0>(v9261))
  t893 = (0x28 * extract<7:0>(v9261))
  t894 = (0x29 * extract<7:0>(v9261))
  t895 = (0x2a * extract<7:0>(v9261))
  t896 = (0x2b * extract<7:0>(v9261))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401f52e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14078acf0: mov rbp, rsp
    rbp = v2770;

    // 0x14078acfa: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14078ad09: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x14078ad11: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14078ad39: mov r15, rsi
    r15 = v2835;

    // 0x14078ad56: mov r8, rsi
    r8 = v2867;

    // 0x14078ad6a: mov rdi, r14
    rdi = v2805;

    // 0x14078ad80: imul rax, r8
    rax = v2902;

    // 0x14078ad84: mov rbx, r8
    rbx = v2869;

    // 0x14078ad9e: mov r8, rdi
    r8 = v2944;

    // 0x14078adc5: imul rdi, r8
    rdi = v2986;

    // 0x14078addc: mov r9, rsi
    r9 = v3015;

    // 0x14078adea: mov rsi, rcx
    rsi = v3030;

    // 0x14078ae0d: add rax, r8
    rax = v3080;

    // 0x14078ae44: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14078ae53: imul rdi, rdx
    rdi = t1;

    // 0x14078ae57: xor rdi, rsi
    rdi = t2;

    // 0x14078ae74: mov r13, r10
    r13 = v2807;

    // 0x14078ae8e: add rdx, rdi
    rdx = t3;

    // 0x14078ae91: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14078aea0: mov rdi, r9
    rdi = v3223;

    // 0x14078aec6: add rdi, r8
    rdi = v3247;

    // 0x14078aed3: add r10, r10
    r10 = v3269;

    // 0x14078aedc: add r8, rdi
    r8 = v3284;

    // 0x14078aedf: mov r9, r8
    r9 = v3286;

    // 0x14078aee2: sub r8, r10
    r8 = v3286;

    // 0x14078aeef: mov r11, rdi
    r11 = v3259;

    // 0x14078aefb: imul rdx, rbx
    rdx = v3215;

    // 0x14078aeff: mov r10, rdi
    r10 = v3259;

    // 0x14078af39: add rdx, rsi
    rdx = t4;

    // 0x14078af3c: mov rsi, r10
    rsi = v3419;

    // 0x14078af3f: sub rsi, rdx
    rsi = t5;

    // 0x14078af4c: add rdi, rsi
    rdi = t6;

    // 0x14078af59: add rsi, rdx
    rsi = t7;

    // 0x14078af5c: mov r8, qword ptr [rbp - 0x38]
    r8 = v2944;

    // 0x14078af60: imul rdi, r8
    rdi = v3457;

    // 0x14078af64: add rsi, rdi
    rsi = t8;

    // 0x14078af67: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14078af7b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14078af87: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14078afb4: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14078afc3: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14078afd2: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14078afda: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14078afe6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14078aff5: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14078b033: mov rcx, r15
    rcx = v2837;

    // 0x14078b036: or rcx, r8
    rcx = v3475;

    // 0x14078b039: imul rax, rcx
    rax = v3685;

    // 0x14078b07e: add rbx, rdx
    rbx = v3748;

    // 0x14078b09d: mov eax, edi
    rax = t9;

    // 0x14078b09f: xor eax, esi
    rax = t10;

    // 0x14078b0b8: or esi, eax
    rsi = t11;

    // 0x14078b0ba: lea edi, [r9 + rax]
    rdi = t12;

    // 0x14078b0be: add edi, edx
    rdi = t13;

    // 0x14078b0c0: sub edi, esi
    rdi = t14;

    // 0x14078b0c2: add edx, eax
    rdx = t15;

    // 0x14078b0c4: add edx, 0x1134
    rdx = t16;

    // 0x14078b0ca: mov r12d, edx
    r12 = t16;

    // 0x14078b0cd: sub edx, esi
    rdx = t17;

    // 0x14078b0cf: mov r11d, edx
    r11 = t17;

    // 0x14078b0d2: and edx, r9d
    rdx = t18;

    // 0x14078b0dc: mov esi, edi
    rsi = t14;

    // 0x14078b0de: sub esi, edx
    rsi = t19;

    // 0x14078b0e0: add esi, r8d
    rsi = t20;

    // 0x14078b0e9: mov r8d, esi
    r8 = t20;

    // 0x14078b0ec: and esi, ecx
    rsi = t21;

    // 0x14078b0ee: add esi, esi
    rsi = t22;

    // 0x14078b0f0: neg edx
    rdx = t23;

    // 0x14078b0f2: lea ecx, [rdi + rdx]
    rcx = t24;

    // 0x14078b0f5: add ecx, 0x1dfa9
    rcx = t25;

    // 0x14078b0fb: mov r14d, ecx
    r14 = t25;

    // 0x14078b0fe: sub ecx, esi
    rcx = t26;

    // 0x14078b103: mov rsi, rbx
    rsi = v3765;

    // 0x14078b114: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3502;

    // 0x14078b127: mov r10d, eax
    r10 = t10;

    // 0x14078b12f: and r10d, ecx
    r10 = t27;

    // 0x14078b144: and r12d, ecx
    r12 = t28;

    // 0x14078b147: and r11d, ecx
    r11 = t29;

    // 0x14078b14e: and r8d, ecx
    r8 = t30;

    // 0x14078b155: and r14d, ecx
    r14 = t31;

    // 0x14078b15c: mov r14d, r9d
    r14 = t32;

    // 0x14078b15f: shr r14d, 0x11
    r14 = t33;

    // 0x14078b163: mov r9, qword ptr [rbp - 0x78]
    r9 = v3595;

    // 0x14078b167: not r9d
    r9 = t34;

    // 0x14078b171: shr r9d, 0x11
    r9 = t35;

    // 0x14078b179: lea ebx, [r9 + r14]
    rbx = t36;

    // 0x14078b17d: add ebx, esi
    rbx = t36;

    // 0x14078b17f: mov r8, rsi
    r8 = v4179;

    // 0x14078b19e: add ebx, esi
    rbx = t36;

    // 0x14078b1a0: mov rcx, rsi
    rcx = v4251;

    // 0x14078b1a7: add ebx, edx
    rbx = t37;

    // 0x14078b1c6: mov r11d, r12d
    r11 = t28;

    // 0x14078b1cc: seta r8b
    r8 = t38;

    // 0x14078b1de: add edi, r10d
    rdi = t39;

    // 0x14078b1e7: and edi, r15d
    rdi = t40;

    // 0x14078b1ed: mov r10d, dword ptr [rbp - 0x60]
    r10 = t29;

    // 0x14078b1f4: seta r12b
    r12 = t41;

    // 0x14078b20b: or r11d, r9d
    r11 = t42;

    // 0x14078b20e: add ebx, r8d
    rbx = t43;

    // 0x14078b211: sub ebx, esi
    rbx = t44;

    // 0x14078b213: sub ebx, ecx
    rbx = t45;

    // 0x14078b218: lea eax, [r9 + rax + 0x3c7]
    rax = t46;

    // 0x14078b220: adc bx, 0
    rbx = t47;

    // 0x14078b224: add eax, r8d
    rax = t48;

    // 0x14078b227: sub eax, esi
    rax = t49;

    // 0x14078b229: sub eax, ecx
    rax = t50;

    // 0x14078b22b: sub ebx, r12d
    rbx = t51;

    // 0x14078b22e: sub eax, r12d
    rax = t52;

    // 0x14078b231: sub eax, r11d
    rax = t53;

    // 0x14078b234: and eax, r14d
    rax = t54;

    // 0x14078b237: mov edx, dword ptr [rbp - 0x28]
    rdx = t30;

    // 0x14078b23a: mov ecx, edx
    rcx = t30;

    // 0x14078b23c: shr ecx, 0x10
    rcx = t55;

    // 0x14078b241: mov esi, edx
    rsi = t30;

    // 0x14078b243: sbb bx, r11w
    rbx = t56;

    // 0x14078b247: mov edx, ebx
    rdx = t57;

    // 0x14078b249: sub edx, eax
    rdx = t58;

    // 0x14078b24b: lea ecx, [rcx + rdx*2]
    rcx = t59;

    // 0x14078b24e: add ecx, 0x78e
    rcx = t60;

    // 0x14078b259: and ecx, edx
    rcx = t61;

    // 0x14078b25b: mov edi, dword ptr [rbp - 0x30]
    rdi = t26;

    // 0x14078b25e: and edi, r15d
    rdi = t62;

    // 0x14078b261: mov edx, dword ptr [rbp - 0x10]
    rdx = t31;

    // 0x14078b266: adc cx, 0
    rcx = t63;

    // 0x14078b26c: adc bx, 0
    rbx = t64;

    // 0x14078b270: sub ebx, eax
    rbx = t65;

    // 0x14078b272: sub ebx, ecx
    rbx = t66;

    // 0x14078b274: add ebx, 0x1f52
    rbx = t67;

    // 0x14078b27a: mov eax, ebx
    rax = t67;

    // 0x14078b27c: shl eax, 0x11
    rax = t68;

    // 0x14078b27f: or eax, edi
    rax = t69;

    // 0x14078b281: and eax, 0x3ffff
    rax = t70;

    // 0x14078b286: shr ebx, 1
    rbx = t71;

    // 0x14078b288: imul ecx, ebx, 0xd0ec0000
    rcx = t72;

    // 0x14078b28e: imul eax, eax, 0x4d52f43b
    rax = t73;

    // 0x14078b294: lea edx, [rax + rcx]
    rdx = t74;

    // 0x14078b297: add ecx, eax
    rcx = t75;

    // 0x14078b299: add ecx, 0x91fb
    rcx = t76;

    // 0x14078b29f: mov eax, edx
    rax = t74;

    // 0x14078b2a6: and eax, esi
    rax = t77;

    // 0x14078b2a8: and ecx, esi
    rcx = t78;

    // 0x14078b2ae: shr edx, 0x11
    rdx = t79;

    // 0x14078b2b3: adc dx, 0
    rdx = t80;

    // 0x14078b2b7: mov rbx, rdx
    rbx = v4794;

    // 0x14078b2c4: imul rcx, qword ptr [rbp - 0x78]
    rcx = t81;

    // 0x14078b2d3: mov rsi, rcx
    rsi = v4806;

    // 0x14078b2d6: mov rdi, rcx
    rdi = v4806;

    // 0x14078b2d9: xor rsi, rax
    rsi = t82;

    // 0x14078b2dc: imul rsi, rax
    rsi = t83;

    // 0x14078b2e0: mov rcx, rsi
    rcx = v4823;

    // 0x14078b2e3: shr rcx, 0x3c
    rcx = t84;

    // 0x14078b2e7: mov rdx, rsi
    rdx = v4823;

    // 0x14078b2ea: shr rdx, 0x20
    rdx = t85;

    // 0x14078b2ee: shr rdx, cl
    rdx = t86;

    // 0x14078b2f1: xor rdx, rsi
    rdx = t87;

    // 0x14078b2f4: imul rdx, rax
    rdx = t88;

    // 0x14078b302: mov rsi, rdi
    rsi = v4814;

    // 0x14078b305: mov r11, rdi
    r11 = v4814;

    // 0x14078b308: xor rsi, rax
    rsi = t89;

    // 0x14078b30b: imul rsi, rax
    rsi = t90;

    // 0x14078b30f: mov rcx, rsi
    rcx = v4876;

    // 0x14078b312: shr rcx, 0x3c
    rcx = t91;

    // 0x14078b316: mov r10, rsi
    r10 = v4876;

    // 0x14078b319: shr r10, 0x20
    r10 = t92;

    // 0x14078b31d: shr r10, cl
    r10 = t93;

    // 0x14078b32a: mov r8, r11
    r8 = v4867;

    // 0x14078b32d: xor r8, rdi
    r8 = t94;

    // 0x14078b330: imul r8, rdi
    r8 = t95;

    // 0x14078b334: mov rcx, r8
    rcx = v4916;

    // 0x14078b337: shr rcx, 0x3c
    rcx = t96;

    // 0x14078b33b: mov r9, r8
    r9 = v4916;

    // 0x14078b33e: shr r9, 0x20
    r9 = t97;

    // 0x14078b342: shr r9, cl
    r9 = t98;

    // 0x14078b345: xor r10, rsi
    r10 = t99;

    // 0x14078b348: imul r10, rax
    r10 = t100;

    // 0x14078b34c: xor r9, r8
    r9 = t101;

    // 0x14078b34f: imul r9, rdi
    r9 = t102;

    // 0x14078b353: xor r9, rdx
    r9 = t103;

    // 0x14078b360: xor rdi, r9
    rdi = t104;

    // 0x14078b374: mov rsi, r11
    rsi = v4867;

    // 0x14078b377: xor rsi, rax
    rsi = t105;

    // 0x14078b37a: imul rsi, rax
    rsi = t106;

    // 0x14078b37e: mov rcx, rsi
    rcx = v5005;

    // 0x14078b381: shr rcx, 0x3c
    rcx = t107;

    // 0x14078b385: mov r8, rsi
    r8 = v5005;

    // 0x14078b388: shr r8, 0x20
    r8 = t108;

    // 0x14078b38c: shr r8, cl
    r8 = t109;

    // 0x14078b38f: xor r8, rsi
    r8 = t110;

    // 0x14078b392: imul r8, rax
    r8 = t111;

    // 0x14078b396: xor r8, rdx
    r8 = t112;

    // 0x14078b3a3: xor rcx, r8
    rcx = t113;

    // 0x14078b3a6: shl ebx, 0x11
    rbx = t114;

    // 0x14078b3ad: xor r10, rdx
    r10 = t115;

    // 0x14078b3c1: add rax, r10
    rax = t116;

    // 0x14078b3c6: or rcx, rdi
    rcx = t117;

    // 0x14078b3c9: sete sil
    rsi = t118;

    // 0x14078b3d7: mov r8, r11
    r8 = v4867;

    // 0x14078b3da: xor r8, rdi
    r8 = t119;

    // 0x14078b3dd: imul r8, rdi
    r8 = t120;

    // 0x14078b3e1: mov rcx, r8
    rcx = v5135;

    // 0x14078b3e4: shr rcx, 0x3c
    rcx = t121;

    // 0x14078b3e8: mov r9, r8
    r9 = v5135;

    // 0x14078b3eb: shr r9, 0x20
    r9 = t122;

    // 0x14078b3ef: shr r9, cl
    r9 = t123;

    // 0x14078b3f2: xor r9, r8
    r9 = t124;

    // 0x14078b3f5: imul r9, rdi
    r9 = t125;

    // 0x14078b3f9: xor r9, rdx
    r9 = t126;

    // 0x14078b40e: sete cl
    rcx = t127;

    // 0x14078b411: and ecx, esi
    rcx = t128;

    // 0x14078b413: mov r11, rcx
    r11 = v5197;

    // 0x14078b424: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3223;

    // 0x14078b42b: mov rdx, r15
    rdx = v5219;

    // 0x14078b42e: xor rdx, rsi
    rdx = v5217;

    // 0x14078b435: mov rcx, rdx
    rcx = v5230;

    // 0x14078b43c: mov rdi, rdx
    rdi = v5230;

    // 0x14078b453: mov r9, r15
    r9 = v5219;

    // 0x14078b456: xor r9, r8
    r9 = v5266;

    // 0x14078b45d: mov rcx, r9
    rcx = v5277;

    // 0x14078b464: mov rdx, r9
    rdx = v5277;

    // 0x14078b479: imul rax, r11
    rax = t129;

    // 0x14078b47d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2869;

    // 0x14078b484: mov r12, qword ptr [rbp - 0x40]
    r12 = v2807;

    // 0x14078b495: sub rsi, rax
    rsi = t130;

    // 0x14078b49f: imul rsi, rcx
    rsi = v5340;

    // 0x14078b4ba: mov r11, r8
    r11 = v5389;

    // 0x14078b4ce: mov r8, r15
    r8 = v5219;

    // 0x14078b4d1: xor r8, rdi
    r8 = v5404;

    // 0x14078b4d8: mov rcx, r8
    rcx = v5415;

    // 0x14078b4df: mov r9, r8
    r9 = v5415;

    // 0x14078b500: sete r14b
    r14 = t131;

    // 0x14078b512: mov r8, r15
    r8 = v5219;

    // 0x14078b515: xor r8, rdi
    r8 = v5478;

    // 0x14078b51c: mov rcx, r8
    rcx = v5489;

    // 0x14078b523: mov r9, r8
    r9 = v5489;

    // 0x14078b566: mov r8, r15
    r8 = v5219;

    // 0x14078b569: xor r8, rdi
    r8 = v5580;

    // 0x14078b570: mov rcx, r8
    rcx = v5591;

    // 0x14078b577: mov r9, r8
    r9 = v5591;

    // 0x14078b592: add rsi, rax
    rsi = t132;

    // 0x14078b595: mov rax, r9
    rax = v5631;

    // 0x14078b598: sub rax, rsi
    rax = t133;

    // 0x14078b5a5: add rdi, rax
    rdi = t134;

    // 0x14078b5b9: add rdi, rsi
    rdi = v5649;

    // 0x14078b5c6: mov rax, qword ptr [rbp - 0x90]
    rax = v3134;

    // 0x14078b5cd: mov r8, rax
    r8 = v5711;

    // 0x14078b5d0: xor r8, rsi
    r8 = t135;

    // 0x14078b5d3: imul r8, rsi
    r8 = t136;

    // 0x14078b5d7: mov rcx, r8
    rcx = v5722;

    // 0x14078b5da: shr rcx, 0x3c
    rcx = t137;

    // 0x14078b5de: mov rdx, r8
    rdx = v5722;

    // 0x14078b5e1: shr rdx, 0x20
    rdx = t138;

    // 0x14078b5e5: shr rdx, cl
    rdx = t139;

    // 0x14078b5f2: mov r10, rax
    r10 = v5711;

    // 0x14078b5f5: mov r11, rax
    r11 = v5711;

    // 0x14078b5f8: xor r10, r9
    r10 = t140;

    // 0x14078b5fb: imul r10, r9
    r10 = t141;

    // 0x14078b5ff: mov rcx, r10
    rcx = v5764;

    // 0x14078b602: shr rcx, 0x3c
    rcx = t142;

    // 0x14078b606: mov rax, r10
    rax = v5764;

    // 0x14078b609: shr rax, 0x20
    rax = t143;

    // 0x14078b60d: shr rax, cl
    rax = t144;

    // 0x14078b610: xor rdx, r8
    rdx = t145;

    // 0x14078b613: imul rdx, rsi
    rdx = t146;

    // 0x14078b617: xor rax, r10
    rax = t147;

    // 0x14078b61a: imul rax, r9
    rax = t148;

    // 0x14078b61e: xor rdx, rax
    rdx = t149;

    // 0x14078b62b: xor r8, rdx
    r8 = t150;

    // 0x14078b638: mov rsi, r11
    rsi = v5755;

    // 0x14078b63b: xor rsi, rdx
    rsi = t151;

    // 0x14078b63e: imul rsi, rdx
    rsi = t152;

    // 0x14078b642: mov rcx, rsi
    rcx = v5842;

    // 0x14078b645: shr rcx, 0x3c
    rcx = t153;

    // 0x14078b649: mov r9, rsi
    r9 = v5842;

    // 0x14078b64c: shr r9, 0x20
    r9 = t154;

    // 0x14078b650: shr r9, cl
    r9 = t155;

    // 0x14078b653: xor r9, rsi
    r9 = t156;

    // 0x14078b656: imul r9, rdx
    r9 = t157;

    // 0x14078b65a: xor r9, rax
    r9 = t158;

    // 0x14078b667: xor rcx, r9
    rcx = t159;

    // 0x14078b66a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2944;

    // 0x14078b673: mov r10, r12
    r10 = v5329;

    // 0x14078b680: sub r14, rdi
    r14 = t160;

    // 0x14078b68a: imul r14, rdx
    r14 = v5913;

    // 0x14078b68e: or rcx, r8
    rcx = t161;

    // 0x14078b691: sete bl
    rbx = t162;

    // 0x14078b69e: mov r8, r11
    r8 = v5755;

    // 0x14078b6a1: xor r8, rdx
    r8 = t163;

    // 0x14078b6a4: imul r8, rdx
    r8 = t164;

    // 0x14078b6a8: mov rcx, r8
    rcx = v5958;

    // 0x14078b6ab: shr rcx, 0x3c
    rcx = t165;

    // 0x14078b6af: mov r9, r8
    r9 = v5958;

    // 0x14078b6b2: shr r9, 0x20
    r9 = t166;

    // 0x14078b6b6: shr r9, cl
    r9 = t167;

    // 0x14078b6b9: xor r9, r8
    r9 = t168;

    // 0x14078b6bc: imul r9, rdx
    r9 = t169;

    // 0x14078b6c0: and bl, sil
    rbx = t170;

    // 0x14078b6c3: xor r9, rax
    r9 = t171;

    // 0x14078b6d6: sete r13b
    r13 = t172;

    // 0x14078b6e4: mov r8, r11
    r8 = v5755;

    // 0x14078b6e7: xor r8, rdx
    r8 = t173;

    // 0x14078b6ea: imul r8, rdx
    r8 = t174;

    // 0x14078b6ee: mov rcx, r8
    rcx = v6042;

    // 0x14078b6f1: shr rcx, 0x3c
    rcx = t175;

    // 0x14078b6f5: mov r9, r8
    r9 = v6042;

    // 0x14078b6f8: shr r9, 0x20
    r9 = t176;

    // 0x14078b6fc: shr r9, cl
    r9 = t177;

    // 0x14078b6ff: xor r9, r8
    r9 = t178;

    // 0x14078b702: imul r9, rdx
    r9 = t179;

    // 0x14078b706: xor r9, rax
    r9 = t180;

    // 0x14078b709: sub r9, rdi
    r9 = t181;

    // 0x14078b70c: sub r9, r14
    r9 = t182;

    // 0x14078b719: add rsi, r9
    rsi = t183;

    // 0x14078b71c: movzx eax, bl
    rax = t184;

    // 0x14078b71f: and r13d, eax
    r13 = t185;

    // 0x14078b72c: mov r12, r15
    r12 = v5219;

    // 0x14078b72f: mov r9, r15
    r9 = v5219;

    // 0x14078b732: xor r9, r8
    r9 = v6127;

    // 0x14078b739: mov rcx, r9
    rcx = v6140;

    // 0x14078b740: mov rax, r9
    rax = v6140;

    // 0x14078b757: mov rbx, r15
    rbx = v5219;

    // 0x14078b75a: xor rbx, r11
    rbx = v6176;

    // 0x14078b761: mov rcx, rbx
    rcx = v6187;

    // 0x14078b768: mov r9, rbx
    r9 = v6187;

    // 0x14078b78a: mov r11, r15
    r11 = v5219;

    // 0x14078b78d: xor r11, r8
    r11 = v6238;

    // 0x14078b794: mov rcx, r11
    rcx = v6249;

    // 0x14078b79b: mov rbx, r11
    rbx = v6249;

    // 0x14078b7c9: imul rsi, r13
    rsi = t186;

    // 0x14078b7cd: mov r8, r10
    r8 = v5909;

    // 0x14078b7dc: mov r10, qword ptr [rbp - 0x68]
    r10 = v3015;

    // 0x14078b7e3: lea rdx, [r14 + rsi]
    rdx = t187;

    // 0x14078b7e7: add rdx, rdi
    rdx = t188;

    // 0x14078b7f4: sub r15, rdx
    r15 = t189;

    // 0x14078b813: mov r11, r12
    r11 = v6129;

    // 0x14078b816: xor r11, r8
    r11 = v6390;

    // 0x14078b81d: mov rcx, r11
    rcx = v6401;

    // 0x14078b824: mov rbx, r11
    rbx = v6401;

    // 0x14078b84b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4251;

    // 0x14078b84f: mov r8, qword ptr [rbp - 0x58]
    r8 = v4179;

    // 0x14078b862: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4760;

    // 0x14078b866: mov r8, qword ptr [rbp - 0x80]
    r8 = v5062;

    // 0x14078b86a: lea ecx, [r8 + rcx - 0x7f840000]
    rcx = t190;

    // 0x14078b884: mov rbx, r12
    rbx = v6129;

    // 0x14078b887: xor rbx, r8
    rbx = v6509;

    // 0x14078b88e: mov rcx, rbx
    rcx = v6520;

    // 0x14078b895: mov r12, rbx
    r12 = v6520;

    // 0x14078b8a9: sub r12, rdi
    r12 = t191;

    // 0x14078b8ac: sub r12, r14
    r12 = t192;

    // 0x14078b8af: sub r12, rsi
    r12 = t193;

    // 0x14078b8b2: sub r12, r15
    r12 = v6583;

    // 0x14078b8bf: add rcx, r12
    rcx = t194;

    // 0x14078b8c5: mov r9, r10
    r9 = v6507;

    // 0x14078b8cb: add rdx, qword ptr [rbp - 0xc8]
    rdx = t195;

    // 0x14078b8d2: add rdx, r15
    rdx = v6620;

    // 0x14078b8e7: add rdx, rax
    rdx = t196;

    // 0x14078b8ef: add rdx, rax
    rdx = t197;

    // 0x14078b8f2: add rdx, rcx
    rdx = v6663;

    // 0x14078b8f9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5197;

    // 0x14078b8fd: mov r12, qword ptr [rbp - 0x10]
    r12 = v5348;

    // 0x14078b901: or rcx, r12
    rcx = t198;

    // 0x14078b908: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5679;

    // 0x14078b90f: or rcx, r8
    rcx = v6694;

    // 0x14078b912: mov rsi, qword ptr [rbp - 0x70]
    rsi = t199;

    // 0x14078b916: imul rcx, rsi
    rcx = t200;

    // 0x14078b924: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x14078b932: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4022;

    // 0x14078b93c: sub rax, rcx
    rax = t201;

    // 0x14078b949: add rdx, rax
    rdx = t202;

    // 0x14078b956: mov r10, qword ptr [rbp - 0x18]
    r10 = v3502;

    // 0x14078b95e: sub rsi, rcx
    rsi = t203;

    // 0x14078b961: add rcx, rax
    rcx = t204;

    // 0x14078b964: mov r14, qword ptr [rbp - 0x30]
    r14 = v5921;

    // 0x14078b968: imul rdx, r14
    rdx = v6766;

    // 0x14078b96c: add rcx, rdx
    rcx = t205;

    // 0x14078b96f: sub rsi, rdx
    rsi = t206;

    // 0x14078b972: mov r15, qword ptr [rbp - 0x28]
    r15 = v6364;

    // 0x14078b976: or r9, r15
    r9 = v6820;

    // 0x14078b979: mov rdx, r9
    rdx = v6822;

    // 0x14078b983: or rdx, r13
    rdx = v6120;

    // 0x14078b986: imul rsi, rdx
    rsi = t207;

    // 0x14078b98a: add rsi, rcx
    rsi = t208;

    // 0x14078b9ab: xor rdx, qword ptr [rbp - 0x98]
    rdx = t209;

    // 0x14078b9bc: imul rcx, rdx
    rcx = t210;

    // 0x14078b9c0: add rcx, rbx
    rcx = t211;

    // 0x14078b9d0: mov rsi, r10
    rsi = v6776;

    // 0x14078b9d7: mov r10, rdx
    r10 = v6923;

    // 0x14078b9e8: imul rcx, r12
    rcx = v6904;

    // 0x14078b9ec: add rax, rcx
    rax = t212;

    // 0x14078b9ef: sub r10, rcx
    r10 = t213;

    // 0x14078b9f2: sub rdx, rcx
    rdx = t214;

    // 0x14078b9f5: mov rcx, r13
    rcx = v6120;

    // 0x14078b9f8: or rcx, r14
    rcx = t215;

    // 0x14078ba02: mov rbx, r14
    rbx = v6798;

    // 0x14078ba05: mov rsi, rcx
    rsi = v6965;

    // 0x14078ba08: or rsi, r8
    rsi = v6985;

    // 0x14078ba0b: mov rcx, rsi
    rcx = v6987;

    // 0x14078ba0e: mov r11, rsi
    r11 = v6987;

    // 0x14078ba15: imul rcx, r10
    rcx = t216;

    // 0x14078ba19: add rax, rcx
    rax = t217;

    // 0x14078ba1c: sub rdx, rcx
    rdx = t218;

    // 0x14078ba1f: sub r10, rcx
    r10 = t219;

    // 0x14078ba22: mov rdi, r15
    rdi = v6820;

    // 0x14078ba29: add rax, rdx
    rax = v7013;

    // 0x14078ba2c: mov rcx, r10
    rcx = v7029;

    // 0x14078ba2f: sub rcx, rdx
    rcx = v7051;

    // 0x14078ba32: mov r15, qword ptr [rbp - 0x20]
    r15 = v6613;

    // 0x14078ba3a: add rcx, rax
    rcx = v7043;

    // 0x14078ba4e: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3515;

    // 0x14078ba55: mov rax, rsi
    rax = v7088;

    // 0x14078ba58: imul rax, r14
    rax = t220;

    // 0x14078ba6e: add rcx, rax
    rcx = t221;

    // 0x14078ba7b: add rdx, rcx
    rdx = t222;

    // 0x14078ba88: imul rax, rsi
    rax = t223;

    // 0x14078ba8f: imul r14, rsi
    r14 = t224;

    // 0x14078ba9d: imul rcx, rsi
    rcx = t225;

    // 0x14078baa1: imul rdx, r12
    rdx = v7112;

    // 0x14078baa5: add rax, rdx
    rax = t226;

    // 0x14078baa8: sub r14, rdx
    r14 = t227;

    // 0x14078baab: sub rcx, rdx
    rcx = t228;

    // 0x14078baae: mov rdx, r11
    rdx = v6996;

    // 0x14078bab1: imul rdx, r14
    rdx = t229;

    // 0x14078bab5: add rax, rdx
    rax = t230;

    // 0x14078bab8: sub rcx, rdx
    rcx = t231;

    // 0x14078babb: sub r14, rdx
    r14 = t232;

    // 0x14078bac2: add rax, rcx
    rax = v7177;

    // 0x14078bac5: sub r14, rcx
    r14 = v7193;

    // 0x14078bacc: add r14, rax
    r14 = v7205;

    // 0x14078bacf: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3528;

    // 0x14078bad6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3134;

    // 0x14078badd: sub rcx, rdx
    rcx = t233;

    // 0x14078baeb: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2835;

    // 0x14078baf2: or r12, rdi
    r12 = v7256;

    // 0x14078baf5: or r12, rbx
    r12 = v6983;

    // 0x14078baf8: or r12, r8
    r12 = v7265;

    // 0x14078bafb: mov r11, r8
    r11 = v6712;

    // 0x14078bafe: or r12, r9
    r12 = v7272;

    // 0x14078bb01: or r12, r13
    r12 = t234;

    // 0x14078bb04: mov r9, r13
    r9 = v6120;

    // 0x14078bb07: imul rcx, r12
    rcx = t235;

    // 0x14078bb0b: add rcx, rdx
    rcx = t236;

    // 0x14078bb1f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x14078bb26: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3554;

    // 0x14078bb3a: mov r8, qword ptr [rbp - 0x128]
    r8 = v3541;

    // 0x14078bb66: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5389;

    // 0x14078bb73: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2944;

    // 0x14078bb7f: or rdi, rsi
    rdi = v7407;

    // 0x14078bb82: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3015;

    // 0x14078bb88: or rdi, rsi
    rdi = v7423;

    // 0x14078bb8b: or rdi, r15
    rdi = v7439;

    // 0x14078bb8e: mov rax, r13
    rax = v7391;

    // 0x14078bb98: or rax, r9
    rax = v7295;

    // 0x14078bb9b: or rax, rdi
    rax = t237;

    // 0x14078bb9e: mov rsi, rax
    rsi = v7473;

    // 0x14078bba1: mul rdx
    rax = t238;
    rdx = t239;

    // 0x14078bba4: imul r8, rsi
    r8 = t240;

    // 0x14078bba8: add rdx, r8
    rdx = t241;

    // 0x14078bbab: add rax, rcx
    rax = t242;

    // 0x14078bbae: adc rdx, r10
    rdx = t243;

    // 0x14078bbbb: add rcx, rax
    rcx = t244;

    // 0x14078bbcc: adc rax, rdx
    rax = t245;

    // 0x14078bbdd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3223;

    // 0x14078bbf2: mov rcx, rdx
    rcx = v7559;

    // 0x14078bbf5: mov rsi, rdx
    rsi = v7559;

    // 0x14078bc06: imul r15, qword ptr [rbp - 0x50]
    r15 = t246;

    // 0x14078bc0b: add r15, rcx
    r15 = v7577;

    // 0x14078bc0e: mov r13, qword ptr [rbp - 0x10]
    r13 = v5348;

    // 0x14078bc12: imul r15, r13
    r15 = v7581;

    // 0x14078bc16: add rax, r15
    rax = v7591;

    // 0x14078bc20: sub r8, r15
    r8 = t247;

    // 0x14078bc23: mov rdx, r8
    rdx = v7614;

    // 0x14078bc2a: add r15, rdx
    r15 = v7591;

    // 0x14078bc2d: sub rcx, r15
    rcx = t248;

    // 0x14078bc30: add rcx, qword ptr [rbp - 0x140]
    rcx = t249;

    // 0x14078bc37: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7644;

    // 0x14078bc3c: add rdx, rcx
    rdx = v7652;

    // 0x14078bc3f: add rax, rdx
    rax = t250;

    // 0x14078bc42: sub r8, rdx
    r8 = t251;

    // 0x14078bc53: sub rdx, r15
    rdx = t248;

    // 0x14078bc56: sub rdx, rcx
    rdx = t252;

    // 0x14078bc59: mov rcx, r8
    rcx = v7672;

    // 0x14078bc5c: imul rcx, r9
    rcx = t253;

    // 0x14078bc60: add rax, rcx
    rax = t254;

    // 0x14078bc63: sub rdx, rcx
    rdx = t255;

    // 0x14078bc66: sub r8, rcx
    r8 = t256;

    // 0x14078bc69: mov r11, qword ptr [rbp - 0x28]
    r11 = v6364;

    // 0x14078bc71: add rax, rdx
    rax = v7708;

    // 0x14078bc74: sub r8, rdx
    r8 = v7724;

    // 0x14078bc77: mov r10, qword ptr [rbp - 0x20]
    r10 = v6613;

    // 0x14078bc7f: add r8, rax
    r8 = v7738;

    // 0x14078bc8c: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x14078bca0: mov r9, qword ptr [rbp - 0x98]
    r9 = v3580;

    // 0x14078bca7: xor rdx, r9
    rdx = t257;

    // 0x14078bcb4: imul rcx, rdx
    rcx = t258;

    // 0x14078bcc2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3567;

    // 0x14078bcc9: mov rax, rdx
    rax = v7806;

    // 0x14078bccc: imul rax, rsi
    rax = t259;

    // 0x14078bcd0: add rcx, rax
    rcx = t260;

    // 0x14078bcdd: imul rax, rdx
    rax = t261;

    // 0x14078bce4: imul rsi, rdx
    rsi = t262;

    // 0x14078bcf2: imul rdi, rdx
    rdi = t263;

    // 0x14078bcf6: imul rcx, r13
    rcx = v7814;

    // 0x14078bcfa: add rax, rcx
    rax = t264;

    // 0x14078bcfd: sub rsi, rcx
    rsi = t265;

    // 0x14078bd00: sub rdi, rcx
    rdi = t266;

    // 0x14078bd03: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6987;

    // 0x14078bd07: mov rcx, rbx
    rcx = v7873;

    // 0x14078bd0a: imul rcx, rsi
    rcx = t267;

    // 0x14078bd0e: add rax, rcx
    rax = t268;

    // 0x14078bd11: sub rdi, rcx
    rdi = t269;

    // 0x14078bd14: sub rsi, rcx
    rsi = t270;

    // 0x14078bd1b: add rax, rdi
    rax = v7881;

    // 0x14078bd1e: sub rsi, rdi
    rsi = v7897;

    // 0x14078bd25: add rsi, rax
    rsi = v7909;

    // 0x14078bd35: mov rcx, r9
    rcx = v7789;

    // 0x14078bd38: sub rcx, rax
    rcx = t271;

    // 0x14078bd45: add rdi, rcx
    rdi = t272;

    // 0x14078bd48: imul rdi, r12
    rdi = t273;

    // 0x14078bd59: add rcx, rdi
    rcx = t274;

    // 0x14078bd7c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3593;

    // 0x14078bd83: mov rdi, rcx
    rdi = v8007;

    // 0x14078bd86: imul rdi, rdx
    rdi = t275;

    // 0x14078bd8a: add rdi, rax
    rdi = t276;

    // 0x14078bd97: add rax, rdi
    rax = t277;

    // 0x14078bda4: imul r15, rcx
    r15 = t278;

    // 0x14078bda8: imul rax, r13
    rax = v8025;

    // 0x14078bdac: add r15, rax
    r15 = t279;

    // 0x14078bdb2: imul rdx, rcx
    rdx = t280;

    // 0x14078bdb6: sub rdx, rax
    rdx = t281;

    // 0x14078bdc3: imul rdi, rcx
    rdi = t282;

    // 0x14078bdc7: sub rdi, rax
    rdi = t283;

    // 0x14078bdca: mov rax, rbx
    rax = v7873;

    // 0x14078bdcd: imul rax, rdx
    rax = t284;

    // 0x14078bdd1: add r15, rax
    r15 = t285;

    // 0x14078bdd4: sub rdi, rax
    rdi = t286;

    // 0x14078bdd7: sub rdx, rax
    rdx = t287;

    // 0x14078bdde: add r15, rdi
    r15 = v8090;

    // 0x14078bde1: sub rdx, rdi
    rdx = v8106;

    // 0x14078bde8: add rdx, r15
    rdx = v8118;

    // 0x14078bdeb: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6476;

    // 0x14078be13: mov r13, qword ptr [rbp - 0x148]
    r13 = v4158;

    // 0x14078be1a: or r12, r13
    r12 = t288;

    // 0x14078be1d: mov r10d, ecx
    r10 = t289;

    // 0x14078be20: lea r15, [r10 + r13]
    r15 = t290;

    // 0x14078be24: add r15, r9
    r15 = t291;

    // 0x14078be27: sub r15, r12
    r15 = t292;

    // 0x14078be2a: add r9, r13
    r9 = t293;

    // 0x14078be2d: add r9, 0x3717ce75
    r9 = t294;

    // 0x14078be34: mov rdi, r9
    rdi = v8230;

    // 0x14078be37: sub rdi, r12
    rdi = t295;

    // 0x14078be3a: mov r11d, edi
    r11 = t296;

    // 0x14078be3d: and r11d, ecx
    r11 = t297;

    // 0x14078be40: add r15, rax
    r15 = t298;

    // 0x14078be43: mov rcx, r15
    rcx = v8259;

    // 0x14078be46: sub r15, r11
    r15 = t299;

    // 0x14078be53: mov r12, qword ptr [rbp - 0x78]
    r12 = v3595;

    // 0x14078be57: imul r12, r11
    r12 = t300;

    // 0x14078be65: and rcx, rbx
    rcx = t301;

    // 0x14078be6d: seta al
    rax = t302;

    // 0x14078be70: and r15, rbx
    r15 = t303;

    // 0x14078be78: seta bl
    rbx = t304;

    // 0x14078be7e: adc eax, 0
    rax = t305;

    // 0x14078be8b: mov r10, qword ptr [rbp - 0x160]
    r10 = v3714;

    // 0x14078be92: mov r13, qword ptr [rbp - 0x50]
    r13 = v6494;

    // 0x14078be9d: mov r9, qword ptr [rbp - 0x158]
    r9 = v2673;

    // 0x14078bea4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6671;

    // 0x14078beab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6853;

    // 0x14078beb3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7067;

    // 0x14078bec2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7301;

    // 0x14078bed0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7538;

    // 0x14078bedb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7517;

    // 0x14078bef4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7980;

    // 0x14078bf06: sbb eax, ebx
    rax = t306;

    // 0x14078bf08: shl rax, 0x25
    rax = t307;

    // 0x14078bf0c: or rax, r15
    rax = t308;

    // 0x14078bf19: imul rcx, rax
    rcx = t309;

    // 0x14078bf1d: add rcx, r12
    rcx = t310;

    // 0x14078bf23: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3595;

    // 0x14078bf27: imul r11, rdx
    r11 = t311;

    // 0x14078bf35: imul rax, rdx
    rax = t312;

    // 0x14078bf39: mov r14, qword ptr [rbp - 0x10]
    r14 = v5348;

    // 0x14078bf3d: imul rcx, r14
    rcx = v8539;

    // 0x14078bf41: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4867;

    // 0x14078bf48: add rdx, rcx
    rdx = t313;

    // 0x14078bf4b: sub r11, rcx
    r11 = t314;

    // 0x14078bf4e: sub rax, rcx
    rax = t315;

    // 0x14078bf51: mov rcx, r11
    rcx = v8582;

    // 0x14078bf54: mov r15, qword ptr [rbp - 0x18]
    r15 = v6987;

    // 0x14078bf58: imul rcx, r15
    rcx = t316;

    // 0x14078bf5c: add rdx, rcx
    rdx = t317;

    // 0x14078bf5f: sub rax, rcx
    rax = t318;

    // 0x14078bf62: sub r11, rcx
    r11 = t319;

    // 0x14078bf65: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6364;

    // 0x14078bf6d: add rdx, rax
    rdx = v8606;

    // 0x14078bf70: sub r11, rax
    r11 = v8622;

    // 0x14078bf73: mov r10, qword ptr [rbp - 0x20]
    r10 = v6613;

    // 0x14078bf7b: add r11, rdx
    r11 = v8636;

    // 0x14078bf8f: mov r8, qword ptr [rbp - 0x90]
    r8 = v3134;

    // 0x14078bf96: imul rax, r8
    rax = t320;

    // 0x14078bfa4: mov rsi, r8
    rsi = v8679;

    // 0x14078bfa7: imul rsi, rdx
    rsi = t321;

    // 0x14078bfab: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2807;

    // 0x14078bfb8: imul rdx, r8
    rdx = t322;

    // 0x14078bfc6: imul rdi, r8
    rdi = t323;

    // 0x14078bfca: shr r8, cl
    r8 = t324;

    // 0x14078bfd7: imul rcx, r8
    rcx = t325;

    // 0x14078bfdb: add rcx, rsi
    rcx = t326;

    // 0x14078bfde: imul rcx, r14
    rcx = v8740;

    // 0x14078bfe2: add rax, rcx
    rax = t327;

    // 0x14078bfe5: sub rdx, rcx
    rdx = t328;

    // 0x14078bfe8: sub rdi, rcx
    rdi = t329;

    // 0x14078bfeb: mov rcx, r15
    rcx = v8600;

    // 0x14078bfee: imul rcx, rdx
    rcx = t330;

    // 0x14078bff2: add rax, rcx
    rax = t331;

    // 0x14078bff5: sub rdi, rcx
    rdi = t332;

    // 0x14078bff8: sub rdx, rcx
    rdx = t333;

    // 0x14078bfff: add rax, rdi
    rax = v8782;

    // 0x14078c002: sub rdx, rdi
    rdx = v8798;

    // 0x14078c009: mov r11, r10
    r11 = v8652;

    // 0x14078c00c: add rdx, rax
    rdx = v8810;

    // 0x14078c016: mov rdx, r14
    rdx = v8566;

    // 0x14078c019: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5921;

    // 0x14078c01d: or rsi, r14
    rsi = v8853;

    // 0x14078c020: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5679;

    // 0x14078c027: or rsi, rdi
    rsi = v8855;

    // 0x14078c02a: or rsi, qword ptr [rbp - 0xf0]
    rsi = v8864;

    // 0x14078c031: or rsi, qword ptr [rbp - 0x60]
    rsi = t334;

    // 0x14078c035: or rsi, qword ptr [rbp - 0xd8]
    rsi = t335;

    // 0x14078c03c: mov rax, qword ptr [rbp - 0x98]
    rax = v3580;

    // 0x14078c043: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3608;

    // 0x14078c04a: sub rcx, rax
    rcx = t336;

    // 0x14078c04d: imul rsi, rcx
    rsi = t337;

    // 0x14078c051: add rsi, rax
    rsi = t338;

    // 0x14078c065: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5080;

    // 0x14078c06c: sub rax, rcx
    rax = t339;

    // 0x14078c06f: imul rdx, rax
    rdx = v8931;

    // 0x14078c073: add rcx, rdx
    rcx = t340;

    // 0x14078c076: mov rsi, rdx
    rsi = v8939;

    // 0x14078c079: mov r8, qword ptr [rbp - 0x100]
    r8 = v5631;

    // 0x14078c080: sub r8, rcx
    r8 = t341;

    // 0x14078c083: mov rdx, rcx
    rdx = v8943;

    // 0x14078c090: add rcx, r8
    rcx = t342;

    // 0x14078c093: sub rax, rsi
    rax = t343;

    // 0x14078c096: add rdx, qword ptr [rbp - 0xc8]
    rdx = t344;

    // 0x14078c0a1: mov rsi, rdi
    rsi = v8862;

    // 0x14078c0a4: sub rax, rcx
    rax = v8975;

    // 0x14078c0a7: add rdx, rcx
    rdx = v8983;

    // 0x14078c0b4: add rcx, rdx
    rcx = t345;

    // 0x14078c0bb: add rcx, rax
    rcx = v9015;

    // 0x14078c0d7: mov r10, qword ptr [rbp - 0x80]
    r10 = v6694;

    // 0x14078c0db: imul rdi, r10
    rdi = t346;

    // 0x14078c0e9: add rax, rdi
    rax = t347;

    // 0x14078c0f0: sub rdi, rax
    rdi = v9060;

    // 0x14078c0fd: lea rdx, [rdi + rcx]
    rdx = t348;

    // 0x14078c101: imul rdx, qword ptr [rbp - 0x88]
    rdx = t349;

    // 0x14078c109: mov rsi, r10
    rsi = v9058;

    // 0x14078c116: imul rsi, r10
    rsi = t350;

    // 0x14078c11a: sub rdi, rdx
    rdi = t351;

    // 0x14078c11d: add r10, rdi
    r10 = t352;

    // 0x14078c124: sub rdi, r10
    rdi = v9102;

    // 0x14078c127: add rdi, rcx
    rdi = t353;

    // 0x14078c12e: add rsi, qword ptr [rbp - 0xd0]
    rsi = t354;

    // 0x14078c135: add rsi, rax
    rsi = v9142;

    // 0x14078c138: add rsi, rdx
    rsi = t355;

    // 0x14078c13b: add rsi, r10
    rsi = v9158;

    // 0x14078c13e: add rsi, rdi
    rsi = v9166;

    // 0x14078c14b: add rax, rsi
    rax = t356;

    // 0x14078c14e: add rax, qword ptr [rbp - 0x58]
    rax = t357;

    // 0x14078c152: mov r12, r9
    r12 = v8373;

    // 0x14078c15c: pop rbp
    rbp = v2057;

    // 0x14042822e: mov rsp, r12
    rsp = v9200;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8388;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8401;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7225;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8425;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t358;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7760;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7929;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8486;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8138;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8658;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8832;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8908;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042823e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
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
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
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
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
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
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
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
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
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

    // 0x1404371bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401f52f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401f5307: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14078acef: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14078ad02: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x14078ad32: cmp r10, rax
    *(bytes<0>*)<sym> = 0x843f37b55eccfa89;

    // 0x14078ad3c: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2835;

    // 0x14078ad4f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x843f37b55eccfa8a;

    // 0x14078ad87: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2869;

    // 0x14078ad97: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x36361c7cf867f2fa;

    // 0x14078ada1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2944;

    // 0x14078add5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf91afaba2f18f774;

    // 0x14078addf: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3015;

    // 0x14078ae4c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t443;
    *(uint8_t*)0x7fff001feda6 = t444;
    *(uint8_t*)0x7fff001feda5 = t445;
    *(uint8_t*)0x7fff001feda4 = t446;
    *(uint8_t*)0x7fff001feda3 = t447;
    *(uint8_t*)0x7fff001feda2 = t448;
    *(uint8_t*)0x7fff001feda1 = t449;
    *(uint64_t*)0x7fff001feda0 = v3134;

    // 0x14078ae77: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x9c;
    *(uint8_t*)0x7fff001fedf6 = 0x58;
    *(uint8_t*)0x7fff001fedf5 = 0xa;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0x76;
    *(uint8_t*)0x7fff001fedf2 = 0xf8;
    *(uint8_t*)0x7fff001fedf1 = 0x88;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x14078ae99: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3223;

    // 0x14078af12: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078af1a: cmp r9, r11
    *(bytes<0>*)<sym> = v3315;

    // 0x14078af32: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x51;
    *(uint8_t*)0x7fff001fecf6 = 0x5a;
    *(uint8_t*)0x7fff001fecf5 = 0x8;
    *(uint8_t*)0x7fff001fecf4 = 0xd0;
    *(uint8_t*)0x7fff001fecf3 = 0x96;
    *(uint8_t*)0x7fff001fecf2 = 0x27;
    *(uint8_t*)0x7fff001fecf1 = 0xa3;
    *(uint64_t*)0x7fff001fecf0 = v3419;

    // 0x14078af6b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xd5;
    *(uint8_t*)0x7fff001fed6e = 0x44;
    *(uint8_t*)0x7fff001fed6d = 0x85;
    *(uint8_t*)0x7fff001fed6c = 0x1f;
    *(uint8_t*)0x7fff001fed6b = 0x5e;
    *(uint8_t*)0x7fff001fed6a = 0xfe;
    *(uint8_t*)0x7fff001fed69 = 0xd4;
    *(uint64_t*)0x7fff001fed68 = v3489;

    // 0x14078af77: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3502;

    // 0x14078af80: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t450;
    *(uint8_t*)0x7fff001fed2e = t451;
    *(uint8_t*)0x7fff001fed2d = t452;
    *(uint8_t*)0x7fff001fed2c = t453;
    *(uint8_t*)0x7fff001fed2b = t454;
    *(uint8_t*)0x7fff001fed2a = t455;
    *(uint8_t*)0x7fff001fed29 = t456;
    *(uint64_t*)0x7fff001fed28 = v3515;

    // 0x14078af8f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t457;
    *(uint8_t*)0x7fff001fed96 = t458;
    *(uint8_t*)0x7fff001fed95 = t459;
    *(uint8_t*)0x7fff001fed94 = t460;
    *(uint8_t*)0x7fff001fed93 = t461;
    *(uint8_t*)0x7fff001fed92 = t462;
    *(uint8_t*)0x7fff001fed91 = t463;
    *(uint64_t*)0x7fff001fed90 = v3528;

    // 0x14078af9e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3541;

    // 0x14078afad: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3554;

    // 0x14078afbc: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t464;
    *(uint8_t*)0x7fff001fece6 = t465;
    *(uint8_t*)0x7fff001fece5 = t466;
    *(uint8_t*)0x7fff001fece4 = t467;
    *(uint8_t*)0x7fff001fece3 = t468;
    *(uint8_t*)0x7fff001fece2 = t469;
    *(uint8_t*)0x7fff001fece1 = t470;
    *(uint64_t*)0x7fff001fece0 = v3567;

    // 0x14078afcb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v3580;

    // 0x14078afe2: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t478;
    *(uint8_t*)0x7fff001fedbe = t479;
    *(uint8_t*)0x7fff001fedbd = t480;
    *(uint8_t*)0x7fff001fedbc = t481;
    *(uint8_t*)0x7fff001fedbb = t482;
    *(uint8_t*)0x7fff001fedba = t483;
    *(uint8_t*)0x7fff001fedb9 = t484;
    *(uint64_t*)0x7fff001fedb8 = v3595;

    // 0x14078afee: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t485;
    *(uint8_t*)0x7fff001fecce = t486;
    *(uint8_t*)0x7fff001feccd = t487;
    *(uint8_t*)0x7fff001feccc = t488;
    *(uint8_t*)0x7fff001feccb = t489;
    *(uint8_t*)0x7fff001fecca = t490;
    *(uint8_t*)0x7fff001fecc9 = t491;
    *(uint64_t*)0x7fff001fecc8 = v3608;

    // 0x14078affa: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t492;
    *(uint8_t*)0x7fff001fedc6 = t493;
    *(uint8_t*)0x7fff001fedc5 = t494;
    *(uint8_t*)0x7fff001fedc4 = t495;
    *(uint8_t*)0x7fff001fedc3 = t496;
    *(uint8_t*)0x7fff001fedc2 = t497;
    *(uint8_t*)0x7fff001fedc1 = t498;
    *(uint64_t*)0x7fff001fedc0 = v3621;

    // 0x14078b008: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = t499;
    *(uint8_t*)0x7fff001ff00e = t500;
    *(uint8_t*)0x7fff001ff00d = t501;
    *(uint8_t*)0x7fff001ff00c = t502;
    *(uint8_t*)0x7fff001ff00b = t503;
    *(uint8_t*)0x7fff001ff00a = t504;
    *(uint8_t*)0x7fff001ff009 = t505;
    *(uint64_t*)0x7fff001ff008 = v3481;

    // 0x14078b019: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x14078b043: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xa4;
    *(uint8_t*)0x7fff001fecd6 = 0x4c;
    *(uint8_t*)0x7fff001fecd5 = 0x1f;
    *(uint8_t*)0x7fff001fecd4 = 0xc9;
    *(uint8_t*)0x7fff001fecd3 = 0x52;
    *(uint8_t*)0x7fff001fecd2 = 0xfe;
    *(uint8_t*)0x7fff001fecd1 = 0x20;
    *(uint64_t*)0x7fff001fecd0 = v3714;

    // 0x14078b09d: mov eax, edi
    *(bytes<0>*)<sym> = t506;

    // 0x14078b09f: xor eax, esi
    *(bytes<0>*)<sym> = t507;

    // 0x14078b0ae: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14078b0b8: or esi, eax
    *(bytes<0>*)<sym> = t508;

    // 0x14078b0ba: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t509;

    // 0x14078b0be: add edi, edx
    *(bytes<0>*)<sym> = t510;

    // 0x14078b0c0: sub edi, esi
    *(bytes<0>*)<sym> = t511;

    // 0x14078b0c2: add edx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x14078b0c4: add edx, 0x1134
    *(bytes<0>*)<sym> = t513;

    // 0x14078b0cd: sub edx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x14078b0d2: and edx, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x14078b0d5: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t516;
    *(uint8_t*)0x7fff001fed06 = t517;
    *(uint8_t*)0x7fff001fed05 = t518;
    *(uint8_t*)0x7fff001fed04 = t519;
    *(uint8_t*)0x7fff001fed03 = t520;
    *(uint8_t*)0x7fff001fed02 = t521;
    *(uint8_t*)0x7fff001fed01 = t522;
    *(uint64_t*)0x7fff001fed00 = v3593;

    // 0x14078b0de: sub esi, edx
    *(bytes<0>*)<sym> = t523;

    // 0x14078b0e0: add esi, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x14078b0ec: and esi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x14078b0ee: add esi, esi
    *(bytes<0>*)<sym> = t526;

    // 0x14078b0f0: neg edx
    *(bytes<0>*)<sym> = t527;

    // 0x14078b0f2: lea ecx, [rdi + rdx]
    *(bytes<0>*)<sym> = t528;

    // 0x14078b0f5: add ecx, 0x1dfa9
    *(bytes<0>*)<sym> = t529;

    // 0x14078b0fe: sub ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x14078b100: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t531;
    *(uint8_t*)0x7fff001fee02 = t532;
    *(uint8_t*)0x7fff001fee01 = t533;
    *(uint32_t*)0x7fff001fee00 = v3998;

    // 0x14078b11c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4022;

    // 0x14078b123: add qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t534;
    *(uint8_t*)0x7fff001fedc6 = t535;
    *(uint8_t*)0x7fff001fedc5 = t536;
    *(uint8_t*)0x7fff001fedc4 = t537;
    *(uint8_t*)0x7fff001fedc3 = t538;
    *(uint8_t*)0x7fff001fedc2 = t539;
    *(uint8_t*)0x7fff001fedc1 = t540;
    *(uint64_t*)0x7fff001fedc0 = t199;

    // 0x14078b12f: and r10d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x14078b137: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint8_t*)0x7fff001fed88 = 0xbf;
    *(uint32_t*)0x7fff001fed88 = 0x42bf;

    // 0x14078b144: and r12d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x14078b147: and r11d, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x14078b14a: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = t544;
    *(uint8_t*)0x7fff001fedd2 = t545;
    *(uint8_t*)0x7fff001fedd1 = t546;
    *(uint32_t*)0x7fff001fedd0 = v4099;

    // 0x14078b14e: and r8d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14078b151: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = t548;
    *(uint8_t*)0x7fff001fee0a = t549;
    *(uint8_t*)0x7fff001fee09 = t550;
    *(uint32_t*)0x7fff001fee08 = v4114;

    // 0x14078b155: and r14d, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14078b158: mov dword ptr [rbp - 0x10], r14d
    *(uint8_t*)0x7fff001fee23 = t552;
    *(uint8_t*)0x7fff001fee22 = t553;
    *(uint8_t*)0x7fff001fee21 = t554;
    *(uint32_t*)0x7fff001fee20 = v4129;

    // 0x14078b15c: mov r14d, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x14078b15f: shr r14d, 0x11
    *(bytes<0>*)<sym> = t556;

    // 0x14078b167: not r9d
    *(bytes<0>*)<sym> = t557;

    // 0x14078b16a: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t558;
    *(uint8_t*)0x7fff001fecee = t559;
    *(uint8_t*)0x7fff001feced = t560;
    *(uint8_t*)0x7fff001fecec = t561;
    *(uint8_t*)0x7fff001feceb = t562;
    *(uint8_t*)0x7fff001fecea = t563;
    *(uint8_t*)0x7fff001fece9 = t564;
    *(uint64_t*)0x7fff001fece8 = v4158;

    // 0x14078b171: shr r9d, 0x11
    *(bytes<0>*)<sym> = t565;

    // 0x14078b179: lea ebx, [r9 + r14]
    *(bytes<0>*)<sym> = t566;

    // 0x14078b182: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4179;

    // 0x14078b18b: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x318b;

    // 0x14078b198: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078b1a3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4251;

    // 0x14078b1a7: add ebx, edx
    *(bytes<0>*)<sym> = t567;

    // 0x14078b1c9: cmp r10d, r12d
    *(bytes<0>*)<sym> = t568;

    // 0x14078b1d2: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x17b96;

    // 0x14078b1de: add edi, r10d
    *(bytes<0>*)<sym> = t569;

    // 0x14078b1e7: and edi, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x14078b1f1: cmp r10d, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x14078b20b: or r11d, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x14078b20e: add ebx, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x14078b211: sub ebx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x14078b213: sub ebx, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x14078b215: cmp edi, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x14078b218: lea eax, [r9 + rax + 0x3c7]
    *(bytes<0>*)<sym> = t577;

    // 0x14078b224: add eax, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x14078b227: sub eax, esi
    *(bytes<0>*)<sym> = t579;

    // 0x14078b229: sub eax, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x14078b22b: sub ebx, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x14078b22e: sub eax, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x14078b231: sub eax, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x14078b234: and eax, r14d
    *(bytes<0>*)<sym> = t584;

    // 0x14078b23c: shr ecx, 0x10
    *(bytes<0>*)<sym> = t585;

    // 0x14078b23f: cmp edi, edx
    *(bytes<0>*)<sym> = t586;

    // 0x14078b247: mov edx, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x14078b249: sub edx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x14078b24b: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t589;

    // 0x14078b24e: add ecx, 0x78e
    *(bytes<0>*)<sym> = t590;

    // 0x14078b259: and ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x14078b25e: and edi, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x14078b264: cmp edx, edi
    *(bytes<0>*)<sym> = t593;

    // 0x14078b26a: cmp edx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x14078b270: sub ebx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x14078b272: sub ebx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x14078b274: add ebx, 0x1f52
    *(bytes<0>*)<sym> = t597;

    // 0x14078b27c: shl eax, 0x11
    *(bytes<0>*)<sym> = t598;

    // 0x14078b27f: or eax, edi
    *(bytes<0>*)<sym> = t599;

    // 0x14078b281: and eax, 0x3ffff
    *(bytes<0>*)<sym> = t600;

    // 0x14078b286: shr ebx, 1
    *(bytes<0>*)<sym> = t601;

    // 0x14078b288: imul ecx, ebx, 0xd0ec0000
    *(bytes<0>*)<sym> = t602;

    // 0x14078b28e: imul eax, eax, 0x4d52f43b
    *(bytes<0>*)<sym> = t603;

    // 0x14078b294: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t604;

    // 0x14078b297: add ecx, eax
    *(bytes<0>*)<sym> = t605;

    // 0x14078b299: add ecx, 0x91fb
    *(bytes<0>*)<sym> = t606;

    // 0x14078b2a6: and eax, esi
    *(bytes<0>*)<sym> = t607;

    // 0x14078b2a8: and ecx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x14078b2aa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t609;
    *(uint8_t*)0x7fff001fede6 = t610;
    *(uint8_t*)0x7fff001fede5 = t611;
    *(uint8_t*)0x7fff001fede4 = t612;
    *(uint8_t*)0x7fff001fede3 = t613;
    *(uint8_t*)0x7fff001fede2 = t614;
    *(uint8_t*)0x7fff001fede1 = t615;
    *(uint64_t*)0x7fff001fede0 = v4760;

    // 0x14078b2ae: shr edx, 0x11
    *(bytes<0>*)<sym> = t616;

    // 0x14078b2b1: cmp ecx, eax
    *(bytes<0>*)<sym> = t617;

    // 0x14078b36d: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t618;
    *(uint8_t*)0x7fff001fed1e = t619;
    *(uint8_t*)0x7fff001fed1d = t620;
    *(uint8_t*)0x7fff001fed1c = t621;
    *(uint8_t*)0x7fff001fed1b = t622;
    *(uint8_t*)0x7fff001fed1a = t623;
    *(uint8_t*)0x7fff001fed19 = t624;
    *(uint64_t*)0x7fff001fed18 = v4867;

    // 0x14078b3a6: shl ebx, 0x11
    *(bytes<0>*)<sym> = t625;

    // 0x14078b3a9: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t626;
    *(uint8_t*)0x7fff001fedb6 = t627;
    *(uint8_t*)0x7fff001fedb5 = t628;
    *(uint8_t*)0x7fff001fedb4 = t629;
    *(uint8_t*)0x7fff001fedb3 = t630;
    *(uint8_t*)0x7fff001fedb2 = t631;
    *(uint8_t*)0x7fff001fedb1 = t632;
    *(uint64_t*)0x7fff001fedb0 = v5062;

    // 0x14078b3b0: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t633;
    *(uint8_t*)0x7fff001fecfe = t634;
    *(uint8_t*)0x7fff001fecfd = t635;
    *(uint8_t*)0x7fff001fecfc = t636;
    *(uint8_t*)0x7fff001fecfb = t637;
    *(uint8_t*)0x7fff001fecfa = t638;
    *(uint8_t*)0x7fff001fecf9 = t639;
    *(uint64_t*)0x7fff001fecf8 = v5080;

    // 0x14078b406: cmp r9, rcx
    *(bytes<0>*)<sym> = t640;

    // 0x14078b411: and ecx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x14078b416: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t642;
    *(uint8_t*)0x7fff001fedd6 = t643;
    *(uint8_t*)0x7fff001fedd5 = t644;
    *(uint8_t*)0x7fff001fedd4 = t645;
    *(uint8_t*)0x7fff001fedd3 = t646;
    *(uint8_t*)0x7fff001fedd2 = t647;
    *(uint8_t*)0x7fff001fedd1 = t648;
    *(uint64_t*)0x7fff001fedd0 = v5197;

    // 0x14078b49b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5348;

    // 0x14078b4b3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa62e4328152d1d28;

    // 0x14078b4bd: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5389;

    // 0x14078b4fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe4cef7dc5b2dc594;

    // 0x14078b504: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14078b54c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x22a08b5bc8773b37;

    // 0x14078b556: mov dword ptr [rbp - 0xa4], edi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14078b58b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x8e;
    *(uint8_t*)0x7fff001fed36 = 0xdd;
    *(uint8_t*)0x7fff001fed35 = 0xd0;
    *(uint8_t*)0x7fff001fed34 = 0x86;
    *(uint8_t*)0x7fff001fed33 = 0x3c;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0x36;
    *(uint64_t*)0x7fff001fed30 = v5631;

    // 0x14078b5ae: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5679;

    // 0x14078b686: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5921;

    // 0x14078b6d3: cmp r9, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x14078b71c: movzx eax, bl
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x14078b71f: and r13d, eax
    *(bytes<0>*)<sym> = t652;

    // 0x14078b7d6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x14078b7fb: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6364;

    // 0x14078b848: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x289713e6bed1b4de;

    // 0x14078b85b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x68;
    *(uint64_t*)0x7fff001fed48 = v6476;

    // 0x14078b86a: lea ecx, [r8 + rcx - 0x7f840000]
    *(bytes<0>*)<sym> = t653;

    // 0x14078b872: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t654;
    *(uint8_t*)0x7fff001fede6 = t655;
    *(uint8_t*)0x7fff001fede5 = t656;
    *(uint8_t*)0x7fff001fede4 = t657;
    *(uint8_t*)0x7fff001fede3 = t658;
    *(uint8_t*)0x7fff001fede2 = t659;
    *(uint8_t*)0x7fff001fede1 = t660;
    *(uint64_t*)0x7fff001fede0 = v6494;

    // 0x14078b8d9: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6613;

    // 0x14078b8f5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t661;
    *(uint8_t*)0x7fff001fedde = t662;
    *(uint8_t*)0x7fff001feddd = t663;
    *(uint8_t*)0x7fff001feddc = t664;
    *(uint8_t*)0x7fff001feddb = t665;
    *(uint8_t*)0x7fff001fedda = t666;
    *(uint8_t*)0x7fff001fedd9 = t667;
    *(uint64_t*)0x7fff001fedd8 = v6671;

    // 0x14078b904: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t668;
    *(uint8_t*)0x7fff001fedb6 = t669;
    *(uint8_t*)0x7fff001fedb5 = t670;
    *(uint8_t*)0x7fff001fedb4 = t671;
    *(uint8_t*)0x7fff001fedb3 = t672;
    *(uint8_t*)0x7fff001fedb2 = t673;
    *(uint8_t*)0x7fff001fedb1 = t674;
    *(uint64_t*)0x7fff001fedb0 = v6694;

    // 0x14078b97c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6822;

    // 0x14078b98d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t675;
    *(uint8_t*)0x7fff001fedc6 = t676;
    *(uint8_t*)0x7fff001fedc5 = t677;
    *(uint8_t*)0x7fff001fedc4 = t678;
    *(uint8_t*)0x7fff001fedc3 = t679;
    *(uint8_t*)0x7fff001fedc2 = t680;
    *(uint8_t*)0x7fff001fedc1 = t681;
    *(uint64_t*)0x7fff001fedc0 = v6853;

    // 0x14078b9fb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t682;
    *(uint8_t*)0x7fff001fedae = t683;
    *(uint8_t*)0x7fff001fedad = t684;
    *(uint8_t*)0x7fff001fedac = t685;
    *(uint8_t*)0x7fff001fedab = t686;
    *(uint8_t*)0x7fff001fedaa = t687;
    *(uint8_t*)0x7fff001feda9 = t688;
    *(uint64_t*)0x7fff001feda8 = v6965;

    // 0x14078ba11: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t689;
    *(uint8_t*)0x7fff001fee1e = t690;
    *(uint8_t*)0x7fff001fee1d = t691;
    *(uint8_t*)0x7fff001fee1c = t692;
    *(uint8_t*)0x7fff001fee1b = t693;
    *(uint8_t*)0x7fff001fee1a = t694;
    *(uint8_t*)0x7fff001fee19 = t695;
    *(uint64_t*)0x7fff001fee18 = v6987;

    // 0x14078ba3d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t696;
    *(uint8_t*)0x7fff001fed56 = t697;
    *(uint8_t*)0x7fff001fed55 = t698;
    *(uint8_t*)0x7fff001fed54 = t699;
    *(uint8_t*)0x7fff001fed53 = t700;
    *(uint8_t*)0x7fff001fed52 = t701;
    *(uint8_t*)0x7fff001fed51 = t702;
    *(uint64_t*)0x7fff001fed50 = v7067;

    // 0x14078bb0e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t703;
    *(uint8_t*)0x7fff001fed96 = t704;
    *(uint8_t*)0x7fff001fed95 = t705;
    *(uint8_t*)0x7fff001fed94 = t706;
    *(uint8_t*)0x7fff001fed93 = t707;
    *(uint8_t*)0x7fff001fed92 = t708;
    *(uint8_t*)0x7fff001fed91 = t709;
    *(uint64_t*)0x7fff001fed90 = v7301;

    // 0x14078bb91: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t710;
    *(uint8_t*)0x7fff001fed5e = t711;
    *(uint8_t*)0x7fff001fed5d = t712;
    *(uint8_t*)0x7fff001fed5c = t713;
    *(uint8_t*)0x7fff001fed5b = t714;
    *(uint8_t*)0x7fff001fed5a = t715;
    *(uint8_t*)0x7fff001fed59 = t716;
    *(uint64_t*)0x7fff001fed58 = v7295;

    // 0x14078bbbe: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t717;
    *(uint8_t*)0x7fff001fedfe = t718;
    *(uint8_t*)0x7fff001fedfd = t719;
    *(uint8_t*)0x7fff001fedfc = t720;
    *(uint8_t*)0x7fff001fedfb = t721;
    *(uint8_t*)0x7fff001fedfa = t722;
    *(uint8_t*)0x7fff001fedf9 = t723;
    *(uint64_t*)0x7fff001fedf8 = v7517;

    // 0x14078bbcf: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t724;
    *(uint8_t*)0x7fff001fedce = t725;
    *(uint8_t*)0x7fff001fedcd = t726;
    *(uint8_t*)0x7fff001fedcc = t727;
    *(uint8_t*)0x7fff001fedcb = t728;
    *(uint8_t*)0x7fff001fedca = t729;
    *(uint8_t*)0x7fff001fedc9 = t730;
    *(uint64_t*)0x7fff001fedc8 = v7538;

    // 0x14078bd5c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t731;
    *(uint8_t*)0x7fff001fedee = t732;
    *(uint8_t*)0x7fff001feded = t733;
    *(uint8_t*)0x7fff001fedec = t734;
    *(uint8_t*)0x7fff001fedeb = t735;
    *(uint8_t*)0x7fff001fedea = t736;
    *(uint8_t*)0x7fff001fede9 = t737;
    *(uint64_t*)0x7fff001fede8 = v7980;

    // 0x14078be1d: mov r10d, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x14078be3a: mov r11d, edi
    *(bytes<0>*)<sym> = t739;

    // 0x14078be3d: and r11d, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x14078be6a: cmp r10, rcx
    *(bytes<0>*)<sym> = t741;

    // 0x14078be75: cmp r15, rcx
    *(bytes<0>*)<sym> = t742;

    // 0x14078be7b: cmp r9, r13
    *(bytes<0>*)<sym> = t743;

    // 0x14078be7e: adc eax, 0
    *(bytes<0>*)<sym> = t744;

    // 0x14078be96: mov dword ptr [rcx + r10], r13d
    *(uint8_t*)0x7fff001fecc3 = t658;
    *(uint8_t*)0x7fff001fecc2 = t659;
    *(uint8_t*)0x7fff001fecc1 = t660;
    *(uint8_t*)0x7fff001fecc0 = t745;
    *(uint32_t*)0x7fff001fecc0 = v6493;

    // 0x14078be9a: cmp r9, rdi
    *(bytes<0>*)<sym> = t746;

    // 0x14078bea8: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t747;
    *(uint8_t*)0x7fff001fee46 = t748;
    *(uint8_t*)0x7fff001fee45 = t749;
    *(uint8_t*)0x7fff001fee44 = t750;
    *(uint8_t*)0x7fff001fee43 = t751;
    *(uint8_t*)0x7fff001fee42 = t752;
    *(uint8_t*)0x7fff001fee41 = t753;
    *(uint64_t*)0x7fff001fee40 = v8375;

    // 0x14078beaf: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v8388;

    // 0x14078beba: mov qword ptr [r9 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t761;
    *(uint8_t*)0x7fff001fee8e = t762;
    *(uint8_t*)0x7fff001fee8d = t763;
    *(uint8_t*)0x7fff001fee8c = t764;
    *(uint8_t*)0x7fff001fee8b = t765;
    *(uint8_t*)0x7fff001fee8a = t766;
    *(uint8_t*)0x7fff001fee89 = t767;
    *(uint64_t*)0x7fff001fee88 = v8401;

    // 0x14078bebe: mov qword ptr [r9 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t768;
    *(uint8_t*)0x7fff001fee96 = t769;
    *(uint8_t*)0x7fff001fee95 = t770;
    *(uint8_t*)0x7fff001fee94 = t771;
    *(uint8_t*)0x7fff001fee93 = t772;
    *(uint8_t*)0x7fff001fee92 = t773;
    *(uint8_t*)0x7fff001fee91 = t774;
    *(uint64_t*)0x7fff001fee90 = v7225;

    // 0x14078bec9: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t775;
    *(uint8_t*)0x7fff001feece = t776;
    *(uint8_t*)0x7fff001feecd = t777;
    *(uint8_t*)0x7fff001feecc = t778;
    *(uint8_t*)0x7fff001feecb = t779;
    *(uint8_t*)0x7fff001feeca = t780;
    *(uint8_t*)0x7fff001feec9 = t781;
    *(uint64_t*)0x7fff001feec8 = v8425;

    // 0x14078bed4: mov qword ptr [r9 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = t782;
    *(uint8_t*)0x7fff001fef26 = t783;
    *(uint8_t*)0x7fff001fef25 = t784;
    *(uint8_t*)0x7fff001fef24 = t785;
    *(uint8_t*)0x7fff001fef23 = t786;
    *(uint8_t*)0x7fff001fef22 = t787;
    *(uint8_t*)0x7fff001fef21 = t788;
    *(uint64_t*)0x7fff001fef20 = v8438;

    // 0x14078bedf: mov qword ptr [r9 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = t789;
    *(uint8_t*)0x7fff001fef1e = t790;
    *(uint8_t*)0x7fff001fef1d = t791;
    *(uint8_t*)0x7fff001fef1c = t792;
    *(uint8_t*)0x7fff001fef1b = t793;
    *(uint8_t*)0x7fff001fef1a = t794;
    *(uint8_t*)0x7fff001fef19 = t795;
    *(uint64_t*)0x7fff001fef18 = v8451;

    // 0x14078bee6: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t796;
    *(uint8_t*)0x7fff001fef36 = t797;
    *(uint8_t*)0x7fff001fef35 = t798;
    *(uint8_t*)0x7fff001fef34 = t799;
    *(uint8_t*)0x7fff001fef33 = t800;
    *(uint8_t*)0x7fff001fef32 = t801;
    *(uint8_t*)0x7fff001fef31 = t802;
    *(uint64_t*)0x7fff001fef30 = v7760;

    // 0x14078beed: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t803;
    *(uint8_t*)0x7fff001fef3e = t804;
    *(uint8_t*)0x7fff001fef3d = t805;
    *(uint8_t*)0x7fff001fef3c = t806;
    *(uint8_t*)0x7fff001fef3b = t807;
    *(uint8_t*)0x7fff001fef3a = t808;
    *(uint8_t*)0x7fff001fef39 = t809;
    *(uint64_t*)0x7fff001fef38 = v7929;

    // 0x14078bef8: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t810;
    *(uint8_t*)0x7fff001fef46 = t811;
    *(uint8_t*)0x7fff001fef45 = t812;
    *(uint8_t*)0x7fff001fef44 = t813;
    *(uint8_t*)0x7fff001fef43 = t814;
    *(uint8_t*)0x7fff001fef42 = t815;
    *(uint8_t*)0x7fff001fef41 = t816;
    *(uint64_t*)0x7fff001fef40 = v8486;

    // 0x14078beff: mov qword ptr [r9 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t817;
    *(uint8_t*)0x7fff001fef66 = t818;
    *(uint8_t*)0x7fff001fef65 = t819;
    *(uint8_t*)0x7fff001fef64 = t820;
    *(uint8_t*)0x7fff001fef63 = t821;
    *(uint8_t*)0x7fff001fef62 = t822;
    *(uint8_t*)0x7fff001fef61 = t823;
    *(uint64_t*)0x7fff001fef60 = v8138;

    // 0x14078bf06: sbb eax, ebx
    *(bytes<0>*)<sym> = t824;

    // 0x14078bf7e: mov qword ptr [r9 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t825;
    *(uint8_t*)0x7fff001fef96 = t826;
    *(uint8_t*)0x7fff001fef95 = t827;
    *(uint8_t*)0x7fff001fef94 = t828;
    *(uint8_t*)0x7fff001fef93 = t829;
    *(uint8_t*)0x7fff001fef92 = t830;
    *(uint8_t*)0x7fff001fef91 = t831;
    *(uint64_t*)0x7fff001fef90 = v8658;

    // 0x14078c00f: mov qword ptr [r9 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t832;
    *(uint8_t*)0x7fff001fef9e = t833;
    *(uint8_t*)0x7fff001fef9d = t834;
    *(uint8_t*)0x7fff001fef9c = t835;
    *(uint8_t*)0x7fff001fef9b = t836;
    *(uint8_t*)0x7fff001fef9a = t837;
    *(uint8_t*)0x7fff001fef99 = t838;
    *(uint64_t*)0x7fff001fef98 = v8832;

    // 0x14078c054: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t839;
    *(uint8_t*)0x7fff001fefb6 = t840;
    *(uint8_t*)0x7fff001fefb5 = t841;
    *(uint8_t*)0x7fff001fefb4 = t842;
    *(uint8_t*)0x7fff001fefb3 = t843;
    *(uint8_t*)0x7fff001fefb2 = t844;
    *(uint8_t*)0x7fff001fefb1 = t845;
    *(uint64_t*)0x7fff001fefb0 = v8908;

    // 0x14078c0be: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t846;
    *(uint8_t*)0x7fff001fefde = t847;
    *(uint8_t*)0x7fff001fefdd = t848;
    *(uint8_t*)0x7fff001fefdc = t849;
    *(uint8_t*)0x7fff001fefdb = t850;
    *(uint8_t*)0x7fff001fefda = t851;
    *(uint8_t*)0x7fff001fefd9 = t852;
    *(uint64_t*)0x7fff001fefd8 = v9027;

    // 0x140428231: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x140428236;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t853;

    // 0x14042823e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x140428242;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t854;
    *(uint8_t*)0x515a08d09627a36c = t854;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t855;
    *(uint8_t*)0x515a08d09627a36c = t855;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t856;
    *(uint8_t*)0x515a08d09627a36c = t856;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t857;
    *(uint8_t*)0x515a08d09627a36c = t857;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t858;
    *(uint8_t*)0x515a08d09627a36c = t858;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t859;
    *(uint8_t*)0x515a08d09627a36c = t859;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t860;
    *(uint8_t*)0x515a08d09627a36c = t860;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t861;
    *(uint8_t*)0x515a08d09627a36c = t861;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t862;
    *(uint8_t*)0x515a08d09627a36c = t862;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t863;
    *(uint8_t*)0x515a08d09627a36c = t863;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t864;
    *(uint8_t*)0x515a08d09627a36c = t864;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t865;
    *(uint8_t*)0x515a08d09627a36c = t865;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t866;
    *(uint8_t*)0x515a08d09627a36c = t866;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t867;
    *(uint8_t*)0x515a08d09627a36c = t867;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t868;
    *(uint8_t*)0x515a08d09627a36c = t868;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t869;
    *(uint8_t*)0x515a08d09627a36c = t869;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t870;
    *(uint8_t*)0x515a08d09627a36c = t870;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t871;
    *(uint8_t*)0x515a08d09627a36c = t871;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t872;
    *(uint8_t*)0x515a08d09627a36c = t872;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t873;
    *(uint8_t*)0x515a08d09627a36c = t873;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t874;
    *(uint8_t*)0x515a08d09627a36c = t874;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t875;
    *(uint8_t*)0x515a08d09627a36c = t875;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t876;
    *(uint8_t*)0x515a08d09627a36c = t876;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t877;
    *(uint8_t*)0x515a08d09627a36c = t877;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t878;
    *(uint8_t*)0x515a08d09627a36c = t878;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t879;
    *(uint8_t*)0x515a08d09627a36c = t879;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t880;
    *(uint8_t*)0x515a08d09627a36c = t880;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t881;
    *(uint8_t*)0x515a08d09627a36c = t881;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t882;
    *(uint8_t*)0x515a08d09627a36c = t882;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t883;
    *(uint8_t*)0x515a08d09627a36c = t883;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t884;
    *(uint8_t*)0x515a08d09627a36c = t884;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t885;
    *(uint8_t*)0x515a08d09627a36c = t885;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t886;
    *(uint8_t*)0x515a08d09627a36c = t886;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t887;
    *(uint8_t*)0x515a08d09627a36c = t887;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t888;
    *(uint8_t*)0x515a08d09627a36c = t888;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t889;
    *(uint8_t*)0x515a08d09627a36c = t889;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t890;
    *(uint8_t*)0x515a08d09627a36c = t890;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t891;
    *(uint8_t*)0x515a08d09627a36c = t891;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t892;
    *(uint8_t*)0x515a08d09627a36c = t892;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t893;
    *(uint8_t*)0x515a08d09627a36c = t893;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t894;
    *(uint8_t*)0x515a08d09627a36c = t894;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t895;
    *(uint8_t*)0x515a08d09627a36c = t895;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t896;
    *(uint8_t*)0x515a08d09627a36c = t896;
```
