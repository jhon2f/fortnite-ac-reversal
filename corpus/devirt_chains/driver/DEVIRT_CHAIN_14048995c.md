# Devirtualized pseudocode — chain driver_14048995c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048995c` |
| seed | `0x86f532994ed0ae81` |
| insns_emulated | `3647` |
| expected_insns | `1000` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1432` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 940 |
| raw mem_writes | 6298 |
| stmts after lifting | 2152 |
| constant-only writes before fold | 1140 |
| constant-only writes after fold  | 1140 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1434
```

## CSE common sub-expressions

```
    t1 = (v3327 & v3292)
    t2 = (v3314 >> 0x1a)
    t3 = (v3385 & v3292)
    t4 = zext<?>(v3494)
    t5 = (v3536 >> 0x14)
    t6 = zext<?>(v3590)
    t7 = zext<?>(v3598)
    t8 = (v3608 >> 0x15)
    t9 = zext<?>(v3635)
   t10 = concat(0x0, (((~(v3653) & ~(v3657)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3685)
   t12 = (v3704 << 0x15)
   t13 = (v3606 | v3714)
   t14 = zext<?>(v3741)
   t15 = zext<?>(v3756)
   t16 = (v3771 >> 0x2a)
   t17 = concat(0x0, (((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3810)
   t19 = zext<?>(v3820)
   t20 = zext<?>(v3830)
   t21 = concat(0x0, ((v3851 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3855)
   t23 = (v3884 >> 0x34)
   t24 = zext<?>(v3897)
   t25 = zext<?>(v3905)
   t26 = zext<?>(v3913)
   t27 = (v4051 >> 0x29)
   t28 = zext<?>(v4078)
   t29 = zext<?>(v4171)
   t30 = (v4163 << 0x2a)
   t31 = (v4188 & v4186)
   t32 = (v4190 | v4179)
   t33 = (v4217 >> 0x3f)
   t34 = zext<?>(v4235)
   t35 = (v3773 >> 0x3e)
   t36 = zext<?>(v4271)
   t37 = concat(extract<63:8>(v4272), (((v3851 == 1) ? 0x1 : 0x0) & v3827))
   t38 = zext<?>(v4281)
   t39 = concat(extract<63:8>(v4282), ((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) | (((v3851 == 1) ? 0x1 : 0x0) & v3827)))
   t40 = concat(extract<63:8>(v4272), ((v4296 == 1) ? 0x1 : 0x0))
   t41 = concat(extract<63:8>(v4272), (((v4296 == 1) ? 0x1 : 0x0) & ((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) | (((v3851 == 1) ? 0x1 : 0x0) & v3827))))
   t42 = concat(0x0, (((~(v4309) & ~(v4313)) == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((((~(v4309) & ~(v4313)) == 1) ? 0x1 : 0x0) | (((v4296 == 1) ? 0x1 : 0x0) & ((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) | (((v3851 == 1) ? 0x1 : 0x0) & v3827)))))
   t44 = concat(0x0, (((((~(v4309) & ~(v4313)) == 1) ? 0x1 : 0x0) | (((v4296 == 1) ? 0x1 : 0x0) & ((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) | (((v3851 == 1) ? 0x1 : 0x0) & v3827)))) ^ extract<7:0>(v4219)))
   t45 = concat(extract<63:8>(v4272), 0x0)
   t46 = zext<?>(v4386)
   t47 = (v4387 << 0x3f)
   t48 = ((extract<0:0>((v4396 >> 0x3f)) == 0) ? v4396 : (v4396 & (v4396 - 0x8000000000000000)))
   t49 = (v4399 | v4389)
   t50 = (v4576 + v4408)
   t51 = (v4819 - v4586)
   t52 = (v4586 + v4566)
   t53 = (v4843 + v4835)
   t54 = (v4863 ^ v4859)
   t55 = (v4865 * v4859)
   t56 = (v4876 >> 0x3c)
   t57 = (v4885 >> 0x20)
   t58 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t59 = (v4894 ^ v4872)
   t60 = (v4920 * v4859)
   t61 = (v4935 ^ v4933)
   t62 = (v4937 * v4933)
   t63 = (v4948 >> 0x3c)
   t64 = (v4957 >> 0x20)
   t65 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t66 = (v4966 ^ v4944)
   t67 = (v4982 ^ v4980)
   t68 = (v4984 * v4980)
   t69 = (v4995 >> 0x3c)
   t70 = (v5004 >> 0x20)
   t71 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
   t72 = (v4973 * v4933)
   t73 = (v5013 ^ v4991)
   t74 = (v5024 * v4980)
   t75 = (v5031 ^ v5020)
   t76 = (v5044 ^ v5042)
   t77 = (v5046 * v5042)
   t78 = (v5057 >> 0x3c)
   t79 = (v5066 >> 0x20)
   t80 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t81 = (v5082 ^ v5035)
   t82 = (v5075 ^ v5053)
   t83 = (v5091 * v5042)
   t84 = (v5098 ^ v5020)
   t85 = (v5109 ^ v5102)
   t86 = (v4931 ^ v5020)
   t87 = (v5136 + v5118)
   t88 = (v5111 | v5084)
   t89 = concat(0x0, ((v5158 == 1) ? 0x1 : 0x0))
   t90 = (v5164 ^ v5162)
   t91 = (v5166 * v5162)
   t92 = (v5177 >> 0x3c)
   t93 = (v5186 >> 0x20)
   t94 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t95 = (v5195 ^ v5173)
   t96 = (v5202 * v5162)
   t97 = (v5209 ^ v5020)
   t98 = concat(0x0, ((v5235 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5281)
  t100 = (v5138 * v5289)
  t101 = (v5464 - v5447)
  t102 = (v5487 + v5447)
  t103 = (v5820 - v5812)
  t104 = (v5830 + v5822)
  t105 = (v6128 - v5886)
  t106 = (v6261 - v5886)
  t107 = (v6268 - v6151)
  t108 = (v6286 ^ v6284)
  t109 = (v6288 * v6284)
  t110 = (v6299 >> 0x3c)
  t111 = (v6308 >> 0x20)
  t112 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
  t113 = (v6324 + v6276)
  t114 = (v6317 ^ v6295)
  t115 = (v6334 * v6284)
  t116 = (v6347 ^ v6345)
  t117 = (v6349 * v6345)
  t118 = (v6360 >> 0x3c)
  t119 = (v6369 >> 0x20)
  t120 = (v6371 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t121 = (v6378 ^ v6356)
  t122 = (v6385 * v6345)
  t123 = (v6341 ^ v6392)
  t124 = (v6403 ^ v6396)
  t125 = (v6414 ^ v6412)
  t126 = (v6416 * v6412)
  t127 = (v6427 >> 0x3c)
  t128 = (v6436 >> 0x20)
  t129 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t130 = (v6445 ^ v6423)
  t131 = (v6452 * v6412)
  t132 = (v6459 ^ v6392)
  t133 = (v6470 ^ v6463)
  t134 = (v6494 + v5886)
  t135 = (v6504 - v6496)
  t136 = (v6472 | v6405)
  t137 = concat(extract<63:8>(v6405), ((v6536 == 1) ? 0x1 : 0x0))
  t138 = (v6542 ^ v6540)
  t139 = (v6544 * v6540)
  t140 = (v6555 >> 0x3c)
  t141 = (v6564 >> 0x20)
  t142 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t143 = concat(extract<63:8>(v6405), 0x0)
  t144 = (v6573 ^ v6551)
  t145 = (v6587 * v6540)
  t146 = (v6594 ^ v6392)
  t147 = concat(0x0, ((v6620 == 1) ? 0x1 : 0x0))
  t148 = (v5578 ^ v6624)
  t149 = (v6626 * v6624)
  t150 = (v6637 >> 0x3c)
  t151 = (v6646 >> 0x20)
  t152 = (v6648 >> (zext<64>(extract<7:0>(v6639)) & 0x3f))
  t153 = (v6655 ^ v6633)
  t154 = (v6671 * v6624)
  t155 = (v6678 ^ v6392)
  t156 = (v6682 - v5886)
  t157 = (v6689 - v6151)
  t158 = (v6721 + v6713)
  t159 = (v6496 + v5500)
  t160 = (v6747 + v6739)
  t161 = (v6860 - v6850)
  t162 = (v6846 + v6872)
  t163 = (v6827 - v6876)
  t164 = (v6902 - v6850)
  t165 = (v6911 - v6872)
  t166 = (v6935 + v6927)
  t167 = (v6872 + v6850)
  t168 = (v7025 - v6858)
  t169 = -(v6858)
  t170 = (v7043 - v7037)
  t171 = (v7037 + v7051)
  t172 = (v7071 + v7073)
  t173 = -(v7073)
  t174 = (v7140 - v7149)
  t175 = (v7151 & v7163)
  t176 = zext<?>(v7190)
  t177 = zext<?>(v7206)
  t178 = (v7153 & v7163)
  t179 = zext<?>(v7230)
  t180 = (v7231 << 0x2a)
  t181 = (v7239 | v7215)
  t182 = (v7253 - v7246)
  t183 = (v7265 - v7267)
  t184 = (v7283 * v5282)
  t185 = (v7289 + v7285)
  t186 = (v7335 + v7263)
  t187 = -(v7389)
  t188 = (v7403 - v7389)
  t189 = (v7463 - v7461)
  t190 = -(v7510)
  t191 = (v7502 - v7510)
  t192 = (v7522 + v7546)
  t193 = (v7538 - v7546)
  t194 = (v7591 - v7267)
  t195 = (v7593 - v7279)
  t196 = (v7611 + v7609)
  t197 = (v7589 + v5500)
  t198 = (v7621 + v7279)
  t199 = (v7639 + v7637)
  t200 = (v7672 * v5282)
  t201 = (v7285 - v7299)
  t202 = (v7686 + v7678)
  t203 = (v7708 + v7700)
  t204 = (v7700 - v7718)
  t205 = (v7722 + v7730)
  t206 = (v7746 + v7738)
  t207 = (v7760 + v7730)
  t208 = (v7674 + v2794)
  t209 = (v7780 + v7299)
  t210 = (v7796 + v7718)
  t211 = (v7836 + v7828)
  t212 = (v7838 + v6774)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v3314)
  t298 = extract<55:48>(v3314)
  t299 = extract<47:40>(v3314)
  t300 = extract<39:32>(v3314)
  t301 = extract<31:24>(v3314)
  t302 = extract<23:16>(v3314)
  t303 = extract<15:8>(v3314)
  t304 = extract<63:56>(v3340)
  t305 = extract<55:48>(v3340)
  t306 = extract<47:40>(v3340)
  t307 = extract<39:32>(v3340)
  t308 = extract<31:24>(v3340)
  t309 = extract<23:16>(v3340)
  t310 = extract<15:8>(v3340)
  t311 = extract<31:0>(v3475)
  t312 = (v3494 & 0x1fffff)
  t313 = extract<31:0>(v3610)
  t314 = -(v3590)
  t315 = (v3635 + extract<31:0>(v3659))
  t316 = extract<63:56>(v3721)
  t317 = extract<55:48>(v3721)
  t318 = extract<47:40>(v3721)
  t319 = extract<39:32>(v3721)
  t320 = extract<31:24>(v3721)
  t321 = extract<23:16>(v3721)
  t322 = extract<15:8>(v3721)
  t323 = (v3685 & 0x1fffff)
  t324 = extract<31:24>(v3741)
  t325 = extract<23:16>(v3741)
  t326 = extract<15:8>(v3741)
  t327 = extract<31:24>(v3756)
  t328 = extract<23:16>(v3756)
  t329 = extract<15:8>(v3756)
  t330 = extract<63:56>(v3775)
  t331 = extract<55:48>(v3775)
  t332 = extract<47:40>(v3775)
  t333 = extract<39:32>(v3775)
  t334 = extract<31:24>(v3775)
  t335 = extract<23:16>(v3775)
  t336 = extract<15:8>(v3775)
  t337 = -(v3741)
  t338 = extract<31:0>(v3808)
  t339 = extract<31:0>(v3659)
  t340 = (extract<31:0>(v3610) + extract<31:0>(v3659))
  t341 = (v3830 & 0x1fffff)
  t342 = extract<31:0>(v3853)
  t343 = (v3855 & v3820)
  t344 = (v3897 | v3810)
  t345 = (v3905 + extract<31:0>(v3775))
  t346 = (v3913 & 0x1fffff)
  t347 = (0x1fffff & v3913)
  t348 = extract<63:56>(v3773)
  t349 = extract<55:48>(v3773)
  t350 = extract<47:40>(v3773)
  t351 = extract<39:32>(v3773)
  t352 = extract<31:24>(v3773)
  t353 = extract<23:16>(v3773)
  t354 = extract<15:8>(v3773)
  t355 = extract<31:0>(v4219)
  t356 = -(v4078)
  t357 = (((((~(v4309) & ~(v4313)) == 1) ? 0x1 : 0x0) | (((v4296 == 1) ? 0x1 : 0x0) & ((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) | (((v3851 == 1) ? 0x1 : 0x0) & v3827)))) ^ extract<7:0>(v4219))
  t358 = zext<?>(v4385)
  t359 = extract<63:56>(v4401)
  t360 = extract<55:48>(v4401)
  t361 = extract<47:40>(v4401)
  t362 = extract<39:32>(v4401)
  t363 = extract<31:24>(v4401)
  t364 = extract<23:16>(v4401)
  t365 = extract<15:8>(v4401)
  t366 = extract<63:56>(v4901)
  t367 = extract<55:48>(v4901)
  t368 = extract<47:40>(v4901)
  t369 = extract<39:32>(v4901)
  t370 = extract<31:24>(v4901)
  t371 = extract<23:16>(v4901)
  t372 = extract<15:8>(v4901)
  t373 = extract<63:56>(v5118)
  t374 = extract<55:48>(v5118)
  t375 = extract<47:40>(v5118)
  t376 = extract<39:32>(v5118)
  t377 = extract<31:24>(v5118)
  t378 = extract<23:16>(v5118)
  t379 = extract<15:8>(v5118)
  t380 = (v5213 - v5220)
  t381 = (extract<31:0>(v5239) & extract<31:0>(v5160))
  t382 = extract<63:56>(v5282)
  t383 = extract<55:48>(v5282)
  t384 = extract<47:40>(v5282)
  t385 = extract<39:32>(v5282)
  t386 = extract<31:24>(v5281)
  t387 = extract<23:16>(v5281)
  t388 = extract<15:8>(v5281)
  t389 = extract<63:56>(v5513)
  t390 = extract<55:48>(v5513)
  t391 = extract<47:40>(v5513)
  t392 = extract<39:32>(v5513)
  t393 = extract<31:24>(v5513)
  t394 = extract<23:16>(v5513)
  t395 = extract<15:8>(v5513)
  t396 = extract<63:56>(v5526)
  t397 = extract<55:48>(v5526)
  t398 = extract<47:40>(v5526)
  t399 = extract<39:32>(v5526)
  t400 = extract<31:24>(v5526)
  t401 = extract<23:16>(v5526)
  t402 = extract<15:8>(v5526)
  t403 = extract<63:56>(v5552)
  t404 = extract<55:48>(v5552)
  t405 = extract<47:40>(v5552)
  t406 = extract<39:32>(v5552)
  t407 = extract<31:24>(v5552)
  t408 = extract<23:16>(v5552)
  t409 = extract<15:8>(v5552)
  t410 = extract<63:56>(v5565)
  t411 = extract<55:48>(v5565)
  t412 = extract<47:40>(v5565)
  t413 = extract<39:32>(v5565)
  t414 = extract<31:24>(v5565)
  t415 = extract<23:16>(v5565)
  t416 = extract<15:8>(v5565)
  t417 = extract<63:56>(v5580)
  t418 = extract<55:48>(v5580)
  t419 = extract<47:40>(v5580)
  t420 = extract<39:32>(v5580)
  t421 = extract<31:24>(v5580)
  t422 = extract<23:16>(v5580)
  t423 = extract<15:8>(v5580)
  t424 = extract<63:56>(v6217)
  t425 = extract<55:48>(v6217)
  t426 = extract<47:40>(v6217)
  t427 = extract<39:32>(v6217)
  t428 = extract<31:24>(v6217)
  t429 = extract<23:16>(v6217)
  t430 = extract<15:8>(v6217)
  t431 = (v6598 - v6605)
  t432 = extract<63:56>(v6774)
  t433 = extract<55:48>(v6774)
  t434 = extract<47:40>(v6774)
  t435 = extract<39:32>(v6774)
  t436 = extract<31:24>(v6774)
  t437 = extract<23:16>(v6774)
  t438 = extract<15:8>(v6774)
  t439 = extract<63:56>(v6782)
  t440 = extract<55:48>(v6782)
  t441 = extract<47:40>(v6782)
  t442 = extract<39:32>(v6782)
  t443 = extract<31:24>(v6782)
  t444 = extract<23:16>(v6782)
  t445 = extract<15:8>(v6782)
  t446 = extract<63:56>(v6974)
  t447 = extract<55:48>(v6974)
  t448 = extract<47:40>(v6974)
  t449 = extract<39:32>(v6974)
  t450 = extract<31:24>(v6974)
  t451 = extract<23:16>(v6974)
  t452 = extract<15:8>(v6974)
  t453 = extract<63:56>(v7119)
  t454 = extract<55:48>(v7119)
  t455 = extract<47:40>(v7119)
  t456 = extract<39:32>(v7119)
  t457 = extract<31:24>(v7119)
  t458 = extract<23:16>(v7119)
  t459 = extract<15:8>(v7119)
  t460 = extract<31:0>(v7188)
  t461 = (extract<31:0>(v7188) + zext<?>(v7200))
  t462 = (v7172 - v7215)
  t463 = (v7206 - (v7190 + zext<?>(v7224)))
  t464 = extract<63:56>(v7339)
  t465 = extract<55:48>(v7339)
  t466 = extract<47:40>(v7339)
  t467 = extract<39:32>(v7339)
  t468 = extract<31:24>(v7339)
  t469 = extract<23:16>(v7339)
  t470 = extract<15:8>(v7339)
  t471 = extract<63:56>(v7433)
  t472 = extract<55:48>(v7433)
  t473 = extract<47:40>(v7433)
  t474 = extract<39:32>(v7433)
  t475 = extract<31:24>(v7433)
  t476 = extract<23:16>(v7433)
  t477 = extract<15:8>(v7433)
  t478 = extract<63:56>(v7570)
  t479 = extract<55:48>(v7570)
  t480 = extract<47:40>(v7570)
  t481 = extract<39:32>(v7570)
  t482 = extract<31:24>(v7570)
  t483 = extract<23:16>(v7570)
  t484 = extract<15:8>(v7570)
  t485 = extract<63:56>(v7653)
  t486 = extract<55:48>(v7653)
  t487 = extract<47:40>(v7653)
  t488 = extract<39:32>(v7653)
  t489 = extract<31:24>(v7653)
  t490 = extract<23:16>(v7653)
  t491 = extract<15:8>(v7653)
  t492 = extract<7:0>(v7912)
  t493 = (0x2 * extract<7:0>(v7912))
  t494 = (0x3 * extract<7:0>(v7912))
  t495 = (0x4 * extract<7:0>(v7912))
  t496 = (0x5 * extract<7:0>(v7912))
  t497 = (0x6 * extract<7:0>(v7912))
  t498 = (0x7 * extract<7:0>(v7912))
  t499 = (0x8 * extract<7:0>(v7912))
  t500 = (0x9 * extract<7:0>(v7912))
  t501 = (0xa * extract<7:0>(v7912))
  t502 = (0xb * extract<7:0>(v7912))
  t503 = (0xc * extract<7:0>(v7912))
  t504 = (0xd * extract<7:0>(v7912))
  t505 = (0xe * extract<7:0>(v7912))
  t506 = (0xf * extract<7:0>(v7912))
  t507 = (0x10 * extract<7:0>(v7912))
  t508 = (0x11 * extract<7:0>(v7912))
  t509 = (0x12 * extract<7:0>(v7912))
  t510 = (0x13 * extract<7:0>(v7912))
  t511 = (0x14 * extract<7:0>(v7912))
  t512 = (0x15 * extract<7:0>(v7912))
  t513 = (0x16 * extract<7:0>(v7912))
  t514 = (0x17 * extract<7:0>(v7912))
  t515 = (0x18 * extract<7:0>(v7912))
  t516 = (0x19 * extract<7:0>(v7912))
  t517 = (0x1a * extract<7:0>(v7912))
  t518 = (0x1b * extract<7:0>(v7912))
  t519 = (0x1c * extract<7:0>(v7912))
  t520 = (0x1d * extract<7:0>(v7912))
  t521 = (0x1e * extract<7:0>(v7912))
  t522 = (0x1f * extract<7:0>(v7912))
  t523 = (0x20 * extract<7:0>(v7912))
  t524 = (0x21 * extract<7:0>(v7912))
  t525 = (0x22 * extract<7:0>(v7912))
  t526 = (0x23 * extract<7:0>(v7912))
  t527 = (0x24 * extract<7:0>(v7912))
  t528 = (0x25 * extract<7:0>(v7912))
  t529 = (0x26 * extract<7:0>(v7912))
  t530 = (0x27 * extract<7:0>(v7912))
  t531 = (0x28 * extract<7:0>(v7912))
  t532 = (0x29 * extract<7:0>(v7912))
  t533 = (0x2a * extract<7:0>(v7912))
  t534 = (0x2b * extract<7:0>(v7912))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423228b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425048f3: mov rbp, rsp
    rbp = v2770;

    // 0x1425048fd: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142504905: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14250490d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142504935: mov r10, rsi
    r10 = v2824;

    // 0x14250493f: mov rdx, rcx
    rdx = v2828;

    // 0x142504945: mov rsi, rdx
    rsi = v2832;

    // 0x142504958: imul rdi, r10
    rdi = v2852;

    // 0x14250498a: imul rsi, r10
    rsi = v2921;

    // 0x14250498e: mov r11, r10
    r11 = v2826;

    // 0x1425049b5: mov rdx, rcx
    rdx = v2982;

    // 0x1425049bb: mov r10, rsi
    r10 = v2975;

    // 0x142504a12: or rdx, rdi
    rdx = v3029;

    // 0x142504a20: add r10, rdx
    r10 = v3108;

    // 0x142504a4b: imul r10, r11
    r10 = v3165;

    // 0x142504a6f: imul rdx, r8
    rdx = v3204;

    // 0x142504a99: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142504aa5: add r10, rsi
    r10 = v3259;

    // 0x142504ab5: mov rdx, r9
    rdx = v3267;

    // 0x142504abb: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x142504aca: mov rsi, r14
    rsi = v3314;

    // 0x142504ad1: and rsi, rax
    rsi = t1;

    // 0x142504adf: mov r10, r9
    r10 = v3365;

    // 0x142504ae9: shr r14, 0x1a
    r14 = t2;

    // 0x142504aed: and r14, rax
    r14 = t3;

    // 0x142504af0: mov r15, rdx
    r15 = v3307;

    // 0x142504af7: mov rax, rdx
    rax = v3307;

    // 0x142504afe: mov rcx, rax
    rcx = v3414;

    // 0x142504b09: mov rax, r10
    rax = v3431;

    // 0x142504b14: mov rsi, r15
    rsi = v3444;

    // 0x142504b1b: add rsi, rcx
    rsi = v3418;

    // 0x142504b1e: mov r9, rsi
    r9 = v3457;

    // 0x142504b21: add rsi, rax
    rsi = v3437;

    // 0x142504b24: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x142504b30: lea edx, [rsi + r11]
    rdx = t4;

    // 0x142504b34: mov edi, edx
    rdi = t4;

    // 0x142504b36: sub edx, eax
    rdx = t4;

    // 0x142504b38: mov r13, rdx
    r13 = v3499;

    // 0x142504b52: mov rax, r11
    rax = v3475;

    // 0x142504b55: shr rax, 0x14
    rax = t5;

    // 0x142504b7c: and edi, r12d
    rdi = t6;

    // 0x142504b7f: and r13d, r12d
    r13 = t7;

    // 0x142504b82: mov r9, r13
    r9 = v3599;

    // 0x142504b85: mov rdx, r11
    rdx = v3475;

    // 0x142504b88: shr rdx, 0x15
    rdx = t8;

    // 0x142504b8c: mov r13, r8
    r13 = v3529;

    // 0x142504b99: add r13d, edx
    r13 = t9;

    // 0x142504ba0: seta al
    rax = t10;

    // 0x142504bb1: add r13d, eax
    r13 = t11;

    // 0x142504bb4: mov edi, r13d
    rdi = t11;

    // 0x142504bb7: sub r13d, esi
    r13 = t11;

    // 0x142504bba: sub r13d, ecx
    r13 = t11;

    // 0x142504bbd: mov ecx, r13d
    rcx = t11;

    // 0x142504bc0: shl r13, 0x15
    r13 = t12;

    // 0x142504bc4: or r9, r13
    r9 = t13;

    // 0x142504bce: mov r9d, edi
    r9 = t11;

    // 0x142504bd1: and r9d, r12d
    r9 = t14;

    // 0x142504bd8: and ecx, r12d
    rcx = t15;

    // 0x142504bde: mov rcx, r11
    rcx = v3475;

    // 0x142504be1: mov r13, r11
    r13 = v3475;

    // 0x142504be4: shr rcx, 0x2a
    rcx = t16;

    // 0x142504bf4: seta dil
    rdi = t17;

    // 0x142504bf8: mov ebx, edi
    rbx = t18;

    // 0x142504bfd: mov edi, eax
    rdi = t19;

    // 0x142504c02: add edx, eax
    rdx = t20;

    // 0x142504c0c: sete al
    rax = t21;

    // 0x142504c0f: mov r11d, eax
    r11 = t22;

    // 0x142504c15: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3365;

    // 0x142504c20: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3267;

    // 0x142504c2c: mov rax, qword ptr [rbp - 0x18]
    rax = v3314;

    // 0x142504c30: shr rax, 0x34
    rax = t23;

    // 0x142504c38: and r11d, edi
    r11 = t24;

    // 0x142504c3b: or r11d, ebx
    r11 = t25;

    // 0x142504c3e: add r11d, ecx
    r11 = t26;

    // 0x142504c41: mov rcx, r8
    rcx = v3529;

    // 0x142504c53: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3511;

    // 0x142504c89: mov rax, r13
    rax = v3773;

    // 0x142504c8c: shr rax, 0x29
    rax = t27;

    // 0x142504c93: lea edx, [r11 + rcx]
    rdx = t26;

    // 0x142504c9a: mov r10d, edx
    r10 = t26;

    // 0x142504c9d: and r10d, r12d
    r10 = t28;

    // 0x142504ca3: mov eax, dword ptr [rbp - 0x68]
    rax = t14;

    // 0x142504ccf: sub edx, esi
    rdx = t26;

    // 0x142504cd1: and r12d, edx
    r12 = t29;

    // 0x142504cd4: shl rdx, 0x2a
    rdx = t30;

    // 0x142504ce2: mov rax, qword ptr [rbp - 0xb8]
    rax = v3721;

    // 0x142504ce9: and rax, rdi
    rax = t31;

    // 0x142504cec: or rax, rdx
    rax = t32;

    // 0x142504cef: mov r8, rax
    r8 = v4197;

    // 0x142504cf9: mov rax, r13
    rax = v3773;

    // 0x142504cfc: shr rax, 0x3f
    rax = t33;

    // 0x142504d06: xor eax, edx
    rax = t34;

    // 0x142504d08: shr r13, 0x3e
    r13 = t35;

    // 0x142504d13: xor r13d, eax
    r13 = t34;

    // 0x142504d16: mov eax, dword ptr [rbp - 0x10]
    rax = t36;

    // 0x142504d19: and al, byte ptr [rbp - 0x78]
    rax = t37;

    // 0x142504d1c: mov edi, dword ptr [rbp - 0x80]
    rdi = t38;

    // 0x142504d1f: or dil, al
    rdi = t39;

    // 0x142504d29: sete al
    rax = t40;

    // 0x142504d2c: and al, dil
    rax = t41;

    // 0x142504d32: seta cl
    rcx = t42;

    // 0x142504d35: or cl, al
    rcx = t43;

    // 0x142504d37: xor cl, r13b
    rcx = t44;

    // 0x142504d3d: seta al
    rax = t45;

    // 0x142504d54: xor dl, cl
    rdx = t44;

    // 0x142504d56: movzx eax, dl
    rax = t46;

    // 0x142504d59: shl rax, 0x3f
    rax = t47;

    // 0x142504d5d: mov r15, r8
    r15 = v4204;

    // 0x142504d60: btr r15, 0x3f
    r15 = t48;

    // 0x142504d65: or r15, rax
    r15 = t49;

    // 0x142504d68: mov r12, r15
    r12 = v4401;

    // 0x142504d77: mov r14, qword ptr [rbp - 0x60]
    r14 = v3267;

    // 0x142504d7b: mov rbx, r14
    rbx = v4423;

    // 0x142504d8f: mov rax, r8
    rax = v4448;

    // 0x142504d9d: mov r15, r10
    r15 = v4461;

    // 0x142504dab: add r15, rdi
    r15 = v4474;

    // 0x142504dcd: mov r9, rsi
    r9 = v4486;

    // 0x142504dd8: mov r11, rcx
    r11 = v4490;

    // 0x142504ddb: sub rcx, rsi
    rcx = v4490;

    // 0x142504df1: mov r13, qword ptr [rbp - 0x50]
    r13 = v3563;

    // 0x142504e09: lea rsi, [rax + r12]
    rsi = t50;

    // 0x142504e0d: imul rsi, qword ptr [rbp - 8]
    rsi = v4584;

    // 0x142504e37: mov r14, qword ptr [rbp - 0x60]
    r14 = v3267;

    // 0x142504e3b: mov rbx, r14
    rbx = v4645;

    // 0x142504e4e: mov r10, rdx
    r10 = v4507;

    // 0x142504ea0: sub rax, rsi
    rax = t51;

    // 0x142504ea3: add rsi, r13
    rsi = t52;

    // 0x142504eb0: add rcx, rsi
    rcx = t53;

    // 0x142504eb3: mov r8, rcx
    r8 = v4845;

    // 0x142504ec5: mov r9, qword ptr [rbp - 0x18]
    r9 = v3314;

    // 0x142504ec9: mov rsi, r9
    rsi = v4861;

    // 0x142504ecc: xor rsi, rdx
    rsi = t54;

    // 0x142504ecf: imul rsi, rdx
    rsi = t55;

    // 0x142504ed3: mov rcx, rsi
    rcx = v4872;

    // 0x142504ed6: shr rcx, 0x3c
    rcx = t56;

    // 0x142504eda: mov rdi, rsi
    rdi = v4872;

    // 0x142504edd: shr rdi, 0x20
    rdi = t57;

    // 0x142504ee1: shr rdi, cl
    rdi = t58;

    // 0x142504ee4: add r8, rax
    r8 = v4853;

    // 0x142504eeb: xor rdi, rsi
    rdi = t59;

    // 0x142504eee: imul rdi, rdx
    rdi = t60;

    // 0x142504ef2: mov r10, rdi
    r10 = v4927;

    // 0x142504eff: mov rsi, r9
    rsi = v4861;

    // 0x142504f02: xor rsi, rdx
    rsi = t61;

    // 0x142504f05: imul rsi, rdx
    rsi = t62;

    // 0x142504f09: mov rcx, rsi
    rcx = v4944;

    // 0x142504f0c: shr rcx, 0x3c
    rcx = t63;

    // 0x142504f10: mov rax, rsi
    rax = v4944;

    // 0x142504f13: shr rax, 0x20
    rax = t64;

    // 0x142504f17: shr rax, cl
    rax = t65;

    // 0x142504f1a: xor rax, rsi
    rax = t66;

    // 0x142504f27: mov r8, r9
    r8 = v4861;

    // 0x142504f2a: xor r8, rdi
    r8 = t67;

    // 0x142504f2d: imul r8, rdi
    r8 = t68;

    // 0x142504f31: mov rcx, r8
    rcx = v4991;

    // 0x142504f34: shr rcx, 0x3c
    rcx = t69;

    // 0x142504f38: mov rsi, r8
    rsi = v4991;

    // 0x142504f3b: shr rsi, 0x20
    rsi = t70;

    // 0x142504f3f: shr rsi, cl
    rsi = t71;

    // 0x142504f42: imul rax, rdx
    rax = t72;

    // 0x142504f46: xor rsi, r8
    rsi = t73;

    // 0x142504f49: imul rsi, rdi
    rsi = t74;

    // 0x142504f4d: xor rsi, rax
    rsi = t75;

    // 0x142504f5a: mov rdi, r9
    rdi = v4861;

    // 0x142504f5d: xor rdi, rdx
    rdi = t76;

    // 0x142504f60: imul rdi, rdx
    rdi = t77;

    // 0x142504f64: mov rcx, rdi
    rcx = v5053;

    // 0x142504f67: shr rcx, 0x3c
    rcx = t78;

    // 0x142504f6b: mov r8, rdi
    r8 = v5053;

    // 0x142504f6e: shr r8, 0x20
    r8 = t79;

    // 0x142504f72: shr r8, cl
    r8 = t80;

    // 0x142504f7f: xor rcx, rsi
    rcx = t81;

    // 0x142504f82: xor r8, rdi
    r8 = t82;

    // 0x142504f85: imul r8, rdx
    r8 = t83;

    // 0x142504f89: xor r8, rax
    r8 = t84;

    // 0x142504f96: xor rsi, r8
    rsi = t85;

    // 0x142504f99: xor r10, rax
    r10 = t86;

    // 0x142504fad: add rbx, r10
    rbx = t87;

    // 0x142504fb2: or rsi, rcx
    rsi = t88;

    // 0x142504fb5: sete dl
    rdx = t89;

    // 0x142504fc2: mov rdi, r9
    rdi = v4861;

    // 0x142504fc5: xor rdi, r8
    rdi = t90;

    // 0x142504fc8: imul rdi, r8
    rdi = t91;

    // 0x142504fcc: mov rcx, rdi
    rcx = v5173;

    // 0x142504fcf: shr rcx, 0x3c
    rcx = t92;

    // 0x142504fd3: mov rsi, rdi
    rsi = v5173;

    // 0x142504fd6: shr rsi, 0x20
    rsi = t93;

    // 0x142504fda: shr rsi, cl
    rsi = t94;

    // 0x142504fdd: xor rsi, rdi
    rsi = t95;

    // 0x142504fe0: imul rsi, r8
    rsi = t96;

    // 0x142504fe4: xor rsi, rax
    rsi = t97;

    // 0x142504ff6: sete cl
    rcx = t98;

    // 0x142504ff9: mov r8, rcx
    r8 = v5237;

    // 0x142505006: mov rdi, r14
    rdi = v4645;

    // 0x142505009: xor rdi, rsi
    rdi = v5241;

    // 0x142505010: mov rcx, rdi
    rcx = v5252;

    // 0x142505017: mov rax, rdi
    rax = v5252;

    // 0x142505021: and r8d, edx
    r8 = t99;

    // 0x142505024: mov r9, r8
    r9 = v5282;

    // 0x14250503c: mov rdi, r14
    rdi = v4645;

    // 0x14250503f: xor rdi, rsi
    rdi = v5313;

    // 0x142505046: mov rcx, rdi
    rcx = v5324;

    // 0x14250504d: mov rdx, rdi
    rdx = v5324;

    // 0x14250506b: mov rdi, r14
    rdi = v4645;

    // 0x14250506e: xor rdi, rsi
    rdi = v5371;

    // 0x142505075: mov rcx, rdi
    rcx = v5382;

    // 0x14250507c: mov r8, rdi
    r8 = v5382;

    // 0x1425050aa: imul rbx, r9
    rbx = t100;

    // 0x1425050ae: mov r11, qword ptr [rbp - 0x90]
    r11 = v2826;

    // 0x1425050b8: mov r13, qword ptr [rbp - 0x20]
    r13 = v2796;

    // 0x1425050c9: sub r12, rbx
    r12 = t101;

    // 0x1425050d4: imul r12, rsi
    r12 = v5466;

    // 0x1425050db: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x1425050e2: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1425050e9: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1425050f1: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x142505101: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x14250510c: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x142505117: mov r15, qword ptr [rcx + 0x158]
    r15 = v2059;

    // 0x14250511e: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x142505136: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2883;

    // 0x14250514f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2954;

    // 0x14250516e: mov r9, r14
    r9 = v4645;

    // 0x142505171: mov rdi, r14
    rdi = v4645;

    // 0x142505174: xor rdi, r10
    rdi = v5629;

    // 0x14250517b: mov rcx, rdi
    rcx = v5642;

    // 0x142505182: mov r8, rdi
    r8 = v5642;

    // 0x142505196: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3116;

    // 0x1425051d7: xor r9, rdx
    r9 = v5745;

    // 0x1425051de: mov rcx, r9
    rcx = v5754;

    // 0x1425051e5: mov r8, r9
    r8 = v5754;

    // 0x142505200: add r12, rbx
    r12 = t102;

    // 0x142505203: mov rax, r8
    rax = v5794;

    // 0x142505206: sub rax, r12
    rax = t103;

    // 0x142505213: add r11, rax
    r11 = t104;

    // 0x142505224: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5539;

    // 0x142505228: mov rdx, rdi
    rdx = v5846;

    // 0x142505232: mov rcx, rdx
    rcx = v5857;

    // 0x142505239: mov r14, rdx
    r14 = v5857;

    // 0x142505243: add r11, r12
    r11 = v5812;

    // 0x142505246: mov rsi, rdi
    rsi = v5846;

    // 0x142505249: mov r8, rdi
    r8 = v5846;

    // 0x14250525d: mov rcx, rsi
    rcx = v5907;

    // 0x142505264: mov rdi, rsi
    rdi = v5907;

    // 0x142505296: mov rsi, r8
    rsi = v5896;

    // 0x1425052a0: mov rcx, rsi
    rcx = v5985;

    // 0x1425052a7: mov rdi, rsi
    rdi = v5985;

    // 0x1425052d2: mov rdi, r8
    rdi = v5896;

    // 0x1425052d5: mov r9, r8
    r9 = v5896;

    // 0x1425052df: mov rcx, rdi
    rcx = v6054;

    // 0x1425052e6: mov rbx, rdi
    rbx = v6054;

    // 0x14250530a: mov rdi, qword ptr [rbp - 8]
    rdi = v3048;

    // 0x14250531d: sub r8, r11
    r8 = t105;

    // 0x142505327: imul r8, rcx
    r8 = v6130;

    // 0x142505333: mov rbx, rcx
    rbx = v6169;

    // 0x142505340: mov rsi, r9
    rsi = v6045;

    // 0x14250534a: mov rcx, rsi
    rcx = v6184;

    // 0x142505351: mov rax, rsi
    rax = v6184;

    // 0x142505365: mov r10, qword ptr [rbp - 0x30]
    r10 = v3273;

    // 0x142505369: mov r9, qword ptr [rbp - 0x78]
    r9 = v4901;

    // 0x142505373: mov rdi, rbx
    rdi = v6230;

    // 0x142505384: sub rax, r11
    rax = t106;

    // 0x142505387: sub rax, r8
    rax = t107;

    // 0x142505394: mov rbx, r15
    rbx = v5578;

    // 0x142505397: xor rbx, rsi
    rbx = t108;

    // 0x14250539a: imul rbx, rsi
    rbx = t109;

    // 0x14250539e: mov rcx, rbx
    rcx = v6295;

    // 0x1425053a1: shr rcx, 0x3c
    rcx = t110;

    // 0x1425053a5: mov rdx, rbx
    rdx = v6295;

    // 0x1425053a8: shr rdx, 0x20
    rdx = t111;

    // 0x1425053ac: shr rdx, cl
    rdx = t112;

    // 0x1425053b9: add r12, rax
    r12 = t113;

    // 0x1425053bc: xor rdx, rbx
    rdx = t114;

    // 0x1425053bf: imul rdx, rsi
    rdx = t115;

    // 0x1425053cd: mov rbx, r15
    rbx = v5578;

    // 0x1425053d0: xor rbx, rsi
    rbx = t116;

    // 0x1425053d3: imul rbx, rsi
    rbx = t117;

    // 0x1425053d7: mov rcx, rbx
    rcx = v6356;

    // 0x1425053da: shr rcx, 0x3c
    rcx = t118;

    // 0x1425053de: mov rax, rbx
    rax = v6356;

    // 0x1425053e1: shr rax, 0x20
    rax = t119;

    // 0x1425053e5: shr rax, cl
    rax = t120;

    // 0x1425053e8: xor rax, rbx
    rax = t121;

    // 0x1425053eb: imul rax, rsi
    rax = t122;

    // 0x1425053ef: xor rdx, rax
    rdx = t123;

    // 0x1425053fc: xor rbx, rdx
    rbx = t124;

    // 0x142505409: mov rsi, r15
    rsi = v5578;

    // 0x14250540c: xor rsi, rdx
    rsi = t125;

    // 0x14250540f: imul rsi, rdx
    rsi = t126;

    // 0x142505413: mov rcx, rsi
    rcx = v6423;

    // 0x142505416: shr rcx, 0x3c
    rcx = t127;

    // 0x14250541a: mov r14, rsi
    r14 = v6423;

    // 0x14250541d: shr r14, 0x20
    r14 = t128;

    // 0x142505421: shr r14, cl
    r14 = t129;

    // 0x142505424: xor r14, rsi
    r14 = t130;

    // 0x142505427: imul r14, rdx
    r14 = t131;

    // 0x14250542b: xor r14, rax
    r14 = t132;

    // 0x142505438: xor rcx, r14
    rcx = t133;

    // 0x14250543f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3029;

    // 0x14250544a: lea rdx, [r8 + r12]
    rdx = v6151;

    // 0x14250544e: add rdx, r11
    rdx = t134;

    // 0x14250545b: sub rsi, rdx
    rsi = t135;

    // 0x14250546a: or rcx, rbx
    rcx = t136;

    // 0x14250546d: sete bl
    rbx = t137;

    // 0x14250547a: mov r10, r15
    r10 = v5578;

    // 0x14250547d: xor r10, r14
    r10 = t138;

    // 0x142505480: imul r10, r14
    r10 = t139;

    // 0x142505484: mov rcx, r10
    rcx = v6551;

    // 0x142505487: shr rcx, 0x3c
    rcx = t140;

    // 0x14250548b: mov r9, r10
    r9 = v6551;

    // 0x14250548e: shr r9, 0x20
    r9 = t141;

    // 0x142505492: shr r9, cl
    r9 = t142;

    // 0x142505495: and bl, dil
    rbx = t143;

    // 0x142505498: xor r9, r10
    r9 = t144;

    // 0x14250549b: imul r9, r14
    r9 = t145;

    // 0x14250549f: xor r9, rax
    r9 = t146;

    // 0x1425054b1: sete dil
    rdi = t147;

    // 0x1425054bf: xor r15, r9
    r15 = t148;

    // 0x1425054c2: imul r15, r9
    r15 = t149;

    // 0x1425054c6: mov rcx, r15
    rcx = v6633;

    // 0x1425054c9: shr rcx, 0x3c
    rcx = t150;

    // 0x1425054cd: mov r10, r15
    r10 = v6633;

    // 0x1425054d0: shr r10, 0x20
    r10 = t151;

    // 0x1425054d4: shr r10, cl
    r10 = t152;

    // 0x1425054dc: xor r10, r15
    r10 = t153;

    // 0x1425054df: imul r10, r9
    r10 = t154;

    // 0x1425054e3: xor r10, rax
    r10 = t155;

    // 0x1425054e6: sub r10, r11
    r10 = t156;

    // 0x1425054e9: sub r10, r8
    r10 = t157;

    // 0x1425054ec: sub r10, r12
    r10 = v6697;

    // 0x1425054ef: sub r10, rsi
    r10 = v6705;

    // 0x1425054fc: add rcx, r10
    rcx = t158;

    // 0x1425054ff: add rdx, qword ptr [rbp - 0x18]
    rdx = t159;

    // 0x142505503: add rdx, rsi
    rdx = v6731;

    // 0x142505510: add rax, rdx
    rax = t160;

    // 0x142505517: mov r14, rdi
    r14 = v6664;

    // 0x142505521: add rax, rcx
    rax = v6749;

    // 0x142505524: mov rbx, rax
    rbx = v6774;

    // 0x14250552b: mov r12, qword ptr [rbp - 0x20]
    r12 = v2796;

    // 0x142505538: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5597;

    // 0x14250553f: mov rdx, r13
    rdx = v6814;

    // 0x142505545: mov r8, qword ptr [rbp - 0x70]
    r8 = v5513;

    // 0x142505549: sub r8, rdx
    r8 = v6825;

    // 0x14250554c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5727;

    // 0x142505550: or rcx, qword ptr [rbp - 0x48]
    rcx = v5474;

    // 0x142505554: mov rdi, rcx
    rdi = v6837;

    // 0x142505557: imul rdi, r8
    rdi = v6827;

    // 0x14250555b: add rdx, rdi
    rdx = v6846;

    // 0x14250555e: mov rax, qword ptr [rbp - 0x28]
    rax = v5565;

    // 0x142505562: mov rsi, rax
    rsi = v6858;

    // 0x142505565: sub rsi, rdx
    rsi = t161;

    // 0x142505568: mov r10, qword ptr [rbp - 0x68]
    r10 = v6138;

    // 0x14250556c: imul rsi, r10
    rsi = v6862;

    // 0x142505570: add rdi, rsi
    rdi = t162;

    // 0x142505573: sub r8, rdi
    r8 = t163;

    // 0x142505576: mov r11, qword ptr [rbp - 8]
    r11 = v6230;

    // 0x14250557e: mov r9, r8
    r9 = v6894;

    // 0x14250558e: mov r15, r12
    r15 = v6795;

    // 0x142505591: sub rdi, rdx
    rdi = t164;

    // 0x142505594: sub rdi, rsi
    rdi = t165;

    // 0x142505597: sub rdi, r8
    rdi = v6919;

    // 0x1425055a4: add r8, rdi
    r8 = t166;

    // 0x1425055a7: add rsi, rdx
    rsi = t167;

    // 0x1425055aa: add rsi, r9
    rsi = v6945;

    // 0x1425055ad: mov rdx, r14
    rdx = v6761;

    // 0x1425055b0: or rdx, qword ptr [rbp - 0x30]
    rdx = v6514;

    // 0x1425055b8: add rsi, r8
    rsi = v6953;

    // 0x1425055bb: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1425055e5: mov r8, qword ptr [rbp - 0x10]
    r8 = v5526;

    // 0x1425055e9: sub r8, rax
    r8 = t168;

    // 0x1425055ec: mov rsi, rcx
    rsi = v6837;

    // 0x1425055ef: imul rsi, r8
    rsi = v7027;

    // 0x1425055f3: mov rdi, r9
    rdi = v7017;

    // 0x1425055f6: sub rdi, rax
    rdi = t169;

    // 0x1425055f9: mov rbx, rax
    rbx = v6858;

    // 0x1425055fc: sub rdi, rsi
    rdi = t170;

    // 0x1425055ff: mov rax, r8
    rax = v7027;

    // 0x142505605: lea r8, [rsi + rbx]
    r8 = t171;

    // 0x142505609: imul rdi, r10
    rdi = v7053;

    // 0x14250560d: mov r14, r10
    r14 = v6870;

    // 0x142505610: add r8, rdi
    r8 = t172;

    // 0x142505613: sub rax, rdi
    rax = t173;

    // 0x142505616: mov rsi, rdx
    rsi = v6963;

    // 0x142505619: or rsi, r11
    rsi = v6892;

    // 0x142505624: add rax, r8
    rax = v7079;

    // 0x14250562c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3773;

    // 0x142505633: lea rdi, [r8 + r13]
    rdi = v7138;

    // 0x142505637: or r8, r13
    r8 = v7138;

    // 0x14250563a: mov r10, r8
    r10 = v7142;

    // 0x14250563d: mov r8, rdi
    r8 = v7140;

    // 0x142505640: sub rdi, r10
    rdi = t174;

    // 0x142505643: mov r10, r13
    r10 = v6814;

    // 0x142505653: and r8, r15
    r8 = t175;

    // 0x14250565d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3775;

    // 0x142505664: or ebx, r11d
    rbx = t176;

    // 0x14250566a: adc r13d, r11d
    r13 = t177;

    // 0x14250566d: and rdi, r15
    rdi = t178;

    // 0x142505673: sbb r13d, ebx
    r13 = t179;

    // 0x142505676: shl r13, 0x2a
    r13 = t180;

    // 0x14250567a: or r13, rdi
    r13 = t181;

    // 0x14250567d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5552;

    // 0x142505681: sub rbx, r13
    rbx = t182;

    // 0x142505684: mov rax, r13
    rax = v7246;

    // 0x142505691: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5118;

    // 0x142505698: sub r8, rsi
    r8 = t183;

    // 0x14250569b: mov r11, qword ptr [rbp - 0x48]
    r11 = v5474;

    // 0x14250569f: imul r8, r11
    r8 = v7269;

    // 0x1425056ad: imul r10, qword ptr [rbp - 0x50]
    r10 = t184;

    // 0x1425056bc: add rdi, r10
    rdi = t185;

    // 0x1425056bf: imul rdi, r11
    rdi = v7291;

    // 0x1425056c6: mov r15, qword ptr [rbp - 8]
    r15 = v6230;

    // 0x1425056ca: or r11, r15
    r11 = v7303;

    // 0x1425056cd: or r11, rdx
    r11 = v7312;

    // 0x1425056d0: mov r13, qword ptr [rbp - 0x40]
    r13 = v5727;

    // 0x1425056d4: or r11, r13
    r11 = v7319;

    // 0x1425056d7: imul r11, rbx
    r11 = v7255;

    // 0x1425056db: add r11, rax
    r11 = t186;

    // 0x1425056de: mov rax, r12
    rax = v6982;

    // 0x1425056e9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2796;

    // 0x1425056f8: or r11, qword ptr [rbp - 0xe8]
    r11 = v3073;

    // 0x1425056ff: or r11, r15
    r11 = v7310;

    // 0x142505702: mov r15, qword ptr [rbp - 0x60]
    r15 = v3267;

    // 0x142505706: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4401;

    // 0x14250570d: sub r15, rbx
    r15 = t187;

    // 0x142505714: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4801;

    // 0x14250571b: sub r12, rbx
    r12 = t188;

    // 0x14250571e: add rbx, r15
    rbx = v7389;

    // 0x142505721: sub r12, r15
    r12 = v7405;

    // 0x142505728: add r12, rbx
    r12 = v7413;

    // 0x14250572b: mov rbx, rax
    rbx = v7347;

    // 0x142505735: or r11, rdx
    r11 = v6963;

    // 0x142505738: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5539;

    // 0x14250573c: mov rax, qword ptr [rbp - 0x28]
    rax = v5565;

    // 0x142505740: sub rax, rdx
    rax = t189;

    // 0x142505747: add r11, rdx
    r11 = v7461;

    // 0x142505751: mov r12, rbx
    r12 = v7441;

    // 0x142505754: mov r11, qword ptr [rbp - 0x88]
    r11 = v5580;

    // 0x14250575b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5614;

    // 0x142505762: sub r11, rdx
    r11 = v7498;

    // 0x142505765: imul rcx, r11
    rcx = v7502;

    // 0x142505769: sub r9, rdx
    r9 = v7017;

    // 0x14250576c: add rdx, rcx
    rdx = v7510;

    // 0x14250576f: sub r9, rcx
    r9 = t190;

    // 0x142505772: sub r11, rcx
    r11 = t191;

    // 0x142505775: imul r9, r14
    r9 = v7530;

    // 0x142505779: add rdx, r9
    rdx = t192;

    // 0x14250577c: sub r11, r9
    r11 = t193;

    // 0x142505784: add r11, rdx
    r11 = v7550;

    // 0x14250578e: mov rdx, rsi
    rdx = v7267;

    // 0x142505791: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5794;

    // 0x142505798: sub rcx, rsi
    rcx = t194;

    // 0x14250579b: sub rcx, r8
    rcx = t195;

    // 0x14250579e: mov rsi, rcx
    rsi = v7601;

    // 0x1425057ab: add rcx, rsi
    rcx = t196;

    // 0x1425057ae: add rdx, qword ptr [rbp - 0x18]
    rdx = t197;

    // 0x1425057b2: add rdx, r8
    rdx = t198;

    // 0x1425057b5: mov rsi, rdx
    rsi = v7629;

    // 0x1425057c2: add rdx, rsi
    rdx = t199;

    // 0x1425057c9: add rdx, rcx
    rdx = v7641;

    // 0x1425057dd: imul rcx, qword ptr [rbp - 0x50]
    rcx = t200;

    // 0x1425057e2: sub r10, rdi
    r10 = t201;

    // 0x1425057ef: add rdx, r10
    rdx = t202;

    // 0x1425057f6: sub r10, rdx
    r10 = v7678;

    // 0x142505803: add rsi, r10
    rsi = t203;

    // 0x142505806: imul rsi, r14
    rsi = v7710;

    // 0x14250580a: sub r10, rsi
    r10 = t204;

    // 0x142505817: lea r9, [r10 + r8]
    r9 = t205;

    // 0x142505820: sub r10, r9
    r10 = v7722;

    // 0x14250582d: add r11, r10
    r11 = t206;

    // 0x142505835: sub r10, r11
    r10 = v7738;

    // 0x142505838: add r10, r8
    r10 = t207;

    // 0x142505843: add rcx, qword ptr [rbp - 0xc8]
    rcx = t208;

    // 0x14250584a: add rcx, rdi
    rcx = t209;

    // 0x14250584d: add rcx, rdx
    rcx = v7788;

    // 0x142505850: add rcx, rsi
    rcx = t210;

    // 0x142505853: add rcx, r9
    rcx = v7804;

    // 0x142505856: add rcx, r11
    rcx = v7812;

    // 0x142505859: add rcx, r10
    rcx = v7820;

    // 0x142505866: add rdx, rcx
    rdx = t211;

    // 0x142505869: add rdx, qword ptr [rbp - 0x58]
    rdx = t212;

    // 0x142505874: pop rbp
    rbp = v2057;

    // 0x14049090d: mov rsp, r12
    rsp = v7496;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6974;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7119;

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
    r9 = v7339;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7433;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7477;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7570;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049091d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x140489973: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423228c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423228d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425048f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14250492e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x40ff9a2dea2d71dc;

    // 0x14250495f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x142504969: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2883;

    // 0x142504991: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2826;

    // 0x14250499e: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v2954;

    // 0x1425049d7: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xcc97576217888bc2;

    // 0x1425049eb: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x23d4a9d69aa8fc3c;

    // 0x1425049f2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3048;

    // 0x142504a00: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x23d4a9d69aa8fc3b;

    // 0x142504a0b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3073;

    // 0x142504a15: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3029;

    // 0x142504a23: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3116;

    // 0x142504a34: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x96;
    *(uint8_t*)0x7fff001fee16 = 0x38;
    *(uint8_t*)0x7fff001fee15 = 0x9;
    *(uint8_t*)0x7fff001fee14 = 0x5b;
    *(uint8_t*)0x7fff001fee13 = 0x6;
    *(uint8_t*)0x7fff001fee12 = 0xa6;
    *(uint8_t*)0x7fff001fee11 = 0x1;
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x142504aa8: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3273;

    // 0x142504ab1: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3267;

    // 0x142504ac3: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142504acd: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t297;
    *(uint8_t*)0x7fff001fee1e = t298;
    *(uint8_t*)0x7fff001fee1d = t299;
    *(uint8_t*)0x7fff001fee1c = t300;
    *(uint8_t*)0x7fff001fee1b = t301;
    *(uint8_t*)0x7fff001fee1a = t302;
    *(uint8_t*)0x7fff001fee19 = t303;
    *(uint64_t*)0x7fff001fee18 = v3314;

    // 0x142504ad4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t304;
    *(uint8_t*)0x7fff001fee0e = t305;
    *(uint8_t*)0x7fff001fee0d = t306;
    *(uint8_t*)0x7fff001fee0c = t307;
    *(uint8_t*)0x7fff001fee0b = t308;
    *(uint8_t*)0x7fff001fee0a = t309;
    *(uint8_t*)0x7fff001fee09 = t310;
    *(uint64_t*)0x7fff001fee08 = v3340;

    // 0x142504ae2: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3365;

    // 0x142504af3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x142504b01: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3414;

    // 0x142504b30: lea edx, [rsi + r11]
    *(bytes<0>*)<sym> = t311;

    // 0x142504b48: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3511;

    // 0x142504b6f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3563;

    // 0x142504b7c: and edi, r12d
    *(bytes<0>*)<sym> = t312;

    // 0x142504b7f: and r13d, r12d
    *(bytes<0>*)<sym> = t312;

    // 0x142504b99: add r13d, edx
    *(bytes<0>*)<sym> = t313;

    // 0x142504b9e: cmp ecx, edi
    *(bytes<0>*)<sym> = t314;

    // 0x142504ba5: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504bab: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142504bb1: add r13d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x142504bc7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t316;
    *(uint8_t*)0x7fff001fed7e = t317;
    *(uint8_t*)0x7fff001fed7d = t318;
    *(uint8_t*)0x7fff001fed7c = t319;
    *(uint8_t*)0x7fff001fed7b = t320;
    *(uint8_t*)0x7fff001fed7a = t321;
    *(uint8_t*)0x7fff001fed79 = t322;
    *(uint64_t*)0x7fff001fed78 = v3721;

    // 0x142504bd1: and r9d, r12d
    *(bytes<0>*)<sym> = t323;

    // 0x142504bd4: mov dword ptr [rbp - 0x68], r9d
    *(uint8_t*)0x7fff001fedcb = t324;
    *(uint8_t*)0x7fff001fedca = t325;
    *(uint8_t*)0x7fff001fedc9 = t326;
    *(uint32_t*)0x7fff001fedc8 = v3741;

    // 0x142504bd8: and ecx, r12d
    *(bytes<0>*)<sym> = t323;

    // 0x142504bdb: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = t327;
    *(uint8_t*)0x7fff001fedc2 = t328;
    *(uint8_t*)0x7fff001fedc1 = t329;
    *(uint32_t*)0x7fff001fedc0 = v3756;

    // 0x142504be8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t330;
    *(uint8_t*)0x7fff001fed56 = t331;
    *(uint8_t*)0x7fff001fed55 = t332;
    *(uint8_t*)0x7fff001fed54 = t333;
    *(uint8_t*)0x7fff001fed53 = t334;
    *(uint8_t*)0x7fff001fed52 = t335;
    *(uint8_t*)0x7fff001fed51 = t336;
    *(uint64_t*)0x7fff001fed50 = v3775;

    // 0x142504bf1: cmp ebx, r9d
    *(bytes<0>*)<sym> = t337;

    // 0x142504bf8: mov ebx, edi
    *(bytes<0>*)<sym> = t338;

    // 0x142504bfa: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = t338;

    // 0x142504bfd: mov edi, eax
    *(bytes<0>*)<sym> = t339;

    // 0x142504bff: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = t339;

    // 0x142504c02: add edx, eax
    *(bytes<0>*)<sym> = t340;

    // 0x142504c06: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t341;

    // 0x142504c0f: mov r11d, eax
    *(bytes<0>*)<sym> = t342;

    // 0x142504c12: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t342;

    // 0x142504c38: and r11d, edi
    *(bytes<0>*)<sym> = t343;

    // 0x142504c3b: or r11d, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x142504c3e: add r11d, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x142504c5a: cmp qword ptr [rbp - 0x48], rdi
    *(bytes<0>*)<sym> = v3414;

    // 0x142504c6e: cmp r8, rdi
    *(bytes<0>*)<sym> = v3529;

    // 0x142504c9d: and r10d, r12d
    *(bytes<0>*)<sym> = t346;

    // 0x142504ca6: cmp dword ptr [rbp - 0x70], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504cbb: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504cd1: and r12d, edx
    *(bytes<0>*)<sym> = t347;

    // 0x142504cf2: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t348;
    *(uint8_t*)0x7fff001fed5e = t349;
    *(uint8_t*)0x7fff001fed5d = t350;
    *(uint8_t*)0x7fff001fed5c = t351;
    *(uint8_t*)0x7fff001fed5b = t352;
    *(uint8_t*)0x7fff001fed5a = t353;
    *(uint8_t*)0x7fff001fed59 = t354;
    *(uint64_t*)0x7fff001fed58 = v3773;

    // 0x142504d06: xor eax, edx
    *(bytes<0>*)<sym> = t355;

    // 0x142504d16: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t342;

    // 0x142504d1c: mov edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t338;

    // 0x142504d22: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t346;

    // 0x142504d2f: cmp ecx, r10d
    *(bytes<0>*)<sym> = t356;

    // 0x142504d3a: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504d46: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504d56: movzx eax, dl
    *(bytes<0>*)<sym> = t357;
    *(bytes<0>*)<sym> = t358;

    // 0x142504d6b: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t359;
    *(uint8_t*)0x7fff001fed7e = t360;
    *(uint8_t*)0x7fff001fed7d = t361;
    *(uint8_t*)0x7fff001fed7c = t362;
    *(uint8_t*)0x7fff001fed7b = t363;
    *(uint8_t*)0x7fff001fed7a = t364;
    *(uint8_t*)0x7fff001fed79 = t365;
    *(uint64_t*)0x7fff001fed78 = v4401;

    // 0x142504e15: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504e58: cmp rdi, r15
    *(bytes<0>*)<sym> = v4474;

    // 0x142504e5f: cmp rdx, r15
    *(bytes<0>*)<sym> = v4507;

    // 0x142504e7f: cmp r11, r9
    *(bytes<0>*)<sym> = v4550;

    // 0x142504e96: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x22;
    *(uint8_t*)0x7fff001fed86 = 0xc6;
    *(uint8_t*)0x7fff001fed85 = 0xbb;
    *(uint8_t*)0x7fff001fed84 = 0xec;
    *(uint8_t*)0x7fff001fed83 = 0x4e;
    *(uint8_t*)0x7fff001fed82 = 0xfc;
    *(uint8_t*)0x7fff001fed81 = 0x25;
    *(uint64_t*)0x7fff001fed80 = v4801;

    // 0x142504ee7: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t366;
    *(uint8_t*)0x7fff001fedbe = t367;
    *(uint8_t*)0x7fff001fedbd = t368;
    *(uint8_t*)0x7fff001fedbc = t369;
    *(uint8_t*)0x7fff001fedbb = t370;
    *(uint8_t*)0x7fff001fedba = t371;
    *(uint8_t*)0x7fff001fedb9 = t372;
    *(uint64_t*)0x7fff001fedb8 = v4901;

    // 0x142504f9c: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t373;
    *(uint8_t*)0x7fff001fed9e = t374;
    *(uint8_t*)0x7fff001fed9d = t375;
    *(uint8_t*)0x7fff001fed9c = t376;
    *(uint8_t*)0x7fff001fed9b = t377;
    *(uint8_t*)0x7fff001fed9a = t378;
    *(uint8_t*)0x7fff001fed99 = t379;
    *(uint64_t*)0x7fff001fed98 = v5118;

    // 0x142504ff3: cmp rsi, rax
    *(bytes<0>*)<sym> = t380;

    // 0x142505021: and r8d, edx
    *(bytes<0>*)<sym> = t381;

    // 0x142505027: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v5282;

    // 0x1425050d0: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5474;

    // 0x1425050e5: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xaa;
    *(uint8_t*)0x7fff001fee1e = 0x45;
    *(uint8_t*)0x7fff001fee1d = 0x25;
    *(uint8_t*)0x7fff001fee1c = 0x9d;
    *(uint8_t*)0x7fff001fee1b = 0xa7;
    *(uint8_t*)0x7fff001fee1a = 0xec;
    *(uint8_t*)0x7fff001fee19 = 0x67;
    *(uint64_t*)0x7fff001fee18 = v5500;

    // 0x1425050ed: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t389;
    *(uint8_t*)0x7fff001fedc6 = t390;
    *(uint8_t*)0x7fff001fedc5 = t391;
    *(uint8_t*)0x7fff001fedc4 = t392;
    *(uint8_t*)0x7fff001fedc3 = t393;
    *(uint8_t*)0x7fff001fedc2 = t394;
    *(uint8_t*)0x7fff001fedc1 = t395;
    *(uint64_t*)0x7fff001fedc0 = v5513;

    // 0x1425050f5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t396;
    *(uint8_t*)0x7fff001fee26 = t397;
    *(uint8_t*)0x7fff001fee25 = t398;
    *(uint8_t*)0x7fff001fee24 = t399;
    *(uint8_t*)0x7fff001fee23 = t400;
    *(uint8_t*)0x7fff001fee22 = t401;
    *(uint8_t*)0x7fff001fee21 = t402;
    *(uint64_t*)0x7fff001fee20 = v5526;

    // 0x1425050fd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v5539;

    // 0x142505108: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t403;
    *(uint8_t*)0x7fff001fedb6 = t404;
    *(uint8_t*)0x7fff001fedb5 = t405;
    *(uint8_t*)0x7fff001fedb4 = t406;
    *(uint8_t*)0x7fff001fedb3 = t407;
    *(uint8_t*)0x7fff001fedb2 = t408;
    *(uint8_t*)0x7fff001fedb1 = t409;
    *(uint64_t*)0x7fff001fedb0 = v5552;

    // 0x142505113: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t410;
    *(uint8_t*)0x7fff001fee0e = t411;
    *(uint8_t*)0x7fff001fee0d = t412;
    *(uint8_t*)0x7fff001fee0c = t413;
    *(uint8_t*)0x7fff001fee0b = t414;
    *(uint8_t*)0x7fff001fee0a = t415;
    *(uint8_t*)0x7fff001fee09 = t416;
    *(uint64_t*)0x7fff001fee08 = v5565;

    // 0x142505125: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t417;
    *(uint8_t*)0x7fff001fedae = t418;
    *(uint8_t*)0x7fff001fedad = t419;
    *(uint8_t*)0x7fff001fedac = t420;
    *(uint8_t*)0x7fff001fedab = t421;
    *(uint8_t*)0x7fff001fedaa = t422;
    *(uint8_t*)0x7fff001feda9 = t423;
    *(uint64_t*)0x7fff001feda8 = v5580;

    // 0x14250513e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5597;

    // 0x14250515a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5614;

    // 0x14250519d: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001ff097 = t410;
    *(uint8_t*)0x7fff001ff096 = t411;
    *(uint8_t*)0x7fff001ff095 = t412;
    *(uint8_t*)0x7fff001ff094 = t413;
    *(uint8_t*)0x7fff001ff093 = t414;
    *(uint8_t*)0x7fff001ff092 = t415;
    *(uint8_t*)0x7fff001ff091 = t416;
    *(uint64_t*)0x7fff001ff090 = v5565;

    // 0x1425051b8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa4a1228a3535971;

    // 0x1425051c9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5727;

    // 0x1425051f9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x98;
    *(uint8_t*)0x7fff001fed96 = 0x75;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0xc4;
    *(uint8_t*)0x7fff001fed93 = 0x4c;
    *(uint8_t*)0x7fff001fed92 = 0x42;
    *(uint8_t*)0x7fff001fed91 = 0xa1;
    *(uint64_t*)0x7fff001fed90 = v5794;

    // 0x142505323: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6138;

    // 0x14250536d: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001ff00f = t424;
    *(uint8_t*)0x7fff001ff00e = t425;
    *(uint8_t*)0x7fff001ff00d = t426;
    *(uint8_t*)0x7fff001ff00c = t427;
    *(uint8_t*)0x7fff001ff00b = t428;
    *(uint8_t*)0x7fff001ff00a = t429;
    *(uint8_t*)0x7fff001ff009 = t430;
    *(uint64_t*)0x7fff001ff008 = v6217;

    // 0x142505376: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6230;

    // 0x142505462: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6514;

    // 0x1425054ae: cmp r9, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x14250551a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6664;

    // 0x142505527: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v6774;

    // 0x1425055c2: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t439;
    *(uint8_t*)0x7fff001fee46 = t440;
    *(uint8_t*)0x7fff001fee45 = t441;
    *(uint8_t*)0x7fff001fee44 = t442;
    *(uint8_t*)0x7fff001fee43 = t443;
    *(uint8_t*)0x7fff001fee42 = t444;
    *(uint8_t*)0x7fff001fee41 = t445;
    *(uint64_t*)0x7fff001fee40 = v6782;

    // 0x1425055c6: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t446;
    *(uint8_t*)0x7fff001fee4e = t447;
    *(uint8_t*)0x7fff001fee4d = t448;
    *(uint8_t*)0x7fff001fee4c = t449;
    *(uint8_t*)0x7fff001fee4b = t450;
    *(uint8_t*)0x7fff001fee4a = t451;
    *(uint8_t*)0x7fff001fee49 = t452;
    *(uint64_t*)0x7fff001fee48 = v6974;

    // 0x14250561c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7097;

    // 0x142505627: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t453;
    *(uint8_t*)0x7fff001fee76 = t454;
    *(uint8_t*)0x7fff001fee75 = t455;
    *(uint8_t*)0x7fff001fee74 = t456;
    *(uint8_t*)0x7fff001fee73 = t457;
    *(uint8_t*)0x7fff001fee72 = t458;
    *(uint8_t*)0x7fff001fee71 = t459;
    *(uint64_t*)0x7fff001fee70 = v7119;

    // 0x142505664: or ebx, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x142505667: cmp r8, r10
    *(bytes<0>*)<sym> = v7172;

    // 0x14250566a: adc r13d, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x142505670: cmp r8, rdi
    *(bytes<0>*)<sym> = t462;

    // 0x142505673: sbb r13d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x1425056e1: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v7339;

    // 0x14250572e: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t471;
    *(uint8_t*)0x7fff001fef36 = t472;
    *(uint8_t*)0x7fff001fef35 = t473;
    *(uint8_t*)0x7fff001fef34 = t474;
    *(uint8_t*)0x7fff001fef33 = t475;
    *(uint8_t*)0x7fff001fef32 = t476;
    *(uint8_t*)0x7fff001fef31 = t477;
    *(uint64_t*)0x7fff001fef30 = v7433;

    // 0x14250574a: mov qword ptr [rbx + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x60;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x4;
    *(uint64_t*)0x7fff001fef90 = v7477;

    // 0x142505787: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
    *(uint64_t*)0x7fff001fefb0 = v7570;

    // 0x1425057cc: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t485;
    *(uint8_t*)0x7fff001fefde = t486;
    *(uint8_t*)0x7fff001fefdd = t487;
    *(uint8_t*)0x7fff001fefdc = t488;
    *(uint8_t*)0x7fff001fefdb = t489;
    *(uint8_t*)0x7fff001fefda = t490;
    *(uint8_t*)0x7fff001fefd9 = t491;
    *(uint64_t*)0x7fff001fefd8 = v7653;

    // 0x140490910: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x140490915;

    // 0x14049091d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x140490921;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;
```
