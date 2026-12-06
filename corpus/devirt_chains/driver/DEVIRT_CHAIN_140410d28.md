# Devirtualized pseudocode — chain driver_140410d28

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410d28` |
| seed | `0x1d7eca139ea38c5c` |
| insns_emulated | `3653` |
| expected_insns | `1000` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22c6bbec4efc39fd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 940 |
| raw mem_writes | 6313 |
| stmts after lifting | 2155 |
| constant-only writes before fold | 1104 |
| constant-only writes after fold  | 1104 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 603 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x22c6bbec4efc25bf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x22c6bbec4efc39ff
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
   t59 = (v4853 + v4855)
   t60 = (v4894 ^ v4872)
   t61 = (v4920 * v4859)
   t62 = (v4935 ^ v4933)
   t63 = (v4937 * v4933)
   t64 = (v4948 >> 0x3c)
   t65 = (v4957 >> 0x20)
   t66 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t67 = (v4966 ^ v4944)
   t68 = (v4982 ^ v4980)
   t69 = (v4984 * v4980)
   t70 = (v4995 >> 0x3c)
   t71 = (v5004 >> 0x20)
   t72 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
   t73 = (v4973 * v4933)
   t74 = (v5013 ^ v4991)
   t75 = (v5024 * v4980)
   t76 = (v5031 ^ v5020)
   t77 = (v5044 ^ v5042)
   t78 = (v5046 * v5042)
   t79 = (v5057 >> 0x3c)
   t80 = (v5066 >> 0x20)
   t81 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t82 = (v5082 ^ v5035)
   t83 = (v5075 ^ v5053)
   t84 = (v5091 * v5042)
   t85 = (v5098 ^ v5020)
   t86 = (v5109 ^ v5102)
   t87 = (v4931 ^ v5020)
   t88 = (v5136 + v5118)
   t89 = (v5111 | v5084)
   t90 = concat(0x0, ((v5158 == 1) ? 0x1 : 0x0))
   t91 = (v5164 ^ v5162)
   t92 = (v5166 * v5162)
   t93 = (v5177 >> 0x3c)
   t94 = (v5186 >> 0x20)
   t95 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t96 = (v5195 ^ v5173)
   t97 = (v5202 * v5162)
   t98 = (v5209 ^ v5020)
   t99 = concat(0x0, ((v5235 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5281)
  t101 = (v5138 * v5289)
  t102 = (v5464 - v5447)
  t103 = (v5487 + v5447)
  t104 = (v5820 - v5812)
  t105 = (v5830 + v5822)
  t106 = (v6128 - v5886)
  t107 = (v6261 - v5886)
  t108 = (v6268 - v6151)
  t109 = (v6286 ^ v6284)
  t110 = (v6288 * v6284)
  t111 = (v6299 >> 0x3c)
  t112 = (v6308 >> 0x20)
  t113 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
  t114 = (v6324 + v6276)
  t115 = (v6317 ^ v6295)
  t116 = (v6334 * v6284)
  t117 = (v6347 ^ v6345)
  t118 = (v6349 * v6345)
  t119 = (v6360 >> 0x3c)
  t120 = (v6369 >> 0x20)
  t121 = (v6371 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t122 = (v6378 ^ v6356)
  t123 = (v6385 * v6345)
  t124 = (v6341 ^ v6392)
  t125 = (v6403 ^ v6396)
  t126 = (v6414 ^ v6412)
  t127 = (v6416 * v6412)
  t128 = (v6427 >> 0x3c)
  t129 = (v6436 >> 0x20)
  t130 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t131 = (v6445 ^ v6423)
  t132 = (v6452 * v6412)
  t133 = (v6459 ^ v6392)
  t134 = (v6470 ^ v6463)
  t135 = (v6494 + v5886)
  t136 = (v6504 - v6496)
  t137 = (v6472 | v6405)
  t138 = concat(extract<63:8>(v6405), ((v6536 == 1) ? 0x1 : 0x0))
  t139 = (v6542 ^ v6540)
  t140 = (v6544 * v6540)
  t141 = (v6555 >> 0x3c)
  t142 = (v6564 >> 0x20)
  t143 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t144 = concat(extract<63:8>(v6405), (((v6536 == 1) ? 0x1 : 0x0) & 0x1))
  t145 = (v6573 ^ v6551)
  t146 = (v6587 * v6540)
  t147 = (v6594 ^ v6392)
  t148 = concat(0x0, ((v6620 == 1) ? 0x1 : 0x0))
  t149 = (v5578 ^ v6624)
  t150 = (v6626 * v6624)
  t151 = (v6637 >> 0x3c)
  t152 = (v6646 >> 0x20)
  t153 = (v6648 >> (zext<64>(extract<7:0>(v6639)) & 0x3f))
  t154 = zext<?>(v6663)
  t155 = zext<?>(v6666)
  t156 = (v6655 ^ v6633)
  t157 = (v6674 * v6624)
  t158 = (v6681 ^ v6392)
  t159 = (v6685 - v5886)
  t160 = (v6692 - v6151)
  t161 = (v6708 - v6527)
  t162 = (v6724 + v6716)
  t163 = (v6496 + v5500)
  t164 = (v6734 + v6527)
  t165 = (v6750 + v6742)
  t166 = (v6726 * v6667)
  t167 = (v6752 + v6760)
  t168 = (v6863 - v6853)
  t169 = (v6849 + v6875)
  t170 = (v6830 - v6879)
  t171 = (v6905 - v6853)
  t172 = (v6914 - v6875)
  t173 = (v6938 + v6930)
  t174 = (v6875 + v6853)
  t175 = (v6964 | v6514)
  t176 = (v6940 * v6966)
  t177 = (v6956 + v6973)
  t178 = (v7028 - v6861)
  t179 = (v7044 - v6861)
  t180 = (v7046 - v7040)
  t181 = (v7040 + v7054)
  t182 = (v7074 + v7076)
  t183 = -(v7076)
  t184 = (v7090 * v7100)
  t185 = (v7118 + v7082)
  t186 = (v7143 - v7152)
  t187 = (v7154 & v7166)
  t188 = zext<?>(v7193)
  t189 = zext<?>(v7209)
  t190 = (v7156 & v7166)
  t191 = zext<?>(v7233)
  t192 = (v7234 << 0x2a)
  t193 = (v7242 | v7218)
  t194 = (v7256 - v7249)
  t195 = (v7268 - v7270)
  t196 = (v7286 * v5282)
  t197 = (v7292 + v7288)
  t198 = (v7315 | v6966)
  t199 = (v7331 * v7258)
  t200 = (v7338 + v7266)
  t201 = -(v7392)
  t202 = (v7406 - v7392)
  t203 = (v7424 * v6966)
  t204 = (v7432 + v7416)
  t205 = (v7466 - v7464)
  t206 = (v7457 * v7468)
  t207 = (v7476 + v7464)
  t208 = (v7517 - v7513)
  t209 = (v7505 - v7513)
  t210 = (v7525 + v7549)
  t211 = (v7541 - v7549)
  t212 = (v7561 * v7100)
  t213 = (v7569 + v7553)
  t214 = (v7594 - v7270)
  t215 = (v7596 - v7282)
  t216 = (v7614 + v7612)
  t217 = (v7592 + v5500)
  t218 = (v7624 + v7282)
  t219 = (v7642 + v7640)
  t220 = (v7675 * v5282)
  t221 = (v7288 - v7302)
  t222 = (v7689 + v7681)
  t223 = (v7711 + v7703)
  t224 = (v7703 - v7721)
  t225 = (v7725 + v7733)
  t226 = (v7749 + v7741)
  t227 = (v7741 - v7759)
  t228 = (v7763 + v7733)
  t229 = (v7771 * v6667)
  t230 = (v7677 + v2794)
  t231 = (v7783 + v7302)
  t232 = (v7799 + v7721)
  t233 = (v7815 + v7759)
  t234 = (v7823 + v7779)
  t235 = (v7839 + v7831)
  t236 = (v7841 + v6777)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v3314)
  t322 = extract<55:48>(v3314)
  t323 = extract<47:40>(v3314)
  t324 = extract<39:32>(v3314)
  t325 = extract<31:24>(v3314)
  t326 = extract<23:16>(v3314)
  t327 = extract<15:8>(v3314)
  t328 = extract<63:56>(v3340)
  t329 = extract<55:48>(v3340)
  t330 = extract<47:40>(v3340)
  t331 = extract<39:32>(v3340)
  t332 = extract<31:24>(v3340)
  t333 = extract<23:16>(v3340)
  t334 = extract<15:8>(v3340)
  t335 = extract<31:0>(v3475)
  t336 = (v3494 & 0x1fffff)
  t337 = extract<31:0>(v3610)
  t338 = -(v3590)
  t339 = (v3635 + extract<31:0>(v3659))
  t340 = extract<63:56>(v3721)
  t341 = extract<55:48>(v3721)
  t342 = extract<47:40>(v3721)
  t343 = extract<39:32>(v3721)
  t344 = extract<31:24>(v3721)
  t345 = extract<23:16>(v3721)
  t346 = extract<15:8>(v3721)
  t347 = (v3685 & 0x1fffff)
  t348 = extract<31:24>(v3741)
  t349 = extract<23:16>(v3741)
  t350 = extract<15:8>(v3741)
  t351 = extract<31:24>(v3756)
  t352 = extract<23:16>(v3756)
  t353 = extract<15:8>(v3756)
  t354 = extract<63:56>(v3775)
  t355 = extract<55:48>(v3775)
  t356 = extract<47:40>(v3775)
  t357 = extract<39:32>(v3775)
  t358 = extract<31:24>(v3775)
  t359 = extract<23:16>(v3775)
  t360 = extract<15:8>(v3775)
  t361 = -(v3741)
  t362 = extract<31:0>(v3808)
  t363 = extract<31:0>(v3659)
  t364 = (extract<31:0>(v3610) + extract<31:0>(v3659))
  t365 = (v3830 & 0x1fffff)
  t366 = extract<31:0>(v3853)
  t367 = (v3855 & v3820)
  t368 = (v3897 | v3810)
  t369 = (v3905 + extract<31:0>(v3775))
  t370 = (v3913 & 0x1fffff)
  t371 = (0x1fffff & v3913)
  t372 = extract<63:56>(v3773)
  t373 = extract<55:48>(v3773)
  t374 = extract<47:40>(v3773)
  t375 = extract<39:32>(v3773)
  t376 = extract<31:24>(v3773)
  t377 = extract<23:16>(v3773)
  t378 = extract<15:8>(v3773)
  t379 = extract<31:0>(v4219)
  t380 = -(v4078)
  t381 = (((((~(v4309) & ~(v4313)) == 1) ? 0x1 : 0x0) | (((v4296 == 1) ? 0x1 : 0x0) & ((((~(v3802) & ~(v3806)) == 1) ? 0x1 : 0x0) | (((v3851 == 1) ? 0x1 : 0x0) & v3827)))) ^ extract<7:0>(v4219))
  t382 = zext<?>(v4385)
  t383 = extract<63:56>(v4401)
  t384 = extract<55:48>(v4401)
  t385 = extract<47:40>(v4401)
  t386 = extract<39:32>(v4401)
  t387 = extract<31:24>(v4401)
  t388 = extract<23:16>(v4401)
  t389 = extract<15:8>(v4401)
  t390 = extract<63:56>(v4901)
  t391 = extract<55:48>(v4901)
  t392 = extract<47:40>(v4901)
  t393 = extract<39:32>(v4901)
  t394 = extract<31:24>(v4901)
  t395 = extract<23:16>(v4901)
  t396 = extract<15:8>(v4901)
  t397 = extract<63:56>(v5118)
  t398 = extract<55:48>(v5118)
  t399 = extract<47:40>(v5118)
  t400 = extract<39:32>(v5118)
  t401 = extract<31:24>(v5118)
  t402 = extract<23:16>(v5118)
  t403 = extract<15:8>(v5118)
  t404 = (v5213 - v5220)
  t405 = (extract<31:0>(v5239) & extract<31:0>(v5160))
  t406 = extract<63:56>(v5282)
  t407 = extract<55:48>(v5282)
  t408 = extract<47:40>(v5282)
  t409 = extract<39:32>(v5282)
  t410 = extract<31:24>(v5281)
  t411 = extract<23:16>(v5281)
  t412 = extract<15:8>(v5281)
  t413 = extract<63:56>(v5513)
  t414 = extract<55:48>(v5513)
  t415 = extract<47:40>(v5513)
  t416 = extract<39:32>(v5513)
  t417 = extract<31:24>(v5513)
  t418 = extract<23:16>(v5513)
  t419 = extract<15:8>(v5513)
  t420 = extract<63:56>(v5526)
  t421 = extract<55:48>(v5526)
  t422 = extract<47:40>(v5526)
  t423 = extract<39:32>(v5526)
  t424 = extract<31:24>(v5526)
  t425 = extract<23:16>(v5526)
  t426 = extract<15:8>(v5526)
  t427 = extract<63:56>(v5552)
  t428 = extract<55:48>(v5552)
  t429 = extract<47:40>(v5552)
  t430 = extract<39:32>(v5552)
  t431 = extract<31:24>(v5552)
  t432 = extract<23:16>(v5552)
  t433 = extract<15:8>(v5552)
  t434 = extract<63:56>(v5565)
  t435 = extract<55:48>(v5565)
  t436 = extract<47:40>(v5565)
  t437 = extract<39:32>(v5565)
  t438 = extract<31:24>(v5565)
  t439 = extract<23:16>(v5565)
  t440 = extract<15:8>(v5565)
  t441 = extract<63:56>(v5580)
  t442 = extract<55:48>(v5580)
  t443 = extract<47:40>(v5580)
  t444 = extract<39:32>(v5580)
  t445 = extract<31:24>(v5580)
  t446 = extract<23:16>(v5580)
  t447 = extract<15:8>(v5580)
  t448 = extract<63:56>(v6217)
  t449 = extract<55:48>(v6217)
  t450 = extract<47:40>(v6217)
  t451 = extract<39:32>(v6217)
  t452 = extract<31:24>(v6217)
  t453 = extract<23:16>(v6217)
  t454 = extract<15:8>(v6217)
  t455 = (v6598 - v6605)
  t456 = (((v6536 == 1) ? 0x1 : 0x0) & 0x1)
  t457 = zext<?>(v6662)
  t458 = (extract<31:0>(v6622) & v6663)
  t459 = extract<63:56>(v6667)
  t460 = extract<55:48>(v6667)
  t461 = extract<47:40>(v6667)
  t462 = extract<39:32>(v6667)
  t463 = extract<31:24>(v6666)
  t464 = extract<23:16>(v6666)
  t465 = extract<15:8>(v6666)
  t466 = extract<63:56>(v6777)
  t467 = extract<55:48>(v6777)
  t468 = extract<47:40>(v6777)
  t469 = extract<39:32>(v6777)
  t470 = extract<31:24>(v6777)
  t471 = extract<23:16>(v6777)
  t472 = extract<15:8>(v6777)
  t473 = extract<63:56>(v6785)
  t474 = extract<55:48>(v6785)
  t475 = extract<47:40>(v6785)
  t476 = extract<39:32>(v6785)
  t477 = extract<31:24>(v6785)
  t478 = extract<23:16>(v6785)
  t479 = extract<15:8>(v6785)
  t480 = extract<63:56>(v6977)
  t481 = extract<55:48>(v6977)
  t482 = extract<47:40>(v6977)
  t483 = extract<39:32>(v6977)
  t484 = extract<31:24>(v6977)
  t485 = extract<23:16>(v6977)
  t486 = extract<15:8>(v6977)
  t487 = extract<63:56>(v7100)
  t488 = extract<55:48>(v7100)
  t489 = extract<47:40>(v7100)
  t490 = extract<39:32>(v7100)
  t491 = extract<31:24>(v7100)
  t492 = extract<23:16>(v7100)
  t493 = extract<15:8>(v7100)
  t494 = extract<63:56>(v7122)
  t495 = extract<55:48>(v7122)
  t496 = extract<47:40>(v7122)
  t497 = extract<39:32>(v7122)
  t498 = extract<31:24>(v7122)
  t499 = extract<23:16>(v7122)
  t500 = extract<15:8>(v7122)
  t501 = extract<31:0>(v7191)
  t502 = (extract<31:0>(v7191) + zext<?>(v7203))
  t503 = (v7175 - v7218)
  t504 = (v7209 - (v7193 + zext<?>(v7227)))
  t505 = extract<63:56>(v7342)
  t506 = extract<55:48>(v7342)
  t507 = extract<47:40>(v7342)
  t508 = extract<39:32>(v7342)
  t509 = extract<31:24>(v7342)
  t510 = extract<23:16>(v7342)
  t511 = extract<15:8>(v7342)
  t512 = extract<63:56>(v7436)
  t513 = extract<55:48>(v7436)
  t514 = extract<47:40>(v7436)
  t515 = extract<39:32>(v7436)
  t516 = extract<31:24>(v7436)
  t517 = extract<23:16>(v7436)
  t518 = extract<15:8>(v7436)
  t519 = extract<63:56>(v7480)
  t520 = extract<55:48>(v7480)
  t521 = extract<47:40>(v7480)
  t522 = extract<39:32>(v7480)
  t523 = extract<31:24>(v7480)
  t524 = extract<23:16>(v7480)
  t525 = extract<15:8>(v7480)
  t526 = extract<63:56>(v7573)
  t527 = extract<55:48>(v7573)
  t528 = extract<47:40>(v7573)
  t529 = extract<39:32>(v7573)
  t530 = extract<31:24>(v7573)
  t531 = extract<23:16>(v7573)
  t532 = extract<15:8>(v7573)
  t533 = extract<63:56>(v7656)
  t534 = extract<55:48>(v7656)
  t535 = extract<47:40>(v7656)
  t536 = extract<39:32>(v7656)
  t537 = extract<31:24>(v7656)
  t538 = extract<23:16>(v7656)
  t539 = extract<15:8>(v7656)
  t540 = extract<7:0>(v7915)
  t541 = (0x2 * extract<7:0>(v7915))
  t542 = (0x3 * extract<7:0>(v7915))
  t543 = (0x4 * extract<7:0>(v7915))
  t544 = (0x5 * extract<7:0>(v7915))
  t545 = (0x6 * extract<7:0>(v7915))
  t546 = (0x7 * extract<7:0>(v7915))
  t547 = (0x8 * extract<7:0>(v7915))
  t548 = (0x9 * extract<7:0>(v7915))
  t549 = (0xa * extract<7:0>(v7915))
  t550 = (0xb * extract<7:0>(v7915))
  t551 = (0xc * extract<7:0>(v7915))
  t552 = (0xd * extract<7:0>(v7915))
  t553 = (0xe * extract<7:0>(v7915))
  t554 = (0xf * extract<7:0>(v7915))
  t555 = (0x10 * extract<7:0>(v7915))
  t556 = (0x11 * extract<7:0>(v7915))
  t557 = (0x12 * extract<7:0>(v7915))
  t558 = (0x13 * extract<7:0>(v7915))
  t559 = (0x14 * extract<7:0>(v7915))
  t560 = (0x15 * extract<7:0>(v7915))
  t561 = (0x16 * extract<7:0>(v7915))
  t562 = (0x17 * extract<7:0>(v7915))
  t563 = (0x18 * extract<7:0>(v7915))
  t564 = (0x19 * extract<7:0>(v7915))
  t565 = (0x1a * extract<7:0>(v7915))
  t566 = (0x1b * extract<7:0>(v7915))
  t567 = (0x1c * extract<7:0>(v7915))
  t568 = (0x1d * extract<7:0>(v7915))
  t569 = (0x1e * extract<7:0>(v7915))
  t570 = (0x1f * extract<7:0>(v7915))
  t571 = (0x20 * extract<7:0>(v7915))
  t572 = (0x21 * extract<7:0>(v7915))
  t573 = (0x22 * extract<7:0>(v7915))
  t574 = (0x23 * extract<7:0>(v7915))
  t575 = (0x24 * extract<7:0>(v7915))
  t576 = (0x25 * extract<7:0>(v7915))
  t577 = (0x26 * extract<7:0>(v7915))
  t578 = (0x27 * extract<7:0>(v7915))
  t579 = (0x28 * extract<7:0>(v7915))
  t580 = (0x29 * extract<7:0>(v7915))
  t581 = (0x2a * extract<7:0>(v7915))
  t582 = (0x2b * extract<7:0>(v7915))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400af473: mov rax, qword ptr [r12]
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

    // 0x142504a19: imul rdx, rsi
    rdx = v3004;

    // 0x142504a4b: imul r10, r11
    r10 = v3165;

    // 0x142504a6f: imul rdx, r8
    rdx = v3204;

    // 0x142504a99: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142504aa1: imul rsi, rdi
    rsi = v3243;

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

    // 0x142504eb6: imul rax, qword ptr [rbp - 0x58]
    rax = v4827;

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
    r8 = t59;

    // 0x142504eeb: xor rdi, rsi
    rdi = t60;

    // 0x142504eee: imul rdi, rdx
    rdi = t61;

    // 0x142504ef2: mov r10, rdi
    r10 = v4927;

    // 0x142504eff: mov rsi, r9
    rsi = v4861;

    // 0x142504f02: xor rsi, rdx
    rsi = t62;

    // 0x142504f05: imul rsi, rdx
    rsi = t63;

    // 0x142504f09: mov rcx, rsi
    rcx = v4944;

    // 0x142504f0c: shr rcx, 0x3c
    rcx = t64;

    // 0x142504f10: mov rax, rsi
    rax = v4944;

    // 0x142504f13: shr rax, 0x20
    rax = t65;

    // 0x142504f17: shr rax, cl
    rax = t66;

    // 0x142504f1a: xor rax, rsi
    rax = t67;

    // 0x142504f27: mov r8, r9
    r8 = v4861;

    // 0x142504f2a: xor r8, rdi
    r8 = t68;

    // 0x142504f2d: imul r8, rdi
    r8 = t69;

    // 0x142504f31: mov rcx, r8
    rcx = v4991;

    // 0x142504f34: shr rcx, 0x3c
    rcx = t70;

    // 0x142504f38: mov rsi, r8
    rsi = v4991;

    // 0x142504f3b: shr rsi, 0x20
    rsi = t71;

    // 0x142504f3f: shr rsi, cl
    rsi = t72;

    // 0x142504f42: imul rax, rdx
    rax = t73;

    // 0x142504f46: xor rsi, r8
    rsi = t74;

    // 0x142504f49: imul rsi, rdi
    rsi = t75;

    // 0x142504f4d: xor rsi, rax
    rsi = t76;

    // 0x142504f5a: mov rdi, r9
    rdi = v4861;

    // 0x142504f5d: xor rdi, rdx
    rdi = t77;

    // 0x142504f60: imul rdi, rdx
    rdi = t78;

    // 0x142504f64: mov rcx, rdi
    rcx = v5053;

    // 0x142504f67: shr rcx, 0x3c
    rcx = t79;

    // 0x142504f6b: mov r8, rdi
    r8 = v5053;

    // 0x142504f6e: shr r8, 0x20
    r8 = t80;

    // 0x142504f72: shr r8, cl
    r8 = t81;

    // 0x142504f7f: xor rcx, rsi
    rcx = t82;

    // 0x142504f82: xor r8, rdi
    r8 = t83;

    // 0x142504f85: imul r8, rdx
    r8 = t84;

    // 0x142504f89: xor r8, rax
    r8 = t85;

    // 0x142504f96: xor rsi, r8
    rsi = t86;

    // 0x142504f99: xor r10, rax
    r10 = t87;

    // 0x142504fad: add rbx, r10
    rbx = t88;

    // 0x142504fb2: or rsi, rcx
    rsi = t89;

    // 0x142504fb5: sete dl
    rdx = t90;

    // 0x142504fc2: mov rdi, r9
    rdi = v4861;

    // 0x142504fc5: xor rdi, r8
    rdi = t91;

    // 0x142504fc8: imul rdi, r8
    rdi = t92;

    // 0x142504fcc: mov rcx, rdi
    rcx = v5173;

    // 0x142504fcf: shr rcx, 0x3c
    rcx = t93;

    // 0x142504fd3: mov rsi, rdi
    rsi = v5173;

    // 0x142504fd6: shr rsi, 0x20
    rsi = t94;

    // 0x142504fda: shr rsi, cl
    rsi = t95;

    // 0x142504fdd: xor rsi, rdi
    rsi = t96;

    // 0x142504fe0: imul rsi, r8
    rsi = t97;

    // 0x142504fe4: xor rsi, rax
    rsi = t98;

    // 0x142504ff6: sete cl
    rcx = t99;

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
    r8 = t100;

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
    rbx = t101;

    // 0x1425050ae: mov r11, qword ptr [rbp - 0x90]
    r11 = v2826;

    // 0x1425050b8: mov r13, qword ptr [rbp - 0x20]
    r13 = v2796;

    // 0x1425050c9: sub r12, rbx
    r12 = t102;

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
    r12 = t103;

    // 0x142505203: mov rax, r8
    rax = v5794;

    // 0x142505206: sub rax, r12
    rax = t104;

    // 0x142505213: add r11, rax
    r11 = t105;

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
    r8 = t106;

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
    rax = t107;

    // 0x142505387: sub rax, r8
    rax = t108;

    // 0x142505394: mov rbx, r15
    rbx = v5578;

    // 0x142505397: xor rbx, rsi
    rbx = t109;

    // 0x14250539a: imul rbx, rsi
    rbx = t110;

    // 0x14250539e: mov rcx, rbx
    rcx = v6295;

    // 0x1425053a1: shr rcx, 0x3c
    rcx = t111;

    // 0x1425053a5: mov rdx, rbx
    rdx = v6295;

    // 0x1425053a8: shr rdx, 0x20
    rdx = t112;

    // 0x1425053ac: shr rdx, cl
    rdx = t113;

    // 0x1425053b9: add r12, rax
    r12 = t114;

    // 0x1425053bc: xor rdx, rbx
    rdx = t115;

    // 0x1425053bf: imul rdx, rsi
    rdx = t116;

    // 0x1425053cd: mov rbx, r15
    rbx = v5578;

    // 0x1425053d0: xor rbx, rsi
    rbx = t117;

    // 0x1425053d3: imul rbx, rsi
    rbx = t118;

    // 0x1425053d7: mov rcx, rbx
    rcx = v6356;

    // 0x1425053da: shr rcx, 0x3c
    rcx = t119;

    // 0x1425053de: mov rax, rbx
    rax = v6356;

    // 0x1425053e1: shr rax, 0x20
    rax = t120;

    // 0x1425053e5: shr rax, cl
    rax = t121;

    // 0x1425053e8: xor rax, rbx
    rax = t122;

    // 0x1425053eb: imul rax, rsi
    rax = t123;

    // 0x1425053ef: xor rdx, rax
    rdx = t124;

    // 0x1425053fc: xor rbx, rdx
    rbx = t125;

    // 0x142505409: mov rsi, r15
    rsi = v5578;

    // 0x14250540c: xor rsi, rdx
    rsi = t126;

    // 0x14250540f: imul rsi, rdx
    rsi = t127;

    // 0x142505413: mov rcx, rsi
    rcx = v6423;

    // 0x142505416: shr rcx, 0x3c
    rcx = t128;

    // 0x14250541a: mov r14, rsi
    r14 = v6423;

    // 0x14250541d: shr r14, 0x20
    r14 = t129;

    // 0x142505421: shr r14, cl
    r14 = t130;

    // 0x142505424: xor r14, rsi
    r14 = t131;

    // 0x142505427: imul r14, rdx
    r14 = t132;

    // 0x14250542b: xor r14, rax
    r14 = t133;

    // 0x142505438: xor rcx, r14
    rcx = t134;

    // 0x14250543f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3029;

    // 0x14250544a: lea rdx, [r8 + r12]
    rdx = v6151;

    // 0x14250544e: add rdx, r11
    rdx = t135;

    // 0x14250545b: sub rsi, rdx
    rsi = t136;

    // 0x142505466: imul rsi, r9
    rsi = v6506;

    // 0x14250546a: or rcx, rbx
    rcx = t137;

    // 0x14250546d: sete bl
    rbx = t138;

    // 0x14250547a: mov r10, r15
    r10 = v5578;

    // 0x14250547d: xor r10, r14
    r10 = t139;

    // 0x142505480: imul r10, r14
    r10 = t140;

    // 0x142505484: mov rcx, r10
    rcx = v6551;

    // 0x142505487: shr rcx, 0x3c
    rcx = t141;

    // 0x14250548b: mov r9, r10
    r9 = v6551;

    // 0x14250548e: shr r9, 0x20
    r9 = t142;

    // 0x142505492: shr r9, cl
    r9 = t143;

    // 0x142505495: and bl, dil
    rbx = t144;

    // 0x142505498: xor r9, r10
    r9 = t145;

    // 0x14250549b: imul r9, r14
    r9 = t146;

    // 0x14250549f: xor r9, rax
    r9 = t147;

    // 0x1425054b1: sete dil
    rdi = t148;

    // 0x1425054bf: xor r15, r9
    r15 = t149;

    // 0x1425054c2: imul r15, r9
    r15 = t150;

    // 0x1425054c6: mov rcx, r15
    rcx = v6633;

    // 0x1425054c9: shr rcx, 0x3c
    rcx = t151;

    // 0x1425054cd: mov r10, r15
    r10 = v6633;

    // 0x1425054d0: shr r10, 0x20
    r10 = t152;

    // 0x1425054d4: shr r10, cl
    r10 = t153;

    // 0x1425054d7: movzx ecx, bl
    rcx = t154;

    // 0x1425054da: and edi, ecx
    rdi = t155;

    // 0x1425054dc: xor r10, r15
    r10 = t156;

    // 0x1425054df: imul r10, r9
    r10 = t157;

    // 0x1425054e3: xor r10, rax
    r10 = t158;

    // 0x1425054e6: sub r10, r11
    r10 = t159;

    // 0x1425054e9: sub r10, r8
    r10 = t160;

    // 0x1425054ec: sub r10, r12
    r10 = v6700;

    // 0x1425054ef: sub r10, rsi
    r10 = t161;

    // 0x1425054fc: add rcx, r10
    rcx = t162;

    // 0x1425054ff: add rdx, qword ptr [rbp - 0x18]
    rdx = t163;

    // 0x142505503: add rdx, rsi
    rdx = t164;

    // 0x142505510: add rax, rdx
    rax = t165;

    // 0x142505513: imul rcx, rdi
    rcx = t166;

    // 0x142505517: mov r14, rdi
    r14 = v6667;

    // 0x142505521: add rax, rcx
    rax = t167;

    // 0x142505524: mov rbx, rax
    rbx = v6777;

    // 0x14250552b: mov r12, qword ptr [rbp - 0x20]
    r12 = v2796;

    // 0x142505538: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5597;

    // 0x14250553f: mov rdx, r13
    rdx = v6817;

    // 0x142505545: mov r8, qword ptr [rbp - 0x70]
    r8 = v5513;

    // 0x142505549: sub r8, rdx
    r8 = v6828;

    // 0x14250554c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5727;

    // 0x142505550: or rcx, qword ptr [rbp - 0x48]
    rcx = v5474;

    // 0x142505554: mov rdi, rcx
    rdi = v6840;

    // 0x142505557: imul rdi, r8
    rdi = v6830;

    // 0x14250555b: add rdx, rdi
    rdx = v6849;

    // 0x14250555e: mov rax, qword ptr [rbp - 0x28]
    rax = v5565;

    // 0x142505562: mov rsi, rax
    rsi = v6861;

    // 0x142505565: sub rsi, rdx
    rsi = t168;

    // 0x142505568: mov r10, qword ptr [rbp - 0x68]
    r10 = v6138;

    // 0x14250556c: imul rsi, r10
    rsi = v6865;

    // 0x142505570: add rdi, rsi
    rdi = t169;

    // 0x142505573: sub r8, rdi
    r8 = t170;

    // 0x142505576: mov r11, qword ptr [rbp - 8]
    r11 = v6230;

    // 0x14250557e: mov r9, r8
    r9 = v6897;

    // 0x14250558e: mov r15, r12
    r15 = v6798;

    // 0x142505591: sub rdi, rdx
    rdi = t171;

    // 0x142505594: sub rdi, rsi
    rdi = t172;

    // 0x142505597: sub rdi, r8
    rdi = v6922;

    // 0x1425055a4: add r8, rdi
    r8 = t173;

    // 0x1425055a7: add rsi, rdx
    rsi = t174;

    // 0x1425055aa: add rsi, r9
    rsi = v6948;

    // 0x1425055ad: mov rdx, r14
    rdx = v6764;

    // 0x1425055b0: or rdx, qword ptr [rbp - 0x30]
    rdx = t175;

    // 0x1425055b4: imul r8, rdx
    r8 = t176;

    // 0x1425055b8: add rsi, r8
    rsi = t177;

    // 0x1425055bb: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1425055e5: mov r8, qword ptr [rbp - 0x10]
    r8 = v5526;

    // 0x1425055e9: sub r8, rax
    r8 = t178;

    // 0x1425055ec: mov rsi, rcx
    rsi = v6840;

    // 0x1425055ef: imul rsi, r8
    rsi = v7030;

    // 0x1425055f3: mov rdi, r9
    rdi = v7020;

    // 0x1425055f6: sub rdi, rax
    rdi = t179;

    // 0x1425055f9: mov rbx, rax
    rbx = v6861;

    // 0x1425055fc: sub rdi, rsi
    rdi = t180;

    // 0x1425055ff: mov rax, r8
    rax = v7030;

    // 0x142505605: lea r8, [rsi + rbx]
    r8 = t181;

    // 0x142505609: imul rdi, r10
    rdi = v7056;

    // 0x14250560d: mov r14, r10
    r14 = v6873;

    // 0x142505610: add r8, rdi
    r8 = t182;

    // 0x142505613: sub rax, rdi
    rax = t183;

    // 0x142505616: mov rsi, rdx
    rsi = v6966;

    // 0x142505619: or rsi, r11
    rsi = v7098;

    // 0x142505620: imul rax, rsi
    rax = t184;

    // 0x142505624: add rax, r8
    rax = t185;

    // 0x14250562c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3773;

    // 0x142505633: lea rdi, [r8 + r13]
    rdi = v7141;

    // 0x142505637: or r8, r13
    r8 = v7141;

    // 0x14250563a: mov r10, r8
    r10 = v7145;

    // 0x14250563d: mov r8, rdi
    r8 = v7143;

    // 0x142505640: sub rdi, r10
    rdi = t186;

    // 0x142505643: mov r10, r13
    r10 = v6817;

    // 0x142505653: and r8, r15
    r8 = t187;

    // 0x14250565d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3775;

    // 0x142505664: or ebx, r11d
    rbx = t188;

    // 0x14250566a: adc r13d, r11d
    r13 = t189;

    // 0x14250566d: and rdi, r15
    rdi = t190;

    // 0x142505673: sbb r13d, ebx
    r13 = t191;

    // 0x142505676: shl r13, 0x2a
    r13 = t192;

    // 0x14250567a: or r13, rdi
    r13 = t193;

    // 0x14250567d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5552;

    // 0x142505681: sub rbx, r13
    rbx = t194;

    // 0x142505684: mov rax, r13
    rax = v7249;

    // 0x142505691: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5118;

    // 0x142505698: sub r8, rsi
    r8 = t195;

    // 0x14250569b: mov r11, qword ptr [rbp - 0x48]
    r11 = v5474;

    // 0x14250569f: imul r8, r11
    r8 = v7272;

    // 0x1425056ad: imul r10, qword ptr [rbp - 0x50]
    r10 = t196;

    // 0x1425056bc: add rdi, r10
    rdi = t197;

    // 0x1425056bf: imul rdi, r11
    rdi = v7294;

    // 0x1425056c6: mov r15, qword ptr [rbp - 8]
    r15 = v6230;

    // 0x1425056ca: or r11, r15
    r11 = v7306;

    // 0x1425056cd: or r11, rdx
    r11 = t198;

    // 0x1425056d0: mov r13, qword ptr [rbp - 0x40]
    r13 = v5727;

    // 0x1425056d4: or r11, r13
    r11 = v7322;

    // 0x1425056d7: imul r11, rbx
    r11 = t199;

    // 0x1425056db: add r11, rax
    r11 = t200;

    // 0x1425056de: mov rax, r12
    rax = v6985;

    // 0x1425056e9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2796;

    // 0x1425056f8: or r11, qword ptr [rbp - 0xe8]
    r11 = v3073;

    // 0x1425056ff: or r11, r15
    r11 = v7313;

    // 0x142505702: mov r15, qword ptr [rbp - 0x60]
    r15 = v3267;

    // 0x142505706: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4401;

    // 0x14250570d: sub r15, rbx
    r15 = t201;

    // 0x142505714: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4801;

    // 0x14250571b: sub r12, rbx
    r12 = t202;

    // 0x14250571e: add rbx, r15
    rbx = v7392;

    // 0x142505721: sub r12, r15
    r12 = v7408;

    // 0x142505724: imul r12, rdx
    r12 = t203;

    // 0x142505728: add r12, rbx
    r12 = t204;

    // 0x14250572b: mov rbx, rax
    rbx = v7350;

    // 0x142505735: or r11, rdx
    r11 = v6966;

    // 0x142505738: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5539;

    // 0x14250573c: mov rax, qword ptr [rbp - 0x28]
    rax = v5565;

    // 0x142505740: sub rax, rdx
    rax = t205;

    // 0x142505743: imul r11, rax
    r11 = t206;

    // 0x142505747: add r11, rdx
    r11 = t207;

    // 0x142505751: mov r12, rbx
    r12 = v7444;

    // 0x142505754: mov r11, qword ptr [rbp - 0x88]
    r11 = v5580;

    // 0x14250575b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5614;

    // 0x142505762: sub r11, rdx
    r11 = v7501;

    // 0x142505765: imul rcx, r11
    rcx = v7505;

    // 0x142505769: sub r9, rdx
    r9 = v7020;

    // 0x14250576c: add rdx, rcx
    rdx = v7513;

    // 0x14250576f: sub r9, rcx
    r9 = t208;

    // 0x142505772: sub r11, rcx
    r11 = t209;

    // 0x142505775: imul r9, r14
    r9 = v7533;

    // 0x142505779: add rdx, r9
    rdx = t210;

    // 0x14250577c: sub r11, r9
    r11 = t211;

    // 0x14250577f: imul r11, qword ptr [rbp - 0x10]
    r11 = t212;

    // 0x142505784: add r11, rdx
    r11 = t213;

    // 0x14250578e: mov rdx, rsi
    rdx = v7270;

    // 0x142505791: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5794;

    // 0x142505798: sub rcx, rsi
    rcx = t214;

    // 0x14250579b: sub rcx, r8
    rcx = t215;

    // 0x14250579e: mov rsi, rcx
    rsi = v7604;

    // 0x1425057ab: add rcx, rsi
    rcx = t216;

    // 0x1425057ae: add rdx, qword ptr [rbp - 0x18]
    rdx = t217;

    // 0x1425057b2: add rdx, r8
    rdx = t218;

    // 0x1425057b5: mov rsi, rdx
    rsi = v7632;

    // 0x1425057c2: add rdx, rsi
    rdx = t219;

    // 0x1425057c9: add rdx, rcx
    rdx = v7644;

    // 0x1425057dd: imul rcx, qword ptr [rbp - 0x50]
    rcx = t220;

    // 0x1425057e2: sub r10, rdi
    r10 = t221;

    // 0x1425057ef: add rdx, r10
    rdx = t222;

    // 0x1425057f6: sub r10, rdx
    r10 = v7681;

    // 0x142505803: add rsi, r10
    rsi = t223;

    // 0x142505806: imul rsi, r14
    rsi = v7713;

    // 0x14250580a: sub r10, rsi
    r10 = t224;

    // 0x142505817: lea r9, [r10 + r8]
    r9 = t225;

    // 0x142505820: sub r10, r9
    r10 = v7725;

    // 0x14250582d: add r11, r10
    r11 = t226;

    // 0x142505830: imul r11, qword ptr [rbp - 0x30]
    r11 = v7751;

    // 0x142505835: sub r10, r11
    r10 = t227;

    // 0x142505838: add r10, r8
    r10 = t228;

    // 0x14250583b: imul r10, qword ptr [rbp - 0x90]
    r10 = t229;

    // 0x142505843: add rcx, qword ptr [rbp - 0xc8]
    rcx = t230;

    // 0x14250584a: add rcx, rdi
    rcx = t231;

    // 0x14250584d: add rcx, rdx
    rcx = v7791;

    // 0x142505850: add rcx, rsi
    rcx = t232;

    // 0x142505853: add rcx, r9
    rcx = v7807;

    // 0x142505856: add rcx, r11
    rcx = t233;

    // 0x142505859: add rcx, r10
    rcx = t234;

    // 0x142505866: add rdx, rcx
    rdx = t235;

    // 0x142505869: add rdx, qword ptr [rbp - 0x58]
    rdx = t236;

    // 0x142505874: pop rbp
    rbp = v2057;

    // 0x1403fe2cd: mov rsp, r12
    rsp = v7499;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6977;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7122;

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
    r9 = v7342;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7436;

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
    rbx = v7480;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7573;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fe2dd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x140410d3f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400af484: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400af495: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425048f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14250492e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x84be506b95dc1878;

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
    *(bytes<0>*)<sym> = 0x10560d9fc337325e;

    // 0x1425049eb: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x679360144657a2d8;

    // 0x1425049f2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3048;

    // 0x142504a00: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x679360144657a2d7;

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
    *(uint8_t*)0x7fff001fee17 = 0xd9;
    *(uint8_t*)0x7fff001fee16 = 0xf6;
    *(uint8_t*)0x7fff001fee15 = 0xbf;
    *(uint8_t*)0x7fff001fee14 = 0x98;
    *(uint8_t*)0x7fff001fee13 = 0xb2;
    *(uint8_t*)0x7fff001fee12 = 0x54;
    *(uint8_t*)0x7fff001fee11 = 0xa7;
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
    *(uint8_t*)0x7fff001fee1f = t321;
    *(uint8_t*)0x7fff001fee1e = t322;
    *(uint8_t*)0x7fff001fee1d = t323;
    *(uint8_t*)0x7fff001fee1c = t324;
    *(uint8_t*)0x7fff001fee1b = t325;
    *(uint8_t*)0x7fff001fee1a = t326;
    *(uint8_t*)0x7fff001fee19 = t327;
    *(uint64_t*)0x7fff001fee18 = v3314;

    // 0x142504ad4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t328;
    *(uint8_t*)0x7fff001fee0e = t329;
    *(uint8_t*)0x7fff001fee0d = t330;
    *(uint8_t*)0x7fff001fee0c = t331;
    *(uint8_t*)0x7fff001fee0b = t332;
    *(uint8_t*)0x7fff001fee0a = t333;
    *(uint8_t*)0x7fff001fee09 = t334;
    *(uint64_t*)0x7fff001fee08 = v3340;

    // 0x142504ae2: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3365;

    // 0x142504af3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x142504b01: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3414;

    // 0x142504b30: lea edx, [rsi + r11]
    *(bytes<0>*)<sym> = t335;

    // 0x142504b48: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3511;

    // 0x142504b6f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3563;

    // 0x142504b7c: and edi, r12d
    *(bytes<0>*)<sym> = t336;

    // 0x142504b7f: and r13d, r12d
    *(bytes<0>*)<sym> = t336;

    // 0x142504b99: add r13d, edx
    *(bytes<0>*)<sym> = t337;

    // 0x142504b9e: cmp ecx, edi
    *(bytes<0>*)<sym> = t338;

    // 0x142504ba5: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504bab: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142504bb1: add r13d, eax
    *(bytes<0>*)<sym> = t339;

    // 0x142504bc7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t340;
    *(uint8_t*)0x7fff001fed7e = t341;
    *(uint8_t*)0x7fff001fed7d = t342;
    *(uint8_t*)0x7fff001fed7c = t343;
    *(uint8_t*)0x7fff001fed7b = t344;
    *(uint8_t*)0x7fff001fed7a = t345;
    *(uint8_t*)0x7fff001fed79 = t346;
    *(uint64_t*)0x7fff001fed78 = v3721;

    // 0x142504bd1: and r9d, r12d
    *(bytes<0>*)<sym> = t347;

    // 0x142504bd4: mov dword ptr [rbp - 0x68], r9d
    *(uint8_t*)0x7fff001fedcb = t348;
    *(uint8_t*)0x7fff001fedca = t349;
    *(uint8_t*)0x7fff001fedc9 = t350;
    *(uint32_t*)0x7fff001fedc8 = v3741;

    // 0x142504bd8: and ecx, r12d
    *(bytes<0>*)<sym> = t347;

    // 0x142504bdb: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = t351;
    *(uint8_t*)0x7fff001fedc2 = t352;
    *(uint8_t*)0x7fff001fedc1 = t353;
    *(uint32_t*)0x7fff001fedc0 = v3756;

    // 0x142504be8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t354;
    *(uint8_t*)0x7fff001fed56 = t355;
    *(uint8_t*)0x7fff001fed55 = t356;
    *(uint8_t*)0x7fff001fed54 = t357;
    *(uint8_t*)0x7fff001fed53 = t358;
    *(uint8_t*)0x7fff001fed52 = t359;
    *(uint8_t*)0x7fff001fed51 = t360;
    *(uint64_t*)0x7fff001fed50 = v3775;

    // 0x142504bf1: cmp ebx, r9d
    *(bytes<0>*)<sym> = t361;

    // 0x142504bf8: mov ebx, edi
    *(bytes<0>*)<sym> = t362;

    // 0x142504bfa: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = t362;

    // 0x142504bfd: mov edi, eax
    *(bytes<0>*)<sym> = t363;

    // 0x142504bff: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = t363;

    // 0x142504c02: add edx, eax
    *(bytes<0>*)<sym> = t364;

    // 0x142504c06: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t365;

    // 0x142504c0f: mov r11d, eax
    *(bytes<0>*)<sym> = t366;

    // 0x142504c12: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t366;

    // 0x142504c38: and r11d, edi
    *(bytes<0>*)<sym> = t367;

    // 0x142504c3b: or r11d, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x142504c3e: add r11d, ecx
    *(bytes<0>*)<sym> = t369;

    // 0x142504c5a: cmp qword ptr [rbp - 0x48], rdi
    *(bytes<0>*)<sym> = v3414;

    // 0x142504c6e: cmp r8, rdi
    *(bytes<0>*)<sym> = v3529;

    // 0x142504c9d: and r10d, r12d
    *(bytes<0>*)<sym> = t370;

    // 0x142504ca6: cmp dword ptr [rbp - 0x70], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504cbb: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504cd1: and r12d, edx
    *(bytes<0>*)<sym> = t371;

    // 0x142504cf2: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t372;
    *(uint8_t*)0x7fff001fed5e = t373;
    *(uint8_t*)0x7fff001fed5d = t374;
    *(uint8_t*)0x7fff001fed5c = t375;
    *(uint8_t*)0x7fff001fed5b = t376;
    *(uint8_t*)0x7fff001fed5a = t377;
    *(uint8_t*)0x7fff001fed59 = t378;
    *(uint64_t*)0x7fff001fed58 = v3773;

    // 0x142504d06: xor eax, edx
    *(bytes<0>*)<sym> = t379;

    // 0x142504d16: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t366;

    // 0x142504d1c: mov edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t362;

    // 0x142504d22: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t370;

    // 0x142504d2f: cmp ecx, r10d
    *(bytes<0>*)<sym> = t380;

    // 0x142504d3a: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504d46: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142504d56: movzx eax, dl
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x142504d6b: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t383;
    *(uint8_t*)0x7fff001fed7e = t384;
    *(uint8_t*)0x7fff001fed7d = t385;
    *(uint8_t*)0x7fff001fed7c = t386;
    *(uint8_t*)0x7fff001fed7b = t387;
    *(uint8_t*)0x7fff001fed7a = t388;
    *(uint8_t*)0x7fff001fed79 = t389;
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
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v4901;

    // 0x142504f9c: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t397;
    *(uint8_t*)0x7fff001fed9e = t398;
    *(uint8_t*)0x7fff001fed9d = t399;
    *(uint8_t*)0x7fff001fed9c = t400;
    *(uint8_t*)0x7fff001fed9b = t401;
    *(uint8_t*)0x7fff001fed9a = t402;
    *(uint8_t*)0x7fff001fed99 = t403;
    *(uint64_t*)0x7fff001fed98 = v5118;

    // 0x142504ff3: cmp rsi, rax
    *(bytes<0>*)<sym> = t404;

    // 0x142505021: and r8d, edx
    *(bytes<0>*)<sym> = t405;

    // 0x142505027: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t406;
    *(uint8_t*)0x7fff001fede6 = t407;
    *(uint8_t*)0x7fff001fede5 = t408;
    *(uint8_t*)0x7fff001fede4 = t409;
    *(uint8_t*)0x7fff001fede3 = t410;
    *(uint8_t*)0x7fff001fede2 = t411;
    *(uint8_t*)0x7fff001fede1 = t412;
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
    *(uint8_t*)0x7fff001fedc7 = t413;
    *(uint8_t*)0x7fff001fedc6 = t414;
    *(uint8_t*)0x7fff001fedc5 = t415;
    *(uint8_t*)0x7fff001fedc4 = t416;
    *(uint8_t*)0x7fff001fedc3 = t417;
    *(uint8_t*)0x7fff001fedc2 = t418;
    *(uint8_t*)0x7fff001fedc1 = t419;
    *(uint64_t*)0x7fff001fedc0 = v5513;

    // 0x1425050f5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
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
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v5552;

    // 0x142505113: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t434;
    *(uint8_t*)0x7fff001fee0e = t435;
    *(uint8_t*)0x7fff001fee0d = t436;
    *(uint8_t*)0x7fff001fee0c = t437;
    *(uint8_t*)0x7fff001fee0b = t438;
    *(uint8_t*)0x7fff001fee0a = t439;
    *(uint8_t*)0x7fff001fee09 = t440;
    *(uint64_t*)0x7fff001fee08 = v5565;

    // 0x142505125: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t441;
    *(uint8_t*)0x7fff001fedae = t442;
    *(uint8_t*)0x7fff001fedad = t443;
    *(uint8_t*)0x7fff001fedac = t444;
    *(uint8_t*)0x7fff001fedab = t445;
    *(uint8_t*)0x7fff001fedaa = t446;
    *(uint8_t*)0x7fff001feda9 = t447;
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
    *(uint8_t*)0x7fff001fed47 = t434;
    *(uint8_t*)0x7fff001fed46 = t435;
    *(uint8_t*)0x7fff001fed45 = t436;
    *(uint8_t*)0x7fff001fed44 = t437;
    *(uint8_t*)0x7fff001fed43 = t438;
    *(uint8_t*)0x7fff001fed42 = t439;
    *(uint8_t*)0x7fff001fed41 = t440;
    *(uint64_t*)0x7fff001fed40 = v5565;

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
    *(uint8_t*)0x7fff001ff00f = t448;
    *(uint8_t*)0x7fff001ff00e = t449;
    *(uint8_t*)0x7fff001ff00d = t450;
    *(uint8_t*)0x7fff001ff00c = t451;
    *(uint8_t*)0x7fff001ff00b = t452;
    *(uint8_t*)0x7fff001ff00a = t453;
    *(uint8_t*)0x7fff001ff009 = t454;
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
    *(bytes<0>*)<sym> = t455;

    // 0x1425054d7: movzx ecx, bl
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x1425054da: and edi, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x14250551a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t459;
    *(uint8_t*)0x7fff001feda6 = t460;
    *(uint8_t*)0x7fff001feda5 = t461;
    *(uint8_t*)0x7fff001feda4 = t462;
    *(uint8_t*)0x7fff001feda3 = t463;
    *(uint8_t*)0x7fff001feda2 = t464;
    *(uint8_t*)0x7fff001feda1 = t465;
    *(uint64_t*)0x7fff001feda0 = v6667;

    // 0x142505527: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v6777;

    // 0x1425055c2: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t473;
    *(uint8_t*)0x7fff001fee46 = t474;
    *(uint8_t*)0x7fff001fee45 = t475;
    *(uint8_t*)0x7fff001fee44 = t476;
    *(uint8_t*)0x7fff001fee43 = t477;
    *(uint8_t*)0x7fff001fee42 = t478;
    *(uint8_t*)0x7fff001fee41 = t479;
    *(uint64_t*)0x7fff001fee40 = v6785;

    // 0x1425055c6: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v6977;

    // 0x14250561c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
    *(uint64_t*)0x7fff001fee20 = v7100;

    // 0x142505627: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
    *(uint64_t*)0x7fff001fee70 = v7122;

    // 0x142505664: or ebx, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x142505667: cmp r8, r10
    *(bytes<0>*)<sym> = v7175;

    // 0x14250566a: adc r13d, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x142505670: cmp r8, rdi
    *(bytes<0>*)<sym> = t503;

    // 0x142505673: sbb r13d, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x1425056e1: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t505;
    *(uint8_t*)0x7fff001fef2e = t506;
    *(uint8_t*)0x7fff001fef2d = t507;
    *(uint8_t*)0x7fff001fef2c = t508;
    *(uint8_t*)0x7fff001fef2b = t509;
    *(uint8_t*)0x7fff001fef2a = t510;
    *(uint8_t*)0x7fff001fef29 = t511;
    *(uint64_t*)0x7fff001fef28 = v7342;

    // 0x14250572e: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t512;
    *(uint8_t*)0x7fff001fef36 = t513;
    *(uint8_t*)0x7fff001fef35 = t514;
    *(uint8_t*)0x7fff001fef34 = t515;
    *(uint8_t*)0x7fff001fef33 = t516;
    *(uint8_t*)0x7fff001fef32 = t517;
    *(uint8_t*)0x7fff001fef31 = t518;
    *(uint64_t*)0x7fff001fef30 = v7436;

    // 0x14250574a: mov qword ptr [rbx + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t519;
    *(uint8_t*)0x7fff001fef96 = t520;
    *(uint8_t*)0x7fff001fef95 = t521;
    *(uint8_t*)0x7fff001fef94 = t522;
    *(uint8_t*)0x7fff001fef93 = t523;
    *(uint8_t*)0x7fff001fef92 = t524;
    *(uint8_t*)0x7fff001fef91 = t525;
    *(uint64_t*)0x7fff001fef90 = v7480;

    // 0x142505787: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v7573;

    // 0x1425057cc: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t533;
    *(uint8_t*)0x7fff001fefde = t534;
    *(uint8_t*)0x7fff001fefdd = t535;
    *(uint8_t*)0x7fff001fefdc = t536;
    *(uint8_t*)0x7fff001fefdb = t537;
    *(uint8_t*)0x7fff001fefda = t538;
    *(uint8_t*)0x7fff001fefd9 = t539;
    *(uint64_t*)0x7fff001fefd8 = v7656;

    // 0x1403fe2d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe2d5;

    // 0x1403fe2dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe2e1;

    // 0x22c6bbec4efc25bf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t540;
    *(uint8_t*)0x22c6bbec4efc25bf = t540;

    // 0x22c6bbec4efc25c1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t541;
    *(uint8_t*)0x22c6bbec4efc25bf = t541;

    // 0x22c6bbec4efc25c3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t542;
    *(uint8_t*)0x22c6bbec4efc25bf = t542;

    // 0x22c6bbec4efc25c5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t543;
    *(uint8_t*)0x22c6bbec4efc25bf = t543;

    // 0x22c6bbec4efc25c7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t544;
    *(uint8_t*)0x22c6bbec4efc25bf = t544;

    // 0x22c6bbec4efc25c9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t545;
    *(uint8_t*)0x22c6bbec4efc25bf = t545;

    // 0x22c6bbec4efc25cb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t546;
    *(uint8_t*)0x22c6bbec4efc25bf = t546;

    // 0x22c6bbec4efc25cd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t547;
    *(uint8_t*)0x22c6bbec4efc25bf = t547;

    // 0x22c6bbec4efc25cf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t548;
    *(uint8_t*)0x22c6bbec4efc25bf = t548;

    // 0x22c6bbec4efc25d1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t549;
    *(uint8_t*)0x22c6bbec4efc25bf = t549;

    // 0x22c6bbec4efc25d3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t550;
    *(uint8_t*)0x22c6bbec4efc25bf = t550;

    // 0x22c6bbec4efc25d5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t551;
    *(uint8_t*)0x22c6bbec4efc25bf = t551;

    // 0x22c6bbec4efc25d7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t552;
    *(uint8_t*)0x22c6bbec4efc25bf = t552;

    // 0x22c6bbec4efc25d9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t553;
    *(uint8_t*)0x22c6bbec4efc25bf = t553;

    // 0x22c6bbec4efc25db: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t554;
    *(uint8_t*)0x22c6bbec4efc25bf = t554;

    // 0x22c6bbec4efc25dd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t555;
    *(uint8_t*)0x22c6bbec4efc25bf = t555;

    // 0x22c6bbec4efc25df: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t556;
    *(uint8_t*)0x22c6bbec4efc25bf = t556;

    // 0x22c6bbec4efc25e1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t557;
    *(uint8_t*)0x22c6bbec4efc25bf = t557;

    // 0x22c6bbec4efc25e3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t558;
    *(uint8_t*)0x22c6bbec4efc25bf = t558;

    // 0x22c6bbec4efc25e5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t559;
    *(uint8_t*)0x22c6bbec4efc25bf = t559;

    // 0x22c6bbec4efc25e7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t560;
    *(uint8_t*)0x22c6bbec4efc25bf = t560;

    // 0x22c6bbec4efc25e9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t561;
    *(uint8_t*)0x22c6bbec4efc25bf = t561;

    // 0x22c6bbec4efc25eb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t562;
    *(uint8_t*)0x22c6bbec4efc25bf = t562;

    // 0x22c6bbec4efc25ed: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t563;
    *(uint8_t*)0x22c6bbec4efc25bf = t563;

    // 0x22c6bbec4efc25ef: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t564;
    *(uint8_t*)0x22c6bbec4efc25bf = t564;

    // 0x22c6bbec4efc25f1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t565;
    *(uint8_t*)0x22c6bbec4efc25bf = t565;

    // 0x22c6bbec4efc25f3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t566;
    *(uint8_t*)0x22c6bbec4efc25bf = t566;

    // 0x22c6bbec4efc25f5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t567;
    *(uint8_t*)0x22c6bbec4efc25bf = t567;

    // 0x22c6bbec4efc25f7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t568;
    *(uint8_t*)0x22c6bbec4efc25bf = t568;

    // 0x22c6bbec4efc25f9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t569;
    *(uint8_t*)0x22c6bbec4efc25bf = t569;

    // 0x22c6bbec4efc25fb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t570;
    *(uint8_t*)0x22c6bbec4efc25bf = t570;

    // 0x22c6bbec4efc25fd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t571;
    *(uint8_t*)0x22c6bbec4efc25bf = t571;

    // 0x22c6bbec4efc25ff: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t572;
    *(uint8_t*)0x22c6bbec4efc25bf = t572;

    // 0x22c6bbec4efc2601: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t573;
    *(uint8_t*)0x22c6bbec4efc25bf = t573;

    // 0x22c6bbec4efc2603: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t574;
    *(uint8_t*)0x22c6bbec4efc25bf = t574;

    // 0x22c6bbec4efc2605: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t575;
    *(uint8_t*)0x22c6bbec4efc25bf = t575;

    // 0x22c6bbec4efc2607: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t576;
    *(uint8_t*)0x22c6bbec4efc25bf = t576;

    // 0x22c6bbec4efc2609: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t577;
    *(uint8_t*)0x22c6bbec4efc25bf = t577;

    // 0x22c6bbec4efc260b: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t578;
    *(uint8_t*)0x22c6bbec4efc25bf = t578;

    // 0x22c6bbec4efc260d: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t579;
    *(uint8_t*)0x22c6bbec4efc25bf = t579;

    // 0x22c6bbec4efc260f: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t580;
    *(uint8_t*)0x22c6bbec4efc25bf = t580;

    // 0x22c6bbec4efc2611: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t581;
    *(uint8_t*)0x22c6bbec4efc25bf = t581;

    // 0x22c6bbec4efc2613: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t582;
    *(uint8_t*)0x22c6bbec4efc25bf = t582;
```
