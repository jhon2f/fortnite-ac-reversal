# Devirtualized pseudocode — chain bdll_1803a7c74

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a7c74` |
| seed | `0xf0e09956bdc26697` |
| insns_emulated | `10000` |
| expected_insns | `1191` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4456` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1129 |
| raw mem_writes | 18733 |
| stmts after lifting | 19862 |
| constant-only writes before fold | 18861 |
| constant-only writes after fold  | 18861 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 18271 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4458
```

## CSE common sub-expressions

```
    t1 = (v2888 - v2794)
    t2 = (v2890 - v2815)
    t3 = (v2906 + v2898)
    t4 = (v2950 - v2916)
    t5 = (v2966 + v2958)
    t6 = (v2815 + v2794)
    t7 = (v2991 + v2916)
    t8 = (v3035 - v3028)
    t9 = (v3045 + v3037)
   t10 = (v3905 ^ v3903)
   t11 = (v3907 * v3903)
   t12 = (v3918 >> 0x3c)
   t13 = (v3927 >> 0x20)
   t14 = (v3929 >> (zext<64>(extract<7:0>(v3920)) & 0x3f))
   t15 = (v3936 ^ v3914)
   t16 = (v3952 ^ v3950)
   t17 = (v3954 * v3950)
   t18 = (v3965 >> 0x3c)
   t19 = (v3974 >> 0x20)
   t20 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t21 = (v3943 * v3903)
   t22 = (v3983 ^ v3961)
   t23 = (v3994 * v3950)
   t24 = (v4001 ^ v3990)
   t25 = (v4014 ^ v4012)
   t26 = (v4016 * v4012)
   t27 = (v4027 >> 0x3c)
   t28 = (v4036 >> 0x20)
   t29 = (v4038 >> (zext<64>(extract<7:0>(v4029)) & 0x3f))
   t30 = (v4052 ^ v4005)
   t31 = (v4045 ^ v4023)
   t32 = (v4074 * v4012)
   t33 = (v4081 ^ v3990)
   t34 = (v4092 ^ v4085)
   t35 = (v4161 | v4094)
   t36 = concat(extract<63:8>(v4094), ((v4168 == 1) ? 0x1 : 0x0))
   t37 = (v4174 ^ v4172)
   t38 = (v4176 * v4172)
   t39 = (v4187 >> 0x3c)
   t40 = (v4196 >> 0x20)
   t41 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t42 = (v4205 ^ v4183)
   t43 = (v4212 * v4172)
   t44 = concat(extract<63:8>(v4094), 0x0)
   t45 = (v4219 ^ v3990)
   t46 = (v4237 ^ v4230)
   t47 = concat(0x0, ((v4251 == 1) ? 0x1 : 0x0))
   t48 = (v2792 ^ v4266)
   t49 = (v4268 * v4266)
   t50 = (v4279 >> 0x3c)
   t51 = (v4288 >> 0x20)
   t52 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t53 = (v4297 ^ v4275)
   t54 = (v4324 * v4266)
   t55 = (v4331 ^ v3990)
   t56 = (v4398 + v4350)
   t57 = (v4933 | v4094)
   t58 = (v4935 | v4054)
   t59 = concat(extract<63:8>(v4999), ((v5004 == 0) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v4999), (((v5004 == 0) ? 0x1 : 0x0) | 0x1))
   t61 = concat(extract<63:8>(v4999), ((((v5004 == 0) ? 0x1 : 0x0) | 0x1) & 0x39))
   t62 = zext<?>(v5050)
   t63 = (v5128 & 0xffffffffffffff00)
   t64 = (v5137 | v5130)
   t65 = (v5148 * v5139)
   t66 = (v5150 - v5126)
   t67 = (v5146 * v5154)
   t68 = (v5220 * v5154)
   t69 = (v5703 - v5666)
   t70 = (v5774 - v5666)
   t71 = (v5819 ^ v5817)
   t72 = (v5823 * v5817)
   t73 = (v5834 >> 0x3c)
   t74 = (v5843 >> 0x20)
   t75 = (v5845 >> (zext<64>(extract<7:0>(v5836)) & 0x3f))
   t76 = (v5852 ^ v5830)
   t77 = (v5870 ^ v5868)
   t78 = (v5872 * v5868)
   t79 = (v5883 >> 0x3c)
   t80 = (v5892 >> 0x20)
   t81 = (v5894 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
   t82 = (v5866 * v5817)
   t83 = (v5901 ^ v5879)
   t84 = (v5912 * v5868)
   t85 = (v5919 ^ v5908)
   t86 = (v5945 ^ v5932)
   t87 = (v5947 * v5932)
   t88 = (v5958 >> 0x3c)
   t89 = (v5967 >> 0x20)
   t90 = (v5969 >> (zext<64>(extract<7:0>(v5960)) & 0x3f))
   t91 = (v5983 ^ v5923)
   t92 = (v5976 ^ v5954)
   t93 = (v6003 * v5932)
   t94 = (v6010 ^ v5908)
   t95 = (v6032 ^ v6014)
   t96 = (v5985 | v6034)
   t97 = concat(extract<63:8>(v6034), ((v6077 == 1) ? 0x1 : 0x0))
   t98 = (v6083 ^ v6081)
   t99 = (v6085 * v6081)
  t100 = (v6096 >> 0x3c)
  t101 = (v6105 >> 0x20)
  t102 = (v6107 >> (zext<64>(extract<7:0>(v6098)) & 0x3f))
  t103 = (v6114 ^ v6092)
  t104 = (v6121 * v6081)
  t105 = concat(extract<63:8>(v6034), 0x0)
  t106 = (v6128 ^ v5930)
  t107 = (v6146 ^ v6139)
  t108 = concat(0x0, ((v6160 == 1) ? 0x1 : 0x0))
  t109 = (v6181 ^ v6179)
  t110 = (v6183 * v6179)
  t111 = (v6194 >> 0x3c)
  t112 = (v6203 >> 0x20)
  t113 = (v6205 >> (zext<64>(extract<7:0>(v6196)) & 0x3f))
  t114 = (v6212 ^ v6190)
  t115 = (v6241 * v6179)
  t116 = (v6254 ^ v6252)
  t117 = (v6256 * v6252)
  t118 = (v6267 >> 0x3c)
  t119 = (v6276 >> 0x20)
  t120 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t121 = (v6285 ^ v6263)
  t122 = (v6292 * v6252)
  t123 = (v6248 ^ v6299)
  t124 = (v6312 ^ v6303)
  t125 = (v6323 ^ v6321)
  t126 = (v6336 * v6321)
  t127 = (v6347 >> 0x3c)
  t128 = (v6356 >> 0x20)
  t129 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t130 = (v6365 ^ v6343)
  t131 = (v6372 * v6321)
  t132 = (v6379 ^ v6310)
  t133 = (v6177 ^ v6403)
  t134 = (v6405 * v6403)
  t135 = (v6416 >> 0x3c)
  t136 = (v6425 >> 0x20)
  t137 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
  t138 = (v6441 ^ v6396)
  t139 = (v6443 | v6314)
  t140 = (v6434 ^ v6412)
  t141 = (v6457 * v6403)
  t142 = (v6464 ^ v6383)
  t143 = (v6475 ^ v6468)
  t144 = (v6477 | v6450)
  t145 = concat(0x0, ((v6520 == 1) ? 0x1 : 0x0))
  t146 = (v6926 - v6773)
  t147 = (v6928 + v6947)
  t148 = (v6949 - v6919)
  t149 = (v6928 + v7152)
  t150 = (v7154 - v6919)
  t151 = (v6919 + v6773)
  t152 = (v7465 ^ v7463)
  t153 = (v7467 * v7463)
  t154 = (v7478 >> 0x3c)
  t155 = (v7487 >> 0x20)
  t156 = (v7489 >> (zext<64>(extract<7:0>(v7480)) & 0x3f))
  t157 = (v7496 ^ v7474)
  t158 = (v7503 * v7463)
  t159 = (v7510 ^ v5908)
  t160 = (v7514 - v7455)
  t161 = (v7555 ^ v7553)
  t162 = (v7557 * v7553)
  t163 = (v7568 >> 0x3c)
  t164 = (v7577 >> 0x20)
  t165 = (v7579 >> (zext<64>(extract<7:0>(v7570)) & 0x3f))
  t166 = (v7593 + v7545)
  t167 = (v7586 ^ v7564)
  t168 = (v7603 * v7553)
  t169 = (v7610 ^ v6310)
  t170 = (v7638 - v7455)
  t171 = (v7696 + v7688)
  t172 = (v7816 - v7818)
  t173 = (v7820 - v7809)
  t174 = (v7836 + v7828)
  t175 = (v7809 + v7818)
  t176 = (v7920 + v7912)
  t177 = (v7922 + v7908)
  t178 = (v7977 - v7969)
  t179 = (v7979 + v7987)
  t180 = (v8019 - v8013)
  t181 = (v8027 + v7987)
  t182 = (v7989 - v8013)
  t183 = (v8013 + v7969)
  t184 = (v8094 + v8086)
  t185 = (v8112 | v6034)
  t186 = (v8127 - v8129)
  t187 = (v8114 | v5985)
  t188 = concat(extract<63:8>(v8104), ((v8153 == 0) ? 0x1 : 0x0))
  t189 = concat(extract<63:8>(v8104), (((v8153 == 0) ? 0x1 : 0x0) | 0x1))
  t190 = concat(extract<63:8>(v8104), ((((v8153 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t191 = zext<?>(v8294)
  t192 = (v8297 * v8131)
  t193 = (v8304 + v8129)
  t194 = (v8394 & 0xffffffffffffff00)
  t195 = (v8403 | v8396)
  t196 = (v8412 * v8405)
  t197 = (v8418 * v8405)
  t198 = (v8424 + v8420)
  t199 = (v8457 | v8396)
  t200 = (v8466 * v8459)
  t201 = (v8468 + v8420)
  t202 = (v8414 + v8438)
  t203 = (v8472 - v8438)
  t204 = (v8535 + v7614)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2247)
  t262 = extract<55:48>(v2247)
  t263 = extract<47:40>(v2247)
  t264 = extract<39:32>(v2247)
  t265 = extract<31:24>(v2247)
  t266 = extract<23:16>(v2247)
  t267 = extract<15:8>(v2247)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v3007)
  t290 = extract<55:48>(v3007)
  t291 = extract<47:40>(v3007)
  t292 = extract<39:32>(v3007)
  t293 = extract<31:24>(v3007)
  t294 = extract<23:16>(v3007)
  t295 = extract<15:8>(v3007)
  t296 = extract<63:56>(v4054)
  t297 = extract<55:48>(v4054)
  t298 = extract<47:40>(v4054)
  t299 = extract<39:32>(v4054)
  t300 = extract<31:24>(v4054)
  t301 = extract<23:16>(v4054)
  t302 = extract<15:8>(v4054)
  t303 = extract<63:56>(v4094)
  t304 = extract<55:48>(v4094)
  t305 = extract<47:40>(v4094)
  t306 = extract<39:32>(v4094)
  t307 = extract<31:24>(v4094)
  t308 = extract<23:16>(v4094)
  t309 = extract<15:8>(v4094)
  t310 = extract<63:56>(v4246)
  t311 = extract<55:48>(v4246)
  t312 = extract<47:40>(v4246)
  t313 = extract<39:32>(v4246)
  t314 = extract<31:24>(v4246)
  t315 = extract<23:16>(v4246)
  t316 = extract<15:8>(v4246)
  t317 = extract<63:56>(v4693)
  t318 = extract<55:48>(v4693)
  t319 = extract<47:40>(v4693)
  t320 = extract<39:32>(v4693)
  t321 = extract<31:24>(v4693)
  t322 = extract<23:16>(v4693)
  t323 = extract<15:8>(v4693)
  t324 = ((((v5004 == 0) ? 0x1 : 0x0) | 0x1) & 0x39)
  t325 = zext<?>(v5049)
  t326 = extract<63:56>(v5340)
  t327 = extract<55:48>(v5340)
  t328 = extract<47:40>(v5340)
  t329 = extract<39:32>(v5340)
  t330 = extract<31:24>(v5340)
  t331 = extract<23:16>(v5340)
  t332 = extract<15:8>(v5340)
  t333 = extract<63:56>(v5639)
  t334 = extract<55:48>(v5639)
  t335 = extract<47:40>(v5639)
  t336 = extract<39:32>(v5639)
  t337 = extract<31:24>(v5639)
  t338 = extract<23:16>(v5639)
  t339 = extract<15:8>(v5639)
  t340 = extract<63:56>(v5666)
  t341 = extract<55:48>(v5666)
  t342 = extract<47:40>(v5666)
  t343 = extract<39:32>(v5666)
  t344 = extract<31:24>(v5666)
  t345 = extract<23:16>(v5666)
  t346 = extract<15:8>(v5666)
  t347 = extract<63:56>(v5821)
  t348 = extract<55:48>(v5821)
  t349 = extract<47:40>(v5821)
  t350 = extract<39:32>(v5821)
  t351 = extract<31:24>(v5821)
  t352 = extract<23:16>(v5821)
  t353 = extract<15:8>(v5821)
  t354 = extract<63:56>(v5985)
  t355 = extract<55:48>(v5985)
  t356 = extract<47:40>(v5985)
  t357 = extract<39:32>(v5985)
  t358 = extract<31:24>(v5985)
  t359 = extract<23:16>(v5985)
  t360 = extract<15:8>(v5985)
  t361 = extract<63:56>(v5908)
  t362 = extract<55:48>(v5908)
  t363 = extract<47:40>(v5908)
  t364 = extract<39:32>(v5908)
  t365 = extract<31:24>(v5908)
  t366 = extract<23:16>(v5908)
  t367 = extract<15:8>(v5908)
  t368 = extract<63:56>(v6034)
  t369 = extract<55:48>(v6034)
  t370 = extract<47:40>(v6034)
  t371 = extract<39:32>(v6034)
  t372 = extract<31:24>(v6034)
  t373 = extract<23:16>(v6034)
  t374 = extract<15:8>(v6034)
  t375 = extract<63:56>(v6155)
  t376 = extract<55:48>(v6155)
  t377 = extract<47:40>(v6155)
  t378 = extract<39:32>(v6155)
  t379 = extract<31:24>(v6155)
  t380 = extract<23:16>(v6155)
  t381 = extract<15:8>(v6155)
  t382 = extract<63:56>(v6177)
  t383 = extract<55:48>(v6177)
  t384 = extract<47:40>(v6177)
  t385 = extract<39:32>(v6177)
  t386 = extract<31:24>(v6177)
  t387 = extract<23:16>(v6177)
  t388 = extract<15:8>(v6177)
  t389 = extract<63:56>(v6310)
  t390 = extract<55:48>(v6310)
  t391 = extract<47:40>(v6310)
  t392 = extract<39:32>(v6310)
  t393 = extract<31:24>(v6310)
  t394 = extract<23:16>(v6310)
  t395 = extract<15:8>(v6310)
  t396 = extract<63:56>(v6708)
  t397 = extract<55:48>(v6708)
  t398 = extract<47:40>(v6708)
  t399 = extract<39:32>(v6708)
  t400 = extract<31:24>(v6708)
  t401 = extract<23:16>(v6708)
  t402 = extract<15:8>(v6708)
  t403 = extract<63:56>(v6734)
  t404 = extract<55:48>(v6734)
  t405 = extract<47:40>(v6734)
  t406 = extract<39:32>(v6734)
  t407 = extract<31:24>(v6734)
  t408 = extract<23:16>(v6734)
  t409 = extract<15:8>(v6734)
  t410 = extract<63:56>(v6760)
  t411 = extract<55:48>(v6760)
  t412 = extract<47:40>(v6760)
  t413 = extract<39:32>(v6760)
  t414 = extract<31:24>(v6760)
  t415 = extract<23:16>(v6760)
  t416 = extract<15:8>(v6760)
  t417 = extract<63:56>(v6775)
  t418 = extract<55:48>(v6775)
  t419 = extract<47:40>(v6775)
  t420 = extract<39:32>(v6775)
  t421 = extract<31:24>(v6775)
  t422 = extract<23:16>(v6775)
  t423 = extract<15:8>(v6775)
  t424 = extract<63:56>(v6773)
  t425 = extract<55:48>(v6773)
  t426 = extract<47:40>(v6773)
  t427 = extract<39:32>(v6773)
  t428 = extract<31:24>(v6773)
  t429 = extract<23:16>(v6773)
  t430 = extract<15:8>(v6773)
  t431 = extract<63:56>(v7614)
  t432 = extract<55:48>(v7614)
  t433 = extract<47:40>(v7614)
  t434 = extract<39:32>(v7614)
  t435 = extract<31:24>(v7614)
  t436 = extract<23:16>(v7614)
  t437 = extract<15:8>(v7614)
  t438 = extract<63:56>(v7930)
  t439 = extract<55:48>(v7930)
  t440 = extract<47:40>(v7930)
  t441 = extract<39:32>(v7930)
  t442 = extract<31:24>(v7930)
  t443 = extract<23:16>(v7930)
  t444 = extract<15:8>(v7930)
  t445 = extract<63:56>(v8104)
  t446 = extract<55:48>(v8104)
  t447 = extract<47:40>(v8104)
  t448 = extract<39:32>(v8104)
  t449 = extract<31:24>(v8104)
  t450 = extract<23:16>(v8104)
  t451 = extract<15:8>(v8104)
  t452 = ((((v8153 == 0) ? 0x1 : 0x0) | 0x1) & 0x51)
  t453 = zext<?>(v8293)
  t454 = extract<63:56>(v8308)
  t455 = extract<55:48>(v8308)
  t456 = extract<47:40>(v8308)
  t457 = extract<39:32>(v8308)
  t458 = extract<31:24>(v8308)
  t459 = extract<23:16>(v8308)
  t460 = extract<15:8>(v8308)
  t461 = extract<63:56>(v8500)
  t462 = extract<55:48>(v8500)
  t463 = extract<47:40>(v8500)
  t464 = extract<39:32>(v8500)
  t465 = extract<31:24>(v8500)
  t466 = extract<23:16>(v8500)
  t467 = extract<15:8>(v8500)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809f734d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b8d1e9: mov rbp, rsp
    rbp = v2770;

    // 0x180b8d1f3: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x180b8d1f8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b8d200: mov rax, r12
    rax = v2673;

    // 0x180b8d207: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180b8d20f: mov r13, qword ptr [rax + 0x198]
    r13 = v2731;

    // 0x180b8d275: sub rdi, rcx
    rdi = t1;

    // 0x180b8d278: sub rdi, r9
    rdi = t2;

    // 0x180b8d285: add r8, rdi
    r8 = t3;

    // 0x180b8d288: imul r8, rsi
    r8 = v2908;

    // 0x180b8d29f: mov r11, rdi
    r11 = v2937;

    // 0x180b8d2b2: sub rsi, r8
    rsi = t4;

    // 0x180b8d2bf: add rdi, rsi
    rdi = t5;

    // 0x180b8d2ca: add r9, rcx
    r9 = t6;

    // 0x180b8d2cd: add r9, r8
    r9 = t7;

    // 0x180b8d2d0: add r9, rdi
    r9 = v2999;

    // 0x180b8d2e4: mov rsi, rbx
    rsi = v2792;

    // 0x180b8d2e7: sub rsi, rcx
    rsi = t8;

    // 0x180b8d2f4: add rdi, rsi
    rdi = t9;

    // 0x180b8d308: add rsi, rdi
    rsi = v3061;

    // 0x180b8d319: mov r8, r12
    r8 = v2809;

    // 0x180b8d31c: xor r8, rsi
    r8 = v3088;

    // 0x180b8d323: mov rcx, r8
    rcx = v3099;

    // 0x180b8d32a: mov rdi, r8
    rdi = v3099;

    // 0x180b8d33e: mov r11, r12
    r11 = v2809;

    // 0x180b8d341: xor r11, r9
    r11 = v3128;

    // 0x180b8d348: mov rcx, r11
    rcx = v3139;

    // 0x180b8d34f: mov r14, r11
    r14 = v3139;

    // 0x180b8d381: mov r9, r12
    r9 = v2809;

    // 0x180b8d384: xor r9, r8
    r9 = v3207;

    // 0x180b8d38b: mov rcx, r9
    rcx = v3218;

    // 0x180b8d392: mov r11, r9
    r11 = v3218;

    // 0x180b8d3bd: mov r11, r12
    r11 = v2809;

    // 0x180b8d3c0: xor r11, r8
    r11 = v3274;

    // 0x180b8d3c7: mov rcx, r11
    rcx = v3285;

    // 0x180b8d3ce: mov r14, r11
    r14 = v3285;

    // 0x180b8d403: mov r11, r12
    r11 = v2809;

    // 0x180b8d406: xor r11, r9
    r11 = v3357;

    // 0x180b8d40d: mov rcx, r11
    rcx = v3368;

    // 0x180b8d414: mov r14, r11
    r14 = v3368;

    // 0x180b8d43b: mov r14, rdi
    r14 = v3432;

    // 0x180b8d448: mov r11, r12
    r11 = v2809;

    // 0x180b8d44b: xor r11, r9
    r11 = v3436;

    // 0x180b8d452: mov rcx, r11
    rcx = v3447;

    // 0x180b8d459: mov rdi, r11
    rdi = v3447;

    // 0x180b8d466: mov r15, r14
    r15 = v3476;

    // 0x180b8d47e: mov r11, r12
    r11 = v2809;

    // 0x180b8d481: xor r11, r9
    r11 = v3507;

    // 0x180b8d488: mov rcx, r11
    rcx = v3518;

    // 0x180b8d48f: mov r8, r11
    r8 = v3518;

    // 0x180b8d4ad: mov r11, r12
    r11 = v2809;

    // 0x180b8d4b0: xor r11, r9
    r11 = v3565;

    // 0x180b8d4b7: mov rcx, r11
    rcx = v3576;

    // 0x180b8d4be: mov r14, r11
    r14 = v3576;

    // 0x180b8d507: sub r8, rsi
    r8 = v3665;

    // 0x180b8d51f: mov r14, r12
    r14 = v2809;

    // 0x180b8d522: xor r14, r11
    r14 = v3688;

    // 0x180b8d529: mov rcx, r14
    rcx = v3699;

    // 0x180b8d530: mov r15, r14
    r15 = v3699;

    // 0x180b8d55b: mov r14, r9
    r14 = v3770;

    // 0x180b8d56b: mov r11, r12
    r11 = v2809;

    // 0x180b8d56e: xor r11, r9
    r11 = v3776;

    // 0x180b8d575: mov rcx, r11
    rcx = v3787;

    // 0x180b8d57c: mov r15, r11
    r15 = v3787;

    // 0x180b8d59e: add r8, rsi
    r8 = v3641;

    // 0x180b8d5a1: mov rax, r15
    rax = v3845;

    // 0x180b8d5a4: sub rax, r8
    rax = v3871;

    // 0x180b8d5b8: add r15, r8
    r15 = v3863;

    // 0x180b8d5c5: mov rdi, rbx
    rdi = v2792;

    // 0x180b8d5c8: xor rdi, rsi
    rdi = t10;

    // 0x180b8d5cb: imul rdi, rsi
    rdi = t11;

    // 0x180b8d5cf: mov rcx, rdi
    rcx = v3914;

    // 0x180b8d5d2: shr rcx, 0x3c
    rcx = t12;

    // 0x180b8d5d6: mov rax, rdi
    rax = v3914;

    // 0x180b8d5d9: shr rax, 0x20
    rax = t13;

    // 0x180b8d5dd: shr rax, cl
    rax = t14;

    // 0x180b8d5e0: xor rax, rdi
    rax = t15;

    // 0x180b8d5ed: mov r9, rbx
    r9 = v2792;

    // 0x180b8d5f0: xor r9, r8
    r9 = t16;

    // 0x180b8d5f3: imul r9, r8
    r9 = t17;

    // 0x180b8d5f7: mov rcx, r9
    rcx = v3961;

    // 0x180b8d5fa: shr rcx, 0x3c
    rcx = t18;

    // 0x180b8d5fe: mov rdi, r9
    rdi = v3961;

    // 0x180b8d601: shr rdi, 0x20
    rdi = t19;

    // 0x180b8d605: shr rdi, cl
    rdi = t20;

    // 0x180b8d608: imul rax, rsi
    rax = t21;

    // 0x180b8d60c: xor rdi, r9
    rdi = t22;

    // 0x180b8d60f: imul rdi, r8
    rdi = t23;

    // 0x180b8d613: xor rdi, rax
    rdi = t24;

    // 0x180b8d620: mov r8, rbx
    r8 = v2792;

    // 0x180b8d623: xor r8, rsi
    r8 = t25;

    // 0x180b8d626: imul r8, rsi
    r8 = t26;

    // 0x180b8d62a: mov rcx, r8
    rcx = v4023;

    // 0x180b8d62d: shr rcx, 0x3c
    rcx = t27;

    // 0x180b8d631: mov r9, r8
    r9 = v4023;

    // 0x180b8d634: shr r9, 0x20
    r9 = t28;

    // 0x180b8d638: shr r9, cl
    r9 = t29;

    // 0x180b8d645: xor rcx, rdi
    rcx = t30;

    // 0x180b8d648: mov rdi, rcx
    rdi = v4054;

    // 0x180b8d64f: xor r9, r8
    r9 = t31;

    // 0x180b8d652: imul r9, rsi
    r9 = t32;

    // 0x180b8d656: xor r9, rax
    r9 = t33;

    // 0x180b8d663: xor rsi, r9
    rsi = t34;

    // 0x180b8d66a: mov r11, r13
    r11 = v2811;

    // 0x180b8d680: sub r13, r15
    r13 = v4134;

    // 0x180b8d691: mov rcx, rdi
    rcx = v4061;

    // 0x180b8d694: or rcx, rsi
    rcx = t35;

    // 0x180b8d697: sete sil
    rsi = t36;

    // 0x180b8d6a5: mov r8, rbx
    r8 = v2792;

    // 0x180b8d6a8: xor r8, rdi
    r8 = t37;

    // 0x180b8d6ab: imul r8, rdi
    r8 = t38;

    // 0x180b8d6af: mov rcx, r8
    rcx = v4183;

    // 0x180b8d6b2: shr rcx, 0x3c
    rcx = t39;

    // 0x180b8d6b6: mov r9, r8
    r9 = v4183;

    // 0x180b8d6b9: shr r9, 0x20
    r9 = t40;

    // 0x180b8d6bd: shr r9, cl
    r9 = t41;

    // 0x180b8d6c0: xor r9, r8
    r9 = t42;

    // 0x180b8d6c3: imul r9, rdi
    r9 = t43;

    // 0x180b8d6c7: and sil, dl
    rsi = t44;

    // 0x180b8d6ca: xor r9, rax
    r9 = t45;

    // 0x180b8d6da: xor rdx, r9
    rdx = t46;

    // 0x180b8d6e1: sete r10b
    r10 = t47;

    // 0x180b8d6ef: xor rbx, rdi
    rbx = t48;

    // 0x180b8d6f2: imul rbx, rdi
    rbx = t49;

    // 0x180b8d6f6: mov rcx, rbx
    rcx = v4275;

    // 0x180b8d6f9: shr rcx, 0x3c
    rcx = t50;

    // 0x180b8d6fd: mov rdx, rbx
    rdx = v4275;

    // 0x180b8d700: shr rdx, 0x20
    rdx = t51;

    // 0x180b8d704: shr rdx, cl
    rdx = t52;

    // 0x180b8d715: xor rdx, rbx
    rdx = t53;

    // 0x180b8d718: imul rdx, rdi
    rdx = t54;

    // 0x180b8d71c: xor rdx, rax
    rdx = t55;

    // 0x180b8d71f: sub rdx, r15
    rdx = v4335;

    // 0x180b8d722: sub rdx, r13
    rdx = v4342;

    // 0x180b8d72f: mov r8, r12
    r8 = v2809;

    // 0x180b8d732: xor r8, rsi
    r8 = v4358;

    // 0x180b8d739: mov rcx, r8
    rcx = v4369;

    // 0x180b8d740: mov rax, r8
    rax = v4369;

    // 0x180b8d747: shr rax, cl
    rax = v4384;

    // 0x180b8d754: add rdi, rdx
    rdi = t56;

    // 0x180b8d768: mov rsi, r12
    rsi = v2809;

    // 0x180b8d76b: xor rsi, rdx
    rsi = v4419;

    // 0x180b8d772: mov rcx, rsi
    rcx = v4430;

    // 0x180b8d779: mov r8, rsi
    r8 = v4430;

    // 0x180b8d7a4: mov r8, r12
    r8 = v2809;

    // 0x180b8d7a7: xor r8, rdx
    r8 = v4486;

    // 0x180b8d7ae: mov rcx, r8
    rcx = v4497;

    // 0x180b8d7b5: mov r9, r8
    r9 = v4497;

    // 0x180b8d7dd: mov r14, qword ptr [rbp - 0x10]
    r14 = v2939;

    // 0x180b8d7e8: add rdx, r15
    rdx = v3895;

    // 0x180b8d7f5: sub r8, rdx
    r8 = v4578;

    // 0x180b8d818: mov r9, r12
    r9 = v2809;

    // 0x180b8d81b: xor r9, rcx
    r9 = v4625;

    // 0x180b8d822: mov rcx, r9
    rcx = v4636;

    // 0x180b8d829: mov r8, r9
    r8 = v4636;

    // 0x180b8d830: shr r8, cl
    r8 = v4651;

    // 0x180b8d833: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x180b8d837: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x180b8d83e: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2398;

    // 0x180b8d849: mov rcx, qword ptr [r10 + 0x178]
    rcx = v2057;

    // 0x180b8d854: mov r11, qword ptr [r10 + 0x50]
    r11 = v2234;

    // 0x180b8d862: mov r10, qword ptr [rbp - 0x20]
    r10 = v3007;

    // 0x180b8d866: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3069;

    // 0x180b8d8a3: xor r12, r8
    r12 = v4771;

    // 0x180b8d8aa: mov rcx, r12
    rcx = v4780;

    // 0x180b8d8b1: mov r14, r12
    r14 = v4780;

    // 0x180b8d8cb: mov rax, r14
    rax = v4829;

    // 0x180b8d8ce: sub rax, r15
    rax = v4836;

    // 0x180b8d8d1: sub rax, r13
    rax = v4838;

    // 0x180b8d8d4: sub rax, rdi
    rax = v4846;

    // 0x180b8d8d7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4601;

    // 0x180b8d8db: sub rax, rdi
    rax = v4854;

    // 0x180b8d8eb: mov r12, qword ptr [rbp - 0x48]
    r12 = v4667;

    // 0x180b8d8ef: add rdx, r12
    rdx = v4882;

    // 0x180b8d8f2: add rdx, rdi
    rdx = v4884;

    // 0x180b8d90a: add rdi, rcx
    rdi = v4902;

    // 0x180b8d90d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4246;

    // 0x180b8d911: or rdx, qword ptr [rbp - 0x78]
    rdx = t57;

    // 0x180b8d91c: mov r9, qword ptr [rbp - 0x58]
    r9 = v2811;

    // 0x180b8d926: or r10, qword ptr [rbp - 0x30]
    r10 = v4588;

    // 0x180b8d92f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3816;

    // 0x180b8d933: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3647;

    // 0x180b8d93a: or rcx, rsi
    rcx = v4990;

    // 0x180b8d93d: or rdx, qword ptr [rbp - 0x80]
    rdx = t58;

    // 0x180b8d941: mov r15, qword ptr [rbp - 0x28]
    r15 = v2673;

    // 0x180b8d948: setne dl
    rdx = t59;

    // 0x180b8d94b: or dl, al
    rdx = t60;

    // 0x180b8d94d: and dl, bl
    rdx = t61;

    // 0x180b8d968: lea r8, [rdi + rax]
    r8 = v5041;

    // 0x180b8d970: movzx edx, dl
    rdx = t62;

    // 0x180b8d979: or rcx, r10
    rcx = v4972;

    // 0x180b8d986: mov rax, qword ptr [rbp - 0x68]
    rax = v4680;

    // 0x180b8d992: add rdx, rax
    rdx = v5080;

    // 0x180b8d99c: mov rax, r9
    rax = v4961;

    // 0x180b8d9a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v4693;

    // 0x180b8d9a7: mov rcx, r9
    rcx = v5126;

    // 0x180b8d9aa: and rcx, 0xffffffffffffff00
    rcx = t63;

    // 0x180b8d9b4: or rdx, rcx
    rdx = t64;

    // 0x180b8d9c5: imul r13, rdx
    r13 = t65;

    // 0x180b8d9c9: mov rcx, r9
    rcx = v5126;

    // 0x180b8d9cc: sub r13, r9
    r13 = t66;

    // 0x180b8d9cf: mov rax, rsi
    rax = v4990;

    // 0x180b8d9e0: mov rbx, r12
    rbx = v4882;

    // 0x180b8d9f8: sub rbx, rsi
    rbx = v5172;

    // 0x180b8da0f: imul r15, rcx
    r15 = t67;

    // 0x180b8da1d: imul r12, rcx
    r12 = t68;

    // 0x180b8da21: add rcx, r13
    rcx = v5154;

    // 0x180b8da24: sub r15, r13
    r15 = v5216;

    // 0x180b8da27: mov rax, qword ptr [rbp - 0x38]
    rax = v3816;

    // 0x180b8da33: add r13, rax
    r13 = v5248;

    // 0x180b8da36: sub r12, r13
    r12 = v5222;

    // 0x180b8da39: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4144;

    // 0x180b8da44: add rax, r12
    rax = v5270;

    // 0x180b8da47: add r12, r13
    r12 = v5252;

    // 0x180b8da4a: add rcx, rax
    rcx = v5226;

    // 0x180b8da4d: sub r15, rax
    r15 = v5234;

    // 0x180b8da53: mov r13, qword ptr [rbp - 0x88]
    r13 = v4306;

    // 0x180b8da5e: add rcx, r12
    rcx = v5290;

    // 0x180b8da61: sub r15, r12
    r15 = v5298;

    // 0x180b8da68: add r15, rcx
    r15 = v5320;

    // 0x180b8da6b: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x180b8da77: sub rbx, r11
    rbx = v5190;

    // 0x180b8da8b: mov rcx, rbx
    rcx = v5361;

    // 0x180b8da8e: sub rcx, rax
    rcx = v5383;

    // 0x180b8daa6: sub rbx, rax
    rbx = v5407;

    // 0x180b8daa9: sub rbx, rcx
    rbx = v5415;

    // 0x180b8dabe: add r11, rsi
    r11 = v5176;

    // 0x180b8dac1: add r11, rax
    r11 = v5379;

    // 0x180b8dac4: add r11, rcx
    r11 = v5403;

    // 0x180b8dad1: add rax, r11
    rax = v5469;

    // 0x180b8dad4: add rax, r10
    rax = v5471;

    // 0x180b8dae7: sub rdi, r8
    rdi = v5037;

    // 0x180b8daf4: add rax, rdi
    rax = v5517;

    // 0x180b8db05: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3476;

    // 0x180b8db0d: sub rdi, rax
    rdi = v5509;

    // 0x180b8db10: add rcx, rdi
    rcx = v5531;

    // 0x180b8db17: sub rdi, rcx
    rdi = v5539;

    // 0x180b8db24: add rdi, rsi
    rdi = v5567;

    // 0x180b8db2c: add r8, rdx
    r8 = v5535;

    // 0x180b8db2f: add r8, rax
    r8 = v5527;

    // 0x180b8db32: add r8, rcx
    r8 = v5555;

    // 0x180b8db35: add r8, rdi
    r8 = v5577;

    // 0x180b8db42: add rax, r8
    rax = v5613;

    // 0x180b8db50: pop rbp
    rbp = v2057;

    // 0x18070a9ef: mov rbp, rsp
    rbp = v5644;

    // 0x18070a9f9: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18070aa01: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18070aa10: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5182;

    // 0x18070aa25: sub rax, rsi
    rax = t69;

    // 0x18070aa30: mov rdi, rax
    rdi = v5724;

    // 0x18070aa63: sub rdx, rsi
    rdx = t70;

    // 0x18070aa66: sub rdx, rdi
    rdx = v5776;

    // 0x18070aa7d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18070aa93: mov rsi, rcx
    rsi = v5813;

    // 0x18070aa96: mov r11, rcx
    r11 = v5813;

    // 0x18070aa99: xor rsi, rax
    rsi = t71;

    // 0x18070aa9c: imul rsi, rax
    rsi = t72;

    // 0x18070aaa0: mov rcx, rsi
    rcx = v5830;

    // 0x18070aaa3: shr rcx, 0x3c
    rcx = t73;

    // 0x18070aaa7: mov rdi, rsi
    rdi = v5830;

    // 0x18070aaaa: shr rdi, 0x20
    rdi = t74;

    // 0x18070aaae: shr rdi, cl
    rdi = t75;

    // 0x18070aab1: xor rdi, rsi
    rdi = t76;

    // 0x18070aab4: mov r9, rdi
    r9 = v5859;

    // 0x18070aac1: mov r8, r11
    r8 = v5821;

    // 0x18070aac4: xor r8, rdi
    r8 = t77;

    // 0x18070aac7: imul r8, rdi
    r8 = t78;

    // 0x18070aacb: mov rcx, r8
    rcx = v5879;

    // 0x18070aace: shr rcx, 0x3c
    rcx = t79;

    // 0x18070aad2: mov rsi, r8
    rsi = v5879;

    // 0x18070aad5: shr rsi, 0x20
    rsi = t80;

    // 0x18070aad9: shr rsi, cl
    rsi = t81;

    // 0x18070aadc: imul r9, rax
    r9 = t82;

    // 0x18070aae0: xor rsi, r8
    rsi = t83;

    // 0x18070aae3: imul rsi, rdi
    rsi = t84;

    // 0x18070aae7: xor rsi, r9
    rsi = t85;

    // 0x18070aaea: mov r15, r9
    r15 = v5908;

    // 0x18070aafb: mov rdi, r11
    rdi = v5821;

    // 0x18070aafe: xor rdi, rax
    rdi = t86;

    // 0x18070ab01: imul rdi, rax
    rdi = t87;

    // 0x18070ab05: mov rcx, rdi
    rcx = v5954;

    // 0x18070ab08: shr rcx, 0x3c
    rcx = t88;

    // 0x18070ab0c: mov r8, rdi
    r8 = v5954;

    // 0x18070ab0f: shr r8, 0x20
    r8 = t89;

    // 0x18070ab13: shr r8, cl
    r8 = t90;

    // 0x18070ab20: xor rcx, rsi
    rcx = t91;

    // 0x18070ab2a: xor r8, rdi
    r8 = t92;

    // 0x18070ab2d: imul r8, rax
    r8 = t93;

    // 0x18070ab31: xor r8, r9
    r8 = t94;

    // 0x18070ab42: xor rsi, r8
    rsi = t95;

    // 0x18070ab59: or rcx, rsi
    rcx = t96;

    // 0x18070ab5c: sete sil
    rsi = t97;

    // 0x18070ab6a: mov r8, r11
    r8 = v5821;

    // 0x18070ab6d: xor r8, rdi
    r8 = t98;

    // 0x18070ab70: imul r8, rdi
    r8 = t99;

    // 0x18070ab74: mov rcx, r8
    rcx = v6092;

    // 0x18070ab77: shr rcx, 0x3c
    rcx = t100;

    // 0x18070ab7b: mov r9, r8
    r9 = v6092;

    // 0x18070ab7e: shr r9, 0x20
    r9 = t101;

    // 0x18070ab82: shr r9, cl
    r9 = t102;

    // 0x18070ab85: xor r9, r8
    r9 = t103;

    // 0x18070ab88: imul r9, rdi
    r9 = t104;

    // 0x18070ab8c: and sil, r10b
    rsi = t105;

    // 0x18070ab8f: xor r9, r15
    r9 = t106;

    // 0x18070ab9e: xor rdi, r9
    rdi = t107;

    // 0x18070aba8: sete cl
    rcx = t108;

    // 0x18070abab: mov r11, rcx
    r11 = v6173;

    // 0x18070abae: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18070abbd: mov r9, rax
    r9 = v6177;

    // 0x18070abc0: xor r9, r8
    r9 = t109;

    // 0x18070abc3: imul r9, r8
    r9 = t110;

    // 0x18070abc7: mov rcx, r9
    rcx = v6190;

    // 0x18070abca: shr rcx, 0x3c
    rcx = t111;

    // 0x18070abce: mov rdi, r9
    rdi = v6190;

    // 0x18070abd1: shr rdi, 0x20
    rdi = t112;

    // 0x18070abd5: shr rdi, cl
    rdi = t113;

    // 0x18070abdf: mov r15, r11
    r15 = v6221;

    // 0x18070abe6: xor rdi, r9
    rdi = t114;

    // 0x18070abe9: imul rdi, r8
    rdi = t115;

    // 0x18070abf7: mov r8, rax
    r8 = v6177;

    // 0x18070abfa: xor r8, rsi
    r8 = t116;

    // 0x18070abfd: imul r8, rsi
    r8 = t117;

    // 0x18070ac01: mov rcx, r8
    rcx = v6263;

    // 0x18070ac04: shr rcx, 0x3c
    rcx = t118;

    // 0x18070ac08: mov r9, r8
    r9 = v6263;

    // 0x18070ac0b: shr r9, 0x20
    r9 = t119;

    // 0x18070ac0f: shr r9, cl
    r9 = t120;

    // 0x18070ac12: xor r9, r8
    r9 = t121;

    // 0x18070ac15: imul r9, rsi
    r9 = t122;

    // 0x18070ac19: xor rdi, r9
    rdi = t123;

    // 0x18070ac1c: mov r11, r9
    r11 = v6299;

    // 0x18070ac29: xor rsi, rdi
    rsi = t124;

    // 0x18070ac36: mov r9, rax
    r9 = v6177;

    // 0x18070ac3d: xor r9, r8
    r9 = t125;

    // 0x18070ac40: imul r9, r8
    r9 = t126;

    // 0x18070ac44: mov rcx, r9
    rcx = v6343;

    // 0x18070ac47: shr rcx, 0x3c
    rcx = t127;

    // 0x18070ac4b: mov rdi, r9
    rdi = v6343;

    // 0x18070ac4e: shr rdi, 0x20
    rdi = t128;

    // 0x18070ac52: shr rdi, cl
    rdi = t129;

    // 0x18070ac55: xor rdi, r9
    rdi = t130;

    // 0x18070ac58: imul rdi, r8
    rdi = t131;

    // 0x18070ac5c: mov r10, r11
    r10 = v6310;

    // 0x18070ac66: xor rdi, r11
    rdi = t132;

    // 0x18070ac73: xor rax, r8
    rax = t133;

    // 0x18070ac76: imul rax, r8
    rax = t134;

    // 0x18070ac7a: mov rcx, rax
    rcx = v6412;

    // 0x18070ac7d: shr rcx, 0x3c
    rcx = t135;

    // 0x18070ac81: mov r11, rax
    r11 = v6412;

    // 0x18070ac84: shr r11, 0x20
    r11 = t136;

    // 0x18070ac88: shr r11, cl
    r11 = t137;

    // 0x18070ac95: xor rcx, rdi
    rcx = t138;

    // 0x18070ac98: or rcx, rsi
    rcx = t139;

    // 0x18070ac9b: xor r11, rax
    r11 = t140;

    // 0x18070ac9e: imul r11, r8
    r11 = t141;

    // 0x18070aca2: xor r11, r10
    r11 = t142;

    // 0x18070acaf: xor rsi, r11
    rsi = t143;

    // 0x18070acb2: mov r9, rbx
    r9 = v5681;

    // 0x18070acc6: or rsi, rcx
    rsi = t144;

    // 0x18070acce: sete al
    rax = t145;

    // 0x18070acdb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5685;

    // 0x18070ace9: mov r8, rax
    r8 = v6526;

    // 0x18070acec: or r8, rsi
    r8 = v6555;

    // 0x18070ad06: or rax, rsi
    rax = v6610;

    // 0x18070ad09: or rax, r15
    rax = v6612;

    // 0x18070ad0c: or rax, r8
    rax = v6619;

    // 0x18070ad20: or rax, rcx
    rax = v6626;

    // 0x18070ad2d: imul rcx, rax
    rcx = v6664;

    // 0x18070ad3e: imul rax, qword ptr [r12 + 0xc0]
    rax = v5090;

    // 0x18070ad4e: mov rax, qword ptr [r12]
    rax = v4925;

    // 0x18070ad56: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18070ad62: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18070ad6b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18070ad77: mov rax, r12
    rax = v5348;

    // 0x18070ad81: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18070ad90: mov r12, qword ptr [r12 + 0x120]
    r12 = v2058;

    // 0x18070ad98: mov rcx, qword ptr [rax + 0x178]
    rcx = v5340;

    // 0x18070ada6: mov rax, qword ptr [rax + 0x198]
    rax = v5479;

    // 0x18070adb4: mov rax, qword ptr [rbp - 0x38]
    rax = v5666;

    // 0x18070adb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5724;

    // 0x18070adbc: add rax, rcx
    rax = v6801;

    // 0x18070adcd: mov rsi, r11
    rsi = v6813;

    // 0x18070add0: xor rsi, rax
    rsi = v6815;

    // 0x18070add7: mov rcx, rsi
    rcx = v6826;

    // 0x18070adde: mov r8, rsi
    r8 = v6826;

    // 0x18070adf2: mov rbx, r11
    rbx = v6813;

    // 0x18070adf5: xor rbx, rdi
    rbx = v6855;

    // 0x18070adfc: mov rcx, rbx
    rcx = v6866;

    // 0x18070ae03: mov rdx, rbx
    rdx = v6866;

    // 0x18070ae32: sub rax, r12
    rax = t146;

    // 0x18070ae3d: lea r14, [rax + rcx]
    r14 = t147;

    // 0x18070ae41: sub r14, rsi
    r14 = t148;

    // 0x18070ae68: mov r9, r11
    r9 = v6813;

    // 0x18070ae6b: xor r9, r8
    r9 = v6987;

    // 0x18070ae72: mov rcx, r9
    rcx = v6998;

    // 0x18070ae79: mov rdi, r9
    rdi = v6998;

    // 0x18070aeab: mov r13, r11
    r13 = v6813;

    // 0x18070aeae: xor r13, r9
    r13 = v7063;

    // 0x18070aeb5: mov rcx, r13
    rcx = v7074;

    // 0x18070aebc: mov r10, r13
    r10 = v7074;

    // 0x18070aef6: add rax, r9
    rax = t149;

    // 0x18070aef9: sub rax, rsi
    rax = t150;

    // 0x18070aefc: sub rax, rdi
    rax = v7162;

    // 0x18070aeff: add rsi, r12
    rsi = t151;

    // 0x18070af02: add rsi, rdi
    rsi = v7178;

    // 0x18070af05: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5772;

    // 0x18070af10: add rsi, rax
    rsi = v7186;

    // 0x18070af21: sub rsi, r11
    rsi = v7210;

    // 0x18070af26: or rcx, r8
    rcx = v7054;

    // 0x18070af37: add rsi, r11
    rsi = v6813;

    // 0x18070af3e: sub rax, rsi
    rax = v7266;

    // 0x18070af41: mov r10, qword ptr [rbp - 0x18]
    r10 = v5685;

    // 0x18070af49: mov rdi, r9
    rdi = v7152;

    // 0x18070af4c: sub rdi, rsi
    rdi = v7282;

    // 0x18070af4f: sub rdi, rax
    rdi = v7284;

    // 0x18070af52: mov rcx, rax
    rcx = v7278;

    // 0x18070af59: mov r8, rdi
    r8 = v7302;

    // 0x18070af5c: mov rax, qword ptr [rbp - 0x38]
    rax = v5666;

    // 0x18070af60: sub rax, rsi
    rax = v7308;

    // 0x18070af63: add rax, qword ptr [rbp - 0x10]
    rax = v7310;

    // 0x18070af67: sub rax, rcx
    rax = v7318;

    // 0x18070af6e: add rdi, r8
    rdi = v7306;

    // 0x18070af71: sub rax, r8
    rax = v7326;

    // 0x18070af7e: xor r11, r8
    r11 = v7352;

    // 0x18070af85: mov rcx, r11
    rcx = v7361;

    // 0x18070af8c: mov r9, r11
    r9 = v7361;

    // 0x18070afbd: imul rcx, r15
    rcx = v7427;

    // 0x18070afcb: mov rax, rdx
    rax = v7439;

    // 0x18070afd5: add rax, rcx
    rax = v7435;

    // 0x18070afe2: mov r8, qword ptr [rbp - 0x20]
    r8 = v5821;

    // 0x18070afe6: xor r8, rdi
    r8 = t152;

    // 0x18070afe9: imul r8, rdi
    r8 = t153;

    // 0x18070afed: mov rcx, r8
    rcx = v7474;

    // 0x18070aff0: shr rcx, 0x3c
    rcx = t154;

    // 0x18070aff4: mov r9, r8
    r9 = v7474;

    // 0x18070aff7: shr r9, 0x20
    r9 = t155;

    // 0x18070affb: shr r9, cl
    r9 = t156;

    // 0x18070affe: xor r9, r8
    r9 = t157;

    // 0x18070b001: imul r9, rdi
    r9 = t158;

    // 0x18070b005: xor r9, qword ptr [rbp - 0x30]
    r9 = t159;

    // 0x18070b016: mov r12, qword ptr [rbp - 0x40]
    r12 = v6597;

    // 0x18070b01e: sub r9, rax
    r9 = t160;

    // 0x18070b021: sub r9, r8
    r9 = v7537;

    // 0x18070b02e: mov r11, qword ptr [rbp - 0x28]
    r11 = v6177;

    // 0x18070b032: xor r11, r10
    r11 = t161;

    // 0x18070b035: imul r11, r10
    r11 = t162;

    // 0x18070b039: mov rcx, r11
    rcx = v7564;

    // 0x18070b03c: shr rcx, 0x3c
    rcx = t163;

    // 0x18070b040: mov rdi, r11
    rdi = v7564;

    // 0x18070b043: shr rdi, 0x20
    rdi = t164;

    // 0x18070b047: shr rdi, cl
    rdi = t165;

    // 0x18070b054: add rcx, r9
    rcx = t166;

    // 0x18070b057: xor rdi, r11
    rdi = t167;

    // 0x18070b05a: imul rdi, r10
    rdi = t168;

    // 0x18070b05e: xor rdi, qword ptr [rbp - 0xa8]
    rdi = t169;

    // 0x18070b069: mov r13, qword ptr [rbp - 0x48]
    r13 = v6221;

    // 0x18070b071: mov r9, rdi
    r9 = v7614;

    // 0x18070b074: sub r9, rax
    r9 = t170;

    // 0x18070b077: sub r9, r8
    r9 = v7640;

    // 0x18070b07a: add r8, rcx
    r8 = v7634;

    // 0x18070b07d: sub r9, rcx
    r9 = v7648;

    // 0x18070b080: lea rcx, [rax + r8]
    rcx = v7455;

    // 0x18070b087: mov r15, qword ptr [rbp - 0x50]
    r15 = v6555;

    // 0x18070b08f: sub r9, rdx
    r9 = v7664;

    // 0x18070b09c: add r10, r9
    r10 = t171;

    // 0x18070b09f: mov r11, qword ptr [rbp - 0x58]
    r11 = v6526;

    // 0x18070b0a7: add rcx, rdx
    rcx = v7672;

    // 0x18070b0aa: add rcx, r10
    rcx = v7712;

    // 0x18070b0be: add rax, r8
    rax = v7738;

    // 0x18070b0c1: add rax, rdx
    rax = v7746;

    // 0x18070b0c4: add rax, r10
    rax = v7754;

    // 0x18070b0d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6644;

    // 0x18070b0df: add rdx, r9
    rdx = v7772;

    // 0x18070b0f0: mov r14, qword ptr [rbp - 0x90]
    r14 = v5681;

    // 0x18070b0fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v6708;

    // 0x18070b101: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6773;

    // 0x18070b105: sub rax, rcx
    rax = t172;

    // 0x18070b108: sub rax, r9
    rax = t173;

    // 0x18070b115: add r8, rax
    r8 = t174;

    // 0x18070b118: mov rdx, r12
    rdx = v7531;

    // 0x18070b11b: or rdx, qword ptr [rbp - 0x18]
    rdx = v5685;

    // 0x18070b11f: mov r10, rdx
    r10 = v7848;

    // 0x18070b122: or r10, r15
    r10 = v7682;

    // 0x18070b125: mov rbx, r13
    rbx = v7632;

    // 0x18070b128: mov rax, r13
    rax = v7632;

    // 0x18070b12b: or rbx, r11
    rbx = v7706;

    // 0x18070b12e: mov r12, r11
    r12 = v7706;

    // 0x18070b131: or rbx, r10
    rbx = v7857;

    // 0x18070b134: mov r10, rbx
    r10 = v7877;

    // 0x18070b137: mov r13, rbx
    r13 = v7877;

    // 0x18070b13e: mov r11, qword ptr [rbp - 0x78]
    r11 = v7236;

    // 0x18070b142: or r10, r11
    r10 = v7899;

    // 0x18070b145: imul r10, r8
    r10 = v7838;

    // 0x18070b149: add r9, rcx
    r9 = t175;

    // 0x18070b156: add r8, r9
    r8 = t176;

    // 0x18070b159: add r8, r10
    r8 = t177;

    // 0x18070b15c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6734;

    // 0x18070b163: sub rbx, rsi
    rbx = v7938;

    // 0x18070b16a: add rbx, rsi
    rbx = v7258;

    // 0x18070b17e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6760;

    // 0x18070b185: sub rcx, rsi
    rcx = t178;

    // 0x18070b192: add rcx, r9
    rcx = t179;

    // 0x18070b195: or rdx, rax
    rdx = v7866;

    // 0x18070b198: or rdx, r11
    rdx = v7899;

    // 0x18070b19b: mov r13, r11
    r13 = v7899;

    // 0x18070b19e: imul rdx, rcx
    rdx = v7989;

    // 0x18070b1a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v7394;

    // 0x18070b1a9: sub r10, rdx
    r10 = t180;

    // 0x18070b1ac: add r10, r9
    r10 = t181;

    // 0x18070b1b3: mov r9, r12
    r9 = v7875;

    // 0x18070b1b6: or r9, rdi
    r9 = v7780;

    // 0x18070b1b9: mov r15, rdi
    r15 = v7780;

    // 0x18070b1bc: sub rcx, rdx
    rcx = t182;

    // 0x18070b1bf: sub rcx, r10
    rcx = v8058;

    // 0x18070b1c6: add rdx, rsi
    rdx = t183;

    // 0x18070b1c9: add rdx, r10
    rdx = v8078;

    // 0x18070b1d6: add rsi, rdx
    rsi = t184;

    // 0x18070b1d9: add rsi, rcx
    rsi = v8096;

    // 0x18070b1dc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6155;

    // 0x18070b1e3: or rcx, qword ptr [rbp - 0x100]
    rcx = t185;

    // 0x18070b1ed: mov rax, r14
    rax = v7807;

    // 0x18070b1f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v5666;

    // 0x18070b1f6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6788;

    // 0x18070b1fd: sub r11, rdi
    r11 = t186;

    // 0x18070b207: or rcx, qword ptr [rbp - 0x108]
    rcx = t187;

    // 0x18070b20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5348;

    // 0x18070b215: mov r9, qword ptr [rbp - 0x20]
    r9 = v7786;

    // 0x18070b22b: setne sil
    rsi = t188;

    // 0x18070b239: imul r10, r13
    r10 = v8205;

    // 0x18070b250: mov r12, qword ptr [rbp - 0x48]
    r12 = v6221;

    // 0x18070b254: or r12, qword ptr [rbp - 0x40]
    r12 = v6597;

    // 0x18070b258: sub r10, r9
    r10 = v8207;

    // 0x18070b26c: or sil, r14b
    rsi = t189;

    // 0x18070b26f: and sil, dl
    rsi = t190;

    // 0x18070b272: sub r10, rbx
    r10 = v8228;

    // 0x18070b278: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6570;

    // 0x18070b283: or rdx, r15
    rdx = v8056;

    // 0x18070b286: movzx esi, sil
    rsi = t191;

    // 0x18070b28a: or rdx, rsi
    rdx = v8295;

    // 0x18070b28d: imul rdx, r11
    rdx = t192;

    // 0x18070b291: add rdx, rdi
    rdx = t193;

    // 0x18070b29b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6680;

    // 0x18070b2a9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5668;

    // 0x18070b2b0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7394;

    // 0x18070b2b4: sub rdx, rsi
    rdx = v8340;

    // 0x18070b2bc: add rdx, rsi
    rdx = v8342;

    // 0x18070b2c6: mov rdi, rax
    rdi = v8123;

    // 0x18070b2cd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6775;

    // 0x18070b2d4: mov rdx, r12
    rdx = v8392;

    // 0x18070b2d7: and rdx, 0xffffffffffffff00
    rdx = t194;

    // 0x18070b2e1: or rax, rdx
    rax = t195;

    // 0x18070b2ee: imul rsi, rax
    rsi = t196;

    // 0x18070b2fc: imul r11, rax
    r11 = t197;

    // 0x18070b300: mov rax, r12
    rax = v8392;

    // 0x18070b303: add rax, r11
    rax = t198;

    // 0x18070b306: imul rax, qword ptr [rbp - 0xf8]
    rax = v8426;

    // 0x18070b30e: mov r12, rax
    r12 = v8434;

    // 0x18070b311: mov rax, rdi
    rax = v8375;

    // 0x18070b31b: or rax, rdx
    rax = t199;

    // 0x18070b328: imul rdx, rax
    rdx = t200;

    // 0x18070b32c: add rdx, r11
    rdx = t201;

    // 0x18070b32f: add rsi, r12
    rsi = t202;

    // 0x18070b332: sub rdx, r12
    rdx = t203;

    // 0x18070b339: add rdx, rsi
    rdx = v8480;

    // 0x18070b34d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6555;

    // 0x18070b36d: add rsi, rdx
    rsi = v8533;

    // 0x18070b370: add rsi, qword ptr [rbp - 0x28]
    rsi = t204;

    // 0x18070b379: sub rdx, rsi
    rdx = v8529;

    // 0x18070b386: add rdi, rdx
    rdi = v8563;

    // 0x18070b389: add rax, qword ptr [rbp - 0x60]
    rax = v6695;

    // 0x18070b38d: add rax, rsi
    rax = v8573;

    // 0x18070b3a1: add rdx, rdi
    rdx = v8591;

    // 0x18070b3b5: imul rax, r13
    rax = v8622;

    // 0x18070b3b9: sub r10, r8
    r10 = v8264;

    // 0x18070b3d1: add rax, r9
    rax = v8650;

    // 0x18070b3d4: add rax, rbx
    rax = v8658;

    // 0x18070b3d7: add rax, r8
    rax = v8666;

    // 0x18070b3da: add rax, rdx
    rax = v8674;

    // 0x18070b3ee: mov r12, rcx
    r12 = v8155;

    // 0x18070b3f8: pop rbp
    rbp = v5639;

    // 0x1803faabd: mov rsp, r12
    rsp = v8708;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7930;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7952;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8104;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8308;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v8356;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8500;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803faacd: call qword ptr [rax + 0x70]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001feebf = t226;
    *(uint8_t*)0x7fff001feebe = t227;
    *(uint8_t*)0x7fff001feebd = t228;
    *(uint8_t*)0x7fff001feebc = t229;
    *(uint8_t*)0x7fff001feebb = t230;
    *(uint8_t*)0x7fff001feeba = t231;
    *(uint8_t*)0x7fff001feeb9 = t232;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t233;
    *(uint8_t*)0x7fff001feec6 = t234;
    *(uint8_t*)0x7fff001feec5 = t235;
    *(uint8_t*)0x7fff001feec4 = t236;
    *(uint8_t*)0x7fff001feec3 = t237;
    *(uint8_t*)0x7fff001feec2 = t238;
    *(uint8_t*)0x7fff001feec1 = t239;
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
    *(uint8_t*)0x7fff001feee7 = t240;
    *(uint8_t*)0x7fff001feee6 = t241;
    *(uint8_t*)0x7fff001feee5 = t242;
    *(uint8_t*)0x7fff001feee4 = t243;
    *(uint8_t*)0x7fff001feee3 = t244;
    *(uint8_t*)0x7fff001feee2 = t245;
    *(uint8_t*)0x7fff001feee1 = t246;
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
    *(uint8_t*)0x7fff001feeff = t247;
    *(uint8_t*)0x7fff001feefe = t248;
    *(uint8_t*)0x7fff001feefd = t249;
    *(uint8_t*)0x7fff001feefc = t250;
    *(uint8_t*)0x7fff001feefb = t251;
    *(uint8_t*)0x7fff001feefa = t252;
    *(uint8_t*)0x7fff001feef9 = t253;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t254;
    *(uint8_t*)0x7fff001fef0e = t255;
    *(uint8_t*)0x7fff001fef0d = t256;
    *(uint8_t*)0x7fff001fef0c = t257;
    *(uint8_t*)0x7fff001fef0b = t258;
    *(uint8_t*)0x7fff001fef0a = t259;
    *(uint8_t*)0x7fff001fef09 = t260;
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
    *(uint8_t*)0x7fff001fef37 = t261;
    *(uint8_t*)0x7fff001fef36 = t262;
    *(uint8_t*)0x7fff001fef35 = t263;
    *(uint8_t*)0x7fff001fef34 = t264;
    *(uint8_t*)0x7fff001fef33 = t265;
    *(uint8_t*)0x7fff001fef32 = t266;
    *(uint8_t*)0x7fff001fef31 = t267;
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
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef7f = t275;
    *(uint8_t*)0x7fff001fef7e = t276;
    *(uint8_t*)0x7fff001fef7d = t277;
    *(uint8_t*)0x7fff001fef7c = t278;
    *(uint8_t*)0x7fff001fef7b = t279;
    *(uint8_t*)0x7fff001fef7a = t280;
    *(uint8_t*)0x7fff001fef79 = t281;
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
    *(uint8_t*)0x7fff001fefbf = t282;
    *(uint8_t*)0x7fff001fefbe = t283;
    *(uint8_t*)0x7fff001fefbd = t284;
    *(uint8_t*)0x7fff001fefbc = t285;
    *(uint8_t*)0x7fff001fefbb = t286;
    *(uint8_t*)0x7fff001fefba = t287;
    *(uint8_t*)0x7fff001fefb9 = t288;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a7c8b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809f735e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809f736f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b8d1e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b8d203: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180b8d22d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x76552ecd82ff13ed;

    // 0x180b8d23e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x76552ecd82ff13ee;

    // 0x180b8d250: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xda5bdb862335da32;

    // 0x180b8d260: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xda5bdb862335da31;

    // 0x180b8d298: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x587755a6b3144cd8;

    // 0x180b8d2c6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2939;

    // 0x180b8d2d3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t289;
    *(uint8_t*)0x7fff001fee16 = t290;
    *(uint8_t*)0x7fff001fee15 = t291;
    *(uint8_t*)0x7fff001fee14 = t292;
    *(uint8_t*)0x7fff001fee13 = t293;
    *(uint8_t*)0x7fff001fee12 = t294;
    *(uint8_t*)0x7fff001fee11 = t295;
    *(uint64_t*)0x7fff001fee10 = v3007;

    // 0x180b8d30b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3069;

    // 0x180b8d434: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8316d88d2f181fc2;

    // 0x180b8d469: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3476;

    // 0x180b8d4f6: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3647;

    // 0x180b8d554: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbb7f1b30c7484598;

    // 0x180b8d589: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3816;

    // 0x180b8d597: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v3845;

    // 0x180b8d64b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t296;
    *(uint8_t*)0x7fff001fedb6 = t297;
    *(uint8_t*)0x7fff001fedb5 = t298;
    *(uint8_t*)0x7fff001fedb4 = t299;
    *(uint8_t*)0x7fff001fedb3 = t300;
    *(uint8_t*)0x7fff001fedb2 = t301;
    *(uint8_t*)0x7fff001fedb1 = t302;
    *(uint64_t*)0x7fff001fedb0 = v4054;

    // 0x180b8d666: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t303;
    *(uint8_t*)0x7fff001fedbe = t304;
    *(uint8_t*)0x7fff001fedbd = t305;
    *(uint8_t*)0x7fff001fedbc = t306;
    *(uint8_t*)0x7fff001fedbb = t307;
    *(uint8_t*)0x7fff001fedba = t308;
    *(uint8_t*)0x7fff001fedb9 = t309;
    *(uint64_t*)0x7fff001fedb8 = v4094;

    // 0x180b8d66d: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2811;

    // 0x180b8d686: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4144;

    // 0x180b8d6dd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t310;
    *(uint8_t*)0x7fff001fedd6 = t311;
    *(uint8_t*)0x7fff001fedd5 = t312;
    *(uint8_t*)0x7fff001fedd4 = t313;
    *(uint8_t*)0x7fff001fedd3 = t314;
    *(uint8_t*)0x7fff001fedd2 = t315;
    *(uint8_t*)0x7fff001fedd1 = t316;
    *(uint64_t*)0x7fff001fedd0 = v4246;

    // 0x180b8d70e: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4306;

    // 0x180b8d7fc: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4588;

    // 0x180b8d804: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4601;

    // 0x180b8d83a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4667;

    // 0x180b8d845: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4680;

    // 0x180b8d850: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t317;
    *(uint8_t*)0x7fff001fedc6 = t318;
    *(uint8_t*)0x7fff001fedc5 = t319;
    *(uint8_t*)0x7fff001fedc4 = t320;
    *(uint8_t*)0x7fff001fedc3 = t321;
    *(uint8_t*)0x7fff001fedc2 = t322;
    *(uint8_t*)0x7fff001fedc1 = t323;
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x180b8d86a: mov qword ptr [rcx + r10], rsi
    *(uint64_t*)0x7fff001fed88 = v4712;

    // 0x180b8d892: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe39f255c07e57367;

    // 0x180b8d902: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4811;

    // 0x180b8d918: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4942;

    // 0x180b8d945: mov qword ptr [r15], rdi
    *(uint64_t*)0x7fff001fee40 = v4925;

    // 0x180b8d970: movzx edx, dl
    *(bytes<0>*)<sym> = t324;
    *(bytes<0>*)<sym> = t325;

    // 0x180b8d975: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4972;

    // 0x180b8d995: mov qword ptr [r15 + 0xc0], rdx
    *(uint64_t*)0x7fff001fef00 = v5090;

    // 0x180b8da6f: mov qword ptr [r12 + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t326;
    *(uint8_t*)0x7fff001fefbe = t327;
    *(uint8_t*)0x7fff001fefbd = t328;
    *(uint8_t*)0x7fff001fefbc = t329;
    *(uint8_t*)0x7fff001fefbb = t330;
    *(uint8_t*)0x7fff001fefba = t331;
    *(uint8_t*)0x7fff001fefb9 = t332;
    *(uint64_t*)0x7fff001fefb8 = v5340;

    // 0x180b8dad7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5479;

    // 0x180b8dadf: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0xc0;
    *(uint8_t*)0x7fff001fefe5 = 0x14;
    *(uint8_t*)0x7fff001fefe4 = 0x8;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0xfa;
    *(uint64_t*)0x7fff001fefe0 = v5182;

    // 0x18070a9ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v5639;

    // 0x18070aa09: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5668;

    // 0x18070aa1d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5685;

    // 0x18070aa28: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t340;
    *(uint8_t*)0x7fff001fedfe = t341;
    *(uint8_t*)0x7fff001fedfd = t342;
    *(uint8_t*)0x7fff001fedfc = t343;
    *(uint8_t*)0x7fff001fedfb = t344;
    *(uint8_t*)0x7fff001fedfa = t345;
    *(uint8_t*)0x7fff001fedf9 = t346;
    *(uint64_t*)0x7fff001fedf8 = v5666;

    // 0x18070aa33: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5724;

    // 0x18070aa41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xebe40cf874fdafd1;

    // 0x18070aa44: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18070aa55: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xebe40cf874fdafd2;

    // 0x18070aa7a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9f07018ea1a18104;

    // 0x18070aaf7: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t347;
    *(uint8_t*)0x7fff001fee16 = t348;
    *(uint8_t*)0x7fff001fee15 = t349;
    *(uint8_t*)0x7fff001fee14 = t350;
    *(uint8_t*)0x7fff001fee13 = t351;
    *(uint8_t*)0x7fff001fee12 = t352;
    *(uint8_t*)0x7fff001fee11 = t353;
    *(uint64_t*)0x7fff001fee10 = v5821;

    // 0x18070ab23: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t354;
    *(uint8_t*)0x7fff001fed2e = t355;
    *(uint8_t*)0x7fff001fed2d = t356;
    *(uint8_t*)0x7fff001fed2c = t357;
    *(uint8_t*)0x7fff001fed2b = t358;
    *(uint8_t*)0x7fff001fed2a = t359;
    *(uint8_t*)0x7fff001fed29 = t360;
    *(uint64_t*)0x7fff001fed28 = v5985;

    // 0x18070ab34: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t361;
    *(uint8_t*)0x7fff001fee06 = t362;
    *(uint8_t*)0x7fff001fee05 = t363;
    *(uint8_t*)0x7fff001fee04 = t364;
    *(uint8_t*)0x7fff001fee03 = t365;
    *(uint8_t*)0x7fff001fee02 = t366;
    *(uint8_t*)0x7fff001fee01 = t367;
    *(uint64_t*)0x7fff001fee00 = v5908;

    // 0x18070ab45: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t368;
    *(uint8_t*)0x7fff001fed36 = t369;
    *(uint8_t*)0x7fff001fed35 = t370;
    *(uint8_t*)0x7fff001fed34 = t371;
    *(uint8_t*)0x7fff001fed33 = t372;
    *(uint8_t*)0x7fff001fed32 = t373;
    *(uint8_t*)0x7fff001fed31 = t374;
    *(uint64_t*)0x7fff001fed30 = v6034;

    // 0x18070ab4c: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5772;

    // 0x18070aba1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t375;
    *(uint8_t*)0x7fff001fed4e = t376;
    *(uint8_t*)0x7fff001fed4d = t377;
    *(uint8_t*)0x7fff001fed4c = t378;
    *(uint8_t*)0x7fff001fed4b = t379;
    *(uint8_t*)0x7fff001fed4a = t380;
    *(uint8_t*)0x7fff001fed49 = t381;
    *(uint64_t*)0x7fff001fed48 = v6155;

    // 0x18070abe2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6221;

    // 0x18070ac39: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t382;
    *(uint8_t*)0x7fff001fee0e = t383;
    *(uint8_t*)0x7fff001fee0d = t384;
    *(uint8_t*)0x7fff001fee0c = t385;
    *(uint8_t*)0x7fff001fee0b = t386;
    *(uint8_t*)0x7fff001fee0a = t387;
    *(uint8_t*)0x7fff001fee09 = t388;
    *(uint64_t*)0x7fff001fee08 = v6177;

    // 0x18070ac5f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t389;
    *(uint8_t*)0x7fff001fed8e = t390;
    *(uint8_t*)0x7fff001fed8d = t391;
    *(uint8_t*)0x7fff001fed8c = t392;
    *(uint8_t*)0x7fff001fed8b = t393;
    *(uint8_t*)0x7fff001fed8a = t394;
    *(uint8_t*)0x7fff001fed89 = t395;
    *(uint64_t*)0x7fff001fed88 = v6310;

    // 0x18070acb5: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x61;
    *(uint8_t*)0x7fff001feda6 = 0xc0;
    *(uint8_t*)0x7fff001feda5 = 0x14;
    *(uint8_t*)0x7fff001feda4 = 0x8;
    *(uint8_t*)0x7fff001feda3 = 0xb3;
    *(uint8_t*)0x7fff001feda2 = 0x61;
    *(uint8_t*)0x7fff001feda1 = 0xfa;
    *(uint64_t*)0x7fff001feda0 = v5681;

    // 0x18070acbc: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5815;

    // 0x18070acd4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6526;

    // 0x18070ace5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6555;

    // 0x18070acef: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6570;

    // 0x18070acff: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6597;

    // 0x18070ad0f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6626;

    // 0x18070ad19: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6644;

    // 0x18070ad47: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v6680;

    // 0x18070ad52: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xad;
    *(uint8_t*)0x7fff001fedd6 = 0xfc;
    *(uint8_t*)0x7fff001fedd5 = 0xde;
    *(uint8_t*)0x7fff001fedd4 = 0x30;
    *(uint8_t*)0x7fff001fedd3 = 0x97;
    *(uint8_t*)0x7fff001fedd2 = 0x89;
    *(uint8_t*)0x7fff001fedd1 = 0x80;
    *(uint64_t*)0x7fff001fedd0 = v6695;

    // 0x18070ad5b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t396;
    *(uint8_t*)0x7fff001fed86 = t397;
    *(uint8_t*)0x7fff001fed85 = t398;
    *(uint8_t*)0x7fff001fed84 = t399;
    *(uint8_t*)0x7fff001fed83 = t400;
    *(uint8_t*)0x7fff001fed82 = t401;
    *(uint8_t*)0x7fff001fed81 = t402;
    *(uint64_t*)0x7fff001fed80 = v6708;

    // 0x18070ad67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v6721;

    // 0x18070ad70: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t403;
    *(uint8_t*)0x7fff001fed76 = t404;
    *(uint8_t*)0x7fff001fed75 = t405;
    *(uint8_t*)0x7fff001fed74 = t406;
    *(uint8_t*)0x7fff001fed73 = t407;
    *(uint8_t*)0x7fff001fed72 = t408;
    *(uint8_t*)0x7fff001fed71 = t409;
    *(uint64_t*)0x7fff001fed70 = v6734;

    // 0x18070ad7a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v5348;

    // 0x18070ad89: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t410;
    *(uint8_t*)0x7fff001fed96 = t411;
    *(uint8_t*)0x7fff001fed95 = t412;
    *(uint8_t*)0x7fff001fed94 = t413;
    *(uint8_t*)0x7fff001fed93 = t414;
    *(uint8_t*)0x7fff001fed92 = t415;
    *(uint8_t*)0x7fff001fed91 = t416;
    *(uint64_t*)0x7fff001fed90 = v6760;

    // 0x18070ad9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t417;
    *(uint8_t*)0x7fff001fed56 = t418;
    *(uint8_t*)0x7fff001fed55 = t419;
    *(uint8_t*)0x7fff001fed54 = t420;
    *(uint8_t*)0x7fff001fed53 = t421;
    *(uint8_t*)0x7fff001fed52 = t422;
    *(uint8_t*)0x7fff001fed51 = t423;
    *(uint64_t*)0x7fff001fed50 = v6775;

    // 0x18070adad: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1d;
    *(uint8_t*)0x7fff001fed6e = 0xb8;
    *(uint8_t*)0x7fff001fed6d = 0x5a;
    *(uint8_t*)0x7fff001fed6c = 0x57;
    *(uint8_t*)0x7fff001fed6b = 0x5;
    *(uint8_t*)0x7fff001fed6a = 0x39;
    *(uint8_t*)0x7fff001fed69 = 0xb7;
    *(uint64_t*)0x7fff001fed68 = v6788;

    // 0x18070ae35: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t424;
    *(uint8_t*)0x7fff001fedb6 = t425;
    *(uint8_t*)0x7fff001fedb5 = t426;
    *(uint8_t*)0x7fff001fedb4 = t427;
    *(uint8_t*)0x7fff001fedb3 = t428;
    *(uint8_t*)0x7fff001fedb2 = t429;
    *(uint8_t*)0x7fff001fedb1 = t430;
    *(uint64_t*)0x7fff001fedb0 = v6773;

    // 0x18070ae54: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070af33: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7236;

    // 0x18070afa2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7394;

    // 0x18070b065: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t431;
    *(uint8_t*)0x7fff001fee0e = t432;
    *(uint8_t*)0x7fff001fee0d = t433;
    *(uint8_t*)0x7fff001fee0c = t434;
    *(uint8_t*)0x7fff001fee0b = t435;
    *(uint8_t*)0x7fff001fee0a = t436;
    *(uint8_t*)0x7fff001fee09 = t437;
    *(uint64_t*)0x7fff001fee08 = v7614;

    // 0x18070b0e2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x81;
    *(uint8_t*)0x7fff001fee16 = 0x9f;
    *(uint8_t*)0x7fff001fee15 = 0x83;
    *(uint8_t*)0x7fff001fee14 = 0x5d;
    *(uint8_t*)0x7fff001fee13 = 0xc;
    *(uint8_t*)0x7fff001fee12 = 0xf9;
    *(uint8_t*)0x7fff001fee11 = 0xbc;
    *(uint64_t*)0x7fff001fee10 = v7786;

    // 0x18070b13a: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7877;

    // 0x18070b219: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0x81;
    *(uint8_t*)0x7fff001fee46 = 0x9f;
    *(uint8_t*)0x7fff001fee45 = 0x83;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0xf9;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v8157;

    // 0x18070b21c: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t438;
    *(uint8_t*)0x7fff001fee7e = t439;
    *(uint8_t*)0x7fff001fee7d = t440;
    *(uint8_t*)0x7fff001fee7c = t441;
    *(uint8_t*)0x7fff001fee7b = t442;
    *(uint8_t*)0x7fff001fee7a = t443;
    *(uint8_t*)0x7fff001fee79 = t444;
    *(uint64_t*)0x7fff001fee78 = v7930;

    // 0x18070b220: mov qword ptr [rcx + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7952;

    // 0x18070b224: mov qword ptr [rcx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t445;
    *(uint8_t*)0x7fff001feec6 = t446;
    *(uint8_t*)0x7fff001feec5 = t447;
    *(uint8_t*)0x7fff001feec4 = t448;
    *(uint8_t*)0x7fff001feec3 = t449;
    *(uint8_t*)0x7fff001feec2 = t450;
    *(uint8_t*)0x7fff001feec1 = t451;
    *(uint64_t*)0x7fff001feec0 = v8104;

    // 0x18070b286: movzx esi, sil
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x18070b294: mov qword ptr [rcx + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t454;
    *(uint8_t*)0x7fff001feefe = t455;
    *(uint8_t*)0x7fff001feefd = t456;
    *(uint8_t*)0x7fff001feefc = t457;
    *(uint8_t*)0x7fff001feefb = t458;
    *(uint8_t*)0x7fff001feefa = t459;
    *(uint8_t*)0x7fff001feef9 = t460;
    *(uint64_t*)0x7fff001feef8 = v8308;

    // 0x18070b2a2: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8327;

    // 0x18070b2bf: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8356;

    // 0x18070b33c: mov qword ptr [rcx + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t461;
    *(uint8_t*)0x7fff001fefbe = t462;
    *(uint8_t*)0x7fff001fefbd = t463;
    *(uint8_t*)0x7fff001fefbc = t464;
    *(uint8_t*)0x7fff001fefbb = t465;
    *(uint8_t*)0x7fff001fefba = t466;
    *(uint8_t*)0x7fff001fefb9 = t467;
    *(uint64_t*)0x7fff001fefb8 = v8500;

    // 0x18070b3a4: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0x1d;
    *(uint8_t*)0x7fff001fefdd = 0x35;
    *(uint8_t*)0x7fff001fefdc = 0x2b;
    *(uint8_t*)0x7fff001fefdb = 0x75;
    *(uint8_t*)0x7fff001fefda = 0x2f;
    *(uint8_t*)0x7fff001fefd9 = 0xfa;
    *(uint64_t*)0x7fff001fefd8 = v8603;

    // 0x1803faac0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x1803faac5;

    // 0x1803faacd: call qword ptr [rax + 0x70]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x1803faad0;

    // 0x4456: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
